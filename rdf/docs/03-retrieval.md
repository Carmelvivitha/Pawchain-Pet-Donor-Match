# RDF retrieval

Prepared queries live in [`../sparql/`](../sparql/).

Python helpers in `tracking/retrieve.py` bind product ids and run SPARQL via RDFLib.

## “Where is this blood/organ?”

Use `product-location.rq` (or `get_product_location` in code) with `productId` such as `BU-1001` or `OG-44`.

## Lineage

`product-lineage.rq` returns donor pet, procedure, and provenance events.

## Compatible donors

`compatible-donors.rq` filters `AnimalPatient` by species, blood type, availability, and optional city.
