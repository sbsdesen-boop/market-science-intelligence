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

## Logical components
- **Research Orchestrator:** prioritizes work, tracks dependencies, and routes tasks.
- **Knowledge Agent:** maintains source metadata, concepts, references, and cross-links.
- **Science Agent:** extracts testable concepts and proposes operational definitions.
- **People & Thinkers Agent:** prepares evidence-based biographies and method case studies.
- **Social & News Agent:** records public events, narratives, timestamps, and source quality.
- **Market Agent:** analyzes market data with explicit universe, venue, instrument, and timeframe.
- **Validation Agent:** independently reviews hypotheses, data, methods, and robustness.
- **Advisor Agent:** summarizes scenarios, opportunities, risks, and uncertainty without execution authority.
- **Evidence & Knowledge Engine:** source registry, passage references, experiment records, and later semantic/graph retrieval.

## Operating loop
Question → source discovery → source review → hypothesis → operational definitions → data validation → analysis → independent validation → report → archive/index update.

## Initial implementation principle
Start with versioned Markdown, JSON, and reproducible scripts. Add databases, vector search, graph storage, queues, and dashboards only when a demonstrated workflow needs them. GitHub is for code, documentation, schemas, and small metadata—not unrestricted storage of large raw datasets or copyrighted full texts.

## Human approval gates
Human approval is required for paid data access, credentials and permission changes, uncertain/restricted content rights, deletion or overwriting of source data, external publication, and any future real-money trading (outside MSI v1).
