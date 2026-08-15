# PawChain Animal Donation Knowledge Graph

GitHub-ready knowledge graph for an **Animal Organ Donation Tracking System**—blood units, organs, and tissues—with a dual-store brain:

| Stack | Model | Query | Folder |
|-------|--------|-------|--------|
| **Neo4j** | Property graph | Cypher | [`neo4j/`](neo4j/) |
| **RDF** | Triples + ontology | SPARQL | [`rdf/`](rdf/) |

The shared “brain” follows an **HL7/FHIR-inspired veterinary framework** (resources, identifiers, provenance, product lifecycle)—adapted for pets, not a human EHR clone.

![PawChain KG logo](logo/pawchain-kg-logo.svg)

## Why this exists

Clinics and the public need grounded answers to questions like:

- “Where is blood unit BU-1001?”
- “Where is organ graft OG-44?”
- “What is the lineage of this product?”

Blockchain attestations stay as hashes; **operational location and lineage live in the knowledge graph**. PII and raw DNA stay off the public graph.

## Quick start

```bash
# Neo4j samples (needs a running Neo4j + neo4j Python driver)
cd neo4j/tracking
pip install -r requirements.txt
# copy config.example.env → .env and set NEO4J_*

# RDF samples (RDFLib, no server required for demo)
cd rdf/tracking
pip install -r requirements.txt
python ingest.py
python llm_query.py "Where is blood unit BU-1001?"
python llm_query.py "Where is blood unit BU-4001?"
```

### Sample data

Very detailed multi-species workbook (dogs, cats, horses, zoo/wildlife) plus generated event feed:

- [`shared/pawchain_sample_data_detailed.xlsx`](shared/pawchain_sample_data_detailed.xlsx)
- [`shared/sample_events.json`](shared/sample_events.json) (regenerate with `python shared/generate_sample_workbook.py`)

### Tests

```bash
pip install rdflib pytest openpyxl
python -m pytest tests -q
```

RDF ingest/retrieve/LLM path is covered by automated tests. Neo4j requires a local server on `bolt://localhost:7687` (not running in default CI).

## Repository layout

```
knowledge-graph/          ← publish this folder as its own GitHub repo
├── docs/                 HL7 framework, dual-stack overview, LLM access, GitHub guide
├── shared/               Sample events + FHIR-like JSON examples
├── neo4j/                Property graph schema + tracking code
├── rdf/                  Ontology (Turtle) + SPARQL + tracking code
└── logo/
```

## Docs

- [HL7 veterinary framework](docs/01-hl7-veterinary-framework.md)
- [Dual-stack overview](docs/02-overview-dual-stack.md)
- [LLM access](docs/03-llm-access.md)
- [GitHub publishing](docs/04-github-publishing.md)
- **Architecture & data-flow (MD + PDF):** [`documentation/`](documentation/)
  - [`documentation/architecture/architecture.pdf`](documentation/architecture/architecture.pdf)
  - [`documentation/data-flow/data-flow.pdf`](documentation/data-flow/data-flow.pdf)

## Related

Built alongside the PawChain demo app and [`../startup-plan/`](../startup-plan/). Designed to be split into a standalone repo—see publishing guide.

## License

MIT — see [LICENSE](LICENSE).
