"""Code-drawn pictures for L5 units (batch h509). python3 app/build/drawings_py/l45_h509.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK
out = {}
def rect(x, y, w, h, f, r=8, rot=0, extra=''):
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" transform="rotate({rot} {x+w/2} {y+h/2})" {extra}/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def table(body): return rect(20, 20, 760, 560, '#f3e2bd', 24) + body
def pencil(x, y, rot=0, L=170):
    b = rect(0, -9, L, 18, '#f2c230', 3) + poly([(L, -9), (L + 28, 0), (L, 9)], '#f5d7a1') + poly([(L + 20, -3), (L + 28, 0), (L + 20, 3)], INK) + rect(-14, -9, 14, 18, '#e8838f', 3)
    return g(b, x, y, 1, rot)
def paper(x, y, w, h, rot=0, lines=True):
    b = rect(0, 0, w, h, '#ffffff', 3)
    if lines: b += ''.join(f'<line x1="14" y1="{22+k*22}" x2="{w-14}" y2="{22+k*22}" stroke="#9db4d4" stroke-width="2.5"/>' for k in range(int((h-30)//22)))
    return g(b, x, y, 1, rot)
def ruler(x, y, L, rot=0):
    b = rect(0, 0, L, 40, '#f6d56b', 4)
    for k in range(0, int(L // 12)): b += f'<line x1="{12*k+8}" y1="0" x2="{12*k+8}" y2="{22 if k%5==0 else 12}" stroke="{INK}" stroke-width="2"/>'
    return g(b, x, y, 1, rot)
def coin(x, y, r=26, f='#d9b44a'): return circ(x, y, r, f) + f'<circle cx="{x}" cy="{y}" r="{r*.68}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
def clock(x, y, r=42):
    b = circ(x, y, r, '#ffffff')
    for k in range(12):
        a = math.radians(30 * k); b += f'<line x1="{x+(r-9)*math.sin(a)}" y1="{y-(r-9)*math.cos(a)}" x2="{x+(r-3)*math.sin(a)}" y2="{y-(r-3)*math.cos(a)}" stroke="{INK}" stroke-width="3"/>'
    return b + line([(x, y), (x, y - r * .6)], 4) + line([(x, y), (x + r * .45, y + r * .15)], 4)
def bowl(x, y, r, water='#ffffff'): return circ(x, y, r, '#5aa0dc') + circ(x, y, r * .78, water)
def plate_top(x, y, r, f='#d5dbe3'): return circ(x, y, r, f) + f'<circle cx="{x}" cy="{y}" r="{r*.72}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
def tumbler(cx, top, w, h, water=None, lvl=.7):
    b = ''
    if water: b += f'<path d="M{cx-w/2+3},{top+h*(1-lvl)} L{cx+w/2-3},{top+h*(1-lvl)} L{cx+w/2-9},{top+h-3} L{cx-w/2+9},{top+h-3}Z" fill="{water}"/>'
    return b + f'<path class="o n" d="M{cx-w/2},{top} L{cx-w/2+8},{top+h} L{cx+w/2-8},{top+h} L{cx+w/2},{top}"/>'
def bead(x, y, r, f): return circ(x, y, r, f)
def bar_magnet(x, y, w=200, h=50, rot=0):
    return g(rect(-w/2, -h/2, w/2, h, '#e0453a', 4) + rect(0, -h/2, w/2, h, '#3f6fd0', 4) + T(-w/4, 8, 'N', 't') + T(w/4, 8, 'S', 't'), x, y, 1, rot)
def dotgrid(cx, cy, r, cols, n, seed=1):
    import random; rnd = random.Random(seed); b = ''
    for _ in range(n):
        a = rnd.random() * 6.283; d = r * .85 * math.sqrt(rnd.random())
        b += bead(round(cx + d * math.cos(a)), round(cy + d * math.sin(a)), 7, rnd.choice(cols))
    return b
def zoom(cx, cy, r, inner): return f'<circle class="o" cx="{cx}" cy="{cy}" r="{r}" fill="#fffdf5"/>' + inner

# ---------- flat-lays ----------
pan = circ(300, 300, 150, '#b8c0cc') + f'<circle cx="300" cy="300" r="125" fill="#cdd5df" stroke="{INK}" stroke-width="3"/>' + rect(440, 285, 140, 30, '#6b4a3a', 10)
pan += circ(240, 300, 52, '#9fd3f0') + circ(240, 300, 40, '#c9ebfb') + circ(360, 300, 52, '#9fd3f0') + circ(360, 300, 40, '#c9ebfb')
stove = circ(130, 480, 66, '#4a4a55') + circ(130, 480, 40, '#2d2d36') + ''.join(line([(130, 480), (130 + 66 * math.cos(math.radians(a)), 480 + 66 * math.sin(math.radians(a)))], 4) for a in (0, 90, 180, 270))
lid = plate_top(560, 470, 85, '#cfe3f2')
cloth = ''.join(rect(660, 180 + i * 18 - 0, 100, 22, c, 6) for i, c in enumerate(('#e8743b', '#f0975a', '#e8743b', '#f0975a')))
out['sci.states.evaporation-and-condensation.L5__flow.a4'] = wrap(table(pan + stove + lid + cloth
    + T(300, 100, 'two tumblers of tap water in a steel pan') + T(130, 565, 'stove ring') + T(560, 570, 'cold, dry steel plate') + T(670, 160, 'thick folded cloth')))

out['sci.states.expanding-when-hot.L5__flow.e2'] = wrap(table(
    bowl(160, 190, 100) + bowl(400, 190, 100) + bowl(640, 190, 100)
    + T(160, 330, 'bowl') + T(400, 330, 'bowl') + T(640, 330, 'bowl')
    + tumbler(120, 380, 90, 130, '#a9dcf5', .75) + circ(105, 450, 14, '#e8f6ff') + circ(135, 470, 14, '#e8f6ff') + T(120, 560, 'ice-cold water')
    + rect(235, 400, 150, 100, '#e86a5f', 10) + ''.join(f'<line x1="235" y1="{415+k*17}" x2="385" y2="{415+k*17}" stroke="#fff" stroke-width="3" opacity=".7"/>' for k in range(5)) + T(310, 540, 'towel')
    + paper(450, 385, 140, 150, -4) + pencil(620, 470, -20, 100) + T(520, 560, 'paper and pencil')))

half = lambda cx, cy, r: f'<path class="o" d="M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy} Z" fill="#9ccf6a"/><path d="M{cx-r*.65},{cy-3} A{r*.65},{r*.65} 0 0 1 {cx+r*.65},{cy-3}" fill="none" stroke="#e6f3b8" stroke-width="8"/>'
out['sci.states.expanding-when-hot.L5__flow.a1'] = wrap(table(
    circ(180, 190, 110, '#ffffff') + half(180, 215, 62) + half(180, 175, 62).replace('A62', 'A62') + T(180, 345, 'cucumber slice, cut in half')
    + rect(400, 80, 330, 170, '#bfe4f6', 12) + rect(420, 150, 290, 80, '#e8f6ff', 8) + rect(500, 168, 130, 14, '#8fb7cc', 6) + T(565, 125, 'freezer')
    + rect(400, 330, 330, 200, '#e9efe9', 12) + line([(420, 420), (710, 420)], 6) + line([(420, 490), (710, 490)], 6) + T(565, 395, 'fridge')))

out['sci.states.solids-liquids-gases.L5__flow.a6'] = wrap(table(
    rect(90, 120, 130, 330, '#e0453a', 30) + rect(125, 80, 60, 50, '#8a8f99', 8) + rect(110, 395, 90, 30, '#b8302a', 4) + T(155, 500, 'cooking gas cylinder')
    + rect(330, 120, 150, 70, '#f2c230', 14) + circ(500, 155, 22, '#cfd6df') + dot(500, 155, 8, '#f5a623') + T(410, 220, 'small torch')
    + rect(580, 100, 130, 250, '#2d2d36', 22) + rect(592, 125, 106, 200, '#ffffff', 6) + ''.join(f'<line x1="605" y1="{150+k*28}" x2="685" y2="{150+k*28}" stroke="#9db4d4" stroke-width="5"/>' for k in range(5)) + T(645, 400, 'booking message')
    + rect(330, 330, 70, 190, '#4a90c8', 14) + rect(345, 295, 40, 40, '#cfd6df', 6) + T(365, 560, 'spray can')))

# ---------- evaporation term.19: two cloths ----------
def cloth_on_line(cx, w, h, f='#6fb6e0'):
    return rect(cx - w / 2, 150, w, h, f, 6) + ''.join(f'<path d="M{cx-w/2+6},{150+k*h/5} q{w/8},10 {w/4},0 t{w/4},0 t{w/4},0 t{w/4-12},0" fill="none" stroke="#fff" stroke-width="2.5" opacity=".6"/>' for k in range(1, 5))
out['sci.states.evaporation-and-condensation.L5__term.19'] = wrap(
    line([(30, 140), (770, 140)], 5) + cloth_on_line(200, 250, 200) + cloth_on_line(590, 80, 200, '#4f93c4')
    + ''.join(circ(x, 148, 6, '#c0392b') for x in (110, 290, 560, 620))
    + T(200, 100, 'spread wide', 't') + T(590, 100, 'folded narrow', 't')
    + rect(70, 410, 260, 52, '#ffd9a0', 8) + T(200, 445, 'change this: the spread') + rect(380, 410, 380, 52, '#cfe9c4', 8) + T(570, 445, 'keep the same: tumbler, sun, time')
    + tumbler(120, 490, 60, 80, '#9fd3f0') + circ(300, 540, 30, '#ffd23f') + T(300, 590, 'same sun')+ T(120, 590, 'same tumbler') + clock(600, 530, 38) + T(690, 545, 'same time'))

# ---------- expanding term.20 gas thermometer ----------
out['sci.states.expanding-when-hot.L5__term.20'] = wrap(
    rect(30, 480, 740, 50, '#c9a36b', 8) + circ(170, 400, 70, '#cfd6df') + line([(170, 330), (170, 250), (330, 250)], 8) + circ(400, 250, 80, '#ffffff') + circ(400, 250, 62, '#ffffff')
    + ''.join(f'<line x1="{400+62*math.cos(math.radians(a))}" y1="{250+62*math.sin(math.radians(a))}" x2="{400+50*math.cos(math.radians(a))}" y2="{250+50*math.sin(math.radians(a))}" stroke="{INK}" stroke-width="3"/>' for a in range(150, 400, 25))
    + line([(400, 250), (440, 215)], 5) + circ(400, 250, 7, INK) + T(170, 410, 'bulb', 's') + T(400, 365, 'pressure dial', 's')
    + ''.join(g(rect(-5, -85, 10, 85, '#ffffff', 5) + rect(-2.5, -60, 5, 60, '#d9382b', 2) + circ(0, 6, 11, '#d9382b'), 548 + 46 * k, 470) for k in range(5)) + rect(520, 445, 240, 40, '#e6d3b0', 6)
    + T(640, 360, 'glass thermometers', 's') + T(170, 110, 'gas thermometer', 't') + T(640, 110, 'waiting to be checked', 's')
    + T(170, 150, 'closed rigid bulb of gas', 's'))

# ---------- floating term.33 neutron star on spoon ----------
spoon = lambda x, y: line([(x - 40, y), (x + 150, y + 10)], 14, 'stroke="#b8c0cc"') + el(x - 40, y, 50, 30, '#cfd6df')
out['sci.states.floating-and-sinking.L5__term.33'] = wrap(
    spoon(150, 330) + circ(115, 280, 36, '#fff7c2') + circ(115, 280, 22, '#ffffff') + ''.join(line([(115 + 46 * math.cos(math.radians(a)), 280 + 46 * math.sin(math.radians(a))), (115 + 62 * math.cos(math.radians(a)), 280 + 62 * math.sin(math.radians(a)))], 3, 'stroke="#f2c230"') for a in range(0, 360, 45))
    + T(115, 200, 'neutron star', 's') + circ(520, 300, 36, '#7a828f') + T(520, 360, 'iron lump', 's')
    + T(400, 70, 'Same size. Very different mass.', 't') + T(400, 440, 'a spoonful of neutron star outweighs', 's') + T(400, 475, 'anything we can make', 's'))

# ---------- liquids-up-close term.0, term.4 ----------
import random
rnd = random.Random(3)
def drop(cx, cy, s): return f'<path class="o" d="M{cx},{cy-70*s} C{cx+20*s},{cy-30*s} {cx+55*s},{cy+10*s} {cx},{cy+60*s} C{cx-55*s},{cy+10*s} {cx-20*s},{cy-30*s} {cx},{cy-70*s}Z" fill="#8fd0f2"/>'
out['sci.states.liquids-up-close.L5__term.0'] = wrap(
    drop(160, 300, 1.6) + T(160, 460, 'a drop of water', 's') + arrow(270, 300, 400, 300)
    + zoom(590, 300, 190, ''.join(bead(int(590 + 150 * math.cos(a) * math.sqrt(r)), int(300 + 150 * math.sin(a) * math.sqrt(r)), 14, '#5aa0dc') for a, r in ((rnd.random() * 6.28, rnd.random()) for _ in range(34))))
    + T(590, 540, 'zoomed in: a crowd of tiny dots', 's'))
cube_faces = [('#e0453a', 'top'), ('#4a90c8', 'front'), ('#7bbf4e', 'side')]
def cube(x, y, s, cols):
    return poly([(x, y), (x + s, y), (x + s + s * .5, y - s * .5), (x + s * .5, y - s * .5)], cols[0]) + rect(x, y, s, s, cols[1], 2) + poly([(x + s, y), (x + s * 1.5, y - s * .5), (x + s * 1.5, y + s * .5), (x + s, y + s)], cols[2])
out['sci.states.liquids-up-close.L5__term.4'] = wrap(
    cube(150, 280, 170, ['#e0453a', '#4a90c8', '#7bbf4e']) + cube(500, 280, 170, ['#e8c53a', '#e8883a', '#9a6bc8'])
    + T(270, 500, 'three faces coloured', 's') + T(620, 500, 'then the other three', 's') + T(400, 80, 'A cube has six faces', 't') + arrow(340, 450, 440, 450))

# ---------- particles ----------
# term.10 Brownian
b = zoom(400, 300, 230, '')
for (x, y), r in (((330, 260), 30), ((470, 350), 26), ((400, 200), 22)):
    b += circ(x, y, r, '#fff0b8')
for pts in (((330, 260), (350, 290), (310, 305), (340, 330)), ((470, 350), (440, 330), (455, 305), (425, 290)), ((400, 200), (425, 215), (405, 240), (430, 255))):
    b += line(pts, 3, 'stroke="#c0392b"')
b += ''.join(bead(x, y, 7, '#5aa0dc') for x, y in ((280, 200), (300, 360), (390, 300), (520, 270), (500, 420), (370, 400), (270, 300), (420, 120), (330, 160), (560, 330)))
b += ''.join(arrow(x1, y1, x2, y2) for x1, y1, x2, y2 in ((282, 190, 300, 238), (518, 262, 497, 275), (328, 385, 345, 340)))
out['sci.states.particles.L5__term.10'] = wrap(b + T(400, 565, 'red trails: the jerky tremble', 's') + T(180, 60, 'fat drop', 's') + arrow(210, 70, 300, 230) + T(630, 100, 'water particles', 's') + arrow(600, 115, 530, 265))
# term.13 convection in tumbler
b = rect(250, 120, 300, 370, '#bfe4f6', 12) + rect(236, 120, 14, 370, '#f08a6a', 3) + '<path class="o n" d="M250,100 L250,490 L550,490 L550,100"/>'
b += curve('M268 450 Q262 300 280 170') + curve('M300 150 Q380 120 410 190') + curve('M410 215 Q425 330 400 420') + curve('M385 450 Q330 478 290 468')
b += line([(440, 140), (450, 210), (432, 280), (452, 350), (430, 420)], 5, 'stroke="#d63384"')
out['sci.states.particles.L5__term.13'] = wrap(b + T(140, 300, 'warm wall', 't') + T(140, 335, '(red tint)', 's') + T(400, 560, 'pink thread of dye shows the flow', 's'))
# term.14 sweet tea
b = tumbler(250, 300, 180, 230, '#b9743c', .75).replace('class="o n"', 'class="o n" style="stroke-width:6"')
b += ''.join(arrow(340, 400, x, y) for x, y in ((470, 240), (480, 300), (470, 360)))
cx, cy = 620, 300
mix = zoom(cx, cy, 150, ''.join(bead(int(cx + d * math.cos(a)), int(cy + d * math.sin(a)), 11, c) for (a, d, c) in ((k * 0.8, 20 + (k * 37) % 100, ('#5aa0dc', '#8a5a2a', '#ffffff')[k % 3]) for k in range(30))))
out['sci.states.particles.L5__term.14'] = wrap(b + mix + circ(110, 130, 22, '#ffffff') + rect(80, 160, 60, 14, '#b8c0cc', 6) + T(110, 105, 'sugar', 's') + el(130, 520, 40, 18, '#4f7d35', -20) + T(130, 570, 'tea leaf', 's')
    + circ(520, 520, 9, '#5aa0dc') + T(535, 527, 'water', 's', 'start') + circ(520, 550, 9, '#8a5a2a') + T(535, 557, 'tea', 's', 'start') + circ(620, 520, 9, '#ffffff') + T(635, 527, 'sugar', 's', 'start') + T(620, 85, 'zoomed in', 's'))
# term.33 magnet filings
b = g(rect(-300, -190, 600, 380, '#ffffff', 4) , 400, 335, 1, -3)
for k in range(1, 5):
    b += f'<ellipse cx="400" cy="335" rx="{110+k*45}" ry="{k*42}" fill="none" stroke="#6b6f7a" stroke-width="{4.5-k*.5}" stroke-dasharray="2 6" stroke-linecap="round"/>'
b += bar_magnet(400, 335, 240, 50)
out['sci.states.particles.L5__term.33'] = wrap(b + T(400, 50, 'magnet under paper, iron filings on top', 's') + T(400, 570, 'field: lines run end to end, even far away', 's') + T(400, 410, 'magnet', 's') + T(690, 335, 'iron filings', 's') + arrow(640, 330, 580, 335))

# ================= the very small: atoms =================
A = 'sci.the-very-small.atoms.L5__'
def atom_zoom(cx, cy, r, cols, n, seed):
    rr = random.Random(seed); b = ''
    for _ in range(n):
        a = rr.random() * 6.283; d = (r - 22) * math.sqrt(rr.random()); b += circ(int(cx + d * math.cos(a)), int(cy + d * math.sin(a)), 11, rr.choice(cols))
    return zoom(cx, cy, r, b)
out[A + 'term.4'] = wrap(
    ''.join(g(thing, x, 120) + T(x, 230, nm, 's') + arrow(x, 245, x, 300) + atom_zoom(x, 400, 105, cols, n, sd) for x, thing, nm, cols, n, sd in (
        (140, el(0, 0, 55, 25, '#f4ecd0', -15) + el(0, 0, 40, 14, '#fff8e1', -15), 'rice', ('#e8c97a', '#7a8fa8', '#c9a45a'), 24, 1),
        (400, drop(0, 10, 1.1), 'water', ('#e0453a', '#ffffff'), 24, 2),
        (660, circ(0, 0, 26, '#e8b923'), 'gold', ('#e8b923',), 22, 3)))
    + T(400, 555, 'atoms: different mixes make different things', 's'))
out[A + 'term.20'] = wrap(
    circ(600, 180, 90, '#ffd23f') + T(600, 190, 'Sun', 't') + T(600, 255, 'more mass than... no: ', 's').replace('more mass than... no: ', '')
    + rect(120, 430, 40, 60, '#8a93a8', 3) + rect(170, 400, 50, 90, '#9aa4ba', 3) + rect(230, 440, 40, 50, '#8a93a8', 3) + rect(280, 410, 45, 80, '#9aa4ba', 3) + rect(335, 450, 35, 40, '#8a93a8', 3)
    + circ(245, 330, 40, '#fff7c2') + circ(245, 330, 24, '#ffffff') + T(245, 275, 'neutron star', 's') + T(245, 540, 'about 20 km wide: fits over a city', 's')
    + T(600, 320, 'Sun: far bigger across', 's') + T(600, 355, 'but the neutron star', 's') + T(600, 385, 'has more mass than the Sun', 's') + T(400, 60, 'Small across, huge in mass', 't'))
# term.19 white dwarf teaspoon
out[A + 'term.19'] = wrap(
    line([(60, 330), (300, 340)], 14, 'stroke="#b8c0cc"') + el(110, 325, 60, 32, '#cfd6df') + circ(112, 300, 24, '#ffffff') + ''.join(line([(112 + 32 * math.cos(math.radians(a)), 300 + 32 * math.sin(math.radians(a))), (112 + 46 * math.cos(math.radians(a)), 300 + 46 * math.sin(math.radians(a)))], 3, 'stroke="#f2c230"') for a in range(0, 360, 45))
    + T(150, 230, 'white dwarf', 't') + T(180, 400, 'one teaspoon of it', 's')
    + ''.join(rect(440 + (k % 2) * 150, 470 - (k // 2) * 62, 140, 56, '#5a6272', 6) + f'<text class="s" x="{510 + (k % 2) * 150}" y="{507 - (k // 2) * 62}" text-anchor="middle" style="fill:#fff;stroke:none">1 tonne</text>' for k in range(6))
    + T(520, 170, 'weighs several tonnes', 't') + T(400, 560, 'the star itself is only Earth-sized', 's'))
# term.32 pion, term.34 pentaquark, term.35 proton spin
def qb(x, y, f, lab, r=30, tc=INK): return circ(x, y, r, f) + text(x, y + 8, lab, 't')
out[A + 'term.32'] = wrap(
    qb(250, 300, '#e0453a', '+', 50) + qb(550, 300, '#4a90c8', '-', 50) + line([(300, 290), (500, 290)], 10, 'stroke="#e8c53a"') + line([(300, 315), (500, 315)], 10, 'stroke="#e8c53a"')
    + T(250, 400, 'quark', 't') + T(550, 400, 'antiquark', 't') + '<line x1="400" y1="130" x2="400" y2="470" stroke="#9b6bc8" stroke-width="3" stroke-dasharray="10 8"/>'
    + T(400, 110, 'mirror twins: opposite charge signs', 's') + T(400, 510, 'pion: one pair', 't') + T(400, 550, 'held together by a short band', 's'))
cols5 = ['#e0453a', '#4a90c8', '#7bbf4e', '#e8c53a', '#9a6bc8']
out[A + 'term.34'] = wrap(
    f'<ellipse class="o" cx="200" cy="300" rx="130" ry="130" fill="#fff6e0" stroke-dasharray="3 0"/>' + ''.join(qb(200 + 55 * math.cos(a), 300 + 55 * math.sin(a), cols5[i], '', 28) for i, a in enumerate([k * 1.2566 + .3 for k in range(5)]))
    + T(200, 480, 'one tight bag?', 's')
    + f'<ellipse class="o n" cx="560" cy="250" rx="100" ry="90" stroke-dasharray="10 8"/>' + f'<ellipse class="o n" cx="620" cy="380" rx="90" ry="70" stroke-dasharray="10 8"/>'
    + ''.join(qb(x, y, cols5[i], '', 28) for i, (x, y) in enumerate([(525, 220), (590, 220), (555, 285), (595, 375), (650, 385)]))
    + T(400, 60, 'pentaquark: five quarks', 't') + T(560, 480, 'or a three and a two?', 's') + T(400, 560, 'scientists still ask: how are they held?', 's') + T(400, 320, '?', 't').replace('x="400"', 'x="400"'))
# term.36 radius, term.38 hydrogen wave, term.40 carbon, term.45 atom gap, term.8 hall
out[A + 'term.36'] = wrap(
    circ(210, 300, 110, '#f4a3a3') + line([(210, 300), (320, 300)], 5) + T(265, 285, 'radius', 's') + T(210, 460, 'proton', 't')
    + f'<circle cx="590" cy="300" r="180" fill="#d7e9fb" stroke="{INK}" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round"/>' + circ(590, 300, 8, '#f4a3a3') + line([(590, 300), (770, 300)], 4, 'stroke="#4a90c8"') + f'<line x1="590" y1="300" x2="770" y2="300" stroke="#4a90c8" stroke-width="4" stroke-dasharray="10 8"/>'
    + T(590, 255, 'rough radius', 's') + T(590, 520, 'atom: only a rough number', 's') + T(400, 60, 'proton and atom: two very different sizes', 't'))
wave = 'M60 260 ' + ' '.join(f'q40,-70 80,0 t80,0' for _ in range(1)) + ''
w = f'<path d="M80,250 ' + ''.join('q35,-60 70,0 t70,0 ' for _ in range(5)) + f'" fill="none" stroke="#e0453a" stroke-width="7"/>'
out[A + 'term.38'] = wrap(
    rect(40, 200, 90, 130, '#fff1f8', 20) + circ(85, 265, 28, '#ff8fb8') + T(85, 365, 'hydrogen', 's') + w
    + ''
    + arrow(185, 190, 255, 190) + arrow(185, 190, 115, 190) + '<line x1="115" y1="170" x2="115" y2="210" stroke="#1f2440" stroke-width="2"/><line x1="255" y1="170" x2="255" y2="210" stroke="#1f2440" stroke-width="2"/>'
    + T(185, 150, 'one wavelength', 's') + T(540, 150, 'red light', 't')
    + rect(60, 440, 680, 60, '#f6d56b', 4) + ''.join(f'<line x1="{80+k*13}" y1="440" x2="{80+k*13}" y2="{462 if k%5==0 else 452}" stroke="{INK}" stroke-width="2"/>' for k in range(50)) + T(400, 540, 'wavelength: 656 nanometres, on a ruler of very fine ticks', 's'))
def nucleus(cx, cy, calm=True):
    b = ''
    for x, y, c in ((-14, -8, '#e0453a'), (10, -14, '#cfd6df'), (14, 10, '#e0453a'), (-10, 14, '#cfd6df')): b += circ(cx + x, cy + y, 16, c)
    return b
out[A + 'term.40'] = wrap(
    f'<circle cx="200" cy="300" r="140" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="4 8"/>' + f'<circle cx="600" cy="300" r="140" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="4 8"/>'
    + nucleus(190, 300) + line([(150, 260), (130, 250)], 4) + line([(150, 340), (130, 355)], 4) + line([(235, 270), (270, 250)], 5, 'stroke="#e0453a"') + circ(285, 245, 10, '#f2c230') + arrow(235, 330, 280, 360)
    + nucleus(600, 300) + T(200, 500, 'carbon-14: radioactive', 's') + T(600, 500, 'carbon-12: steady', 's') + T(200, 120, 'nucleus shaking,', 's') + T(200, 148, 'sends out a ray and a particle', 's') + T(600, 120, 'nucleus calm and still', 's') + T(400, 570, 'same element, different nuclei', 't'))
out[A + 'term.45'] = wrap(
    circ(400, 300, 230, '#f2f4fb').replace('cy="300"','cy="290"') + f'<circle cx="400" cy="300" r="230" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="3 9"/>' + circ(400, 300, 6, '#e0453a')
    + ''.join(bead(int(400 + 215 * math.cos(a)), int(300 + 215 * math.sin(a)), 9, '#4a90c8') for a in (0.3, 1.2, 3.0, 4.3, 5.4))
    + ''.join(f'<path d="M{400+30*math.cos(a)},{300+30*math.sin(a)} Q{400+110*math.cos(a+.5)},{300+110*math.sin(a+.5)} {400+190*math.cos(a)},{300+190*math.sin(a)}" fill="none" stroke="#9aa4ba" stroke-width="2.5" stroke-dasharray="6 6"/>' for a in (0.2, 1.3, 2.3, 3.4, 4.5, 5.6))
    + T(400, 280, 'nucleus', 's') + T(400, 560, 'wide gap: no pieces of matter,', 's') + T(400, 588, 'only fields (faint curves)', 's') + T(130, 60, 'electrons at the edge', 's', 'start'))
out[A + 'term.8'] = wrap(
    poly([(40, 180), (760, 180), (760, 460), (40, 460)], '#efe3c8') + poly([(40, 460), (760, 460), (690, 540), (110, 540)], '#d8c8a4') + f'<polyline class="o n" points="40,180 40,460 110,540 690,540 760,460 760,180"/>'
    + ''.join(dot(int(100 + (k * 97) % 600), int(215 + (k * 53) % 230), 3, '#7a98c8') for k in range(60)) + circ(400, 320, 3, '#e0453a')
    + T(400, 90, 'atom stretched across an 8 metre hall', 't') + T(400, 130, 'a faint cloud of electrons fills it', 's') + arrow(560, 250, 410, 316) + T(580, 235, 'nucleus: as thin as a hair', 's') + T(400, 580, 'an empty hall, with one hair-thin speck', 's'))

UP, DN = '#e0453a', '#4a90c8'
def nbeads(cx, cy, cols, r=26):
    pos = ((cx, cy - r * .9), (cx - r, cy + r * .7), (cx + r, cy + r * .7))
    return ''.join(circ(x, y, r * .8, c) for (x, y), c in zip(pos, cols))
def decay(title_l, title_r):
    return (nbeads(150, 270, (UP, DN, DN), 44) + T(150, 390, title_l, 't') + T(150, 185, 'up, down, down', 's')
        + arrow(280, 270, 480, 270) + T(380, 240, 'weak force', 's') + T(380, 315, 'a down becomes up', 's')
        + nbeads(620, 270, (UP, UP, DN), 44) + T(620, 390, title_r, 't') + T(620, 185, 'up, up, down', 's')
        + circ(560, 500, 14, '#2d2d36') + arrow(575, 505, 650, 540) + T(560, 470, 'electron', 's') + circ(330, 500, 8, '#cfd6df') + arrow(318, 505, 250, 540) + T(330, 470, 'neutrino', 's')
        + T(400, 590, 'beads: up = red, down = blue', 's'))
out[A + 'term.31'] = wrap(decay('neutron', 'proton'))
out[A + 'expl.18'] = wrap(decay('neutron', 'proton'))
# expl.14 strong force
out[A + 'expl.14'] = wrap(
    rect(180, 240, 440, 120, '#ffe9a8', 50, 0, 'opacity=".9"') + circ(260, 300, 42, '#e0453a') + circ(540, 300, 42, '#e0453a') + circ(350, 300, 36, '#f4f4f4') + circ(450, 300, 36, '#f4f4f4')
    + T(260, 310, '+', 't') + T(540, 310, '+', 't') + arrow(215, 190, 150, 190) + arrow(585, 190, 650, 190)
    + T(400, 150, 'two protons push apart', 't') + T(400, 440, 'strong force: thick short bands hold them', 's') + T(260, 400, 'proton', 's') + T(540, 400, 'proton', 's') + T(400, 520, 'neutrons (white) sit in between', 's'))
# expl.15 binding energy balance
def pan_(cx, y, beads_):
    return line([(cx - 90, y), (cx + 90, y)], 5) + beads_
out[A + 'expl.15'] = wrap(
    poly([(400, 240), (360, 500), (440, 500)], '#8a93a8') + rect(330, 500, 140, 22, '#6b7280', 6)
    + line([(140, 330), (660, 300)], 8) + circ(400, 315, 12, INK)
    + line([(140, 330), (110, 410), (170, 410), (140, 330)], 3) + line([(660, 300), (630, 380), (690, 380), (660, 300)], 3)
    + el(140, 412, 70, 12, '#cfd6df') + el(660, 382, 70, 12, '#cfd6df')
    + ''.join(circ(110 + 26 * k, 392, 13, c) for k, c in enumerate(('#e0453a', '#f4f4f4', '#e0453a', '#f4f4f4')))
    + circ(660, 342, 30, '#e0453a') + circ(646, 350, 14, '#f4f4f4') + circ(675, 354, 14, '#f4f4f4') + circ(660, 326, 14, '#e0453a')
    + line([(710, 300), (740, 270)], 4, 'stroke="#f2c230"') + line([(715, 330), (750, 330)], 4, 'stroke="#f2c230"')
    + T(140, 470, 'separate: heavier', 't') + T(660, 440, 'joined: slightly lighter', 't') + T(400, 120, 'the missing mass went out as energy', 't') + T(400, 570, 'four loose beads vs the same four tied together', 's'))
# expl.19 pentaquark (same idea as term.34, as two ways)
out[A + 'expl.19'] = wrap(
    circ(200, 300, 130, '#fff6e0') + ''.join(qb(200 + 55 * math.cos(a), 300 + 55 * math.sin(a), cols5[i], '', 28) for i, a in enumerate([k * 1.2566 + .3 for k in range(5)]))
    + T(200, 480, 'one bag?', 't') + f'<ellipse class="o n" cx="590" cy="260" rx="95" ry="80" stroke-dasharray="10 8"/>' + f'<ellipse class="o n" cx="620" cy="400" rx="85" ry="60" stroke-dasharray="10 8"/>'
    + ''.join(qb(x, y, cols5[i], '', 28) for i, (x, y) in enumerate([(555, 235), (620, 235), (585, 290), (595, 395), (650, 405)])) + T(400, 330, '?', 't')
    + T(620, 510, 'or a pair of clumps?', 't') + T(400, 60, 'pentaquark: five quarks', 't') + T(400, 575, 'scientists are still working out which', 's'))
# expl.21 proton decay tank
b = rect(160, 110, 480, 380, '#bfe4f6', 16)
for k in range(5):
    for j in range(4): b += circ(200 + k * 100, 150 + j * 100, 16, '#fff1a0')
out[A + 'expl.21'] = wrap(rect(20, 70, 760, 480, '#a9a39a', 10) + b + T(400, 330, '?', 't').replace('class="t"', 'class="t" style="font-size:90px"') + T(400, 45, 'water tank deep under a mountain', 't') + T(700, 580, 'light sensors', 's') + T(400, 580, 'does a proton ever fall apart?', 's', 'middle') + T(110, 580, 'water', 's'))

# ================= light as particles =================
L = 'sci.the-very-small.light-as-particles.L5__'
def sticker(cx, cy, glow=False):
    return (f'<circle cx="{cx}" cy="{cy}" r="72" fill="#b8ff6a" opacity=".5"/>' if glow else '') + rect(cx - 44, cy - 44, 88, 88, '#9bd65a' if glow else '#5a6b4a', 14)
def lamp(cx, cy, r, col, ray):
    return circ(cx, cy, r, col) + ''.join(line([(cx + (r + 6) * math.cos(a), cy + (r + 6) * math.sin(a) + 0), (cx + (r + 40) * math.cos(a), cy + (r + 40) * math.sin(a))], 4, f'stroke="{ray}"') for a in (1.2, 1.57, 1.94))
out[L + 'summary'] = wrap(
    lamp(200, 130, 70, '#e0453a', '#e0453a') + sticker(200, 400) + T(200, 500, 'big red lamp: dark', 't') + T(200, 540, 'the sticker stays dark', 's')
    + lamp(600, 130, 28, '#4a90c8', '#4a90c8') + sticker(600, 400, True) + T(600, 500, 'small blue light: glows', 't') + T(600, 540, 'the sticker glows green', 's')
    + T(400, 580, 'colour of the light matters, not how big the lamp is', 's'))
def scratchcoin(x, y, marks): 
    return coin(x, y, 56) + ''.join(line([(x + a, y + b), (x + c, y + d)], 3) for a, b, c, d in marks)
out[L + 'roots.0'] = wrap(
    scratchcoin(110, 220, [(-30, -20, -10, -10), (10, 20, 30, 30)]) + T(110, 320, 'this one', 's') + scratchcoin(260, 220, [(-30, 25, -5, 10), (0, -30, 25, -20), (20, 10, 35, 25)]) + T(260, 320, 'that one', 's')
    + T(185, 380, 'coins: this one, that one', 't') + '<line x1="400" y1="100" x2="400" y2="500" stroke="#9aa4ba" stroke-width="3" stroke-dasharray="10 8"/>'
    + ''.join(circ(520 + k * 150, 150, 18, '#ffd23f') + line([(520 + k * 150, 175), (520 + k * 150, 300)], 4, 'stroke="#ffd23f"') + rect(496 + k * 150, 330, 50, 34, '#ffffff', 4, 0, 'stroke-dasharray="6 4"') for k in range(2))
    + ''.join(arrow(520 + k * 150, 195, 520 + k * 150, 280) for k in range(2)) + T(595, 420, 'photons: no name tags', 't') + T(400, 560, 'coins can be told apart; photons cannot', 's'))
out[L + 'term.22'] = wrap(
    ''.join(circ(110 + k * 140, 200, 36, '#ffd23f') for k in range(2)) + T(180, 300, 'photons:', 't') + T(180, 335, 'indistinguishable', 't')
    + '<line x1="400" y1="100" x2="400" y2="500" stroke="#9aa4ba" stroke-width="3" stroke-dasharray="10 8"/>'
    + scratchcoin(500, 200, [(-30, -20, -10, -10), (10, 20, 30, 30)]) + scratchcoin(660, 200, [(-30, 25, -5, 10), (0, -30, 25, -20), (20, 10, 35, 25)])
    + arrow(500, 330, 500, 270).replace('y1="330"', 'y1="320"') + T(580, 360, 'coins: different scratches', 't') + T(400, 560, 'no scratch to tell two photons apart', 's'))
# term.14 drop of water
out[L + 'term.14'] = wrap(
    f'<path class="o" d="M120,420 Q200,300 280,420 Z" fill="#7bbf4e"/>' + drop(200, 360, 1.0).replace('#8fd0f2', '#bfe4f6') + el(60, 500, 20, 10, '#e8c98a') + T(60, 540, 'sand grain', 's') + T(200, 465, 'drop of water', 's')
    + arrow(260, 330, 400, 230) + zoom(560, 190, 130, ''.join(bead(int(560 + d * math.cos(a)), int(190 + d * math.sin(a)), 9, c) for a, d, c in ((k * 0.9, 20 + (k * 29) % 85, ('#5aa0dc', '#ffffff')[k % 2]) for k in range(26))))
    + arrow(600, 330, 640, 400) + zoom(660, 480, 85, ''.join(bead(int(660 + d * math.cos(a)), int(480 + d * math.sin(a)), 7, c) for a, d, c in ((k * 1.7, 12 + (k * 19) % 50, ('#5aa0dc', '#ffffff')[k % 2]) for k in range(14))))
    + T(560, 35, 'zoom in: atoms', 's') + T(400, 585, 'countless tiny atoms in one drop', 's'))
# term.18 pencil graphite
out[L + 'term.18'] = wrap(
    g(rect(0, -14, 280, 28, '#f2c230', 4) + poly([(280, -14), (340, 0), (280, 14)], '#f5d7a1') + poly([(325, -4), (340, 0), (325, 4)], INK) + rect(-24, -14, 24, 28, '#e8838f', 3), 40, 480, 1, -6)
    + line([(120, 540), (600, 520)], 6, 'stroke="#6b6f7a"') + T(300, 575, 'pencil line', 's') + arrow(450, 515, 520, 400)
    + zoom(600, 250, 170, ''.join(g(poly([(-45, 0), (0, -20), (45, 0), (0, 20)], '#8a93a8') + ''.join(circ(dx, dy, 6, '#2d2d36') for dx, dy in ((-24, 0), (0, -10), (24, 0), (0, 10), (0, 0))), x, y, 1, r) for x, y, r in ((520, 200, -15), (630, 190, 10), (570, 290, 5), (680, 280, -20), (500, 290, 15))))
    + T(600, 40, 'graphite flakes', 's') + T(600, 480, 'each flake: linked carbon atoms', 's') + T(200, 420, 'sharpened pencil', 's'))
# term.36 bottles on balance
def bottle(x, y, full): return rect(x - 30, y - 100, 60, 100, '#e8f6ff', 12) + (rect(x - 26, y - 70, 52, 66, '#8fd0f2', 8) if full else '') + rect(x - 12, y - 125, 24, 28, '#4a90c8', 4)
out[L + 'term.36'] = wrap(
    poly([(400, 250), (370, 500), (430, 500)], '#8a93a8') + rect(330, 500, 140, 22, '#6b7280', 6) + line([(120, 340), (680, 260)], 8) + circ(400, 300, 12, INK)
    + line([(120, 340), (90, 420)], 3) + line([(120, 340), (150, 420)], 3) + el(120, 422, 65, 12, '#cfd6df') + bottle(120, 410, True)
    + line([(680, 260), (650, 340)], 3) + line([(680, 260), (710, 340)], 3) + el(680, 342, 65, 12, '#cfd6df') + bottle(680, 330, False)
    + T(120, 480, 'full bottle: more mass', 's') + T(630, 410, 'empty bottle: less mass', 's') + T(400, 570, 'the full bottle sinks lower', 't') + T(400, 70, 'weighing water', 't'))
# expl.2 ultraviolet catastrophe graph
hump = 'M120,490 C150,480 200,160 300,150 C400,145 480,330 700,460'
out[L + 'expl.2'] = wrap(
    line([(100, 500), (100, 90)], 5) + line([(100, 500), (740, 500)], 5) + f'<path d="{hump}" fill="none" stroke="#e0453a" stroke-width="7"/>'
    + '<path d="M112,60 C118,230 180,170 300,140 C400,135 480,320 700,450" fill="none" stroke="#4a90c8" stroke-width="5" stroke-dasharray="12 9"/>'
    + T(60, 300, 'light', 's').replace('x="60"', 'x="55"') + T(420, 545, 'wavelength  (short  to  long)', 's') + T(600, 330, 'real hump', 't') + T(130, 50, 'predicted: endless ultraviolet', 't', 'start').replace('y="50"', 'y="45"')
    + '<text class="s" x="140" y="530" text-anchor="start">short</text><text class="s" x="680" y="530" text-anchor="end">long</text>')

# expl.4 dune, expl.11 detectors, expl.13 laser chain, expl.16 half mirror, expl.17 lamp-leaf, expl.19 stairs
dune = '<path class="o" d="M60,430 C200,430 260,200 400,190 C540,200 600,430 740,430 Z" fill="#e8c98a"/>'
out[L + 'expl.4'] = wrap(
    dune + T(400, 120, 'from far: looks smooth', 't') + arrow(520, 260, 570, 250).replace('x2="570"', 'x2="610"') + zoom(620, 235, 90, ''.join(circ(int(620 + 28 * (k % 4) - 42 + (k // 4 % 2) * 14), int(235 + 26 * (k // 4) - 52), 12, '#e8c98a') for k in range(16)))
    + T(400, 500, '6.626 × 10⁻³⁴', 't') + T(400, 545, "Planck's constant: the size of the tiny steps", 's') + T(620, 360, 'tiny steps (grains)', 's'))
def detector(x, y): return rect(x - 45, y - 55, 90, 110, '#8a93a8', 12) + circ(x, y - 15, 22, '#e8f6ff') + el(x, y + 40, 18, 10, '#f2c230') + T(x, y + 100, 'detector', 's')
out[L + 'expl.11'] = wrap(
    detector(110, 300) + detector(690, 300) + circ(400, 300, 28, '#d9b44a') + T(400, 365, 'target', 's')
    + arrow(370, 300, 175, 300) + arrow(430, 300, 625, 300) + ''.join(line([(110 + 30 * a, 215), (110 + 40 * a, 190)], 4, 'stroke="#f2c230"') for a in (-1, 0, 1)) + ''.join(line([(690 + 30 * a, 215), (690 + 40 * a, 190)], 4, 'stroke="#f2c230"') for a in (-1, 0, 1))
    + clock(400, 130, 50) + T(400, 215, 'same instant', 't') + T(400, 540, 'both bells ring together', 's'))
def wp(x, y, c='#ffd23f', s=1): return f'<path d="M{x-24*s},{y} q{8*s},{-24*s} {16*s},0 t{16*s},0 t{16*s},0" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'
out[L + 'expl.13'] = wrap(
    circ(110, 300, 36, '#7a98c8') + T(110, 370, 'atom', 's') + wp(70, 220, '#ffd23f') + T(110, 200, '1', 't') + arrow(160, 300, 220, 300)
    + ''.join(wp(250, 285 + k * 30) for k in range(2)) + T(270, 250, '2', 't') + arrow(330, 300, 380, 300)
    + ''.join(wp(400, 240 + k * 28) for k in range(4)) + T(420, 215, '4', 't') + arrow(480, 300, 530, 300)
    + ''.join(wp(550 + (k % 2) * 80, 220 + (k // 2) * 28) for k in range(8)) + T(640, 190, '8: a narrow laser beam', 't') + T(400, 520, 'one photon passes; two identical photons leave. Again and again.', 's'))
out[L + 'expl.16'] = wrap(
    wp(60, 330) + arrow(130, 330, 250, 330) + T(110, 380, 'photon', 's') + g(rect(-6, -110, 12, 220, '#a8d8f0', 3), 300, 330, 1, 45) + T(300, 470, 'half mirror', 's')
    + arrow(330, 330, 520, 330) + arrow(300, 295, 300, 150).replace('y1="295"', 'y1="285"') + rect(530, 280, 100, 100, '#8a93a8', 10) + circ(580, 330, 24, '#ffe66b') + T(580, 420, 'one click only', 't')
    + rect(250, 40, 100, 100, '#8a93a8', 10).replace('y="40"', 'y="45"') + circ(300, 95, 24, '#d9dde6')
    + T(600, 90, 'one detector lit,', 's') + T(600, 120, 'the other stays dark', 's') + T(400, 560, 'a photon is not a wave that splits in two', 's'))
out[L + 'expl.17'] = wrap(
    circ(120, 250, 55, '#ffe66b') + ''.join(line([(120 + 70 * math.cos(a), 250 + 70 * math.sin(a)), (120 + 95 * math.cos(a), 250 + 95 * math.sin(a))], 4, 'stroke="#f2c230"') for a in (0, .8, 1.6, 2.4, 3.2, 4, 4.8, 5.6)) + T(120, 390, 'lamp', 's')
    + leaf(660, 250, 90, 50, -20) + T(660, 390, 'leaf', 's') + '<line x1="230" y1="250" x2="560" y2="250" stroke="#7a828f" stroke-width="5" stroke-dasharray="8 12"/>' + T(395, 235, '?', 't').replace('class="t"', 'class="t" style="font-size:80px"').replace('y="235"', 'y="320"')
    + rect(30, 440, 190, 50, '#ffd9a0', 8) + T(125, 472, 'one step given', 's') + rect(580, 440, 190, 50, '#cfe9c4', 8) + T(675, 472, 'one step taken', 's') + T(400, 560, 'what happens in the gap between?', 's'))
out[L + 'expl.19'] = wrap(
    ''.join(poly([(60 + k * 100, 500 - k * 55), (160 + k * 100, 500 - k * 55), (160 + k * 100, 555 - k * 55), (60 + k * 100, 555 - k * 55)], '#cfd6df') + text(110 + k * 100, 535 - k * 55, 'h', 't') for k in range(5))
    + f'<ellipse cx="610" cy="110" rx="170" ry="70" fill="#e6ecf5" opacity=".9"/>' + T(610, 140, '?', 't').replace('class="t"', 'class="t" style="font-size:90px"') + T(400, 590, 'light climbs only in whole steps of h: energy comes in packets', 's'))

# ================= antimatter =================
M = 'sci.the-very-small.antimatter.L5__'
def star(cx, cy, R, f='#ffe66b'):
    pts = [(cx + (R if k % 2 == 0 else R * .45) * math.sin(k * math.pi / 8), cy - (R if k % 2 == 0 else R * .45) * math.cos(k * math.pi / 8)) for k in range(16)]
    return poly([(round(x), round(y)) for x, y in pts], f)
out[M + 'summary'] = wrap(
    rect(40, 450, 360, 36, '#b8c0cc', 6) + g(el(0, 0, 100, 32, '#f2d23a', -8) + el(-36, -6, 44, 9, '#fff0a0', -8) + circ(-98, -8, 7, '#6b4a2a'), 200, 415)
    + T(200, 525, 'banana', 't') + circ(290, 385, 10, '#9b6bc8') + T(300, 345, 'antimatter dot', 's') + arrow(305, 378, 430, 305)
    + circ(720, 300, 10, '#4a90c8') + T(700, 265, 'electron', 's') + arrow(700, 300, 580, 300)
    + star(505, 300, 55) + T(505, 395, 'faint flash', 's') + arrow(505, 240, 505, 170) + arrow(505, 360, 505, 430).replace('y2="430"', 'y2="450"')
    + T(640, 150, 'two rays fly off', 's') + T(640, 178, 'in opposite directions', 's') + T(400, 570, 'a banana gives off a few antimatter dots, harmlessly', 's'))
def board(body): return rect(40, 40, 720, 520, '#2f4f46', 14) + rect(40, 40, 720, 520, 'none', 14, 0, 'style="stroke:#a07a4a;stroke-width:10"') + body
def chalk(x, y, s, size=34, a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:600 {size}px sans-serif;fill:#f4f1e6">{s}</text>'
out[M + 'expl.3'] = wrap(board(
    chalk(400, 110, '√4 = ?', 40) + line([(290, 150), (200, 220)], 4, 'stroke="#f4f1e6"') + line([(510, 150), (600, 220)], 4, 'stroke="#f4f1e6"') + chalk(180, 260, 'plus 2', 34) + chalk(620, 260, 'minus 2', 34)
    + chalk(400, 340, "Dirac's equation", 36) + line([(330, 365), (230, 430)], 4, 'stroke="#f4f1e6"') + line([(470, 365), (570, 430)], 4, 'stroke="#f4f1e6"')
    + chalk(210, 470, 'electron', 34) + f'<ellipse cx="590" cy="465" rx="110" ry="36" fill="none" stroke="#f4f1e6" stroke-width="3" stroke-dasharray="8 7"/>' + chalk(590, 475, 'anti-electron?', 28)))
out[M + 'expl.6'] = wrap(
    poly([(250, 230), (225, 470), (275, 470)], '#8a93a8') + rect(190, 470, 120, 20, '#6b7280', 6) + line([(70, 230), (430, 230)], 7) + circ(250, 230, 11, INK)
    + line([(70, 230), (45, 300), (95, 300), (70, 230)], 3) + line([(430, 230), (405, 300), (455, 300), (430, 230)], 3) + el(70, 302, 55, 10, '#cfd6df') + el(430, 302, 55, 10, '#cfd6df')
    + circ(70, 280, 20, '#4a90c8') + circ(430, 280, 20, '#e0453a') + T(70, 350, '1 g matter', 's') + T(430, 350, '1 g antimatter', 's') + T(250, 70, 'matter meets antimatter', 't')
    + star(250, 170, 45) + T(250, 560, 'bright flash', 't')
    + ''.join(rect(570 + 45 * (k % 3), 400 - 50 * (k // 3), 36, 40, '#f2b04a', 3) + poly([(566 + 45 * (k % 3), 400 - 50 * (k // 3)), (588 + 45 * (k % 3), 380 - 50 * (k // 3)), (610 + 45 * (k % 3), 400 - 50 * (k // 3))], '#c0392b') for k in range(6))
    + rect(555, 140, 180, 150, '#ffffff', 6).replace('y="140"', 'y="130"') + T(645, 175, 'one year', 's') + T(645, 250, '365', 't').replace('class="t"', 'class="t" style="font-size:70px"') + T(645, 560, 'a small town, lit for a year', 's'))
# antimatter flat-lays
out[M + 'flow.a1'] = wrap(table(
    circ(180, 200, 100, '#d5dbe3') + f'<circle cx="180" cy="200" r="76" fill="none" stroke="#9aa4ba" stroke-width="4"/>' + T(180, 340, 'steel plate (or small mirror)', 's')
    + paper(330, 90, 150, 190, -3, False) + ''.join(circ(375 + 30 * (k % 3), 140 + 30 * (k // 3), 5, INK) for k in range(9)) + f'<path d="M375,140 Q405,110 435,140 T405,200 T375,170" fill="none" stroke="#fff" stroke-width="0"/>'
    + line([(375, 140), (435, 140), (435, 200), (375, 200), (375, 140)], 3, 'stroke="#c0392b"') + T(405, 320, 'kolam on paper', 's')
    + clock(640, 190, 70) + T(640, 300, 'clock face', 's')
    + paper(120, 400, 170, 140, 3) + pencil(340, 480, -10, 150) + T(215, 570, 'paper and pencil', 's').replace('215', '250')))
out[M + 'flow.a3'] = wrap(table(
    paper(60, 60, 330, 330, -2, False) + T(225, 240, 'large sheet of paper', 's') + circ(520, 160, 90, '#d5dbe3') + f'<circle cx="520" cy="160" r="68" fill="none" stroke="#9aa4ba" stroke-width="4"/>' + T(520, 290, 'plate or bowl', 's')
    + ruler(430, 330, 300, -5) + T(580, 410, 'ruler', 's') + pencil(100, 470, -8, 180) + T(200, 540, 'pencil', 's') + clock(640, 460, 55) + T(640, 540, 'clock face', 's')))
# ================= other units =================
Dk = 'sci.story-of-universe.dark-matter-and-energy.L5__'
def spiral(cx, cy, R, arms=2, rot=0, f=('#ffe9a8', '#fff6d0')):
    b = el(cx, cy, R, R, '#1f2a5a')
    for arm in range(arms):
        pts = []
        for i in range(40):
            t = i / 39; ang = rot + arm * math.pi + t * 4.2; r = 14 + t * (R - 30)
            pts.append((round(cx + r * math.cos(ang)), round(cy + r * math.sin(ang))))
        b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="#ffe9a8" stroke-width="16" stroke-linecap="round" opacity=".9"/>'
    return b + circ(cx, cy, 20, '#fff6d0')
out[Dk + 'term.5'] = wrap(spiral(400, 300, 230) + T(400, 575, 'a spiral galaxy seen face-on: two arms of stars', 's') + T(400, 40, 'spiral galaxy', 't'))
b = circ(400, 300, 240, '#3a3f78').replace('class="o"', 'class="o" style="stroke-dasharray:3 9" opacity=".95"')
b += ''.join(g(el(0, 0, 14, 6, '#ffe9a8', k * 40) + dot(0, 0, 3, '#fff6d0'), x, y, 1) for k, (x, y) in enumerate(((340, 260), (440, 300), (380, 360), (460, 230), (320, 330), (400, 220), (490, 340), (350, 300), (430, 380), (300, 250), (410, 290), (370, 420), (520, 270), (470, 410), (330, 400))))
out[Dk + 'term.12'] = wrap(b + T(400, 40, 'a galaxy cluster', 't') + T(400, 575, 'many galaxies inside a large faint ball (dark matter halo)', 's') + T(400, 590, '', 's'))
out[Dk + 'flow.e1'] = wrap(table(
    ruler(60, 300, 480, 0) + g(poly([(0, 0), (40, 40), (-40, 40)], '#8a93a8'), 300, 340, 1.2) + T(300, 440, 'balance point', 's')
    + rect(90, 220, 440, 30, '#f2c230', 4).replace('y="220"', 'y="160"') + T(310, 140, 'flat-sided pencil', 's').replace('310', '300')
    + ''.join(coin(610 + 40 * (k % 2) * 1, 120 + k * 38 - (k % 2) * 0, 22) for k in range(0))
    + ''.join(coin(80 + 48 * k, 520, 22) for k in range(10)) + T(300, 575, '10 coins of one kind', 's')
    + rect(600, 120, 110, 100, '#ffffff', 4) + T(655, 250, 'thin paper', 's') + paper(600, 300, 130, 160, 4) + pencil(610, 500, -6, 100) + T(660, 570, 'paper and pencil', 's')))
out[Dk + 'flow.a3'] = wrap(table(
    ''.join(rect(60 + 140 * k, 90 + 20 * (k % 2), 120, 150, '#ffffff', 8, -4 + 4 * k) + T(120 + 140 * k, 180 + 20 * (k % 2), 'card', 's') for k in range(3)) + T(260, 290, 'explanation cards from the lesson', 's')
    + paper(80, 340, 170, 160, -3) + pencil(300, 440, -10, 160) + T(190, 550, 'paper and a pencil', 's').replace('190', '250') + clock(620, 420, 80) + T(620, 535, 'timer or phone clock', 's')))
Fu = 'sci.story-of-universe.fate-of-universe.L5__'
def thermo(x, top, bot, h=190, lvl=.55):
    return rect(x - 9, top, 18, h, '#ffffff', 9) + rect(x - 5, top + h * (1 - lvl), 10, h * lvl, '#d9382b', 4) + circ(x, top + h + 6, 16, '#d9382b')
out[Fu + 'term.20'] = wrap(
    rect(90, 300, 150, 120, '#b8c0cc', 12) + el(165, 305, 75, 18, '#b9743c') + thermo(165, 120, 0, 175) .replace('', '') + T(165, 460, 'tea', 't')
    + rect(430, 80, 320, 380, '#f3e2bd', 10) + thermo(590, 120, 0, 175) + T(590, 500, 'room', 't')
    + f'<path d="M260,300 q60,-30 120,0" fill="none" stroke="#e8743b" stroke-width="5" stroke-dasharray="4 8" opacity=".5"/>' + f'<path d="M270,340 q60,-20 110,0" fill="none" stroke="#e8743b" stroke-width="4" stroke-dasharray="4 8" opacity=".3"/>'
    + T(400, 560, 'same everywhere: nothing more happens', 's') + T(400, 50, 'both at exactly the same level', 't'))
Ga = 'sci.story-of-universe.galaxies-and-big-bang.L5__'
out[Ga + 'term.23'] = wrap(
    rect(0, 0, 800, 600, '#1f2a5a', 0) + spiral(630, 220, 110, 2, 0.5) + circ(660, 170, 7, '#ffffff') + ''.join(line([(660 + 14 * math.cos(a), 170 + 14 * math.sin(a)), (660 + 24 * math.cos(a), 170 + 24 * math.sin(a))], 3, 'stroke="#fff"') for a in (0, 1.57, 3.14, 4.7)) + T(660, 95, 'dim pulsing star', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
    + g(rect(-45, -14, 90, 28, '#8a93a8', 6) + rect(40, -10, 40, 20, '#6b7280', 3), 120, 420, 1, -25) + rect(100, 420, 60, 120, '#6b7280', 4)
    + '<path d="M180,380 Q300,360 380,440" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 8"/>' + rect(380, 440, 330, 46, '#f6d56b', 4) + ''.join(f'<line x1="{400+k*20}" y1="440" x2="{400+k*20}" y2="{460 if k%5==0 else 452}" stroke="{INK}" stroke-width="2"/>' for k in range(16))
    + T(545, 530, 'far', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:none"') + T(230, 340, 'infer: dimmer means farther', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"'))

# ---- phase maps, water, solids-liquids-gases, atoms extras ----
Ph = 'sci.states.phase-maps.L5__'
out[Ph + 'term.10'] = wrap(
    rect(60, 130, 240, 300, '#b8c0cc', 24) + rect(80, 150, 200, 260, '#dfe5ec', 16) + ''.join(el(120 + 60 * (k % 3), 230 + 60 * (k // 3), 22, 9, '#5ea04a', 30 * (k - 2)) for k in range(6))
    + T(180, 100, 'steel pressure vessel', 's') + T(180, 460, 'whole green tea leaves', 's') + T(180, 490, 'supercritical carbon dioxide', 's')
    + line([(300, 280), (480, 280)], 12, 'stroke="#8fd0f2"') + arrow(320, 255, 470, 255) + T(390, 235, 'shiny fluid', 's')
    + rect(480, 220, 150, 190, '#b8c0cc', 20) + rect(496, 300, 118, 94, '#dfe5ec', 10) + ''.join(dot(515 + 14 * k, 380 - (k % 2) * 8, 5, '#8a5a2a') for k in range(7)) + T(555, 455, 'second tank:', 's') + T(555, 485, 'brown caffeine specks', 's'))
out[Ph + 'term.32'] = wrap(
    rect(260, 40, 280, 30, '#6b7280', 4) + line([(400, 70), (400, 130)], 10) + rect(300, 130, 200, 36, '#8a93a8', 4) + rect(320, 215, 160, 120, '#cfeaf8', 6) + rect(320, 335, 160, 20, '#6b7280', 3)
    + f'<path class="o n" d="M340,167 q-25,12 0,24 t0,24 t0,0 M460,167 q25,12 0,24 t0,24" style="stroke-width:6"/>' + arrow(400, 90, 400, 120).replace('y1="90"', 'y1="80"') 
    + T(400, 30, '', 's') + T(620, 100, 'very big push', 't') + T(620, 270, 'ice', 't') + arrow(560, 265, 490, 270)
    + rect(60, 330, 80, 100, '#ffffff', 10) + rect(90, 270, 18, 120, '#ffffff', 9).replace('y="270"', 'y="280"') + rect(94, 345, 10, 40, '#d9382b', 4) + T(170, 470, 'thermometer: just below 0', 's') 
    + T(400, 520, 'ice melts only a little below 0', 't') + T(400, 570, 'under a huge squeeze (heavy press with a thick spring)', 's'))
W = 'sci.states.properties-of-water.L5__'
def tadpole(x, y, rot, headcol='#4a90c8'):
    return g(circ(0, 0, 11, headcol) + line([(10, 0), (46, 6), (60, -2)], 4), x, y, 1, rot)
out[W + 'term.31'] = wrap(
    el(400, 520, 300, 40, '#b8c0cc') + rect(100, 300, 600, 220, '#bfe4f6', 10) + el(400, 300, 300, 40, '#cfeaf8')
    + el(400, 440, 200, 36, '#d5dbe3').replace('<ellipse class="o"', '<ellipse class="o"')
    + f'<ellipse class="o" cx="400" cy="400" rx="55" ry="32" fill="#f2c230"/>'
    + ''.join(tadpole(400 + 70 * math.cos(a), 400 + 42 * math.sin(a), math.degrees(a) + 180) for a in (0, 0.9, 1.9, 2.7, 3.5, 4.4, 5.3))
    + T(400, 90, 'soap pulls grease off the plate', 't') + T(200, 200, 'water-loving end', 's') + arrow(240, 215, 340, 330).replace('y2="330"', 'y2="360"') + T(640, 200, 'grease-loving end', 's') + arrow(590, 215, 470, 380)
    + T(400, 480, 'grease', 's') + T(400, 580, 'greasy plate in a wash tub', 's'))
S5 = 'sci.states.solids-liquids-gases.L5__'
dark_kolam = lambda cx, cy, sp: ''.join(circ(cx + sp * (i - 2), cy + sp * (j - 2), 6, '#ffffff') for i in range(5) for j in range(5) if (i + j) % 2 == 0)[:0]
def kolam(cx, cy, sp=44):
    pts = [(cx + sp * dx, cy + sp * dy) for dx, dy in ((0, -2), (1, -1), (2, 0), (1, 1), (0, 2), (-1, 1), (-2, 0), (-1, -1), (0, -1), (1, 0), (0, 1), (-1, 0), (0, 0))]
    cyc = [(cx + sp * dx, cy + sp * dy) for dx, dy in ((0, -2), (1, -1), (2, 0), (1, 1), (0, 2), (-1, 1), (-2, 0), (-1, -1), (0, -2))]
    inner = [(cx + sp * dx, cy + sp * dy) for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0), (0, -1))]
    return f'<polyline points="{" ".join(f"{x},{y}" for x, y in cyc)}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' + f'<polyline points="{" ".join(f"{x},{y}" for x, y in inner)}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' + ''.join(dot(x, y, 8, '#fff') for x, y in set(cyc + inner + [(cx, cy)]))
if __name__=='__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
