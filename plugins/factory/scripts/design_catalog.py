#!/usr/bin/env python3
"""Retrieve pinned, contextual design candidates without network or side effects."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

CATALOG_DIR = Path(__file__).resolve().parents[1] / "references/design/catalog"
KINDS = (
    "directions", "types", "palettes", "heroes", "sections", "sites",
    "app-styles", "app-shells", "app-patterns", "app-kinds",
)
MODES = ("any", "operate", "persuade", "read", "experience")
MAX_LIMIT = 25
MAX_SHOW = 3
MAX_OUTPUT_BYTES = 65_536
COMMIT = "12af471f627f866411b4bd785b19646d3672784c"
SOURCE_FILES = {"directions.json", "type.json", "palettes.json", "heroes.json", "sections.json", "sites.json", "app.json"}
REQUIRED = {
    "directions": {"factory_family": str, "fit": dict, "grammar": dict, "compatibility": dict},
    "types": {"type_class": str, "display_font": dict, "text_font": dict, "scale": dict, "grammar": str},
    "palettes": {"roles": dict, "fields": list, "tags": list, "grammar": str},
    "heroes": {"direction_ids": list, "fit": dict, "grammar": dict},
    "sections": {"direction_ids": list, "role": str, "tags": list, "grammar": dict},
    "sites": {"source_url": str, "observations": dict, "source_reported_score": (int, float)},
    "app-styles": {"fit": dict, "grammar": dict, "tokens": dict, "shell_id": str, "shell_alternative_ids": list},
    "app-shells": {"fit": dict, "geometry": dict, "grammar": dict},
    "app-patterns": {"fit": dict, "grammar": dict, "source_house_pattern": bool},
    "app-kinds": {"style_ids": list, "screens": list, "grammar": str},
}


class CatalogError(ValueError):
    pass


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise CatalogError(f"Cannot read {path.name}: {error}") from error


def manifest():
    value = read_json(CATALOG_DIR / "manifest.json")
    if not isinstance(value, dict) or value.get("schema_version") != 1 or value.get("commit") != COMMIT:
        raise CatalogError("Invalid catalogue manifest version or source commit")
    if not isinstance(value.get("datasets"), dict) or set(value["datasets"]) != set(KINDS):
        raise CatalogError("Manifest must declare the fixed catalogue kinds")
    for kind, item in value["datasets"].items():
        if (not isinstance(item, dict) or item.get("file") != f"{kind}.json"
                or type(item.get("records")) is not int or item["records"] < 1
                or not re.fullmatch(r"[0-9a-f]{64}", str(item.get("sha256", "")))
                or not re.fullmatch(r"[0-9a-f]{64}", str(item.get("canonical_sha256", "")))):
            raise CatalogError(f"Invalid manifest entry for {kind}")
    if not isinstance(value.get("source_files"), dict) or set(value["source_files"]) != SOURCE_FILES:
        raise CatalogError("Manifest must declare the pinned source files")
    for name, item in value["source_files"].items():
        if (not isinstance(item, dict) or item.get("path") != f"skills/taste-skill/library/{name}"
                or not re.fullmatch(r"[0-9a-f]{64}", str(item.get("sha256", "")))):
            raise CatalogError(f"Invalid pinned source entry: {name}")
    if any(item.get("source_file") not in SOURCE_FILES for item in value["datasets"].values()):
        raise CatalogError("Dataset refers to an unknown pinned source file")
    if not isinstance(value.get("unresolved_references"), list):
        raise CatalogError("Manifest must declare unresolved source references")
    return value


def validate_payload(data, kind):
    if not isinstance(data, dict) or data.get("schema_version") != 1 or data.get("kind") != kind:
        raise CatalogError(f"Invalid {kind} envelope")
    source = data.get("source")
    if not isinstance(source, dict) or source.get("commit") != COMMIT or source.get("license") != "MIT":
        raise CatalogError(f"Invalid {kind} source provenance")
    if (not isinstance(data.get("usage"), dict)
            or set(data["usage"]) != {"authority", "values", "pointers", "runtime"}
            or not all(isinstance(v, str) and v.strip() for v in data["usage"].values())):
        raise CatalogError(f"Invalid {kind} usage boundaries")
    modes = data.get("eligible_modes")
    if not isinstance(modes, list) or not modes or any(v not in MODES[1:] for v in modes):
        raise CatalogError(f"Invalid {kind} mode scope")
    records = data.get("records")
    if not isinstance(records, list) or not records:
        raise CatalogError(f"{kind} must contain records")
    seen = set()
    for record in records:
        if not isinstance(record, dict):
            raise CatalogError(f"Invalid {kind} record")
        identity = record.get("id")
        if not isinstance(identity, str) or not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", identity):
            raise CatalogError(f"Invalid {kind} record ID")
        if identity in seen:
            raise CatalogError(f"Duplicate {kind} ID: {identity}")
        seen.add(identity)
        if not isinstance(record.get("name"), str) or not record["name"].strip():
            raise CatalogError(f"Missing {kind} record name: {identity}")
        for key, expected in REQUIRED[kind].items():
            if not isinstance(record.get(key), expected):
                raise CatalogError(f"Invalid {kind}/{identity} field: {key}")
        if kind == "sites" and type(record["source_reported_score"]) not in (int, float):
            raise CatalogError(f"Invalid source-reported score: {identity}")
        if kind == "sites" and not discovery_url(record["source_url"]):
            raise CatalogError(f"Invalid site discovery URL: {identity}")
        for key in ("source_site_ids", "direction_ids", "shell_alternative_ids", "style_ids"):
            values = record.get(key, [])
            if not isinstance(values, list) or not all(isinstance(v, str) and v for v in values):
                raise CatalogError(f"Invalid {kind}/{identity} reference list: {key}")
        if kind == "types":
            if not isinstance(record.get("discovery_urls"), list) or not all(discovery_url(url) for url in record["discovery_urls"]):
                raise CatalogError(f"Invalid type discovery URLs: {identity}")
            for role in ("display_font", "text_font"):
                font = record[role]
                if "css" in font or not all(isinstance(font.get(k), str) for k in ("family", "provider", "settings")):
                    raise CatalogError(f"Invalid font metadata: {identity}/{role}")
                if not isinstance(font.get("weights"), list) or not all(type(v) is int for v in font["weights"]):
                    raise CatalogError(f"Invalid font weights: {identity}/{role}")
                urls = font.get("discovery_urls")
                if not isinstance(urls, list) or not all(discovery_url(url) for url in urls):
                    raise CatalogError(f"Invalid font discovery URLs: {identity}/{role}")
        grammar = record.get("grammar")
        fields = {"directions": ("idea", "composition", "typography", "colour", "imagery", "pitfalls"),
                  "heroes": ("blueprint", "phone", "headline"),
                  "sections": ("blueprint", "phone"), "app-shells": ("blueprint", "phone"),
                  "app-patterns": ("blueprint", "phone"), "app-styles": ("idea", "signature")}.get(kind, ())
        if any(not isinstance(grammar.get(key), str) or not grammar[key].strip() for key in fields):
            raise CatalogError(f"Incomplete candidate grammar: {kind}/{identity}")
    return data


def discovery_url(value):
    if not isinstance(value, str):
        return False
    try:
        parsed = urlsplit(value)
    except ValueError:
        return False
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


def load(kind):
    if kind not in KINDS:
        raise CatalogError(f"Unknown kind {kind!r}; choose {', '.join(KINDS)}")
    index_data = manifest()
    index = index_data["datasets"][kind]
    # The command never accepts a path or trusts a filename from the manifest.
    path = CATALOG_DIR / f"{kind}.json"
    if index.get("file") != path.name:
        raise CatalogError(f"Invalid fixed dataset filename for {kind}")
    data = validate_payload(read_json(path), kind)
    original = index_data["source_files"].get(index.get("source_file"))
    if (not isinstance(original, dict) or data["source"].get("file") != original.get("path")
            or data["source"].get("sha256") != original.get("sha256")):
        raise CatalogError(f"{kind} provenance differs from its pinned source manifest")
    canonical = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    if hashlib.sha256(canonical).hexdigest() != index.get("canonical_sha256"):
        raise CatalogError(f"{kind} content differs from its provenance manifest")
    if len(data["records"]) != index.get("records"):
        raise CatalogError(f"{kind} record count differs from its manifest")
    return data


def references(kind, record):
    for field, target in (("source_site_ids", "sites"), ("direction_ids", "directions"),
                          ("shell_alternative_ids", "app-shells"), ("style_ids", "app-styles")):
        for identity in record.get(field, []):
            yield {"kind": kind, "id": record["id"], "field": field, "target_kind": target, "target_id": identity}
    if "shell_id" in record:
        yield {"kind": kind, "id": record["id"], "field": "shell_id", "target_kind": "app-shells", "target_id": record["shell_id"]}
    if kind == "app-patterns":
        for identity in record["fit"].get("kinds", []):
            yield {"kind": kind, "id": record["id"], "field": "fit.kinds", "target_kind": "app-kinds", "target_id": identity}


def validate_all():
    packs = {kind: load(kind) for kind in KINDS}
    identities = {kind: {r["id"] for r in pack["records"]} for kind, pack in packs.items()}
    unresolved = [ref for kind, pack in packs.items() for row in pack["records"]
                  for ref in references(kind, row) if ref["target_id"] not in identities[ref["target_kind"]]]
    canonical = lambda rows: sorted(json.dumps(row, sort_keys=True) for row in rows)
    if canonical(unresolved) != canonical(manifest()["unresolved_references"]):
        raise CatalogError("Cross-references differ from the declared source limitations")
    classes = {r["type_class"] for r in packs["types"]["records"]}
    palette_tags = {tag for r in packs["palettes"]["records"] for tag in r["tags"]}
    section_tags = {tag for r in packs["sections"]["records"] for tag in r["tags"]}
    for row in packs["directions"]["records"]:
        for field, known in (("type_classes", classes), ("palette_tags", palette_tags), ("section_tags", section_tags)):
            values = row["compatibility"].get(field)
            if not isinstance(values, list) or any(v not in known for v in values):
                raise CatalogError(f"Unknown compatibility value: directions/{row['id']}/{field}")
    return {"counts": {kind: len(pack["records"]) for kind, pack in packs.items()},
            "declared_unresolved_references": unresolved, "source_commit": COMMIT}


def strings(value):
    if isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)
    elif isinstance(value, (str, int, float)):
        yield str(value)


def tags(record):
    values = {key: record[key] for key in ("tags", "type_class", "factory_family", "role", "shape", "archetype", "direction_ids", "screens", "fit", "compatibility") if key in record}
    if "observations" in record:
        values["site"] = {key: record["observations"][key] for key in ("kind", "mood", "archetype") if key in record["observations"]}
    return {v.casefold() for v in strings(values)}


def summary(record):
    value = {key: record[key] for key in ("id", "name", "factory_family", "type_class", "role", "shape", "tags", "fit", "source_url") if key in record}
    grammar = record.get("grammar", record.get("observations", {}))
    if isinstance(grammar, dict):
        lead = next((grammar[k] for k in ("idea", "blueprint", "signature") if isinstance(grammar.get(k), str)), "")
    else:
        lead = grammar
    lead = " ".join(str(lead).split())
    value["summary"] = lead[:220] + ("…" if len(lead) > 220 else "")
    return value


def retrieve(kind, query=None, mode="any", required_tags=(), limit=8, offset=0, ids=None):
    if mode not in MODES or not 1 <= limit <= MAX_LIMIT or offset < 0:
        raise CatalogError("Invalid mode, limit (1–25), or offset (0 or greater)")
    pack = load(kind)
    rows = sorted(pack["records"], key=lambda r: r["id"])
    full = ids is not None
    if full:
        if not 1 <= len(ids) <= MAX_SHOW or len(set(ids)) != len(ids):
            raise CatalogError("show requires one to three distinct IDs")
        lookup = {r["id"]: r for r in rows}
        missing = [identity for identity in ids if identity not in lookup]
        if missing:
            raise CatalogError(f"Unknown {kind} ID(s): {', '.join(missing)}")
        selected = [lookup[identity] for identity in ids]
        total = len(selected)
    else:
        if query is not None and not query.strip():
            raise CatalogError("find requires a nonblank query")
        terms = query.casefold().split() if query is not None else []
        wanted = {tag.casefold() for tag in required_tags}
        rows = [row for row in rows if (mode == "any" or mode in pack["eligible_modes"])
                and wanted.issubset(tags(row))
                and all(term in " ".join(strings(row)).casefold() for term in terms)]
        total = len(rows)
        selected = rows[offset:offset + limit]
    selected_ids = {row["id"] for row in selected}
    result = {"kind": kind, "role": pack["role"], "eligible_modes": pack["eligible_modes"],
              "source": pack["source"], "usage": pack["usage"], "mode_filter": mode,
              "total": total, "returned": len(selected), "offset": 0 if full else offset,
              "next_offset": None if full or offset + len(selected) >= total else offset + len(selected),
              "records": selected if full else [summary(row) for row in selected],
              "unresolved_references": [ref for ref in manifest()["unresolved_references"] if ref["kind"] == kind and ref["id"] in selected_ids]}
    if mode != "any" and mode not in pack["eligible_modes"]:
        result["scope_note"] = "This dataset has no candidates in that mode; use its declared scope or the relevant app-* kinds."
    if mode == "read":
        result["scope_note"] = "Page grammar can inform the document frame; retain comprehension, reading order, familiar navigation, and a calm reading column."
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, epilog="Kinds: " + ", ".join(KINDS))
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("list", "find"):
        command = commands.add_parser(name, help="Bounded summaries in stable ID order")
        command.add_argument("kind")
        if name == "find":
            command.add_argument("query", help="All space-separated terms must occur in record values")
        command.add_argument("--mode", choices=MODES, default="any")
        command.add_argument("--tag", action="append", default=[], help="Exact structured tag; repeat to require all")
        command.add_argument("--limit", type=int, default=8)
        command.add_argument("--offset", type=int, default=0)
    show = commands.add_parser("show", help="Full candidate/reference data for one to three IDs")
    show.add_argument("kind")
    show.add_argument("ids", nargs="+")
    commands.add_parser("validate", help="Validate packaged data, hashes, schemas and declared cross-references")
    args = parser.parse_args(argv)
    try:
        if args.command == "validate":
            value = validate_all()
        elif args.command == "show":
            value = retrieve(args.kind, ids=args.ids)
        else:
            value = retrieve(args.kind, query=getattr(args, "query", None), mode=args.mode,
                             required_tags=args.tag, limit=args.limit, offset=args.offset)
        # ASCII JSON remains lossless while working in non-UTF-8 Windows pipes.
        rendered = json.dumps(value, ensure_ascii=True, indent=2)
        if len(rendered.encode("utf-8")) > MAX_OUTPUT_BYTES:
            raise CatalogError("Response exceeds 64 KiB; request fewer IDs or a smaller page")
        print(rendered)
        return 0
    except (CatalogError, KeyError, TypeError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=True), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
