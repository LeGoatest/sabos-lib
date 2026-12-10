"""Read-only DOCbasic projection and local-link checks."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
errors = []
registry = json.loads((ROOT / "agents/rules.json").read_text(encoding="utf-8"))
expected = {"spec_version": "0.1.0", "kind": "standard_projection",
            "id": "docbasic", "authority_class": "canonical_projection"}
for key, value in expected.items():
    if registry.get(key) != value:
        errors.append(f"Invalid registry field: {key}")
sources = registry.get("canonical_sources", [])
headings = {}
for source in sources:
    path = ROOT / source
    if not path.is_file() or not path.resolve().is_relative_to(ROOT / "docs/contracts"):
        errors.append(f"Invalid canonical source: {source}")
        continue
    matches = list(re.finditer(r"^### (DOC-(?:WRITE|INT)-\d{3}) — (.+)$",
                               path.read_text(encoding="utf-8"), re.M))
    for match in matches:
        identifier, title = match.groups()
        if identifier in headings:
            errors.append(f"Duplicate canonical ID: {identifier}")
        headings[identifier] = (source, title)
seen = set()
for rule in registry.get("rules", []):
    identifier = rule.get("id", "")
    if not re.fullmatch(r"DOC-(?:WRITE|INT)-\d{3}", identifier) or identifier in seen:
        errors.append(f"Invalid or duplicate rule ID: {identifier}")
    seen.add(identifier)
    if headings.get(identifier) != (rule.get("source"), rule.get("title")):
        errors.append(f"Missing or mismatched canonical heading: {identifier}")
    if rule.get("effect") not in {"require", "forbid", "allow", "inform"}:
        errors.append(f"Invalid effect: {identifier}")
    if rule.get("strength") not in {"must", "should", "may"}:
        errors.append(f"Invalid strength: {identifier}")
    elif identifier in headings:
        source = ROOT / headings[identifier][0]
        section = source.read_text(encoding="utf-8").split(f"### {identifier} — ", 1)[1].split("\n### ", 1)[0]
        if not re.search(r"\b" + rule["strength"].upper() + r"\b", section):
            errors.append(f"Missing keyword in canonical section: {identifier}")
    if rule.get("scope") != "new_or_materially_revised_technical_documentation":
        errors.append(f"Invalid scope: {identifier}")
    if rule.get("validation", {}).get("mode") not in {"structural", "deterministic", "semantic", "external", "mixed"}:
        errors.append(f"Invalid mode: {identifier}")
if seen != set(headings):
    errors.append(f"Unprojected canonical headings: {sorted(set(headings) - seen)}")
for path in ROOT.rglob("*.md"):
    content = re.sub(r"^```.*?^```.*?$", "", path.read_text(encoding="utf-8"), flags=re.M | re.S)
    for match in re.finditer(r"\]\(([^\s)]+)\)", content):
        target = match.group(1)
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
            continue
        relative = unquote(target.split("#", 1)[0])
        resolved = (path.parent / relative).resolve()
        if not resolved.is_relative_to(REPO) or not resolved.exists():
            errors.append(f"{path.relative_to(REPO)}: missing local link {target}")
for error in errors:
    print(error, file=sys.stderr)
print(f"DOCbasic: {len(seen)} rules; {len(errors)} structural finding(s).")
sys.exit(bool(errors))
