"""Ingest shared sample events into an RDFLib graph and write store.ttl."""

from __future__ import annotations

import json
from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, XSD

from models import ID, ONT

PC = Namespace(ONT)
IDS = Namespace(ID)

ROOT = Path(__file__).resolve().parents[2]
EVENTS_PATH = ROOT / "shared" / "sample_events.json"
ONTOLOGY_PATH = Path(__file__).resolve().parents[1] / "ontology" / "pawchain-vet.ttl"
STORE_PATH = Path(__file__).resolve().parent / "store.ttl"


def iri(business_id: str) -> URIRef:
    return IDS[business_id]


def load_events() -> list[dict]:
    with EVENTS_PATH.open(encoding="utf-8") as f:
        events = json.load(f)
    return sorted(events, key=lambda e: e.get("timestamp", ""))


def clear_located_at(g: Graph, product: URIRef) -> None:
    for o in list(g.objects(product, PC.locatedAt)):
        g.remove((product, PC.locatedAt, o))


def upsert_event(g: Graph, event: dict) -> None:
    etype = event["type"]

    if etype == "donor_registered":
        org = iri(event["clinicId"])
        site = iri(event["siteId"])
        pet = iri(event["petId"])
        g.set((org, RDF.type, PC.VeterinaryOrganization))
        g.set((org, PC.clinicId, Literal(event["clinicId"])))
        g.set((org, PC.name, Literal(event.get("clinicName", ""))))
        g.set((org, PC.city, Literal(event.get("city", ""))))
        g.set((site, RDF.type, PC.Site))
        g.set((site, PC.siteId, Literal(event["siteId"])))
        g.set((site, PC.name, Literal(event.get("clinicName", ""))))
        g.set((site, PC.city, Literal(event.get("city", ""))))
        g.add((org, PC.operates, site))
        g.set((pet, RDF.type, PC.AnimalPatient))
        g.set((pet, PC.petId, Literal(event["petId"])))
        if event.get("name"):
            g.set((pet, PC.name, Literal(event["name"])))
        g.set((pet, PC.species, Literal(event.get("species", ""))))
        if event.get("breed"):
            g.set((pet, PC.breed, Literal(event["breed"])))
        if event.get("category"):
            g.set((pet, PC.category, Literal(event["category"])))
        g.set((pet, PC.bloodType, Literal(event.get("bloodType", ""))))
        g.set((pet, PC.available, Literal(bool(event.get("available", True)), datatype=XSD.boolean)))
        g.add((org, PC.registers, pet))
        return

    if etype == "request_created":
        req = iri(event["requestId"])
        pet = iri(event["recipientPetId"])
        g.set((req, RDF.type, PC.DonationRequest))
        g.set((req, PC.requestId, Literal(event["requestId"])))
        g.set((req, PC.urgency, Literal(event.get("urgency", ""))))
        g.set((req, PC.bloodType, Literal(event.get("bloodType", ""))))
        g.set((req, PC.species, Literal(event.get("species", ""))))
        g.set((req, PC.timestamp, Literal(event.get("timestamp", ""), datatype=XSD.dateTime)))
        g.set((pet, RDF.type, PC.AnimalPatient))
        g.set((pet, PC.petId, Literal(event["recipientPetId"])))
        g.add((req, PC.forPatient, pet))
        return

    if etype in ("product_collected", "product_status"):
        product = iri(event["productId"])
        site = iri(event["siteId"])
        org = iri(event["clinicId"])
        kind = event.get("kind", "BloodUnit")

        g.set((org, RDF.type, PC.VeterinaryOrganization))
        g.set((org, PC.clinicId, Literal(event["clinicId"])))
        if event.get("clinicName"):
            g.set((org, PC.name, Literal(event["clinicName"])))
        if event.get("city"):
            g.set((org, PC.city, Literal(event["city"])))

        g.set((site, RDF.type, PC.Site))
        g.set((site, PC.siteId, Literal(event["siteId"])))
        if event.get("clinicName"):
            g.set((site, PC.name, Literal(event["clinicName"])))
        if event.get("city"):
            g.set((site, PC.city, Literal(event["city"])))
        g.add((org, PC.operates, site))

        g.set((product, RDF.type, PC.BiologicalProduct))
        if kind == "BloodUnit":
            g.add((product, RDF.type, PC.BloodUnit))
        elif kind == "Organ":
            g.add((product, RDF.type, PC.Organ))
        elif kind == "Tissue":
            g.add((product, RDF.type, PC.Tissue))

        g.set((product, PC.productId, Literal(event["productId"])))
        g.set((product, PC.kind, Literal(kind)))
        g.set((product, PC.status, Literal(event["status"])))
        if event.get("species"):
            g.set((product, PC.species, Literal(event["species"])))
        if event.get("bloodType"):
            g.set((product, PC.bloodType, Literal(event["bloodType"])))
        if event.get("organType"):
            g.set((product, PC.organType, Literal(event["organType"])))
        if event.get("volumeMl") is not None:
            g.set((product, PC.volumeMl, Literal(int(event["volumeMl"]), datatype=XSD.integer)))
        if event.get("attestationHash"):
            g.set((product, PC.attestationHash, Literal(event["attestationHash"])))

        clear_located_at(g, product)
        g.add((product, PC.locatedAt, site))

        ev = iri(event["eventId"])
        g.set((ev, RDF.type, PC.ProvenanceEvent))
        g.set((ev, PC.eventId, Literal(event["eventId"])))
        g.set((ev, PC.status, Literal(event["status"])))
        g.set((ev, PC.timestamp, Literal(event.get("timestamp", ""), datatype=XSD.dateTime)))
        g.add((product, PC.hasEvent, ev))

        if etype == "product_collected" and event.get("donorPetId"):
            donor = iri(event["donorPetId"])
            proc_id = event.get("procedureId", f"PROC-{event['productId']}")
            proc = iri(proc_id)
            g.set((donor, RDF.type, PC.AnimalPatient))
            g.set((donor, PC.petId, Literal(event["donorPetId"])))
            g.set((proc, RDF.type, PC.DonationProcedure))
            g.set((proc, PC.procedureId, Literal(proc_id)))
            g.set((proc, PC.timestamp, Literal(event.get("timestamp", ""), datatype=XSD.dateTime)))
            g.add((donor, PC.donorIn, proc))
            g.add((proc, PC.produces, product))


def main() -> int:
    g = Graph()
    g.parse(ONTOLOGY_PATH, format="turtle")
    for prefix, ns in (("pc", PC), ("id", IDS)):
        g.bind(prefix, ns)

    events = load_events()
    for event in events:
        upsert_event(g, event)

    g.serialize(destination=STORE_PATH, format="turtle")
    print(f"Ingested {len(events)} events -> {STORE_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
