"""The pictures of sci.electricity.circuits.L5: cards, steps, flashcards, story and things needed.
python3 app/build/drawings_py/rw_circuits_l5.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py. loop() draws a circuit, with signs or as it looks on cardboard; its parts sit clockwise from the top left."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, g
from l45_h4 import rect, path, dashed
from l5_two_strands import big, TEAL
O = sys.argv[1]
BG, WHITE, GOLD, DARK, GREY, FOIL = '#fff6e0', '#ffffff', '#e9ae3a', '#33415c', '#a9b0bf', '#cfd6e2'
RED, BLUE, GREEN, ORANGE, CARD, LIT, VIOLET = '#d23c2a', '#2f86d6', '#2e9e5b', '#e8a06a', '#e7cf9f', '#ffe24a', '#7a4fc0'
def save(key, title, body, foot=None, good=True, bg=None):
    t = big(400, 52, title, 34 if len(title) < 40 else 29) if title else ''
    f = big(400, 578, foot, 27 if len(foot) < 52 else 24, TEAL if good else '#b3261e') if foot else ''
    b = f'<rect width="800" height="600" fill="{bg}"/>' if bg else ''
    for k in key.split(): open(f'{O}/{k}.svg', 'w').write(wrap(b + t + body + f))
def arrow(x1, y1, x2, y2, w=6, col=INK, h=18):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (round(x2 - h * math.cos(a + d), 1), round(y2 - h * math.sin(a + d), 1)); st = f'stroke="{col}"'
    return line([(x1, y1), (x2, y2)], w, st) + line([p(.55), (x2, y2), p(-.55)], w, st)
def panel(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 14)
def tick(x, y, s=1): return line([(x - 16 * s, y), (x - 4 * s, y + 14 * s), (x + 18 * s, y - 18 * s)], 9, f'stroke="{GREEN}"')
def cross(x, y, s=16, w=9): return line([(x - s, y - s), (x + s, y + s)], w, f'stroke="{RED}"') + line([(x - s, y + s), (x + s, y - s)], w, f'stroke="{RED}"')
def glow(x, y, lev, r=34):
    if not lev: return ''
    n = {1: 0, 2: 8, 3: 12}[lev]; b = f'<circle cx="{x}" cy="{y}" r="{r + 8 * lev}" fill="#ffd84a" opacity="{.18 + .12 * lev}"/>'
    for i in range(n):
        a = math.tau * i / n; b += line([(round(x + (r + 10) * math.cos(a), 1), round(y + (r + 10) * math.sin(a), 1)), (round(x + (r + 12 + 7 * lev) * math.cos(a), 1), round(y + (r + 12 + 7 * lev) * math.sin(a), 1))], 4, 'stroke="#e8a317"')
    return b
LAMP = {0: '#e3e6ec', 1: '#f8cf8f', 2: '#ffe98a', 3: '#ffe24a', None: WHITE}
def bulbsign(x, y, lev=None, r=32):
    d = r * .707
    return glow(x, y, lev, r) + circ(x, y, r, LAMP[lev]) + line([(x - d, y - d), (x + d, y + d)], 4) + line([(x - d, y + d), (x + d, y - d)], 4)
def bulb(x, y, lev=0, s=1, broken=False):  # a real torch bulb, its tip at (x, y)
    f = '#ff7a1a' if lev == 1 else ('#fff' if lev == 3 else '#ffb020') if lev else '#8a8f9c'
    c = line([(-9, -52), (-9, -80)], 3) + line([(9, -52), (9, -80)], 3)
    c += path('M-9,-80 q4,-12 7,-3' if broken else 'M-9,-80 q3,-14 6,0 q3,-14 6,0 q3,-14 6,0', w=5 if lev else 3, col=f) + (path('M9,-80 q-3,-10 -6,4', w=3, col=f) if broken else '')
    return g(glow(0, -76, lev, 36) + circ(0, -76, 36, {0: '#eef1f6', 1: '#fbe3bd', 2: '#fff0a0', 3: '#ffe95a'}[lev]) + c + rect(-17, -46, 34, 36, GREY, 3) + line([(-17, -35), (17, -30)], 3) + line([(-17, -23), (17, -18)], 3) + rect(-7, -10, 14, 10, DARK, 3), x, y, s)
def holder(x, y, lev=0, out=False, s=1, broken=False): return (bulb(x, y - 6 * s, lev, s, broken) if not out else '') + g(rect(-34, -20, 68, 30, '#6b7488', 5) + rect(-46, -4, 14, 14, GOLD, 2) + rect(32, -4, 14, 14, GOLD, 2), x, y, s)
def aa(x, y, s=1, rot=0, txt=True):  # an AA battery, plus end on the right, 150 long and 46 high
    return g(rect(-75, -23, 100, 46, DARK, 5) + rect(25, -23, 42, 46, GOLD, 5) + rect(67, -9, 9, 18, GREY, 2) + (big(46, 11, '+', 34) + big(-58, 10, '−', 34, WHITE) if txt else ''), x, y, s, rot)
def clip(x, y, rot=0, s=1): return g(path('M-38,0 L26,0 a10,10 0 0 0 0,-20 L-28,-20 a7,7 0 0 0 0,13 L20,-7', w=5, col='#59627a'), x, y, s, rot)
def scissors(x, y): return circ(x - 24, y + 40, 15, BG) + circ(x + 24, y + 40, 15, BG) + line([(x - 16, y + 28), (x + 22, y - 50)], 8, f'stroke="{GREY}"') + line([(x + 16, y + 28), (x - 22, y - 50)], 8, f'stroke="{GREY}"')
def hand(x, y, s=1, rot=0):  # a pointing finger, its tip at (x, y)
    return g(path('M0,0 C-12,2 -15,14 -14,26 L-14,86 C-40,76 -52,92 -44,108 C-36,130 -20,160 -14,190 L62,190 C74,150 70,110 62,92 C50,76 40,78 36,86 C30,74 18,76 14,84 L14,26 C15,14 12,2 0,0Z', '#b9784f'), x, y, s, rot)
DIR = {'t': 0, 'r': 90, 'b': 180, 'l': 270}
def spot(x, y, w, h, side, f): return {'t': (x + w * f, y), 'r': (x + w, y + h * f), 'b': (x + w - w * f, y + h), 'l': (x, y + h - h * f)}[side]
def loop(x, y, w, h, parts, real=False, bg=BG, wire=INK, s=1, dots=False, fs=25):
    """parts: (side, place 0..1 clockwise, kind, {n, flip, lev, lab, val, broken, out}); a battery's plus end is ahead, clockwise"""
    b = rect(x, y, w, h, 'none', 4, f'style="stroke:{INK};stroke-width:16"') + rect(x, y, w, h, 'none', 4, f'style="stroke:{FOIL};stroke-width:10"') if real else rect(x, y, w, h, 'none', 2, f'style="stroke:{wire};stroke-width:{5 * max(s, .8)}"')
    if dots:
        per = 2 * (w + h); n = int(per / 44)
        for i in range(n):
            d = per * i / n; px, py = (x + d, y) if d < w else (x + w, y + d - w) if d < w + h else (x + w - (d - w - h), y + h) if d < 2 * w + h else (x, y + h - (d - 2 * w - h))
            b += circ(round(px, 1), round(py, 1), 9, '#4aa3ff')
    for p in parts:
        side, f, kind = p[:3]; o = p[3] if len(p) > 3 else {}; px, py = spot(x, y, w, h, side, f); rot = DIR[side]; n = o.get('n', 1)
        er = lambda a, t=26: g(f'<rect x="{-a}" y="{-t / 2}" width="{2 * a}" height="{t}" fill="{bg}"/>', px, py, s, rot)
        if kind == 'bat' and real:
            fl = o.get('flip', ()); L = 150 * n
            b += er(L / 2 * .8 + 3) + ''.join(g(aa(0, 0, .8, 180 if i in fl else 0, False), *(px + math.cos(math.radians(rot)) * (i - (n - 1) / 2) * 122 * s, py + math.sin(math.radians(rot)) * (i - (n - 1) / 2) * 122 * s), s, rot) for i in range(n))
            for i in range(n):
                for sg, off in (('+', 36), ('−', -46)):
                    d = (i - (n - 1) / 2) * 122 * s + (-off if i in fl else off) * s; b += big(round(px + math.cos(math.radians(rot)) * d, 1), round(py + math.sin(math.radians(rot)) * d + 10, 1), sg, 28 * s, INK if sg == '+' else WHITE)
        elif kind == 'bat':
            fl = o.get('flip', ()); c = ''; st = 46
            for i in range(n):
                cx = (i - (n - 1) / 2) * st; k = -1 if i in fl else 1
                c += line([(cx + 9 * k, -36), (cx + 9 * k, 36)], 4) + line([(cx - 9 * k, -18), (cx - 9 * k, 18)], 11)
                if i < n - 1: c += line([(cx + 9, 0), (cx + st - 9, 0)], 5)
            b += er((n - 1) * st / 2 + 9) + g(c, px, py, s, rot)
            if o.get('plus', True):
                d = ((n - 1) * st / 2 + 30) * s; ex, ey = math.cos(math.radians(rot)), math.sin(math.radians(rot)); nx, ny = ey, -ex
                for sg, k in (('+', 1), ('−', -1)):
                    if (sg == '+') and (n - 1) in fl: sg = '−'
                    if (sg == '−') and k < 0 and 0 in fl: sg = '+'
                    b += big(round(px + ex * d * k + nx * 26 * s, 1), round(py + ey * d * k + ny * 26 * s + 9, 1), sg, 28)
        elif kind == 'bulb' and real: b += holder(px, py, o.get('lev', 0), o.get('out'), s, o.get('broken'))
        elif kind == 'bulb': b += g(bulbsign(0, 0, o.get('lev'), 32), px, py, s)
        elif kind in ('open', 'closed') and real:
            b += er(26, 30) + g(clip(0, 0, -38 if kind == 'open' else 0), px + 4, py, s, rot)
        elif kind in ('open', 'closed'):
            b += er(30) + g((line([(-30, 0), (24, -36)], 5) if kind == 'open' else line([(-30, 0), (30, 0)], 5)) + dot(-30, 0, 7) + dot(30, 0, 7), px, py, s, rot)
        elif kind == 'gap': b += er(o.get('a', 26), 30)
        elif kind == 'meter': b += circ(px, py, 34 * s, WHITE) + big(px, py + 11, 'A', 32)
        elif kind == 'res': b += g(rect(-44, -18, 88, 36, WHITE, 2), px, py, s, rot)
        elif kind == 'fuse': b += er(50, 20) + g(rect(-50, -18, 100, 36, '#eaf3fb', 6) + (path('M-50,0 L50,0', w=4, col=RED) if not o.get('broken') else path('M-50,0 L-16,0 q6,10 2,14 M50,0 L16,0 q-8,8 -2,14', w=4, col=RED)), px, py, s, rot)
        elif kind == 'box': b += g(rect(-60, -30, 120, 60, WHITE, 4), px, py, s) + big(px, py + 9, o['name'], 25)
        if o.get('lab') or o.get('val'):
            dx, dy, a = {'t': (0, -56, 'middle'), 'b': (0, 78, 'middle'), 'l': (-56, 9, 'end'), 'r': (54, 9, 'start')}[side]; k = o.get('k', 1)
            if real and kind == 'bulb': dy = -138
            if o.get('inside'): dx, dy, a = {'t': (0, 74, 'middle'), 'b': (0, -54, 'middle'), 'l': (56, 9, 'start'), 'r': (-56, 9, 'end')}[side]
            b += big(px + dx * s * k, py + dy * (s if dy != 9 else 1) * (k if dy != 9 else 1), o.get('lab') or o['val'], fs, o.get('col', INK), a)
    return b
def gpath(pts, w=12): return f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{GREEN}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" opacity=".55"/>'
def num(x, y, n, c=GREEN): return circ(x, y, 21, c) + big(x, y + 10, str(n), 28, WHITE)
def sheet(x, y, w, h, rot=0, lines=False): return g(rect(0, 0, w, h, WHITE, 3) + (''.join(line([(18, 30 + i * 24), (w - 18, 30 + i * 24)], 2, 'stroke="#c8cede"') for i in range(int((h - 40) / 24))) if lines else ''), x, y, 1, rot)
def pencil(x, y, rot=0, s=1, c='#f0b429'): return g(rect(0, -9, 110, 18, c, 2) + poly([(110, -9), (110, 9), (138, 0)], '#f3dcb3') + poly([(130, -3), (130, 3), (138, 0)], INK) + rect(-14, -9, 16, 18, '#e58a8a', 3), x, y, s, rot)
def ruler(x, y, w=200, rot=0): return g(rect(0, 0, w, 36, '#ffd97a', 3) + ''.join(line([(12 + i * 12, 0), (12 + i * 12, 14 if i % 5 else 21)], 2) for i in range(int((w - 16) / 12))), x, y, 1, rot)
def tape(x, y): return circ(x, y, 34, '#e8cf8a') + circ(x, y, 17, BG) + path(f'M{x + 30},{y + 16} l34,14 l-4,12 l-40,-14', '#e8cf8a')
def strip(x, y, w=110, rot=0): return g(rect(0, 0, w, 13, FOIL, 2), x, y, 1, rot)
def torch(x, y, lev=0, flip=False, lab=False, path_=False):
    b = path(f'M{x},{y} h430 v130 h-430z', '#c9d7ee') + path(f'M{x + 430},{y} l100,-46 v222 l-100,-46z', '#c9d7ee') + rect(x + 522, y - 46, 20, 222, '#eaf3fb', 4)
    b += line([(x + 16, y + 84), (x + 16, y + 20), (x + 120, y + 20)], 9, 'stroke="#7d8698"') + line([(x + 190, y + 20), (x + 404, y + 20), (x + 404, y + 50)], 9, 'stroke="#7d8698"') + line([(x + 16, y + 84), (x + 42, y + 84)], 9, 'stroke="#7d8698"')
    b += (line([(x + 120, y + 20), (x + 190, y + 20)], 9, f'stroke="{RED}"')) + rect(x + 130, y - 22, 50, 26, RED, 6)
    b += aa(x + 118, y + 84, 1) + aa(x + 272, y + 84, 1, 180 if flip else 0) + g(bulb(0, 0, lev, 1), x + 352, y + 84, .95, 90)
    return b
def wire(x, y, w, h, n=40, seed=2, rows=3, arrows=None, r=24, free=True):
    R = random.Random(seed); b = rect(x, y, w, h, '#fbe3c4', h / 2.6)
    cols = int((w - 50) / 84); at = [(x + 54 + i * (w - 108) / (cols - 1) + (0), y + h * (j + .5) / rows) for j in range(rows) for i in range(cols)]
    for ax, ay in at: b += circ(round(ax), round(ay), r, ORANGE)
    k = t = 0
    while k < n and t < 4000:
        t += 1; px, py = R.uniform(x + 26, x + w - 30), R.uniform(y + 14, y + h - 14)
        if any((px - a) ** 2 + (py - c) ** 2 < (r + 11) ** 2 for a, c in at): continue
        k += 1; at.append((px, py)); px, py = round(px), round(py)
        if arrows is not None:
            a = R.uniform(0, math.tau) if arrows == 'any' else 0; b += arrow(px, py, round(px + 24 * math.cos(a)), round(py + 24 * math.sin(a)), 3, BLUE, 8)
        b += circ(px, py, 7, '#4aa3ff')
    return b
def meter(x, y, val, unit='volts', s=1): return g(rect(-80, -62, 160, 124, '#f6c744', 14) + rect(-62, -46, 124, 54, '#dff0d8', 6) + big(0, -6, val, 40) + big(0, 44, unit, 25), x, y, s)
def coil(x, y, n=6, col='#ff9d2e', w=7, p=22): return path(f'M{x - 40},{y} h40 ' + ' '.join(f'q{p / 2},-44 {p},0' for _ in range(n)) + ' h40', w=w, col=col)
def person(x, y, c, lab, rot=0): return g(''.join(line([(k * 42, -4), (k * 34, -44)], w, f'stroke="{q}"') + circ(k * 34, -46, 9, '#b9784f') for k in (-1, 1) for w, q in ((20, INK), (13, '#b9784f'))) + rect(-56, -20, 112, 40, c, 20) + poly([(-7, -24), (7, -24), (0, -36)], '#b9784f') + circ(0, 0, 27, '#2b2230') + path('M-12,-14 q12,-9 24,0', w=3, col='#6a5a66'), x, y, 1, rot) + lab
STD = lambda **k: [('b', .5, 'bat', {'n': 1}), ('l', .5, 'closed'), ('t', .5, 'bulb', {'lev': 2, **k})]

# ---------- opening, summary, story, roots
def tangle(x=0, y=0, s=1, lev=2):
    w = lambda d, col: path(d, w=12, col=INK) + path(d, w=7, col=col)
    c = w('M380,430 C470,400 320,330 250,300 C150,250 130,200 190,170', RED) + w('M262,168 C380,190 420,330 480,300 C560,250 250,260 300,190 C330,110 380,90 424,152', BLUE) + w('M516,152 C600,120 690,190 620,260 C520,330 430,200 560,160 C590,130 610,120 634,152', GREEN) + w('M726,152 C790,230 700,360 560,350 C400,340 300,520 60,520 C20,500 30,430 76,430', '#8a5cc4')
    c += aa(152, 430) + aa(304, 430) + holder(470, 152, lev) + holder(680, 152, lev) + rect(186, 150, 80, 34, '#6b7488', 6) + rect(206, 138, 40, 16, RED, 4)
    return g(c, x, y, s)
save('hook', '', tangle(10, 30, .78, 2) + sheet(560, 380, 180, 190, 4) + pencil(600, 470, -25) + big(650, 360, '?', 60, RED), None)
save('intro.0', 'What is joined to what?', ''.join(rect(70, 110 + i * 112, 230, 62, WHITE, 8) + big(185, 151 + i * 112, n, 29) + (line([(185, 172 + i * 112), (185, 222 + i * 112)], 6) if i < 3 else '') for i, n in enumerate(['front door', 'hall', 'passage', 'bed'])) + loop(460, 170, 260, 260, [('b', .5, 'bat', {'lab': 'battery'}), ('l', .5, 'closed', {'lab': 'switch', 'inside': 1}), ('t', .5, 'bulb', {'lev': 2, 'lab': 'bulb', 'k': 1.05})]) + big(185, 556, 'the way to your bed', 27, TEAL) + big(590, 556, 'a circuit', 27, TEAL))
save('summary', 'The same circuit, twice', tangle(20, 110, .5, 2) + loop(500, 190, 240, 230, [('b', .5, 'bat', {'n': 2}), ('l', .5, 'closed'), ('t', .28, 'bulb', {'lev': 2}), ('t', .74, 'bulb', {'lev': 2})], s=.85) + big(200, 480, 'as it looks', 28) + big(620, 480, 'as a diagram', 28))
def car(x, y, lev=0):
    b = poly([(x + 60, y + 90), (x + 200, y), (x + 340, y + 90)], '#d98d3a') + rect(x + 40, y + 90, 320, 130, '#e2b36a', 4) + ''.join(rect(x + 66 + i * 76, y + 120, 40, 100, '#b9783a', 18) for i in range(4)) + rect(x + 20, y + 220, 360, 34, '#c98a45', 4) + circ(x + 90, y + 284, 32, '#8a5a2e') + circ(x + 310, y + 284, 32, '#8a5a2e')
    b += line([(x + 50, y + 104), (x + 350, y + 104)], 10, f'stroke="{FOIL}"') + ''.join(bulb(x + 90 + i * 110, y + 102, lev, .6) for i in range(3))
    return b + line([(x + 50, y + 104), (x + 50, y + 236), (x + 140, y + 236)], 10, f'stroke="{FOIL}"') + line([(x + 350, y + 104), (x + 350, y + 236), (x + 292, y + 236)], 10, f'stroke="{FOIL}"') + rect(x + 140, y + 224, 120, 44, '#4f7fb8', 3) + big(x + 200, y + 254, 'matchbox', 23, WHITE)
save('story.0', '', f'<rect y="450" width="800" height="150" fill="#b9783a"/>' + line([(0, 450), (800, 450)], 4) + car(60, 140) + sheet(520, 410, 190, 130, 5, True) + pencil(560, 490, -20) + rect(520, 90, 220, 130, '#8fa9c9', 8) + circ(575, 160, 34, DARK) + rect(630, 130, 90, 16, WHITE, 3) + circ(650, 180, 14, GOLD) + circ(695, 180, 14, GOLD), None, bg='#f4e3c0')
bill = lambda b: rect(70, 60, 660, 480, '#fbf7ea', 6) + b
save('story.2', '', bill(line([(260, 440), (160, 440), (160, 180), (230, 180)], 5) + loop(160, 180, 480, 260, [], wire='none') + line([(300, 180), (380, 180)], 5) + bulbsign(265, 180) + g(line([(9, -36), (9, 36)], 4) + line([(-9, -18), (-9, 18)], 11) + line([(9, 0), (-40, 0)], 0.1), 345, 440, 1, 180) + g(line([(9, -36), (9, 36)], 4) + line([(-9, -18), (-9, 18)], 11), 285, 440, 1, 180) + line([(294, 440), (336, 440)], 5) + line([(260, 440), (276, 440)], 5) + pencil(483, 80, 135)), None, bg='#b9783a')
save('story.3', '', bill(loop(170, 190, 460, 240, [('b', .5, 'bat', {'n': 2}), ('t', .2, 'bulb'), ('t', .5, 'bulb'), ('t', .8, 'bulb'), ('b', .22, 'gap', {'a': 34})], bg='#fbf7ea') + arrow(130, 400, 130, 220, 8, RED, 24) + big(530, 505, 'no line here', 28, RED) + line([(529, 478), (529, 448)], 4, f'stroke="{RED}"') + big(215, 120, 'Rahim thatha\'s arrow', 27, RED, 'start') + line([(205, 122), (150, 200)], 3, f'stroke="{RED}"')), None, bg='#b9783a')
save('roots.0', '', loop(190, 130, 420, 290, [('b', .5, 'bat', {'n': 2}), ('t', .3, 'bulb', {'lev': 2}), ('t', .7, 'bulb', {'lev': 2})], s=1.1) + gpath([(620, 300), (620, 120), (180, 120), (180, 430)], 10) + hand(612, 302, 1.2))

# ---------- cards
T0 = torch(90, 220, 3)
save('expl.0.0 term.0', 'Inside a torch', T0 + gpath([(283, 304), (474, 304), (494, 304), (494, 240), (106, 240), (106, 304), (283, 304)]) + big(290, 410, 'two batteries', 28) + line([(290, 385), (290, 335)], 3) + big(245, 150, 'switch', 28) + line([(245, 160), (245, 194)], 3) + big(560, 440, 'bulb', 28) + line([(552, 412), (528, 330)], 3) + big(470, 150, 'metal strips', 28) + line([(470, 160), (430, 234)], 3), 'The green line is the loop.')
save('expl.0.1', 'A circuit as it looks on the table', tangle(40, 70, .9, 2))
D2 = [('b', .5, 'bat', {'n': 2, 'lab': 'two batteries'}), ('l', .5, 'closed', {'lab': 'switch'}), ('t', .28, 'bulb', {'lev': 2, 'lab': 'bulb', 'k': 1.15}), ('t', .72, 'bulb', {'lev': 2, 'lab': 'bulb', 'k': 1.15})]
save('expl.0.2', 'The same circuit as a diagram', loop(200, 190, 430, 250, D2, fs=28))
save('term.2', 'A circuit diagram', loop(210, 190, 400, 250, [('b', .5, 'bat', {'lab': 'battery'}), ('l', .5, 'closed', {'lab': 'switch'}), ('t', .5, 'bulb', {'lev': 2, 'lab': 'bulb', 'k': 1.15})], fs=28))
def bsign(x, y, s=1.5): return g(line([(-130, 0), (-10, 0)], 5) + line([(10, 0), (130, 0)], 5) + line([(10, -40), (10, 40)], 4) + line([(-10, -20), (-10, 20)], 12), x, y, s)
AA1 = aa(400, 190, 2.2) + dashed([(560, 255), (420, 330)], '#8a8f9c') + dashed([(240, 255), (380, 360)], '#8a8f9c')
save('expl.1.1 term.4', 'One AA battery and its sign', aa(400, 185, 2.2) + big(650, 200, 'bump', 27, INK, 'start') + line([(645, 190), (580, 186)], 3) + big(150, 200, 'flat end', 27, INK, 'end') + line([(158, 190), (226, 186)], 3) + bsign(400, 410) + big(440, 336, 'long thin line: plus', 27, INK, 'start') + big(360, 500, 'short thick line: minus', 27, INK, 'end') + line([(370, 480), (384, 446)], 3))
save('term.5', 'The two ends of a battery', aa(400, 280, 2.8) + big(630, 430, 'plus end: the bump', 27) + line([(610, 400), (606, 300)], 3) + big(180, 430, 'minus end, flat', 27) + line([(180, 400), (196, 340)], 3))
save('expl.1.3 term.7', 'A bulb and its sign', bulb(220, 430, 2, 2.4) + big(220, 490, 'a torch bulb', 28) + line([(440, 300), (740, 300)], 6) + bulbsign(590, 300, 2, 56) + big(590, 420, 'its sign', 28) + big(590, 210, 'wire on both sides', 27) + line([(500, 222), (480, 290)], 3) + line([(680, 222), (700, 290)], 3))
def sw(x, y, op, s=1.6): return g(line([(-110, 0), (-34, 0)], 5) + line([(34, 0), (110, 0)], 5) + (line([(-34, 0), (26, -44)], 5) if op else line([(-34, 0), (34, 0)], 5)) + dot(-34, 0, 7) + dot(34, 0, 7), x, y, s)
save('expl.1.4', 'The sign for a switch', sw(210, 290, 1) + sw(590, 290, 0) + big(210, 380, 'open', 32) + big(590, 380, 'closed', 32) + big(210, 430, 'a gap, nothing flows', 27, '#b3261e') + big(590, 430, 'a path', 27, TEAL) + line([(400, 150), (400, 460)], 3, 'stroke="#b9c3d3"'))
def legend():
    b = ''; rows = [(0, 'battery'), (1, 'two batteries'), (2, 'bulb'), (3, 'bulb, other sign'), (4, 'wires joined'), (5, 'wires cross'), (6, 'LED'), (7, 'resistor')]
    for i, n in rows:
        x, y = 110 + 390 * (i // 4), 140 + 118 * (i % 4); L = line([(x - 70, y), (x + 70, y)], 5)
        if i == 0: b += f'{line([(x - 70, y), (x - 9, y)], 5)}{line([(x + 9, y), (x + 70, y)], 5)}' + line([(x + 9, y - 34), (x + 9, y + 34)], 4) + line([(x - 9, y - 17), (x - 9, y + 17)], 11)
        elif i == 1: b += line([(x - 70, y), (x - 32, y)], 5) + line([(x - 14, y), (x + 14, y)], 5) + line([(x + 32, y), (x + 70, y)], 5) + ''.join(line([(x + d + 9, y - 34), (x + d + 9, y + 34)], 4) + line([(x + d - 9, y - 17), (x + d - 9, y + 17)], 11) for d in (-23, 23))
        elif i == 2: b += L + bulbsign(x, y)
        elif i == 3: b += L + circ(x, y, 32, WHITE) + path(f'M{x - 32},{y} h16 q4,-26 16,-10 q12,-16 16,10 h16', w=4)
        elif i == 4: b += L + line([(x, y - 42), (x, y + 42)], 5) + dot(x, y, 10)
        elif i == 5: b += L + line([(x, y - 42), (x, y + 42)], 5)
        elif i == 6: b += L + poly([(x - 20, y - 24), (x - 20, y + 24), (x + 20, y)], '#ffd76a') + line([(x + 20, y - 24), (x + 20, y + 24)], 5) + arrow(x + 4, y - 30, x + 24, y - 54, 4, INK, 11) + arrow(x + 24, y - 26, x + 44, y - 50, 4, INK, 11)
        else: b += L + rect(x - 40, y - 17, 80, 34, WHITE, 2)
        b += big(x + 90, y + 9, n, 27, INK, 'start')
    return b
save('expl.1.5', 'More signs', legend())
def s4(k):
    b = ''
    for i, n in enumerate(['battery', 'bulb', 'open switch', k]):
        x, y = 220 + 360 * (i % 2), 190 + 220 * (i // 2); b += panel(x - 150, y - 90, 300, 190)
        b += [g(line([(-80, 0), (-9, 0)], 5) + line([(9, 0), (80, 0)], 5) + line([(9, -36), (9, 36)], 4) + line([(-9, -18), (-9, 18)], 11), x, y - 10), line([(x - 80, y - 10), (x + 80, y - 10)], 5) + bulbsign(x, y - 10), sw(x, y - 4, 1, .8), (line([(x - 80, y - 10), (x + 80, y - 10)], 5) if k == 'wire' else sw(x, y - 10, 0, .8))][i] + big(x, y + 76, n, 28)
    return b
save('term.3', 'Four circuit symbols', s4('wire'))
save('expl.2.0 term.13', 'Follow the loop with your finger', loop(180, 160, 440, 280, [('b', .5, 'bat'), ('l', .5, 'closed'), ('t', .5, 'bulb', {'lev': 2})], s=1.15) + gpath([(372, 440), (180, 440), (180, 160), (620, 160), (620, 440), (428, 440)]) + num(325, 396, 1) + num(135, 300, 2) + num(400, 232, 3) + num(475, 396, 4) + big(400, 545, '1 plus end, 2 switch, 3 bulb, 4 minus end', 27))
save('expl.2.1', 'Here the finger can\'t go on', loop(180, 160, 440, 280, [('b', .5, 'bat'), ('l', .5, 'closed'), ('t', .5, 'bulb', {'lev': 0}), ('r', .6, 'gap', {'a': 34})], s=1.15) + gpath([(372, 440), (180, 440), (180, 160), (620, 160), (620, 285)]) + big(650, 335, 'a gap', 30, RED, 'start'), 'The line stops, so the bulb is dark.', False)
save('expl.2.2', 'Never build this', aa(400, 380, 2) + path('M556,380 h70 v-200 h-452 v200 h74', w=14, col=INK) + path('M556,380 h70 v-200 h-452 v200 h74', w=8, col='#ff6a3a') + ''.join(path(f'M{x},150 q-14,-16 0,-32 q14,-16 0,-32', w=5, col=RED) for x in (250, 350, 450, 550)) + cross(400, 258, 46, 15), 'Only a wire, no bulb: it gets burning hot.', False)
ST = ['A', 'B', 'C', 'D', 'E']
def metro(real, x0):
    P = [(40, 340), (100, 210), (170, 260), (290, 180), (310, 120)] if real else [(30 + 70 * i, 230) for i in range(5)]
    d = f'M{x0 + 40},{340} C{x0 + 40},270 {x0 + 60},220 {x0 + 100},210 C{x0 + 140},200 {x0 + 130},262 {x0 + 170},260 C{x0 + 260},256 {x0 + 200},180 {x0 + 290},180 C{x0 + 320},176 {x0 + 290},140 {x0 + 310},120' if real else f'M{x0 + 30},230 h280'
    return panel(x0, 90, 340, 320, '#e6f1dc' if real else WHITE) + path(d, w=12, col=VIOLET) + ''.join(circ(x0 + a, b, 13, WHITE) + big(x0 + a + (dx if real else 0), b + (dy if real else 46), s, 27) for (a, b), s, (dx, dy) in zip(P, ST, [(32, 10), (-8, -24), (4, 46), (-8, -26), (-32, 10)]))
save('setup.a1.2', 'One metro line, drawn twice', metro(0, 40) + metro(1, 420) + big(210, 455, 'the metro map', 29) + big(590, 455, 'the real track, from above', 27))
save('expl.3.0 term.11', 'The same five stations', metro(0, 40) + metro(1, 420) + big(210, 455, 'the metro map', 29) + big(590, 455, 'the real track, from above', 27) + big(210, 498, 'keeps the order', 27, TEAL) + big(590, 498, 'has bends and distances', 27, TEAL))
save('expl.3.1', 'What a circuit diagram keeps', panel(50, 100, 335, 400, '#e3f3e6') + panel(415, 100, 335, 400, '#fbe6dc') + big(217, 150, 'it keeps', 32, TEAL) + big(582, 150, 'it leaves out', 32, '#b3261e') + ''.join(big(217, 215 + 50 * i, s, 27) for i, s in enumerate(['which parts there are', 'what is joined to what'])) + loop(110, 340, 215, 100, [('b', .5, 'bat', {'plus': False}), ('t', .5, 'bulb')], bg='#e3f3e6', s=.7) + ''.join(big(582, 215 + 50 * i, s, 27) for i, s in enumerate(['how long the wires are', 'their colours', 'how they bend', 'how big the parts are'])) + path('M460,440 C520,380 540,500 590,430 C630,380 650,480 705,440', w=8, col=RED))
save('expl.4.0', 'Three drawings of one circuit', panel(30, 110, 235, 330) + panel(283, 110, 235, 330) + panel(535, 110, 235, 330) + loop(80, 190, 130, 170, [('l', .5, 'bat'), ('r', .5, 'bulb', {'lev': 2})], bg=WHITE, s=.8) + loop(325, 200, 150, 150, [('t', .5, 'bat'), ('b', .5, 'bulb', {'lev': 2})], bg=WHITE, s=.8) + f'<circle cx="652" cy="275" r="82" fill="none" stroke="{INK}" stroke-width="5"/>' + f'<rect x="640" y="180" width="22" height="26" fill="{WHITE}"/>' + g(line([(9, -36), (9, 36)], 4) + line([(-9, -18), (-9, 18)], 11), 652, 193, .9) + big(686, 180, '+', 28) + big(616, 180, '−', 28) + g(bulbsign(0, 0, 2), 652, 357, .8) + ''.join(tick(x, 480) for x in (147, 400, 652)), 'The same things are joined, so it\'s the same circuit.')
save('expl.4.1', 'This one is a different circuit', loop(230, 170, 340, 240, [('l', .5, 'bat'), ('r', .5, 'bulb', {'lev': 0}), ('b', .8, 'gap', {'a': 22})], s=1.15) + big(300, 480, 'one join is missing here', 28, RED) + line([(298, 450), (298, 426)], 4, f'stroke="{RED}"'), None)
def beads(cx, cy, r, n=12): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>' + ''.join(circ(round(cx + r * math.cos(math.tau * i / n)), round(cy + r * math.sin(math.tau * i / n)), 21, [RED, BLUE, GOLD, GREEN][i % 4]) for i in range(n))
SER = [('b', .5, 'bat', {'n': 2}), ('l', .5, 'closed'), ('t', .28, 'bulb', {'lev': 2}), ('t', .74, 'bulb', {'lev': 2})]
save('expl.5.0', 'One string, one loop', beads(190, 290, 120) + loop(420, 180, 310, 220, SER) + big(190, 490, 'beads on a ring', 28) + big(575, 490, 'parts in a loop', 28), 'There is only one way round.')
save('term.14', 'A series circuit', loop(190, 180, 420, 240, SER, s=1.15), 'Everything sits in one single loop.')
PAR = loop(170, 150, 460, 280, [('l', .5, 'bat'), ('r', .5, 'bulb', {'lev': 2})], s=1.1) + line([(410, 150), (410, 430)], 5.5) + g(bulbsign(0, 0, 2), 410, 290, 1.1) + circ(410, 150, 12, RED) + circ(410, 430, 12, BLUE)
save('expl.5.1 term.15', 'Here the line splits', PAR + big(410, 118, 'the line splits here', 27, RED) + big(410, 480, 'and joins again here', 27, BLUE) + big(425, 222, 'path 1', 26, INK, 'start') + big(645, 222, 'path 2', 26, INK, 'start'), 'Two paths, so this is not a series circuit.')
save('expl.6.0', 'One bulb is broken', loop(100, 210, 600, 220, [('b', .5, 'bat', {'n': 2})] + [('t', .1 + .2 * i, 'bulb', {'lev': 0}) for i in range(5)]) + circ(400, 210, 46, 'none').replace(f'fill="none"', f'fill="none" style="stroke:{RED};stroke-width:7"') + line([(392, 186), (408, 234)], 14, f'stroke="{BG}"') + big(400, 130, 'the thin wire inside is broken', 28, RED), 'One gap, and all five are dark.')
FU = lambda x, br: loop(x, 200, 250, 210, [('b', .5, 'bat', {'plus': False}), ('t', .5, 'bulb', {'lev': 0 if br else 2}), ('r', .5, 'fuse', {'broken': br})])
save('expl.6.1', 'A fuse protects the circuit', FU(70, 0) + FU(450, 1) + big(195, 500, 'the thin wire is whole', 27) + big(575, 500, 'too much current melted it', 26, '#b3261e') + big(283, 315, 'fuse', 26, INK, 'end') + big(662, 315, 'fuse', 26, INK, 'end'))
save('term.25', 'A fuse', rect(170, 240, 460, 110, '#eaf3fb', 20) + rect(150, 232, 70, 126, GREY, 8) + rect(580, 232, 70, 126, GREY, 8) + path('M220,295 q45,-24 90,0 t90,0 t90,0 t90,0', w=5, col=RED) + big(400, 420, 'a thin wire that melts first', 28) + line([(400, 390), (400, 306)], 3) + big(400, 190, 'glass tube with metal ends', 27))
save('expl.7.0', 'The switch before or after the bulb', loop(70, 180, 260, 230, [('b', .5, 'bat'), ('l', .55, 'open'), ('t', .5, 'bulb', {'lev': 0})]) + loop(470, 180, 260, 230, [('b', .5, 'bat'), ('r', .45, 'open'), ('t', .5, 'bulb', {'lev': 0})]) + big(200, 480, 'switch on the plus side', 26) + big(600, 480, 'switch on the minus side', 26), 'Each is a gap in the only path, so both bulbs are dark.')
save('expl.8.0 term.16', 'Inside a wire, much enlarged', wire(60, 110, 680, 300, 34, arrows='any') + circ(190, 460, 24, ORANGE) + big(225, 470, 'atoms stay in place', 27, INK, 'start') + circ(500, 460, 9, '#4aa3ff') + big(520, 470, 'electrons move', 27, INK, 'start'), 'No battery yet, so they go in all directions.')
def round_(x, y, w, h, col=BLUE, cw=False):
    a = [(x + w * .3, y - 46, x + w * .1, y - 46), (x - 40, y + h * .62 , x - 40, y + h * .9), (x + w * .1, y + h + 46, x + w * .3, y + h + 46), (x + w * .72, y + h + 46, x + w * .92, y + h + 46), (x + w + 40, y + h * .8, x + w + 40, y + h * .5), (x + w * .92, y - 46, x + w * .72, y - 46)]
    return ''.join(arrow(*(p if not cw else (p[2], p[3], p[0], p[1])), 6, col) for p in a)
save('expl.8.1', 'The battery pushes them round', loop(160, 170, 480, 260, [('b', .5, 'bat'), ('t', .5, 'bulb', {'lev': 2})], s=1.15, dots=True) + round_(160, 170, 480, 260), 'Blue dots are electrons. They leave at minus and come in at plus.')
save('expl.8.2 term.18', 'How much goes past in one second?', rect(60, 210, 680, 150, '#fbe3c4', 50) + ''.join(arrow(x, y, x + 46, y, 4, BLUE, 11) + circ(x, y, 13, '#4aa3ff') for x, y in [(110, 250), (150, 320), (210, 275), (260, 240), (290, 325), (340, 285), (440, 245), (470, 315), (540, 270), (590, 325), (630, 245), (665, 295)]) + line([(400, 170), (400, 400)], 5, f'stroke="{RED}"') .replace('/>', 'stroke-dasharray="14 10"/>') + circ(400, 118, 40, WHITE) + line([(400, 118), (400, 90)], 5) + big(460, 128, '1 second', 29, INK, 'start') + big(400, 450, 'count the charge that crosses this line', 28, RED), 'That is the current, measured in amperes.')
save('expl.9.0', 'Three meters in one loop', loop(90, 230, 620, 210, [('b', .5, 'bat', {'n': 2}), ('t', .1, 'meter', {'lab': '0.2', 'k': 1.05}), ('t', .3, 'bulb', {'lev': 1}), ('t', .5, 'meter', {'lab': '0.2', 'k': 1.05}), ('t', .7, 'bulb', {'lev': 1}), ('t', .9, 'meter', {'lab': '0.2', 'k': 1.05})], fs=32) + big(400, 130, 'amperes, before, between and after', 27), 'All three meters show the same current.')
save('expl.9.1', 'What goes in comes out', line([(60, 330), (340, 330)], 46, 'stroke="#fbe3c4"') + line([(460, 330), (740, 330)], 46, 'stroke="#fbe3c4"') + bulbsign(400, 330, 3, 72) + ''.join(circ(80 + i * 52, 330, 13, '#4aa3ff') + circ(512 + i * 52, 330, 13, '#4aa3ff') for i in range(5)) + arrow(90, 385, 280, 385, 6, BLUE) + arrow(520, 385, 710, 385, 6, BLUE) + big(185, 435, '5 electrons in', 28) + big(615, 435, '5 electrons out', 28) + arrow(340, 210, 300, 140, 8, '#e8a317') + arrow(460, 210, 500, 140, 8, '#e8a317') + big(400, 128, 'light and heat', 30), 'The bulb takes energy, and no electrons.')
save('expl.10.0 term.20', 'How hard does it push?', aa(400, 420, 2.4) + big(364, 435, '1.5 V', 40, WHITE) + meter(400, 200, '1.5', s=1.25) + path('M330,278 C250,300 190,330 218,410', w=6, col=INK) + path('M470,278 C560,300 620,330 584,410', w=6, col=RED), 'A voltmeter measures the push in volts.')
save('expl.10.1', 'A push, with and without a loop', panel(30, 90, 355, 410) + panel(415, 90, 355, 410) + aa(207, 260, 1.5) + loop(480, 180, 225, 170, [('b', .5, 'bat', {'plus': False}), ('t', .5, 'bulb', {'lev': 1})], bg=WHITE, dots=True) + big(207, 420, 'push: 1.5 volts', 29) + big(207, 465, 'current: none', 29, '#b3261e') + big(592, 420, 'push: 1.5 volts', 29) + big(592, 465, 'current: it flows', 29, TEAL))
def row(y, n): return ''.join(aa(110 + 128 * i, y, .8) for i in range(n)) + big(540, y + 11, ['', '1.5 volts', '1.5 + 1.5 = 3', '3 × 1.5 = 4.5'][n], 28) + g(line([(-44 - 0 * n, 0), (-32 + 0, 0)], 5) + ''.join(line([(-14 + 34 * i, -18 * 1), (-14 + 34 * i, 18)], 10) + line([(0 + 34 * i, -34), (0 + 34 * i, 34)], 4) + (line([(0 + 34 * i, 0), (20 + 34 * i, 0)], 4)) for i in range(n)) + line([(-44, 0), (-14, 0)], 4), 686, y)
save('expl.11.0', 'Batteries in a row', row(170, 1) + row(300, 2) + row(430, 3), 'Each one adds 1.5 volts. On the right are the signs.')
save('term.6', 'Two cells make a battery', aa(290, 210, 1.35) + aa(497, 210, 1.35) + g(line([(-130, 0), (-32, 0)], 5) + line([(-14, 0), (14, 0)], 5) + line([(32, 0), (130, 0)], 5) + ''.join(line([(d + 9, -38), (d + 9, 38)], 4) + line([(d - 9, -19), (d - 9, 19)], 11) for d in (-23, 23)), 400, 400, 1.3) + big(400, 300, 'plus end to minus end', 27) + big(400, 500, 'the sign', 27))
save('term.21', 'Volts add up in a row', aa(290, 230, 1.35) + aa(497, 230, 1.35) + big(275, 240, '1.5 V', 29, WHITE) + big(482, 240, '1.5 V', 29, WHITE) + path('M195,290 v26 h400 v-26', w=5) + big(400, 390, '1.5 + 1.5 = 3 volts', 42))
save('expl.11.1', 'One battery faces the wrong way', aa(150, 190, 1) + aa(302, 190, 1, 180) + big(560, 180, '1.5 − 1.5 = 0', 32) + big(560, 222, 'volts', 27) + bulb(710, 240, 0, .9) + line([(40, 300), (760, 300)], 3, 'stroke="#b9c3d3"') + aa(108, 400, .85) + aa(238, 400, .85) + aa(368, 400, .85, 180) + big(568, 392, '3 − 1.5 = 1.5', 30) + big(568, 434, 'volts', 27) + bulb(724, 450, 1, .9), 'It pushes against the others.', False)
def three(y=180):
    b = ''
    for i, (x, w, lv) in enumerate([(50, 150, 3), (270, 200, 1), (540, 220, 1)]):
        n = i + 1; b += loop(x, y + 60, w, 170, [('b', .5, 'bat', {'n': 2, 'plus': False})] + [('t', (j + .5) / n, 'bulb', {'lev': lv if i < 2 else 1}) for j in range(n)], s=.85)
        b += ''.join(big(x + w * (j + .5) / n, y + 2, ['3', '1.5', '1'][i], 32, RED) for j in range(n)) + big(x + w / 2, y + 310, ['bright', 'dim', 'very faint'][i], 28)
    return b
save('expl.12.0', 'How many volts does each bulb get?', three() + big(400, 110, '3 volts from two batteries, shared', 27), 'The red numbers are volts. They always add up to 3.')
def el(x0, x1, y, n, sp): return ''.join(arrow(x, y, x + 20, y, 4, BLUE, 9) + circ(x, y, 9, '#4aa3ff') for x in [round(x0 + i * sp) for i in range(n)])
save('expl.12.1', 'More thin wires, less current', big(400, 120, 'one bulb: one thin wire', 28) + coil(334, 200) + ''.join(arrow(60 + i * 46, 200, 84 + i * 46, 200, 4, BLUE, 9) + circ(60 + i * 46, 200, 10, '#4aa3ff') for i in range(5)) + ''.join(arrow(525 + i * 46, 200, 549 + i * 46, 200, 4, BLUE, 9) + circ(525 + i * 46, 200, 10, '#4aa3ff') for i in range(5)) + line([(60, 290), (740, 290)], 3, 'stroke="#b9c3d3"') + big(400, 350, 'two bulbs: two thin wires', 28) + coil(214, 440) + coil(456, 440) + ''.join(arrow(x, 440, x + 24, 440, 4, BLUE, 9) + circ(x, 440, 10, '#4aa3ff') for x in (60, 120, 650, 710)), 'Blue dots are the electrons that pass in the same time.')
save('expl.13.0 term.22', 'A thick wire and a thin wire', wire(60, 110, 680, 190, 30, rows=3, arrows='r', r=18, seed=5) + big(400, 340, 'thick: a lot of room, many electrons get through', 26) + f'<rect x="60" y="385" width="680" height="66" rx="30" fill="#ffd27a" opacity=".7"/>' + wire(80, 392, 640, 52, 7, rows=1, arrows='r', r=18, seed=3) + big(400, 496, 'thin: little room, it gets hot and glows', 26), 'Orange: atoms. Blue: electrons.')
OH = lambda x, n: loop(x, 190, 260, 190, [('b', .5, 'bat', {'n': 2, 'plus': False})] + [('t', (j + .5) / n, 'bulb', {'lev': 3 if n == 1 else 1, 'lab': '10 ohms', 'k': 1.4}) for j in range(n)], fs=24)
save('expl.13.1', 'Twice the ohms, half the current', OH(70, 1) + OH(470, 2) + big(200, 480, '3 ÷ 10 = 0.3', 34) + big(600, 480, '3 ÷ 20 = 0.15', 34) + big(200, 520, 'ampere', 26) + big(600, 520, 'ampere', 26), 'Both have two batteries, so 3 volts.')
save('term.23', 'One ohm lets 1 volt push 1 ampere', loop(220, 170, 360, 200, [('b', .5, 'bat', {'n': 2, 'plus': False, 'lab': '3 volts'}), ('t', .5, 'res', {'lab': '10 ohms'})], fs=30) + big(400, 530, '3 ÷ 10 = 0.3 ampere', 38))
save('term.24', 'A resistor and its sign', line([(130, 220), (670, 220)], 8, f'stroke="{GREY}"') + rect(280, 178, 240, 84, '#ecd0a0', 26) + ''.join(rect(x, 178, 22, 84, c, 0) for x, c in ((322, '#8a4b1f'), (366, INK), (410, RED), (466, '#c9a227'))) + big(400, 318, 'a small part that holds the current back', 27) + line([(240, 430), (560, 430)], 5) + rect(330, 402, 140, 56, WHITE, 2) + big(400, 510, 'its sign', 27))
save('expl.14.0 term.26', 'Two directions in one loop', loop(200, 190, 400, 230, [('b', .5, 'bat'), ('t', .5, 'bulb', {'lev': 2})], s=1.1, dots=True) + ''.join(arrow(*a, 12, RED, 30) for a in [(150, 400, 150, 200), (250, 120, 340, 120), (460, 120, 550, 120), (650, 200, 650, 400)]) + arrow(245, 250, 245, 360, 6, BLUE) + arrow(555, 360, 555, 250, 6, BLUE) + big(400, 295, 'electrons', 29, BLUE) + big(400, 330, 'minus to plus', 26, BLUE) + big(400, 520, 'the arrow that people draw: plus to minus', 28, RED))
def snail(x, y, s=1): return g(path('M-70,20 C-40,-4 40,0 66,-16 C86,-30 84,-50 72,-52 C58,-40 50,8 -10,26 C-40,30 -66,26 -70,20Z', '#d9b56a') + circ(0, -22, 38, '#b9783a') + path('M0,-22 m-22,0 a22,22 0 1 1 22,22 a14,14 0 1 1 10,-24', w=4) + line([(72, -50), (80, -76)], 4) + line([(64, -48), (62, -74)], 4) + dot(80, -78, 5) + dot(62, -76, 5), x, y, s)
save('expl.15.0', 'Going 10 centimetres', line([(80, 210), (720, 210)], 34, 'stroke="#f0b98a"') + circ(90, 210, 15, '#4aa3ff') + arrow(112, 210, 690, 210, 4, BLUE) + big(400, 165, 'an electron in a torch wire: about 17 minutes', 29) + line([(80, 440), (720, 440)], 5) + snail(140, 414, .9) + arrow(230, 400, 690, 400, 4, '#8a5a2e') + big(430, 350, 'a snail: less than 2 minutes', 29) + line([(80, 490), (720, 490)], 3) + line([(80, 478), (80, 502)], 3) + line([(720, 478), (720, 502)], 3) + big(400, 530, '10 centimetres', 27))
save('term.28', 'After 10 seconds', line([(80, 210), (720, 210)], 34, 'stroke="#f0b98a"') + circ(140, 210, 13, '#4aa3ff') + big(96, 165, 'the electron has gone about 1 millimetre', 27, INK, 'start') + line([(80, 430), (720, 430)], 5) + snail(600, 404, .9) + big(96, 330, 'the snail has gone 10 millimetres or more', 27, INK, 'start') + line([(80, 180), (80, 450)], 4, f'stroke="{RED}"') + big(80, 490, 'both started here', 27, RED, 'start'), 'The distances are drawn much larger.')
save('expl.15.1', 'They all start together', loop(170, 180, 460, 240, [('b', .5, 'bat', {'plus': False}), ('l', .45, 'closed'), ('t', .5, 'bulb', {'lev': 3})], s=1.15, dots=True) + round_(170, 180, 460, 240) + big(215, 308, 'just closed', 27, INK, 'start'), 'The electrons in the bulb are there already.')
def pipe(): 
    b = path('M210,180 H590 V430 H210Z', w=64, col=INK) + path('M210,180 H590 V430 H210Z', w=54, col='#8fd0f2')
    b += f'<rect x="555" y="240" width="70" height="130" fill="{BG}"/>' + path('M563,238 C563,262 581,268 581,284 V326 C581,342 563,348 563,372 H617 C617,348 599,342 599,326 V284 C599,268 617,262 617,238Z', '#8fd0f2') + f'<rect x="566" y="230" width="48" height="14" fill="#8fd0f2"/><rect x="566" y="366" width="48" height="14" fill="#8fd0f2"/>'
    b += circ(210, 305, 58, '#f6c744') + poly([(190, 335), (230, 335), (210, 275)], WHITE)
    return b + ''.join(arrow(*a, 7, WHITE) for a in [(290, 180, 350, 180), (440, 180, 500, 180), (500, 430, 440, 430), (350, 430, 290, 430)])
save('expl.16.0', 'The water model', pipe() + big(135, 295, 'pump =', 27, INK, 'end') + big(135, 328, 'battery', 27, INK, 'end') + big(640, 295, 'narrow', 27, INK, 'start') + big(640, 328, 'pipe = bulb', 27, INK, 'start'), 'The same amount of water goes past everywhere.')
def rope(kind=0, warm=True):
    P = [(400, 445), (190, 190), (610, 190)]; b = ''
    L = ['pulls = battery', 'lets it slide', 'grips = bulb' if kind else 'lets it slide']
    ring = f'<ellipse cx="400" cy="290" rx="200" ry="125" fill="none" stroke="{INK}" stroke-width="18"/><ellipse cx="400" cy="290" rx="200" ry="125" fill="none" stroke="#d9a860" stroke-width="11"/>'
    b += ring if kind < 2 else path('M440,412 C560,400 600,340 600,290 C600,200 500,165 400,165 C300,165 200,200 200,290 C200,340 240,380 300,402', w=18, col=INK) + path('M440,412 C560,400 600,340 600,290 C600,200 500,165 400,165 C300,165 200,200 200,290 C200,340 240,380 300,402', w=11, col='#d9a860')
    b += person(400, 485, '#4f8fd0', big(470, 500, 'pulls = battery', 27, INK, 'start')) + circ(380, 420, 13, '#b9784f') + circ(424, 418, 13, '#b9784f')
    b += person(145, 150, '#5fae6e', big(40, 90, 'lets it slide', 27, INK, 'start'), 128) + circ(222, 232, 13, '#b9784f')
    b += person(655, 150, '#d98d3a', big(765, 90, 'grips = bulb' if kind == 1 else 'lets it slide', 27, RED if kind == 1 else INK, 'end'), -128) + (glow(578, 232, 2, 14) if kind == 1 and warm else '') + circ(578, 232, 15 if kind == 1 else 13, '#e0603a' if kind == 1 and warm else '#b9784f')
    if kind < 2: b += arrow(300, 215, 360, 200, 6, TEAL) + arrow(455, 203, 510, 218, 6, TEAL) + arrow(520, 358, 460, 378, 6, TEAL) + arrow(320, 372, 262, 345, 6, TEAL)
    return b
save('expl.16.1', 'The rope model, from above', rope(1), 'The hand that grips gets warm.')
save('setup.a3.1', 'One of you grips a little', rope(1, False))
save('setup.a3.0', 'A loop of rope, from above', rope(0), 'One pulls, and the whole rope goes round.')
save('setup.a3.2', 'The knot is open', rope(2) + big(360, 385, 'gap', 30, RED))
save('expl.17.0', 'The way of the energy', loop(200, 190, 400, 230, [('b', .5, 'bat', {'lab': 'battery'}), ('t', .5, 'bulb', {'lev': 3})], s=1.1) + ''.join(f'<path d="{d}" fill="none" stroke="{VIOLET}" stroke-width="6" stroke-dasharray="14 9"/>' for d in ['M370,385 C330,340 330,290 372,246', 'M430,385 C470,340 470,290 428,246', 'M335,385 C250,340 250,280 350,225', 'M465,385 C550,340 550,280 450,225', 'M330,470 C40,480 50,120 345,165', 'M470,470 C760,480 750,120 455,165']) + ''.join(arrow(*a, 6, VIOLET) for a in [(362, 256, 374, 242), (438, 256, 426, 242), (335, 234, 352, 223), (465, 234, 448, 223), (328, 163, 348, 166), (472, 163, 452, 166)]), 'Violet: energy moving through the space by the wires.')
def ch(x, y, s, r=42): return circ(x, y, r, '#8fc4ee' if s == '−' else '#f2a08f') + big(x, y + 18, s, 54)
def pair(y, a, b_, away): return ch(300, y, a) + ch(500, y, b_) + (arrow(240, y, 150, y, 8) + arrow(560, y, 650, y, 8) if away else arrow(350, y, 392, y, 7) + arrow(450, y, 408, y, 7))
save('expl.18.0', 'What charges do', pair(160, '−', '−', 1) + pair(295, '+', '+', 1) + pair(430, '−', '+', 0), 'The same kind: apart. Different kinds: together.')
def eel(y=180): return path(f'M70,{y} C110,{y - 46} 200,{y - 44} 300,{y - 30} C430,{y - 12} 560,{y - 50} 740,{y - 16} C640,{y + 30} 520,{y + 20} 400,{y + 34} C260,{y + 50} 120,{y + 44} 70,{y}Z', '#6d7f5a') + dot(112, y - 14, 7) + path(f'M74,{y + 6} q22,14 44,8', w=4) + path(f'M200,{y + 42} C330,{y + 76} 560,{y + 50} 740,{y - 14}', w=6, col='#54664a')
save('expl.19.1 term.32', 'Flat cells in a row', eel() + dashed([(330, 205), (80, 300)], '#8a8f9c') + dashed([(430, 200), (720, 300)], '#8a8f9c') + rect(80, 300, 640, 130, '#cfe3c0', 12) + ''.join(rect(98 + i * 61, 318, 48, 94, '#ffe98a', 8) + big(122 + i * 61, 374, '0.15', 23) for i in range(10)) + big(400, 480, 'each one gives about 0.15 volt', 28), '5,000 of them: 5,000 × 0.15 = 750 volts')
def chipbox(x, y, w=80, h=54, t='add'): return rect(x, y, w, h, '#ffe98a', 4) + big(x + w / 2, y + h / 2 + 9, t, 25)
save('expl.20.0', 'How people draw a huge circuit', panel(30, 110, 230, 280) + loop(75, 180, 140, 140, [('b', .5, 'bat', {'plus': False}), ('t', .5, 'res'), ('l', .5, 'open'), ('r', .5, 'res')], bg=WHITE, s=.7) + arrow(270, 250, 306, 250, 7) + panel(316, 110, 140, 280) + chipbox(346, 222) + arrow(466, 250, 502, 250, 7) + panel(512, 110, 260, 280) + ''.join(line([(540 + i * 78 + 20, 135 + 8), (540 + i * 78 + 20, 370)], 4) for i in range(3)) + ''.join(line([(530, 168 + j * 84), (755, 168 + j * 84)], 4) for j in range(3)) + ''.join(chipbox(530 + i * 78, 144 + j * 84, 62, 48) for i in range(3) for j in range(3)) + big(145, 430, 'a small circuit', 26) + big(386, 430, 'one box', 26) + big(642, 430, 'many boxes', 26), 'And many boxes get a box of their own again.')

# ---------- activities
def home(): 
    b = rect(40, 110, 720, 380, '#fbe9cf', 6) + line([(300, 110), (300, 250)], 8) + line([(300, 340), (300, 490)], 8) + line([(470, 110), (470, 300)], 8) + line([(470, 390), (470, 490)], 8)
    b += rect(28, 250, 18, 110, '#a8622e', 2) + rect(110, 400, 150, 64, '#5fae9e', 14) + rect(110, 384, 150, 24, '#4a9485', 10) + circ(170, 200, 16, GREY) + ''.join(g(rect(14, -9, 62, 18, '#9fb6d8', 8), 170, 200, 1, r) for r in (20, 140, 260)) + rect(350, 130, 60, 60, '#8fc4ee', 2) + rect(560, 190, 170, 200, '#f2a7b5', 10) + rect(590, 200, 110, 46, WHITE, 10) + circ(385, 430, 24, '#6fae5a') + rect(370, 445, 30, 30, '#b9683a', 2)
    return b + dashed([(50, 305), (300, 296), (385, 320), (470, 345), (560, 330)], RED, 6)
save('setup.a1.0', 'First: the way, just as it looks', home() + big(170, 545, 'hall', 26) + big(385, 545, 'passage', 26) + big(630, 545, 'bedroom', 26))
save('setup.a1.1', 'Then: only boxes and lines', ''.join(rect(40 + i * 188, 250, 156, 80, WHITE, 6) + big(118 + i * 188, 300, n, 27) + (line([(196 + i * 188, 290), (228 + i * 188, 290)], 7) if i < 3 else '') for i, n in enumerate(['front door', 'hall', 'passage', 'bed'])) + big(400, 420, 'A line means: you can walk straight', 27, TEAL) + big(400, 456, 'from this box into that one.', 27, TEAL))
def small(x, y, n, parts, w=160, h=110): return loop(x, y, w, h, parts, bg=WHITE, s=.72) + num(x - 20, y - 42, n, TEAL)
SIX = [[('b', .5, 'bat'), ('l', .5, 'closed'), ('t', .5, 'bulb')], [('b', .5, 'bat'), ('l', .5, 'open'), ('t', .5, 'bulb')], [('b', .5, 'bat'), ('t', .5, 'bulb'), ('b', .2, 'gap', {'a': 14})], [('b', .5, 'bat', {'n': 2}), ('l', .5, 'closed'), ('t', .5, 'bulb')], [('b', .5, 'bat', {'n': 2, 'flip': (1,)}), ('t', .5, 'bulb')], [('b', .5, 'bat'), ('l', .5, 'closed'), ('t', .28, 'bulb'), ('t', .74, 'bulb')]]
def four(): return ''.join([g(line([(-60, 0), (-9, 0)], 5) + line([(9, 0), (60, 0)], 5) + line([(9, -36), (9, 36)], 4) + line([(-9, -18), (-9, 18)], 11), 110, 130) + big(185, 140, 'battery', 27, INK, 'start'), line([(50, 240), (170, 240)], 5) + bulbsign(110, 240, None, 30) + big(185, 250, 'bulb', 27, INK, 'start'), sw(110, 352, 1, .6) + big(185, 360, 'open switch', 27, INK, 'start'), sw(110, 450, 0, .6) + big(185, 460, 'closed switch', 27, INK, 'start')])
save('setup.a2.0', 'The signs, and loop 1', four() + panel(410, 110, 350, 380) + loop(470, 210, 230, 180, SIX[0], bg=WHITE) + num(445, 145, 1, TEAL) + big(585, 540, 'loop 1, as an example', 26))
save('setup.a2.1', 'The six loops', ''.join(panel(16 + 258 * (i % 3), 86 + 246 * (i // 3), 250, 236) + small(64 + 258 * (i % 3), 158 + 246 * (i // 3), i + 1, p) for i, p in enumerate(SIX)))

# ---------- experiments
E1 = lambda **k: [('b', .5, 'bat', {'n': 2}), ('l', .5, 'closed', {'lab': 'switch 1', 'inside': 1}), ('t', .22, 'bulb', {'lab': 'A', 'k': 1.1}), ('t', .5, 'closed', {'lab': 'switch 2', 'inside': 1, 'k': .7}), ('t', .78, 'bulb', {'lab': 'B', 'k': 1.1}), ('r', .5, 'closed', {'lab': 'switch 3', 'inside': 1})]
save('setup.e1.0', 'The loop as a diagram', loop(130, 180, 540, 260, E1(), fs=29), 'Start at plus and go up: switch 1, A, switch 2, B, switch 3.')
save('setup.e1.1', 'Your guess', rect(110, 90, 580, 430, WHITE, 6) + big(150, 160, 'Which bulb is brighter?', 30, INK, 'start') + ''.join(rect(160 + 170 * i, 190, 36, 36, WHITE, 4) + big(210 + 170 * i, 219, s, 28, INK, 'start') for i, s in enumerate(['A', 'B', 'the same'])) + big(150, 300, 'Which switch turns off which bulb?', 30, INK, 'start') + ''.join(big(160, 356 + 52 * i, f'switch {i + 1}', 28, INK, 'start') + line([(300, 360 + 52 * i), (640, 360 + 52 * i)], 3, 'stroke="#9aa3b5"') for i in range(3)) + pencil(560, 540, -35))
def board(parts, x=130, y=250, w=540, h=220): return rect(50, 90, 700, 440, CARD, 10) + loop(x, y, w, h, parts, real=True, bg=CARD, fs=28)
R1 = lambda s1='open', la=0, lb=0, A='A', B='B': [('b', .5, 'bat', {'n': 2}), ('l', .5, s1, {'lab': 'clip 1', 'inside': 1}), ('t', .2, 'bulb', {'lab': A, 'lev': la}), ('t', .5, 'closed', {'lab': 'clip 2', 'inside': 1, 'k': .7}), ('t', .8, 'bulb', {'lab': B, 'lev': lb}), ('r', .5, 'closed', {'lab': 'clip 3', 'inside': 1})]
save('setup.e1.2', 'The loop on cardboard', board(R1()), 'Grey strips: foil. Paper clip 1 is open.')
def scale(y, s=1): return ''.join(bulb(120 + 187 * i, y, i, s) + big(120 + 187 * i, y + 44, str(i), 38, RED) + big(120 + 187 * i, y + 78, n, 25) for i, n in enumerate(['dark', 'orange wire', 'clear light', 'very bright']))
def table(x, y, heads, rows, w, h=46, w0=230):
    b = rect(x, y, w0 + w * len(heads), h * (len(rows) + 1), WHITE, 2); 
    for i, t in enumerate(heads): b += big(x + w0 + w * (i + .5), y + 32, t, 25) + line([(x + w0 + w * i, y), (x + w0 + w * i, y + h * (len(rows) + 1))], 3)
    for j, t in enumerate(rows): b += line([(x, y + h * (j + 1)), (x + w0 + w * len(heads), y + h * (j + 1))], 3) + big(x + 14, y + h * (j + 1) + 32, t, 25, INK, 'start')
    return b
save('setup.e1.3', 'Give the brightness a number', scale(205, 1) + big(615, 342, 'after the swap', 26, RED) + table(40, 355, ['bulb A', 'bulb B', '1st place', '2nd place'], ['all closed', 'only 1 open', 'only 2 open', 'only 3 open'], 132, 43, 190).replace('font-size:25px', 'font-size:22px'))
save('setup.e1.4', 'The two bulbs change places', board(R1('open', 0, 0, 'B', 'A')) + path('M285,140 C340,100 460,100 515,140', w=6, col=RED) + arrow(505, 130, 517, 143, 6, RED) + arrow(295, 130, 283, 143, 6, RED), 'Everything else stays as it was.')
save('setup.e1.5', 'Start anywhere and go round', loop(150, 170, 500, 260, [(a, b, c, {k: v for k, v in o.items() if c == 'bulb' or k == 'n'}) for a, b, c, o in E1()], fs=28) + gpath([(540, 158), (662, 158), (662, 442), (138, 442), (138, 158), (530, 158)], 10) + hand(540, 206, .85) , None)
def e2d(x, n, lev=None, s=.8, w=190, y=210): return loop(x, y, w, 170, [('b', .5, 'bat', {'n': 2, 'plus': False}), ('l', .5, 'closed')] + [('t', (j + .5) / n, 'bulb', {'lev': lev}) for j in range(n)], s=s)
save('setup.e2.0', 'Three loops, the same two batteries', e2d(50, 1) + e2d(302, 2) + e2d(556, 3, s=.78) + ''.join(big(145 + 253 * i, 450, t, 28) for i, t in enumerate(['one bulb', 'two bulbs', 'three bulbs'])))
save('setup.e2.1', 'One bulb first, then the next ones', rect(50, 90, 500, 440, CARD, 10) + loop(110, 250, 380, 220, [('b', .5, 'bat', {'n': 2}), ('l', .5, 'closed', {'lab': 'switch', 'inside': 1}), ('t', .3, 'bulb', {'lev': 3})], real=True, bg=CARD, fs=28) + holder(660, 260, 0) + holder(660, 430, 0) + arrow(600, 200, 420, 236, 7, RED) + big(660, 490, 'next ones', 27), 'The next bulb goes in where the arrow points.')
def two(out, foil, lev): return loop(0, 110, 380, 190, [('b', .5, 'bat', {'n': 2}), ('l', .5, 'closed'), ('t', .25, 'bulb', {'lev': lev}), ('t', .75, 'bulb', {'out': True})], real=True, bg=CARD) + (path('M222,104 C240,40 330,40 348,104', w=18, col=INK) + path('M222,104 C240,40 330,40 348,104', w=11, col=FOIL) if foil else '')
save('setup.e2.2', 'One bulb is out', rect(24, 90, 366, 400, CARD, 10) + rect(410, 90, 366, 400, CARD, 10) + g(two(1, 0, 0), 56, 170, .8) + g(two(1, 1, 0), 442, 170, .8) + bulb(290, 205, 0, .8) + arrow(330, 235, 330, 155, 7, RED) + arrow(674, 130, 674, 185, 7, RED) + big(132, 150, '?', 46, RED) + big(518, 150, '?', 46, RED) + big(207, 465, 'first: take one bulb out', 26) + big(593, 465, 'then: lay foil across', 26), 'With foil there must still be one bulb in the loop.')
save('setup.e2.3', 'Your diagrams and your table', rect(30, 80, 740, 470, WHITE, 6) + g(e2d(50, 1) .replace(BG, WHITE) + e2d(302, 2).replace(BG, WHITE) + e2d(556, 3, s=.78).replace(BG, WHITE), 60, -30, .85) + table(90, 355, ['how bright (0 to 3)'], ['one bulb', 'two bulbs', 'three bulbs'], 360, 44, 240))

# ---------- game, project, challenge
def gcard(x, y, n, rot=0): return g(rect(0, 0, 150, 200, WHITE, 10) + big(75, 50, f'Loop {n}', 30, TEAL) + ''.join(line([(20, 80 + 24 * i), (130 - 30 * (i == 3), 80 + 24 * i)], 4, 'stroke="#b9c3d3"') for i in range(4)), x, y, 1, rot)
save('setup.g1.0', '', ''.join(gcard(240 + 6 * i, 150 + 4 * i, 1, (i - 3) * 1.5) for i in range(7)) + scissors(570, 270) + big(330, 440, '12 cards, cut out', 29), None)
save('setup.g1.1', '', gcard(80, 150, 3, -4) + sheet(320, 110, 420, 380) + loop(400, 200, 260, 180, [('b', .5, 'bat'), ('r', .4, 'open'), ('t', .5, 'bulb')], bg=WHITE) + hand(420, 380, 1))
save('setup.g1.2', '', ''.join(gcard(40 + 165 * i, 130, n) for i, n in enumerate([1, 4, 9])) + gcard(590, 130, 7, 3) + big(280, 400, 'cards you have won', 29, TEAL) + big(665, 400, 'tricky', 29, RED))
def remote(x, y): return rect(x, y, 150, 300, '#4a5266', 18) + rect(x + 20, y + 60, 110, 170, '#2b3040', 6) + aa(x + 48, y + 146, .95, -90) + aa(x + 101, y + 146, .95, 90) + rect(x + 30, y + 60, 90, 9, GREY, 2)
def clock(x, y): return circ(x, y, 120, '#f3efe2') + rect(x - 62, y - 30, 124, 110, '#4a5266', 8) + aa(x, y + 54, .7) + circ(x, y, 16, GREY) + rect(x - 14, y - 108, 28, 14, INK, 5)
save('setup.p1.0', 'Three things with AA batteries', g(torch(0, 0), 40, 118, .62) + clock(560, 230) + remote(130, 282) + big(190, 256, 'torch', 26) + big(590, 385, 'clock, from behind', 26) + big(305, 440, 'TV remote', 26, INK, 'start'))
save('setup.p1.1', 'One page of the book', rect(90, 90, 620, 430, WHITE, 6) + line([(140, 90), (140, 520)], 3, 'stroke="#e58a8a"') + big(425, 140, 'Torch', 34) + loop(260, 262, 340, 150, [('b', .5, 'bat', {'n': 2}), ('l', .5, 'closed', {'lab': 'switch', 'inside': 1}), ('t', .5, 'bulb', {'lab': 'bulb'})], bg=WHITE, fs=27) + big(425, 495, '2 × 1.5 = 3 volts', 30))
save('setup.p1.2', '', g(torch(0, 0, 3), 70, 90, .9) + g(torch(0, 0, 0, True), 70, 350, .9) + big(680, 165, 'light', 30, TEAL) + big(680, 432, '?', 54, RED) + big(310, 260, 'both face forward', 27) + big(310, 520, 'the second one faces backward', 27, RED))
save('setup.p1.3', '', path('M110,160 L400,190 L690,160 V470 L400,500 L110,470Z', WHITE) + line([(400, 190), (400, 500)], 4) + loop(160, 270, 190, 130, [('b', .5, 'bat', {'n': 2, 'plus': False}), ('t', .5, 'bulb')], bg=WHITE, s=.8) + loop(450, 270, 190, 130, [('b', .5, 'bat', {'plus': False}), ('t', .5, 'box', {'name': 'clock'})], bg=WHITE, s=.85) + big(400, 110, 'Which thing is which?', 32))
save('setup.ch1.0', 'How would you join them?', panel(60, 100, 680, 400) + g(bsign(0, 0, .8), 220, 200) + line([(480, 200), (640, 200)], 5) + bulbsign(560, 200) + sw(220, 390, 1, .9) + sw(560, 390, 1, .9) + big(390, 320, '?', 90, RED) + big(220, 270, 'battery', 26) + big(560, 270, 'bulb', 26) + big(220, 440, 'switch 1', 26) + big(560, 440, 'switch 2', 26))
save('setup.ch1.1', 'Four tests', table(90, 140, ['what the bulb does'], ['both open', 'only 1 closed', 'only 2 closed', 'both closed'], 340, 70, 280))
def peg(x, y, op): 
    a = 9 if op else 0
    return g(g(rect(-130, -24, 260, 20, '#d9a860', 6) + rect(70, -6, 58, 9, FOIL, 2), 0, 0, 1, -a) + g(rect(-130, 4, 260, 20, '#d9a860', 6) + rect(70, -2, 58, 9, FOIL, 2), 0, 0, 1, a) + circ(0, 0, 15, GREY), x, y)
save('setup.ch1.2', 'Other ways to open and close a gap', peg(200, 190, 1) + peg(200, 370, 0) + big(200, 270, 'peg held open: a gap', 26) + big(200, 430, 'peg closed: foil on foil', 26) + rect(480, 300, 230, 150, CARD, 4) + line([(480, 300), (690, 180)], 16, f'stroke="#c9a765"') + line([(640, 296), (712, 296)], 12, f'stroke="{FOIL}"') + line([(625, 232), (694, 192)], 9, f'stroke="{FOIL}"') + big(595, 500, 'foil on the lid and the edge', 26))

# ---------- things needed
def lay(items, title=''): return rect(20, 20, 760, 560, '#ecd6a8', 16) + ''.join(items)
def foil(x, y, n=6, w=120): return ''.join(strip(x, y + 20 * i, w) for i in range(n))
def lab(x, y, s): return big(x, y, s, 25)
def need(key, its): save(key, '', lay([b + lab(x, y, t) for b, x, y, t in its]))
E_ = lambda nb, nh: [(aa(130, 90, .9) + aa(130, 145, .9), 130, 200, '2 AA batteries'), (''.join(bulb(300 + 64 * i, 160, 0, .8) for i in range(nb)), 364, 200, f'{nb} small bulbs'), (''.join(holder(525 + 92 * i, 140, 0, True, .9) for i in range(nh)), 525 + 46 * (nh - 1), 200, f'{nh} bulb holders'), (foil(70, 260), 130, 410, '6 foil strips')]
need('flow.e1', E_(3, 2) + [(rect(240, 290, 170, 74, '#33415c', 8) + rect(252, 302, 146, 50, '#59627a', 4), 325, 410, 'battery holder'), (''.join(clip(500, 300 + 36 * i) for i in range(3)), 500, 410, '3 paper clips'), (rect(610, 260, 130, 105, '#c9a765', 3), 675, 410, 'cardboard'), (tape(85, 480), 90, 556, 'tape'), (rect(155, 466, 82, 28, '#3b3f55', 6) + rect(230, 462, 44, 36, RED, 6), 215, 556, 'marker'), (sheet(315, 440, 90, 84), 360, 556, 'paper'), (pencil(440, 480), 505, 556, 'pencil'), (ruler(590, 462, 150), 665, 556, 'ruler')])
need('flow.e2', [*E_(3, 2)[:2], (''.join(holder(500 + 88 * i, 140, 0, True, .8) for i in range(3)), 588, 200, '3 bulb holders'), (foil(70, 260), 130, 410, '6 foil strips'), (rect(240, 290, 170, 74, '#33415c', 8) + rect(252, 302, 146, 50, '#59627a', 4), 325, 410, 'battery holder'), (clip(530, 335, 0, 1.3), 530, 410, '1 paper clip'), (tape(670, 320), 670, 410, 'tape'), (sheet(200, 440, 90, 84), 245, 556, 'paper'), (pencil(440, 480), 505, 556, 'pencil')])
need('flow.ch1', [(aa(130, 90, .9) + aa(130, 145, .9), 130, 200, '2 AA batteries'), (bulb(330, 160, 0, .9), 330, 200, '1 small bulb'), (holder(510, 140, 0, True), 510, 200, 'holder'), (rect(600, 90, 150, 70, '#33415c', 8) + rect(612, 102, 126, 46, '#59627a', 4), 675, 200, 'battery holder'), (foil(50, 250, 7, 170) + strip(50, 390, 170), 135, 440, '8 foil strips'), (clip(330, 300) + clip(330, 350), 330, 440, '2 paper clips'), (g(peg(0, 0, 0) + peg(0, 70, 0), 510, 300, .55).replace(FOIL, '#d9a860'), 510, 440, '2 clothes pegs'), (rect(620, 270, 130, 110, '#c9a765', 3), 685, 440, 'cardboard'), (tape(150, 500), 260, 510, 'tape'), (sheet(380, 462, 70, 84), 490, 510, 'paper'), (pencil(560, 500, 0, .8), 720, 510, 'pencil')])
need('flow.a1', [(sheet(80, 100, 180, 240, -3) + sheet(150, 120, 180, 240, 4), 220, 410, '2 sheets of paper'), (pencil(440, 170, 0, 1.3), 525, 240, 'a pencil'), (ruler(430, 300, 260), 560, 410, 'a ruler'), (''.join(pencil(320, 455 + 24 * i, 0, 1, c) for i, c in enumerate([RED, BLUE, GREEN])), 600, 490, 'coloured pencils')])
need('flow.a2', [(sheet(80, 130, 180, 240, -3) + sheet(150, 150, 180, 240, 4), 220, 450, '2 sheets of paper'), (pencil(440, 200, 0, 1.3), 525, 270, 'a pencil'), (ruler(430, 360, 260), 560, 450, 'a ruler')])
need('flow.a3', [(f'<ellipse cx="400" cy="230" rx="230" ry="110" fill="none" stroke="{INK}" stroke-width="20"/><ellipse cx="400" cy="230" rx="230" ry="110" fill="none" stroke="#d9a860" stroke-width="12"/>', 400, 240, 'about 3 metres of soft rope'), (''.join(person(200 + 200 * i, 450, c, '') for i, c in enumerate(['#4f8fd0', '#5fae6e', '#d98d3a'])), 400, 530, '3 or 4 people, seen from above')])
need('flow.p1', [(g(torch(0, 0), 50, 90, .5), 170, 230, 'a torch'), (g(clock(0, 0), 460, 130, .7), 460, 250, 'a clock'), (g(remote(0, 0), 620, 60, .55), 660, 260, 'a TV remote'), (sheet(70, 320, 120, 150) + line([(130, 320), (130, 470)], 3), 130, 520, 'folded paper'), (pencil(300, 400, 0, 1.2), 380, 520, 'a pencil'), (ruler(540, 380, 200), 640, 520, 'a ruler')])

# ---------- look around you
save('spot.0', '', rect(170, 40, 460, 520, '#4a5266', 40) + rect(220, 120, 360, 360, '#2b3040', 10) + aa(312, 300, 1.9, -90) + aa(488, 300, 1.9, 90) + rect(262, 128, 276, 18, GREY, 3) + rect(262, 452, 100, 14, GREY, 3) + rect(438, 452, 100, 14, GREY, 3) + big(400, 100, 'this strip joins them', 27, WHITE))
save('spot.2', 'A page in a science book', rect(60, 90, 680, 440, WHITE, 6) + line([(400, 90), (400, 530)], 3) + loop(120, 250, 220, 180, [('b', .5, 'bat', {'n': 1}), ('t', .5, 'bulb', {'lev': 1})], real=True, bg=WHITE) + loop(460, 250, 220, 180, [('b', .5, 'bat'), ('t', .5, 'bulb')], bg=WHITE) + big(230, 505, 'picture', 26) + big(570, 505, 'diagram', 26))
def street():
    R = random.Random(4); b = rect(40, 90, 720, 430, '#e6f1dc', 8)
    for x in (230, 470): b += line([(x, 92), (x, 518)], 30, f'stroke="{WHITE}"')
    for y in (230, 380): b += line([(42, y), (758, y)], 30, f'stroke="{WHITE}"')
    for x0, x1 in ((60, 205), (255, 445), (495, 740)):
        for y0, y1 in ((108, 205), (255, 355), (405, 502)): b += rect(x0, y0, x1 - x0, y1 - y0, '#f3dcb3', 4)
    return b + big(350, 165, 'school', 27) + big(615, 315, 'market', 27) + rect(60, 405, 145, 97, '#a9d8a0', 4) + big(132, 462, 'park', 27)
save('spot.4', 'A toy car, seen from underneath', ''.join(rect(x, y, 70, 110, '#2b3040', 14) for x in (80, 650) for y in (130, 370)) + rect(140, 100, 520, 410, '#e8593b', 50) + rect(175, 235, 450, 130, '#2b3040', 12) + ''.join(aa(262 + 137 * i, 300, .9) for i in range(3)) + big(400, 210, 'battery box, lid open', 27, WHITE), 'Three batteries in a row, plus end to minus end.')
save('spot.5', 'A map of a few streets', street(), 'No trees, no cars, no colours of the houses.')

# ---------- flashcards that no card picture shows
save('term.1', 'A wire', path('M60,330 C160,200 240,420 340,300 C400,230 470,260 520,300', w=46, col=INK) + path('M60,330 C160,200 240,420 340,300 C400,230 470,260 520,300', w=36, col=RED) + line([(524, 303), (720, 400)], 14, 'stroke="#c9772e"') + big(250, 180, 'plastic around it', 28) + line([(250, 195), (210, 285)], 3) + big(600, 470, 'metal inside', 28) + line([(610, 440), (630, 370)], 3))
save('term.8', 'Inside a torch bulb', circ(400, 290, 190, '#fff3b8') + line([(330, 440), (330, 270)], 9) + line([(470, 440), (470, 270)], 9) + path('M330,272 ' + 'q11,-56 23,0 ' * 6, w=7, col='#ff7a1a') + big(400, 180, 'filament', 30) + line([(400, 192), (400, 232)], 3) + big(400, 400, 'stiff wires', 26) + rect(300, 440, 200, 70, GREY, 6), 'The real one is thinner than a hair.')
save('term.9', 'A paper clip as a switch', ''.join(rect(x, 290, 130, 18, FOIL, 2) for x in (40, 230, 440, 630)) + clip(200, 292, -35, 1.35) + clip(600, 306, 0, 1.45) + big(200, 400, 'open: a gap', 29, RED) + big(600, 400, 'closed: a path', 29, TEAL) + big(400, 470, 'grey strips: foil', 26))
save('term.10', 'An LED', path('M310,330 V210 a90,90 0 0 1 180,0 V330Z', '#ff8f8f') + rect(294, 326, 212, 26, '#ff6f6f', 4) + line([(360, 352), (360, 510)], 9, f'stroke="{GREY}"') + line([(440, 352), (440, 450)], 9, f'stroke="{GREY}"') + big(335, 490, 'longer leg: plus side', 27, INK, 'end') + big(465, 440, 'shorter leg: minus side', 27, INK, 'start'))
save('term.12', 'The same for topology', circ(150, 290, 90, 'none').replace('fill="none"', f'fill="none" style="stroke:{RED};stroke-width:12"') + f'<rect x="320" y="210" width="160" height="160" rx="10" fill="none" stroke="{RED}" stroke-width="12"/>' + f'<polygon points="650,200 740,370 560,370" fill="none" stroke="{RED}" stroke-width="12" stroke-linejoin="round"/>', 'One rubber band in three shapes. It\'s still one closed loop.')
save('term.17', 'Charge picks up paper', rect(180, 150, 440, 60, BLUE, 10) + ''.join(rect(190 + 21 * i, 208, 9, 60, BLUE, 2) for i in range(20)) + ''.join(g(rect(-13, -8, 26, 16, WHITE, 1), x, y, 1, r) for x, y, r in [(230, 282, 20), (290, 285, 60), (360, 280, 5), (430, 284, 40), (520, 281, 80), (580, 286, 15), (310, 390, 30), (450, 370, 10), (540, 410, 70)]) + arrow(310, 370, 310, 320, 5, RED) + arrow(450, 350, 450, 310, 5, RED) + rect(0, 470, 800, 130, CARD, 0) + big(400, 120, 'a comb rubbed on dry hair', 28), 'Small bits of paper jump up to the comb.')
save('term.19', 'An ammeter', rect(240, 110, 320, 330, WHITE, 20) + path('M290,330 A110,110 0 0 1 510,330', w=6) + ''.join(line([(round(400 + 110 * math.cos(a)), round(330 - 110 * math.sin(a))), (round(400 + 92 * math.cos(a)), round(330 - 92 * math.sin(a)))], 4) for a in [math.pi * i / 4 for i in range(5)]) + line([(400, 330), (400, 234)], 6, f'stroke="{RED}"') + dot(400, 330, 11) + big(290, 372, '0', 27) + big(510, 372, '0.5', 27) + big(400, 196, '0.25', 29) + big(400, 412, 'amperes', 27), 'A small torch bulb gets about 0.25 ampere.')
save('term.27', 'Ions in salt water', path('M230,140 h340 l-34,360 h-272z', '#d6ecfa') + ''.join(ch(x, y, s, 26).replace('font-size:54', 'font-size:38').replace(f'y="{y + 18}"', f'y="{y + 12}"') for x, y, s in [(320, 220, '+'), (420, 250, '−'), (490, 200, '+'), (340, 330, '−'), (450, 350, '+'), (380, 430, '−')]) + big(150, 250, 'plus ions', 27) + big(660, 250, 'minus ions', 27), 'They are atoms with a charge, and they can move.')
def mag():
    b = ''
    for k in (1, 2, 3):
        for s in (1, -1): b += f'<path d="M{520},{290 - s * 10} C{560 + 50 * k},{290 - s * 70 * k} {240 - 50 * k},{290 - s * 70 * k} 280,{290 - s * 10}" fill="none" stroke="{VIOLET}" stroke-width="5" stroke-dasharray="10 8"/>'
    return b + rect(280, 260, 120, 60, RED, 4) + rect(400, 260, 120, 60, BLUE, 4) + big(340, 303, 'N', 36, WHITE) + big(460, 303, 'S', 36, WHITE)
save('term.29', 'The field around a magnet', mag(), 'Bits of iron lie down along lines like these.')
save('term.30', 'Energy goes from the battery to the bulb', loop(200, 220, 400, 210, [('b', .5, 'bat', {'lab': 'battery'}), ('t', .5, 'bulb', {'lev': 3})], s=1.15, fs=28) + arrow(460, 190, 540, 140, 8, '#e8a317') + big(560, 145, 'light', 28, INK, 'start') + arrow(340, 190, 260, 140, 8, RED) + big(240, 145, 'heat', 28, INK, 'end'))
save('term.31', 'No battery, and still a current', f'<ellipse cx="400" cy="270" rx="190" ry="80" fill="none" stroke="{INK}" stroke-width="44"/><ellipse cx="400" cy="270" rx="190" ry="80" fill="none" stroke="#9aa6bd" stroke-width="34"/>' + arrow(330, 196, 470, 194, 7, BLUE) + arrow(470, 345, 330, 346, 7, BLUE) + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dcebf7"/>' for x, y, r in [(170, 420, 44), (250, 440, 54), (350, 430, 48), (450, 442, 54), (550, 430, 48), (630, 420, 42)]) + big(400, 510, 'a ring cooled until it\'s very, very cold', 27), 'The current goes round and round in the ring.')
save('term.33', 'A chip on a fingertip', g(path('M-110,400 V60 C-110,-60 110,-60 110,60 V400Z', '#b9784f') + path('M-66,40 C-66,-30 66,-30 66,40 V90 H-66Z', '#e3b394'), 400, 220, 1) .replace('#e3b394', '#b9784f') + rect(340, 210, 120, 120, '#2b3040', 6) + ''.join(line([(352 + 24 * i, 210), (352 + 24 * i, 196)], 5, f'stroke="{GREY}"') + line([(352 + 24 * i, 330), (352 + 24 * i, 344)], 5, f'stroke="{GREY}"') for i in range(5)) + rect(366, 236, 68, 68, '#59627a', 3) + big(610, 260, 'billions of', 28) + big(610, 296, 'tiny parts', 28))
def atom():
    R = random.Random(7); b = ''
    for _ in range(420):
        d = abs(R.gauss(0, 88)) + 30; a = R.uniform(0, math.tau)
        if d < 215: b += dot(round(400 + d * math.cos(a), 1), round(290 + d * .95 * math.sin(a), 1), 3, '#4aa3ff')
    return b + circ(400, 290, 34, WHITE) + ''.join(circ(400 + x, 290 + y, 13, '#f2a08f') + big(400 + x, 298 + y, '+', 23) for x, y in [(-12, -12), (13, -8), (0, 13)]) 
save('term.34', 'Protons are in the middle of an atom', atom() + big(700, 200, 'protons', 28) + line([(650, 205), (425, 280)], 3) + big(110, 470, 'cloud of', 27) + big(110, 503, 'electrons', 27) + line([(170, 455), (262, 380)], 3), 'The middle is drawn far too big here.')
