"""Look up a record and its direct references in the five continuity tables."""
import argparse
import json
import sys
from pathlib import Path

TABLES = ("claims", "sources", "characters", "timeline", "mysteries")


def records(root):
    result = {}
    for table in TABLES:
        rows = json.loads((root / "data" / f"{table}.json").read_text(encoding="utf-8"))
        for row in rows:
            key = row["id"]
            if key in result:
                raise ValueError(f"Duplicate ID {key}")
            result[key] = row
    return result


def references(value):
    if isinstance(value, dict):
        for name, child in value.items():
            if name.endswith(("_id", "_ids")) and child is not None:
                yield from child if isinstance(child, list) else [child]
            elif name == "depends_on":
                yield from child or []
            else:
                yield from references(child)
    elif isinstance(value, list):
        for child in value:
            yield from references(child)


def lookup(rows, key):
    if key not in rows:
        raise ValueError(f"Unknown ID {key}")
    outgoing = set(references(rows[key]))
    incoming = sorted(other for other, row in rows.items() if key in references(row))
    return {
        "record": rows[key],
        "direct": {item: rows[item] for item in sorted(outgoing) if item in rows},
        "unresolved": sorted(outgoing.difference(rows)),
        "referenced_by": incoming,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id")
    args = parser.parse_args()
    try:
        result = lookup(records(Path(__file__).resolve().parents[1]), args.id)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result["unresolved"]:
        raise SystemExit(1)
