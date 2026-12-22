"""Code-drawn pictures (batch h552): 'Spot it around you' and set-up step pictures, single objects and simple set-ups.
python3 app/build/drawings_py/map_h552.py <out dir>; render with render_svg.js, add with app/build/add_drawing.py."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h480 as H
from l45_h320 import T, pts, arrowl, thickline, INK, OCEAN, RED, ORG, YEL, PURPLE, BLUE
from insects_l3 import wrap
rect, circ, poly, pth, ln, txt, plain, elp, tick, cross, pencil, table, W, CREAM, WATER, GREY, LGREY, PAPER = (
    H.rect, H.circ, H.poly, H.pth, H.ln, H.txt, H.plain, H.elp, H.tick, H.cross, H.pencil, H.table, '#ffffff', H.CREAM, H.WATER, H.GREY, H.LGREY, H.PAPER)
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def title(s): return T(400, 40, s, 't')
def lab(x, y, s, size=20, a='middle'): return txt(x, y, s, size, a=a)
def pointer(x1, y1, x2, y2): return arrowl([(x1, y1), (x2, y2)], INK, 3)
WOOD, WOOD2, STEEL, STEEL2, GLASS, TERRA = '#c98f55', '#a0693a', '#c9ced9', '#e6e9f0', '#dff1fb', '#d9774a'
def cpth(d, col, w=4, fill='none'): return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sc(b, k=1, dx=0, dy=0): return f'<g transform="translate({dx} {dy}) scale({k})">{b}</g>'
def gcol(x, y, r, col): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
def rr(x, y, w, h, fill, sw=4, rx=8): return rect(x, y, w, h, fill, sw, rx)

# ---- light in space: string and torch
U = 'sci.light.light-in-space.L4'
b = rr(30, 120, 740, 430, '#e3cfa6', 4, 10)
for k in range(1, 9): b += ln(30 + k * 82, 124, 30 + k * 82, 546, '#cdb88c', 2)
b += f'<polygon points="170,325 760,285 760,365" fill="#ffe680" fill-opacity=".55"/>'
b += cpth('M150,325 L760,325', '#7a5a3a', 5)
b += f'<g transform="translate(95 325)">' + rr(-20, -22, 72, 44, '#4a6fa5', 4, 8) + poly([(52, -22), (84, -34), (84, 34), (52, 22)], '#8fb3e0', 4) + rr(-2, -9, 26, 18, YEL, 3, 4) + '</g>'
b += lab(95, 395, 'torch') + lab(450, 295, 'string, straight along the floor') + lab(150, 262, 'pointing along the string', 18)
put(U, 'setup.a2.0', b + title('A torch and a long string'))

# ---- magnet on pencil
U = 'sci.magnets.poles.L5'
b = pencil(90, 240, 0, 330)
b += rr(420, 205, 230, 70, '#cfd5e0', 4, 4) + rect(420, 205, 115, 70, '#e8392b', 4) + rect(535, 205, 115, 70, '#3a6fd0', 4)
b += rect(396, 214, 46, 52, 'rgba(255,255,255,.55)', 2.5, 2) + rect(400, 222, 38, 36, 'none', 0)
for sx in (585, 615):
    for j in range(4):
        b += rr(sx - 12, 280 + j * 34, 24, 40, 'none', 3.5, 5) if False else pth(f'M{sx-11},{288+j*30} v26 h22 v-26', 'none', 4, f'stroke-opacity="1"').replace(INK, '#5a6070')
b += lab(300, 160, 'a pencil, with a magnet taped to its end') + pointer(420, 178, 420, 208)
b += lab(660, 440, 'staples hang in a chain') + lab(660, 466, 'from the magnet') + pointer(660, 405, 630, 380)
b += lab(250, 330, 'tape') + pointer(290, 315, 410, 262)
put(U, 'setup.ch1.1', b + title('A magnet on a pencil, picking up staples'))

# ---- cabinet with legs in water bowls
U = 'sci.making-things.design-and-build.L3'
b = rect(30, 500, 740, 70, '#e2d6bb', 0) + ln(30, 500, 770, 500, INK, 4)
b += rr(190, 150, 420, 260, WOOD, 4, 8) + rect(190, 128, 420, 28, WOOD2, 4)
for x in (200, 405): b += rr(x, 170, 195, 225, '#e0aa6c', 3.5, 4) + circ(x + (178 if x == 200 else 17), 285, 7, '#5b4a3a', 2)
for x in (210, 255, 300): b += ln(x, 195, x, 370, '#b97c42', 2.5) if False else ''
for x in (250, 340, 450, 540): b += ln(x, 195, x, 370, '#b97c42', 2.5)
for x in (215, 560):
    b += rect(x, 410, 26, 78, WOOD2, 4)
    b += pth(f'M{x-34},{488} h94 l-14,-0 q-5,34 -33,34 q-28,0 -33,-34z'.replace('-0 ', ' '), STEEL, 4) if False else ''
    cx = x + 13
    b += f'<path d="M{cx-52},482 L{cx+52},482 Q{cx+46},520 {cx},520 Q{cx-46},520 {cx-52},482Z" fill="{STEEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    b += f'<path d="M{cx-46},490 L{cx+46},490 Q{cx+42},500 {cx+30},504 L{cx-30},504 Q{cx-42},500 {cx-46},490Z" fill="{WATER}"/>' + rect(x, 410, 26, 76, WOOD2, 4)
    b += ln(cx - 52, 482, cx + 52, 482, INK, 4)
b += lab(400, 90, 'a wooden food cabinet', 22) + lab(170, 548, 'each leg stands in', 18) + lab(170, 572, 'a small steel bowl of water', 18)
b += pointer(190, 526, 215, 508)
b += lab(670, 450, 'water', 20) + pointer(660, 462, 585, 492)
put(U, 'spot.3', b + title('A cabinet with its legs in water'))

# ---- tablets strip back with expiry date
U = 'sci.microorganisms.germs.L4'
b = f'<g transform="rotate(-6 400 320)">' + rr(130, 190, 540, 260, '#dfe3ea', 4, 14) + rect(130, 190, 540, 56, '#f0f2f6', 4, 14)
for r in range(2):
    for c in range(5):
        x, y = 190 + c * 100, 310 + r * 70
        b += f'<ellipse cx="{x+3}" cy="{y+4}" rx="38" ry="22" fill="#b9bfcc"/>' + elp(x, y, 38, 22, '#eef0f5', 3.5)
b += ln(230, 266, 230, 440, '#b9bfcc', 2) if False else ''
b += plain(400, 228, 'EXP 08 / 2027', 30, '#2a2f4a', w=800) + '</g>'
b += pointer(660, 170, 590, 205) + lab(640, 150, 'printed expiry date') + lab(400, 520, 'the back of a strip of tablets', 21)
put(U, 'spot.3', b + title('Turn the strip over'))

# ---- water filter on counter
U = 'sci.microorganisms.parasites.L4'
b = rect(30, 470, 740, 100, '#d8cfbd', 4) + rect(30, 462, 740, 14, '#efe8d6', 3)
b += rr(260, 90, 230, 150, STEEL, 4, 14) + rr(250, 70, 250, 28, STEEL2, 4, 12) + circ(375, 62, 10, '#8a90a0', 3.5)
b += rr(240, 240, 270, 20, '#aeb4c4', 4, 4)
b += rr(255, 260, 240, 190, STEEL, 4, 14) + ln(280, 120, 280, 220, W, 6) + ln(285, 285, 285, 425, W, 6)
b += rr(366, 440, 18, 24, '#8a90a0', 3.5, 3) + rr(352, 448, 46, 14, '#6a7080', 3.5, 4) if False else ''
b += rect(495, 395, 50, 14, '#8a90a0', 3.5) + rect(536, 395, 14, 38, '#8a90a0', 3.5) + circ(500, 380, 14, '#d7263d', 3.5)
b += lab(620, 345, 'tap near the bottom', 20) + pointer(610, 358, 552, 400)
b += lab(160, 130, 'lid on top', 20) + pointer(215, 125, 248, 85)
b += lab(160, 300, 'steel filter', 20) + pointer(215, 315, 252, 345)
b += lab(400, 520, 'on a kitchen counter', 20)
put(U, 'spot.5', sc(b, 1, 0, 28) + title('A steel water filter'))

# ---- ten-row table of ticks and numbers
U = 'sci.mind.brain-habits.L4'
tb, cell = table(130, 70, [140, 200, 200], 40, 11, None)
b = tb + ''.join(plain(*cell(0, i), h, 22, w=800) for i, h in enumerate(('Day', 'Done?', 'Number')))
nums = (3, 4, 4, 6, 5, 7, 7, 8, 9, 9)
for r in range(1, 11):
    b += plain(*cell(r, 0), str(r), 22)
    x, y = cell(r, 1)
    b += tick(x, y, .7) if r not in (3, 6) else ''
    x, y = cell(r, 2); b += plain(x, y + 8, str(nums[r - 1]), 22)
put(U, 'setup.p1.2', b + title('Ten rows: a tick, then a number') + lab(400, 590, 'example numbers only: you fill in your own', 18))

# ---- wall clock with pendulum
U = 'sci.motion.swings-and-pendulums.L3'
b = rr(250, 40, 300, 540, WOOD, 4, 14) + rect(262, 50, 276, 150, WOOD2, 3.5, 10)
b += circ(400, 125, 62, '#fff8e6', 4)
for k in range(12): a = k * math.pi / 6; b += ln(400 + math.sin(a) * 48, 125 - math.cos(a) * 48, 400 + math.sin(a) * 57, 125 - math.cos(a) * 57, INK, 3)
b += ln(400, 125, 400 + 28 * math.sin(math.radians(60)), 125 - 28 * math.cos(math.radians(60)), INK, 5) + ln(400, 125, 400, 80, INK, 3.5) + circ(400, 125, 5, INK, 1)
b += rr(282, 215, 236, 345, '#c8e6f5', 4, 8) + f'<polygon points="296,225 340,225 296,300" fill="#fff" fill-opacity=".6"/>'
b += ln(400, 232, 400, 470, '#c99a2e', 6) + circ(400, 490, 36, '#e3b53a', 4.5) + circ(400, 490, 22, '#f2cf62', 3)
b += f'<path d="M310,520 Q400,550 490,520" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="7 7"/>'
b += lab(650, 330, 'glass door', 20) + pointer(640, 340, 520, 360) + lab(650, 500, 'brass pendulum', 20) + pointer(640, 505, 445, 510)
put(U, 'spot.5', sc(b, .9, 40, 44) + title('A wall clock with a pendulum'))

# ---- plate with crystal rim
U = 'sci.order-chaos.entropy.L4'
cx, cy = 400, 320
b = circ(cx, cy, 235, '#f4f1ea', 4.5) + circ(cx, cy, 190, '#e8e4da', 3) + circ(cx, cy, 148, '#cfe3ef', 3)
rn = random.Random(9)
b += circ(cx, cy, 146, 'none', 9, 'stroke="#ffffff"').replace(f'stroke="{INK}" ', '')
for _ in range(700):
    a = rn.random() * 6.2832; r = 148 - rn.random() ** 3 * 62
    x, y = cx + r * math.cos(a), cy + r * math.sin(a)
    s = rn.uniform(2, 5)
    b += f'<rect x="{x-s/2:.1f}" y="{y-s/2:.1f}" width="{s:.1f}" height="{s:.1f}" fill="#fff" stroke="#8a95b0" stroke-width=".8" transform="rotate({rn.randint(0,80)} {x:.1f} {y:.1f})"/>'
b += lab(400, 322, 'liquid in the middle', 21) + lab(400, 590, 'tiny white crystals, growing in from the edge', 20)
b += pointer(330, 570, 275, 500)
put(U, 'setup.p1.1', sc(b, .86, 56, 50) + title('A white rim growing on the plate'))

# ---- floor plan on a door
U = 'sci.planet-earth.maps-and-directions.L3'
b = rr(150, 30, 500, 550, '#a0693a', 4, 6) + rr(180, 60, 440, 240, '#b97c42', 3.5, 4) + rr(180, 330, 440, 215, '#b97c42', 3.5, 4) + circ(600, 310, 11, '#e3b53a', 3)
b += rr(215, 95, 370, 330, W, 3.5, 4)
b += rect(240, 120, 150, 120, '#f4f0e0', 3) + rect(390, 120, 170, 120, '#f4f0e0', 3) + rect(240, 240, 90, 150, '#f4f0e0', 3) + rect(330, 270, 230, 120, '#f4f0e0', 3)
b += ln(330, 240, 330, 262, W, 8) + ln(380, 240, 400, 240, W, 8) if False else ''
b += circ(280, 345, 12, RED, 3) + lab(286, 322, 'you are here', 16)
b += arrowl([(292, 345), (300, 330), (450, 330), (450, 290), (480, 250)], '#2a9d5c', 7) if False else ''
b += arrowl([(292, 352), (340, 352), (500, 352), (535, 352)], '#2a9d5c', 7)
b += rr(536, 330, 44, 44, '#2a9d5c', 3, 4) + plain(558, 358, 'EXIT', 15, '#fff', w=800)
b += lab(400, 470, 'a floor plan on a door', 20)
put(U, 'spot.1', sc(b, .88, 48, 52) + title('Follow the green arrows') + lab(400, 592, 'a made-up plan', 18))

# ---- money plant in a bottle
U = 'sci.plants.new-plants-without-seeds.L5'
b = rect(30, 510, 740, 60, '#d8cfbd', 4)
b += f'<path d="M335,200 L335,170 Q335,150 370,150 L430,150 Q465,150 465,170 L465,200 Q540,260 540,330 L540,495 Q540,510 520,510 L280,510 Q260,510 260,495 L260,330 Q260,260 335,200Z" fill="{GLASS}" fill-opacity=".7" stroke="{INK}" stroke-width="4"/>'
b += f'<path d="M262,330 L538,330 L538,495 Q538,508 520,508 L280,508 Q262,508 262,495Z" fill="{WATER}" fill-opacity=".55"/>'
b += cpth('M400,60 C395,150 410,250 400,420', '#4f9a3c', 7)
def heart(x, y, s, rot):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0,0 C-30,-22 -34,-52 -14,-56 C-4,-58 0,-48 0,-44 C0,-48 4,-58 14,-56 C34,-52 30,-22 0,0Z" fill="#5fae4a" stroke="{INK}" stroke-width="{4/s:.1f}" stroke-linejoin="round"/></g>'
b += heart(400, 95, 1.1, 40) + heart(400, 140, 1.1, -125) + heart(399, 190, 1, 80)
for y in (270, 370, 440): b += ln(392, y, 408, y, '#2a6a2a', 5)
for y, d in ((370, -1), (440, 1), (440, -1)):
    b += ''.join(cpth(f'M{400+d*3},{y} q{d*(14+k*8)},{12+k*4} {d*(10+k*10)},{44+k*12}', '#fff', 5) + cpth(f'M{400+d*3},{y} q{d*(14+k*8)},{12+k*4} {d*(10+k*10)},{44+k*12}', '#8a95b0', 1.6) for k in range(3))
b += lab(120, 410, 'water in a', 19) + lab(120, 434, 'clear bottle', 19) + pointer(185, 415, 268, 415)
b += lab(640, 400, 'white roots at the nodes', 19) + pointer(580, 410, 440, 424)
put(U, 'spot.1', sc(b, .86, 56, 70) + title('A money plant stem in a bottle'))

# ---- potted plant leaning to window (two variants)
def lean_scene(flip, sunny):
    sx = -1 if flip else 1
    X = lambda x: 400 + sx * (x - 400)
    b = rr(X(560) - (0 if not flip else 220), 60, 220, 380, '#cfe9f7' if sunny else '#bcd8ea', 5, 4)
    wx = 560 if not flip else 20
    b += ln(wx + 110, 60, wx + 110, 440, INK, 4) + ln(wx, 250, wx + 220, 250, INK, 4)
    if sunny:
        for k in range(5): b += ln(wx + 40 + k * 35, 80, wx + 15 + k * 35, 150, '#f6c744', 4) if False else ''
        b += circ(wx + 160, 120, 28, '#ffd84a', 3) + ''.join(ln(wx + 160 + math.cos(a) * 36, 120 + math.sin(a) * 36, wx + 160 + math.cos(a) * 52, 120 + math.sin(a) * 52, '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)])
    b += rect(30, 440, 740, 22, WOOD, 4)
    px = 330 if not flip else 470
    b += poly([(px - 55, 340), (px + 55, 340), (px + 40, 440), (px - 40, 440)], TERRA, 4) + rect(px - 62, 326, 124, 20, '#e08a60', 4, 4)
    d = 1 if not flip else -1
    b += cpth(f'M{px},330 C{px},270 {px+d*40},210 {px+d*105},175', '#4f9a3c', 8)
    for (lx, ly, rot) in ((px + d * 30, 245, 30 * d), (px + d * 70, 200, -20 * d), (px + d * 105, 175, 60 * d), (px - d * 5, 290, -60 * d)):
        b += f'<g transform="translate({lx} {ly}) rotate({rot})">' + elp(0, -22, 14, 26, '#5fae4a', 3.5) + '</g>'
    return b
U = 'sci.plants.plant-senses.L4'
put(U, 'spot.0', lean_scene(False, False) + lab(250, 500, 'leaves lean towards the glass') + lab(250, 528, 'a plant in a pot on a window sill', 18) + title('A plant on the sill'))
U = 'sci.plants.plants-near-me.L1'
put(U, 'spot.6', lean_scene(True, True) + lab(550, 500, 'the leaves lean towards the window') + lab(550, 528, 'a pot plant on a sill', 18) + title('Leaning towards the light'))

# ---- flowerpot with green water in saucer
U = 'sci.plants.what-plants-need.L4'
b = rect(30, 500, 740, 70, '#d8cfbd', 4)
b += rr(270, 330, 260, 40, '#e08a60', 4, 10) + poly([(285, 370), (515, 370), (490, 470), (310, 470)], TERRA, 4)
b += f'<path d="M250,470 L550,470 L535,500 L265,500Z" fill="#e8b07a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += f'<path d="M262,476 L538,476 L530,496 L270,496Z" fill="#7bbf3f" fill-opacity=".85"/>' + ln(290, 483, 330, 483, '#b9e07a', 3)
b += cpth('M400,332 C400,300 400,260 400,225', '#6a9a3a', 7)
for lx, ly, flip in ((400, 225, 1), (400, 225, -1), (400, 285, 1), (400, 285, -1)):
    b += f'<g transform="translate({lx} {ly}) scale({flip} 1)">' + f'<path d="M0,0 C30,-14 62,0 66,34 C70,60 66,80 62,100 C40,90 12,60 0,0Z" fill="#c8c84a" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/></g>'
b += lab(150, 150, 'drooping leaves', 21) + pointer(215, 168, 335, 270)
b += lab(650, 430, 'a full saucer of', 20) + lab(650, 454, 'green water', 20) + pointer(620, 468, 540, 488)
put(U, 'spot.0', b + title('A pot standing in green water'))

# ---- flower cut in half
U = 'sci.seeds-and-life-cycles.pollination.L4'
b = cpth('M400,300 L400,560', '#4f9a3c', 12)
b += f'<path d="M290,300 C280,420 320,470 400,470 C480,470 520,420 510,300 C480,330 440,340 400,340 C360,340 320,330 290,300Z" fill="#f4a5c0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += f'<path d="M345,360 C340,430 370,470 400,470 C430,470 460,430 455,360 C440,330 360,330 345,360Z" fill="#fff8d8" stroke="{INK}" stroke-width="3.5"/>'
b += f'<path d="M400,350 C380,330 380,260 400,150" fill="none" stroke="#9ac04a" stroke-width="10" stroke-linecap="round"/>'
b += f'<ellipse cx="400" cy="395" rx="35" ry="40" fill="#bfe08a" stroke="{INK}" stroke-width="3.5"/>'
for ox, oy in ((388, 380), (412, 380), (388, 405), (412, 405), (400, 392), (400, 420)): b += elp(ox, oy, 6, 7, '#f6e8a0', 2.5)
b += circ(400, 142, 16, '#e8793b', 3.5)
for sx in (-1, 1):
    b += cpth(f'M{400+sx*55},345 C{400+sx*75},300 {400+sx*90},250 {400+sx*92},215', '#9ac04a', 5) + elp(400 + sx * 92, 205, 11, 17, '#f6c744', 3.5)
b += f'<path d="M290,300 C220,250 200,150 250,100 C300,130 330,230 340,310Z" fill="#f4a5c0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' if False else ''
b += lab(640, 142, 'stigma', 20, 'start') + pointer(636, 142, 420, 142)
b += lab(640, 232, 'anther', 20, 'start') + pointer(636, 228, 508, 214)
b += lab(130, 232, 'style', 20) + pointer(160, 238, 385, 238) if False else ''
b += lab(640, 305, 'style', 20, 'start') + pointer(636, 302, 410, 280)
b += lab(110, 395, 'ovules', 20) + pointer(160, 395, 378, 395)
b += lab(640, 400, 'ovary', 20, 'start') + pointer(636, 398, 432, 396)
b += lab(110, 330, 'petal', 20) + pointer(150, 338, 285, 372)
put(U, 'setup.a2.2', b + title('A flower cut in half, lengthways'))

# ---- sky: star and zone sheet
U = 'sci.sky.other-worlds.L4'
b = rr(60, 150, 680, 300, PAPER, 4, 8) + rect(330, 150, 150, 300, '#8fd070', 0) + ln(330, 150, 330, 450, INK, 3, '8 6') + ln(480, 150, 480, 450, INK, 3, '8 6')
b += rr(60, 150, 680, 300, 'none', 4, 8)
b += circ(120, 300, 34, '#ffd84a', 4) + ''.join(ln(120 + math.cos(a) * 42, 300 + math.sin(a) * 42, 120 + math.cos(a) * 60, 300 + math.sin(a) * 60, '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)])
b += ln(60, 300, 740, 300, '#8a90a0', 3, '4 8')
b += lab(120, 495, 'the star', 21) + lab(405, 495, 'the zone', 21) + lab(405, 125, 'the green band', 22)
put(U, 'setup.p1.0', b + title('A star, and a green band for the zone') + lab(400, 550, 'a star at one end, a green band for the zone', 19))

# ---- pressure cooker
U = 'sci.sky.other-worlds.L5'
b = rect(30, 500, 740, 70, '#d8cfbd', 4)
b += rr(230, 330, 340, 170, STEEL, 4, 14) + rr(215, 300, 370, 40, STEEL2, 4, 12) + ln(250, 355, 250, 480, W, 7)
b += rr(120, 390, 112, 28, '#3a3f55', 4, 8) + rr(568, 390, 62, 24, '#3a3f55', 4, 8)
b += f'<path d="M250,300 Q400,215 550,300Z" fill="{STEEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += rr(385, 235, 30, 22, '#8a90a0', 3.5, 4) + rr(373, 210, 54, 26, '#6a7080', 4, 6) + rr(395, 276, 10, 10, '#6a7080', 2, 2) if False else ''
b += rr(388, 244, 24, 30, '#8a90a0', 3.5, 3) + rr(372, 215, 56, 32, '#6a7080', 4, 6)
for dx, dy, r in ((420, 195, 20), (445, 165, 26), (400, 145, 22), (440, 112, 22), (405, 92, 18), (470, 96, 14)):
    b += f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#ffffff" fill-opacity=".85" stroke="#9aa0b4" stroke-width="3"/>'
b += cpth('M372,222 l-12,-6', INK, 3) + cpth('M428,222 l12,-6', INK, 3)
b += lab(190, 190, 'the weight lifts a little', 20) + pointer(260, 198, 368, 222)
b += lab(620, 230, 'steam escapes', 20) + pointer(590, 215, 490, 170)
b += lab(400, 540, 'a steel pressure cooker', 20)
put(U, 'spot.2', b + title('A cooker whistling on the stove'))

# ---- Saptarishi over rooftops
U = 'sci.sky.stargazing.L3'
b = rect(0, 0, 800, 600, '#141a3a', 0)
rn = random.Random(3)
for _ in range(70): b += gcol(rn.randint(10, 790), rn.randint(60, 380), rn.choice((1, 1, 1.5, 2)), '#cfd6f0')
stars = [(580, 170), (565, 255), (450, 275), (440, 200), (360, 215), (290, 190), (225, 235)]
b += thickline(stars[:4] + [stars[0]], '#8fa0e0', 3) + thickline(stars[3:], '#8fa0e0', 3)
for x, y in stars: b += gcol(x, y, 16, '#fff6b0') if False else f'<circle cx="{x}" cy="{y}" r="15" fill="#fff6b0" fill-opacity=".3"/><circle cx="{x}" cy="{y}" r="7" fill="#fff6b0" stroke="#ffffff" stroke-width="2"/>'
b += poly([(0, 600), (0, 470), (120, 470), (120, 445), (260, 445), (260, 480), (330, 480), (330, 455), (480, 455), (480, 470), (620, 470), (620, 440), (800, 440), (800, 600)], '#0a0d20', 3, 'stroke="#2a3060"') if False else ''
roof = '#0a0d20'
b += f'<path d="M0,600 L0,480 L130,480 L130,455 L270,455 L270,490 L350,490 L350,462 L500,462 L500,480 L640,480 L640,448 L800,448 L800,600Z" fill="{roof}" stroke="#2a3060" stroke-width="3"/>'
for tx, ty in ((60, 480), (200, 455), (420, 462), (580, 480), (720, 448)):
    b += f'<rect x="{tx-20}" y="{ty-38}" width="40" height="30" rx="6" fill="{roof}" stroke="#3a4280" stroke-width="3"/><rect x="{tx-16}" y="{ty-10}" width="3" height="10" fill="#3a4280"/><rect x="{tx+13}" y="{ty-10}" width="3" height="10" fill="#3a4280"/>'
b += txt(230, 150, 'seven stars, like a ladle', 22, '#ffffff').replace('#fff6e0', '#141a3a')
b += txt(400, 560, 'above flat roofs and water tanks', 20, '#ffffff').replace('#fff6e0', '#0a0d20')
put(U, 'spot.0', b + T(400, 40, 'Seven stars above the roofs', 't').replace('class="t"', 'class="t" style="fill:#ffffff;stroke:#141a3a"'))

# ---- bright dot crossing the night sky
U = 'sci.sky.sun-moon-stars.L3'
b = rect(0, 0, 800, 600, '#141a3a', 0)
rn = random.Random(5)
for _ in range(60): b += gcol(rn.randint(10, 790), rn.randint(60, 400), rn.choice((1, 1, 1.5)), '#aeb7d6')
b += f'<path d="M80,330 Q320,150 640,150" fill="none" stroke="#ffe680" stroke-width="5" stroke-dasharray="3 14" stroke-linecap="round"/>'
b += '<circle cx="660" cy="150" r="26" fill="#fff6b0" fill-opacity=".25"/><circle cx="660" cy="150" r="14" fill="#fff6b0" fill-opacity=".5"/><circle cx="660" cy="150" r="7" fill="#ffffff"/>'
roof = '#0a0d20'
b += f'<path d="M0,600 L0,500 L80,500 L80,430 L150,430 L150,480 L230,480 L230,450 L330,450 L330,500 L420,500 L420,420 L480,420 L480,470 L580,470 L580,440 L680,440 L680,490 L800,490 L800,600Z" fill="{roof}" stroke="#2a3060" stroke-width="3"/>'
for x, y in ((100, 455), (250, 465), (440, 440), (600, 455), (700, 505), (360, 515), (520, 495)): b += f'<rect x="{x}" y="{y}" width="12" height="14" fill="#ffd84a"/>'
b += txt(400, 560, 'the sky over a city, at night', 20, '#ffffff').replace('#fff6e0', '#0a0d20')
b += txt(560, 100, 'a bright dot, moving across', 21, '#ffffff').replace('#fff6e0', '#141a3a')
put(U, 'spot.2', b + T(400, 40, 'A bright dot crosses the night sky', 't').replace('class="t"', 'class="t" style="fill:#ffffff;stroke:#141a3a"'))

# ---- street lamps, pale sky
U = 'sci.sky.sun-moon-stars.L2'
b = rect(0, 0, 800, 600, '#7c7f93', 0) + rect(0, 380, 800, 220, '#3a3d4e', 0) + rect(0, 380, 800, 8, '#5a5e72', 0)
for x, y in ((120, 110), (650, 160), (500, 80)): b += gcol(x, y, 3, '#ffffff')
for x in (130, 400, 670):
    b += f'<circle cx="{x}" cy="205" r="95" fill="#ffe680" fill-opacity=".22"/><circle cx="{x}" cy="205" r="55" fill="#ffe680" fill-opacity=".3"/>'
    b += rect(x - 6, 220, 12, 240, '#2a2d3e', 3) + rr(x - 28, 190, 56, 32, '#fff1a8', 3.5, 8) + rect(x - 36, 180, 72, 14, '#2a2d3e', 3, 4)
    b += rect(x - 30, 458, 60, 14, '#2a2d3e', 3)
b += rect(0, 480, 800, 8, '#4a4e62', 0)
b += txt(400, 560, 'bright street lamps: a grey sky with very few stars', 21, '#ffffff').replace('#fff6e0', '#3a3d4e')
put(U, 'spot.2', b + T(400, 40, 'Streetlights and a pale night sky', 't').replace('class="t"', 'class="t" style="fill:#ffffff;stroke:#7c7f93"'))

# ---- Mach cone
U = 'sci.sound.doppler-and-shock.L5'
b = ''
ox, oy, d = 215, 300, 70
for k in range(5):
    r = (5 - k) * d / 2
    b += circ(ox + k * d, oy, r, 'none', 3.5, 'stroke-opacity=".9"') if False else f'<circle cx="{ox+k*d}" cy="{oy}" r="{r}" fill="#cfe3ef" fill-opacity=".35" stroke="{INK}" stroke-width="3.5"/>'
ax = ox + 5 * d
t = math.asin(.5); L = 390
b += cpth(f'M{ax},{oy} L{ax-L*math.cos(t):.1f},{oy-L*math.sin(t):.1f}', RED, 5) + cpth(f'M{ax},{oy} L{ax-L*math.cos(t):.1f},{oy+L*math.sin(t):.1f}', RED, 5)
b += circ(ax, oy, 12, '#4a6fa5', 4) + arrowl([(ax + 22, oy), (ax + 100, oy)], INK, 5)
b += circ(ox, oy, 5, INK, 0) + lab(ax + 24, oy - 22, 'the source', 20, 'start') + lab(ax + 24, oy + 52, 'moves this way', 20, 'start')
b += lab(400, 545, 'each circle is sound spread out from an earlier spot', 20) + lab(400, 575, 'the red lines touch every circle', 20)
put(U, 'setup.a1.2', b + title('Five circles and two straight lines'))

# ---- newspaper tube along corridor wall
U = 'sci.sound.sound-moves.L4'
b = rect(0, 80, 800, 330, '#d9d3c4', 0) + rect(0, 410, 800, 190, '#b9a98a', 0) + ln(0, 410, 800, 410, INK, 4) + rect(0, 395, 800, 15, '#a99a7c', 0)
b += rect(60, 232, 680, 46, '#e8e4d8', 4, 0)
rn = random.Random(2)
for y in (244, 254, 264): b += ln(66, y, 734, y, '#b0aca0', 2, '3 4')
for x in (150, 290, 440, 590): b += rect(x, 228, 14, 54, '#f2e08a', 3, 0)
b += elp(60, 255, 14, 23, '#cfcab8', 4) + elp(60, 255, 7, 12, '#6a665a', 2.5) + elp(740, 255, 14, 23, '#cfcab8', 4) + elp(740, 255, 7, 12, '#6a665a', 2.5)
b += rect(0, 360, 800, 12, '#c4bda9', 0) if False else ''
b += lab(400, 190, 'a long tube of rolled newspaper', 22) + lab(400, 335, 'along the corridor wall', 20) + lab(150, 205, 'tape', 19) + pointer(155, 213, 155, 228)
put(U, 'setup.ch1.2', b + title('A paper tube along the wall'))

# ---- car reversing to wall, beeps closer together
U = 'sci.sound.sound-moves.L5'
b = rect(0, 330, 800, 270, '#9aa0b4', 0) + ln(0, 330, 800, 330, INK, 4) + rect(690, 120, 110, 210, '#c98f55', 4, 0)
for y in (150, 190, 230, 270, 310): b += ln(690, y, 800, y, '#a0693a', 2)
b += poly([(120, 330), (120, 270), (170, 262), (210, 222), (320, 222), (365, 262), (455, 270), (455, 330)], '#4a6fa5', 4)
b += poly([(215, 262), (225, 232), (290, 232), (290, 262)], '#cfe9f7', 3) + poly([(300, 262), (300, 232), (318, 232), (350, 262)], '#cfe9f7', 3)
b += circ(190, 335, 30, '#2a2d3e', 4) + circ(190, 335, 12, '#9aa0b4', 3) + circ(385, 335, 30, '#2a2d3e', 4) + circ(385, 335, 12, '#9aa0b4', 3)
b += arrowl([(300, 190), (520, 190)], INK, 5) if False else ''
b += arrowl([(250, 160), (470, 160)], INK, 5) + lab(360, 135, 'the car is backing up', 20)
b += circ(448, 283, 6, '#e8392b', 2)
x = 470
for gap in (60, 44, 30, 20):
    for r in (14, 26): b += cpth(f'M{x+r*.5},{283-r*.9} Q{x+r},283 {x+r*.5},{283+r*.9}', '#e08a1e', 4)
    x += gap
b += lab(400, 440, 'beep   .   .   .   beep   .   .   beep   .   beep  .beep', 20) if False else ''
b += lab(560, 395, 'beeps: far apart at first', 19) + lab(560, 420, 'closer together near the wall', 19)
b += lab(745, 100, 'wall', 20)
b += arrowl([(580, 440), (700, 440)], INK, 4) if False else ''
put(U, 'spot.4', b + title('A car backing up to a wall'))

# ---- slippers on wet tiles with squeak marks
U = 'sci.sound.sources-of-sound.L4'
b = rect(0, 80, 800, 520, '#cfe3ef', 0)
for k in range(0, 800, 100): b += ln(k, 80, k, 600, '#a9c3d4', 3)
for k in range(80, 600, 100): b += ln(0, k, 800, k, '#a9c3d4', 3)
b += f'<path d="M80,290 C100,180 300,150 450,190 C620,230 740,330 640,440 C520,540 200,520 110,420 C70,380 70,340 80,290Z" fill="#9fd0ee" fill-opacity=".6" stroke="#7fb7e6" stroke-width="3"/>'
def slip(x, y, rot):
    return (f'<g transform="translate({x} {y}) rotate({rot})">' + f'<path d="M-70,-30 C-70,-62 70,-62 70,-30 L70,40 C70,70 -70,70 -70,40Z" fill="#e8793b" stroke="{INK}" stroke-width="4"/>'.replace('M-70,-30 C-70,-62 70,-62 70,-30', 'M-40,-80 C-10,-95 30,-95 50,-80')
            if False else '') 
def sl(x, y, rot):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><path d="M0,-80 C40,-80 46,-30 40,20 C36,70 28,86 0,86 C-28,86 -36,70 -40,20 C-46,-30 -40,-80 0,-80Z" fill="#4aa3df" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-36,-10 C-20,-30 20,-30 36,-10 L30,-2 C16,-18 -16,-18 -30,-2Z" fill="#f6c744" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<path d="M0,-24 L0,-6" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>')
b += sl(330, 330, 8) + sl(450, 320, 8)
for (x, y, r) in ((250, 250, -30), (250, 330, -10), (560, 250, 30), (560, 330, 10)):
    b += cpth(f'M{x-20},{y-14} Q{x},{y+4} {x-20},{y+22}', '#e08a1e', 5) if x < 400 else cpth(f'M{x+20},{y-14} Q{x},{y+4} {x+20},{y+22}', '#e08a1e', 5)
b += lab(400, 135, 'a pair of rubber slippers on wet tiles', 22) + lab(400, 560, 'squeak, squeak', 24)
put(U, 'spot.7', b + title('Squeaky slippers') + '')

# ---- tabla hammer (dayan, side view)
U = 'sci.sound.volume-and-pitch.L5'
b = rect(30, 520, 740, 50, '#d8cfbd', 4)
b += f'<path d="M290,200 L510,200 L520,230 L490,470 L310,470 L280,230Z" fill="#a0693a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += rr(250, 150, 300, 70, '#e8dcc0', 4, 30) + elp(400, 150, 150, 26, '#f1e8d0', 4) + elp(400, 150, 62, 12, '#2a2d3e', 3)
b += f'<path d="M250,220 Q400,250 550,220" fill="none" stroke="{INK}" stroke-width="3"/>'
for k in range(8):
    x = 262 + k * 38
    b += cpth(f'M{x},224 L{x+(0 if k in (3,4) else (14 if k<3 else -14))},430', '#6a4a2a', 4)
for k in range(5):
    b += rect(280 + k * 48, 300, 36, 24, '#c98f55', 3.5, 3)
b += cpth('M310,470 L490,470', INK, 4)
b += f'<polygon points="262,306 252,296 160,214 170,202 266,288" fill="#8a90a0" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>' + f'<polygon points="276,312 262,326 252,310 262,298" fill="#4a4f66" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += cpth('M232,282 q-12,8 -8,22 M222,276 q-18,12 -14,32', '#e08a1e', 4)
b += lab(130, 400, 'a small metal hammer', 20) + lab(130, 424, 'taps a wooden block', 20) + pointer(200, 440, 282, 318) if False else ''
b += lab(130, 160, 'small metal hammer', 20) + pointer(150, 172, 170, 205)
b += lab(690, 392, 'wooden block', 20) + pointer(655, 366, 510, 322)
b += lab(670, 250, 'leather straps', 20) + pointer(630, 255, 545, 272)
b += lab(400, 100, 'the right-hand drum (dayan) of a tabla', 20)
put(U, 'spot.1', b + title('A hammer taps a block on the tabla'))

# ---- cross net of six squares
U = 'sci.space-time.dimensions.L4'
b = rect(60, 80, 680, 480, W, 4, 6)
for k in range(1, 17): b += ln(60 + k * 40, 80, 60 + k * 40, 560, '#c9d8ee', 1.5)
for k in range(1, 12): b += ln(60, 80 + k * 40, 740, 80 + k * 40, '#c9d8ee', 1.5)
sq = [(0, 0), (0, 1), (0, 2), (0, 3), (-1, 1), (1, 1)]
for c, r in sq: b += rect(340 + c * 80, 100 + r * 80, 80, 80, '#f8d775', 4, 0)
b += lab(200, 270, 'six squares joined', 22) + lab(200, 300, 'in a cross shape', 22) + lab(160, 520, 'squared paper', 21)
put(U, 'setup.p1.0', b + title('Six squares in a cross'))

# ---- pickle jar with oil layer
U = 'sci.states.dissolving.L4'
b = rect(30, 520, 740, 50, '#d8cfbd', 4)
b += rr(270, 120, 260, 52, '#c0584a', 4, 8) + ln(284, 135, 284, 160, '#e89a8e', 4)
b += f'<path d="M285,172 L515,172 Q540,200 540,240 L540,480 Q540,520 500,520 L300,520 Q260,520 260,480 L260,240 Q260,200 285,172Z" fill="{GLASS}" fill-opacity=".6" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += f'<path d="M262,240 L538,240 L538,480 Q538,518 500,518 L300,518 Q262,518 262,480Z" fill="#e8a43a" stroke="none"/>'
rn = random.Random(4)
for _ in range(34):
    x, y = rn.randint(290, 510), rn.randint(285, 490)
    b += f'<rect x="{x}" y="{y}" width="{rn.randint(22,34)}" height="{rn.randint(18,26)}" rx="5" fill="#f2b84a" stroke="#b9701e" stroke-width="2" transform="rotate({rn.randint(-40,40)} {x} {y})"/>'
b += f'<path d="M262,240 L538,240 L538,282 L262,282Z" fill="#d7392b" fill-opacity=".85"/>' + ln(290, 252, 360, 252, '#ff9a8a', 5) + ln(380, 252, 410, 252, '#ff9a8a', 5)
b += f'<path d="M262,240 Q400,252 538,240" fill="none" stroke="{INK}" stroke-width="2.5"/>'
b += rect(262, 340, 20, 120, 'rgba(255,255,255,.35)', 0) if False else ''
b += lab(675, 270, 'a shining layer of', 20) + lab(675, 294, 'red oil on top', 20) + pointer(585, 268, 522, 262)
b += lab(130, 420, 'mango pickle', 20) + pointer(200, 412, 280, 400)
put(U, 'spot.2', b + title('A jar of mango pickle'))

# ---- coconut oil bottle solid
U = 'sci.states.liquids-up-close.L3'
b = rect(30, 500, 740, 20, '#c98f55', 4) + rect(30, 520, 740, 50, '#a0693a', 0)
b += f'<path d="M355,130 L445,130 L445,170 Q500,200 500,260 L500,480 Q500,500 480,500 L320,500 Q300,500 300,480 L300,260 Q300,200 355,170Z" fill="{GLASS}" fill-opacity=".6" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += f'<path d="M303,215 Q303,200 355,176 L445,176 Q497,200 497,215 L497,480 Q497,497 480,497 L320,497 Q303,497 303,480Z" fill="#f6f2e6" stroke="none"/>'
rn = random.Random(8)
for _ in range(26): b += f'<path d="M{rn.randint(320,470)},{rn.randint(230,470)} q10,-5 20,0" fill="none" stroke="#d9d3bc" stroke-width="3" stroke-linecap="round"/>'
b += rr(348, 100, 104, 36, '#4a6fa5', 4, 6) + rect(320, 300, 160, 100, 'rgba(255,255,255,0)', 0)
b += f'<path d="M300,215 Q300,200 355,172" fill="none" stroke="{INK}" stroke-width="4"/>'
b += ln(320, 260, 320, 470, W, 6)
b += lab(620, 330, 'inside: white and solid', 20) + pointer(590, 335, 495, 340) + lab(620, 200, 'clear bottle', 20) + pointer(590, 205, 502, 245)
b += lab(400, 80, 'a bottle of coconut oil on a shelf', 20)
put(U, 'spot.4', b + title('The oil has set solid'))

# ---- salt grain as a cube
U = 'sci.the-very-small.molecules.L4'
b = ''
sx, sy, a = 330, 360, 170
top = [(sx, sy - a), (sx + a * .7, sy - a * 1.35), (sx + a * .7 + a * .7, sy - a * 1.0), (sx + a * .7, sy - a * .65)]
b += poly([(sx, sy), (sx, sy - a), (sx + a, sy - a), (sx + a, sy)], '#eef2fa', 4) if False else ''
fx, fy = 190, 440
b += poly([(fx, fy), (fx + 230, fy), (fx + 230, fy - 230), (fx, fy - 230)], '#f4f7fd', 4)
b += poly([(fx, fy - 230), (fx + 230, fy - 230), (fx + 330, fy - 300), (fx + 100, fy - 300)], '#ffffff', 4)
b += poly([(fx + 230, fy), (fx + 330, fy - 70), (fx + 330, fy - 300), (fx + 230, fy - 230)], '#d5dcec', 4)
b += ln(fx + 20, fy - 200, fx + 20, fy - 40, W, 8) if False else ''
b += lab(fx + 115, fy - 105, 'flat sides', 22) + lab(fx + 115, fy - 78, 'sharp corners', 22)
b += lab(400, 92, 'one grain of salt, very close up', 22)
b += circ(680, 470, 4, '#ccd3e4', 2) + lab(680, 510, 'real size: a tiny speck', 18)
put(U, 'setup.a4.1', b + title('Salt grain: a small cube'))

# ---- CD in the light
U = 'sci.the-very-small.light-wave-or-packet.L4'
b = ''
cols = ['#e8392b', '#f2a516', '#f6e03a', '#5fae4a', '#4aa3df', '#6a4ac0', '#c04aa8']
cx, cy = 400, 330
b += f'<defs><clipPath id="cdc"><ellipse cx="{cx}" cy="{cy}" rx="250" ry="170"/></clipPath></defs><ellipse cx="{cx}" cy="{cy}" rx="250" ry="170" fill="#d9dce6" stroke="{INK}" stroke-width="4.5"/>'
b += '<g clip-path="url(#cdc)">'
for k in range(14):
    a0, a1 = k * 2 * math.pi / 14, (k + 1) * 2 * math.pi / 14
    c = cols[k % 7]
    b += f'<path d="M{cx},{cy} L{cx+400*math.cos(a0):.1f},{cy+270*math.sin(a0):.1f} L{cx+400*math.cos(a1):.1f},{cy+270*math.sin(a1):.1f}Z" fill="{c}" fill-opacity=".45"/>'
b += '</g>'
b += f'<ellipse cx="{cx}" cy="{cy}" rx="250" ry="170" fill="none" stroke="{INK}" stroke-width="4.5"/><ellipse cx="{cx}" cy="{cy}" rx="75" ry="51" fill="#eef0f5" stroke="{INK}" stroke-width="4"/><ellipse cx="{cx}" cy="{cy}" rx="24" ry="16" fill="#fff6e0" stroke="{INK}" stroke-width="3.5"/>'
b += lab(400, 570, 'a shiny CD, tilted in the light', 21) + lab(170, 150, 'rainbow colours', 21) + pointer(230, 165, 290, 230)
b += circ(620, 110, 22, '#ffd84a', 3.5) + ''.join(ln(620 + math.cos(a) * 30, 110 + math.sin(a) * 30, 620 + math.cos(a) * 44, 110 + math.sin(a) * 44, '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)]) + lab(690, 170, 'light', 20)
put(U, 'setup.a2.3', b + title('Colours on a CD'))

# ---- sheet folded into envelope with writing showing through
U = 'sci.waste.reduce-reuse-recycle.L4'
b = f'<g transform="rotate(-4 400 320)">' + rr(150, 170, 500, 340, '#f6f0dc', 4, 4)
b += poly([(150, 170), (650, 170), (400, 350)], '#efe6c6', 4) + poly([(150, 510), (400, 330), (150, 170)], '#f2ead0', 3.5) + poly([(650, 510), (400, 330), (650, 170)], '#f2ead0', 3.5)
for k in range(5): b += ln(180, 215 + k * 18, 330, 215 + k * 18, '#6a7aa0', 3, None) if k < 4 else ''
for k in range(6): b += ln(170 + (k % 2) * 6, 395 + k * 18, 255 + (k * 37) % 70, 395 + k * 18, '#6a7aa0', 3)
for k in range(5): b += ln(470, 410 + k * 18, 600 - (k * 23) % 40, 410 + k * 18, '#6a7aa0', 3)
for k in range(3): b += ln(450, 215 + k * 18, 600, 215 + k * 18, '#6a7aa0', 3) if False else ''
b += ln(150, 510, 400, 330, '#c9bf9a', 2) + ln(650, 510, 400, 330, '#c9bf9a', 2)
b += rect(300, 250, 200, 60, 'none', 0) + '</g>'
b += lab(400, 120, 'a used sheet, folded into an envelope', 22) + lab(400, 565, 'the old writing shows through', 21) + pointer(300, 545, 250, 470)
put(U, 'setup.a2.0', b + title('An envelope from used paper'))

# ---- hologram card in two tilts
U = 'sci.light.lasers.L4'
def card(x, y, rot, c1, c2, c3):
    return (f'<g transform="translate({x} {y}) rotate({rot})">' + rr(-130, -82, 260, 164, '#4a6fa5', 4, 14) + rr(-108, -30, 44, 34, '#e3c36a', 3, 5) + ln(-108, -13, -64, -13, '#b9983a', 2) + ln(-86, -30, -86, 4, '#b9983a', 2)
            + ''.join(rr(-108 + 56 * k, 30, 48, 12, '#cfd8ec', 0, 3) for k in range(4))
            + f'<defs><linearGradient id="hg{x}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset=".5" stop-color="{c2}"/><stop offset="1" stop-color="{c3}"/></linearGradient></defs>'
            + f'<rect x="64" y="-66" width="52" height="52" rx="8" fill="url(#hg{x})" stroke="{INK}" stroke-width="3.5"/></g>')
b = card(210, 300, -8, '#5fd0e8', '#7a6aea', '#e8a4d8') + card(590, 300, 8, '#f6c744', '#f2793b', '#e8392b')
b += arrowl([(330, 440), (470, 440)], INK, 5) + lab(400, 478, 'tilt the card', 21) + lab(210, 440, 'one view', 21) + lab(590, 440, 'another view', 21)
b += lab(400, 530, 'the shiny sticker changes colour as the card tilts', 20)
put(U, 'spot.4', b + title('A bank card hologram'))

# ---- white sheet and black cloth on bed under lamp
U = 'sci.light.light-in-space.L4'
b = rect(0, 330, 800, 270, '#cfa070', 0)
b += poly([(80, 330), (720, 330), (770, 480), (30, 480)], '#e8d9c0', 4) + rect(30, 480, 740, 70, '#a0693a', 4, 4)
b += poly([(140, 370), (350, 370), (360, 450), (110, 450)], '#ffffff', 4) + poly([(440, 370), (650, 370), (680, 450), (420, 450)], '#15171f', 4)
b += ln(160, 390, 330, 390, '#e8e8f0', 2) + ln(150, 415, 340, 415, '#e8e8f0', 2) + ln(460, 392, 630, 392, '#2a2d3e', 2) + ln(450, 418, 645, 418, '#2a2d3e', 2)
b += f'<polygon points="400,120 160,370 650,370" fill="#ffe680" fill-opacity=".28"/>'
b += cpth('M400,60 L400,120', INK, 4) + f'<path d="M340,120 L460,120 L430,70 L370,70Z" fill="#4a6fa5" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + elp(400, 124, 44, 10, '#fff1a8', 3.5)
b += lab(225, 500, 'white sheet', 22) + lab(555, 500, 'black cloth', 22)
b += lab(400, 580, 'two cloths side by side on a bed, under a lamp', 20) if False else ''
put(U, 'spot.2', b + title('A white sheet and a black cloth'))

# ---- worn bag strap
U = 'sci.materials.testing-materials.L4'
b = rect(0, 80, 800, 520, '#e8dcc0', 0)
b += f'<g transform="rotate(-12 400 320)"><rect x="60" y="250" width="500" height="110" fill="#3a6fa5" stroke="{INK}" stroke-width="4"/>'
for k in range(26): b += ln(60 + k * 20, 252, 60 + k * 20 + 10, 358, '#2f5a8a', 3)
b += ln(60, 275, 560, 275, '#2a4a70', 2.5) + ln(60, 335, 560, 335, '#2a4a70', 2.5)
b += f'<path d="M470,250 L560,250 L560,360 L480,360 Q500,330 470,300Z" fill="#b8c9de" stroke="none"/>'
rn = random.Random(6)
for k in range(9):
    y0 = 252 + k * 12
    b += cpth(f'M{500+rn.randint(0,40)},{y0} q{rn.randint(30,60)},{rn.randint(-24,10)} {rn.randint(70,110)},{rn.randint(-20,26)}', '#8fb0d8', 3)
b += ln(560, 250, 560, 360, INK, 4) + '</g>'
b += lab(640, 400, 'rubbed corner:', 21) + lab(640, 426, 'threads pulled out', 21) + pointer(620, 380, 560, 330)
b += lab(250, 500, 'a worn school bag strap', 22)
put(U, 'spot.5', b + title('A strap worn at the corner'))

# ---- silt cracks at drain edge
U = 'sci.planet-earth.soil-and-crops.L5'
b = rect(0, 70, 800, 90, '#bfb9a8', 0) + ln(0, 160, 800, 160, INK, 4) + rect(0, 160, 800, 440, '#d9c8a0', 0)
rn = random.Random(11)
cells = []
for r in range(5):
    for c in range(8):
        cx0, cy0 = 40 + c * 95 + (r % 2) * 45, 200 + r * 85
        pts_ = [(cx0 + dx + rn.randint(-9, 9), cy0 + dy + rn.randint(-8, 8)) for dx, dy in ((-44, -38), (44, -42), (50, 40), (-46, 42))]
        b += cpth(' '.join(('M' if i == 0 else 'L') + f'{x:.0f},{y:.0f}' for i, (x, y) in enumerate(pts_)) + 'Z', '#8a6a3a', 3, rn.choice(('#e8dcc0', '#efe3c8', '#e4d6b4')))
b += rect(0, 160, 800, 24, '#a89f8a', 0) + ln(0, 184, 800, 184, '#6a604a', 3)
b += lab(400, 118, 'the dry edge of a drain', 22) + lab(400, 585, 'a smooth, pale layer of silt, dried into cracks', 21)
put(U, 'spot.4', b + title('Dried silt, cracked into pieces'))

# ---- road cutting with curved rock stripes
U = 'sci.planet-earth.structure-of-earth.L5'
b = rect(0, 80, 800, 520, '#9ec7e8', 0)
cols = ['#c98f55', '#e8c98a', '#a0693a', '#d9d3bc', '#b86a4a', '#e0b070']
clipd = '<defs><clipPath id="cutc"><path d="M80,130 L720,130 L760,430 L40,430Z"/></clipPath></defs>'
b += clipd + '<g clip-path="url(#cutc)"><rect x="0" y="100" width="800" height="360" fill="#c98f55"/>'
for k in range(14):
    y = 80 + k * 30
    b += f'<path d="M-40,{y+140} Q400,{y-140+k*8} 840,{y+140}" fill="none" stroke="{cols[k%6]}" stroke-width="26"/>'
b += '</g>' + f'<path d="M80,130 L720,130 L760,430 L40,430Z" fill="none" stroke="{INK}" stroke-width="4"/>'
b += rect(0, 430, 800, 170, '#6a6e7c', 0) + ln(0, 430, 800, 430, INK, 4) + ln(0, 520, 800, 520, '#f6e08a', 6, '40 30')
b += rect(0, 100, 800, 0, 'none', 0)
b += lab(400, 568, 'a road cutting, from a bus window', 20)
b += rr(10, 85, 780, 510, 'none', 20, 36).replace(INK, '#3a3d4e')
put(U, 'spot.0', b + title('Rock layers, bent into curves'))

# ---- torn paper edge against window light
U = 'sci.plants.inside-plants.L4'
b = rect(0, 70, 800, 530, '#fff1b8', 0) + circ(400, 330, 260, '#fff8d6', 0)
b += '<polygon points="0,70 800,70 800,600 0,600" fill="#fff6c8" fill-opacity=".6"/>'
rn = random.Random(7)
edge = [(250 + 330 * k / 40, 330 + rn.randint(-14, 14)) for k in range(41)]
b += f'<polygon points="{pts([(120, 560), (120, 330)] + edge[::-1][::-1] + [(700, 560)])}" fill="#e7dcc0" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>' if False else ''
body_ = [(80, 600), (80, 340)] + [(80 + 640 * k / 40, 340 + rn.randint(-12, 12)) for k in range(1, 40)] + [(720, 340), (720, 600)]
b += f'<polygon points="{pts(body_)}" fill="#cdbf9a" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
for k in range(1, 40):
    x, y = body_[k + 1]
    for j in range(2): b += cpth(f'M{x},{y} q{rn.randint(-6,6)},{-rn.randint(8,18)} {rn.randint(-10,10)},{-rn.randint(18,34)}', '#ffffff', 2.2)
b += lab(400, 480, 'the torn edge of a paper sheet', 22) + lab(400, 520, 'held up to the window light', 20)
b += lab(580, 215, 'fine fibres stick out', 22) + pointer(560, 228, 520, 304)
put(U, 'spot.1', b + title('Fibres in torn paper'))

# ---- goods train, two engines
U = 'sci.motion.newtons-laws.L4'
b = rect(0, 450, 800, 150, '#cfc7b0', 0) + rect(0, 440, 800, 14, '#8a8470', 0) + ln(0, 440, 800, 440, INK, 4)
b += rect(0, 395, 800, 12, '#7a7e8c', 3) if False else ''
def engine(x):
    return (rr(x, 320, 170, 90, '#d7392b', 4, 8) + rr(x + 112, 300, 56, 40, '#d7392b', 4, 6) + rr(x + 122, 310, 36, 20, '#cfe9f7', 3, 3)
            + rect(x + 10, 345, 90, 10, '#f6c744', 0) + rect(x, 410, 170, 12, '#3a3d4e', 3) + ''.join(circ(x + 25 + k * 40, 428, 14, '#2a2d3e', 3.5) for k in range(4)))
def wagon(x, col):
    return rr(x, 330, 130, 80, col, 4, 4) + ''.join(ln(x + 22 + k * 22, 336, x + 22 + k * 22, 404, '#00000033', 3) for k in range(5)) + rect(x, 410, 130, 10, '#3a3d4e', 3) + ''.join(circ(x + 20 + k * 90, 428, 13, '#2a2d3e', 3.5) for k in range(2))
b += engine(560) + engine(380)  # front is the right-hand side
for k, x in enumerate((240, 100, -40)): b += wagon(x, ('#4a6fa5', '#8a6a3a', '#5fae4a')[k])
b += arrowl([(560, 260), (700, 260)], INK, 5) + lab(630, 235, 'leaving', 20)
b += lab(530, 290, 'two engines at the front', 20) if False else ''
b += lab(470, 510, 'two engines at the front, then the wagons', 21) + pointer(470, 490, 470, 424) if False else ''
b += lab(570, 520, 'two engines at the front', 21) + pointer(570, 500, 520, 420) + pointer(600, 500, 650, 420)
b += rect(0, 470, 800, 0, 'none', 0)
put(U, 'spot.2', b + title('A long goods train leaving'))

# ---- hose jet over pots
U = 'sci.motion.physics-of-sport.L3'
b = rect(0, 80, 800, 260, '#cfe9f7', 0) + rect(0, 460, 800, 140, '#cfc7b0', 0) + rect(0, 450, 800, 18, '#8a8470', 4)
b += rect(30, 330, 740, 12, '#8a90a0', 3.5)
for x in range(50, 780, 60): b += rect(x, 342, 8, 108, '#8a90a0', 2.5)
b += rect(10, 440, 780, 12, '#b0aa96', 0)
def pot(x):
    return poly([(x - 40, 380), (x + 40, 380), (x + 30, 450), (x - 30, 450)], TERRA, 4) + rect(x - 46, 368, 92, 16, '#e08a60', 4, 4) + cpth(f'M{x},370 C{x-6},330 {x-20},310 {x-30},296', '#4f9a3c', 6) + cpth(f'M{x},370 C{x+6},330 {x+20},310 {x+30},296', '#4f9a3c', 6) + elp(x - 32, 292, 16, 10, '#5fae4a', 3) + elp(x + 32, 292, 16, 10, '#5fae4a', 3)
for x in (480, 590, 700): b += pot(x)
b += f'<path d="M110,252 Q320,150 480,372" fill="none" stroke="#4aa3df" stroke-width="9" stroke-linecap="round"/><path d="M110,252 Q320,150 480,372" fill="none" stroke="#bfe3fa" stroke-width="3" stroke-linecap="round"/>'
for k in range(5): b += circ(470 + k * 8, 372 + k * 6 - 20, 4, '#4aa3df', 1)
b += f'<g transform="rotate(-18 100 256)">' + rr(30, 246, 90, 26, '#2a9d5c', 4, 6) + rr(112, 240, 28, 38, '#e8a43a', 4, 4) + '</g>'
b += cpth('M40,262 C10,300 30,340 70,330', '#2a9d5c', 10)
b += lab(250, 135, 'a curved water jet from a hose', 22) + lab(590, 495, 'potted plants on a balcony', 21)
put(U, 'spot.4', b + title('Water in an arc'))

# ---- kolam
U = 'sci.space-time.dimensions.L2'
b = rect(0, 70, 800, 530, '#5a5e72', 0) + rect(0, 70, 800, 70, '#a0693a', 4) + rect(0, 140, 800, 14, '#cfc7b0', 0)
b += rect(280, 70, 240, 84, '#c98f55', 4, 0) + lab(400, 120, 'door of a flat', 20)
dots = []
for r, n in enumerate((1, 3, 5, 3, 1)):
    for k in range(n): dots.append((400 + (k - (n - 1) / 2) * 72, 365 + (r - 2) * 72))
cx, cy = 400, 360
loop = ''
import cmath
R = 215
path_pts = []
for k in range(8):
    a = k * math.pi / 4
    path_pts.append((cx + 190 * math.cos(a), cy + 190 * math.sin(a)))
for x, y in dots: loop += f'<circle cx="{x}" cy="{y}" r="28" fill="none" stroke="#ffffff" stroke-width="5"/>'
b += loop
b += f'<path d="M400,185 L545,365 L400,545 L255,365Z" fill="none" stroke="#ffffff" stroke-width="5" stroke-linejoin="round"/>'
for x, y in dots: b += circ(x, y, 7, '#ffffff', 2)
b += lab(400, 592, 'a white kolam: dots and loops on the floor', 21)
put(U, 'spot.0', b + title('A kolam at the door'))

# ---- marble nudged on ramp
U = 'sci.sky.moons-asteroids-comets.L5'
b = rect(0, 80, 800, 520, '#e8dcc0', 0)
b += poly([(190, 90), (350, 90), (330, 320), (210, 320)], '#c98f55', 4) + ln(230, 100, 240, 310, '#a0693a', 3) + ln(310, 100, 300, 310, '#a0693a', 3) + lab(130, 200, 'ramp', 21)
b += circ(270, 400, 24, '#4aa3df', 4) + cpth('M260,390 q6,-6 14,-2', '#ffffff', 4)
b += rect(298, 390, 260, 20, '#f6c744', 3.5, 0) + rect(294, 390, 8, 20, '#e8798a', 3.5, 2)
b += arrowl([(270, 250), (270, 352)], '#2a9d5c', 6) + lab(440, 220, 'the marble rolls', 20) + lab(440, 244, 'straight down the ramp', 20)
b += arrowl([(240, 425), (170, 500)], '#d7263d', 6) + lab(250, 540, 'a tap from the side:', 20) + lab(250, 566, 'the marble swerves', 20)
b += lab(580, 450, 'pencil, eraser end', 20) + pointer(550, 438, 460, 414) if False else ''
b += lab(520, 455, 'pencil, eraser end touching', 20) + lab(520, 480, 'the marble', 20) + pointer(420, 440, 306, 412)
put(U, 'setup.ch1.1', b + title('A tap on the side of the marble') + lab(400, 108, '', 1))
#MAIN
if __name__ == "__main__":
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + ".svg"), "w").write(v)
    print(len(out), "drawings")
