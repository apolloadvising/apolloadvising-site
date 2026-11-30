"""Apply site-wide text replacements listed in .github/scripts/replacements.json.
Each entry is [old, new]. Entries are applied in order to every .html, .txt and .xml file."""
import json
import pathlib

reps = json.load(open(".github/scripts/replacements.json", encoding="utf-8"))
hits = {}
for p in sorted(pathlib.Path(".").rglob("*")):
    if not p.is_file() or p.suffix not in (".html", ".txt", ".xml"):
        continue
    if any(part.startswith(".") for part in p.parts):
        continue
    s = p.read_text(encoding="utf-8")
    original = s
    for old, new in reps:
        if old in s:
            s = s.replace(old, new)
            hits[old[:60]] = hits.get(old[:60], 0) + 1
    if s != original:
        p.write_text(s, encoding="utf-8")
        print("updated", p)
print("---")
for k, v in hits.items():
    print(v, "file(s):", k)
