import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/fuck-agent/scripts/rage.py"


class Wrapped(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args],
                              capture_output=True, text=True)

    def export(self, data, *args, suffix=".json"):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / ("my chat" + suffix)
            path.write_text(data, encoding="utf-8")
            result = self.run_cli(path, *args)
            self.assertEqual(path.read_text(encoding="utf-8"), data)
            self.assertEqual(list(path.parent.iterdir()), [path])
            return result

    def test_demo_matches_readme(self):
        result = self.run_cli("--demo")
        self.assertEqual(result.returncode, 0)
        self.assertIn(result.stdout, (SCRIPT.parents[3] / "README.md").read_text(encoding="utf-8"))

    def test_only_user_and_no_raw_text(self):
        result = self.export(json.dumps({"messages": [
            {"role": "assistant", "content": "fuck"},
            {"role": "user", "content": "private 你自己点过吗？还是不行"},
            {"role": "user", "content": "谢谢"}]}))
        self.assertEqual(result.returncode, 0)
        self.assertIn("用户消息 2 条  ·  纠错线索 1 条", result.stdout)
        self.assertIn("粗口词命中 0", result.stdout)
        self.assertNotIn("private", result.stdout)

    def test_wrappers(self):
        rows = [{"type": "event_msg", "payload": {"role": "user", "content": "fuck"}},
                {"payload": {"role": "user", "content": [{"type": "input_text", "text": "still broken"}]}},
                {"message": {"role": "user", "content": [{"type": "tool_result", "content": "fuck"},
                                                         {"type": "text", "text": "fuck"}]}}]
        result = self.export("\n".join(map(json.dumps, rows)), suffix=".jsonl")
        self.assertIn("用户消息 2 条", result.stdout)
        self.assertIn("粗口词命中 1 次  ·  首次命中 第 2 条", result.stdout)

    def test_checks_dedup(self):
        result = self.export(json.dumps([{"role": "user", "content": "谁让你改的"}]*2), "--checks")
        self.assertEqual(result.stdout.count("核对修改范围"), 1)

    def test_bad_input(self):
        for data in ["[]", "{private", "42"]:
            result = self.export(data)
            self.assertEqual(result.returncode, 2)
            self.assertNotIn("private", result.stderr)

    def test_explicit_selection(self):
        self.assertEqual(self.run_cli().returncode, 2)
