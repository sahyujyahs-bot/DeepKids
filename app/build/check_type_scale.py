"""The type system (app/content/DESIGN.md, "Type"): two fonts, five sizes, three weights, four line heights.
Fails the build when the stylesheet or an inline style="" in the code uses anything else:
  - sizes: only var(--fs-small|body|head|title|display), never a pixel, em or clamp() size
  - weights: only 400, 600, 700
  - line heights: only 1, var(--lh-title|head|body|read) (or normal/0 on a control)
  - fonts: only var(--body) (Mukta) and var(--poster) (Rozha One), or inherit
Printable documents' own CSS (a window of their own) is not checked: it is not the app's text."""
import glob, os, re, sys
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src')
bad = []
SIZE = re.compile(r'font-size:\s*([^;"]+)')
FONT = re.compile(r'font:\s*([^;{}]+)')
WEIGHT = re.compile(r'font-weight:\s*([^;"!]+)')
LH = re.compile(r'line-height:\s*([^;"!]+)')
FAMILY = re.compile(r'font-family:\s*([^;"!]+)')
OK_SIZE = re.compile(r'^(var\(--fs-(small|body|head|title|display)\)|inherit)$')
OK_LH = re.compile(r'^(1|0|normal|inherit|var\(--lh-(title|head|body|read)\))$')
OK_FAMILY = re.compile(r'^(var\(--(body|poster)\)|inherit)$')
def check(label, text):
    for m in SIZE.finditer(text):
        v = m.group(1).strip().replace(' !important', '')
        if not OK_SIZE.match(v): bad.append(f"{label}: font-size: {v}")
    for m in FONT.finditer(text):
        parts = re.sub(r'\s+', ' ', m.group(1).replace('!important', '')).strip()
        if parts == 'inherit': continue
        mm = re.match(r'^(?:italic )?(\d{3}) (var\(--fs-\w+\)) ?(?:/ ([^ ]+) )?(var\(--\w+\))$', parts)
        if not mm: bad.append(f"{label}: font: {parts}"); continue
        w, size, lh, fam = mm.groups()
        if w not in ('400', '600', '700'): bad.append(f"{label}: weight {w}")
        if not OK_SIZE.match(size): bad.append(f"{label}: size {size}")
        if lh and not OK_LH.match(lh): bad.append(f"{label}: line-height {lh}")
        if not OK_FAMILY.match(fam): bad.append(f"{label}: font family {fam}")
    for m in WEIGHT.finditer(text):
        if m.group(1).strip() not in ('400', '600', '700', 'inherit'): bad.append(f"{label}: font-weight: {m.group(1).strip()}")
    for m in LH.finditer(text):
        if not OK_LH.match(m.group(1).strip()): bad.append(f"{label}: line-height: {m.group(1).strip()}")
    for m in FAMILY.finditer(text):
        if not OK_FAMILY.match(m.group(1).strip()): bad.append(f"{label}: font-family: {m.group(1).strip()}")
css = open(os.path.join(SRC, 'styles.css')).read()
# the :root definitions of the tokens themselves, and the --poster / --body families, are the one place raw values live
css = re.sub(r':root\s*\{.*?\n\}', '', css, count=1, flags=re.S)
check('styles.css', css)
for f in sorted(glob.glob(os.path.join(SRC, 'js', '*.js'))):
    for m in re.finditer(r'style="([^"]*)"', open(f).read()):
        check(os.path.basename(f), m.group(1))
if bad:
    print('Type system: these are not part of it (see DESIGN.md "Type"):')
    print('\n'.join(sorted(set(bad))[:60])); print(f'{len(set(bad))} in all'); sys.exit(1)
print('type system: every size, weight, line height and font is one of the set')
