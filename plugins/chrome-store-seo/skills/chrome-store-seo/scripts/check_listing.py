"""Check name and summary in a trusted unpacked Chrome extension, offline."""
import json
from pathlib import Path
import re
import sys

TOKEN = re.compile(r"__MSG_([A-Za-z0-9_@]+)__")


def load(path):
    obj = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(obj, dict):
        raise ValueError("expected object: " + str(path))
    return obj


def check(root):
    manifest = load(root / "manifest.json")
    default = manifest.get("default_locale")
    folders = {p.name: p for p in (root / "_locales").glob("*") if p.is_dir()}
    if folders or default is not None:
        if not isinstance(default, str) or default not in folders:
            raise ValueError("check default_locale and _locales")
    rows = []
    for code, folder in sorted(folders.items()) or [("unlocalized", None)]:
        messages = load(folder / "messages.json") if folder else {}
        lookup = {k.lower(): v.get("message") for k, v in messages.items() if isinstance(v, dict)}
        row = {"locale": code, "errors": [], "review": []}
        for field, limit in (("name", 75), ("description", 132)):
            value = manifest.get(field)
            if not isinstance(value, str) or not value.strip():
                row["errors"].append("missing " + field)
                continue
            value = TOKEN.sub(lambda m: lookup.get(m[1].lower()) or m[0], value)
            if TOKEN.search(value):
                bucket = "errors" if not folder or code == default else "review"
                row[bucket].append("unresolved " + field + ": verify fallback")
                continue
            row[field] = value
            row[field + "_chars"] = len(value)
            if not value.strip() or len(value) > limit:
                row["errors"].append(field + " length")
            if re.search(r"<[^>]+>|[\r\n]", value) or value.count(",") >= 4:
                row["review"].append(field + ": inspect formatting and keyword lists")
        rows.append(row)
    return rows


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: check_listing.py unpacked-directory")
    try:
        result = check(Path(sys.argv[1]))
    except (OSError, ValueError, TypeError) as exc:
        sys.exit(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    sys.exit(int(any(r["errors"] for r in result)))
