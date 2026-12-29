"""Plan exact conference/year × topic batches and checkpoint successful batches."""
import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

import yaml

from conference_retrieval import (
    conference_pairs_to_filter_pairs, parse_conference_pairs, parse_conferences, parse_years,
)
from subscription_plan import _is_conference_only_profile

HISTORY = Path(".github/conference-history.json")
STATS = Path(__file__).resolve().parents[1] / "app/conference-stats.json"
MAX_PAPERS = 30000


def topics(config, selected):
    profiles = {p["tag"].strip(): p for p in config["subscriptions"]["intent_profiles"]
                if p.get("enabled", True) and p.get("tag", "").strip()}
    if selected.strip():
        names = {tag.lower(): tag for tag in profiles}
        return list(dict.fromkeys(names[tag.strip().lower()] for tag in selected.split(",") if tag.strip()))
    return [tag for tag, p in profiles.items() if not p.get("paused") and not _is_conference_only_profile(p)]


def inventory():
    items = json.loads(STATS.read_text(encoding="utf-8"))["items"]
    return {f"{row['conference_key']}:{row['year']}": int(row["stored_total_count"]) for row in items}


def split_inventory(pairs, counts):
    """First-fit decreasing. A conference/year is the smallest RPC filter."""
    bins = []
    for pair in sorted(pairs, key=lambda p: -counts.get(p, 0)):
        size = counts.get(pair, 0)
        if not 0 < size < MAX_PAPERS:
            raise ValueError(f"{pair} 库存缺失、为空或单届达到 {MAX_PAPERS} 篇，无法安全分批")
        for group in bins:
            if sum(counts[p] for p in group) + size < MAX_PAPERS:
                group.append(pair)
                break
        else:
            bins.append([pair])
    # Keep the original order for stable result names.
    return [[p for p in pairs if p in group] for group in bins]


def plan(pairs, tags, history, counts, force=False):
    covered = set() if force else {(p, t) for event in history
                                  for p in event["pairs"] for t in event["tags"]}
    # Only combine tags with identical missing pairs. Never expand a sparse selection.
    groups = {}
    for tag in tags:
        missing = tuple(p for p in pairs if (p, tag) not in covered)
        if missing:
            groups.setdefault(missing, []).append(tag)
    return [(batch, names[i:i+2]) for group, names in groups.items()
            for batch in split_inventory(group, counts) for i in range(0, len(names), 2)]


def run_batch(inputs, pairs, tags, root):
    env = dict(os.environ, DPR_FILTER_PROFILE_TAG=",".join(tags))
    cmd = [sys.executable, "src/conference_pipeline.py",
           "--conferences", "unified", "--years", pairs[0].split(":")[1],
           "--conference-pairs", ",".join(pairs), "--output-dir", str(root / "filtered"),
           "--top-k", str(inputs.get("top_k") or 50), "--rrf-top-n", str(inputs.get("rrf_top_n") or 200),
           "--embedding-device", "cpu", "--embedding-batch-size", "8"]
    if str(inputs.get("run_rerank", True)).lower() == "true":
        cmd.extend(["--run-rerank", "--rerank-device", "cpu", "--rerank-batch-size", "4"])
    if str(inputs.get("run_llm_refine", True)).lower() == "true":
        cmd.extend(["--run-llm-refine", "--llm-min-star", str(inputs.get("llm_min_star") or 4),
                    "--llm-filter-concurrency", "2", "--display-min-score", "4"])
    subprocess.run(cmd, env=env, check=True)
    manifest, = (root / "filtered").glob("*.manifest.json")
    data = json.loads(manifest.read_text(encoding="utf-8"))
    files = data["files"]
    actual = set()
    for mode in ("bm25", "embedding"):
        queries = json.loads(Path(files[mode]).read_text(encoding="utf-8"))["queries"]
        for query in queries:
            if query["filter_pairs"] != pairs:
                raise RuntimeError("会议年份与计划不一致")
            actual.add(query["tag"])
    if actual != set(tags):
        raise RuntimeError(f"实际检索词条 {actual} 与计划 {tags} 不一致")
    result = Path(files["llm"] or files["rerank"] or files["rrf"])
    if not Path(files["rrf"]).is_file():
        raise FileNotFoundError(files["rrf"])
    if not data["counts"]["rrf"]["papers"]:
        return Path(files["rrf"])
    if not result.is_file():
        raise FileNotFoundError(result)
    subprocess.run([sys.executable, "src/conference_sidebar.py", "--result", str(result),
                    "--sidebar", "docs/_sidebar.md", "--display-min-score", "4",
                    "--deep-min-score", "4"], env=env, check=True)
    return result


def execute(inputs, publish=None, preview=False):
    specs = parse_conference_pairs(inputs.get("conference_pairs", ""))
    if not specs:
        specs = [(c, y) for c in parse_conferences(inputs["conference"]) for y in parse_years(inputs["years"])]
    pairs = conference_pairs_to_filter_pairs(specs)
    tags = topics(yaml.safe_load(Path("config.yaml").read_text(encoding="utf-8")), inputs.get("profile_tag", ""))
    if not tags:
        raise ValueError("没有可运行的词条")
    ledger = json.loads(HISTORY.read_text(encoding="utf-8")) if HISTORY.exists() else {}
    repo = os.getenv("GITHUB_REPOSITORY") or subprocess.check_output(
        ["git", "remote", "get-url", "origin"], text=True).strip().removesuffix(".git").split("github.com")[-1].lstrip(":/")
    history = ledger.setdefault(repo.lower(), [])
    counts = inventory()
    batches = plan(pairs, tags, history, counts, str(inputs.get("force_refresh", False)).lower() == "true")
    total = len(pairs) * len(tags)
    pending = sum(len(p) * len(t) for p, t in batches)
    print(f"共 {total} 个组合，跳过 {total-pending} 个，执行 {pending} 个，分 {len(batches)} 批", flush=True)
    if preview and os.getenv("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            print("pending=" + str(bool(batches)).lower(), file=output)
    if publish and batches and str(inputs.get("run_llm_refine", True)).lower() == "true" and not os.getenv("DEEPSEEK_API_KEY"):
        raise RuntimeError("run_llm_refine=true requires DEEPSEEK_API_KEY")
    for i, (group, names) in enumerate(batches, 1):
        print(f"[{i}/{len(batches)}] {sum(counts[p] for p in group)} 篇 {group} × {names}", flush=True)
        if preview:
            continue
        with TemporaryDirectory() as tmp:
            result = run_batch(inputs, group, names, Path(tmp))
            now = datetime.now(timezone.utc)
            history.append(dict(pairs=group, tags=names, completed_at=now.isoformat(),
                                run=os.getenv("GITHUB_RUN_ID", "local")))
            HISTORY.parent.mkdir(exist_ok=True)
            temp = HISTORY.with_suffix(".tmp")
            temp.write_text(json.dumps(ledger, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            temp.replace(HISTORY)
            if publish:
                subprocess.run(["bash", publish, str(result), now.strftime("%Y%m%d"), str(i)], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--inputs", default=os.getenv("CONFERENCE_INPUTS"))
    parser.add_argument("--publish")
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    execute(json.loads(args.inputs), args.publish, args.preview)
