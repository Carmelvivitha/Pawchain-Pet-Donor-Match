"""Natural-language → allowlisted RDF/SPARQL tools (offline rule-based)."""

from __future__ import annotations

import re
import sys

from retrieve import find_compatible_donors, get_product_lineage, get_product_location

BLOCKED = re.compile(r"\b(phone|email|address|dna|genome|password)\b", re.I)
PRODUCT_ID = re.compile(r"\b((?:BU|OG|TU)-[A-Z0-9-]+)\b", re.I)


def safety_filter(question: str) -> str | None:
    if BLOCKED.search(question):
        return (
            "I cannot share owner contact details or raw genetic data. "
            "Ask for a product id location or lineage instead."
        )
    return None


def format_location(row: dict | None, product_id: str) -> str:
    if not row:
        return f"No location found for product {product_id}."
    last = row.get("lastEventTime") or "unknown time"
    return (
        f"{row.get('kind', 'Product')} **{row['productId']}** is **{row.get('status')}** "
        f"at **{row.get('siteName')}** ({row.get('city')}). Last update: {last}."
    )


def answer(question: str) -> str:
    blocked = safety_filter(question)
    if blocked:
        return blocked

    q = question.lower()
    match = PRODUCT_ID.search(question)
    product_id = match.group(1).upper() if match else None

    if product_id and ("where" in q or "location" in q):
        return format_location(get_product_location(product_id), product_id)

    if product_id and ("lineage" in q or "history" in q):
        lineage = get_product_lineage(product_id)
        if not lineage:
            return f"No lineage for {product_id}."
        return (
            f"Product {lineage.get('productId')} ({lineage.get('kind')}) "
            f"status={lineage.get('status')}, donor={lineage.get('donorPetId')}, "
            f"procedure={lineage.get('procedureId')}."
        )

    if "compatible" in q or ("donor" in q and "where" not in q):
        donors = find_compatible_donors("Dog", "DEA 1.1+", "Austin")
        if not donors:
            return "No compatible donors found in sample data."
        ids = ", ".join(d["petId"] for d in donors)
        return f"Compatible available donors (Dog DEA 1.1+ Austin): {ids}"

    return (
        "Try: 'Where is blood unit BU-1001?' or 'Where is organ OG-44?' "
        "or 'Show lineage for BU-1001'."
    )


def main() -> int:
    question = " ".join(sys.argv[1:]) or "Where is blood unit BU-1001?"
    print(answer(question))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
