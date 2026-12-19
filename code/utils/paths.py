"""Central path resolution for the replication pipeline."""
from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _setting(name: str) -> str:
    """Return a setting: environment variable first, then ``.env`` in the repository root, else ''."""
    value = os.environ.get(name, "").strip()
    if value:
        return value
    dotenv = ROOT / ".env"
    if dotenv.is_file():
        for line in dotenv.read_text(encoding="utf-8").splitlines():
            key, sep, val = line.strip().partition("=")
            if sep and key.strip() == name:
                return val.strip().strip("'\"")
    return ""


# DATA_ROOT: folder holding the data tiers. Defaults to ``data/`` inside the repository;
# a relative value is read from the repository root.
DATA_ROOT = (ROOT / (_setting("DATA_ROOT") or "data")).resolve()

# Data tiers
DATA_SOURCE       = DATA_ROOT / "source"
DATA_RAW          = DATA_ROOT / "raw"
DATA_INTERMEDIATE = DATA_ROOT / "intermediate"
DATA_FINAL        = DATA_ROOT / "final"

# Source data subdirs
BOOK_TABLES       = DATA_SOURCE / "book_tables"
EXTERNAL_STUDIES  = DATA_SOURCE / "external_studies"
CONCORDANCES      = DATA_SOURCE / "concordances"

# Alias for backward compatibility / Wave 4 imports
EXTERNAL_STUDIES_DIR = EXTERNAL_STUDIES

# Validation outputs
VALIDATION_DIR    = DATA_INTERMEDIATE / "validation"

# Top-level artifacts
REGISTRY          = ROOT / "series_registry.json"
LEDGER            = ROOT / "ANU_LEDGER.json"
PIPELINE_STATE    = ROOT / "PIPELINE_STATE.json"

# Research and docs
RESEARCH_DIR      = ROOT / "research"
DOCS_SERIES       = ROOT / "docs" / "series"

# Output directories
CHOPPED_DIR       = ROOT / "chopped"
EXTENBOOKS_DIR    = ROOT / "extenbooks"
