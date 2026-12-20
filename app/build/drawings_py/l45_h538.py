"""Code-drawn diagrams and set-up flat-lays for Science L3 units (sound, states, universe, very small, waste, water).
python3 app/build/drawings_py/l45_h538.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
GLASS, WATER, WOOD = '#dff1f8', '#8ecdee', '#e0b27a'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wlen) + ph)) for i in range(0, int(L) + 1, step)]
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def stars(n=40, seed=0): return ''.join(f'<circle cx="{(k*173+seed*31)%800}" cy="{(k*97+seed*17)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def rings(cx, cy, n=3, r0=22, dr=22, col=BLUE, op=1.0): return ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r0+i*dr}" fill="none" stroke="{col}" stroke-width="4" opacity="{op-i*.25:.2f}"/>' for i in range(n))

# ---------- object kit (centred on 0,0, about 150 px high at most) ----------
def tumbler(steel=False, water=0.0, wf=WATER, extra=''):
    f = '#cfd5dd' if steel else GLASS
    b = path('M-38,-55 L38,-55 L30,55 Q0,62 -30,55 Z', f)
    if water:
        y = 55 - 110 * water; hw = 30 + 8 * (1 - (55 - y) / 110) * 0 + (8 * (y + 55) / 110 * -1 + 8)
        b = path('M-38,-55 L38,-55 L30,55 Q0,62 -30,55 Z', f) + f'<path d="M{-30-(55-y)*.07:.1f},{y:.1f} L{30+(55-y)*.07:.1f},{y:.1f} L30,55 Q0,62 -30,55Z" fill="{wf}" stroke="{INK}" stroke-width="3"/>'
    if steel: b += thin(-22, -40, -18, 40, '#fff', 5)
    return b + extra
def bottle(water=0.0, cap=True, wf=WATER, label=False, cut=False, small=False, col=GLASS):
    s = '<g>'
    if cut:
        s += path('M-28,-10 L28,-10 L28,62 Q0,68 -28,62 Z', col) + f'<path d="M-28,-10 L28,-10" stroke="{INK}" stroke-width="4"/>'
        if water: s += f'<path d="M-28,{62-72*water:.0f} L28,{62-72*water:.0f} L28,62 Q0,68 -28,62Z" fill="{wf}" stroke="{INK}" stroke-width="3"/>'
        return s + '</g>'
    s += path('M-12,-70 L12,-70 L12,-48 Q30,-36 30,-14 L30,62 Q0,70 -30,62 L-30,-14 Q-30,-36 -12,-48 Z', col)
    if water: s += f'<path d="M-30,{62-100*water:.0f} L30,{62-100*water:.0f} L30,62 Q0,70 -30,62Z" fill="{wf}" stroke="{INK}" stroke-width="3"/>'
    if cap: s += rect(-14, -80, 28, 14, RED, 4)
    if label: s += rect(-30, -4, 60, 34, '#fff', 3)
    return s + '</g>'
def jar(lid=True, water=0.0, wf=WATER, steel_lid=True):
    b = path('M-40,-45 L40,-45 L44,60 Q0,68 -44,60 Z', GLASS)
    if water: b += f'<path d="M-42,{60-105*water:.0f} L42,{60-105*water:.0f} L44,60 Q0,68 -44,60Z" fill="{wf}" stroke="{INK}" stroke-width="3"/>'
    if lid: b += rect(-44, -62, 88, 20, '#b9c3cc', 5)
    return b
def bowl(f=STEEL, content=None, cf='#fff', w=62):
    b = ''
    if content: b += f'<ellipse cx="0" cy="-8" rx="{w-10}" ry="14" fill="{cf}" stroke="{INK}" stroke-width="3"/>'
    return f'<path class="o" d="M{-w},-14 Q{-w+8},{w*.7} 0,{w*.7} Q{w-8},{w*.7} {w},-14 Z" fill="{f}"/>' + (f'<ellipse cx="0" cy="-14" rx="{w}" ry="12" fill="{cf if content else "#eef1f5"}" class="o"/>' if True else '')
def jug(water=True):
    b = path('M-34,-55 L34,-55 L40,60 Q0,66 -40,60 Z', '#fff')
    if water: b += f'<path d="M-37,-20 L37,-20 L40,60 Q0,66 -40,60Z" fill="{WATER}" stroke="{INK}" stroke-width="3"/>'
    return b + path('M34,-40 Q70,-40 66,0 Q64,30 38,32', 'none')
def ruler(w=140, f='#f6c744', vert=False):
    b = rect(-w/2, -13, w, 26, f, 4)
    for i in range(0, int(w) - 10, 12): b += thin(-w/2 + 8 + i, -13, -w/2 + 8 + i, -3 if i % 24 else 3, INK, 2)
    return f'<g transform="rotate(90)">{b}</g>' if vert else b
def ice(): return rect(-30, -26, 40, 40, '#e8f6fc', 8) + rect(-2, -10, 38, 38, '#d6eef8', 8)
def timer(show='0:30'):
    return rect(-34, -60, 68, 120, '#3b4468', 10) + rect(-28, -50, 56, 90, '#e8f0ff', 4) + f'<text x="0" y="5" class="s" text-anchor="middle" style="font-size:20px;stroke-width:4px">{show}</text>' + circ(0, 50, 5, '#fff6e0')
def towel(f=PINK): return rect(-62, -38, 124, 76, f, 8) + ''.join(thin(-62, y, 62, y, '#fff6e0', 4) for y in (-18, 0, 18))
def balloon(f=RED): return el(0, -10, 42, 52, f) + path('M-6,40 L6,40 L0,50 Z', f) + path('M0,50 Q-8,62 4,72', 'none')
def plate(w=70, heap=None, f='#c9ced8'): 
    b = el(0, 0, w, w * .42, f) + el(0, 0, w * .72, w * .28, '#e6e9ee')
    if heap: b += path(f'M{-w*.5:.0f},0 Q0,{-w*.9:.0f} {w*.5:.0f},0 Z', heap)
    return b
def book(f=BLUE, w=110, h=22): return rect(-w/2, -h/2, w, h, f, 3) + rect(-w/2 + 6, -h/2 + 4, w - 8, h - 8, '#fff6e0', 2)
def pencil(f=YEL, w=110, rot=0):
    return f'<g transform="rotate({rot})">' + rect(-w/2, -7, w - 20, 14, f, 2) + poly([(w/2 - 20, -7), (w/2, 0), (w/2 - 20, 7)], '#f0cfa0') + poly([(w/2 - 8, -3), (w/2, 0), (w/2 - 8, 3)], INK) + '</g>'
def tape(): return circ(0, 0, 32, '#f2c14e') + circ(0, 0, 14, CREAM)
def paper(w=90, h=120, f='#fff', lines=4): return rect(-w/2, -h/2, w, h, f, 3) + ''.join(thin(-w/2 + 10, -h/2 + 18 + i * 16, w/2 - 10, -h/2 + 18 + i * 16, '#9aa3b5', 2) for i in range(lines))
def scissors(): return line([(-30, -40), (20, 35)], 5) + line([(30, -40), (-20, 35)], 5) + circ(-22, 48, 14, 'none') + circ(22, 48, 14, 'none')
def cloth(f='#f4a6b8'): return path('M-60,-30 Q-20,-45 20,-30 Q55,-20 62,10 Q20,30 -20,24 Q-55,30 -62,0 Z', f)
def string_loop(): return f'<ellipse cx="0" cy="0" rx="46" ry="30" fill="none" stroke="{INK}" stroke-width="5"/><ellipse cx="0" cy="0" rx="46" ry="30" fill="none" stroke="#f2c14e" stroke-width="2.5"/>'
def tshirt(): return poly([(-30, -55), (30, -55), (62, -30), (44, -6), (32, -16), (32, 55), (-32, 55), (-32, -16), (-44, -6), (-62, -30)], '#6fb3e0')
def chair(): return rect(-30, -60, 8, 120, BROWN, 2) + rect(-30, 0, 70, 12, BROWN, 2) + rect(30, 0, 8, 62, BROWN, 2) + rect(-30, -60, 50, 12, BROWN, 2)
def tray(w=150, f=STEEL): return path(f'M{-w/2},-8 L{w/2},-8 L{w/2-14},26 L{-w/2+14},26 Z', f)
def dal_pile(): return path('M-34,0 Q0,-56 34,0 Z', '#f0b429')
def cup(f='#cfd5dd', w=30, h=44): return path(f'M{-w},{-h/2} L{w},{-h/2} L{w-6},{h/2} L{-w+6},{h/2} Z', f)
def clipboard(sk=False):
    b = rect(-48, -62, 96, 124, '#b98a52', 6) + rect(-38, -48, 76, 104, '#fff', 3) + rect(-18, -70, 36, 16, '#8f8f98', 3)
    if sk: b += rect(-30, -34, 26, 10, '#9aa3b5', 1) + rect(-1, -34, 26, 10, '#9aa3b5', 1) + rect(-30, -6, 20, 10, '#9aa3b5', 1) + rect(-4, -6, 34, 10, '#9aa3b5', 1) + rect(-30, 26, 58, 8, '#9aa3b5', 1) + rect(-8, 34, 14, 6, '#f28c28', 1)
    return b
def box(f='#caa06a', w=80, h=60): return rect(-w/2, -h/2, w, h, f, 4) + thin(-w/2, -h/2 + 14, w/2, -h/2 + 14, INK, 3)
def bucket(f=BLUE): return path('M-40,-30 L40,-30 L32,50 Q0,56 -32,50 Z', f) + path('M-40,-30 Q0,-70 40,-30', 'none')
def bin_(f=GREEN, lid=True): return path('M-34,-30 L34,-30 L28,56 L-28,56 Z', f) + (rect(-40, -44, 80, 16, '#3d7a2b' if f == GREEN else '#2a6fa8', 4) if lid else '')
def shirt_button(): return circ(0, 0, 16, '#fff') + dot(-5, -4, 3) + dot(5, -4, 3) + dot(-5, 5, 3) + dot(5, 5, 3)
def newspaper(): return rect(-50, -36, 100, 72, '#e8e2cf', 3) + ''.join(thin(-40, -22 + i * 11, 40, -22 + i * 11, '#8f8f98', 2) for i in range(6)) + rect(-40, -26, 30, 14, '#cfc9b5', 1)
def tin(): return rect(-30, -34, 60, 68, '#c9ced8', 6) + thin(-30, -20, 30, -20, INK, 3)

def flat(uid, key, items, cols=None, scale=1.0, bg=CREAM):
    """items: (drawn at 0,0, short label). Placed in a grid; labels under each."""
    n = len(items); cols = cols or (3 if n <= 3 else 4 if n <= 8 else 5)
    rows = math.ceil(n / cols); cw = 800 / cols; ch = 560 / rows
    b = rect(14, 14, 772, 572, '#f3dfb4', 18, 'stroke-width="3"')
    s = min(cw / 170, ch / 250, 1.6) * scale
    for i, (o, lab) in enumerate(items):
        r, c = divmod(i, cols); cnt = min(cols, n - r * cols)
        cx = 400 + (c - (cnt - 1) / 2) * cw; top = 20 + ch * r
        b += g(o, cx, top + ch * 0.42, s)
        if lab: b += T(cx, top + ch * 0.42 + 92 * s + 22, lab, 's')
    put(uid, key, b, bg)

# ================== SOUND: sources of sound L3 ==================
U = 'sci.sound.sources-of-sound.L3'
def spoon(rot=0): return f'<g transform="rotate({rot})">' + line([(0, 0), (0, -70)], 6) + el(0, 8, 11, 17, '#cfd5dd') + '</g>'
b = rect(14, 14, 380, 572, '#fff', 18, 'stroke-width="3"') + rect(406, 14, 380, 572, '#fff', 18, 'stroke-width="3"')
b += g(tumbler(True), 190, 320, 1.4) + g(spoon(35), 300, 220, 1.0)
for i in range(3): b += f'<path d="M{105-i*22},{300} Q{85-i*26},{260-i*10} {105-i*22},{210}" fill="none" stroke="{BLUE}" stroke-width="5" opacity="{1-i*.28}" stroke-linecap="round"/><path d="M{275+i*22},{300} Q{295+i*26},{260-i*10} {275+i*22},{210}" fill="none" stroke="{BLUE}" stroke-width="5" opacity="{1-i*.28}" stroke-linecap="round"/>'
b += T(190, 520, 'TING', 't')
b += rect(500, 330, 200, 110, '#c58b4e', 6) + thin(510, 360, 690, 360, '#a9794a', 3) + thin(510, 395, 690, 395, '#a9794a', 3) + g(spoon(-20), 590, 345, 1.0)
b += thin(560, 318, 548, 300, INK, 5) + thin(595, 316, 595, 296, INK, 5) + thin(630, 318, 642, 302, INK, 5)
b += T(600, 520, 'THAK', 't')
put(U, 'term.21', b)
# drum from above with rice grains, a still patch
b = ''
b += circ(400, 310, 215, '#c9803f') + circ(400, 310, 190, '#f1d7a0')
import random
rnd = random.Random(5)
for k in range(70):
    a = rnd.random() * 6.283; r = rnd.random() * 175; x, y = 400 + r * math.cos(a), 310 + r * math.sin(a)
    if (x - 535) ** 2 + (y - 195) ** 2 < 55 ** 2: continue
    b += el(x, y - 6, 7, 11, '#fff', rnd.randint(-40, 40)) + f'<ellipse cx="{x+4:.0f}" cy="{y+9:.0f}" rx="9" ry="3" fill="#a9794a" opacity=".35"/>'
for k in range(7):
    x, y = 505 + k % 3 * 28, 175 + k // 3 * 26
    b += f'<ellipse class="o" cx="{x}" cy="{y}" rx="9" ry="4" fill="#fff" style="stroke-width:2.5"/>'
b += circ(535, 195, 62, 'none') + f'<circle cx="535" cy="195" r="62" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="8 7"/>' + T(610, 125, 'STILL', 't')
b += g(rect(-4, -90, 8, 160, '#8a5a2b', 4) + circ(0, -92, 12, '#c9803f'), 120, 540, 1, 70)
put(U, 'story.3', b)

# ================== STATES: dissolving L3 ==================
U = 'sci.states.dissolving.L3'
b = ground(400, '#e0b27a')
for x, lab, heapc in ((220, 'SALT', '#fff'), (560, 'SUGAR', '#fffdf5')):
    b += g(tumbler(False, 0.65), x, 340, 1.35)
    b += g(line([(-50, 0), (50, 0)], 8) + el(55, 0, 14, 7, '#cfd5dd'), x, 245, 1, -12)
    b += path(f'M{x+95},470 Q{x+130},410 {x+170},470 Z', heapc)
    b += T(x + 30, 550, lab, 't')
put(U, 'term.9', b)
b = rect(14, 14, 380, 572, '#fff', 18, 'stroke-width="3"') + rect(406, 14, 380, 572, '#fff', 18, 'stroke-width="3"')
b += g(bottle(0.0, True, col='#e9f5fb'), 205, 300, 2.0)
b += path('M175,205 L235,205 L235,455 Q205,470 175,455 Z', WATER)
rnd = random.Random(3)
for k in range(30): b += circ(178 + rnd.random() * 55, 215 + rnd.random() * 235, 4 + rnd.random() * 4, '#f6c744')
b += g(bottle(0.0, True, col='#e9f5fb'), 600, 300, 2.0)
b += f'<path d="M570,292 L630,292 L630,455 Q600,470 570,455Z" fill="{WATER}" stroke="{INK}" stroke-width="3"/>'
b += f'<path d="M570,240 L630,240 L630,292 L570,292Z" fill="#f6c744" stroke="{INK}" stroke-width="3" opacity=".95"/>'
b += T(205, 560, 'JUST SHAKEN', 's') + T(600, 560, 'A MINUTE LATER', 's')
put(U, 'expl.9', b)
# story.5 tumbler in sun on rail, sticky note
b = '<rect width="800" height="600" fill="#bfe3f5"/>' + sun(680, 100, 46)
for x, h in ((20, 260), (120, 330), (230, 220), (560, 300), (660, 240)): b += rect(x, 480 - h, 90, h, '#d4dbe6', 4) + ''.join(rect(x + 14 + (k % 2) * 36, 500 - h + (k // 2) * 40 - 20, 24, 24, '#bfcbdc', 2) for k in range(4))
b += rect(0, 470, 800, 26, '#6d7385', 4) + rect(0, 496, 800, 104, '#c9b17a', 0)
b += g(tumbler(True, 0.7), 330, 390, 1.5) + rect(285, 390, 90, 56, '#fff3a0', 3) + T(330, 414, 'DEAD', 's') + T(330, 438, 'SEA', 's')
b += path('M470,468 Q500,410 540,468Z', '#fff') + rect(480, 440, 56, 28, '#e8593b', 3) + T(508, 460, 'SALT', 's') + g(spoon(75), 640, 450, 0.9)
b += T(330, 570, 'CHENNAI', 's')
put(U, 'story.5', b)

# ================== STATES: expanding when hot L3 ==================
U = 'sci.states.expanding-when-hot.L3'
def spoonlg(): return line([(-60, 14), (30, 14)], 8) + el(48, 14, 26, 16, '#cfd5dd') + el(48, 14, 26, 16, '#cfd5dd')
def railpiece(w=70): return rect(-w, -14, 2 * w, 14, '#8f8f98', 3) + rect(-w + 24, -50, 2 * w - 48, 40, '#9aa3b5', 3) + rect(-w, 20, 2 * w, 14, '#8f8f98', 3) + rect(-w + 36, -8, 2 * w - 72, 32, '#9aa3b5', 0)
def rail_side(w=70): return rect(-w, -52, 2 * w, 14, '#9aa3b5', 3) + rect(-12, -40, 24, 54, '#9aa3b5', 0) + rect(-w, 12, 2 * w, 16, '#9aa3b5', 3)
b = ground(420, '#e0b27a')
b += g(line([(-70, 0), (30, 0)], 9) + el(55, 0, 28, 17, '#cfd5dd'), 140, 360, 1.3)
b += g(rail_side(95), 400, 330, 1.2)
b += rect(600, 355, 120, 16, '#e8f6fc', 3) + rect(615, 322, 90, 36, '#e8f6fc', 12) + el(660, 400, 110, 18, '#cfd5dd')
b += T(140, 500, 'SPOON', 's') + T(400, 500, 'RAIL', 's') + T(660, 500, 'ICE', 's')
put(U, 'term.9', b)
# term.17 rail on sleeper, clips
b = '<rect width="800" height="600" fill="#bfe3f5"/>' + rect(40, 330, 720, 22, '#a8a8a0', 2)
b += rect(40, 352, 720, 40, '#d6d6cf', 0)
for x in (95, 595):
    b += rect(x, 345, 100, 36, '#a8a8a0', 2) + rect(x - 4, 345, 4, 36, '#a8a8a0', 0)
b += rect(200, 400, 400, 10, '#8f8f98', 2) if False else ''
b += rect(380, 226, 40, 14, '#6d7385', 3) + rect(390, 240, 20, 72, '#6d7385', 0) + rect(360, 300, 80, 28, '#6d7385', 3)
# build properly: sleeper slab centre; rail on top
b = '<rect width="800" height="600" fill="#bfe3f5"/>'
b += rect(40, 400, 330, 60, '#b8b8ae', 4) + rect(430, 400, 330, 60, '#b8b8ae', 4)
b += rect(210, 410, 140, 50, '#c4c4ba', 4)
b += rect(60, 372, 680, 30, '#8c8c84', 3)
b += rect(260, 190, 280, 38, '#6d7385', 6) + rect(380, 228, 40, 110, '#6d7385', 0) + rect(300, 330, 200, 42, '#6d7385', 6)
for x in (260, 500): b += rect(x, 336, 36, 14, '#f28c28', 3)
b += rect(540, 410, 130, 50, '#d6d6cf', 4)
b += T(400, 150, 'RAIL', 't') + arrow(400, 160, 400, 190)
b += T(150, 340, 'SLEEPER', 's') + T(655, 340, 'CLIP', 's') + arrow(640, 352, 520, 340)
b = b.replace(T(150, 340, 'SLEEPER', 's'), T(130, 540, 'SLEEPER', 's') + arrow(150, 515, 200, 470))
b = b.replace(T(655, 340, 'CLIP', 's') + arrow(640, 352, 520, 340), T(690, 300, 'CLIP', 's') + arrow(660, 305, 535, 340))
put(U, 'term.17', b)
# term.23 borosilicate beaker vs ordinary glass
b = ground(430, '#e0b27a')
b += g(path('M-52,-85 L52,-85 L52,75 Q0,82 -52,75 Z', '#dff1f8') + thin(-52, -60, -30, -60, INK, 3) + thin(-52, -20, -30, -20, INK, 3) + thin(-52, 20, -30, 20, INK, 3), 230, 330, 1.35)
b += g(tumbler(False), 570, 330, 1.45)
b += g(f'<path d="M-40,-30 L40,-30 L32,50 Q0,58 -32,50Z" fill="{WATER}" stroke="{INK}" stroke-width="3"/>', 230, 330, 0.01)
b += path('M200,430 L260,430 L258,452 L202,452Z', '#fff', 'x') if False else ''
b += f'<path d="M180,405 L280,405 L280,405" stroke="none"/>'
b += f'<path d="M184,350 L277,350 L277,435 Q230,444 184,435Z" fill="{WATER}" stroke="{INK}" stroke-width="3"/>'
for x in (205, 230, 255): b += circ(x, 385 - (x % 3) * 8, 5, '#fff')
b += path('M60,160 Q100,110 140,140', 'none') if False else ''
b += g(path('M-30,-20 L30,-20 L36,40 L-36,40Z', '#fff') + path('M30,-10 Q58,-10 54,15', 'none') + f'<path d="M-33,0 L33,0 L36,40 L-36,40Z" fill="{WATER}" stroke="{INK}" stroke-width="3"/>', 120, 130, 0.9, 40)
b += f'<path d="M172,150 Q195,230 215,350" fill="none" stroke="{WATER}" stroke-width="9" stroke-linecap="round"/>'
b += T(230, 520, 'BOROSILICATE', 's') + T(570, 520, 'ORDINARY', 's')
put(U, 'term.23', b)
# term.33 kiln
b = ground(450, '#c9b17a')
b += path('M250,450 L250,250 Q400,120 550,250 L550,450 Z', '#c1693a') + el(400, 340, 60, 70, '#3a2a22') + el(400, 360, 40, 48, '#f28c28') + el(400, 372, 22, 30, '#ffd84a')
b += f'<path d="M410,120 Q440,100 410,80 Q380,60 410,40" fill="none" stroke="#9aa3b5" stroke-width="7" stroke-linecap="round"/>'
b += path('M90,450 Q80,380 140,370 Q200,380 190,450Z', '#4a3f3a') + rect(115, 350, 50, 24, '#4a3f3a', 4) + g('', 0, 0)
b += path('M610,450 Q600,380 660,370 Q720,380 710,450Z', '#c8452a') + rect(635, 350, 50, 24, '#c8452a', 4)
b += arrow(205, 400, 255, 390) + arrow(548, 400, 600, 390)
b += T(140, 505, 'RAW', 't') + T(660, 505, 'FIRED', 't')
put(U, 'term.33', b)
# term.29 caloric crossed out
b = ground(470, '#e0b27a') + el(400, 420, 190, 50, '#cfd5dd') + el(400, 410, 160, 34, '#fff')
b += el(400, 370, 110, 50, '#f2c14e')
for x, y in ((350, 360), (400, 380), (450, 355), (380, 340), (430, 400)): b += circ(x, y, 9, '#e0a830')
b += T(400, 250, 'CALORIC', 't')
b += f'<line x1="270" y1="230" x2="530" y2="265" stroke="{RED}" stroke-width="9" stroke-linecap="round"/>'
b += rect(470, 500, 300, 70, '#fff3a0', 6) + T(620, 530, 'GAVE UP', 's') + T(620, 556, '200 YEARS AGO', 's')
put(U, 'term.29', b)
# term.31 tide gauge
b = '<rect width="800" height="600" fill="#bfe3f5"/>' + rect(0, 330, 800, 270, '#6fb8e0', 0) + wl(sine(0, 330, 800, 6, 80), '#4a9ac8', 5)
b += rect(0, 300, 160, 14, '#8c6a4a', 2) + rect(0, 300, 40, 300, '#8c6a4a', 0) if False else ''
b += rect(570, 285, 230, 18, '#a9794a', 3) + rect(660, 285, 20, 240, '#8c6a4a', 0)
b += rect(180, 150, 36, 380, '#a9794a', 4)
for i in range(10): b += thin(180, 190 + i * 34, 216 if i % 2 == 0 else 202, 190 + i * 34, '#e8593b', 5)
b += T(198, 120, 'TIDE GAUGE', 's')
b += path('M380,380 L560,380 L520,430 L420,430 Z', '#e8593b') + rect(455, 310, 8, 70, INK, 0) + poly([(463, 315), (520, 370), (463, 372)], '#fff') + wl(sine(0, 400, 800, 5, 80), '#4a9ac8', 4)
put(U, 'term.31', b)
# flat-lay set-ups (objects only)
flat(U, 'flow.e1', [(bottle(0, True), 'BOTTLE'), (balloon(), 'BALLOON'), (bowl(STEEL, True, '#fff'), 'BOWLS'), (jug(), 'HOT WATER'), (bowl('#e8f6fc', True, '#e8f6fc', 50) + g(ice(), 0, -10, 0.7), 'ICE'), (ruler(), 'RULER'), (timer(), 'TIMER'), (towel(), 'TOWEL')])
flat(U, 'flow.e2', [(bottle(0.0, True, small=True), 'BOTTLE'), (line([(-60, 40), (50, -40)], 8, 'stroke="#8ecdee"'), 'STRAW'), (circ(0, 0, 36, '#b57f50'), 'CLAY'), (tumbler(False, .5, '#e8593b'), 'COLOUR'), (tape(), 'TAPE'), (ruler(), 'RULER'), (bowl(STEEL, True, '#fff'), 'BOWLS'), (jug(), 'HOT WATER')])
flat(U, 'flow.a1', [(jar(True), 'JAR + LID'), (jug(), 'HOT WATER'), (cloth(), 'CLOTH')])
flat(U, 'flow.a2', [(tray(160) + g(dal_pile(), 0, -6, 1.3), 'TRAY + DAL'), (string_loop(), 'STRING LOOP'), (ruler(), 'RULER')])
flat(U, 'flow.a3', [(clipboard(True), 'SKETCHES'), (pencil(YEL, 110, -20), 'PENCIL')], cols=2)
b = ground(380, '#e0b27a')
b += g(chair(), 130, 330, 1.2) + g(chair().replace('M', 'M'), 670, 330, 1.2)
b += f'<path d="M165,310 Q400,350 640,310" fill="none" stroke="{INK}" stroke-width="5"/><path d="M165,310 Q400,350 640,310" fill="none" stroke="#f2c14e" stroke-width="2.5"/>'
b += g(tape(), 120, 255, 0.5) + g(ruler(130, YEL), 215, 230, 1.0, -70)
b += T(400, 470, '1 METRE', 's') + thin(165, 430, 640, 430, INK, 3) + thin(165, 420, 165, 440) + thin(640, 420, 640, 440)
put(U, 'flow.a4', b)
flat(U, 'flow.p1', [(cup(GLASS, 36, 100) + thin(-34, -10, 34, -10, RED, 5), 'MARK'), (ruler(), 'RULER'), (plate(), 'PLATE'), (bowl(STEEL, True, '#8ecdee', 56) + g(ice(), 0, -6, .5), 'COOL WATER'), (rect(-60, -50, 120, 100, '#e8f0ff', 6) + rect(-50, -40, 100, 80, '#fff', 4) + thin(-50, -40, -50, 40, INK, 4), 'FREEZER')])
flat(U, 'flow.ch1', [(rect(-60, -10, 120, 20, '#caa06a', 2) + rect(-60, -10, 120, 20, '#caa06a', 2), 'STRIPS'), (g(book(BLUE, 100, 20), 0, 20) + g(book(RED, 100, 20), 0, 0) + g(book('#7ab648', 100, 20), 0, -20), 'BOOKS'), (pencil(YEL, 100, 0) + g(pencil(RED, 100), 0, 18) + g(pencil(BLUE, 100), 0, -18), 'PENCILS'), (tape(), 'TAPE'), (rect(-50, -16, 100, 30, ORG, 8) + circ(-28, 22, 12, INK) + circ(28, 22, 12, INK), 'TOY CAR'), (ruler(), 'RULER')], cols=3)

# ================== VERY SMALL: atoms story.4 ==================
U = 'sci.the-very-small.atoms.L3'
b = rect(30, 270, 130, 60, '#8f8f98', 8) + rect(150, 285, 28, 30, '#3b4468', 2)
for k, y in enumerate((130, 190, 245, 355, 410, 470)):
    b += f'<line x1="180" y1="{y}" x2="760" y2="{y}" stroke="{INK}" stroke-width="4" marker-end="url(#a)" opacity=".85"/>'
for k in range(5):
    cy = 150 + k * 75
    b += f'<circle cx="470" cy="{cy}" r="46" fill="#f6c744" opacity=".45" stroke="#e0a830" stroke-width="3" stroke-dasharray="3 6"/>'
b += dot(470, 300, 7, INK)
b += f'<polyline points="180,300 465,300 360,200" fill="none" stroke="{RED}" stroke-width="5" stroke-linejoin="round" marker-end="url(#a)"/>'
b += T(470, 560, 'GOLD', 't') + T(600, 230, 'NUCLEUS', 's') + arrow(600, 238, 480, 292)
put(U, 'story.4', b, '#fff6e0')

# ================== BALLS AND RIPPLES L3 ==================
U = 'sci.the-very-small.balls-and-ripples.L3'
b = ground(380, '#e0b27a') + rect(40, 340, 720, 24, '#c9a06a', 10) + wl([(40, 352), (760, 352)], '#8a5a2b', 14)
b += f'<path d="M180,352 Q250,200 320,352" fill="none" stroke="{BLUE}" stroke-width="5" stroke-dasharray="9 8"/>'
b += f'<path d="M480,352 Q550,500 620,352" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="9 8"/>'
b += T(250, 170, 'UP', 's') + T(550, 530, 'DOWN', 's')
b += T(400, 100, 'TWO MOVEMENTS', 't')
put(U, 'roots.0', b)
# term.7 tray from above, two fingertips
b = rect(60, 40, 680, 520, '#d6eef8', 24) + '<clipPath id="tr"><rect x="60" y="40" width="680" height="520" rx="24"/></clipPath><g clip-path="url(#tr)">'
for sx in (300, 500):
    b += ''.join(f'<circle cx="{sx}" cy="300" r="{r}" fill="none" stroke="#6fb8e0" stroke-width="4"/>' for r in (35, 105, 175, 245, 315, 385, 455))
for ang in (0, 20.5, 45):
    for sg in (1, -1):
        for v in (1, -1):
            a = math.radians(ang * sg); b += thin(400, 300, 400 + 520 * math.sin(a), 300 + v * 520 * math.cos(a), ORG, 6)
for ang in (10, 31, 60):
    for sg in (1, -1):
        for v in (1, -1):
            a = math.radians(ang * sg); b += f'<line x1="400" y1="300" x2="{400+520*math.sin(a):.0f}" y2="{300+v*520*math.cos(a):.0f}" stroke="#4a6fa8" stroke-width="5" stroke-dasharray="3 10" stroke-linecap="round"/>'
b += '</g>' + circ(300, 300, 14, '#f0b88a') + circ(500, 300, 14, '#f0b88a')
b += rect(330, 66, 140, 36, '#fff', 8) + T(400, 92, 'BUSY', 's') + rect(560, 470, 130, 36, '#fff', 8) + T(625, 496, 'CALM', 's')
put(U, 'term.7', b)
# term.9 rice vs ripples through two gaps
def wall2(x, y0, y1):
    return rect(x, y0, 24, (y1 - y0) / 2 - 85, '#8f8f98', 2) + rect(x, (y0 + y1) / 2 - 55, 24, 110, '#8f8f98', 2) + rect(x, (y0 + y1) / 2 + 85 - 0, 24, (y1 - y0) / 2 - 85, '#8f8f98', 2)
b = rect(20, 20, 760, 270, '#fff', 14) + rect(20, 310, 760, 270, '#d6eef8', 14)
for oy, mid in ((20, 155), (310, 445)):
    b += rect(300, oy + 4, 24, mid - oy - 4 - 52, '#8f8f98', 2) + rect(300, mid - 20, 24, 40, '#8f8f98', 2) + rect(300, mid + 52, 24, oy + 266 - (mid + 52), '#8f8f98', 2)
for k in range(4): b += el(80 + k * 50, 155 - 40 + (k % 2) * 40 + (k - 2) * 8, 8, 5, '#f6c744')
b += arrow(60, 119, 290, 119) + arrow(60, 191, 290, 191)
for dx in (-40, 40): b += f'<path d="M{312},{155+dx*.6} L560,{155+dx*3}" stroke="{GREY}" stroke-width="3" stroke-dasharray="3 9" fill="none"/>'
b += rect(735, 24, 14, 262, '#8f8f98', 2) + ''.join(el(722 - (k % 3) * 11, y + 12 - k * 4, 8, 5, '#f6c744') for y in (119, 191) for k in range(5))
b += rect(640, 20, 20, 270, '#8a5a2b', 3) if False else ''
b += T(60, 60, 'RICE', 't', 'start')
for x in range(70, 290, 38): b += f'<path d="M{x},{445-120} Q{x+10},{445} {x},{445+120}" fill="none" stroke="#6fb8e0" stroke-width="4"/>'
for cx_ in (330,):
    for y in (425, 465):
        for r in (40, 80, 120, 160, 200, 240, 280, 320, 360, 400):
            b += f'<path d="M{324+0},{y-r*0.9:.0f} A{r},{r} 0 0 1 {324},{y+r*0.9:.0f}" fill="none" stroke="#6fb8e0" stroke-width="3" opacity=".0"/>'
for r in (50, 100, 150, 200, 250, 300):
    for y in (409, 481):
        b += f'<path d="M{324},{y-r:.0f} A{r},{r} 0 0 1 {324},{y+r:.0f}" fill="none" stroke="#6fb8e0" stroke-width="3" transform="translate(0 0)" clip-path="url(#rp)"/>'
b = b.replace('<g/>', '')
for x, w in ((560, 60), (620, 20), (660, 60), (720, 20), (590, 14), (700, 12)):
    pass
for k, x in enumerate(range(500, 770, 54)):
    b += rect(x, 340, 22, 210, '#4a6fa8' if k % 2 == 0 else '#d6eef8', 3)
b += T(60, 350, 'RIPPLES', 't', 'start')
b = '<clipPath id="rp"><rect x="324" y="312" width="440" height="266"/></clipPath>' + b
put(U, 'term.9', b)
# term.11 faint star field, one photon
b = rect(60, 50, 520, 430, '#14182e', 14) + ''.join(f'<circle cx="{110+(k*137)%420}" cy="{100+(k*83)%330}" r="3.5" fill="#fff6e0"/>' for k in range(26))
b += circ(380, 250, 8, '#ffd84a') + f'<circle cx="380" cy="250" r="22" fill="none" stroke="#ffd84a" stroke-width="3"/>'
b += T(500, 530, 'ONE PHOTON', 't', 'end') + arrow(470, 515, 392, 262)
b += rect(620, 200, 130, 100, '#8f8f98', 10) + circ(620, 250, 36, '#3b4468') + circ(620, 250, 18, '#8ecdee') + rect(660, 180, 60, 24, '#6d7385', 4)
put(U, 'term.11', b)
# term.12 leaf with dots
b = sun(110, 100, 48)
for k in range(6): b += f'<line x1="{170+k*16}" y1="{140+k*14}" x2="{290+k*40}" y2="{250+k*44}" stroke="#f2a516" stroke-width="3" marker-end="url(#a)"/>'
b += el(480, 420, 250, 120, '#5fae4a', -12) + f'<line x1="270" y1="470" x2="690" y2="365" stroke="{INK}" stroke-width="5"/>'
for k, (x, y) in enumerate(((370, 380), (460, 340), (540, 380), (610, 340), (430, 430), (520, 440), (320, 440))):
    b += circ(x, y, 9, '#ffd84a') + f'<circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{INK}" stroke-width="2.5"/>'
b += T(600, 160, 'PACKET OF LIGHT', 't') + arrow(600, 175, 560, 330)
put(U, 'term.12', b)
# term.13 atom and free electron
b = circ(280, 300, 150, 'none') + f'<circle cx="280" cy="300" r="150" fill="#fff" stroke="{INK}" stroke-width="4"/>' + f'<circle cx="280" cy="300" r="100" fill="none" stroke="#9aa3b5" stroke-width="4" stroke-dasharray="6 8"/>'
b += dot(280, 300, 9, RED) + circ(280 + 100 * math.cos(-0.9), 300 + 100 * math.sin(-0.9), 14, BLUE)
b += T(280, 150 - 22 + 6, 'ATOM', 't') + T(430, 190, 'ELECTRON', 's', 'start') + arrow(430, 195, 340, 232)
b += line([(500, 480), (560, 480), (570, 440), (630, 520), (640, 480), (720, 480)], 7) + circ(700, 480, 14, BLUE) + T(620, 560, 'ELECTRON', 's')
put(U, 'term.13', b)
# term.17 detector
b = rect(150, 120, 340, 320, '#c9ced8', 14) + rect(190, 160, 260, 210, '#14182e', 10)
for x, y in ((260, 220), (330, 300), (390, 240)): b += circ(x, y, 7, '#ffd84a') + f'<circle cx="{x}" cy="{y}" r="16" fill="none" stroke="#ffd84a" stroke-width="3"/>'
b += T(320, 410, 'click', 's') + rect(540, 170, 150, 270, '#3b4468', 22) + rect(556, 190, 118, 190, '#e8f0ff', 6) + circ(615, 410, 12, '#fff6e0')
b += T(320, 90, 'DETECTOR', 't') + ''.join(f'<text x="{x}" y="{y}" class="s" text-anchor="middle">click</text>' for x, y in ())
put(U, 'term.17', b)
# term.21 two strings with sound rings and wah wah wah
b = ''
for y, sh in ((130, 0), (480, 12)):
    b += line([(80, y), (720, y + sh)], 6) + circ(80, y, 10, BROWN) + circ(720, y + sh, 10, BROWN)
    b += ''.join(f'<ellipse cx="400" cy="{y+sh/2}" rx="{40+i*30}" ry="{14+i*7}" fill="none" stroke="{BLUE}" stroke-width="4" opacity="{1-i*.28}"/>' for i in range(3))
env = [(x, 300 + 70 * math.cos(2 * math.pi * (x - 80) / 320) * math.sin(2 * math.pi * (x - 80) / 28)) for x in range(80, 721, 3)]
env = [(x, 300 + 70 * abs(math.cos(math.pi * (x - 80) / 213)) * math.sin(2 * math.pi * (x - 80) / 30)) for x in range(80, 721, 3)]
b += wl(env, RED, 5) + T(400, 580, 'WAH, WAH, WAH', 't')
put(U, 'term.21', b)
# term.23 electron microscope and screen
b = ground(470, '#e0b27a')
b += rect(80, 470, 220, 28, '#6d7385', 4) + rect(130, 120, 90, 350, '#c9ced8', 14) + rect(115, 100, 120, 40, '#8f8f98', 10) + rect(100, 250, 150, 70, '#8f8f98', 6) + circ(175, 285, 18, '#bfe3f5')
b += rect(400, 90, 340, 290, '#3b4468', 14) + rect(418, 108, 304, 254, '#2b2f3f', 8)
b += circ(570, 235, 70, '#9aa3b5') + ''.join(f'<line x1="{570+70*math.cos(a):.0f}" y1="{235+70*math.sin(a):.0f}" x2="{570+96*math.cos(a):.0f}" y2="{235+96*math.sin(a):.0f}" stroke="#bfc5d3" stroke-width="5"/>' + circ(570 + 98 * math.cos(a), 235 + 98 * math.sin(a), 6, '#bfc5d3') for a in [k * math.pi / 6 for k in range(12)])
b += thin(440, 345, 540, 345, '#fff6e0', 5) + T(490, 335, '100 nm', 's')
b += T(400, 540, 'ELECTRON MICROSCOPE', 't')
put(U, 'term.23', b)
# term.24 virus vs bacterium
b = el(430, 300, 250, 90, '#7ab648') + el(430, 300, 220, 62, '#9fd070') if False else ''
b += f'<rect class="o" x="200" y="200" width="540" height="170" rx="85" fill="#9fd070"/>' + f'<path d="M200,285 Q160,240 120,290 Q90,335 40,305" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
b += T(470, 295, 'BACTERIUM', 't')
b += circ(560, 480, 20, '#e8593b') + ''.join(thin(560 + 20 * math.cos(a), 480 + 20 * math.sin(a), 560 + 32 * math.cos(a), 480 + 32 * math.sin(a), INK, 3) + circ(560 + 34 * math.cos(a), 480 + 34 * math.sin(a), 3.5, INK) for a in [k * math.pi / 5 for k in range(10)])
b += T(560, 545, 'VIRUS', 's')
put(U, 'term.24', b)
# term.27 pressure cooker
b = ground(470, '#e0b27a') + rect(180, 420, 440, 60, '#3b4468', 6) + ''.join(circ(x, 440, 12, ORG) for x in (260, 400, 540))
b += rect(220, 220, 360, 200, '#cfd5dd', 10) + rect(205, 190, 390, 36, '#b9c3cc', 10) + rect(380, 150, 40, 42, INK, 6) + rect(160, 260, 50, 22, INK, 6) + rect(590, 260, 50, 22, INK, 6)
b += f'<rect x="250" y="250" width="300" height="150" rx="10" fill="#e8f6fc" stroke="{INK}" stroke-width="3" opacity=".9"/>'
for x in (290, 340, 400, 460, 510): b += f'<line x1="{x}" y1="330" x2="{x}" y2="276"  stroke="{RED}" stroke-width="3" marker-end="url(#a)"/>'
for k, dx in enumerate((-40, 0, 40)): b += f'<path d="M{400+dx},{140} Q{400+dx+22},{108} {400+dx},{78} Q{400+dx-20},{48} {400+dx},{20}" fill="none" stroke="#9aa3b5" stroke-width="8" stroke-linecap="round"/>'
b += T(400, 545, 'PRESSURE', 't')
put(U, 'term.27', b)
# expl.1 plate with ten numbered rice grains
b = el(400, 360, 330, 170, '#c9ced8') + el(400, 360, 250, 115, '#e6e9ee')
pos = [(270, 330), (340, 300), (420, 330), (500, 305), (560, 350), (300, 400), (380, 385), (460, 410), (540, 405), (410, 355)]
for k, (x, y) in enumerate(pos):
    b += el(x, y, 20, 11, '#fff', (k * 23) % 60 - 30) + f'<text x="{x}" y="{y+23}" class="s" text-anchor="middle" style="font-size:16px;stroke-width:4px">{k+1}</text>'
b += el(400, 120, 20, 11, '#fff', 30) + f'<path d="M400,150 L400,235" stroke="{INK}" stroke-width="4" stroke-dasharray="6 8" marker-end="url(#a)"/>'
b += T(470, 125, 'NEXT GRAIN', 's', 'start')
put(U, 'expl.1', b)

# ================== more objects for flat-lays ==================
def glue(): return path('M-16,-20 L16,-20 L22,60 L-22,60Z', '#fff') + rect(-10, -48, 20, 30, ORG, 3) + rect(-20, 10, 40, 30, BLUE, 3)
def black_paper(): return rect(-60, -45, 120, 90, '#2b2f3f', 3)
def pen(f=BLUE, rot=0): return f'<g transform="rotate({rot})">' + rect(-55, -6, 90, 12, f, 4) + poly([(35, -6), (52, 0), (35, 6)], INK) + '</g>'
def tiffin(): return rect(-40, 40, 80, 24, '#cfd5dd', 6) + rect(-40, 12, 80, 24, '#b9c3cc', 6) + rect(-40, -16, 80, 24, '#cfd5dd', 6) + rect(-32, -34, 64, 18, '#b9c3cc', 8) + f'<path d="M-46,-40 L-46,70 M46,-40 L46,70 M-46,-40 Q0,-70 46,-40" fill="none" stroke="{INK}" stroke-width="4"/>'
def steel_bottle(): return path('M-14,-70 L14,-70 L14,-48 Q28,-40 28,-20 L28,62 Q0,70 -28,62 L-28,-20 Q-28,-40 -14,-48Z', '#cfd5dd') + rect(-16, -82, 32, 16, '#8f8f98', 4) + thin(-16, -30, -16, 50, '#fff', 5)
def matchbox(): return rect(-30, -16, 60, 32, '#e8593b', 3) + rect(-22, -8, 44, 16, '#f6c744', 2)
def bcap(): return circ(0, 0, 14, '#4aa3df') + circ(0, 0, 8, '#8ecdee')
def stapler(): return rect(-40, -6, 80, 22, '#3b4468', 6) + rect(-34, -22, 66, 18, '#8f8f98', 6)
def spool(): return rect(-18, -24, 36, 48, '#e8593b', 3) + rect(-26, -30, 52, 8, '#caa06a', 2) + rect(-26, 22, 52, 8, '#caa06a', 2) + thin(18, 10, 50, 30, '#e8593b', 3)
def shirt_nb(): return tshirt() + ''.join(circ(0, -30 + k * 24, 6, '#fff') for k in range(2)) + f'<circle cx="0" cy="18" r="6" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="3 3"/>'
def scale_(): return rect(-55, 30, 110, 24, '#9aa3b5', 6) + rect(-8, -50, 16, 80, '#9aa3b5', 2) + circ(0, -56, 28, '#fff') + thin(0, -56, 12, -70, RED, 3)
def tally(): return paper(90, 120, '#fff', 0) + ''.join(thin(-45 + 22 * k, -60, -45 + 22 * k, 60, '#9aa3b5', 2) for k in range(1, 4)) + thin(-45, -36, 45, -36, '#9aa3b5', 2) + ''.join(thin(-36 + 22 * (k % 4), -20 + 14 * (k // 4), -36 + 22 * (k % 4), -10 + 14 * (k // 4), INK, 2) for k in range(7))
def sheet_stack(): return rect(-30, -40, 60, 80, '#fff', 2) + rect(-24, -46, 60, 80, '#fffdf5', 2)
def bundle(): return rect(-50, -30, 100, 60, '#e8e2cf', 3) + ''.join(thin(-44, -20 + 12 * i, 44, -20 + 12 * i, '#8f8f98', 2) for i in range(4)) + thin(-20, -30, -20, 30, '#a9794a', 5) + thin(20, -30, 20, 30, '#a9794a', 5)
def strip_stack(): return ''.join(rect(-60, -24 + 10 * k, 120, 8, '#fff' if k % 2 else '#fde8a0', 2) for k in range(5))
def card_strip(): return rect(-70, -9, 140, 18, '#caa06a', 2)
def notebook_q(): return rect(-40, -55, 80, 110, '#7ab648', 6) + rect(-30, -40, 60, 88, '#fff', 3) + ''.join(thin(-24, -26 + 14 * k, 24, -26 + 14 * k, '#9aa3b5', 2) for k in range(5))
def paste_bowl(): return bowl(STEEL, True, '#fff6e0', 46) + g(thin(-4, -4, 36, -40, INK, 6), 0, 0)
def torn_page(): return poly([(-35, -45), (35, -45), (35, 20), (20, 28), (8, 20), (-8, 30), (-20, 20), (-35, 28)], '#fff')
def long_strip(): return rect(-100, -12, 200, 24, '#fff', 2) + ''.join(thin(-100 + 40 * k, -12, -100 + 40 * k, 12, INK, 3) for k in range(1, 5))
def calc(): return rect(-30, -44, 60, 88, '#3b4468', 8) + rect(-22, -36, 44, 20, '#cfe8a8', 3) + ''.join(circ(-14 + 14 * (k % 3), -2 + 14 * (k // 3), 4, '#fff6e0') for k in range(9))
def house_card(lab): return rect(-60, -36, 120, 72, '#fff', 4) + f'<text x="0" y="6" class="s" text-anchor="middle" style="font-size:15px;stroke-width:3px">{lab}</text>'
def tape_measure(): return circ(0, 0, 34, '#f2c14e') + circ(0, 0, 12, CREAM) + rect(30, 18, 60, 14, '#f6c744', 2)
def paper_house(): return rect(-40, -10, 80, 56, '#fff', 3) + poly([(-48, -10), (0, -50), (48, -10)], '#e8593b')
def cutbottle_top(): return path('M-30,-40 L30,-40 L30,-10 L10,30 L-10,30 L-30,-10Z', GLASS) + rect(-12, 30, 24, 8, RED, 2)
def sand_bowl(): return bowl(STEEL, True, '#f0d9a0', 40)
def gravel_bowl(): return bowl(STEEL, True, '#9aa3b5', 40)
def soil_bowl(w=44): return bowl(STEEL, True, '#6a4a32', w)
def leaves(): return ''.join(f'<g transform="rotate({r} 0 0)">' + el(0, -20, 12, 26, c) + '</g>' for r, c in ((-40, '#c98a3a'), (0, '#a9682a'), (40, '#d9a640'))) + ''
def soilTray(): return rect(-70, -20, 140, 52, STEEL, 6) + rect(-62, -12, 124, 30, '#6a4a32', 4)
def rainmaker(): return bottle(0.5, False, col=GLASS) + rect(-18, -88, 36, 20, '#4aa3df', 3) + ''.join(circ(x, -78, 2, INK) for x in (-9, 0, 9))
def jar_sand(): return path('M-34,-70 L34,-70 L34,70 Q0,76 -34,70Z', GLASS) + f'<path d="M-34,10 L34,10 L34,70 Q0,76 -34,70Z" fill="#f0d9a0" stroke="{INK}" stroke-width="3"/>'
def tumbler_marks(w=0.0): return tumbler(False, w) + ''.join(thin(-32 + 2 * k // 4, -40 + 10 * k, -16, -40 + 10 * k, INK, 2) for k in range(10))
def hole_lid(): return bottle(0.3)
def map_sheet(): return rect(-70, -52, 140, 104, '#fff', 3) + wl([(-50, 20), (-20, -10), (10, 14), (50, -20)], BLUE, 4) + rect(-30, -34, 22, 16, '#e8593b', 2) + rect(10, 22, 20, 14, '#7ab648', 2)
def well_draw(): return circ(0, 0, 40, '#9aa3b5') + circ(0, 0, 26, '#3b4468') + ''.join(thin(40 * math.cos(a), 40 * math.sin(a), 26 * math.cos(a), 26 * math.sin(a), INK, 2) for a in [k * math.pi / 4 for k in range(8)])
def pencil_pot(): return rect(-24, -10, 48, 56, '#e8593b', 4) + ''.join(pencil(c, 70, r).replace('<g', '<g transform="translate(0 -40)"', 0) for c, r in ()) + ''.join(thin(x, -10, x + d, -60, c, 8) for x, d, c in ((-12, -10, BLUE), (0, 2, YEL), (12, 14, GREEN)))
def cups2(): return cup(GLASS, 22, 50) + g(cup(GLASS, 22, 50), 38, 0)
def basin(): return path('M-70,-30 L70,-30 L58,40 Q0,50 -58,40Z', '#4aa3df')
def plastic_bag(): return path('M-34,-40 L34,-40 L44,50 L-44,50Z', '#e8f6fc')
def foil(): return rect(-52, -34, 104, 68, '#dfe3ea', 4) + thin(-40, -20, 30, 10, '#fff', 3)
def peg(): return rect(-8, -38, 16, 76, '#caa06a', 4) + thin(-8, 0, 8, 0, INK, 3)

# ================== UNIVERSE: black holes L3 ==================
U = 'sci.story-of-universe.black-holes.L3'
flat(U, 'story.2', [(rect(-60, -45, 120, 90, '#e2a8a0', 6) + poly([(0, -45), (60, -45), (60, 45), (0, 45)], '#2b2f3f') + thin(0, -45, 0, 45, INK, 3), 'BOX LID'), (glue(), 'GLUE'), (black_paper(), 'BLACK PAPER'), (scissors(), 'SCISSORS'), (pencil(YEL, 110, -20), 'PENCIL')], cols=3)
b = '<rect width="800" height="600" fill="#2b2f3f"/>' + rect(60, 60, 680, 480, '#3a3f55', 14)
b += ''.join(f'<path d="M{80+k*90},{100+(k*37)%300} q30,10 60,0" fill="none" stroke="#4a5068" stroke-width="3"/>' for k in range(7))
b += f'<path d="M80,130 Q400,100 720,130" fill="none" stroke="#fff6e0" stroke-width="12" opacity=".55" stroke-linecap="round"/>'
b += circ(400, 320, 78, '#0a0b12') + f'<circle cx="400" cy="320" r="78" fill="none" stroke="{INK}" stroke-width="4"/>'
b += T(400, 470, 'NO SHINE AT ALL', 's') + circ(640, 130, 28, '#fff6e0') + T(640, 80, 'TUBE LIGHT', 's') if False else ''
b += T(560, 100, 'SHINE', 's') + T(400, 460, 'NO SHINE', 's') + thin(540, 108, 520, 128, '#fff6e0', 3)
put(U, 'story.3', b)
b = '<rect width="800" height="600" fill="#0e1226"/>' + rect(500, 120, 220, 250, '#2a3b66', 8) + stars(30, 3)
b += rect(0, 420, 800, 30, '#a9794a', 3) + rect(0, 450, 800, 150, '#2b2f3f', 0)
b += rect(240, 300, 220, 120, '#7a5a3a', 8) + ''.join(thin(240, 330 + k * 30, 460, 330 + k * 30, '#5a3d24', 3) for k in range(3))
b += circ(350, 350, 40, '#05060a') + f'<circle cx="350" cy="350" r="40" fill="none" stroke="{INK}" stroke-width="4"/>'
b += thin(610, 120, 610, 370, '#33466f', 4) + thin(500, 245, 720, 245, '#33466f', 4)
b += T(350, 510, 'HOLE', 's') + T(105, 470, 'LAMP OFF', 's') if False else T(350, 500, 'HOLE', 's')
put(U, 'story.7', b)
b = rect(60, 50, 680, 500, '#fff', 12) + ''.join(thin(70, 100 + 38 * k, 730, 100 + 38 * k, '#b8d8f0', 2) for k in range(12))
b += circ(250, 280, 110, 'none') + f'<ellipse cx="250" cy="280" rx="130" ry="100" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>'
b += circ(250, 280, 8, '#05060a') + circ(380, 280, 20, '#4aa3df') + circ(375, 270, 6, '#7ab648')
b += g(el(0, 0, 54, 40, '#f4d9a0') + el(-10, -8, 24, 12, '#fff3d0'), 560, 400, 1) + el(560, 440, 100, 20, '#c9ced8')
b += T(250, 180, 'EARTH', 's') + T(560, 480, 'BREAD DOUGH', 's') + T(400, 520, 'SAME WEIGHT', 't') if False else T(380, 340, 'EARTH', 's') + T(250, 330, '', 's') + T(560, 480, 'DOUGH', 's') + T(400, 100, 'SAME WEIGHT', 't') if False else T(380, 335, 'EARTH', 's') + T(560, 480, 'DOUGH', 's') + T(400, 102, 'SAME WEIGHT', 't')
put(U, 'story.6', b)
# ================== UNIVERSE: galaxies L3 ==================
U = 'sci.story-of-universe.galaxies.L3'
b = '<rect width="800" height="600" fill="#0e1226"/>' + stars(60, 1)
b += f'<path d="M-20,380 Q250,260 400,230 T820,90" fill="none" stroke="#cfd4e6" stroke-width="80" opacity=".55" stroke-linecap="round"/>'
b += el(560, 220, 90, 34, '#6d7385') + el(500, 235, 60, 24, '#7d8498') + el(620, 235, 50, 20, '#7d8498')
b += path('M-20,600 L-20,470 Q150,400 300,470 Q450,420 600,480 Q720,440 820,470 L820,600Z', '#14182e')
b += T(220, 230, 'BAND', 't') + arrow(250, 240, 290, 285) + T(560, 130, 'CLOUD', 't')
put(U, 'story.2', b)
b = '<rect width="800" height="600" fill="#0e1226"/>' + stars(30, 2)
b += circ(300, 270, 200, '#05060a') if False else ''
b += f'<circle cx="480" cy="230" r="190" fill="#05060a" stroke="{INK}" stroke-width="5"/>'
rnd = random.Random(2)
for k in range(260):
    a = rnd.random() * 6.283; r = 185 * math.sqrt(rnd.random()); b += f'<circle cx="{480+r*math.cos(a):.0f}" cy="{230+r*math.sin(a):.0f}" r="{1.5+rnd.random()*2:.1f}" fill="#fff6e0"/>'
for sx in (-1, 1):
    x = 180 + sx * 50 + 0
b += g(rect(-34, -70, 68, 120, '#3b4468', 10) + rect(-18, -80, 36, 14, '#6d7385', 3) + circ(0, 50, 30, '#1c2038') + circ(0, 50, 18, '#8ecdee'), 130, 410, 1.0) + g(rect(-34, -70, 68, 120, '#3b4468', 10) + rect(-18, -80, 36, 14, '#6d7385', 3) + circ(0, 50, 30, '#1c2038') + circ(0, 50, 18, '#8ecdee'), 230, 410, 1.0) + rect(150, 380, 60, 18, '#6d7385', 4)
b += T(480, 480, 'COUNTLESS STARS', 't')
put(U, 'story.3', b)
b = '<rect width="800" height="600" fill="#bfe3f5"/>' + sun(110, 90, 40)
b += rect(0, 360, 800, 240, '#c9b17a', 0)
for k in range(9):
    y = 380 + k * 24
    for x in range(-20 + (k % 2) * 20, 820, 40): b += f'<path d="M{x},{y+30} Q{x-6},{y} {x-12},{y-18} M{x},{y+30} Q{x+4},{y+4} {x+10},{y-14} M{x},{y+30} L{x},{y-24}" fill="none" stroke="#5fae4a" stroke-width="{2+k*.4:.1f}"/>'
b += f'<ellipse cx="560" cy="170" rx="190" ry="130" fill="#fff" stroke="{INK}" stroke-width="4"/><path d="M420,290 L400,340 L470,300Z" fill="#fff" stroke="{INK}" stroke-width="4"/>'
b += el(560, 170, 150, 26, '#f1d7a0') + el(560, 170, 80, 14, '#f6e7b8') + circ(500, 170, 6, RED) + T(560, 100, 'GALAXY', 't') + T(500, 215, 'SUN', 's')
put(U, 'story.4', b)
b = rect(60, 380, 680, 40, '#cfd5dd', 8) + ''.join(el(100 + 12 * k, 372 + (k % 2), 9, 6, '#fff') for k in range(54)) + ''.join(el(106 + 12 * k, 364, 9, 6, '#fff') for k in range(53)) if False else ''
b = ground(450, '#e0b27a') + el(400, 455, 340, 40, '#cfd5dd') + el(400, 440, 320, 28, '#e6e9ee')
for k in range(46): b += el(100 + k * 12.5, 420, 8, 5, '#fff')
b += circ(480, 410, 8, '#c8902a') + f'<circle cx="480" cy="410" r="9" fill="none" stroke="{INK}" stroke-width="2"/>'
b += T(480, 350, 'US', 't') + arrow(480, 360, 480, 395)
b += T(400, 540, 'RICE GRAINS', 's')
put(U, 'story.5', b)
b = '<rect width="800" height="600" fill="#0e1226"/>' + stars(70, 6)
b += el(430, 190, 120, 38, '#8a90ac', -20) + el(430, 190, 70, 20, '#cfd4e6', -20) + circ(430, 190, 9, '#fff6e0') + T(560, 120, 'ANDROMEDA', 't')
b += rect(0, 470, 800, 130, '#2b2f3f', 0) + rect(0, 450, 800, 24, '#6d7385', 3) + g(rect(-34, -70, 68, 110, '#3b4468', 10) + circ(0, 40, 24, '#8ecdee'), 330, 420, 0.8, 90) if False else rect(0, 470, 800, 130, '#2b2f3f', 0) + rect(0, 450, 800, 24, '#6d7385', 3)
b += g(rect(-30, -60, 60, 100, '#3b4468', 10) + rect(-16, -70, 32, 12, '#6d7385', 3) + circ(0, 36, 22, '#1c2038') + circ(0, 36, 12, '#8ecdee'), 280, 420, 0.8) + g(rect(-30, -60, 60, 100, '#3b4468', 10) + rect(-16, -70, 32, 12, '#6d7385', 3) + circ(0, 36, 22, '#1c2038') + circ(0, 36, 12, '#8ecdee'), 350, 420, 0.8)
put(U, 'story.6', b)

# ================== WASTE ==================
U = 'sci.waste.reduce-reuse-recycle.L3'
flat(U, 'flow.a1', [(tally(), 'TALLY SHEET'), (pencil(YEL, 110, -20) + thin(-55, 10, 10, 40, '#a9794a', 3), 'PENCIL + STRING'), (tape(), 'TAPE')], cols=3)
b = ''
b += g(bottle(0.0, True), 400, 300, 1.2)
for r, n, y0 in ((0, 7, 60), (1, 5, 470)):
    for k in range(n):
        x = 80 + k * (640 / (n - 1 if n > 1 else 1)) if n == 7 else 140 + k * 130
        b += g(paper(70, 90, '#fff', 0), x, y0 + 40, 1.0) + circ(x, y0 + 40, 14, ORG if r == 0 else BLUE)
b += T(400, 195, '7 FOR ONE ROAD', 's') + T(400, 440, '5 FOR ANOTHER', 's')
put(U, 'flow.a2', b, '#f3dfb4')
flat(U, 'flow.a3', [(bundle(), 'PAPERS'), (bottle(0, True) + g(bottle(0, True), 50, 0), 'BOTTLES'), (notebook_q(), 'NOTEBOOK'), (pencil(YEL, 100, -20), 'PENCIL'), (scale_(), 'SCALE')], cols=5)
flat(U, 'flow.a4', [(shirt_nb() + dashed([(-32, 40), (32, 40)], RED, 4), 'OLD T-SHIRT'), (scissors(), 'SCISSORS'), (ruler(), 'RULER'), (pen(BLUE, -20), 'PEN')], cols=4)
flat(U, 'flow.a5', [(newspaper() + g(newspaper(), 10, 10), 'NEWSPAPER'), (paste_bowl(), 'PASTE'), (card_strip(), 'CARD STRIP')], cols=3)
flat(U, 'flow.a6', [(strip_stack(), '20 STRIPS'), (plate(60) + g(rect(-6, -6, 12, 12, '#f2c14e', 1), -10, -4) + g(rect(-6, -6, 12, 12, '#f2c14e', 1), 14, 2), 'TAPE PIECES'), (pen(BLUE, -20), 'PEN'), (stapler(), 'STAPLER')], cols=4)
flat(U, 'flow.a7', [(shirt_nb(), 'SHIRT'), (spool(), 'THREAD'), (shirt_button(), 'BUTTON'), (torn_page(), 'TORN PAGE'), (tape(), 'TAPE')], cols=5)
flat(U, 'flow.c1', [(tiffin(), 'TIFFIN'), (towel('#fff'), 'NAPKIN'), (steel_bottle(), 'BOTTLE'), (bowl(STEEL, True, '#f0b429', 46), 'FOOD')], cols=4)
flat(U, 'flow.c2', [(matchbox() + g(matchbox(), 10, 24), 'MATCHBOX'), (box('#caa06a', 90, 20), 'CARDBOARD'), (bcap() + g(bcap(), 26, 8), 'CAPS'), (pen('#7ab648', 0), 'REFILLS'), (string_loop(), 'BANDS'), (tin(), 'TIN'), (string_loop(), 'STRING'), (tape(), 'TAPE'), (glue(), 'GLUE'), (scissors(), 'SCISSORS')], cols=5)
# expl.8 four repairs
b = ''
cells = [(100, 'KANTHA'), (300, 'DARNING'), (500, 'COBBLER'), (700, 'GOLD REPAIR')]
for x, lab in cells: b += rect(x - 92, 120, 184, 340, '#fff', 14) + T(x, 500, lab, 's')
b += rect(30, 220, 140, 140, '#8ecdee', 4) + ''.join(f'<line x1="{40}" y1="{235+k*16}" x2="{160}" y2="{235+k*16}" stroke="#fff" stroke-width="3" stroke-dasharray="8 6"/>' for k in range(8))
b += path('M230,200 L370,200 L390,380 L210,380Z', '#c8452a') + rect(270, 270, 60, 50, '#8a2a1a', 2) + ''.join(thin(272, 276 + k * 10, 328, 276 + k * 10, '#e8a86a', 2) for k in range(5)) + ''.join(thin(278 + k * 10, 272, 278 + k * 10, 318, '#e8a86a', 2) for k in range(5))
b += path('M430,350 Q430,300 470,300 L520,300 Q560,300 580,340 L585,370 L430,370Z', '#8a5a2b') + thin(425, 375, 590, 375, INK, 6) + f'<path d="M455,300 L545,300" stroke="#e8a86a" stroke-width="3" stroke-dasharray="5 4"/><path d="M440,200 Q510,140 580,200Z" fill="#4aa3df" stroke="{INK}" stroke-width="4"/><line x1="510" y1="170" x2="510" y2="280" stroke="{INK}" stroke-width="4"/>'
b += path('M650,230 L750,230 L740,340 Q700,370 660,340Z', '#fff') + path('M750,260 Q790,260 785,300 Q780,330 745,320', 'none') + f'<path d="M665,232 L700,290 L690,330 M725,232 L705,280" fill="none" stroke="#e0a830" stroke-width="5" stroke-linecap="round"/>'
put(U, 'expl.8', b)

U = 'sci.waste.sorting-waste.L3'
o = g(newspaper(), 330, 420, 2.4, -6)
o += path('M150,340 L290,300 L340,380 L310,440 L170,430Z', '#fff') + f'<path d="M250,360 Q310,420 280,500 Q330,520 360,470 Q380,420 340,400 Z" fill="#e8a030" stroke="{INK}" stroke-width="3"/>'
o += rect(500, 400, 50, 80, '#3b4468', 6) + rect(515, 388, 20, 14, '#8f8f98', 2) + T(525, 450, '+', 's')
for pts in (((580, 460), (620, 430), (640, 475)), ((650, 500), (690, 470), (700, 510)), ((540, 520), (570, 500), (580, 535))): o += poly(pts, '#bfe3f5')
b = ground(380, '#c9b17a') + g(o, 0, -90) + T(400, 560, 'MIXED WASTE', 't')
put(U, 'term.6', b)
b = '<rect width="800" height="600" fill="#bfe3f5"/>' + path('M-20,330 L120,180 L250,300 L380,150 L560,310 L700,200 L820,300 L820,420 L-20,420Z', '#5fae4a') + ground(400, '#c9b17a')
b += rect(60, 250, 220, 110, '#e0c27a', 4) + poly([(40, 250), (170, 160), (300, 250)], '#a9794a') + rect(150, 290, 40, 70, '#8a5a2b', 3) + ''.join(thin(60 + k * 22, 250, 60 + k * 22, 360, '#caa06a', 3) for k in range(1, 10))
for x in (80, 120, 220, 260): b += rect(x, 360, 8, 40, '#8a5a2b', 0)
b += g(path('M-30,-50 L30,-50 L24,50 L-24,50Z', '#c8a860') + ''.join(thin(-28 + k * 9, -50, -22 + k * 7, 50, '#8a6a30', 3) for k in range(1, 6)) + thin(-30, -20, 30, -20, '#8a6a30', 3) + thin(-28, 18, 28, 18, '#8a6a30', 3), 360, 440, 1.0)
b += el(570, 470, 110, 34, '#6a4a32') + el(570, 460, 90, 22, '#4a3224') + ''.join(g(path('M0,0 Q-8,-30 -2,-50 Q10,-30 6,0Z', '#5fae4a') + el(8, -48, 10, 5, '#7ab648'), 520 + k * 40, 450, 1.0, k * 10 - 10) for k in range(3))
b += g(line([(0, 0), (-10, -80)], 6) + path('M-24,0 L8,0 L0,22 L-30,22Z', '#caa06a'), 330, 600, 0.0001)
b += line([(300, 360), (318, 270)], 6) + path('M290,360 L320,360 L310,382 L282,382Z', '#caa06a')
b += T(360, 520, 'BAMBOO BIN', 's') + T(570, 520, 'COMPOST', 's')
put(U, 'term.14', b)
# expl.3 three paths
b = ''
b += rect(20, 245, 120, 110, '#e0c27a', 4) + poly([(10, 245), (80, 190), (150, 245)], '#a9794a') + rect(60, 295, 36, 60, '#8a5a2b', 3) + T(80, 385, 'HOME', 's')
for y in (130, 300, 505): b += f'<path d="M150,300 Q200,{y} 230,{y}" fill="none" stroke="{INK}" stroke-width="4" marker-end="url(#a)"/>'
b += g(bin_(GREEN), 270, 130, 0.9) + arrow(330, 130, 480, 130) + g(path('M-44,0 L44,0 L36,60 L-36,60Z', '#c1693a') + path('M0,0 Q-4,-30 -2,-60 M-2,-40 Q-30,-50 -36,-30 M-2,-34 Q26,-50 34,-28', 'none') + path('M-2,-40 Q-30,-52 -38,-28 Q-10,-24 -2,-40Z', '#5fae4a') + path('M-2,-34 Q26,-54 38,-30 Q10,-22 -2,-34Z', '#7ab648'), 560, 120, 1.2)
b += g(bin_(BLUE), 270, 300, 0.9) + arrow(330, 300, 410, 300)
b += rect(420, 270, 90, 36, '#caa06a', 4) + circ(440, 316, 12, INK) + circ(490, 316, 12, INK) + rect(430, 250, 70, 22, '#e8e2cf', 2)
b += arrow(520, 300, 590, 300) + rect(600, 260, 140, 80, '#b3bccb', 4) + rect(620, 220, 30, 44, '#9aa3b5', 2) + rect(680, 230, 30, 34, '#9aa3b5', 2)
b += g(path('M-32,-40 L32,-40 L40,40 L-40,40Z', '#8f8f98') + thin(-20, -40, -30, -60, INK, 4), 270, 505, 0.9) + arrow(330, 505, 480, 505)
b += path('M500,540 Q560,430 640,500 Q700,430 750,540Z', '#5a5a4a') + ''.join(f'<path d="M{x},{440} Q{x+20},{410} {x},{380} Q{x-20},{350} {x},{320}" fill="none" stroke="#8f8f98" stroke-width="7" stroke-linecap="round"/>' for x in (600, 680)) if False else ''
b += path('M500,545 Q560,450 640,510 Q700,450 755,545Z', '#5a5a4a') + ''.join(f'<path d="M{x},455 Q{x+16},430 {x},408 Q{x-14},385 {x},365" fill="none" stroke="#8f8f98" stroke-width="7" stroke-linecap="round"/>' for x in (600, 690))
b += T(560, 222, 'COMPOST', 's') + T(450, 345, 'KABADIWALA', 's') + T(670, 365, 'PAPER MILL', 's') + T(620, 580, 'GARBAGE HEAP', 's')
put(U, 'expl.3', b)
flat(U, 'flow.a2', [(rect(-52, -36, 104, 72, '#fff', 3) + thin(-52, -10, 52, -10, INK, 3) + thin(-52, 12, 52, 12, INK, 3) + thin(0, -36, 0, 36, INK, 3), 'TALLY'), (bin_(GREEN), 'BIN'), (bin_(BLUE), 'BIN'), (bin_('#8f8f98'), 'BIN'), (rect(-24, -14, 48, 28, YEL, 6) + rect(-40, -6, 14, 20, YEL, 5), 'GLOVES'), (spoon(60), 'SPOON')], cols=3)
flat(U, 'flow.c1', [(box(), 'BOXES'), (tin() + g(tin(), 26, 12), 'CONTAINERS'), (tape(), 'TAPE'), (string_loop(), 'STRING'), (ruler(), 'RULER'), (pencil(YEL, 100, -20), 'PENCIL')], cols=3)

# ================== WATER: rainwater harvesting L3 ==================
U = 'sci.water.rainwater-harvesting.L3'
def rain(x0, x1, y0, y1, n=14, seed=1):
    r = random.Random(seed); o = ''
    for _ in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); o += f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x-5:.0f}" y2="{y+18:.0f}" stroke="#4a9ac8" stroke-width="3.5" stroke-linecap="round"/>'
    return o
def cloud(x, y, s=1): return g(circ(-30, 0, 28, '#e6edf5') + circ(0, -12, 36, '#e6edf5') + circ(34, 0, 28, '#e6edf5') + rect(-58, 0, 120, 28, '#e6edf5', 4), x, y, s)
def tree(x, y, s=1): return g(rect(-6, 0, 12, 40, '#8a5a2b', 2) + circ(0, -14, 30, '#5fae4a'), x, y, s)
def house(x, y, w=120, h=70, roof='#c8452a'): return rect(x, y, w, h, '#f0d9a0', 3) + poly([(x - 12, y), (x + w / 2, y - 46), (x + w + 12, y)], roof) + rect(x + w / 2 - 12, y + h - 36, 24, 36, '#8a5a2b', 2)
b = '<rect width="800" height="600" fill="#e6edf5"/>' + cloud(150, 70, 1.3) + cloud(600, 60, 1.2) + rain(30, 780, 100, 330, 40, 4)
b += rect(0, 330, 800, 60, '#8f8f98', 0) + rect(0, 390, 800, 210, '#a9794a', 0)
b += rect(0, 330, 260, 60, '#7ab648', 0) + tree(60, 290, 1.0) + tree(170, 290, 1.1)
b += path('M260,330 Q320,420 380,330Z', '#4aa3df') + rect(260, 326, 120, 8, '#4aa3df', 0)
for k in range(7): b += rect(400 + k * 56, 322, 44, 14, '#b3b3ab', 2) + rect(444 + k * 56 - 4, 324, 16, 10, '#7ab648', 1) if k < 6 else ''
for x in (70, 170, 320, 480, 600): b += f'<line x1="{x}" y1="350" x2="{x}" y2="470" stroke="{BLUE}" stroke-width="5" marker-end="url(#a)"/>'
b += T(110, 520, 'PARK', 't') + T(320, 520, 'POND', 't') + T(580, 520, 'GAPS', 't') + arrow(520, 482, 480, 400) if False else T(110, 520, 'PARK', 't') + T(320, 520, 'POND', 't') + T(580, 520, 'GAPS', 't')
put(U, 'term.46', b)
# expl.0 four scenes
b = ''
for x in (100, 300, 500, 700): b += rect(x - 92, 90, 184, 400, '#fff', 14)
b += rain(20, 180, 100, 200, 5, 1)
b += poly([(20, 180), (170, 230), (170, 245), (20, 195)], '#c8452a') + g(bucket(), 130, 390, 1.0) + f'<path d="M150,250 L148,330" stroke="{BLUE}" stroke-width="5" stroke-dasharray="4 8" marker-end="url(#a)"/>'
b += T(100, 530, 'BUCKET', 's')
b += rain(220, 380, 100, 200, 5, 2) + path('M215,300 Q300,420 385,300 L385,470 L215,470Z', '#7ab648') + path('M245,380 Q300,430 355,380Z', '#4aa3df') + f'<line x1="240" y1="300" x2="270" y2="380" stroke="{INK}" stroke-width="3" marker-end="url(#a)"/><line x1="360" y1="300" x2="330" y2="380" stroke="{INK}" stroke-width="3" marker-end="url(#a)"/>' + T(300, 530, 'POND', 's')
b += rain(420, 580, 100, 160, 4, 3) + rect(450, 200, 120, 14, '#c8452a', 2) + rect(518, 214, 14, 100, '#8f8f98', 2) + rect(425, 330, 150, 150, '#c9b17a', 4) + path('M440,350 L560,350 L545,470 L455,470Z', '#8f8f98') + ''.join(circ(470 + (k % 4) * 30, 380 + (k // 4) * 25, 9, '#b3b3ab') for k in range(12)) + f'<line x1="525" y1="320" x2="525" y2="400" stroke="{BLUE}" stroke-width="5" marker-end="url(#a)"/>' + T(500, 530, 'GRAVEL PIT', 's')
b += rain(620, 780, 100, 220, 8, 5) + rect(615, 400, 170, 80, '#6a4a32', 4) + ''.join(g(path('M0,0 Q-10,-28 -3,-50 Q10,-30 6,0Z', '#5fae4a') + el(10, -40, 12, 6, '#7ab648'), 640 + k * 30, 400, 1.0, (k % 3 - 1) * 12) for k in range(5)) + T(700, 530, 'FIELD', 's')
put(U, 'expl.0', b)
# expl.1 litres arithmetic
b = rect(20, 20, 370, 560, '#fff', 14) + rect(410, 20, 370, 560, '#fff', 14)
b += poly([(60, 330), (240, 330), (280, 400), (100, 400)], '#bfe3f5') + poly([(60, 330), (240, 330), (240, 340), (60, 340)], '#4aa3df') + poly([(60, 340), (60, 330), (100, 400), (100, 408)], '#4aa3df') if False else ''
b += poly([(60, 330), (240, 330), (290, 410), (110, 410)], '#8ecdee') + poly([(110, 410), (290, 410), (290, 422), (110, 422)], '#4aa3df') + poly([(60, 330), (110, 410), (110, 422), (60, 342)], '#4aa3df')
b += T(180, 460, '1 m', 's') + thin(110, 440, 290, 440, INK, 3) + T(58, 322, '', 's')
b += T(90, 300, '1 mm deep', 's', 'start') + arrow(130, 305, 140, 340)
b += g(bottle(0.9, True), 310, 210, 1.1) + arrow(260, 360, 300, 285) + T(310, 540, '1 litre', 't')
b += T(200, 90, '1 square metre', 't')
b += poly([(460, 270), (720, 270), (750, 330), (430, 330)], '#c8452a') + rect(450, 330, 280, 100, '#f0d9a0', 3) + T(590, 306, '100 m²', 's') + rect(520, 350, 50, 80, '#8a5a2b', 2)
b += cloud(590, 120, 1.1) + rain(480, 700, 150, 240, 10, 7) + T(590, 205, '1,400 mm of rain', 's')
b += rect(535, 445, 110, 100, '#9aa3b5', 6) + f'<rect x="539" y="475" width="102" height="66" rx="4" fill="#4aa3df"/>' + T(590, 568, '1,40,000 litres', 's')
put(U, 'expl.1', b)
# expl.5 raindrop journey
b = ''
for x in (20, 280, 540): b += rect(x, 40, 240, 520, '#fff', 14)
b += cloud(140, 110, 1.2) + drop(140, 240, 1.8) + T(140, 330, 'CLEAN', 't') + rain(70, 210, 380, 470, 4, 2)
b += rect(280, 40, 240, 520, '#c9c4b8', 14) + f'<rect x="280" y="40" width="240" height="520" rx="14" fill="none" stroke="{INK}" stroke-width="4"/>'
b += ''.join(rect(300 + k * 50, 400 + (k % 2) * 10, 36, 120 - (k % 2) * 10, '#8f8f98', 3) + f'<path d="M{318+k*50},{400+(k%2)*10} Q{312+k*50},{350} {330+k*50},{300}" fill="none" stroke="#6d6d66" stroke-width="12" opacity=".6" stroke-linecap="round"/>' for k in range(4))
b += drop(400, 240, 1.8, '#9a8f6a') + T(400, 330, 'SMOKY', 't')
b += poly([(560, 250), (700, 250), (740, 330), (520, 330)], '#c8452a') + el(640, 238, 18, 12, '#9aa3b5') + circ(615, 226, 12, '#cfd5dd') + el(640, 238, 14, 10, '#cfd5dd')
b += f'<path d="M650,330 Q700,330 700,400" fill="none" stroke="{BLUE}" stroke-width="6"/>' + g(path('M-50,0 L50,0 L42,64 L-42,64Z', '#8f8f98') + el(0, 0, 50, 10, '#4aa3df') + rect(-60, -28, 120, 28, '#e6e9ee', 3), 650, 440, 0.9)
b += T(640, 140, 'ROOF', 't') + T(640, 540, 'POT', 's')
put(U, 'expl.5', b)
# expl.9 well, borewell, deeper
b = '<rect width="800" height="600" fill="#bfe3f5"/>' + ground(220, '#a9794a') + rect(-10, 215, 820, 22, '#7ab648', 0)
b += rect(0, 440, 800, 160, '#8a6a4a', 0) + f'<rect x="0" y="452" width="800" height="148" fill="#4aa3df" opacity=".75"/>' + T(700, 530, 'WATER LEVEL', 's')
b += rect(120, 215, 100, 24, '#9aa3b5', 3) + rect(130, 237, 80, 150, '#6a5438', 2) + T(170, 330, 'DRY', 's')
b += rect(340, 215, 26, 22, '#6d7385', 3) + rect(348, 237, 10, 260, '#3b4468', 0) + T(352, 190, 'BOREWELL', 's') + arrow(352, 198, 352, 214)
b += rect(560, 215, 26, 22, '#6d7385', 3) + rect(568, 237, 10, 340, '#3b4468', 0) + T(574, 190, 'DEEPER', 's') + arrow(574, 198, 574, 214)
b += T(170, 190, 'WELL', 's') + arrow(170, 198, 170, 214)
b += g(rect(-40, -14, 80, 28, '#cfd5dd', 4) + rect(-90, -8, 50, 16, '#3b4468', 2) + rect(40, -8, 50, 16, '#3b4468', 2), 400, 90, 1.0) + dashed([(400, 112), (400, 150)], INK, 3)
put(U, 'expl.9', b)
# expl.12 eri: three lakes down a slope, bunds, paddy
b = '<rect width="800" height="600" fill="#cfe3b0"/>'
for k, (cy, w) in enumerate(((70, 150), (265, 190), (460, 230))):
    b += el(400, cy, w, 42, '#4aa3df') + f'<path d="M{400-w-10},{cy+25} Q400,{cy+110} {400+w+10},{cy+25}" fill="none" stroke="#8a5a2b" stroke-width="16" stroke-linecap="round"/>'
    if k < 2:
        b += rect(260, cy + 84, 280, 42, '#9fd070', 6) + ''.join(thin(272 + x, cy + 92, 272 + x, cy + 118, '#5fae4a', 3) for x in range(0, 260, 14))
        b += f'<path d="M400,{cy+126} L400,{cy+150}" stroke="{BLUE}" stroke-width="3" marker-end="url(#a)"/>'
b += rect(260, 544, 280, 42, '#9fd070', 6) + ''.join(thin(272 + x, 552, 272 + x, 578, '#5fae4a', 3) for x in range(0, 260, 14))
b += T(110, 270, 'ERI', 't') + f'<line x1="150" y1="265" x2="200" y2="265" stroke="{INK}" stroke-width="3" marker-end="url(#a)"/>'
put(U, 'expl.12', b)
# expl.13 kund and kuin
b = rect(20, 20, 370, 560, '#fff', 14) + rect(410, 20, 370, 560, '#fff', 14)
b += rect(30, 200, 350, 370, '#e8c98f', 0) + poly([(40, 200), (150, 250), (270, 250), (370, 200)], '#cfa968') if False else ''
b += rect(25, 230, 360, 340, '#e8c98f', 6)
b += poly([(35, 230), (130, 280), (280, 280), (375, 230)], '#f3dfb4') + wl([(35, 230), (130, 280), (280, 280), (375, 230)], INK, 5)
b += rect(150, 330, 130, 90, '#cfd5dd', 4) + path('M150,330 Q215,270 280,330Z', '#fff') + rect(196, 296, 38, 20, '#8f8f98', 2) if False else ''
b += f'<path d="M160,420 L160,370 Q215,310 270,370 L270,420Z" fill="#cfd5dd" stroke="{INK}" stroke-width="4"/>' + rect(150, 420, 130, 120, '#4aa3df', 6) if False else ''
b += path('M150,540 L150,380 Q215,300 280,380 L280,540Z', '#cfd5dd') + f'<rect x="150" y="470" width="130" height="70" fill="#4aa3df" stroke="{INK}" stroke-width="4"/>'
b += rain(80, 340, 60, 190, 8, 6) + f'<line x1="120" y1="240" x2="170" y2="280" stroke="{BLUE}" stroke-width="4" marker-end="url(#a)"/><line x1="300" y1="240" x2="260" y2="280" stroke="{BLUE}" stroke-width="4" marker-end="url(#a)"/>'
b += T(205, 110, 'KUND', 't')
b += rect(430, 170, 330, 140, '#e8c98f', 0) + rect(430, 310, 330, 80, '#f0d9a0', 0) + rect(430, 390, 330, 30, '#fff', 0) + rect(430, 420, 330, 150, '#d6d6cf', 0)
b += rect(545, 170, 100, 400, '#e8c98f', 0) + rect(545, 110, 100, 60, '#cfa968', 3)
b += rect(545, 310, 100, 80, '#f0d9a0', 0) + rect(545, 392, 100, 30, '#fff', 0) + rect(545, 422, 100, 148, '#6d6d66', 0)
b += f'<rect x="545" y="110" width="100" height="460" fill="none" stroke="{INK}" stroke-width="4"/>' + ''.join(circ(548 if k % 2 else 642, 395 + k * 4, 4, BLUE) for k in range(6))
b += T(595, 70, 'KUIN', 't') + T(740, 360, 'SAND', 's', 'end') + T(740, 408, 'GYPSUM', 's', 'end')
put(U, 'expl.13', b)
# expl.17 river with many small ponds upstream and one dam downstream
b = '<rect width="800" height="600" fill="#cfe3b0"/>'
b += path('M40,100 Q200,160 300,260 Q420,380 520,430 Q640,470 760,520', 'none', 38, '#4aa3df') + f'<path d="M40,100 Q200,160 300,260 Q420,380 520,430 Q640,470 760,520" fill="none" stroke="#4aa3df" stroke-width="28" stroke-linecap="round"/>'
for x, y in ((120, 160), (200, 130), (160, 250), (260, 200), (240, 330), (330, 330)): b += el(x, y, 36, 22, '#6fb8e0')
b += f'<line x1="560" y1="420" x2="640" y2="480" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>'
b += poly([(20, 40), (100, 90), (60, 130), (0, 90)], '#8a6a4a') + poly([(600, 20), (780, 40), (780, 160), (620, 150)], '#a9794a') if False else ''
b += rect(640, 440, 120, 70, '#e0c27a', 3) + poly([(630, 440), (700, 400), (770, 440)], '#c8452a') + ''.join(rect(660 + k * 30, 470, 14, 20, '#8a5a2b', 1) for k in range(3))
b += T(180, 90, 'UPSTREAM', 's') + T(540, 520, 'DOWNSTREAM', 's')
b += T(410, 340, '?', 't') + f'<text x="400" y="360" font-size="80" font-weight="700" text-anchor="middle" fill="{RED}" stroke="{INK}" stroke-width="3">?</text><text x="470" y="320" font-size="60" font-weight="700" text-anchor="middle" fill="{RED}" stroke="{INK}" stroke-width="3">?</text>'
b += T(520, 360, 'DAM', 's') + arrow(540, 375, 560, 415) if False else T(590, 385, 'DAM', 's') + arrow(595, 395, 600, 438)
put(U, 'expl.17', b)
# expl.19 sponge city street
b = '<rect width="800" height="600" fill="#bfe3f5"/>' + rain(10, 790, 20, 220, 25, 8) + ground(300, '#8f8f98') + rect(0, 300, 800, 12, '#c9c9c0', 0)
b += rect(40, 120, 200, 180, '#f0d9a0', 4) + rect(40, 106, 200, 18, '#7ab648', 3) + ''.join(circ(60 + k * 36, 100, 14, '#5fae4a') for k in range(5)) + f'<line x1="252" y1="130" x2="252" y2="300" stroke="{INK}" stroke-width="10"/>'
b += T(140, 216, 'ROOFTOP GARDEN', 's')
for k in range(5): b += rect(300 + k * 60, 296, 48, 16, '#b3b3ab', 2) + rect(348 + k * 60 - 6 - 0, 298, 10, 12, '#7ab648', 1) if k < 4 else ''
b += T(420, 340, 'GRASS GAPS', 's')
b += path('M520,300 Q620,400 720,300 Z', '#4aa3df') + path('M530,300 Q620,440 710,300Z', '#8ecdee') if False else path('M510,312 Q620,420 730,312Z', '#8ecdee')
b += T(620, 460, 'SPONGE PARK', 's')
b += rect(270, 380, 70, 110, '#6d6d66', 4) + rect(255, 380, 100, 14, '#9aa3b5', 3) + T(300, 540, 'RECHARGE WELL', 's')
put(U, 'expl.19', b)

# ================== WATER flat-lays ==================
flat(U, 'flow.e1', [(plate(60), 'STEEL PLATE'), (book(BLUE, 90, 22), 'BOOK'), (bottle(0, True) + g(bottle(0, False), 60, 0), 'BOTTLES'), (bottle(0, False, cut=True), 'CUT BOTTLE'), (tumbler(False, 0.0), 'TUMBLER'), (cup(), 'SMALL CUP'), (bowl(STEEL, True, '#f0d9a0', 40), 'RAVA'), (soil_bowl(), 'SOIL')])
flat(U, 'flow.e3', [(jar_sand(), 'SAND JAR'), (cup(), 'CUP'), (rainmaker(), 'RAIN-MAKER'), (ruler(), 'RULER'), (pen(INK, -20), 'SPOON'), (tape(), 'TAPE'), (pen(RED, 10), 'MARKER'), (tray(150), 'TRAY')], cols=4)
flat(U, 'flow.a1', [(jar(False), 'JAR'), (ruler(), 'RULER'), (bottle(0, True), '1 LITRE'), (bucket(STEEL) + thin(-30, -50, 30, -62, INK, 4), 'WATERING CAN'), (tape(), 'MASKING TAPE'), (ruler(150, '#f2c14e'), 'METRE RULER')], cols=3)
flat(U, 'flow.a2', [(cup(GLASS, 34, 70), 'TEA GLASS'), (bottle(0.8, True), 'WATER'), (soil_bowl(), 'SOIL POT'), (notebook_q() + g(pencil(YEL, 80, 20), 20, 40), 'NOTEBOOK'), (timer('0:00'), 'TIMER')], cols=5)
flat(U, 'flow.a5', [(long_strip(), '90 CM STRIP'), (ruler(), 'RULER'), (pencil(BLUE, 100, 0), 'BLUE PENCIL'), (pencil(INK, 100, 0), 'BLACK PENCIL'), (calc(), 'CALCULATOR'), (paper(), 'SUMS')], cols=3)
flat(U, 'flow.a6', [(map_sheet() + g(well_draw(), 0, 0, .55), 'MAP'), (pencil_pot(), 'PENCILS'), (cup('#fff', 24, 40), 'TEA')], cols=3)
flat(U, 'flow.a7', [(tape_measure(), 'MEASURING TAPE'), (paper_house(), 'MODEL HOUSE'), (pencil(YEL, 100, -20), 'PENCIL'), (calc(), 'CALCULATOR'), (house_card('CHENNAI'), ''), (house_card('JAISALMER'), ''), (house_card('MAWSYNRAM'), '')], cols=4)
flat(U, 'flow.p2', [(soil_bowl(62), 'BOWL A') , (soil_bowl(62) + g(leaves(), 70, -10, 0.8), 'BOWL B + LEAVES'), (cup(), 'CUP'), (ruler(), 'RULER'), (pencil(YEL, 100, -20) + g(notebook_q(), 0, 0, 0), 'PENCIL'), (notebook_q(), 'NOTEBOOK')], cols=3)

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'svgs ->', d)
