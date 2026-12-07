"""Role routing and permission boundaries for MSI specialist agents and support roles."""
from dataclasses import dataclass


@dataclass(frozen=True)
class RoleContract:
    role: str
    may_execute: tuple[str, ...]
    may_review: tuple[str, ...]
    prohibited: tuple[str, ...]


ROLE_CONTRACTS = {
    # Specialist research roles
    "market": RoleContract(
        "market",
        ("MARKET_DATA_CONTRACT_REVIEW", "OHLCV_COVERAGE_ASSESSMENT"),
        (),
        ("BULK_DOWNLOAD", "PAID_ACCESS", "TRADE_EXECUTION", "SELF_VALIDATION"),
    ),
    "science": RoleContract(
        "science",
        ("SCIENCE_EVIDENCE_SYNTHESIS", "TECHNICAL_LIFECYCLE_ANALYSIS"),
        (),
        ("UNSOURCED_CLAIM", "TRADE_EXECUTION", "SELF_VALIDATION"),
    ),
    "news_event": RoleContract(
        "news_event",
        ("NEWS_EVENT_REGISTER",),
        (),
        ("UNSOURCED_EVENT", "TRADE_EXECUTION", "SELF_VALIDATION"),
    ),
    "social_intelligence": RoleContract(
        "social_intelligence",
        ("SOCIAL_SIGNAL_ASSESSMENT",),
        (),
        ("UNAUTHORIZED_COLLECTION", "PRIVATE_DATA_COLLECTION", "TRADE_EXECUTION", "SELF_VALIDATION"),
    ),
    "validation": RoleContract(
        "validation",
        ("INDEPENDENT_REVIEW", "EVIDENCE_AUDIT"),
        (),
        ("REVIEW_OWN_OUTPUT", "WAIVE_HUMAN_GATE", "TRADE_EXECUTION"),
    ),
    "advisor": RoleContract(
        "advisor",
        ("ADVISOR_SYNTHESIS",),
        (),
        ("UNVERIFIED_RECOMMENDATION", "TRADE_EXECUTION", "SELF_VALIDATION"),
    ),
    "case_autopsy": RoleContract(
        "case_autopsy",
        ("CASE_AUTOPSY_ARCHIVE",),
        (),
        ("UNSOURCED_CASE_FACT", "RAW_SOURCE_OVERWRITE", "TRADE_EXECUTION", "SELF_VALIDATION"),
    ),
    # Support roles
    "knowledge": RoleContract(
        "knowledge",
        ("SOURCE_METADATA_REVIEW", "PROVENANCE_REGISTER", "SCHEMA_LEDGER_AUDIT", "KNOWLEDGE_LIBRARY_RETRIEVAL"),
        (),
        ("DATA_COLLECTION", "PAID_ACCESS", "SOURCE_TERMS_APPROVAL", "TRADE_EXECUTION"),
    ),
    "research_orchestrator": RoleContract(
        "research_orchestrator",
        ("TASK_DECOMPOSITION", "TASK_ROUTING"),
        (),
        ("EVIDENCE_AUTHORITY", "TRADE_EXECUTION"),
    ),
    "people_thinkers": RoleContract(
        "people_thinkers",
        ("BEHAVIORAL_HYPOTHESIS_REGISTER",),
        (),
        ("UNSOURCED_CLAIM", "TRADE_EXECUTION", "SELF_VALIDATION"),
    ),
}


def require_role(role: str, task_type: str) -> None:
    if role not in ROLE_CONTRACTS:
        raise ValueError(f"unknown MSI role: {role}")
    contract = ROLE_CONTRACTS[role]
    if task_type not in contract.may_execute:
        raise PermissionError(f"{role} may not execute {task_type}")


def require_independent_reviewer(author_role: str, reviewer_role: str,
                                 author_identity: str, reviewer_identity: str) -> None:
    if reviewer_role != "validation":
        raise PermissionError("only the Validation role may issue the independent review")
    if author_role == reviewer_role or author_identity == reviewer_identity:
        raise PermissionError("independent review requires a distinct author and reviewer")
