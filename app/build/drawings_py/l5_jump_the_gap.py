"""Step pictures for "Jump the Gap" (sci.electricity.special-materials.L5, a1).
python3 app/build/drawings_py/l5_jump_the_gap.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, dot, INK
from l45_h4 import rect, T, sc, RED

U = 'sci.electricity.special-materials.L5'
PEA, FULL, EMPTY, TEAL = '#e8b95a', '#cfe4f2', '#ffffff', '#0f766e'
BW, BH, BASE = 230, 100, 450  # a box, and where the bottom boxes start
SIL, DIA = 90, 450            # left edge of each material's boxes
TOP = {SIL: 290, DIA: 110}    # silicon's top box is near, diamond's is far
PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
        5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, y) for y in (-1, 0, 1)] + [(1, y) for y in (-1, 0, 1)]}

def big(x, y, s, size=30, col=INK): return T(x, y, s, 't').replace('class="t"', f'class="t" style="font-size:{size}px;fill:{col}"')
def die(x, y, n, s=1): return sc(rect(-42, -42, 84, 84, '#fff', 14) + ''.join(dot(a * 22, b * 22, 8) for a, b in PIPS[n]), x, y, s)
def peas(x, y, n): return ''.join(circ(x + 35 + (k % 5) * 40, y + 30 + (k // 5) * 40, 14, PEA) for k in range(n))
def boxes(x, name, low=0, high=0, words=False):
    top = TOP[x]
    b = rect(x, top, BW, BH, EMPTY) + rect(x, BASE, BW, BH, FULL) + peas(x, BASE, low) + peas(x, top, high)
    if words: b += big(x + BW / 2, top + 60, 'EMPTY') + big(x + BW / 2, BASE + 60, 'FULL')
    return b + big(x + BW / 2, BASE + BH + 38, name)
def gap(x, label):
    y0, y1, cx = TOP[x] + BH + 8, BASE - 8, x + BW / 2
    return f'<line x1="{cx}" y1="{y0}" x2="{cx}" y2="{y1}" stroke="{RED}" stroke-width="5"/>' + big(cx + 62, (y0 + y1) / 2 + 10, label, 28, RED)
def jump(x):
    y0, y1 = BASE - 6, TOP[x] + BH + 14
    return f'<line x1="{x + 40}" y1="{y0}" x2="{x + 40}" y2="{y1}" stroke="{TEAL}" stroke-width="7" marker-end="url(#j)"/>'
def page(body):
    j = f'<marker id="j" markerWidth="5" markerHeight="5" refX="2.5" refY="2.5" orient="auto"><path d="M0,0 L5,2.5 L0,5z" fill="{TEAL}"/></marker>'
    return wrap(f'<defs>{j}</defs>' + body)
def beside(head, dice, line):  # what to throw, beside silicon's boxes
    n = len(dice)
    return big(590, 190, head, 40) + ''.join(die(590 + (k - (n - 1) / 2) * 120, 290, d, 1.15) for k, d in enumerate(dice)) + big(590, 400, line, 32, TEAL)

out = {
    'flow.a1': boxes(SIL, 'silicon', 7, 3) + boxes(DIA, 'diamond', 10) + jump(SIL) + die(350 + 35, 130, 6, .8) + die(290, 130, 3, .8),
    'setup.a1.0': boxes(SIL, 'silicon', words=True) + boxes(DIA, 'diamond', words=True) + gap(SIL, 'gap') + gap(DIA, 'gap'),
    'setup.a1.1': boxes(SIL, 'silicon', 10) + big(590, 330, '1 chickpea', 34) + big(590, 375, '= 1 electron', 34),
    'setup.a1.2': boxes(SIL, 'silicon', 9, 1) + jump(SIL) + beside('COLD: 1 die', [6], 'Throw a 6 to jump'),
    'setup.a1.3': boxes(SIL, 'silicon', 9, 1) + jump(SIL) + beside('HOT: 2 dice', [4, 3], 'Throw 6 or more to jump'),
    'setup.a1.4': boxes(DIA, 'diamond', 10) + gap(DIA, 'wide') + big(220, 190, 'Diamond', 40) + die(160, 290, 6, 1.15) + die(280, 290, 6, 1.15) + big(220, 400, 'Throw 12 to jump', 32, TEAL),
    'setup.a1.5': ''.join(rect(x, y, w, 110, f) for y in (170, 280, 390) for x, w, f in ((90, 240, FULL), (330, 190, EMPTY), (520, 190, EMPTY)))
                  + big(425, 236, 'cold') + big(615, 236, 'hot') + big(210, 346, 'silicon') + big(210, 456, 'diamond')
                  + ''.join(big(x, y, '?', 44, RED) for x in (425, 615) for y in (350, 460)) + big(400, 120, 'How many jumped?', 36),
}

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], f'{U}__{k}.svg'), 'w').write(page(v))
