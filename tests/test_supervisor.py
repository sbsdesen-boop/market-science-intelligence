import json
import tempfile
import unittest
from pathlib import Path

from runtime.supervisor import run_service


class SupervisorTests(unittest.TestCase):
    def test_once_sweep_writes_stopped_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            config = root / "workers.json"
            config.write_text(json.dumps({"workers": {
                "knowledge-worker": "knowledge",
                "market-worker": "market",
                "validation-worker": "validation"
            }}), encoding="utf-8")
            result = run_service(str(root / "queue.sqlite"), str(config), str(root / "state"),
                                 poll_seconds=0.5, once=True)
            self.assertEqual(result, 0)
            status = json.loads((root / "state" / "service-status.json").read_text(encoding="utf-8"))
            self.assertEqual(status["state"], "stopped")
            self.assertEqual(status["cycles"], 1)
            self.assertEqual(status["tasks_processed"], 0)
            self.assertEqual(len(status["workers"]), 3)
            self.assertTrue(any("no model" in item for item in status["limitations"]))


if __name__ == "__main__":
    unittest.main()
