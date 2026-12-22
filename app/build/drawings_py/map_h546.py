"""Code-drawn everyday objects, set-ups and diagrams (batch h546): spot-it pictures and set-up cards.
python3 app/build/drawings_py/map_h546.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h480 as H
from l45_h320 import T, pts, INK, RED, ORG, YEL, BLUE, NIGHT
from insects_l3 import wrap
rect, circ, poly, elp, pth, ln, txt, plain, title, tick, cross, sun, table = H.rect, H.circ, H.poly, H.elp, H.pth, H.ln, H.txt, H.plain, H.title, H.tick, H.cross, H.sun, H.table
W = '#ffffff'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def sky_stars(n, seed, x0, y0, x1, y1, rmax=2.4):
    r = random.Random(seed); return ''.join(f'<circle cx="{r.uniform(x0, x1):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.uniform(.8, rmax):.1f}" fill="#fff6e0"/>' for _ in range(n))
def hill(base, col='#1b2a2a', peak=420, x0=0, x1=800):
    return f'<path d="M{x0},600 L{x0},{base} C{x0+150},{peak} {x0+350},{peak-10} {(x0+x1)/2+60},{base-20} C{x1-200},{peak+30} {x1-80},{peak+20} {x1},{base} L{x1},600Z" fill="{col}"/>'
def tumbler(x, y, w, h, fill, level=.8, sw=4):
    top = y + h * (1 - level)
    return (f'<path d="M{x-w/2},{top} L{x-w/2+6},{y+h} L{x+w/2-6},{y+h} L{x+w/2},{top}Z" fill="{fill}" stroke="none"/>'
            f'<path d="M{x-w/2},{y} L{x-w/2+6},{y+h} L{x+w/2-6},{y+h} L{x+w/2},{y}" fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>' + ln(x - w / 2, y, x + w / 2, y, INK, sw))

U = 'sci.states.dissolving.L5'
cols = ['#8a6a44', '#a98a62', '#c9b48e', '#e3d8bf', '#eef6f8']
b = rect(40, 250, 720, 20, '#c9a778', 4)
for i, c in enumerate(cols):
    x = 110 + i * 145
    b += tumbler(x, 140, 90, 110, c, .85) + txt(x, 310, str(i), 30) + txt(x, 340, 'muddy' if i == 0 else 'clear' if i == 4 else '', 19)
b += ln(60, 380, 740, 380, INK, 3) + txt(400, 430, 'the same water, left to settle: muddy to clear', 22) + txt(400, 470, 'the mark under each tumbler is your score, 0 to 4', 20)
put(U, 'setup.ch1.2', b + title('A row of tumblers, scored 0 to 4'))

U = 'sci.states.expanding-when-hot.L4'
b = rect(80, 90, 640, 400, W, 6)
b += ln(130, 440, 680, 440, INK, 4) + ln(130, 440, 130, 120, INK, 4)
b += ''.join(ln(130, y, 680, y, '#dce0ea', 1.5) for y in (150, 220, 290, 360))
curve = 'M130,400 C230,360 300,200 400,150 C470,120 520,200 570,310 C610,390 650,420 680,430'
b += pth(curve, 'none', 6, 'style="stroke:#d7263d"')
b += plain(130, 475, 'morning', 20) + plain(400, 475, 'afternoon', 20) + plain(670, 475, 'night', 20)
b += plain(100, 300, 'size', 20, extra='transform="rotate(-90 100 300)"') + txt(400, 530, 'time of day', 22)
put(U, 'setup.p1.2', b + title('Size through a day: up, then down'))

# --- the same cup with a thinner and thinner stream
U = 'sci.states.solids-liquids-gases.L4'
b = ''
for i, (w, name) in enumerate(((22, 'a steady stream'), (11, 'thinner'), (4, 'a thread'))):
    x = 140 + i * 260
    b += rect(x - 55, 120, 110, 140, '#cfe8f5', 4, 6) + rect(x - 55, 160, 110, 100, '#7cc3ec', 4, 6)
    b += f'<path d="M{x-24},{100} q-30,10 -26,40" fill="none" stroke="{INK}" stroke-width="4"/>'
    b += rect(x - 55 + 85 - 0, 232, 0.1, 0.1, 'none', 0)
    b += f'<path d="M{x+55},235 L{x+75},235 L{x+75},{235+0}" fill="none" stroke="none"/>'
    b += f'<path d="M{x+52},244 L{x+82},250 L{x+82},258 L{x+52},258Z" fill="#cfe8f5" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    b += f'<rect x="{x+82-w/2}" y="256" width="{w}" height="250" fill="#7cc3ec"/>'
    b += rect(x + 82 - 50, 500, 100, 16, '#c9a778', 4) + txt(x, 556, name, 22)
put(U, 'setup.a4.2', b + title('The same cup, a thinner stream each time'))

# --- old television with snow, radio dial
U = 'sci.story-of-universe.big-bang.L4'
r = random.Random(3)
b = rect(60, 130, 380, 300, '#8a5a2a', 5, 18) + rect(85, 155, 250, 250, '#2b2f3a', 4, 14)
b += ''.join(f'<rect x="{r.randint(88,330)}" y="{r.randint(158,400)}" width="{r.choice([3,4,6])}" height="{r.choice([2,3])}" fill="{r.choice(["#fff","#bbb","#888","#ddd"])}"/>' for _ in range(900))
b += circ(385, 210, 22, '#c9a778', 4) + circ(385, 290, 22, '#c9a778', 4) + ln(385, 210, 385, 195, INK, 3) + ln(385, 290, 395, 278, INK, 3)
b += ln(160, 430, 130, 470, INK, 6) + ln(340, 430, 370, 470, INK, 6) + ln(200, 130, 150, 70, INK, 4) + ln(260, 130, 330, 70, INK, 4)
b += rect(500, 250, 240, 160, '#c0584a', 5, 14) + rect(520, 270, 130, 50, '#f3e8c8', 4, 6) + ln(535, 295, 635, 295, INK, 2) + ln(590, 275, 590, 315, RED, 4)
b += ''.join(ln(535 + 20 * k, 285, 535 + 20 * k, 305, INK, 2) for k in range(6))
b += circ(690, 295, 24, '#e3d3a0', 4) + circ(580, 370, 24, '#e3d3a0', 4) + ''.join(ln(520 + 14 * k, 395, 590 + 14 * k, 395, '#8a3a2e', 3) for k in range(0, 1))
b += ln(520, 345, 650, 345, '#8a3a2e', 3) + ln(520, 358, 650, 358, '#8a3a2e', 3) + ln(520, 371, 560, 371, '#8a3a2e', 3)
b += ln(700, 250, 760, 160, INK, 4)
b += txt(250, 520, 'an old television with no channel: snow', 22) + txt(620, 450, 'a radio dial', 22)
put(U, 'spot.2', b + title('Snow on a screen, a dial beside it'))

# --- three sheets ruled in four boxes
U = 'sci.story-of-universe.fate-of-universe.L5'
b = ''
for i in range(3):
    x = 40 + i * 255
    b += rect(x, 130, 225, 330, W, 4, 6) + rect(x + 22, 270, 181, 56, 'none', 3.5)
    b += ''.join(ln(x + 22 + 181 / 4 * k, 270, x + 22 + 181 / 4 * k, 326, INK, 3.5) for k in (1, 2, 3))
    b += txt(x + 112, 175, 'Sheet ' + str(i + 1), 24)
b += txt(400, 520, 'plain paper, each sheet ruled into four boxes in a row', 22)
put(U, 'setup.a2.0', b + title('Three sheets, four boxes each'))

# --- milky band over hills
U = 'sci.story-of-universe.galaxies-and-big-bang.L3'
b = rect(0, 0, 800, 600, '#14183a', 0, 0).replace(f'stroke="{INK}"', 'stroke="none"') + sky_stars(110, 5, 5, 5, 795, 440)
band = ''.join(f'<ellipse cx="{400+dx}" cy="{230}" rx="{300-abs(dx)*.1}" ry="{ry}" fill="#e8e4f4" fill-opacity="{op}" transform="rotate(-28 400 230)"/>' for dx, ry, op in ((0, 70, .08), (0, 48, .1), (0, 30, .12), (0, 16, .14)))
put(U, 'spot.0', b.replace('<circle', '<circle', 1) + band + sky_stars(40, 9, 150, 90, 650, 380, 1.6) + hill(520, '#0c1214', 470) + txt(400, 580, 'a faint milky band, a dark sky, away from city lights', 20).replace('#fff6e0', '#14183a').replace(f'fill:{INK}', 'fill:#fff6e0'))
b = rect(0, 0, 800, 600, '#14183a', 0, 0).replace(f'stroke="{INK}"', 'stroke="none"') + sky_stars(90, 11, 5, 5, 795, 440)
b += '<ellipse cx="520" cy="190" rx="92" ry="30" fill="#e8e4f4" fill-opacity=".10" transform="rotate(-25 520 190)"/><ellipse cx="520" cy="190" rx="62" ry="19" fill="#e8e4f4" fill-opacity=".16" transform="rotate(-25 520 190)"/><ellipse cx="520" cy="190" rx="26" ry="8" fill="#fff6e0" fill-opacity=".5" transform="rotate(-25 520 190)"/>'
put(U, 'spot.1', b + hill(500, '#0c1214', 440) + txt(400, 575, 'a tiny oval smudge among the stars', 20).replace('#fff6e0', '#14183a').replace(f'fill:{INK}', 'fill:#fff6e0'))

# --- kolam
U = 'sci.story-of-universe.galaxies.L3'
b = rect(60, 100, 680, 400, '#d9cdb4', 4, 8)
dots = [(400 + dx * 60, 300 + dy * 60) for dy in range(-2, 3) for dx in range(-(3 - abs(dy)) , 4 - abs(dy)) if (dx + dy) % 2 == 0]
dots = [(400 + dx * 56, 300 + dy * 56) for dy in range(-3, 4) for dx in range(-4, 5) if (dx + dy) % 2 == 0 and abs(dx) + abs(dy) <= 4]
lines = ''
for x, y in dots:
    lines += f'<path d="M{x},{y-48} Q{x+28},{y-28} {x+48},{y} Q{x+28},{y+28} {x},{y+48} Q{x-28},{y+28} {x-48},{y} Q{x-28},{y-28} {x},{y-48}Z" fill="none" stroke="#fff6e0" stroke-width="5" stroke-linejoin="round"/>' if False else ''
b += ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff6e0"/>' for x, y in dots)
# loop around each dot ring: simple petals around the centre
for k in range(4):
    a = k * math.pi / 2
    cx, cy = 400 + 100 * math.cos(a), 300 + 100 * math.sin(a)
    b += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="46" ry="24" fill="none" stroke="#fff6e0" stroke-width="6" transform="rotate({math.degrees(a):.0f} {cx:.0f} {cy:.0f})"/>'
b += f'<ellipse cx="400" cy="300" rx="30" ry="30" fill="none" stroke="#fff6e0" stroke-width="6"/>'
b += txt(400, 540, 'a kolam of white powder: dots up close, smooth lines from far', 21)
put(U, 'spot.3', b + title('A kolam on a doorstep'))

# --- hot air balloon at dawn
U = 'sci.states.floating-and-sinking.L4'
b = '<defs><linearGradient id="dw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f7fc4"/><stop offset=".55" stop-color="#f3a6a0"/><stop offset="1" stop-color="#ffd98a"/></linearGradient></defs>'
b += '<rect width="800" height="600" fill="url(#dw)"/>' + circ(600, 395, 50, '#ffe38a', 0) + sky_stars(14, 4, 20, 20, 400, 150, 1.4)
for i, (y, c) in enumerate(((410, '#8fcf6a'), (450, '#6fb552'), (500, '#9fd77a'), (550, '#7cc35c'))):
    b += f'<path d="M0,{y} Q400,{y-24} 800,{y-6} L800,600 L0,600Z" fill="{c}" stroke="{INK}" stroke-width="3"/>'
b += ''.join(ln(60 + 130 * k, 520, 140 + 160 * k, 600, '#5fa043', 3) for k in range(6))
bx, by = 300, 190
b += f'<path d="M{bx},{by-130} C{bx-120},{by-130} {bx-125},{by+20} {bx-40},{by+80} L{bx+40},{by+80} C{bx+125},{by+20} {bx+120},{by-130} {bx},{by-130}Z" fill="#e8593b" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M{bx},{by-130} C{bx-50},{by-90} {bx-50},{by} {bx-20},{by+80} L{bx+20},{by+80} C{bx+50},{by} {bx+50},{by-90} {bx},{by-130}Z" fill="#f6c744" stroke="{INK}" stroke-width="4"/>'
b += ln(bx - 36, by + 82, bx - 22, by + 142, INK, 3.5) + ln(bx + 36, by + 82, bx + 22, by + 142, INK, 3.5) + rect(bx - 28, by + 142, 56, 40, '#c9a06a', 4, 4) + ln(bx - 28, by + 158, bx + 28, by + 158, INK, 2.5) + ln(bx - 28, by + 170, bx + 28, by + 170, INK, 2.5)
b += txt(400, 580, 'a hot air balloon with its basket, rising over fields at dawn', 20)
put(U, 'spot.6', b + T(400, 40, 'Up it floats, over the fields', 't').replace(INK, INK))

# --- card above a tray on two stacks of books
U = 'sci.the-very-small.balls-and-ripples.L3'
def books(x, y, n, w=110):
    s = ''; cs = ['#4a6fa5', '#c0584a', '#5fae4a', '#f2a516', '#8a5a9a']
    for k in range(n): s += rect(x - w / 2, y - 26 * (k + 1), w + (k % 2) * 8, 26, cs[k % 5], 3.5, 2) + ln(x - w / 2 + 8, y - 26 * k - 13, x + w / 2 - 6, y - 26 * k - 13, '#fff6e0', 2)
    return s
b = rect(30, 470, 740, 24, '#c9a778', 4) + books(170, 470, 5) + books(630, 470, 5)
b += f'<path d="M290,470 L300,430 L500,430 L510,470Z" fill="#cfd6e6" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + txt(400, 462, 'tray', 19)
b += rect(150, 330, 500, 10, '#f3e8c8', 4, 2) + txt(400, 318, 'card', 21)
b += ln(400, 340, 400, 428, INK, 3, '8 6')
b += rect(706, 340, 28, 130, '#f6c744', 3.5, 2) + ''.join(ln(706, 340 + 13 * k, 706 + (14 if k % 5 == 0 else 8), 340 + 13 * k, INK, 2) for k in range(1, 10))
b += txt(765, 410, '10 cm', 19) + txt(400, 540, 'two stacks of books hold the card 10 cm above the tray', 22)
put(U, 'setup.a2.1', b + title('A card held above a tray'))

# --- balance with packet and tiny heap
U = 'sci.the-very-small.particle-zoo.L5'
b = rect(385, 160, 30, 330, '#8a5a2a', 4, 4) + rect(300, 490, 200, 24, '#8a5a2a', 4, 6) + circ(400, 160, 14, '#c9ced9', 4)
b += ln(140, 160, 660, 160, INK, 8) + circ(400, 160, 10, '#c9ced9', 3)
for x in (140, 660):
    b += ln(x, 160, x - 55, 330, INK, 3) + ln(x, 160, x + 55, 330, INK, 3) + f'<path d="M{x-70},330 Q{x},350 {x+70},330Z" fill="#c9ced9" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += rect(100, 270, 80, 60, '#f3d9a0', 4, 4) + ln(100, 290, 180, 290, INK, 2.5) + txt(140, 258, 'packet', 21)
b += poly([(630, 330), (645, 316), (660, 308), (675, 316), (690, 330)], '#d8d2c0', 3) + ''.join(circ(640 + 10 * k, 324, 2.5, INK, 0) for k in range(5)) + txt(660, 292, 'tiny heap', 21)
put(U, 'setup.a1.2', b + title('A balance: packet and tiny heap'))

# --- alum lump and shaving brush on a shelf
U = 'sci.water.saving-water.L3'
b = rect(60, 380, 680, 26, '#a0693a', 5, 3) + rect(60, 406, 680, 14, '#7a4f2a', 4, 3) + rect(100, 100, 600, 280, '#e8dcc0', 3, 10).replace(f'stroke="{INK}"', 'stroke="#c9b48e"')
b += poly([(130, 380), (150, 322), (205, 296), (265, 318), (280, 380)], '#f4f8fb', 4) + ln(150, 322, 190, 340, '#b8c8d8', 2.5) + ln(205, 296, 200, 340, '#b8c8d8', 2.5) + ln(265, 318, 230, 345, '#b8c8d8', 2.5) + ln(190, 340, 200, 380, '#b8c8d8', 2.5)
b += rect(480, 296, 28, 84, '#8a5a2a', 4, 8) + rect(472, 270, 44, 34, '#c9ced9', 4, 4) + f'<path d="M470,272 C466,230 482,205 494,200 C506,205 522,230 518,272Z" fill="#e3d3a0" stroke="{INK}" stroke-width="4"/>' + ''.join(ln(478 + 8 * k, 270, 480 + 7 * k, 220, '#b59d5a', 2) for k in range(5))
b += txt(205, 465, 'a white crystal lump', 21) + txt(494, 465, 'a shaving brush', 21) + ''
put(U, 'spot.0', b + title('Two things on a barber\'s shelf'))

# --- 20 bottles with ticks on notebook page
U = 'sci.water.water-sources-and-uses.L3'
def bottle(x, y, s=1, col='#9bd3ef'):
    return f'<g transform="translate({x} {y}) scale({s})">' + rect(-6, -34, 12, 10, '#4aa3df', 2.5, 2) + f'<path d="M-6,-24 L-6,-16 C-6,-10 -16,-8 -16,0 L-16,28 Q-16,34 -10,34 L10,34 Q16,34 16,28 L16,0 C16,-8 6,-10 6,-16 L6,-24Z" fill="{col}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></g>'
b = H.notebook(40, 80, 720, 440)
for i in range(20):
    x, y = 100 + (i % 10) * 68, 190 + (i // 10) * 150
    b += bottle(x, y) + tick(x, y + 66, .7)
b += txt(400, 560, '20 small bottle drawings, a tick under each', 21)
put(U, 'setup.a6.1', b + title('Twenty bottles, ticked'))

# --- clothes on a balcony line blown sideways
U = 'sci.weather.weather.L3'
b = rect(0, 470, 800, 130, '#c9b48e', 0) + rect(0, 440, 800, 36, '#a0693a', 4, 2) + ''.join(ln(x, 476, x, 590, '#7a4f2a', 4) for x in range(40, 800, 60))
b += ln(30, 130, 770, 150, INK, 4) + ln(40, 130, 40, 440, INK, 6) + ln(760, 150, 760, 440, INK, 6)
for i, (x, c) in enumerate(((90, '#e8593b'), (205, '#4aa3df'), (320, '#f6c744'), (435, '#5fae4a'), (550, '#b45fc0'))):
    y0 = 135 + (x - 30) * .027
    h = 150 + (i % 2) * 40
    b += f'<path d="M{x-24},{y0} L{x+24},{y0} C{x+120},{y0+h*.35} {x+60},{y0+h*.7} {x+150},{y0+h} L{x+70},{y0+h+20} C{x+10},{y0+h*.7} {x+40},{y0+h*.4} {x-24},{y0+60}Z" fill="{c}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    b += rect(x - 6, y0 - 12, 12, 22, '#f3e8c8', 3, 2)
b += ''.join(f'<path d="M{60+k*30},{300+k*30} h70 M{110+k*30},{292+k*30} l16,8 l-16,8" fill="none" stroke="#6f8fc4" stroke-width="5" stroke-linecap="round" transform="translate(0 {k*0})"/>' for k in range(0))
b += ''.join(pth(f'M{x},{y} h90 l-14,-10 m14,10 l-14,10', 'none', 5, 'style="stroke:#6f8fc4"').replace(f'stroke="{INK}"', 'stroke="#6f8fc4"') for x, y in ((60, 360), (330, 400), (600, 380)))
put(U, 'spot.5', b + title('Clothes on the line, all blown one way'))

# --- wind turbines beside a highway
U = 'sci.weather.wind-and-air.L3'
b = '<rect width="800" height="600" fill="#bfe3f7"/>' + f'<path d="M0,330 C120,250 250,280 360,320 C500,250 640,270 800,310 L800,600 L0,600Z" fill="#8fbf7a" stroke="{INK}" stroke-width="4"/><path d="M0,380 C200,340 500,350 800,370 L800,600 L0,600Z" fill="#6fb552" stroke="{INK}" stroke-width="3"/>'
b += poly([(0, 520), (800, 440), (800, 600), (0, 600)], '#5b5f6a', 4) + ln(0, 560, 800, 512, '#f6f0c8', 5, '30 24')
for x, base, h, ang in ((160, 392, 210, 10), (400, 380, 170, 50), (610, 386, 190, 90)):
    b += poly([(x - 6, base), (x + 6, base), (x + 3, base - h), (x - 3, base - h)], '#f4f4f2', 3.5)
    for k in range(3):
        a = math.radians(ang + k * 120); L = h * .5
        b += poly([(x + math.cos(a) * 4, base - h + math.sin(a) * 4), (x + math.cos(a - .12) * L, base - h + math.sin(a - .12) * L), (x + math.cos(a + .06) * L, base - h + math.sin(a + .06) * L)], '#f4f4f2', 3)
    b += circ(x, base - h, 7, '#dcdcd6', 3.5)
b += plain(400, 585, 'white wind turbines in a row beside a highway', 20, '#fff6e0')
put(U, 'spot.3', b + title('Turbines beside the road'))

# --- potato with sprouts in a basket
U = 'sci.what-is-life.signs-of-life.L4'
b = '<path d="M130,330 L670,330 L640,520 Q400,550 160,520Z" fill="#d9b36a" stroke="#1f2440" stroke-width="5" stroke-linejoin="round"/>' + ''.join(ln(140 + 6 * k, 350 + 28 * k, 660 - 6 * k, 350 + 28 * k, '#a07a3a', 3) for k in range(6)) + ''.join(ln(190 + 70 * k, 335, 180 + 62 * k, 530, '#a07a3a', 3) for k in range(8))
b += rect(110, 316, 580, 26, '#c9a06a', 5, 8)
b += elp(400, 280, 120, 70, '#b88a52', 5, -8) + ''.join(circ(x, y, 5, '#6e4f2a', 2.5) for x, y in ((350, 270), (420, 300), (460, 250), (380, 320), (330, 300)))
for x, y, dx, dy in ((350, 270, -90, -110), (460, 250, 60, -130), (420, 300, 100, -60), (330, 300, -130, -30)):
    b += f'<path d="M{x},{y} q{dx*.3},{dy*.9} {dx},{dy}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M{x},{y} q{dx*.3},{dy*.9} {dx},{dy}" fill="none" stroke="#f1ead0" stroke-width="7" stroke-linecap="round"/>'
b += txt(400, 580, 'a potato in a basket: long pale sprouts grow from its eyes', 20)
put(U, 'spot.6', b + title('Pale sprouts from the eyes'))

# --- ten planks forming a ship
U = 'sci.what-is-real.consciousness.L4'
hs = [170, 135, 105, 85, 75, 75, 85, 105, 135, 170]
b = ''
for i, h in enumerate(hs):
    x = 80 + i * 64
    b += rect(x, 440 - h, 60, h, '#d9b36a', 4, 3) + ln(x + 10, 440 - h + 12, x + 10, 430, '#b88a52', 2) + txt(x + 30, 440 - h + 38, str(i + 1), 28)
b += ln(400, 150, 400, 365, '#8a5a2a', 7) + poly([(408, 160), (408, 340), (520, 340)], '#f3e8c8', 4) + f'<path d="M60,455 Q400,500 740,455" fill="none" stroke="#6f9fd0" stroke-width="5"/><path d="M80,480 Q400,525 720,480" fill="none" stroke="#6f9fd0" stroke-width="5"/>'
b += txt(400, 560, 'ten paper planks, numbered 1 to 10, laid in a row to make a ship', 21)
put(U, 'setup.a1.0', b + title('Ten planks make a ship'))

# --- steel tumbler with drops
def steel_tumbler(label, sub):
    b = rect(40, 470, 720, 20, '#c9a778', 4, 3) + f'<ellipse cx="400" cy="470" rx="140" ry="12" fill="#cfe8f5" stroke="{INK}" stroke-width="3"/>'
    b += f'<path d="M290,150 L315,470 L485,470 L510,150Z" fill="#d7dbe4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + f'<ellipse cx="400" cy="150" rx="110" ry="14" fill="#eef0f5" stroke="{INK}" stroke-width="5"/>'
    b += '<path d="M318,170 L338,455" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
    r = random.Random(7)
    for k in range(16):
        y = r.uniform(190, 430); xl, xr = 290 + (y - 150) * .0 + (y - 150) / 320 * 25, 510 - (y - 150) / 320 * 25
        x = r.uniform(xl + 28, xr - 28); h = r.uniform(10, 20)
        b += f'<path d="M{x:.0f},{y-h:.0f} Q{x+8:.0f},{y:.0f} {x:.0f},{y+8:.0f} Q{x-8:.0f},{y:.0f} {x:.0f},{y-h:.0f}Z" fill="#7cc3ec" stroke="{INK}" stroke-width="2.5"/>'
    for x, y1, y2 in ((345, 260, 450), (455, 300, 458)):
        b += f'<path d="M{x},{y1} L{x},{y2}" stroke="#7cc3ec" stroke-width="5" stroke-linecap="round" opacity=".9"/>'
    return b + txt(400, 540, label, 22) + txt(400, 575, sub, 19)
put('sci.air.air-around-us.L5', 'spot.3', steel_tumbler('a cold steel tumbler with drops on the outside', 'the drops run down; the steel was cold') + title('Drops on a cold tumbler'))
put('sci.changes.fire.L4', 'spot.2', steel_tumbler('a steel tumbler of iced water', 'the drops are on the outside') + title('Drops on the outside'))

# ====== batch 2 ======
def floor(y=470, col='#c9a778'): return rect(30, y, 740, 22, col, 4, 3)
# --- tin pot, tyre swing, painted bottle
U = 'sci.waste.reduce-reuse-recycle.L4'
b = ''
# tin pot with a plant-free soil top
b += f'<path d="M120,330 L135,450 L255,450 L270,330Z" fill="#d7dbe4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + ellp if False else ''
b += f'<path d="M120,330 L135,450 L255,450 L270,330Z" fill="#d7dbe4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + elp(195, 330, 75, 14, '#6e4f2a', 5) + ln(128, 390, 262, 390, '#9aa0b0', 3) + ln(140, 420, 253, 420, '#9aa0b0', 3)
b += '<path d="M180,325 q-10,-50 -35,-70 M195,325 q0,-60 10,-90 M210,325 q15,-40 45,-60" fill="none" stroke="#4f9a3c" stroke-width="7" stroke-linecap="round"/>' + elp(140, 252, 16, 8, '#6fb552', 3, -30) + elp(208, 232, 14, 8, '#6fb552', 3, 70) + elp(258, 262, 16, 8, '#6fb552', 3, 30)
# tyre swing
b += rect(330, 120, 240, 16, '#8a5a2a', 4, 3) + ln(440, 136, 440, 300, INK, 4) + ln(460, 136, 460, 300, INK, 4)
b += circ(450, 360, 62, '#3a3d4a', 5) + circ(450, 360, 28, '#fff6e0', 5)
b += ''.join(ln(450 + math.cos(a) * 36, 360 + math.sin(a) * 36, 450 + math.cos(a) * 58, 360 + math.sin(a) * 58, '#5a5e70', 3) for a in [k * math.pi / 8 for k in range(16)])
# painted bottle
b += f'<path d="M640,260 L640,300 C640,330 600,340 600,380 L600,440 Q600,452 612,452 L688,452 Q700,452 700,440 L700,380 C700,340 660,330 660,300 L660,260Z" fill="#9bd3ef" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + rect(638, 246, 24, 16, '#4aa3df', 4, 3)
b += circ(630, 400, 9, '#e8593b', 2.5) + circ(662, 385, 8, '#f6c744', 2.5) + circ(660, 425, 9, '#b45fc0', 2.5) + pth('M610,360 q15,-8 30,0 t30,0', 'none', 4, 'style="stroke:#4f9a3c"').replace(f'stroke="{INK}"', 'stroke="#4f9a3c"')
b += floor() + txt(195, 520, 'a tin plant pot', 21) + txt(450, 520, 'a tyre swing', 21) + txt(650, 520, 'a painted bottle', 21)
put(U, 'spot.1', b + title('Old things, used again'))

# --- high-ceilinged room with ventilators above doors
U = 'sci.air.fresh-air-in-the-house.L5'
b = rect(60, 70, 680, 440, '#efe3c2', 5) + rect(60, 70, 680, 40, '#d9c9a0', 4) + floor(490, '#b88a52')
b += ln(400, 70, 400, 150, INK, 4) + ''.join(poly([(400, 150), (400 + math.cos(a) * 110, 156 + math.sin(a) * 12), (400 + math.cos(a + .3) * 110, 156 + math.sin(a + .3) * 12)], '#8a5a2a', 3) for a in (0, 2.1, 4.2))
for x in (180, 520):
    b += rect(x, 280, 100, 210, '#a0693a', 5, 3) + rect(x + 14, 296, 72, 80, '#b88a52', 3, 2) + rect(x + 14, 392, 72, 80, '#b88a52', 3, 2) + circ(x + 84, 392, 5, '#e3d3a0', 2)
    b += rect(x + 15, 205, 70, 38, '#6a4a2a', 4, 2) + ''.join(ln(x + 22 + 10 * k, 211, x + 22 + 10 * k, 237, '#2b2f3a', 4) for k in range(6)) + txt(x + 50, 262, 'ventilator', 17)
b += txt(400, 560, 'a high ceiling, and small ventilators high up above the doors', 21)
put(U, 'spot.1', b + title('Ventilators above the doors'))

# --- top view: tree, circle, seats
U = 'sci.animal-behaviour.born-knowing.L5'
b = rect(60, 80, 680, 440, '#dcebc4', 4, 8) + circ(400, 300, 170, 'none', 5, 'stroke-dasharray="12 8"')
b += circ(400, 300, 62, '#4f9a3c', 5) + ''.join(circ(400 + math.cos(a) * 44, 300 + math.sin(a) * 44, 20, '#6fb552', 3.5) for a in [k * math.pi / 3 for k in range(6)]) + circ(400, 300, 10, '#8a5a2a', 3)
for k in range(10):
    a = k * 2 * math.pi / 10; x, y = 400 + math.cos(a) * 205, 300 + math.sin(a) * 205
    b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({math.degrees(a)+90:.0f})">' + rect(-24, -11, 48, 22, '#c9a06a', 3.5, 4) + '</g>'
b += txt(400, 310 + 6, '', 10) + txt(400, 400, 'tree', 20) + txt(400, 570, 'seats, all outside the circle', 21)
put(U, 'setup.c1.1', b.replace(txt(400, 400, 'tree', 20), txt(400, 318, 'tree', 20)) + title('Seen from above'))

# --- clay matka with steel lid and ladle on a stand
U = 'sci.basic-needs.basic-needs.L3'
b = ''
b += rect(150, 340, 300, 14, '#8a5a2a', 5, 3) + ''.join(ln(x, 354, x - 10 * (1 if x < 300 else -1), 500, '#8a5a2a', 9) for x in (180, 420)) + ln(176, 440, 424, 440, '#8a5a2a', 7)
b += f'<path d="M230,330 C190,300 170,250 190,205 C210,170 250,160 300,160 C350,160 390,170 410,205 C430,250 410,300 370,330Z" fill="#c9693a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M205,230 C240,250 360,250 395,230" fill="none" stroke="#8a3a2a" stroke-width="3"/><path d="M200,260 C240,285 360,285 400,260" fill="none" stroke="#8a3a2a" stroke-width="3"/>'
b += f'<path d="M232,160 Q300,135 368,160Z" fill="#d7dbe4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + circ(300, 134, 9, '#c9ced9', 4)
b += ln(470, 130, 520, 330, INK, 7) + f'<path d="M520,330 q10,-10 30,-4 q22,6 22,30 q-12,22 -40,16 q-18,-12 -12,-42Z" fill="#d7dbe4" stroke="{INK}" stroke-width="5"/>'
b += rect(480, 250, 180, 160, 'none', 0).replace(f'stroke="{INK}"', 'stroke="none"')
b += txt(300, 560, 'a clay matka with a steel lid', 21) + txt(560, 440, 'a long ladle', 21)
put(U, 'spot.0', b + title('A matka on its stand'))

# --- clay pot covered with a plate at night
U = 'sci.changes.kitchen-science.L2'
b = rect(0, 0, 800, 600, '#1e1436', 0).replace(f'stroke="{INK}"', 'stroke="none"') + sky_stars(40, 2, 20, 20, 780, 260, 2)
b += circ(660, 130, 40, '#fdf0c0', 0) + circ(680, 120, 34, '#1e1436', 0) 
b += rect(60, 330, 680, 22, '#8a5a2a', 5, 3) + rect(60, 352, 680, 14, '#5a3a1a', 4, 3)
b += f'<path d="M290,325 C240,300 230,240 270,205 C300,185 380,185 410,205 C450,240 440,300 390,325Z" fill="#c9693a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M262,205 L418,205 L408,196 L272,196Z" fill="#c9693a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + f'<ellipse cx="340" cy="192" rx="110" ry="14" fill="#f4f4f2" stroke="{INK}" stroke-width="5"/><ellipse cx="340" cy="190" rx="76" ry="8" fill="#e0e4ee" stroke="#9aa0b0" stroke-width="2"/>'
b += plain(400, 420, 'a small clay pot, covered with a plate, on a kitchen shelf at night', 21, '#fff6e0')
put(U, 'spot.1', b + plain(400, 40, 'The pot under its plate', 26, '#fff6e0', w=700))

# --- brass lamp with green patches
U = 'sci.chemistry.electrochemistry.L4'
b = f'<path d="M230,430 L570,430 L520,380 L280,380Z" fill="#c9a23a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + rect(235, 430, 330, 22, '#b88a28', 5, 4)
b += f'<path d="M300,380 C290,330 340,320 340,290 L460,290 C460,320 510,330 500,380Z" fill="#d8b24a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M340,290 C335,240 365,230 400,225 C435,230 465,240 460,290Z" fill="#d8b24a" stroke="{INK}" stroke-width="5"/>'
b += f'<path d="M455,265 C520,255 570,240 600,215 C620,200 628,230 600,248 C570,270 500,285 455,290Z" fill="#c9a23a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += f'<path d="M400,225 C395,190 380,170 400,150 C420,170 405,190 400,225Z" fill="#f6c744" stroke="{INK}" stroke-width="4"/>'
for x, y, rx, ry, a in ((310, 438, 20, 7, 0), (400, 442, 30, 8, 0), (500, 436, 22, 7, 0), (330, 392, 18, 8, -10), (470, 390, 20, 9, 10), (400, 300, 22, 8, 0), (370, 258, 14, 6, 20), (560, 246, 16, 6, -20)):
    b += elp(x, y, rx, ry, '#4aa58a', 0, a)
b += txt(400, 510, 'an old brass lamp: green patches in the folds of its base', 21) + txt(400, 548, '', 10)
put(U, 'spot.3', b + title('Green patches on brass'))

# --- iodised salt packet
U = 'sci.chemistry.elements.L4'
b = rect(60, 380, 680, 22, '#a0693a', 5, 3) + rect(60, 402, 680, 14, '#7a4f2a', 4, 3)
b += f'<path d="M300,380 L290,150 Q400,130 510,150 L500,380Z" fill="#f4f8fb" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + poly([(290, 150), (510, 150), (500, 130), (300, 130)], '#cfd6e6', 4)
b += rect(310, 190, 180, 70, '#4aa3df', 4, 6) + plain(400, 218, 'SALT', 28, '#ffffff', w=800) + plain(400, 248, 'iodised', 22, '#ffffff', w=700)
b += f'<ellipse cx="400" cy="233" rx="104" ry="52" fill="none" stroke="#d7263d" stroke-width="6" transform="rotate(-4 400 233)"/>'
b += circ(400, 320, 24, 'none', 0) + ''.join(circ(360 + 14 * k, 320 + (k % 2) * 10, 3, '#cfd6e6', 0) for k in range(7))
b += txt(400, 470, 'a packet of salt on the kitchen shelf, the word "iodised" circled', 21)
put(U, 'spot.1', b + title('Read the packet'))

# --- coir rope coil
U = 'sci.chemistry.polymers.L4'
b = rect(30, 440, 740, 130, '#a0693a', 5, 2) + ''.join(ln(30, 470 + 30 * k, 770, 470 + 30 * k, '#7a4f2a', 3) for k in range(3))
b += ''.join(f'<ellipse cx="400" cy="{400 - 18 * k}" rx="{200 - 14 * k}" ry="{54 - 4 * k}" fill="#b8844a" stroke="{INK}" stroke-width="5"/>' for k in range(4))
b += f'<ellipse cx="400" cy="{400-18*4}" rx="{200-14*4}" ry="{54-16}" fill="#8a6a3a" stroke="{INK}" stroke-width="5"/>'
for k in range(4):
    for j in range(-6, 7):
        x = 400 + j * (26 - 2 * k) * 1.0; yy = 400 - 18 * k + (54 - 4 * k) * math.sqrt(max(0, 1 - ((x - 400) / (200 - 14 * k)) ** 2))
        b += ln(x - 4, yy - 12, x + 6, yy + 4, '#6e4f2a', 3.5)
b += f'<path d="M595,420 C650,430 700,450 740,500" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M595,420 C650,430 700,450 740,500" fill="none" stroke="#b8844a" stroke-width="15" stroke-linecap="round"/><path d="M595,420 C650,430 700,450 740,500" fill="none" stroke="#6e4f2a" stroke-width="15" stroke-linecap="round" stroke-dasharray="4 10"/>'
b += txt(400, 600 - 14, '', 10) + plain(400, 530, 'a coil of brown coir rope on a jetty: twisted strands', 21, '#fff6e0', w=700)
put(U, 'spot.1', b + title('Twisted strands of coir'))

# --- rusty iron gate
U = 'sci.chemistry.reaction-energy.L4'
b = rect(60, 100, 680, 420, '#e0d6bc', 0).replace(f'stroke="{INK}"', 'stroke="none"')
b += rect(80, 90, 50, 440, '#3b4a7a', 5, 3) + rect(670, 90, 50, 440, '#3b4a7a', 5, 3) + rect(130, 140, 540, 22, '#3b4a7a', 4, 3) + rect(130, 450, 540, 22, '#3b4a7a', 4, 3)
b += ''.join(rect(160 + 56 * k, 162, 16, 288, '#3b4a7a', 4, 3) + poly([(160 + 56 * k, 162), (168 + 56 * k, 138), (176 + 56 * k, 162)], '#3b4a7a', 3) for k in range(10))
r = random.Random(4)
for x, y, rx, ry in ((105, 200, 14, 40), (700, 420, 16, 30), (300, 150, 40, 8), (500, 460, 50, 9), (216, 300, 8, 28), (552, 260, 8, 34), (330, 400, 8, 24), (105, 460, 14, 22), (610, 150, 36, 8)):
    b += elp(x, y, rx, ry, '#b4562a', 0) + elp(x + 3, y + 2, rx * .55, ry * .55, '#8a3a1a', 0)
for k in range(30):
    x, y = r.uniform(140, 660), r.uniform(150, 460); b += circ(x, y, r.uniform(2, 4), '#c9693a', 0)
b += plain(400, 565, 'an iron gate: chipped paint and brown rust patches after rain', 21)
put(U, 'spot.0', b + title('Rust on an old gate'))

# --- two cards flipped
U = 'sci.chemistry.reaction-speed.L3'
b = ''
for x, t, c in ((70, 'Under a minute', '#cfe8f5'), (430, 'Months', '#f3e0b0')):
    b += rect(x, 150, 300, 300, c, 5, 14) + rect(x + 14, 164, 272, 272, 'none', 0).replace(f'stroke="{INK}"', 'stroke="none"') + plain(x + 150, 315, t, 32, w=800)
    b += ln(x + 40, 200, x + 260, 200, INK, 3) + ln(x + 40, 410, x + 260, 410, INK, 3)
b += txt(220, 500, 'flipped: the back of card 1', 21) + txt(580, 500, 'flipped: the back of card 2', 21)
put(U, 'setup.g1.1', b + title('The same two cards, turned over'))

# --- tower with antenna boxes on a building
U = 'sci.community.transport-and-communication.L3'
b = '<rect width="800" height="600" fill="#bfe3f7"/>' + rect(120, 400, 560, 150, '#c9c1ae', 5, 2) + rect(120, 380, 560, 24, '#a79e88', 5, 2)
b += ''.join(rect(150 + 70 * c, 425 + 60 * r_, 40, 40, '#9ad0e8', 3.5, 2) for c in range(7) for r_ in range(2))
x = 400
for k in range(7):
    y1, y2 = 380 - 40 * k, 380 - 40 * (k + 1); w1, w2 = 70 - 7 * k, 70 - 7 * (k + 1)
    b += ln(x - w1 / 2, y1, x - w2 / 2, y2, INK, 5) + ln(x + w1 / 2, y1, x + w2 / 2, y2, INK, 5) + ln(x - w1 / 2, y1, x + w2 / 2, y2, INK, 3) + ln(x + w1 / 2, y1, x - w2 / 2, y2, INK, 3) + ln(x - w2 / 2, y2, x + w2 / 2, y2, INK, 4)
for yy in (130, 170, 210):
    b += rect(x - 52, yy, 22, 30, '#d7dbe4', 3.5, 3) + rect(x + 30, yy, 22, 30, '#d7dbe4', 3.5, 3)
b += ln(x, 100, x, 70, INK, 5)
b += plain(400, 590, 'a tall metal tower on a city building, flat grey boxes near the top', 19)
put(U, 'spot.3', b + title('The tower on the roof'))

# ====== batch 3 ======
# --- rooftop water tank with float
U = 'sci.electricity.switches.L4'
b = rect(30, 500, 740, 70, '#b9b4a6', 5, 2) + ln(30, 530, 770, 530, '#8f8a7c', 3)
b += rect(230, 150, 260, 200, '#d6ecf7', 5, 10) + rect(230, 232, 260, 118, '#7cc3ec', 5, 8) + ln(238, 232, 482, 232, '#fff', 4, '16 10')
b += rect(220, 130, 280, 28, '#5a5e70', 5, 6) + rect(240, 350, 240, 20, '#b9b4a6', 4, 3) + rect(250, 370, 24, 130, '#8f8a7c', 4, 2) + rect(446, 370, 24, 130, '#8f8a7c', 4, 2)
b += rect(500, 70, 14, 20, 'none', 0).replace(f'stroke="{INK}"', 'stroke="none"') + ln(260, 190, 330, 235, INK, 7) + circ(260, 190, 8, '#c9ced9', 3.5) + circ(340, 245, 24, '#f6c744', 4.5)
b += rect(560, 335, 26, 165, '#8f8a7c', 5, 3) + rect(480, 335, 90, 20, '#8f8a7c', 4, 3)
b += txt(630, 430, 'pipe down', 19, a='start') + txt(340, 290, 'float', 20) + txt(230, 115, '', 10)
b += txt(205, 180, 'arm', 20) + txt(360, 100, 'a tank on the rooftop', 22) + txt(400, 600 - 8, '', 10)
put(U, 'spot.2', b + title('A rooftop tank and its float'))

# --- fuse box
U = 'sci.electricity.circuits.L4'
b = rect(120, 140, 560, 330, '#c9ced9', 6, 14) + rect(150, 170, 500, 270, '#e7eaf1', 4, 8)
for k in range(8):
    x = 195 + k * 60; down = k == 5
    b += rect(x - 17, 220, 34, 120, '#2b2f3a', 4, 4) + (rect(x - 11, 290, 22, 44, '#f4f4f2', 3, 3) if down else rect(x - 11, 226, 22, 44, '#f4f4f2', 3, 3))
    b += plain(x, 380, str(k + 1), 20, w=700)
b += pth('M488,430 l0,40', 'none', 0) + txt(400, 520, 'a closed fuse box: a row of small switches, one pointing down', 21) + circ(400, 155, 6, '#9aa0b0', 3)
put(U, 'spot.4', b + title('The fuse box in the hall'))

# --- wet cloth in doorway
U = 'sci.energy.engines-and-fridges.L4'
b = rect(130, 70, 540, 440, '#f1e8cc', 5) + rect(190, 130, 420, 380, '#8fb7d8', 0).replace(f'stroke="{INK}"', 'stroke="none"') + rect(170, 110, 460, 400, 'none', 14, 0).replace('fill="none"', 'fill="none"').replace(f'stroke="{INK}"', 'stroke="#8a5a2a"').replace('stroke-width="4"', 'stroke-width="22"')
b += ln(190, 140, 610, 140, INK, 6)
b += f'<path d="M205,140 L595,140 L595,430 C560,450 520,420 480,445 C440,465 400,425 360,448 C320,470 280,430 240,450 C225,455 215,450 205,445Z" fill="#6f8fc4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
b += ''.join(f'<path d="M{x},150 C{x-8},250 {x+8},330 {x},430" fill="none" stroke="#4a6fa5" stroke-width="3"/>' for x in (260, 330, 400, 470, 540))
b += ''.join(f'<path d="M{x},{y} q-6,12 0,18 q6,-6 0,-18Z" fill="#7cc3ec" stroke="{INK}" stroke-width="2.5"/>' for x, y in ((250, 470), (420, 478), (520, 468)))
b += ''.join(pth(f'M{x},{y} h-70 l14,-10 m-14,10 l14,10', 'none', 5).replace(f'stroke="{INK}"', 'stroke="#6f8fc4"') for x, y in ((740, 260), (760, 320), (730, 380)))
b += txt(400, 560, 'a wet cloth hung in a doorway, a breeze blowing through it', 21)
put(U, 'spot.5', b + title('The wet cloth in the doorway'))

# --- brinjal baskets
U = 'sci.ecology.biodiversity.L4'
b = rect(40, 330, 720, 30, '#a0693a', 5, 3) + ''.join(rect(x, 360, 14, 140, '#7a4f2a', 4, 2) for x in (70, 716))
def basket(cx): return f'<path d="M{cx-110},300 L{cx-90},360 L{cx+90},360 L{cx+110},300Z" fill="#d9b36a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + ''.join(ln(cx - 100 + 18 * k, 308, cx - 84 + 16 * k, 356, '#a07a3a', 2.5) for k in range(12))
b += basket(160) + basket(400) + basket(640)
for k, (dx, dy) in enumerate(((-60, 0), (-20, -10), (20, 0), (60, -8), (-40, -30), (0, -34), (40, -28))):
    b += f'<g transform="translate({160+dx} {290+dy}) rotate({-20+k*7})"><path d="M-10,-30 C-26,-10 -22,24 -10,34 C4,40 14,28 12,6 C10,-12 6,-24 -10,-30Z" fill="#5b2a6a" stroke="{INK}" stroke-width="3.5"/><path d="M-12,-30 q8,-14 24,-6 q-10,6 -24,6Z" fill="#4f9a3c" stroke="{INK}" stroke-width="3"/></g>'
for k, (dx, dy) in enumerate(((-60, 0), (-20, -6), (20, 0), (60, -4), (-40, -32), (0, -34), (40, -30))):
    b += circ(400 + dx, 285 + dy, 25, '#7a3a8a', 4) + f'<path d="M{400+dx-14},{285+dy-22} q14,-14 28,0 q-14,6 -28,0Z" fill="#4f9a3c" stroke="{INK}" stroke-width="3"/>'
for k, (dx, dy) in enumerate(((-60, 0), (-20, 0), (20, 0), (60, 0), (-40, -30), (0, -32), (40, -30))):
    b += f'<g transform="translate({640+dx} {292+dy}) rotate({-8+k*4})"><ellipse cx="0" cy="0" rx="14" ry="30" fill="#bfe08a" stroke="{INK}" stroke-width="3.5"/><path d="M-12,-24 q12,-14 24,0 q-12,6 -24,0Z" fill="#4f9a3c" stroke="{INK}" stroke-width="3"/></g>'
b += txt(160, 410, 'long and purple', 21) + txt(400, 410, 'round and purple', 21) + txt(640, 410, 'small and green', 21)
b += txt(400, 560, 'a vegetable stall with three kinds of brinjal in separate baskets', 21)
put(U, 'spot.0', b + title('Three kinds of brinjal'))

# --- observation table 7 rows
U = 'sci.ecology.populations.L4'
tb, cell = table(130, 90, [180, 220, 180], 52, 8, None)
b = tb
for c, h in enumerate(('Day', 'Time', 'Count')): b += plain(*cell(0, c), h, 24, w=800)
for r_ in range(1, 8): b += plain(*cell(r_, 0), str(r_), 22)
b += txt(400, 560, 'seven rows for seven days: day, time and count', 21)
put(U, 'setup.p1.1', b.replace('None', '') + title('A table to fill in'))

# --- paper ball and tape measure
U = 'sci.electricity.storing-charge.L5'
b = rect(30, 400, 740, 24, '#c9a778', 4, 3)
b += circ(250, 372, 28, '#f4f4f2', 4.5) + ''.join(pth(f'M{250+d*8},{372+j*8} l{d*14},{j*6}' if False else f'M{250+d*8},{372+j*8} l{d*3},{j*2}', 'none', 2.5) for d, j in ((1, -1), (-1, 1), (2, 1), (-2, -1)))
b += ''.join(ln(130 - 20 * k, 360 + 12 * k, 190 - 10 * k, 360 + 12 * k, '#6f8fc4', 5) for k in range(3))
b += pth('M310,372 h110 l-14,-10 m14,10 l-14,10', 'none', 5).replace(f'stroke="{INK}"', 'stroke="#6f8fc4"')
b += rect(60, 440, 680, 50, '#f6c744', 4, 3) + ''.join(ln(60 + 17 * k, 440, 60 + 17 * k, 440 + (26 if k % 5 == 0 else 14), INK, 2) for k in range(1, 40)) + ''.join(plain(60 + 85 * k, 482, str(k * 5), 16, w=700) for k in range(1, 8))
b += txt(400, 540, 'a paper ball flies along the floor; a tape measure lies beside it', 21)
put(U, 'setup.a1.2', b + title('How far does the ball fly?'))

# --- two plates 10 beads each
U = 'sci.electricity.storing-charge.L5'
b = ''
cols = ['#e8593b', '#4aa3df', '#f6c744', '#5fae4a', '#b45fc0']
for cx in (170, 630):
    b += circ(cx, 290, 120, '#f4f4f2', 5) + circ(cx, 290, 92, 'none', 3)
    for k in range(10):
        x, y = cx - 72 + (k % 5) * 36, 250 + (k // 5) * 80
        b += circ(x, y, 13, cols[k % 5], 3.5)
b += rect(330, 180, 140, 220, '#ffffff', 4, 2) + ''.join(ln(345, 215 + 30 * k, 455, 215 + 30 * k, '#c9d8ee', 2) for k in range(6)) + txt(400, 150, 'paper', 21)
b += txt(170, 450, 'plate with 10 beads', 21) + txt(630, 450, 'plate with 10 beads', 21)
b += txt(400, 520, 'two plates, ten beads on each, a line of paper between', 21)
put(U, 'setup.a3.0', b + title('Two plates, ten beads each'))

# --- bats between apartment buildings at dusk
U = 'sci.day-night-seasons.day-and-night.L4'
b = '<defs><linearGradient id="du" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b3a7a"/><stop offset=".6" stop-color="#e58a8a"/><stop offset="1" stop-color="#ffc98a"/></linearGradient></defs><rect width="800" height="600" fill="url(#du)"/>'
for x, w, h in ((0, 240, 360), (560, 240, 400)):
    b += rect(x, 600 - h, w, h, '#2b2f4a', 0).replace(f'stroke="{INK}"', 'stroke="none"')
    b += ''.join(f'<rect x="{x+22+46*c}" y="{600-h+30+50*r_}" width="26" height="32" fill="{"#f6c744" if (c*3+r_*5)%4==0 else "#4a4f70"}"/>' for c in range(5) for r_ in range(int((h - 40) // 50)))
for x, y, s in ((330, 200, 1.0), (420, 150, .8), (500, 250, 1.1), (390, 300, .7), (300, 340, .9)):
    b += f'<g transform="translate({x} {y}) scale({s})"><path d="M0,0 C-10,-20 -40,-30 -62,-18 C-48,-12 -42,-2 -34,6 C-26,-2 -14,2 -6,12 L0,6 L6,12 C14,2 26,-2 34,6 C42,-2 48,-12 62,-18 C40,-30 10,-20 0,0Z" fill="#1b1d2e" stroke="#1b1d2e" stroke-width="3" stroke-linejoin="round"/><circle cx="-3" cy="-4" r="5" fill="#1b1d2e"/><circle cx="3" cy="-4" r="5" fill="#1b1d2e"/></g>'
put(U, 'spot.3', b + plain(400, 40, 'Small bats between the buildings', 26, '#fff6e0', w=700))

# --- konna tree with yellow bunches beside a Kerala house
U = 'sci.day-night-seasons.rhythms-of-nature.L3'
b = '<rect width="800" height="600" fill="#cfeaf7"/>' + rect(0, 470, 800, 130, '#8fcf6a', 4, 0)
b += rect(60, 340, 260, 130, '#f1e8cc', 5, 2) + poly([(40, 345), (190, 220), (340, 345)], '#b4562a', 5) + ''.join(ln(190 - 100 * (1 - k / 4) , 345 - 125 * (1 - k / 4) * 0 - k * 0, 190, 220, '#7a3a1a', 0) for k in range(0))
b += ''.join(ln(60 + 18 * k, 345 - (125 * (1 - abs(k - 7.5) / 8.3)) * .0 , 60 + 18 * k, 345, '#7a3a1a', 0) for k in range(0)) + rect(150, 390, 50, 80, '#8a5a2a', 4, 2) + rect(80, 380, 40, 40, '#9ad0e8', 3.5, 2) + rect(240, 380, 40, 40, '#9ad0e8', 3.5, 2)
b += rect(500, 250, 36, 225, '#8a5a2a', 5, 6) + ''.join(circ(x, y, r_, '#4f9a3c', 5) for x, y, r_ in ((440, 210, 70), (600, 210, 70), (520, 140, 80), (470, 270, 50), (580, 270, 50)))
r = random.Random(8)
for x in (420, 460, 500, 540, 580, 620, 480, 560):
    y0 = r.randint(210, 250); L = r.randint(70, 110)
    b += ln(x, y0, x, y0 + 8, '#4f9a3c', 3) + f'<path d="M{x},{y0+8} L{x},{y0+L}" stroke="#4f9a3c" stroke-width="3"/>' + ''.join(circ(x + (k % 2) * 6 - 3, y0 + 18 + k * 11, 6, '#ffd84a', 2.5) for k in range(int((L - 18) / 11)))
b += txt(400, 540, 'a tree hung with long yellow flower bunches, beside a house with a tiled roof', 21)
put(U, 'spot.3', b + title('Yellow bunches on the tree'))
