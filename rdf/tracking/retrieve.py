"""Allowlisted SPARQL retrieval against local store.ttl."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Optional

from rdflib import Graph

STORE_PATH = Path(__file__).resolve().parent / "store.ttl"
SEED_PATH = Path(__file__).resolve().parents[1] / "ontology" / "seed-example.ttl"
ONTOLOGY_PATH = Path(__file__).resolve().parents[1] / "ontology" / "pawchain-vet.ttl"


def load_graph() -> Graph:
    g = Graph()
    g.parse(ONTOLOGY_PATH, format="turtle")
    if STORE_PATH.exists():
        g.parse(STORE_PATH, format="turtle")
    else:
        g.parse(SEED_PATH, format="turtle")
    return g


def get_product_location(product_id: str) -> Optional[dict[str, Any]]:
    pid = product_id.replace('"', "")
    q = f"""
    PREFIX pc: <https://pawchain.example/ontology#>
    SELECT ?productId ?kind ?status ?siteName ?city ?eventTime WHERE {{
      VALUES ?productId {{ "{pid}" }}
      ?product a pc:BiologicalProduct ;
               pc:productId ?productId ;
               pc:kind ?kind ;
               pc:status ?status ;
               pc:locatedAt ?site .
      ?site pc:name ?siteName ; pc:city ?city .
      OPTIONAL {{
        ?product pc:hasEvent ?e .
        ?e pc:timestamp ?eventTime .
      }}
    }}
    ORDER BY DESC(?eventTime)
    LIMIT 1
    """
    g = load_graph()
    rows = list(g.query(q))
    if not rows:
        return None
    row = rows[0]
    return {
        "productId": str(row.productId),
        "kind": str(row.kind),
        "status": str(row.status),
        "siteName": str(row.siteName),
        "city": str(row.city),
        "lastEventTime": str(row.eventTime) if row.eventTime else None,
    }


def get_product_lineage(product_id: str) -> Optional[dict[str, Any]]:
    pid = product_id.replace('"', "")
    q = f"""
    PREFIX pc: <https://pawchain.example/ontology#>
    SELECT ?productId ?kind ?status ?donorPetId ?procedureId WHERE {{
      VALUES ?productId {{ "{pid}" }}
      ?product a pc:BiologicalProduct ;
               pc:productId ?productId ;
               pc:kind ?kind ;
               pc:status ?status .
      OPTIONAL {{
        ?proc pc:produces ?product ; pc:procedureId ?procedureId .
        ?donor pc:donorIn ?proc ; pc:petId ?donorPetId .
      }}
    }}
    LIMIT 1
    """
    g = load_graph()
    rows = list(g.query(q))
    if not rows:
        return None
    row = rows[0]
    return {
        "productId": str(row.productId),
        "kind": str(row.kind),
        "status": str(row.status),
        "donorPetId": str(row.donorPetId) if row.donorPetId else None,
        "procedureId": str(row.procedureId) if row.procedureId else None,
    }


def find_compatible_donors(
    species: str, blood_type: str, city: Optional[str] = None
) -> list[dict[str, Any]]:
    sp = species.replace('"', "")
    bt = blood_type.replace('"', "")
    city_clause = ""
    if city:
        c = city.replace('"', "")
        city_clause = f'FILTER(?city = "{c}")'
    q = f"""
    PREFIX pc: <https://pawchain.example/ontology#>
    SELECT ?petId ?bloodType ?clinicName ?city WHERE {{
      ?animal a pc:AnimalPatient ;
              pc:petId ?petId ;
              pc:species ?species ;
              pc:bloodType ?bloodType ;
              pc:available true .
      FILTER(?species = "{sp}" && ?bloodType = "{bt}")
      OPTIONAL {{
        ?org pc:registers ?animal ;
             pc:name ?clinicName ;
             pc:city ?city .
      }}
      {city_clause}
    }}
    """
    g = load_graph()
    return [
        {
            "petId": str(r.petId),
            "bloodType": str(r.bloodType),
            "clinic": str(r.clinicName) if r.clinicName else None,
            "city": str(r.city) if r.city else None,
        }
        for r in g.query(q)
    ]


def main() -> int:
    product_id = sys.argv[1] if len(sys.argv) > 1 else "BU-1001"
    print(get_product_location(product_id) or f"No location for {product_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
