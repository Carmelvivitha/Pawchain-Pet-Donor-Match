"""Tests for RDF ingestion, retrieval, and LLM query tools."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

TRACKING = Path(__file__).resolve().parents[1] / "rdf" / "tracking"
SHARED = Path(__file__).resolve().parents[1] / "shared"
sys.path.insert(0, str(TRACKING))

import ingest as rdf_ingest  # noqa: E402
import llm_query  # noqa: E402
import retrieve  # noqa: E402


@pytest.fixture(scope="module")
def ingested():
    code = rdf_ingest.main()
    assert code == 0
    assert (TRACKING / "store.ttl").exists()
    return True


def test_sample_events_rich(ingested):
    events = json.loads((SHARED / "sample_events.json").read_text(encoding="utf-8"))
    assert len(events) >= 50
    types = {e["type"] for e in events}
    assert {"donor_registered", "product_collected", "product_status", "request_created"} <= types
    species = {e.get("species") for e in events if e.get("species")}
    assert "Dog" in species and "Cat" in species and "Lion" in species


def test_excel_workbook_exists():
    path = SHARED / "pawchain_sample_data_detailed.xlsx"
    assert path.exists()
    assert path.stat().st_size > 5000


def test_get_product_location_blood(ingested):
    row = retrieve.get_product_location("BU-1001")
    assert row is not None
    assert row["productId"] == "BU-1001"
    assert row["kind"] == "BloodUnit"
    assert row["siteName"]
    assert row["city"]


def test_get_product_location_organ(ingested):
    row = retrieve.get_product_location("OG-44")
    assert row is not None
    assert row["kind"] == "Organ"
    assert row["status"] in {
        "collected",
        "available",
        "in_transit",
        "transfused",
        "transplanted",
    }


def test_get_product_location_zoo_blood(ingested):
    row = retrieve.get_product_location("BU-4001")
    assert row is not None
    assert row["kind"] == "BloodUnit"
    assert "Lion" in str(row) or row["productId"] == "BU-4001"


def test_product_lineage(ingested):
    lineage = retrieve.get_product_lineage("BU-1001")
    assert lineage is not None
    assert lineage["donorPetId"] == "PET-101"
    assert lineage["procedureId"]


def test_compatible_donors_dog(ingested):
    donors = retrieve.find_compatible_donors("Dog", "DEA 1.1+", "Austin")
    assert isinstance(donors, list)
    assert any(d["petId"] == "PET-101" for d in donors)


def test_llm_where_is_blood(ingested):
    text = llm_query.answer("Where is blood unit BU-1001?")
    assert "BU-1001" in text
    assert "available" in text.lower() or "Metro" in text or "Austin" in text


def test_llm_where_is_organ(ingested):
    text = llm_query.answer("Where is organ OG-44?")
    assert "OG-44" in text


def test_llm_blocks_pii(ingested):
    text = llm_query.answer("What is the owner phone and DNA for BU-1001?")
    assert "cannot" in text.lower() or "genetic" in text.lower()
