"""Merges a chapter patch (summary + per-part pages, book, items) into its chapter file and validates it.
Usage: python3 apply_chapter_items.py <chapter.json> <patch.json>   (format: content/writer/CHAPTER_BRIEF.md)"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate_pack import check


def apply(chapter, patch):
    p = json.load(open(chapter))
    q = json.load(open(patch))
    p["summary"] = q["summary"]
    parts = {d["n"]: d for d in q["parts"]}
    for d in p["days"]:
        x = parts.get(d["n"])
        if x:
            d["pages"], d["book"], d["items"] = x["pages"], x["book"], x["items"]
    json.dump(p, open(chapter, "w"), indent=2, ensure_ascii=False)
    open(chapter, "a").write("\n")
    return check(chapter)


if __name__ == "__main__":
    errs = apply(sys.argv[1], sys.argv[2])
    print("OK" if not errs else "FIX THESE, then run again:\n- " + "\n- ".join(errs))
