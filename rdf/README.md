# RDF stack — Animal donation ontology & triples

RDF / SPARQL implementation of the HL7/FHIR-inspired veterinary model. Samples use **RDFLib** (no server required). Production targets: Apache Jena Fuseki, Ontotext GraphDB, or similar.

## Contents

- [`ontology/`](ontology/) — `pawchain-vet.ttl` vocabulary + seed triples
- [`sparql/`](sparql/) — location, lineage, compatible-donor queries
- [`docs/`](docs/) — architecture, ingestion, retrieval
- [`tracking/`](tracking/) — Python ingest / retrieve / LLM samples

## Run (offline)

```bash
cd tracking
pip install -r requirements.txt
python ingest.py
python retrieve.py BU-1001
python llm_query.py "Where is blood unit BU-1001?"
python llm_query.py "Where is organ OG-44?"
```
