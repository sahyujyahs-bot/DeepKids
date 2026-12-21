"""Code-drawn pictures for Science L3 units (national identity, light, magnets, materials, motion and more).
python3 app/build/drawings_py/l45_h536.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1, rot=0): return g(body, x, y, s, rot)
def flip(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({-s} {s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def glow(cx, cy, r, col='#fff3b8', op=.5): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" opacity="{op}"/>'
def poly_o(pts, f, op=1): return f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{f}" opacity="{op}"/>'
def pencil(x, y, ln=200, rot=0):
    b = rect(0, -9, ln, 18, '#f6c744', 3) + poly([(ln, -9), (ln + 28, 0), (ln, 9)], '#f2d3a0') + poly([(ln + 20, -3), (ln + 28, 0), (ln + 20, 3)], INK) + rect(-22, -9, 22, 18, '#f4a6b8', 3)
    return sc(b, x, y, 1, rot)
def ruler(x, y, ln=300, rot=0, h=44):
    b = rect(0, 0, ln, h, '#ffe9a8', 3)
    for k in range(0, int(ln) - 6, 12):
        b += thin(k + 8, 0, k + 8, 14 if k % 60 else 22, INK, 2)
    return sc(b, x, y, 1, rot)
def paper(x, y, w=200, h=260, rot=0, lines=True):
    b = rect(0, 0, w, h, '#ffffff', 3)
    if lines:
        for k in range(1, int(h // 32)): b += thin(14, k * 32, w - 14, k * 32, '#b9c3e0', 2)
    return sc(b, x, y, 1, rot)
def tree_leaf(cx, cy, r, f='#5fae4a'): return el(cx, cy, r, r * .55, f, -25)
def stars(pts): return ''.join(dot(x, y, r, '#fff6e0') for x, y, r in pts)
STARS = [(60, 70, 3), (180, 40, 2), (300, 90, 3), (420, 40, 2), (520, 80, 3), (640, 50, 2), (740, 110, 3), (110, 160, 2), (700, 200, 2), (350, 160, 2)]

# ---------- national identity ----------
U = 'sci.india.national-identity.L3'
put(U, 'story.4', rect(0, 0, 800, 330, '#f7c98b', 0) + rect(0, 250, 800, 120, '#4e8a45', 0) + ''.join(el(x, 250, 70, 60, '#3f7a3b') for x in (60, 190, 620, 740))
    + ground(430, '#8a6a43') + poly([(430, 430), (700, 430), (820, 620), (380, 620)], '#d6b57a')
    + poly([(250, -10), (425, -10), (445, 470), (230, 470)], '#7a5230') + ''.join(thin(x, 10, x - 6 + k, 460, '#4d3219', 3) for k, x in enumerate((285, 330, 380))) + path('M230,470 Q210,490 170,500 L470,500 Q440,490 445,470Z', '#7a5230')
    + rect(228, 304, 214, 18, '#3a3f52', 4) + rect(226, 408, 218, 18, '#3a3f52', 4)
    + rect(300, 285, 150, 160, '#8d949e', 18) + rect(318, 297, 114, 24, '#6c727c', 8) + circ(375, 380, 42, '#2a2f45') + circ(375, 380, 27, '#3b6fb0') + circ(366, 371, 8, '#cfe6ff') + dot(420, 322, 6, RED)
    + rect(330, 435, 90, 8, '#6c727c', 3)
    + ''.join(circ(x, y, 15, '#5b2d7a') + dot(x - 5, y - 5, 4, '#c9a0e0') for x, y in ((520, 500), (570, 540), (620, 480), (180, 530), (480, 565)))
    + tree_leaf(580, 60, 60) + tree_leaf(680, 120, 55, '#4d9a3e') + tree_leaf(120, 80, 60) + ''.join(el(x, 20 + y, 14, 26, '#5b2d7a', 0) for x, y in ((540, 110), (580, 130)))
    + thin(130, 150, 75, 120, '#fff6e0', 0))
# flat-lay: tray with damp atta and a paw print
put(U, 'flow.a5', rect(110, 90, 330, 250, '#b8bcc6', 22) + rect(135, 115, 280, 200, '#e9d3a3', 14)
    + circ(275, 235, 34, '#cfb27a') + ''.join(circ(275 + dx, 235 + dy, 13, '#cfb27a') for dx, dy in ((-46, -42), (-16, -64), (20, -64), (50, -40)))
    + T(275, 372, 'tray of atta', 's') + paper(480, 90, 230, 280, 4) + T(600, 410, 'paper', 's')
    + pencil(150, 450, 230, -3) + T(250, 510, 'pencil', 's') + ruler(120, 530, 440, 0, 40) + T(640, 550, 'ruler', 's'))

# ---------- light: colour ----------
U = 'sci.light.colour.L3'
put(U, 'story.0', rect(0, 0, 800, 600, '#14121f', 0) + rect(0, 440, 800, 160, '#241d2b', 0)
    + rect(40, 80, 160, 280, '#3a2a22') + thin(120, 80, 120, 360, '#241812', 4) + thin(40, 220, 200, 220, '#241812', 4)
    + circ(120, 190, 7, '#fff3b8') + glow(120, 190, 22, '#ffd84a', .45)
    + poly_o([(114, 186), (126, 194), (770, 470), (700, 520)], '#ffd84a', .55) + poly_o([(118, 189), (122, 191), (735, 495)], '#fff8d0', 1)
    + ''.join(dot(x, y, 3, '#fff3b8') for x, y in ((250, 270), (330, 300), (420, 350), (480, 360), (560, 420), (300, 280), (380, 320), (520, 390), (600, 430), (220, 245)))
    + rect(560, 400, 90, 100, '#3b2f3a', 10) + rect(670, 420, 80, 80, '#3b2f3a', 10) + el(520, 520, 38, 48, '#322834') + rect(280, 440, 70, 60, '#2e2531', 8)
    + path('M60,470 L130,430 L190,470 L210,520 L40,520Z', '#2e2531'))

# ---------- light: reflection ----------
U = 'sci.light.reflection.L3'
def words_back(x, y, s, size=40): return f'<text class="t" x="{x}" y="{y}" style="font-size:{size}px" transform="translate({x*2} 0) scale(-1 1)" text-anchor="middle">{s}</text>'
put(U, 'story.2', rect(70, 130, 400, 360, '#ffffff', 4) + ''.join(thin(90, 190 + k * 52, 450, 190 + k * 52, '#b9c3e0', 2) for k in range(6))
    + f'<g transform="translate(560 0) scale(-1 1)"><text class="t" x="360" y="248" style="font-size:44px" text-anchor="middle">LIGHT</text></g>'.replace('translate(560 0)', 'translate(720 0)')
    + f'<g transform="translate(720 0) scale(-1 1)"><text class="t" x="370" y="352" style="font-size:44px" text-anchor="middle">MIRROR</text></g>'
    + rect(500, 90, 220, 340, '#cfe9f7', 10) + rect(512, 102, 196, 316, '#e6f4fb', 6)
    + '<text class="t" x="610" y="248" style="font-size:44px" text-anchor="middle">LIGHT</text>'
    + '<text class="t" x="610" y="352" style="font-size:38px" text-anchor="middle">MIRROR</text>'
    + poly_o([(530, 110), (600, 110), (530, 190)], '#ffffff', .7)
    + rect(480, 430, 260, 30, '#8a5a35', 6) + pencil(120, 530, 260, 0) + T(610, 505, 'mirror', 's') + T(270, 580, 'backward on the page', 's') + T(610, 70, 'right way round', 's'))
# chai stall sign
put(U, 'story.3', rect(0, 0, 800, 600, '#f6b36b', 0) + rect(0, 470, 800, 130, '#b09370', 0)
    + rect(60, 90, 680, 400, '#7a5a3a', 6) + rect(40, 70, 720, 50, '#e8593b', 6) + ''.join(poly([(40 + k * 90, 120), (130 + k * 90, 120), (85 + k * 90, 150)], '#fff6e0') for k in range(0, 8, 2))
    + rect(100, 160, 600, 270, '#bfe3f5', 6) + thin(400, 160, 400, 430, '#7a5a3a', 8)
    + rect(130, 330, 150, 100, '#6b4a2a', 4) + path('M150,330 Q150,260 215,260 Q280,260 280,330Z', '#c9ced8') + rect(205, 240, 20, 22, INK, 4) + path('M280,300 Q320,290 316,320', 'none', 5)
    + ''.join(rect(430 + k * 60, 380, 38, 50, '#e8d0a0', 5) for k in range(4)) + ''.join(rect(430 + k * 60, 392, 38, 38, '#a9794a', 3) for k in range(4))
    + '<g transform="translate(400 0) scale(-1 1)"><text x="0" y="300" style="font:700 96px sans-serif;fill:#e8593b;stroke:#1f2440;stroke-width:3" text-anchor="middle" transform="translate(-170 0)">CHAI</text></g>'
    + poly_o([(110, 170), (210, 170), (110, 270)], '#fff', .45)
    + T(400, 548, 'seen from the street', 's'))
put(U, 'story.5', rect(0, 0, 800, 330, '#f58a4b', 0) + rect(0, 150, 800, 180, '#f7b866', 0) + circ(560, 250, 70, '#ffe08a') + glow(560, 250, 100, '#ffe08a', .3)
    + rect(0, 330, 800, 270, '#c9a77a', 0) + rect(0, 520, 800, 80, '#b8946a', 0)
    + rect(30, 60, 20, 280, '#6b4a2a', 3) + rect(750, 60, 20, 280, '#6b4a2a', 3) + rect(30, 80, 740, 70, '#d94f6a', 8)
    + ''.join(circ(80 + k * 56, 115, 15, '#e6f0f5') + circ(80 + k * 56, 115, 8, '#fffbe8') for k in range(13))
    + ''.join(poly_o([(80 + k * 112 - 8, 130), (80 + k * 112 + 8, 130), (60 + k * 120 + 40, 470), (30 + k * 120, 470)], '#fff3b8', .18) for k in range(0, 6))
    + ''.join(el(70 + k * 120, 440 + (k % 2) * 40, 44, 16, '#fff3b8', 0) + el(70 + k * 120, 440 + (k % 2) * 40, 22, 8, '#fffbe8') for k in range(7)))

# ---------- light: refraction ----------
def kingfisher_pied(s=1):
    b = el(0, 0, 70, 38, '#ffffff') + el(-6, -6, 42, 24, '#1f2440', -5) + poly([(-66, -4), (-120, 10), (-70, 18)], '#ffffff') + poly([(-90, 8), (-118, 10), (-100, 14)], INK)
    b += circ(66, -26, 30, '#ffffff') + poly([(54, -52), (66, -62), (82, -50), (74, -40)], INK) + el(54, -36, 18, 12, INK, -10) + poly([(92, -30), (170, -20), (92, -10)], INK) + dot(70, -30, 5, '#fff') + dot(71, -30, 2.5, INK)
    b += line([(-10, 36), (-10, 52)]) + line([(14, 36), (14, 52)])
    return sc(b, 0, 0, s)
put('sci.light.refraction.L3', 'story.0', rect(0, 0, 800, 360, '#f2c9c9', 0) + rect(0, 250, 800, 110, '#f6d6c4', 0) + rect(0, 360, 800, 240, '#9ac3cf', 0)
    + ''.join(rect(30 + k * 5 + 0, 360 - 0, 0, 0, 'none') for k in range(0)) + poly([(0, 360), (800, 360), (800, 380), (0, 380)], '#cfc2b0')
    + ''.join(rect(-10 + k * 6, 350 + k * 28, 530 - k * 12, 28, '#d8cdb8' if k % 2 else '#c9bca4', 2) for k in range(0, 4)) + ''.join(thin(0, 590 - k * 18, 800, 590 - k * 18, '#cfe9ee', 2) for k in range(0))
    + path('M560,470 Q600,445 660,470 L650,490 L570,490Z', '#5a4a3f') + rect(603, 430, 6, 40, '#5a4a3f', 1) + rect(590, 455, 30, 15, '#fff', 2)
    + thin(0, 160, 800, 140, INK, 5) + thin(120, 190, 120, 250, '#6b6b7a', 6) + sc(kingfisher_pied(.9), 360, 90, 1, -2) + thin(660, 20, 660, 140, '#6b6b7a', 6)
    + ''.join(thin(60 + k * 140, 540, 120 + k * 140, 540, '#d4eaf0', 3) for k in range(5)))
# hovering kingfisher over fish
put('sci.light.refraction.L3', 'story.4', rect(0, 0, 800, 300, '#d8ecf6', 0) + rect(0, 300, 800, 300, '#4f9e8c', 0) + thin(0, 300, 800, 300, '#fff6e0', 5)
    + ''.join(f'<ellipse cx="{x}" cy="300" rx="{r}" ry="{r/4}" fill="none" stroke="#fff6e0" stroke-width="3"/>' for x, r in ((150, 50), (650, 70), (700, 40)))
    + ''.join(el(400 + dx, 120, 60, 16, '#9aa0ab', a) for dx, a in ((-70, -35), (70, 35))).replace('fill="#9aa0ab"', 'fill="#c9ced8" opacity=".5"')
    + ''.join(el(400 + dx, 120, 70, 12, '#c9ced8', a).replace('class="o"', 'opacity=".45"') for dx, a in ((-75, -60), (75, 60)))
    + sc(kingfisher_pied(.8).replace('<g', '<g', 1), 400, 150, 1, 70) + dashed([(466, 215), (470, 380)], '#fff6e0', 3)
    + el(470, 420, 54, 22, '#c9ced8', -8) + poly([(520, 410), (565, 395), (562, 440)], '#c9ced8') + dot(440, 414, 5) + T(400, 560, 'still head, sharp eyes on the fish', 's'))

# ---------- light: what is light ----------
put('sci.light.what-is-light.L3', 'story.2', rect(0, 0, 800, 600, '#16214a', 0) + stars(STARS + [(50, 300, 2), (250, 230, 2), (450, 280, 2), (720, 330, 3)])
    + circ(560, 190, 105, '#e9b97a') + ''.join(f'<clipPath id="jc"><circle cx="560" cy="190" r="105"/></clipPath>' for _ in range(1))
    + '<g clip-path="url(#jc)">' + ''.join(f'<rect x="440" y="{y}" width="240" height="{h}" fill="{c}"/>' for y, h, c in ((118, 22, '#c98f56'), (160, 14, '#b9784a'), (200, 26, '#d9a46c'), (248, 16, '#b9784a'))) + '</g>' + f'<circle cx="560" cy="190" r="105" class="o n"/>'
    + ''.join(circ(x, 190, 11, '#fff6e0') for x in (150, 235, 325)) + circ(700, 190, 11, '#fff6e0') + ''.join(dot(x, 190, 0) for x in (0,))
    + T(150, 235, 'moons', 's') + T(560, 335, 'Jupiter', 's') + T(690, 235, 'moon in shadow', 's')
    + '<path d="M700,179 A11,11 0 0 0 700,201 Z" fill="#16214a"/>'
    + sc(poly([(0, -22), (260, -34), (260, 34), (0, 22)], '#d9a441') + rect(240, -40, 40, 80, '#a87a22', 6) + rect(-40, -14, 40, 28, '#a87a22', 6) + thin(60, -24, 60, 24, INK, 3) + thin(130, -28, 130, 28, INK, 3), 150, 500, 1, -37)
    + path('M180,470 L130,590 M180,470 L230,590 M180,470 L180,520', 'none', 6) + thin(180, 470, 180, 590, INK, 6))

# ---------- magnets ----------
def turtle(s=1):
    b = el(-52, 8, 26, 12, '#6b9a5a', 20) + el(-8, 30, 38, 11, '#6b9a5a', 35) + path('M-70,0 Q-70,-52 0,-52 Q70,-52 70,0Z', '#7a8d3c')
    b += ''.join(thin(x, -48 + abs(x) * .1, x, 0, '#4b5c25', 3) for x in (-40, -14, 14, 40)) + thin(-60, -22, 60, -22, '#4b5c25', 3)
    b += el(88, -8, 28, 18, '#6b9a5a') + dot(96, -14, 4) + el(40, 24, 30, 11, '#6b9a5a', -25)
    return sc(b, 0, 0, s)
put('sci.magnets.magnets-and-materials.L3', 'story.5', rect(0, 0, 800, 600, '#e6e3e8', 0) + rect(0, 230, 800, 370, '#7f9aa8', 0) + thin(0, 230, 800, 230, INK, 4)
    + path('M0,0 L450,0 Q420,120 330,180 Q250,225 160,230 L0,230Z', '#6b4a2e') + ''.join(path(f'M0,{y} Q300,{y-10} 440,{y-60 if y<100 else y-40}', 'none', 3, '#4d3219') for y in (50, 110, 170))
    + ''.join(thin(x, 235 + k * 8, x + 40, 235 + k * 8, '#d4eaf0', 4) for k, x in enumerate((520, 650, 150, 340, 730)))
    + ''.join(sc(turtle(.9), x, y, 1) for x, y in ((220, 340), (440, 410), (660, 480)))
    + ''.join(thin(x, y, x + 36, y, '#cfe9ee', 4) for x, y in ((80, 330), (300, 480), (560, 370), (90, 520), (400, 300))) + T(400, 575, 'all heading the same way', 's'))

def boat(x, y, rot=0, flipp=False):
    a, b = ('#4aa3df', '#e8593b') if flipp else ('#e8593b', '#4aa3df')
    l1, l2 = ('S', 'N') if flipp else ('N', 'S')
    body = rect(-45, -17, 45, 34, a, 4) + rect(0, -17, 45, 34, b, 4) + '<text class="s" x="-22" y="8" text-anchor="middle" style="stroke:none;fill:#fff">' + l1 + '</text><text class="s" x="22" y="8" text-anchor="middle" style="stroke:none;fill:#fff">' + l2 + '</text>'
    return sc(body, x, y, 1, rot)
def tub(cx, cy): return circ(cx, cy, 120, '#bfe3f5') + circ(cx, cy, 100, '#d9effa').replace('class="o"', 'class="o" style="stroke-width:2"')
def rip(cx, cy, rs): return ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-width="3"/>' for r in rs)
put('sci.magnets.poles.L3', 'roots.0', tub(135, 270) + tub(400, 270) + tub(665, 270) + rip(135, 270, (70, 90)) + rip(665, 270, (45, 70, 92))
    + boat(75, 270, 0, True) + boat(195, 270, 0, False) + arrow(92, 220, 60, 220) + arrow(178, 220, 210, 220)
    + boat(400, 330, 0, True) + boat(400, 220, 40, False) + curve('M450,190 Q480,230 450,260')
    + boat(630, 270, 0, True) + boat(722, 270, 0, True)
    + T(135, 440, 'N meets N:', 's') + T(135, 468, 'they push apart', 's') + T(400, 440, 'one turns round', 's') + T(665, 440, 'N meets S:', 's') + T(665, 468, 'they pull together', 's') + T(400, 540, 'magnet boats in a tub, seen from above', 's'))

def carriage(f, f2, x, y, s=1, lc='#4aa3df', rc='#e8593b'):
    b = rect(-70, -34, 140, 50, f, 12) + rect(-52, -78, 104, 50, f2, 12) + rect(-40, -66, 28, 24, '#bfe3f5', 4) + rect(12, -66, 28, 24, '#bfe3f5', 4) + circ(-40, 22, 20, '#f6c744') + circ(40, 22, 20, '#f6c744') + dot(-40, 22, 6) + dot(40, 22, 6)
    b += circ(-70, -9, 9, lc) + circ(70, -9, 9, rc)
    return sc(b, x, y, s)
put('sci.magnets.poles.L3', 'story.2', rect(0, 0, 800, 600, '#f3e3c3', 0) + rect(0, 330, 800, 270, '#a9794a', 0) + rect(0, 330, 800, 20, '#8a5a35', 0)
    + carriage('#f6c744', '#e8593b', 200, 330) + carriage('#7ab648', '#4aa3df', 600, 330, 1, '#e8593b', '#4aa3df')
    + ''.join(path(f'M{520-k*4},{250+k*30} Q{470},{262+k*30} {430},{250+k*30}', 'none', 4, '#8f8f98') for k in range(0, 3)) + arrow(640, 230, 760, 230) + T(400, 480, 'the gap grows', 's') + dashed([(280, 400), (520, 400)], INK, 3))
def mag(x, y, col, r=34): return circ(x, y, r, '#c9ced8') + circ(x, y, r - 10, '#dfe3ea').replace('class="o"', 'class="o" style="stroke-width:2"') + dot(x, y, 10, col)
put('sci.magnets.poles.L3', 'story.4', rect(0, 0, 800, 600, '#a9794a', 0) + ''.join(thin(0, y, 800, y, '#8a5a35', 3) for y in (70, 190, 310, 430, 550))
    + ''.join(mag(100 + 100 * c, 130 + 120 * r, RED if (r + c * 2) % 3 else BLUE) for r in range(4) for c in range(4))
    + mag(640, 420, RED) + arrow(640, 470, 640, 540) + T(640, 580, 'pushed away', 's')
    + f'<ellipse cx="652" cy="312" rx="34" ry="30" fill="#1f2440" opacity=".25"/>' + mag(640, 290, RED) + T(640, 235, 'held above', 's') + arrow(640, 335, 640, 372)
    + circ(560, 90, 14, '#c9ced8') + dot(560, 90, 7, RED) + T(650, 98, 'red dot', 's', 'start') + circ(560, 140, 14, '#c9ced8') + dot(560, 140, 7, BLUE) + T(650, 148, 'blue dot', 's', 'start'))
put('sci.magnets.poles.L3', 'story.5', rect(0, 0, 800, 600, '#f8e8c8', 0) + rect(0, 420, 800, 180, '#c9a77a', 0)
    + path('M470,230 L720,230 L760,300 L510,300Z', '#c99a5a') + rect(440, 300, 300, 150, '#d9a864', 4) + rect(480, 340, 220, 70, '#fff', 4) + T(590, 386, 'Bengaluru', 's')
    + path('M440,300 L400,250 L450,236Z', '#c99a5a')
    + ''.join(sc(carriage(f, f2, 0, 0, .55), 60 + k * 100, 300) for k, (f, f2) in enumerate((('#e8593b', '#f6c744'), ('#7ab648', '#4aa3df'), ('#f6c744', '#e8593b'), ('#4aa3df', '#7ab648'), ('#e8593b', '#f6c744'))))
    + sc(carriage('#7ab648', '#4aa3df', 0, 0, .55), 540, 236) + sc(carriage('#f6c744', '#e8593b', 0, 0, .55), 640, 236)
    + path('M30,520 Q80,480 140,520 T250,520 T360,520 L360,570 L30,570Z', '#fff', 3) + T(195, 560, 'tissue', 's') + circ(600, 520, 48, '#f6c744') + circ(600, 520, 22, '#f8e8c8') + T(600, 590, 'tape', 's'))

# ---------- making things: biomimicry ----------
def kingfisher_blue(s=1):
    b = poly([(-60, 6), (-112, 24), (-62, 24)], '#2f86c8') + el(0, 0, 68, 38, '#e98a2b') + el(-5, -14, 62, 28, '#2f86c8', -4) + el(30, -2, 16, 12, '#f2f2f2', 0)
    b += circ(58, -30, 30, '#2f86c8') + el(50, -4, 20, 12, '#ffffff') + el(44, -28, 14, 18, '#e98a2b') + poly([(82, -34), (166, -28), (84, -20)], INK) + dot(64, -36, 5, '#fff') + dot(65, -36, 2.6, INK)
    b += line([(-6, 34), (-6, 52)]) + line([(14, 34), (14, 52)])
    return sc(b, 0, 0, s)
U = 'sci.making-things.biomimicry.L3'
def mountain_tunnel(x, y, s=1):
    return path('M-260,160 L-60,-80 Q0,-120 60,-80 L260,160Z', '#5fae4a') + path('M-70,160 L-70,40 Q0,-40 70,40 L70,160Z', '#2a2f45')
put(U, 'story.0', rect(0, 0, 800, 600, '#cfe9f7', 0) + circ(90, 90, 40, '#ffe08a') + sc(mountain_tunnel(0, 0), 520, 280, 1.2) + rect(0, 460, 800, 140, '#4f9e8c', 0) + rect(0, 440, 800, 24, '#a9794a', 0)
    + ''.join(rect(380 + k * 82, 380, 76, 56, '#ffffff', 6) + rect(392 + k * 82, 392, 20, 20, '#bfe3f5', 3) for k in range(0, 1)) + path('M390,440 L390,400 Q390,375 430,375 L520,375 L520,440Z', '#ffffff') + rect(408, 392, 24, 22, '#bfe3f5', 3) + circ(410, 440, 10, '#4a4f66') + circ(490, 440, 10, '#4a4f66')
    + path('M-10,200 Q150,170 330,260', 'none', 14, '#7a5230') + sc(kingfisher_blue(1.1), 230, 190, 1, -4) + ''.join(thin(x, 480 + k * 30, x + 60, 480 + k * 30, '#cfe9ee', 3) for k, x in enumerate((100, 300, 560, 200))))
put(U, 'story.2', rect(0, 0, 800, 600, '#cfe9f7', 0) + path('M0,240 L0,600 L800,600 L800,260 L560,220 Q400,100 240,220Z', '#5fae4a') + path('M360,330 L360,260 Q400,200 440,260 L440,330Z', '#2a2f45')
    + ''.join(thin(*[round(v) for v in (400 + 50 * math.cos(math.radians(a)), 290 + 40 * math.sin(math.radians(a)), 400 + 150 * math.cos(math.radians(a)), 290 + 120 * math.sin(math.radians(a)))], '#e8593b', 6) for a in range(-160, -10, 25))
    + rect(0, 440, 800, 160, '#a8d070', 0) + ''.join(thin(x, 480 + (x % 3) * 20, x + 16, 470 + (x % 3) * 20, '#5fae4a', 4) for x in range(20, 780, 30))
    + ''.join(sc(el(0, 0, 22, 9, '#fff') + path('M18,-4 L48,-20 L22,0Z', INK) + thin(-20, 0, -52, -18, INK, 4) + path('M-30,-6 Q-18,-30 4,-6', '#e6e6ee'), x, y, 1, r) for x, y, r in ((120, 100, -30), (220, 60, -20), (630, 70, 20), (700, 120, 30)))
    + rect(580, 380, 120, 90, '#e8c28a', 4) + poly([(570, 380), (640, 330), (710, 380)], '#c9604a') + rect(615, 410, 36, 60, '#7a5230', 3) + rect(595, 395, 22, 22, '#bfe3f5', 3)
    + ''.join(rect(x, 330 + (x % 2) * 10, 10, 140, '#7ab648', 4) for x in (730, 750, 770)) + T(640, 520, 'baby cries', 's') + T(250, 160, 'herons fly up', 's') + T(400, 570, 'a burst of sound from the tunnel', 's'))
put(U, 'story.4', rect(0, 0, 800, 300, '#e4f2f8', 0) + rect(0, 300, 800, 300, '#4f9e8c', 0) + thin(0, 300, 800, 300, '#fff6e0', 5)
    + ''.join(f'<ellipse cx="400" cy="300" rx="{r}" ry="{r/5}" fill="none" stroke="#fff6e0" stroke-width="3"/>' for r in (30, 60, 100, 150))
    + sc(kingfisher_blue(1.3), 400, 140, 1, 88) + ''.join(thin(400 + dx, y0, 400 + dx * 1.1, y0 + 40, '#fff6e0', 3) for dx, y0 in ((-60, 60), (-40, 20), (60, 70), (45, 30)))
    + T(400, 570, 'a very small splash', 's'))

# ---------- making things: design and build ----------
U = 'sci.making-things.design-and-build.L3'
def step_arrow(x1, y, x2): return arrow(x1, y, x2, y)
put(U, 'term.14', rect(20, 110, 230, 330, '#e0f0f8', 10) + rect(20, 260, 230, 180, '#8a6a43', 0) + path('M20,320 Q80,300 140,330 T250,320 L250,390 Q140,410 20,385Z', '#9aa0a8') + ''.join(thin(x, 285 + (x % 5) * 6, x + 12, 285 + (x % 5) * 6, '#6b4a2e', 4) for x in (40, 90, 170, 210)) + ''.join(thin(x, 200, x + 30, 200, '#4aa3df', 4) for x in (40, 120, 190)) + T(135, 480, 'wet clay', 's')
    + arrow(262, 275, 300, 275) + rect(310, 400, 210, 30, '#7a5230', 6) + el(415, 396, 90, 20, '#a9794a') + thin(415, 400, 415, 440, INK, 6) + el(415, 360, 50, 34, '#9aa0a8') + el(415, 346, 30, 10, '#b9bfc8') + T(415, 480, 'shape on the wheel', 's')
    + arrow(520, 275, 555, 275) + path('M600,230 Q580,300 600,380 Q620,430 680,430 Q740,430 760,380 Q780,300 760,230 L730,215 L630,215Z', '#c4543a') + el(680, 215, 50, 14, '#8a3a28') + el(680, 215, 36, 8, '#4a2a20') + T(680, 480, 'dried, baked pot', 's'))
put(U, 'term.15', rect(0, 400, 800, 200, '#c9b17a', 0) + rect(0, 395, 800, 14, '#a9894a', 0)
    + thin(110, 200, 110, 400, INK, 8) + thin(280, 200, 280, 400, INK, 8) + thin(110, 205, 280, 205, INK, 8)
    + ''.join(thin(100, y, 290, y, '#8f8f98', 8) + thin(100, y, 290, y, INK, 2) + ''.join(path(f'M{x},{y-2} L{x+6},{y-30} L{x+40},{y-30} L{x+46},{y-2}Z', '#c9ced8') + el(x + 23, y - 30, 20, 8, '#ffffff') for x in (118, 168, 218)) for y in (300, 390))
    + T(195, 450, 'idli stand', 's') + path('M390,300 Q390,380 480,390 L650,390 Q740,380 740,300Z', '#e6e8ec') + el(565, 300, 175, 22, '#f4f6f8')
    + ''.join(path(f'M{x-48},296 Q{x-48},236 {x},236 Q{x+48},236 {x+48},296Z', '#ffffff') + el(x, 296, 48, 8, '#e8e8ee') for x in (500, 620)) + T(565, 450, 'two idlis', 's')
    + ''.join(path(f'M{x},215 Q{x-18},190 {x},165 Q{x+18},140 {x},115', 'none', 4, '#b9c3e0') for x in (500, 540, 620, 660)))
def bike(x, y, s=1, bags=True):
    b = ''
    for cx in (-190, 190):
        b += circ(cx, 0, 80, 'none').replace('fill="none"', 'fill="#fff6e0" fill-opacity=".4"') + circ(cx, 0, 8, '#8f8f98') + ''.join(thin(cx + 8 * math.cos(math.radians(a)), 8 * math.sin(math.radians(a)), cx + 78 * math.cos(math.radians(a)), 78 * math.sin(math.radians(a)), '#8f8f98', 2) for a in range(0, 360, 30))
    b += line([(-190, 0), (-30, -20), (60, -130), (140, -140)], 7) + line([(-30, -20), (60, -130)], 7) + line([(-30, -20), (190, 0), (70, -130)], 7) + line([(-190, 0), (-60, -120), (60, -130)], 7)
    b += line([(-70, -130), (-40, -130)], 9) + line([(140, -140), (150, -170), (190, -175)], 7) + line([(190, 0), (150, -170)], 7)
    b += rect(-250, -96, 160, 14, '#6b6b7a', 3) + thin(-190, -96, -190, -40, INK, 5) + thin(-110, -96, -80, -110, INK, 5)
    if bags:
        for dx in (-225, -125):
            b += path(f'M{dx-40},-82 L{dx-48},30 Q{dx},52 {dx+48},30 L{dx+40},-82Z', '#f6d04a') + el(dx, -88, 42, 12, '#c9ced8') + el(dx, -92, 30, 6, '#8f8f98') + thin(dx - 40, -50, dx + 40, -50, '#b9922a', 4)
        b += rect(-262, -96, 8, 20, INK, 2)
    return sc(b, x, y, s)
put(U, 'story.4', rect(0, 0, 800, 600, '#d8ecf6', 0) + rect(0, 380, 800, 220, '#c9b17a', 0) + rect(0, 380, 800, 14, '#a9894a', 0)
    + rect(30, 230, 150, 150, '#f2d6a2', 4) + poly([(20, 230), (105, 170), (190, 230)], '#c9604a') + rect(80, 300, 50, 80, '#7a5230', 3) + rect(220, 260, 130, 120, '#d9b6e0', 4) + poly([(210, 260), (285, 200), (360, 260)], '#8f5aa8') + rect(255, 310, 44, 70, '#7a5230', 3)
    + rect(660, 240, 14, 140, '#8f8f98', 3) + path('M667,250 L720,250 L730,270', 'none', 8) + thin(728, 270, 728, 290, '#4aa3df', 5) + rect(640, 360, 54, 24, '#c9ced8', 5)
    + bike(390, 480, 0.82) + thin(0, 585, 800, 585, '#a9894a', 4))

# ---------- making things: houses and shelter ----------
U = 'sci.making-things.houses-and-shelter.L3'
put(U, 'term.12', rect(0, 0, 800, 230, '#d8ecf6', 0) + rect(0, 230, 800, 370, '#b08a5a', 0) + rect(0, 230, 800, 16, '#8a8f9a', 0)
    + sc(rect(-70, -110, 140, 110, '#f2d6a2', 4) + poly([(-85, -110), (0, -170), (85, -110)], '#c9604a') + rect(-14, -70, 34, 70, '#7a5230', 3) + rect(-52, -90, 26, 24, '#bfe3f5', 3), 220, 232, 1, 5)
    + path('M430,232 L445,246 L425,262 L450,282 L440,300', 'none', 6) + ''.join(path(f'M{250+k*6},{300+k*45} Q{340},{285+k*45} {450-k*4},{300+k*45}', 'none', 4, '#fff6e0') for k in range(0)) 
    + ''.join(f'<path d="M{500-r},{520} A{r},{r} 0 0 1 {500+r},{520}" fill="none" stroke="#fff6e0" stroke-width="4" stroke-dasharray="10 8"/>' for r in (60, 130, 200))
    + path('M60,430 L460,430 L440,590 L60,590Z', '#8a8f9a') + path('M480,430 L760,430 L760,590 L460,590Z', '#a8adb8') + thin(470, 430, 450, 590, INK, 6)
    + arrow(300, 560, 300, 460) + arrow(640, 460, 640, 560) + T(200, 515, 'rock block', 's') + T(640, 515, 'rock block', 's') + T(400, 410, 'two blocks slide past', 's') + T(560, 150, 'shaking spreads up', 's'))
put(U, 'term.15', rect(0, 400, 800, 200, '#c9b17a', 0) + rect(0, 395, 800, 14, '#a9894a', 0)
    + thin(110, 200, 110, 400, INK, 8) + thin(280, 200, 280, 400, INK, 8) + thin(110, 205, 280, 205, INK, 8)
    + ''.join(thin(100, y, 290, y, '#8f8f98', 8) + thin(100, y, 290, y, INK, 2) + ''.join(path(f'M{x},{y-2} L{x+6},{y-30} L{x+40},{y-30} L{x+46},{y-2}Z', '#c9ced8') + el(x + 23, y - 30, 20, 8, '#ffffff') for x in (118, 168, 218)) for y in (300, 390))
    + T(195, 450, 'idli stand', 's') + path('M390,300 Q390,380 480,390 L650,390 Q740,380 740,300Z', '#e6e8ec') + el(565, 300, 175, 22, '#f4f6f8')
    + ''.join(path(f'M{x-48},296 Q{x-48},236 {x},236 Q{x+48},236 {x+48},296Z', '#ffffff') + el(x, 296, 48, 8, '#e8e8ee') for x in (500, 620)) + T(565, 450, 'two idlis', 's')
    + ''.join(path(f'M{x},215 Q{x-18},190 {x},165 Q{x+18},140 {x},115', 'none', 4, '#b9c3e0') for x in (500, 540, 620, 660)))
def bike(x, y, s=1, bags=True):
    b = ''
    for cx in (-190, 190):
        b += circ(cx, 0, 80, 'none').replace('fill="none"', 'fill="#fff6e0" fill-opacity=".4"') + circ(cx, 0, 8, '#8f8f98') + ''.join(thin(cx + 8 * math.cos(math.radians(a)), 8 * math.sin(math.radians(a)), cx + 78 * math.cos(math.radians(a)), 78 * math.sin(math.radians(a)), '#8f8f98', 2) for a in range(0, 360, 30))
    b += line([(-190, 0), (-30, -20), (60, -130), (140, -140)], 7) + line([(-30, -20), (60, -130)], 7) + line([(-30, -20), (190, 0), (70, -130)], 7) + line([(-190, 0), (-60, -120), (60, -130)], 7)
    b += line([(-70, -130), (-40, -130)], 9) + line([(140, -140), (150, -170), (190, -175)], 7) + line([(190, 0), (150, -170)], 7)
    b += rect(-250, -96, 160, 14, '#6b6b7a', 3) + thin(-190, -96, -190, -40, INK, 5) + thin(-110, -96, -80, -110, INK, 5)
    if bags:
        for dx in (-225, -125):
            b += path(f'M{dx-40},-82 L{dx-48},30 Q{dx},52 {dx+48},30 L{dx+40},-82Z', '#f6d04a') + el(dx, -88, 42, 12, '#c9ced8') + el(dx, -92, 30, 6, '#8f8f98') + thin(dx - 40, -50, dx + 40, -50, '#b9922a', 4)
        b += rect(-262, -96, 8, 20, INK, 2)
    return sc(b, x, y, s)
put(U, 'story.4', rect(0, 0, 800, 600, '#d8ecf6', 0) + rect(0, 380, 800, 220, '#c9b17a', 0) + rect(0, 380, 800, 14, '#a9894a', 0)
    + rect(30, 230, 150, 150, '#f2d6a2', 4) + poly([(20, 230), (105, 170), (190, 230)], '#c9604a') + rect(80, 300, 50, 80, '#7a5230', 3) + rect(220, 260, 130, 120, '#d9b6e0', 4) + poly([(210, 260), (285, 200), (360, 260)], '#8f5aa8') + rect(255, 310, 44, 70, '#7a5230', 3)
    + rect(660, 240, 14, 140, '#8f8f98', 3) + path('M667,250 L720,250 L730,270', 'none', 8) + thin(728, 270, 728, 290, '#4aa3df', 5) + rect(640, 360, 54, 24, '#c9ced8', 5)
    + bike(390, 480, 0.82) + thin(0, 585, 800, 585, '#a9894a', 4))

# ---------- making things: houses and shelter ----------
U = 'sci.making-things.houses-and-shelter.L3'
put(U, 'term.12', rect(0, 0, 800, 230, '#d8ecf6', 0) + rect(0, 230, 800, 370, '#b08a5a', 0) + rect(0, 230, 800, 16, '#8a8f9a', 0)
    + sc(rect(-70, -110, 140, 110, '#f2d6a2', 4) + poly([(-85, -110), (0, -170), (85, -110)], '#c9604a') + rect(-14, -70, 34, 70, '#7a5230', 3) + rect(-52, -90, 26, 24, '#bfe3f5', 3), 220, 232, 1, 5)
    + path('M430,232 L445,246 L425,262 L450,282 L440,300', 'none', 6) + ''.join(path(f'M{250+k*6},{300+k*45} Q{340},{285+k*45} {450-k*4},{300+k*45}', 'none', 4, '#fff6e0') for k in range(0)) 
    + ''.join(f'<path d="M{500-r},{520} A{r},{r} 0 0 1 {500+r},{520}" fill="none" stroke="#fff6e0" stroke-width="4" stroke-dasharray="10 8"/>' for r in (60, 130, 200))
    + path('M60,430 L460,430 L440,590 L60,590Z', '#8a8f9a') + path('M480,430 L760,430 L760,590 L460,590Z', '#a8adb8') + thin(470, 430, 450, 590, INK, 6)
    + arrow(300, 560, 300, 460) + arrow(640, 460, 640, 560) + T(200, 515, 'rock block', 's') + T(640, 515, 'rock block', 's') + T(400, 410, 'two blocks slide past', 's') + T(560, 150, 'shaking spreads up', 's'))
put(U, 'term.14', rect(0, 0, 800, 600, '#f3e3c3', 0) + rect(30, 330, 560, 210, '#9aa0a8', 4)
    + ''.join(rect(36 + (k % 2) * 50 + c * 100, 338 + k * 68, 94, 60, '#c9604a', 4) for k in range(3) for c in range(0, 6) if 36 + (k % 2) * 50 + c * 100 < 560)
    + rect(30, 318, 330, 18, '#8a8f9a', 4) + path('M360,318 Q410,290 460,330 L360,336Z', '#8a8f9a')
    + path('M470,230 L260,262 L470,274Z', '#c9ced8') + thin(262, 262, 470, 252, '#8f8f98', 3) + rect(450, 210, 20, 70, '#c9ced8', 3) + rect(445, 130, 22, 100, '#7a5230', 10)
    + rect(620, 380, 130, 70, '#c9604a', 6) + T(685, 345, 'next brick', 's') + T(300, 190, 'trowel spreads mortar', 's'))
put(U, 'term.15', rect(0, 0, 800, 600, '#d8ecf6', 0) + rect(0, 420, 800, 180, '#c9a77a', 0) + rect(0, 415, 800, 14, '#8a5a35', 0)
    + rect(60, 300, 270, 120, '#c9a07a', 6) + rect(150, 350, 50, 70, '#7a5230', 3) + rect(80, 330, 40, 40, '#bfe3f5', 3) + poly([(40, 300), (130, 220), (360, 220), (290, 300)], '#e8d6b0') + thin(130, 220, 130, 300, INK, 3)
    + rect(480, 320, 160, 100, '#e8e8ee', 10) + el(560, 320, 80, 16, '#bfe3f5') + path('M560,326 L650,235', 'none', 9, '#8f8f98') + el(540, 322, 34, 14, '#c9ced8', -15) + el(540, 320, 24, 8, '#9ed3ee', -15)
    + T(190, 470, 'clay house, card roof', 's') + T(560, 470, 'spoon in a cup of water', 's'))
def bam_x(x, y): return x + (510 - y) * .32
put(U, 'story.2', rect(0, 0, 800, 600, '#1a2350', 0) + stars(STARS + [(80, 290, 2), (460, 250, 2)]) + circ(720, 80, 30, '#fff3b8') + ground(530, '#3d3a45')
    + ''.join(thin(bam_x(x, 510), 510, bam_x(x, 150), 150, '#e8d19a', 12) for x in (170, 330, 490, 650))
    + ''.join(thin(bam_x(170, y) - 10, y, bam_x(650, y) + 10, y, '#e8d19a', 12) for y in (510, 330, 150))
    + ''.join(circ(bam_x(x, y), y, 10, '#c9a050') for x in (170, 330, 490, 650) for y in (510, 330, 150))
    + ''.join(arrow(30, y, 120, y) + thin(30, y + 14, 90, y + 14, '#9fb4e0', 3) for y in (210, 360)) + T(75, 300, 'wind', 's') + T(430, 590, 'squares squash into diamonds', 's'))

# ---------- flat-lay helpers (top view) ----------
def cup_top(x, y, r=48, water=True): return circ(x, y, r, '#e8e8ee') + circ(x, y, r - 10, '#9ed3ee' if water else '#cfd3da').replace('class="o"', 'class="o" style="stroke-width:2"')
def spoon_top(x, y, rot=0): return sc(el(0, 0, 30, 20, '#c9ced8') + rect(26, -6, 100, 12, '#c9ced8', 6), x, y, 1, rot)
def bowl_top(x, y, r=60, f='#8a5a35', soil=True): return circ(x, y, r, '#e8d6b0') + circ(x, y, r - 10, f)
def lab(x, y, s): return T(x, y, s, 's')
U = 'sci.making-things.houses-and-shelter.L3'
put(U, 'flow.old1', circ(150, 160, 85, '#dff0f8') + circ(150, 160, 62, '#bfe3f5').replace('class="o"', 'class="o" style="stroke-width:2"') + circ(150, 160, 30, 'none') + lab(150, 290, 'jar with lid')
    + bowl_top(400, 160) + ''.join(el(400 + dx, 160 + dy, 16, 10, '#6b4a2e', 0) for dx, dy in ((-20, -10), (10, -18), (20, 14))) + lab(400, 260, 'soil in a bowl')
    + spoon_top(540, 120, 20) + spoon_top(560, 175, 10) + spoon_top(540, 230, 0) + lab(640, 290, '3 spoons')
    + cup_top(180, 450, 52) + lab(180, 540, 'water') + ruler(300, 410, 340, 0, 46) + lab(470, 490, 'ruler') + pencil(310, 560, 190, 0) + lab(580, 570, 'pencil') + paper(690, 360, 100, 150, 5, True) + lab(740, 540, 'paper'))
put(U, 'flow.a6', el(150, 160, 85, 62, '#9a9fa8', -10) + lab(150, 280, 'lump of clay') + circ(420, 160, 82, '#d8dde6') + circ(420, 160, 68, '#c9ced8') + lab(420, 275, 'flat lid')
    + poly([(560, 240), (640, 100), (720, 240)], '#e8d6b0') + poly([(640, 100), (720, 240), (740, 220), (660, 90)], '#d4bf90') + lab(650, 275, 'folded card')
    + spoon_top(80, 400, 0) + lab(150, 460, 'spoon') + cup_top(400, 420, 54) + lab(400, 500, 'cup of water') + pencil(500, 540, 220, -4) + lab(640, 580, 'pencil') + el(650, 400, 0, 0, 'none'))

# ---------- materials: magnetic materials ----------
U = 'sci.materials.magnetic-materials.L3'
def barmag(x, y, rot=0, s=1):
    b = rect(-50, -16, 50, 32, '#e8593b', 3) + rect(0, -16, 50, 32, '#4aa3df', 3) + '<text class="s" x="-25" y="8" text-anchor="middle" style="stroke:none;fill:#fff">N</text><text class="s" x="25" y="8" text-anchor="middle" style="stroke:none;fill:#fff">S</text>'
    return sc(b, x, y, s, rot)
put(U, 'story.3', rect(0, 0, 800, 600, '#f3e3c3', 0) + rect(0, 430, 800, 170, '#a9794a', 0) + thin(0, 430, 800, 430, INK, 4)
    + ''.join(rect(150 + k * 5, 400 - k * 20, 420, 22, c, 3) for k, c in ((0, '#9aa0a8'), (1, '#b3b8c2'), (2, '#9aa0a8')))
    + thin(560, 0, 360, 110, INK, 4) + thin(360, 110, 400, 335, '#8f8f98', 3) + barmag(400, 330, 90, .9)
    + ''.join(path(f'M{250+k*18},{150+k*40} Q{290+k*18},{190+k*40} {330+k*18},{200+k*40}', 'none', 4, '#8f8f98') for k in range(0, 0))
    + path('M470,260 Q500,300 470,330', 'none', 4, '#8f8f98') + path('M500,250 Q535,300 500,345', 'none', 4, '#8f8f98') + T(600, 300, 'snaps on!', 's') + T(420, 550, 'pile of metal sheets', 's'))
put(U, 'story.4', rect(0, 0, 800, 600, '#f0b98a', 0) + rect(0, 440, 800, 160, '#8a5a35', 0) + thin(0, 440, 800, 440, INK, 4) + glow(700, 150, 140, '#ffe08a', .3)
    + path('M180,440 Q200,520 300,525 L500,525 Q600,520 620,440Z', '#d9a441') + el(400, 440, 220, 24, '#f0c860') + path('M590,438 Q660,430 690,400', 'none', 14, '#d9a441') + path('M300,425 Q280,410 300,395 Q320,410 300,425Z', '#fff')
    + thin(400, 0, 400, 240, INK, 3) + barmag(400, 276, 90, 1.0) + dashed([(400, 330), (400, 415)], INK, 3) + T(550, 330, 'a small gap', 's') + T(400, 580, 'brass diya', 's'))

# ---------- materials: testing materials ----------
U = 'sci.materials.testing-materials.L3'
def fruit(x, y, r, f): return circ(x, y, r, f) + dot(x - r * .3, y - r * .3, r * .15, '#fff')
put(U, 'term.23', rect(0, 0, 800, 600, '#f3e3c3', 0) + rect(0, 430, 800, 170, '#c9a77a', 0) + thin(0, 430, 800, 430, INK, 4)
    + path('M80,200 L90,430 L330,430 L340,200Z', '#c9a066') + path('M80,200 L130,170 L290,170 L340,200Z', '#b88a50') + ''.join(fruit(x, y, 38, c) for x, y, c in ((130, 190, '#e8593b'), (205, 175, '#f6c744'), (280, 190, '#e8593b'), (170, 235, '#7ab648'), (250, 235, '#f28c28')))
    + path('M60,245 Q90,225 130,245', 'none', 3) + T(210, 480, 'paper bag holds firm', 's')
    + path('M470,380 L500,420 L560,410 L600,430 L650,415 L720,430 L720,400 L680,370 L610,385 L560,360Z', '#fffdf5') + path('M560,360 L580,395 L598,385', 'none', 3) + path('M600,430 L610,395', 'none', 3, '#d8d2c0')
    + ''.join(fruit(x, y, 30, c) for x, y, c in ((520, 340, '#e8593b'), (600, 355, '#f6c744'), (440, 420, '#f28c28'), (690, 450, '#7ab648'), (560, 470, '#e8593b'))) + T(580, 530, 'torn tissue, fruit spilled', 's'))
def chain(pts, r=8, c='#e8593b'): return ''.join(circ(x, y, r, c) for k, (x, y) in enumerate(pts))
def bpts(f, n=22, t0=0, t1=1): return [f(t0 + (t1 - t0) * k / (n - 1)) for k in range(n)]
put(U, 'term.28', rect(0, 0, 800, 600, '#fff6e0', 0) + '<ellipse cx="130" cy="300" rx="85" ry="55" fill="none" stroke="#f28c28" stroke-width="30"/><ellipse cx="130" cy="300" rx="85" ry="55" fill="none" stroke="#1f2440" stroke-width="3" transform="scale(1)" style="opacity:0"/>'
    + circ(470, 300, 200, '#f8efd8') + thin(180, 262, 322, 140, GREY, 3) + thin(180, 338, 322, 460, GREY, 3)
    + ''.join(chain(bpts(lambda t, k=k: (290 + 360 * t, 300 + (k - 2) * 38 + 70 * math.sin(t * (9 + k) + k * 1.7) * math.sin(math.pi * t) ** .6 * (1 if .12 < t < .88 else .15)), 34), 7, c) for k, c in enumerate(('#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#9b59b6'))) + arrow(280, 300, 200, 300) + arrow(660, 300, 740, 300) + T(130, 400, 'rubber band', 's') + T(470, 560, 'long chains, tangled until pulled', 's'))
put(U, 'term.30', rect(0, 0, 800, 600, '#d8ecf6', 0) + path('M140,380 Q130,110 400,100 Q670,110 660,380 Q640,440 560,450 L240,450 Q160,440 140,380Z', '#e8593b') + path('M150,380 Q400,420 650,380 L660,400 Q640,456 560,470 L240,470 Q160,456 140,400Z', '#2a2f45')
    + path('M400,100 L400,420', 'none', 4, '#b8402a') + rect(300, 220, 200, 110, '#ffffff', 16) + '<text x="400" y="298" text-anchor="middle" style="font:800 70px sans-serif;fill:#1f2440">ISI</text>' + el(240, 190, 40, 70, '#f09a8a', 30).replace('class="o"', 'opacity=".5"'))
put(U, 'expl.9', rect(40, 120, 210, 300, '#4aa3df', 12) + path('M40,150 Q145,180 250,150 L250,120 L40,120Z', '#3a8fc8') + rect(40, 120, 210, 26, '#e6e6f0', 4) + poly([(40, 135), (62, 120), (62, 150)], '#fff6e0') + '<text x="145" y="290" text-anchor="middle" style="font:700 34px sans-serif;fill:#fff">MILK</text>' + T(145, 90, 'tear here', 's')
    + thin(62, 136, 440, 200, GREY, 3) + circ(560, 300, 200, '#f8efd8') + poly([(400, 300), (620, 295), (620, 305)], '#1f2440') + poly([(400, 300), (620, 296), (620, 304)], '#fff6e0')
    + ''.join(arrow(x, y, 438 + 8 * k, 298 + (y - 300) * .1) for k, (x, y) in enumerate(((500, 180), (520, 220), (500, 260), (500, 340), (520, 380), (500, 420), (620, 200), (620, 400)))) + T(560, 570, 'forces crowd at the sharp tip', 's'))
put(U, 'expl.15', rect(0, 0, 800, 600, '#0f1630', 0) + stars(STARS + [(60, 250, 2), (240, 180, 2), (440, 220, 2), (330, 40, 2), (770, 260, 2)])
    + ''.join(rect(x, 540 - h, w, h, '#2a3260', 2) for x, w, h in ((40, 40, 70), (82, 30, 110), (114, 44, 60), (160, 26, 130), (188, 40, 80))) + rect(0, 540, 800, 60, '#1c2348', 0)
    + glow(130, 395, 26, '#9fe6ff', .35) + dot(130, 395, 6, '#e8fbff') + thin(140, 392, 380, 300, '#9fe6ff', 2) + thin(140, 400, 380, 480, '#9fe6ff', 2)
    + circ(560, 300, 190, '#1c2d5a')
    + ''.join(path(f'M430,{y} Q480,{y-24} 530,{y} T630,{y} T700,{y}', 'none', 14, c) for y, c in ((165, '#ffd84a'), (205, '#f28c28'), (245, '#ffd84a')))
    + ''.join(circ(x, 330, 18, '#9fe6ff') for x in (450, 495, 540)) + ''.join(circ(x, 390, 18, '#9fe6ff') for x in (472, 517, 562))
    + ''.join(circ(x, 440, 18, '#9fe6ff') for x in (450, 495, 540))
    + T(520, 135, 'flat sheets', 's') + T(620, 365, 'tubes', 's') + T(130, 470, 'neutron star', 's') + T(130, 500, '(as wide as a city)', 's') + T(400, 575, 'deep in its crust', 's'))
put(U, 'flow.a8', rect(50, 60, 440, 300, '#c9a066', 14) + lab(270, 400, 'table or desk')
    + paper(560, 70, 200, 260, 3) + lab(660, 360, 'paper') + pencil(100, 500, 240, -3) + lab(240, 560, 'pencil') + ruler(400, 470, 360, 0, 46) + lab(580, 560, '30 cm ruler'))
def coin(x, y, r=34): return circ(x, y, r, '#d9d9e0') + circ(x, y, r - 8, 'none') + '<text x="%s" y="%s" text-anchor="middle" style="font:700 26px sans-serif;fill:#1f2440">1</text>' % (x, y + 9)
put(U, 'flow.a9', rect(40, 60, 330, 200, '#7cc4e8', 28) + rect(58, 78, 294, 164, '#9ed3ee', 20).replace('class="o"', 'class="o" style="stroke-width:2"') + lab(205, 295, 'tub of water')
    + ''.join(circ(x, y, r, c) for x, y, r, c in ((80, 360, 20, '#8f8f98'), (130, 360, 20, '#7a5230'), (180, 360, 20, '#f6c744'), (80, 410, 20, '#e8593b'), (130, 410, 20, '#c9ced8'), (180, 410, 20, '#7ab648'))) + lab(130, 460, '6 small objects')
    + ''.join(rect(260, 340 + 34 * k, 180, 26, c, 5) for k, c in enumerate(('#e8593b', '#f6c744', '#7ab648', '#4aa3df'))) + lab(350, 500, '4 strips')
    + ruler(60, 520, 330, 0, 44) + lab(225, 595, 'ruler') + coin(460, 470) + lab(460, 535, 'coin') + rect(520, 60, 240, 70, '#4aa3df', 5) + rect(520, 130, 240, 22, '#fff6e0', 3) + lab(640, 180, 'book')
    + rect(520, 230, 240, 190, '#ffffff', 4) + circ(640, 325, 50, INK) + lab(640, 450, 'white sheet, black dot'))

# ---------- materials: using materials ----------
U = 'sci.materials.using-materials.L3'
put(U, 'term.22', rect(0, 0, 400, 600, '#e4f2e8', 0) + rect(400, 0, 400, 600, '#f3e3c3', 0) + thin(400, 0, 400, 600, INK, 4)
    + path('M30,330 Q200,270 370,330 Q300,420 200,430 Q100,420 30,330Z', '#4a9a4a') + ''.join(thin(200, 400, 200 + 120 * math.cos(math.radians(a)), 400 + 120 * math.sin(math.radians(a)), '#2f7a35', 3) for a in (190, 215, 245, 270, 300, 330)) + path('M170,300 Q205,260 240,300 Q245,335 205,340 Q165,335 170,300Z', '#bfe3f5') + ''.join(dot(x, y, r, '#fff') for x, y, r in ((195, 300, 6), (225, 295, 3)))
    + arrow(215, 345, 280, 395) + T(200, 500, 'bead rolls off', 's') + T(200, 90, 'lotus leaf', 't')
    + rect(430, 190, 340, 300, '#e8d19a', 6) + path('M470,200 Q560,330 560,400 Q530,450 560,470 L600,480 Q640,430 610,380 Q610,300 640,230 Q700,260 690,330 L740,330 Q730,420 700,460', 'none', 0) + path('M540,220 Q560,300 570,340 Q600,400 570,440 Q560,470 610,480 Q650,470 620,430 Q610,370 640,310 Q650,260 600,220Z', '#9ed3ee')
    + ''.join(thin(x, 215, x + 6, 310, '#9ed3ee', 5) for x in (450, 480)) + T(600, 520, 'soaks and spreads', 's') + T(600, 90, 'painted wall', 't'))
put(U, 'expl.14', rect(0, 0, 800, 600, '#0f1630', 0) + stars(STARS + [(90, 300, 2), (260, 200, 2)]) + rect(0, 480, 800, 120, '#9a9a9a', 0) + path('M0,490 Q100,470 200,490 T400,482 T800,486 L800,600 L0,600Z', '#a8a8a8')
    + thin(60, 470, 120, 420, INK, 6) + thin(240, 470, 180, 420, INK, 6) + el(60, 482, 28, 8, '#c9ced8') + el(240, 482, 28, 8, '#c9ced8')
    + path('M90,330 L210,330 L230,420 L70,420Z', '#f4c84a') + ''.join(path(f'M{x},335 L{x+6},350 L{x-4},370 L{x+8},395 L{x},415', 'none', 3, '#b9922a') for x in (110, 140, 170, 195)) + rect(105, 290, 90, 50, '#d9a441', 12) + circ(150, 315, 14, '#bfe3f5')
    + T(150, 560, 'Moon lander', 's')
    + ''.join(f'<polygon class="o" fill="#f6c744" points="{" ".join(f"{cx+42*math.cos(math.radians(60*i)):.0f},{cy+42*math.sin(math.radians(60*i)):.0f}" for i in range(6))}"/>' for cx, cy in [(600, 300)] + [(600 + 76 * math.cos(math.radians(30 + 60 * k)), 300 + 76 * math.sin(math.radians(30 + 60 * k))) for k in range(6)])
    + T(600, 520, 'space telescope mirror', 's') + T(600, 110, 'gold hexagons', 's'))
def pan(cx, y): return thin(cx - 110, 170, cx - 90, y, INK, 3) + thin(cx + 110, 170, cx + 90, y, INK, 3) + path(f'M{cx-110},{y} L{cx+110},{y} Q{cx+90},{y+40} {cx},{y+40} Q{cx-90},{y+40} {cx-110},{y}Z', '#d9a441')
put(U, 'expl.15', rect(0, 0, 800, 600, '#e4f2f8', 0) + rect(370, 150, 60, 380, '#8f8f98', 6) + rect(300, 520, 200, 40, '#6b6b7a', 8) + thin(180, 150, 620, 150, INK, 10) + circ(400, 150, 22, '#d9a441')
    + pan(180, 340) + pan(620, 340)
    + path('M130,330 L130,230 Q130,205 155,205 L195,205 Q220,205 220,230 L220,330Z', '#cfeaf8') + rect(145, 222, 60, 12, '#fff', 4) + path('M175,205 L175,185 L195,185', 'none', 4) + thin(170, 335, 170, 270, '#4aa3df', 8).replace('stroke-width="8"', 'stroke-width="30" opacity=".6"')
    + path('M222,332 L222,240 L246,224 L256,260 L270,264 L270,332Z', '#4aa3df') + path('M222,240 L246,224', 'none', 4)
    + ''.join(path(f'M{x},330 L{x},270 Q{x},255 {x+8},252 L{x+8},238 L{x+20},238 L{x+20},252 Q{x+28},255 {x+28},270 L{x+28},330Z', '#e6f4fb') + rect(x + 6, 232, 16, 8, '#e8593b', 2) for x in (560, 600, 640, 680))
    + path('M545,330 Q555,300 580,310 Q590,290 610,312 L620,330Z', '#fff').replace('fill="#fff"', 'fill="#ffffff" fill-opacity=".85"')
    + T(180, 410, 'drip bag, raincoat', 's') + T(620, 410, 'bottles, bags in a drain', 's') + T(400, 580, 'the balance of plastic', 's'))
put(U, 'expl.16', rect(0, 0, 800, 600, '#0f1630', 0) + stars(STARS + [(90, 300, 2), (260, 230, 2), (500, 330, 2)])
    + ''.join(poly_o([(180 + 25 * math.cos(math.radians(a)), 170 + 25 * math.sin(math.radians(a))), (180 + 120 * math.cos(math.radians(a + 11)), 170 + 120 * math.sin(math.radians(a + 11))), (180 + 25 * math.cos(math.radians(a + 22)), 170 + 25 * math.sin(math.radians(a + 22)))], '#ffd84a') for a in range(0, 360, 30))
    + circ(180, 170, 60, '#fff3b8') + glow(180, 170, 100, '#ffd84a', .25)
    + ''.join(dot(300 + 30 * k + (k % 3) * 8, 200 - 8 * k + 20 * math.sin(k), 3 + k % 3, '#ffd84a') for k in range(12)) + ''.join(dot(250 + 28 * k, 130 + 5 * k, 3, '#f28c28') for k in range(9))
    + circ(650, 140, 48, '#4aa3df') + path('M620,120 Q640,100 665,115 Q670,135 650,140 Q630,150 620,120Z', '#7ab648') + path('M650,160 Q680,150 690,165 Q675,185 655,175Z', '#7ab648')
    + el(150, 470, 95, 52, '#c9ced8') + el(145, 462, 68, 32, '#e6e9ee') + path('M235,456 L640,448 Q665,460 640,484 L235,490Z', '#c9ced8') + T(400, 575, 'a spoon, made of old star dust', 's') + T(180, 280, 'exploding star', 's') + T(650, 225, 'Earth', 's'))
put(U, 'expl.17', rect(0, 0, 800, 600, '#fff6e0', 0) + rect(30, 150, 340, 300, '#b3b8c2', 6) + ''.join(thin(30 + k * 85, 150, 30 + k * 85, 450, '#9aa0a8', 3) for k in range(1, 4)) + path('M200,150 L210,230 L190,290 L215,350 L200,450 L230,450 L240,350 L215,290 L235,230 L225,150Z', '#2a2f45')
    + ''.join(el(212 + dx, y, 9, 5, '#9fe6a0', a) + glow(212 + dx, y, 14, '#9fe6a0', .35) for dx, y, a in ((0, 200, 20), (8, 260, -20), (-4, 320, 10), (8, 380, -30), (4, 430, 0))) + T(200, 490, 'crack in concrete', 's')
    + thin(232, 300, 440, 280, GREY, 3) + circ(590, 290, 150, '#e6f5e6') + circ(590, 290, 132, '#cfe9cf').replace('class="o"', 'class="o" style="stroke-width:2"') 
    + path('M530,240 L650,240 L650,260 L550,260 L550,285 L650,285 L650,305 L550,305 L550,330 L650,330', 'none', 12, '#9b59b6')
    + glow(590, 285, 90, '#d9a6f0', .3) + T(590, 480, 'cell with a tiny DNA machine', 's'))
put(U, 'story.3', rect(0, 440, 800, 160, '#4a4a55', 0) + circ(680, 90, 50, '#ffd84a') + ''.join(thin(680 + 70 * math.cos(math.radians(a)), 90 + 70 * math.sin(math.radians(a)), 680 + 95 * math.cos(math.radians(a)), 90 + 95 * math.sin(math.radians(a)), '#ffd84a', 5) for a in range(0, 360, 40))
    + path('M60,400 L80,470 L230,470 L250,400Z', '#c9ced8') + el(155, 400, 95, 12, '#9ed3ee') + path('M60,400 L80,470 L230,470 L250,400', 'none', 4)
    + path('M440,330 L460,470 L610,470 L630,330Z', '#c9ced8') + el(535, 330, 95, 12, '#9ed3ee') + path('M440,330 Q440,150 535,150 Q630,150 630,330Z', '#e6f4fb', 0).replace('class="o"', 'class="o" style="fill-opacity:.55"')
    + rect(330, 250, 20, 220, '#f4f6f8', 8) + rect(336, 330, 8, 136, '#e8593b', 2) + circ(340, 478, 18, '#e8593b') + rect(250, 300, 20, 170, '#f4f6f8', 8) + rect(256, 400, 8, 66, '#e8593b', 2) + circ(260, 478, 18, '#e8593b')
    + T(155, 540, 'open cup', 's') + T(535, 540, 'cup under a jar', 's'))

# ---------- materials: what is it made of ----------
U = 'sci.materials.what-is-it-made-of.L3'
put(U, 'roots.0', rect(0, 0, 800, 600, '#ffe9a8', 0) + glow(400, 300, 330, '#fff8d0', .8) + glow(400, 300, 230, '#ffffff', .7)
    + rect(250, 70, 300, 460, '#fffdf5', 4)
    + f'<g opacity=".55">' + rect(380, 380, 24, 70, '#8a5a35', 4) + circ(392, 340, 52, '#5fae4a') + circ(360, 360, 34, '#5fae4a') + circ(425, 362, 34, '#5fae4a')
    + path('M280,260 Q270,220 305,216 Q315,185 350,200 Q380,185 395,220 Q425,225 420,258 Q400,275 360,266 Q320,275 280,260Z', '#9aa6c0') + ''.join(thin(x, 276, x - 8, 304, '#4aa3df', 4) for x in (310, 345, 380))
    + circ(480, 130, 30, '#ffd84a') + ''.join(thin(480 + 40 * math.cos(math.radians(a)), 130 + 40 * math.sin(math.radians(a)), 480 + 54 * math.cos(math.radians(a)), 130 + 54 * math.sin(math.radians(a)), '#ffd84a', 4) for a in range(0, 360, 45))
    + dot(300, 120, 5, '#4a4f66') + dot(300, 120, 11, '#4a4f66').replace('fill=', 'opacity=".25" fill=') + '</g>' + T(400, 575, 'a sheet of paper, held to the light', 's'))
put(U, 'term.21', rect(0, 0, 800, 600, '#ffffff', 0) + ''.join(T(x, 80, t, 't') for x, t in ((140, 'pencil tip'), (400, 'sugar cube'), (660, 'leaf')))
    + path('M80,420 L110,250 L170,250 L200,420Z', '#f2d3a0') + poly([(110, 250), (140, 190), (170, 250)], '#f6e3c0') + poly([(128, 218), (140, 190), (152, 218)], '#3a3f52') + rect(92, 340, 96, 80, '#f6c744', 4)
    + rect(330, 240, 140, 140, '#ffffff', 10) + poly([(330, 240), (360, 215), (500, 215), (470, 240)], '#f4f6f8') + poly([(470, 240), (500, 215), (500, 355), (470, 380)], '#e6e9ee')
    + path('M590,420 Q580,300 660,230 Q740,300 720,400 Q660,430 590,420Z', '#5fae4a') + thin(600, 412, 700, 270, '#2f7a35', 4)
    + ''.join(circ(x, 480, 22, '#2a2f45') + T(x, 545, 'carbon', 's') for x in (140, 400, 660)))
put(U, 'term.23', rect(0, 0, 800, 600, '#d8ecf6', 0) + rect(0, 420, 800, 180, '#8a6a43', 0)
    + ''.join(arrow(x, 300, x + 60, 300) for x in (178, 372, 560))
    + path('M60,300 Q100,200 160,230 Q170,300 100,340 Q70,330 60,300Z', '#5fae4a') + thin(70, 320, 150, 240, '#2f7a35', 4) + T(110, 390, 'fresh leaf', 's')
    + path('M260,300 Q300,200 360,230 Q370,300 300,340 Q270,330 260,300Z', '#b9a03c') + thin(270, 320, 350, 240, '#7a5a1a', 4) + ''.join(dot(x, y, 6, '#7a4a1a') for x, y in ((300, 260), (330, 290), (285, 300))) + T(310, 390, 'browning', 's')
    + ''.join(poly([(x, y), (x + 22, y - 8), (x + 30, y + 14), (x + 6, y + 20)], '#8a5a2a') for x, y in ((470, 270), (505, 300), (540, 262), (520, 330), (480, 330))) + T(510, 390, 'crumbling', 's')
    + ''.join(el(640 + 30 * k, 320 + (k % 2) * 10, 22, 12, '#4d3219') for k in range(4)) + T(710, 390, 'dark soil', 's').replace('710', '700'))
put(U, 'story.0', rect(0, 0, 800, 600, '#cfe9f7', 0) + rect(0, 190, 800, 110, '#4aa3df', 0) + thin(0, 190, 800, 190, '#fff6e0', 4) + circ(660, 80, 44, '#ffd84a') + rect(0, 300, 800, 300, '#2a2f3c', 0)
    + ''.join(path(f'M{x},{y} Q{x+r},{y-r*.9} {x+2*r},{y} L{x+2*r+10},{y+40} L{x-10},{y+40}Z', '#3a3f4c') for x, y, r in ((20, 330, 80), (400, 320, 90), (620, 360, 70), (200, 540, 90), (560, 550, 90)))
    + ''.join(el(cx, cy, rx, ry, '#7ec8e8') + el(cx - rx * .2, cy - ry * .25, rx * .3, ry * .2, '#fff6e0').replace('class="o"', 'opacity=".7"') for cx, cy, rx, ry in ((250, 410, 110, 36), (520, 450, 130, 40), (120, 500, 70, 26), (700, 520, 60, 24), (400, 540, 80, 24)))
    + ''.join(thin(cx - rx + 10, cy + 6, cx - rx + 26, cy + 10, '#ffffff', 5) for cx, cy, rx in ((250, 410, 110), (520, 450, 130))) + T(400, 590, 'tide pools in the sun', 's').replace('590', '584'))
put(U, 'story.5', rect(0, 0, 800, 600, '#c45a4a', 0) + rect(0, 0, 800, 330, '#8a5a35', 0) + rect(60, 30, 300, 270, '#9a6a42', 6) + rect(440, 30, 300, 270, '#9a6a42', 6) + glow(400, 120, 260, '#ffb060', .2) + rect(0, 360, 800, 240, '#9a8f84', 0) + rect(0, 355, 800, 16, '#7a7068', 0)
    + el(400, 440, 300, 120, '#d9a441') + el(400, 440, 250, 96, '#c58f2f') + el(400, 436, 215, 80, '#9ed3ee')
    + ''.join(poly([(400 + 232 * math.cos(math.radians(a)) + dx, 440 + 88 * math.sin(math.radians(a)) + dy), (400 + 232 * math.cos(math.radians(a)) + dx + 12, 440 + 88 * math.sin(math.radians(a)) + dy - 8), (400 + 232 * math.cos(math.radians(a)) + dx + 20, 440 + 88 * math.sin(math.radians(a)) + dy + 6), (400 + 232 * math.cos(math.radians(a)) + dx + 4, 440 + 88 * math.sin(math.radians(a)) + dy + 12)], '#ffffff') for a in range(0, 360, 9) for dx, dy in ((0, 0), (-8, -6)))
    + T(400, 580, 'salt crystals left behind', 's'))

# ---------- microorganisms ----------
U = 'sci.microorganisms.germs.L3'
def bacterium(x, y, s=1, rot=0):
    b = el(0, 0, 60, 28, '#7ab648') + ''.join(line([(-60, k * 8), (-90, k * 14 + 10), (-110, k * 14)]) for k in (-1, 0, 1)) + el(0, 0, 34, 12, '#a8d070').replace('class="o"', 'opacity=".6"')
    return sc(b, x, y, s, rot)
def virus(x, y, s=1):
    b = ''.join(thin(46 * math.cos(math.radians(a)), 46 * math.sin(math.radians(a)), 66 * math.cos(math.radians(a)), 66 * math.sin(math.radians(a)), INK, 4) + dot(68 * math.cos(math.radians(a)), 68 * math.sin(math.radians(a)), 6, '#e8593b') for a in range(0, 360, 30)) + circ(0, 0, 46, '#b07acc') + circ(-10, -10, 8, '#d9b6e8')
    return sc(b, x, y, s)
def tick(x, y): return path(f'M{x-40},{y} L{x-12},{y+30} L{x+44},{y-34}', 'none', 14, '#2f9a3a')
def cross(x, y): return thin(x - 30, y - 30, x + 30, y + 30, '#d93a2a', 14) + thin(x + 30, y - 30, x - 30, y + 30, '#d93a2a', 14)
put(U, 'term.12', rect(30, 190, 190, 220, '#d8dde6', 14) + ''.join(circ(75 + 70 * c, 240 + 60 * r, 24, '#ffffff') + thin(62 + 70 * c, 240 + 60 * r + 20 - 20, 88 + 70 * c, 240 + 60 * r, '#d8dde6', 0) for c in range(2) for r in range(3)) + T(125, 450, 'tablets', 's')
    + thin(240, 300, 300, 220, INK, 0) + arrow(235, 270, 300, 190) + arrow(235, 330, 300, 410)
    + bacterium(480, 170, 1) + tick(680, 170) + T(480, 250, 'bacterium', 's') + virus(480, 400, 1) + cross(680, 400) + T(480, 490, 'virus', 's') + T(680, 250, 'tablets work', 's') + T(680, 490, 'tablets do not work', 's'))
put(U, 'story.4', rect(0, 0, 800, 600, '#c9a77a', 0) + rect(140, 40, 520, 520, '#ffffff', 6, 'transform="rotate(-2 400 300)"') + '<g transform="rotate(-2 400 300)">' + rect(140, 40, 520, 90, '#e8593b', 6) + '<text x="400" y="104" text-anchor="middle" style="font:700 40px sans-serif;fill:#fff6e0">My plan</text>'
    + ''.join(circ(200 + 100 * k, 40, 9, '#8f8f98') for k in range(5)) + ''.join(thin(190, 215 + 90 * k, 610, 215 + 90 * k, '#b9c3e0', 3) + f'<text x="200" y="{200+90*k}" style="font:700 36px sans-serif;fill:#1f2440">{k+1}. {t}</text>' for k, t in enumerate(('elbow', 'own tumbler', 'wash after nose', 'no hugs'))) + '</g>')
U = 'sci.microorganisms.parasites.L3'
put(U, 'story.2', rect(0, 0, 800, 600, '#c9a77a', 0) + path('M90,110 L690,100 L710,520 L70,530Z', '#ffffff')
    + sc(el(0, 0, 38, 16, '#8a5a35') + ''.join(line([(dx, 8), (dx - 10, 32), (dx - 18, 44)]) + line([(dx, -8), (dx - 10, -32), (dx - 18, -44)]) for dx in (-18, 2, 22)) + el(-42, 0, 13, 11, '#6b4a2a'), 400, 230, 1.7, 10)
    + sc(rect(0, 0, 400, 54, '#2a8fd0', 10) + ''.join(rect(10 + k * 10, 54, 5, 44, '#2a8fd0', 2) for k in range(38)), 200, 380, 1, 0) + T(400, 580, 'one tiny louse, and a fine-toothed comb', 's'))

# ---------- mind, motion, infinity ----------
put('sci.mind.thinking-and-memory.L3', 'story.3', rect(0, 0, 800, 600, '#e8eaee', 0) + rect(40, 20, 720, 580, '#f4f6f8', 24) + rect(690, 200, 22, 200, '#c9ced8', 10)
    + rect(220, 70, 340, 470, '#ffffff', 4, 'transform="rotate(-2 390 300)"') + '<g transform="rotate(-2 390 300)">' + rect(220, 70, 340, 70, '#4aa3df', 4) + '<text x="390" y="118" text-anchor="middle" style="font:700 34px sans-serif;fill:#fff">Minutes</text>'
    + ''.join(thin(250, 190 + 60 * k, 530, 190 + 60 * k, '#b9c3e0', 2) + f'<text x="270" y="{178+60*k}" style="font:600 30px sans-serif;fill:#1f2440">Day {k+1}</text><text x="520" y="{178+60*k}" text-anchor="end" style="font:700 34px sans-serif;fill:#e8593b">{n}</text>' for k, n in enumerate((12, 10, 9, 7, 6))) + '</g>'
    + circ(250, 80, 20, '#e8593b') + circ(540, 80, 20, '#4aa3df'))
put('sci.motion.spinning.L3', 'story.3', rect(0, 0, 800, 600, '#f3e3c3', 0) + rect(0, 470, 800, 130, '#c9a77a', 0) + thin(0, 470, 800, 470, INK, 4) + el(400, 480, 130, 14, '#a9894a').replace('class="o"', 'opacity=".3"')
    + '<ellipse cx="400" cy="130" rx="100" ry="26" fill="none" stroke="#e8593b" stroke-width="6" stroke-dasharray="3 14" stroke-linecap="round"/>' + '<path d="M312,120 L300,100 L330,104Z" fill="#e8593b"/>'
    + sc(path('M-70,-150 Q-100,-60 -20,40 L0,80 L20,40 Q100,-60 70,-150Z', '#e8593b') + rect(-72, -172, 144, 30, '#f6c744', 6) + path('M-84,-110 Q0,-80 84,-110', 'none', 8, '#f6c744') + path('M-60,-60 Q0,-30 60,-60', 'none', 8, '#4aa3df') + rect(-8, -240, 16, 70, '#7a5230', 4) + poly([(-5, 76), (5, 76), (0, 92)], INK), 400, 470, 1, 8)
    + T(620, 120, 'its head', 's') + T(620, 148, 'circles slowly', 's'))
put('sci.motion.swings-and-pendulums.L3', 'story.0', rect(0, 0, 800, 600, '#d8ecf6', 0) + rect(0, 440, 800, 160, '#c9b17a', 0) + thin(0, 440, 800, 440, INK, 4)
    + rect(60, 220, 340, 220, '#fff6e0', 4) + poly([(30, 220), (140, 120), (320, 120), (430, 220)], '#c9604a') + rect(190, 290, 70, 150, '#7a5230', 4) + rect(100, 260, 50, 50, '#bfe3f5', 3) + rect(300, 260, 50, 50, '#bfe3f5', 3)
    + el(225, 510, 150, 48, '#e8593b') + el(225, 510, 118, 36, '#f6c744') + el(225, 510, 86, 25, '#fff6e0') + el(225, 510, 54, 15, '#e8593b') + el(225, 510, 24, 7, '#f28c28')
    + rect(612, 240, 50, 200, '#7a5230', 6) + circ(637, 180, 100, '#5fae4a') + circ(550, 230, 70, '#4d9a3e') + circ(724, 230, 70, '#4d9a3e') + path('M520,215 L760,215', 'none', 16, '#7a5230')
    + thin(560, 222, 560, 400, '#8a5a35', 5) + thin(640, 222, 640, 400, '#8a5a35', 5) + rect(540, 400, 120, 16, '#c9a066', 4) + T(225, 590, 'pookalam of flowers', 's') + T(600, 480, 'wooden swing', 's'))
put('sci.nothing-and-forever.infinity.L3', 'term.8', rect(0, 0, 800, 600, '#fff6e0', 0) + rect(-20, 220, 840, 150, '#ffffff', 4)
    + '<text x="30" y="330" style="font:800 110px sans-serif;fill:#e8593b">1</text>' + ''.join(f'<text x="{110+66*k}" y="330" style="font:800 110px sans-serif;fill:#1f2440">0</text>' for k in range(11))
    + ''.join(dot(x, 345, 0) for x in ()) + T(400, 440, 'and the zeros go on and on', 's') + T(400, 150, 'a 1 followed by a very long row of zeros', 's') + arrow(560, 520, 750, 520))
U = 'sci.nothing-and-forever.infinity.L3'
put(U, 'flow.old1', rect(40, 60, 190, 300, '#d9efff', 8) + rect(54, 74, 162, 272, '#bfe3f5', 4) + poly_o([(70, 90), (130, 90), (70, 190)], '#ffffff', .6) + lab(135, 400, 'wall mirror')
    + circ(380, 160, 80, '#6b4a2a') + circ(380, 160, 66, '#bfe3f5') + poly_o([(330, 120), (380, 100), (330, 170)], '#ffffff', .6) + rect(368, 238, 24, 100, '#6b4a2a', 8) + lab(380, 380, 'small hand mirror')
    + paper(560, 70, 190, 250, 4) + lab(655, 360, 'paper') + pencil(480, 460, 240, 0) + lab(600, 510, 'pencil')
    + circ(150, 500, 36, '#ffe08a') + ''.join(thin(150 + 50 * math.cos(math.radians(a)), 500 + 50 * math.sin(math.radians(a)), 150 + 66 * math.cos(math.radians(a)), 500 + 66 * math.sin(math.radians(a)), '#f6c744', 5) for a in range(0, 360, 45)) + lab(150, 590, 'a well-lit room'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
