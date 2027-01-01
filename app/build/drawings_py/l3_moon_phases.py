"""The pictures of the Moon phases and eclipses lesson (sci.sky.moon-phases.L3). In every one the lit side of the Moon
faces the Sun, and the Moon is shown as it looks from India (a growing Moon lit on the right).
python3 app/build/drawings_py/l3_moon_phases.py <out dir>   writes <key>.svg; render with render_svg.js and add with
app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, circ, line, poly
from l45_h4 import rect, path
from l5_two_strands import big
O = sys.argv[1]
SKY, LIT, DARK, PALE, YEL, RED, INK, SKIN = '#27305e', '#fbf1c7', '#121735', '#fff6e0', '#ffd84a', '#d23c2a', '#1f2440', '#c98f63'
def lt(x, y, s, size=26, col=PALE, a='middle'): return big(x, y, s, size, col, a)
def bg(col=SKY, stars=True):
    s = f'<rect width="800" height="600" fill="{col}"/>'
    return s + (''.join(f'<circle cx="{(k*173+40)%800}" cy="{(k*97+75)%600}" r="{1.5+(k%2)}" fill="#8f98c9"/>' for k in range(26)) if stars else '')
def arrow(x1, y1, x2, y2, col=PALE, w=5, dash=''):
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: (x2 - 16 * math.cos(a + d), y2 - 16 * math.sin(a + d))
    st = f'stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {st} {dash}/>'
            f'<polyline points="{p(.5)[0]:.0f},{p(.5)[1]:.0f} {x2},{y2} {p(-.5)[0]:.0f},{p(-.5)[1]:.0f}" {st}/>')
def curve(d, col=PALE, w=5): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashc(cx, cy, r, col='#8f98c9'): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="8 9"/>'
def sun(x, y, r=55):
    rays = ''.join(f'<line x1="{x+math.cos(a)*(r+9):.0f}" y1="{y+math.sin(a)*(r+9):.0f}" x2="{x+math.cos(a)*(r+26):.0f}" y2="{y+math.sin(a)*(r+26):.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 6 for k in range(12)])
    return rays + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YEL}" stroke="#f2a516" stroke-width="4"/>'
def rays(ys, x1=18, x2=92, label=True, ly=None):
    return ''.join(arrow(x1, y, x2, y, YEL, 6) for y in ys) + (lt((x1 + x2) / 2 + 12, ly or ys[0] - 24, 'sunlight', 24, YEL) if label else '')
def earth(x, y, r, night=True):
    b = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4a90d9"/>'
    b += ''.join(f'<ellipse cx="{x+dx*r:.0f}" cy="{y+dy*r:.0f}" rx="{rx*r:.0f}" ry="{ry*r:.0f}" fill="#6fbf4a"/>' for dx, dy, rx, ry in ((-.3, -.3, .32, .24), (.25, .2, .3, .34), (-.35, .4, .2, .15)))
    if night: b += f'<path d="M{x},{y-r} A{r},{r} 0 0 1 {x},{y+r} Z" fill="#121735" opacity=".6"/>'
    return b + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="3"/>'
def moon_top(x, y, r, lit=180):
    """the Moon seen from above: the half towards `lit` (degrees on the screen, 180 = left, where the Sun is) is bright"""
    return (f'<g transform="translate({x} {y}) rotate({lit})"><circle r="{r}" fill="#3d4678"/><path d="M0,{-r} A{r},{r} 0 0 1 0,{r} Z" fill="{LIT}"/>'
            f'<circle r="{r}" fill="none" stroke="#aab3e6" stroke-width="3"/></g>')
def moon_view(x, y, r, deg, left=False, rot=0, dark='#3d4678'):
    """the Moon as we see it. deg is how far it has gone from new Moon: 0 new, 90 half, 180 full. Lit on the right unless left."""
    rx = abs(r * math.cos(math.radians(deg)))
    shape = '' if deg <= 0 else f'<path d="M0,{-r} A{r},{r} 0 0 1 0,{r} A{rx:.1f},{r} 0 0 {0 if deg < 90 else 1} 0,{-r} Z" fill="{LIT}"/>'
    if deg >= 180: shape = f'<circle r="{r}" fill="{LIT}"/>'
    spots = ''.join(f'<circle cx="{a*r:.0f}" cy="{b*r:.0f}" r="{c*r:.0f}" fill="#000" opacity=".07"/>' for a, b, c in ((-.3, -.25, .22), (.3, -.35, .16), (.25, .3, .24), (-.35, .4, .12)))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({-1 if left else 1} 1)"><circle r="{r}" fill="{dark}"/>{shape}'
            f'<g clip-path="circle({r}px at 0 0)">{spots}</g><circle r="{r}" fill="none" stroke="#aab3e6" stroke-width="3"/></g>')
def save(key, body): open(f'{O}/{key}.svg', 'w').write(wrap(body))
def place(k, cx, cy, R): a = math.radians(180 + 45 * k); return (cx + R * math.cos(a), cy - R * math.sin(a))
VIEW = [(0, False), (45, False), (90, False), (135, False), (180, False), (135, True), (90, True), (45, True)]
NAMES = ['new Moon', 'crescent', 'half Moon', 'gibbous', 'full Moon', 'gibbous', 'half Moon', 'crescent']

# card 0: the Sun lights half of the Moon
b = bg() + lt(400, 52, 'The Sun lights half of the Moon', 34) + sun(95, 320, 62) + rays((270, 320, 370), 185, 300, ly=236) + moon_top(540, 320, 135)
b += lt(470, 505, 'bright half', 28, YEL) + lt(470, 538, 'faces the Sun', 24) + lt(620, 505, 'dark half', 28, '#aab3e6') + lt(630, 538, 'faces away', 24)
save('expl.0.0', b)
b = bg() + lt(400, 52, 'Day side and night side', 34) + sun(90, 300, 58) + rays((200, 300, 400), 176, 250, ly=166)
b += earth(400, 215, 88) + lt(338, 338, 'day', 26, YEL) + lt(462, 338, 'night', 26, '#aab3e6') + lt(400, 112, 'Earth', 28)
b += moon_top(620, 440, 58) + lt(580, 536, 'day', 26, YEL) + lt(664, 536, 'night', 26, '#aab3e6') + lt(620, 366, 'Moon', 28)
save('expl.0.1', b + lt(120, 560, 'Not to scale.', 23, '#aab3e6'))

# card 1: three places, and what we see from each
def from_above(key, title, k, foot):
    cx, cy, R = 300, 300, 150; mx, my = place(k, cx, cy, R)
    b = bg() + lt(400, 52, title, 34) + rays((230, 300, 370), 14, 74, ly=197) + dashc(cx, cy, R) + earth(cx, cy, 38, False) + lt(cx + 84 if k == 2 else cx, cy + 9 if k == 2 else cy + 72, 'Earth', 24)
    a = math.atan2(my - cy, mx - cx)
    b += arrow(cx + 50 * math.cos(a), cy + 50 * math.sin(a), mx - 44 * math.cos(a), my - 44 * math.sin(a), '#ff9d8a', 4, 'stroke-dasharray="7 7"') + moon_top(mx, my, 30)
    b += lt(*[(mx, my - 46), (mx + 78, my + 9), (mx, my + 62)][k // 2], 'Moon', 24)
    b += lt(cx + 24, cy - 58, 'we look this way', 23, '#ff9d8a')
    b += rect(555, 170, 225, 300, '#fff6e0', 14) + big(667, 212, 'From the Earth', 25) + big(667, 244, 'we see', 25) + f'<circle cx="667" cy="355" r="88" fill="{SKY}"/>' + moon_view(667, 355, 72, *VIEW[k])
    save(key, b + lt(400, 560, foot, 27, YEL))
from_above('expl.1.0', 'New Moon', 0, 'The bright half faces away from us')
from_above('expl.1.1', 'Half Moon', 2, 'We see half of the bright half')
from_above('expl.1.2', 'Full Moon', 4, 'The whole bright half faces us')

# card 2: the eight places, and the eight shapes
cx, cy, R = 430, 322, 165
b = bg() + lt(400, 46, 'Eight places on the Moon’s path', 33) + rays((290, 322, 354), 14, 70, ly=410) + dashc(cx, cy, R) + earth(cx, cy, 42, False) + lt(cx, cy + 76, 'Earth', 24)
LAB = [(234, 330, 'end'), (282, 500, 'end'), (430, 552, 'middle'), (582, 492, 'start'), (638, 330, 'start'), (582, 172, 'start'), (430, 104, 'middle'), (282, 166, 'end')]
for k in range(8):
    x, y = place(k, cx, cy, R); b += moon_top(x, y, 25) + lt(LAB[k][0], LAB[k][1], f'{k+1} {NAMES[k]}', 24, PALE, LAB[k][2])
save('expl.2.0', b + lt(400, 590, 'The numbers show the order the Moon reaches them', 23, YEL))
b = bg() + lt(400, 46, 'The eight shapes, seen from India', 33)
for k in range(8):
    x, y = 115 + 190 * (k % 4), (150, 385)[k // 4]; b += moon_view(x, y, 60, *VIEW[k]) + lt(x, y + 94, f'{k+1} {NAMES[k]}', 24)
b += lt(400, 288, 'growing (waxing): lit on the right', 26, YEL) + lt(400, 524, 'shrinking (waning): lit on the left', 26, YEL)
b += f'<line x1="40" y1="308" x2="760" y2="308" stroke="#8f98c9" stroke-width="2"/>'
save('expl.2.1', b)

# card 3: why two more days
S = (400, 548); E1 = (550, 170); E2 = (250, 170)
def unit(p, q): d = math.hypot(q[0] - p[0], q[1] - p[1]); return ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
u1, u2 = unit(E1, S), unit(E2, S); r = 86
b = bg() + lt(400, 44, 'Why the Moon needs two more days', 32) + sun(*S, 40) + lt(316, 566, 'Sun', 24, YEL)
b += curve('M700,268 Q400,40 100,268', '#8f98c9', 3) + arrow(118, 253, 100, 268, '#8f98c9', 3) + lt(400, 100, 'the Earth’s path', 22, '#aab3e6')
for Ec, uu in ((E1, u1), (E2, u2)):
    b += f'<line x1="{Ec[0]}" y1="{Ec[1]}" x2="{S[0]+(-uu[0])*56:.0f}" y2="{S[1]-uu[1]*56:.0f}" stroke="{YEL}" stroke-width="3" stroke-dasharray="6 8"/>' + dashc(*Ec, r) + earth(*Ec, 30, False)
b += moon_top(E1[0] + u1[0] * r, E1[1] + u1[1] * r, 19, math.degrees(math.atan2(u1[1], u1[0])))
m_old = (E2[0] + u1[0] * r, E2[1] + u1[1] * r); m_new = (E2[0] + u2[0] * r, E2[1] + u2[1] * r)
b += moon_top(*m_old, 19, math.degrees(math.atan2(u2[1], u2[0]))) + f'<circle cx="{m_new[0]:.0f}" cy="{m_new[1]:.0f}" r="19" fill="none" stroke="{PALE}" stroke-width="3" stroke-dasharray="5 5"/>'
b += curve(f'M{m_old[0]+8:.0f},{m_old[1]+24:.0f} Q{E2[0]:.0f},{E2[1]+r+34:.0f} {m_new[0]-14:.0f},{m_new[1]+22:.0f}', '#ff9d8a', 4) + arrow(m_new[0] - 24, m_new[1] + 27, m_new[0] - 12, m_new[1] + 21, '#ff9d8a', 4)
b += lt(640, 300, 'Start: new Moon', 25) + lt(640, 332, 'The Moon is between', 22, '#aab3e6') + lt(640, 358, 'the Earth and the Sun', 22, '#aab3e6')
b += lt(150, 318, '27 and a third', 25) + lt(150, 348, 'days later', 25) + lt(168, 392, 'about 2 more', 23, '#ff9d8a') + lt(168, 418, 'days to get here', 23, '#ff9d8a')
save('expl.3.0', b + lt(690, 572, 'Not to scale.', 22, '#aab3e6'))

# card 4 (and the moonrise steps): the sky at sunset, facing south
def dusk(moons, title, foot=''):
    b = ('<defs><linearGradient id="dg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#27305e"/><stop offset=".72" stop-color="#8a5a8f"/><stop offset="1" stop-color="#f3a86b"/></linearGradient></defs>'
         '<rect width="800" height="600" fill="url(#dg)"/>') + lt(400, 46, title, 32)
    sx, sy = 724, 498
    b += f'<circle cx="{sx}" cy="{sy}" r="40" fill="{YEL}"/>'
    for t, deg, lab in moons:
        x, y = 400 + 326 * math.cos(math.radians(t)), 498 - 318 * math.sin(math.radians(t)) - (34 if t == 180 else 0)
        b += moon_view(x, y, 36, deg, rot=0 if deg >= 180 else math.degrees(math.atan2(sy - y, sx - x))) + lt(x + (0 if t != 180 else (70 if len(lab) > 8 else 10)), y + (72 if t != 180 else -52), lab, 23)
    roofs = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{600-y}" fill="#1a1d3a"/>' for x, y, w in ((0, 520, 90), (90, 500, 70), (160, 530, 110), (270, 510, 60), (330, 536, 120), (450, 516, 80), (530, 534, 100), (630, 508, 66), (696, 526, 104)))
    return b + roofs + lt(76, 580, 'East', 25) + lt(400, 580, 'South', 25) + lt(728, 580, 'West', 25) + (lt(400, 100, foot, 23, YEL) if foot else '')
save('expl.4.0', dusk(((34, 40, 'day 3'), (90, 90, 'day 7'), (138, 138, 'day 11'), (180, 180, 'day 15')), 'At sunset, on four evenings', 'day 3 means 3 days after Amavasya') + lt(660, 440, 'the Sun', 23, YEL))
moonrise = dusk(((180, 180, 'the full Moon rises'),), 'Purnima, at sunset') + lt(655, 440, 'the Sun sets', 23, YEL)
save('setup.e3.0', moonrise); save('setup.a2.2', moonrise)

# card 5: the same face
def face_moon(x, y, rot):
    m = f'<circle r="40" fill="{LIT}" stroke="#aab3e6" stroke-width="3"/><circle cx="14" cy="-12" r="11" fill="#b9b08a"/><circle cx="8" cy="16" r="8" fill="#b9b08a"/><circle cx="-16" cy="4" r="5" fill="#d8cfa4"/>'
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot})">{m}<line x1="40" y1="0" x2="64" y2="0" stroke="{RED}" stroke-width="7"/><polygon points="62,-14 62,14 88,0" fill="{RED}"/></g>'
def faces(key, title, turn, foot):
    cx, cy, R = 400, 310, 185
    b = bg() + lt(400, 46, title, 32) + dashc(cx, cy, R) + earth(cx, cy, 46, False) + lt(cx, cy + 80, 'Earth', 24)
    for k in range(4):
        x, y = place(2 * k, cx, cy, R); b += face_moon(x, y, -90 * k if turn else 0)
        b += lt(*(x - 56, y - 34), str(k + 1), 28, YEL)
    save(key, b + lt(400, 572, foot, 25, YEL))
faces('expl.5.0', 'The Moon turns once as it goes round', True, 'The red arrow always points at the Earth')
faces('expl.5.1', 'If the Moon did not turn', False, 'The Earth would see every side in turn')

# card 6: the brake
b = bg() + lt(400, 46, 'The Earth’s pull works like a brake', 32) + earth(120, 330, 72, False) + lt(120, 440, 'Earth', 26)
b += f'<line x1="200" y1="330" x2="700" y2="330" stroke="#8f98c9" stroke-width="3" stroke-dasharray="8 9"/>' + lt(330, 312, 'line to the Earth', 22, '#aab3e6')
b += f'<g transform="translate(560 330) rotate(-24)"><ellipse rx="128" ry="86" fill="{LIT}" stroke="#aab3e6" stroke-width="4"/><circle cx="30" cy="-20" r="16" fill="#000" opacity=".08"/><circle cx="-30" cy="30" r="20" fill="#000" opacity=".08"/></g>'
b += lt(585, 338, 'young Moon', 26, INK)
b += curve('M640,212 Q560,168 470,214', '#ff9d8a', 5) + arrow(482, 206, 468, 216, '#ff9d8a', 5) + lt(560, 150, 'the Moon turns this way', 24, '#ff9d8a')
b += arrow(436, 392, 352, 362, YEL, 6) + lt(300, 468, 'the Earth pulls', 24, YEL) + lt(300, 498, 'this bulge back', 24, YEL) + f'<line x1="330" y1="442" x2="392" y2="384" stroke="{YEL}" stroke-width="2"/>'
b += lt(612, 500, 'bulge', 24) + f'<line x1="585" y1="478" x2="470" y2="388" stroke="{PALE}" stroke-width="2"/>'
save('expl.6.0', b + lt(400, 572, 'The bulge is drawn much bigger than it is.', 23, '#aab3e6'))

# card 8: earthshine
b = bg() + lt(400, 46, 'The path of earthshine', 34) + sun(78, 330, 52) + lt(78, 432, 'Sun', 26, YEL)
b += earth(610, 410, 70) + lt(610, 520, 'Earth', 26) + f'<g transform="translate(400 170)"><circle r="56" fill="#6a73a8"/><path d="M0,-56 A56,56 0 0 0 0,56 Z" fill="{LIT}"/><circle r="56" fill="none" stroke="#aab3e6" stroke-width="3"/></g>' + lt(400, 96, 'Moon', 26)
b += arrow(150, 342, 528, 398, YEL, 6) + arrow(560, 346, 462, 208, '#bfe0ff', 5) + arrow(478, 196, 590, 336, '#bfe0ff', 5, 'stroke-dasharray="9 8"')
for n, x, y in ((1, 330, 350), (2, 486, 288), (3, 560, 262)): b += f'<circle cx="{x}" cy="{y}" r="17" fill="{PALE}"/>' + big(x, y + 9, str(n), 24)
b += lt(574, 150, 'dark part,', 23, '#aab3e6', 'start') + lt(574, 178, 'faintly lit', 23, '#aab3e6', 'start') + f'<line x1="568" y1="160" x2="440" y2="170" stroke="#aab3e6" stroke-width="2"/>'
b += lt(210, 520, '1 sunlight falls on the Earth', 23, PALE, 'middle') + lt(210, 548, '2 the Earth bounces it to the Moon', 23) + lt(210, 576, '3 the Moon bounces it back to us', 23)
save('expl.8.0', b)

# card 9: the giant crash
HOT = '#e8743b'
b = bg() + lt(400, 46, 'How the Moon was probably made', 32)
b += circ(140, 270, 62, HOT) + circ(50, 172, 30, '#f0c23a') + arrow(78, 200, 100, 224, PALE, 5) + lt(150, 180, 'Theia', 24) + lt(140, 278, 'Earth', 24, INK)
ring = [(400 + 112 * math.cos(a), 270 + 42 * math.sin(a), 7 + (k % 3) * 2) for k, a in enumerate([j * math.pi / 9 + .17 for j in range(18)])]
b += ''.join(circ(x, y, r, '#f0c23a') for x, y, r in ring if y < 270) + circ(400, 270, 62, HOT) + ''.join(circ(x, y, r, '#f0c23a') for x, y, r in ring if y >= 270)
b += f'<polygon points="352,222 372,236 364,212 388,224 380,198" fill="{YEL}"/>'
b += circ(650, 270, 62, HOT) + f'<ellipse cx="650" cy="270" rx="118" ry="60" fill="none" stroke="#8f98c9" stroke-width="3" stroke-dasharray="8 9"/>' + circ(650, 270, 62, HOT) + circ(752, 300, 21, '#c9c9d1')
b += lt(740, 352, 'Moon', 22)
for x, n, a, c in ((140, '1', 'Theia hits the Earth', 'from the side'), (400, '2', 'Hot rock is thrown', 'out into a ring'), (650, '3', 'The rock gathers', 'into the Moon')):
    b += f'<circle cx="{x}" cy="392" r="18" fill="{PALE}"/>' + big(x, 401, n, 24) + lt(x, 446, a, 23) + lt(x, 474, c, 23)
b += f'<line x1="268" y1="130" x2="268" y2="500" stroke="#8f98c9" stroke-width="2"/><line x1="528" y1="130" x2="528" y2="500" stroke="#8f98c9" stroke-width="2"/>'
save('expl.9.0', b + lt(400, 556, 'Not to scale.', 23, '#aab3e6'))

# cards 10 to 13: the shadows, seen from the side
def bigsun(): return f'<circle cx="-30" cy="300" r="150" fill="{YEL}" stroke="#f2a516" stroke-width="5"/>' + big(58, 310, 'Sun', 28)
b = bg() + lt(400, 46, 'A solar eclipse', 34) + bigsun() + f'<polygon points="400,276 400,324 598,303 598,297" fill="#0b0e24"/>' + moon_top(400, 300, 24) + earth(680, 300, 84) + f'<circle cx="599" cy="300" r="7" fill="#0b0e24"/>'
b += rays((150, 450), 150, 260, ly=124) + lt(400, 250, 'Moon', 26) + lt(680, 420, 'Earth', 26) + lt(468, 372, 'the Moon’s shadow', 24, '#aab3e6') + f'<line x1="480" y1="350" x2="500" y2="308" stroke="#aab3e6" stroke-width="2"/>'
b += lt(520, 160, 'the Sun is covered', 24, YEL) + lt(520, 190, 'only for people here', 24, YEL) + f'<line x1="560" y1="200" x2="596" y2="290" stroke="{YEL}" stroke-width="2"/>'
save('expl.10.0', b + lt(400, 560, 'Not to scale.', 23, '#aab3e6'))
def earth_shadow(x=300, r=70, x2=800, h2=46): return f'<polygon points="{x},{300-r} {x},{300+r} {x2},{300+h2} {x2},{300-h2}" fill="#0b0e24"/>'
b = bg() + lt(400, 46, 'A lunar eclipse', 34) + bigsun() + earth_shadow() + earth(300, 300, 70) + f'<circle cx="610" cy="300" r="22" fill="#5a2a22" stroke="#aab3e6" stroke-width="3"/>'
b += rays((150, 450), 150, 240, ly=124) + lt(300, 410, 'Earth', 26) + lt(610, 236, 'Moon', 26) + lt(520, 410, 'the Earth’s shadow', 24, '#aab3e6') + f'<line x1="500" y1="386" x2="480" y2="336" stroke="#aab3e6" stroke-width="2"/>'
save('expl.11.0', b + lt(400, 560, 'Not to scale.', 23, '#aab3e6'))
b = bg() + lt(400, 46, 'Why the Moon turns red', 34) + earth_shadow(290, 92, 800, 70) + f'<circle cx="290" cy="300" r="108" fill="#9fd4ff" opacity=".45"/>' + earth(290, 300, 92)
for s in (-1, 1):
    y = 300 + s * 100
    b += f'<line x1="20" y1="{y}" x2="290" y2="{y}" stroke="{YEL}" stroke-width="6" stroke-linecap="round"/>' + arrow(290, y, 622, 300 + s * 22, '#ff5a3c', 6)
b += f'<circle cx="660" cy="300" r="40" fill="#a8452f" stroke="#aab3e6" stroke-width="3"/>' + lt(660, 380, 'Moon', 26) + lt(110, 170, 'sunlight', 25, YEL) + lt(290, 452, 'Earth', 26)
b += lt(470, 150, 'the air bends the light', 24, '#bfe0ff') + f'<line x1="400" y1="160" x2="330" y2="200" stroke="#bfe0ff" stroke-width="2"/>' + lt(520, 470, 'only red light gets through', 24, '#ff9d8a')
save('expl.12.0', b + lt(400, 560, 'Not to scale.', 23, '#aab3e6'))
b = bg() + lt(400, 46, 'Above, through or below', 34) + bigsun() + earth_shadow(270, 56, 800, 40) + earth(270, 300, 56) + lt(270, 396, 'Earth', 26)
b += moon_view(540, 160, 30, 180) + f'<circle cx="540" cy="300" r="30" fill="#5a2a22" stroke="#aab3e6" stroke-width="3"/>' + moon_view(540, 440, 30, 180)
b += lt(588, 152, 'passes above:', 23, PALE, 'start') + lt(588, 180, 'no eclipse', 23, PALE, 'start') + lt(588, 250, 'goes through', 23, YEL, 'start') + lt(588, 278, 'the shadow:', 23, YEL, 'start') + lt(588, 306, 'an eclipse', 23, YEL, 'start') + lt(588, 432, 'passes below:', 23, PALE, 'start') + lt(588, 460, 'no eclipse', 23, PALE, 'start')
b += lt(410, 380, 'shadow', 23, '#aab3e6')
save('expl.13.0', b + lt(400, 560, 'Not to scale.', 23, '#aab3e6'))
b = bg() + lt(400, 46, 'The two paths cross at two points', 33)
b += f'<ellipse cx="400" cy="320" rx="265" ry="62" fill="none" stroke="{YEL}" stroke-width="7"/><ellipse cx="400" cy="320" rx="265" ry="140" fill="none" stroke="{PALE}" stroke-width="7"/>' + earth(400, 320, 34, False)
b += circ(135, 320, 15, RED) + circ(665, 320, 15, RED) + lt(62, 330, 'Rahu', 28, '#ff9d8a') + lt(738, 330, 'Ketu', 28, '#ff9d8a')
b += lt(400, 244, 'the Sun’s path in the sky', 23, YEL) + lt(400, 160, 'the Moon’s path', 23) + lt(400, 506, 'Earth', 23) + f'<line x1="400" y1="482" x2="400" y2="358" stroke="{PALE}" stroke-width="2"/>'
save('expl.13.1', b + lt(400, 560, 'An eclipse can happen only near Rahu or Ketu', 25, YEL))

# card 19: one point that both go round
X = 338
b = bg() + lt(400, 46, 'One point that both go round', 33) + earth(250, 320, 120, False) + dashc(X, 320, 88, PALE) + circ(250, 320, 6, PALE)
b += f'<path d="M{X-14},306 L{X+14},334 M{X+14},306 L{X-14},334" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>'
b += f'<path d="M700,120 A370,370 0 0 1 700,520" fill="none" stroke="#8f98c9" stroke-width="3" stroke-dasharray="8 9"/>' + moon_view(708, 320, 33, 180)
b += lt(250, 476, 'Earth', 26) + lt(708, 390, 'Moon', 26) + lt(470, 180, 'the point both go round', 24, '#ff9d8a') + f'<line x1="440" y1="192" x2="{X+8}" y2="304" stroke="#ff9d8a" stroke-width="2"/>'
b += lt(150, 140, 'the centre of the Earth', 23) + f'<line x1="170" y1="152" x2="246" y2="312" stroke="{PALE}" stroke-width="2"/>'
b += lt(560, 500, 'the Moon’s big circle', 23, '#aab3e6') + lt(300, 556, 'The Earth’s centre goes round the small circle', 23, '#aab3e6')
save('expl.19.0', b + lt(700, 572, 'Not to scale.', 22, '#aab3e6'))

# card 20: three eclipses
b = bg() + lt(400, 46, 'The Moon in front of the Sun', 34)
for x, mr, a, c, d in ((140, 80, 'long ago', 'The Moon looked', 'bigger than the Sun'), (400, 62, 'today', 'The Moon just', 'covers the Sun'), (660, 46, 'far in the future', 'A ring of Sun', 'is left showing')):
    if mr == 62: b += ''.join(f'<line x1="{x+66*math.cos(t):.0f}" y1="{270+66*math.sin(t):.0f}" x2="{x+(92+(k%3)*12)*math.cos(t):.0f}" y2="{270+(92+(k%3)*12)*math.sin(t):.0f}" stroke="#e9ecff" stroke-width="5" stroke-linecap="round" opacity=".8"/>' for k, t in enumerate([j * math.pi / 12 for j in range(24)]))
    b += f'<circle cx="{x}" cy="270" r="60" fill="{YEL}"/><circle cx="{x}" cy="270" r="{mr}" fill="#05060f" stroke="#55608f" stroke-width="2"/>' + lt(x, 130, a, 27, YEL) + lt(x, 466, c, 23) + lt(x, 494, d, 23)
b += lt(400, 420, 'this glow is the corona', 23, '#aab3e6') + f'<line x1="430" y1="398" x2="452" y2="362" stroke="#aab3e6" stroke-width="2"/>'
save('expl.20.0', b)

# the opening question
def evening(x, deg, rot, y, lab):
    p = (f'<rect x="{x}" y="90" width="236" height="400" rx="14" fill="url(#dg)"/>' + moon_view(x + 118, y, 44, deg, rot=rot)
         + ''.join(f'<rect x="{x+a}" y="{t}" width="{w}" height="{490-t}" fill="#1a1d3a"/>' for a, t, w in ((0, 440, 60), (60, 420, 50), (110, 452, 70), (180, 432, 56))))
    return p + big(x + 118, 532, lab, 26)
b = ('<defs><linearGradient id="dg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#27305e"/><stop offset=".75" stop-color="#8a5a8f"/><stop offset="1" stop-color="#f3a86b"/></linearGradient></defs>'
     + big(400, 56, 'The same Moon, on three evenings', 33) + evening(20, 42, 60, 340, 'one evening') + evening(282, 90, 25, 200, 'a week later') + evening(544, 180, 0, 250, 'one more week'))
save('hook', b)

# steps: Make Every Moon
ROOM = '#2b2650'
def lamp(x, y, r=26): return f'<circle cx="{x}" cy="{y}" r="{r*2.6}" fill="{YEL}" opacity=".16"/>' + sun(x, y, r)
def kid_side(x, y, face=1):
    """a child from the side: head centre (x, y), looking right when face is 1"""
    return (rect(x - 26, y + 38, 52, 128, '#e8743b', 14) + rect(x - 22, y + 160, 18, 110, '#5b5f97', 6) + rect(x + 4, y + 160, 18, 110, '#5b5f97', 6)
            + circ(x, y, 34, SKIN) + f'<path class="o" d="M{x-34*face},{y+6} A34,34 0 0 {1 if face > 0 else 0} {x+8*face},{y-33} Q{x-10*face},{y-12} {x-34*face},{y+6}Z" fill="{INK}"/>')
def table(x, y, w): return rect(x, y, w, 16, '#a9794a', 4) + rect(x + 10, y + 16, 12, 520 - y - 16, '#a9794a', 2) + rect(x + w - 22, y + 16, 12, 520 - y - 16, '#a9794a', 2)
def floor(): return f'<rect x="0" y="520" width="800" height="80" fill="#1d1a3a"/>'
def torch_stack(x, top):
    return table(x - 30, 380, 150) + ''.join(rect(x - 10 + (k % 2) * 8, 380 - 26 * (k + 1), 100, 26, c, 4) for k, c in enumerate(('#d9622b', '#4aa3df', '#7ab648', '#f6c744'))) + rect(x + 26, top - 34, 24, 64 + (276 - top), '#1f2440', 5)
b = bg(ROOM, False) + floor() + lt(400, 46, 'Set up in a dark room', 33) + torch_stack(70, 250) + lamp(130, 250, 18)
b += kid_side(560, 250, -1) + f'<line x1="534" y1="300" x2="446" y2="226" stroke="{SKIN}" stroke-width="16" stroke-linecap="round"/><line x1="446" y1="230" x2="430" y2="196" stroke="#f6c744" stroke-width="7" stroke-linecap="round"/>' + moon_top(420, 172, 30)
b += f'<line x1="160" y1="250" x2="520" y2="250" stroke="{YEL}" stroke-width="3" stroke-dasharray="6 9"/>' + lt(330, 300, 'lamp as high as your head', 23, YEL)
b += f'<path d="M130,548 L130,566 L560,566 L560,548" fill="none" stroke="{PALE}" stroke-width="4"/>' + lt(345, 592, 'two big steps', 24)
b += lt(250, 112, 'the ball, a little', 23) + lt(250, 140, 'above your head', 23) + lt(90, 180, 'lamp', 24, YEL)
save('setup.e1.0', b)
def kid_top(x, y, rot): return f'<g transform="translate({x} {y}) rotate({rot})"><ellipse rx="70" ry="30" fill="#e8743b" stroke="{INK}" stroke-width="4"/><circle r="44" fill="{INK}"/><polygon points="-9,-42 9,-42 0,-58" fill="{SKIN}" stroke="{INK}" stroke-width="3"/><line x1="40" y1="-18" x2="6" y2="-120" stroke="{SKIN}" stroke-width="16" stroke-linecap="round"/></g>'
b = bg(ROOM, False) + lt(400, 46, 'Keep turning: the light shrinks', 33) + lamp(95, 330, 34) + lt(95, 440, 'lamp', 26, YEL)
b += kid_top(430, 400, 0) + moon_top(436, 236, 44) + lt(430, 500, 'you, seen from above', 23)
b += lt(250, 250, 'the lamp is now', 23, YEL) + lt(250, 278, 'at your left side', 23, YEL)
b += rect(590, 130, 190, 250, '#fff6e0', 14) + big(685, 170, 'You see', 25) + f'<circle cx="685" cy="270" r="76" fill="{ROOM}"/>' + moon_view(685, 270, 62, 90, True)
save('setup.e1.3', b + lt(400, 572, 'The left half of the ball is lit', 26, YEL))
b = bg(ROOM, False) + floor() + lt(400, 46, 'Lower the ball into your shadow', 33) + torch_stack(40, 250) + lamp(100, 250, 18)
b += f'<polygon points="420,218 420,284 800,316 800,186" fill="#0f0d24"/>' + kid_side(390, 250, 1)
b += moon_top(600, 130, 30) + f'<circle cx="600" cy="250" r="30" fill="#3d4678" stroke="#aab3e6" stroke-width="3"/>' + arrow(600, 168, 600, 210, '#ff9d8a', 5)
b += f'<line x1="416" y1="300" x2="572" y2="258" stroke="{SKIN}" stroke-width="16" stroke-linecap="round"/>'
b += lt(640, 112, 'above your', 23, PALE, 'start') + lt(640, 140, 'head: lit', 23, PALE, 'start') + lt(600, 340, 'level with your head:', 23, YEL) + lt(600, 368, 'in the shadow, dark', 23, YEL) + lt(250, 180, 'the shadow of your head', 23, '#aab3e6') + f'<line x1="330" y1="190" x2="470" y2="240" stroke="#aab3e6" stroke-width="2"/>'
save('setup.e1.4', b)
# Which Shadow Is Bigger: the lime lifted out of the shadow
def ball(x, y, r): return circ(x, y, r, '#fff') + ''.join(f'<polygon points="{" ".join(f"{x+dx*r+.22*r*math.cos(a+j*1.2566):.0f},{y+dy*r+.22*r*math.sin(a+j*1.2566):.0f}" for j in range(5))}" fill="{INK}"/>' for dx, dy, a in ((0, 0, -1.57), (-.62, -.3, 0), (.62, -.3, 1), (0, .68, .5)))
b = bg(ROOM, False) + floor() + lt(400, 46, 'Lift the lime out of the shadow', 33) + torch_stack(50, 316) + f'<polygon points="126,300 126,332 800,470 800,150" fill="{YEL}" opacity=".13"/>'
b += rect(100, 298, 40, 36, '#3fb3a3', 6) + f'<polygon points="300,246 300,386 800,450 800,200" fill="#0f0d24"/>' + f'<path class="o" d="M236,400 Q300,440 364,400 Z" fill="#c9c9d1"/>' + ball(300, 330, 72)
b += f'<circle cx="590" cy="320" r="22" fill="none" stroke="#aab3e6" stroke-width="3" stroke-dasharray="6 6"/>' + arrow(590, 290, 590, 196, '#ff9d8a', 5)
b += f'<line x1="590" y1="170" x2="590" y2="250" stroke="#f6c744" stroke-width="6"/>' + circ(590, 150, 22, '#9bd14b')
b += lt(690, 140, 'lifted 15 to', 23, PALE) + lt(690, 168, '20 cm: lit', 23, PALE) + lt(540, 430, 'the football’s shadow', 23, '#aab3e6') + lt(110, 180, 'torch', 23, YEL)
save('setup.e2.3', b)
# earthshine and the daytime Moon
def day_sky(): return '<rect width="800" height="600" fill="#9fd0f2"/>'
def pale_moon(x, y, r): return moon_view(x, y, r, 140, True, 45, '#b9dcf5')
b = ('<defs><linearGradient id="dg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#27305e"/><stop offset=".75" stop-color="#8a5a8f"/><stop offset="1" stop-color="#f3a86b"/></linearGradient><clipPath id="r"><rect x="410" y="20" width="370" height="470" rx="16"/></clipPath></defs>'
     + '<rect x="20" y="20" width="370" height="470" rx="16" fill="url(#dg)"/>' + moon_view(205, 250, 92, 38, False, 50, '#6a73a8')
     + f'<g clip-path="url(#r)">{day_sky()}<rect x="410" y="410" width="370" height="80" fill="#7bbf4e"/></g>' + pale_moon(595, 210, 70)
     + big(205, 532, 'Evening: the dark part', 24) + big(205, 562, 'glows faintly', 24) + big(595, 532, 'Morning: the Moon', 24) + big(595, 562, 'in the blue sky', 24))
save('flow.a4', b)
b = day_sky() + f'<rect x="0" y="470" width="800" height="130" fill="#7bbf4e"/>' + f'<circle cx="62" cy="420" r="44" fill="{YEL}"/>' + rect(180, 250, 44, 230, '#8a5a3c', 6) + circ(202, 220, 110, '#4f9d3a') + circ(290, 280, 70, '#5fae4a')
b += pale_moon(660, 150, 46) + kid_side(430, 250, 1) + arrow(480, 236, 596, 176, RED, 5)
b += big(660, 240, 'the pale Moon', 24) + big(700, 560, 'West', 26) + big(90, 560, 'East', 26) + big(66, 360, 'the Sun', 23) + big(440, 560, 'stand in the shade', 24)
save('setup.a4.1', b)
b = day_sky() + f'<rect x="0" y="470" width="800" height="130" fill="#6b6f7d"/>' + ''.join(f'<rect x="{x}" y="530" width="60" height="8" fill="#fff"/>' for x in range(20, 800, 120))
b += rect(90, 330, 400, 150, '#f6c744', 18) + ''.join(rect(120 + k * 70, 352, 52, 50, '#cfe9f2', 6) for k in range(5)) + circ(180, 484, 34, INK) + circ(400, 484, 34, INK) + circ(180, 484, 12, '#c9c9d1') + circ(400, 484, 12, '#c9c9d1')
b += pale_moon(620, 150, 64) + big(400, 60, 'The Moon in the morning sky', 32)
save('spot.4', b)
# Eclipse Hunters board
def board(extra, foot):
    cx, cy, R = 430, 290, 180
    b = '<rect width="800" height="600" fill="#d6e4f7"/>' + sun(95, 290, 50) + big(95, 390, 'Sun', 26) + f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 9"/>' + circ(cx, cy, 52, '#4a90d9') + big(cx, cy + 9, 'Earth', 25)
    for k in range(8):
        x, y = place(k, cx, cy, R); b += rect(x - 36, y - 36, 72, 72, '#fff', 10) + f'<circle cx="{x}" cy="{y+12:.0f}" r="17" fill="{SKY}"/>' + moon_view(x, y + 12, 15, *VIEW[k]) + big(x, y - 12, str(k + 1), 24)
    return b + extra(cx, cy, R) + big(400, 572, foot, 25)
def start(cx, cy, R):
    x, y = place(0, cx, cy, R)
    return ''.join(circ(x - 52 + 0 * k, y - 60 + 26 * k + 40, 11, c) for k, c in enumerate((RED, '#3f7fd9', '#3fa34d'))) + rect(690, 450, 56, 56, '#fff', 10) + ''.join(f'<circle cx="{704+dx}" cy="{464+dy}" r="5" fill="{INK}"/>' for dx, dy in ((0, 0), (28, 0), (14, 14), (0, 28), (28, 28)))
def turn(cx, cy, R):
    x, y = place(4, cx, cy, R)
    return circ(x + 54, y, 13, RED) + f'<g transform="translate(640 470) rotate(-8)">' + rect(-62, -44, 124, 88, '#fff', 10) + big(0, -6, 'ON THE', 24) + big(0, 24, 'LINE', 24) + '</g>'
save('setup.g2.0', board(start, 'Every Moon token starts on 1, the new Moon'))
save('setup.g2.1', board(turn, 'On 1 or 5, turn over a tilt card'))
# the word card for the full Moon
b = bg('#1a1d3a') + moon_view(400, 260, 170, 180) + ''.join(f'<rect x="{x}" y="{t}" width="{w}" height="{600-t}" fill="#0d0f24"/>' for x, t, w in ((0, 500, 150), (150, 470, 110), (260, 520, 160), (420, 480, 120), (540, 510, 140), (680, 460, 120)))
b += ''.join(f'<rect x="{x}" y="{y}" width="14" height="18" fill="{YEL}"/>' for x, y in ((40, 530), (190, 500), (220, 540), (460, 510), (600, 545), (720, 490), (750, 530)))
save('term.2', b)

# ---- pictures redrawn after the check ----
CREAM, WOOD, LACQ = '#f6ecd2', '#a9794a', '#9c3b2e'
def arc_arrow(cx, cy, R, a1, a2, col=RED, w=6):
    """an arrow along a circle from angle a1 to a2 (degrees, anticlockwise on the screen when a2 > a1)"""
    pts = [(cx + R * math.cos(math.radians(a1 + (a2 - a1) * k / 24)), cy - R * math.sin(math.radians(a1 + (a2 - a1) * k / 24))) for k in range(25)]
    d = 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts[:-1])
    return curve(d, col, w) + arrow(pts[-3][0], pts[-3][1], pts[-1][0], pts[-1][1], col, w)
def bitten(x, y, r, bite, idn='bm'):
    """a full Moon with the Earth's round shadow coming on from the left: bite is how far in the shadow has come"""
    R = r * 1.9
    return (f'<defs><clipPath id="{idn}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath></defs>' + moon_view(x, y, r, 180)
            + f'<circle cx="{x-r-R+bite}" cy="{y+r*.12:.0f}" r="{R}" fill="#1b1e3c" opacity=".96" clip-path="url(#{idn})"/>')
def roof(x1, x2, y, h, col='#20243f'):
    m = (x1 + x2) / 2
    return (f'<path d="M{x1-70},{y-26} Q{x1-30},{y} {x1+10},{y} L{x2-10},{y} Q{x2+30},{y} {x2+70},{y-26} Q{x2-10},{y-h*.5:.0f} {m+70},{y-h} L{m-70},{y-h} Q{x1+10},{y-h*.5:.0f} {x1-70},{y-26} Z" fill="{col}" stroke="#0e1024" stroke-width="3"/>'
            + f'<line x1="{m-84}" y1="{y-h}" x2="{m+84}" y2="{y-h}" stroke="#0e1024" stroke-width="9" stroke-linecap="round"/>')
def lantern(x, y, s=1):
    return (f'<line x1="{x}" y1="{y-40*s}" x2="{x}" y2="{y-22*s}" stroke="#0e1024" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{46*s}" fill="{YEL}" opacity=".16"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{17*s}" ry="{22*s}" fill="#e2502f" stroke="#7a1f14" stroke-width="2"/><rect x="{x-8*s}" y="{y-26*s}" width="{16*s}" height="{5*s}" fill="#7a1f14"/><rect x="{x-8*s}" y="{y+21*s}" width="{16*s}" height="{5*s}" fill="#7a1f14"/>')
def hall(x1, x2, top, lit=()):
    b = rect(x1, top, x2 - x1, 470 - top, '#3b3a5c', 0) + ''.join(rect(x, top, 14, 470 - top, LACQ, 0) for x in (x1 + 6, x2 - 20))
    b += ''.join(rect(x, top + 50, 70, 90, '#f3c76a', 4) + ''.join(f'<line x1="{x+k*23.3:.0f}" y1="{top+50}" x2="{x+k*23.3:.0f}" y2="{top+140}" stroke="#7a5a2c" stroke-width="3"/>' for k in (1, 2)) + f'<line x1="{x}" y1="{top+95}" x2="{x+70}" y2="{top+95}" stroke="#7a5a2c" stroke-width="3"/>' for x in lit)
    return b + roof(x1, x2, top, 70)
# the story, 1: the courtyard and the first bite
b = bg('#1b1e3c') + bitten(400, 150, 88, 30) + hall(20, 250, 300, (70, 160)) + hall(550, 780, 300, (600,)) + rect(250, 380, 300, 90, '#33324f', 0)
b += f'<rect x="250" y="368" width="300" height="14" fill="#20243f"/><rect x="0" y="470" width="800" height="130" fill="#4b4a63"/>' + ''.join(f'<line x1="{x}" y1="470" x2="{x-40 if x < 400 else x+40}" y2="600" stroke="#3b3a55" stroke-width="2"/>' for x in range(80, 800, 80))
b += lantern(262, 330) + lantern(538, 330)
b += rect(300, 420, 10, 120, WOOD, 2) + rect(420, 420, 10, 120, WOOD, 2) + rect(292, 414, 146, 12, WOOD, 3) + f'<line x1="365" y1="426" x2="365" y2="446" stroke="#0e1024" stroke-width="3"/>' + circ(365, 486, 42, '#c9973a') + circ(365, 486, 16, '#e9c46a')
b += f'<path class="o" d="M520,520 Q520,492 560,492 Q600,492 600,520 L594,560 Q560,572 526,560 Z" fill="{LACQ}"/><ellipse cx="560" cy="500" rx="40" ry="10" fill="#f1dcb0" stroke="{INK}" stroke-width="3"/>'
b += f'<ellipse cx="170" cy="548" rx="54" ry="12" fill="#2b2c3a" stroke="{INK}" stroke-width="3"/><line x1="224" y1="548" x2="268" y2="540" stroke="#2b2c3a" stroke-width="9" stroke-linecap="round"/><line x1="96" y1="520" x2="150" y2="556" stroke="{WOOD}" stroke-width="8" stroke-linecap="round"/><ellipse cx="90" cy="516" rx="14" ry="9" fill="{WOOD}"/>'
b += lt(365, 568, 'gong', 23) + lt(560, 592, 'drum', 23) + lt(170, 592, 'pan and ladle', 23) + lt(150, 110, 'a smooth, round bite', 24, YEL) + f'<line x1="240" y1="122" x2="318" y2="150" stroke="{YEL}" stroke-width="2"/>'
save('story.0', b)
# 2: through the moon gate into the garden
b = ('<defs><clipPath id="mg"><circle cx="400" cy="330" r="200"/></clipPath></defs>' + f'<g clip-path="url(#mg)"><rect width="800" height="600" fill="#1b1e3c"/>' + bitten(470, 210, 40, 30, 'b2')
     + f'<rect x="0" y="440" width="800" height="160" fill="#20331f"/>' + roof(330, 470, 350, 46) + rect(338, 350, 8, 92, LACQ, 0) + rect(454, 350, 8, 92, LACQ, 0) + lantern(400, 392, .6)
     + ''.join(f'<line x1="{x}" y1="470" x2="{x+d}" y2="240" stroke="#3f6b3a" stroke-width="7" stroke-linecap="round"/>' + ''.join(f'<ellipse cx="{x+d*k/4+14:.0f}" cy="{470-230*k/4:.0f}" rx="20" ry="6" fill="#3f6b3a" transform="rotate(-25 {x+d*k/4+14:.0f} {470-230*k/4:.0f})"/>' for k in (1, 2, 3, 4)) for x, d in ((240, 14), (270, -10), (550, 12), (580, -8)))
     + ''.join(f'<ellipse cx="{400+dx}" cy="{y}" rx="{rx}" ry="10" fill="#6d6c80"/>' for dx, y, rx in ((0, 520, 44), (-14, 486, 34), (8, 460, 26))) + '</g>')
b += f'<path fill-rule="evenodd" d="M0,90 H800 V600 H0 Z M400,130 a200,200 0 1 0 0.1,0 Z" fill="#d9d2c0"/><circle cx="400" cy="330" r="200" fill="none" stroke="#8c8675" stroke-width="14"/>'
b += f'<rect x="0" y="0" width="800" height="60" fill="#1b1e3c"/><rect x="0" y="56" width="800" height="40" fill="#20243f"/>' + ''.join(f'<path d="M{x},96 q20,-26 40,0" fill="#2c3154" stroke="#0e1024" stroke-width="2"/>' for x in range(0, 800, 40))
b += f'<rect x="0" y="540" width="800" height="60" fill="#4b4a63"/>' + lantern(90, 250) + lantern(710, 250)
save('story.2', b)
# 3 and 4: the model in the pavilion
def pavilion(my, stand, bite, note1, note2):
    b = bg('#1b1e3c') + f'<rect x="0" y="500" width="800" height="100" fill="#20331f"/>' + rect(60, 486, 680, 22, '#6d6c80', 3)
    b += rect(84, 150, 18, 340, LACQ, 0) + rect(698, 150, 18, 340, LACQ, 0) + rect(70, 140, 660, 18, '#5b2a22', 0) + roof(90, 710, 140, 90)
    b += f'<polygon points="470,352 800,430 800,486 430,486 430,372" fill="#0b0d22" opacity=".8"/>'
    b += f'<line x1="170" y1="158" x2="170" y2="236" stroke="#0e1024" stroke-width="3"/>' + f'<circle cx="170" cy="270" r="90" fill="{YEL}" opacity=".13"/>' + rect(148, 236, 44, 62, YEL, 8) + rect(144, 230, 52, 10, '#5b2a22', 2) + rect(144, 294, 52, 10, '#5b2a22', 2)
    b += rect(390, 362, 20, 124, WOOD, 2) + f'<ellipse cx="400" cy="356" rx="78" ry="15" fill="#c08a52" stroke="{INK}" stroke-width="3"/>'
    b += rect(634, stand, 12, 486 - stand, '#5b2a22', 2) + rect(610, 476, 60, 12, '#5b2a22', 3)
    b += f'<defs><clipPath id="mr"><circle cx="640" cy="{my}" r="52"/></clipPath></defs><circle cx="640" cy="{my}" r="52" fill="#ffe7a0" stroke="#a9742a" stroke-width="6"/>'
    if bite: b += f'<circle cx="{640-52-100+bite}" cy="{my+8}" r="100" fill="#141632" opacity=".93" clip-path="url(#mr)"/><circle cx="640" cy="{my}" r="52" fill="none" stroke="#a9742a" stroke-width="6"/>'
    b += lt(170, 340, 'lamp', 25) + lt(170, 368, '(the Sun)', 22, '#aab3e6') + lt(400, 300, 'table', 25) + lt(400, 328, '(the Earth)', 22, '#aab3e6') + lt(640, my - 92, 'mirror', 25) + lt(640, my - 66, '(the Moon)', 22, '#aab3e6')
    return b + lt(520, 476, 'the table’s shadow', 22, '#aab3e6') + lt(400, 548, note1, 26, YEL) + lt(400, 582, note2, 26, YEL)
save('story.3', pavilion(404, 456, 30, 'The shadow’s edge on the mirror', 'is a smooth curve'))
save('story.4', pavilion(296, 348, 0, 'A hand higher, the mirror is above the shadow', 'and it shines whole and bright') + arrow(570, 400, 570, 310, '#ff9d8a', 5))
# 5: the writing desk next morning
b = f'<rect width="800" height="600" fill="#7a5a48"/>' + ('<defs><linearGradient id="dw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb4e0"/><stop offset="1" stop-color="#f7c9a0"/></linearGradient><clipPath id="wn"><rect x="250" y="50" width="300" height="250" rx="6"/></clipPath></defs>'
    '<rect x="250" y="50" width="300" height="250" rx="6" fill="url(#dw)"/>') + f'<g clip-path="url(#wn)">' + f'<circle cx="330" cy="200" r="34" fill="#fffdf2" opacity=".95"/>' + roof(420, 560, 290, 50, '#3b3a5c') + '</g>'
b += ''.join(f'<line x1="{250+k*75}" y1="50" x2="{250+k*75}" y2="300" stroke="#5b2a22" stroke-width="6"/>' for k in (1, 2, 3)) + ''.join(f'<line x1="250" y1="{50+k*83}" x2="550" y2="{50+k*83}" stroke="#5b2a22" stroke-width="6"/>' for k in (1, 2))
b += f'<rect x="244" y="44" width="312" height="262" rx="8" fill="none" stroke="#5b2a22" stroke-width="12"/>' + f'<polygon points="40,420 760,420 800,600 0,600" fill="#9c6b3f" stroke="{INK}" stroke-width="3"/>'
b += f'<polygon points="250,440 560,440 590,580 220,580" fill="#fbf4df" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<line x1="{530-k*26}" y1="456" x2="{540-k*28}" y2="{520 + (k%3)*16}" stroke="{INK}" stroke-width="4" stroke-dasharray="9 6"/>' for k in range(5))
b += circ(270, 540, 16, YEL) + circ(330, 540, 13, '#4a90d9') + circ(384, 540, 8, '#c9c9d1') + f'<line x1="290" y1="540" x2="400" y2="540" stroke="{INK}" stroke-width="2" stroke-dasharray="4 4"/>'
b += rect(620, 470, 110, 70, '#2b2c3a', 8) + f'<ellipse cx="675" cy="500" rx="36" ry="18" fill="#0e1024"/>' + f'<line x1="610" y1="440" x2="700" y2="498" stroke="{WOOD}" stroke-width="9" stroke-linecap="round"/><polygon points="700,498 716,512 694,506" fill="{INK}"/>'
b += rect(70, 470, 120, 22, '#3f6b8a', 4) + rect(78, 448, 110, 22, '#8a3f4a', 4) + big(400, 400, 'The Moon is round and white again', 25)
save('story.5', b)

# calendars with one Amavasya and one Purnima
def calendar(month, first, marks, ring=None):
    b = f'<rect width="800" height="600" fill="{CREAM}"/>' + rect(40, 14, 720, 70, RED, 12) + lt(400, 64, month, 38, '#fff')
    b += ''.join(big(90 + k * 103, 118, d, 26) for k, d in enumerate('SMTWTFS'))
    for day in range(1, 32):
        n = day - 1 + first; x, y = 40 + (n % 7) * 103, 130 + (n // 7) * 92
        b += rect(x, y, 99, 88, '#fff', 6) + big(x + 20, y + 28, str(day), 23)
        if day in marks:
            kind, lab = marks[day]
            b += (f'<circle cx="{x+62}" cy="{y+34}" r="21" fill="{INK}"/>' if kind == 'new' else f'<circle cx="{x+62}" cy="{y+34}" r="21" fill="{YEL}" stroke="{INK}" stroke-width="3"/>') + big(x + 50, y + 80, lab, 19)
        if day == ring: b += f'<rect x="{x}" y="{y}" width="99" height="88" rx="6" fill="none" stroke="{RED}" stroke-width="7"/>'
    return b
save('setup.a3.0', calendar('OCTOBER', 0, {3: ('full', 'Purnima'), 18: ('new', 'Diwali')}, 18))
save('spot.0', calendar('NOVEMBER', 3, {2: ('full', 'Purnima'), 17: ('new', 'Amavasya')}))

# the word cards: the same face, and the two crossing points
def faces_body(foot):
    cx, cy, R = 400, 290, 185
    return bg() + dashc(cx, cy, R) + earth(cx, cy, 46, False) + lt(cx, cy + 80, 'Earth', 24) + ''.join(face_moon(*place(2 * k, cx, cy, R), -90 * k) for k in range(4)) + arc_arrow(cx, cy, R + 62, 200, 250, '#ff9d8a', 5) + lt(400, 572, foot, 25, YEL)
save('term.12', faces_body('The same side of the Moon always faces the Earth'))
b = bg() + f'<ellipse cx="400" cy="300" rx="265" ry="62" fill="none" stroke="{YEL}" stroke-width="7"/><ellipse cx="400" cy="300" rx="265" ry="140" fill="none" stroke="{PALE}" stroke-width="7"/>' + earth(400, 300, 34, False)
b += circ(135, 300, 15, RED) + circ(665, 300, 15, RED) + lt(62, 310, 'Rahu', 28, '#ff9d8a') + lt(738, 310, 'Ketu', 28, '#ff9d8a') + lt(400, 224, 'the Sun’s path in the sky', 23, YEL) + lt(400, 140, 'the Moon’s path', 23) + lt(400, 486, 'Earth', 23) + f'<line x1="400" y1="462" x2="400" y2="338" stroke="{PALE}" stroke-width="2"/>'
save('term.19', b)

# the rising Moon: how it looks, with the question left open
b = ('<defs><linearGradient id="dg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#27305e"/><stop offset=".75" stop-color="#8a5a8f"/><stop offset="1" stop-color="#f3a86b"/></linearGradient></defs>'
     + f'<rect width="800" height="600" fill="{CREAM}"/><rect x="20" y="20" width="330" height="470" rx="16" fill="url(#dg)"/>' + circ(185, 340, 92, '#f59a3c') + ''.join(f'<circle cx="{185+dx}" cy="{340+dy}" r="{r}" fill="#000" opacity=".08"/>' for dx, dy, r in ((-30, -24, 20), (28, 26, 24), (30, -34, 14)))
     + ''.join(f'<rect x="{x}" y="{t}" width="{w}" height="{490-t}" fill="#1a1d3a"/>' for x, t, w in ((20, 420, 90), (110, 400, 70), (180, 436, 100), (280, 410, 70))) + rect(122, 356, 46, 40, '#3b3a5c', 4)
     + f'<rect x="450" y="20" width="330" height="470" rx="16" fill="{SKY}"/>' + moon_view(615, 130, 52, 180) + ''.join(f'<rect x="{x}" y="{t}" width="{w}" height="{490-t}" fill="#1a1d3a"/>' for x, t, w in ((450, 430, 90), (540, 446, 110), (650, 424, 130)))
     + big(400, 290, '?', 120, RED) + big(185, 532, 'Just risen', 26) + big(615, 532, 'Two or three hours later', 26) + big(400, 578, 'Is the rising Moon really bigger?', 26, RED))
save('flow.e3', b)
def phone(x, trees): return (rect(x, 70, 230, 400, INK, 26) + rect(x + 14, 100, 202, 330, SKY, 8) + moon_view(x + 115, 200, 24, 180)
    + (''.join(circ(x + 50 + k * 50, 410, 44, '#3f6b3a') for k in range(3)) if trees else '') + rect(x + 14, 400, 202, 30, '#1a1d3a', 0))
b = bg(ROOM, False) + phone(110, True) + phone(460, False) + lt(400, 300, '?', 110, YEL) + lt(225, 516, 'the rising Moon', 25) + lt(575, 516, 'the high Moon', 25) + lt(400, 568, 'Measure the Moon in each photo', 26, YEL)
save('setup.e3.3', b)

# Which Shadow Is Bigger: what you need, with names
b = bg(ROOM, False) + floor() + lt(400, 52, 'Which shadow is bigger?', 34) + torch_stack(50, 316) + rect(100, 298, 40, 36, '#3fb3a3', 6) + f'<polygon points="140,304 140,328 236,360 236,272" fill="{YEL}" opacity=".3"/>'
b += f'<path class="o" d="M366,430 Q430,470 494,430 Z" fill="#c9c9d1"/>' + ball(430, 360, 72) + f'<line x1="640" y1="400" x2="640" y2="500" stroke="#f6c744" stroke-width="7" stroke-linecap="round"/>' + circ(640, 380, 24, '#9bd14b')
b += lt(120, 170, 'torch', 26, YEL) + lt(120, 200, '(the Sun)', 23) + lt(430, 240, 'football', 26, YEL) + lt(430, 270, '(the Earth)', 23) + lt(640, 310, 'lime on a pencil', 26, YEL) + lt(640, 340, '(the Moon)', 23)
save('flow.e2', b)

# Walk Round the Chair, seen from above: always to your right, which is anticlockwise
def walker(x, y, a): return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})"><ellipse rx="18" ry="40" fill="#e8743b" stroke="{INK}" stroke-width="3"/><circle r="24" fill="{INK}"/>'
    f'<polygon points="22,-8 22,8 36,0" fill="{SKIN}" stroke="{INK}" stroke-width="2"/><circle cx="20" cy="0" r="6" fill="{RED}"/></g>')
def chair(cx, cy): return rect(cx - 40, cy - 40, 80, 80, '#f0c060', 8) + rect(cx - 40, cy - 40, 80, 16, WOOD, 6) + big(cx, cy + 14, 'Earth', 22)
def walk(key, facing_chair, room, foot):
    cx, cy, R = 400, 290, 170
    b = f'<rect width="800" height="600" fill="{CREAM}"/>'
    if room:
        b += f'<rect x="150" y="40" width="500" height="500" fill="#fbf4df" stroke="{WOOD}" stroke-width="14"/>' + rect(350, 28, 100, 26, '#7a4a2a', 4) + big(400, 82, 'DOOR', 22) + rect(350, 528, 100, 24, '#9fd0f2', 4) + big(400, 518, 'WINDOW', 22)
        b += rect(140, 230, 24, 120, '#3f6b3a', 4) + f'<text x="196" y="290" font-family="Arial" font-weight="bold" font-size="22" fill="{INK}" text-anchor="middle" transform="rotate(-90 196 290)">BOARD</text>'
        b += rect(636, 230, 24, 120, '#8a5a3c', 4) + f'<text x="606" y="290" font-family="Arial" font-weight="bold" font-size="22" fill="{INK}" text-anchor="middle" transform="rotate(90 606 290)">SHELF</text>'
    b += chair(cx, cy)
    for k in range(4):
        x, y = place(2 * k, cx, cy, R); b += walker(x, y, math.degrees(math.atan2(cy - y, cx - x)) if facing_chair else -90)
        b += arc_arrow(cx, cy, R, 180 + 90 * k + 22, 270 + 90 * k - 22)
    return save(key, b + big(400, 584, foot, 24))
walk('flow.a1', True, False, 'Walk to your right, with your face towards the chair')
walk('setup.a1.1', True, True, 'Walk to your right. Your nose points at the chair all the way.')
walk('setup.a1.2', False, True, 'The same way round, but facing the door all the way')

# Act It Out: the crash and the ring, then the Moon (everything goes round anticlockwise)
def two(t1, t2): return bg() + f'<line x1="400" y1="90" x2="400" y2="560" stroke="#8f98c9" stroke-width="2"/>' + lt(200, 56, t1, 28) + lt(600, 56, t2, 28)
b = two('1. Theia hits from the side', '2. Hot rock swirls round') + circ(210, 290, 74, HOT) + lt(210, 300, 'Earth', 25, INK) + circ(70, 420, 32, '#f0c23a') + lt(70, 478, 'Theia', 24) + arrow(100, 404, 168, 366, PALE, 6)
b += lt(200, 540, 'on one side, not in the middle', 23, YEL) + circ(600, 300, 56, HOT) + lt(600, 310, 'Earth', 24, INK) + ''.join(circ(600 + 125 * math.cos(a), 300 + 125 * math.sin(a), 9 + (k % 3) * 2, '#f0c23a') for k, a in enumerate([j * math.pi / 5 + .3 for j in range(10)]))
b += arc_arrow(600, 300, 168, 200, 250, '#ff9d8a') + arc_arrow(600, 300, 168, 20, 70, '#ff9d8a') + lt(600, 540, 'a ring of hot rock', 23, YEL)
save('setup.a5.1', b)
b = two('1. The rock gathers', '2. One Moon goes round') + circ(120, 400, 50, HOT) + lt(120, 410, 'Earth', 23, INK) + circ(260, 250, 34, '#c9c9d1')
for k in range(6):
    a = k * math.pi / 3 + .4; x, y = 260 + 112 * math.cos(a), 250 + 112 * math.sin(a)
    b += circ(x, y, 12, '#f0c23a') + arrow(x - 18 * math.cos(a), y - 18 * math.sin(a), 260 + 52 * math.cos(a), 250 + 52 * math.sin(a), PALE, 4)
b += lt(200, 540, 'the lumps come together', 23, YEL) + circ(600, 300, 56, HOT) + lt(600, 310, 'Earth', 24, INK) + dashc(600, 300, 150) + circ(750, 300, 24, '#c9c9d1') + lt(736, 352, 'Moon', 24) + arc_arrow(600, 300, 150, 12, 70, '#ff9d8a') + lt(600, 540, 'going round the Earth', 23, YEL)
save('setup.a5.2', b)

# the Moon diary, in the order of the evenings
b = f'<rect width="800" height="600" fill="#e9dcc0"/>' + rect(30, 20, 740, 520, '#fffaf0', 14) + big(400, 70, 'Moon diary', 34)
for k, (day, deg, left) in enumerate(((2, 24, False), (4, 49, False), (6, 73, False), (8, 98, False), (10, 122, False), (12, 146, False), (15, 180, False), (17, 156, True))):
    x, y = 125 + (k % 4) * 183, 180 + (k // 4) * 220
    b += rect(x - 78, y - 80, 156, 196, '#fff', 10) + f'<circle cx="{x}" cy="{y-10}" r="58" fill="{SKY}"/>' + moon_view(x, y - 10, 48, deg, left) + big(x, y + 96, f'day {day}', 24)
b += f'<g transform="rotate(-6 400 572)"><rect x="250" y="560" width="280" height="22" rx="4" fill="#f6c744" stroke="{INK}" stroke-width="3"/><polygon points="530,560 566,571 530,582" fill="#e8c9a0" stroke="{INK}" stroke-width="3"/><rect x="236" y="560" width="22" height="22" rx="4" fill="#f08a8a" stroke="{INK}" stroke-width="3"/></g>'
save('flow.a2', b)

# living beings who keep time by the Moon: corals, a dung beetle, a lion
b = f'<rect width="800" height="600" fill="{CREAM}"/>'
b += rect(20, 14, 760, 170, '#1f4d6b', 14) + moon_view(710, 62, 34, 180)
for x, c in ((90, '#f28aa0'), (200, '#f2a35a'), (310, '#f28aa0'), (420, '#e86a8a'), (530, '#f2a35a')):
    b += ''.join(f'<line x1="{x}" y1="184" x2="{x+dx}" y2="{184-h}" stroke="{c}" stroke-width="12" stroke-linecap="round"/>' for dx, h in ((0, 80), (-30, 60), (30, 64))) + ''.join(circ(x + dx, 90 - dy, 5, '#ffd0dc') for dx, dy in ((-20, 0), (8, 24), (30, 6), (-4, 48)))
b += big(400, 214, 'Corals let their eggs go on nights just after a full Moon', 24)
b += rect(20, 226, 760, 150, SKY, 14) + moon_view(120, 280, 34, 180) + f'<rect x="20" y="346" width="760" height="30" fill="#6b4a2c"/>' + circ(420, 306, 42, '#7a5230')
b += f'<ellipse cx="510" cy="322" rx="46" ry="24" fill="#2b2c3a" stroke="{INK}" stroke-width="3"/>' + circ(560, 316, 15, '#2b2c3a') + ''.join(f'<line x1="{480+k*26}" y1="340" x2="{470+k*30}" y2="358" stroke="#2b2c3a" stroke-width="6" stroke-linecap="round"/>' for k in range(3)) + f'<line x1="470" y1="316" x2="448" y2="300" stroke="#2b2c3a" stroke-width="6" stroke-linecap="round"/>'
b += big(400, 406, 'A dung beetle steers by the light of the Moon', 24)
b += rect(20, 418, 760, 140, '#121735', 14) + ''.join(f'<circle cx="{(k*131+70)%740+30}" cy="{430+(k*37)%60}" r="2" fill="#8f98c9"/>' for k in range(14)) + f'<rect x="20" y="532" width="760" height="26" fill="#3a3320"/>'
b += rect(330, 470, 170, 52, '#c9974a', 24) + ''.join(rect(x, 510, 16, 30, '#c9974a', 6) for x in (344, 372, 452, 478)) + circ(322, 474, 44, '#8a5a2a') + circ(312, 478, 28, '#c9974a') + circ(300, 472, 4, INK) + f'<path d="M500,486 Q560,470 552,520" fill="none" stroke="#c9974a" stroke-width="8" stroke-linecap="round"/>' + circ(552, 522, 9, '#8a5a2a') + circ(330, 444, 9, '#c9974a')
b += big(400, 588, 'Lions hunt best on dark nights, when there is no Moon', 24)
save('expl.18', b)
