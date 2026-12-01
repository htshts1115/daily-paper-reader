import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import yaml


WORKFLOWS = Path(__file__).resolve().parents[1] / ".github" / "workflows"
REQUEST = "1796100000000-example.json"


def read_workflow(name):
    return yaml.load((WORKFLOWS / f"{name}.yml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)


class ConferenceQueueWorkflowTest(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.request = self.root / ".github" / "conference-queue" / REQUEST
        self.request.parent.mkdir(parents=True)
        self.request.write_text(json.dumps({"ref": "main", "inputs": {"conference": "CVPR"}}))
        self.log = self.root / "calls"
        self.output = self.root / "output"
        gh = self.root / "gh"
        gh.write_text('#!/bin/bash\nprintf "%s\\n" "$*" >> "$CALL_LOG"\n')
        gh.chmod(0o755)

    def run_step(self, script, off_peak):
        mock = """
python() {
  if [ "$1" = "scripts/daily_off_peak.py" ]; then return "$WINDOW_EXIT"; fi
  if [ "$1" = "-m" ] && [ "$2" = "pip" ]; then return 0; fi
  command "$PYTHON_BIN" "$@"
}
git() {
  if [ "$1" = "rev-parse" ]; then echo content-sha; fi
}
"""
        env = dict(
            os.environ,
            PATH=f"{self.root}{os.pathsep}{os.environ['PATH']}",
            CALL_LOG=str(self.log),
            GITHUB_OUTPUT=str(self.output),
            GITHUB_REPOSITORY="owner/repo",
            QUEUE_BRANCH="main",
            QUEUED_REQUEST=REQUEST,
            PYTHON_BIN=sys.executable,
            WINDOW_EXIT="0" if off_peak else "1",
        )
        subprocess.run(["bash", "-ec", mock + script], cwd=self.root, env=env, check=True)

    def test_dispatch_during_off_peak_keeps_request_until_claimed(self):
        dispatch = read_workflow("conference-paper-queue")["jobs"]["dispatch"]["steps"][-1]["run"]
        self.run_step(dispatch, off_peak=False)
        self.assertFalse(self.log.exists())
        self.run_step(dispatch, off_peak=True)
        self.assertIn(f"queued_request={REQUEST}", self.log.read_text())
        self.assertTrue(self.request.exists())

    def test_delayed_retrieval_leaves_request_queued_outside_off_peak(self):
        steps = read_workflow("conference-paper-retrieval")["jobs"]["retrieve"]["steps"]
        claim = next(step for step in steps if step.get("id") == "queue")["run"]
        self.run_step(claim, off_peak=False)
        self.assertFalse(self.log.exists())
        self.assertFalse(self.output.exists())
        self.run_step(claim, off_peak=True)
        self.assertIn("--method DELETE", self.log.read_text())
        self.assertEqual(self.output.read_text(), "claimed=true\n")
