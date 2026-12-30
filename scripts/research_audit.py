#!/usr/bin/env python3
"""Backward-compatible import and command entry point."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cmr_audit import (
    EVIDENCE, SOURCE_TYPES, LICENCES, STATUSES, DATES, SLUG,
    RegisterError, load, valid_date, validate, gaps, render_matrix,
    render_report, main, profile_for_register,
)
_PROFILE = profile_for_register({"region": "AML"})
MUNICIPALITIES = _PROFILE["administrative_units"]
CATEGORIES = {item["id"]: item["name"] for item in _PROFILE["categories"]}
if __name__ == "__main__":
    raise SystemExit(main())
