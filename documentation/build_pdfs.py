"""Build architecture.pdf and data-flow.pdf from markdown sources."""

from __future__ import annotations

import re
from pathlib import Path

from fpdf import FPDF

DOC_ROOT = Path(__file__).resolve().parent


class DocPDF(FPDF):
    def footer(self) -> None:
        self.set_y(-15)
        self.set_x(self.l_margin)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, f"PawChain Knowledge Graph  |  Page {self.page_no()}/{{nb}}", align="C")


def clean(text: str) -> str:
    replacements = {
        "\u2014": "-",
        "\u2013": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2022": "-",
        "\u2192": "->",
        "\u2190": "<-",
        "\u00a0": " ",
        "**": "",
        "`": "",
    }
    for a, b in replacements.items():
        text = text.replace(a, b)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text.encode("latin-1", errors="replace").decode("latin-1")


def write_line(pdf: DocPDF, text: str, size: int = 10, style: str = "", family: str = "Helvetica") -> None:
    pdf.set_x(pdf.l_margin)
    pdf.set_font(family, style, size)
    pdf.set_text_color(30, 30, 30)
    width = pdf.epw
    # Wrap long unbroken strings for code/ascii
    safe = clean(text) if text else " "
    if family == "Courier" and len(safe) > 95:
        while safe:
            chunk, safe = safe[:95], safe[95:]
            pdf.set_x(pdf.l_margin)
            pdf.multi_cell(width, 4, chunk)
        return
    pdf.multi_cell(width, 5 if family != "Courier" else 4, safe)


def render_markdown(pdf: DocPDF, md_path: Path, title: str) -> None:
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(15, 23, 42)
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(pdf.epw, 10, clean(title))
    pdf.ln(2)
    y = pdf.get_y()
    pdf.set_draw_color(56, 189, 248)
    pdf.set_line_width(0.6)
    pdf.line(pdf.l_margin, y, pdf.l_margin + pdf.epw, y)
    pdf.ln(6)

    in_code = False
    for raw in md_path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip("\n")

        if line.startswith("```"):
            in_code = not in_code
            pdf.ln(2)
            continue

        if in_code:
            write_line(pdf, line if line.strip() else " ", size=7, family="Courier")
            continue

        if not line.strip():
            pdf.ln(2)
            continue

        if line.startswith("# "):
            continue
        if line.startswith("## "):
            pdf.ln(3)
            pdf.set_x(pdf.l_margin)
            pdf.set_font("Helvetica", "B", 13)
            pdf.set_text_color(15, 23, 42)
            pdf.multi_cell(pdf.epw, 7, clean(line[3:]))
            continue
        if line.startswith("### "):
            pdf.ln(2)
            pdf.set_x(pdf.l_margin)
            pdf.set_font("Helvetica", "B", 11)
            pdf.set_text_color(30, 41, 59)
            pdf.multi_cell(pdf.epw, 6, clean(line[4:]))
            continue
        if line.startswith("---"):
            pdf.ln(2)
            y = pdf.get_y()
            pdf.set_draw_color(200, 200, 200)
            pdf.line(pdf.l_margin, y, pdf.l_margin + pdf.epw, y)
            pdf.ln(3)
            continue
        if line.startswith("|") and set(line.replace("|", "").strip()) <= set("-: "):
            continue
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            write_line(pdf, " | ".join(cells), size=8)
            continue
        if re.match(r"^[-*]\s+", line):
            write_line(pdf, "- " + re.sub(r"^[-*]\s+", "", line), size=10)
            continue

        write_line(pdf, line, size=10)


def build(md_rel: str, pdf_rel: str, title: str) -> Path:
    md_path = DOC_ROOT / md_rel
    pdf_path = DOC_ROOT / pdf_rel
    pdf = DocPDF(format="A4")
    pdf.set_margins(16, 16, 16)
    pdf.alias_nb_pages()
    render_markdown(pdf, md_path, title)
    pdf.output(str(pdf_path))
    return pdf_path


def main() -> None:
    outs = [
        build(
            "architecture/architecture.md",
            "architecture/architecture.pdf",
            "PawChain Knowledge Graph - Architecture",
        ),
        build(
            "data-flow/data-flow.md",
            "data-flow/data-flow.pdf",
            "PawChain Knowledge Graph - Data Flow",
        ),
    ]
    for p in outs:
        print(f"Wrote {p}")


if __name__ == "__main__":
    main()
