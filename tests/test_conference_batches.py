import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import conference_batches as batches
import conference_retrieval as retrieval


def test_sparse_groups_and_force():
    pairs = ["cvpr:2026", "iclr:2025"]
    tags = list("abcdef")
    history = [{"pairs": pairs[:1], "tags": ["a", "c"]},
               {"pairs": pairs[1:], "tags": ["b"]}]
    for force in [False, True]:
        plan = batches.plan(pairs, tags, history, dict.fromkeys(pairs, 100), force)
        actual = [(p, t) for group, names in plan for p in group for t in names]
        assert all(1 <= len(names) <= 2 for _, names in plan)
        expected = {(p, t) for p in pairs for t in tags}
        if not force:
            expected -= {(pairs[0], "a"), (pairs[0], "c"), (pairs[1], "b")}
        assert set(actual) == expected and len(actual) == len(expected)


def test_daily_selection():
    config = {"subscriptions": {"intent_profiles": [
        {"tag": "a"}, {"tag": "b", "paused": True}, {"tag": "c", "temporary": True},
        {"tag": "d", "enabled": False}]}}
    assert batches.topics(config, "") == ["a"]
    assert batches.topics(config, "b,A,b") == ["b", "a"]


def test_resume_after_failed_batch(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GITHUB_REPOSITORY", "test/repo")
    Path("config.yaml").write_text(json.dumps({"subscriptions": {
        "intent_profiles": [{"tag": t} for t in "abc"]}}))
    request = {"conference_pairs": "nips:2025,neurips:2025,cvpr:2026"}
    with patch.object(batches, "run_batch", side_effect=[None, RuntimeError()]) as run:
        batches.execute(request, preview=True)
        assert not run.called and not batches.HISTORY.exists()
        with pytest.raises(RuntimeError):
            batches.execute(request)
    with patch.object(batches, "run_batch") as run:
        batches.execute(request)
        assert run.call_args.args[1:3] == (["neurips:2025", "cvpr:2026"], ["c"])
        batches.execute(request)
        assert run.call_count == 1
        batches.execute(dict(request, force_refresh="true"))
        assert run.call_count == 3


def test_zero_hits_and_mismatched_queries(tmp_path):
    pairs = ["cvpr:2026"]
    folder = tmp_path / "filtered"
    folder.mkdir()
    result = folder / "empty.json"
    result.write_text(json.dumps({"queries": [{"tag": "a", "filter_pairs": pairs}], "papers": []}))
    files = {mode: str(result) for mode in ("rrf", "bm25", "embedding", "llm")}
    (folder / "test.manifest.json").write_text(json.dumps({
        "files": files, "counts": {"rrf": {"papers": 0}}}))
    with patch.object(batches.subprocess, "run") as run:
        assert batches.run_batch({}, pairs, ["a"], tmp_path) == result
        assert run.call_count == 1
        assert run.call_args.kwargs["env"]["DPR_FILTER_PROFILE_TAG"] == "a"
        with pytest.raises(RuntimeError):
            batches.run_batch({}, pairs, ["a", "b"], tmp_path)


def test_rpc_failure_is_not_zero_hits():
    backend = {"url": "example", "anon_key": "test"}
    with patch.object(retrieval, "resolve_unified_conference_backend", return_value=backend), \
         patch.object(retrieval, "match_papers_by_bm25", return_value=([], "rpc 查询失败")):
        with pytest.raises(RuntimeError):
            retrieval.build_result_for_queries(mode="bm25", queries=[{"query_text": "x"}],
                conferences=["cvpr"], years=[2026], config={}, top_k=1, filter_pairs=["cvpr:2026"])

def test_split_after_dedup_including_force():
    counts = {"a": 20000, "b": 10000, "c": 9999, "d": 1}
    tags = ["x", "y", "z"]
    history = [{"pairs": ["a"], "tags": ["x"]}]
    for force in (False, True):
        plan = batches.plan(list(counts), tags, history, counts, force)
        seen = []
        for group, topics in plan:
            assert sum(counts[p] for p in group) < 30000
            assert 1 <= len(topics) <= 2
            seen.extend((p, t) for p in group for t in topics)
        expected = {(p, t) for p in counts for t in tags if force or (p, t) != ("a", "x")}
        assert set(seen) == expected and len(seen) == len(expected)
    assert len(batches.split_inventory(["a", "b"], counts)) == 2
    assert len(batches.split_inventory(["a", "c"], counts)) == 1


def test_invalid_inventory_is_not_treated_as_zero_cost():
    for counts in ({}, {"a": 0}, {"a": 30000}):
        with pytest.raises(ValueError):
            batches.plan(["a"], ["x"], [], counts)
        assert batches.plan(["a"], ["x"], [{"pairs": ["a"], "tags": ["x"]}], counts) == []
