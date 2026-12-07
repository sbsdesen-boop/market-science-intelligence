"""Role routing and permission boundaries for the first MSI pilot."""
from dataclasses import dataclass

@dataclass(frozen=True)
class RoleContract:
    role: str
    may_execute: tuple[str, ...]
    may_review: tuple[str, ...]
    prohibited: tuple[str, ...]

ROLE_CONTRACTS = {
    "knowledge": RoleContract(
        "knowledge",
        ("SOURCE_METADATA_REVIEW", "PROVENANCE_REGISTER", "SCHEMA_LEDGER_AUDIT", "KNOWLEDGE_LIBRARY_RETRIEVAL"),
        (),
        ("DATA_COLLECTION", "PAID_ACCESS", "SOURCE_TERMS_APPROVAL", "TRADE_EXECUTION"),
    ),
    "market": RoleContract(
        "market",
        ("MARKET_DATA_CONTRACT_REVIEW", "OHLCV_COVERAGE_ASSESSMENT"),
        (),
        ("BULK_DOWNLOAD", "PAID_ACCESS", "TRADE_EXECUTION", "SELF_VALIDATION"),
    ),
    "validation": RoleContract(
        "validation",
        ("INDEPENDENT_REVIEW", "EVIDENCE_AUDIT"),
        (),
        ("REVIEW_OWN_OUTPUT", "WAIVE_HUMAN_GATE", "TRADE_EXECUTION"),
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
