"""More Insects L3 diagrams (harder ones): python3 app/build/drawings_py/insects_l3b.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import *
SKIN = '#e0a577'; WING = '#dff3ff'

def bee(cx, cy, s=1, kind='w', rot=0):
    q, d = kind == 'q', kind == 'd'
    ab = 52 if q else 36
    b = ''.join(line([(x, 12), (x + dx, 38)], 3) for x, dx in ((-30, -8), (-18, 2), (-6, 12)))
    b += el(0, -22, 30, 12, WING, -22) + el(8, -20, 28, 11, WING, -8)
    b += el(24 if not q else 34, 0, ab, 21 if not d else 24, '#f2b01e') + ''.join(el(x, 0, 5, 20, '#3a2a1a') for x in ((14, 32) if not q else (18, 40, 60)))
    b += el(-24, 0, 21, 19, '#8a6a2f') + circ(-54, 0, 16 if not d else 20, '#4a3a22')
    if d: b += circ(-56, -6, 12, '#2a2a2a') + circ(-56, 8, 12, '#2a2a2a')
    else: b += dot(-60, -4, 4, '#fff')
    b += line([(-66, -10), (-84, -30)], 3) + line([(-66, -6), (-88, -14)], 3)
    return g(b, cx, cy, s, rot)

def mosq(cx, cy, s=1, rot=0):
    b = ''.join(line([(x, 6), (x + dx, 40), (x + dx * 1.7, 78)], 2.5) for x, dx in ((-22, -20), (-12, 0), (-2, 22)))
    b += el(12, -17, 38, 6, WING, -12) + el(34, 0, 44, 10, '#8c7a6b') + ''.join(el(x, 0, 3, 9, '#e9e1d4') for x in (22, 38, 54))
    b += el(-14, 0, 17, 13, '#6b5a4c') + circ(-36, 0, 9, '#4a3c30') + line([(-42, 4), (-84, 20)], 3) + dot(-38, -3, 2.5, '#fff')
    return g(b, cx, cy, s, rot)

def dragon(cx, cy, s=1, rot=0, col='#2f8f9d'):
    b = el(-42, -44, 12, 48, WING, 12) + el(-42, 44, 12, 48, WING, -12) + el(-18, -44, 12, 50, WING, 16) + el(-18, 44, 12, 50, WING, -16)
    b += el(52, 0, 84, 6, col) + el(-30, 0, 26, 14, col) + circ(-62, 0, 15, '#9bd16a') + dot(-68, -5, 4) + dot(-68, 5, 4)
    return g(b, cx, cy, s, rot)

def ladybird(cx, cy, s=1, flip=1):
    b = ''.join(line([(x, 8), (x + 6, 26)], 3) for x in (-18, 0, 18))
    b += f'<path class="o" d="M-42,10 Q-40,-38 0,-38 Q40,-38 42,10 Z" fill="#d7372b"/>' + f'<path d="M0,-38 L0,10" stroke="{INK}" stroke-width="3"/>'
    b += ''.join(dot(x, y, 6) for x, y in ((-22, -14), (-20, 0), (22, -14), (20, 0), (-8, -26), (8, -26)))
    b += f'<path class="o" d="M-42,10 Q-62,2 -56,-12 Q-46,-22 -38,-12 Z" fill="{INK}"/>'
    return g(b, cx, cy, s * flip if False else s, 0)

def hand(cx, cy, s=1, rot=0):
    b = el(0, 0, 34, 28, SKIN) + ''.join(el(x, y, 9, 24, SKIN, r) for x, y, r in ((-28, -30, -20), (-10, -40, -5), (10, -40, 5), (28, -30, 20)))
    return g(b + el(40, 14, 14, 20, SKIN, 40) + '<rect class="o" x="-10" y="20" width="60" height="150" rx="20" fill="#e0a577" transform="rotate(0)"/>', cx, cy, s, rot)

def hexes(x0, y0, cols, rows, r, fill):
    b = ''; w = math.sqrt(3) * r
    for row in range(rows):
        for col in range(cols):
            cx = x0 + col * w + (w / 2 if row % 2 else 0); cy = y0 + row * r * 1.5
            b += poly([(cx + r * math.sin(math.radians(60 * k)), cy - r * math.cos(math.radians(60 * k))) for k in range(6)], fill(row, col))
    return b

def sun(cx, cy, r=34):
    b = ''.join(f'<line class="o" x1="{cx + (r + 8) * math.cos(a)}" y1="{cy + (r + 8) * math.sin(a)}" x2="{cx + (r + 24) * math.cos(a)}" y2="{cy + (r + 24) * math.sin(a)}"/>' for a in [k * math.pi / 4 for k in range(8)])
    return b + circ(cx, cy, r, '#ffd23f')

def flower_small(cx, cy, s=1, f='#e8593b'):
    return line([(cx, cy), (cx, cy + 34 * s)], 3, 'stroke="#3f7d35"') + ''.join(circ(cx + 11 * s * math.cos(a), cy + 11 * s * math.sin(a), 8 * s, f) for a in [k * 1.257 for k in range(5)]) + circ(cx, cy, 6 * s, '#ffd23f')

def wriggler(x, y, s=1): return line([(x, y), (x + 8 * s, y + 7 * s), (x + 2 * s, y + 14 * s), (x + 10 * s, y + 21 * s)], 3) + circ(x, y, 4 * s, INK)

out = {}
# expl.13 waggle dance
comb = hexes(20, 120, 6, 6, 36, lambda r, c: '#f6d37a')
dance = (''.join(f'<ellipse cx="{220 + k * 32}" cy="{320 - k * 25}" rx="40" ry="95" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7" transform="rotate(-37 {220 + k * 32} {320 - k * 25})"/>' for k in (-1, 1))
    + f'<line x1="290" y1="410" x2="290" y2="200" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>' + text(310, 215, 'up', 's', 'start')
    + line([(290, 410), (150, 230)], 7, 'stroke="#d7372b"') + bee(220, 320, .62, 'w', -52) + text(110, 450, 'straight run = direction', 's', 'start'))
out['expl.13'] = wrap(f'<rect class="o" x="12" y="70" width="380" height="450" rx="24" fill="#f6d37a"/>' + comb + dance
    + text(200, 56, 'Dance on the comb', 't') + text(600, 56, 'Outside the hive', 't')
    + '<rect x="420" y="440" width="380" height="160" fill="#8fcf6a"/>' + sun(600, 140) + f'<line x1="600" y1="470" x2="600" y2="190" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>'
    + f'<line x1="600" y1="470" x2="392" y2="222" stroke="#d7372b" stroke-width="5"/>'
    + ''.join(flower_small(430 + i * 36, 175 + (i % 3) * 22, .9) for i in range(4)) + text(478, 150, 'Flowers', 's')
    + poly([(570, 500), (630, 500), (630, 545), (600, 470)], '#c0763a').replace('600, 470', '600, 470') + '<rect class="o" x="570" y="500" width="60" height="45" fill="#c0763a"/>' + poly([(560, 502), (600, 468), (640, 502)], '#8b3a2b') + text(700, 530, 'Hive', 's')
    + text(650, 140, 'Sun', 's', 'start'))
# expl.6 caterpillar cut-away
def cat_cut():
    b = ''
    for i in range(8): b += circ(130 + i * 66, 300, 52, '#bfe3a0')
    b += circ(672, 296, 46, '#e8743b') + dot(690, 284, 6)
    for i in range(8): b += f'<line x1="{130 + i * 66}" y1="352" x2="{130 + i * 66}" y2="388" class="o"/>'
    b += line([(100, 292), (660, 292)], 12, 'stroke="#ffffff"') + line([(100, 292), (660, 292)], 3)
    for i in range(8):
        x = 130 + i * 66
        b += el(x, 335, 26, 12, '#e98aa0') + line([(x, 292), (x - 14, 322), (x, 335)], 5, 'stroke="#ffffff"') + line([(x, 292), (x - 14, 322), (x, 335)], 2)
        b += line([(x, 292), (x, 252)], 5, 'stroke="#ffffff"') + line([(x, 292), (x, 252)], 2) + el(x, 247, 9, 6, '#222')
    return b
out['expl.6'] = wrap(cat_cut() + text(400, 90, 'Inside a caterpillar', 't') + text(400, 190, 'Spiracles: tiny breathing holes along the side', 's')
    + text(250, 450, 'Air tubes: white, branching', 's') + text(560, 450, 'Muscles: pink', 's')
    + line([(250, 425), (270, 300)], 2.5) + line([(560, 425), (536, 345)], 2.5))
# term.13 grasshopper cut-away
tub = ''.join(line([(x, 18), (x - 4, 5), (x + 8, -6)], 3, 'stroke="#ffffff"') for x in range(-5, 100, 22)) + line([(-20, 4), (100, 8)], 8, 'stroke="#ffffff"') + ''.join(dot(x, 22, 4) for x in range(-5, 100, 22))
out['term.13'] = wrap(g(hopper('none') + tub, 400, 300, 2.6) + text(400, 100, 'Air tubes inside a grasshopper', 't') + text(500, 540, 'Tiny holes on the side let air in', 's') + line([(480, 510), (440, 372)], 2.5))
# expl.12 hive cut-away
hv = '<circle class="o" cx="400" cy="310" r="240" fill="#f6d37a"/>' + hexes(170, 100, 7, 8, 34, lambda r, c: '#f2b01e' if (r + c) % 5 == 0 else '#f6d37a')
out['expl.12'] = wrap('<clipPath id="c"><circle cx="400" cy="310" r="240"/></clipPath><g clip-path="url(#c)">' + hv + '</g><circle class="o n" cx="400" cy="310" r="240"/>'
    + bee(390, 290, 1.6, 'q') + ''.join(bee(x, y, .7, 'w', r) for x, y, r in ((250, 200, -30), (520, 210, 30), (270, 430, 200), (520, 440, 160)))
    + bee(640, 330, .9, 'd', 0) + bee(190, 330, .8, 'w', 0)
    + text(400, 38, 'Inside the hive', 't') + text(390, 380, 'Queen', 't') + text(640, 395, 'Drones', 's') + text(190, 400, 'Workers', 's') + text(400, 585, 'Workers at the edge fan their wings over the nectar', 's'))
# expl.17 mosquito breeding sites
def tray(cx, cy): return f'<path class="o" d="M{cx-90},{cy} L{cx-70},{cy+40} L{cx+70},{cy+40} L{cx+90},{cy} Z" fill="#c0763a"/>' + el(cx, cy, 90, 12, '#8fd3f4') + wriggler(cx - 30, cy - 2, .6) + wriggler(cx + 20, cy, .6)
def tyre(cx, cy): return el(cx, cy, 95, 50, '#3b3b44') + el(cx, cy - 6, 52, 22, '#8fd3f4') + wriggler(cx - 20, cy - 12, .6) + wriggler(cx + 14, cy - 8, .6)
def shell(cx, cy): return f'<path class="o" d="M{cx-70},{cy} Q{cx},{cy+110} {cx+70},{cy} Z" fill="#8a5a2b"/>' + el(cx, cy, 70, 9, '#8fd3f4') + wriggler(cx - 20, cy - 3, .55) + wriggler(cx + 18, cy - 2, .55)
out['expl.17'] = wrap(tray(150, 230) + tyre(400, 250) + shell(650, 220) + text(150, 330, 'Flowerpot tray', 's') + text(400, 330, 'Old tyre', 's') + text(650, 330, 'Coconut shell', 's')
    + '<g transform="rotate(-28 400 470)">' + tray(400, 470) + '</g>' + hand(300, 520, .6, 0)[:0]
    + ''.join(f'<path d="M{480+i*14},{505+i*12} q4,10 0,16 q-4,-6 0,-16z" fill="#8fd3f4" stroke="{INK}" stroke-width="2"/>' for i in range(4))
    + text(400, 580, 'Tip the water out every week: no water, no wrigglers', 's'))
# expl.15 aphids, ladybird, larva
lar = ''.join(el(x, 0, 16, 11, '#3a3a45') for x in range(-50, 51, 24)) + ''.join(dot(x, -2, 4, '#f28c28') for x in range(-50, 51, 24)) + ''.join(line([(x, -10), (x, -22)], 3) for x in range(-50, 51, 24)) + circ(70, 0, 12, '#3a3a45')
out['expl.15'] = wrap(line([(60, 520), (400, 330), (760, 110)], 24, 'stroke="#3f7d35"') + ''.join(aphid(90 + i * 40, 495 - i * 28 + (-22 if i % 2 else 22), 1.4) for i in range(14))
    + g(ladybird(0, 0, 1.4), 300, 362, 1) + g(lar, 560, 235, .9, -33)
    + text(120, 570, 'Aphids', 't') + text(330, 275, 'Ladybird', 't') + text(640, 340, 'Ladybird larva', 't'))
# expl.20 insect trap and jars
jar = lambda x, fill, lab: f'<rect class="o" x="{x}" y="330" width="130" height="190" rx="18" fill="#eaf6ff"/><rect x="{x + 4}" y="{520 - fill}" width="122" height="{fill - 3}" rx="12" fill="#6a5a45"/>' + ''.join(dot(x + 14 + (i * 37) % 100, 515 - (i * 23) % max(fill - 14, 10), 3.5, '#1a1a1a') for i in range(int(fill / 6))) + text(x + 65, 570, lab, 't')
out['expl.20'] = wrap('<rect y="250" width="800" height="90" fill="#9fd36b"/>' + poly([(60, 250), (200, 110), (340, 250)], '#c9d6df') + f'<path d="M110,250 L200,150 L290,250 M160,250 L200,190 L240,250" fill="none" stroke="{INK}" stroke-width="3"/>' + '<rect class="o" x="150" y="238" width="100" height="14" fill="#7a5230"/>'
    + text(200, 85, 'Insect trap in a meadow', 's') + jar(440, 170, '1989') + jar(630, 45, '2016') + text(525, 310, 'Insects caught', 's'))
# expl.10 growing up two ways
nym = lambda sc, b: hopper('buds' if b else 'none')
row1 = g(egg_soil(0, 0), 70, 120, .6) + g(hopper('none'), 230, 130, .38) + g(hopper('buds'), 370, 130, .5) + g(hopper('buds'), 530, 125, .62) + g(hopper('full'), 700, 120, .72)
dnymph = ''.join(line([(x, 6), (x - 6, 28)], 3) for x in (-20, 0, 20)) + el(0, 0, 55, 14, '#8a6a3a') + circ(-58, 0, 12, '#8a6a3a')
out['expl.10'] = wrap(row1 + text(400, 40, 'Grasshopper: egg, nymphs, adult', 't')
    + '<rect y="360" width="260" height="200" fill="#a8dcf5"/>' + g(dnymph, 130, 460, 1.2) + text(130, 590, 'Nymph under water', 's')
    + line([(400, 560), (400, 380)], 8, 'stroke="#4a8a3a"') + g(el(0, 0, 14, 38, '#a07a4a') + el(8, -52, 12, 38, '#bfe3a0', 10), 410, 450, 1) + text(420, 590, 'Climbs a reed, skin splits', 's')
    + g(dragon(0, 0, .9, 0), 660, 450, 1, 0) + text(660, 590, 'Adult dragonfly', 's'))
# expl.14 silk cocoons and reel
out['expl.14'] = wrap(cocoon(140, 250, 62, 90, '#f2b81e') + text(140, 390, 'Muga: golden', 's') + cocoon(320, 250, 62, 90, '#ffffff') + text(320, 390, 'Mulberry: white', 's')
    + el(500, 250, 62, 90, '#f4ead0') + el(500, 168, 22, 10, '#6a5a45') + text(500, 390, 'Eri: open end', 's')
    + '<path class="o n" d="M320,160 C400,100 560,80 640,150" stroke-dasharray="0"/>' + circ(660, 220, 45, '#c0763a') + circ(660, 220, 12, '#fff6e0') + ''.join(f'<line class="o" x1="660" y1="220" x2="{660 + 45 * math.cos(a)}" y2="{220 + 45 * math.sin(a)}"/>' for a in [k * math.pi / 3 for k in range(6)])
    + text(680, 305, 'Thread winds', 's') + text(680, 330, 'onto a reel', 's') + text(400, 70, 'Three kinds of silk cocoon', 't'))
# expl.11 pumpkin pollination
pk = lambda cx, cy, r: el(cx, cy, r, r * .8, '#e8943b') + ''.join(f'<path d="M{cx},{cy - r * .8} Q{cx + k * r * .6},{cy} {cx},{cy + r * .8}" fill="none" stroke="{INK}" stroke-width="2.5"/>' for k in (-1, 1)) + line([(cx, cy - r * .8), (cx + 4, cy - r * .8 - 14)], 6, 'stroke="#4a8a3a"')
out['expl.11'] = wrap(g(flower(0, 0, False), 170, 230, 1) + ''.join(dot(130 + (i * 23) % 80, 200 + (i * 31) % 70, 4, '#ffe066') for i in range(9)) + bee(190, 235, .85, 'w', 0)
    + text(170, 400, 'Pollen sticks to the bee', 's') + arrow(300, 230, 400, 230)
    + g(flower(0, 0, False), 510, 210, .7) + line([(510, 270), (510, 380)], 8, 'stroke="#4a8a3a"') + el(510, 392, 20, 16, '#6fbf4a')
    + text(510, 440, 'A second flower', 's') + arrow(590, 300, 650, 380) + pk(690, 450, 64).replace('#e8943b', '#7fbf4a') + text(620, 560, 'The pumpkin begins to swell', 's'))
# expl.7 fossil wing with ruler
out['expl.7'] = wrap('<rect class="o" x="30" y="110" width="740" height="250" rx="30" fill="#a9a9ad"/>' + el(400, 235, 340, 36, '#4a4a55', -8)
    + ''.join(f'<line x1="{80 + i * 48}" y1="{250 - i * 5}" x2="{86 + i * 48}" y2="{222 - i * 5}" stroke="#a9a9ad" stroke-width="2"/>' for i in range(14))
    + '<rect class="o" x="60" y="400" width="680" height="34" fill="#ffd23f"/>' + ''.join(f'<line x1="{60 + i * 68}" y1="400" x2="{60 + i * 68}" y2="{418 if i % 5 else 426}" stroke="{INK}" stroke-width="3"/>' for i in range(11))
    + text(60, 465, '0', 's') + text(740, 465, '70 cm', 's') + text(400, 70, 'A giant fossil insect wing', 't')
    + g(dragon(0, 0, .3, 90), 700, 530, 1, 0) + text(630, 545, 'a dragonfly today', 's', 'end') + '<rect class="o" x="60" y="510" width="230" height="44" rx="22" fill="#e0a577"/>' + el(300, 532, 26, 22, SKIN) + text(180, 585, 'a child\'s arm', 's'))
# expl.8 timeline
pter = poly([(-70, -10), (-20, -50), (0, -20), (20, -50), (70, -10), (0, 14)], '#8b6a4a') + poly([(0, -4), (-30, 6), (0, 0)], '#8b6a4a')
bird = el(0, 0, 36, 20, '#e8593b') + circ(40, -10, 12, '#e8593b') + poly([(52, -10), (66, -6), (52, -2)], '#f2b01e') + poly([(-30, 0), (-70, 10), (-40, -6)], '#b5483a') + el(-4, -22, 36, 12, '#c0432b', -20)
bat = poly([(-80, -20), (-50, -40), (-30, -10), (-10, -40), (0, -8), (10, -40), (30, -10), (50, -40), (80, -20), (40, 20), (0, 10), (-40, 20)], '#5a4a6a') + circ(0, 4, 14, '#3f3350')
out['expl.8'] = wrap(line([(60, 330), (740, 330)], 6) + ''.join(circ(x, 330, 10, '#d7372b') for x in (130, 290, 450, 620))
    + g(dragon(0, 0, .55, 0), 150, 235, 1)
    + g(pter, 290, 230, 1) + g(bird, 450, 230, 1) + g(bat, 620, 230, 1)
    + text(130, 400, 'Winged insect', 's') + text(130, 430, 'over 30 crore', 's') + text(130, 456, 'years ago', 's') + text(290, 400, 'Flying reptile', 's') + text(450, 400, 'Bird', 's') + text(620, 400, 'Bat', 's')
    + text(290, 430, 'later', 's') + text(450, 430, 'later still', 's') + text(620, 430, 'most recent', 's') + text(400, 80, 'Who flew first?', 't'))
# term.37 mosquito biting an arm, with germ inside
germ = lambda x, y: line([(x, y), (x + 8, y - 6), (x + 14, y + 2), (x + 22, y - 4)], 3, 'stroke="#7a2a9a"')
out['term.37'] = wrap(mosq(330, 318, 2.1) + '<rect class="o" x="-20" y="360" width="840" height="220" rx="60" fill="#e0a577"/>'
    + '<circle class="o" cx="640" cy="150" r="95" fill="#fff6e0"/>' + el(640, 150, 70, 22, '#8c7a6b') + germ(610, 148) + germ(640, 155) + germ(660, 142)
    + line([(390, 215), (560, 140)], 2.5, 'stroke-dasharray="6 6"') + text(640, 280, 'A tiny germ inside', 's') + text(400, 530, 'A mosquito biting', 't'))
# term.38 mosquito cut open, parasites in stomach wall
out['term.38'] = wrap(g(mosq(0, 0, 1), 400, 280, 2.8) + '<circle class="o" cx="620" cy="460" r="95" fill="#fff6e0"/><path class="o n" d="M540,470 Q620,420 700,470" style="stroke-width:12;stroke:#e98aa0"/>'
    + ''.join(f'<path d="M{575 + i * 22},{452 - (i % 2) * 8} q8,-12 16,0" fill="none" stroke="#7a2a9a" stroke-width="5"/>' for i in range(6))
    + line([(450, 290), (560, 420)], 2.5, 'stroke-dasharray="6 6"') + text(400, 110, 'Inside the mosquito', 't') + text(620, 580, 'Tiny parasites in the stomach wall', 's'))
# term.36 dung beetle with ball
out['term.36'] = wrap('<rect y="440" width="800" height="160" fill="#c9a36a"/>' + circ(500, 385, 85, '#6b4a2b') + ''.join(dot(450 + (i * 37) % 100, 335 + (i * 29) % 100, 5, '#4a321c') for i in range(8))
    + g(''.join(line([(x, 14), (x - 10, 54)], 5) for x in (-30, 0, 30)) + el(0, 0, 54, 34, '#222233') + circ(-62, 10, 18, '#222233') + el(-4, -6, 40, 14, '#3f3f5a'), 300, 395, 1.3, -8)
    + arrow(120, 500, 260, 500) + text(150, 560, 'Rolling away', 's') + text(500, 285, 'Ball of dung', 's'))
# term.3 ant antennae on scent trail
out['term.3'] = wrap(g(ant(), 540, 330, 1.4, 0) + ''.join(dot(60 + i * 32, 415 - i * (115 / 640) * 32, 6, '#7a2a9a') for i in range(21))
    + ''.join(f'<path d="M{70 + i * 100},{390 - i * 18} q10,-14 0,-26 q-10,-12 0,-24" fill="none" stroke="#7a2a9a" stroke-width="3" opacity=".6"/>' for i in range(5))
    + text(400, 90, 'Antennae follow the scent trail', 't') + text(200, 480, 'Scent trail', 's') + text(540, 520, 'Tip of the antenna touches the trail', 's', 'middle') + line([(300, 492), (290, 378)], 2.5))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
