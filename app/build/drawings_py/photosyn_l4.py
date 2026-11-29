"""Code-drawn diagrams for sci.plants.photosynthesis.L4: python3 app/build/drawings_py/photosyn_l4.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, swatch, INK
GREEN = '#4fa84a'; DG = '#2f7d3a'; WATER = '#8fd3f4'; SUN = '#ffd23f'; ORANGE = '#f28c28'

def path(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def lf(cx, cy, w, h, rot=0, f=GREEN):
    b = path(f'M{-w},0 Q0,{-h * 1.6} {w},0 Q0,{h * 1.6} {-w},0 Z', f) + f'<line class="o" x1="{-w}" y1="0" x2="{w}" y2="0" style="stroke-width:3"/>'
    b += ''.join(f'<line x1="{x}" y1="0" x2="{x + 25}" y2="{-h * .8 * (1 - abs(x) / w)}" stroke="{INK}" stroke-width="2"/><line x1="{x}" y1="0" x2="{x + 25}" y2="{h * .8 * (1 - abs(x) / w)}" stroke="{INK}" stroke-width="2"/>' for x in range(int(-w * .7), int(w * .6), 40))
    return g(b, cx, cy, 1, rot)
def beam(x1, y1, x2, y2, wd=40): 
    a = math.atan2(y2 - y1, x2 - x1); nx, ny = -math.sin(a) * wd / 2, math.cos(a) * wd / 2
    return f'<polygon points="{x1 - nx / 3},{y1 - ny / 3} {x1 + nx / 3},{y1 + ny / 3} {x2 + nx},{y2 + ny} {x2 - nx},{y2 - ny}" fill="{SUN}" opacity=".55"/>'
def sun(cx, cy, r=34):
    return ''.join(f'<line class="o" x1="{cx + (r + 8) * math.cos(a)}" y1="{cy + (r + 8) * math.sin(a)}" x2="{cx + (r + 22) * math.cos(a)}" y2="{cy + (r + 22) * math.sin(a)}"/>' for a in [k * math.pi / 4 for k in range(8)]) + circ(cx, cy, r, SUN)
def chloro(cx, cy, s=1, rot=0):
    b = el(0, 0, 30, 16, GREEN) + ''.join(el(x, 0, 4, 9, DG) for x in (-14, -5, 4, 13))
    return g(b, cx, cy, s, rot)
def mito(cx, cy, s=1, rot=0):
    return g(el(0, 0, 26, 13, ORANGE) + f'<path d="M-16,0 q5,-8 10,0 q5,8 10,0 q5,-8 10,0" fill="none" stroke="{INK}" stroke-width="2.5"/>', cx, cy, s, rot)
def plant_cell(cx, cy, w, h, nch=14, nmit=3):
    b = f'<rect class="o" x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="22" fill="#d6efc2" style="stroke-width:7;stroke:{DG}"/>'
    b += el(cx - w * .12, cy + h * .1, w * .22, h * .2, '#cfe9fb') + circ(cx + w * .26, cy - h * .2, h * .12, '#b58ad6')
    pos = [(-.38, -.3), (-.2, -.34), (.05, -.36), (-.4, 0), (.38, .05), (.35, .3), (.1, .34), (-.1, .34), (-.36, .3), (.02, -.12), (.3, -.02), (-.33, -.15), (.18, .18), (-.05, .08)]
    for i in range(nch): b += chloro(cx + pos[i][0] * w, cy + pos[i][1] * h, .55 if w < 400 else .8, (i * 37) % 60 - 30)
    for i in range(nmit): b += mito(cx + (-.42 + i * .22) * w, cy + (.4 if i % 2 else -.42) * h * .85, .6, 20 * i)
    return b
def stoma(cx, cy, open_=True, s=1):
    gap = 18 if open_ else 2
    b = el(cx, cy - gap / 2 * s - 14 * s, 14 * s, 38 * s, '#7fcf7a', 0)[:0]
    b = f'<path class="o" d="M{cx - 40 * s},{cy} Q{cx - 40 * s - 10},{cy - 40 * s - gap * s / 2} {cx},{cy - 34 * s - gap * s / 2} Q{cx - 8 * s},{cy - gap * s / 2} {cx - 40 * s},{cy} Z" fill="#7fcf7a" transform="rotate(90 {cx} {cy})"/>'
    return ''
def stomaxy(cx, cy, open_=True, s=1):
    gap = 20 if open_ else 1
    cell = lambda sg: f'<path class="o" d="M{cx - 46 * s},{cy + sg * gap * s / 2} Q{cx},{cy + sg * (gap * s / 2 + 36 * s)} {cx + 46 * s},{cy + sg * gap * s / 2} Q{cx},{cy + sg * (gap * s / 2 + 8 * s)} {cx - 46 * s},{cy + sg * gap * s / 2} Z" fill="#7fcf7a"/>'
    return cell(-1) + cell(1) + (f'<ellipse cx="{cx}" cy="{cy}" rx="{36 * s}" ry="{gap * s / 2 - 2}" fill="{INK}" opacity=".7"/>' if open_ else '')
def fish(cx, cy, s=1, f='#e8873b', flip=1):
    b = el(0, 0, 55, 28, f) + poly([(-48, 0), (-86, -24), (-86, 24)], f) + circ(30, -6, 5, '#fff') + dot(31, -6, 2.5) + path('M16,-22 Q10,0 16,22', 'none', 3)
    return g(b, cx, cy, s * flip, 0) if flip == 1 else g(b, cx, cy, s).replace('scale(', 'scale(-')
def glass(x, y, w, h, fill, level=.8, bubbles=0, rim=None):
    b = f'<path d="M{x},{y + h * (1 - level)} L{x + w},{y + h * (1 - level)} L{x + w - 10},{y + h} L{x + 10},{y + h} Z" fill="{fill}" opacity=".9"/>'
    b += f'<path class="o n" d="M{x},{y} L{x + 10},{y + h} L{x + w - 10},{y + h} L{x + w},{y}"/>'
    b += ''.join(f'<circle cx="{x + 25 + (i * 31) % (w - 50)}" cy="{y + h - 25 - (i * 47) % int(h * .7)}" r="{4 + i % 3 * 2}" fill="#fff" stroke="{INK}" stroke-width="2"/>' for i in range(bubbles))
    return b
def axes(x0=110, y0=470, x1=730, y1=90): return line([(x0, y1), (x0, y0), (x1, y0)], 5)
def ylab(s, x=55, y=280): return f'<text class="s" transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>'
def hexring(cx, cy, r):
    b = ''; pts = [(cx + r * math.cos(math.radians(-90 + 60 * k)), cy + r * math.sin(math.radians(-90 + 60 * k))) for k in range(6)]
    bonds = ''.join(f'<line class="o" x1="{pts[k][0]}" y1="{pts[k][1]}" x2="{pts[(k + 1) % 6][0]}" y2="{pts[(k + 1) % 6][1]}"/>' for k in range(6))
    atoms = ''; sub = ''
    for k, (x, y) in enumerate(pts):
        a = math.radians(-90 + 60 * k); ox, oy = x + 48 * math.cos(a), y + 48 * math.sin(a)
        if k == 0: atoms += circ(x, y, 18, '#e0443b'); continue
        atoms += circ(x, y, 18, '#2a2a33')
        if k in (1, 2, 3, 4):
            sub += f'<line class="o" x1="{x}" y1="{y}" x2="{ox}" y2="{oy}"/>' + f'<line class="o" x1="{ox}" y1="{oy}" x2="{ox + 28 * math.cos(a + .7)}" y2="{oy + 28 * math.sin(a + .7)}"/>'
            atoms += circ(ox, oy, 15, '#e0443b') + circ(ox + 28 * math.cos(a + .7), oy + 28 * math.sin(a + .7), 10, '#fff')
            hx, hy = x + 34 * math.cos(a - .8), y + 34 * math.sin(a - .8); sub += f'<line class="o" x1="{x}" y1="{y}" x2="{hx}" y2="{hy}"/>'; atoms += circ(hx, hy, 10, '#fff')
        else:  # k == 5: CH2OH outside the ring + one H
            hx, hy = x + 34 * math.cos(a + .9), y + 34 * math.sin(a + .9); sub += f'<line class="o" x1="{x}" y1="{y}" x2="{hx}" y2="{hy}"/>'; atoms += circ(hx, hy, 10, '#fff')
            cx2, cy2 = x + 62 * math.cos(a - .15), y + 62 * math.sin(a - .15); sub += f'<line class="o" x1="{x}" y1="{y}" x2="{cx2}" y2="{cy2}"/>'
            atoms += circ(cx2, cy2, 18, '#2a2a33')
            for da in (-1.3, -.2, .9): 
                hx, hy = cx2 + 30 * math.cos(a + da + 1.2), cy2 + 30 * math.sin(a + da + 1.2)
            sub += f'<line class="o" x1="{cx2}" y1="{cy2}" x2="{cx2 - 20}" y2="{cy2 - 52}"/>' + f'<line class="o" x1="{cx2 - 20}" y1="{cy2 - 52}" x2="{cx2 - 4}" y2="{cy2 - 82}"/>'
            atoms += circ(cx2 - 20, cy2 - 52, 15, '#e0443b') + circ(cx2 - 4, cy2 - 82, 10, '#fff')
            for hx, hy in ((cx2 + 36, cy2 - 18), (cx2 + 32, cy2 + 24)): sub += f'<line class="o" x1="{cx2}" y1="{cy2}" x2="{hx}" y2="{hy}"/>'; atoms += circ(hx, hy, 10, '#fff')
    return bonds + sub + atoms
def person(cx, cy, s=1, f='#f4c9a0'):
    return g(circ(0, -52, 16, f) + path('M-20,40 L-16,-30 L16,-30 L20,40 Z', '#5a8fd6') + f'<line class="o" x1="-18" y1="-20" x2="-34" y2="14"/><line class="o" x1="18" y1="-20" x2="34" y2="14"/>', cx, cy, s)
def tree(cx, cy, s=1): return g(f'<rect class="o" x="-8" y="0" width="16" height="50" fill="#8b5a2b"/>' + circ(0, -20, 38, GREEN) + circ(-26, 2, 28, GREEN) + circ(26, 2, 28, GREEN), cx, cy, s)
def cycle(nodes, labels):
    ang = [-90, 0, 90, 180] if len(nodes) == 4 else [-90 + 72 * k for k in range(len(nodes))]; b = ''
    for (n, lab, a) in zip(nodes, labels, ang):
        x, y = 400 + 230 * math.cos(math.radians(a)), 300 + 190 * math.sin(math.radians(a)); b += n(x, y) + text(x, y + 78, lab, 's')
    for k in range(len(nodes)):
        a1, a2 = math.radians(ang[k] + 18), math.radians(ang[k] + (360 / len(nodes)) - 18)
        b += curve(f'M{400 + 230 * math.cos(a1)},{300 + 190 * math.sin(a1)} A230,190 0 0 1 {400 + 230 * math.cos(a2)},{300 + 190 * math.sin(a2)}')
    return b

out = {}
# term.0 leaf with inputs and outputs
out['term.0'] = wrap(lf(400, 290, 190, 62, -8) + sun(110, 90) + beam(150, 110, 320, 250) + text(110, 165, 'Light', 's')
    + arrow(120, 330, 240, 300) + text(110, 380, 'Carbon dioxide', 's') + arrow(400, 560, 400, 380) + text(400, 585, 'Water (from the roots)', 's')
    + arrow(540, 270, 690, 180) + text(690, 150, 'Oxygen', 's') + arrow(560, 320, 700, 360) + text(710, 400, 'Sugar', 's') + text(400, 40, 'What goes in, what comes out', 't'))
# term.2 plant cell as a room
out['term.2'] = wrap(plant_cell(400, 300, 560, 380, 14, 0) + text(400, 40, 'A plant cell: a room with many green ovals', 't') + text(400, 535, 'Chloroplasts', 't') + line([(400, 505), (330, 400)], 3))
# term.3 few chloroplasts, many mitochondria
out['term.3'] = wrap(plant_cell(400, 290, 560, 380, 3, 3) + ''.join(mito(150 + (i * 61) % 500, 150 + (i * 47) % 280, .8, (i * 40) % 90) for i in range(8))
    + swatch(250, 520, GREEN, 'Chloroplast: makes sugar') + swatch(250, 560, ORANGE, 'Mitochondrion: uses sugar') + text(400, 40, 'Few chloroplasts, many mitochondria', 't'))
# term.4 red and blue light
out['term.4'] = wrap(lf(400, 380, 220, 60, 0) + beam(160, 60, 330, 330, 60) + arrow(250, 90, 330, 300) + arrow(320, 80, 380, 300) + line([(250, 90), (330, 300)], 7, 'stroke="#e0443b"') + line([(320, 80), (380, 300)], 7, 'stroke="#2f6fb5"')
    + line([(470, 300), (620, 120)], 8, 'stroke="#3cb24a"') + arrow(590, 150, 625, 110) + text(230, 60, 'Red light', 's') + text(420, 60, 'Blue light', 's') + text(660, 90, 'Green light', 's') + text(660, 120, 'bounces back', 's')
    + text(400, 540, 'The leaf uses red and blue. It sends green back, so we see green.', 's'))
# term.5 zoom on leaf underside stomata
out['term.5'] = wrap(lf(140, 500, 120, 42, 20) + '<circle class="o" cx="560" cy="250" r="190" fill="#bfe3a0"/>' + ''.join(stomaxy(x, y, True, .8) for x, y in ((500, 190), (630, 260), (520, 330), (610, 140))) + ''.join(circ(x, y, 6, '#8cc66e') for x, y in ((440, 270), (680, 170), (690, 330), (560, 240)))
    + line([(200, 470), (410, 330)], 2.5, 'stroke-dasharray="6 6"') + text(560, 490, 'Stomata: tiny mouths under the leaf', 't') + text(560, 530, 'Each has two bean-shaped guard cells', 's'))
# term.6 open and closed
out['term.6'] = wrap(stomaxy(210, 280, True, 1.8) + stomaxy(590, 280, False, 1.8) + text(210, 450, 'Open', 't') + text(590, 450, 'Closed', 't') + text(210, 490, 'air goes in and out', 's') + text(590, 490, 'water stays in', 's'))
# term.8 fish gills
out['term.8'] = wrap('<rect width="800" height="600" fill="#cfeefb"/>' + fish(430, 300, 2.2) + ''.join(arrow(80 + 0, 250 + i * 50, 250, 270 + i * 25) for i in range(3))
    + ''.join(circ(110 + (i * 53) % 160, 215 + (i * 37) % 150, 7, '#ffffff') for i in range(7)) + text(190, 150, 'Oxygen dots in the water', 's') + text(400, 530, 'Gills pass oxygen from water into the fish', 't'))
# term.9 two glasses cabbage water
out['term.9'] = wrap(glass(120, 160, 180, 260, '#7b6cc4') + glass(500, 160, 180, 260, '#d77bc4', .8, 8) + '<line class="o" x1="640" y1="110" x2="610" y2="380" style="stroke-width:6"/>'
    + text(210, 470, 'Blue-purple', 't') + text(590, 470, 'Pink-purple', 't') + text(590, 505, 'after blowing bubbles in', 's') + text(400, 70, 'Cabbage water shows carbon dioxide', 't'))
# term.10 glucose
out['term.10'] = wrap(hexring(400, 300, 105) + swatch(110, 560, '#2a2a33', 'Carbon (6)') + swatch(330, 560, '#e0443b', 'Oxygen (6)') + swatch(560, 560, '#ffffff', 'Hydrogen (12)') + text(400, 50, 'Glucose: a ring of atoms', 't'))
# term.11 water barrel
planks = ''.join(f'<rect class="o" x="{240 + i * 64}" y="{[170, 150, 230, 160, 150][i]}" width="64" height="{420 - [170, 150, 230, 160, 150][i]}" fill="#c0763a"/>' for i in range(5))
out['term.11'] = wrap('<rect x="240" y="235" width="320" height="185" fill="#8fd3f4"/>' + planks + ''.join(f'<rect x="236" y="{y}" width="328" height="12" rx="6" class="o" fill="#6b6b78"/>' for y in (260, 380))
    + path('M430,232 q40,-4 55,30 q10,60 20,150', 'none').replace('class="o"', 'class="o" stroke="#8fd3f4" style="stroke:#5ab8e8;stroke-width:12"') + text(400, 80, 'The shortest plank decides how much the barrel holds', 't')
    + text(400, 500, 'Light, carbon dioxide or warmth: whichever is shortest limits the plant', 's'))
# term.12 compensation point graph
out['term.12'] = wrap(axes() + curve('M110 440 C300 440 360 300 420 280 S650 150 720 140').replace('marker-end="url(#a)"', '') + line([(110, 280), (730, 280)], 2.5, 'stroke-dasharray="8 8"') + circ(420, 280, 12, '#d7372b') + sun(420, 200, 20)
    + ylab('Sugar made minus sugar used') + text(420, 515, 'More light →', 't') + text(420, 330, 'making = using', 's') + text(250, 265, 'using more', 's') + text(560, 265, 'making more', 's'))
# term.14 battery charged by sun
out['term.14'] = wrap(sun(130, 100) + beam(165, 120, 300, 260, 60) + f'<rect class="o" x="220" y="260" width="140" height="190" rx="14" fill="#9ad66a"/><rect class="o" x="265" y="236" width="50" height="26" fill="#6b6b78"/>' + ''.join(f'<rect x="240" y="{300 + i * 48}" width="100" height="32" rx="6" fill="#4fa84a" stroke="{INK}" stroke-width="3"/>' for i in range(3))
    + line([(360, 380), (450, 380), (450, 320)], 6) + f'<rect class="o" x="410" y="230" width="270" height="140" rx="16" fill="#f4e3c0"/>' + text(545, 285, 'Sugar-building', 's') + text(545, 318, 'machine', 's')
    + arrow(545, 372, 545, 450) + hexring(545, 520, 0.01)[:0] + text(545, 490, 'Sugar', 't') + text(290, 490, 'Battery charged by sunlight', 's'))
# term.17 pond algae bloom
out['term.17'] = wrap('<rect y="150" width="800" height="450" fill="#5da83f"/><rect y="150" width="800" height="14" fill="#3f7d35"/>' + ''.join(fish(150 + i * 170, 190, .55) for i in range(3)) + el(600, 480, 110, 50, '#6b6a3a')
    + text(400, 70, 'Too much green: the pond has little oxygen', 't') + text(600, 560, 'Dead algae', 's') + text(300, 330, 'Thick green water', 's') + text(400, 120, 'Fish gasp at the surface', 's'))
# term.18 paddle wheel
out['term.18'] = wrap('<rect y="300" width="800" height="300" fill="#8fd3f4"/>' + f'<rect class="o" x="380" y="190" width="40" height="120" fill="#c0763a"/>' + ''.join(f'<rect class="o" x="{400 - 20}" y="{300 - 20}" width="40" height="100" fill="#c0763a" transform="rotate({k * 60} 400 300)"/>' for k in range(6))
    + circ(400, 300, 18, '#6b6b78') + ''.join(circ(250 + i * 60, 330 + (i % 2) * 30, 14, '#ffffff') for i in range(6)) + ''.join(circ(330 + i * 40, 420 + i % 3 * 40, 8, '#ffffff') for i in range(5)) + text(400, 80, 'A paddle wheel mixes air into the pond', 't') + text(400, 570, 'Air bubbles carry oxygen down', 's'))
# term.20 pineapple night/day
def pine(cx, cy): return g(el(0, 0, 38, 60, '#f2b01e') + ''.join(poly([(x, -55), (x + 12, -100), (x + 24, -55)], '#3f9a3a') for x in (-30, -12, 6)), cx, cy)
out['term.20'] = wrap('<rect width="400" height="600" fill="#2a3566"/><rect x="400" width="400" height="600" fill="#bfe8fb"/>' + f'<path d="M300,70 a45,45 0 1 0 0,90 a34,34 0 1 1 0,-90z" fill="#fff6c8"/>' + sun(600, 110)
    + pine(200, 380) + pine(600, 380) + stomaxy(200, 510, True, .6) + stomaxy(600, 510, False, .6)
    + text(200, 230, 'Night: stomata open', 't').replace('fill:#1f2440', '') + text(600, 230, 'Day: stomata shut', 't') + text(200, 570, 'carbon dioxide goes in', 's') + text(600, 570, 'water stays in', 's'))
out['term.20'] = out['term.20'].replace('<text class="t" x="200" y="230"', '<text class="t" style="fill:#fff6e0;stroke:#2a3566" x="200" y="230"').replace('<text class="s" x="200" y="570"', '<text class="s" style="fill:#fff6e0;stroke:#2a3566" x="200" y="570"')
# term.1 sugar and oxygen into a cell
out['term.1'] = wrap(f'<circle class="o" cx="400" cy="300" r="170" fill="#ffe9c9"/>' + mito(400, 300, 2.6) + circ(110, 220, 28, '#fff1c9') + text(110, 280, 'Sugar', 's') + circ(110, 400, 20, '#cfe9fb') + text(110, 450, 'Oxygen', 's')
    + arrow(150, 230, 280, 280) + arrow(140, 395, 280, 330) + arrow(560, 280, 680, 200) + arrow(560, 320, 680, 400) + text(700, 170, 'Carbon dioxide', 's', 'end') + text(700, 440, 'Energy', 't', 'end') + sun(660, 400, 14)[:0]
    + text(400, 60, 'Inside a cell, sugar and oxygen give energy', 't') + text(400, 520, 'Mitochondrion', 's'))
# expl.0 leaf day and night halves
out['expl.0'] = wrap('<rect width="400" height="600" fill="#bfe8fb"/><rect x="400" width="400" height="600" fill="#2a3566"/>' + sun(110, 90, 30) + f'<path d="M640,70 a40,40 0 1 0 0,80 a30,30 0 1 1 0,-80z" fill="#fff6c8"/>'
    + lf(400, 330, 330, 95, 0) + f'<rect x="398" y="200" width="4" height="260" fill="{INK}"/>'.replace('fill=', 'opacity=".4" fill=') + arrow(250, 270, 250, 160) + text(250, 140, 'Oxygen out', 's') + arrow(120, 440, 120, 360) + text(120, 475, 'Carbon dioxide in', 's')
    + arrow(540, 450, 540, 360) + text(540, 485, 'Oxygen in', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2a3566"') + arrow(640, 270, 640, 160) + text(640, 140, 'Carbon dioxide out', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2a3566"')
    + text(200, 560, 'Day: making more than using', 's') + text(600, 560, 'Night: only using', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2a3566"'))
# expl.1 plant vs animal cell
out['expl.1'] = wrap(plant_cell(210, 300, 380, 300, 8, 3) + f'<ellipse class="o" cx="610" cy="300" rx="180" ry="145" fill="#ffd9d9"/>' + circ(600, 290, 36, '#b58ad6') + ''.join(mito(520 + (i * 67) % 180, 230 + (i * 53) % 130, .6, i * 50) for i in range(4))
    + text(210, 490, 'Plant cell', 't') + text(210, 525, 'chloroplasts + wall', 's') + text(610, 490, 'Animal cell', 't') + text(610, 525, 'no chloroplasts, no wall', 's') + text(400, 50, 'Both have mitochondria', 's'))
# expl.2 light vs gas exchange
out['expl.2'] = wrap(axes() + line([(110, 280), (730, 280)], 2.5, 'stroke-dasharray="8 8"') + curve('M110 400 C220 400 300 300 400 200 S600 130 700 125').replace('marker-end="url(#a)"', '') + circ(260, 280, 11, '#d7372b')
    + ylab('Gas exchange') + text(420, 515, 'Light →', 't') + text(190, 250, 'Out: carbon dioxide', 's') + text(560, 250, 'In: carbon dioxide', 's') + text(190, 440, 'dark', 's') + text(640, 430, 'bright', 's') + text(420, 70, 'Where the curve crosses zero, making equals using', 's'))
# expl.3 oxygen in a pond over 24 h
out['expl.3'] = wrap(axes() + curve('M110 380 C200 400 260 420 300 360 S440 170 520 150 S650 330 720 400').replace('marker-end="url(#a)"', '') + ''.join(f'<text class="s" x="{110 + i * 154}" y="500" text-anchor="middle">{t}</text>' for i, t in enumerate(('midnight', '6 am', 'noon', '6 pm', 'midnight')))
    + ylab('Oxygen in the pond') + text(520, 130, 'Peak: afternoon', 's') + text(130, 440, 'Lowest: before dawn', 's', 'start') + text(420, 60, 'Oxygen over one day and night', 't'))
# expl.4 cold and warm water oxygen
out['expl.4'] = wrap(glass(110, 150, 200, 290, '#bfe3f7', .85, 0) + ''.join(dot(140 + (i * 43) % 140, 220 + (i * 61) % 180, 5, '#2f6fb5') for i in range(4)) + glass(490, 150, 200, 290, '#f7d9bf', .85, 6) + ''.join(arrow(540 + i * 50, 150, 540 + i * 50, 80) for i in range(2))
    + text(210, 490, 'Cold water', 't') + text(210, 525, 'holds more oxygen', 's') + text(590, 490, 'Warm water', 't') + text(590, 525, 'oxygen escapes', 's'))
# expl.5 barrel with labelled planks
pl = [('Light', 150), ('CO₂', 135), ('Warmth', 245), ('Water', 160)]
out['expl.5'] = wrap('<rect x="230" y="250" width="340" height="170" fill="#8fd3f4"/>' + ''.join(f'<rect class="o" x="{230 + i * 85}" y="{y}" width="85" height="{430 - y}" fill="#c0763a"/>' + text(272 + i * 85, y - 12, n, 's') for i, (n, y) in enumerate(pl))
    + path('M485,248 q38,0 50,40 q8,70 14,140', 'none').replace('class="o"', 'class="o" style="stroke:#5ab8e8;stroke-width:12"') + text(400, 70, 'The shortest plank limits the whole barrel', 't') + text(400, 520, 'Here warmth is shortest, so warmth limits photosynthesis', 's'))
# expl.6 chloroplast cut open
stack = lambda x, y: ''.join(f'<rect class="o" x="{x}" y="{y + i * 22}" width="90" height="16" rx="8" fill="#2f9a4a"/>' for i in range(5))
out['expl.6'] = wrap(el(400, 300, 330, 190, '#bfe3a0') + stack(150, 220) + stack(270, 220) + ''.join(f'<rect class="o" x="{520}" y="{210 + i * 50}" width="110" height="30" rx="6" fill="#ffd23f"/>' for i in range(3))
    + sun(100, 90, 26) + beam(130, 110, 200, 230, 50) + arrow(380, 290, 510, 290) + text(240, 410, 'Sunlight charges the batteries', 's') + text(575, 390, 'Sugar-making', 's') + text(575, 420, 'room', 's') + text(400, 60, 'Inside a chloroplast', 't'))
# expl.7 enzyme pocket
enz = path('M150,430 C100,300 160,150 330,150 C480,150 520,260 440,320 C400,350 380,330 360,310 C340,290 300,300 300,340 C300,420 220,480 150,430 Z', '#9a7ad6')
out['expl.7'] = wrap(enz + path('M330,230 q30,-30 60,0 q-10,40 -60,0z', '#cfe3f7') + circ(560, 140, 26, '#8b8b95') + text(560, 200, 'CO₂ fits', 's') + arrow(540, 170, 420, 245) + text(660, 230, '✔', 't')
    + circ(620, 420, 26, '#e0443b') + text(620, 480, 'O₂ does not', 's') + arrow(595, 410, 470, 340) + text(715, 430, '✘', 't') + text(230, 520, 'Rubisco, an enzyme with a pocket', 's') + text(400, 60, 'The enzyme grabs CO₂ more than O₂', 't'))
# expl.9 cactus night
cact = lambda cx, cy: g(f'<rect class="o" x="-25" y="-120" width="50" height="170" rx="25" fill="#5aa04a"/><rect class="o" x="-75" y="-70" width="30" height="80" rx="15" fill="#5aa04a"/><rect class="o" x="45" y="-90" width="30" height="80" rx="15" fill="#5aa04a"/>', cx, cy)
out['expl.9'] = wrap('<rect width="400" height="600" fill="#2a3566"/><rect x="400" width="400" height="600" fill="#bfe8fb"/>' + f'<path d="M300,60 a40,40 0 1 0 0,80 a30,30 0 1 1 0,-80z" fill="#fff6c8"/>' + sun(620, 100, 28) + '<rect y="470" width="800" height="130" fill="#d9b36a"/>'
    + cact(200, 450) + cact(600, 450) + stomaxy(200, 545, True, .5) + stomaxy(600, 545, False, .5) + arrow(120, 200, 190, 290) + arrow(280, 200, 215, 290)
    + text(200, 250, 'Night: open, CO₂ in', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#2a3566"') + text(600, 250, 'Day: shut, water saved', 's'))
# term.15 / expl.10 carbon cycle circles
out['term.15'] = wrap(cycle([lambda x, y: g(el(0, 0, 40, 18, '#bfe8fb'), x, y), lambda x, y: tree(x, y, .8), lambda x, y: person(x, y, .8), lambda x, y: g(el(0, 0, 40, 30, '#b8864b') + circ(-12, -22, 12, '#e8593b') + circ(12, -26, 10, '#e8593b'), x, y)], ['Air', 'Tree', 'Child', 'Soil and mushrooms']))
out['expl.10'] = wrap(cycle([lambda x, y: g(el(0, 0, 40, 18, '#bfe8fb'), x, y), lambda x, y: g(line([(0, 40), (0, -40)], 6, 'stroke="#d6c44a"') + el(-12, -20, 5, 30, '#d6c44a', -20) + el(12, -10, 5, 30, '#d6c44a', 20), x, y), lambda x, y: person(x, y, .8), lambda x, y: g(el(0, 0, 50, 22, '#8b5a2b'), x, y)], ['Air (CO₂)', 'Rice plant', 'Child eating', 'Fallen log, rotting']))
# term.16 swamp ferns to coal
out['term.16'] = wrap('<rect y="260" width="800" height="340" fill="#b8864b"/>' + ''.join(f'<rect y="{y}" width="800" height="{h}" fill="{c}"/>' for y, h, c in ((300, 70, '#8f8f98'), (370, 60, '#2a2a33'), (430, 80, '#a39a8a'), (510, 90, '#8f8f98')))
    + ''.join(g(''.join(el(0, -i * 22, 40 - i * 5, 8, '#4fa84a', 25 - i * 8) for i in range(5)) + f'<line x1="0" y1="0" x2="0" y2="-110" stroke="{INK}" stroke-width="5"/>', x, 250) for x in (120, 300, 500, 690))
    + text(400, 60, 'Swamp ferns long ago, buried under rock', 't') + text(650, 410, 'Coal seam', 's') + line([(560, 403), (500, 400)], 2.5))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
