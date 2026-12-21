"""Code-drawn diagrams for Science units (Level 4): invertebrates, vertebrate senses, digestion, heart-blood-breath,
how babies grow, immune system, keeping balance, kidneys, messages in the body, organs inside.
python3 app/build/drawings_py/l45_h41.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, g, arrow, ant, caterpillar, leaf, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, PINK, BROWN = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#a9794a'
INV, VER, DIG, HBB, BAB, IMM, BAL, KID, MSG, ORG4 = ('sci.animals.invertebrates.L4', 'sci.animals.vertebrate-groups.L4', 'sci.body.digestion.L4',
    'sci.body.heart-blood-breath.L4', 'sci.body.how-babies-grow.L4', 'sci.body.immune-system.L4',
    'sci.body.keeping-balance.L4', 'sci.body.kidneys-and-waste.L4', 'sci.body.messages-in-the-body.L4', 'sci.body.organs-inside.L4')
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
HEART = 'M0,40 C-70,-5 -60,-55 -25,-50 C-10,-48 0,-35 0,-30 C0,-35 10,-48 25,-50 C60,-55 70,-5 0,40Z'
def heart(x, y, s=1, f=RED): return g(path(HEART, f), x, y, s)
def flat(d, f): return f'<path d="{d}" fill="{f}"/>'
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def dots(pts, r, f): return ''.join(dot(x, y, r, f) for x, y in pts)
def scatter(n, x0, y0, x1, y1, seed=7):
    pts, s = [], seed
    for _ in range(n):
        s = (s * 1103515245 + 12345) % 2147483648; x = x0 + (s >> 8) % (x1 - x0)
        s = (s * 1103515245 + 12345) % 2147483648; y = y0 + (s >> 8) % (y1 - y0); pts.append((x, y))
    return pts
def glass(x, y, w, h, fill, level=.8):
    return (f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w-20},{y+h} L{x+20},{y+h}Z" fill="#eef7fb"/>'
            f'<path class="o" d="M{x+w*(1-level)*.12:.0f},{y+h*(1-level):.0f} L{x+w-w*(1-level)*.12:.0f},{y+h*(1-level):.0f} L{x+w-20},{y+h} L{x+20},{y+h}Z" fill="{fill}"/>')
def cell(x, y, r, f='#fbd3dd', nuc='#c46f8a'): return circ(x, y, r, f) + circ(x - r * .15, y - r * .1, r * .35, nuc)
def ycab(x, y, s=1, col='#7a4fc9', rot=0): return g(f'<path d="M0,22 L0,0 L-15,-20 M0,0 L15,-20" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>', x, y, s, rot)
def virus(x, y, r, spikes=14, col='#d86a8a', scol='#f6c744'):
    b = ''.join(thin(*pol(x, y, r, a), *pol(x, y, r + 22, a), scol, 6) + dot(*pol(x, y, r + 24, a), 7, scol) for a in range(0, 360, 360 // spikes))
    return b + circ(x, y, r, col)
def label(x, y, s, tx, ty, a='middle'): return thin(x, y, tx, ty, INK, 2) + T(tx, ty + (24 if ty >= y else -8), s, 's', a)
def graph(x0, y0, w, h, xl, yl): return thin(x0, y0, x0, y0 - h, INK, 4) + thin(x0, y0, x0 + w, y0, INK, 4) + T(x0 + w / 2, y0 + 36, xl) + g(T(0, 0, yl), x0 - 28, y0 - h / 2, 1, -90)
def bean(x, y, f='#c0553e', flip=False): return f'<g transform="translate({x} {y}) scale({-1 if flip else 1} 1)">' + path('M-30,-70 C30,-85 62,-30 42,30 C25,80 -35,85 -48,40 C-25,25 -25,-25 -45,-45 C-48,-60 -40,-68 -30,-70Z', f) + '</g>'
def worm(d, w=16): return tube(d, w, '#d98a8a')

# ---------- Invertebrates ----------
def cube(x, y, s, hgt, cols=('#f6c744', '#e0a92f', '#c98f1f')):
    w, h = s * .87, s * .5
    top = f'{x},{y} {x+w},{y+h} {x},{y+2*h} {x-w},{y+h}'
    left = f'{x-w},{y+h} {x},{y+2*h} {x},{y+2*h+hgt} {x-w},{y+h+hgt}'
    right = f'{x},{y+2*h} {x+w},{y+h} {x+w},{y+h+hgt} {x},{y+2*h+hgt}'
    return ''.join(f'<polygon class="o" points="{p}" fill="{c}"/>' for p, c in ((left, cols[1]), (right, cols[2]), (top, cols[0])))
put(INV, 'term.0', title('Air: one fifth is oxygen') + path('M350,110 L350,230 L235,450 Q215,505 275,505 L525,505 Q585,505 565,450 L450,230 L450,110Z', '#eaf4fa')
    + ''.join(dot(300 + i * 50, 345 + j * 38, 11, BLUE if (i * 4 + j) % 5 == 2 else '#c9ced8') for i in range(5) for j in range(4))
    + circ(640, 330, 11, BLUE) + T(660, 338, 'oxygen', 's', 'start') + circ(640, 380, 11, '#c9ced8') + T(660, 388, 'other gases', 's', 'start'))
put(INV, 'term.1', title('Breathing through the skin') + rect(100, 300, 600, 80, '#f4b6a0', 30) + rect(100, 290, 600, 14, '#bfe3f5', 6)
    + T(400, 350, 'thin, wet skin') + arrow(250, 140, 250, 280) + dots([(250, 170), (250, 210)], 10, BLUE) + T(250, 120, 'oxygen in')
    + arrow(550, 280, 550, 140) + dots([(550, 190), (550, 230)], 10, '#8f8f98') + T(550, 120, 'carbon dioxide out') + T(400, 440, 'inside the body'))
put(INV, 'term.2', title('A drop of colour spreads out') + glass(250, 130, 300, 360, '#d8f0e8', .95)
    + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8593b" opacity=".28"/>' for x, y, r in ((400, 250, 90), (400, 250, 60), (400, 250, 35), (400, 250, 14)))
    + T(400, 540, 'red colour in clear jelly'))
put(INV, 'term.3', title('Cut it up: more outside') + cube(230, 200, 150, 130) + T(230, 480, 'one block')
    + ''.join(cube(550, 160 + k * 62, 150, 22) for k in range(4, -1, -1)) + T(550, 520, 'cut into slices'))
put(INV, 'term.4', title('Tiny dots spread through water') + glass(250, 110, 300, 380, '#bfe3f5', .9)
    + dots(scatter(26, 285, 190, 515, 470), 9, '#2f7fc4') + T(400, 545, 'they spread by themselves'))
def antTubes():
    air = [(-45, 18), (-30, 18), (-8, 22), (45, 24), (75, 33), (105, 24)]
    b = g(ant('#f4b942', '#e8743b', '#b5483a'), 0, 0, 1)
    for sg in (-1, 1):
        b += ''.join(thin(x, sg * 10, x, sg * ay, '#fff', 5) for x, ay in air) + thin(-90, sg * 10, 130, sg * 10, '#fff', 6) + ''.join(dot(x, sg * (ay + 2), 5) for x, ay in air)
        b += ''.join(thin(x, sg * 10, x - 12, sg * 50, '#fff', 4) for x in (-38, -20, 0)) + thin(-90, sg * 10, -104, sg * 32, '#fff', 4)
    return g(b, 400, 300, 1.7)
put(INV, 'term.7', title('Air tubes inside an ant') + antTubes() + T(400, 500, 'white tubes carry air from the side holes', 's'))
put(INV, 'expl.4', title('Air tubes reach head, legs and tummy') + antTubes() + T(400, 500, 'dark dots: air holes in the side', 's'))
put(INV, 'term.6', title('Caterpillar: air holes in a row') + caterpillar(400, 300, 2.2) + ''.join(dot(400 - 132 + i * 44, 294, 6) for i in range(7)) + label(400, 292, 'air holes', 330, 180))
def closedLoop():
    return (tube('M-150,-70 L150,-70 Q190,-70 190,-30 L190,30 Q190,70 150,70 L-150,70 Q-190,70 -190,30 L-190,-30 Q-190,-70 -150,-70Z', 26, '#d6402b')
            + heart(0, 0, 1))
def openBody():
    b = path('M-190,-60 Q0,-110 190,-60 Q215,0 190,60 Q0,110 -190,60 Q-215,0 -190,-60Z', '#d9efc4')
    b += el(-100, 20, 40, 24, '#e8a0b0') + el(10, 30, 50, 26, '#c9a5e0') + el(110, 15, 38, 30, '#f6c744') + el(-30, -35, 30, 16, '#e8a0b0')
    return b + el(0, -78, 90, 16, '#d6402b') + thin(70, -78, 120, -50, INK, 4) + thin(-70, -78, -120, -50, INK, 4)
put(INV, 'term.11', title('Earthworm: blood stays in tubes') + sc(closedLoop(), 400, 310, 1.5) + T(400, 520, 'no liquid outside the tubes'))
put(INV, 'term.10', title('Grasshopper: liquid soaks round organs') + sc(openBody(), 400, 310, 1.4) + T(400, 520, 'the organs sit in the liquid'))
put(INV, 'expl.6', title('Two ways to move liquid round') + sc(closedLoop(), 200, 300, .9) + T(200, 430, 'earthworm: closed loop') + sc(openBody(), 600, 300, .9) + T(600, 430, 'grasshopper: open body')
    + thin(400, 120, 400, 470, GREY, 3))
put(INV, 'expl.1', title('Bigger block, more inside') + cube(220, 250, 70, 60) + T(220, 440, '1 cm cube', 't') + T(220, 480, 'outside 6 cm²') + T(220, 515, 'inside 1 cm³')
    + cube(570, 120, 140, 120) + T(570, 440, '2 cm cube', 't') + T(570, 480, 'outside 24 cm²') + T(570, 515, 'inside 8 cm³'))
put(INV, 'expl.2', title('Oxygen crosses a worm\'s skin') + rect(60, 250, 680, 30, '#bfe3f5', 10) + rect(60, 285, 680, 75, '#f4b6a0', 14) + circ(400, 425, 32, '#d6402b') + dots([(160, 180), (330, 160), (500, 190)], 10, BLUE)
    + ''.join(arrow(x, 205, x, 262) for x in (160, 330, 500)) + T(100, 140, 'air') + T(660, 235, 'wet film') + T(150, 330, 'skin') + T(540, 430, 'blood vessel', 's', 'start') + T(400, 540, 'oxygen dissolves in the wet film', 's')
    + dots([(300, 310), (480, 320)], 9, BLUE))
put(INV, 'expl.8', title('After rain, worms crawl on the road') + rect(-10, 330, 820, 300, '#9a9aa5', 0) + ''.join(thin(x, 470, x + 70, 470, '#fff6e0', 6) for x in (40, 250, 460, 670))
    + worm('M120,400 Q170,360 220,400 T320,400', 14) + worm('M440,520 Q490,480 540,520 T640,520', 14) + worm('M520,380 Q560,350 600,385 T680,380', 14)
    + ''.join(drop(x, y, .7) for x, y in ((90, 120), (250, 190), (410, 110), (560, 210), (700, 130), (330, 270))))

# ---------- Digestion ----------
def squeezed(x0, x1, y, lumpx):
    # a tube that is pinched narrow just behind the lump of food
    return (f'<path class="o" d="M{x0},{y-34} L{lumpx-110},{y-34} Q{lumpx-70},{y-34} {lumpx-60},{y-12} L{lumpx-30},{y-34} Q{lumpx},{y-62} {lumpx+40},{y-34} L{x1},{y-34} L{x1},{y+34}'
            f' L{lumpx+40},{y+34} Q{lumpx},{y+62} {lumpx-30},{y+34} L{lumpx-60},{y+12} Q{lumpx-70},{y+34} {lumpx-110},{y+34} L{x0},{y+34}Z" fill="#f4b6a0"/>'
            + f'<ellipse class="o" cx="{lumpx}" cy="{y}" rx="38" ry="30" fill="#a9794a"/>')
put(DIG, 'term.5', title('A squeeze pushes the lump along') + squeezed(80, 720, 280, 420) + arrow(330, 400, 500, 400) + T(400, 480, 'the tube pinches behind the lump'))
put(DIG, 'expl.3', title('A wave of squeezing moves food on') + ''.join(squeezed(80, 720, 150 + k * 140, 220 + k * 160) for k in range(3))
    + T(70, 160, '1', 't', 'end') + T(70, 300, '2', 't', 'end') + T(70, 440, '3', 't', 'end'))
STOMACH = 'M-50,-150 L0,-150 L10,-100 Q130,-70 140,40 Q145,140 60,160 Q-10,170 -50,110 Q-90,40 -85,-30 Q-80,-100 -50,-150Z'
def stomachIn(fill='#f4a6b8', inner=None):
    b = tube('M-25,-230 L-25,-130', 36, '#f4b6a0') + tube('M70,160 Q110,200 170,205', 30, '#f4b6a0') + path(STOMACH, fill)
    return b + (inner or '')
put(DIG, 'term.6', title('The stomach: a thick-walled bag') + sc(stomachIn(), 400, 350, 1.1) + T(340, 125, 'food comes in', 's', 'end') + T(620, 545, 'food goes out', 's', 'start'))
SOUP = '<clipPath id="st"><path d="' + STOMACH + '"/></clipPath><g clip-path="url(#st)"><path d="M-150,-40 Q-60,-70 0,-40 T150,-40 L150,200 L-150,200Z" fill="#d9a35b"/></g>'
put(DIG, 'term.8', title('Food becomes a thick soup') + sc(stomachIn('#f4a6b8', SOUP + path(STOMACH, 'none')), 400, 350, 1.1) + T(610, 330, 'thick soup', 's', 'start') + thin(600, 325, 480, 390, INK, 2))
FOLDS = ''.join(f'<path d="M{x},{y} q15,-14 30,0 t30,0" fill="none" stroke="#c46f8a" stroke-width="4" stroke-linecap="round"/>' for x, y in ((-60, -20), (-45, 30), (10, 70), (-20, 100), (60, 50), (80, 100), (30, 0)))
put(DIG, 'expl.4', title('Inside the stomach') + sc(stomachIn('#f4a6b8', SOUP + FOLDS + path(STOMACH, 'none') + circ(-25, -140, 20, '#c0553e')), 400, 350, 1.1)
    + T(330, 205, 'closed ring', 's', 'end') + thin(340, 200, 360, 200, INK, 2) + T(250, 390, 'folds', 's', 'end') + thin(260, 385, 330, 385, INK, 2)
    + T(600, 520, 'small opening', 's', 'start') + thin(595, 515, 500, 540, INK, 2))
def scissors(x, y, s=1): return g(thin(-60, -16, 60, 16, INK, 6) + thin(-60, 16, 60, -16, INK, 6) + circ(72, -18, 14, '#fff6e0') + circ(72, 18, 14, '#fff6e0'), x, y, s, -90)
put(DIG, 'term.7', title('Digestion cuts big pieces small') + thin(100, 300, 340, 300, INK, 4) + ''.join(circ(100 + k * 80, 300, 22, c) for k, c in enumerate(('#e8593b', '#f6c744', '#7ab648', '#4aa3df')))
    + scissors(388, 245, 1) + circ(450, 350, 22, '#e8593b') + circ(540, 380, 22, '#f6c744') + T(400, 500, 'a long chain is cut, one piece at a time'))
def gutPic(big):
    # the small intestine coiled inside a frame made by the large intestine
    coil = ''.join(f'<path d="M{-100 + k % 2 * 10},{-85 + k * 34} q100,-30 200,0" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M{-100 + k % 2 * 10},{-85 + k * 34} q100,-30 200,0" fill="none" stroke="#f4a6b8" stroke-width="15" stroke-linecap="round"/>' for k in range(6))
    frame = tube('M-120,150 L-120,-110 Q-120,-135 -95,-135 L95,-135 Q120,-135 120,-110 L120,150', 40 if big else 30, '#c9895a')
    return coil + frame
put(DIG, 'term.13', title('The large intestine frames the belly') + sc(gutPic(True), 400, 330, 1.1) + T(400, 580, 'wide tube: up, across and down'))
put(DIG, 'term.9', title('A very long tube, coiled in the belly') + path('M230,100 Q150,200 190,360 Q230,540 400,550 Q570,540 610,360 Q650,200 570,100 Q400,60 230,100Z', '#fff1e0')
    + sc(''.join(f'<path d="M{-110 + k % 2 * 10},{-120 + k * 38} q110,-34 220,0" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M{-110 + k % 2 * 10},{-120 + k * 38} q110,-34 220,0" fill="none" stroke="#f4a6b8" stroke-width="15" stroke-linecap="round"/>' for k in range(7)), 400, 330, 1.1))
put(DIG, 'term.11', title('The inside wall is covered in tiny fingers') + rect(100, 400, 600, 110, '#f4a6b8', 10)
    + ''.join(rect(125 + k * 60, 260, 34, 150, '#f4b6a0', 17) + thin(142 + k * 60, 300, 142 + k * 60, 400, '#d6402b', 5) for k in range(10)) + T(400, 450, 'wall of the tube') + T(400, 200, 'tiny fingers, like the loops of a towel'))
put(DIG, 'term.12', title('Nutrients pass through into the blood') + rect(60, 150, 680, 70, '#f4b6a0', 0) + T(75, 195, 'inside the tube', 's', 'start') + rect(60, 225, 680, 60, '#f4a6b8', 0) + T(75, 265, 'wall', 's', 'start') + rect(60, 330, 680, 100, '#d6402b', 40) + T(75, 392, 'blood vessel', 's', 'start')
    + ''.join(dot(x, 180, 10, '#f6c744') + arrow(x, 195, x, 335) for x in (330, 480, 630)))
put(DIG, 'term.0', title('Digestion makes food tiny') + el(150, 300, 70, 32, '#fff6ef', -20) + T(150, 380, 'a grain of rice') + arrow(250, 300, 360, 300) + rect(530, 160, 40, 280, '#f4a6b8', 10) + T(550, 480, 'wall') + dots([(430, 250), (460, 310), (480, 360), (430, 380), (470, 230)], 8, '#f6c744') + dots([(630, 260), (660, 330), (620, 380)], 8, '#f6c744') + T(400, 560, 'only tiny pieces get through', 's'))

# ---------- Heart, blood and breath ----------
def big(x, y, v, size=110): return f'<text class="t" x="{x}" y="{y}" text-anchor="middle" style="font-size:{size}px">{v}</text>'
def rbc(x, y, s=1, f='#d6402b'): return g(el(0, 0, 40, 40, f) + el(0, 0, 18, 12, '#b83222'), x, y, s)
put(HBB, 'term.6', title('A red blood cell, cut in half') + el(400, 300, 250, 200, '#d6402b') + ''.join(circ(x, y, 15, '#b83222') + dot(x - 5, y - 5, 5, BLUE) + dot(x + 6, y + 5, 5, BLUE) for x, y in ((290, 240), (400, 220), (510, 250), (330, 330), (450, 340), (550, 330), (260, 320), (400, 285)))
    + T(400, 540, 'packed with haemoglobin that holds oxygen'))
put(HBB, 'term.11', title('A capillary: one cell at a time') + tube('M40,300 L760,300', 70, '#f9c7be') + ''.join(rbc(x, 300, .6) for x in (140, 270, 400)) + dots([(500, 200), (560, 170), (640, 210), (600, 130)], 10, BLUE) + ''.join(arrow(x, 270, x + 10, 215) for x in (540, 620))
    + T(250, 400, 'red blood cells in single file') + T(600, 440, 'oxygen leaves through the wall'))
put(HBB, 'term.14', title('Blood goes round in a figure of eight') + heart(400, 300, 1.1)
    + tube('M375,260 C300,150 150,170 150,250', 16, '#4aa3df') + tube('M150,350 C150,430 300,450 375,340', 16, '#d6402b')
    + tube('M425,260 C500,150 650,170 650,250', 16, '#d6402b') + tube('M650,350 C650,430 500,450 425,340', 16, '#4aa3df')
    + rect(90, 250, 120, 100, '#f4b6c6', 30) + T(150, 308, 'lungs') + rect(590, 250, 120, 100, '#f2c9a0', 30) + T(650, 308, 'body')
    + circ(250, 530, 11, '#4aa3df') + T(270, 538, 'low in oxygen', 's', 'start') + circ(520, 530, 11, '#d6402b') + T(540, 538, 'rich in oxygen', 's', 'start'))
put(HBB, 'term.1', title('Heart rate') + heart(250, 310, 2.2) + big(560, 330, 85) + T(560, 400, 'beats in one minute'))
put(HBB, 'expl.1', title('Every cell burns food for energy') + circ(400, 310, 170, '#fbd3dd') + circ(400, 310, 55, '#c46f8a') + poly([(410, 270), (385, 320), (405, 320), (390, 360), (430, 300), (410, 300)], YEL)
    + rect(70, 190, 50, 50, '#fff', 6) + T(95, 280, 'sugar') + arrow(130, 215, 235, 260) + circ(95, 400, 14, BLUE) + T(95, 450, 'oxygen') + arrow(130, 400, 235, 360)
    + T(615, 250, 'carbon dioxide', 's', 'start') + arrow(560, 270, 605, 255) + T(615, 425, 'water', 's', 'start') + arrow(560, 360, 605, 410) + T(400, 560, 'energy for the cell', 's'))
put(HBB, 'expl.3', title('Blood, left to settle') + flat('M335,130 L465,130 L465,250 L335,250Z', '#f6dc7a') + flat('M335,250 L465,250 L465,266 L335,266Z', '#f2e9d8')
    + flat('M335,266 L465,266 L465,470 Q465,515 400,515 Q335,515 335,470Z', '#c53a28') + path('M330,130 L330,470 Q330,520 400,520 Q470,520 470,470 L470,130', 'none')
    + T(500, 200, 'plasma: yellow liquid', 's', 'start') + T(500, 266, 'thin pale layer', 's', 'start') + T(500, 400, 'red cells: thick layer', 's', 'start'))
put(HBB, 'expl.4', title('Four rooms in the heart') + '<clipPath id="hc"><path d="' + HEART + '"/></clipPath>'
    + sc('<g clip-path="url(#hc)">' + flat('M-80,-60 L0,-60 L0,-5 L-80,-5Z', '#7fb8e6') + flat('M0,-60 L80,-60 L80,-5 L0,-5Z', '#ef7a62') + flat('M-80,-5 L0,-5 L0,50 L-80,50Z', '#4aa3df') + flat('M0,-5 L80,-5 L80,50 L0,50Z', '#d6402b')
         + thin(0, -30, 0, 40, INK, .8) + thin(-62, -5, 62, -5, INK, .8) + '</g>' + path(HEART, 'none', 1.2), 400, 330, 4)
    + arrow(330, 330, 200, 200) + T(190, 170, 'to the lungs') + arrow(480, 380, 640, 340) + T(650, 335, 'to the body', 's', 'start') + circ(250, 540, 11, '#4aa3df') + T(270, 548, 'low in oxygen', 's', 'start') + circ(530, 540, 11, '#d6402b') + T(550, 548, 'rich in oxygen', 's', 'start'))
put(HBB, 'expl.5', title('From artery to capillary to vein') + tube('M40,300 L230,300', 90, '#ef7a62') + T(120, 220, 'artery') + tube('M230,300 C300,300 300,170 380,170 L520,170 C590,170 600,300 640,300', 16, '#f4a6a0')
    + tube('M230,300 L640,300', 16, '#f4a6a0') + tube('M230,300 C300,300 300,430 380,430 L520,430 C590,430 600,300 640,300', 16, '#f4a6a0') + tube('M640,300 L760,300', 90, '#4aa3df') + T(700, 220, 'vein') + T(430, 120, 'capillaries: very thin') + ''.join(rbc(x, 300, .22) for x in (350, 420, 490)))

# ---------- How babies grow ----------
def dna(x0, y0, L, amp=26, wlen=90):
    ys = lambda i: amp * math.sin(2 * math.pi * i / wlen)
    return (''.join(thin(x0 + i, y0 - ys(i), x0 + i, y0 + ys(i), GREY, 4) for i in range(0, L + 1, 15))
            + wl([(x0 + i, y0 + ys(i)) for i in range(0, L + 1, 4)], BLUE, 7) + wl([(x0 + i, y0 - ys(i)) for i in range(0, L + 1, 4)], RED, 7))
def neuron(x, y, s=1, L=240):
    b = ''.join(thin(0, 0, -50, k * 28, '#c46f8a', 5) + thin(-50, k * 28, -66, k * 28 - 14, '#c46f8a', 4) for k in (-1, 0, 1))
    return g(b + thin(0, 0, L, 0, '#c46f8a', 6) + circ(L, 0, 9, '#c46f8a') + circ(0, 0, 28, '#e8a0b0') + circ(-4, -2, 10, '#c46f8a'), x, y, s)
put(BAB, 'term.1', title('A gene: a short stretch of DNA') + dna(60, 230, 600) + '<rect x="270" y="180" width="130" height="100" rx="14" fill="none" stroke="#f2a516" stroke-width="6" stroke-dasharray="8 7"/>'
    + arrow(335, 310, 335, 390) + path('M290,430 q20,-40 50,-10 q30,40 60,0 q-10,50 -50,40 q-30,40 -60,-30Z', GREEN) + T(335, 540, 'a protein') + T(335, 150, 'the gene glows'))
def stemTree(x, y, depth, dx, dy, cols):
    b = ''
    if depth:
        for k in (-1, 1): b += thin(x, y, x + k * dx, y + dy, INK, 4) + stemTree(x + k * dx, y + dy, depth - 1, dx / 2, dy, cols)
    return b + circ(x, y, 22, cols[depth])
put(BAB, 'expl.1', title('One cell becomes many kinds') + stemTree(400, 130, 3, 200, 120, ('#c46f8a', '#e8a0b0', '#f6c744', '#bfe3f5')) + T(400, 570, 'same instructions, different jobs'))
put(BAB, 'term.2', title('A stem cell can become many') + cell(400, 200, 70) + T(400, 300, 'stem cell') + arrow(340, 270, 200, 400) + arrow(400, 315, 400, 400) + arrow(460, 270, 620, 400)
    + rbc(200, 460, 1) + T(200, 540, 'blood cell') + el(400, 460, 60, 26, '#f4b6a0') + T(400, 540, 'skin cell') + neuron(520, 470, .55, 160) + T(620, 540, 'nerve cell'))
put(BAB, 'term.3', title('Different cells, different shapes') + neuron(140, 180, .9, 230) + T(300, 120, 'nerve cell') + rbc(600, 180, 1.4) + T(600, 280, 'red blood cell') + el(190, 400, 90, 28, '#f4b6a0') + T(190, 470, 'flat skin cell')
    + el(560, 400, 160, 26, '#d9807a') + el(560, 400, 160, 8, '#c4605a') + T(560, 470, 'muscle fibre'))
put(BAB, 'term.5', title('A signal fades with distance') + ''.join(rect(60 + k * 85, 220, 85, 130, c, 0) for k, c in enumerate(('#a82a1c', '#c93f2c', '#de5e46', '#ea806a', '#f2a392', '#f7c4b8', '#fbdcd6', '#fdeeea')))
    + T(100, 400, 'a lot', 's', 'start') + T(700, 400, 'a little', 's', 'end') + arrow(150, 460, 650, 460))
def bone(x, y, L, shaft=60, plate=True):
    b = rect(x, y - shaft / 2, L, shaft, '#f2e9d8', 8) + ''.join(circ(x + k * L, y + d, 44, '#f2e9d8') for k in (0, 1) for d in (-28, 28))
    return b + (''.join(rect(x + k - 12, y - shaft / 2 - 2, 24, shaft + 4, '#4aa3df', 0) for k in (60, L - 60)) if plate else '')
put(BAB, 'term.13', title('A long bone grows at its ends') + bone(130, 300, 540) + T(190, 200, 'growth plate', 's') + T(610, 200, 'growth plate', 's') + thin(190, 215, 190, 260, INK, 2) + thin(610, 215, 610, 260, INK, 2))
def synapse(x, y, s=1, receptors=False):
    b = path('M-250,-90 L-40,-90 Q-10,-60 -10,0 Q-10,60 -40,90 L-250,90Z', '#f4a6b8') + path('M250,-90 L40,-90 Q10,-60 10,0 Q10,60 40,90 L250,90Z', '#e8c6f0')
    b += dots([(-140, -30), (-90, 25), (-170, 45), (-70, -45)], 10, '#7a4fc9') + dots([(0, -35), (-3, 5), (0, 45)], 8, '#7a4fc9')
    if receptors: b += ''.join(f'<path d="M10,{c-14} Q30,{c} 10,{c+14}" fill="none" stroke="{GREEN}" stroke-width="7" stroke-linecap="round"/>' for c in (-45, 0, 45))
    return g(b, x, y, s)
put(BAB, 'term.15', title('Messages jump across a tiny gap') + synapse(400, 300, 1.4) + T(190, 130, 'nerve cell sending', 's') + T(610, 130, 'next cell', 's') + T(400, 520, 'tiny dots cross the gap', 's'))
def height(a): return 50 + 38 * (1 - math.exp(-a / 1.6)) + 26 * (1 - math.exp(-a / 9)) + 30 / (1 + math.exp(-(a - 13) / 1.2))
put(BAB, 'expl.7', title('Growth comes in spurts') + graph(110, 500, 600, 380, 'age', 'height') + wl([(110 + a * 31, 500 - (height(a) - 50) * 3.6 - 14) for a in [i / 4 for i in range(0, 77)]], BLUE, 7)
    + T(190, 250, 'fast at first', 's') + T(380, 440, 'steady in childhood', 's') + T(520, 215, 'teen spurt', 's') + T(650, 160, 'levels off', 's'))
def plant(x, y, tall, col):
    b = thin(x, y, x, y - tall, '#4f8a2b', 8)
    for k in range(int(tall / 40)): b += leaf(x + (28 if k % 2 else -28), y - 30 - k * 38, 26, 11, -25 if k % 2 else 25, col)
    return b
put(BAB, 'expl.10', title('Same seeds, different soil') + rect(70, 400, 220, 120, '#6b4a2b', 6) + plant(180, 400, 240, '#5fae4a') + T(180, 560, 'rich soil') + rect(510, 400, 220, 120, '#c9b17a', 6) + plant(620, 400, 70, '#a8c98a') + T(620, 560, 'poor soil')
    + rect(350, 330, 100, 130, '#fff', 8) + T(400, 380, 'same') + T(400, 410, 'seeds'))
put(BAB, 'expl.2', title('Cells read how strong the signal is') + ''.join(circ(110 + k * 72, 330, 30, c) for k, c in enumerate(('#a82a1c', '#a82a1c', '#a82a1c', '#e8a0b0', '#e8a0b0', '#e8a0b0', '#f7dce3', '#f7dce3', '#f7dce3')))
    + circ(40, 330, 20, '#f2a516') + T(40, 250, 'source') + arrow(100, 430, 700, 430) + T(210, 220, 'job 1', 's') + T(425, 220, 'job 2', 's') + T(640, 220, 'job 3', 's')
    + thin(110, 250, 310, 250, INK, 3) + thin(325, 250, 530, 250, INK, 3) + thin(540, 250, 730, 250, INK, 3))

# ---------- Immune system ----------
KEYCOLS = ('#7a4fc9', '#4aa3df', '#e8593b', '#7ab648', '#f28c28', '#c46f8a', '#3b7a9a', '#a9794a')
def glow(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffe680"/>'
def keyShelf(x, y, n, lit, gap=60):
    b = thin(x - 30, y + 28, x + (n - 1) * gap + 30, y + 28, '#a9794a', 10)
    for k in range(n):
        if k in lit: b += glow(x + k * gap, y - 8, 30)
        b += ycab(x + k * gap, y, 1.2, KEYCOLS[k % 8] if k in lit else '#b9bcc8')
    return b
def lockBlock(x, y, f='#7ab648'): return g(path('M-45,-30 L-12,-30 L0,0 L12,-30 L45,-30 L45,45 L-45,45Z', f), x, y)
put(IMM, 'term.2', title('A shelf of keys, one for each germ') + keyShelf(70, 300, 8, (3,)) + lockBlock(650, 300) + T(650, 380, 'germ lock') + T(250, 380, 'this key fits', 's'))
put(IMM, 'expl.13', big(400, 210, '?') + keyShelf(100, 400, 11, (2, 7), 60) + T(400, 500, 'a few keys fit what we meet; many wait', 's'))
put(IMM, 'term.3', title('A virus and its tags') + virus(400, 330, 110, 12) + '<circle cx="509" cy="267" r="36" fill="none" stroke="#e8593b" stroke-width="6" stroke-dasharray="8 7"/>'
    + T(560, 180, 'a tag on one spike', 's', 'start') + thin(560, 190, 525, 235, INK, 2))
def bCell(x, y, r, n=14): return ''.join(ycab(*pol(x, y, r + 8, a), 1, '#7a4fc9', a) for a in range(0, 360, 360 // n)) + cell(x, y, r, '#bfe3f5', '#4aa3df')
put(IMM, 'term.5', title('A cell wearing antibodies') + bCell(400, 310, 130) + T(400, 540, 'Y-shaped antibodies all over its surface', 's'))
put(IMM, 'term.9', title('One cell copies itself') + bCell(120, 300, 40, 8) + ''.join(bCell(300, y, 36, 8) for y in (240, 360)) + ''.join(bCell(520 + (k % 2) * 130, 170 + (k // 2) * 140, 30, 8) for k in range(4))
    + arrow(190, 300, 230, 300) + arrow(380, 300, 440, 300) + T(120, 450, '1', 't') + T(300, 450, '2', 't') + T(570, 450, '4', 't') + T(400, 540, 'and so on: every copy wears the same antibodies', 's'))
def fitting(x, ok):
    notch = f'{x-24},300 {x},340 {x+24},300' if ok else f'{x-24},300 {x-24},345 {x+24},345 {x+24},300'
    dy = 0 if ok else -45
    b = f'<polygon class="o" points="{x-60},300 {notch} {x+60},300 {x+60},370 {x-60},370" fill="#b79bec"/>' + rect(x - 14, 370, 28, 60, '#b79bec', 4)
    b += rect(x - 70, 140, 140, 90, '#7ab648', 10) + rect(x - 14, 230, 28, 70 + dy, '#7ab648', 0) + f'<polygon class="o" points="{x-24},{300+dy} {x},{340+dy} {x+24},{300+dy}" fill="#7ab648"/>'
    return b
put(IMM, 'expl.1', title('Only the right antibody fits') + fitting(220, True) + T(220, 480, 'fits: it sticks') + fitting(580, False) + T(580, 480, 'does not fit'))
def rise(t0, w, peak, base=500, k=60):
    return [(t0 + i, base - peak * (1 - math.exp(-max(i - 40, 0) / k)) * (1 if i > 40 else 0)) for i in range(0, w, 6)]
put(IMM, 'expl.4', title('Second meeting: faster and stronger') + graph(100, 500, 620, 360, 'days', 'antibodies') + wl(rise(110, 280, 90, 500, 70), ORG, 7) + wl(rise(420, 290, 280, 500, 25), BLUE, 7)
    + T(220, 380, 'first meeting: slow, low', 's') + T(560, 190, 'next meeting: quick, high', 's'))
def syringe(x, y, pic, name):
    b = rect(x - 28, y, 56, 150, '#eef7fb', 6) + rect(x - 36, y + 150, 72, 10, '#c9ced8', 3) + thin(x, y + 160, x, y + 200, INK, 4) + rect(x - 8, y - 50, 16, 52, '#c9ced8', 3) + rect(x - 24, y - 58, 48, 10, '#c9ced8', 3)
    return b + rect(x - 22, y + 60, 44, 80, '#d8f0e8', 4) + g(pic, x, y + 100) + T(x, y + 250, name)
sleepy = circ(0, 0, 18, '#7ab648') + thin(-11, -3, -3, -3, INK, 3) + thin(3, -3, 11, -3, INK, 3)
put(IMM, 'expl.7', title('Four ways to show a germ') + syringe(120, 180, sleepy, 'sleepy germ') + syringe(310, 180, sleepy + thin(-20, -20, 20, 20, RED, 5) + thin(-20, 20, 20, -20, RED, 5), 'dead germ')
    + syringe(500, 180, thin(0, 16, 0, -6, INK, 4) + poly([(-10, -6), (10, -6), (0, -24)], '#7ab648'), 'one spike') + syringe(690, 180, wl([(-20 + i, 8 * math.sin(i / 4)) for i in range(0, 41, 3)], PINK, 5), 'instructions'))
def ring(x, y, r, col): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="6"/>'
def house(x, y, shielded):
    return (ring(x, y + 8, 46, '#3b9a3b') if shielded else '') + poly([(x - 28, y), (x, y - 28), (x + 28, y)], '#d9a35b') + rect(x - 22, y, 44, 34, '#f2e9d8', 2)
OPEN = {(1, 1), (3, 0), (4, 2)}
put(IMM, 'expl.9', title('Shields protect the houses between') + ''.join(house(150 + c * 110, 150 + r * 140, (c, r) not in OPEN) for c in range(6) for r in range(3))
    + dots([(40, 290), (65, 280), (88, 292)], 9, RED) + T(400, 580, 'green ring: protected. No ring: not protected.', 's'))
def bag(x, y, col, name):
    return path(f'M{x-60},{y+80} Q{x-80},{y} {x-30},{y-20} L{x-20},{y-50} L{x+20},{y-50} L{x+30},{y-20} Q{x+80},{y} {x+60},{y+80}Z', '#e8d3a8') + dots([(x - 25, y + 30), (x + 5, y + 50), (x + 28, y + 20), (x - 5, y + 10)], 11, col) + T(x, y + 115, name)
put(IMM, 'expl.12', title('Mixing pieces to make a new antibody') + bag(130, 200, '#4aa3df', 'bag 1') + bag(330, 200, '#f6c744', 'bag 2') + bag(530, 200, '#e8593b', 'bag 3')
    + arrow(330, 340, 330, 420) + g(thin(0, 22, 0, 0, BLUE, 6) + thin(0, 0, -15, -20, YEL, 6) + thin(0, 0, 15, -20, RED, 6), 330, 490, 2.2) + T(330, 570, 'one piece from each bag, joined in a row', 's'))

# ---------- Keeping balance ----------
def dial(cx, cy, r, ptr):
    b = ''.join(f'<path d="M{pol(cx, cy, r, a0)[0]:.0f},{pol(cx, cy, r, a0)[1]:.0f} A{r},{r} 0 0 1 {pol(cx, cy, r, a1)[0]:.0f},{pol(cx, cy, r, a1)[1]:.0f}" fill="none" stroke="{c}" stroke-width="40"/>' for a0, a1, c in ((-80, -25, '#f2a392'), (-25, 25, GREEN), (25, 80, '#f2a392')))
    x, y = pol(cx, cy, r - 10, ptr)
    return b + thin(cx, cy, x, y, INK, 8) + circ(cx, cy, 14, INK)
put(BAL, 'term.1', title('Held in a healthy zone') + dial(400, 400, 220, 8) + T(400, 480, 'green zone: just right') + T(400, 540, 'the pointer stays near the middle', 's'))
def circArrow(cx, cy, r, a0, a1): return f'<path class="o n" d="M{pol(cx, cy, r, a0)[0]:.0f},{pol(cx, cy, r, a0)[1]:.0f} A{r},{r} 0 0 {1 if a1 > a0 else 0} {pol(cx, cy, r, a1)[0]:.0f},{pol(cx, cy, r, a1)[1]:.0f}" marker-end="url(#a)"/>'
put(BAL, 'term.2', title('Change one way, push back the other') + circArrow(400, 320, 150, 170, 20) + circArrow(400, 320, 150, -20, -170) + T(575, 320, 'level rises', 't', 'start') + T(225, 320, 'push back', 't', 'end') + T(400, 330, 'balance', 's'))
def bottle(x, y, level, jet, fill=BLUE):
    top = y + 300 * (1 - level)
    b = path(f'M{x-60},{y} L{x-60},{y+300} Q{x-60},{y+320} {x-40},{y+320} L{x+40},{y+320} Q{x+60},{y+320} {x+60},{y+300} L{x+60},{y}', '#eef7fb')
    b += flat(f'M{x-57},{top:.0f} L{x+57},{top:.0f} L{x+57},{y+300} Q{x+57},{y+317} {x+40},{y+317} L{x-40},{y+317} Q{x-57},{y+317} {x-57},{y+300}Z', '#7cc4ee')
    b += f'<line x1="{x-70}" y1="{top:.0f}" x2="{x+70}" y2="{top:.0f}" stroke="{RED}" stroke-width="3" stroke-dasharray="6 5"/>'
    b += tube(f'M{x+60},{y+270} q{jet},0 {jet+10},60', 10, '#7cc4ee')
    return b
put(BAL, 'term.3', title('Water in, water out') + bottle(400, 150, .6, 80) + tube('M400,70 L400,170', 10, '#7cc4ee') + T(380, 105, 'trickle in', 's', 'end') + T(485, 290, 'level', 's', 'start') + T(600, 500, 'thin jet out', 's', 'start'))
put(BAL, 'expl.0', title('Inflow equals outflow') + bottle(400, 190, .6, 80) + tube('M400,110 L400,210', 10, '#7cc4ee') + arrow(320, 120, 320, 210) + T(320, 105, 'in') + arrow(620, 450, 620, 540) + T(620, 435, 'out') + T(400, 560, 'the same amount: the level stays put', 's'))
put(BAL, 'expl.1', title('Bigger change, bigger push back') + bottle(200, 150, .3, 40) + T(200, 540, 'low level: thin leak') + bottle(560, 150, .85, 150) + T(560, 540, 'high level: strong jet')
)
def seesaw(tilt, balls=()):
    plank = g(rect(-250, -14, 500, 14, '#d9a35b', 4) + ''.join(circ(x, -34, 20, c) for x, c in balls), 400, 380, 1, tilt)
    return poly([(400, 380), (350, 470), (450, 470)], '#b4a37a') + plank
put(BAL, 'term.4', title('A push down, a push back up') + seesaw(0) + arrow(200, 250, 200, 340) + arrow(600, 340, 600, 250) + T(200, 230, 'pushes down') + T(600, 230, 'pushes up'))
put(BAL, 'expl.2', title('Two hormones keep sugar steady') + seesaw(0, ((0, YEL),)) + arrow(170, 250, 170, 350) + T(170, 220, 'insulin', 't') + T(170, 190, 'sugar down', 's') + arrow(630, 350, 630, 250) + T(630, 220, 'glucagon', 't') + T(630, 190, 'sugar up', 's') + T(400, 300, 'blood sugar', 's'))
def eye(x, y, pupil, muscle=None):
    b = path(f'M{x-150},{y} Q{x},{y-130} {x+150},{y} Q{x},{y+130} {x-150},{y}Z', '#fff') + circ(x, y, 70, '#6b9a5a')
    if muscle == 'ring': b += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#3b6a2c" stroke-width="5"/>' for r in (pupil + 8, pupil + 22))
    if muscle == 'spokes': b += ''.join(thin(*pol(x, y, pupil, a), *pol(x, y, 66, a), '#3b6a2c', 4) for a in range(0, 360, 30))
    return b + circ(x, y, pupil, INK)
put(BAL, 'term.13', title('The pupil changes with light') + eye(200, 300, 14) + T(200, 460, 'bright light: small') + eye(600, 300, 46) + T(600, 460, 'dim light: large'))
put(BAL, 'expl.7', title('Two muscles work the pupil') + eye(200, 290, 14, 'ring') + T(200, 450, 'bright: ring muscle', 's') + T(200, 490, 'squeezes the pupil small', 's') + eye(600, 290, 46, 'spokes') + T(600, 450, 'dim: spoke muscles', 's') + T(600, 490, 'pull the pupil wide', 's'))
def wobble(): return [(110 + i, 300 - 120 * math.exp(-i / 190) * math.sin(i / 38)) for i in range(0, 601, 4)]
put(BAL, 'term.15', title('Over, under, then settled') + graph(100, 520, 640, 400, 'time', 'level') + f'<line x1="100" y1="300" x2="740" y2="300" stroke="{GREEN}" stroke-width="5" stroke-dasharray="10 8"/>' + wl(wobble(), BLUE, 7) + T(690, 275, 'target', 's', 'end'))
def pulse(t):
    if t < 100: return 70
    if t < 200: return 70 + 100 * (t - 100) / 100
    if t < 260: return 170 - 70 * (t - 200) / 60
    return 70 + 30 * math.exp(-(t - 260) / 120)
put(BAL, 'expl.6', title('Pulse: up fast, back down slowly') + graph(100, 520, 640, 400, 'time', 'pulse') + wl([(110 + t * 1.1, 520 - pulse(t) * 1.9) for t in range(0, 521, 5)], RED, 7) + T(190, 360, 'at rest', 's') + T(340, 150, 'exercise', 's') + T(560, 300, 'slow fall back to rest', 's'))

# ---------- Kidneys and waste ----------
def backbone(x, y0, y1): return ''.join(rect(x - 28, y, 56, 30, '#f2e9d8', 8) for y in range(y0, y1, 38))
put(KID, 'term.4', title('Two kidneys, just below the ribs') + backbone(400, 110, 500) + bean(270, 300, '#c0553e', True) + bean(530, 300) + T(150, 300, 'kidney', 's', 'end') + T(650, 300, 'kidney', 's', 'start') + T(400, 580, 'backbone', 's'))
def tractPic(drops):
    b = tube('M310,350 Q330,430 395,455', 10, '#f6dc7a') + tube('M490,350 Q470,430 405,455', 10, '#f6dc7a') + path('M400,430 C340,440 330,540 400,560 C470,540 460,440 400,430Z', '#f4a6b8')
    return bean(290, 270, '#c0553e', True) + bean(510, 270) + b + (dots([(320, 395), (335, 420), (480, 405), (465, 428)], 9, '#f2a516') if drops else '')
put(KID, 'term.10', title('Kidneys, thin tubes and a bag') + tractPic(False) + T(130, 280, 'kidneys', 's') + T(610, 470, 'bag: the bladder', 's', 'start') + thin(605, 465, 470, 500, INK, 2))
put(KID, 'expl.5', title('Urine drips down to the bladder') + tractPic(True) + T(150, 410, 'ureters', 's', 'end') + thin(160, 405, 315, 400, INK, 2) + T(610, 470, 'bladder', 's', 'start') + thin(605, 465, 470, 500, INK, 2))
put(KID, 'expl.10', title('You can live with one kidney') + bean(250, 300, '#c0553e') + T(250, 440, 'one kidney working') + '<g opacity=".4">' + bean(560, 300, '#f2e9d8') + '</g>' + T(560, 300, '?', 't') + T(560, 440, 'the other: not needed'))
BOWL = 'M290,240 Q400,440 510,240Z'
MESH = ''.join(thin(x, 230, x, 420, GREY, 2) for x in range(300, 510, 16)) + ''.join(thin(280, y, 520, y, GREY, 2) for y in range(250, 420, 16))
put(KID, 'term.5', title('Like a tea strainer') + f'<clipPath id="sv"><path d="{BOWL}"/></clipPath>' + path(BOWL, '#fff') + '<g clip-path="url(#sv)">' + MESH + '</g>' + path(BOWL, 'none') + thin(510, 240, 620, 215, INK, 8)
    + dots([(350, 268), (410, 280), (455, 262), (385, 300)], 10, '#3b2a1a') + tube('M400,385 L400,470', 8, '#a9794a') + glass(320, 440, 160, 120, '#d9a35b', .5) + T(400, 588, 'tea passes through; leaves stay behind'))
def nephron():
    b = tube('M180,210 C260,230 300,300 360,290 C440,275 470,180 560,200 C640,220 660,320 600,360 C540,400 460,420 520,480 C560,520 640,500 680,500', 18, '#f6dc7a')
    return b + circ(160, 200, 80, '#fff6e0') + path('M110,160 C130,120 190,120 210,160 C250,200 200,260 150,250 C100,240 80,190 110,160Z', '#f2a392') + T(160, 330, 'ball in a cup', 's')
put(KID, 'term.6', title('One nephron, drawn large') + nephron() + T(520, 120, 'long winding tube', 's') + T(400, 580, 'thousands of these in each kidney', 's'))
def glomerulus():
    coil = tube('M250,330 C290,220 340,420 400,320 C450,230 500,420 550,320', 24, '#e8593b')
    return (circ(400, 310, 170, '#fff6e0') + tube('M100,330 L250,330', 24, '#e8593b') + tube('M550,320 L700,320', 24, '#e8593b') + coil
            + ''.join(rbc(x, y, .4) for x, y in ((130, 330), (330, 345), (470, 340), (660, 320))) + dots([(300, 190), (440, 170), (520, 215), (350, 440), (480, 430), (270, 260)], 8, '#f2a516'))
put(KID, 'term.7', title('A ball of looped vessels in a cup') + glomerulus() + T(400, 560, 'small dots pass out; big red cells stay in', 's'))
put(KID, 'expl.3', title('The first filter') + glomerulus() + T(400, 560, 'small dots pass out; big red cells stay in', 's'))
def tubePts(pts, w, col): return wl(pts, INK, w + 6) + wl(pts, col, w)
def winding(dy): return [(80 + i, 300 + dy + 80 * math.sin(i / 105)) for i in range(0, 641, 8)]
def tubulePic():
    return tubePts(winding(0), 36, '#f6dc7a') + tubePts(winding(70), 14, '#e8593b') + dots([(x, 300 + 80 * math.sin((x - 80) / 105)) for x in (150, 260, 400, 520, 640)], 8, '#f2a516') \
        + ''.join(arrow(x, 300 + 80 * math.sin((x - 80) / 105) + 22, x, 300 + 80 * math.sin((x - 80) / 105) + 58) for x in (210, 330, 450, 600))
put(KID, 'term.8', title('Taking useful things back') + tubulePic() + T(400, 140, 'tube', 's') + T(400, 540, 'arrows: from the tube back into the blood vessel', 's'))
put(KID, 'expl.4', title('Taking useful things back') + tubulePic() + T(400, 540, 'a net of blood vessels wraps the tube', 's'))
put(KID, 'term.9', title('Urine: a drop, magnified') + g(path('M0,-150 C70,-50 120,10 120,70 A120,120 0 0 1 -120,70 C-120,10 -70,-50 0,-150Z', '#f6dc7a'), 400, 330, 1.3)
    + dots([(350, 370), (430, 340), (390, 430), (440, 420)], 9, '#7a4a20') + dots([(380, 330), (330, 410), (450, 380)], 8, '#fff') + T(130, 330, 'urea', 's') + thin(180, 330, 340, 370, INK, 2) + T(660, 480, 'salt', 's') + thin(610, 470, 450, 385, INK, 2))
put(KID, 'term.0', title('Cells make waste too') + cell(330, 330, 150) + arrow(450, 250, 560, 190) + T(570, 185, 'carbon dioxide', 's', 'start') + arrow(450, 400, 560, 460) + T(570, 475, 'urea', 's', 'start') + T(330, 540, 'wastes leave the cell'))

# ---------- Messages in the body ----------
put(MSG, 'term.0', title('A nerve cell') + neuron(170, 300, 1.2, 520) + T(170, 390, 'cell body') + T(150, 200, 'short branches') + T(500, 270, 'one very long, thin fibre') + thin(150, 215, 125, 285, INK, 2))
put(MSG, 'term.2', title('A pulse travels along the fibre') + tube('M60,300 L740,300', 26, '#f4a6b8') + circ(400, 300, 24, '#ffe680') + arrow(450, 230, 600, 230) + T(525, 200, 'direction') + T(400, 380, 'bright pulse'))
put(MSG, 'term.3', title('Salt breaks into charged bits') + glass(250, 220, 300, 300, '#bfe3f5', .85) + ''.join(circ(x, 150, 6, '#fff') for x in (380, 400, 420)) + ''.join(circ(x, y, 15, c) + T(x, y + 7, s) for (x, y), s, c in zip(((310, 330), (400, 390), (480, 320), (340, 450), (460, 450), (390, 290)), '+-+-+-', ('#fde0b0', '#c9d8f5') * 3))
    + T(400, 580, 'tiny dots marked + and - spread out'))
put(MSG, 'term.4', title('A tiny gap between cells') + synapse(400, 300, 1.4) + T(190, 130, 'end of one fibre') + T(610, 130, 'next cell') + T(400, 520, 'small dots cross the gap'))
put(MSG, 'expl.2', title('Dots fit into receptors') + synapse(400, 300, 1.4, True) + T(190, 130, 'end of one fibre') + T(610, 130, 'next cell') + T(560, 520, 'cup-shaped receptors', 's', 'start') + thin(555, 515, 430, 380, INK, 2))
put(MSG, 'term.8', title('Blood carries messages') + tube('M60,300 C250,200 450,400 740,300', 70, '#e8593b') + dots([(160, 270), (280, 330), (380, 340), (480, 320), (590, 340), (660, 310)], 11, '#f6c744') + T(400, 460, 'small dots ride along in the blood'))
def cup(x, y, rot=0): return g('<path d="M-16,-6 Q0,26 16,-6" fill="none" stroke="#7ab648" stroke-width="7" stroke-linecap="round"/>', x, y, 1, rot)
put(MSG, 'term.10', title('A receptor fits one shape') + circ(400, 400, 150, '#e8c6f0') + ''.join(cup(*pol(400, 400, 150, a), a) for a in (-50, -20, 20, 50)) + circ(*pol(400, 400, 160, 20), 11, '#7a4fc9')
    + dots([(250, 180), (330, 140), (520, 150), (580, 210)], 11, '#f2a516') + dots([(430, 160)], 11, '#7a4fc9') + T(400, 570, 'one small shape fits exactly into one cup', 's'))
put(MSG, 'term.11', title('Same dots reach every cell') + ''.join(circ(90 + k * 90, 380, 34, '#ffe680' if k in (2, 5) else '#e8e0d0') for k in range(8)) + dots(scatter(14, 60, 180, 740, 290), 9, '#7a4fc9') + T(400, 500, 'only two cells react', 's'))
put(MSG, 'expl.1', title('A pulse opens gates as it moves') + tube('M60,300 L740,300', 90, '#f4a6b8') + ''.join(rect(x - 6, 252, 12, 10, '#f6c744', 2) + rect(x - 6, 338, 12, 10, '#f6c744', 2) for x in (130, 230, 330, 430, 530, 630)) + rect(394, 250, 24, 14, '#ffe680', 2) + dots([(386, 205), (410, 190), (432, 210)], 9, '#7a4fc9')
    + arrow(410, 220, 410, 262) + arrow(480, 400, 640, 400) + T(560, 440, 'the change moves along') + T(410, 160, 'dots rush in here', 's'))
LOCKCELLS = (('heart', 'beats faster', '#e8593b'), ('liver', 'releases sugar', '#a9553b'), ('airway', 'opens wider', '#bfe3f5'))
put(MSG, 'expl.5', title('One key, three different cells') + ''.join(circ(150 + k * 250, 300, 85, c) + poly([(150 + k * 250 - 20, 218), (150 + k * 250 + 20, 218), (150 + k * 250, 248)], '#fff6e0') + poly([(150 + k * 250 - 16, 150), (150 + k * 250 + 16, 150), (150 + k * 250, 230)], '#7a4fc9')
    + T(150 + k * 250, 420, n, 't') + T(150 + k * 250, 460, w, 's') for k, (n, w, c) in enumerate(LOCKCELLS)) + T(400, 560, 'the same key fits a lock on each cell', 's'))

# ---------- Organs inside ----------
def stopwatch(x, y, r): return rect(x - 12, y - r - 28, 24, 28, '#c9ced8', 4) + circ(x, y, r, '#fff') + thin(x, y, x + r * .5, y - r * .6, INK, 5) + circ(x, y, 7, INK)
put(ORG4, 'term.1', title('Counting heartbeats') + stopwatch(180, 310, 110) + heart(430, 310, 1.2) + rect(560, 250, 160, 120, '#fff', 12) + big(640, 340, 84, 80) + T(640, 410, 'in a minute', 's'))
put(ORG4, 'term.3', title("The heart's own starter patch") + heart(400, 320, 3) + circ(330, 235, 32, '#ffe680') + ''.join(f'<circle cx="330" cy="235" r="{r}" fill="none" stroke="#f2a516" stroke-width="4"/>' for r in (50, 70, 90)) + T(250, 150, 'natural pacemaker', 's', 'end') + thin(260, 150, 310, 205, INK, 2))
def chest(x, y, domed):
    w = 120 if domed else 140
    dome = f'M{x-w+20},{y+150} Q{x},{y+(70 if domed else 150)} {x+w-20},{y+150} L{x+w-20},{y+175} L{x-w+20},{y+175}Z'
    return (path(f'M{x-w},{y-150} Q{x},{y-190} {x+w},{y-150} L{x+w},{y+175} L{x-w},{y+175}Z', '#fff1e0') + path(f'M{x-w+30},{y-130} Q{x},{y-165} {x+w-30},{y-130} L{x+w-30},{y+(90 if domed else 140)} Q{x},{y+(30 if domed else 140)} {x-w+30},{y+(90 if domed else 140)}Z', '#f4b6c6') + path(dome, '#d6402b'))
put(ORG4, 'term.9', title('The diaphragm: a dome of muscle') + chest(400, 300, True) + T(560, 450, 'diaphragm', 't', 'start') + thin(550, 440, 500, 420, INK, 2) + T(560, 250, 'lungs', 't', 'start'))
put(ORG4, 'expl.5', title('Breathing in and out') + chest(220, 300, False) + T(220, 530, 'in: flat, ribs lifted') + chest(580, 300, True) + T(580, 530, 'out: domed'))
CHAIN = '#e8857a'
put(ORG4, 'term.13', title('Heart muscle: branching, joined fibres') + tubePts([(80, 300), (720, 300)], 56, CHAIN) + tubePts([(300, 300), (400, 400), (720, 400)], 46, CHAIN) + tubePts([(500, 300), (580, 200), (720, 200)], 46, CHAIN)
    + ''.join(thin(x, 272, x, 328, INK, 9) for x in (200, 300, 420, 540, 640)) + ''.join(thin(x, 377, x, 423, INK, 9) for x in (480, 600)) + ''.join(thin(x, 177, x, 223, INK, 9) for x in (620,)) + T(400, 540, 'dark bars: where fibres join end to end', 's'))
def climb(t): return 70 + 80 * (1 - math.exp(-t / 60)) + 20 * (1 - math.exp(-t / 300))
put(ORG4, 'expl.3', title('Pulse after the brake lets go') + graph(100, 520, 640, 380, 'time', 'pulse rate') + wl([(110 + t, 480 - (climb(t) - 70) * 1.4 - 20) for t in range(0, 600, 6)], RED, 7) + T(250, 420, 'brake lets go', 's', 'start') + T(560, 200, 'gas pedal', 's'))
put(ORG4, 'expl.4', title('A wave runs down a rope, and an artery') + wl([(60 + i, 160 - (50 * math.sin(i / 30) if 100 < i < 290 else 0)) for i in range(0, 681, 4)], BROWN, 8) + arrow(500, 110, 650, 110) + T(300, 240, 'flick one end: a ripple travels', 's')
    + path('M60,365 L380,365 Q450,325 520,365 L740,365 L740,435 L520,435 Q450,475 380,435 L60,435Z', '#ef7a62') + arrow(560, 480, 690, 480) + T(400, 540, 'each heartbeat: a stretch wave runs along the wall', 's'))

# ---------- Vertebrate senses ----------
def sector(cx, cy, r, a0, a1, col):
    (x0, y0), (x1, y1) = pol(cx, cy, r, a0), pol(cx, cy, r, a1)
    return f'<path d="M{cx},{cy} L{x0:.0f},{y0:.0f} A{r},{r} 0 {1 if a1 - a0 > 180 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{col}" opacity=".6"/>'
def birdTop(x, y, body, wing):
    return el(x, y + 60, 38, 70, body) + el(x - 46, y + 60, 16, 52, wing, 10) + el(x + 46, y + 60, 16, 52, wing, -10) + circ(x, y, 28, body) + poly([(x - 8, y - 22), (x + 8, y - 22), (x, y - 50)], '#f2a516') + dot(x - 14, y - 6, 4) + dot(x + 14, y - 6, 4)
def eyeViews(x, y, side, overlap, name, body, wing):
    return sector(x, y, 170, -side, -overlap, '#9ad0f0') + sector(x, y, 170, overlap, side, '#9ad0f0') + sector(x, y, 170, -overlap, overlap, '#7ab648') + birdTop(x, y, body, wing) + T(x, 575, name)
put(VER, 'term.10', title('How far around can they see?') + eyeViews(200, 350, 160, 15, 'pigeon: wide view', '#9aa0b0', '#7a8090') + eyeViews(600, 350, 55, 35, 'owl: narrow view', '#c9a070', '#a9794a'))
put(VER, 'expl.6', title('Wide view or big overlap') + eyeViews(200, 350, 160, 15, 'pigeon: wide, small overlap', '#9aa0b0', '#7a8090') + eyeViews(600, 350, 55, 35, 'owl: narrow, big overlap', '#c9a070', '#a9794a') + T(200, 100, 'blue: one eye', 's') + T(600, 100, 'green: both eyes', 's'))
def fish(x, y, s=1):
    b = poly([(-110, 0), (-165, -45), (-165, 45)], '#9fb4c8') + el(0, 0, 120, 55, '#c9d3de') + circ(78, -10, 9, '#fff') + dot(80, -10, 4)
    return g(b + dots([(-80 + k * 22, 6) for k in range(9)], 3.5, INK), x, y, s)
def ripples(cx, cy, rs): return ''.join(f'<path d="M{cx-r},{cy} A{r},{r * .5} 0 0 0 {cx+r},{cy}" fill="none" stroke="{BLUE}" stroke-width="5"/>' for r in rs)
put(VER, 'term.3', title('A fish feels ripples along her side') + thin(0, 230, 800, 230, BLUE, 5) + el(200, 195, 14, 8, '#3b3b3b') + ripples(200, 230, (50, 100, 150, 190)) + fish(520, 400, 1.2) + T(520, 500, 'row of tiny sensors', 's') + arrow(330, 300, 400, 360))
put(VER, 'expl.1', title('The lateral line feels water move') + fish(400, 300, 1.8) + ''.join(arrow(x, 120, x + 20, 200) for x in (230, 330, 430, 530)) + T(400, 100, 'moving water') + T(400, 520, 'dots along her side: the lateral line', 's'))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
