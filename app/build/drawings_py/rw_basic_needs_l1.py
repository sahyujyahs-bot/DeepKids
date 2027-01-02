"""Pictures of sci.basic-needs.basic-needs.L1: python3 rw_basic_needs_l1.py <out folder>"""
import math, os, sys
from insects_l3 import INK, wrap, circ, dot, el, poly
from l45_h4 import rect, path, dashed, thin, tube, sun
from l5_two_strands import big

OUT = sys.argv[1]
CREAM, WIND, WATER, WOOD, SKIN, SKIN2 = '#f4ead5', '#1f7a9c', '#8fcbea', '#c98f4e', '#b9794e', '#8f5a3a'
RED, ORANGE, BLUE, GREEN, PURPLE = '#d9503f', '#f0973a', '#4f84c4', '#5fae4a', '#7a5ba6'

def save(key, body, bg=CREAM):
    open(os.path.join(OUT, key + '.svg'), 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))

def smooth(p):
    d = f'M{p[0][0]},{p[0][1]}'
    for i in range(1, len(p) - 1):
        mx, my = ((p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2) if i < len(p) - 2 else p[-1]
        d += f' Q{p[i][0]},{p[i][1]} {mx},{my}'
    return d if len(p) > 2 else d + f' L{p[1][0]},{p[1][1]}'

def arr(pts, col=WIND, w=7):  # an arrow along points, smooth
    (ax, ay), (bx, by) = pts[-2], pts[-1]
    a = math.atan2(by - ay, bx - ax); h = w * 3
    q = [(bx + math.cos(a) * h * .6, by + math.sin(a) * h * .6), (bx + math.cos(a + 2.4) * h, by + math.sin(a + 2.4) * h), (bx + math.cos(a - 2.4) * h, by + math.sin(a - 2.4) * h)]
    return f'<path d="{smooth(pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in q)}" fill="{col}"/>'

def at(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def floor(y, f='#d9c49a'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{f}"/>' + thin(0, y, 800, y)
def lim(x0, y0, e, h, col, sk, w=22):  # an arm: shoulder, elbow, hand
    return tube(f'M{x0},{y0} L{e[0]},{e[1]} L{h[0]},{h[1]}', w, col) + circ(h[0], h[1], 14, sk)

def head(sk=SKIN, hair='bun', shut=False, look=0):
    b = circ(0, -328, 17, INK) if hair == 'bun' else el(-38, -262, 14, 30, INK) + el(38, -262, 14, 30, INK) if hair == 'plaits' else ''
    if hair == 'scarf': b += el(0, -262, 54, 60, PURPLE)
    b += rect(-11, -232, 22, 32, sk, 4) + circ(0, -268, 42, sk)
    b += path('M-43,-268 Q-42,-314 0,-314 Q42,-314 43,-268 Q20,-294 0,-294 Q-20,-294 -43,-268 Z', PURPLE if hair == 'scarf' else INK)
    e = (lambda x: path(f'M{x - 6},-265 q6,6 12,0', 'none', 3)) if shut else (lambda x: dot(x, -265, 4.5))
    return b + e(-15 + look) + e(15 + look) + path(f'M{-10 + look},-247 q10,9 20,0', 'none', 3)

def person(x, y, s=1, shirt=ORANGE, legs=BLUE, hair='bun', sk=SKIN, L=((-58, -150), (-52, -105)), R=((58, -150), (52, -105)), look=0, sit=False, shut=False):
    b = ''
    if sit: b += el(0, -22, 92, 24, legs) ; dy = 78
    else: b += rect(-36, -112, 32, 108, legs, 8) + rect(4, -112, 32, 108, legs, 8) + el(-24, -4, 24, 10, INK) + el(24, -4, 24, 10, INK); dy = 0
    t = head(sk, hair, shut, look) + rect(-43, -208, 86, 112, shirt, 20)
    for sx, arm in ((-36, L), (36, R)):
        if arm: t += lim(sx, -188, arm[0], arm[1], shirt, sk)
    return at(b + f'<g transform="translate(0 {dy})">{t}</g>', x, y, s)

def tumbler(x, y, s=1, f=WATER): return at(path('M-26,-64 L26,-64 L20,0 L-20,0 Z', '#dfe5ec') + path('M-24,-46 L24,-46 L19,-3 L-19,-3 Z', f, 2) + el(0, -64, 26, 6, '#eef2f6'), x, y, s)
def flag(x, y, s=1):  # tissue on a pencil in a tumbler of rice
    strip = path('M5,-168 Q12,-130 6,-88 L24,-88 Q30,-130 22,-168 Z', '#ffffff', 3)
    return at(rect(-5, -172, 11, 124, '#f2c230', 3) + strip + tumbler(0, 0, 1, '#f7f1e0'), x, y, s)
def fan(x, y, s=1):
    b = rect(-8, -110, 16, 100, '#7d8794', 4) + rect(-46, -14, 92, 14, '#5d6672', 6) + circ(0, -160, 66, '#eef6fa')
    b += ''.join(f'<ellipse class="o" cx="0" cy="-192" rx="17" ry="28" fill="{BLUE}" transform="rotate({a} 0 -160)"/>' for a in (0, 120, 240)) + circ(0, -160, 10, INK)
    return at(b + f'<circle cx="0" cy="-160" r="44" fill="none" stroke="{INK}" stroke-width="1.5"/>', x, y, s)
def fantop(x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-50, -18, 44, 36, '#7d8794', 8) + el(0, 0, 11, 52, '#cfe4ef') + circ(6, 0, 7, INK) + '</g>'
def boxtop(x, y, w, h, left=True, right=True, f='#e3b777'):  # a box seen from above; the thick line is a wall
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" opacity=".45"/>'
    sides = [((x, y), (x + w, y)), ((x, y + h), (x + w, y + h))] + ([((x, y), (x, y + h))] if left else []) + ([((x + w, y), (x + w, y + h))] if right else [])
    return b + ''.join(f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="#8a5526" stroke-width="16" stroke-linecap="round"/>' for p, q in sides)
def banana(x, y, s=1): return at(path('M-40,-20 Q0,22 44,-22 Q48,-30 38,-34 Q0,-6 -34,-32 Q-46,-30 -40,-20 Z', '#f6d042'), x, y, s)
def plate(x, y, s=1): return at(el(0, 0, 62, 17, '#dfe5ec') + ''.join(el(a, -12, 24, 13, '#fffdf5') for a in (-26, 26, 0)), x, y, s)
def shirt(x, y, s=1, f=BLUE): return at(path('M-30,-50 L-70,-26 L-54,6 L-36,-4 L-36,58 L36,58 L36,-4 L54,6 L70,-26 L30,-50 Q0,-28 -30,-50 Z', f), x, y, s)
def house(x, y, s=1): return at(rect(-46, -6, 92, 66, '#fff3da', 2) + poly([(-62, -4), (0, -58), (62, -4)], RED) + rect(-13, 20, 26, 40, WOOD, 2), x, y, s)
def q(x, y, size=90): return circ(x, y, size * .6, '#fffaf0') + big(x, y + size * .33, '?', size)
def drop(x, y, s=1, f='#4aa3df'): return at(path('M0,-18 Q16,6 0,16 Q-16,6 0,-18 Z', f, 2), x, y, s)
def table(y): return rect(-10, y, 820, 26, WOOD, 2) + f'<rect x="0" y="{y + 26}" width="800" height="{600 - y}" fill="#e9dabb"/>'
def sofa(x, y, s=1): return at(rect(-120, -130, 240, 90, PURPLE, 20) + rect(-130, -75, 260, 65, '#9476c4', 12) + rect(-150, -95, 42, 90, PURPLE, 14) + rect(108, -95, 42, 90, PURPLE, 14), x, y, s)
def star(x, y, r=20): return poly([(round(x + math.sin(k * math.pi / 5) * (r if k % 2 == 0 else r * .45)), round(y - math.cos(k * math.pi / 5) * (r if k % 2 == 0 else r * .45))) for k in range(10)], '#ffd84a')
def card(x, y, w, h, body='', f='#fffdf6'): return rect(x, y, w, h, f, 10) + body

# --- opening
b = ''
for i, (name, n) in enumerate((('shirt', 'once'), ('food', '4 times'), ('water', '6 times'), ('breath', 'all day and night'))):
    y = 130 + i * 115
    b += thin(30, y + 56, 770, y + 56, '#cdbb92', 2)
    if i == 0: b += shirt(75, y - 2, .62)
    if i == 1: b += ''.join(plate(x, y + 12, .8) for x in (80, 210, 340, 470))
    if i == 2: b += ''.join(tumbler(x, y + 34, .95) for x in (60, 145, 230, 315, 400, 485))
    if i == 3: b += f'<path d="M30,{y}' + ''.join(f' q12,-44 24,0 q12,44 24,0' for _ in range(11)) + f'" fill="none" stroke="{WIND}" stroke-width="6"/>'
    b += big(785, y + (52 if i == 3 else 8), n, 30, a='end') if i < 3 else big(785, y - 2, 'all day', 30, a='end') + big(785, y + 32, 'and night', 30, a='end')
save('hook', big(400, 48, 'How often in one day?', 36) + b)

# --- cards
save('expl.0.0', big(185, 52, 'go inside you', 32) + big(630, 52, 'stay outside you', 32) +
     path('M330,580 L330,270 L460,130 L590,270 L590,580 Z', '#fbe9c9') + path('M310,285 L460,122 L610,285', 'none', 16, RED) +
     person(460, 572, .9, hair='plaits') +
     arr([(150, 210), (290, 290), (428, 338)], WIND) + big(95, 205, 'air', 32) +
     arr([(165, 350), (300, 356), (428, 350)], '#2f6fb0') + tumbler(95, 390, 1) + big(95, 425, 'water', 30) +
     arr([(165, 490), (320, 440), (432, 362)], '#b5541c') + plate(92, 500, .9) + big(95, 548, 'food', 30) +
     big(700, 200, 'a home', 32) + thin(645, 212, 585, 262) + big(700, 410, 'clothes', 32) + thin(640, 402, 502, 425))

def lungs(x, y, s=1): return at(path('M-8,-40 Q-44,-30 -46,30 Q-44,48 -14,36 Q-6,10 -8,-40 Z', '#f0a3a0') + path('M8,-40 Q44,-30 46,30 Q44,48 14,36 Q6,10 8,-40 Z', '#f0a3a0') + tube('M0,-104 L0,-50 M0,-50 L-14,-34 M0,-50 L14,-34', 5, '#f7d7d2'), x, y, s)
chest = at(head(SKIN, 'plaits') + rect(-76, -208, 152, 190, '#f6c48a', 40) + lungs(0, -110, 1.35), 400, 610, 1.75)
save('expl.1', chest + arr([(150, 110), (250, 200), (368, 165)], WIND, 9) + big(130, 90, 'air goes in', 32) +
     arr([(436, 165), (560, 190), (650, 120)], '#b5541c', 9) + big(665, 90, 'air goes out', 32) +
     big(100, 430, 'lungs', 34) + thin(150, 420, 322, 420))

b = ''
for k in range(20):
    x, y = 85 + (k % 10) * 70, 250 + (k // 10) * 130
    b += path(f'M{x - 24},{y} q12,-20 24,0 q12,20 24,0', 'none', 6, WIND) + path(f'M{x - 24},{y + 20} q12,-20 24,0 q12,20 24,0', 'none', 6, WIND) + big(x, y + 62, str(k + 1), 26)
save('expl.1.0', big(400, 80, '1 minute of sitting quietly', 36) + big(400, 135, 'about 20 breaths', 34, WIND) + b + big(400, 535, 'one breath every 3 seconds', 32))

save('expl.2', person(390, 560, 1.45, hair='short', shirt='#f6c48a', legs='#f6c48a', look=0) + path('M300,420 h180 v110 h-180 Z', 'none', 1, 'none') +
     tumbler(120, 175, 1.2) + big(120, 215, 'water in', 32) + arr([(165, 130), (260, 110), (355, 192)], '#2f6fb0', 9) +
     arr([(430, 205), (520, 190), (580, 150)], '#5b9dbd', 8) + big(665, 125, 'with your', 30) + big(665, 160, 'breath', 30) +
     ''.join(drop(x, y, .9) for x, y in ((470, 300), (486, 335), (478, 372))) + arr([(500, 335), (560, 335)], '#5b9dbd', 8) + big(665, 345, 'as sweat', 30) +
     arr([(410, 430), (500, 480), (565, 480)], '#5b9dbd', 8) + big(665, 490, 'as wee', 30) + big(665, 70, 'water out', 32, '#2f6fb0'))

save('expl.2.0', plate(120, 310, 1.35) + big(120, 375, 'food', 34) +
     arr([(210, 270), (300, 150), (375, 130)], '#b5541c', 8) + arr([(220, 300), (375, 300)], '#b5541c', 8) + arr([(210, 330), (300, 455), (375, 470)], '#b5541c', 8) +
     at(rect(-20, -112, 26, 60, BLUE, 8) + tube('M-6,-56 L-50,-34', 20, BLUE) + tube('M4,-104 L44,-76 L40,-22', 20, BLUE) + head(SKIN, 'plaits', look=8) + rect(-36, -208, 72, 112, ORANGE, 20) + lim(-28, -186, (-64, -150), (-40, -120), ORANGE, SKIN, 18) + lim(28, -186, (66, -160), (88, -200), ORANGE, SKIN, 18), 470, 200, .58) + big(660, 140, 'move', 34) +
     person(425, 385, .36, hair='short') + person(480, 385, .5, hair='short') + person(550, 385, .65, hair='short') + big(690, 310, 'grow', 34) +
     person(470, 575, .55, shirt='#c94f4f', hair='plaits') + ''.join(path(f'M{x},540 q-10,-16 0,-30 q10,-14 0,-30', 'none', 5, RED) for x in (415, 525)) + big(672, 490, 'keep warm', 34))

b = ''
for i, (n, t, c, L) in enumerate((('air', 'a few minutes', WIND, 30), ('water', 'a few days', '#2f6fb0', 110), ('food', 'some weeks', '#b5541c', 370))):
    y = 200 + i * 135
    b += (path(f'M45,{y - 18} q20,-24 40,0 q20,24 40,0 M45,{y + 12} q20,-24 40,0 q20,24 40,0', 'none', 7, WIND) if i == 0 else tumbler(85, y + 30, 1) if i == 1 else plate(85, y + 10, .9))
    b += big(85, y + 62, n, 28) + rect(175, y - 24, L, 46, c, 6) + big(190 + L, y + 10, t, 32, a='start')
save('expl.2.1', big(400, 60, 'How long can a person live without it?', 34) + b + big(400, 585, 'the bars are not to scale', 24))

cap = path('M-60,20 Q-56,-46 0,-46 Q56,-46 60,20 Z', RED) + path('M50,8 Q112,10 118,30 L-60,24 Z', '#b43c2f')
rain = path('M-34,-70 Q0,-92 34,-70 L92,44 L62,58 L44,26 L44,92 L-44,92 L-44,26 L-62,58 L-92,44 Z', '#f6c93c') + path('M-30,-70 Q0,-40 30,-70', 'none', 4) + thin(0, -54, 0, 92) + ''.join(dot(9, y, 4) for y in (-30, 5, 40, 75))
sweat = path('M-32,-62 Q0,-44 32,-62 L96,44 L66,58 L46,22 L46,82 L-46,82 L-46,22 L-66,58 L-96,44 Z', '#a7417c') + ''.join(path(f'M-44,{y} ' + 'l11,-10 l11,10 ' * 4, 'none', 3, '#f3c9df') for y in (20, 48)) + rect(-46, 74, 92, 14, '#7d2f5c', 4)
chap = ''.join(f'<g transform="translate({x} 0)">' + path('M-26,60 Q-34,0 -28,-44 Q-14,-72 14,-62 Q34,-44 26,0 Q22,40 24,60 Q0,80 -26,60 Z', WOOD) + path('M0,-44 Q-26,-20 -27,4 M0,-44 Q24,-20 26,4', 'none', 8, '#5a3a22') + '</g>' for x in (-42, 42))
b = ''
for (x, y, d, n, t) in ((200, 150, cap, 'cap', 'shades your head'), (600, 150, rain, 'raincoat', 'keeps rain off'), (200, 430, sweat, 'sweater', 'keeps you warm'), (600, 430, chap, 'chappals', 'protect your feet')):
    b += rect(x - 185, y - 128, 370, 272, '#fffaf0', 16) + at(d, x, y - 34, .86) + big(x, y + 88, n, 30) + big(x, y + 122, t, 27, '#4d4660')
save('expl.3', b)

save('expl.4', floor(510, '#9cc77c') + ''.join(drop(x, y, 1) for x, y in ((250, 60), (330, 35), (410, 50), (500, 30), (590, 65))) +
     rect(240, 250, 330, 260, '#fff3da', 0) + rect(240, 250, 20, 260, WOOD, 0) + rect(550, 250, 20, 80, WOOD, 0) + rect(550, 420, 20, 90, WOOD, 0) + poly([(205, 255), (405, 105), (605, 255)], RED) +
     rect(300, 450, 130, 24, '#9476c4', 6) + rect(300, 474, 14, 36, WOOD, 2) + rect(416, 474, 14, 36, WOOD, 2) + rect(308, 432, 44, 20, '#fff', 8) +
     arr([(430, 90), (530, 165), (640, 250)], '#2f6fb0') + big(700, 190, 'rain', 29) + big(700, 222, 'runs off', 29) +
     arr([(30, 320), (130, 320), (222, 320)], RED, 8) + big(112, 365, 'the wall', 28) + big(112, 398, 'stops the wind', 28) +
     arr([(740, 375), (650, 375), (480, 375)], WIND, 8) + big(690, 430, 'fresh air', 28) + big(690, 462, 'comes in', 28) + big(690, 345, 'window', 26) + big(405, 220, 'roof', 30, '#fff'))

def room(x, y, n, body, f): return rect(x, y, 330, 210, f, 0) + body + big(x + 165, y + 36, n, 29)
save('expl.5', poly([(40, 130), (400, 15), (760, 130)], RED) +
     room(70, 130, 'kitchen', rect(90, 270, 180, 70, '#cfd6dd', 4) + rect(125, 252, 100, 18, '#5d6672', 4) + path('M128,206 h94 v38 q0,8 -8,8 h-78 q-8,0 -8,-8 Z', '#9aa6b2') + thin(112, 214, 128, 214, INK, 7) + thin(222, 214, 238, 214, INK, 7) + rect(300, 210, 60, 130, WATER, 6), '#fdf0d5') +
     room(400, 130, 'bedroom', rect(440, 285, 230, 34, '#9476c4', 8) + rect(440, 319, 16, 21, WOOD, 2) + rect(654, 319, 16, 21, WOOD, 2) + rect(450, 262, 66, 26, '#fff', 12), '#e6ecf7') +
     room(70, 340, 'bathroom', path('M120,470 h100 l-12,76 h-76 Z', BLUE) + el(170, 470, 50, 11, WATER) + path('M262,508 h50 l-6,40 h-38 Z', RED) + path('M312,515 q24,8 -3,26', 'none', 6) + tube('M330,400 h40 v24', 8, '#9aa6b2'), '#dceef2') +
     room(400, 340, 'living room', sofa(565, 550, .8), '#f7e3d3') + thin(0, 552, 800, 552, INK, 5))

save('expl.6', big(400, 48, 'three homes, for three kinds of weather', 32) + floor(440, '#dcc790') + ''.join(thin(x, 90, x, 470, '#a89568', 2) for x in (268, 532)) +
     at(''.join(rect(x, -150, 10, 150, WOOD, 2) for x in (-90, -35, 25, 80)) + rect(-100, -220, 200, 70, '#e0bd7b', 2) + poly([(-120, -218), (0, -300), (120, -218)], '#b9954f') + rect(-14, -204, 32, 54, '#6b4a2a', 2), 134, 440) +
     at(poly([(-112, 0), (-60, -116), (60, -116), (112, 0)], '#4a423f') + poly([(-22, 0), (0, -84), (22, 0)], '#1f1a19') + thin(-60, -116, -60, -140, WOOD, 6) + thin(60, -116, 60, -140, WOOD, 6), 400, 440) +
     at(rect(-84, -116, 168, 116, '#c98a5a', 26) + poly([(-108, -108), (0, -208), (108, -108)], '#d9b96a') + rect(-18, -74, 36, 74, '#6b4a2a', 2), 666, 440) +
     big(134, 505, 'Assam', 30) + big(134, 545, 'on tall legs', 26) + big(400, 505, 'Ladakh', 30) + big(400, 545, 'a tent to carry', 26) + big(666, 505, 'Rajasthan', 30) + big(666, 545, 'thick mud walls', 26))
save('expl.6.0', rect(0, 400, 800, 200, WATER, 0) + ''.join(path(f'M{x},{y} q20,-12 40,0 q20,12 40,0', 'none', 4, '#3f87b0') for x, y in ((40, 450), (640, 470), (330, 540), (90, 550), (560, 560))) +
     ''.join(rect(x, 300, 18, 210, WOOD, 2) for x in (190, 300, 430, 560)) + rect(165, 285, 440, 24, '#a8763a', 3) + rect(185, 165, 400, 122, '#e0bd7b', 2) + ''.join(thin(x, 168, x, 285, '#a8763a', 2) for x in range(205, 580, 20)) +
     poly([(140, 172), (250, 60), (520, 60), (630, 172)], '#b9954f') + rect(350, 195, 62, 90, '#6b4a2a', 2) + rect(230, 200, 66, 46, '#fff3da', 2) + rect(470, 200, 66, 46, '#fff3da', 2) +
     big(700, 250, 'dry floor', 28) + thin(645, 262, 608, 290) + big(700, 360, 'bamboo legs', 28) + thin(640, 368, 582, 380) + big(700, 510, 'flood water', 30), '#dcebf2')
save('expl.6.1', poly([(0, 330), (150, 120), (290, 290), (430, 90), (620, 300), (720, 190), (800, 300), (800, 340), (0, 340)], '#a9b4c6') + poly([(150, 120), (118, 166), (150, 156), (184, 162)], '#fff') + poly([(430, 90), (390, 146), (430, 136), (478, 144)], '#fff') + floor(330, '#cdb98a') +
     poly([(170, 500), (270, 300), (530, 300), (630, 500)], '#4a423f') + ''.join(thin(270 + k * 52, 300, 170 + k * 92, 500, '#6d625d', 3) for k in range(6)) + poly([(355, 500), (400, 345), (445, 500)], '#1f1a19') +
     thin(270, 300, 270, 262, WOOD, 9) + thin(530, 300, 530, 262, WOOD, 9) + dashed([(270, 268), (90, 490)], INK, 4) + dashed([(530, 268), (710, 490)], INK, 4) + big(400, 560, 'tent of yak hair, held by ropes', 30), '#cfe6f3')
save('expl.6.2', sun(690, 90, 42) + floor(440, '#ecd08f') + rect(230, 260, 340, 200, '#c98a5a', 50) + poly([(190, 275), (400, 90), (610, 275)], '#d9b96a') + ''.join(thin(400, 95, x, 270, '#a8863e', 2) for x in range(230, 590, 40)) + rect(362, 335, 76, 125, '#6b4a2a', 4) +
     big(110, 190, 'dry grass', 28) + thin(165, 200, 262, 215) + big(115, 360, 'thick', 28) + big(115, 392, 'mud wall', 28) + thin(172, 370, 236, 370), '#fbeecb')

def w(x, y, still=True): return el(x + 26, y, 27, 9, '#fff') + circ(x, y, 9, '#f2c230')
save('expl.7', big(400, 50, 'the wind box from above', 32) + fantop(95, 300, 1.3) + boxtop(300, 190, 230, 220, True, False) +
     arr([(145, 255), (230, 180), (330, 130), (560, 130), (745, 190)]) + arr([(145, 345), (230, 420), (330, 470), (560, 470), (745, 410)]) + arr([(150, 300), (262, 300)]) +
     w(385, 300) + big(412, 358, 'flag', 28) + big(95, 420, 'fan', 30) + big(640, 290, 'open door', 28) + big(412, 255, 'calm air', 28) + big(255, 545, 'closed wall', 28) + dashed([(262, 515), (295, 425)], INK, 3) + big(640, 530, 'wind', 30, WIND))
save('expl.7.0', floor(480) + rect(330, 250, 44, 230, '#c8674a', 2) + ''.join(thin(330, y, 374, y, INK, 2) for y in range(283, 480, 33)) +
     arr([(40, 220), (200, 200), (350, 150), (520, 160), (740, 235)]) + arr([(40, 290), (190, 285), (340, 190), (520, 205), (740, 285)]) + arr([(40, 390), (180, 390), (295, 390)]) +
     el(465, 400, 75, 78, '#dff0e0') + flag(450, 480, .8) + big(100, 170, 'wind', 32, WIND) + big(352, 530, 'wall', 32) + big(480, 300, 'calm air', 30) + big(672, 400, 'further away', 27) + big(672, 433, 'it is windy again', 27))
b = ''
for x, left, t in ((0, False, 'door towards the fan'), (400, True, 'door away from the fan')):
    b += fantop(x + 65, 290, .95) + boxtop(x + 180, 210, 140, 160, left, not left) + big(x + 200, 490, t, 29)
    b += (arr([(85, 260), (190, 255), (290, 262), (295, 305), (240, 330)]) if not left else arr([(485, 250), (530, 190), (600, 155), (760, 175)]) + arr([(485, 330), (530, 390), (600, 428), (760, 405)]) + w(x + 228, 290))
    if not left: b += path('M232,290 q14,-16 26,-4 q12,12 26,-4', 'none', 11, '#fff') + circ(228, 290, 9, '#f2c230')
save('expl.7.1', thin(400, 90, 400, 540, '#cdbb92', 3) + big(400, 50, 'the same box, turned', 32) + b + big(200, 530, 'wind comes in', 29, WIND) + big(600, 530, 'wind goes around', 29, WIND))

pan = tube('M60,0 h86', 12, '#3b3b44') + path('M-66,-22 h128 l-14,44 h-100 Z', '#5d6672') + ''.join(path(f'M{x},-40 q-10,-14 0,-26 q10,-12 0,-26', 'none', 4, '#8b8b93') for x in (-30, 0, 30))
ket = path('M-50,40 Q-60,-30 0,-34 Q60,-30 50,40 Z', '#b9c4ce') + path('M46,-6 L86,-34 L92,-24 L52,24 Z', '#b9c4ce') + path('M-34,-30 Q0,-82 34,-30', 'none', 8) + circ(0, -38, 7, INK) + path('M96,-44 q12,-12 4,-26', 'none', 4, '#8b8b93')
sock = rect(-58, -58, 116, 116, '#fff', 14) + circ(0, -24, 11, INK) + circ(-24, 16, 8, INK) + circ(24, 16, 8, INK)
med = rect(-36, -36, 72, 96, '#9c5a2c', 10) + rect(-24, -62, 48, 26, '#fff', 5) + rect(-36, -8, 72, 40, '#fff', 0) + thin(0, 0, 0, 24, RED, 7) + thin(-12, 12, 12, 12, RED, 7)
b = ''
for (x, y, d, n) in ((200, 170, pan, 'a hot pan'), (600, 170, ket, 'a hot kettle'), (200, 430, sock, 'an electric socket'), (600, 430, med, 'medicine')):
    b += rect(x - 180, y - 105, 360, 242, '#fffaf0', 16) + at(d, x - (20 if d == pan else 0), y - 2, 1) + big(x, y + 112, n, 30)
save('expl.8', big(400, 42, 'Only a grown-up handles these', 34) + b)
save('expl.8.0', f'<rect x="0" y="330" width="800" height="270" fill="#8a8f96"/><rect x="0" y="300" width="800" height="34" fill="#d8d3c4"/>' + ''.join(f'<rect x="{x}" y="345" width="44" height="245" fill="#fff"/>' for x in (270, 350, 430, 510)) +
     person(430, 540, 1.15, shirt='#3f8f7a', legs='#4d4660', hair='bun', sk=SKIN2, L=((-62, -150), (-76, -108)), look=10) + person(290, 540, .78, hair='plaits', R=((54, -152), (68, -158)), look=6) +
     at(path('M-90,0 v-44 q4,-10 20,-12 l22,-42 h86 l34,42 q18,4 18,18 v38 Z', RED) + rect(-34, -88, 32, 30, '#dff0f8', 3) + rect(6, -88, 32, 30, '#dff0f8', 3) + circ(-50, 0, 20, INK) + circ(50, 0, 20, INK), 695, 430, 1) +
     big(690, 510, 'car', 30, '#fff') + big(110, 545, 'zebra', 28, '#fff') + big(110, 577, 'crossing', 28, '#fff') + thin(178, 560, 262, 568, '#fff', 4), '#cfe6f3')

crow = path('M-120,10 Q-60,-64 20,-58 Q70,-60 92,-30 Q60,40 -20,48 Q-70,44 -190,70 Q-176,40 -120,10 Z', '#33333d') + path('M-110,16 Q-30,-28 24,0 Q-30,44 -130,44 Z', '#23232b', 3) + circ(96, -44, 42, '#33333d') + path('M44,-44 Q60,-6 96,-4 Q60,22 30,10 Q26,-24 44,-44 Z', '#8d8b92', 2) + path('M126,-56 L186,4 L118,-18 Z', '#1b1b20') + circ(108, -54, 7, '#fff') + dot(109, -54, 4) + tube('M-30,46 L-34,112', 5, '#33333d') + tube('M4,44 L4,112', 5, '#33333d') + thin(-56, 114, -14, 114, INK, 6) + thin(-16, 114, 26, 114, INK, 6)
save('expl.9', floor(470, '#d9c49a') + ''.join(rect(x, 190, 10, 280, '#9fb3c4', 0) for x in range(20, 800, 65)) + rect(-10, 175, 820, 20, '#8097aa', 0) + at(crow, 320, 376, 1.2) + path('M480,390 h210 q-10,84 -80,86 h-50 q-70,-2 -80,-86 Z', '#dfe5ec') + el(585, 392, 103, 17, '#8fcbea') + big(585, 535, 'bowl of water', 30), '#cfe6f3')
leaf = lambda x, y, r: el(x, y, 30, 15, GREEN, r)
plant = path('M-60,0 h120 l-16,92 h-88 Z', '#c8674a') + rect(-68, -14, 136, 22, '#b4563b', 4) + tube('M0,-14 L0,-190 M0,-80 L-52,-130 M0,-80 L52,-130', 6, '#5d8a3c') + ''.join(leaf(*v) for v in ((-30, -56, 20), (30, -56, -20), (-62, -140, 30), (62, -140, -30), (-30, -120, 30), (30, -116, -30), (-26, -180, 30), (26, -180, -30), (0, -210, 90)))
save('expl.9.1', floor(500) + sun(110, 100, 44) + plant.join((f'<g transform="translate(400 400) scale(1.1)">', '</g>')) + arr([(165, 135), (240, 180), (305, 222)], '#d98a12', 9) + big(110, 200, 'light', 34) +
     arr([(700, 230), (600, 235), (500, 250)], WIND, 9) + big(715, 200, 'air', 34) + arr([(690, 350), (600, 320), (475, 385)], '#2f6fb0', 9) + tumbler(725, 420, 1.3) + big(725, 460, 'water', 32), '#eaf3e2')

def bed(x, y, f): return at(rect(0, -34, 8, 48, WOOD, 2) + rect(8, -16, 88, 16, f, 4) + rect(12, -26, 24, 12, '#fff', 5) + rect(92, -22, 8, 36, WOOD, 2), x, y)
save('expl.10', thin(400, 20, 400, 580, '#cdbb92', 3) + big(200, 60, 'before', 36) + big(600, 60, 'after the cleaning', 34) + ''.join(
     tube(f'M{x + 60},130 h110 v46', 16, '#9aa6b2') + rect(x + 90, 108, 34, 16, '#5d6672', 4) + drop(x + 170, 215, 1.2, wc) + tumbler(x + 170, 320, 1.3, wc) + big(x + 285, 290, 'drinking', 27) + big(x + 285, 322, 'water', 27) +
     f'<path d="M{x + 30},430 h330 M{x + 30},500 h330" stroke="{INK}" stroke-width="7" fill="none"/><rect x="{x + 30}" y="434" width="330" height="62" fill="{wc}"/>' + ex + big(x + 195, 550, t, 29)
     for x, wc, ex, t in ((0, '#a58c52', ''.join(circ(k, yy, 19, '#6b5230') for k, yy in ((170, 470), (200, 455), (205, 482), (235, 468))), 'the drain is blocked'), (400, WATER, arr([(480, 465), (700, 465)], '#2f6fb0'), 'the drain is open'))))
save('expl.10.0', big(400, 56, 'the first winter in the army hospital', 32) + big(400, 130, '1 died of a wound', 32, RED) + bed(350, 205, RED) + big(400, 300, '10 died of an illness', 32, '#2f6fb0') + ''.join(bed(50 + (k % 5) * 145, 380 + (k // 5) * 90, BLUE) for k in range(10)) + big(400, 550, 'each bed stands for one soldier who died', 28))

# --- new words
save('term.2', f'<rect x="0" y="500" width="800" height="100" fill="#b9b4a6"/>' + rect(70, 110, 420, 22, RED, 4) + rect(90, 130, 14, 372, '#5d6672', 0) + rect(456, 130, 14, 372, '#5d6672', 0) + big(280, 98, 'BUS STOP', 30) +
     person(310, 530, 1.15, shirt='#3f8f7a', legs='#4d4660', sk=SKIN2, L=((-62, -150), (-76, -108))) + person(170, 530, .78, hair='plaits', R=((54, -152), (68, -158))) +
     person(660, 530, 1.15, shirt='#8a8f96', legs='#3b3b44', hair='short') + big(240, 580, 'your family', 30) + big(660, 580, 'a stranger', 30), '#dcebf2')

# --- steps
hand = lambda f: path('M-46,70 Q-60,20 -58,-10 L-58,-60 q9,-14 18,0 L-38,-20 L-34,-84 q10,-14 20,0 L-12,-24 L-6,-94 q10,-14 20,0 L16,-22 L24,-76 q10,-14 19,0 L44,10 L74,-22 q16,-6 16,10 L52,58 Q46,76 40,84 L-36,84 Z', f)
save('setup.a1.0', floor(470) + person(230, 520, 1.25, hair='plaits', sit=True, R=((66, -140), (100, -168)), L=((-50, -130), (-30, -96))) + at(hand(SKIN), 560, 250, 1.55) +
     arr([(425, 120), (440, 135), (462, 148)], RED, 8) + big(410, 105, 'little finger: air', 28) + big(590, 62, 'next: water', 28) + thin(560, 74, 524, 108) + big(708, 92, 'middle: food', 26) + thin(626, 90, 590, 104) + tumbler(450, 520, 1.1) + banana(590, 510, 1))
save('setup.a1.1', thin(400, 30, 400, 570, '#cdbb92', 3) + floor(520) + person(200, 530, 1.35, hair='plaits', L=((-62, -140), (-8, -150))) + f'<rect x="690" y="0" width="110" height="520" fill="#a8c0d0"/>' + thin(690, 0, 690, 520) + person(560, 530, 1.35, hair='plaits', R=((66, -170), (88, -196))) + big(200, 60, 'touch your clothes', 30) + big(545, 60, 'touch the wall', 30) + big(746, 300, 'wall', 30))
clock = circ(0, 0, 70, '#fff') + ''.join(thin(math.sin(a) * 56, -math.cos(a) * 56, math.sin(a) * 64, -math.cos(a) * 64, INK, 4) for a in [k * math.pi / 6 for k in range(12)]) + thin(0, 0, 0, -46, INK, 6) + thin(0, 0, 26, 16, INK, 7) + thin(0, 0, -34, 36, RED, 3) + dot(0, 0, 6)
save('setup.a1.2', floor(470) + at(clock, 400, 120, 1.1) + person(220, 530, 1.2, hair='plaits', sit=True, L=((-60, -130), (-50, -90)), R=((60, -130), (50, -90)), shut=True) + person(590, 540, 1.3, shirt='#3f8f7a', legs='#4d4660', sk=SKIN2, look=-8) + big(220, 580, 'breathe as always', 30) + big(590, 585, 'counts for 1 minute', 30))
small = at(rect(-4, -104, 9, 120, '#f2c230', 3) + path('M4,-100 Q10,-70 5,-40 L20,-40 Q24,-70 18,-100 Z', '#fff', 3), 0, 0)
save('setup.a2.0', floor(490) + fan(110, 530, 1.15) + big(110, 575, 'fan', 30) + sofa(630, 490, .95) + person(380, 560, 1.25, hair='plaits', R=((68, -128), (96, -88)), L=((-60, -140), (-50, -100))) + at(small, 500, 452, 1) + big(570, 580, 'knee height', 28) + dashed([(500, 480), (500, 556)], INK, 3) + star(292, 438, 16) + star(325, 425, 16) + star(312, 450, 16) + big(245, 535, '3 stars', 28))
save('setup.a2.1', floor(430) + person(560, 540, 1.3, hair='plaits', look=-12, L=((-62, -160), (-98, -180))) + star(470, 540, 32) + big(330, 550, 'paper star', 30) + q(190, 260, 110) + dashed([(420, 300), (270, 270)], INK, 4) + big(190, 390, 'What is here?', 30))
b = ''.join(thin(120, y, 680, y) for y in (150, 240, 330, 420, 510)) + thin(430, 70, 430, 510)
save('setup.e1.6', rect(120, 70, 560, 440, '#fffdf6', 6) + b + big(275, 122, 'shelter', 32) + big(555, 122, 'the flag', 32) + big(275, 205, 'no shelter', 28) + big(275, 295, 'tunnel', 28) + big(275, 370, 'box, door', 27) + big(275, 402, 'towards the fan', 27) + big(275, 460, 'box, door', 27) + big(275, 492, 'away from the fan', 27) + ''.join(big(555, y, '?', 42, '#b9a67c') for y in (210, 300, 390, 480)))
save('setup.e1.1', floor(450) + fan(130, 510, 1.5) + flag(640, 510, 1.1) + big(130, 560, 'fan', 32) + big(640, 560, 'flag', 32) + thin(190, 535, 590, 535, INK, 4) + thin(190, 522, 190, 548, INK, 4) + thin(590, 522, 590, 548, INK, 4) + big(390, 575, 'two big steps', 32))
def carton(x, y, s=1): return at(poly([(-170, -150), (-90, -220), (190, -220), (110, -150)], '#e3b777') + poly([(-170, -150), (-90, -220), (-90, -60), (-170, 10)], '#8a5a30') + poly([(-150, -128), (-106, -168), (-106, -66), (-150, -22)], '#cfe6f3') + poly([(-170, -150), (110, -150), (110, 10), (-170, 10)], '#c98f4e') + poly([(110, -150), (190, -220), (190, -60), (110, 10)], '#b07a3c'), x, y, s)
tun = poly([(-150, -170), (90, -170), (190, -230), (-50, -230)], '#e3b777') + poly([(-150, -170), (-50, -230), (-50, -60), (-150, 0)], '#a8763a') + poly([(-50, -230), (190, -230), (190, -60), (-50, -60)], '#a8763a') + poly([(-150, 0), (90, 0), (190, -60), (-50, -60)], '#d3a05c')
open_box = poly([(-60, -240), (230, -240), (230, -60), (-60, -60)], CREAM) + poly([(-60, -240), (-60, -60), (-160, 20), (-160, -180)], '#a8763a') + poly([(230, -240), (230, -60), (130, 20), (130, -180)], '#c98f4e') + poly([(-60, -60), (230, -60), (130, 20), (-160, 20)], '#e0b26c') + poly([(-60, -240), (230, -240), (130, -180), (-160, -180)], '#e8c48c') + poly([(-160, -180), (130, -180), (130, 20), (-160, 20)], 'none')
save('setup.e1.2', floor(330, '#e3d2a8') + at(open_box, 260, 410, 1.15) + big(270, 500, 'the box is now a tunnel:', 29) + big(270, 536, 'you can look through it', 29) + ''.join(f'<g transform="translate({x} {y}) rotate({r})">' + rect(-60, -24, 120, 48, '#d3a05c', 2) + '</g>' for x, y, r in ((650, 140, 8), (670, 205, -6))) + big(660, 90, 'flaps cut off', 29) + rect(580, 330, 170, 120, '#d3a05c', 2) + big(665, 500, 'cardboard for', 29) + big(665, 536, 'one end, later', 29))
def top(key, left, right, l1, l2):
    save(key, big(400, 50, 'seen from above', 30) + fantop(100, 300, 1.4) + big(100, 420, 'fan', 32) + boxtop(430, 180, 260, 240, left, right) + circ(560, 300, 14, '#f2c230') + big(560, 350, 'flag', 28) +
         (big(330, 250, l1, 28) + arr([(330, 262), (350, 290), (410, 300)], INK, 4) if l1 else '') + big(560, 490, l2, 30))
top('setup.e1.3', False, False, 'open end', 'a tunnel, open at both ends')
top('setup.e1.4', False, True, 'door', 'the other end is closed')
top('setup.e1.5', True, False, 'closed wall', 'the door is on the other side')

def tent(x, y, s=1, door=True): return at(path('M-170,-190 L150,-190 L230,0 L-240,0 Z', '#dfe9f6') + ''.join(path(f'M{-150 + k * 50},-190 L{-205 + k * 68},0', 'none', 2, '#a9bfdd') for k in range(7)) + (poly([(-170, -190), (-240, 0), (-150, 0), (-110, -190)], '#4d4660') if door else ''), x, y, s)
def chair(x, y, s=1, d=1): return at(rect(-38 * d - 5, -190, 12, 190, WOOD, 3) + rect(min(-38 * d, 46 * d), -96, 84, 14, WOOD, 3) + rect(40 * d - 5, -90, 12, 90, WOOD, 3) + rect(min(-38 * d, -38 * d) - 5, -190, 12, 60, '#a8763a', 3), x, y, s)
save('setup.p1.0', floor(510) + chair(545, 530, 1.2, 1) + chair(255, 530, 1.2, -1) + path('M60,520 L210,300 Q300,312 400,318 Q500,312 590,300 L740,520', 'none', 12, '#7fa3d1') + rect(20, 500, 70, 22, RED, 3) + rect(710, 500, 70, 22, RED, 3) + big(400, 275, 'bedsheet', 30) + big(400, 375, 'space', 28) + big(400, 407, 'for you', 28) + arr([(365, 430), (320, 430)], INK, 4) + arr([(435, 430), (480, 430)], INK, 4) + big(70, 565, 'books', 28) + big(725, 565, 'books', 28) + big(400, 70, 'chairs back to back', 32))
save('setup.p1.1', big(400, 48, 'the tent from above', 32) + rect(290, 180, 220, 220, '#dfe9f6', 4) + path('M290,180 H510 V400 H290', 'none', 14, '#7fa3d1') + circ(400, 290, 13, '#f2c230') + big(400, 335, 'flag', 28) + big(215, 240, 'door', 30) + arr([(215, 252), (240, 285), (275, 290)], INK, 4) +
     fantop(90, 340, 1.1) + fantop(710, 290, 1.1, 180) + big(90, 440, 'fan at 1', 32) + big(710, 390, 'fan at 2', 32) + big(560, 450, 'closed side', 28) + thin(560, 424, 522, 370))

save('setup.c1.0', table(430) + fan(160, 430, 1.35) + flag(560, 430, 1.15) + big(160, 510, 'fan', 32) + big(560, 510, 'no shelter yet', 32))
save('setup.c1.1', rect(40, 60, 720, 470, '#e0bd7b', 16) + ''.join(f'<g transform="rotate({r} {x} {y})">' + rect(x - 60, y - 80, 120, 160, c, 6) + rect(x - 60, y - 80, 16, 160, '#fff', 2) + '</g>' for x, y, r, c in ((140, 180, -8, RED), (290, 190, 6, BLUE), (430, 180, -4, PURPLE))) + big(285, 318, 'books', 30) +
     rect(540, 100, 170, 130, '#d3a05c', 2) + big(625, 268, 'card', 30) + path('M90,370 q60,-26 110,0 t110,0 l-6,90 q-50,20 -104,0 t-104,0 Z', '#f0a3b8') + big(200, 505, 'cloth', 30) + circ(440, 410, 46, '#f7e7b0') + circ(440, 410, 24, '#e0bd7b') + big(440, 505, 'tape', 30) + flag(620, 470, .95) + big(620, 508, 'flag', 30))
save('setup.c1.2', big(400, 50, 'seen from above', 30) + f'<circle cx="480" cy="250" r="120" fill="#fffaf0" stroke="{INK}" stroke-width="4" stroke-dasharray="12 10"/>' + big(480, 245, 'your', 32) + big(480, 282, 'shelter', 32) + fantop(110, 250, 1.3) + fantop(480, 500, 1.3, -90) + big(110, 360, 'fan at 1', 32) + big(630, 515, 'fan at 2', 32) + f'<path d="M150,400 Q220,500 380,510" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="12 10"/>' + arr([(370, 509), (392, 511)], RED, 5) + big(185, 520, 'move it', 28, RED))

def need(k, x, y, s=.6):
    if k == 0: return path(f'M{x - 28},{y - 10} q14,-18 28,0 q14,18 28,0 M{x - 28},{y + 14} q14,-18 28,0 q14,18 28,0', 'none', 6, WIND)
    return [None, tumbler(x, y + 26, .85), plate(x, y + 8, .68), shirt(x, y, .5), house(x, y, .6)][k]
names = ('Air', 'Water', 'Food', 'Clothes', 'A home')
row = lambda y: ''.join(card(34 + k * 148, y, 138, 160) + need(k, 103 + k * 148, y + 62) + big(103 + k * 148, y + 142, n, 27) for k, n in enumerate(names))
matka = tube('M-26,-62 h52', 10, '#a5502f') + path('M-26,-58 Q-76,-30 -66,14 Q-50,58 0,58 Q50,58 66,14 Q76,-30 26,-58 Z', '#c8674a')
save('setup.g1.1', ''.join(card(320 + k * 5, 60 - k * 5 + 10, 160, 210) for k in range(4)) + at(matka, 415, 165, .9) + big(415, 252, 'A clay matka', 24) + q(620, 170, 90) + big(190, 160, 'top card', 30) + thin(255, 150, 318, 150) + row(380))
save('setup.g1.2', row(40) + ''.join(f'<rect x="{34 + k * 148}" y="{y}" width="138" height="150" rx="10" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>' for k in range(5) for y in (215, 378)) + big(400, 575, 'two places under each need', 30))
kid2 = person(520, 530, .95, shirt=BLUE, legs='#4d4660', hair='short', look=-8) + person(660, 530, .95, shirt=ORANGE, hair='plaits', look=-8)
save('setup.g2.1', floor(470) + kid2 + person(190, 530, 1.1, shirt='#3f8f7a', legs='#4d4660', hair='scarf', R=((70, -190), (104, -228))) + card(270, 130, 130, 160) + big(335, 242, '?', 90) + big(190, 585, 'caller', 32) + big(590, 585, 'ready to go', 32))
save('setup.g2.2', ''.join(f'<ellipse cx="{x}" cy="180" rx="118" ry="130" fill="#fffaf0" stroke="{INK}" stroke-width="4"/>' + big(x, 360, n, 30) for x, n in ((140, 'a roof'), (400, 'a wall'), (660, 'something else'))) + ''.join(card(300 + k * 9, 410 - k * 5, 130, 150) for k in range(6)) + big(620, 490, '6 weather cards', 30))

# --- covers: the things and the question only
save('flow.a1', at(hand(SKIN), 400, 330, 2.5) + ''.join(big(x, y, str(n), 40) for n, x, y in ((1, 278, 230), (2, 342, 178), (3, 408, 152), (4, 482, 198), (5, 585, 330))))
save('flow.a2', floor(470) + fan(120, 520, 1.15) + sofa(590, 480, 1.1) + at(small, 330, 440, 1.4) + q(360, 130, 100) + star(300, 540, 24) + star(420, 550, 24) + star(660, 545, 24))
save('flow.c1', table(450) + fan(140, 450, 1.3) + flag(560, 450, 1) + f'<path d="M440,450 V250 Q560,140 690,250 V450" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="14 11"/>' + big(560, 165, '?', 90))
save('flow.e1', floor(440) + fan(130, 520, 1.45) + at(open_box, 480, 420, .95) + flag(700, 530, .95) + q(400, 105, 100))

# --- worksheet pictures
save('ws.ws-core.8', floor(520, '#9cc77c') + rect(200, 260, 400, 262, '#fff3da', 0) + poly([(150, 265), (400, 80), (650, 265)], RED) + rect(260, 380, 90, 142, WOOD, 2) + rect(440, 320, 100, 100, '#cfe6f3', 2) + poly([(440, 320), (395, 300), (395, 440), (440, 420)], '#dff0f8') + poly([(540, 320), (585, 300), (585, 440), (540, 420)], '#dff0f8') +
     ''.join(rect(x, y, 62, 62, '#fff', 4) for x, y in ((369, 165), (208, 285), (459, 340))))
save('ws.ws-stretch.9', big(400, 52, 'the wind box from above', 32) + fantop(100, 310, 1.3) + big(100, 430, 'fan', 32) + boxtop(320, 200, 230, 220, True, False) + big(670, 320, 'open side', 30))

# the room before the game: a shawl over the back of the chair, a cap on the seat
fan = rect(-34, 128, 68, 16, '#6d7480', 5) + rect(-5, 50, 10, 80, '#6d7480', 2) + circ(0, 0, 54, '#e6edf5') + ''.join(f'<ellipse cx="0" cy="-25" rx="13" ry="23" fill="#8fb4dd" stroke="{INK}" stroke-width="3" transform="rotate({a})"/>' for a in (0, 120, 240)) + circ(0, 0, 9, INK)
sofa = rect(-130, -130, 260, 120, '#7a5bb5', 20) + rect(-112, -62, 224, 62, '#a48be0', 8) + rect(-150, -86, 46, 100, '#7a5bb5', 14) + rect(104, -86, 46, 100, '#7a5bb5', 14)
seat = rect(-62, -186, 12, 316, WOOD, 3) + rect(50, -186, 12, 316, WOOD, 3) + rect(-74, 0, 148, 18, WOOD, 4) + rect(-74, 18, 12, 140, WOOD, 3) + rect(62, 18, 12, 140, WOOD, 3)
shawl = path('M-84,-156 Q0,-170 84,-156 Q94,-96 88,-40 Q40,-28 0,-36 Q-46,-26 -90,-36 Q-94,-100 -84,-156 Z', RED) + ''.join(thin(x, -152, x * 1.06, -66, '#a93324', 3) for x in (-50, -16, 20, 54)) + path('M-88,-56 Q-44,-48 0,-56 Q44,-48 88,-58', 'none', 9, '#f6c744') + ''.join(thin(x, -33, x - 1, -17, RED, 4) for x in range(-84, 88, 14))
cap = path('M-32,0 Q-30,-38 4,-38 Q34,-36 34,0 Z', BLUE) + path('M30,-4 Q66,-6 74,6 L28,4 Z', '#3a68a8')
table = rect(-100, -110, 200, 20, '#e0b460', 5) + rect(-86, -90, 12, 110, WOOD, 3) + rect(74, -90, 12, 110, WOOD, 3)
save('setup.g2.0', floor(330) + big(400, 52, 'Find these before you start', 33) + at(fan, 96, 236) + at(sofa, 300, 350) + at(table, 672, 372, 1.05) + at(seat + shawl + at(cap, 0, 0), 490, 400) + big(96, 156, 'table fan', 28) + big(290, 198, 'sofa = wall', 28) + big(672, 236, 'table = roof', 28) + big(250, 440, 'shawl', 28) + big(250, 474, 'on the chair', 28) + thin(300, 426, 418, 340, INK, 3) + big(690, 470, 'cap', 28) + thin(660, 460, 540, 396, INK, 3))
