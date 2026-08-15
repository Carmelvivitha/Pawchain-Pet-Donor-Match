# Neo4j stack — Animal donation tracking

Property-graph implementation of the HL7/FHIR-inspired veterinary model.

## Contents

- [`schema/`](schema/) — constraints, indexes, seed Cypher
- [`docs/`](docs/) — architecture, ingestion, retrieval
- [`tracking/`](tracking/) — Python ingest / retrieve / LLM query samples

## Run (with Neo4j)

```bash
cd tracking
pip install -r requirements.txt
cp config.example.env .env
# Start Neo4j locally, then:
python ingest.py
python retrieve.py BU-1001
python llm_query.py "Where is blood unit BU-1001?"
```

Without Neo4j, use the sibling [`../rdf/`](../rdf/) stack for an offline demo.
