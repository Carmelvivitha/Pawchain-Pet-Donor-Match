# Neo4j retrieval

## Product location (“where is this blood/organ?”)

```cypher
MATCH (p:BiologicalProduct {productId: $productId})-[:LOCATED_AT]->(s:Site)
OPTIONAL MATCH (p)-[:HAS_EVENT]->(e:ProvenanceEvent)
RETURN p.productId AS productId,
       p.kind AS kind,
       p.status AS status,
       s.name AS siteName,
       s.city AS city,
       e.timestamp AS eventTime,
       e.status AS eventStatus
ORDER BY e.timestamp DESC
```

## Product lineage

```cypher
MATCH (p:BiologicalProduct {productId: $productId})
OPTIONAL MATCH (proc:DonationProcedure)-[:PRODUCES]->(p)
OPTIONAL MATCH (donor:AnimalPatient)-[:DONOR_IN]->(proc)
OPTIONAL MATCH (p)-[:HAS_EVENT]->(e:ProvenanceEvent)
OPTIONAL MATCH (p)-[:APPLIED_TO]->(recipient:AnimalPatient)
RETURN p, proc, donor, recipient, collect(e) AS events
```

## Compatible donors

```cypher
MATCH (a:AnimalPatient)
WHERE a.species = $species
  AND a.bloodType = $bloodType
  AND a.available = true
OPTIONAL MATCH (org:VeterinaryOrganization)-[:REGISTERS]->(a)
WHERE org.city = $city OR $city IS NULL
RETURN a.petId AS petId, a.bloodType AS bloodType, org.name AS clinic
```
