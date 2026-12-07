import unittest
from runtime.role_contracts import require_role, require_independent_reviewer

class RoleContractTests(unittest.TestCase):
    def test_knowledge_cannot_collect_data(self):
        with self.assertRaises(PermissionError):
            require_role("knowledge", "DATA_COLLECTION")

    def test_market_cannot_self_validate(self):
        with self.assertRaises(PermissionError):
            require_role("market", "SELF_VALIDATION")

    def test_six_specialist_roles_have_bounded_task_authority(self):
        allowed = {
            "market": "MARKET_DATA_CONTRACT_REVIEW",
            "science": "SCIENCE_EVIDENCE_SYNTHESIS",
            "news_event": "NEWS_EVENT_REGISTER",
            "social_intelligence": "SOCIAL_SIGNAL_ASSESSMENT",
            "validation": "INDEPENDENT_REVIEW",
            "advisor": "ADVISOR_SYNTHESIS",
        }
        for role, task_type in allowed.items():
            with self.subTest(role=role):
                require_role(role, task_type)

    def test_social_role_cannot_collect_without_permission_task(self):
        with self.assertRaises(PermissionError):
            require_role("social_intelligence", "DATA_COLLECTION")

    def test_advisor_cannot_run_market_or_trade_tasks(self):
        with self.assertRaises(PermissionError):
            require_role("advisor", "TRADE_EXECUTION")

    def test_validation_must_be_distinct(self):
        with self.assertRaises(PermissionError):
            require_independent_reviewer("market", "validation", "same", "same")

    def test_distinct_validation_reviewer_allowed(self):
        require_independent_reviewer("market", "validation", "market-worker", "human-reviewer")

if __name__ == "__main__":
    unittest.main()
