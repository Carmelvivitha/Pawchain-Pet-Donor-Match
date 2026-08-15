# Neo4j architecture

Maps HL7-inspired resources to labeled property graph nodes and relationships.

## Node labels

| Label | Key props |
|-------|-----------|
| `AnimalPatient` | `petId`, `species`, `bloodType`, `available` |
| `VeterinaryOrganization` | `clinicId`, `name`, `city` |
| `Site` | `siteId`, `name`, `city` |
| `BiologicalProduct` | `productId`, `kind`, `status`, `bloodType`, `organType`, `species` |
| `DonationProcedure` | `procedureId`, `timestamp` |
| `DonationRequest` | `requestId`, `urgency`, `bloodType`, `species` |
| `ProvenanceEvent` | `eventId`, `status`, `timestamp`, `note` |

## Relationships

- `(:VeterinaryOrganization)-[:OPERATES]->(:Site)`
- `(:VeterinaryOrganization)-[:REGISTERS]->(:AnimalPatient)`
- `(:AnimalPatient)-[:DONOR_IN]->(:DonationProcedure)`
- `(:DonationProcedure)-[:PRODUCES]->(:BiologicalProduct)`
- `(:BiologicalProduct)-[:LOCATED_AT]->(:Site)`
- `(:BiologicalProduct)-[:HAS_EVENT]->(:ProvenanceEvent)`
- `(:DonationRequest)-[:FOR_PATIENT]->(:AnimalPatient)`
- `(:DonationProcedure)-[:FULFILLS]->(:DonationRequest)`
- `(:BiologicalProduct)-[:APPLIED_TO]->(:AnimalPatient)` (transfused / transplanted)

## Privacy

No owner phone or DNA properties on these nodes.
