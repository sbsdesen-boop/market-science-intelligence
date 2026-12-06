# MSI Research Architecture

## Research domains
1. Scientific intelligence
2. People and thinkers intelligence
3. Human performance and decision science
4. Social intelligence
5. News and event intelligence
6. Public social-media intelligence
7. Multi-asset market intelligence
8. Validation and experimentation
9. Advisory intelligence

## Logical components and agents
- **Research Orchestrator:** prioritizes work, tracks dependencies, routes tasks and assembles outputs. It cannot approve its own empirical conclusions.
- **Knowledge Agent:** maintains source metadata, permitted passages, concepts, references, provenance and cross-links.
- **Science Agent:** extracts testable concepts, maps mechanisms and proposes operational definitions.
- **People & Thinkers Agent:** prepares sourced biographies, decision timelines and method case studies.
- **Social Intelligence Agent:** studies public attention, narratives, communities and aggregate collective behavior within platform and privacy rules.
- **News & Event Agent:** records public events, announcements, macro/geopolitical timelines and source quality.
- **Market Agent:** analyzes authorized market data with explicit universe, venue, instrument, quote currency and timeframe.
- **Validation Agent:** independently reviews hypotheses, data, methods and robustness; it must not be the sole author and reviewer of a hypothesis.
- **Advisor Agent:** summarizes reviewed evidence into scenarios, opportunities, risks and uncertainty without execution authority.
- **Evidence & Knowledge Engine:** shared infrastructure for source registry, passage references, experiment records and later semantic/graph retrieval. It is not an independent evidence-certification agent.

## Operating loop
Question → task decomposition → source discovery → source/rights review → hypothesis → operational definitions → data validation → analysis → independent validation → advisory synthesis → report → archive/index update.

## Initial implementation principle
Start with versioned Markdown, JSON and reproducible scripts. Add databases, vector search, graph storage, queues and dashboards only when a demonstrated workflow needs them. GitHub is for code, documentation, schemas and small metadata—not unrestricted storage of large raw datasets or copyrighted full texts.

## Runtime status
The components above are logical roles and design contracts. A production multi-agent runtime is not established by this repository. It requires a separately deployed orchestrator, task queue, workers, persistent state, approved connectors, observability, retry handling and human approval checkpoints. See agents/README.md and docs/AGENT_DEPLOYMENT_PLAN.md.

## Human approval gates
Human approval is required for paid data access, credentials and permission changes, uncertain/restricted content rights, deletion or overwriting of source data, external publication, production infrastructure changes and any future real-money trading (outside MSI scope).
