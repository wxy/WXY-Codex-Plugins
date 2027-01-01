"""Offline review of one Apple platform version. Input: JSON list on stdin."""
import json
import re
import sys
import unicodedata


def norm(value):
    return unicodedata.normalize("NFKC", value).casefold().strip()


def words(value):
    return set(re.findall(r"[^\W_]+", norm(value)))


def audit(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty list")
    seen = set()
    report = []
    for row in rows:
        if not isinstance(row, dict) or any(
            not isinstance(row.get(key), str) for key in ("locale", "name", "subtitle", "keywords")
        ):
            raise ValueError("Expected strings: locale, name, subtitle, keywords")
        loc, name, sub, raw = (row[k] for k in ("locale", "name", "subtitle", "keywords"))
        errors, review = [], []
        code = norm(loc).replace("_", "-")
        if not code or code == "en" or code in seen:
            errors.append("missing, ambiguous or duplicate locale")
        seen.add(code)
        if not 2 <= len(name.strip()) or len(name) > 30:
            errors.append("name length")
        if len(sub) > 30:
            errors.append("subtitle length")
        if not sub.strip():
            review.append("unused subtitle")
        size = len(raw.encode("utf-8"))
        if len(raw) > 100:
            errors.append("keywords over 100 characters")
        if size > 100:
            review.append("over 100 UTF-8 bytes: prepare shorter alternative")
        if re.search(r"[，、;；\r\n]|\s,|,\s|^\s|\s$", raw):
            review.append("use ASCII commas without surrounding whitespace")
        occupied = words(" ".join(str(row.get(k, "")) for k in
                                  ("name", "subtitle", "developer", "category")))
        used = set()
        for part in raw.split(","):
            term = norm(part)
            if not term:
                errors.append("empty keyword")
                continue
            if len(term) <= 2:
                review.append("check short term: " + part)
            tokens = words(term)
            for word in sorted(tokens):
                if word in used or word in occupied:
                    review.append("repeated: " + word)
                if word in {"app", "free"}:
                    review.append("filler or pricing: " + word)
            used.update(tokens)
        if code.startswith("en-"):
            for word in sorted(used):
                if word.endswith("s") and word[:-1] in used | occupied:
                    review.append("possible plural: " + word)
        report.append(dict(locale=loc, name_chars=len(name), subtitle_chars=len(sub),
                           keyword_chars=len(raw), keyword_bytes=size,
                           errors=errors, review=review))
    return report


if __name__ == "__main__":
    try:
        result = audit(json.load(sys.stdin))
    except ValueError as exc:
        sys.exit(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(int(any(r["errors"] for r in result)))
