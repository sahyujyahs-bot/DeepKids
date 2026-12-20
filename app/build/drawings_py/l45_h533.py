"""Code-drawn pictures for helper batch h533. python3 app/build/drawings_py/l45_h533.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import *

PAPER = '#ffffff'
def wrapp(body):  # notebook-paper atom pictures
    return wrap(f'<rect x="0" y="0" width="800" height="600" fill="#fffef8"/>'
                + ''.join(f'<line x1="0" y1="{y}" x2="800" y2="{y}" stroke="#cfe0f0" stroke-width="2"/>' for y in range(60, 600, 40)) + body)

def ring(cx, cy, r, dash=False):
    d = ' stroke-dasharray="8 8"' if dash else ''
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#7a86a8" stroke-width="3"{d}/>'
def dots_on(cx, cy, r, n, col='#2f6fd6', start=-90, minus=False, rr=11, skip=None):
    b = ''
    for i in range(n):
        a = math.radians(start + 360 * i / n)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b += circ(round(x, 1), round(y, 1), rr, col)
        if minus: b += f'<text x="{x:.1f}" y="{y+6:.1f}" text-anchor="middle" style="font:700 20px sans-serif;fill:#fff">&#8722;</text>'
    return b
def nucleus(cx, cy, r, f='#e8593b', sign='+', label=None, fs=34):
    b = circ(cx, cy, r, f)
    if sign and not label: b += f'<text x="{cx}" y="{cy+fs*.35}" text-anchor="middle" style="font:700 {fs}px sans-serif;fill:#fff">{sign}</text>'
    if label: b += f'<text x="{cx}" y="{cy+8}" text-anchor="middle" style="font:700 26px sans-serif;fill:#fff">{label}</text>'
    return b
def atom(cx, cy, shells, radii=None, nr=34, cols=None, **kw):
    radii = radii or [78 + 46 * i for i in range(len(shells))]
    b = ''.join(ring(cx, cy, r) for r in radii) + nucleus(cx, cy, nr, **kw)
    for i, (n, r) in enumerate(zip(shells, radii)):
        b += dots_on(cx, cy, r, n, (cols[i] if cols else '#2f6fd6'), start=-90 + 20 * i)
    return b
def ringlabels(cx, cy, radii, nums):
    """Put each ring's number at the angle farthest from that ring's dots (ring i starts at -90+20*i)."""
    out = ''
    for i, (r, n) in enumerate(zip(radii, nums)):
        st = -90 + 20 * i if n != 8 else -70
        ds = [(st + 360 * k / n) % 360 for k in range(n)]
        best = max(range(0, 360, 5), key=lambda a: min(min(abs(a - d), 360 - abs(a - d)) for d in ds) - (0 if 120 < a < 340 else 15))
        x, y = cx + r * math.cos(math.radians(best)), cy + r * math.sin(math.radians(best))
        out += f'<text class="t" x="{x:.0f}" y="{y + 9:.0f}" text-anchor="middle">{num_s(n)}</text>'
    return out
def num_s(n): return str(n)
def title(s, y=548): return text(400, y, s, 't')

S = {}
CX, CY = 400, 285
# ---- chemistry atoms
S['sci.chemistry-detectives.finding-out-whats-inside.L3__term.14.svg'] = wrapp(
    atom(CX, CY, [2, 6], nr=44, label='O') + title('oxygen'))
S['sci.chemistry-detectives.finding-out-whats-inside.L3__term.15.svg'] = wrapp(
    atom(CX, CY, [2, 8, 1], nr=30) + title('sodium, 11 electrons'))
R3 = [78, 124, 170]
S['sci.chemistry-detectives.finding-out-whats-inside.L3__term.16.svg'] = wrapp(
    atom(CX, CY, [2, 8, 1], radii=R3, nr=30) + ringlabels(CX, CY, R3, [2, 8, 1]) + title('sodium: 2, 8, 1'))
inner = atom(CX, CY, [2, 8], radii=R3[:2], nr=30, cols=['#8b93a8'] * 2) + ring(CX, CY, 170).replace('#7a86a8', '#f28c28').replace('stroke-width="3"', 'stroke-width="6"') + dots_on(CX, CY, 170, 1, '#f28c28', rr=15)
S['sci.chemistry-detectives.finding-out-whats-inside.L3__term.17.svg'] = wrapp(inner + title('outer electron'))
def ion(cx, cy, shells, radii, nr, sign, name):
    return atom(cx, cy, shells, radii=radii, nr=nr, sign=None, cols=['#2f6fd6'] * len(shells)) + \
        f'<text class="t" x="{cx}" y="{cy+10}" text-anchor="middle" style="fill:#fff;stroke:none;font-size:28px">{name}</text>' + \
        f'<text x="{cx+radii[-1]*.8:.0f}" y="{cy-radii[-1]*.8:.0f}" text-anchor="middle" style="font:700 70px sans-serif;fill:{"#e8593b" if sign=="+" else "#2f6fd6"}">{"+" if sign=="+" else "&#8722;"}</text>'
S['sci.chemistry-detectives.finding-out-whats-inside.L3__term.18.svg'] = wrapp(
    ion(210, 300, [2, 8], [60, 100], 30, '+', 'Na') + ion(570, 300, [2, 8, 8], [58, 98, 138], 28, '-', 'Cl')
    + text(210, 548, 'sodium ion', 't') + text(570, 548, 'chloride ion', 't'))

def water(cx, cy, s=1, shared=False):
    pass
# water molecule balls and sticks
S['sci.chemistry-detectives.finding-out-whats-inside.L3__term.19.svg'] = wrapp(
    line([(400, 250), (290, 380)], 10) + line([(400, 250), (510, 380)], 10)
    + circ(400, 230, 82, '#e8593b') + circ(290, 395, 46, '#ffffff') + circ(510, 395, 46, '#ffffff')
    + '<text x="400" y="245" text-anchor="middle" style="font:700 44px sans-serif;fill:#fff">O</text>'
    + '<text x="290" y="410" text-anchor="middle" style="font:700 36px sans-serif;fill:#1f2440">H</text>'
    + '<text x="510" y="410" text-anchor="middle" style="font:700 36px sans-serif;fill:#1f2440">H</text>' + title('H2O'.replace('2', '<tspan dy="8" font-size="20">2</tspan><tspan dy="-8">') + '</tspan>'))
S['sci.chemistry-detectives.finding-out-whats-inside.L3__term.20.svg'] = wrapp(
    circ(280, 290, 110, '#e8593b') + circ(520, 290, 110, '#e8593b')
    + '<line x1="378" y1="270" x2="422" y2="270" class="o" style="stroke-width:7"/><line x1="378" y1="310" x2="422" y2="310" class="o" style="stroke-width:7"/>'
    + ''.join(dot(x, y, 9, '#2f6fd6') for x, y in ((385, 240), (415, 240), (385, 340), (415, 340)))
    + '<text x="240" y="305" text-anchor="middle" style="font:700 52px sans-serif;fill:#fff">O</text><text x="560" y="305" text-anchor="middle" style="font:700 52px sans-serif;fill:#fff">O</text>'
    + title('bond'))
# sodium nucleus with 11 plus signs
pl = ''.join(f'<text x="{CX + r*math.cos(a):.0f}" y="{CY + r*math.sin(a) + 8:.0f}" text-anchor="middle" style="font:700 24px sans-serif;fill:#fff">+</text>'
             for r, a in [(0, 0)] + [(24, math.radians(90 * i + 45)) for i in range(4)] + [(46, math.radians(60 * i)) for i in range(6)])
R21 = [98, 138, 178]
S['sci.chemistry-detectives.finding-out-whats-inside.L3__term.21.svg'] = wrapp(
    ''.join(ring(CX, CY, r) for r in R21) + circ(CX, CY, 64, '#e8593b') + pl
    + dots_on(CX, CY, 98, 2) + dots_on(CX, CY, 138, 8, start=-70) + dots_on(CX, CY, 178, 1, start=-50)
    + '<text class="s" x="600" y="125" text-anchor="start" style="fill:#e8593b">11 protons (+)</text>'
    + '<text class="s" x="600" y="155" text-anchor="start" style="fill:#2f6fd6">11 electrons</text>'
    + title('sodium'))

# acids and bases
U = 'sci.chemistry.acids-and-bases.L3__'
S[U + 'term.9.svg'] = wrapp(atom(CX, CY, [1], radii=[130], nr=36) + title('hydrogen'))
S[U + 'term.10.svg'] = wrapp(ring(CX, CY, 150) + nucleus(CX, CY, 80, sign='+', fs=70) + dots_on(CX, CY, 150, 1, '#2f6fd6', start=-40, rr=16)
    + arrow(560, 120, 520, 168).replace('<line', '<line style="stroke-width:3"') + text(590, 110, 'electron', 't', 'start'))
R11 = [78, 124, 170]
S[U + 'term.11.svg'] = wrapp(atom(CX, CY, [2, 8, 7], radii=R11, nr=30) + ringlabels(CX, CY, R11, [2, 8, 7]) + title('chlorine'))
S[U + 'term.12.svg'] = wrapp(atom(CX, CY, [2, 8, 8], radii=R11, nr=30) + dots_on(CX, CY, 170, 1, '#e8593b', start=130, rr=13)
    + '<text x="620" y="130" text-anchor="middle" style="font:700 80px sans-serif;fill:#2f6fd6">&#8722;</text>' + title('Cl minus'))
def water_shared(cx, cy, label_y=548):
    b = circ(cx, cy, 100, '#f2b3a8') + circ(cx - 140, cy + 80, 62, '#e6eefc') + circ(cx + 140, cy + 80, 62, '#e6eefc')
    b += '<text x="%d" y="%d" text-anchor="middle" style="font:700 40px sans-serif;fill:#1f2440">O</text>' % (cx, cy - 30)
    b += '<text x="%d" y="%d" text-anchor="middle" style="font:700 30px sans-serif;fill:#1f2440">H</text>' % (cx - 160, cy + 120)
    b += '<text x="%d" y="%d" text-anchor="middle" style="font:700 30px sans-serif;fill:#1f2440">H</text>' % (cx + 160, cy + 120)
    for sx in (-1, 1):
        mx, my = cx + sx * 92, cy + 50
        b += dot(mx - 7, my - 6, 8, '#2f6fd6') + dot(mx + 7, my + 6, 8, '#2f6fd6')
    return b
S[U + 'term.13.svg'] = wrapp(water_shared(CX, 235) + title('H2O'.replace('2', '<tspan dy="8" font-size="20">2</tspan><tspan dy="-8">') + '</tspan>'))

# bonds
B = 'sci.chemistry.bonds.L3__'
R2 = [80, 130]
S[B + 'term.13.svg'] = wrapp(atom(CX, CY, [2, 6], radii=R2, nr=36, f='#e8593b', sign='+') + ringlabels(CX, CY, R2, [2, 6]) + title('oxygen'))
S[B + 'term.14.svg'] = wrapp(atom(CX, CY, [2, 6], radii=R2, nr=36, cols=['#8b93a8', '#f28c28']) + title('valence electrons'))
S[B + 'term.15.svg'] = wrapp(circ(210, 290, 70, '#f6c453') + circ(560, 290, 105, '#7bbf4e')
    + '<text x="210" y="302" text-anchor="middle" style="font:700 40px sans-serif;fill:#1f2440">Na</text><text x="560" y="302" text-anchor="middle" style="font:700 50px sans-serif;fill:#1f2440">Cl</text>'
    + '<text x="290" y="215" style="font:700 64px sans-serif;fill:#e8593b">+</text><text x="650" y="190" style="font:700 70px sans-serif;fill:#2f6fd6">&#8722;</text>')
nuc3 = ''.join(f'<text x="{CX + 22*math.cos(math.radians(120*i)):.0f}" y="{CY + 22*math.sin(math.radians(120*i)) + 9:.0f}" text-anchor="middle" style="font:700 28px sans-serif;fill:#fff">+</text>' for i in range(3))
S[B + 'term.16.svg'] = wrapp(ring(CX, CY, 90) + ring(CX, CY, 150) + circ(CX, CY, 48, '#e8593b') + nuc3
    + dots_on(CX, CY, 90, 2, '#2f6fd6', minus=True, rr=15) + dots_on(CX, CY, 150, 1, '#2f6fd6', start=-40, minus=True, rr=15)
    + text(CX, 545, 'plus inside, minus outside', 't'))

# polymers
P = 'sci.chemistry.polymers.L3__'
def small_arrow(cx, cy, r, ang):
    a = math.radians(ang); x, y = cx + r * math.cos(a), cy + r * math.sin(a)
    tx, ty = -math.sin(a), math.cos(a)
    return f'<line class="o" style="stroke-width:3" x1="{x+tx*16:.0f}" y1="{y+ty*16:.0f}" x2="{x+tx*38:.0f}" y2="{y+ty*38:.0f}" marker-end="url(#a)"/>'
RR = [70, 120, 170]
b = ''.join(ring(CX, CY, r) for r in RR) + nucleus(CX, CY, 38)
for r, n, st in zip(RR, [2, 3, 4], [-90, -45, -70]):
    for i in range(n):
        a = st + 360 * i / n
        b += dots_on(CX, CY, r, 1, minus=True, start=a, rr=13) + small_arrow(CX, CY, r, a)
S[P + 'term.13.svg'] = wrapp(b + title('electrons'))
S[P + 'term.14.svg'] = wrapp(atom(CX, CY, [2, 4], radii=[85, 140], nr=40) + title('shells'))
a15 = ring(CX, CY, 70) + ring(CX, CY, 118) + ring(CX, CY, 166, True) + nucleus(CX, CY, 30) + dots_on(CX, CY, 70, 2) + dots_on(CX, CY, 118, 8, start=-70)
a15 += circ(660, 150, 14, '#f28c28') + '<text x="660" y="157" text-anchor="middle" style="font:700 20px sans-serif;fill:#fff">&#8722;</text>'
a15 += '<path d="M%d,%d Q600,150 640,150" fill="none" stroke="#1f2440" stroke-width="4" stroke-dasharray="3 10" stroke-linecap="round" marker-end="url(#a)"/>' % (CX + 166 * math.cos(math.radians(-40)), CY + 166 * math.sin(math.radians(-40)))
a15 += '<text x="120" y="310" style="font:700 80px sans-serif;fill:#e8593b">+</text>'
S[P + 'term.15.svg'] = wrapp(a15 + title('sodium loses its outer electron'))

# reaction speed
Rr = 'sci.chemistry.reaction-speed.L3__'
S[Rr + 'term.10.svg'] = wrapp(atom(CX, CY, [3], radii=[120], nr=40) + title('atom'))
S[Rr + 'term.11.svg'] = wrapp(ring(CX, CY, 125) + nucleus(CX, CY, 40) + dots_on(CX, CY, 125, 5, minus=True, rr=16) + title('electrons'))
S[Rr + 'term.12.svg'] = wrapp(atom(CX, CY, [2, 6], radii=R2, nr=36) + ringlabels(CX, CY, R2, [2, 6]) + title('oxygen'))
S[Rr + 'term.13.svg'] = S['sci.chemistry-detectives.finding-out-whats-inside.L3__term.19.svg']

# ---------------- objects
def flame(cx, cy, s=1):
    return (f'<path class="o" d="M{cx},{cy-70*s} C{cx+30*s},{cy-30*s} {cx+26*s},{cy} {cx},{cy} C{cx-26*s},{cy} {cx-30*s},{cy-30*s} {cx},{cy-70*s}Z" fill="#f6a31c"/>'
            f'<path d="M{cx},{cy-34*s} C{cx+13*s},{cy-14*s} {cx+10*s},{cy-2*s} {cx},{cy-2*s} C{cx-10*s},{cy-2*s} {cx-13*s},{cy-14*s} {cx},{cy-34*s}Z" fill="#fff3a6"/>')
def diya(cx, cy, s=1, oil=True, wick=True):
    b = f'<path class="o" d="M{cx-70*s},{cy-12*s} Q{cx},{cy+60*s} {cx+70*s},{cy-12*s} Q{cx},{cy-2*s} {cx-70*s},{cy-12*s}Z" fill="#b8643a"/>'
    b += f'<path d="M{cx-52*s},{cy-4*s} Q{cx},{cy+8*s} {cx+52*s},{cy-4*s}" fill="none" stroke="#f0c36a" stroke-width="{7*s}" opacity="{1 if oil else 0}"/>'
    return b
S['sci.changes.fire.L3__story.3.svg'] = wrap(
    '<rect x="0" y="470" width="800" height="130" fill="#d9b88a"/>' + diya(400, 420, 2.2) + flame(400, 380, 2.4)
    + '<ellipse cx="400" cy="400" rx="150" ry="40" fill="#f6a31c" opacity=".18"/>' + text(400, 560, 'oil, wick, one steady flame', 't'))
S['sci.changes.fire.L3__story.2.svg'] = wrap(
    '<rect x="0" y="440" width="800" height="160" fill="#c98f58"/>' + ''.join(f'<line x1="0" y1="{y}" x2="800" y2="{y}" stroke="#a8713d" stroke-width="3"/>' for y in (480, 530, 580))
    + diya(400, 380, 2.2, oil=False)
    + '<path class="o n" d="M300,350 q50,25 100,0 q35,-18 55,5" style="stroke-width:9;stroke:#3a3a3a"/>'
    + '<path d="M395,300 C380,260 420,240 400,200 C385,170 420,150 405,110" fill="none" stroke="#9aa0a8" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
    + '<rect x="560" y="470" width="130" height="70" rx="6" class="o" fill="#e8593b"/><rect x="574" y="484" width="102" height="42" fill="#f6e3b0" stroke="#1f2440" stroke-width="3"/>'
    + line([(180, 520), (250, 500)], 8, 'stroke="#c58b4f"') + circ(180, 520, 9, '#3a3a3a') + text(400, 70, 'no oil: the wick burns', 't'))
S['sci.changes.fire.L3__story.5.svg'] = wrap(
    '<rect width="800" height="600" fill="#12214a"/>' + ''.join(dot(x, y, 2.5, '#fff6c8') for x, y in ((90, 60), (240, 110), (480, 50), (610, 120), (720, 70), (330, 40), (150, 160)))
    + '<rect x="0" y="330" width="800" height="40" fill="#c9a37a" class="o"/><rect x="0" y="370" width="800" height="230" fill="#2a2f55"/>'
    + ''.join(diya(60 + 95 * i, 330, .55) + flame(60 + 95 * i, 300, .7) for i in range(8))
    + ''.join(dot(40 + 45 * i + (i % 3) * 9, 430 + (i % 4) * 30, 5, '#f6a31c') + dot(40 + 45 * i + (i % 3) * 9, 430 + (i % 4) * 30, 11, '#f6a31c').replace('fill=', 'opacity=".25" fill=') for i in range(17)))

S['sci.community.festivals.L3__expl.10.svg'] = wrap(
    '<rect x="0" y="420" width="800" height="180" fill="#e9d9b8"/>' + ''.join(
        f'<path class="o" d="M{x-95},300 L{x+95},300 L{x+70},420 Q{x},440 {x-70},420Z" fill="#d6dbe3"/><ellipse cx="{x}" cy="300" rx="95" ry="22" class="o" fill="{c}"/>'
        for x, c in ((150, '#f6c92a'), (400, '#d83b2e'), (650, '#d83b2e')))
    + '<ellipse cx="655" cy="300" rx="50" ry="14" fill="#f6c92a"/>'
    + '<path d="M600,150 q-60,-8 -92,20" fill="none"/>'
    + '<ellipse cx="640" cy="105" rx="42" ry="30" class="o" fill="#fff06a" transform="rotate(-20 640 105)"/>'
    + '<path d="M650,140 L660,282" stroke="#f6e04a" stroke-width="10" stroke-linecap="round"/>'
    + '<path d="M650,140 L655,282" stroke="#fff06a" stroke-width="5"/>'
    + ''.join(text(x, 480, t, 's') for x, t in ((150, 'turmeric'), (400, 'soap added'), (650, 'lemon added')))
    + '<path d="M600,140 Q540,110 620,95" fill="none"/>')
def heap(cx, cy, w, h, f):
    return f'<path class="o" d="M{cx-w},{cy} Q{cx},{cy-2*h} {cx+w},{cy}Z" fill="{f}"/>'
S['sci.community.festivals.L3__expl.11.svg'] = wrap(
    '<ellipse cx="400" cy="320" rx="340" ry="200" class="o" fill="#d6dbe3"/><ellipse cx="400" cy="320" rx="290" ry="160" fill="none" stroke="#9aa3b5" stroke-width="4"/>'
    + heap(230, 300, 80, 45, '#f2c21a') + heap(570, 300, 80, 45, '#d83b2e') + heap(230, 420, 80, 40, '#ffffff') + heap(570, 420, 80, 40, '#f28c28')
    + text(230, 240, 'turmeric', 's') + text(570, 240, 'kumkum', 's') + text(230, 470, 'rice flour', 's') + text(570, 470, 'palash flowers', 's'))

S['sci.classification.sorting-living-things.L3__term.17.svg'] = wrap(
    '<rect x="0" y="470" width="800" height="130" fill="#d9b88a"/>'
    + '<path class="o" d="M90,330 Q90,470 200,470 Q310,470 310,330Z" fill="#cfd6e0"/><ellipse cx="200" cy="330" rx="110" ry="30" class="o" fill="#fffdf5"/>'
    + '<ellipse cx="200" cy="326" rx="86" ry="18" fill="#fff"/>'
    + '<line x1="300" y1="330" x2="520" y2="230" class="o" style="stroke-width:3;stroke-dasharray:8 8"/><line x1="296" y1="350" x2="520" y2="390" class="o" style="stroke-width:3;stroke-dasharray:8 8"/>'
    + '<circle cx="590" cy="310" r="150" class="o" fill="#eaf5e2"/>'
    + ''.join(f'<rect x="{x-24}" y="{y-8}" width="48" height="16" rx="8" class="o" style="stroke-width:3" fill="#9ed67f" transform="rotate({r} {x} {y})"/>' for x, y, r in ((540, 250, 20), (620, 270, -30), (570, 320, 70), (650, 340, 10), (520, 360, -15), (600, 395, 40), (680, 290, 80), (560, 290, -60), (630, 215, 5)))
    + text(590, 520, 'bacteria', 't') + text(200, 520, 'curd', 't'))

# TV with teletext
S['sci.community.transport-and-communication.L3__term.17.svg'] = wrap(
    line([(330, 120), (400, 40)], 6) + line([(470, 120), (400, 40)], 6)
    + '<rect x="130" y="120" width="540" height="390" rx="46" class="o" fill="#8a5a3a"/><rect x="170" y="155" width="460" height="320" rx="50" class="o" fill="#f4f1dc"/>'
    + '<rect x="195" y="180" width="410" height="270" rx="36" fill="#1b3a6b"/>'
    + '<text x="225" y="225" style="font:700 22px monospace;fill:#ffe45c">NEWS      PAGE 100</text>'
    + ''.join(f'<rect x="225" y="{y}" width="{w}" height="12" fill="#fff"/>' for y, w in ((250, 330), (275, 290), (300, 340), (325, 250)))
    + '<text x="225" y="385" style="font:700 22px monospace;fill:#6df0a0">WEATHER  HOT</text><rect x="225" y="405" width="280" height="12" fill="#fff"/>'
    + circ(700, 220, 14, '#f6c453') + circ(700, 270, 14, '#f6c453') + text(400, 560, 'Teletext', 't'))

# radio waves and ionosphere
S['sci.community.transport-and-communication.L3__expl.17.svg'] = wrap(
    '<path class="o" d="M-40,640 Q400,380 840,640Z" fill="#6aaed8"/><path class="o" d="M-40,640 Q400,425 840,640Z" fill="#7bbf4e"/>'
    + '<rect x="0" y="95" width="800" height="45" fill="#ffd45e" opacity=".5"/>'
    + line([(180, 530), (200, 460), (220, 530)], 5) + line([(190, 500), (210, 500)], 4) + line([(200, 460), (200, 425)], 5) + circ(200, 420, 8, '#e8593b')
    + '<path class="o n" d="M208,415 L340,135 L560,512" style="stroke-dasharray:10 8;stroke-width:4" marker-end="url(#a)"/>'
    + '<path class="o n" d="M650,450 L700,60" style="stroke-dasharray:10 8;stroke-width:3"/>'
    + '<rect x="680" y="38" width="60" height="30" class="o" fill="#c9ced6"/><rect x="648" y="46" width="30" height="14" class="o" fill="#2f6fd6"/><rect x="742" y="46" width="30" height="14" class="o" fill="#2f6fd6"/>'
    + text(110, 400, 'tower', 's') + text(300, 125, 'ionosphere', 's') + text(620, 100, 'satellite', 's', 'end'))

# Vishukkani tray
S['sci.community.festivals.L3__term.17.svg'] = wrap(
    '<rect x="60" y="430" width="680" height="110" rx="30" class="o" fill="#d9a63a"/><ellipse cx="400" cy="440" rx="320" ry="40" class="o" fill="#fff1c9"/>'
    + '<path class="o" d="M120,440 Q200,320 280,440Z" fill="#f6e9c8"/>'
    + circ(340, 395, 24, '#f28c28') + circ(380, 402, 22, '#e8593b') + el(420, 405, 26, 18, '#7bbf4e') + el(460, 400, 14, 40, '#6fbf4a', 80)
    + ''.join(circ(520 + dx, 410 + dy, 11, '#ffc81f') for dx, dy in ((0, 0), (22, -10), (40, 4), (12, 18), (-14, 12), (32, 20)))
    + '<circle cx="560" cy="330" r="64" class="o" fill="#d6e4ee"/><circle cx="560" cy="330" r="48" fill="#eaf4fb"/><path d="M530,350 L580,300" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
    + '<path class="o" d="M650,440 L670,400 L710,400 L730,440Z" fill="#c9962e"/>' + flame(690, 380, .8)
    + text(400, 580, 'Vishukkani', 't'))

# kiln
S['sci.changes.fire.L3__term.18.svg'] = wrap(
    '<rect x="0" y="520" width="800" height="80" fill="#c9a37a"/>'
    + '<rect x="360" y="40" width="80" height="90" class="o" fill="#a8453a"/>'
    + '<path class="o" d="M150,520 L150,300 Q150,120 400,120 Q650,120 650,300 L650,520Z" fill="#b8503d"/>'
    + ''.join(f'<line x1="{150 + 12 * ((y // 30) % 2)}" y1="{y}" x2="{650}" y2="{y}" stroke="#7f2f26" stroke-width="2" opacity=".5"/>' for y in range(180, 520, 30))
    + '<path class="o" d="M230,520 L230,300 Q230,210 400,210 Q570,210 570,300 L570,520Z" fill="#3a2a2a"/>'
    + '<rect x="250" y="330" width="300" height="10" class="o" fill="#9b6b3a"/><rect x="250" y="420" width="300" height="10" class="o" fill="#9b6b3a"/>'
    + ''.join(f'<path class="o" style="stroke-width:3" d="M{x-22},{y} Q{x},{y+22} {x+22},{y}Q{x},{y-4} {x-22},{y}Z" fill="#c4743f"/>' for y in (326, 416) for x in range(285, 530, 50))
    + '<ellipse cx="400" cy="508" rx="130" ry="22" fill="#f6a31c"/>' + flame(340, 515, .8) + flame(400, 515, 1.0) + flame(460, 515, .8)
    + '<path d="M400,40 C380,10 420,-10 400,-30" fill="none"/>' + text(400, 580, 'Kiln', 't').replace('y="580"', 'y="570"').replace('fill', 'fill'))

# cilia in an air tube wall
def cell_row(y, n=6, x0=100, w=100):
    return ''.join(f'<rect x="{x0 + i * w}" y="{y}" width="{w - 6}" height="90" rx="14" class="o" fill="#f2b3a8"/>' + dot(x0 + i * w + 47, y + 55, 14, '#c9506b') for i in range(n))
cil = ''
for i in range(6):
    for k in range(3):
        x = 118 + i * 100 + k * 28
        cil += f'<path d="M{x},400 Q{x+4},350 {x+24},322" fill="none" stroke="#1f2440" stroke-width="5" stroke-linecap="round"/>'
S['sci.body.how-we-breathe.L3__expl.14.svg'] = wrap(
    '<rect x="0" y="400" width="800" height="200" fill="#fbe3d6"/>' + cell_row(400).replace('y="400"', 'y="410"')
    + '<path d="M0,306 Q400,282 800,306 L800,318 Q400,296 0,318Z" fill="#cfe8c8" stroke="#1f2440" stroke-width="3"/>'
    + cil + ''.join(dot(x, 290, 6, '#6b5a4a') for x in (140, 300, 470, 620, 710))
    + arrow(560, 240, 720, 200).replace('<line', '<line style="stroke-width:7;stroke:#2f6fd6"') + text(300, 190, 'mucus sheet sweeps up', 's') + text(400, 560, 'cilia', 't')
    + text(660, 170, 'to throat', 's'))
# airway cut-through
S['sci.body.how-we-breathe.L3__expl.15.svg'] = wrap(
    '<rect x="230" y="40" width="340" height="400" rx="20" class="o" fill="#fbe3d6"/><rect x="262" y="40" width="276" height="400" fill="#fff6e0"/>'
    + '<rect x="262" y="60" width="276" height="40" fill="#cfe8c8"/>' + ''.join(dot(300 + 40 * k, 80, 9, '#6b5a4a') for k in range(6))
    + ''.join(f'<path d="M262,{y} Q282,{y-6} 296,{y-26}" fill="none" stroke="#1f2440" stroke-width="4"/><path d="M538,{y} Q518,{y-6} 504,{y-26}" fill="none" stroke="#1f2440" stroke-width="4" stroke-linecap="round"/>' for y in (200, 250, 300))
    + ''.join(dot(x, y, 4, '#8a8f98') for x, y in ((330, 180), (380, 250), (440, 210), (410, 330), (350, 320), (470, 290)))
    + ''.join(circ(300 + 60 * k, 500, 36, '#f2b3a8') for k in range(0, 5)).replace('<circle class="o"', '<circle class="o" style="stroke-width:3"')
    + ''.join(dot(300 + 60 * k + 8, 505, 4, '#8a8f98') for k in range(0, 5))
    + text(640, 90, 'dust', 's', 'start') + text(600, 215, 'smoke specks', 's', 'start') + text(430, 580, 'air sacs', 's').replace('x="430"', 'x="420"')
    + arrow(630, 82, 560, 82).replace('<line', '<line style="stroke-width:3"') + arrow(640, 232, 560, 250).replace('<line', '<line style="stroke-width:3"')
    + arrow(145, 100, 145, 360).replace('<line', '<line style="stroke-width:8;stroke:#2f6fd6"'))
# matka
S['sci.body.keeping-balance.L3__story.0.svg'] = wrap(
    '<rect width="800" height="470" fill="#e9d2a8"/><rect x="0" y="470" width="800" height="130" fill="#c9a37a"/>'
    + '<polygon points="560,0 800,0 800,470 650,470" fill="#fff3c0" opacity=".6"/>'
    + ''.join(f'<rect x="{300 + 45 * c + 22 * (r % 2)}" y="{500 + 30 * r}" width="44" height="28" class="o" style="stroke-width:3" fill="#b8503d"/>' for r in range(2) for c in range(4))
    + '<path class="o" d="M300,300 Q240,400 290,470 L510,470 Q560,400 500,300 Q480,270 470,250 L330,250 Q320,270 300,300Z" fill="#b8643a" transform="translate(0 -25)"/>'.replace('transform="translate(0 -25)"', 'transform="translate(0 -5)"')
    + '<ellipse class="o" cx="400" cy="245" rx="75" ry="14" fill="#8b4a28"/>'
    + '<ellipse class="o" cx="400" cy="232" rx="90" ry="14" fill="#c9ced6"/><path class="o" d="M345,230 L355,150 L445,150 L455,230Z" fill="#dfe3ea"/><ellipse class="o" cx="400" cy="150" rx="45" ry="8" fill="#eef1f5"/>'
    + text(400, 580, 'matka, plate, tumbler', 's'))

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, v in S.items(): open(os.path.join(out, k), 'w').write(v if v.startswith('<svg') else v)
    print(len(S))
