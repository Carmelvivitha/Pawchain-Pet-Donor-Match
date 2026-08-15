# Neo4j ingestion

## Source

Canonical stream: [`../../shared/sample_events.json`](../../shared/sample_events.json)

## Pipeline

1. Load events in timestamp order.
2. `MERGE` organizations, sites, patients, products by business id.
3. On `product_collected` / `product_status`, update `BiologicalProduct.status` and `LOCATED_AT`, append `ProvenanceEvent`.
4. Keep writes idempotent via `eventId` uniqueness.

## Runner

```bash
cd ../tracking
python ingest.py
```

Requires `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD` (see `config.example.env`).
