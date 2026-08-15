"""Ingest shared sample events into Neo4j."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

try:
    from neo4j import GraphDatabase
except ImportError:  # pragma: no cover
    GraphDatabase = None

ROOT = Path(__file__).resolve().parents[2]
EVENTS_PATH = ROOT / "shared" / "sample_events.json"
SCHEMA_DIR = Path(__file__).resolve().parents[1] / "schema"


def load_events() -> list[dict]:
    with EVENTS_PATH.open(encoding="utf-8") as f:
        events = json.load(f)
    return sorted(events, key=lambda e: e.get("timestamp", ""))


def run_schema(session) -> None:
    for name in ("constraints.cypher", "indexes.cypher"):
        path = SCHEMA_DIR / name
        text = path.read_text(encoding="utf-8")
        for stmt in [s.strip() for s in text.split(";") if s.strip()]:
            session.run(stmt)


def upsert_event(session, event: dict) -> None:
    etype = event["type"]

    if etype == "donor_registered":
        session.run(
            """
            MERGE (org:VeterinaryOrganization {clinicId: $clinicId})
            SET org.name = $clinicName, org.city = $city
            MERGE (site:Site {siteId: $siteId})
            SET site.name = $clinicName, site.city = $city
            MERGE (org)-[:OPERATES]->(site)
            MERGE (a:AnimalPatient {petId: $petId})
            SET a.species = $species, a.bloodType = $bloodType, a.available = $available,
                a.name = $name, a.breed = $breed, a.category = $category
            MERGE (org)-[:REGISTERS]->(a)
            """,
            clinicId=event["clinicId"],
            clinicName=event.get("clinicName"),
            city=event.get("city"),
            siteId=event["siteId"],
            petId=event["petId"],
            species=event.get("species"),
            bloodType=event.get("bloodType"),
            available=event.get("available", True),
            name=event.get("name"),
            breed=event.get("breed"),
            category=event.get("category"),
        )
        return

    if etype == "request_created":
        session.run(
            """
            MERGE (r:DonationRequest {requestId: $requestId})
            SET r.urgency = $urgency, r.bloodType = $bloodType, r.species = $species,
                r.timestamp = $timestamp
            MERGE (a:AnimalPatient {petId: $recipientPetId})
            MERGE (r)-[:FOR_PATIENT]->(a)
            """,
            requestId=event["requestId"],
            urgency=event.get("urgency"),
            bloodType=event.get("bloodType"),
            species=event.get("species"),
            timestamp=event.get("timestamp"),
            recipientPetId=event["recipientPetId"],
        )
        return

    if etype in ("product_collected", "product_status"):
        session.run(
            """
            MERGE (org:VeterinaryOrganization {clinicId: $clinicId})
            SET org.name = coalesce($clinicName, org.name),
                org.city = coalesce($city, org.city)
            MERGE (site:Site {siteId: $siteId})
            SET site.name = coalesce($clinicName, site.name),
                site.city = coalesce($city, site.city)
            MERGE (org)-[:OPERATES]->(site)
            MERGE (p:BiologicalProduct {productId: $productId})
            SET p.kind = coalesce($kind, p.kind),
                p.status = $status,
                p.species = coalesce($species, p.species),
                p.bloodType = coalesce($bloodType, p.bloodType),
                p.organType = coalesce($organType, p.organType),
                p.volumeMl = coalesce($volumeMl, p.volumeMl),
                p.attestationHash = coalesce($attestationHash, p.attestationHash)
            WITH p, site
            OPTIONAL MATCH (p)-[old:LOCATED_AT]->(:Site)
            DELETE old
            MERGE (p)-[:LOCATED_AT]->(site)
            MERGE (e:ProvenanceEvent {eventId: $eventId})
            SET e.status = $status, e.timestamp = $timestamp
            MERGE (p)-[:HAS_EVENT]->(e)
            """,
            clinicId=event["clinicId"],
            clinicName=event.get("clinicName"),
            city=event.get("city"),
            siteId=event["siteId"],
            productId=event["productId"],
            kind=event.get("kind"),
            status=event["status"],
            species=event.get("species"),
            bloodType=event.get("bloodType"),
            organType=event.get("organType"),
            volumeMl=event.get("volumeMl"),
            attestationHash=event.get("attestationHash"),
            eventId=event["eventId"],
            timestamp=event.get("timestamp"),
        )

        if etype == "product_collected" and event.get("donorPetId"):
            session.run(
                """
                MERGE (a:AnimalPatient {petId: $donorPetId})
                MERGE (proc:DonationProcedure {procedureId: $procedureId})
                SET proc.timestamp = $timestamp
                MERGE (a)-[:DONOR_IN]->(proc)
                MERGE (p:BiologicalProduct {productId: $productId})
                MERGE (proc)-[:PRODUCES]->(p)
                """,
                donorPetId=event["donorPetId"],
                procedureId=event.get("procedureId", f"PROC-{event['productId']}"),
                timestamp=event.get("timestamp"),
                productId=event["productId"],
            )


def main() -> int:
    load_dotenv()
    if GraphDatabase is None:
        print("Install neo4j package: pip install -r requirements.txt", file=sys.stderr)
        return 1

    uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    user = os.getenv("NEO4J_USER", "neo4j")
    password = os.getenv("NEO4J_PASSWORD", "changeme")

    driver = GraphDatabase.driver(uri, auth=(user, password))
    events = load_events()
    with driver.session() as session:
        run_schema(session)
        for event in events:
            upsert_event(session, event)
    driver.close()
    print(f"Ingested {len(events)} events into Neo4j.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
