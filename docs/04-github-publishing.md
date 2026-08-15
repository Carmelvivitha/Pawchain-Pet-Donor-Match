# 04 — GitHub Publishing

This folder is structured as a **standalone repository root**.

## Suggested remote name

`pawchain-animal-donation-kg`

## Suggested topics

`knowledge-graph` · `neo4j` · `rdf` · `sparql` · `fhir` · `veterinary` · `organ-donation` · `blood-donation` · `hl7`

## Publish steps

1. Create an empty GitHub repository (no README if this folder already has one).
2. From this directory:

```bash
git init
git add .
git commit -m "Initial PawChain animal donation knowledge graph"
git branch -M main
git remote add origin https://github.com/<org>/pawchain-animal-donation-kg.git
git push -u origin main
```

3. Enable the Security policy (this repo’s `SECURITY.md`).
4. Tag ontology releases: `git tag ontology-v0.1.0 && git push --tags`.

## While nested under PawChain

Until you split repos, keep developing here under `code_pawchain_version_1_dec_2025/knowledge-graph/`. When ready, move or subtree-split this directory to its own remote—no internal redesign required.

## Do not publish

- `.env` files
- Real clinic data
- Private keys or Neo4j production passwords
