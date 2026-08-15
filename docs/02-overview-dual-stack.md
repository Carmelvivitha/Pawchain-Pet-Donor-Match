# 02 — Dual-Stack Overview

PawChain uses **two graph representations of the same domain**.

```mermaid
flowchart TB
  events[shared_sample_events]
  events --> neoIngest[neo4j_ingest]
  events --> rdfIngest[rdf_ingest]
  neoIngest --> neo4j[(Neo4j)]
  rdfIngest --> rdf[(RDF_store)]
  neo4j --> neoTools[Cypher_tools]
  rdf --> rdfTools[SPARQL_tools]
  neoTools --> llm[LLM_Q_and_A]
  rdfTools --> llm
```

## When to use which

| Need | Prefer |
|------|--------|
| Clinic ops, fast path traversal, app backends | **Neo4j** |
| Published ontology, cross-org exchange, SPARQL federation | **RDF** |
| “Where is this blood/organ?” demo without a server | **RDF** (RDFLib file) |
| Production path queries at scale | **Neo4j** |

## Shared inputs

- [`../shared/sample_events.json`](../shared/sample_events.json) — canonical event stream
- [`../shared/fhir-like/`](../shared/fhir-like/) — HL7-shaped example resources

## Mapping rule

Every Neo4j label should have a corresponding RDF class in `pawchain-vet.ttl`. Every public retrieval tool name is identical across stacks (`get_product_location`, `get_product_lineage`, `find_compatible_donors`).
