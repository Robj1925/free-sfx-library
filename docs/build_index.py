#!/usr/bin/env python3
"""Build docs/sounds.json (the browser's index) from CATALOG.csv. Run after CATALOG.csv changes."""
import csv, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(root / "CATALOG.csv", newline="")))
sources = sorted({r["source"] for r in rows})
cats = sorted({r["category"] for r in rows})
si = {s: i for i, s in enumerate(sources)}
ci = {c: i for i, c in enumerate(cats)}
items = []
for r in rows:
    p = r["path"]
    prefix = f"sounds/{r['source']}/"
    rel = p[len(prefix):] if p.startswith(prefix) else p
    items.append([rel, si[r["source"]], ci[r["category"]],
                  round(float(r["duration_s"] or 0), 2), int(r["channels"] or 0)])
out = {"repo": "Robj1925/free-sfx-library", "branch": "main",
       "sources": sources, "categories": cats, "items": items}
(root / "docs" / "sounds.json").write_text(json.dumps(out, separators=(",", ":")))
print(f"{len(items)} sounds, {len(sources)} sources, {len(cats)} categories")
