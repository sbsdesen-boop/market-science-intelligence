import json
import py_compile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class LocalRuntimeScriptTests(unittest.TestCase):
    def test_python_runtime_scripts_compile(self):
        for path in (ROOT / "scripts").glob("*.py"):
            with self.subTest(script=path.name):
                py_compile.compile(str(path), doraise=True)

    def test_example_worker_identity_config_has_only_three_enabled_roles(self):
        config = json.loads((ROOT / "config/worker-identities.example.json").read_text(encoding="utf-8"))
        self.assertEqual(config["workers"], {
            "knowledge-worker": "knowledge",
            "market-worker": "market",
            "validation-worker": "validation",
        })

    def test_local_runbook_discloses_prototype_boundaries(self):
        text = (ROOT / "runtime/LOCAL_SUPERVISED_RUNBOOK.md").read_text(encoding="utf-8")
        self.assertIn("no scheduler", text.lower())
        self.assertIn("not cryptographic authentication", text.lower())
        self.assertIn("no live trading", text.lower())


if __name__ == "__main__":
    unittest.main()
