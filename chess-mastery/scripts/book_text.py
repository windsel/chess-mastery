#!/usr/bin/env python3
"""Extract a chess book PDF to text with page markers (===== PAGE n =====).

Use this when the distil references are not enough — e.g. to check an exact quote, a diagram
in words, or a game score the digest left out. Books are NOT shipped with the skill; put your
own copy in a `books/` folder beside SKILL.md (see books/README.md).

Text-layer PDFs: PyMuPDF get_text(). Scans: 200 dpi greyscale + tesseract with
OMP_THREAD_LIMIT=1 per worker (checkpointed per page).

Usage:
  python3 scripts/book_text.py book.pdf                 # -> book.txt beside the pdf
  python3 scripts/book_text.py book.pdf out.txt --ocr   # force OCR
  python3 scripts/book_text.py book.pdf out.txt --ocr --workers 6
  python3 scripts/book_text.py book.pdf out.txt --pages 1-40   # a slice only

Requires: pymupdf (`pip install pymupdf`); tesseract on PATH for --ocr.
"""
import argparse
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pymupdf


def has_text_layer(doc, probe=12):
    return sum(len(doc[i].get_text().strip()) for i in range(min(probe, len(doc)))) > 200


def extract_text(pdf, out, pages):
    doc = pymupdf.open(pdf)
    parts = []
    for n in pages:
        page = doc[n - 1]
        parts.append(f"===== PAGE {n} =====\n{page.get_text()}")
    doc.close()
    Path(out).write_text("\n".join(parts), encoding="utf-8")


def _ocr_chunk(args):
    pdf, first, last, outdir = args
    env = dict(os.environ, OMP_THREAD_LIMIT="1")
    doc = pymupdf.open(pdf)
    for n in range(first, last + 1):
        target = Path(outdir) / f"{n:05d}.txt"
        if target.exists() and target.stat().st_size:
            continue
        pix = doc[n - 1].get_pixmap(dpi=200, colorspace=pymupdf.csGRAY)
        png = Path(outdir) / f"{n:05d}.png"
        pix.save(str(png))
        txt = subprocess.run(
            ["tesseract", str(png), "stdout", "-l", "eng", "--psm", "3"],
            capture_output=True, text=True, env=env,
        ).stdout
        target.write_text(txt, encoding="utf-8")
        png.unlink(missing_ok=True)
    doc.close()
    return first, last


def extract_ocr(pdf, out, pages, workers=6):
    outdir = Path(tempfile.gettempdir()) / f"ocr-{Path(pdf).stem}"
    outdir.mkdir(exist_ok=True)
    pages = list(pages)
    chunk = max(1, len(pages) // (workers * 3))
    ranges = []
    i = 0
    while i < len(pages):
        grp = pages[i:i + chunk]
        ranges.append((pdf, grp[0], grp[-1], str(outdir)))
        i += chunk
    with ProcessPoolExecutor(max_workers=workers) as ex:
        for first, last in ex.map(_ocr_chunk, ranges):
            print(f"  ocr {first}-{last}", flush=True)
    parts = []
    for n in pages:
        p = outdir / f"{n:05d}.txt"
        parts.append(f"===== PAGE {n} =====\n{p.read_text(encoding='utf-8') if p.exists() else ''}")
    Path(out).write_text("\n".join(parts), encoding="utf-8")
    for p in outdir.glob("*"):
        p.unlink(missing_ok=True)
    outdir.rmdir()


def parse_pages(spec, total):
    if not spec:
        return list(range(1, total + 1))
    if "-" in spec:
        a, b = spec.split("-", 1)
        return list(range(int(a), min(int(b), total) + 1))
    return [int(spec)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--ocr", action="store_true")
    ap.add_argument("--text", action="store_true")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--pages", help="e.g. 1-40 or 12")
    a = ap.parse_args()
    out = a.out or str(Path(a.pdf).with_suffix(".txt"))
    doc = pymupdf.open(a.pdf)
    total = len(doc)
    pages = parse_pages(a.pages, total)
    use_ocr = a.ocr or (not a.text and not has_text_layer(doc))
    doc.close()
    if use_ocr:
        print(f"OCR {len(pages)}/{total} pages -> {out}")
        extract_ocr(a.pdf, out, pages, workers=a.workers)
    else:
        print(f"text layer {len(pages)}/{total} pages -> {out}")
        extract_text(a.pdf, out, pages)
    print("done:", out, Path(out).stat().st_size, "chars")


if __name__ == "__main__":
    main()
