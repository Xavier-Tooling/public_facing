#!/usr/bin/env python3
"""Export flat CSV mirrors from array-of-objects JSON reference tables in datasets/."""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATASETS = ROOT / "datasets"
OUT_DIR = ROOT / "csv_mirrors"


def find_record_list(obj: object) -> list[dict] | None:
    if isinstance(obj, list) and obj and all(isinstance(x, dict) for x in obj):
        return obj
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k.startswith("$") or k in ("metadata", "sources", "notes"):
                continue
            if isinstance(v, list) and len(v) >= 2 and all(isinstance(x, dict) for x in v):
                return v
    return None


def main() -> int:
    OUT_DIR.mkdir(exist_ok=True)
    exported = 0
    for pkg in sorted(DATASETS.iterdir()):
        if not pkg.is_dir():
            continue
        for jf in sorted(pkg.glob("*.json")):
            if jf.name == "MANIFEST.json":
                continue
            data = json.loads(jf.read_text(encoding="utf-8"))
            rows = find_record_list(data)
            if not rows:
                continue
            keys: list[str] = []
            seen: set[str] = set()
            for r in rows:
                for k in r.keys():
                    if k not in seen:
                        seen.add(k)
                        keys.append(k)
            out_csv = OUT_DIR / f"{pkg.name}__{jf.stem}.csv"
            with out_csv.open("w", encoding="utf-8", newline="") as fh:
                writer = csv.DictWriter(fh, fieldnames=keys)
                writer.writeheader()
                for r in rows:
                    flat = {
                        k: (json.dumps(r.get(k), ensure_ascii=False) if isinstance(r.get(k), (dict, list)) else r.get(k, ""))
                        for k in keys
                    }
                    writer.writerow(flat)
            exported += 1
    print(f"Exported {exported} flat CSV mirrors into {OUT_DIR.name}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
