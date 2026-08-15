# PawChain Knowledge Graph — Data Flow

**Document type:** Data flow and ingestion/retrieval design  
**Scope:** Event → graph → query → LLM answer  
**Primary question:** “Where is this blood / organ?”  
**Version:** 0.1.0

---

## 1. End-to-end data flow

```
[1] Capture          Clinic / zoo / lab records donation or status change
        |
        v
[2] Normalize        Map to FHIR-like resource fields + tracking event JSON
        |
        v
[3] Stage            shared/sample_events.json  (or Excel workbook export)
        |
        +-------------------+-------------------+
        |                                       |
        v                                       v
[4a] Neo4j ingest                      [4b] RDF ingest
     Cypher MERGE                           Turtle triples
        |                                       |
        v                                       v
[5a] Neo4j graph                       [5b] RDF store (store.ttl / Fuseki)
        |                                       |
        +-------------------+-------------------+
                            |
                            v
[6] Allowlisted tools
    get_product_location(productId)
    get_product_lineage(productId)
    find_compatible_donors(species, bloodType, city)
                            |
                            v
[7] LLM gateway + safety filter
                            |
                            v
[8] Grounded answer to public / clinic user
```

---

## 2. Source data assets

| Asset | Path | Role |
|-------|------|------|
| Detailed Excel workbook | `shared/pawchain_sample_data_detailed.xlsx` | Human-editable multi-sheet sample universe |
| Event feed | `shared/sample_events.json` | Machine ingestion stream |
| Generator | `shared/generate_sample_workbook.py` | Rebuilds Excel + JSON together |
| FHIR-like examples | `shared/fhir-like/*.json` | HL7-shaped resource samples |

### Excel sheets (data domains)

1. Clinics / sites  
2. Animals / donors (companion, equine, zoo, wildlife, exotics)  
3. Biological products (blood, organ, tissue)  
4. Donation requests  
5. Tracking events (full chronology)  
6. Blood type legend  
7. Product status legend  
8. Data dictionary  

---

## 3. Event types (ingestion contract)

| type | Meaning | Key fields |
|------|---------|------------|
| donor_registered | Animal enrolled as donor | petId, species, breed, bloodType, clinicId, siteId, available |
| product_collected | Blood/organ/tissue created | productId, kind, donorPetId, procedureId, status=collected |
| product_status | Location/status update | productId, status, siteId, clinicId |
| request_created | Urgent need posted | requestId, recipientPetId, species, bloodType, urgency |

Events are processed in **timestamp order**. Writes are **idempotent** by business id / eventId.

---

## 4. Ingestion flow (detail)

### 4.1 Neo4j

1. Apply constraints and indexes (`schema/constraints.cypher`, `indexes.cypher`).
2. For each event, MERGE organization, site, patient, product nodes.
3. On status change: replace LOCATED_AT, append ProvenanceEvent.
4. On collection: link AnimalPatient → DonationProcedure → BiologicalProduct.

Runner: `neo4j/tracking/ingest.py`  
Requires: Neo4j at bolt://localhost:7687 (or configured URI).

### 4.2 RDF

1. Load ontology `rdf/ontology/pawchain-vet.ttl`.
2. For each event, set/replace triples under `https://pawchain.example/id/{id}`.
3. Serialize instance graph to `rdf/tracking/store.ttl`.

Runner: `rdf/tracking/ingest.py`  
Works offline with RDFLib (no server required for demos).

---

## 5. Retrieval flow (detail)

### 5.1 Product location (“where is this blood?”)

**Inputs:** productId (e.g., BU-1001, OG-44, BU-4001)  

**Outputs:** kind, status, siteName, city, lastEventTime  

**Neo4j:** MATCH BiologicalProduct-LOCATED_AT->Site, optional HAS_EVENT  
**RDF:** SPARQL on pc:locatedAt + optional provenance timestamps  

### 5.2 Product lineage

**Outputs:** donorPetId, procedureId, status history, recipient if applied  

### 5.3 Compatible donors

**Inputs:** species, bloodType, optional city  
**Outputs:** available AnimalPatient ids + clinic  

---

## 6. LLM access flow

```
User question
    -> Safety filter (block phone/email/address/DNA requests)
    -> Intent parse (where / lineage / compatible)
    -> Extract productId (BU-*, OG-*, TU-*)
    -> Call allowlisted tool ONLY
    -> Format grounded natural-language answer
```

Implementations:

- `neo4j/tracking/llm_query.py`
- `rdf/tracking/llm_query.py`

Example answers:

- Blood unit BU-1001 is available at Metro Vet ER (Austin).
- Blood unit BU-4001 is available at Pacific Zoo Veterinary Hospital (San Diego).

The model must **not** run free-form write Cypher/SPARQL.

---

## 7. Cross-stack consistency

Both stacks ingest the **same** `sample_events.json`.

| Check | Expectation |
|-------|-------------|
| Same productId | Same status and city after ingest |
| Tool names | Identical across Neo4j and RDF |
| Ontology labels | Match Neo4j node labels |
| PII | Absent from both public stores |

Automated coverage today: RDF pipeline tests in `tests/test_rdf_pipeline.py` (ingest, retrieve, LLM).

---

## 8. Operational sequence (demo)

```bash
# 1) (Re)build sample Excel + events
cd shared
python generate_sample_workbook.py

# 2) RDF ingest + ask
cd ../rdf/tracking
pip install -r requirements.txt
python ingest.py
python retrieve.py BU-1001
python llm_query.py "Where is blood unit BU-4004?"

# 3) Automated tests
cd ../..
python -m pytest tests -q
```

---

## 9. Failure and edge cases

| Case | Behavior |
|------|----------|
| Unknown productId | Tool returns not found; LLM says no location |
| Neo4j down | Neo4j LLM path reports unavailable; use RDF offline |
| PII question | Safety filter refuses |
| Duplicate eventId | Idempotent upsert / MERGE |
| Status without prior collect | Upsert still creates product node/triples |

---

## 10. Related documents

- Architecture PDF/MD in `documentation/architecture/`
- `docs/02-overview-dual-stack.md`
- `docs/03-llm-access.md`
- `shared/README.md`
