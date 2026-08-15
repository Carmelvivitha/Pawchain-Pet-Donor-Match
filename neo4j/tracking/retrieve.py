"""Allowlisted Neo4j retrieval helpers."""

from __future__ import annotations

import os
import sys
from typing import Any, Optional

from dotenv import load_dotenv

try:
    from neo4j import GraphDatabase
except ImportError:  # pragma: no cover
    GraphDatabase = None


def _driver():
    load_dotenv()
    if GraphDatabase is None:
        raise RuntimeError("neo4j package not installed")
    return GraphDatabase.driver(
        os.getenv("NEO4J_URI", "bolt://localhost:7687"),
        auth=(os.getenv("NEO4J_USER", "neo4j"), os.getenv("NEO4J_PASSWORD", "changeme")),
    )


def get_product_location(product_id: str) -> Optional[dict[str, Any]]:
    query = """
    MATCH (p:BiologicalProduct {productId: $productId})-[:LOCATED_AT]->(s:Site)
    OPTIONAL MATCH (p)-[:HAS_EVENT]->(e:ProvenanceEvent)
    WITH p, s, e ORDER BY e.timestamp DESC
    RETURN p.productId AS productId, p.kind AS kind, p.status AS status,
           s.name AS siteName, s.city AS city, e.timestamp AS lastEventTime
    LIMIT 1
    """
    driver = _driver()
    with driver.session() as session:
        record = session.run(query, productId=product_id).single()
    driver.close()
    return dict(record) if record else None


def get_product_lineage(product_id: str) -> Optional[dict[str, Any]]:
    query = """
    MATCH (p:BiologicalProduct {productId: $productId})
    OPTIONAL MATCH (proc:DonationProcedure)-[:PRODUCES]->(p)
    OPTIONAL MATCH (donor:AnimalPatient)-[:DONOR_IN]->(proc)
    OPTIONAL MATCH (p)-[:HAS_EVENT]->(e:ProvenanceEvent)
    OPTIONAL MATCH (p)-[:APPLIED_TO]->(recipient:AnimalPatient)
    RETURN p.productId AS productId, p.kind AS kind, p.status AS status,
           donor.petId AS donorPetId, proc.procedureId AS procedureId,
           recipient.petId AS recipientPetId,
           collect({eventId: e.eventId, status: e.status, timestamp: e.timestamp}) AS events
    """
    driver = _driver()
    with driver.session() as session:
        record = session.run(query, productId=product_id).single()
    driver.close()
    return dict(record) if record else None


def find_compatible_donors(
    species: str, blood_type: str, city: Optional[str] = None
) -> list[dict[str, Any]]:
    query = """
    MATCH (a:AnimalPatient)
    WHERE a.species = $species AND a.bloodType = $bloodType AND a.available = true
    OPTIONAL MATCH (org:VeterinaryOrganization)-[:REGISTERS]->(a)
    WHERE $city IS NULL OR org.city = $city
    RETURN a.petId AS petId, a.bloodType AS bloodType, org.name AS clinic, org.city AS city
    """
    driver = _driver()
    with driver.session() as session:
        rows = session.run(
            query, species=species, bloodType=blood_type, city=city
        ).data()
    driver.close()
    return rows


def main() -> int:
    product_id = sys.argv[1] if len(sys.argv) > 1 else "BU-1001"
    loc = get_product_location(product_id)
    print(loc or f"No location found for {product_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
