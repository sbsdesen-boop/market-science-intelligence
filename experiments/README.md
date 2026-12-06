# Experiment Registry

Each experiment receives an `EXP-...` ID and links to one registered hypothesis. Use `schemas/experiment.schema.json`.

Record data provenance, retrieval timestamps, sample construction, exclusions, code version, leakage controls, baselines, metrics, uncertainty, limitations, and an independent reviewer.

A completed experiment can be negative or inconclusive. Do not delete failed experiments. If data or code changes materially, create a new experiment record rather than silently overwriting the old result.
