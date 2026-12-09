#!/usr/bin/env python3
"""Automated CI audit verifying row counts, SHA-256 hashes, zero PII, zero secrets, and zero sealed rows."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = json.loads((ROOT / "datasets" / "manifest.json").read_text(encoding="utf-8"))

SECRET_RE = re.compile(r"(AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|tl_live_[A-Za-z0-9]{12,})")
SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def main() -> None:
    forbidden = [str(p) for p in ROOT.rglob("*") if "sealed" in p.name.lower() or "private_holdout" in p.name.lower()]
    assert not forbidden, f"Forbidden sealed files present: {forbidden}"

    total_rows = 0
    for item in MANIFEST["datasets"]:
        p = ROOT / "datasets" / item["file"]
        assert p.exists(), f"Missing dataset file: {p}"
        sha = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
        assert sha == item["sha256_16"], f"SHA mismatch on {p.name}: {sha} != {item['sha256_16']}"
        tbl = pq.read_table(p)
        assert tbl.num_rows == item["rows"], f"Row mismatch on {p.name}: {tbl.num_rows} != {item['rows']}"
        total_rows += tbl.num_rows
        for col in tbl.column_names:
            if "split" in col.lower():
                vals = {str(x).lower() for x in tbl[col].to_pylist()}
                assert not any("sealed" in v or "private_holdout" in v for v in vals), f"Sealed split in {p.name}"
            if str(tbl.schema.field(col).type) in ("string", "large_string"):
                blob = "\n".join(str(x) for x in tbl[col].to_pylist() if x is not None)
                assert not SECRET_RE.search(blob), f"Secret detected in {p.name}"
                assert not SSN_RE.search(blob), f"SSN detected in {p.name}"
                bad_em = [e for e in EMAIL_RE.findall(blob) if not e.lower().endswith((".invalid", ".example", ".test", ".local", "example.com"))]
                assert not bad_em, f"Real email PII detected in {p.name}: {bad_em[:3]}"

    assert total_rows == MANIFEST["total_parquet_rows"], f"Total row count mismatch: {total_rows}"
    print(f"DATASETS_AUDIT_GREEN: {len(MANIFEST['datasets'])} Parquet files, {total_rows:,} verified zero-PII rows")


if __name__ == "__main__":
    main()
