"""Code-drawn maps and diagrams (batch h481): Science units. Real places and ancient positions of the continents come
from Natural Earth (public domain; India and its neighbours from India's own point of view) and the GPlates web service
(Merdith et al. 2021 plate model, CC BY 4.0). Everything else is a flat diagram or a made-up schematic (not a real place).
python3 app/build/drawings_py/map_h481.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
import map_h443 as M
from l45_h320 import (Globe, Flat, T, pin, arrowl, thickline, pts, rings_of, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE, NIGHT)
from map_h443 import GREEN, TAN, SAND, BROWN, W, Fmap, centred, india, region, pathd, clock, ell
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
CREAM, GREY, LGREY, PAPER = '#fff6e0', '#9aa0b4', '#d9dce6', '#fffdf5'
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def fillrect(x, y, w, h, fill): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'
def circ(x, y, r, fill, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
def line(x1, y1, x2, y2, w=4, col=INK, dash=None): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def tx(x, y, s, size=17, a='middle', w=600, col=INK, extra=''):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" {"" if "font-family" in extra else "font-family=\"sans-serif\""} font-weight="{w}" font-size="{size}" fill="{col}" {extra}>{s}</text>'
def title(s): return T(400, 40, s, 't')
def sun(x, y, r=30):
    rays = ''.join(f'<line x1="{x+math.cos(a)*(r+7):.0f}" y1="{y+math.sin(a)*(r+7):.0f}" x2="{x+math.cos(a)*(r+20):.0f}" y2="{y+math.sin(a)*(r+20):.0f}" stroke="#f2a516" stroke-width="5" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
    return rays + circ(x, y, r, '#ffd84a', 3.5)
def cloud(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-34,14 q-20,0 -20,-16 q0,-16 20,-16 q6,-20 30,-14 q22,-6 30,14 q18,2 14,18 q-4,14 -18,14 z" fill="#e8eef8" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/></g>'
def tree(x, y, s=1, col='#4c9a3a'):
    return f'<g transform="translate({x} {y}) scale({s})">{rect(-7, -34, 14, 36, "#a0693a", 3)}{circ(0, -58, 30, col, 3.5)}{circ(-20, -42, 18, col, 3.5)}{circ(20, -42, 18, col, 3.5)}{circ(0, -64, 26, col, 0).replace("stroke-width=\"0\"", "stroke-width=\"0\"")}</g>'
def notebook(x, y, w, h, rings=True, rule=None):
    b = rect(x, y, w, h, PAPER, 4, 8)
    if rule:
        for yy in range(y + 50, y + h - 10, rule): b += line(x + 14, yy, x + w - 14, yy, 1.5, '#b7c7e6')
    if rings:
        for yy in range(y + 24, y + h - 14, 36): b += f'<rect x="{x-8}" y="{yy-6}" width="22" height="12" rx="6" fill="#8a90a8" stroke="{INK}" stroke-width="2.5"/>'
    return b
def sheet(x, y, w, h, fill=PAPER): return rect(x, y, w, h, fill, 4, 6)

# ====== map / territory: a lane and its map ======
U = 'sci.how-we-know.models-and-diagrams.L3'
b = rect(20, 90, 370, 440, '#f3ead2', 4, 10) + rect(410, 90, 370, 440, '#f3ead2', 4, 10)
# left panel: the real lane (colour, from the side)
b += fillrect(22, 330, 366, 198, '#cfa56a') + fillrect(22, 92, 366, 238, '#bfe3f5') + sun(335, 150, 26) + rect(20, 90, 370, 440, 'none', 4, 10)
b += rect(30, 230, 150, 120, '#e8b48a', 4) + rect(30, 215, 150, 20, '#c0584a', 4)          # house wall and roof edge
b += rect(95, 270, 46, 80, '#7a4a2a', 4) + circ(132, 312, 3, '#ffd84a', 2)                  # gate
b += tree(260, 360, 1.15) + rect(330, 285, 8, 66, '#6b7a99', 3) + rect(322, 278, 24, 12, '#6b7a99', 3) + f'<path d="M346,290 q10,0 10,12" fill="none" stroke="#6b7a99" stroke-width="6" stroke-linecap="round"/>' + f'<path d="M352,318 q-3,10 0,18 q3,-8 0,-18z" fill="#4aa3df" stroke="{INK}" stroke-width="1.5"/>'
b += tx(205, 500, 'the lane', 19, 'middle', 500, INK)
b += T(205, 70, 'territory', 't')
# right panel: pencil map of the same lane, from above
b += sheet(430, 110, 330, 400, PAPER) + ''.join(line(446, yy, 744, yy, 1.5, '#d5d9e4') for yy in range(146, 500, 28))
b += f'<g fill="none" stroke="#555a6b" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">'
b += '<line x1="470" y1="300" x2="740" y2="300"/><line x1="470" y1="400" x2="740" y2="400"/>'      # two sides of the lane
b += '<rect x="480" y="190" width="120" height="110"/><line x1="515" y1="300" x2="545" y2="300" stroke="#f3f0e6" stroke-width="6"/>'   # house and gate gap
b += '<circle cx="660" cy="452" r="22"/><path d="M660,430 L660,474 M638,452 L682,452" stroke-width="2"/><rect x="705" y="350" width="16" height="16"/></g>'
b += tx(540, 245, 'house', 18, 'middle', 500, '#555a6b') + tx(525, 322, 'gate', 18, 'middle', 500, '#555a6b') + tx(660, 502, 'tree', 18, 'middle', 500, '#555a6b') + tx(713, 342, 'tap', 18, 'middle', 500, '#555a6b')
b += T(595, 70, 'map', 't')
put(U, 'term.43', b)

# ====== risk table: notebook page ======
U = 'sci.how-we-know.safe-practical-work.L4'
b = notebook(60, 60, 690, 500, True)
b += tx(405, 108, 'Test: dissolving sugar in warm water', 26, 'middle', 700)
cols = [(100, 'What could hurt?'), (340, 'Who?'), (520, 'How likely, how bad?')]
b += rect(90, 134, 640, 46, '#ffe9a8', 3)
for x, h in cols: b += tx(x + 6, 164, h, 19, 'start', 700)
b += line(330, 134, 330, 530, 3) + line(510, 134, 510, 530, 3)
rows = [('Water too hot', 'a scald', 'me, a helper', 'not likely if warm;', 'a bad burn if hot'),
        ('Spilled water', 'a slip on the floor', 'anyone walking', 'quite likely;', 'a bruise'),
        ('Glass breaks', 'sharp pieces', 'hands, bare feet', 'not likely;', 'a bad cut')]
for i, (a1, a2, w, h1, h2) in enumerate(rows):
    y = 180 + i * 116
    b += line(90, y + 116, 730, y + 116, 2, '#8a90a8')
    b += tx(100, y + 44, a1, 20, 'start', 600, '#2b3d8f') + tx(100, y + 74, a2, 19, 'start', 500, '#2b3d8f')
    b += tx(340, y + 44, w, 20, 'start', 600, '#2b3d8f')
    b += tx(520, y + 44, h1, 19, 'start', 500, '#2b3d8f') + tx(520, y + 74, h2, 19, 'start', 500, '#2b3d8f')
put(U, 'expl.6', b)

# ====== verandah at night: notebook, lamp, stools ======
U = 'sci.how-we-know.questioning-evidence.L4'
b = '<defs><radialGradient id="gw"><stop offset="0" stop-color="#ffd84a" stop-opacity=".45"/><stop offset="1" stop-color="#ffd84a" stop-opacity="0"/></radialGradient></defs>' + rect(0, 0, 800, 600, '#1f2a5c', 0) + ''.join(circ(x, y, r, '#fff6c8', 0) for x, y, r in [(80, 70, 3), (200, 40, 2), (330, 90, 3), (470, 50, 2), (610, 80, 3), (730, 40, 2), (560, 140, 2), (140, 150, 2), (700, 160, 3)])
b += circ(700, 80, 30, '#fff3b0', 0) + circ(712, 72, 26, '#1f2a5c', 0)
b += rect(0, 400, 800, 200, '#8a5a34', 0) + ''.join(line(0, y, 800, y, 2, '#6d4526') for y in (450, 500, 550))
b += rect(30, 0, 26, 400, '#c9a56a', 4) + rect(744, 0, 26, 400, '#c9a56a', 4) + rect(20, 360, 760, 40, '#b88a50', 4)
b += f'<circle cx="300" cy="440" r="190" fill="url(#gw)"/>' + rect(180, 410, 440, 160, '#d98a3a', 4) + ''.join(line(180 + k * 55, 410, 180 + k * 55, 570, 3, '#a8561f') for k in range(1, 8)) + rect(180, 410, 440, 160, 'none', 4)
b += (f'<ellipse cx="250" cy="470" rx="26" ry="9" fill="#fff6c8" stroke="{INK}" stroke-width="3"/><path d="M226,470 L232,420 Q250,402 268,420 L274,470Z" fill="#ffe28a" stroke="{INK}" stroke-width="3.5"/>'
      f'<path d="M244,402 Q250,386 256,402" fill="#ff9d2e" stroke="{INK}" stroke-width="2.5"/>{rect(226, 466, 48, 16, "#c0584a", 3, 6)}')
b += f'<g transform="translate(330 400) skewX(-6)">{rect(0, 0, 250, 150, PAPER, 4, 6)}{line(125, 0, 125, 150, 3)}</g>'
# table in the notebook (left page): Day, Golas, Burns, Weather (circled)
b += tx(358, 430, 'Day', 14, 'start', 700) + tx(394, 430, 'Golas', 14, 'start', 700) + tx(444, 430, 'Burns', 14, 'start', 700)
b += f'<ellipse cx="531" cy="425" rx="46" ry="15" fill="none" stroke="#d7263d" stroke-width="4"/>' + tx(531, 430, 'Weather', 14, 'middle', 700)
for k in range(7):
    y = 452 + k * 15
    b += line(346, y - 12, 568, y - 12, 1, '#b7c7e6')
b += tx(120, 330, 'Weather', 0, 'start')  # placeholder removed below
b = b.replace(tx(120, 330, 'Weather', 0, 'start'), '')
# (the weather column holds a sun or a cloud per day, as in the story)
for k, w in enumerate(['s', 's', 'c', 's', 'c', 's', 's']):
    y = 454 + k * 15
    b += (circ(531, y - 3, 5, '#ffd84a', 1.5) if w == 's' else f'<ellipse cx="531" cy="{y-3}" rx="9" ry="5" fill="#cfd8ea" stroke="{INK}" stroke-width="1.5"/>')
    b += line(366, y, 380, y, 1.5, '#555a6b') + line(404, y, 420, y, 1.5, '#555a6b') + line(456, y, 470, y, 1.5, '#555a6b')
# two stools
for sx in (90, 700):
    b += f'<g transform="translate({sx} 505)">{rect(-34, -4, 68, 16, "#c9a56a", 4, 6)}{line(-24, 12, -30, 56, 6)}{line(24, 12, 30, 56, 6)}{line(0, 12, 0, 60, 6)}</g>'
put(U, 'story.4', b)

# ====== doctrine of lapse: empty cradle, throne, company seal ======
U = 'sci.india.freedom-struggle.L5'
b = fillrect(0, 60, 800, 540, '#f3e6c4') + fillrect(0, 400, 800, 200, '#d8c08a') + line(0, 400, 800, 400, 4)
b += rect(70, 120, 460, 280, '#e8b48a', 4) + poly([(70, 120), (300, 74), (530, 120)], '#c0584a', 4)
b += f'<path d="M270,400 L270,300 Q300,262 330,300 L330,400Z" fill="#7a4a2a" stroke="{INK}" stroke-width="3.5"/>'
b += tx(300, 168, 'the kingdom', 24, 'middle', 700, '#5a2f1a')
b += rect(105, 312, 100, 22, '#a0693a', 4) + rect(115, 240, 80, 74, '#c0584a', 4) + rect(106, 232, 16, 108, '#f2c14e', 3.5) + rect(188, 232, 16, 108, '#f2c14e', 3.5)
b += tx(155, 365, 'throne', 19, 'middle', 600)
b += f'<path d="M395,350 Q440,392 485,350 L478,330 L402,330Z" fill="#fff0cc" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + f'<path d="M388,358 Q440,404 492,358" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' + f'<path d="M410,332 Q440,314 470,332" fill="#e0b3c9" stroke="{INK}" stroke-width="3.5"/>'
b += tx(440, 428, 'empty cradle: no son', 22, 'middle', 700)
# stamp coming down from the right over the kingdom
b += f'<g transform="translate(650 165) rotate(-10)">{rect(-14, -110, 28, 84, "#a0693a", 4, 6)}{rect(-46, -32, 92, 18, "#7a4a2a", 4, 6)}{rect(-40, -14, 80, 24, "#c0584a", 4, 6)}</g>'
b += f'<circle cx="650" cy="262" r="62" fill="#d7263d" fill-opacity=".9" stroke="{INK}" stroke-width="4"/><circle cx="650" cy="262" r="50" fill="none" stroke="#fff6e0" stroke-width="3"/>' + tx(650, 258, 'COMPANY', 17, 'middle', 800, '#fff6e0') + tx(650, 282, 'SEAL', 17, 'middle', 800, '#fff6e0')
b += arrowl([(590, 340), (545, 340)], INK, 6) + tx(650, 392, 'kingdom taken', 22, 'middle', 700) 
b += T(400, 36, 'No son born: the Company takes the kingdom', 't')
put(U, 'term.10', b)

# ====== the Crown: crown on a cushion, Union flag, India beside it ======
def union_flag(x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    b = f'<clipPath id="uf"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#uf)"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1d3b8f"/>'
    for a, bb in (((x, y), (x + w, y + h)), ((x + w, y), (x, y + h))):
        b += f'<line x1="{a[0]}" y1="{a[1]}" x2="{bb[0]}" y2="{bb[1]}" stroke="#fff" stroke-width="{h*.2:.1f}"/>'
    for a, bb in (((x, y), (x + w, y + h)), ((x + w, y), (x, y + h))):
        b += f'<line x1="{a[0]}" y1="{a[1]}" x2="{bb[0]}" y2="{bb[1]}" stroke="#d7263d" stroke-width="{h*.07:.1f}"/>'
    b += f'<rect x="{x}" y="{cy-h*.17:.1f}" width="{w}" height="{h*.34:.1f}" fill="#fff"/><rect x="{cx-h*.17:.1f}" y="{y}" width="{h*.34:.1f}" height="{h}" fill="#fff"/>'
    b += f'<rect x="{x}" y="{cy-h*.1:.1f}" width="{w}" height="{h*.2:.1f}" fill="#d7263d"/><rect x="{cx-h*.1:.1f}" y="{y}" width="{h*.2:.1f}" height="{h}" fill="#d7263d"/></g>'
    return b + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="4"/>'
f = Fmap(450, 100, 350, 67, 99, 5.5, 37.5)
b = union_flag(40, 90, 360, 220)
cr = f'<g transform="translate(220 230)">{rect(-100, 76, 200, 50, "#c0584a", 4, 22)}{line(-100, 101, 100, 101, 3, "#f2c14e")}'
cr += poly([(-74, 72), (-86, -18), (-44, 20), (-24, -44), (0, 14), (24, -44), (44, 20), (86, -18), (74, 72)], '#f2c14e', 4.5)
cr += rect(-76, 46, 152, 24, '#e0a920', 4) + circ(-24, -46, 8, RED, 3) + circ(24, -46, 8, RED, 3) + circ(0, 14, 7, BLUE, 3) + circ(-86, -20, 7, '#fff', 3) + circ(86, -20, 7, '#fff', 3)
cr += ''.join(circ(x, 58, 5, '#fff', 2) for x in (-50, -17, 17, 50)) + '</g>'
b += cr + tx(220, 390, 'the Crown', 26, 'middle', 700)
b += india(f, {'_all': '#f4b86a'}) + f.end() + tx(f.x + f.w / 2, f.y + f.h + 40, 'ruled from 1858', 26, 'middle', 700)
b += T(400, 38, 'From 1858 the Crown ruled India directly', 't')
put('sci.india.freedom-struggle.L5', 'term.15', b)

# ====== telescopes working as one: GMRT Y and the Event Horizon Telescope ======
U = 'sci.light.invisible-light.L5'
def dish(x, y, s=1, col='#e8eef8'):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-10,-6 Q0,10 10,-6Z" fill="{col}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/><line x1="0" y1="2" x2="0" y2="8" stroke="{INK}" stroke-width="2.4"/></g>'
cx0, cy0 = 210, 330
arms = []
for a, n in ((-90, 5), (30, 5), (150, 6)):              # three arms of a Y: 16 dishes
    ar = math.radians(a)
    for i in range(n): arms.append((cx0 + math.cos(ar) * (66 + i * 26), cy0 + math.sin(ar) * (66 + i * 26)))
core = [(cx0, cy0)] + [(cx0 + 20 * math.cos(k * math.pi / 3 + .3), cy0 + 20 * math.sin(k * math.pi / 3 + .3)) for k in range(6)] \
     + [(cx0 + 40 * math.cos(k * 2 * math.pi / 7 + .2), cy0 + 40 * math.sin(k * 2 * math.pi / 7 + .2)) for k in range(7)]     # 14 dishes in a close crowd
b = rect(20, 70, 380, 490, '#e8f1d2', 4, 12) + rect(420, 70, 360, 490, '#bfe3f5', 4, 12)
for a in (-90, 30, 150):
    ar = math.radians(a); b += line(cx0, cy0, cx0 + math.cos(ar) * 200, cy0 + math.sin(ar) * 200, 3, '#b9ad86', '3 7')
b += line(cx0, cy0, cx0, 500, 3, '#4a5bb0', '3 8') + rect(cx0 - 52, 502, 104, 42, '#9fd0ee', 4, 6) + tx(cx0, 530, 'computer', 18, 'middle', 700)
b += ''.join(dish(x, y, .95) for x, y in arms + core)
b += tx(210, 110, '30 dishes, one telescope', 24, 'middle', 700) + tx(210, 138, 'spread over 25 km (GMRT)', 19, 'middle', 500)
g = Globe(600, 340, 160, -20, -60)
B = g.base()
sites = [('Chile', -67.8, -23.0), ('Mexico', -97.3, 19.0), ('Arizona', -109.9, 32.7), ('Spain', -3.4, 37.1), ('South Pole', 0, -89.9)]
def arcxy(g, a, bb, n=24):
    (lo1, la1), (lo2, la2) = a, bb
    v = lambda lo, la: [math.cos(math.radians(la)) * math.cos(math.radians(lo)), math.cos(math.radians(la)) * math.sin(math.radians(lo)), math.sin(math.radians(la))]
    p1, p2 = v(lo1, la1), v(lo2, la2)
    om = math.acos(max(-1, min(1, sum(i * j for i, j in zip(p1, p2)))))
    res = []
    for k in range(n + 1):
        t = k / n; s1, s2 = math.sin((1 - t) * om) / math.sin(om), math.sin(t * om) / math.sin(om)
        q = [s1 * p1[i] + s2 * p2[i] for i in range(3)]
        lon = math.degrees(math.atan2(q[1], q[0])); lat = math.degrees(math.asin(max(-1, min(1, q[2]))))
        px, py, c = g.P(lon, lat); lift = 1 + .14 * math.sin(math.pi * t)
        res.append((g.cx + (px - g.cx) * lift, g.cy + (py - g.cy) * lift, c))
    return res
sel = [s for s in sites if g.at(s[1], s[2])]
net = ''
for i in range(len(sel)):
    for j in range(i + 1, len(sel)):
        net += thickline([(x, y) for x, y, c in arcxy(g, sel[i][1:], sel[j][1:]) if c > 0.0], '#d7263d', 2.5)
dishes = ''.join(dish(*g.at(lo, la), 1.7) for _, lo, la in sel)
b += B + g.end(net + dishes)
lab = {'Chile': (50, 34), 'Mexico': (-44, 30), 'Arizona': (-20, -24), 'Spain': (-22, -20), 'South Pole': (0, 46)}
for nme, lo, la in sel:
    p = g.at(lo, la); dx, dy = lab[nme]; b += tx(p[0] + dx, p[1] + dy, nme, 17, 'middle', 700, INK, 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
b += tx(600, 110, 'Dishes on many continents', 24, 'middle', 700) + tx(600, 138, 'join as one (Event Horizon Telescope)', 19, 'middle', 500)
put(U, 'expl.12', b)

# ====== India: one clock, early sun in the north-east ======
U = 'sci.light.shadows.L5'
f = Fmap(190, 70, 480, 67, 99, 5.5, 37.5)
NEs = ('Arunachal Pradesh', 'Nagaland', 'Manipur', 'Mizoram', 'Meghalaya', 'Tripura', 'Sikkim', 'Assam')
b = india(f, {'_all': '#d7ebb8', **{n: '#f6c744' for n in NEs}})
b += f.end(thickline([f.P(82.5, 5.6), f.P(82.5, 37.4)], INK, 4, '2 10'))
dib, dwa = f.P(94.91, 27.48), f.P(68.97, 22.24)
b += pin(*dib, RED, 10) + pin(*dwa, BLUE, 10)
b += sun(dib[0] + 40, 120, 26) + sun(dwa[0] - 20, 150, 26)
b += tx(dib[0] + 20, dib[1] - 30, 'Dibrugarh', 19, 'end', 700, INK, 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"') + tx(dwa[0] - 8, dwa[1] + 38, 'Dwarka', 19, 'start', 700, INK, 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
b += tx(660, 230, 'Sun rises', 20, 'middle', 700) + tx(660, 254, 'early here', 20, 'middle', 700) + arrowl([(640, 270), (600, 310)], INK, 4)
b += tx(100, 420, 'Sun rises', 20, 'middle', 700) + tx(100, 444, 'much later here', 20, 'middle', 700) + arrowl([(120, 398), (190, 330)], INK, 4)
b += tx(f.P(82.5, 8)[0] + 8, f.P(82.5, 8)[1] - 46, 'clock', 18, 'start', 700) + tx(f.P(82.5, 8)[0] + 8, f.P(82.5, 8)[1] - 26, 'meridian', 18, 'start', 700) + tx(f.P(82.5, 8)[0] + 8, f.P(82.5, 8)[1] - 6, '82.5°E', 18, 'start', 700)
b += T(400, 36, 'One clock time for the whole country', 't') + tx(400, 586, 'yellow: north-eastern states', 18, 'middle', 600)
put(U, 'expl.11', b)

# ====== polarised light: a rope through a fence ======
U = 'sci.light.transparent-opaque.L4'
def dbl(x0, y0, x1, y1, col, w=7):
    return arrowl([(x1, y1), (x0, y0)], col, w) + arrowl([(x0, y0), (x1, y1)], col, w)
def fencefront(x, y, bar=34, gap=30, n=4, h=160):
    return ''.join(rect(x + k * (bar + gap), y, bar, h, '#a0693a', 3.5) for k in range(n))
def wavepath(x0, x1, ym, amp): return 'M' + 'L'.join(f'{x:.1f},{ym - amp * math.sin((x - x0) / 90 * 2 * math.pi):.1f}' for x in range(x0, x1 + 1, 4))
b = rect(30, 70, 740, 240, '#e8f1d2', 4, 12) + rect(30, 330, 740, 240, '#e8f1d2', 4, 12)
for k, (y0, kind) in enumerate(((70, 'v'), (330, 'h'))):
    ym = y0 + 140
    b += rect(48, ym - 60, 18, 120, '#7a4a2a', 3.5)
    if kind == 'v':
        b += f'<path d="{wavepath(66, 330, ym, 28)}" fill="none" stroke="#c0584a" stroke-width="6" stroke-linecap="round"/>' + tx(190, y0 + 38, 'rope shaken up and down', 19, 'middle', 700)
    else:
        b += f'<path d="{wavepath(66, 330, ym, 28)}" fill="none" stroke="#c0584a" stroke-width="6" stroke-linecap="round"/>' + tx(190, y0 + 38, 'rope shaken sideways', 19, 'middle', 700)
    fx = 400
    b += fencefront(fx, ym - 80) + tx(fx + 98, y0 + 38, 'fence of upright bars', 19, 'middle', 700, INK)
    gx = fx + 34 + 15
    if kind == 'v':
        b += dbl(gx, ym - 50, gx, ym + 50, '#c0584a') + tx(752, ym + 10, 'passes', 28, 'end', 800, '#2a7a3a')
    else:
        b += dbl(gx - 20, ym, gx + 82, ym, '#c0584a') + tx(752, ym + 10, 'stopped', 28, 'end', 800, '#d7263d')
    b += arrowl([(330, ym), (385, ym)], INK, 4)
put(U, 'term.12', b)

# ====== declination: true north and magnetic north on a map ======
U = 'sci.magnets.compass-and-earth.L5'
b = sheet(60, 70, 680, 480, '#f6efd6')
for k in range(7): b += f'<path d="M80,{150+k*60} q120,-40 240,10 t240,-6 t170,10" fill="none" stroke="#c9b98a" stroke-width="2"/>'
b += rect(120, 110, 560, 380, 'none', 3) + tx(400, 150, "a hiker's map", 22, 'middle', 700)
# declination diagram in a box
b += rect(160, 180, 260, 280, '#fffdf5', 3.5, 8)
ox, oy, L_ = 235, 420, 190
ang = 14
mx, my = ox + L_ * math.sin(math.radians(ang)), oy - L_ * math.cos(math.radians(ang))
b += arrowl([(ox, oy), (ox, oy - L_)], INK, 5) + tx(ox, oy - L_ - 14, 'true north', 19, 'middle', 700)
b += arrowl([(ox, oy), (mx, my)], '#d7263d', 5) + tx(mx + 14, my - 4, 'magnetic', 18, 'start', 700, '#d7263d') + tx(mx + 14, my + 16, 'north', 18, 'start', 700, '#d7263d')
b += f'<path d="M{ox},{oy-110} A110,110 0 0 1 {ox + 110*math.sin(math.radians(ang)):.1f},{oy - 110*math.cos(math.radians(ang)):.1f}" fill="none" stroke="#2b3d8f" stroke-width="4"/>'
b += tx(ox + 40, oy - 120, 'declination', 18, 'start', 700, '#2b3d8f') + circ(ox, oy, 7, INK, 2)
b += tx(500, 245, 'The map prints', 20, 'start', 600) + tx(500, 272, 'this angle for', 20, 'start', 600) + tx(500, 299, 'one place', 20, 'start', 700) + tx(500, 326, 'and one year,', 20, 'start', 700) + tx(500, 353, 'because it', 20, 'start', 600) + tx(500, 380, 'slowly changes.', 20, 'start', 600)
put(U, 'term.30', b)

# ====== automatic reading: eyes to the word to its meaning ======
U = 'sci.mind.brain-habits.L4'
def eye(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50,0 Q0,-44 50,0 Q0,44 -50,0Z" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>{circ(0, 0, 20, "#6b4a2a", 4)}{circ(0, 0, 9, INK, 0)}{circ(6, -7, 4, "#fff", 0)}</g>'
b = eye(110, 200, 1) + eye(110, 330, 1) + tx(110, 420, 'eyes', 22, 'middle', 700)
b += arrowl([(180, 265), (270, 265)], INK, 6)
b += rect(280, 215, 200, 100, '#fffdf5', 4, 10) + tx(380, 285, 'MANGO', 46, 'middle', 800) + tx(380, 350, 'the word', 22, 'middle', 700)
b += arrowl([(490, 265), (590, 265)], INK, 8) + tx(540, 235, 'at once', 20, 'middle', 700)
b += f'<g transform="translate(680 265)"><path d="M0,-70 C60,-70 70,-10 50,40 C30,80 -40,80 -55,30 C-70,-20 -50,-70 0,-70Z" fill="#f6a623" stroke="{INK}" stroke-width="5"/><path d="M-4,-68 C-6,-90 14,-96 26,-86 C20,-74 8,-68 -4,-68Z" fill="#4c9a3a" stroke="{INK}" stroke-width="4"/><path d="M-30,-30 Q-10,-50 20,-40" fill="none" stroke="#ffd98a" stroke-width="6" stroke-linecap="round"/></g>' + tx(680, 370, 'the meaning', 22, 'middle', 700)
b += T(400, 60, 'You cannot help seeing it as a word', 't')
put(U, 'term.7', b)

# ====== Libet: brain activity builds up before 'I decided' ======
U = 'sci.mind.brain-habits.L4'
gx0, gx1, gy0, gy1 = 100, 740, 120, 420   # axis box
tpx = lambda t: gx0 + (t + 0.7) / 0.8 * (gx1 - gx0)        # t in seconds: -0.7 .. +0.1
b = rect(60, 70, 700, 470, PAPER, 4, 10)
b += line(gx0, gy1, gx1, gy1, 4) + line(gx0, gy1, gx0, gy0, 4)
pts_ = []
for k in range(0, 101):
    t = -0.55 + k / 100 * 0.55
    pts_.append((tpx(t), gy1 - 16 - 190 * ((t + 0.55) / 0.55) ** 2.4))
b += thickline([(gx0, gy1 - 16), (tpx(-0.55), gy1 - 16)] + pts_, '#2b3d8f', 6)
b += line(tpx(-0.2), gy0 + 40, tpx(-0.2), gy1, 3, '#d7263d', '8 7') + tx(tpx(-0.2) - 8, gy0 + 34, 'I decided', 22, 'end', 700, '#d7263d')
b += line(tpx(0), gy0 + 40, tpx(0), gy1, 3, INK, '8 7') + tx(tpx(0), gy0 + 34, 'flick', 22, 'middle', 700)
b += line(tpx(-0.55), gy1 - 8, tpx(-0.55), gy1 + 8, 4) + tx(tpx(-0.55), gy1 + 34, 'about half a second', 19, 'middle', 600) + tx(tpx(-0.55), gy1 + 56, 'before the flick', 19, 'middle', 600)
b += line(tpx(-0.2), gy1 - 8, tpx(-0.2), gy1 + 8, 4) + tx(tpx(-0.2) - 20, gy1 + 34, 'about a fifth', 19, 'middle', 600) + tx(tpx(-0.2) - 20, gy1 + 56, 'of a second before', 19, 'middle', 600)
b += tx(gx0 + 10, gy1 - 40, 'slow build-up of brain activity', 20, 'start', 700, '#2b3d8f') + tx(gx1, gy1 + 78, 'time', 19, 'end', 600)
b += clock(180, 235, 52, 0, 0, '#ffffff') + tx(180, 312, 'fast clock', 19, 'middle', 700)
b += T(400, 52, 'The brain began before the person noticed deciding', 't')
put(U, 'expl.15', b)

# ====== Stroop sheets ======
U = 'sci.mind.brain-habits.L4'
CO = {'red': '#d7263d', 'blue': '#2a6eaf', 'green': '#3a9a4a', 'yellow': '#e6b800'}
b = ''
for k, (nm, x) in enumerate((('A', 40), ('B', 300), ('C', 560))):
    b += sheet(x, 90, 200, 440) + tx(x + 100, 70, 'Sheet ' + nm, 24, 'middle', 800)
# A: patches
cols = ['red', 'blue', 'green', 'yellow']
for r in range(5):
    for c in range(2):
        col = CO[cols[(r * 2 + c + r) % 4]]
        b += rect(62 + c * 90, 112 + r * 80, 76, 62, col, 3, 6)
# B: colour words in other ink colours
words = [('red', 'blue'), ('green', 'red'), ('blue', 'yellow'), ('yellow', 'green'), ('red', 'green'), ('blue', 'red'), ('green', 'yellow'), ('yellow', 'blue')]
for i, (wd, ink) in enumerate(words):
    b += tx(400, 142 + i * 48, wd.upper(), 30, 'middle', 800, CO[ink])
# C: marks nobody can read (made-up shapes, not a real script)
import random
rnd = random.Random(5)
for i in range(8):
    col = CO[cols[(i * 3 + 1) % 4]]
    x0, y0 = 612, 112 + i * 48
    d = ''
    for j in range(4):
        xx = x0 + j * 26
        d += f'M{xx},{y0} q{rnd.choice((-8, 10))},{rnd.randint(8, 26)} {rnd.randint(4, 18)},{rnd.randint(12, 34)} M{xx - 4},{y0 + rnd.randint(6, 20)} l{rnd.randint(12, 22)},{rnd.randint(-6, 10)}'
    b += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
b += tx(140, 566, 'colour patches', 18, 'middle', 600) + tx(400, 566, 'colour words, other inks', 18, 'middle', 600) + tx(660, 566, 'marks no one can read', 18, 'middle', 600)
put(U, 'setup.e1.1', b)

# ====== incubation period: a calendar strip ======
U = 'sci.microorganisms.germs.L4'
def germ(x, y, r=14, col='#7a3fb0'):
    spikes = ''.join(f'<line x1="{x+math.cos(a)*r:.1f}" y1="{y+math.sin(a)*r:.1f}" x2="{x+math.cos(a)*(r+7):.1f}" y2="{y+math.sin(a)*(r+7):.1f}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
    return spikes + circ(x, y, r, col, 3)
b = ''
cw = 58
X0 = 40
for d in range(12):
    x = X0 + d * (cw + 2)
    b += rect(x, 230, cw, 150, '#fffdf5' if d < 11 else '#ffe0e0', 3.5) + tx(x + cw / 2, 258, str(d + 1), 22, 'middle', 800) 
for d in range(1, 11):                                   # growing crowd, drawn very small
    x = X0 + d * (cw + 2) + cw / 2
    n = 1 + int(d ** 1.5 / 1.6)
    for k in range(min(n, 18)):
        gx = x - 20 + (k % 5) * 10; gy = 366 - (k // 5) * 11
        b += circ(gx, gy, 3.2, '#7a3fb0', 0)
b += germ(X0 + cw / 2, 330, 14)
b += arrowl([(X0 + cw / 2, 170), (X0 + cw / 2, 218)], INK, 5) + tx(X0 + cw / 2 - 20, 156, 'germ gets in', 21, 'start', 700)
x12 = X0 + 11 * (cw + 2) + cw / 2
b += circ(x12, 316, 20, '#f2c9a0', 3.5) + f'<path d="M{x12-26},368 Q{x12-26},338 {x12},338 Q{x12+26},338 {x12+26},368Z" fill="#4aa3df" stroke="{INK}" stroke-width="3.5"/>'
b += f'<path d="M{x12+20},308 l16,-4 M{x12+22},318 l18,2 M{x12+20},328 l14,8" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
b += rect(x12 - 92, 190, 96, 36, '#fff', 3, 14) + tx(x12 - 44, 216, 'Achoo!', 22, 'middle', 800)
br_x0, br_x1 = X0 + 1 * (cw + 2) + 6, X0 + 10 * (cw + 2) + cw - 6
b += f'<path d="M{br_x0},410 L{br_x0},426 L{br_x1},426 L{br_x1},410" fill="none" stroke="{INK}" stroke-width="4"/>' + tx((br_x0 + br_x1) / 2, 462, 'incubation period: quiet days while the crowd grows', 22, 'middle', 700)
b += T(400, 66, 'Germs in on day 1, ill on day 12', 't') + tx(400, 108, 'In between, the germs multiply quietly', 21, 'middle', 600)
put(U, 'term.1', b)

# ====== a busy cell like a kitchen map ======
U = 'sci.life-chemistry.enzymes.L5'
b = f'<ellipse cx="400" cy="320" rx="360" ry="250" fill="#e8f6d4" stroke="{INK}" stroke-width="5"/><ellipse cx="400" cy="320" rx="340" ry="230" fill="none" stroke="#7aa05a" stroke-width="2.5" stroke-dasharray="3 8"/>'
shapes = {'c': lambda x, y, col: circ(x, y, 15, col, 3), 's': lambda x, y, col: rect(x - 14, y - 14, 28, 28, col, 3, 3),
          't': lambda x, y, col: poly([(x - 16, y + 13), (x + 16, y + 13), (x, y - 16)], col, 3), 'h': lambda x, y, col: poly([(x + 16 * math.cos(a), y + 16 * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]], col, 3)}
nodes = {}
def path(nm, pos, kinds, cols):
    global b
    for i, (p, k, c) in enumerate(zip(pos, kinds, cols)): nodes[(nm, i)] = p
    for i in range(len(pos) - 1):
        (x0, y0), (x1, y1) = pos[i], pos[i + 1]; a = math.atan2(y1 - y0, x1 - x0)
        b += arrowl([(x0 + 24 * math.cos(a), y0 + 24 * math.sin(a)), (x1 - 24 * math.cos(a), y1 - 24 * math.sin(a))], INK, 3)
    for p, k, c in zip(pos, kinds, cols): b += shapes[k](p[0], p[1], c)
RC = ['#f6c744', '#e8593b', '#4aa3df', '#c9a0dc', '#7fd08a']
path('a', [(120, 190), (200, 150), (290, 190), (380, 150), (470, 190), (560, 150), (650, 190)], 'csthcst', [RC[i % 5] for i in range(7)])
path('b', [(150, 330), (240, 290), (330, 330), (420, 290), (510, 330), (600, 290)], 'hstcsh', [RC[(i + 2) % 5] for i in range(6)])
path('c', [(190, 470), (290, 430), (390, 470), (490, 430), (590, 470)], 'tchsc', [RC[(i + 4) % 5] for i in range(5)])
for (p0, p1) in (((200, 150), (240, 290)), ((380, 150), (420, 290)), ((560, 150), (600, 290)), ((330, 330), (390, 470)), ((510, 330), (490, 430)), ((150, 330), (190, 470)), ((650, 190), (600, 290)), ((290, 190), (330, 330))):
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    b += arrowl([(p0[0] + 24 * math.cos(a), p0[1] + 24 * math.sin(a)), (p1[0] - 24 * math.cos(a), p1[1] - 24 * math.sin(a))], INK, 3)
b += T(400, 60, 'One cell: thousands of reactions at once', 't') + tx(400, 592, 'each arrow is a reaction that turns one molecule into another', 18, 'middle', 600)
put(U, 'expl.0', b)

# ====== coins taped in a notebook, a speaker magnet at the edge ======
U = 'sci.magnets.magnets-and-materials.L5'
def coin11(x, y, r, num='2'):
    ps = [(x + r * math.sin(2 * math.pi * k / 11), y - r * math.cos(2 * math.pi * k / 11)) for k in range(11)]
    return poly(ps, '#d9d9e0', 3.5) + circ(x, y, r * .62, '#c4c4cf', 2) + tx(x, y + r * .26, num, int(r * .8), 'middle', 800, '#555a6b')
b = fillrect(0, 0, 800, 600, '#a0693a') + ''.join(line(0, yy, 800, yy, 2, '#8a5a30') for yy in range(40, 600, 60))
b += notebook(60, 60, 600, 480, True, 36) + T(360, 112, 'Old coins and the magnet', 't')
yrs = [1993, 1994, 1995, 1997, 1998, 1998, 1999]
for k, y in enumerate(yrs):
    cx = 140 + (k % 4) * 125 if k < 4 else 205 + (k - 4) * 125
    cy = 210 if k < 4 else 380
    b += rect(cx - 52, cy - 62, 104, 26, '#f6e8a8', 0, 3, 'opacity=".8"').replace('stroke="1f2440"', '') if False else ''
    b += f'<rect x="{cx-12}" y="{cy-66}" width="24" height="30" fill="#f6e8a8" fill-opacity=".85" stroke="#d6c46a" stroke-width="1.5" transform="rotate(-4 {cx} {cy-66})"/>' + coin11(cx, cy, 46) + tx(cx, cy + 74, str(y), 24, 'middle', 700, '#2b3d8f') + tx(cx, cy + 104, 'NO', 28, 'middle', 800, '#d7263d')
# speaker magnet at the edge
b += f'<g transform="translate(715 300)">{circ(0, 0, 58, "#2a2d3a", 5)}{circ(0, 0, 36, "#555a6b", 4)}{circ(0, 0, 14, "#2a2d3a", 3)}</g>' + tx(715, 392, 'speaker', 20, 'middle', 700) + tx(715, 416, 'magnet', 20, 'middle', 700)
put(U, 'story.6', b)

# ====== a printed page from Nature, 1891, beside her notebook ======
U = 'sci.materials.testing-materials.L3'
b = fillrect(0, 0, 800, 600, '#c99a5e') + ''.join(line(0, yy, 800, yy, 2, '#b08650') for yy in range(30, 600, 52))
b += f'<g transform="rotate(-3 220 300)">{rect(60, 50, 330, 500, "#fbf5e1", 4, 4)}' + tx(225, 100, 'NATURE', 38, 'middle', 800, '#1f2440', 'font-family="serif"') + line(80, 114, 370, 114, 3) + tx(225, 136, 'MARCH 1891', 15, 'middle', 700, '#555a6b')
b += tx(225, 176, 'Surface Tension', 24, 'middle', 700, INK, 'font-family="serif" font-style="italic"')
for i, ww in enumerate((290, 284, 290, 276, 290, 280, 290, 150, 0, 290, 282, 290, 270, 290, 220)):
    if ww: b += line(80, 206 + i * 18, 80 + ww, 206 + i * 18, 3, '#9aa0b4')
b += tx(360, 506, 'AGNES POCKELS', 17, 'end', 700, INK, 'font-family="serif"') + tx(360, 528, 'Brunswick', 15, 'end', 600, '#555a6b', 'font-family="serif" font-style="italic"') + '</g>'
b += f'<g transform="rotate(2 580 320)">' + notebook(440, 120, 300, 400, True) 
for r in range(9):
    b += tx(480, 190 + r * 36, '  '.join(['43', '44', '43', '43', '44'][i % 5] for i in range(5)), 24, 'start', 600, '#2b3d8f', 'font-family="monospace"')
b += tx(590, 150, 'her notebook', 20, 'middle', 700) + '</g>'
put(U, 'story.5', b)

# ====== earthquake: rock slips deep below, ground shakes, homes fall ======
U = 'sci.making-things.design-and-build.L5'
b = fillrect(0, 70, 800, 190, '#bfe3f5') + fillrect(0, 260, 800, 300, '#d8c08a')
b += ''.join(f'<path d="M0,{y} L800,{y}" stroke="#b49a62" stroke-width="3"/>' for y in (330, 400, 470))
# fault: slanted line with blocks displaced
b += poly([(0, 260), (400, 260), (330, 560), (0, 560)], '#cfae72', 0) + poly([(400, 266), (800, 260), (800, 560), (330, 560)], '#c19a5c', 0)
b += line(400, 262, 330, 560, 8, '#7a4a2a') 
b += rect(0, 70, 800, 490, 'none', 4, 10)
b += arrowl([(450, 470), (400, 520)], '#d7263d', 8) + arrowl([(280, 400), (320, 350)], '#d7263d', 8) + tx(560, 500, 'rock deep below', 22, 'middle', 700) + tx(560, 526, 'slips suddenly', 22, 'middle', 700)
# houses
for hx, tilt, state in ((70, 0, 'ok'), (200, -14, 'lean'), (330, 0, 'rubble'), (520, 12, 'lean'), (670, 0, 'rubble')):
    if state == 'rubble':
        b += poly([(hx - 50, 260), (hx - 30, 232), (hx - 10, 250), (hx + 10, 222), (hx + 30, 246), (hx + 52, 260)], '#e8b48a', 4) + poly([(hx - 20, 240), (hx + 14, 226), (hx + 30, 252)], '#c0584a', 3)
    else:
        b += f'<g transform="rotate({tilt} {hx} 260)">{rect(hx-42, 190, 84, 70, "#e8b48a", 4)}{poly([(hx-50, 190), (hx, 150), (hx+50, 190)], "#c0584a", 4)}{rect(hx-9, 222, 18, 38, "#7a4a2a", 3)}{rect(hx+14, 205, 16, 16, "#bfe3f5", 3)}</g>'
for sx in (60, 270, 440, 610):
    b += f'<path d="M{sx},300 q8,-8 16,0 t16,0 t16,0" fill="none" stroke="#d7263d" stroke-width="4" stroke-linecap="round"/>'
b += tx(400, 122, 'The ground shakes and homes fall', 26, 'middle', 800) + tx(400, 156, 'Bhuj, Gujarat, 2001 CE', 21, 'middle', 600)
b = b.replace(tx(400, 156, 'Bhuj, Gujarat, 2001 CE', 21, 'middle', 600), tx(400, 584, 'Bhuj earthquake, Gujarat, 2001 CE', 21, 'middle', 700))
put(U, 'term.24', b)

# ====== the marsh that shrank (made-up picture, not the real outline) ======
U = 'sci.habitats.habitats.L4'
def blob(cx, cy, r, seed=3, n=28):
    rnd = random.Random(seed) if False else None
    ps = []
    for k in range(n):
        a = 2 * math.pi * k / n
        rr = r * (1 + .16 * math.sin(3 * a + 1) + .1 * math.sin(5 * a + 2) + .06 * math.sin(9 * a))
        ps.append((cx + rr * math.cos(a), cy + rr * .86 * math.sin(a)))
    return ps
def area(ps): return abs(sum(ps[i][0] * ps[(i + 1) % len(ps)][1] - ps[(i + 1) % len(ps)][0] * ps[i][1] for i in range(len(ps)))) / 2
import random
b = ''
PW, PH, PY = 236, 270, 130
pxs = (24, 282, 540)
def house(x, y, s=1): return rect(x, y, 14 * s, 11 * s, '#d9dce6', 2.5) + poly([(x - 2, y), (x + 7 * s, y - 7 * s), (x + 14 * s + 2, y)], '#9aa0b4', 2.5)
pan_area = PW * PH
for i, x0 in enumerate(pxs):
    b += rect(x0, PY, PW, PH, '#e8e0c8', 4, 8)
    cx, cy = x0 + PW / 2, PY + PH / 2
    unit = blob(0, 0, 100)
    a1 = area(unit)
    target = (.38, .19, .045)[i] * pan_area            # share of the picture that is marsh (not to scale with real land)
    r = 100 * math.sqrt(target / a1)
    marsh = blob(cx, cy, r)
    if i == 0: b += poly(marsh, '#7fcf8e', 4) + ''.join(f'<path d="M{cx+dx},{cy+dy} l0,-12 M{cx+dx-5},{cy+dy} l5,-10 l5,10" stroke="#2f7a44" stroke-width="3" fill="none"/>' for dx, dy in ((-60, 10), (-20, -30), (30, 20), (50, -20), (0, 50), (-70, -40), (70, 55)))
    elif i == 1:
        b += poly(marsh, '#7fcf8e', 4)
        for (hx, hy) in [(x0 + 20, PY + 70), (x0 + 50, PY + 90), (x0 + 190, PY + 70), (x0 + 200, PY + 235), (x0 + 30, PY + 230), (x0 + 60, PY + 245), (x0 + 205, PY + 120), (x0 + 24, PY + 140), (x0 + 24, PY + 190), (x0 + 205, PY + 180)]: b += house(hx, hy)
        b += line(x0 + 4, PY + 38, x0 + PW - 4, PY + 24, 9, '#8a90a8') + line(x0 + 4, PY + 38, x0 + PW - 4, PY + 24, 2, '#fff', '8 8')
    else:
        b += poly(marsh, '#7fcf8e', 4)
        for hx in range(x0 + 14, x0 + PW - 20, 30):
            for hy in range(PY + 16, PY + PH - 20, 34):
                if math.hypot(hx - cx, hy - cy) > r * 1.5 and abs(hx - (x0 + 118)) > 18 and not (PY + 6 < hy < PY + 50) and math.hypot(hx - (cx + r * 1.15), hy - (cy + r * 1.34)) > 40: b += house(hx, hy)
        b += line(x0 + 4, PY + 38, x0 + PW - 4, PY + 24, 9, '#8a90a8') + line(x0 + 4, PY + 38, x0 + PW - 4, PY + 24, 2, '#fff', '8 8') + line(x0 + 118, PY + 4, x0 + 118, PY + PH - 4, 9, '#8a90a8')
        b += poly([(cx + r * .6, cy + r * .95), (cx + r * 1.7, cy + r * .9), (cx + r * 1.6, cy + r * 1.7), (cx + r * .5, cy + r * 1.65)], '#9b8f7a', 3.5) + tx(cx + r * 1.15, cy + r * 1.34 + 6, 'dump', 15, 'middle', 700)
b += tx(pxs[0] + PW / 2, 116, '1960s', 24, 'middle', 800) + tx(pxs[1] + PW / 2, 116, 'then buildings and roads spread', 18, 'middle', 700) + tx(pxs[2] + PW / 2, 116, 'today', 24, 'middle', 800)
b += tx(pxs[0] + PW / 2, 432, 'about 5,500 hectares', 20, 'middle', 700) + tx(pxs[2] + PW / 2, 432, 'about 600 to 700', 20, 'middle', 700) + tx(pxs[2] + PW / 2, 456, 'hectares left', 20, 'middle', 700)
b += T(400, 52, 'Pallikaranai marsh, Chennai: a shrinking home', 't') + tx(400, 540, 'schematic picture, not the real outline: green is marsh', 18, 'middle', 600)
put(U, 'expl.14', b)

# ====== ancient continents (GPlates web service, Merdith et al. 2021 plate model, CC BY 4.0) ======
GP = '/tmp/claude-0/s/794424003747/scratchpad/gp/'
_cache = {}
def gp_land(t):
    if ('c', t) not in _cache:
        d = json.load(open(GP + f'c{t}.json'))
        _cache[('c', t)] = [r for f in d['features'] for r in (f['geometry']['coordinates'] if f['geometry']['type'] == 'Polygon' else [p[0] for p in f['geometry']['coordinates']])[:1]]
    return _cache[('c', t)]
def gp_pts(t):
    if ('p', t) not in _cache: _cache[('p', t)] = {k: [r for r in v if len(r) > 2] for k, v in json.load(open(GP + f'pts{t}.json')).items()}
    return _cache[('p', t)]
GCOL = {'AFR': '#f6c744', 'SAM': '#e8593b', 'ANT': '#c9a0dc', 'AUS': '#4aa3df', 'IND': '#f28c28', 'MDG': '#e07a9b', 'NZL': '#7fd08a'}
def BIG(rs): return max(rs, key=lambda r: (max(p[0] for p in r) - min(p[0] for p in r)) * (max(p[1] for p in r) - min(p[1] for p in r)))
def centroid(rings):
    xs = [p[0] for r in rings for p in r]; ys = [p[1] for r in rings for p in r]
    # average on the sphere
    x = sum(math.cos(math.radians(la)) * math.cos(math.radians(lo)) for lo, la in zip(xs, ys)); y = sum(math.cos(math.radians(la)) * math.sin(math.radians(lo)) for lo, la in zip(xs, ys)); z = sum(math.sin(math.radians(la)) for la in ys)
    return math.degrees(math.atan2(y, x)), math.degrees(math.atan2(z, math.hypot(x, y)))
def gp_globe(g, t, hi=('AFR', 'SAM', 'ANT', 'AUS', 'IND', 'MDG'), bg=True, lw=2.5, clip=None):
    clip = clip or g.R
    s = f'<defs><clipPath id="{g.id}"><circle cx="{g.cx}" cy="{g.cy}" r="{clip}"/></clipPath></defs><circle cx="{g.cx}" cy="{g.cy}" r="{clip}" fill="{OCEAN}"/><g clip-path="url(#{g.id})">'
    if bg:
        d = ''.join(g.ring(r) for r in gp_land(t))
        s += f'<path d="{d}" fill="#e9e3c8" stroke="#e9e3c8" stroke-width="1.2" fill-rule="evenodd"/>'
    pt = gp_pts(t)
    for k in hi:
        d = ''.join(g.ring(r) for r in pt.get(k, []))
        s += f'<path d="{d}" fill="{GCOL[k]}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round" fill-rule="evenodd"/>'
    return s
def gp_end(g, extra='', clip=None): return f'{extra}</g><circle cx="{g.cx}" cy="{g.cy}" r="{clip or g.R}" fill="none" stroke="{INK}" stroke-width="4"/>'

# ====== India's long journey: four small globes ======
U = 'sci.habitats.where-life-lives.L5'
b = ''
caps = [(100, 'joined to', 'Madagascar'), (70, 'alone in', 'the sea'), (50, 'near Asia', ''), (0, 'pressed into Asia,', 'mountains rise')]
labs = {100: ('Madagascar', 'India'), 70: ('', 'India'), 50: ('', 'India'), 0: ('', 'India')}
for i, (t, c1, c2) in enumerate(caps):
    cxp = 105 + i * 197
    ci = centroid(gp_pts(t)['IND']); 
    g = Globe(cxp, 250, 92 * 1.45, ci[1] + 4, ci[0] + 0)
    s = gp_globe(g, t, ('IND', 'MDG'), True, 2.5, 92)
    if t == 0:
        # mountains along the north edge of India (Himalaya)
        for lo, la in ((75, 35), (78, 33), (81, 30.6), (84.5, 28.8), (88, 28.3), (91.5, 28.3), (95, 28.8)):
            pz = g.at(lo, la)
            if pz: s += poly([(pz[0] - 8, pz[1] + 6), (pz[0], pz[1] - 10), (pz[0] + 8, pz[1] + 6)], '#8a90a8', 2.5) + poly([(pz[0] - 2.5, pz[1] - 5), (pz[0], pz[1] - 10), (pz[0] + 2.5, pz[1] - 5)], '#fff', 1.5)
    b += s + gp_end(g, '', 92)
    pi = g.at(*ci)
    b += tx(cxp, 125, (str(t) + ' million') if t else 'today', 20, 'middle', 700) + (tx(cxp, 147, 'years ago', 20, 'middle', 700) if t else '')
    b += tx(cxp, 368, c1, 19, 'middle', 700) + tx(cxp, 392, c2, 19, 'middle', 700)
b += arrowl([(60, 440), (740, 440)], INK, 6) + tx(400, 428, 'time', 19, 'middle', 600)
b += T(400, 56, "India's long journey north", 't')
b += tx(400, 480, 'orange: India   pink: Madagascar', 19, 'middle', 600) + tx(400, 510, 'dates are rounded: scientists differ by several million years', 17, 'middle', 500) + tx(400, 546, 'positions: GPlates plate model (Merdith et al. 2021)', 15, 'middle', 500, '#555a6b')
put(U, 'expl.4', b)

# ====== Gondwana: today's lands fitted back together (about 200 million years ago) ======
def gondwana(uid, key, ttl, cols, pale=False, merge_mdg=False):
    pt = gp_pts(200)
    groups = ['AFR', 'SAM', 'ANT', 'AUS', 'IND'] + ([] if merge_mdg else ['MDG'])
    allr = [r for k in groups for r in pt[k]]
    if merge_mdg: allr += pt['MDG']
    ci = centroid(allr)
    g = Globe(400, 330, 235, ci[1] - 6, ci[0])
    s = f'<defs><clipPath id="{g.id}"><circle cx="{g.cx}" cy="{g.cy}" r="{g.R}"/></clipPath></defs><circle cx="{g.cx}" cy="{g.cy}" r="{g.R}" fill="{OCEAN}"/><g clip-path="url(#{g.id})">'
    s += f'<path d="{"".join(g.ring(r) for r in gp_land(200))}" fill="#e9e3c8" stroke="#e9e3c8" stroke-width="1.2" fill-rule="evenodd"/>' if False else ''
    names = {'AFR': 'Africa', 'SAM': 'South America', 'ANT': 'Antarctica', 'AUS': 'Australia', 'IND': 'India', 'MDG': 'Madagascar'}
    tl = ''
    outl = ''
    for k in groups + (['MDG'] if merge_mdg else []):
        col = cols[k]
        d = ''.join(g.ring(r) for r in pt[k])
        s += f'<path d="{d}" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
        outl += f'<path d="{d}" fill="{col}" stroke="none"/>'
    s += outl + f'</g><circle cx="{g.cx}" cy="{g.cy}" r="{g.R}" fill="none" stroke="{INK}" stroke-width="5"/>'
    for k in groups:
        xy = [g.P(*q)[:2] for q in BIG(pt[k])]
        p = ((min(x for x, y in xy) + max(x for x, y in xy)) / 2, (min(y for x, y in xy) + max(y for x, y in xy)) / 2)
        if p: tl += tx(p[0], p[1] + (6 if k != 'MDG' else 0), names[k], 20 if k not in ('IND', 'MDG') else 16, 'middle', 700, INK, 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
    return s + tl
PC = {'AFR': '#f6c744', 'SAM': '#e8593b', 'ANT': '#c9a0dc', 'AUS': '#4aa3df', 'IND': '#f28c28', 'MDG': '#e07a9b'}
PALE = {'AFR': '#f7e3a1', 'SAM': '#f2b9a8', 'ANT': '#e3d3ee', 'AUS': '#c5e6a8', 'IND': '#f7cfa0', 'MDG': '#f7e3a1'}
put('sci.habitats.where-life-lives.L5', 'term.6', gondwana('', '', '', PC) + T(400, 40, 'Gondwana: one great southern land', 't'))
put('sci.habitats.where-life-lives.L4', 'term.10', gondwana('', '', '', PALE, True, True) + T(400, 40, 'Gondwana: five lands fitted together', 't'))

# ====== Wegener: today's map, and the lands once joined ======
def layered(g, t, ks, pale=None):
    pt = gp_pts(t); s = ''; o = ''
    for k in ks:
        d = ''.join(g.ring(r) for r in pt[k])
        s += f'<path d="{d}" fill="{GCOL[k]}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
        o += f'<path d="{d}" fill="{GCOL[k]}" stroke="none"/>'
    return s + o
U = 'sci.how-we-know.stories-of-discovery.L4'
# top: today, equirectangular strip
FW = Flat(50, 80, 700, 226, -180, 180, -64, 54)
b = rect(50, 80, 700, 226, OCEAN, 4)
b += f'<defs><clipPath id="wtop"><rect x="50" y="80" width="700" height="226"/></clipPath></defs><g clip-path="url(#wtop)">'
bgd = ''.join(f'<path d="{FW.path(r)}"/>' for r in gp_land(0) if r and max(p[0] for p in r) - min(p[0] for p in r) < 300)
b += f'<g fill="#e9e3c8" stroke="#e9e3c8" stroke-width="1.2">{bgd}</g>'
pt0 = gp_pts(0)
top_o = ''
for k in ('AFR', 'SAM', 'IND', 'AUS', 'ANT', 'MDG'):
    d = ''.join(f'<path d="{FW.path(r)}"/>' for r in pt0[k] if r and max(p[0] for p in r) - min(p[0] for p in r) < 300)
    b += f'<g fill="{GCOL[k]}" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round">{d}</g>'
    top_o += f'<g fill="{GCOL[k]}" stroke="none">{d}</g>'
b += top_o
b += '</g>' + rect(50, 80, 700, 226, 'none', 4) + T(400, 66, 'Today', 't')
gW = Globe(400, 446, 128, -22, centroid([r for k in ('AFR', 'SAM', 'ANT', 'AUS', 'IND') for r in gp_pts(200)[k]])[0])
ci = centroid([r for k in ('AFR', 'SAM', 'ANT', 'AUS', 'IND') for r in gp_pts(200)[k]])
gW = Globe(400, 450, 122, -14, ci[0] + 20)
b += gp_globe(gW, 200, (), True) + layered(gW, 200, ('AFR', 'SAM', 'ANT', 'AUS', 'IND', 'MDG')) + gp_end(gW)
b += tx(640, 430, 'About 200 million', 21, 'middle', 700) + tx(640, 456, 'years ago:', 21, 'middle', 700) + tx(640, 482, 'one landmass', 21, 'middle', 700)
for k, lo0, la0 in (('SAM', -60, -12), ('AFR', 20, 5), ('IND', 78, 21), ('AUS', 134, -25)):
    p0 = FW.P(lo0, la0); r = BIG(gp_pts(200)[k]); cc = centroid([r]); p1 = gW.at(*cc)
    if p1: b += arrowl([(p0[0], p0[1] + 18), ((p0[0] + p1[0]) / 2 + (p1[0] - p0[0]) * 0.05, (p0[1] + p1[1]) / 2), (p1[0], p1[1] - 18)], INK, 3.5, '8 6')
put(U, 'expl.6', b + tx(400, 592, 'positions long ago: GPlates plate model (Merdith et al. 2021)', 14, 'middle', 500, '#555a6b'))

# ====== Australia drifts away from Antarctica: four views from the south ======
U = 'sci.habitats.where-life-lives.L5'
b = ''
caps = [(100, 'still beside', 'Antarctica'), (70, 'starting to', 'pull away'), (45, 'almost free', ''), (0, 'far to the north', '')]
for i, (t, c1, c2) in enumerate(caps):
    cxp = 105 + i * 197
    g = Globe(cxp, 255, 92 * 1.35, -58, 130 + (0 if t < 100 else 0))
    pt = gp_pts(t)
    s = gp_globe(g, t, (), True, 2.5, 92) + layered(g, t, ('ANT', 'AUS'))
    b += s + gp_end(g, '', 92)
    b += tx(cxp, 125, (str(t) + ' million') if t else 'today', 20, 'middle', 700) + (tx(cxp, 147, 'years ago', 20, 'middle', 700) if t else '')
    b += tx(cxp, 375, c1, 19, 'middle', 700) + (tx(cxp, 399, c2, 19, 'middle', 700) if c2 else '')
b += arrowl([(60, 440), (740, 440)], INK, 6) + tx(400, 428, 'time', 19, 'middle', 600)
b += T(400, 56, 'Australia drifts north, carrying its marsupials', 't')
b += tx(400, 482, 'blue: Australia   purple: Antarctica', 19, 'middle', 600) + tx(400, 512, 'dates are rounded: scientists differ by several million years', 17, 'middle', 500) + tx(400, 546, 'positions: GPlates plate model (Merdith et al. 2021)', 15, 'middle', 500, '#555a6b')
put(U, 'expl.6', b)

# ====== world map: where things live, with a coconut afloat ======
U = 'sci.habitats.where-life-lives.L4'
fw = Flat(30, 84, 700, 350, -180, 180, -80, 80)
b = fw.base() + fw.end()
sites = [('kangaroo (Australia)', 134, -25, RED, (0, 38)), ('purple frog (South India)', 76.8, 10.6, PURPLE, (-18, -18)), ('dodo (Mauritius)', 57.55, -20.3, ORG, (-30, 34))]
for nm, lo, la, col, (dx, dy) in sites:
    p = fw.P(lo, la); b += pin(*p, col, 9)
for nm, lo, la, col, (dx, dy) in sites:
    p = fw.P(lo, la); b += tx(p[0] + dx, p[1] + dy, nm, 20, 'end' if 'frog' in nm or 'dodo' in nm else 'middle', 700, INK, 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
# inset: a floating coconut crossing the sea from the Kerala coast
fi = Fmap(560, 448, 136, 72, 80, 3, 12)
inset = region(fi) + '<g>' + fi.end(thickline([fi.P(76.3, 9.9), fi.P(75.6, 8.0), fi.P(74.4, 6.0), fi.P(73.6, 4.4)], INK, 4, '3 8') + circ(*fi.P(73.6, 4.4), 7, '#a0693a', 2.5))
b += inset + '</g>' + tx(fi.x + fi.w / 2, 440, 'a coconut afloat: Kerala coast to the Maldives', 17, 'middle', 700) if False else ''
b += region(fi) + fi.end(thickline([fi.P(76.3, 9.9), fi.P(75.5, 8.0), fi.P(74.4, 6.0), fi.P(73.6, 4.4)], INK, 4, '3 8') + circ(*fi.P(73.6, 4.4), 7, '#a0693a', 2.5))
b += tx(fi.x + fi.w / 2, 440 + 0, '', 10) + tx(fi.x - 14, 500, 'a coconut afloat', 21, 'end', 700) + tx(fi.x - 14, 526, 'crosses the sea', 21, 'end', 700) + tx(fi.x - 14, 552, 'to a new shore', 21, 'end', 700)
b += T(400, 56, 'Who lives where, and how a seed can travel', 't') + tx(220, 590, '', 10)
put(U, 'summary', b)

# ====== South India: the Nilgiri tahr's few high hills ======
U = 'sci.habitats.where-life-lives.L5'
f = Fmap(300, 66, 470, 72, 82, 6, 17)
b = india(f, {'_all': '#d7ebb8'})
patches = [(76.65, 11.35, .30, .25, 'Nilgiri hills', (-210, -8)), (77.05, 10.2, .34, .28, 'Anamalai, Eravikulam', (-250, 18)), (77.3, 8.65, .20, .16, 'Agasthyamalai', (-230, 40))]
over = ''
for lo, la, rx, ry, nm, off in patches:
    over += ell(f, lo, la, rx, ry, '#d7263d', .85)
b += f.end(over)
for lo, la, rx, ry, nm, off in patches:
    p = f.P(lo, la)
    b += thickline([(p[0] - 10, p[1]), (p[0] + off[0] + 150 if False else 270, p[1] + off[1] * 0)], INK, 2.5) if False else ''
    b += tx(285, p[1] + 6, nm, 21, 'end', 700) + line(290, p[1], p[0] - 14, p[1], 2.5)
b += tx(150, 560, 'red: hill patches where the Nilgiri tahr lives', 19, 'middle', 600) + tx(150, 586, '(approximate, drawn by hand)', 16, 'middle', 500, '#555a6b') if False else ''
b += tx(400, 590, 'red: the hills where the Nilgiri tahr lives (patches are approximate)', 19, 'middle', 600)
b += T(400, 44, "A kind's range can be only a few hill tops", 't')
put(U, 'term.1', b)

# ====== Partition: the new line through Punjab and Bengal, and people crossing both ways ======
def shared_border(a_rings, b_rings, tol=0.06):
    grid = {}
    for r in a_rings:
        for x, y in r: grid.setdefault((round(x / tol), round(y / tol)), []).append((x, y))
    def near(p):
        gx, gy = round(p[0] / tol), round(p[1] / tol)
        return any(math.hypot(q[0] - p[0], q[1] - p[1]) <= tol for dx in (-1, 0, 1) for dy in (-1, 0, 1) for q in grid.get((gx + dx, gy + dy), []))
    segs = []
    for r in b_rings:
        cur = []
        for i in range(len(r)):
            if near(r[i]): cur.append(r[i])
            else:
                if len(cur) > 1: segs.append(cur)
                cur = []
        if len(cur) > 1: segs.append(cur)
    return segs
U = 'sci.india.unity-in-diversity.L5'
f = Fmap(120, 60, 500, 60, 98, 6, 38)
rings_of_c = lambda a3: [r for c in M.CN if c['properties']['ADM0_A3'] == a3 for r in rings_of(c['geometry'])]
pak, bgd = rings_of_c('PAK'), rings_of_c('BGD')
b = india(f, {'_all': '#d7ebb8'})
b += f'<g fill="#f6d28a" stroke="#c9a14a" stroke-width="1.5" fill-rule="evenodd">{pathd(f, pak)}{pathd(f, bgd)}</g>'
bd = [[q for q in s_ if q[1] <= 32.6] for s_ in shared_border(M.IND_RINGS, pak)] + shared_border(M.IND_RINGS, bgd)
bd = [s_ for s_ in bd if len(s_) > 1]
bl = ''.join(thickline([f.P(*p) for p in s_], '#d7263d', 5) for s_ in bd)
b += f.end(bl)
def cross(p0, p1, col):
    a, c = f.P(*p0), f.P(*p1); return arrowl([a, c], col, 6)
b += cross((72.0, 32.0), (76.4, 32.0), '#2b3d8f') + cross((76.4, 29.8), (72.0, 29.8), '#7a3fb0')
b += cross((91.8, 25.6), (87.0, 25.6), '#2b3d8f') + cross((86.8, 22.4), (91.4, 22.4), '#7a3fb0')
b += tx(150, 300, 'Pakistan', 22, 'start', 700, INK, 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
b += tx(f.P(82, 22)[0], f.P(82, 22)[1] - 40, 'India', 26, 'middle', 700, INK, 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
bp = f.P(90.2, 24.0)
b += tx(bp[0] + 30, bp[1] - 96, 'Bangladesh', 20, 'middle', 700, INK, 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"') + tx(bp[0] + 30, bp[1] - 76, '(East Pakistan then)', 15, 'middle', 600, INK, 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
b += rect(30, 470, 740, 110, 'none', 0)
b += line(135, 420, 185, 420, 5, '#d7263d') + tx(195, 426, 'the new line', 18, 'start', 700)
b += arrowl([(135, 456), (185, 456)], '#2b3d8f', 5) + arrowl([(185, 482), (135, 482)], '#7a3fb0', 5) + tx(195, 462, 'people crossing', 17, 'start', 700) + tx(195, 482, 'both ways', 17, 'start', 700)
b += T(400, 36, 'Partition, 1947: a line, and people crossing it', 't')
put(U, 'term.33', b)

# ====== linguistic area: overlapping circles of language families over India ======
U = 'sci.india.unity-in-diversity.L5'
f = Fmap(240, 70, 500, 67, 99, 5.5, 37.5)
b = india(f, {'_all': '#eef3dc'})
circs = [('Indo-Aryan', 80.0, 26.0, 9.0, '#e8593b'), ('Dravidian', 78.0, 14.0, 8.0, '#4aa3df'), ('Munda', 85.5, 21.5, 4.6, '#f6c744'), ('Tibeto-Burman', 93.5, 27.0, 5.4, '#7fd08a')]
over = ''.join(ell(f, lo, la, r, r * 1.0, col, .42) for _, lo, la, r, col in circs)
b += f.end(over)
b += tx(f.P(75.5, 31.8)[0], f.P(75.5, 31.8)[1], 'Indo-Aryan', 21, 'middle', 800, '#8a2b17', 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
b += tx(f.P(77, 10.2)[0], f.P(77, 10.2)[1], 'Dravidian', 21, 'middle', 800, '#1f5f93', 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
b += tx(f.P(86, 22.0)[0] - 4, f.P(86, 22.0)[1], 'Munda', 19, 'middle', 800, '#8a6a00', 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
b += tx(f.P(94, 29.5)[0], f.P(94, 29.5)[1], 'Tibeto-Burman', 18, 'middle', 800, '#2f7a44', 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
b += tx(40, 150, 'Each circle is one', 20, 'start', 700) + tx(40, 176, 'language family.', 20, 'start', 700) + tx(40, 224, 'Where they overlap,', 20, 'start', 700) + tx(40, 250, 'speakers have lived', 20, 'start', 700) + tx(40, 276, 'side by side for', 20, 'start', 700) + tx(40, 302, 'a long time and', 20, 'start', 700) + tx(40, 328, 'share some sounds.', 20, 'start', 700)
b += tx(40, 400, 'a sketch: the circles', 16, 'start', 600, '#555a6b') + tx(40, 420, 'are only rough', 16, 'start', 600, '#555a6b') + tx(40, 440, 'guides, not borders', 16, 'start', 600, '#555a6b')
b += T(400, 40, 'Languages of different families overlap', 't')
put(U, 'term.13', b)

# ====== ancestry: three streams flow into one river (made-up picture of an idea) ======
U = 'sci.india.unity-in-diversity.L5'
f = Fmap(40, 66, 420, 44, 98, 6, 52)
b = region(f, '#eef3dc')
RV = [f_ for f_ in json.load(open(L.GEO + 'ne_10m_rivers.geojson'))['features'] if f_['properties'].get('name') == 'Ganges']
gl = []
for r in RV:
    g_ = r['geometry']; gl += g_['coordinates'] if g_['type'] == 'MultiLineString' else [g_['coordinates']]
gl = max(gl, key=len)
if gl[0][0] > gl[-1][0]: gl = gl[::-1]
gp_ = [f.P(*p) for p in gl]
sc = ('#e8593b', '#4aa3df', '#f6c744')
b += thickline(gp_, '#ffffff', 26)
for k, col in enumerate(sc): b += thickline(gp_, col, 20, '24 48', f'style="stroke-dashoffset:{-k*24}"')
b += thickline(gp_, INK, 1.5, None, 'opacity=".0"')
def stream(pts_ll, col, w=12):
    ps = [f.P(*p) for p in M.smooth(pts_ll)]
    return arrowl(ps, col, w)
b += stream([(78, 16), (79.6, 20), (80.4, 24.4)], '#4aa3df') 
b += stream([(52, 34), (62, 33), (70, 30.5), (77, 27.2)], '#e8593b')
b += stream([(52, 49), (62, 44), (72, 36.5), (78.5, 28.6)], '#f6c744')
b += f.end()
b += tx(500, 120, 'Streams of ancestry', 22, 'start', 800)
b += circ(512, 160, 9, '#4aa3df', 2.5) + tx(530, 166, 'South Asian', 18, 'start', 600) + tx(530, 188, 'hunter-gatherers', 18, 'start', 600)
b += circ(512, 232, 9, '#e8593b', 2.5) + tx(530, 238, 'early farmers', 18, 'start', 600) + tx(530, 260, 'related to Iran', 18, 'start', 600)
b += circ(512, 304, 9, '#f6c744', 2.5) + tx(530, 310, 'herders of the grass-', 18, 'start', 600) + tx(530, 332, 'lands north of the', 18, 'start', 600) + tx(530, 354, 'Black Sea', 18, 'start', 600)
b += tx(500, 410, 'Nearly every group', 19, 'start', 700) + tx(500, 434, 'today is a mixture', 19, 'start', 700) + tx(500, 458, 'of several of these.', 19, 'start', 700)
b += tx(400, 570, 'arrows show where ancestry came from, not travel routes', 17, 'middle', 500, '#555a6b')
b += T(400, 40, 'Many streams, one river', 't')
put(U, 'expl.7', b)

# ====== trade: four everyday things joined to other countries ======
U = 'sci.india.government-and-rights.L3'
g = Globe(400, 335, 215, 22, 62)
b = g.full()
tg = {'China': (104, 35), 'Saudi Arabia': (45, 24), 'Iraq': (43.7, 33.0), 'UK': (-1.5, 53.0)}
def phone(x, y): return f'<g transform="translate({x} {y})">{rect(-20, -34, 40, 68, "#2a2d3a", 4, 8)}{rect(-15, -26, 30, 46, "#9fd0ee", 2, 2)}{circ(0, 27, 3, "#9aa0b4", 1.5)}</g>'
def sack(x, y): return f'<g transform="translate({x} {y})"><path d="M-30,34 Q-38,0 -22,-26 L-12,-34 L12,-34 L22,-26 Q38,0 30,34Z" fill="#e8d6a0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M-14,-34 L-8,-24 L8,-24 L14,-34" fill="none" stroke="{INK}" stroke-width="3"/>{tx(0, 16, "RICE", 16, "middle", 800)}</g>'
def sari(x, y): return f'<g transform="translate({x} {y})"><path d="M-34,-30 Q-10,-42 12,-30 T40,-30 L40,32 Q16,42 -4,32 T-34,32Z" fill="#d7263d" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M-34,22 Q-10,32 12,22 T40,22" fill="none" stroke="#f2c14e" stroke-width="6"/></g>'
def oil(x, y): return f'<g transform="translate({x} {y})"><path d="M-14,34 L-14,-4 Q-14,-14 -8,-18 L-8,-30 L8,-30 L8,-18 Q14,-14 14,-4 L14,34Z" fill="#f2c14e" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>{rect(-9, -38, 18, 10, "#555a6b", 3, 2)}{rect(-14, 6, 28, 16, "#fff6e0", 2)}</g>'
items = [('phone', phone, (710, 170), 'China', 'parts from China'), ('rice', sack, (90, 490), 'Saudi Arabia', 'sold to Saudi Arabia'), ('oil', oil, (90, 300), 'Iraq', 'bought from Iraq'), ('silk sari', sari, (90, 120), 'UK', 'sold in the UK')]
lines_ = ''; icons = ''
for nm, fn, (ix, iy), cn, cap in items:
    lo, la = tg[cn]; p = g.at(lo, la)
    if not p: continue
    lines_ += thickline([(ix, iy), p], INK, 3.5, '3 9') + pin(*p, RED, 8)
    icons += fn(ix, iy) + tx(ix, iy + 62, cap, 17, 'middle', 700)
ip = g.at(78.5, 22.5)
b += lines_ + pin(*ip, '#f28c28', 12) + tx(ip[0], ip[1] + 34, 'India', 21, 'middle', 800, INK, 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
for cn in ('China', 'Saudi Arabia', 'Iraq', 'UK'):
    p = g.at(*tg[cn]); dx, dy = {'China': (26, -12), 'Saudi Arabia': (-6, 28), 'Iraq': (-14, -14), 'UK': (-4, -14)}[cn]
    b += tx(p[0] + dx, p[1] + dy, cn, 17, 'middle', 700, INK, 'stroke="#fff6e0" stroke-width="4" paint-order="stroke"')
b += icons + T(400, 36, 'Everyday things travel between countries', 't') + tx(400, 592, 'examples: each thing is joined to one country it trades with', 16, 'middle', 500, '#555a6b')
put(U, 'expl.13', b)

# ====== a coast: the long wavy line between land and sea ======
U = 'sci.how-we-know.measuring-things.L4'
f = Fmap(230, 66, 490, 67, 99, 5.5, 37.5)
b = region(f, '#d7ebb8') + f.end()
for (lo, la, nm, tx_, ty, a) in ((72.7, 19.0, 'west coast', 150, 280, 'end'), (80.4, 14.5, 'east coast', 790, 400, 'end'), (77.6, 8.2, 'south tip', 150, 520, 'end')):
    p = f.P(lo, la)
    b += arrowl([(tx_ + (6 if a == 'end' and tx_ < 400 else (-90 if tx_ > 400 else -6)), ty - 8), p], INK, 4) + tx(tx_, ty, nm, 22, a, 700)
b += T(400, 40, 'A coast is where the land meets the sea', 't') + tx(400, 586, "India's coast runs round the south and both sides", 19, 'middle', 600)
put(U, 'term.46', b)

# ====== epidemic: the same made-up district in a usual month and in an epidemic ======
U = 'sci.health.how-diseases-spread.L5'
def district(x, y, w, h):
    cx, cy = x + w / 2, y + h / 2
    return [(cx + w * .46 * math.cos(a) * (1 + .1 * math.sin(3 * a + 1)), cy + h * .46 * math.sin(a) * (1 + .09 * math.sin(2 * a + 2))) for a in [k * math.pi / 14 for k in range(28)]]
def inside(ps, x, y):
    n = len(ps); c = False
    for i in range(n):
        x1, y1 = ps[i]; x2, y2 = ps[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
rnd = random.Random(11)
def dots(ps, n, col, r=6, seed=1):
    rr = random.Random(seed); out_ = ''; k = 0
    xs = [p[0] for p in ps]; ys = [p[1] for p in ps]
    while k < n:
        x, y = rr.uniform(min(xs), max(xs)), rr.uniform(min(ys), max(ys))
        if inside(ps, x, y): out_ += circ(round(x), round(y), r, col, 2); k += 1
    return out_
b = ''
for x0, ttl, n, seed in ((30, 'A usual month', 7, 4), (410, 'An epidemic month', 70, 5)):
    ps = district(x0, 110, 360, 400)
    b += poly(ps, '#e8f1d2', 4) + tx(x0 + 180, 96, ttl, 24, 'middle', 800)
    b += ''.join(line(x0 + 30, 140 + k * 70, x0 + 330, 160 + k * 70, 1.5, '#b9ad86', '4 8') for k in range(5))
    b += dots(ps, n, '#d7263d', 6, seed)
b += circ(60, 560, 7, '#d7263d', 2) + tx(76, 567, '= one person ill with the fever (a made-up district)', 18, 'start', 600)
b += T(400, 50, 'Epidemic: far more cases than usual, over a wide area', 's')
put(U, 'term.5', b)

# ====== epidemiology: dots on a street map, a magnifying glass ======
U = 'sci.health.how-diseases-spread.L5'
b = fillrect(40, 70, 720, 490, '#f3ead2') + rect(40, 70, 720, 490, 'none', 4, 6)
xs_ = [90, 230, 370, 510, 650]; ys_ = [110, 230, 350, 470]
for i in range(4):
    for j in range(3):
        b += rect(xs_[j] + 18 + (140 if False else 0) + (0), ys_[i] + 12 if False else 0, 0, 0, 'none', 0)
# blocks between streets
for i in range(len(ys_) - 1):
    for j in range(len(xs_) - 1):
        b += rect(xs_[j] + 22, ys_[i] + 22, xs_[j + 1] - xs_[j] - 44, ys_[i + 1] - ys_[i] - 44, '#d9c9a3', 3, 4)
b += ''.join(line(xs_[0] - 40, y, xs_[-1] + 40, y, 3, '#9a8a66') for y in ys_ if False)
rr = random.Random(21); pump = (370, 350)
ds = ''
placed = 0
while placed < 64:
    k = 0
    # dots along the streets, thicker near the pump
    if rr.random() < .5: x = rr.choice(xs_); y = rr.uniform(ys_[0], ys_[-1]); 
    else: y = rr.choice(ys_); x = rr.uniform(xs_[0], xs_[-1])
    d_ = math.hypot(x - pump[0], y - pump[1])
    if rr.random() < min(1, 55 / (d_ + 25)) ** 2: ds += rect(round(x - 6), round(y - 6), 12, 12, '#1f2440', 1.5, 2); placed += 1
b += ds + f'<g transform="translate({pump[0]} {pump[1]})">{circ(0, 0, 16, "#4aa3df", 4)}{rect(-4, -34, 8, 20, "#6b7a99", 3)}</g>'
b += tx(pump[0] + 24, pump[1] + 38, 'pump', 21, 'start', 800, INK, 'stroke="#f3ead2" stroke-width="5" paint-order="stroke"')
# magnifying glass
b += f'<g transform="translate(520 270)"><circle cx="0" cy="0" r="86" fill="#ffffff" fill-opacity=".25" stroke="{INK}" stroke-width="8"/><line x1="62" y1="62" x2="150" y2="150" stroke="#7a4a2a" stroke-width="16" stroke-linecap="round"/><line x1="62" y1="62" x2="150" y2="150" stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity=".0"/></g>'
b += rect(60, 494, 330, 56, '#fffdf5', 3, 8) + tx(225, 520, 'one dark square = one death', 19, 'middle', 700) + tx(225, 542, 'from cholera, marked at the home', 17, 'middle', 600)
b += tx(560, 518, 'a made-up street map in the style', 17, 'middle', 600) + tx(560, 540, "of John Snow's 1854 map", 17, 'middle', 600)
b += T(400, 50, 'Dots on a map show who falls ill, and where', 's')
put(U, 'term.28', b)

# ====== a model: a paper map beside the real field ======
U = 'sci.health.how-diseases-spread.L5'
b = rect(30, 90, 360, 420, '#bfe3f5', 4, 10) + fillrect(34, 300, 352, 206, '#9ad07a') + tree(90, 330, 1.0) + tree(330, 322, .9)
for k in range(7): b += f'<path d="M{56+k*0},{520-k*0}" />' 
for k in range(6): b += f'<path d="M{60+k*10},500 L{130+k*30},330" stroke="#4c9a3a" stroke-width="5" stroke-linecap="round" opacity="0"/>'
for r_ in range(5):
    y = 360 + r_ * 28
    b += line(100, y, 340, y, 6, '#5fae4a') + ''.join(circ(110 + c * 40, y - 6, 5, '#3a8a3a', 0) for c in range(7))
b += rect(30, 90, 360, 420, 'none', 4, 10) + tx(210, 140, 'the real field', 26, 'middle', 800)
b += sun(330, 200, 22)
b += f'<g transform="rotate(-3 590 300)">{rect(430, 110, 330, 380, PAPER, 4, 4)}{rect(462, 170, 266, 190, "#d7ebb8", 3, 2)}'
for r_ in range(4): b += line(470, 195 + r_ * 36, 720, 195 + r_ * 36, 3, '#5fae4a')
b += rect(470, 330, 40, 20, '#9fd0ee', 2.5, 4) + circ(690, 330, 10, '#4c9a3a', 2.5) + tx(595, 410, 'model of the field', 22, 'middle', 800) + tx(595, 440, '(a few lines and boxes)', 17, 'middle', 600) + '</g>'
b += T(400, 56, 'A model is a simple version we can work with', 's')
put(U, 'term.17', b)

# ====== the Earth's field strength in 2025 (IGRF-14, International Association of Geomagnetism and Aeronomy; public data) ======
SC = '/tmp/claude-0/s/794424003747/scratchpad/'
def fcol(v):                     # field strength in nanotesla: weak = pale, strong = deep blue
    t = max(0, min(1, (v - 22000) / (66000 - 22000)))
    a, c = (253, 245, 214), (38, 52, 130)
    return '#%02x%02x%02x' % tuple(int(a[i] + (c[i] - a[i]) * t ** .8) for i in range(3))
IG = json.load(open(SC + 'igrf2025_F.json'))
DP = [(y, v) for y, v in json.load(open(SC + 'igrf_dipole.json')) if y <= 2025]
U = 'sci.magnets.compass-and-earth.L4'
fw = Flat(30, 110, 460, 230, -180, 180, -87, 87)
b = ''
lons, lats, F_ = IG['lons'], IG['lats'], IG['F']
for j, la in enumerate(lats):
    for i, lo in enumerate(lons):
        x0, y0 = fw.P(lo - 1.5, la + 1.5); x1, y1 = fw.P(lo + 1.5, la - 1.5)
        b += f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1-x0+.6:.1f}" height="{y1-y0+.6:.1f}" fill="{fcol(F_[j][i])}"/>'
b += f'<clipPath id="wm"><rect x="30" y="110" width="460" height="230"/></clipPath><g clip-path="url(#wm)">' + ''.join(f'<path d="{fw.path(r)}" fill="none" stroke="#555a6b" stroke-width="1"/>' for r in L.LAND_RINGS if len(r) > 8) + '</g>' + rect(30, 110, 460, 230, 'none', 4)
sa = fw.P(-38, -27)
b += f'<ellipse cx="{sa[0]:.1f}" cy="{sa[1]:.1f}" rx="62" ry="26" fill="none" stroke="#d7263d" stroke-width="3.5" stroke-dasharray="6 5"/>' + thickline([(sa[0] - 40, sa[1] - 24), (110, 170)], '#d7263d', 3) + tx(46, 152, 'weak patch over', 19, 'start', 700, '#d7263d', 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"') + tx(46, 174, 'the South Atlantic', 19, 'start', 700, '#d7263d', 'stroke="#fff6e0" stroke-width="5" paint-order="stroke"')
for k in range(0, 40):
    v = 22000 + (66000 - 22000) * k / 39
    b += f'<rect x="{30 + k * 11.5:.1f}" y="352" width="11.6" height="18" fill="{fcol(v)}"/>'
b += rect(30, 352, 460, 18, 'none', 3) + tx(30, 392, '22', 16, 'middle', 600) + tx(490, 392, '66', 16, 'middle', 600) + tx(260, 392, 'field strength (microtesla)', 16, 'middle', 600)
b += tx(260, 100, 'Field strength in 2025', 22, 'middle', 700)
# graph: the dipole strength since 1900, with a question mark
gx0, gx1, gy0, gy1 = 560, 765, 160, 380
yr = lambda y: gx0 + (y - 1900) / (2075 - 1900) * (gx1 - gx0)
vv = lambda v: gy1 - (v / DP[0][1] - .88) / (1.0 - .88) * (gy1 - gy0 - 30) - 0
b += rect(530, 110, 245, 300, PAPER, 3, 8) + line(gx0, gy0, gx0, gy1, 3) + line(gx0, gy1, gx1, gy1, 3)
b += thickline([(yr(y), vv(v)) for y, v in DP], '#2b3d8f', 5) + thickline([(yr(DP[-1][0]), vv(DP[-1][1])), (yr(2075), vv(DP[-1][1]) + 20)], '#2b3d8f', 4, '3 8')
b += tx(yr(2058), vv(DP[-1][1]) + 8, '?', 54, 'middle', 800, '#d7263d')
b += tx(yr(1900), gy1 + 22, '1900', 16, 'middle', 600) + tx(yr(2025), gy1 + 22, 'now', 16, 'middle', 600)
b += tx(652, 134, 'strength of the whole', 17, 'middle', 700) + tx(652, 154, 'field since 1900', 17, 'middle', 700)
b += tx(400, 480, 'The field as a whole has weakened by about 9 per cent in 200 years:', 19, 'middle', 600) + tx(400, 506, 'careful measurements began in the 1830s. The graph starts in 1900.', 19, 'middle', 600)
b += tx(400, 560, 'data: International Geomagnetic Reference Field, 14th generation', 15, 'middle', 500, '#555a6b')
b += T(400, 48, 'Is the Earth\'s field weakening? Scientists disagree', 't')
put(U, 'expl.14', b)

# ====== turtle hatchlings: three places in the Atlantic, each with its own strength and dip ======
U = 'sci.magnets.compass-and-earth.L5'
fa = Flat(40, 80, 720, 440, -85, 5, 5, 58)
fa = Fmap(120, 80, 450, -88, 2, 5, 58)
b = fa.base() + fa.end()
spots = [(-35, 42, '45.8', '58', (95, 0)), (-20, 25, '36.8', '30', (0, 0)), (-45, 14, '31.6', '20', (0, 0))]
dirs = {0: (1, .35), 1: (0, 1), 2: (-1, -.2)}      # clockwise round the Atlantic gyre
def turtle(x, y, ang):
    fl = ''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="11" ry="5" transform="rotate({r} {cx} {cy})" fill="#7aa04a" stroke="{INK}" stroke-width="2.5"/>' for cx, cy, r in ((6, -15, -30), (6, 15, 30), (-9, -12, 30), (-9, 12, -30)))
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.0f})">{fl}<ellipse cx="0" cy="0" rx="17" ry="14" fill="#6b8f3a" stroke="{INK}" stroke-width="3"/>{circ(20, 0, 7, "#7aa04a", 2.5)}<path d="M-6,-8 L6,-8 L10,0 L6,8 L-6,8 L-10,0Z" fill="none" stroke="#3d5a22" stroke-width="2"/></g>'
for k, (lo, la, Fv, dip, _) in enumerate(spots):
    p = fa.P(lo, la); d = dirs[k]; n = math.hypot(*d); d = (d[0] / n, d[1] / n)
    b += circ(*p, 9, '#fff', 3.5) + arrowl([(p[0] + d[0] * 14, p[1] + d[1] * 14), (p[0] + d[0] * 86, p[1] + d[1] * 86)], '#d7263d', 6)
    b += turtle(p[0] - d[0] * 24, p[1] - d[1] * 24, math.degrees(math.atan2(d[1], d[0])))
    bx = p[0] + (30 if k != 2 else -150); by = p[1] + (-70 if k == 0 else 30)
    b += rect(bx, by, 124, 52, '#fffdf5', 3, 8) + tx(bx + 62, by + 22, Fv + ' µT', 19, 'middle', 800) + tx(bx + 62, by + 44, 'dip ' + dip + '°', 19, 'middle', 800)
b += tx(400, 560, 'Each place has its own pair of numbers. Arrow: the way a hatchling swims there.', 18, 'middle', 600) + tx(400, 582, 'Example places; numbers for 2025 (IGRF-14). Arrows follow the clockwise ocean current.', 15, 'middle', 500, '#555a6b')
b += T(400, 48, 'Different field, different way to swim', 't')
put(U, 'expl.20', b)

# ====== science fair table: a chart paper with a box of three names ======
U = 'sci.how-we-know.stories-of-discovery.L3'
b = fillrect(0, 0, 800, 600, '#e8d6b0') + fillrect(0, 470, 800, 130, '#a0693a') + line(0, 470, 800, 470, 5)
b += rect(120, 40, 560, 410, '#fffdf5', 4, 4) + tx(400, 84, 'Where in our flat does curd set best?', 25, 'middle', 800)
b += rect(150, 106, 500, 40, '#ffe9a8', 3) + tx(260, 134, 'Place', 20, 'middle', 700) + tx(530, 134, 'Bowl of curd', 20, 'middle', 700) + line(400, 106, 400, 266, 3)
for k, nm in enumerate(('kitchen shelf', 'balcony, in shade', 'inside the fridge', 'top of the fridge')):
    y = 146 + k * 30
    b += line(150, y + 30, 650, y + 30, 2, '#8a90a8') + tx(170, y + 22, nm, 18, 'start', 600) + f'<path d="M505,{y+8} h44 l-6,18 h-32z" fill="#e8eef8" stroke="{INK}" stroke-width="2.5"/>'
b += line(150, 106, 150, 266, 3) + line(650, 106, 650, 266, 3)
b += rect(150, 300, 500, 128, '#fff6c8', 4, 6) + tx(400, 332, 'Found by accident by Arjun Kumar, aged 7.', 20, 'middle', 700, '#2b3d8f') + tx(400, 368, 'Explained by Selvi akka.', 20, 'middle', 700, '#2b3d8f') + tx(400, 404, 'Checked again by Divya.', 20, 'middle', 700, '#2b3d8f')
put(U, 'story.5', b)

#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
