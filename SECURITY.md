# Security

## Data rules

This knowledge graph is designed for **operational tracking** of animal biological products (blood, organs, tissues).

Do **not** store in the public graph or sample commits:

- Owner phone numbers or home addresses
- Raw DNA sequences or full lab reports
- Unredacted clinical notes

Store only identifiers, product status, site location, and optional attestation / chain hashes.

## Reporting

If you discover a vulnerability in sample code or a design that would leak PII when deployed:

1. Do not open a public GitHub issue with exploit details.
2. Contact the maintainers privately (repository Security tab or email listed on the GitHub org when published).

## LLM surface

Public question APIs must use allowlisted read-only tools. Never expose database write credentials to the LLM tool layer.
