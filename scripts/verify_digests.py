#!/usr/bin/env python3
"""Verify SHA256SUMS and primary digest. Stdlib only, full 64-hex."""
import hashlib, json, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
sums = (root/"SHA256SUMS").read_text().splitlines()
bad = 0
for line in sums:
    digest, rel = line.split("  ", 1)
    actual = hashlib.sha256((root/rel).read_bytes()).hexdigest()
    ok = actual == digest
    bad += 0 if ok else 1
    print(f"{'OK' if ok else 'MISMATCH'} {actual}  {rel}")
primary = hashlib.sha256((root/"SHA256SUMS").read_bytes()).hexdigest()
manifest = json.loads((root/"manifest.json").read_text())
match = manifest.get("primary_digest") == primary
print(f"PRIMARY_DIGEST sha256(SHA256SUMS)={primary}")
print(f"manifest_primary_digest_match: {'YES' if match else 'NO'}")
print(f"SUMMARY mismatches={bad}")
sys.exit(0 if bad == 0 and match else 1)
