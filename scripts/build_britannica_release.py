#!/usr/bin/env python3
"""Build the ocr_5 tree from the Britannica Chandra 2 output.

Usage: python3 build_britannica_release.py OUTPUT_DIR REPO_DIR

OUTPUT_DIR holds <EB code>/<identifier>/ folders, each with <identifier>.md,
metadata.json and a COMPLETE flag (the layout of the Britannica OCR pipeline).
Writes REPO_DIR/text/<identifier>/<identifier>.md (copied unchanged),
REPO_DIR/text/<identifier>/<identifier>_metadata.json (the run's metadata,
without local paths) and REPO_DIR/manifest/volumes.tsv.
"""
import csv, json, os, re, shutil, sys
from pathlib import Path

src, repo = Path(sys.argv[1]), Path(sys.argv[2])
DROP = {"volume_dir"}  # local cluster paths
COLS = ["volume_id", "title", "date", "contributor", "source_url", "repository", "group",
        "edition", "volume", "alpha_range", "pages", "md_bytes", "ocr_engine", "ocr_config",
        "rights_at_source", "licence", "text_path"]

rows = []
for meta_path in sorted(src.glob("*/*/metadata.json")):
    vdir = meta_path.parent
    if not (vdir / "COMPLETE").exists():
        print("skip, not complete:", vdir, file=sys.stderr)
        continue
    m = json.loads(meta_path.read_text())
    vid = m["identifier"]
    md = vdir / f"{vid}.md"
    out = repo / "text" / vid
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(md, out / f"{vid}.md")
    (out / f"{vid}_metadata.json").write_text(
        json.dumps({k: v for k, v in m.items() if k not in DROP}, ensure_ascii=False, indent=1) + "\n")
    title = re.sub(r"\s*-\s*EB\.\d+\s*$", "", m["title"]).strip()
    c = m.get("chandra") or {}
    rows.append({
        "volume_id": vid,
        "title": title,
        "date": m.get("date_issued") or "",
        "contributor": "Encyclopaedia Britannica",
        "source_url": f"https://digital.nls.uk/{vid}",
        "repository": "National Library of Scotland",
        "group": m["eb_code"],
        "edition": m.get("edition_label") or "",
        "volume": m.get("volume_num") or m.get("volume_label") or "",
        "alpha_range": m.get("alpha_range") or "",
        "pages": m["n_pages"],
        "md_bytes": md.stat().st_size,
        "ocr_engine": "Chandra 2 (datalab-to/chandra-ocr-2)",
        "ocr_config": "page JPEGs via Chandra Python API, prompt %s, headers and footers kept, images not included; "
                      "page order from METS; %d of %d pages read" % (
                          c.get("prompt_type", "ocr_layout"), m.get("n_ocr_ok", 0), m["n_pages"]),
        "rights_at_source": m.get("rights") or "",
        "licence": "CC0-1.0",
        "text_path": f"text/{vid}/{vid}.md",
    })

(repo / "manifest").mkdir(exist_ok=True)
with open(repo / "manifest" / "volumes.tsv", "w", newline="") as f:
    w = csv.DictWriter(f, COLS, delimiter="\t", lineterminator="\n")
    w.writeheader()
    for r in sorted(rows, key=lambda r: (int(r["group"].split(".")[1]), str(r["volume"]).zfill(3), r["volume_id"])):
        w.writerow(r)
print(len(rows), "volumes,", sum(r["pages"] for r in rows), "pages,",
      round(sum(r["md_bytes"] for r in rows) / 1e6), "MB")
