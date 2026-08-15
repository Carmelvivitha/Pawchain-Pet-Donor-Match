MERGE (org:VeterinaryOrganization {clinicId: 'ORG-C1'})
SET org.name = 'Metro Vet ER', org.city = 'Austin';

MERGE (site:Site {siteId: 'SITE-C1'})
SET site.name = 'Metro Vet ER Storage', site.city = 'Austin';

MERGE (org)-[:OPERATES]->(site);

MERGE (pet:AnimalPatient {petId: 'PET-101'})
SET pet.species = 'Dog', pet.bloodType = 'DEA 1.1+', pet.available = true;

MERGE (org)-[:REGISTERS]->(pet);

MERGE (p:BiologicalProduct {productId: 'BU-1001'})
SET p.kind = 'BloodUnit',
    p.status = 'available',
    p.bloodType = 'DEA 1.1+',
    p.species = 'Dog',
    p.volumeMl = 450,
    p.attestationHash = '0xabc123';

MERGE (p)-[:LOCATED_AT]->(site);

MERGE (e:ProvenanceEvent {eventId: 'ev-002'})
SET e.status = 'available', e.timestamp = datetime('2026-08-01T14:22:00Z');

MERGE (p)-[:HAS_EVENT]->(e);
