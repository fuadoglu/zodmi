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
require(ids == [f"R{i:02}" for i in range(1, 17)], "Expected R01 to R16 in order")
schema = json.loads((ROOT / "contracts/reading-response.schema.json").read_text())
require(set(schema["required"]) == required, "Schema and fixtures disagree")
require(schema["then"]["required"] == ["body"], "Unlocked contract must require body")
require(schema["else"]["not"]["required"] == ["body"], "Locked contract must exclude body")
print("Handoff links, schema boundaries, fixtures and R01–R16 passed.")
