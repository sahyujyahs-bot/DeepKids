"""Finds code nobody uses, so it can go: functions and constants defined in app/src/js but never referred to,
CSS classes in styles.css that no JS or HTML mentions (classes built from a prefix, like "s-" + subject, count as
used), and button handlers (ACT and FXACT) that no button sends. Part of `npm run lint`: must print nothing."""
import glob, os, re, sys
from collections import Counter
R = os.path.join(os.path.dirname(__file__), "..")
js = {f: open(f).read() for f in sorted(glob.glob(R + "/src/js/*.js"))}
alljs = "".join(js.values())
html = open(R + "/src/index.html").read() + "".join(open(f).read() for f in glob.glob(R + "/../web/src/*"))
bad = []
# 1. definitions never referred to (a name counts as used when it appears anywhere else, including after "...")
defs = []
for f, s in js.items():
    for m in re.finditer(r"^(?:async\s+)?function\s+([\w$]+)|^(?:const|let|var)\s+([\w$]+)\s*=", s, re.M):
        defs.append((m.group(1) or m.group(2), os.path.basename(f), s[: m.start()].count("\n") + 1))
    for m in re.finditer(r"^(?:const|let|var)\s+(.+?);$", s, re.M | re.S):
        for n in re.findall(r"(?:^|,)\s*([\w$]+)\s*=", m.group(1)):
            defs.append((n, os.path.basename(f), s[: m.start()].count("\n") + 1))
# every word once, so each name is a lookup and not another read of the whole code (a word after "." is a property, not a use)
words = Counter(re.findall(r"(?<![\w$])(?<!(?<!\.)\.)[\w$]+", alljs))
inhtml = set(re.findall(r"[\w$]+", html))
seen = set()
for n, f, l in defs:
    if n in seen:
        continue
    seen.add(n)
    if words[n] <= 1 and n not in inhtml:
        bad.append(f"{f}:{l} {n} is never used")
# 2. CSS classes nothing mentions
css = re.sub(r"/\*.*?\*/", "", open(R + "/src/styles.css").read(), flags=re.S)
cls = set()
for sel in re.findall(r"([^{}]+)\{", css):
    if not sel.strip().startswith("@"):
        cls |= set(re.findall(r"\.([a-zA-Z_][\w-]*)", sel))
hay = alljs + html
inhay = set(re.findall(r"[\w-]+", hay))
dyn = set(re.findall(r"([a-zA-Z]+-)\$\{", alljs)) | {p + "-" for p in re.findall(r'"([a-zA-Z]+)-"\s*\+', alljs)}
for c in sorted(cls):
    if c not in inhay and not any(c.startswith(p) for p in dyn):
        bad.append(f"styles.css .{c} is never used")
# 3. button handlers (ACT.name and FXACT.name) that no button sends and no code calls: the name appears nowhere else
text = alljs + html
for f, s in js.items():
    for m in re.finditer(r"^Object\.assign\((ACT|FXACT), \{\n(.*?)^\}\);|^const (FXACT) = \{\n(.*?)^\};", s, re.M | re.S):
        A, body = m.group(1) or m.group(3), m.group(2) or m.group(4)
        for n in re.findall(r"^  (?:async )?(\w+)(?:\(|:|,$)", body, re.M):
            attr = "data-act" if A == "ACT" else "data-fx"
            if not re.search(rf"""{A}\.{n}\b|["'`]{n}["'`]|{attr}=\\?["']?{n}\b""", text):
                bad.append(f'{os.path.basename(f)}: no button sends {attr}="{n}"')
print("\n".join(bad) if bad else "dead code: none")
sys.exit(1 if bad else 0)
