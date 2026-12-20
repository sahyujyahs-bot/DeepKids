"""Redrawn Science diagrams (batch h700). python3 app/build/drawings_py/l45_h700.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=4): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="10 9" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)

# ---- swamp scene (shared) ----
def swamp(ox=0, oy=0, k=1.0):
    b = '<rect x="0" y="0" width="800" height="600" fill="#cfe6c4"/>'
    b += '<rect x="0" y="0" width="800" height="330" fill="#e6f0d2"/>'
    b += circ(615, 85, 36, '#ffd84a')
    for i in range(8):
        a = i * math.pi / 4
        b += thin(615 + math.cos(a) * 46, 85 + math.sin(a) * 46, 615 + math.cos(a) * 62, 85 + math.sin(a) * 62, '#f2a516', 5)
    # tall strange plants: scaly trunks with forked tops
    for x, h, w in ((150, 330, 34), (330, 360, 40), (520, 290, 32), (700, 280, 36)):
        top = 470 - h
        b += f'<path class="o" d="M{x-w/2},470 L{x-w/3},{top} L{x+w/3},{top} L{x+w/2},470Z" fill="#6f8f3a"/>'
        for yy in range(int(top) + 25, 460, 38):
            b += f'<path d="M{x-w/2.4},{yy} L{x},{yy+14} L{x+w/2.4},{yy}" fill="none" stroke="#3d5a22" stroke-width="3" stroke-linecap="round"/>'
        for dx, dy in ((-70, -50), (-30, -80), (30, -80), (70, -50)):
            b += line([(x, top), (x + dx * .5, top + dy * .5), (x + dx, top + dy)], 6, 'stroke="#4b7a2a"')
            b += el(x + dx, top + dy, 14, 8, '#7ab648', 25 if dx > 0 else -25)
    # water
    b += '<rect class="o" x="-10" y="440" width="820" height="170" fill="#2f5a55"/>'
    for yy, xs in ((480, (80, 300, 560)), (530, (180, 430, 690))):
        for x in xs: b += thin(x, yy, x + 70, yy, '#5f8f87', 4)
    # fallen trunk half under water
    b += f'<path class="o" d="M60,520 L740,505 L745,555 L65,570Z" fill="#7a5a3a"/>' + el(60, 545, 14, 25, '#a07a50')
    b += thin(180, 525, 190, 560, '#4e3a22', 3) + thin(420, 520, 430, 556, '#4e3a22', 3) + thin(600, 515, 610, 551, '#4e3a22', 3)
    # mist
    for x, y, rx in ((200, 435, 140), (560, 440, 160)):
        b += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="16" fill="#fff" opacity=".55"/>'
    return b

put('sci.energy.renewable-and-not.L3', 'term.12', swamp() + T(95, 50, 'swamp', 't'))
coal_pts = [(120, 170), (250, 90), (400, 120), (560, 70), (690, 160), (730, 300), (680, 460), (560, 530), (400, 510), (240, 540), (110, 450), (70, 300)]
cp = 'M' + ' L'.join(f'{x},{y}' for x, y in coal_pts) + 'Z'
put('sci.energy.renewable-and-not.L3', 'story.2',
    f'<defs><clipPath id="c"><path d="{cp}"/></clipPath></defs>'
    + f'<g clip-path="url(#c)"><g transform="translate(70 60) scale(.8)">{swamp()}</g></g>'
    + f'<path d="{cp}" fill="none" stroke="#14141c" stroke-width="22" stroke-linejoin="round"/>'
    + T(400, 580, 'a swamp, inside coal', 's'))

# ---- flow.a1 flat-lay ----
def chappal(x, y, c, rot=0):
    s = el(0, 0, 22, 52, c) + el(0, -6, 6, 6, '#fff6e0') + line([(0, -6), (-14, -26)], 6) + line([(0, -6), (14, -26)], 6)
    return g(s, x, y, 1, rot)
def toy(x, y):
    return (circ(x - 26, y - 62, 14, '#c98f5a') + circ(x + 26, y - 62, 14, '#c98f5a') + circ(x, y - 42, 34, '#c98f5a') + circ(x, y + 22, 40, '#c98f5a')
            + circ(x, y + 28, 22, '#e8c79a') + el(x, y - 32, 14, 10, '#e8c79a') + dot(x - 12, y - 52, 4) + dot(x + 12, y - 52, 4) + dot(x, y - 34, 4))
put('sci.motion.speed.L4', 'flow.a1', '<rect width="800" height="600" fill="#e3c9a0"/>'
    + thin(740, 40, 740, 560, '#8a6a3a', 10) + thin(40, 40, 740, 40, '#8a6a3a', 10)
    + dashed([(120, 300), (680, 300)], INK, 5)
    + chappal(110, 300, RED) + chappal(148, 300, RED) + chappal(660, 300, BLUE) + chappal(698, 300, BLUE)
    + toy(400, 440) + T(128, 400, 'start', 's') + T(400, 220, '5 m', 't') + T(680, 400, 'end', 's') + T(400, 565, 'soft toy', 's') + T(690, 90, 'hall corner', 's', 'end'))

# ---- dosa heat ----
put('sci.order-chaos.entropy.L4', 'term.9', '<rect width="800" height="600" fill="#cfe9f7"/>'
    + '<rect class="o" x="-10" y="470" width="820" height="140" fill="#e0d4bd"/>'
    + circ(220, 400, 140, '#d9482b') + circ(220, 400, 100, '#e8693b')
    + el(220, 395, 90, 24, '#f2b34a') + el(220, 385, 70, 14, '#f7cf74')
    + '<path class="o" d="M355,420 L520,455 L510,485 L350,455Z" fill="#7a5a3a"/>'
    + '<path d="M300,330 C360,230 440,320 490,230 C520,180 540,190 575,170" fill="none" stroke="#e8593b" stroke-width="16" stroke-linecap="round"/>'
    + poly([(560, 130), (630, 160), (575, 215)], '#e8593b')
    + T(400, 110, 'heat', 't') + T(220, 200, 'hot', 's') + T(680, 330, 'cooler air', 's'))

# ---- earthquake focus / epicentre ----
def star(cx, cy, r, f):
    pts = [(cx + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), cy - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)]
    return poly(pts, f)
put('sci.planet-earth.volcanoes-and-earthquakes.L4', 'term.8', '<rect width="800" height="600" fill="#cfe9f7"/>'
    + '<rect class="o" x="-10" y="170" width="820" height="440" fill="#c9a06a"/>'
    + '<path d="M-10,170 L810,170" stroke="#4e8a3a" stroke-width="14"/>'
    + thin(240, 300, 560, 600, '#6b4a2a', 8)
    + ''.join(f'<path d="M{400+r*math.cos(math.radians(a0))},{440+r*math.sin(math.radians(a0))} A{r},{r} 0 0 1 {400+r*math.cos(math.radians(a1))},{440+r*math.sin(math.radians(a1))}" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>' for r in (50, 90, 130) for a0, a1 in ((200, 340),))
    + f'<line x1="400" y1="188" x2="400" y2="420" stroke="{INK}" stroke-width="4" stroke-dasharray="8 8"/>'
    + star(400, 440, 32, '#e8212b') + circ(400, 170, 14, YEL)
    + T(400, 110, 'epicentre', 't') + thin(400, 125, 400, 150, INK, 3) + T(560, 470, 'focus', 't') + thin(520, 462, 440, 445, INK, 3))

# ---- hibiscus cut ----
def anther(x, y, rot):
    return g(el(0, 0, 13, 7, '#f6c744') + dot(-6, -2, 3, '#e8a317') + dot(0, 2, 3, '#e8a317') + dot(6, -2, 3, '#e8a317'), x, y, 1, rot)
b = ''
b += f'<path class="o" d="M385,470 L415,470 L420,570 L380,570Z" fill="{GREEN}"/>'
b += path('M400,470 C300,470 200,400 150,230 C130,150 220,130 290,200 C340,250 380,330 400,400Z', '#e8212b')
b += path('M400,470 C500,470 600,400 650,230 C670,150 580,130 510,200 C460,250 420,330 400,400Z', '#e8212b')
b += path('M400,470 C380,470 380,420 400,400 C420,420 420,470 400,470Z', '#a8161d')
b += path('M392,480 L350,520 L400,500 L450,520 L408,480Z', GREEN)
b += f'<path class="o" d="M394,420 L394,160 Q394,150 400,150 Q406,150 406,160 L406,420Z" fill="#f4a6b8"/>'
for i, (x, y, rot) in enumerate(((372, 210, -30), (428, 220, 30), (370, 260, -20), (430, 270, 20), (372, 310, -25), (430, 320, 25), (400, 190, 90))):
    b += thin(394 if x < 400 else 406, y + 4, x + (10 if x < 400 else -10), y, '#c8708a', 4) + anther(x, y, rot)
b += circ(400, 140, 12, '#c8161d')
b += f'<circle cx="372" cy="210" r="30" fill="none" stroke="{INK}" stroke-width="5"/>' + thin(342, 195, 290, 150, INK, 4)
b += T(230, 130, 'anther', 't') + T(400, 40, 'hibiscus, cut in half', 's')
put('sci.seeds-and-life-cycles.pollination.L4', 'term.1', b)

# ---- stick and shortest shadow ----
put('sci.sky.history-of-astronomy.L4', 'term.11', '<rect width="800" height="600" fill="#cfe9f7"/>'
    + '<path class="o" d="M230,240 L570,240 L720,560 L80,560Z" fill="#d9c38e"/>'
    + dashed([(250, 540), (550, 260)], INK, 4)
    + circ(110, 110, 46, '#ffd84a') + ''.join(thin(110 + math.cos(a * math.pi / 4) * 58, 110 + math.sin(a * math.pi / 4) * 58, 110 + math.cos(a * math.pi / 4) * 78, 110 + math.sin(a * math.pi / 4) * 78, '#f2a516', 5) for a in range(8))
    + T(110, 205, 'midday Sun', 's')
    + '<path d="M400,400 L440,363" stroke="#3a3a48" stroke-width="16" stroke-linecap="round" opacity=".7"/>'
    + f'<rect class="o" x="394" y="240" width="12" height="164" rx="4" fill="#8a5a2b"/>'
    + T(330, 290, 'stick', 's', 'end') + thin(335, 286, 392, 290, INK, 3)
    + T(560, 400, 'shortest shadow', 's', 'start') + thin(555, 395, 450, 365, INK, 3)
    + T(580, 222, 'north', 't') + T(230, 590, 'south', 't'))

# ---- seasons ring ----
b = f'<ellipse class="o n" cx="400" cy="320" rx="270" ry="190" style="stroke-dasharray:10 9"/>' + circ(400, 320, 55, '#ffd84a')
b += ''.join(thin(400 + math.cos(a * math.pi / 6) * 65, 320 + math.sin(a * math.pi / 6) * 65, 400 + math.cos(a * math.pi / 6) * 85, 320 + math.sin(a * math.pi / 6) * 85, '#f2a516', 5) for a in range(12))
def earth(x, y): return circ(x, y, 28, '#4aa3df') + path(f'M{x-12},{y-8} q10,-14 22,-4 q-4,14 -14,16 q-10,0 -8,-12z', GREEN) + thin(x - 14, y - 40, x + 14, y + 40, INK, 4)
for (x, y, lab, ly) in ((400, 130, 'summer', 82), (670, 320, 'monsoon', 372), (400, 510, 'winter', 575), (130, 320, 'spring', 372)):
    b += earth(x, y) + T(x + (0 if x == 400 else (0)), ly, lab, 't')
b += arrow(520, 120, 610, 175)
b += T(400, 330, 'Sun', 's') + T(400, 40, 'one year', 't')
put('sci.sky.sun-moon-stars.L4', 'term.2', b)

# ---- caloric crossed out ----
b = el(400, 440, 260, 60, '#e6d3ae') + el(400, 425, 220, 40, '#fff6e0')
b += path('M250,420 C240,330 270,300 330,305 C360,270 440,270 470,305 C530,300 560,330 550,420 C500,450 300,450 250,420Z', '#f2d06a')
for x, y in ((310, 345), (370, 330), (440, 340), (500, 360), (340, 395), (420, 390), (480, 405)): b += el(x, y, 12, 8, '#d6a93a')
b += ''.join(path(f'M{x},{y} q-10,18 0,28 q10,-10 0,-28z', BLUE) for x, y in ((360, 460), (400, 470), (440, 460)))
b += T(400, 200, 'CALORIC', 't') + thin(270, 193, 530, 193, RED, 8)
b += f'<rect class="o" x="470" y="520" width="300" height="56" rx="10" fill="{YEL}"/>' + T(620, 556, 'GAVE UP 200 YEARS AGO', 's')
put('sci.states.expanding-when-hot.L3', 'term.29', b)

# ---- balance ----
def tumbler(x, y, water):
    s = f'<path class="o" d="M{x-34},{y-80} L{x+34},{y-80} L{x+26},{y} L{x-26},{y}Z" fill="{STEEL}"/>'
    if water: s += f'<path d="M{x-31},{y-62} L{x+31},{y-62} L{x+26},{y} L{x-26},{y}Z" fill="{BLUE}" stroke="{INK}" stroke-width="3"/>'
    else: s += f'<path d="M{x-26},{y-10} L{x+26},{y-10}" stroke="{INK}" stroke-width="3"/>'
    return s
b = f'<path class="o" d="M360,560 L440,560 L420,520 L380,520Z" fill="#6b6b78"/>' + thin(400, 520, 400, 200, INK, 12)
b += circ(400, 190, 14, '#6b6b78')
b += thin(160, 230, 640, 190, INK, 10)
b += thin(160, 230, 160, 330, INK, 3) + thin(160, 230, 90, 330, INK, 3) + thin(160, 230, 230, 330, INK, 3)
b += thin(640, 190, 640, 410, INK, 3) + thin(640, 190, 570, 410, INK, 3) + thin(640, 190, 710, 410, INK, 3)
b += path('M80,330 L240,330 Q235,355 160,355 Q85,355 80,330Z', YEL) + tumbler(160, 330, False)
b += path('M560,410 L720,410 Q715,435 640,435 Q565,435 560,410Z', YEL) + tumbler(640, 410, True)
b += T(160, 400, 'empty', 's') + T(640, 490, 'full of water', 's') + T(400, 60, 'mass', 't')
put('sci.the-very-small.inside-the-atom.L4', 'term.9', b)

# ---- upwelling cross-section ----
b = '<rect width="800" height="600" fill="#cfe9f7"/>'
b += '<path class="o" d="M-10,230 L170,230 L260,330 L300,600 L-10,600Z" fill="#d9c38e"/>'
b += '<path class="o" d="M170,230 L800,230 L800,610 L300,610 L260,330Z" fill="#4aa3df"/>'
b += '<path d="M200,230 L800,230" stroke="#fff" stroke-width="6" stroke-dasharray="14 12"/>'
b += '<path d="M290,330 L800,330 L800,610 L300,610Z" fill="#2c6aa8" opacity=".55"/>'
b += path('M-10,230 L170,230 L260,330 L300,600', 'none', 6)
# wind symbol (blowing along the coast, into the page)
b += circ(250, 130, 30, '#fff') + thin(236, 116, 264, 144, INK, 6) + thin(264, 116, 236, 144, INK, 6) + T(250, 80, 'wind', 't') + T(250, 190, 'along the coast', 's')
b += arrow(340, 262, 640, 262) + T(500, 300, 'surface water pushed', 's', 'middle').replace('y="300"', 'y="215"')
b += arrow(400, 580, 400, 370) + T(560, 470, 'deep water rises', 's', 'middle')
b += T(100, 340, 'land', 't')
put('sci.weather.monsoon-and-oceans.L4', 'term.31', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
