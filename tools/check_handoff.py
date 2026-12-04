"""Offline checks for the implementation handoff. Run from any directory."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise SystemExit(message)


for doc in ROOT.rglob("*.md"):
    if any(p in {"node_modules", ".git", "dist"} for p in doc.parts):
        continue
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", doc.read_text()):
        if "://" not in target and not target.startswith(("#", "mailto:")):
            require((doc.parent / target.split("#")[0]).exists(), f"Broken link in {doc}: {target}")

cases = json.loads((ROOT / "fixtures/readings.json").read_text())
required = {"id", "kind", "localDay", "locale", "teaser", "unlocked"}
for case in cases.values():
    expected = required | ({"body"} if case["unlocked"] else set())
    require(case.keys() == expected, "Unexpected sample response fields")
    require(case["kind"] in {"personal", "pair", "compatibility"}, "Unknown reading kind")

locked, opened = cases["locked"], cases["unlocked"]
require(not locked["unlocked"] and opened["unlocked"], "Expected both entitlement states")
require(all(locked[k] == opened[k] for k in required - {"unlocked"}), "Unlock changed the reading")
require(cases["pairLocked"]["id"] != cases["compatibilityLocked"]["id"], "Pair rights must be distinct")
matrix = (ROOT / "docs/ACCEPTANCE.md").read_text()
ids = re.findall(r"^\| (R\d+) \|", matrix, re.MULTILINE)
require(ids == [f"R{i:02}" for i in range(1, 23)], "Expected R01 to R22 in order")
schema = json.loads((ROOT / "contracts/reading-response.schema.json").read_text())
require(set(schema["required"]) == required, "Schema and fixtures disagree")
require(schema["then"]["required"] == ["body"], "Unlocked contract must require body")
require(schema["else"]["not"]["required"] == ["body"], "Locked contract must exclude body")
roster = json.loads((ROOT / "config/locales.json").read_text())
tags = [entry["tag"] for entry in roster["locales"]]
require(len(tags) == 32 and len(set(tags)) == 32, "Expected 32 unique proposed locales")
require(set(roster["pilot"]) <= set(tags), "Pilot languages must belong to release roster")
for entry in roster["locales"]:
    expected_direction = "rtl" if entry["tag"] in {"ar", "fa", "he"} else "ltr"
    require(entry["direction"] == expected_direction, "Invalid locale direction")
require(roster["status"] == "proposed-release-roster", "Do not confuse proposal with active coverage")
for stage in range(7):
    for path in ("docs/STATUS.md", "docs/DELIVERY.md"):
        require(f"| M{stage}" in (ROOT / path).read_text(), f"Missing M{stage} in {path}")
for path in ("docs/DECISIONS.md", "docs/AGENT-METHOD.md", "docs/STATUS.md"):
    require((ROOT / path).is_file(), f"Missing {path}")
print("Handoff links, field boundaries, fixtures, R01–R22, M0–M6 and 32 proposed locales passed.")
