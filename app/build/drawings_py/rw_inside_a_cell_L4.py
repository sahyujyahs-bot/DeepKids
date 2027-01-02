"""The pictures of sci.what-is-life.inside-a-cell.L4: cards, flashcards, steps and things needed.
python3 app/build/drawings_py/rw_inside_a_cell_L4.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. Everywhere: nucleus purple, DNA purple thread, messenger RNA red, mitochondria orange,
ribosomes dark blue, Golgi body pink, lysosome green, chloroplasts green, water vacuole blue."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, el, line, poly, g
from l45_h4 import rect, path, dashed, thin, sun
from l5_two_strands import big, TEAL
O = sys.argv[1]
RED, BLUE, YEL, GRN, PUR, PNK, ORA, GREY, WHITE, SKIN = '#c9372c', '#2f6fb5', '#f6c744', '#6db356', '#cdb8f0', '#f3a6b5', '#f2a154', '#c9ced8', '#ffffff', '#b97a50'
DNA, JELLY, BEET, STEEL, WOOD = '#6a4fa8', '#fff3cf', '#a3174f', '#cfd5de', '#d9a964'
LET = {'A': '#f5a08c', 'T': '#9fd0f2', 'G': '#b9dc96', 'C': '#fbe08a', 'U': '#e0c8f5'}
AA = ['#f5a08c', '#9fd0f2', '#b9dc96', '#fbe08a', '#e0a8d0', '#8fd0c6', '#f5a08c', '#fbe08a', '#9fd0f2']
DOTC = {'R': '#d8412f', 'B': '#2f6fb5', 'Y': '#f6c744'}
def save(keys, title, body, foot=None):
    t = big(400, 52, title, 34 if len(title) < 38 else 28) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 52 else 23, TEAL) if foot else ''
    for k in keys.split(): open(f'{O}/{k}.svg', 'w').write(wrap(t + body + f))
def arr(x1, y1, x2, y2, col=INK, w=6):
    a = math.atan2(y2 - y1, x2 - x1); h = 12 + w * 1.6; p = lambda d: f'{x2 - h * math.cos(a + d):.1f},{y2 - h * math.sin(a + d):.1f}'
    return thin(x1, y1, x2 - h * .7 * math.cos(a), y2 - h * .7 * math.sin(a), col, w) + f'<polygon points="{x2},{y2} {p(.5)} {p(-.5)}" fill="{col}"/>'
def lab(x, y, s, px, py, fs=26, a='middle'): # a label with a thin line to the thing it names
    ty = y + 10 if py > y else y - fs; return thin(x, ty, px, py, INK, 2.5) + dot(px, py, 5) + big(x, y, s, fs, INK, a)
def q(x, y, s=60, col=RED): return big(x, y, '?', s, col)
def mito(x, y, w=80, rot=0, cut=True):
    h = w * .5; b = el(0, 0, w / 2, h / 2, ORA)
    if cut:
        n = 5; iw, ih = w * .41, h * .36; pts = []
        for i in range(n):
            xx = -iw * .8 + i * iw * 1.6 / (n - 1); pts += [f'{xx - iw * .1:.1f},{-ih * .75:.1f}', f'{xx:.1f},{ih * .6:.1f}', f'{xx + iw * .1:.1f},{-ih * .75:.1f}']
        b += f'<ellipse cx="0" cy="0" rx="{iw}" ry="{ih}" fill="#fde3bf" stroke="#a9541b" stroke-width="{max(2, w / 45)}"/><polyline points="{" ".join(pts)}" fill="none" stroke="#a9541b" stroke-width="{max(2, w / 45)}" stroke-linejoin="round"/>'
    return g(b, x, y, 1, rot)
def mitoL(x, y, w, h): # a large one, cut open: a smooth outer skin, a narrow gap, and one closed inner skin with deep folds
    iw, ih, d = w / 2 - 22, h / 2 - 22, 10; e = lambda u: ih * math.sqrt(max(0, 1 - (u / iw) ** 2)); P = f'M{x - iw},{y} A{iw},{ih} 0 0 1 '
    for s, us in ((-1, (-.56, -.1, .36)), (1, (.6, .14, -.32))):
        for u in us:
            a, b = (u * iw + s * d, u * iw - s * d); tip = y - s * ih * .42
            P += f'{x + a:.1f},{y + s * e(a):.1f} L{x + a:.1f},{tip:.1f} A{d},{d} 0 0 {0 if s < 0 else 0} {x + b:.1f},{tip:.1f} L{x + b:.1f},{y + s * e(b):.1f} A{iw},{ih} 0 0 1 '
        P += f'{x - s * iw},{y} ' + (f'A{iw},{ih} 0 0 1 ' if s < 0 else 'Z')
    return f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{h / 2}" fill="#fff1dc" stroke="#a9541b" stroke-width="7"/>' + f'<path d="{P}" fill="{ORA}" stroke="#a9541b" stroke-width="6" stroke-linejoin="round"/>'
def squig(x, y, w, n=3, amp=12, col=DNA, sw=5): return path('M' + ' L'.join(f'{x + w * i / 40:.1f},{y + amp * math.sin(2 * math.pi * n * i / 40):.1f}' for i in range(41)), w=sw, col=col)
def nuc(x, y, r, dna=True, pores=8):
    b = circ(x, y, r, '#b79be0') + circ(x, y, r - max(6, r * .1), '#e9defa')
    for k in range(pores):
        a = math.radians(k * 360 / pores + 20); b += dot(round(x + (r - r * .05) * math.cos(a), 1), round(y + (r - r * .05) * math.sin(a), 1), max(4, r * .085), WHITE) + f'<circle cx="{x + (r - r * .05) * math.cos(a):.1f}" cy="{y + (r - r * .05) * math.sin(a):.1f}" r="{max(4, r * .085)}" fill="none" stroke="{INK}" stroke-width="2"/>'
    if dna:
        for k in (-.42, 0, .42): b += squig(x - r * .55, y + r * k, r * 1.1, 3, r * .12, DNA, max(3, r * .05))
    return b
def ribo(x, y, s=1): return el(x, y - 16 * s, 30 * s, 24 * s, '#3c5a9a') + el(x, y + 14 * s, 24 * s, 13 * s, '#7f9bd6')
def dots(P, r=5): return ''.join(dot(x, y, r, '#3c5a9a') for x, y in P)
def golgi(x, y, s=1):
    return ''.join(path(f'M{x - (56 - k * 6) * s},{y + k * 19 * s} Q{x},{y + (k * 19 + 20) * s} {x + (56 - k * 6) * s},{y + k * 19 * s}', w=17 * s, col=INK) + path(f'M{x - (56 - k * 6) * s},{y + k * 19 * s} Q{x},{y + (k * 19 + 20) * s} {x + (56 - k * 6) * s},{y + k * 19 * s}', w=12 * s, col='#ee8fa4') for k in range(4))
def er(x, y, s=1):
    b = ''
    for k in range(4):
        d = f'M{x - 70 * s},{y + k * 24 * s} C{x - 30 * s},{y + (k * 24 - 16) * s} {x + 30 * s},{y + (k * 24 + 16) * s} {x + 70 * s},{y + k * 24 * s}'
        b += path(d, w=17 * s, col=INK) + path(d, w=12 * s, col='#b8a3e6') + ''.join(dot(x + i * 23 * s, y + (k * 24 - 9 + i * 2.4) * s, 5 * s, '#3c5a9a') for i in (-2.6, -1.3, 0, 1.3, 2.6))
    return b
def lyso(x, y, r=30, old=False):
    b = circ(x, y, r, '#bfe0a8')
    return b + (''.join(poly([(x + dx * r, y + dy * r), (x + dx * r + r * .2, y + dy * r + r * .06), (x + dx * r + r * .08, y + dy * r + r * .22)], ORA if old else '#4d8b3a') for dx, dy in ((-.5, -.3), (.1, -.55), (.35, 0), (-.15, .2), (-.55, .2), (.1, .5))) if old is not None else '')
def chl(x, y, w=90, rot=0):
    h = w * .55; b = el(0, 0, w / 2, h / 2, '#8cc86a')
    for i in (-1, 0, 1):
        for k in range(4): b += f'<rect x="{i * w * .25 - w * .1:.1f}" y="{(k - 2) * h * .15:.1f}" width="{w * .2:.1f}" height="{h * .11:.1f}" rx="3" fill="#2f7d32"/>'
    return g(b, x, y, 1, rot)
def bubble(x, y, r=17, n=3): return circ(x, y, r, '#d8ecfa') + ''.join(dot(x + math.cos(k * 2.1) * r * .45, y + math.sin(k * 2.1) * r * .45, r * .2, TEAL) for k in range(n))
def helix(x1, x2, y, amp=40, per=150, gene=None, cols=True):
    b = ''; C = list(LET.values())[:4]; n = int((x2 - x1) / 15)
    f = lambda x, s: y + s * amp * math.sin(2 * math.pi * (x - x1) / per)
    for i in range(n + 1):
        x = x1 + (x2 - x1) * i / n; a, c = f(x, 1), f(x, -1)
        if abs(a - c) > 12:
            in_ = gene and gene[0] <= x <= gene[1]; b += thin(round(x, 1), round(a, 1), round(x, 1), round((a + c) / 2, 1), '#f08a24' if in_ else C[i % 4], 6) + thin(round(x, 1), round((a + c) / 2, 1), round(x, 1), round(c, 1), '#f08a24' if in_ else C[(i + (1 if i % 2 == 0 else -1)) % 4], 6)
    for s in (1, -1): b += path('M' + ' L'.join(f'{x1 + (x2 - x1) * i / 120:.1f},{f(x1 + (x2 - x1) * i / 120, s):.1f}' for i in range(121)), w=7, col=DNA)
    return b
def tile(x, y, c, w=44, f=None): return rect(x, y, w, w * 1.1, f or LET.get(c, WHITE), 6) + big(x + w / 2, y + w * .78, c, w * .64)
def tiles(x, y, s, w=44, gap=0): return ''.join(tile(x + i * w + (i // 3) * gap, y, c, w) for i, c in enumerate(s))
def bead(x, y, r=26, k=0, t=''): return circ(x, y, r, AA[k % 9]) + (big(x, y + 9, t, 24) if t else '')
def chain(P, r=24, ks=None): return line(P, 6) + ''.join(bead(x, y, r, (ks[i] if ks else i)) for i, (x, y) in enumerate(P))
FOLD = [(0, 0), (52, -30), (100, 0), (78, 52), (28, 62), (-18, 48), (-46, 8), (-20, -42), (30, -72)]
def folded(x, y, s=1, r=24): return chain([(x + a * s, y + c * s) for a, c in FOLD], r * s)
def rbc(x, y, r=90): return el(x, y, r, r * .92, '#e06055') + el(x, y, r * .5, r * .44, '#ee9a90')
def o2(x, y, r=14): return circ(x - r * .7, y, r, '#7ec8e8') + circ(x + r * .7, y, r, '#7ec8e8')
def sugar(x, y, r=26, col='#fff'): return poly([(round(x + r * math.cos(math.radians(60 * k)), 1), round(y + r * math.sin(math.radians(60 * k)), 1)) for k in range(6)], col)
def atp(x, y, s=1): return rect(x - 34 * s, y - 20 * s, 68 * s, 40 * s, YEL, 12) + big(x, y + 9 * s, 'ATP', 25 * s)
def cell(x, y, rx, ry, f=JELLY): return el(x, y, rx, ry, '#f0b65a') + el(x, y, rx - 9, ry - 9, f)
def lipid(x, y, up, L=46): # head at y, tails go up (up=-1) or down (1)
    return thin(x - 5, y, x - 6, y + up * L, '#d39a2d', 4) + thin(x + 5, y, x + 6, y + up * L, '#d39a2d', 4) + circ(x, y, 12, '#f7d67a')
def skin(x1, x2, y, skip=(), L=46, st=28):
    b = ''; x = x1
    while x <= x2:
        if not any(a <= x <= c for a, c in skip): b += lipid(x, y - 54, 1, L) + lipid(x, y + 54, -1, L)
        x += st
    return b
def person(x, y, s=1, c='#d8624a', girl=True):
    b = (el(0, -62, 30, 34, '#2b2230') if girl else '') + poly([(-32, 50), (-20, -28), (20, -28), (32, 50)], c) + circ(0, -56, 24, SKIN) + f'<path d="M-25,-58 Q-22,-86 0,-86 Q22,-86 25,-58 Q10,-72 -25,-58Z" fill="#2b2230"/>' + dot(-8, -54, 3) + dot(8, -54, 3) + path('M-7,-44 Q0,-38 7,-44', w=3)
    return g(b, x, y, s)
def table(y=470): return rect(-10, y, 820, 400, WOOD, 0)
def cup(x, y, l='', f=None, s=1, beet=False): # a white cup seen from a little above; f = colour of the water
    b = f'<path class="o" d="M{-58 * s},0 L{-44 * s},{96 * s} Q0,{112 * s} {44 * s},{96 * s} L{58 * s},0Z" fill="#fff"/>' + el(0, 0, 58 * s, 20 * s, f or '#eef1f5') + path(f'M{56 * s},{20 * s} q{34 * s},{4 * s} {20 * s},{36 * s} q{-10 * s},{14 * s} {-28 * s},{10 * s}', w=7)
    if beet: b += rect(-24 * s, -8 * s, 20 * s, 12 * s, BEET, 2) + rect(6 * s, -4 * s, 20 * s, 12 * s, BEET, 2)
    return g(b + (big(0, 66 * s, l, 40 * s) if l else ''), x, y)
def spoon(x, y, rot=0, s=1): return g(rect(-5, -110, 10, 120, STEEL, 5) + el(0, 26, 17, 26, STEEL), x, y, s, rot)
def bowl(x, y, w=200, f='#dff0fb', c=STEEL): return f'<path class="o" d="M{x - w / 2},{y} Q{x - w * .4},{y + w * .42} {x},{y + w * .42} Q{x + w * .4},{y + w * .42} {x + w / 2},{y}Z" fill="{c}"/>' + el(x, y, w / 2, w * .13, f)
def glass(x, y, w=110, h=200, lv=(), lab_=''): # lv: [(height share, colour)] from the bottom up
    b = ''; yy = y
    for sh, c in lv: b += f'<rect x="{x - w / 2 + 4}" y="{yy - h * sh:.0f}" width="{w - 8}" height="{h * sh:.0f}" fill="{c}"/>'; yy -= h * sh
    return b + path(f'M{x - w / 2},{y - h} L{x - w / 2},{y} L{x + w / 2},{y} L{x + w / 2},{y - h}', w=5) + (big(x, y + 36, lab_, 25) if lab_ else '')
def beetroot(x, y, s=1): return g(path('M-6,-50 Q-26,-90 -44,-112', w=8, col='#4d8b3a') + path('M4,-50 Q8,-96 2,-124', w=8, col='#4d8b3a') + path('M10,-50 Q30,-86 50,-100', w=8, col='#4d8b3a') + circ(0, 0, 56, BEET) + path('M0,54 Q4,74 -4,92', w=6, col=BEET), x, y, s)
def banana(x, y, s=1): return g('<path class="o" d="M-90,-20 Q-30,60 80,10 L92,-8 L76,-12 Q-10,24 -72,-40Z" fill="#f7d84e"/>', x, y, s)
def bottle(x, y, c='#8fd0c6', t='', h=130): return rect(x - 30, y - h, 60, h, c, 12) + rect(x - 13, y - h - 28, 26, 30, '#4a5a78', 4) + (rect(x - 27, y - h * .72, 54, 50, WHITE, 4) + ''.join(big(x, y - h * .72 + 22 + 21 * i, k, 20) for i, k in enumerate(t.split('|'))) if t else '')
def kettle(x, y, s=1): return g(f'<path class="o" d="M-60,50 L-46,-44 L46,-44 L60,50Z" fill="{STEEL}"/>' + path('M52,10 L96,-34', w=16, col=INK) + path('M52,10 L94,-32', w=10, col=STEEL) + path('M-44,-44 Q-90,-20 -62,34', w=9) + circ(0, -52, 9, INK), x, y, s)
def clock(x, y, r=36, t=''): return circ(x, y, r, WHITE) + thin(x, y, x, y - r * .65, INK, 5) + thin(x, y, x + r * .45, y + r * .2, INK, 5) + (big(x, y + r + 32, t, 25) if t else '')
def flask(x, y, t='', s=1, plug=True, temp=None):
    b = rect(-52, -150, 104, 220, '#8fa3bd', 18) + rect(-36, -172, 72, 26, '#5d708c', 6)
    if plug: b += f'<path class="o" d="M-34,-172 Q-40,-204 -8,-198 Q10,-216 30,-196 Q46,-186 34,-172Z" fill="#fff"/>'
    if t: b += rect(-48, -60, 96, 44, WHITE, 6) + big(0, -30, t, 24)
    return g(b, x, y, s)
def probe(x, y, t='?', L=130): return rect(x - 4, y, 8, L, STEEL, 3) + rect(x - 46, y - 56, 92, 56, '#f5f6f8', 10) + big(x, y - 16, t, 34, RED if t == '?' else INK)
def heap(x, y, c, n=14, r=8, w=60, sd=1):
    R = random.Random(sd); return ''.join(el(round(x + R.uniform(-w, w) * (1 - k / n * .5), 1), round(y - k / n * 30, 1), r, r * .72, c, R.choice((0, 30, 70))) for k in range(n))
GR = {'chana': ('#d9a766', 11), 'rice': ('#fffdf2', 9), 'moong': ('#5f9a3c', 8), 'rajma': ('#8a2b2b', 12)}
def grain(x, y, k, s=1.6): c, r = GR[k]; return el(x, y, r * s, r * s * (.42 if k == 'rice' else .78), c, 20)
def dotrow(x, y, s, r=17, gap=42): return ''.join(circ(x + i * gap, y, r, DOTC[c]) for i, c in enumerate(s))
def note(x, y, w=150, h=100, f='#fff2a8'): return rect(x, y, w, h, f, 4)
def plate(x, y, rx=150, ry=46): return el(x, y, rx, ry, STEEL) + el(x, y - 4, rx * .78, ry * .7, '#e6eaef')
def pen(x, y, c, rot=-20): return g(rect(-60, -8, 100, 16, c, 4) + poly([(40, -8), (62, 0), (40, 8)], '#f3dcb8'), x, y, 1, rot)
def slip(x, y, t, w=140, h=150, n=''): return rect(x - w / 2, y, w, h, WHITE, 6) + ''.join(big(x, y + h - 42 + i * 25, k, 23) for i, k in enumerate(t.split('|'))) + (big(x, y - 12, n, 25, RED) if n else '')
def tray(x, y, r=225): return circ(x, y, r, STEEL) + circ(x, y, r - 14, '#e6eaef') + f'<circle cx="{x}" cy="{y}" r="{r - 32}" fill="{JELLY}" stroke="#c98a3c" stroke-width="18"/>'
def tooth(x, y, t='', w=120): return thin(x, y, x, y - 78, '#b98a4e', 5) + rect(x, y - 96, w, 40, WHITE, 3) + (big(x + w / 2, y - 68, t, 23) if t else '')
def says(x, y, w, h, t, fs=40): return rect(x, y, w, h, WHITE, 26) + big(x + w / 2, y + h / 2 + fs * .36, t, fs, RED)
def frows(x, y, L, col=INK, fs=25, st=36): return ''.join(big(x, y + i * st, t, fs, col, 'start') for i, t in enumerate(L))

# ---------- opening
b = cell(400, 290, 250, 190) + mito(270, 230, 90, -20) + mito(540, 350, 90, 30) + mito(300, 390, 80, 10) + nuc(420, 270, 70) + golgi(530, 190, .6) + dots([(340, 330), (360, 350), (470, 400), (240, 300), (600, 270)])
for x, y, t, px, py in ((130, 110, 'Energy?', 250, 215), (645, 105, 'Building new parts?', 540, 200), (400, 540, 'Keeping her instructions safe?', 420, 345)): b += big(x, y, t, 30, RED) + arr(x, y + 14 if y < 300 else y - 34, px, py, RED, 5)
save('hook', '', b)
b = person(170, 250, 1.5, '#2f8f86') + thin(150, 325, 120, 400, SKIN, 26) + thin(120, 400, 70, 440, SKIN, 22) + thin(190, 325, 215, 410, SKIN, 26) + thin(215, 410, 210, 490, SKIN, 22) + thin(20, 505, 330, 505, '#9a8a6a', 6) + big(170, 548, 'running on the spot', 26)
b += f'<circle cx="208" cy="385" r="26" fill="none" stroke="{RED}" stroke-width="5"/>' + thin(230, 372, 420, 130, RED, 3) + thin(230, 398, 420, 470, RED, 3)
b += f'<circle cx="570" cy="300" r="205" fill="#fff" stroke="{RED}" stroke-width="6"/>' + f'<path class="o" d="M390,250 Q570,225 752,250 L752,350 Q570,375 390,350Z" fill="#f2b5a5"/>' + ''.join(thin(396, y, 746, y, '#c9574a', 7) for y in (275, 325)) + ''.join(mito(x, 300, 52) for x in (425, 482, 539, 596, 653, 710)) + el(560, 250, 34, 12, '#b79be0')
save('intro', '', b + big(570, 190, 'one muscle cell', 27) + lab(570, 440, 'mitochondria', 540, 314))
save('summary', '', table(400) + cup(250, 300, '', '#bfe3f7', 1.7) + big(250, 260, 'water', 30) + rect(500, 440, 60, 22, BEET, 4) + rect(590, 440, 60, 22, BEET, 4) + beetroot(600, 300, 1.1) + big(400, 560, 'What keeps the red inside?', 32, RED))
b = cell(400, 300, 330, 235) + nuc(400, 165, 62) + mito(570, 360, 120) + ribo(230, 355, 1.5) + big(400, 262, 'nucleus', 26) + big(560, 424, 'mitochondria', 26) + big(240, 418, 'ribosomes', 26)
b += arr(335, 200, 245, 305, TEAL, 7) + big(222, 235, 'recipes', 24, TEAL) + arr(292, 360, 496, 360, TEAL, 7) + big(392, 344, 'proteins', 24, TEAL) + arr(560, 322, 470, 200, TEAL, 7) + big(590, 245, 'energy', 24, TEAL)
save('roots.0', 'Each needs the others', b, 'Nobody in a cell is the boss.')

# ---------- card 0: rooms
def animal(lb=True):
    b = cell(400, 310, 300, 205) + nuc(390, 300, 78) + mito(220, 260, 92, -25) + mito(560, 400, 92, 20) + mito(270, 420, 86, 15) + mito(590, 270, 82, -15) + golgi(500, 190, .75) + lyso(450, 440, 28) + dots([(300, 200), (330, 185), (180, 330), (200, 350), (350, 420), (370, 470), (520, 330), (510, 350), (640, 330), (420, 150), (250, 330), (610, 360)])
    if lb: b += lab(390, 92, 'nucleus', 385, 250) + lab(120, 130, 'mitochondrion', 205, 255) + lab(650, 110, 'Golgi body', 520, 195) + lab(690, 540, 'lysosome', 465, 448) + lab(110, 540, 'ribosomes', 190, 352) + lab(400, 555, 'membrane (skin)', 400, 512)
    return b
save('expl.0.0 term.0', 'Inside an animal cell', animal())
b = ''
for x, t, ok in ((205, 'juice in its bag', 1), (595, 'juice loose in the cell', 0)):
    b += cell(x, 290, 175, 165)
    if ok: b += circ(x, 290, 60, '#8cc86a') + mito(x - 95, 220, 78, -20) + mito(x + 85, 380, 78, 20) + nuc(x + 90, 215, 42)
    else: b += f'<ellipse cx="{x}" cy="290" rx="160" ry="150" fill="#8cc86a" opacity=".75"/>' + ''.join(poly([(x + a, 290 + c), (x + a + 34, 290 + c + 8), (x + a + 16, 290 + c + 30)], ORA) for a, c in ((-120, -60), (-70, -90), (60, 80), (100, 50))) + dashed([(x + 50, 200), (x + 90, 175), (x + 130, 210), (x + 110, 250), (x + 60, 240)], DNA, 7)
    b += big(x, 505, t, 27, TEAL if ok else RED)
save('expl.0.1', 'Why she keeps the juice in a bag', b)
b = rect(60, 380, 680, 110, '#f7e2a0', 4) + thin(100, 380, 100, 450, INK, 5) + thin(700, 380, 700, 450, INK, 5) + big(400, 455, '1 millimetre on a ruler, made much bigger', 27) + ''.join(circ(107.5 + i * 15, 350, 7.5, '#f0b65a') for i in range(40)) + thin(100, 300, 700, 300, INK, 3) + big(400, 285, '40 liver cells in a row', 29)
b += circ(250, 180, 60, '#f0b65a') + mito(250, 180, 34) + big(430, 172, 'one liver cell: 25 micrometres', 26, INK, 'start').replace('x="430"', 'x="335"') + big(335, 206, '1 millimetre = 1,000 micrometres', 24, TEAL, 'start')
save('expl.0.2', 'How small is a cell?', b)
# ---------- card 1: skin
def reds(P, c=BEET): return ''.join(dot(x, y, 11, c) for x, y in P)
b = skin(60, 740, 300) + lab(180, 160, 'heads, near the water', 172, 236) + lab(600, 470, 'tails, away from water', 592, 300) + big(400, 130, 'water', 30, BLUE) + big(250, 440, 'water', 30, BLUE)
save('expl.1.0', 'The skin of a cell: two layers of fat', b, 'about 7 millionths of a millimetre thick')
door = lambda x: rect(x - 44, 222, 34, 156, '#7ab6a4', 14) + rect(x + 10, 222, 34, 156, '#7ab6a4', 14)
b = skin(60, 740, 300, [(480, 580)]) + door(528) + sugar(528, 180, 18) + arr(528, 205, 528, 440, INK, 5) + big(610, 175, 'sugar', 26, INK, 'start') + reds([(100, 440), (160, 470), (220, 430), (290, 480), (340, 440), (130, 510), (60, 480)]) + arr(200, 415, 200, 370, RED, 5) + big(400, 545, 'the red stays on this side', 27, BEET) + big(660, 440, 'a door', 26) + thin(640, 420, 575, 370, INK, 3)
save('expl.1.1', 'What can get through, and what can\'t', b)
soap = lambda x, y, r: g(thin(0, 0, 0, 44, '#7a8aa3', 5) + circ(0, 0, 12, '#9fd0f2'), x, y, 1, r)
b = skin(60, 740, 300, [(300, 480)]) + soap(318, 250, -25) + soap(350, 215, 30) + soap(465, 255, 20) + soap(430, 395, 200) + soap(325, 380, 170) + soap(600, 190, 10) + reds([(390, 190), (395, 260), (385, 330), (400, 400), (350, 450), (440, 460), (300, 490), (220, 470)]) + arr(392, 380, 392, 130, BEET, 4).replace(BEET, '#d77a9c')
save('expl.1.2', 'Soap pulls the fat apart', b + lab(650, 130, 'a piece of soap', 606, 180) + big(560, 520, 'the red gets out', 27, BEET))
# ---------- card 2: proteins
STR = [(95 + i * 76, 300 + (14 if i % 2 else -14)) for i in range(9)]
save('expl.2.0', 'A chain of amino acids', chain(STR, 32) + lab(250, 430, 'one amino acid', 247, 345), 'There are 20 kinds. Each colour here is one kind.')
save('expl.2.1 term.4', 'The same chain, folded', chain([(70 + i * 38, 140 + (8 if i % 2 else -8)) for i in range(9)], 18) + arr(425, 150, 490, 205, TEAL, 8) + folded(480, 390, 1.55), 'The order of the pieces decides the shape.')
b = f'<path class="o" d="M250,170 Q400,90 540,180 Q640,260 590,390 Q520,500 380,490 Q230,480 200,350 Q190,290 240,300 L330,300 Q350,330 380,310 Q400,280 370,250 L240,250 Q215,220 250,170Z" fill="#8fd0c6"/>' + o2(130, 276, 20) + arr(165, 276, 320, 276, RED, 5) + big(110, 225, 'oxygen', 27) + lab(620, 120, 'the pocket', 385, 270) + big(450, 420, 'the protein', 28)
save('expl.2.2', 'The shape decides the job', b)
# ---------- card 3: nucleus and DNA
s1, s2 = 'ATGCCATG', 'TACGGTAC'
b = helix(60, 740, 170, 50, 170) + big(400, 275, 'twisted', 27) + thin(100, 318, 700, 318, DNA, 12) + ''.join(tile(112 + i * 73, 328, c, 62) for i, c in enumerate(s1)) + ''.join(tile(112 + i * 73, 400, c, 62) for i, c in enumerate(s2)) + thin(100, 480, 700, 480, DNA, 12) + big(400, 530, 'straightened out', 27)
save('expl.3.0 term.2', 'DNA is a twisted ladder', b, 'A always sits across from T, and G across from C.')
save('expl.3.1 term.3', 'One gene', helix(40, 760, 250, 62, 180, (265, 535)) + line([(265, 340), (265, 360), (535, 360), (535, 340)], 5) + big(400, 405, 'this stretch is one gene', 30, '#c9641a') + big(400, 450, 'a real one has thousands of letters', 26))
b = path('M30,300 C60,300 70,300 95,300', w=8, col=DNA)
for i in range(4):
    x = 160 + i * 155; b += circ(x, 300, 52, '#8fd0c6') + path(f'M{x - 66},300 C{x - 60},235 {x + 60},225 {x + 58},285', w=8, col=DNA) + path(f'M{x - 58},318 C{x - 50},380 {x + 55},385 {x + 62},320', w=8, col=DNA) + path(f'M{x + 60},320 C{x + 80},300 {x + 80},300 {x + 92},300', w=8, col=DNA)
save('expl.3.2', 'How the thread is packed', b + lab(300, 480, 'a round protein', 315, 345) + lab(640, 150, 'DNA thread', 620, 239), 'like sewing thread on lots of little reels')
save('expl.3.3 term.1', 'The nucleus, cut open', nuc(400, 310, 190) + lab(120, 130, 'double skin', 235, 220) + lab(680, 130, 'a pore', 566, 247) + lab(120, 510, 'DNA', 320, 390))
# ---------- card 4: copy
b = path('M40,240 L230,240 Q280,240 300,170 L520,170 Q540,240 590,240 L760,240', w=12, col=DNA) + path('M40,310 L230,310 Q280,310 300,390 L520,390 Q540,310 590,310 L760,310', w=12, col=DNA) + ''.join(thin(x, 248, x, 302, '#a9a4b5', 7) for x in list(range(56, 232, 26)) + list(range(600, 760, 26)))
b += ''.join(tile(310 + i * 42, 342, c, 40) for i, c in enumerate('CGACT')) + ''.join(tile(310 + i * 42, 294, c, 40, '#f7c0b6') for i, c in enumerate('GCU')) + thin(308, 286, 440, 286, RED, 9) + el(470, 290, 46, 40, '#8fd0c6')
b += lab(250, 130, 'messenger RNA', 350, 284, 26) + lab(600, 130, 'the protein who builds it', 480, 262, 25) + big(120, 360, 'DNA', 28, DNA) + arr(520, 290, 575, 290, INK, 4)
save('expl.4.0', 'The ladder opens, and a copy is built', b, 'G fits C, C fits G, and U fits A.')
b = nuc(240, 300, 180) + path('M345,262 C368,246 378,234 395,228 C445,212 470,300 520,270 S600,240 640,275', w=10, col=RED) + big(240, 480, 'the DNA stays', 27, DNA).replace('y="480"', 'y="530"') + big(590, 220, 'messenger RNA', 27, RED) + arr(560, 330, 690, 330, RED, 6) + lab(470, 440, 'a pore', 401, 358)
save('expl.4.1', 'Only the copy goes out', b)
b = nuc(190, 290, 140) + path('M270,262 C290,246 296,238 310,234 C380,214 420,300 480,262 S570,250 600,280', w=9, col=RED) + ribo(660, 290, 1.9) + big(190, 480, 'nucleus', 28) + big(660, 380, 'ribosome', 28) + big(460, 210, 'messenger RNA', 28, RED)
save('term.5', 'A copy on its way', b, 'The DNA stays in the nucleus.')
# ---------- card 5: ribosome
S = 'AUGGCUGAAUUC'
xs = [70 + k * 168 for k in range(4)]
b = f'<path class="o" d="M215,330 Q215,130 380,125 Q560,130 560,330Z" fill="#9fb4e0"/>' + f'<path class="o" d="M225,394 L550,394 Q540,470 385,472 Q235,470 225,394Z" fill="#c3d0ee"/>' + thin(50, 390, 750, 390, RED, 10)
for k, x in enumerate(xs): b += tiles(x, 332, S[k * 3:k * 3 + 3], 46)
b += chain([(xs[0] + 69, 290), (xs[1] + 69, 285), (xs[2] + 69, 285)], 27) + bead(xs[3] + 69, 200, 27, 3) + big(xs[3] + 69, 160, 'comes next', 24) + dashed([(xs[3] + 69, 236), (xs[3] + 69, 322)], INK, 4) + big(388, 440, 'ribosome', 27) + arr(590, 450, 730, 450, INK, 6) + big(660, 490, 'moves this way', 24) + big(120, 220, 'the chain', 26) + thin(130, 230, 140, 256, INK, 3) + big(130, 450, 'messenger RNA', 25, RED)
save('expl.5.0', 'Three letters, one amino acid', b)
b = path('M400,400 L400,210', w=40, col=INK) + path('M400,400 L400,210', w=32, col=PUR) + bead(400, 160, 40, 1) + tiles(331, 350, 'CGA', 46) + tiles(193, 424, 'AUGGCUGAA', 46) + thin(180, 482, 620, 482, RED, 10) + lab(620, 130, 'amino acid', 440, 155) + lab(640, 240, 'the carrier (RNA)', 412, 290) + big(400, 530, 'messenger RNA', 27, RED)
save('expl.5.1', 'A carrier brings the right piece', b, 'C fits G, G fits C, A fits U.')
b = ''
for x, t, n in ((140, 'copy', 1), (400, 'carry', 2), (660, 'build', 3)): b += rect(x - 122, 110, 244, 330, '#fffaf0', 18) + circ(x - 60, 482, 24, TEAL) + big(x - 60, 492, str(n), 28, WHITE) + big(x - 24, 492, t, 32, INK, 'start')
b += path('M30,200 L70,200 Q90,160 110,160 L190,160 Q210,200 250,200', w=9, col=DNA) + path('M30,240 L70,240 Q90,300 110,300 L190,300 Q210,240 250,240', w=9, col=DNA) + squig(95, 262, 105, 2, 9, RED, 8) + big(140, 400, 'inside the nucleus', 24)
b += nuc(365, 260, 70) + squig(428, 250, 80, 2, 10, RED, 8) + big(400, 400, 'out through a pore', 24) + thin(550, 320, 770, 320, RED, 8) + ribo(660, 312, 1.7) + chain([(655, 250), (690, 215), (655, 185), (615, 205)], 17) + big(660, 400, 'at a ribosome', 24)
save('expl.5.2', 'From a gene to a protein', b)
save('term.6', 'A ribosome at work', thin(60, 395, 740, 395, RED, 12) + ribo(400, 370, 4) + chain([(400, 220), (455, 180), (515, 200), (560, 160), (620, 180)], 22) + big(400, 318, 'ribosome', 30, WHITE) + big(160, 445, 'messenger RNA', 27, RED) + big(600, 120, 'the new protein', 27))
# ---------- card 6, 7
b = ''
for i, (w, k, t, c) in enumerate((('GAG', 2, 'the right word', INK), ('GAA', 2, 'same piece', TEAL), ('GUG', 4, 'another piece', RED))):
    y = 110 + i * 140; b += tiles(90, y, w, 74) + arr(340, y + 42, 420, y + 42) + bead(480, y + 42, 38, k) + big(545, y + 52, t, 28, c, 'start')
    if i: b += rect(90 + (2 if i == 1 else 1) * 74 - 4, y - 4, 82, 90, 'none', 8).replace('class="o"', f'stroke="{RED}" stroke-width="7"')
save('expl.6.0', 'One letter changed', b, 'The red frame shows the letter that changed.')
b = rbc(230, 290, 120) + big(230, 460, 'round', 30) + f'<path class="o" d="M470,210 Q540,400 720,330 Q600,350 560,180 Q520,150 470,210Z" fill="#e06055"/>' + big(600, 460, 'curved, like a sickle', 30)
save('expl.6.1', 'Two red blood cells', b)
b = ''.join(thin(40, y, 280, y, '#8a6fd0', 5) for y in (270, 300, 330)) + poly([(300, 220), (370, 200), (400, 300), (370, 400), (300, 380), (275, 300)], '#cfe6f2') + ''.join(thin(385, 300, 620, 300 + k * 62, '#8a6fd0', 3) for k in (-3, -2, -1, 0, 1, 2, 3)) + rect(620, 90, 110, 420, '#2f3550', 6)
R = random.Random(4)
for r_ in (40, 90, 140, 190):
    for k in range(int(r_ / 9)):
        a = k * 2 * math.pi / int(r_ / 9) + r_; X, Y = 675 + r_ * .27 * math.cos(a), 300 + r_ * math.sin(a); b += dot(round(X, 1), round(Y, 1), R.choice((3, 5, 7)), WHITE)
save('expl.7.0', 'How to find a shape too small to see', b + big(150, 240, 'X-rays', 28) + big(340, 445, 'crystal of', 26) + big(340, 474, 'ribosomes', 26) + big(675, 545, 'spots', 28))
# ---------- card 8
b = nuc(60, 300, 130) + er(300, 230, 1.35) + bubble(465, 290, 26) + arr(425, 290, 437, 290, INK, 4).replace('425', '410') + arr(497, 290, 545, 290, INK, 5) + golgi(630, 240, 1.2) + bubble(740, 400, 22) + arr(690, 350, 722, 380, INK, 5) + big(300, 460, 'rough ER', 30) + big(465, 365, 'bubble', 26) + big(630, 200, 'Golgi body', 30) + big(75, 475, 'nucleus', 26)
save('expl.8.0', 'Two stops for a new protein', b, 'The dark dots on the rough ER are ribosomes.')
b = ''
for i, x in enumerate((145, 400, 655)):
    b += big(x, 130, 'outside', 24, BLUE) + big(x, 480, 'inside', 24) + big(x, 530, ('comes near', 'touches', 'opens')[i], 28, TEAL)
    w = 105
    if i == 0: b += thin(x - w, 200, x + w, 200, '#e0a43a', 14) + bubble(x, 350, 48) + arr(x, 290, x, 235, INK, 5)
    if i == 1: b += thin(x - w, 200, x + w, 200, '#e0a43a', 14) + bubble(x, 258, 48)
    if i == 2: b += path(f'M{x - w},200 L{x - 45},200 Q{x - 60},290 {x},292 Q{x + 60},290 {x + 45},200 L{x + w},200', w=14, col='#e0a43a') + ''.join(dot(x + a, y, 10, TEAL) for a, y in ((0, 170), (-34, 158), (32, 150)))
save('expl.8.1', 'How a protein gets out of the cell', b)
save('term.11', 'Golgi body', golgi(360, 220, 3) + bubble(600, 260, 30) + bubble(650, 380, 30) + arr(545, 290, 572, 275, INK, 4) + arr(540, 350, 615, 372, INK, 4) + big(640, 460, 'bubbles with proteins', 26))
# ---------- card 9: mitochondria
b = rect(70, 150, 300, 150, '#c9c3b2', 8) + big(220, 245, '₹500', 62) + sugar(220, 400, 50) + big(220, 490, 'one sugar', 30) + arr(400, 290, 470, 290, TEAL, 8) + ''.join(circ(530 + (i % 4) * 62, 170 + (i // 4) * 62, 27, YEL) + big(530 + (i % 4) * 62, 179 + (i // 4) * 62, '₹10', 20) for i in range(8)) + ''.join(atp(540 + (i % 3) * 82, 350 + (i // 3) * 52) for i in range(6)) + big(620, 490, 'lots of ATP', 30)
save('expl.9.0', 'Changing a big note into small coins', b)
b = rect(40, 120, 300, 370, JELLY, 20) + big(190, 160, 'in the jelly', 28) + sugar(190, 230, 40) + arr(190, 278, 190, 320, INK, 5) + poly([(150, 335), (182, 335), (182, 395), (150, 395), (134, 365)], WHITE) + poly([(198, 335), (230, 335), (246, 365), (230, 395), (198, 395)], WHITE) + big(190, 465, '2 ATP', 38, '#b06a00') + arr(345, 365, 410, 365, INK, 7)
b += el(600, 300, 185, 185, ORA) + el(600, 300, 168, 168, '#fde3bf') + big(600, 222, 'in the mitochondrion', 25) + o2(530, 265) + big(560, 274, 'with oxygen', 25, INK, 'start') + big(600, 335, 'about 30 ATP', 40, '#b06a00') + big(600, 375, 'altogether', 27)
save('expl.9.1', 'From one sugar', b, 'sugar is split in two first, and then taken apart completely')
b = mitoL(400, 300, 420, 260) + arr(70, 220, 190, 250) + sugar(95, 180, 20) + big(125, 188, 'split sugar', 25, INK, 'start').replace('x="125"', 'x="40"').replace('y="188"', 'y="145"') + o2(80, 350, 15) + arr(115, 350, 192, 330) + big(95, 400, 'oxygen', 25) + arr(612, 230, 690, 190) + atp(735, 180) + arr(618, 290, 680, 290) + big(740, 300, 'water', 25) + arr(612, 340, 680, 375) + big(700, 410, 'carbon', 25) + big(700, 437, 'dioxide', 25) + arr(480, 440, 510, 490, RED) + big(530, 525, 'warmth', 25, RED) + lab(300, 120, 'folded inner skin', 371, 262) + lab(230, 510, 'outer skin', 260, 397)
save('expl.9.2 term.7 term.9', 'A mitochondrion, cut open', b)
b = mito(140, 300, 210) + arr(260, 230, 500, 230, INK, 6) + atp(380, 190) + rect(520, 190, 240, 210, '#f2b5a5', 12) + ''.join(thin(530, y, 750, y, '#c9574a', 9) for y in range(215, 390, 30)) + arr(500, 370, 260, 370, INK, 6) + rect(338, 392, 84, 42, '#e7e2d3', 12) + big(380, 420, 'empty', 21) + big(140, 410, 'mitochondrion', 27) + big(640, 440, 'threads that pull', 27)
save('term.8', 'ATP goes back and forth', b, 'Filled again and again')
# ---------- card 10
b = f'<path class="o" d="M60,180 Q400,150 740,180 L740,420 Q400,450 60,420Z" fill="#f2b5a5"/>' + ''.join(thin(68, y, 732, y, '#c9574a', 9) for y in (205, 272, 340, 405)) + ''.join(mito(x + (k % 2) * 30, y, 66) for k, y in enumerate((238, 306, 373)) for x in range(105, 690, 72) if not (k == 1 and (330 < x < 430 or x > 650))) + el(400, 306, 52, 24, '#b79be0') + lab(400, 510, 'nucleus', 400, 322) + lab(150, 510, 'mitochondria', 180, 385) + lab(640, 130, 'threads that pull', 620, 203)
save('expl.10.0', 'A heart muscle cell', b)
R = random.Random(8); b = el(400, 300, 260, 185, '#e06055') + el(400, 300, 135, 90, '#ee9a90')
for k in range(26):
    a = k * 2.4; r_ = .35 + .5 * ((k * 7) % 26) / 26; b += o2(round(400 + 260 * r_ * math.cos(a)), round(300 + 185 * r_ * math.sin(a)), 9)
save('expl.10.1', 'A red blood cell', b + lab(690, 140, 'oxygen', 560, 200 + 12), 'no nucleus, no mitochondria')
# ---------- card 11
def chlL(x, y):
    b = el(x, y, 190, 115, '#8cc86a') + el(x, y, 174, 99, '#c6e6a8')
    for i, n in ((-1.5, 4), (-.5, 6), (.5, 6), (1.5, 4)): b += ''.join(rect(x + i * 78 - 32, y - n * 9 + k * 18, 64, 15, '#2f7d32', 7) for k in range(n))
    return b
b = sun(110, 130, 34) + arr(160, 160, 290, 225, '#e39a12', 8) + chlL(420, 300) + arr(90, 300, 220, 300) + big(110, 262, 'carbon', 24).replace('y="262"', 'y="250"') + big(110, 278, 'dioxide', 24) + arr(120, 430, 260, 385) + big(95, 462, 'water', 26) + arr(615, 260, 690, 220) + sugar(725, 200, 24) + big(725, 255, 'sugar', 26) + arr(615, 340, 690, 375) + o2(725, 385, 14) + big(715, 435, 'oxygen', 26) + lab(420, 500, 'stacks of green discs', 381, 350)
save('expl.11.0 term.10', 'A chloroplast, cut open', b)
def plant(lb=True, vac=(190, 130)):
    b = rect(90, 110, 620, 400, '#7bb35a', 26) + rect(106, 126, 588, 368, '#f4f7d8', 18) + el(400, 310, vac[0], vac[1], '#bfe3f7')
    b += ''.join(chl(x, y, 92, r) for x, y, r in ((170, 190, -60), (290, 155, 5), (500, 155, -4), (160, 400, 50), (300, 465, 0), (640, 210, 70), (640, 380, -70))) + ''.join(mito(x, y, 54, r) for x, y, r in ((155, 295, 80), (400, 150, 0), (410, 468, 0), (600, 460, -20), (590, 155, 30)))
    return b + nuc(505, 440, 40, True, 6)
save('expl.11.1', 'A leaf cell', plant(0) + big(400, 318, 'vacuole (water)', 27) + lab(60, 78, 'wall', 98, 140, 25, 'start') + lab(235, 84, 'chloroplast', 280, 145) + lab(440, 84, 'mitochondrion', 405, 145) + lab(640, 556, 'nucleus', 515, 450), None)
save('term.13', 'A beetroot cell', rect(90, 110, 620, 400, '#d9a0b6', 26) + rect(106, 126, 588, 368, '#fbeef2', 18) + el(400, 310, 270, 160, '#c9386e') + nuc(160, 180, 34, True, 6) + mito(160, 430, 60, 40) + mito(640, 180, 60, 40) + mito(640, 440, 60, -40) + big(400, 320, 'vacuole', 36, WHITE), 'The red is kept in one big bag.')
# ---------- card 12
b = mito(110, 300, 120, 20) + arr(185, 300, 250, 300) + lyso(400, 300, 135, True) + arr(545, 300, 610, 300) + ''.join(dot(650 + (i % 3) * 36, 262 + (i // 3) * 36, 10, '#d98a3c') for i in range(9)) + big(110, 400, 'old', 27) + big(110, 430, 'mitochondrion', 25) + big(400, 480, 'lysosome', 30) + big(685, 400, 'small pieces', 25) + big(685, 430, 'to use again', 25)
save('expl.12.0', 'Taking old parts to pieces', b)
save('term.12', 'A lysosome', lyso(400, 300, 165) + lab(650, 130, 'a germ, in pieces', 465, 300), 'a bag of strong juice')
b = ''
for x, v, t in ((205, 1, 'plenty of water'), (595, 0, 'too little water')):
    b += rect(x - 150, 120, 300, 340, '#7bb35a', 20) + rect(x - 136, 134, 272, 312, '#f4f7d8', 14) + (rect(x - 115, 150, 230, 280, '#9fd0f2', 50) if v else el(x, 300, 62, 84, '#9fd0f2')) + nuc(x + (95 if not v else 100), 170, 20, False, 0)
    if v: b += arr(x - 40, 290, x - 105, 290, BLUE, 6) + arr(x + 40, 290, x + 105, 290, BLUE, 6) + arr(x, 250, x, 165, BLUE, 6) + arr(x, 330, x, 415, BLUE, 6)
    b += big(x, 505, t, 28) + big(x, 540, 'firm' if v else 'limp', 28, TEAL if v else RED)
save('expl.12.1', 'The vacuole of a plant cell', b)
# ---------- card 13
def book(x, y, hi, s=1, col=ORA):
    b = rect(-62, -40, 60, 80, WHITE, 4) + rect(2, -40, 60, 80, WHITE, 4) + ''.join(thin(-52 + (64 if k > 3 else 0), -24 + (k % 4) * 17, -12 + (64 if k > 3 else 0), -24 + (k % 4) * 17, '#c9c3d6', 5) for k in range(8)) + (rect(-58, -36, 52, 72, col, 4) if hi == 0 else rect(6, -36, 52, 72, col, 4))
    return g(b, x, y, s)
b = el(210, 290, 180, 120, '#f2b5a5') + ''.join(thin(70, y, 350, y, '#c9574a', 8) for y in (200, 380)) + circ(210, 290, 84, '#e9defa') + book(210, 290, 0, 1, '#e0705f') + rect(430, 200, 340, 180, '#eac7a3', 30) + circ(600, 290, 84, '#e9defa') + book(600, 290, 1, 1, '#c58a50') + big(210, 460, 'muscle cell', 30) + big(600, 460, 'skin cell', 30) + big(210, 498, 'page: threads that pull', 24, RED) + big(600, 498, 'page: tough keratin', 24, RED)
save('expl.13.0', 'The same book, another page', b)
b = helix(60, 740, 420, 34, 150, (400, 640)) + el(310, 395, 62, 44, '#8fd0c6') + big(310, 405, 'switch', 25) + squig(430, 340, 180, 3, 10, RED, 8) + big(520, 310, 'a copy is made', 26, RED) + big(520, 500, 'the gene', 27, '#c9641a') + big(120, 140, 'a signal', 29, BLUE) + arr(150, 160, 285, 340, BLUE, 8) + circ(140, 185, 16, '#7ec8e8') + path('M30,230 Q400,120 780,230', w=12, col='#e0a43a') + big(600, 160, 'skin of the cell', 25)
save('expl.13.1', 'How a page is opened', b, 'A protein sits down beside the gene and switches it on.')
# ---------- card 14, 15
def tad(x, y, s=1): return g(f'<path class="o" d="M40,0 Q90,-34 150,-6 Q90,30 40,10Z" fill="#8a9a5a"/>' + el(0, 0, 54, 36, '#6f7f42') + dot(-28, -10, 6, WHITE) + dot(-28, -10, 3), x, y, s)
b = tad(95, 190, 1) + arr(110, 245, 130, 300, INK, 5) + rect(60, 310, 170, 120, '#f2cfa5', 20) + nuc(145, 370, 36, True, 6) + big(145, 470, 'a gut cell', 28) + arr(250, 370, 440, 320, DNA, 8) + nuc(345, 318, 30, True, 6) + circ(590, 320, 140, '#dfe6b8') + f'<circle cx="590" cy="320" r="38" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="8 8"/>' + big(590, 500, "a frog's egg,", 28) + big(590, 532, 'her own nucleus is gone', 25)
save('expl.14.0', 'A nucleus moves into an egg', b)
b = circ(130, 300, 80, '#dfe6b8') + nuc(130, 300, 26, True, 6) + arr(225, 300, 280, 300) + circ(370, 300, 72, '#dfe6b8') + ''.join(circ(370 + dx, 300 + dy, 26, '#cbd69a') for dx, dy in ((-34, -28), (20, -38), (40, 10), (0, 34), (-42, 22), (0, -2))) + arr(455, 300, 510, 300) + tad(590, 300, 1.15) + big(130, 430, 'one egg', 27) + big(370, 430, 'many cells', 27) + big(640, 430, 'a tadpole', 27)
save('expl.14.1', 'What came out of the egg', b)
def ace(x, y, cap=1, h=230, n=True, foot='#6db356', st='#8cc86a'):
    b = path(f'M{x},{y} L{x},{y - h}', w=22, col=INK) + path(f'M{x},{y} L{x},{y - h}', w=15, col=st) + f'<path class="o" d="M{x - 42},{y + 34} Q{x - 20},{y - 12} {x},{y - 12} Q{x + 20},{y - 12} {x + 42},{y + 34} L{x + 16},{y + 22} L{x},{y + 38} L{x - 16},{y + 22}Z" fill="{foot}"/>' + (circ(x, y + 8, 11, '#8f6fd0') if n else '')
    if cap == 1: b += f'<path class="o" d="M{x - 74},{y - h + 8} Q{x},{y - h - 62} {x + 74},{y - h + 8} Q{x},{y - h + 34} {x - 74},{y - h + 8}Z" fill="{st}"/>'
    if cap == 2: b += ''.join(el(x + 46 * math.cos(math.radians(a)), y - h - 6 + 30 * math.sin(math.radians(a)), 30, 12, foot, a) for a in range(0, 360, 45))
    return b
save('expl.15.0', 'Acetabularia: one single cell', ace(400, 450, 1, 290) + lab(620, 180, 'cap', 455, 155, 29) + lab(620, 300, 'stalk', 410, 310, 29) + lab(620, 440, 'foot', 436, 470, 29) + lab(200, 540, 'nucleus', 396, 460, 29))
b = ace(130, 430, 1, 220, True, '#6db356', '#8cc86a') + ace(340, 430, 2, 220, True, '#3f9aa8', '#7cc4cf') + arr(440, 310, 530, 310, TEAL, 8) + ace(650, 430, 2, 220, True, '#3f9aa8', '#8cc86a') + big(130, 510, 'smooth kind', 26) + big(340, 510, 'flower kind', 26) + lab(510, 385, 'stalk: smooth kind', 640, 345, 24) + lab(660, 535, 'foot: flower kind', 655, 466, 25)
save('expl.15.1', 'Whose cap will it be?', b)
# ---------- card 16..19
ringd = lambda x, y, r=26: f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{DNA}" stroke-width="7"/>'
def bac(x, y, s=1, tail=True): return g((path('M70,0 q20,-20 40,0 t40,0', w=5) if tail else '') + rect(-72, -38, 144, 76, '#a9d8a0', 38) + ringd(-22, 0, 20) + dots([(18, -14), (36, 6), (14, 16), (50, -12)], 5), x, y, s)
b = big(200, 110, 'mitochondrion', 29) + big(600, 110, 'bacterium', 29)
b += el(200, 200, 110, 60, ORA) + el(200, 200, 96, 47, '#fde3bf') + ringd(170, 200, 22) + dots([(215, 185), (235, 205), (210, 220), (255, 190)], 6) + bac(590, 200, 1.35, False)
b += ''.join(el(x, 400, 62, 42, ORA) + el(x, 400, 50, 31, '#fde3bf') + ringd(x - 12, 400, 14) for x in (135, 260)) + ''.join(g(rect(-58, -38, 116, 76, '#a9d8a0', 38) + ringd(-10, 0, 15), x, 400) for x in (532, 652)) + big(200, 490, 'splits in two', 27) + big(600, 490, 'splits in two', 27) + lab(400, 180, 'ring of DNA', 195, 205, 25) + thin(400, 190, 545, 200, INK, 2.5) + lab(400, 290, 'ribosomes', 237, 210, 25) + thin(400, 262, 628, 215, INK, 2.5)
save('expl.16.0', 'So alike', b)
b = ''
for i, x in enumerate((140, 400, 660)):
    if i == 0: b += cell(x + 20, 320, 95, 110) + nuc(x + 40, 340, 28, True, 5) + bac(x - 60, 170, .6, False)
    if i == 1: b += f'<path class="o" d="M{x - 30},230 Q{x - 120},250 {x - 95},340 Q{x - 60},430 {x + 30},420 Q{x + 110},400 {x + 105},310 Q{x + 95},220 {x + 50},222 Q{x + 60},290 {x + 10},292 Q{x - 42},290 {x - 30},230Z" fill="#f5d9a0"/>' + bac(x + 10, 238, .55, False) + nuc(x + 10, 360, 28, True, 5)
    if i == 2: b += cell(x, 320, 105, 110) + nuc(x + 30, 350, 28, True, 5) + bac(x - 25, 270, .6, False)
    b += big(x, 490, ('outside', 'going in', 'living inside')[i], 28)
save('expl.16.1', 'The bacterium who stayed', b + arr(245, 320, 285, 320) + arr(515, 320, 548, 320), 'Scientists still discuss if the larger cell had a nucleus by then.')
save('term.15', 'One lives inside the other', cell(400, 300, 260, 200) + nuc(500, 340, 62) + bac(300, 260, 1.1, False) + lab(150, 120, 'the bacterium', 270, 235) + lab(660, 120, 'the larger cell', 590, 180))
b = circ(290, 310, 205, '#fbe3c0') + ''.join(mito(round(290 + r_ * math.cos(k * 6.283 / n + r_)), round(310 + r_ * math.sin(k * 6.283 / n + r_)), 24, k * 37 % 180, False) for r_, n in ((185, 30), (155, 25), (125, 20), (95, 15)) for k in range(n)) + nuc(290, 310, 62)
b += el(620, 300, 15, 11, '#9fb4e0') + ''.join(dot(600 - i * 6, 300, 3, '#d9762a') for i in range(3)) + squig(504, 300, 82, 2, 6, INK, 3) + big(600, 265, 'sperm', 28) + big(290, 548, 'egg', 30)
b += f'<circle cx="640" cy="440" r="92" fill="#fff" stroke="{INK}" stroke-width="4"/>' + thin(600, 315, 580, 370, INK, 2) + thin(634, 312, 690, 362, INK, 2) + el(680, 440, 42, 32, '#9fb4e0') + ''.join(mito(624 - i * 16, 440 + (8 if i % 2 else -8), 26, 70, False) for i in range(4)) + thin(570, 440, 550, 440, INK, 4)
save('expl.17.0', 'An egg and a sperm', b + big(640, 566, 'made bigger', 24) + lab(680, 190, 'mitochondria', 470, 245, 25))
b = ''
for i, (c, t) in enumerate((('#7a9a5a', "great-|grandmother"), ('#c9883c', "grandmother|"), ('#b8508a', 'mother|'), ('#2f8f86', 'you|'))):
    x = 110 + i * 193; b += person(x, 270, 1.15, c) + mito(x, 375, 56) + ''.join(big(x, 435 + 30 * j, k, 25) for j, k in enumerate(t.split('|')))
    if i < 3: b += arr(x + 50, 375, x + 142, 375, RED)
save('expl.17.1', 'Passed on by the mothers', b, 'Each mother passed them on to her child.')
b = ''
for y, a_, c_ in ((205, 'nucleus first', 1), (410, 'bacterium first', 0)):
    b += big(30, y - 78, a_, 27, TEAL, 'start') + circ(150, y, 62, JELLY) + squig(118, y, 62, 2, 9) + arr(225, y, 290, y) + circ(390, y, 66, JELLY) + arr(470, y, 535, y) + circ(650, y, 72, JELLY) + nuc(672, y + 12, 32, True, 5) + mito(620, y - 24, 50)
    b += nuc(390, y, 32, True, 5) if c_ else (squig(360, y + 18, 62, 2, 8) + bac(390, y - 22, .42, False))
save('expl.18.0', 'What came first?', b, 'Both end with a cell like ours. Which way was it?')
b = ''.join(path(d, w=15, col=INK) + path(d, w=9, col='#e9c98a') for d in ('M400,300 C470,230 520,260 600,150', 'M400,300 C480,320 560,330 690,300', 'M400,300 C440,390 520,410 560,490', 'M400,300 C330,230 260,240 190,150', 'M400,300 C310,330 240,320 110,350', 'M400,300 C370,400 300,420 270,500')) + circ(400, 300, 62, '#e9c98a') + squig(368, 300, 64, 2, 9) + bac(560, 215, .55, False) + lab(690, 120, 'arm', 585, 175, 28) + lab(700, 410, 'a bacterium', 580, 225, 26)
save('expl.18.1', 'An Asgard archaeon', b, 'less than a thousandth of a millimetre wide')
b = big(200, 110, 'cell', 32) + big(600, 110, 'city', 32)
rowy = [165, 265, 365, 465]; A_ = [('nucleus', 'library'), ('mitochondria', 'power station'), ('ribosomes', 'workshops'), ('Golgi body', 'post office')]
for y, (a_, c_) in zip(rowy, A_): b += big(160, y + 10, a_, 27, INK, 'start') + arr(345, y, 445, y, TEAL, 5) + big(480, y + 10, c_, 27, INK, 'start')
b += nuc(95, 165, 36, True, 6) + mito(95, 265, 74) + ribo(95, 365, 1) + golgi(95, 440, .62)
def house(x, y, c, k): return rect(x - 34, y - 22, 68, 48, c, 3) + ({'lib': ''.join(rect(x - 26 + i * 13, y - 12, 9, 30, ['#c9574a', BLUE, GRN, YEL][i], 1) for i in range(4)), 'pow': rect(x + 8, y - 50, 14, 30, '#9aa3b5', 1) + poly([(x - 8, y - 14), (x + 8, y - 14), (x, y), (x + 10, y), (x - 8, y + 22), (x - 2, y + 4), (x - 14, y + 4)], YEL), 'work': poly([(x - 34, y - 22), (x - 34, y - 42), (x, y - 22), (x, y - 42), (x + 34, y - 22)], c) + rect(x - 12, y - 4, 24, 30, '#8a6a4a', 1), 'post': rect(x - 20, y - 10, 40, 26, WHITE, 2) + line([(x - 20, y - 10), (x, y + 6), (x + 20, y - 10)], 3)}[k])
b += house(720, 165, '#e9d9b8', 'lib') + house(720, 265, '#c9ced8', 'pow') + house(720, 365, '#e0a87a', 'work') + house(720, 465, '#e88a7a', 'post')
save('expl.19.0', 'What goes with what', b)
b = thin(40, 450, 760, 450, '#7ab6a4', 26) + ''.join(thin(x, 438, x, 462, '#4f8f7c', 3) for x in range(60, 760, 30)) + circ(330, 180, 105, '#d8ecfa') + ''.join(dot(330 + 55 * math.cos(k), 180 + 55 * math.sin(k), 11, TEAL) for k in range(6)) + path('M340,282 L395,360', w=12, col='#8a6fd0') + path('M395,360 L360,430', w=14, col='#8a6fd0') + path('M395,360 L455,426', w=14, col='#8a6fd0') + el(356, 434, 26, 13, '#b79be0') + el(462, 434, 26, 13, '#b79be0') + arr(540, 390, 680, 390, INK, 6) + lab(600, 130, 'a bubble full of proteins', 420, 160, 25) + lab(620, 300, 'the protein who walks', 400, 345, 25) + big(620, 510, 'the track', 27)
save('expl.19.1', 'Walking along a track', b, 'one ATP for each step')
# chromosome
b = path('M330,190 Q420,300 330,410', w=52, col=INK) + path('M330,190 Q420,300 330,410', w=42, col='#9a7fd6') + path('M460,190 Q370,300 460,410', w=52, col=INK) + path('M460,190 Q370,300 460,410', w=42, col='#9a7fd6') + squig(480, 410, 110, 4, 16, DNA, 6) + helix(600, 760, 410, 28, 110) + big(395, 500, 'one chromosome, wound up tightly', 27).replace('x="395"', 'x="330"') + lab(660, 300, 'the DNA thread', 560, 400, 26)
save('term.14', 'A chromosome', b, 'It looks like an X when the cell is about to divide.')

# ---------- e1
def tray_(y=430): return rect(60, y, 680, 30, '#a8763e', 10)
CX = (150, 317, 484, 651); LAB = ('cold', 'warm', 'hot', 'cold + soap')
save('setup.e1.0', '', table(440) + tray_() + ''.join(cup(x, 320, l, None, 1.05) + big(x, 285, t, 27) for x, l, t in zip(CX, 'ABCD', LAB)) + q(400, 180, 90))
b = table(440) + rect(50, 250, 330, 190, '#e0b67a', 14) + ''.join(rect(95 + (i % 4) * 62, 300 + (i // 4) * 62, 42, 42, BEET, 3) for i in range(8)) + thin(95, 285, 137, 285, INK, 4) + big(116, 272, '1 cm', 25) + rect(250, 190, 60, 15, BEET, 2) + big(280, 175, '3 mm thick', 25) + bowl(590, 330, 300, '#dff0fb') + ''.join(rect(500 + i * 42, 318 + (i % 2) * 12, 26, 14, BEET, 2) for i in range(5)) + big(590, 285, 'rinse in cold water', 27)
save('setup.e1.1', '', b + big(215, 490, '8 squares', 29))
b = table(440) + tray_() + ''.join(cup(x, 335, l, '#bfe3f7', 1) for x, l in zip(CX, 'ABCD')) + spoon(512, 318, 14, .9) + g(kettle(0, 0, .95), 360, 140, 1, 16) + path('M446,132 Q480,150 478,326', w=10, col='#8fd0f2') + bottle(715, 260, '#a9d8a0', 'soap', 90) + big(150, 300, 'cold', 26) + big(300, 300, 'warm', 26) + big(160, 110, 'a grown-up', 26) + big(160, 140, 'pours', 26)
save('setup.e1.2', '', b + big(400, 540, 'the same height of water in all four', 28))
b = table(440) + tray_() + ''.join(cup(x, 335, l, '#e9edf2', 1) + q(x, 348, 36) for x, l in zip(CX, 'ABCD')) + person(250, 200, 1.25, '#2f8f86') + clock(560, 130, 50, '') + big(640, 140, '5, 10, 20', 27, INK, 'start') + big(640, 172, 'minutes', 27, INK, 'start')
b += ''.join(circ(110 + i * 140, 520, 24, c) + big(110 + i * 140 + 36, 530, str(n), 28, INK, 'start') for i, (n, c) in enumerate(((0, '#f4f9fc'), (1, '#fbe3ec'), (3, '#ee9dbd'), (5, '#b3134f')))) + big(690, 530, 'score', 27)
save('setup.e1.3', '', b)
b = table(440) + el(470, 400, 260, 72, WHITE) + el(470, 396, 215, 54, '#f6f7f9') + ''.join(big(330 + i * 95, 410, l, 30) for i, l in enumerate('ABCD')) + cup(110, 320, '', '#e9edf2', 1) + spoon(215, 250, -62, 1.1) + big(400, 180, 'lift them out with a spoon', 29) + big(400, 218, 'C is still hot!', 29, RED)
save('setup.e1.4', '', b)
b = table(470) + person(190, 340, 1.6, '#2f8f86') + says(330, 110, 400, 210, '', 30) + frows(365, 170, ['What did you think?', 'What did you see?', 'Why did it happen?'], INK, 30, 52) + el(530, 455, 190, 48, WHITE) + ''.join(big(440 + i * 60, 465, '?', 32, RED) for i in range(4))
save('setup.e1.5', '', b)
b = table(330) + beetroot(90, 220, .95) + ''.join(cup(215 + i * 95, 130, '', None, .72) for i in range(4)) + kettle(700, 150, .9) + rect(30, 400, 220, 120, '#e0b67a', 12) + rect(60, 440, 110, 22, STEEL, 4) + rect(168, 438, 60, 26, INK, 5) + bottle(300, 520, '#a9d8a0', 'soap') + bowl(435, 420, 150) + spoon(540, 430, 0, .9) + rect(580, 490, 190, 26, '#a8763e', 8) + clock(620, 400, 34) + rect(675, 360, 70, 90, WHITE, 3) + pen(712, 470, YEL, -10) + el(670, 556, 90, 24, WHITE) + el(670, 554, 66, 15, '#f6f7f9')
save('flow.e1', '', b)
# ---------- e2
SOAPY = '#eef3e2'; MASH = '#f3e3a0'
b = rect(60, 90, 330, 430, '#dbe6ef', 20) + rect(85, 115, 280, 180, '#f4f9fc', 10) + bottle(225, 285, '#bfe3f7', 'alco-|hol', 125) + rect(85, 320, 280, 170, '#eef3f7', 10) + big(225, 365, 'freezer: 1 hour', 27) + banana(580, 330, 1.5) + q(590, 250, 90)
save('setup.e2.0', '', b)
fork = g(rect(-5, -120, 10, 120, STEEL, 4) + rect(-20, 0, 40, 12, STEEL, 3) + ''.join(rect(-20 + k * 12, 8, 6, 46, STEEL, 2) for k in range(4)), 410, 210, 1.1, 20)
save('setup.e2.1', '', table(440) + bowl(400, 300, 320, MASH) + fork + cup(120, 320, '', '#bfe3f7', 1) + big(120, 285, 'warm water', 26) + spoon(660, 400, 75, 1) + el(634, 405, 16, 8, WHITE) + big(670, 360, 'salt', 27))
save('setup.e2.2', '', table(440) + bowl(380, 300, 320, MASH) + spoon(400, 290, 18, 1.2) + bottle(660, 440, '#a9d8a0', 'soap', 150) + path('M290,300 Q380,336 470,302', w=5, col='#b59a3a') + clock(130, 340, 44, '3 min, slowly'))
strainer = lambda x, y: f'<path class="o" d="M{x - 70},{y} Q{x},{y + 90} {x + 70},{y}Z" fill="#fffdf5"/>' + thin(x + 70, y, x + 150, y - 14, INK, 9)
save('setup.e2.3', '', table(480) + glass(250, 470, 130, 230, [(.33, MASH)]) + strainer(250, 222) + g(bowl(0, 0, 170, MASH), 130, 130, 1, 25) + path('M205,168 Q245,175 250,228', w=12, col='#e0cb6a') + glass(600, 470, 130, 230, [(.33, SOAPY)]) + big(250, 520, 'banana', 28) + big(600, 520, 'check glass: no banana', 27) + big(400, 335, 'cloth', 26) + thin(365, 325, 300, 265, INK, 3))
b = table(480) + glass(430, 475, 140, 270, [(.33, MASH), (.33, '#dff0fb')]) + g(bottle(0, 0, '#bfe3f7', '', 120), 190, 190, 1, 78) + path('M340,160 Q368,172 370,300', w=8, col='#8fd0f2') + big(520, 345, 'alcohol', 28, INK, 'start') + big(520, 440, 'banana liquid', 28, INK, 'start') + big(190, 100, 'a grown-up pours', 28) + big(575, 130, 'No flame near this!', 29, RED) + big(190, 360, 'slowly, down', 27) + big(190, 392, 'the side', 27)
save('setup.e2.4', '', b)
save('setup.e2.5', '', table(480) + glass(400, 475, 150, 270, [(.33, MASH), (.33, '#dff0fb')]) + thin(470, 110, 405, 385, '#c79a5a', 9) + path('M430,120 q30,-26 60,0 q14,24 -18,30', w=5, col=RED) + arr(478, 148, 462, 152, RED, 4) + big(560, 105, 'turn it slowly', 28, INK, 'start') + big(500, 400, 'where the layers meet', 27, INK, 'start') + thin(478, 388, 495, 392, INK, 3))
b = table(330) + banana(120, 200, 1) + cup(290, 160, '', '#bfe3f7', .9) + big(290, 130, 'water', 24) + bowl(440, 180, 130, WHITE) + big(440, 150, 'salt', 24).replace('y="150"', 'y="145"') + bottle(570, 260, '#a9d8a0', 'soap') + bottle(690, 260, '#bfe3f7', 'alco-|hol') + bowl(140, 420, 180) + g(rect(-5, -60, 10, 90, STEEL, 4) + ''.join(rect(-18 + k * 12, 28, 6, 40, STEEL, 2) for k in range(4)), 270, 440) + rect(320, 400, 110, 90, '#fffdf5', 4) + big(375, 455, 'cloth', 24) + strainer(510, 420) + glass(660, 520, 56, 150) + glass(740, 520, 56, 150) + thin(330, 530, 450, 530, '#fdf0d0', 7)
save('flow.e2', '', b)
# ---------- e3
MO = '#5f9a3c'
save('setup.e3.0', '', rect(440, 70, 280, 220, '#1f2a55', 8) + circ(640, 130, 30, '#f6e3a0') + ''.join(dot(x, y, 4, WHITE) for x, y in ((480, 110), (540, 180), (580, 100), (500, 240), (680, 230))) + table(440) + bowl(300, 300, 360, '#cfe8f7') + ''.join(el(170 + (k * 53) % 260, 292 + (k * 17) % 30, 9, 7, MO) for k in range(34)) + big(220, 170, '2 cups of moong,', 28) + big(220, 206, 'for one night', 28))
save('setup.e3.1', '', table(440) + rect(110, 300, 240, 130, '#9aa3b5', 14) + el(230, 300, 120, 26, '#dfe8d0') + thin(350, 330, 440, 320, INK, 16) + ''.join(path(f'M{x},260 q-14,-24 0,-46 q14,-22 0,-44', w=5, col='#b9c0cc') for x in (180, 230, 280)) + ''.join(el(150 + (k * 47) % 160, 294 + (k * 7) % 14, 8, 6, '#8a9a5a') for k in range(16)) + bowl(600, 340, 240, '#dff0d0') + ''.join(el(510 + (k * 47) % 180, 332 + (k * 7) % 18, 9, 7, MO) for k in range(20)) + big(230, 490, 'boiled, by a grown-up', 27, RED) + big(600, 490, 'not boiled', 27, TEAL))
save('setup.e3.2', '', table(470) + flask(210, 390, 'living', 1.15) + flask(420, 390, 'boiled', 1.15) + rect(560, 280, 200, 190, '#c99a5f', 6) + rect(590, 240, 140, 60, '#e8a0a0', 20) + big(660, 380, 'box', 28) + big(660, 225, 'towels', 27) + lab(315, 110, 'loose handkerchief', 225, 172, 27) + thin(330, 120, 405, 172, INK, 2.5))
save('setup.e3.3', '', table(470) + flask(260, 390, 'living', 1.15, False) + flask(540, 390, 'boiled', 1.15, False) + probe(260, 150, '?', 60) + probe(540, 150, '?', 60) + big(400, 540, 'the next morning', 28))
save('setup.e3.4', '', table(470) + flask(200, 400, 'living', 1.05) + flask(350, 400, 'boiled', 1.05) + person(600, 340, 1.5, '#c9883c') + says(440, 90, 300, 90, 'Nobody lit a fire...', 28))
b = table(330) + rect(50, 130, 130, 160, '#f3ead2', 14) + heap(115, 265, MO, 20, 8, 48) + big(115, 180, 'moong', 26) + flask(260, 230, '', .8, False) + flask(360, 230, '', .8, False) + probe(460, 160, '25°', 110) + rect(540, 210, 90, 70, WHITE, 6) + rect(560, 190, 90, 70, '#f6e7ef', 6) + big(600, 175, '2 handkerchiefs', 23).replace('x="600"', 'x="640"') + rect(60, 390, 180, 60, '#e8a0a0', 14) + rect(60, 455, 180, 60, '#9fc4e8', 14) + rect(290, 390, 150, 130, '#c99a5f', 4) + rect(480, 440, 110, 70, '#9aa3b5', 10) + thin(590, 460, 640, 452, INK, 12) + strainer(620, 380) + bowl(715, 470, 110)
save('flow.e3', '', b)
# ---------- a1
DOTS = 'RRBYYRBB'
code = lambda x, y: rect(x, y, 300, 250, WHITE, 6) + ''.join(''.join(circ(x + 30 + j * 82 + i * 30, y + 38 + k * 58, 13, DOTC[c]) for j, w in enumerate(ws) for i, c in enumerate(w)) + grain(x + 272, y + 38 + k * 58, gr, 1.4) for k, (ws, gr) in enumerate(((('RR', 'RB', 'YY'), 'chana'), (('RY', 'YR'), 'rice'), (('BR', 'BB'), 'moong'), (('BY', 'YB'), 'rajma')))) + ''.join(thin(x + 8, y + 67 + k * 58, x + 292, y + 67 + k * 58, '#d5d0c0', 2) for k in range(3))
save('setup.a1.0', '', plate(220, 300, 200, 70) + rect(45, 262, 350, 56, WHITE, 4) + dotrow(75, 290, DOTS, 16, 41) + big(220, 420, 'the nucleus plate', 28) + code(460, 150) + big(610, 135, 'the code', 28) + ''.join(big(610, 440 + i * 30, t, 23) for i, t in enumerate(('top to bottom:', 'chana, rice, moong, rajma'))))
save('setup.a1.1', '', plate(200, 400, 180, 62) + rect(35, 364, 330, 54, WHITE, 4) + dotrow(63, 391, DOTS, 15, 39) + plate(630, 400, 150, 56) + note(290, 130, 320, 90) + dotrow(315, 175, DOTS, 14, 38) + arr(230, 340, 330, 235, INK, 5) + arr(570, 235, 620, 345, RED, 8) + big(200, 510, 'the strip stays', 28) + big(630, 510, 'the other plate', 28) + big(450, 110, 'your copy', 27))
def read(y, s, mk=None): return note(200, y - 32, 400, 74) + dotrow(228, y + 2, s, 17, 48) + ''.join(line([(212 + k * 96, y + 50), (212 + k * 96, y + 58), (292 + k * 96, y + 58), (292 + k * 96, y + 50)], 4) for k in range(4)) + (f'<circle cx="{228 + mk * 48}" cy="{y + 2}" r="25" fill="none" stroke="{RED}" stroke-width="5"/>' if mk is not None else '')
spots = lambda y: ''.join(f'<circle cx="{252 + k * 96}" cy="{y}" r="24" fill="#fff" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' for k in range(4))
save('setup.a1.2', '', read(110, DOTS) + plate(400, 260, 260, 62) + spots(256) + arr(252, 180, 252, 220, RED, 6) + ''.join(bowl(130 + i * 180, 410, 140, '#fff8e8') + heap(130 + i * 180, 412, GR[k][0], 10, GR[k][1] * .9, 44, i) + big(130 + i * 180, 510, k, 27) for i, k in enumerate(GR)))
save('setup.a1.3', '', read(130, 'RBBYYRBB', 1) + spots(232) + read(365, 'YRBYYRBB', 0) + spots(467) + big(100, 142, 'note 2', 28) + big(100, 377, 'note 3', 28), 'The red circle shows the dot that is different.')
b = table(330) + rect(50, 120, 330, 46, WHITE, 3) + big(215, 110, 'paper strip', 25) + rect(60, 190, 110, 130, WHITE, 3) + pen(260, 225, DOTC['R'], -8) + pen(260, 260, DOTC['B'], -8) + pen(260, 295, DOTC['Y'], -8) + ''.join(note(430 + i * 105, 150 + i * 8, 90, 90) for i in range(3)) + big(575, 130, '3 small notes', 25) + ''.join(bowl(100 + i * 125, 385, 105, '#fff8e8') + heap(100 + i * 125, 387, GR[k][0], 9, GR[k][1] * .75, 32, i) + big(100 + i * 125, 465, k, 24) for i, k in enumerate(GR)) + plate(660, 400, 110, 36) + plate(660, 480, 110, 36)
save('flow.a1', '', b)
# ---------- a2
def who(x, y, k, s=1):
    if k == 0: return rbc(x, y, 34 * s)
    if k == 1: return el(x + 18 * s, y, 18 * s, 13 * s, '#9fb4e0') + squig(x - 44 * s, y, 46 * s, 2, 5, INK, 4)
    if k == 2: return rect(x - 34 * s, y - 30 * s, 68 * s, 60 * s, '#d99a7a', 10) + nuc(x, y, 14 * s, False, 0)
    if k == 3: return rect(x - 46 * s, y - 20 * s, 92 * s, 40 * s, '#f2b5a5', 8) + ''.join(thin(x - 40 * s, y + d * s, x + 40 * s, y + d * s, '#c9574a', 4) for d in (-10, 10)) + el(x, y, 12 * s, 6 * s, '#b79be0')
    return circ(x, y, 46 * s, '#fbe3c0') + nuc(x, y, 14 * s, False, 0)
NAM = ('red blood|cell', 'sperm|cell', 'liver|cell', 'heart mus-|cle cell', 'egg|cell')
b = ''.join(slip(x, y, NAM[k], 140, 180) + who(x, y + 66, k, .95) for k, x, y in ((2, 90, 130), (4, 245, 150), (0, 400, 130), (3, 555, 150), (1, 710, 130))) + arr(90, 420, 710, 420, INK, 7) + big(100, 470, 'fewest', 30, INK, 'start') + big(700, 470, 'most', 30, INK, 'end') + q(400, 490, 60)
save('setup.a2.0', '', b)
b = ''.join(slip(90 + i * 155, 190, NAM[k], 140, 180, n) + who(90 + i * 155, 256, k, .95) for i, (k, n) in enumerate(((0, 'none'), (1, '50 to 75'), (2, '1,000-2,000'), (3, 'thousands'), (4, '1 lakh +'))))
save('setup.a2.1', 'Mitochondria in one cell', b + arr(90, 440, 710, 440, INK, 7), 'counted by scientists in microscope pictures')
save('setup.a2.2', '', slip(200, 170, NAM[4], 200, 220, '1,00,000') + who(200, 265, 4, 1.4) + slip(600, 170, NAM[2], 200, 220, '1,000') + who(600, 265, 2, 1.4) + big(400, 300, 'how many', 28) + big(400, 335, 'times?', 28) + q(400, 250, 60))
save('flow.a2', '', table(300) + ''.join(g(rect(-62, -80, 124, 160, WHITE, 5), 110 + i * 125, 300 + (i % 2) * 18, 1, (-5, 3, -2, 5, -3)[i]) for i in range(5)) + pen(400, 480, YEL, -6))
# ---------- a3
save('setup.a3.0', '', rect(190, 30, 420, 540, WHITE, 6) + person(400, 480, 1, '#2f8f86') + person(400, 300, 1, '#b8508a') + f'<rect x="355" y="62" width="90" height="125" rx="20" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="9 9"/>' + q(400, 145, 56) + arr(330, 290, 330, 440, RED) + arr(330, 140, 330, 250, RED) + big(480, 490, 'you', 28, INK, 'start') + big(470, 310, 'mother', 28, INK, 'start') + big(462, 140, 'her mother', 24, INK, 'start') + mito(265, 490, 50) + mito(265, 310, 50))
b = rect(60, 60, 680, 480, WHITE, 6)
for i, (c, t) in enumerate((('#2f8f86', 'you'), ('#b8508a', 'mother'), ('#c9883c', 'grandmother'), ('#7a9a5a', 'great-grandmother'))): b += person(190, 497 - i * 118, .62, c) + big(250, 505 - i * 118, t, 26, INK, 'start')
b += ''.join(arr(130, 404 - i * 118, 130, 474 - i * 118, RED) + big(610, 446 - i * 118, '25 years', 28, RED) + thin(225, 437 - i * 118, 540, 437 - i * 118, '#e8b5ae', 3) for i in range(3))
save('setup.a3.1', '', b)
save('setup.a3.2', '', person(400, 170, 1.1, '#b8508a') + mito(400, 250, 56) + big(480, 180, 'mother', 28, INK, 'start') + arr(360, 270, 250, 330, RED) + arr(440, 270, 550, 330, RED) + person(220, 400, 1, '#d8624a') + person(580, 400, 1, '#4a78c0', False) + mito(220, 475, 52) + mito(580, 475, 52) + big(125, 400, 'daughter', 27, INK, 'middle').replace('x="125"', 'x="105"') + big(690, 400, 'son', 27) + arr(220, 500, 220, 560, RED) + arr(580, 500, 580, 560, RED) + q(270, 555, 44) + q(630, 555, 44))
save('flow.a3', '', table(300) + rect(60, 130, 380, 290, WHITE, 5) + ''.join(pen(570, 180 + i * 50, c, -5) for i, c in enumerate((RED, BLUE, GRN, YEL))) + rect(560, 400, 90, 150, '#2f3550', 14) + rect(570, 416, 70, 112, '#cfe6f2', 6) + big(605, 385, 'phone', 25) + big(250, 290, 'large sheet', 28))
# ---------- c1
SIX = (('nucleus', '#9a7fd6'), ('mitochondria', ORA), ('ribosomes, rough ER', '#3c5a9a'), ('Golgi body', '#ee8fa4'), ('lysosomes', '#8a5a3a'), ('chloroplasts', '#3f9a45'))
save('setup.c1.0', '', f'<circle cx="230" cy="300" r="185" fill="#fff" stroke="{INK}" stroke-width="6"/>' + ''.join(circ(470, 130 + i * 68, 20, c) + big(505, 140 + i * 68, t, 27, INK, 'start') for i, (t, c) in enumerate(SIX)))
save('setup.c1.1', '', f'<circle cx="250" cy="300" r="200" fill="#fff" stroke="{INK}" stroke-width="6"/>' + ''.join(circ(530 + (i % 4) * 62, 170 + (i // 4) * 62, 21, GREY) for i in range(20)) + big(623, 120, '20 dots', 32) + big(250, 295, 'muscle cell', 30) + big(250, 330, 'of a runner', 30))
save('setup.c1.2', '', ''.join(f'<circle cx="{x}" cy="250" r="165" fill="#fff" stroke="{INK}" stroke-width="6"/>' + ''.join(circ(x - 126 + (i % 10) * 28, 470 + (i // 10) * 32, 11, GREY) for i in range(20)) + big(x, 260, t, 30) for x, t in ((205, 'muscle cell'), (595, 'another cell'))))
R = random.Random(5); b = person(170, 380, 1.5, '#d8624a') + f'<circle cx="390" cy="270" r="120" fill="#fff" stroke="{INK}" stroke-width="5"/>' + ''.join(dot(round(390 + 85 * math.sqrt((i + .5) / 20) * math.cos(i * 2.4) * 1.1), round(270 + 85 * math.sqrt((i + .5) / 20) * math.sin(i * 2.4) * 1.1), 11, SIX[(0, 1, 1, 2, 2, 2, 3, 4, 1, 2, 2, 3, 1, 2, 4, 2, 1, 3, 2, 1)[i]][1]) for i in range(20)) + person(640, 400, 1.5, '#4a78c0', False) + says(530, 90, 230, 100, 'What is her job?', 26)
save('setup.c1.3', '', b + table(480))
save('flow.c1', '', table(300) + rect(80, 120, 330, 320, WHITE, 5) + ''.join(pen(580, 150 + i * 55, c, -5) for i, (t, c) in enumerate(SIX)))
# ---------- g1
PARTS = ('Cell membrane', 'Nucleus', 'Ribosomes', 'Mitochondria', 'Golgi body', 'Lysosome', 'Chloroplast', 'Vacuole')
card_ = lambda x, y, r=0, t='?': g(rect(-60, -85, 120, 170, '#2f6fb5', 10) + rect(-48, -73, 96, 146, '#dbe8f5', 6) + big(0, 20, t, 60, RED), x, y, 1, r)
save('setup.g1.0', '', ''.join(card_(400 + k * 4, 170 - k * 4) for k in range(4)) + big(560, 180, '12 cards', 28, INK, 'start') + ''.join(rect(30 + (i % 4) * 187, 330 + (i // 4) * 100, 178, 76, ('#fbe08a', '#e0d0f7', '#c3d0ee', '#f9cfa0', '#f7c3cd', '#cfe6bd', '#a9d8a0', '#bfe3f7')[i], 14) + big(119 + (i % 4) * 187, 377 + (i // 4) * 100, t, 24) for i, t in enumerate(PARTS)), None)
back = lambda x, y: rect(x - 48, y - 20, 96, 40, '#8a8fa3', 12)
save('setup.g1.1', '', person(400, 220, 1.3, '#c9883c') + card_(400, 300).replace('scale(1)', 'scale(.62)') + says(510, 80, 240, 90, 'Listen...', 32) + person(140, 330, 1.3, '#2f8f86') + person(660, 330, 1.3, '#b8508a') + table(400) + back(210, 460) + back(590, 460) + big(400, 530, 'tokens face down', 28))
save('setup.g1.2', '', person(400, 220, 1.3, '#c9883c') + person(140, 330, 1.3, '#2f8f86') + person(660, 330, 1.3, '#b8508a') + table(400) + rect(345, 262, 110, 76, WHITE, 8) + ''.join(thin(362, y, 438, y, '#9aa3b5', 5) for y in (282, 300, 318)) + ''.join(rect(x - 60, 440, 120, 50, WHITE, 12) + q(x, 478, 36) + path(f'M{x - 40},428 Q{x},396 {x + 40},428', w=5, col=RED) for x in (210, 590)) + big(400, 545, 'turn the tokens over together', 28))
save('setup.g1.3', '', rect(180, 70, 440, 400, WHITE, 6) + ''.join(big(220, 150 + i * 110, t, 30, INK, 'start') + ''.join(thin(400 + k * 24, 122 + i * 110, 400 + k * 24, 156 + i * 110, INK, 6) for k in range(n)) for i, (t, n) in enumerate((('Player 1', 5), ('Player 2', 6), ('Player 3', 4)))) + big(400, 530, 'one line for each point', 28))
# ---------- p1
TC = (400, 300)
def base(): return tray(400, 300, 255) + nuc(400, 300, 62, False, 9) + mito(290, 190, 78, -30) + mito(520, 180, 78, 20) + mito(570, 330, 78, 80) + mito(290, 430, 78, 30) + mito(480, 455, 78, -10)
save('setup.p1.0', '', base() + lab(90, 120, 'membrane', 197, 210) + lab(700, 110, 'nucleus', 440, 265) + lab(700, 540, '5 mitochondria', 510, 470).replace('x="700"', 'x="690"') + lab(90, 530, 'poked holes', 348, 330))
def base2(): return tray(400, 300, 255) + nuc(300, 290, 62, False, 9) + er(450, 255, .95) + golgi(560, 385, .7) + lyso(420, 440, 24, None) + mito(300, 165, 74, -20) + mito(470, 160, 74, 15) + mito(245, 400, 74, 60) + mito(338, 400, 70, 80) + mito(610, 270, 70, 80)
save('setup.p1.1', '', base2() + lab(700, 90, 'rough ER', 500, 250) + lab(715, 540, 'Golgi body', 575, 420) + lab(100, 540, 'lysosome', 412, 445) + tooth(300, 290, '', 120) + big(100, 100, 'a flag for', 26) + big(100, 130, 'each part', 26) + thin(150, 120, 295, 205, INK, 3))
num = lambda x, y, n: circ(x, y, 20, TEAL) + big(x, y + 9, str(n), 26, WHITE)
save('setup.p1.2', '', base2() + rect(286, 276, 50, 12, RED, 2) + circ(480, 300, 12, '#e8b84a') + num(300, 250, 1) + num(372, 262, 2) + num(450, 215, 3) + num(560, 360, 4) + num(630, 440, 5) + big(85, 100, 'paper strip:', 24) + lab(85, 130, 'the copy', 300, 282, 24) + big(720, 100, 'dough ball:', 24) + lab(720, 130, 'the protein', 488, 292, 24), None)
save('setup.p1.3', '', g(base2(), 0, 60, .62) + ''.join(tooth(x, y, '', 60) for x, y in ((186, 240), (290, 220), (360, 300))) + rect(530, 110, 230, 340, WHITE, 5) + big(645, 155, "what's wrong?", 26) + ''.join(big(550, 220 + i * 85, str(i + 1), 30, INK, 'start') + thin(580, 222 + i * 85, 745, 222 + i * 85, '#9aa3b5', 4) for i in range(3)))
save('flow.p1', '', table(300) + circ(190, 250, 130, STEEL) + circ(190, 250, 112, '#e6eaef') + ''.join(circ(400 + (i % 3) * 90, 180 + (i // 3) * 90, 38, c) for i, c in enumerate(('#f2e3c0', '#f6c744', '#c9386e', '#7bb35a', ORA))) + heap(140, 480, '#b5683a', 22, 8, 60) + big(140, 535, 'lentils', 25) + ''.join(thin(270 + i * 14, 430, 270 + i * 14, 530, '#fdf0d0', 5) for i in range(8)) + rect(430, 410, 110, 130, WHITE, 3) + pen(610, 430, BLUE, -8) + circ(650, 500, 34, '#e9d9a8') + circ(650, 500, 16, '#d9a964') + big(720, 510, 'tape', 25))
