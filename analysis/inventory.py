"""inventory.py -- which JSON files in research/kobon16 carry line arrangements?"""
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "research", "kobon16")


def looks_like_line(t):
    return isinstance(t, (list, tuple)) and len(t) == 3 and all(
        isinstance(x, (int, float)) for x in t)


def describe(path):
    try:
        d = json.load(open(path))
    except Exception as e:
        return "unreadable", str(e)[:60]
    if isinstance(d, list):
        if not d:
            return "empty list", ""
        e0 = d[0]
        if isinstance(e0, dict) and "lines" in e0:
            n = len(e0["lines"])
            return "list of records with lines", "records=%d lines/record=%d" % (len(d), n)
        if looks_like_line(e0):
            return "list of lines", "n=%d" % len(d)
        if isinstance(e0, list):
            return "list of line-lists", "records=%d lines/record=%d" % (len(d), len(e0))
        return "list", type(e0).__name__
    if isinstance(d, dict):
        keys = sorted(d.keys())
        info = []
        if "lines" in d:
            info.append("lines=%d" % len(d["lines"]))
        for k in ("T", "sh", "m", "t3", "N", "mode", "seed"):
            if k in d:
                info.append("%s=%s" % (k, d[k]))
        # nested records
        for k in keys:
            v = d[k]
            if isinstance(v, list) and v and isinstance(v[0], dict) and "lines" in v[0]:
                info.append("'%s': %d records with lines" % (k, len(v)))
        return "dict", " ".join(info)
    return type(d).__name__, ""


if __name__ == "__main__":
    rows = []
    for name in sorted(os.listdir(ROOT)):
        if not name.endswith(".json"):
            continue
        p = os.path.join(ROOT, name)
        kind, info = describe(p)
        rows.append((os.path.getsize(p), name, kind, info))
    rows.sort(reverse=True)
    for size, name, kind, info in rows:
        print("%9d  %-38s %-22s %s" % (size, name, kind, info))
