# RDF architecture

Triples encode the same HL7-inspired resources as Neo4j, using namespace:

`https://pawchain.example/ontology#` (prefix `pc:`)

Instance IRIs: `https://pawchain.example/id/{businessId}`

## Example

```turtle
id:BU-1001 a pc:BiologicalProduct , pc:BloodUnit ;
  pc:productId "BU-1001" ;
  pc:status "available" ;
  pc:locatedAt id:SITE-C1 .
```

## Production stores

Load `ontology/pawchain-vet.ttl` plus instance graph into Fuseki or GraphDB; expose SPARQL endpoint for allowlisted tools only.
