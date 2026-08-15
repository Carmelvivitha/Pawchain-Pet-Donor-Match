# 03 — LLM Access (Public Q&A)

Enable questions like **“Where is this blood?”** or **“Where is organ OG-44?”** without letting the model rewrite the database.

```mermaid
flowchart TB
  user[PublicQuestion] --> api[AskAPI]
  api --> guard[SafetyFilter]
  guard --> router[StoreRouter]
  router --> neoTools[Neo4jAllowlistedTools]
  router --> rdfTools[SPARQLAllowlistedTools]
  neoTools --> answer[GroundedAnswer]
  rdfTools --> answer
  answer --> user
```

## Allowlisted tools (both stacks)

| Tool | Args | Returns |
|------|------|---------|
| `get_product_location` | `productId` | kind, status, site name, city, last event time |
| `get_product_lineage` | `productId` | donor pet id, procedure, events, recipient if any |
| `find_compatible_donors` | `species`, `bloodType`, `city` | list of available AnimalPatient ids |

## Safety filter

Refuse or redact if the user asks for:

- Owner phone, email, address
- Raw DNA / full lab report
- Anything requiring write access

## Answer style

Grounded, short, cite identifiers:

> Blood unit **BU-1001** (`BloodUnit`) is **available** at **Metro Vet ER** (Austin). Last update: 2026-08-01T14:22:00Z.

## Implementations

- Neo4j: [`../neo4j/tracking/llm_query.py`](../neo4j/tracking/llm_query.py)
- RDF: [`../rdf/tracking/llm_query.py`](../rdf/tracking/llm_query.py)

Both include a **rule-based offline fallback** so demos work without an API key. Optional OpenAI-compatible routing can be added via env vars later.
