"""Offline operator entry point for consuming an externally signed human review.

The CLI never reads or handles a private key. The detached Ed25519 envelope is
created by the authorized reviewer in their own key-custody environment.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from runtime.review_signatures import load_trusted_registry
from runtime.task_queue import connect, finalize_signed_review


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Finalize an MSI task using an externally signed Ed25519 review."
    )
    parser.add_argument("--database", required=True, help="Path to MSI SQLite database")
    parser.add_argument(
        "--registry",
        default="config/trusted-review-keys.json",
        help="Trusted public-key registry JSON (default: config/trusted-review-keys.json)",
    )
    parser.add_argument("--envelope", required=True, help="Externally signed review envelope JSON")
    parser.add_argument("--review-task-id", required=True)
    parser.add_argument("--target-task-id", required=True)
    parser.add_argument("--target-artifact-id", required=True)
    parser.add_argument("--review-artifact-id", required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    db = None
    try:
        registry = load_trusted_registry(args.registry)
        envelope = json.loads(Path(args.envelope).read_text(encoding="utf-8"))
        db = connect(args.database)
        result = finalize_signed_review(
            db,
            args.review_task_id,
            args.target_task_id,
            args.target_artifact_id,
            args.review_artifact_id,
            envelope,
            registry,
        )
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except Exception as exc:
        print(
            json.dumps(
                {"finalized": False, "error_type": type(exc).__name__, "error": str(exc)},
                indent=2,
                sort_keys=True,
            ),
            file=sys.stderr,
        )
        return 2
    finally:
        if db is not None:
            db.close()


if __name__ == "__main__":
    raise SystemExit(main())
