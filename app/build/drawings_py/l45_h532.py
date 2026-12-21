"""Code-drawn diagrams for Science L3/L4 picture slots (perception and reality, air, insects, body, animals).
python3 app/build/drawings_py/l45_h532.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
WATER = '#8ccfee'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def sine(x0, y0, L, amp, wl, ph=0, step=4):
    return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wl) + ph)) for i in range(0, int(L) + 1, step)]
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def spoon(x1, y1, x2, y2, bowl=True):
    a = math.degrees(math.atan2(y2 - y1, x2 - x1))
    b = thin(x1, y1, x2, y2, INK, 16) + thin(x1, y1, x2, y2, '#dfe3ea', 9)
    if bowl: b += el(x2 + math.cos(math.radians(a)) * 22, y2 + math.sin(math.radians(a)) * 22, 30, 18, '#dfe3ea', a)
    return b
def eye(x, y, s=1, flip=1):
    return g(el(0, 0, 36, 24, '#fff') + circ(8 * flip, 0, 12, '#5a3a22') + dot(10 * flip, 0, 6), x, y, s)
def arrow2(x1, y1, x2, y2, col=INK, w=3):
    return thin(x1, y1, x2, y2, col, w) + ''.join(
        thin(xe, ye, xe - 14 * math.cos(math.atan2(ye - ys, xe - xs) + d), ye - 14 * math.sin(math.atan2(ye - ys, xe - xs) + d), col, w)
        for xs, ys, xe, ye in ((x1, y1, x2, y2), (x2, y2, x1, y1)) for d in (.45, -.45))

U = 'sci.what-is-real.perception-and-reality.L4'

# term.0 spoon bent in water
def tumbler(x, y, w, h, water=None):
    b = path(f'M{x},{y} L{x+w},{y} L{x+w-22},{y+h} L{x+22},{y+h}Z', '#e9f6fc')
    if water: b += path(f'M{x+(water-y)*22/h:.0f},{water} L{x+w-(water-y)*22/h:.0f},{water} L{x+w-22},{y+h} L{x+22},{y+h}Z', WATER)
    return b
b = tumbler(300, 170, 200, 330, 290)
b += spoon(450, 90, 412, 290, False) + spoon(412, 290, 360, 450)
b += tumbler(300, 170, 200, 330, None).replace('fill="#e9f6fc"', 'fill="none"')
b += eye(100, 300, 1.3) + thin(145, 300, 290, 290, '#888', 2)
b += T(400, 560, 'appearance', 't')
put(U, 'term.0', b)

# term.1 straight spoon lifted out
b = tumbler(480, 250, 200, 280, 400)
b += spoon(230, 80, 230, 400)
b += ''.join(f'<path class="o" d="M0,-14 C9,-2 11,4 11,8 A11,11 0 0 1 -11,8 C-11,4 -9,-2 0,-14Z" fill="{BLUE}" transform="translate({x} {y})"/>' for x, y in ((200, 470), (262, 500), (230, 545)))
b += tumbler(480, 250, 200, 280, 400).replace('fill="#e9f6fc"', 'fill="none"')
b += T(400, 580, 'how it really is', 't')
put(U, 'term.1', b)

# term.4 mirage
b = '<rect width="800" height="250" fill="#bfe3f5"/>'
b += thin(0, 250, 800, 250, INK, 3) + '<rect y="250" width="800" height="350" fill="#e8d6a4"/>'
b += '<polygon class="o" points="330,250 470,250 800,600 0,600" fill="#8b8f9a"/>'
b += thin(400, 255, 400, 300, '#fff6e0', 6) + thin(400, 360, 400, 420, '#fff6e0', 8) + thin(400, 490, 400, 570, '#fff6e0', 10)
b += el(400, 282, 85, 18, '#5aa9e6')
for i, y in enumerate((232, 214, 198)): b += wl(sine(230, y, 340, 5, 60, i), '#e9a23b', 3)
for x, y in ((90, 520), (200, 560), (60, 440), (700, 500), (650, 570), (740, 430)): b += el(x, y, 20, 9, '#c4a468')
b += T(580, 320, 'mirage', 't') + arrow(540, 308, 492, 290)
b += T(130, 600 - 14, 'dry dust', 's')
put(U, 'term.4', b)

# term.5 torch ball shadow
b = rect(560, 80, 30, 440, '#f1ece0', 4)
b += poly([(180, 295), (560, 140), (560, 450), (180, 325)], '#fde9a0').replace('class="o"', 'class="o" opacity=".55" stroke-width="0"')
b += poly([(425, 295 - 24), (560, 175), (560, 415), (425, 295 + 24)], '#3b3f55').replace('class="o"', 'class="o" opacity=".6"')
b += thin(560, 175, 560, 415, '#3b3f55', 12)
b += circ(370, 295, 55, '#e8593b')
b += rect(80, 270, 100, 52, '#4aa3df', 10) + poly([(180, 280), (210, 262), (210, 330), (180, 312)], '#c9ced8')
b += T(575, 560, 'shadow', 't') + T(370, 400, 'ball', 's') + T(130, 380, 'torch', 's')
put(U, 'term.5', b)

# term.11 spectrum band
cols = [('#9ec5e8', 'radio'), ('#c9d8a0', 'microwaves'), ('#f2b27a', 'infrared'), None, ('#b79adf', 'ultraviolet'), ('#9aa3b5', 'X-rays')]
xs = [20, 150, 280, 410, 500, 610, 780]
wls = [90, 50, 28, 14, 9, 5]
b = ''
for i, (x0, x1) in enumerate(zip(xs, xs[1:])):
    w = x1 - x0
    if i == 3:
        for k, c in enumerate(('#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#6a4fc4')):
            b += f'<rect x="{x0 + k * w / 6:.0f}" y="190" width="{w/6+1:.0f}" height="150" fill="{c}"/>'
        b += f'<rect class="o n" x="{x0}" y="190" width="{w}" height="150"/>'
        b += wl(sine(x0 + 4, 265, w - 8, 40, 20, 0, 2), INK, 4)
        b += T(x0 + w / 2, 442, 'visible light', 's')
    else:
        f, lab = cols[i]
        b += rect(x0, 190, w, 150, f, 0) + wl(sine(x0 + 4, 265, w - 8, 40, wls[i] * (1.0 if i != 5 else 1), 0, 2), INK, 4)
        b += T(x0 + w / 2, 372 + (i % 2) * 70, lab, 's')
b += T(400, 100, 'longer waves', 's').replace('x="400"', 'x="130"') + T(670, 100, 'shorter waves', 's')
b += arrow(240, 120, 560, 120)
put(U, 'term.11', b)

# term.12 remote and TV
b = rect(470, 190, 290, 190, '#3b3f55', 14) + rect(490, 208, 250, 154, '#bfe3f5', 6) + rect(580, 380, 70, 20, '#8f8f98', 4) + rect(540, 398, 150, 16, '#8f8f98', 6)
b += circ(560, 280, 24, '#fff6e0') + poly([(552, 268), (552, 292), (574, 280)], '#e8593b')
b += g(rect(-22, -70, 44, 140, '#3b3f55', 12) + circ(0, -40, 9, RED) + circ(-9, -10, 8, '#c9ced8') + circ(9, -10, 8, '#c9ced8') + circ(-9, 16, 8, '#c9ced8') + circ(9, 16, 8, '#c9ced8') + circ(0, 42, 8, '#c9ced8'), 130, 300, 1, 90)
for r in (60, 130, 200, 270, 340):
    b += f'<path d="M{190+r*.8:.0f},{300-r*.3:.0f} Q{190+r*.9:.0f},300 {190+r*.8:.0f},{300+r*.3:.0f}" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="7 8" stroke-linecap="round"/>'
b += T(330, 215, 'infrared', 't') + T(130, 420, 'remote', 's') + T(615, 450, 'television', 's')
put(U, 'term.12', b)

# term.13 flower two ways
def flower(cx, cy, pet, base, ring=None, glow=None):
    b = ''
    if glow: b += circ(cx, cy, 125, glow).replace('class="o"', 'class="o" opacity=".5" stroke-width="0"')
    for k in range(8):
        b += el(cx + math.cos(k * math.pi / 4) * 62, cy + math.sin(k * math.pi / 4) * 62, 44, 22, pet, k * 45)
    if ring: b += circ(cx, cy, 52, ring).replace('class="o"', 'class="o" stroke-width="0"')
    return b + circ(cx, cy, 28, base)
b = flower(200, 270, YEL, '#8b5a2b') + flower(600, 270, '#e3d3f5', '#f4ecff', None, '#e6d6fa')
b = b.replace('</svg>', '')
b = flower(200, 270, YEL, '#8b5a2b') + flower(600, 270, '#f0e6fb', '#3b2a6b', '#3b2a6b', '#e3d3f8')
b += thin(400, 120, 400, 480, INK, 3).replace('stroke-width="3"', 'stroke-width="3" stroke-dasharray="6 8"')
b += T(200, 470, 'to our eyes', 't') + T(600, 470, 'to a bee in', 't') + T(600, 505, 'ultraviolet', 't')
put(U, 'term.13', b)

# term.15 plucked string
b = rect(60, 200, 40, 200, BROWN, 6) + rect(700, 200, 40, 200, BROWN, 6)
for k, op in ((1, .25), (.66, .4), (.33, .6)):
    pts = [(100 + i, 300 + 50 * k * math.sin(math.pi * i / 600)) for i in range(0, 601, 20)]
    b += wl(pts, '#c9a227', 4).replace('/>', f' opacity="{op}"/>')
    pts = [(100 + i, 300 - 50 * k * math.sin(math.pi * i / 600)) for i in range(0, 601, 20)]
    b += wl(pts, '#c9a227', 4).replace('/>', f' opacity="{op}"/>')
b += thin(100, 300, 700, 300, '#c9a227', 4)
for r, y in ((70, 400), (110, 420)):
    b += f'<path d="M280,{y} Q400,{y+r*.4:.0f} 520,{y}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>'
    b += f'<path d="M280,{600-y} Q400,{600-y-r*.4:.0f} 520,{600-y}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>'
b += T(400, 120, 'vibration', 't') + arrow2(400, 262, 400, 338)
put(U, 'term.15', b)

# term.16 pitch
b = wl(sine(60, 160, 560, 55, 40), RED, 6) + T(700, 170, 'high pitch', 's', 'middle').replace('x="700"', 'x="710"')
b += wl(sine(60, 400, 560, 55, 280), BLUE, 6) + T(710, 410, 'low pitch', 's')
put(U, 'term.16', b)

# term.18 wavelength
b = wl(sine(100, 170, 600, 60, 240, -math.pi / 2), RED, 7) + wl(sine(100, 430, 600, 60, 80, -math.pi / 2), BLUE, 7)
# crest to crest: crests at x = 100 + k*wavelength
b += arrow2(100, 90, 340, 90, INK, 4) + T(220, 78, 'wavelength', 's')
b += arrow2(100, 350, 180, 350, INK, 4) + T(140, 338, 'wavelength', 's')
b += thin(100, 100, 100, 112, INK, 3) + thin(340, 100, 340, 112, INK, 3)
b += T(740, 180, 'red', 't') + T(740, 440, 'blue', 't')
put(U, 'term.18', b)

# term.19 tomato
b = circ(100, 100, 38, YEL) + ''.join(thin(100 + math.cos(a) * 52, 100 + math.sin(a) * 52, 100 + math.cos(a) * 72, 100 + math.sin(a) * 72, '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)])
b += thin(150, 130, 290, 258, '#f2a516', 5)
b += circ(330, 320, 70, '#d8352a') + path('M300,255 Q330,285 360,255 Q345,270 330,250 Q315,270 300,255Z', '#4f9a3a')
b += thin(405, 310, 610, 290, RED, 4) + thin(405, 340, 610, 305, RED, 4)
b += eye(650, 300, 1.4, -1) + T(330, 440, 'red', 't') + T(520, 380, 'red light', 's')
put(U, 'term.19', b)

# term.21 thermometer in warm water
b = path('M250,300 L550,300 L520,520 L280,520Z', '#e9f6fc')
b += path('M257,350 L543,350 L520,520 L280,520Z', '#f5b28a')
for k in range(2): b += f'<path d="M{300+k*200},280 q-14,-24 0,-48 q14,-24 0,-48" fill="none" stroke="#9a9aa6" stroke-width="5" stroke-linecap="round"/>'
b += rect(380, 100, 40, 380, '#fffdf5', 20) + circ(400, 500, 38, RED).replace('<circle', '<circle') + rect(392, 220, 16, 280, RED, 8, 'style="stroke-width:0"')
for i in range(8): b += thin(420, 140 + i * 40, 438 if i % 2 else 450, 140 + i * 40, INK, 3)
b += path('M250,300 L550,300 L520,520 L280,520Z', 'none') + path('M250,300 L550,300', 'none', 6)
b += T(400, 570, 'instrument: thermometer', 't')
put(U, 'term.21', b)

# term.25 nucleus in electron cloud
b = ''.join(circ(400, 290, r, '#9ec5e8').replace('class="o"', f'class="o" opacity="{0.12+0.05*i:.2f}" stroke-width="0"') for i, r in enumerate((230, 200, 170, 140, 110, 80, 50)))
b += circ(400, 290, 7, '#2a2e45') + arrow(520, 400, 410, 300)
b += T(570, 430, 'nucleus', 't') + T(400, 565, 'cloud where electrons are found', 's')
put(U, 'term.25', b)

# term.27 electrons repel
b = ''.join(circ(x, 300, 60, '#4aa3df') + thin(x - 28, 300, x + 28, 300, '#fff', 12) for x in (230, 570))
b += arrow(150, 300, 70, 300) + arrow(650, 300, 730, 300) + T(400, 150, 'electrons push apart', 't')
put(U, 'term.27', b)

# term.28 solid and liquid
b = ground(430, '#d9c9a3')
b += rect(120, 120, 220, 320, '#b8c0cf', 8) + thin(230, 120, 230, 440, INK, 4) + circ(205, 290, 7, INK) + circ(255, 290, 7, INK)
b += rect(135, 135, 80, 140, '#c9d0dd', 4).replace('class="o"', 'class="o" stroke-width="2"') + rect(245, 135, 80, 140, '#c9d0dd', 4).replace('class="o"', 'class="o" stroke-width="2"')
b += el(560, 500, 150, 40, WATER)
b += T(230, 520, 'solid', 't') + T(560, 570, 'liquid', 't')
put(U, 'term.28', b)

# term.39 smoke detector
b = rect(-10, 0, 820, 130, '#e9e2d0', 0) + circ(400, 190, 62, '#f4f4f4') + circ(400, 190, 44, '#e5e5ea').replace('class="o"', 'class="o" stroke-width="2"') + circ(400, 190, 9, RED)
b += path('M340,130 L460,130 L450,150 L350,150Z', '#c9ced8')
b += f'<path d="M420,520 C380,460 470,430 410,370 C360,320 440,290 400,250" fill="none" stroke="#9a9aa6" stroke-width="14" stroke-linecap="round" opacity=".6"/>'
b += T(620, 200, 'detector', 't') + arrow(555, 192, 470, 190)
put(U, 'term.39', b)

# term.41 gravity
b = ground(480, '#b9b3a6') + rect(100, 150, 340, 30, '#a9794a', 4) + rect(130, 180, 24, 300, '#8b5a2b', 4) + rect(380, 180, 24, 300, '#8b5a2b', 4)
b += g(spoon(0, 0, 70, 0), 470, 240, 1.4, 75)
b += dashed([(500, 230), (500, 440)], INK, 3)
b += arrow(640, 220, 640, 410) + T(700, 320, 'gravity', 't').replace('x="700"', 'x="710"')
put(U, 'term.41', b)

# term.43 water molecule
b = circ(400, 260, 95, '#e8593b') + circ(305, 370, 55, '#fff') + circ(495, 370, 55, '#fff')
b += T(400, 275, 'O', 't').replace('class="t"', 'class="t" style="font-size:48px"') + T(305, 388, 'H', 't') + T(495, 388, 'H', 't')
b += T(400, 540, 'one water molecule', 't') + T(130, 270, 'oxygen', 's') + T(565, 388, 'hydrogen', 's', 'start')
put(U, 'term.43', b)

# term.9 eye cut open
def tree(x, y, s=1, rot=0):
    return g(rect(-8, -10, 16, 60, '#8b5a2b', 3) + circ(0, -40, 36, '#5fae4a') + circ(-22, -20, 24, '#5fae4a') + circ(22, -20, 24, '#5fae4a'), x, y, s, rot)
b = circ(480, 300, 170, '#fffdf5') + path('M330,215 Q290,300 330,385', '#e9f6fc')
b += el(345, 300, 20, 62, '#ffe9a6')
b += path('M626,225 A170,170 0 0 1 626,375', 'none', 12, RED)
b += tree(70, 300, .8)
b += thin(110, 239, 345, 300, '#e08a1e', 3) + thin(345, 300, 612, 359, '#e08a1e', 3) + thin(110, 340, 345, 300, '#e08a1e', 3) + thin(345, 300, 612, 261, '#e08a1e', 3)
b += tree(612, 300, .78, 180)
b += T(710, 330, 'retina', 't') + arrow(690, 310, 640, 300) + T(400, 540, 'picture on the back wall is upside down', 's')
put(U, 'term.9', b)

# term.22 microscope and pond water
b = rect(240, 505, 230, 30, '#3b3f55', 8) + path('M425,505 C540,490 540,260 385,210', 'none', 26, INK).replace('class="o"', 'class="o n"') + f'<path d="M425,505 C540,490 540,260 385,210" fill="none" stroke="#4a5fa0" stroke-width="16" stroke-linecap="round"/>'
b += rect(320, 150, 60, 190, '#4a5fa0', 8) + rect(332, 110, 36, 44, '#3b3f55', 6) + rect(338, 330, 24, 40, '#3b3f55', 4)
b += rect(260, 400, 180, 20, '#8f8f98', 4) + rect(300, 388, 100, 13, '#e9f6fc', 2) + circ(350, 394, 6, GREEN)
b += circ(600, 300, 150, '#d3efe6')
b += thin(355, 394, 478, 175, INK, 3).replace('stroke-width="3"', 'stroke-width="3" stroke-dasharray="8 7"') + thin(355, 394, 478, 425, INK, 3).replace('stroke-width="3"', 'stroke-width="3" stroke-dasharray="8 7"')
b += circ(600, 300, 150, '#d3efe6')
b += path('M540,260 q30,-30 55,0 q25,25 -10,45 q-45,10 -45,-45Z', '#c9a6e8')
b += el(650, 360, 42, 16, '#f2c14e', -25) + ''.join(dot(650 + k * 12, 360 - k * 6 + 2, 3, INK) for k in range(-2, 3))
b += el(620, 235, 30, 11, '#7ab648', 20) + thin(590, 245, 560, 262, '#7ab648', 4)
b += circ(560, 360, 14, '#e8a0b4') + circ(700, 270, 10, '#7ab648') + circ(570, 330, 6, '#7ab648')
b += T(330, 575, 'microscope', 't') + T(600, 500, 'a drop of pond water', 's')
put(U, 'term.22', b)

# term.23 telescope and the Moon
b = '<rect width="800" height="600" fill="#1f2a55"/>' + stars(60) + ground(500, '#3a4a38')
b += ''.join(thin(x1, 440, x2, 560, '#6b4a3a', 10) for x1, x2 in ((220, 140), (220, 220), (220, 300)))
b += g(rect(-120, -28, 260, 56, '#e8e2d0', 10) + rect(120, -22, 40, 44, '#4a5fa0', 6) + rect(-140, -16, 22, 32, '#4a5fa0', 4), 220, 440, 1, -38)
b += circ(600, 270, 140, '#0e1535')
b += thin(330, 290, 470, 180, '#fff6e0', 2).replace('stroke-width="2"', 'stroke-width="2" stroke-dasharray="7 7"') + thin(330, 370, 470, 380, '#fff6e0', 2).replace('stroke-width="2"', 'stroke-width="2" stroke-dasharray="7 7"')
b += circ(600, 270, 140, '#0e1535').replace('class="o"', 'class="o" stroke="#fff6e0"') + circ(600, 270, 105, '#d6d3c8')
for x, y, r in ((560, 230, 26), (640, 300, 20), (590, 320, 12), (650, 230, 10), (555, 300, 8)): b += circ(x, y, r, '#b3b0a6').replace('class="o"', 'class="o" stroke-width="2.5"')
b += T(220, 590, 'telescope', 't').replace('y="590"', 'y="585"') + T(600, 460, 'the Moon, close up', 's').replace('fill', 'fill')
put(U, 'term.23', b)

# term.38 dots through two slits
rnd = random.Random(5)
b = rect(335, 40, 24, 190, '#8f8f98', 0) + rect(335, 270, 24, 60, '#8f8f98', 0) + rect(335, 370, 24, 190, '#8f8f98', 0)
b += rect(540, 40, 26, 520, '#e9e2d0', 0)
b += circ(70, 300, 16, YEL) + thin(90, 300, 120, 300, '#f2a516', 4)
for i in range(14): b += dot(150 + i * 12, 300 + rnd.uniform(-6, 6), 4, '#e8593b')
for i in range(10):
    for y0 in (250, 350): b += dot(380 + i * 15, y0 + (i * 8 if y0 == 250 else -i * 8) * rnd.uniform(-.7, .7) , 4, '#e8593b')
for i in range(260):
    y = rnd.uniform(70, 530)
    if rnd.random() < (math.cos((y - 300) / 38) ** 2) * (1 if abs(y - 300) < 230 else .4): b += dot(rnd.uniform(522, 538), y, 4, '#e8593b')
b += rect(650, 140, 130, 320, '#fffdf5', 4)
for k in range(-3, 4):
    w = 10 * (1 if k % 1 == 0 else 1)
    b += f'<rect x="{715 + k * 15 - 5}" y="140" width="10" height="320" fill="{INK}" opacity="{0.9 - abs(k) * .2:.2f}"/>'
b += rect(650, 140, 130, 320, 'none', 4) + arrow(570, 300, 640, 300) + T(715, 500, 'on the wall', 's')
b += T(240, 70, 'one dot at a time', 's') + T(400, 590, 'bands from dots', 't').replace('x="400"', 'x="400"')
put(U, 'term.38', b)

# air term.14 lotus stem
A = 'sci.air.air-around-us.L3'
b = circ(230, 270, 150, '#e6f2c8')
import itertools
for k in range(8): b += circ(230 + math.cos(k * math.pi / 4) * 95, 270 + math.sin(k * math.pi / 4) * 95, 30, '#fffdf5')
for dx, dy in ((0, -28), (24, 14), (-24, 14)): b += circ(230 + dx, 270 + dy, 13, '#fffdf5')
b += rect(440, 290, 350, 170, WATER, 0).replace('class="o"', 'class="o" stroke-width="3"') + rect(440, 440, 350, 150, '#8b5a2b', 0).replace('class="o"', 'class="o" stroke-width="3"')
b += rect(603, 100, 24, 400, '#9bc86a', 6) + el(615, 90, 90, 22, '#5fae4a')
b += ''.join(f'<line x1="{x}" y1="140" x2="{x}" y2="470" stroke="#fffdf5" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round"/>' for x in (609, 621))
b += arrow(660, 150, 660, 250) + T(715, 205, 'air', 's') + T(695, 330, 'water', 's') + T(695, 520, 'mud', 's')
b += T(230, 480, 'air canals', 't') + arrow(235, 455, 235, 402)
put(A, 'term.14', b)

# ---------- Insects L3 ----------
I = 'sci.animals.insects.L3'
from insects_l3 import caterpillar, leaf
# term.15 larva two ways
b = rect(30, 120, 365, 380, '#f2f7e4', 14) + rect(405, 120, 365, 380, '#f7ecd9', 14)
b += leaf(200, 300, 130, 60, -8, '#5fae4a') + g(caterpillar(0, 0, 1, '#eef2e0', '#c9b88a'), 190, 255, 1)
b += circ(590, 330, 100, '#d9a441') + path('M560,240 Q570,215 600,225', 'none', 5, '#4f9a3a') + circ(570, 360, 28, '#7a5a2a').replace('class="o"', 'class="o" stroke-width="2"') + circ(640, 310, 22, '#7a5a2a').replace('class="o"', 'class="o" stroke-width="2"')
b += ''.join(el(x, y, 28, 11, '#f4eed6', r) + dot(x + 22 * math.cos(math.radians(r)), y + 22 * math.sin(math.radians(r)), 3) for x, y, r in ((570, 340, -20), (620, 380, 15)))
b += T(212, 440, 'larva', 't') + T(587, 470, 'larva', 't') + T(212, 160, 'silkworm', 's') + T(587, 160, 'fly maggot', 's')
put(I, 'term.15', b)

# term.31 silk
b = rect(40, 220, 200, 200, '#e8593b', 6) + ''.join(thin(40, y, 240, y, '#f6c744', 6) for y in (240, 400)) + ''.join(thin(40 + k * 28, 280, 40 + k * 28 + 14, 360, '#f6c744', 4) for k in range(7))
b += el(400, 320, 60, 85, '#fffdf5', 10) + ''.join(f'<path d="M345,{y} Q400,{y+16} 455,{y-6}" fill="none" stroke="{INK}" stroke-width="2" opacity=".4"/>' for y in (270, 310, 350, 390))
b += f'<path d="M380,245 C420,150 540,200 580,300" fill="none" stroke="#f6c744" stroke-width="5"/>'
b += circ(620, 330, 70, '#f6c744') + circ(620, 330, 22, '#fff6e0') + circ(620, 330, 70, 'none')
for r in (35, 50, 62): b += f'<circle cx="620" cy="330" r="{r}" fill="none" stroke="#c9a227" stroke-width="2"/>'
b += T(140, 470, 'woven silk', 's') + T(400, 470, 'cocoon', 's') + T(620, 470, 'thread', 's') + T(400, 90, 'silk', 't')
b += arrow(260, 320, 320, 320) + arrow(500, 320, 540, 320)
put(I, 'term.31', b)


# ---------- flat-lay objects ----------
TABLE = '#f3e3c3'
def pencil(x, y, ln=170, rot=0, col='#e8b52a', tip='#e8593b'):
    return g(rect(0, -9, ln, 18, col, 3) + poly([(ln, -9), (ln + 28, 0), (ln, 9)], '#f2d3a0') + poly([(ln + 19, -3), (ln + 28, 0), (ln + 19, 3)], INK) + rect(-8, -9, 14, 18, tip, 3), x, y, 1, rot)
def coin(x, y, r=34): return circ(x, y, r, '#d6d9de') + circ(x, y, r - 8, 'none').replace('class="o"', 'class="o" stroke-width="2"') + T(x, y + 8, '1', 's').replace('class="s"', 'class="s" style="font-size:22px;stroke:none"')
def cap(x, y, col): return circ(x, y, 32, col) + circ(x, y, 22, 'none').replace('class="o"', 'class="o" stroke-width="2.5"')
def paper(x, y, w, h, grid=0):
    b = rect(x, y, w, h, '#ffffff', 3)
    if grid:
        for k in range(1, int(w // grid)): b += thin(x + k * grid, y + 2, x + k * grid, y + h - 2, '#9ec5e8', 1.5)
        for k in range(1, int(h // grid)): b += thin(x + 2, y + k * grid, x + w - 2, y + k * grid, '#9ec5e8', 1.5)
    return b
def scissors(x, y, rot=0):
    return g(poly([(0, 0), (140, -14), (140, -4)], '#c9ced8') + poly([(0, 0), (140, 14), (140, 4)], '#aeb4c2') + circ(-34, -24, 22, '#e8593b').replace('fill="#e8593b"', 'fill="none" style="stroke:#e8593b;stroke-width:10"') + circ(-34, 24, 22, '#e8593b').replace('fill="#e8593b"', 'fill="none" style="stroke:#e8593b;stroke-width:10"') + thin(-14, -16, 8, -2, INK, 5) + thin(-14, 16, 8, 2, INK, 5) + circ(10, 0, 5, INK), x, y, 1, rot)
def tape(x, y): return circ(x, y, 46, '#f6e7a8') + circ(x, y, 22, TABLE)
def lens_(x, y): return circ(x, y, 50, '#dff2fb') + thin(x + 36, y + 36, x + 100, y + 100, '#6b4a3a', 14)
def lab(x, y, s): return T(x, y, s, 's')
def flat(uid, key, body): put(uid, key, body, TABLE)

b = rect(60, 80, 230, 230, '#e6d0a0', 4) + lab(175, 345, 'stiff card, 10 cm square')
b += cap(400, 130, '#e8593b') + cap(480, 130, '#4aa3df') + cap(400, 215, '#7ab648') + cap(480, 215, '#f6c744') + lab(440, 290, 'bottle caps')
b += coin(630, 130) + coin(700, 215) + lab(665, 290, 'two Re 1 coins')
b += paper(70, 390, 220, 150) + pencil(330, 480, 190, -10) + lab(180, 575, 'paper'.replace('paper', 'paper and pencil')).replace('x="180"', 'x="300"')
flat(I, 'flow.e2', b)

b = paper(50, 60, 340, 400, 34) + lab(220, 500, 'squared paper')
b += ''.join(pencil(460, 90 + k * 52, 220, 0, c, c) for k, c in enumerate(('#e8593b', '#4aa3df', '#7ab648', '#f6c744'))) + lab(580, 330, 'coloured pencils')
b += rect(440, 380, 310, 56, '#f2d27a', 4) + ''.join(thin(460 + k * 30, 380, 460 + k * 30, 398 if k % 2 else 408, INK, 3) for k in range(10)) + lab(595, 475, 'ruler')
b += rect(440, 510, 120, 70, '#ffffff', 3) + circ(480, 540, 14, YEL) + poly([(510, 570), (530, 530), (550, 570)], '#e8593b') + lab(660, 555, 'a simple picture')
flat(I, 'flow.a2', b)

b = rect(40, 70, 330, 330, '#d9a86a', 6) + rect(70, 100, 270, 150, '#fff6e0', 4) + T(205, 185, 'flat card', 's') + lab(205, 435, 'flattened cereal box')
b += scissors(560, 140, 20) + lab(600, 235, 'scissors') + tape(520, 360) + lab(520, 440, 'sticky tape')
b += path('M400,500 C470,480 540,540 610,500 C680,470 730,520 760,500 L760,555 C730,575 680,525 610,560 C540,595 470,535 400,555Z', '#7bbf4e') + lab(580, 590, 'strip of cloth')
flat(I, 'flow.a3', b)

b = rect(70, 380, 150, 140, '#c4673a', 6) + path('M95,380 C85,300 120,260 145,250 C170,260 205,300 195,380Z', '#5fae4a') + circ(115, 320, 22, '#5fae4a') + circ(175, 300, 24, '#5fae4a') + circ(145, 270, 24, '#7ab648') + circ(150, 330, 14, YEL)
b += lab(145, 560, 'one plant')
b += rect(300, 90, 220, 280, '#6a8fd6', 8) + rect(318, 90, 202, 280, '#ffffff', 4) + ''.join(thin(335, 130 + k * 32, 500, 130 + k * 32, '#9ec5e8', 2) for k in range(7)) + pencil(540, 110, 200, 80, '#e8b52a', '#e8593b')
b += lab(410, 410, 'notebook and pencil')
b += circ(630, 150, 64, '#fff') + thin(630, 150, 630, 110, INK, 5) + thin(630, 150, 660, 165, INK, 5) + lab(630, 250, 'clock')
b += lens_(580, 400) + lab(640, 560, 'magnifying glass')
flat(I, 'flow.p1', b)

# basic needs: three places, three kinds of clothes
B = 'sci.basic-needs.basic-needs.L3'
b = rect(60, 60, 680, 190, '#fffdf5', 6) + thin(287, 60, 287, 250, INK, 3) + thin(513, 60, 513, 250, INK, 3)
b += T(173, 170, 'Jaipur', 't') + T(400, 170, 'Darjeeling', 't') + T(627, 170, 'Kochi', 't')
b += path('M90,330 L150,310 Q180,340 210,310 L270,330 L250,380 L225,370 L225,500 L135,500 L135,370 L110,380Z', '#4aa3df') + lab(180, 540, 'cotton shirt')
b += path('M330,330 L390,312 Q420,335 450,312 L510,330 L540,470 L505,480 L485,400 L485,500 L355,500 L355,400 L335,480 L300,470Z', '#c4673a') + ''.join(thin(355, y, 485, y, '#a24f28', 3) for y in (420, 450, 480)) + lab(420, 540, 'woollen sweater')
b += '<g transform="translate(-30 0)">' + path('M590,330 L650,310 Q690,350 730,310 L780,330 L790,480 L755,486 L745,420 L745,505 L615,505 L615,420 L605,486 L570,480Z', '#f6c744') + path('M650,310 Q690,370 730,310 Q690,295 650,310Z', '#e0a81f') + lab(680, 545, 'raincoat') + '</g>'
flat(B, 'flow.a5', b)

# animals around us: tally and measuring cylinder
b = rect(60, 60, 400, 480, '#ffffff', 6) + ''.join(thin(60, 120 + k * 52, 460, 120 + k * 52, '#9ec5e8', 2) for k in range(8))
for row, (n, y) in enumerate(((5, 150), (5, 250), (3, 350))):
    x0 = 100
    for k in range(n if n < 5 else 4): b += thin(x0 + k * 26, y - 32, x0 + k * 26, y + 28, INK, 6)
    if n == 5: b += thin(x0 - 14, y + 18, x0 + 4 * 26 + 8, y - 24, RED, 6)
    x0 = 250
    if row < 2:
        for k in range(4): b += thin(x0 + k * 26, y - 32, x0 + k * 26, y + 28, INK, 6)
        b += thin(x0 - 14, y + 18, x0 + 4 * 26 + 8, y - 24, RED, 6)
b += T(260, 585, 'tally: groups of five', 's')
b += g(el(0, 0, 60, 46, '#9a9aa6') + circ(48, -38, 28, '#9a9aa6') + poly([(74, -42), (98, -34), (74, -28)], '#f6c744') + dot(54, -44, 4) + el(-10, 6, 34, 20, '#7d7d88', 15), 620, 260, 1)
b += T(620, 360, 'pigeon', 's')
put('sci.animals.animals-around-us.L3', 'term.19', b)

b = path('M300,90 L300,500 Q300,530 330,530 L420,530 Q450,530 450,500 L450,90Z', '#eef8fc') + path('M300,305 L450,305 L450,500 Q450,530 420,530 L330,530 Q300,530 300,500Z', '#7fbfe6')
for k in range(11):
    y = 120 + k * 36
    b += thin(300, y, 330 if k % 2 == 0 else 318, y, INK, 3)
b += T(620, 260, 'how much is left', 's') + arrow(540, 275, 458, 303)
b += path('M580,430 L720,430 L700,520 L600,520Z', '#c9ced8') + el(650, 430, 70, 14, '#e6ebf2') + el(650, 430, 56, 8, WATER) + lab(650, 565, 'bird bowl')
put('sci.animals.animals-around-us.L3', 'term.21', b)


if __name__ == '__main__':
    dst = sys.argv[1]
    os.makedirs(dst, exist_ok=True)
    for k, v in out.items(): open(os.path.join(dst, k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')
