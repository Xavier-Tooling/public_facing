#!/usr/bin/env python3
"""Verify SHA-256 checksums for all JSON datasets across datasets/*/MANIFEST.json."""

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    manifests = sorted((ROOT / "datasets").glob("*/MANIFEST.json"))
    if not manifests:
        print("ERROR: no MANIFEST.json files found under datasets/", file=sys.stderr)
        return 1
    total = 0
    failed = 0
    for mp in manifests:
        data = json.loads(mp.read_text(encoding="utf-8"))
        for entry in data.get("files", []):
            total += 1
            target = mp.parent / entry["path"]
            if not target.exists():
                print(f"MISSING: {target.relative_to(ROOT)}", file=sys.stderr)
                failed += 1
                continue
            actual = hashlib.sha256(target.read_bytes()).hexdigest()
            if actual != entry["sha256"]:
                print(f"MISMATCH: {target.relative_to(ROOT)}", file=sys.stderr)
                failed += 1
            else:
                print(f"OK: {target.relative_to(ROOT)} ({entry['bytes']} bytes)")
    if failed:
        return 1
    print(f"All {total} datasets across {len(manifests)} packages verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
