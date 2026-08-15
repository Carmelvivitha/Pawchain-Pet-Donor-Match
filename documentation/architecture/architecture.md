# PawChain Knowledge Graph — Architecture

**Document type:** System architecture  
**Scope:** Animal organ and blood donation tracking knowledge graph  
**Stacks:** Neo4j (property graph) + RDF/SPARQL (triples)  
**Clinical framework:** HL7/FHIR-inspired veterinary resource model  
**Version:** 0.1.0

---

## 1. Purpose

PawChain Knowledge Graph is the operational “brain” for tracking animal **blood units**, **organs**, and **tissues** across veterinary clinics, blood banks, equine centers, and zoo/wildlife hospitals.

It answers grounded questions such as:

- Where is blood unit BU-1001?
- Where is organ graft OG-44?
- What is the lineage (donor → procedure → product → site)?
- Which compatible donors are available in a city?

Blockchain attestations (hashes) may anchor integrity. The knowledge graph holds **location, status, and provenance** for day-to-day tracking. Owner phone numbers and raw DNA are **not** stored in the public graph.

---

## 2. High-level architecture

```
                    +---------------------------+
                    |  Clinic / Zoo / Lab Apps  |
                    +-------------+-------------+
                                  |
                                  v
                    +---------------------------+
                    |  Canonical Event Stream   |
                    |  (JSON / Excel-derived)   |
                    +------+-------------+------+
                           |             |
              +------------v--+     +----v-------------+
              | Neo4j Ingest  |     | RDF Ingest       |
              | (Cypher MERGE)|     | (RDFLib triples) |
              +--------+------+     +--------+---------+
                       |                     |
                       v                     v
              +--------+------+     +--------+---------+
              | Neo4j Graph   |     | RDF Store / TTL  |
              | (ops paths)   |     | (ontology+data)  |
              +--------+------+     +--------+---------+
                       |                     |
                       +----------+----------+
                                  |
                                  v
                    +---------------------------+
                    | Allowlisted Query Tools   |
                    | location / lineage /      |
                    | compatible donors         |
                    +-------------+-------------+
                                  |
                                  v
                    +---------------------------+
                    | LLM Public Q&A Gateway    |
                    | (safety filter + tools)   |
                    +---------------------------+
```

---

## 3. Dual-store design

| Concern | Neo4j | RDF |
|---------|-------|-----|
| Model | Labeled property graph | Subject-predicate-object triples |
| Query language | Cypher | SPARQL |
| Best for | Clinic ops, path traversal, app backends | Ontology publishing, interoperability, federation |
| Sample runtime | Neo4j server + Python driver | RDFLib file store (Fuseki/GraphDB in production) |
| Schema artifacts | `neo4j/schema/*.cypher` | `rdf/ontology/pawchain-vet.ttl` |

**Rule:** Every Neo4j label maps to an RDF class. Public tool names are identical on both stacks.

---

## 4. HL7/FHIR-inspired domain model

| FHIR-inspired concept | PawChain type | Role |
|-----------------------|---------------|------|
| Patient (animal) | AnimalPatient | Donor or recipient |
| Organization | VeterinaryOrganization | Clinic, blood bank, zoo hospital |
| Location | Site | Storage, OR, fridge |
| BiologicallyDerivedProduct | BiologicalProduct | BloodUnit / Organ / Tissue |
| Procedure | DonationProcedure | Collection / transplant / transfusion |
| ServiceRequest | DonationRequest | Urgent need |
| Provenance | ProvenanceEvent | Status history |
| Consent | ConsentAssertion | Consent id/hash only |
| Specimen | Specimen | Typing/DNA reference hash only |

### Product kinds

- **BloodUnit** — companion, equine, zoo species blood/plasma
- **Organ** — kidney, cornea, etc.
- **Tissue** — tendon, skin graft, etc.

### Status lifecycle

collected → available → in_transit → (transfused | transplanted)  
or → expired | discarded

Every transition emits a ProvenanceEvent.

---

## 5. Logical graph relationships

```
VeterinaryOrganization --OPERATES--> Site
VeterinaryOrganization --REGISTERS--> AnimalPatient
AnimalPatient --DONOR_IN--> DonationProcedure
DonationProcedure --PRODUCES--> BiologicalProduct
BiologicalProduct --LOCATED_AT--> Site
BiologicalProduct --HAS_EVENT--> ProvenanceEvent
DonationRequest --FOR_PATIENT--> AnimalPatient
DonationProcedure --FULFILLS--> DonationRequest
BiologicalProduct --APPLIED_TO--> AnimalPatient
```

---

## 6. Privacy and trust boundary

**In public KG:** animal/business ids, species, breed, blood type, product status, site/city, attestationHash, chainTxHash  

**Out of public KG:** owner phone/email/address, raw DNA, full clinical notes  

Off-chain clinical systems hold PII; the graph may store only hashes for consent/specimen.

---

## 7. Repository layout (architecture view)

```
knowledge-graph/
  documentation/          <- this pack (MD + PDF)
  docs/                   <- HL7, dual-stack, LLM, GitHub guides
  shared/                 <- Excel + sample_events.json + FHIR-like JSON
  neo4j/                  <- schema + tracking (ingest/retrieve/llm)
  rdf/                    <- ontology + SPARQL + tracking
  tests/                  <- automated RDF pipeline tests
  logo/
```

---

## 8. Non-goals (current version)

- Full HL7 v2 MLLP or production FHIR server
- Live Neo4j Aura / Fuseki hosting in-repo
- Automatic sync service Neo4j ↔ RDF (both ingest the same events)
- Next.js UI wiring

---

## 9. Related documents

- Data Flow PDF/MD in `documentation/data-flow/`
- `docs/01-hl7-veterinary-framework.md`
- `docs/03-llm-access.md`
- `startup-plan/` (business model) in the parent PawChain app
