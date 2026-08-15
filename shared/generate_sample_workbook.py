"""Generate detailed PawChain sample Excel + shared/sample_events.json."""

from __future__ import annotations

import json
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
OUT_XLSX = ROOT / "shared" / "pawchain_sample_data_detailed.xlsx"
OUT_EVENTS = ROOT / "shared" / "sample_events.json"

HEADER_FILL = PatternFill("solid", fgColor="0F172A")
HEADER_FONT = Font(color="FFFFFF", bold=True)
WRAP = Alignment(wrap_text=True, vertical="top")


def style_header(ws, ncols: int) -> None:
    for col in range(1, ncols + 1):
        cell = ws.cell(1, col)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = WRAP
    ws.freeze_panes = "A2"
    for col in range(1, ncols + 1):
        ws.column_dimensions[get_column_letter(col)].width = 18


def write_sheet(wb: Workbook, title: str, headers: list[str], rows: list[list]) -> None:
    ws = wb.create_sheet(title)
    ws.append(headers)
    for row in rows:
        ws.append(row)
    style_header(ws, len(headers))
    for r in ws.iter_rows(min_row=2, max_row=ws.max_row, max_col=len(headers)):
        for cell in r:
            cell.alignment = WRAP


# --- Domain data -----------------------------------------------------------------

CLINICS = [
    ["ORG-C1", "Metro Vet ER", "Austin", "TX", "USA", "emergency_hospital", "SITE-C1", "30.2672", "-97.7431", "24/7 canine feline ER"],
    ["ORG-C2", "Hill Country Specialty", "Austin", "TX", "USA", "specialty_surgery", "SITE-C2", "30.3072", "-97.7550", "Soft tissue & transplant"],
    ["ORG-C3", "Bay Area Pet Blood Bank", "San Francisco", "CA", "USA", "blood_bank", "SITE-C3", "37.7749", "-122.4194", "Canine feline blood bank"],
    ["ORG-C4", "Pacific Zoo Veterinary Hospital", "San Diego", "CA", "USA", "zoo_hospital", "SITE-C4", "32.7353", "-117.1490", "Exotic & zoo medicine"],
    ["ORG-C5", "Safari Park Wildlife Center", "Escondido", "CA", "USA", "wildlife_center", "SITE-C5", "33.0974", "-116.9950", "Large mammal ICU"],
    ["ORG-C6", "Midwest Equine Transfusion Hub", "Lexington", "KY", "USA", "equine_center", "SITE-C6", "38.0406", "-84.5037", "Equine blood & plasma"],
    ["ORG-C7", "Amazonian Exotics Clinic", "Miami", "FL", "USA", "exotics_clinic", "SITE-C7", "25.7617", "-80.1918", "Birds reptiles small mammals"],
    ["ORG-C8", "Northern Lights Vet Collective", "Anchorage", "AK", "USA", "general_practice", "SITE-C8", "61.2181", "-149.9003", "Cold-climate companion animals"],
]

ANIMALS = [
    # Dogs
    ["PET-101", "Buddy", "Dog", "Canis familiaris", "Golden Retriever", "DEA 1.1+", "Male", "48", "32.0", True, "ORG-C1", "CHIP-GR-1001", "companion", "Austin", "universal_recipient_risk_low", "Prior plasma donor"],
    ["PET-102", "Rex", "Dog", "Canis familiaris", "German Shepherd", "DEA 1.1-", "Male", "60", "34.5", True, "ORG-C1", "CHIP-GS-1002", "companion", "Austin", "preferred_donor_type", "Screened for DM"],
    ["PET-103", "Bella", "Dog", "Canis familiaris", "Labrador Retriever", "DEA 1.1+", "Female", "36", "28.0", True, "ORG-C3", "CHIP-LR-1003", "companion", "San Francisco", "active_donor", ""],
    ["PET-104", "Mochi", "Dog", "Canis familiaris", "Shiba Inu", "DEA 4", "Female", "24", "9.5", True, "ORG-C3", "CHIP-SI-1004", "companion", "San Francisco", "rare_type_interest", ""],
    ["PET-105", "Duke", "Dog", "Canis familiaris", "Great Dane", "DEA 1.1+", "Male", "42", "55.0", False, "ORG-C2", "CHIP-GD-1005", "companion", "Austin", "cooldown", "Donated 20 days ago"],
    ["PET-106", "Nala", "Dog", "Canis familiaris", "Greyhound", "DEA 1.1-", "Female", "30", "27.0", True, "ORG-C6", "CHIP-GH-1006", "companion", "Lexington", "athletic_donor", "Excellent venous access"],
    ["PET-107", "Pepper", "Dog", "Canis familiaris", "Beagle", "DEA 3", "Female", "18", "11.0", True, "ORG-C8", "CHIP-BG-1007", "companion", "Anchorage", "new_enrollee", ""],
    ["PET-108", "Apollo", "Dog", "Canis familiaris", "Boxer", "DEA 1.1+", "Male", "54", "30.0", True, "ORG-C1", "CHIP-BX-1008", "companion", "Austin", "active_donor", ""],
    # Cats
    ["PET-201", "Luna", "Cat", "Felis catus", "Domestic Shorthair", "Type A", "Female", "24", "4.2", True, "ORG-C1", "CHIP-DSH-2001", "companion", "Austin", "common_type", ""],
    ["PET-202", "Shadow", "Cat", "Felis catus", "Maine Coon", "Type A", "Male", "40", "7.8", True, "ORG-C3", "CHIP-MC-2002", "companion", "San Francisco", "active_donor", ""],
    ["PET-203", "Miso", "Cat", "Felis catus", "British Shorthair", "Type B", "Female", "28", "5.1", True, "ORG-C3", "CHIP-BSH-2003", "companion", "San Francisco", "rare_type_B", "Critical for Type B recipients"],
    ["PET-204", "Onyx", "Cat", "Felis catus", "Siamese", "Type AB", "Male", "22", "4.0", True, "ORG-C7", "CHIP-SIA-2004", "companion", "Miami", "rare_type_AB", ""],
    ["PET-205", "Cleo", "Cat", "Felis catus", "Sphynx", "Type A", "Female", "16", "3.5", False, "ORG-C2", "CHIP-SPH-2005", "companion", "Austin", "not_available", "Recent illness"],
    ["PET-206", "Jasper", "Cat", "Felis catus", "Ragdoll", "Type A", "Male", "34", "6.2", True, "ORG-C8", "CHIP-RD-2006", "companion", "Anchorage", "active_donor", ""],
    # Horses
    ["PET-301", "Thunder", "Horse", "Equus caballus", "Thoroughbred", "Aa+", "Male", "84", "500.0", True, "ORG-C6", "CHIP-TB-3001", "equine", "Lexington", "plasma_donor", "Racing farm partner"],
    ["PET-302", "Maple", "Horse", "Equus caballus", "Quarter Horse", "Qa-", "Female", "96", "480.0", True, "ORG-C6", "CHIP-QH-3002", "equine", "Lexington", "whole_blood_candidate", ""],
    ["PET-303", "Storm", "Horse", "Equus caballus", "Arabian", "Ca+", "Male", "72", "420.0", False, "ORG-C6", "CHIP-AR-3003", "equine", "Lexington", "cooldown", ""],
    # Zoo / wildlife
    ["ZOO-401", "Amara", "Lion", "Panthera leo", "African Lion", "Felid-A", "Female", "72", "140.0", True, "ORG-C4", "CHIP-LION-401", "zoo", "San Diego", "species_matched_only", "Same-species transfusion protocol"],
    ["ZOO-402", "Raja", "Tiger", "Panthera tigris", "Amur Tiger", "Felid-B", "Male", "90", "190.0", True, "ORG-C4", "CHIP-TIG-402", "zoo", "San Diego", "species_matched_only", ""],
    ["ZOO-403", "Kito", "Cheetah", "Acinonyx jubatus", "South African Cheetah", "Felid-A", "Male", "48", "45.0", True, "ORG-C5", "CHIP-CHE-403", "zoo", "Escondido", "low_genetic_diversity_watch", ""],
    ["ZOO-404", "Indira", "Elephant", "Elephas maximus", "Asian Elephant", "Proboscidea-1", "Female", "240", "3200.0", True, "ORG-C5", "CHIP-ELE-404", "zoo", "Escondido", "plasma_priority", "Large-volume logistics"],
    ["ZOO-405", "Bako", "Orangutan", "Pongo pygmaeus", "Bornean Orangutan", "Primate-O", "Male", "180", "80.0", False, "ORG-C4", "CHIP-ORA-405", "zoo", "San Diego", "not_available", "Research consent separate"],
    ["ZOO-406", "Sable", "Wolf", "Canis lupus", "Mexican Wolf", "DEA-like 1.1-", "Female", "60", "32.0", True, "ORG-C5", "CHIP-WLF-406", "wildlife", "Escondido", "canid_crossmatch_required", ""],
    ["ZOO-407", "Nori", "SeaLion", "Zalophus californianus", "California Sea Lion", "Pinniped-1", "Female", "100", "90.0", True, "ORG-C4", "CHIP-SL-407", "zoo", "San Diego", "marine_mammal_protocol", ""],
    ["ZOO-408", "Koa", "Dolphin", "Tursiops truncatus", "Bottlenose Dolphin", "Cetacean-1", "Male", "120", "200.0", False, "ORG-C4", "CHIP-DOL-408", "zoo", "San Diego", "special_permit", ""],
    ["ZOO-409", "Ziggy", "Penguin", "Spheniscus demersus", "African Penguin", "Avian-AB", "Male", "36", "3.2", True, "ORG-C4", "CHIP-PEN-409", "zoo", "San Diego", "avian_transfusion", ""],
    ["ZOO-410", "Ruby", "Macaw", "Ara macao", "Scarlet Macaw", "Avian-A", "Female", "84", "1.1", True, "ORG-C7", "CHIP-MAC-410", "exotics", "Miami", "avian_transfusion", ""],
    ["ZOO-411", "Spike", "Tortoise", "Geochelone sulcata", "African Spurred Tortoise", "Reptile-UK", "Male", "180", "45.0", False, "ORG-C7", "CHIP-TOR-411", "exotics", "Miami", "research_only", "Blood volume constraints"],
    ["ZOO-412", "Mango", "Lemur", "Lemur catta", "Ring-tailed Lemur", "Primate-A", "Female", "50", "2.5", True, "ORG-C4", "CHIP-LEM-412", "zoo", "San Diego", "species_matched_only", ""],
]

PRODUCTS = [
    ["BU-1001", "BloodUnit", "Dog", "DEA 1.1+", "", "PET-101", "ORG-C1", "SITE-C1", "available", "450", "2026-08-15", "0xabc1001", "Whole blood", "Canine ER inventory"],
    ["BU-1002", "BloodUnit", "Dog", "DEA 1.1-", "", "PET-102", "ORG-C1", "SITE-C1", "available", "400", "2026-08-16", "0xabc1002", "Whole blood", ""],
    ["BU-1003", "BloodUnit", "Dog", "DEA 1.1+", "", "PET-103", "ORG-C3", "SITE-C3", "in_transit", "450", "2026-08-14", "0xabc1003", "Packed RBC", "Ship to Austin ER"],
    ["BU-1004", "BloodUnit", "Dog", "DEA 4", "", "PET-104", "ORG-C3", "SITE-C3", "available", "250", "2026-08-18", "0xabc1004", "Whole blood", "Rare type"],
    ["BU-1005", "BloodUnit", "Dog", "DEA 1.1+", "", "PET-105", "ORG-C2", "SITE-C2", "transfused", "450", "2026-07-20", "0xabc1005", "Whole blood", "Used for PET-108 sibling case"],
    ["BU-1006", "BloodUnit", "Dog", "DEA 1.1-", "", "PET-106", "ORG-C6", "SITE-C6", "available", "400", "2026-08-20", "0xabc1006", "Packed RBC", ""],
    ["BU-2001", "BloodUnit", "Cat", "Type A", "", "PET-201", "ORG-C1", "SITE-C1", "available", "60", "2026-08-12", "0xcat2001", "Whole blood", ""],
    ["BU-2002", "BloodUnit", "Cat", "Type A", "", "PET-202", "ORG-C3", "SITE-C3", "available", "55", "2026-08-13", "0xcat2002", "Whole blood", ""],
    ["BU-2003", "BloodUnit", "Cat", "Type B", "", "PET-203", "ORG-C3", "SITE-C3", "available", "50", "2026-08-17", "0xcat2003", "Whole blood", "High priority inventory"],
    ["BU-2004", "BloodUnit", "Cat", "Type AB", "", "PET-204", "ORG-C7", "SITE-C7", "collected", "45", "2026-08-19", "0xcat2004", "Whole blood", ""],
    ["BU-3001", "BloodUnit", "Horse", "Aa+", "", "PET-301", "ORG-C6", "SITE-C6", "available", "2000", "2026-08-10", "0xeq3001", "Plasma", "Foal sepsis kit"],
    ["BU-3002", "BloodUnit", "Horse", "Qa-", "", "PET-302", "ORG-C6", "SITE-C6", "available", "1800", "2026-08-11", "0xeq3002", "Whole blood", ""],
    ["BU-4001", "BloodUnit", "Lion", "Felid-A", "", "ZOO-401", "ORG-C4", "SITE-C4", "available", "800", "2026-08-09", "0xzoo4001", "Whole blood", "Same-species only"],
    ["BU-4002", "BloodUnit", "Tiger", "Felid-B", "", "ZOO-402", "ORG-C4", "SITE-C4", "available", "900", "2026-08-08", "0xzoo4002", "Whole blood", ""],
    ["BU-4003", "BloodUnit", "Cheetah", "Felid-A", "", "ZOO-403", "ORG-C5", "SITE-C5", "in_transit", "350", "2026-08-07", "0xzoo4003", "Packed RBC", "To San Diego zoo hospital"],
    ["BU-4004", "BloodUnit", "Elephant", "Proboscidea-1", "", "ZOO-404", "ORG-C5", "SITE-C5", "available", "5000", "2026-08-05", "0xzoo4004", "Plasma", "Cold-chain critical"],
    ["BU-4005", "BloodUnit", "Wolf", "DEA-like 1.1-", "", "ZOO-406", "ORG-C5", "SITE-C5", "available", "400", "2026-08-06", "0xzoo4005", "Whole blood", "Crossmatch mandatory"],
    ["BU-4006", "BloodUnit", "SeaLion", "Pinniped-1", "", "ZOO-407", "ORG-C4", "SITE-C4", "available", "700", "2026-08-04", "0xzoo4006", "Whole blood", ""],
    ["BU-4007", "BloodUnit", "Penguin", "Avian-AB", "", "ZOO-409", "ORG-C4", "SITE-C4", "available", "20", "2026-08-03", "0xzoo4007", "Whole blood", "Small volume"],
    ["BU-4008", "BloodUnit", "Macaw", "Avian-A", "", "ZOO-410", "ORG-C7", "SITE-C7", "available", "10", "2026-08-02", "0xzoo4008", "Whole blood", ""],
    ["OG-44", "Organ", "Dog", "", "kidney", "PET-102", "ORG-C2", "SITE-C1", "available", "", "2026-08-02", "0xorg0044", "Kidney allograft", "Research/clinical pilot"],
    ["OG-45", "Organ", "Cat", "", "kidney", "PET-202", "ORG-C2", "SITE-C2", "in_transit", "", "2026-08-18", "0xorg0045", "Kidney allograft", ""],
    ["OG-46", "Organ", "Dog", "", "cornea", "PET-106", "ORG-C6", "SITE-C6", "available", "", "2026-08-12", "0xorg0046", "Corneal graft", ""],
    ["OG-47", "Tissue", "Horse", "", "tendon", "PET-301", "ORG-C6", "SITE-C6", "available", "", "2026-08-01", "0xtis0047", "Tendon allograft", ""],
    ["OG-48", "Organ", "Lion", "", "cornea", "ZOO-401", "ORG-C4", "SITE-C4", "collected", "", "2026-08-16", "0xorg0048", "Corneal graft", "Zoo ophthalmology"],
    ["OG-49", "Tissue", "Elephant", "", "skin_graft", "ZOO-404", "ORG-C5", "SITE-C5", "available", "", "2026-07-28", "0xtis0049", "Skin graft", "Wound care bank"],
]

REQUESTS = [
    ["REQ-900", "PET-108", "Dog", "DEA 1.1+", "high", "ORG-C1", "Austin", "2026-08-01T18:00:00Z", "open", "Trauma bleed"],
    ["REQ-901", "PET-205", "Cat", "Type A", "medium", "ORG-C2", "Austin", "2026-08-03T09:00:00Z", "open", "Anemia workup"],
    ["REQ-902", "PET-203", "Cat", "Type B", "critical", "ORG-C3", "San Francisco", "2026-08-04T11:30:00Z", "matched", "Type B crisis"],
    ["REQ-903", "ZOO-403", "Cheetah", "Felid-A", "critical", "ORG-C5", "Escondido", "2026-08-05T07:15:00Z", "open", "Post-op hemorrhage"],
    ["REQ-904", "ZOO-404", "Elephant", "Proboscidea-1", "high", "ORG-C5", "Escondido", "2026-08-06T16:00:00Z", "open", "Plasma need"],
    ["REQ-905", "PET-303", "Horse", "Ca+", "medium", "ORG-C6", "Lexington", "2026-08-07T13:00:00Z", "open", "Surgical backup"],
    ["REQ-906", "ZOO-409", "Penguin", "Avian-AB", "high", "ORG-C4", "San Diego", "2026-08-08T10:00:00Z", "open", "Colony outbreak support"],
    ["REQ-907", "PET-107", "Dog", "DEA 3", "low", "ORG-C8", "Anchorage", "2026-08-09T20:00:00Z", "open", "Elective banking"],
]

# Build chronological events from animals + products
def build_events() -> list[dict]:
    events: list[dict] = []
    eid = 1

    clinic_map = {c[0]: c for c in CLINICS}
    animal_map = {a[0]: a for a in ANIMALS}

    # donor registrations
    for a in ANIMALS:
        pet_id, name, species, _sci, breed, blood, sex, age_m, weight, available, clinic_id, chip, category, city, tag, notes = a
        clinic = clinic_map[clinic_id]
        events.append(
            {
                "eventId": f"ev-{eid:04d}",
                "type": "donor_registered",
                "timestamp": f"2026-07-{(eid % 28) + 1:02d}T12:00:00Z",
                "petId": pet_id,
                "name": name,
                "species": species,
                "breed": breed,
                "bloodType": blood,
                "sex": sex,
                "ageMonths": int(age_m),
                "weightKg": float(weight),
                "available": bool(available),
                "clinicId": clinic_id,
                "clinicName": clinic[1],
                "city": clinic[2],
                "siteId": clinic[6],
                "microchipId": chip,
                "category": category,
                "tags": tag,
                "notes": notes,
            }
        )
        eid += 1

    for p in PRODUCTS:
        product_id, kind, species, blood, organ, donor, clinic_id, site_id, status, volume, expiry, attest, product_form, notes = p
        clinic = clinic_map[clinic_id]
        donor_row = animal_map.get(donor)
        collect_day = 1 + (eid % 20)
        events.append(
            {
                "eventId": f"ev-{eid:04d}",
                "type": "product_collected",
                "timestamp": f"2026-08-{collect_day:02d}T09:00:00Z",
                "productId": product_id,
                "kind": kind,
                "species": species,
                "bloodType": blood or None,
                "organType": organ or None,
                "donorPetId": donor,
                "donorName": donor_row[1] if donor_row else None,
                "donorBreed": donor_row[4] if donor_row else None,
                "procedureId": f"PROC-{product_id}",
                "siteId": site_id,
                "clinicId": clinic_id,
                "clinicName": clinic[1],
                "city": clinic[2],
                "status": "collected",
                "volumeMl": int(volume) if volume else None,
                "expiryDate": expiry,
                "productForm": product_form,
                "attestationHash": attest,
                "notes": notes,
            }
        )
        eid += 1

        # move to current status if not collected
        if status != "collected":
            # intermediate transit for in_transit / applied terminals
            if status in ("in_transit", "available", "transfused", "transplanted"):
                mid = "in_transit" if status == "in_transit" else "available"
                if status == "in_transit":
                    mid = "in_transit"
                elif status in ("transfused", "transplanted"):
                    # first become available then terminal
                    events.append(
                        {
                            "eventId": f"ev-{eid:04d}",
                            "type": "product_status",
                            "timestamp": f"2026-08-{collect_day:02d}T12:00:00Z",
                            "productId": product_id,
                            "kind": kind,
                            "siteId": site_id,
                            "clinicId": clinic_id,
                            "clinicName": clinic[1],
                            "city": clinic[2],
                            "status": "available",
                        }
                    )
                    eid += 1
                    mid = status
                else:
                    mid = status

                events.append(
                    {
                        "eventId": f"ev-{eid:04d}",
                        "type": "product_status",
                        "timestamp": f"2026-08-{min(collect_day + 1, 28):02d}T16:40:00Z",
                        "productId": product_id,
                        "kind": kind,
                        "siteId": site_id if status != "in_transit" else ("SITE-C1" if site_id != "SITE-C1" else "SITE-C3"),
                        "clinicId": clinic_id if status != "in_transit" else ("ORG-C1" if clinic_id != "ORG-C1" else "ORG-C3"),
                        "clinicName": clinic_map["ORG-C1"][1] if status == "in_transit" and clinic_id != "ORG-C1" else clinic[1],
                        "city": clinic_map["ORG-C1"][2] if status == "in_transit" and clinic_id != "ORG-C1" else clinic[2],
                        "status": mid if status != "available" else "available",
                    }
                )
                # fix: for available, status should be available
                if status == "available":
                    events[-1]["status"] = "available"
                    events[-1]["siteId"] = site_id
                    events[-1]["clinicId"] = clinic_id
                    events[-1]["clinicName"] = clinic[1]
                    events[-1]["city"] = clinic[2]
                eid += 1

    for r in REQUESTS:
        req_id, recipient, species, blood, urgency, clinic_id, city, ts, state, reason = r
        clinic = clinic_map[clinic_id]
        events.append(
            {
                "eventId": f"ev-{eid:04d}",
                "type": "request_created",
                "timestamp": ts,
                "requestId": req_id,
                "recipientPetId": recipient,
                "species": species,
                "bloodType": blood,
                "urgency": urgency,
                "clinicId": clinic_id,
                "clinicName": clinic[1],
                "city": city,
                "state": state,
                "reason": reason,
            }
        )
        eid += 1

    events.sort(key=lambda e: e.get("timestamp", ""))
    return events


def main() -> None:
    wb = Workbook()
    # remove default
    default = wb.active
    wb.remove(default)

    write_sheet(
        wb,
        "01_Clinics_Sites",
        [
            "clinicId", "clinicName", "city", "state", "country", "facilityType",
            "siteId", "latitude", "longitude", "notes",
        ],
        CLINICS,
    )
    write_sheet(
        wb,
        "02_Animals_Donors",
        [
            "animalId", "name", "species", "scientificName", "breedOrSubspecies",
            "bloodType", "sex", "ageMonths", "weightKg", "availableForDonation",
            "clinicId", "microchipId", "category", "city", "eligibilityTag", "notes",
        ],
        ANIMALS,
    )
    write_sheet(
        wb,
        "03_BiologicalProducts",
        [
            "productId", "kind", "species", "bloodType", "organOrTissueType",
            "donorAnimalId", "clinicId", "siteId", "status", "volumeMl",
            "expiryDate", "attestationHash", "productForm", "notes",
        ],
        PRODUCTS,
    )
    write_sheet(
        wb,
        "04_DonationRequests",
        [
            "requestId", "recipientAnimalId", "species", "bloodType", "urgency",
            "clinicId", "city", "timestamp", "state", "clinicalReason",
        ],
        REQUESTS,
    )

    events = build_events()
    event_headers = sorted({k for e in events for k in e.keys()})
    # prefer readable order
    preferred = [
        "eventId", "type", "timestamp", "productId", "kind", "petId", "name", "species",
        "breed", "bloodType", "organType", "status", "donorPetId", "donorName", "donorBreed",
        "recipientPetId", "requestId", "clinicId", "clinicName", "city", "siteId",
        "procedureId", "volumeMl", "available", "urgency", "state", "reason",
        "attestationHash", "category", "microchipId", "tags", "notes", "productForm",
        "expiryDate", "sex", "ageMonths", "weightKg",
    ]
    headers = [h for h in preferred if h in event_headers] + [h for h in event_headers if h not in preferred]
    event_rows = [[e.get(h, "") for h in headers] for e in events]
    write_sheet(wb, "05_TrackingEvents", headers, event_rows)

    # lookup / legend sheets
    write_sheet(
        wb,
        "06_BloodTypeLegend",
        ["species", "bloodTypeSystem", "exampleTypes", "matchingNotes"],
        [
            ["Dog", "DEA", "DEA 1.1+, 1.1-, 3, 4, 5, 7", "Crossmatch still required"],
            ["Cat", "AB system", "Type A, Type B, Type AB", "Type B recipients need Type B donors"],
            ["Horse", "Equine antigens", "Aa, Ca, Qa, etc.", "Plasma common for foals"],
            ["Lion/Tiger/Cheetah", "Felid research panels", "Felid-A/B (demo labels)", "Same-species preferred"],
            ["Elephant", "Proboscidea demo", "Proboscidea-1", "Logistics dominate"],
            ["Birds", "Avian demo", "Avian-A/AB", "Very small volumes"],
            ["Marine mammals", "Pinniped/Cetacean demo", "Pinniped-1, Cetacean-1", "Special permits"],
        ],
    )
    write_sheet(
        wb,
        "07_ProductStatusLegend",
        ["status", "meaning", "allowedNext"],
        [
            ["collected", "Drawn/harvested at clinic", "available, discarded"],
            ["available", "Cleared for use / in storage", "in_transit, transfused, transplanted, expired"],
            ["in_transit", "Moving between sites", "available, discarded"],
            ["transfused", "Blood given to recipient", "terminal"],
            ["transplanted", "Organ/tissue implanted", "terminal"],
            ["expired", "Past expiry", "terminal"],
            ["discarded", "Not usable", "terminal"],
        ],
    )
    write_sheet(
        wb,
        "08_DataDictionary",
        ["field", "sheet", "description", "pii"],
        [
            ["animalId", "02_Animals_Donors", "Business id (PET-*/ZOO-*)", "no"],
            ["microchipId", "02_Animals_Donors", "ISO microchip reference", "no"],
            ["bloodType", "multiple", "Species-specific type label", "no"],
            ["attestationHash", "03_BiologicalProducts", "Optional chain/clinic attestation", "no"],
            ["ownerPhone", "n/a", "Intentionally omitted from public KG samples", "yes-excluded"],
            ["rawDna", "n/a", "Intentionally omitted; hash-only elsewhere", "yes-excluded"],
            ["kind", "03_BiologicalProducts", "BloodUnit | Organ | Tissue", "no"],
            ["category", "02_Animals_Donors", "companion | equine | zoo | wildlife | exotics", "no"],
        ],
    )

    OUT_XLSX.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_XLSX)

    # scrub None for JSON
    def clean(obj):
        if isinstance(obj, dict):
            return {k: clean(v) for k, v in obj.items() if v is not None and v != ""}
        return obj

    clean_events = [clean(e) for e in events]
    OUT_EVENTS.write_text(json.dumps(clean_events, indent=2), encoding="utf-8")
    print(f"Wrote {OUT_XLSX}")
    print(f"Wrote {OUT_EVENTS} ({len(clean_events)} events)")
    print(f"Animals={len(ANIMALS)} Products={len(PRODUCTS)} Clinics={len(CLINICS)} Requests={len(REQUESTS)}")


if __name__ == "__main__":
    main()
