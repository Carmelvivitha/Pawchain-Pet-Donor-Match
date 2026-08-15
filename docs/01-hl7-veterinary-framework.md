# 01 — HL7 / FHIR-Inspired Veterinary Framework

This knowledge graph’s “brain” follows an **HL7 FHIR-like resource model** adapted for **animal organ and blood donation tracking**. It is not a certified FHIR server and not a human EHR; it reuses the *framework* (resources, identifiers, provenance, status lifecycle) so veterinary systems can map cleanly later.

## Design goals

1. Track **BiologicalProduct** lifecycles (blood units, organs, tissues).
2. Preserve **provenance** of every status change.
3. Keep **public graph safe** (no phone, address, or raw DNA).
4. Align Neo4j labels and RDF classes to the same resource names.

## Resource map

| FHIR-inspired idea | PawChain type | Meaning |
|--------------------|---------------|---------|
| Patient (animal) | `AnimalPatient` | Donor or recipient pet |
| Organization | `VeterinaryOrganization` | Clinic, blood bank, transplant center |
| Practitioner | `Practitioner` | Vet / tech (id only in public graph) |
| Specimen | `Specimen` | Typing / DNA sample reference (hash only) |
| BiologicallyDerivedProduct | `BiologicalProduct` | Blood unit, organ, or tissue |
| Procedure | `DonationProcedure` | Collection, transfusion, transplant |
| ServiceRequest | `DonationRequest` | Urgent need for blood or organ |
| Consent | `ConsentAssertion` | Consent id / hash reference |
| Provenance | `ProvenanceEvent` | Who/what changed status; optional chain tx |
| Location | `Site` | Clinic, storage fridge, OR |

## BiologicalProduct kinds

| `kind` | Examples | Terminal success status |
|--------|----------|-------------------------|
| `BloodUnit` | DEA 1.1+, Type A | `transfused` |
| `Organ` | kidney, liver, cornea (species-specific) | `transplanted` |
| `Tissue` | reserved | `transplanted` |

## Status lifecycle

`collected` → `available` → `in_transit` → (`transfused` | `transplanted`)  
or → `expired` | `discarded`

Every transition should emit a `ProvenanceEvent`.

## Identifiers

Use business identifiers in HL7 style:

- `urn:pawchain:pet:{petId}`
- `urn:pawchain:unit:{productId}`
- `urn:pawchain:org:{clinicId}`
- `urn:pawchain:proc:{procedureId}`

Optional: `attestationHash`, `chainTxHash` for blockchain proof without putting clinical text on-chain.

## What never goes in the public KG

- Owner phone / email / home address
- Full DNA sequences or lab PDFs
- Unredacted clinical narratives

Those stay in an off-chain clinical system; the graph may store only a consent or specimen **hash**.

## Encoding

- Narrative + mapping: this document
- Formal ontology: [`../rdf/ontology/pawchain-vet.ttl`](../rdf/ontology/pawchain-vet.ttl)
- Example FHIR-like JSON: [`../shared/fhir-like/`](../shared/fhir-like/)
- Neo4j mirror: [`../neo4j/schema/`](../neo4j/schema/)
