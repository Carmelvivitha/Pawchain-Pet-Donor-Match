# Contributing

Thanks for helping improve the PawChain Animal Donation Knowledge Graph.

## Principles

1. Keep the public graph free of owner phone numbers, addresses, and raw DNA.
2. Extend the HL7/FHIR-inspired model in `docs/01-hl7-veterinary-framework.md` and `rdf/ontology/pawchain-vet.ttl` together—do not invent Neo4j-only concepts without an RDF counterpart (or document why).
3. Use synthetic data only in samples committed to `main`.
4. LLM access must stay on **allowlisted read tools**—no free-form write Cypher/SPARQL from the public chat path.

## How to add a new event type

1. Add an example to `shared/sample_events.json`.
2. Update `neo4j/tracking/ingest.py` and `rdf/tracking/ingest.py`.
3. Document retrieval in both stacks’ `docs/03-retrieval.md`.
4. Add or update an allowlisted tool if the public should ask about it.

## How to extend the ontology

1. Update `rdf/ontology/pawchain-vet.ttl`.
2. Mirror labels/properties in `neo4j/schema/`.
3. Bump notes in `docs/01-hl7-veterinary-framework.md`.
4. Tag releases as `ontology-vX.Y.Z` when publishing.

## Code style

- Python 3.10+ for tracking samples
- Prefer clear function names matching tool allowlist (`get_product_location`, etc.)
