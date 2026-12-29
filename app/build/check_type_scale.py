"""The type system (app/content/DESIGN.md, "Type"). Text is set by ROLE, not by value:
  font: var(--t-body)      one of title, heading, subheading, subtitle, body, reading, label, caption, tag, figure, display
The roles are defined once, in :root, from two fonts, five sizes, three weights and four line heights.
Fails the build when the stylesheet or an inline style="" in the code:
  - sets `font:` to anything but a role (or inherit),
  - sets a font-size to anything but a size token (a rule that only changes the size and keeps the surrounding role),
  - sets a font-weight other than 400, 600 or 700 (bold or regular inside a role, for emphasis),
  - sets a font-family (the role carries it),
  - sets a line-height other than 1, 0, normal or inherit (the role carries it),
  - sets a rounded corner to anything but a corner token (--r…), 0, or a percentage (a circle, a leaf),
  - sets a gap that is not one of the spacing steps (0 2 4 6 8 10 12 14 16 20 24 32 56),
  - sets a role together with a size, weight or family of its own (that is a second, hidden role).
Printable documents' own CSS (a window of their own) is not checked: it is not the app's text."""
import glob, os, re, sys
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src')
ROLES = 'title|heading|subheading|subtitle|body|reading|label|caption|tag|figure|display'
bad = []
def decls(body):
    out, cur, d, q = [], '', 0, None
    for ch in body:
        if q:
            cur += ch
            if ch == q: q = None
            continue
        if ch in '"\'': q = ch; cur += ch; continue
        if ch == '(': d += 1
        if ch == ')': d -= 1
        if ch == ';' and d == 0: out.append(cur); cur = ''; continue
        cur += ch
    if cur.strip(): out.append(cur)
    res = []
    for x in out:
        if ':' in x:
            n, v = x.split(':', 1)
            res.append((n.strip(), re.sub(r'\s+', ' ', v.replace('!important', '')).strip()))
    return res
def check_block(label, sel, body):
    ds = decls(body); names = [n for n, _ in ds]
    for n, v in ds:
        if n == 'font' and v not in ('inherit',) and not re.fullmatch(rf'var\(--t-({ROLES})\)', v): bad.append(f"{label}: {sel}: font: {v} (use a role: font: var(--t-body))")
        elif n == 'font-size' and not re.fullmatch(r'var\(--fs-(small|body|head|title|display)\)|inherit', v): bad.append(f"{label}: {sel}: font-size: {v}")
        elif n == 'font-weight' and v not in ('400', '600', '700', 'inherit'): bad.append(f"{label}: {sel}: font-weight: {v}")
        elif n == 'font-family' and v != 'inherit': bad.append(f"{label}: {sel}: font-family: {v} (the role carries the font)")
        elif n == 'line-height' and v not in ('1', '0', 'normal', 'inherit'): bad.append(f"{label}: {sel}: line-height: {v} (the role carries it)")
        elif n == 'border-radius' and not all(re.fullmatch(r'var\(--r(-\w+)?\)|0|\d+%|inherit', x) for x in v.split()): bad.append(f"{label}: {sel}: border-radius: {v} (use a corner token: var(--r-card))")
        elif n in ('gap', 'row-gap', 'column-gap') and not all(re.fullmatch(r'0|(2|4|6|8|10|12|14|16|20|24|32|56)px|inherit|normal', x) for x in v.split()): bad.append(f"{label}: {sel}: {n}: {v} (use a spacing step)")
    if 'font' in names and any(re.fullmatch(rf'var\(--t-({ROLES})\)', v) for n, v in ds if n == 'font'):
        extra = [n for n in names if n in ('font-size', 'font-family')]
        if extra: bad.append(f"{label}: {sel}: a role and {extra[0]} in one rule")
css = open(os.path.join(SRC, 'styles.css')).read()
css = re.sub(r':root\s*\{.*?\n\}', '', css, count=1, flags=re.S)  # the one place the raw values live
for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', css):
    check_block('styles.css', m.group(1).strip().split('\n')[-1][:60], m.group(2))
for f in sorted(glob.glob(os.path.join(SRC, 'js', '*.js'))):
    for m in re.finditer(r'style="([^"]*)"', open(f).read()):
        check_block(os.path.basename(f), 'style=""', m.group(1))
if bad:
    print('Type system: these are not part of it (see DESIGN.md "Type"):')
    print('\n'.join(sorted(set(bad))[:60])); print(f'{len(set(bad))} in all'); sys.exit(1)
print('type system: every text rule uses a role, a size step or a weight, every corner and gap one of the steps')
