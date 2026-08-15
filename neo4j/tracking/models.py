"""HL7-inspired domain types for Neo4j tracking samples."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


PRODUCT_KINDS = ("BloodUnit", "Organ", "Tissue")
PRODUCT_STATUSES = (
    "collected",
    "available",
    "in_transit",
    "transfused",
    "transplanted",
    "expired",
    "discarded",
)


@dataclass
class BiologicalProduct:
    product_id: str
    kind: str
    status: str
    species: Optional[str] = None
    blood_type: Optional[str] = None
    organ_type: Optional[str] = None
    volume_ml: Optional[int] = None
    attestation_hash: Optional[str] = None


@dataclass
class LocationResult:
    product_id: str
    kind: str
    status: str
    site_name: str
    city: str
    last_event_time: Optional[str] = None
