#!/usr/bin/env python3
"""Offline integrity checks for the CIVILIZATION 10,000 research archive.

This checks document structure and local navigation only. It does not verify
scientific truth, DOI resolution, source quality, peer review, or conclusions.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
REQUIRED_FILES = [
    "D3_PRIMARY_THEORY_PREDICTION_REGISTER_2027-01-02.md",
    "D3_AI_CONSCIOUSNESS_INDICATOR_AUDIT_2027-01-02.md",
    "C10K_DEEP_TIME_CIVILIZATION_SCENARIO_METHOD_2027-01-02.md",
    "RESEARCH_PROGRAMME_2027.md",
    "EXPANDED_INTERNATIONAL_RESEARCH_LANDSCAPE_SOURCE_MAP_2027-01-02.md",
    "C10K_SOURCE_LEVEL_EVIDENCE_DOSSIERS_R02_R03_R05_2027-01-02.md",
    "C10K_GLOBAL_EVIDENCE_COVERAGE_AND_TRANSLATION_MATRIX_2027-01-02.md",
    "HUMAN_ORIGINS_ATLAS_GLOBAL_RESEARCH_FRAMEWORK_2027-01-02.md",
    "C10K_R02_AFRICAN_ORIGINS_SITE_TIME_EVIDENCE_REGISTER_2027-01-02.md",
]
REQUIRED_METADATA = ("**Document ID:**", "**Version:**", "**Status:**")
errors = []

def fail(message):
    errors.append(message)

if not README.exists():
    fail("README.md is missing")
else:
    readme = README.read_text(encoding="utf-8")
    for name in REQUIRED_FILES:
        if f"]({name})" not in readme:
            fail(f"README.md does not index {name}")

for name in REQUIRED_FILES:
    path = ROOT / name
    if not path.is_file():
        fail(f"Required research file is missing: {name}")
        continue
    text = path.read_text(encoding="utf-8")
    for marker in REQUIRED_METADATA:
        if marker not in text:
            fail(f"{name}: missing metadata field {marker}")
    if len(text.strip()) < 1000:
        fail(f"{name}: content unexpectedly short")
    if not re.search(r"^# .+", text, flags=re.MULTILINE):
        fail(f"{name}: missing top-level Markdown heading")

# Validate local Markdown links in README and the new research documents.
for name in ["README.md", *REQUIRED_FILES]:
    path = ROOT / name
    if not path.is_file():
        continue
    text = path.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
        target = target.strip()
        if not target or target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        local = target.split("#", 1)[0]
        if not local:
            continue
        resolved = (path.parent / local).resolve()
        if ROOT.resolve() not in resolved.parents and resolved != ROOT.resolve():
            fail(f"{name}: local link escapes repository: {target}")
        elif not resolved.exists():
            fail(f"{name}: broken local link: {target}")

if errors:
    print("Research integrity gate: FAILED")
    for error in errors:
        print(f" - {error}")
    sys.exit(1)

print("Research integrity gate: PASSED")
print(f"Validated {len(REQUIRED_FILES)} research documents and local links in README/research files.")
print("Scope: document integrity only; scientific claims and external sources require human review.")
