import unittest
from runtime.role_contracts import require_role, require_independent_reviewer

class RoleContractTests(unittest.TestCase):
    def test_knowledge_cannot_collect_data(self):
        with self.assertRaises(PermissionError):
            require_role("knowledge", "DATA_COLLECTION")

    def test_market_cannot_self_validate(self):
        with self.assertRaises(PermissionError):
            require_role("market", "SELF_VALIDATION")

    def test_validation_must_be_distinct(self):
        with self.assertRaises(PermissionError):
            require_independent_reviewer("market", "validation", "same", "same")

    def test_distinct_validation_reviewer_allowed(self):
        require_independent_reviewer("market", "validation", "market-worker", "human-reviewer")

if __name__ == "__main__":
    unittest.main()
