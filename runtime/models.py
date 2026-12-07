"""Shared runtime value objects used by the worker engine and handlers."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkerOutput:
    content: str
    provenance: tuple[str, ...]
