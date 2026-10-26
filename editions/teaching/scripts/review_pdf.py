#!/usr/bin/env python3
"""Render a teaching-edition PDF and make numbered visual-review sheets.

Run with the bundled Python (Pillow required). Sheets aid navigation; inspect
individual page PNGs whenever a formula, diagram, or crowded frame needs detail.
All generated files stay in this edition's ignored build directory.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--name", required=True)
    parser.add_argument("--dpi", type=int, default=110)
    parser.add_argument("--columns", type=int, default=2)
    parser.add_argument("--rows", type=int, default=3)
    args = parser.parse_args()
    pdf = args.pdf.resolve()
    if not pdf.is_relative_to(ROOT) or not pdf.is_file():
        parser.error("PDF must exist inside the teaching edition")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.name):
        parser.error("name must contain only letters, digits, underscores, hyphens")
    if not (72 <= args.dpi <= 250 and 1 <= args.columns <= 4 and 1 <= args.rows <= 6):
        parser.error("use 72-250 dpi, 1-4 columns, and 1-6 rows")
    dest = ROOT / "build" / "visual" / args.name
    dest.mkdir(parents=True, exist_ok=True)
    for stale in [*dest.glob("page-*.png"), *dest.glob("sheet-*.png")]:
        stale.unlink()
    tool = shutil.which("pdftoppm")
    if tool is None:
        parser.error("pdftoppm is required")
    subprocess.run([tool, "-r", str(args.dpi), "-png", str(pdf), str(dest / "page")], check=True)
    pages = sorted(dest.glob("page-*.png"), key=lambda p: int(p.stem.split("-")[-1]))
    per_sheet = args.columns * args.rows
    cell_w, label_h, gap = 800, 28, 14
    cell_h = 0
    for path in pages:
        with Image.open(path) as im:
            cell_h = max(cell_h, round(im.height * cell_w / im.width))
    sheets = []
    for offset in range(0, len(pages), per_sheet):
        group = pages[offset:offset + per_sheet]
        used_rows = (len(group) + args.columns - 1) // args.columns
        sheet = Image.new("RGB", (args.columns * (cell_w + gap) + gap,
                                  used_rows * (cell_h + label_h + gap) + gap), "#dddddd")
        draw = ImageDraw.Draw(sheet)
        for index, path in enumerate(group):
            x = gap + (index % args.columns) * (cell_w + gap)
            y = gap + (index // args.columns) * (cell_h + label_h + gap)
            draw.text((x, y + 5), f"{args.name} | PDF page {offset + index + 1}", fill="black")
            with Image.open(path) as im:
                im.thumbnail((cell_w, cell_h))
                sheet.paste(im.convert("RGB"), (x, y + label_h))
        output = dest / f"sheet-{offset // per_sheet + 1:02d}.png"
        sheet.save(output)
        sheets.append(str(output.relative_to(ROOT)))
    manifest = {
        "pdf": str(pdf.relative_to(ROOT)),
        "sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
        "pages": len(pages), "dpi": args.dpi,
        "page_images": [str(p.relative_to(ROOT)) for p in pages],
        "sheets": sheets,
        "note": "Rendering evidence only; human/agent inspection must be recorded separately.",
    }
    (dest / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps({"pages": len(pages), "directory": str(dest), "sheets": sheets}, indent=2))


if __name__ == "__main__":
    main()
