"""Read-only structural checks. Semantic equivalence requires independent review."""
import argparse
import json
import re
import subprocess
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from jsonschema import Draft202012Validator
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
MD = MarkdownIt("commonmark").enable("table")
TEMPLATE_PLACEHOLDERS = {
    "READMEbasic/templates/README-template.md": {
        "CONTRIBUTING.md", "LICENSE", "architecture-doc", "canonical-doc-path", "path"
    }
}
KIND_SCHEMAS = {
    "rule_set": "rule-set", "profile": "profile", "page_type": "page-type",
    "pattern": "pattern", "component": "component", "token_catalog": "token-catalog",
    "vocabulary": "vocabulary", "evidence_sources": "evidence", "evidence_mappings": "evidence",
}


class UniqueLoader(yaml.SafeLoader):
    """Reject duplicate YAML keys instead of silently overwriting values."""


def unique_mapping(loader, node):
    loader.flatten_mapping(node)
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if key in result:
            raise ValueError(f"Duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node)
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)


def check_schema(record, schema, path, errors):
    for error in Draft202012Validator(schema).iter_errors(record):
        errors.append(f"{path}: {error.json_path}: {error.message}")


@lru_cache(maxsize=None)
def anchors(path):
    result = set()
    counts = {}
    text = path.read_text(encoding="utf-8")
    tokens = MD.parse(text)
    for i, token in enumerate(tokens):
        if token.type == "heading_open" and i + 1 < len(tokens):
            title = "".join(c.content for c in tokens[i + 1].children or [] if c.type in ("text", "code_inline")).lower()
            slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
            count = counts.get(slug, 0)
            counts[slug] = count + 1
            result.add(f"{slug}-{count}" if count else slug)
    result.update(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)', text))
    return result


def local_reference(origin, value, report):
    if value in TEMPLATE_PLACEHOLDERS.get(origin.relative_to(ROOT).as_posix(), set()):
        return
    url = urlsplit(value)
    if url.scheme or url.netloc or value.startswith("/"):
        return
    target = origin.parent / unquote(url.path) if url.path else origin
    resolved = target.resolve()
    if not resolved.is_relative_to(ROOT) or not resolved.exists():
        report.append(f"{origin.relative_to(ROOT)}: unresolved {value}")
        return
    if url.fragment and resolved.is_file() and resolved.suffix.lower() == ".md":
        fragment = unquote(url.fragment)
        if fragment not in anchors(resolved):
            report.append(f"{origin.relative_to(ROOT)}: unresolved anchor {value}")


def walk(value, parent=None):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from walk(child, key)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child, parent)
    elif isinstance(value, str):
        yield parent, value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--strict-links", action="store_true")
    args = parser.parse_args()
    errors = []
    link_issues = []
    for module in ("Wdbasic", "SEObasic"):
        root = ROOT / module / "agents"
        for path in sorted(root.rglob("*")):
            if path.suffix not in (".yaml", ".json") or not path.is_file():
                continue
            try:
                record = yaml.load(path.read_text(encoding="utf-8"), Loader=UniqueLoader)
                if not isinstance(record, dict):
                    raise ValueError("record must be a mapping")
                if path.name.endswith(".schema.json"):
                    Draft202012Validator.check_schema(record)
                    continue
                if path.name == "manifest.yaml":
                    check_schema(record, json.loads((root / "schemas/manifest.schema.json").read_text()), path.relative_to(ROOT), errors)
                elif path.name == "standard.yaml":
                    check_schema(record, {"type":"object","required":["spec_version","kind","id","authority_class","canonical_sources","authority"],"properties":{"kind":{"const":"standard_projection"},"canonical_sources":{"type":"array","minItems":1,"items":{"type":"string"}}}}, path.relative_to(ROOT), errors)
                elif record.get("kind") in KIND_SCHEMAS:
                    schema_path = root / "schemas" / (KIND_SCHEMAS[record["kind"]] + ".schema.json")
                    if schema_path.is_file():
                        check_schema(record, json.loads(schema_path.read_text()), path.relative_to(ROOT), errors)
                for key, value in walk(record):
                    if value.startswith(("../", "./")):
                        local_reference(path, value, errors)
                    elif path.name == "manifest.yaml" and re.match(r"^[\w-]+/.+\.(yaml|json)$", value):
                        local_reference(path, value, errors)
            except Exception as exc:
                errors.append(f"{path.relative_to(ROOT)}: {exc}")
    doc_root = ROOT / "DOCbasic" / "agents"
    check_schema(json.loads((doc_root / "rules.json").read_text()),
                 json.loads((doc_root / "rules.schema.json").read_text()),
                 "DOCbasic/agents/rules.json", errors)
    schema = json.loads((ROOT / "tooling/skills/schemas/skill.schema.json").read_text())
    for path in sorted(ROOT.glob("*/skill.yaml")):
        check_schema(json.loads(path.read_text()), schema, path.relative_to(ROOT), errors)
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    for name in tracked:
        if not name.endswith(".md"):
            continue
        path = ROOT / name
        if not path.is_file():
            continue
        for token in MD.parse(path.read_text(encoding="utf-8")):
            for child in token.children or []:
                if child.type in ("link_open", "image"):
                    target = child.attrGet("href" if child.type == "link_open" else "src")
                    if target:
                        local_reference(path, target, link_issues)
    for issue in sorted(set(link_issues)):
        print("LINK", issue)
    if args.strict_links:
        errors.extend(link_issues)
    for issue in errors:
        print("ERROR", issue)
    print(f"{len(errors)} blocking structural errors; {len(set(link_issues))} link findings")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
