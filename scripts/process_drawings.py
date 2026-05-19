#!/usr/bin/env python3
"""
process_drawings.py

Processes a construction drawing PDF set for the project-indexer skill.
Splits merged PDF into individual sheets, extracts text layer, renders images.

Usage:
    python scripts/process_drawings.py <input_pdf> [output_dir]

Output:
    0.ai-context/processed/
        SHEET-001.pdf
        SHEET-001.txt
        SHEET-001.png
        ...
"""

import sys
import os
from pathlib import Path


def process_drawings(input_pdf: str, output_dir: str = "0.ai-context/processed"):
    try:
        from pypdf import PdfReader, PdfWriter
    except ImportError:
        os.system("pip install pypdf --break-system-packages -q")
        from pypdf import PdfReader, PdfWriter

    try:
        import fitz
    except ImportError:
        os.system("pip install PyMuPDF --break-system-packages -q")
        import fitz

    input_path = Path(input_pdf)
    if not input_path.exists():
        print(f"Error: {input_pdf} not found")
        sys.exit(1)

    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    reader = PdfReader(str(input_path))
    doc = fitz.open(str(input_path))
    total = len(reader.pages)
    print(f"Processing {total} sheets from {input_path.name}...")

    stats = {"total": total, "with_text": 0, "scanned": 0, "sizes": []}

    for i, page in enumerate(reader.pages):
        sheet = f"SHEET-{i+1:03d}"

        # Individual PDF
        writer = PdfWriter()
        writer.add_page(page)
        pdf_out = out_path / f"{sheet}.pdf"
        with open(pdf_out, "wb") as f:
            writer.write(f)

        # Text extraction
        txt_out = out_path / f"{sheet}.txt"
        text = page.extract_text() or ""
        has_text = bool(text.strip())
        if has_text:
            stats["with_text"] += 1
        else:
            stats["scanned"] += 1

        with open(txt_out, "w", encoding="utf-8") as f:
            f.write(f"=== {sheet} — Text Layer ===\n\n")
            if has_text:
                f.write(text)
            else:
                f.write("[SCANNED DRAWING — no text layer. Visual analysis only. Flag as low confidence for quantities.]\n")

        # Image render
        fitz_page = doc[i]
        mat = fitz.Matrix(2.0, 2.0)
        pix = fitz_page.get_pixmap(matrix=mat, alpha=False)
        png_out = out_path / f"{sheet}.png"
        pix.save(str(png_out))

        size_kb = png_out.stat().st_size / 1024
        stats["sizes"].append(size_kb)
        print(f"  {sheet}: {'text+image' if has_text else 'IMAGE ONLY (scanned)'} | PNG {size_kb:.0f}KB")

    doc.close()

    print(f"\nDone: {total} sheets → {output_dir}/")
    print(f"  With text layer: {stats['with_text']}")
    print(f"  Scanned (image only): {stats['scanned']}")
    if stats["sizes"]:
        avg = sum(stats["sizes"]) / len(stats["sizes"])
        print(f"  Average image size: {avg:.0f}KB")
    return stats


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/process_drawings.py <input_pdf> [output_dir]")
        sys.exit(1)
    process_drawings(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "0.ai-context/processed")
