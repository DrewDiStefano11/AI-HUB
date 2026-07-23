#!/usr/bin/env python3
"""Dependency-free Task 000 repository and source-integrity validator."""
from __future__ import annotations

import csv, hashlib, json, re, struct, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE_COMMIT = "1f650367a77a5e76f85d049f5b88b4d9a75f05c2"
PDFS = sorted((ROOT / "assets/markups/pdf").glob("*.pdf"))
PNGS = sorted((ROOT / "assets").glob("**/*.png"))

OLD = {
    "assets/base/office-master.png": "8K image.png",
    **{f"assets/markups/pdf/{p.name}": p.name for p in PDFS},
    **{f"assets/sprites/source/{p.name}": f"Sprites/{p.name}" for p in (ROOT / "assets/sprites/source").glob("*.png")},
    **{f"assets/references/{p.name}": p.name for p in (ROOT / "assets/references").glob("*.png")},
}

def sha(data: bytes) -> str: return hashlib.sha256(data).hexdigest()
def old_bytes(path: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{SOURCE_COMMIT}:{path}"], cwd=ROOT)
def png_meta(data: bytes) -> dict:
    if data[:8] != b"\x89PNG\r\n\x1a\n": raise ValueError("invalid PNG")
    width, height, depth, colour = struct.unpack(">IIBB", data[16:26])
    return {"width": width, "height": height, "bitDepth": depth,
            "colorType": colour, "alpha": colour in (4, 6) or b"tRNS" in data}
def pdf_meta(data: bytes) -> dict:
    pages = len(re.findall(rb"/Type\s*/Page(?!s)\b", data))
    boxes = re.findall(rb"/MediaBox\s*\[\s*([\d.\-]+)\s+([\d.\-]+)\s+([\d.\-]+)\s+([\d.\-]+)", data)
    dims = sorted({(float(c)-float(a), float(d)-float(b)) for a,b,c,d in boxes})
    return {"pageCount": pages, "mediaBoxesPoints": dims}

def main() -> int:
    entries=[]
    for final, original in sorted(OLD.items()):
        path=ROOT/final; data=path.read_bytes(); prior=old_bytes(original)
        meta=png_meta(data) if path.suffix.lower()==".png" else pdf_meta(data)
        entries.append({"oldPath": original, "finalPath": final, "byteSize": len(data),
            "originalSha256": sha(prior), "finalSha256": sha(data),
            "integrityResult": "PASS" if prior==data else "FAIL", **meta})
    out={"schemaVersion":1,"sourceCommit":SOURCE_COMMIT,"generatedBy":"tools/audit/verify_repository.py",
         "entries":entries,"allIntegrityPassed":all(e["integrityResult"]=="PASS" for e in entries)}
    (ROOT/"artifacts/audit/asset-integrity.json").write_text(json.dumps(out,indent=2)+"\n")
    with (ROOT/"docs/DOOR_ACCESS.csv").open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f))
    ids=[r["door_id"] for r in rows]; expected=[f"D{i:02}" for i in range(1,48)]
    errors=[]
    if ids != expected: errors.append("door IDs are missing, duplicated, or out of order")
    required=["AGENTS.md","README.md",".agent/PLANS.md",".agent/plans/000-repository-audit.md",
      "docs/AI_HUB_MARKUP_LEGEND.md","docs/ANIMATION_MANIFEST.md","docs/DOOR_ACCESS.csv",
      "docs/INTERACTIONS.md","docs/PROJECT_OVERVIEW.md","docs/REPOSITORY_INVENTORY.md",
      "docs/MARKUP_ALIGNMENT_REPORT.md","assets/base/office-master.png"]
    errors += [f"missing {p}" for p in required if not (ROOT/p).is_file()]
    if len(PDFS)!=9: errors.append(f"expected 9 PDFs, found {len(PDFS)}")
    master=png_meta((ROOT/"assets/base/office-master.png").read_bytes())
    if (master["width"],master["height"]) != (8192,5460): errors.append("master dimensions invalid")
    print(json.dumps({"assets":len(entries),"pdfs":len(PDFS),"doors":len(rows),
      "manualReviewDoors":sum(r.get("manual_review_required","").lower()=="yes" for r in rows),
      "errors":errors},indent=2))
    return bool(errors)
if __name__ == "__main__": raise SystemExit(main())
