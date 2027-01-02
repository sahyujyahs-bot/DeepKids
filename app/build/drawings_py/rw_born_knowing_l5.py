"""Drawings for sci.animal-behaviour.born-knowing.L5: python3 app/build/drawings_py/rw_born_knowing_l5.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, thin, dashed, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, SKY, BROWN
from l5_two_strands import big, TEAL

out = sys.argv[1]; os.makedirs(out, exist_ok=True)
SKIN, GREYD, FUR, PALE = '#c98d5e', '#5d6070', '#e8a95b', '#fffdf5'
def save(key, body, bg=CREAM):
    with open(f'{out}/{key}.svg', 'w') as f: f.write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))
def t(x, y, s, size=26, col=INK, a='middle'):  # one or more lines, split at |
    return ''.join(big(x, y + k * size * 1.22, w, size, col, a) for k, w in enumerate(s.split('|')))
def arr(x1, y1, x2, y2, col=INK, w=6):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; h = 3.4 * w; bx, by = x2 - ux * h, y2 - uy * h
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2},{y2} {bx - uy * h * .6},{by + ux * h * .6} {bx + uy * h * .6},{by - ux * h * .6}" fill="{col}"/>'
def flip(b, x, y, s=1): return f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
def ground(y, f='#cfe3b0'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{f}"/>' + thin(0, y, 800, y, INK, 3)
def tube(d, w, col): return path(d, 'none', w + 7, INK) + path(d, 'none', w, col)
def leg(x1, y1, x2, y2, w, col): return tube(f'M{x1},{y1} L{x2},{y2}', w, col)

# ---------- animals, all facing right
def cathead(c=FUR, shut=False):
    b = poly([(-30, -18), (-27, -56), (-4, -34)], c) + poly([(30, -18), (27, -56), (4, -34)], c) + el(0, 0, 37, 32, c)
    b += (path('M-20,-4 q7,7 14,0', 'none', 3.5) + path('M6,-4 q7,7 14,0', 'none', 3.5)) if shut else el(-13, -5, 6, 8, '#d8e86a') + dot(-12, -5, 3.5) + el(14, -5, 6, 8, '#d8e86a') + dot(15, -5, 3.5)
    b += poly([(-4, 9), (6, 9), (1, 15)], '#e87a8a') + path('M1,15 q-6,8 -12,3 M1,15 q6,8 12,3', 'none', 2.5)
    return b + ''.join(thin(s * 16, 10, s * 48, 4 + k * 8, INK, 1.8) for s in (-1, 1) for k in range(3)) + ''.join(thin(k, -30, k * .7, -18, '#a86a2c', 4) for k in (-9, 1, 11))
def stripes(xs, y, h): return ''.join(thin(x, y, x - 4, y + h, '#a86a2c', 6) for x in xs)
def cat_pounce(c=FUR):
    b = tube('M-92,10 Q-150,10 -165,-45', 13, c) + leg(-70, 22, -125, 58, 17, c) + leg(-55, 28, -98, 72, 17, c)
    b += leg(60, 5, 128, -22, 16, c) + leg(55, 20, 130, 8, 16, c)
    return b + g(el(0, 0, 95, 38, c) + stripes((-50, -22, 6), -32, 26), 0, 0, 1, -10) + g(cathead(c), 92, -48, 1)
def cat_stand(c=FUR, s=1):
    b = tube('M-80,-10 Q-125,-20 -118,-75', 13, c) + ''.join(leg(x, 20, x, 78, 16, c) for x in (-58, -34, 38, 62))
    return b + el(0, 0, 88, 36, c) + stripes((-45, -18, 10), -32, 26) + g(cathead(c), 88, -38)
def cat_lie(c=FUR):
    return tube('M-70,18 Q-112,28 -106,0', 11, c) + el(-5, 6, 78, 32, c) + stripes((-40, -16, 8), -20, 22) + leg(40, 32, 66, 36, 13, c) + g(cathead(c, True), 74, 2, .95)
def string(x, y): return path(f'M{x},0 C{x-18},{y*.3} {x+18},{y*.6} {x},{y}', 'none', 4, RED) + circ(x, y + 9, 10, RED)
def dog(c='#b9763f', s=1, ear='#7a4a26'):
    b = tube('M-90,-15 Q-130,-40 -120,-80', 13, c) + ''.join(leg(x, 20, x, 88, 18, c) for x in (-66, -38, 44, 70))
    b += el(0, 0, 98, 40, c) + leg(72, -18, 96, -56, 30, c) + el(108, -66, 40, 32, c) + el(146, -56, 28, 17, c) + dot(171, -60, 8) + dot(116, -74, 5)
    return b + path('M84,-90 Q56,-84 66,-36 Q84,-30 96,-72Z', ear)
def fox(c='#50545f', calm=True, tail='#f4f4f4'):
    tl = ('M-82,-8 Q-150,-50 -160,-110', -160, -110) if calm else ('M-82,0 Q-140,20 -158,62', -158, 62)
    b = tube(tl[0], 26, c) + circ(tl[1], tl[2], 14, tail) + ''.join(leg(x, 18, x, 80, 13, '#2f323b') for x in (-60, -38, 42, 62)) + el(0, 0, 86, 32, c)
    h = poly([(-26, -14), (-30, -58), (-2, -32)], c) + poly([(8, -30), (26, -60), (32, -18)], c) + poly([(-32, -18), (32, -22), (78, 14), (20, 30), (-20, 24)], c) + dot(78, 14, 7) + dot(22, -6, 5)
    h += path('M70,20 Q52,32 40,24', 'none', 3, '#fff') if calm else poly([(40, 24), (66, 20), (62, 32)], '#fff')
    return b + leg(62, -14, 80, -36, 24, c) + g(h, 92, -50 if calm else -36)
def pigeon(c='#8b91a8'):
    b = poly([(-62, -4), (-128, 20), (-120, 36), (-54, 22)], '#5f6478') + ''.join(thin(x, 34, x + 3, 66, '#d2566a', 6) + thin(x + 3, 66, x + 20, 66, '#d2566a', 5) for x in (-8, 16))
    b += el(0, 0, 72, 40, c, -12) + path('M34,-22 Q50,-66 78,-70 L98,-44 Q86,-10 58,10Z', '#4f9a80') + circ(84, -62, 23, c) + poly([(104, -66), (130, -56), (104, -52)], '#4a4a55') + dot(90, -66, 5, '#e8743b') + dot(90, -66, 2.5)
    return b + el(-16, -2, 54, 24, '#b9bed0', -8) + thin(-52, 6, -30, -14, '#4a4e60', 7) + thin(-36, 12, -12, -12, '#4a4e60', 7)
def pigeon_fly(c='#8b91a8'):
    b = poly([(-60, 8), (-122, 14), (-118, 44), (-50, 26)], '#5f6478') + path('M10,-10 Q20,-110 90,-140 Q86,-60 46,-6Z', '#767c93') + el(0, 8, 70, 32, c, -14) + circ(72, -24, 21, c) + el(48, -8, 24, 18, '#4f9a80', -30)
    return b + poly([(90, -30), (114, -22), (90, -16)], '#4a4a55') + dot(78, -28, 3.5) + path('M-30,0 Q-90,-90 -40,-150 Q0,-100 24,-4Z', '#b9bed0')
def bird(c, belly, beak='#3a3a42', s=1, cap=None):
    b = poly([(-50, 0), (-104, 14), (-98, 26), (-46, 14)], cap or c) + thin(-4, 30, -4, 52, INK, 4) + thin(12, 30, 12, 52, INK, 4) + el(0, 0, 56, 34, belly, -10) + el(-14, -6, 42, 20, c, -4) + circ(46, -30, 25, cap or c)
    return g(b + (el(48, -26, 12, 9, '#fff') if cap else '') + poly([(68, -34), (90, -27), (68, -21)], beak) + dot(54, -35, 4, '#fff') + dot(55, -35, 2.2), 0, 0, s)
TIT = lambda s=1: bird('#7e9a6a', '#f2d24a', s=s, cap='#22242e')
def chick(c='#f6d33b'):
    return thin(-8, 34, -8, 56, ORG, 5) + thin(10, 34, 10, 56, ORG, 5) + el(0, 6, 44, 34, c) + circ(34, -28, 24, c) + poly([(56, -32), (76, -25), (56, -18)], ORG) + dot(41, -33, 4.5) + el(-10, 6, 24, 15, '#e6bd22', 10)
def bee():
    b = el(-6, -34, 30, 15, '#e6f3fb', -28) + el(18, -36, 30, 15, '#e6f3fb', -50) + ''.join(thin(x, 16, x + 4, 32, INK, 3) for x in (14, 24, 34)) + el(-22, 0, 40, 23, '#f2b01e') + ''.join(thin(x, -h, x, h, '#3a2a1a', 9) for x, h in ((-42, 17), (-24, 21), (-6, 20)))
    return b + el(24, 0, 20, 19, '#8a6a2f') + circ(50, 2, 15, '#4a3a22') + dot(55, -2, 4, '#fff') + path('M56,-10 q8,-16 20,-16 M60,-6 q12,-10 22,-6', 'none', 3)
def snake(c, belly='#f0d77a', d='M0,40 Q30,0 62,34 T126,34 T190,20'):
    return tube(d, 18, c) + path(d, 'none', 4, belly) + el(204, 14, 25, 14, c, -12) + dot(210, 8, 4) + path('M228,8 L248,2 M248,2 l12,-7 M248,2 l13,4', 'none', 3, RED)
def slug(): return path('M-62,14 Q-66,-4 -40,-8 Q0,-34 44,-10 Q62,-6 58,14Z', '#dcb53c') + thin(44, -10, 54, -32, INK, 4) + thin(52, -6, 68, -24, INK, 4) + dot(54, -34, 4) + dot(69, -26, 4) + path('M-26,-10 Q-4,-26 18,-14', 'none', 3, '#8a6a1c')
def fishy(c='#7fa6c4'): return poly([(-38, 0), (-64, -18), (-64, 18)], c) + el(0, 0, 44, 20, c) + dot(24, -4, 4)
def frog(): return el(-6, 8, 40, 24, '#6fa84e') + el(-34, 20, 20, 12, '#6fa84e') + thin(20, 24, 34, 36, INK, 6) + circ(24, -12, 11, '#6fa84e') + dot(27, -13, 5) + path('M14,8 q14,6 24,-2', 'none', 3)
def monkey(face=True, arms='down', c='#a5835c'):
    b = tube('M-38,60 Q-92,60 -84,0', 10, c) + el(0, 32, 44, 56, c) + el(0, 38, 26, 38, '#d9bd96') + el(-26, 84, 28, 14, c) + el(26, 84, 28, 14, c)
    b += {'down': leg(-34, 8, -42, 66, 15, c) + leg(34, 8, 42, 66, 15, c), 'back': leg(-34, 8, -66, -30, 15, c) + leg(34, 8, 66, -30, 15, c), 'reach': leg(-34, 8, -42, 66, 15, c) + leg(34, 8, 100, 34, 15, c)}[arms]
    b += circ(-38, -44, 13, '#e2b596') + circ(38, -44, 13, '#e2b596') + circ(0, -46, 38, c) + el(0, -38, 27, 27, '#ecc3a4')
    w = arms == 'back'
    b += circ(-11, -46, 7 if w else 5, '#fff') + circ(11, -46, 7 if w else 5, '#fff') + dot(-11, -46, 3) + dot(11, -46, 3) + dot(-3, -34, 2) + dot(3, -34, 2)
    return b + (el(0, -22, 11, 8, '#5a2430') if w else path('M-10,-24 q10,7 20,0', 'none', 3))
def rat(c='#a79d96'): return path('M-46,8 Q-92,20 -112,-8', 'none', 6, '#d99a9a') + el(0, 0, 50, 27, c) + el(46, 2, 27, 18, c) + circ(32, -18, 12, '#e9b9b9') + dot(56, -4, 4) + dot(74, 4, 5, '#d2566a') + ''.join(thin(x, 24, x + 8, 32, INK, 5) for x in (-22, 22))
def calf(c='#c98f5a'):
    b = tube('M-92,-20 Q-118,10 -108,50', 8, c) + leg(-70, 14, -82, 124, 17, c) + leg(-46, 16, -40, 124, 17, c) + leg(54, 14, 46, 124, 17, c) + leg(76, 12, 94, 124, 17, c)
    b += ''.join(rect(x, 116, 22, 16, '#4a3a30', 4) for x in (-94, -52, 34, 84)) + el(0, -8, 98, 42, c) + leg(78, -26, 112, -70, 32, c) + el(122, -84, 36, 30, c) + el(156, -70, 30, 21, '#e8c49a', 14)
    return b + dot(170, -74, 4) + dot(130, -92, 5.5) + el(90, -96, 24, 11, c, 24) + el(-20, -14, 32, 18, '#f4e6cf', -10)

# ---------- people and things
def kid(c=RED, hair='short', shut=False, arms=((-58, 92), (58, 92)), skin=SKIN):  # head and body to the waist; hands end at arms
    b = (tube('M-34,-8 Q-62,30 -48,66', 12, '#2a2230') + tube('M34,-8 Q62,30 48,66', 12, '#2a2230')) if hair == 'plaits' else ''
    b += rect(-44, 42, 88, 112, c, 22) + rect(-11, 28, 22, 24, skin, 6) + circ(0, 0, 40, skin) + path('M-41,2 Q-46,-46 0,-47 Q46,-46 41,2 Q30,-24 0,-25 Q-30,-24 -41,2Z', '#2a2230')
    b += (path('M-21,4 q7,6 14,0 M7,4 q7,6 14,0', 'none', 3.5) if shut else dot(-14, 4, 4.5) + dot(14, 4, 4.5)) + path('M-10,20 q10,7 20,0', 'none', 3)
    return b + ''.join(tube(f'M{-38 if x < 0 or k == 0 else 38},60 L{x},{y}', 16, skin) for k, (x, y) in enumerate(arms))
def timer(x, y, s=1, f='#fff', face=''): return g(rect(-9, -62, 18, 16, RED, 4) + circ(0, 0, 48, f) + (face or ''.join(thin(38 * math.sin(a), -38 * math.cos(a), 44 * math.sin(a), -44 * math.cos(a), INK, 3) for a in [k * math.pi / 6 for k in range(12)]) + thin(0, 0, 0, -30, INK, 5) + thin(0, 0, 18, 12, INK, 5) + dot(0, 0, 5)), x, y, s)
def pencil(x, y, rot=0, c=YEL, s=1): return g(rect(-60, -9, 100, 18, c, 2) + poly([(40, -9), (66, 0), (40, 9)], '#f2dcb4') + poly([(56, -4), (66, 0), (56, 4)], INK) + rect(-74, -9, 16, 18, '#e87a8a', 4), x, y, s, rot)
def scissors(x, y): return circ(x - 18, y + 30, 15, '#fff') + circ(x + 18, y + 30, 15, '#fff') + thin(x - 10, y + 18, x + 16, y - 44, INK, 8) + thin(x + 10, y + 18, x - 16, y - 44, INK, 8)
def axes(x0, y0, w, h, xs, ys, xl, yl, fs=24):  # xs: labels along the bottom, ys: labels up the side
    b = f'<rect x="{x0}" y="{y0 - h}" width="{w}" height="{h}" fill="{PALE}"/>'
    for k, s in enumerate(ys): yy = y0 - 12 - (h - 40) * k / (len(ys) - 1); b += thin(x0, yy, x0 + w, yy, '#d9d2bd', 2) + t(x0 - 22, yy + 9, s, fs)
    b += thin(x0, y0, x0 + w, y0, INK, 4) + thin(x0, y0, x0, y0 - h, INK, 4)
    b += ''.join(t(x0 + w * (k + .5) / len(xs), y0 + 32, s, fs) for k, s in enumerate(xs))
    return b + t(x0 + w / 2, y0 + 68, xl, fs) + (t(x0 - 30, y0 - h - 18, yl, fs, a='start') if yl else '')
def plot(x0, y0, w, h, n, vals, col, top=3, start=0, dash=False, r=8):
    P = [(x0 + w * (k + start + .5) / n, y0 - 12 - (h - 40) * v / top) for k, v in enumerate(vals)]
    return (dashed(P, col, 6) if dash else f'<polyline points="{" ".join(f"{a},{b}" for a, b in P)}" fill="none" stroke="{col}" stroke-width="7" stroke-linejoin="round"/>') + ''.join(circ(a, b, r, col) for a, b in P)
def dna(x0, x1, y, amp=26, wl=110, hi=None):
    b = ''; n = int((x1 - x0) / 5)
    for k in range(0, n, 3):
        x = x0 + k * 5; s = amp * math.sin(2 * math.pi * (x - x0) / wl)
        b += thin(x, y - s, x, y + s, RED if hi and hi[0] <= x <= hi[1] else '#9a9aa8', 4)
    for sg, c in ((1, BLUE), (-1, GREEN)): b += f'<polyline points="{" ".join(f"{x0+k*5},{y+sg*amp*math.sin(2*math.pi*k*5/wl):.1f}" for k in range(n + 1))}" fill="none" stroke="{c}" stroke-width="7"/>'
    return b
def band(x, y, knot=False):  # a wrist lying across, with a soft strip round it
    b = rect(x - 130, y - 42, 260, 84, SKIN, 36) + rect(x - 24, y - 48, 48, 96, '#f08a9a', 6)
    return b + (circ(x, y, 17, '#d2566a') + path(f'M{x-6},{y+14} q-16,22 -8,36 M{x+6},{y+14} q16,22 10,36', 'none', 8, '#d2566a') if knot else '')
def box(x, y, w, h, s, f='#fff', size=25): n = s.count('|') + 1; return rect(x, y, w, h, f, 14) + t(x + w / 2, y + h / 2 + 9 - (n - 1) * size * .61, s, size)
def paper(x, y, w, h): return rect(x, y, w, h, '#fff', 3)
HEAD = lambda s, size=32: t(400, 48, s, size)

# ========== cards
save('hook', f'<rect width="392" height="600" fill="#efe6d6"/><rect x="408" width="392" height="600" fill="#dff0f7"/><rect y="460" width="392" height="140" fill="#c9bfae"/><rect x="408" y="460" width="392" height="140" fill="#b9d98a"/>'
     + ''.join(rect(x, -10, 48, 430, c, 4) + path(f'M{x-4},420 h56 q34,6 38,34 h-94Z', s) for x, c, s in ((30, '#4a5578', '#7a4a2a'), (96, '#4a5578', '#7a4a2a'), (286, '#8a4a5a', '#3a3a42'), (340, '#8a4a5a', '#3a3a42')))
     + g(pigeon(), 212, 490, .72) + ''.join(dot(x, y, 4, '#a9794a') for x, y in ((300, 540), (318, 530), (326, 548), (290, 552))) + t(196, 585, 'busy street')
     + g(pigeon_fly(), 520, 250, .9) + g(kid('#4a7fb0', arms=((-50, 130), (50, 130))) + rect(-38, 150, 32, 90, '#39456b', 6) + rect(6, 150, 32, 90, '#39456b', 6), 735, 358, .42) + t(604, 585, 'quiet field'))
qs = ('1. What set it off|just now?', '2. How did it grow|in her own life?', '3. What is it|good for?', '4. How did cats|come to do it?')
save('expl.0', string(560, 250) + g(cat_pounce(), 385, 300, 1.25) + box(20, 25, 300, 92, qs[0], '#fbe3dc') + box(20, 420, 300, 92, qs[1], '#dcebf7') + box(480, 420, 300, 92, qs[2], '#dcefd2') + box(250, 520, 300, 76, qs[3], '#f6e6b6'))
save('expl.0.0', HEAD('How her pounce grew') + thin(30, 470, 770, 470, INK, 4) + g(cat_lie(), 120, 435, .7) + g(cat_stand(), 345, 420, .64) + string(722, 285) + g(cat_pounce(), 622, 345, .84)
     + t(130, 515, '1 week|eyes shut, can|hardly move') + t(365, 515, '4 weeks|walks and begins|to play') + t(630, 515, '10 weeks|jumps fast and|aims well'))
save('expl.0.1', HEAD('Long ago') + rect(20, 80, 370, 490, '#eaf4dd', 16) + rect(410, 80, 370, 490, '#f3e3da', 16) + g(cat_pounce(), 180, 210, .8) + g(cat_stand('#b3a08c'), 595, 205, .8)
     + t(205, 325, 'pounces well,|so she gets more food') + t(595, 325, 'often misses,|so she gets less food') + arr(205, 375, 205, 418) + arr(595, 375, 595, 418) + ''.join(g(cat_lie(), 64 + k * 69, 458, .27) for k in range(5)) + ''.join(g(cat_lie('#b3a08c'), 560 + k * 70, 458, .3) for k in range(2))
     + t(205, 520, '5 kittens live') + t(595, 520, '2 kittens live'))
save('expl.1', HEAD('Four questions, two pairs') + rect(25, 80, 365, 490, '#e4eef8', 18) + rect(410, 80, 365, 490, '#f7ecd2', 18) + t(207, 125, 'The cause right now', 28, TEAL) + t(592, 125, 'The cause over|many generations', 28, TEAL)
     + t(207, 160, 'about this one kitten') + box(45, 205, 325, 90, qs[0]) + box(45, 385, 325, 90, qs[1]) + box(430, 205, 325, 90, qs[2]) + box(430, 385, 325, 90, qs[3])
     + t(207, 330, '“She saw the string.”') + t(207, 510, '“She practised|for weeks.”') + t(592, 330, '“It helps to catch food.”') + t(592, 510, '“Good pouncers raised|more kittens.”'))
def web(x, y, r):
    b = ''.join(thin(x, y, x + r * math.cos(a), y + r * math.sin(a), GREYD, 2.5) for a in [k * math.pi / 5 for k in range(10)])
    return b + ''.join(f'<polygon points="{" ".join(f"{x+r*f*math.cos(k*math.pi/5):.0f},{y+r*f*math.sin(k*math.pi/5):.0f}" for k in range(10))}" fill="none" stroke="{GREYD}" stroke-width="2.5"/>' for f in (.25, .45, .65, .85)) + ''.join(thin(x, y, x + dx, y + dy, INK, 3) for dx in (-26, 26) for dy in (-22, -8, 8, 22)) + el(x, y + 6, 11, 14, '#7a4a2a') + circ(x, y - 12, 8, '#7a4a2a')
def cycle(): return circ(-70, 40, 50, 'none') + circ(70, 40, 50, 'none') + path('M-70,40 L-26,-32 L48,-32 L0,40 Z M-26,-32 L0,40 M70,40 L44,-58 L66,-66 M-30,-44 L-24,-30', 'none', 7, RED) + rect(-50, -56, 42, 13, INK, 6) + circ(0, 40, 9, INK)
save('expl.2.0', HEAD('How much practice does it need?') + web(135, 210, 92) + g(cat_pounce(), 385, 225, .78) + string(520, 165).replace('M520,0', 'M520,90') + g(cycle(), 672, 215, .85) + arr(50, 375, 760, 375, TEAL, 9)
     + t(50, 425, 'none', 28, TEAL, 'start') + t(755, 425, 'a lot', 28, TEAL, 'end') + t(135, 345, 'a spider’s web') + t(400, 345, 'a kitten’s pounce') + t(672, 345, 'riding a bicycle') + t(135, 480, 'inborn', 30) + t(400, 480, 'some of both', 30) + t(672, 480, 'learned', 30))
save('expl.3', HEAD('Where the instructions are') + g(dog(), 130, 180, .85) + arr(262, 180, 330, 180) + circ(435, 185, 92, '#fbe3c8') + circ(435, 185, 50, '#e2cdf0') + path('M405,185 q8,-34 24,-6 t22,2 t14,10 M408,200 q16,20 28,0 t26,4', 'none', 5, '#7a4ab0') + arr(540, 185, 604, 185) + path('M625,190 q16,-60 40,-10 t40,4 t36,-8 t24,24', 'none', 7, '#7a4ab0')
     + t(130, 308, 'her body is made|of many cells') + t(435, 310, 'one cell, with DNA|coiled up inside') + t(693, 260, 'the DNA|is a long thread') + dashed([(640, 340), (70, 410)], GREY) + dashed([(750, 340), (730, 410)], GREY) + dna(70, 730, 455, 30, 132, (290, 450)) + rect(286, 412, 168, 86, 'none', 10) + t(370, 535, 'one gene: a short stretch|with one instruction', 26, RED) + t(770, 585, 'not to scale', 23, GREYD, 'end'))
def strip(x, y, c): return rect(x, y, 24, 92, c, 8)
save('expl.3.0', HEAD('Half from each parent') + g(dog('#b9763f'), 160, 165, .9) + flip(dog('#4a4450', 1, '#2a2630'), 640, 165, .9) + t(160, 275, 'mother') + t(640, 275, 'father') + strip(128, 295, '#f0a050') + strip(166, 295, '#d9622b') + strip(608, 295, '#4aa3df') + strip(646, 295, '#2f5f9a')
     + t(310, 335, 'her|DNA', 25) + t(500, 335, 'his|DNA', 25) + arr(195, 400, 360, 462) + arr(600, 400, 442, 462) + strip(373, 430, '#d9622b') + strip(405, 430, '#4aa3df') + g(dog('#7d5a45'), 215, 488, .5) + t(330, 575, 'puppy: one strip from each') + t(600, 500, 'a copy of half|of each parent’s DNA', 25, TEAL))
steps = [('a gene', 'holds a recipe'), ('a protein', 'is made from it'), ('cells', 'are built and|run by proteins'), ('eyes, nerves,|muscles', 'are made|of cells'), ('a kitten', 'who can jump')]
save('expl.4', HEAD('From a gene to a pounce') + dna(50, 230, 165, 26, 90, (100, 180)) + arr(250, 165, 300, 165) + path('M330,140 q20,-44 40,-6 t36,12 t-10,34 t-46,-6 t20,-30', 'none', 12, RED) + arr(440, 165, 492, 165) + ''.join(circ(x, y, 32, '#fbe3c8') + circ(x, y, 12, '#e2cdf0') for x, y in ((545, 140), (606, 140), (575, 194), (637, 194)))
     + t(140, 245, 'a gene', 28, TEAL) + t(140, 280, 'holds a recipe', 25) + t(365, 245, 'a protein', 28, TEAL) + t(365, 280, 'made by following|the recipe', 25) + t(590, 262, 'cells', 28, TEAL) + t(590, 295, 'built from many|proteins', 25) + arr(742, 215, 690, 385)
     + el(560, 410, 44, 26, '#fff') + circ(560, 410, 17, '#7ab648') + dot(560, 410, 8) + path('M610,410 q20,-20 40,0 t40,0', 'none', 6, '#f2a516') + el(560, 470, 70, 20, '#d2566a') + ''.join(thin(510 + k * 18, 462, 528 + k * 18, 462, '#a8344a', 3) for k in range(5)) + t(610, 525, 'eye, nerve, muscle', 28, TEAL) + t(610, 560, 'made of cells', 25) + arr(460, 430, 395, 430) + g(cat_pounce(), 205, 430, .95) + t(200, 540, 'a kitten who can jump', 28, TEAL))
def grid(x, y, c, r, s, f='#b9dd9a'): return rect(x, y, c * s, r * s, f, 0) + ''.join(thin(x + k * s, y, x + k * s, y + r * s, '#5f8a4a', 2) for k in range(1, c)) + ''.join(thin(x, y + k * s, x + c * s, y + k * s, '#5f8a4a', 2) for k in range(1, r))
save('expl.5', HEAD('Every square needs both sides') + grid(60, 110, 10, 6, 40) + t(260, 392, '10 metres long') + t(480, 220, '6 metres|wide', 26, INK, 'start') + t(645, 125, '10 × 6 =|60 square metres', 27, TEAL) + thin(60, 470, 460, 470, RED, 7) + t(260, 515, 'width 0: only a line is left,|so the area is 0') + thin(640, 340, 640, 480, RED, 7) + t(640, 515, 'length 0:|area 0'))
save('expl.5.0', HEAD('When can you give shares?') + rect(20, 80, 760, 200, '#fff', 14) + rect(50, 120, 420, 74, '#f0a050', 0) + rect(470, 120, 280, 74, BLUE, 0) + t(260, 168, '300 girls') + t(610, 168, '200 boys') + t(400, 245, '300 + 200 = 500 pupils. Each group has its share.') + rect(20, 300, 760, 280, '#fff', 14) + grid(60, 330, 10, 6, 30) + t(560, 375, '10 × 6 = 60 squares') + t(560, 430, 'Which squares come|from the length?', 27, RED) + t(400, 560, 'No square belongs to one side alone.'))
glove = lambda x, y, s=1: g(rect(-110, -24, 90, 48, '#7a5230', 10) + el(0, 0, 40, 26, '#a9743f') + ''.join(el(38, dy, 24, 9, '#a9743f') for dy in (-16, -2, 12)) + el(8, -26, 22, 9, '#a9743f', -40), x, y, s)
save('expl.6', HEAD('How the foxes were chosen') + flip(glove(0, 0), 375, 150, .9) + g(fox(), 170, 165, .8) + t(220, 260, 'stays calm: becomes a parent', 26, TEAL) + flip(fox('#50545f', False), 660, 165, .8) + t(665, 260, 'backs away:|does not', 26, RED) + arr(220, 285, 220, 340) + ''.join(g(fox(calm=k != 1), 120 + k * 200, 400, .5) for k in range(3)) + t(320, 475, 'their pups: the same test again') + path('M560,410 Q640,410 640,460 Q640,520 560,520', 'none', 6) + arr(590, 520, 530, 520) + t(400, 528, 'and again,|for many generations') + t(725, 455, 'choose the|calmest|each time', 25, TEAL))
save('expl.6.0', HEAD('What if the pup grows up with another mother?', 29) + g(fox(), 160, 170, .8) + t(165, 270, 'calm mother') + flip(fox('#50545f', False), 630, 170, .8) + t(630, 270, 'fearful mother') + g(fox(), 190, 340, .38) + t(190, 400, 'her newborn pup') + arr(280, 340, 520, 340, TEAL, 8) + t(400, 322, 'swapped', 26, TEAL) + g(fox(), 610, 345, .38) + t(400, 480, 'The pup grew up and was still calm,|more like the mother she was born to|than the mother who raised her.'))
save('expl.7', HEAD('Two families of rats') + ''.join(g(rat(), x, y, .6) for x, y in ((310, 110), (400, 120), (490, 108))) + t(400, 172, 'rats who were all in the same maze') + arr(330, 190, 215, 245) + arr(470, 190, 585, 245) + rect(25, 255, 360, 315, '#eaf4dd', 16) + rect(415, 255, 360, 315, '#f3e3da', 16) + t(205, 295, 'few mistakes:|have young together') + t(595, 295, 'many mistakes:|have young together') + g(rat('#d9c9b4'), 205, 390, .9) + g(rat('#8a7f86'), 595, 390, .9)
     + t(205, 460, 'after about 18 generations:') + t(595, 460, 'after about 18 generations:') + t(205, 505, 'few dead ends|in this maze', 28, TEAL) + t(595, 505, 'many dead ends|in this maze', 28, RED))
swab = lambda x, y: thin(x, y, x + 74, y - 34, '#d9c19a', 8) + el(x, y, 17, 12, '#fff', -25)
save('expl.8', HEAD('The same smell for both') + rect(20, 78, 370, 502, '#dff0e4', 16) + rect(410, 78, 370, 502, '#f3e6c8', 16) + t(205, 118, 'family from the coast', 28, TEAL) + t(595, 118, 'family from inland', 28, TEAL) + t(205, 158, 'grown-ups there eat slugs') + t(595, 158, 'grown-ups there eat|fish and frogs') + g(slug(), 205, 215, .9) + g(fishy(), 540, 228, .8) + g(frog(), 655, 222, .8)
     + g(snake('#4a5a3a'), 40, 315, .88) + swab(284, 320) + g(snake('#6a5a44'), 430, 315, .88) + swab(674, 320) + t(205, 395, 'newborn, never ate before') + t(595, 395, 'newborn, never ate before') + t(205, 450, 'flicks her tongue often', 27) + t(595, 450, 'hardly flicks her tongue', 27) + t(205, 505, 'most ate the slug', 29, TEAL) + t(595, 505, 'most refused the slug', 29, RED))
disc = lambda x, y, c: el(x, y, 46, 24, c)
save('expl.9', HEAD('A bee who has never seen a flower') + rect(20, 78, 760, 235, '#fff', 16) + t(400, 115, 'her first choices', 28, TEAL) + ''.join(disc(x, 245, c) for x, c in ((150, '#8a4ad0'), (320, '#8ac23a'), (490, '#e8593b'), (660, YEL))) + g(bee(), 150, 185, .8) + t(150, 300, 'often') + t(320, 300, 'often') + t(490, 300, 'less often') + t(660, 300, 'less often')
     + rect(20, 335, 760, 235, '#fff', 16) + t(400, 372, 'after a few visits', 28, TEAL) + ''.join(disc(x, 500, c) for x, c in ((150, '#8a4ad0'), (320, '#8ac23a'), (490, '#e8593b'), (660, YEL))) + dot(660, 494, 9, '#bfe3f5') + g(bee(), 655, 440, .8) + t(660, 556, 'sugar water here', 25) + t(320, 556, 'She goes where the sugar is.', 25))
hen = [(0, -70), (22, -58), (-8, -40), (-46, -34), (-84, -52), (-22, 0), (-30, 34), (-10, 62), (-50, 30), (-62, 60)]
jum = [(0, 40), (-70, -60), (40, -20), (-30, -10), (-90, 20), (10, -72), (-50, 56), (52, 44), (-16, -44), (-80, -18)]
save('expl.10', HEAD('Which screen will the chick go to?') + rect(25, 90, 320, 250, '#1f2440', 10) + rect(455, 90, 320, 250, '#1f2440', 10) + ''.join(dot(200 + x, 215 + y, 8, '#fff6e0') for x, y in hen) + ''.join(dot(625 + x, 220 + y, 8, '#fff6e0') for x, y in jum) + t(185, 380, 'dots move like the|joints of a walking hen') + t(615, 380, 'the same dots|move in a jumble') + flip(chick(), 400, 480, 1.05) + arr(330, 480, 215, 480, TEAL, 8) + t(400, 575, 'Most went to the dots that moved like a hen.'))
def tv(x, inner): return rect(x, 90, 330, 200, '#dfe7ee', 12) + inner
flo = lambda x, y: ''.join(thin(x + dx, y + 50, x + dx * 1.4, y, '#3f7d35', 5) + ''.join(circ(x + dx * 1.4 + 11 * math.cos(a), y + 11 * math.sin(a), 8, c) for a in [k * 1.257 for k in range(5)]) + dot(x + dx * 1.4, y, 6, YEL) for dx, c in ((-24, RED), (0, '#8a4ad0'), (24, '#f4a6b8')))
save('expl.11', HEAD('One frightened monkey, two videos') + tv(35, g(monkey(arms='back'), 120, 195, .72) + g(snake('#4a6a3a'), 205, 220, .58)) + tv(435, g(monkey(arms='back'), 520, 195, .72) + flo(680, 200)) + t(200, 325, 'video 1: with a snake') + t(600, 325, 'video 2: with flowers') + g(monkey(), 120, 450, .78) + g(monkey(), 520, 450, .78)
     + t(280, 415, 'After watching,|this monkey|feared toy|snakes.', 25, RED) + t(680, 415, 'After watching,|this monkey|did not fear|flowers.', 25, TEAL))
sq = lambda x, y, P: rect(x, y, 260, 330, '#fff', 120) + ''.join(f'<rect x="{x+a}" y="{y+b}" width="38" height="38" fill="{INK}"/>' for a, b in P)
save('expl.12.0', HEAD('Where are more squares?') + sq(90, 100, ((50, 70), (111, 70), (172, 70), (80, 125), (142, 125), (111, 250))) + sq(450, 100, ((111, 50), (80, 170), (142, 170), (50, 225), (111, 225), (172, 225))) + t(220, 475, 'more in the top half', 28) + t(580, 475, 'more in the bottom half', 28) + t(220, 520, 'newborns looked longer', 26, TEAL) + t(400, 575, 'six squares on each card', 25))
save('expl.13.0', HEAD('The tune of a newborn’s cry') + ''.join(rect(x, 85, 360, 440, '#fff', 16) + arr(x + 40, 420, x + 40, 160) + arr(x + 40, 420, x + 330, 420) + t(x + 185, 455, 'time') + t(x + 52, 145, 'higher sound', 25, a='start') for x in (30, 410)) + path('M90,385 Q190,370 250,260 T340,200', 'none', 11, TEAL) + path('M470,210 Q560,190 610,290 T720,385', 'none', 11, ORG) + t(210, 500, 'French families', 28, TEAL) + t(590, 500, 'German families', 28, '#b8651a') + t(400, 572, 'Simple drawings of the usual shape, not real recordings'))
def wires(y1, n, col, w): return ''.join(path(f'M205,{y1} C330,{y1} 400,{300 + (y1-300)*.55} 500,{300 + (y1-300)*.3 + (k-(n-1)/2)*16}', 'none', w, col) for k in range(n))
eye = lambda x, y, blur: el(x, y, 74, 46, '#fff') + circ(x + 20, y, 27, '#8a5a2b') + dot(x + 26, y, 13)
save('expl.15', HEAD('Two eyes and the brain') + el(620, 300, 165, 150, '#f4b6c6') + path('M500,240 q40,-50 80,-10 q50,-50 90,0 q60,-20 80,40 M510,350 q50,40 90,0 q50,50 100,0', 'none', 5, '#c77a90') + wires(178, 5, TEAL, 7) + wires(430, 1, RED, 5) + eye(135, 178, 0) + eye(135, 430, 1) + t(150, 82, 'this eye sends|a clear picture', 25) + t(150, 515, 'this eye sends|a blurred picture', 25) + t(375, 130, 'many strong|connections', 26, TEAL) + t(385, 470, 'few weak|connections', 26, RED) + t(620, 500, 'the brain') + t(780, 582, 'simplified, not to scale', 23, GREYD, 'end'))
X0, Y0, WW, HH = 110, 490, 640, 290
save('expl.16', band(400, 85) + t(560, 80, 'a soft band that|stays the same', 26, INK, 'start') + axes(X0, Y0, WW, HH, [str(k) for k in range(1, 11)], '0123', 'minute', 'how strongly it is felt') + plot(X0, Y0, WW, HH, 10, [3, 3, 2, 2, 2, 1, 1, 1, 0, 0], RED) + t(770, 588, 'an example, people differ', 23, GREYD, 'end'))
G = '#c9c6bd'
save('expl.16.0', HEAD('What stays the same fades') + ''.join(thin(200, 120, 200 + 95 * math.cos(a), 120 + 22 * math.sin(a), G, 16) for a in (0.3, 2.4, 4.4)) + circ(200, 120, 18, G) + f'<circle cx="400" cy="130" r="42" fill="#efece2" stroke="{G}" stroke-width="6"/>' + thin(400, 130, 400, 104, G, 6) + thin(400, 130, 420, 138, G, 6) + g(kid('#dcd8cc'), 300, 330, 1.05) + rect(120, 480, 370, 20, '#dcd8cc', 4) + rect(150, 500, 18, 90, '#dcd8cc', 2) + rect(440, 500, 18, 90, '#dcd8cc', 2)
     + t(95, 200, 'the fan', 25, GREYD) + t(400, 205, 'the clock', 25, GREYD) + t(130, 400, 'her shirt', 25, GREYD) + rect(590, 190, 160, 390, '#a9794a', 4) + circ(618, 400, 9, YEL) + ''.join(path(f'M{565-k*16},{300-k*10} q-12,26 0,{52+k*20}', 'none', 7, RED) for k in range(3)) + t(620, 130, 'a knock at the door:|new, so she notices it', 26, RED))
def syn(y, n, lab, out_):
    return rect(70, y - 24, 210, 48, '#f6c98a', 20) + el(300, y, 42, 56, '#f6c98a') + path(f'M420,{y-62} Q380,{y} 420,{y+62} L470,{y+24} H700 V{y-24} H470Z', '#a9d0e8') + ''.join(dot(352 + (k % 2) * 18, y - 42 + k * (84 / max(n - 1, 1)), 7, RED) for k in range(n)) + t(400, y - 90, lab, 28, TEAL) + arr(560, y, 560 + out_, y, INK, 7)
save('expl.17', HEAD('Where two nerve cells meet') + syn(175, 8, 'the first touch', 110) + syn(415, 3, 'after many harmless touches', 45) + t(175, 245, 'cell who feels|the touch', 25) + t(600, 255, 'cell who moves the gill', 25) + t(290, 515, 'The red dots are tiny drops of a chemical that|carry the signal across. Later there are fewer,|so a weaker signal arrives.', 25, INK, 'start').replace('x="290"', 'x="110"') + t(780, 590, 'not to scale', 23, GREYD, 'end'))
xs12 = [str(k) for k in range(1, 13)]
save('expl.18', t(400, 45, 'Same band for both until minute 10', 29) + axes(90, 480, 680, 300, xs12, '0123', 'minute', 'how strongly it is felt') + dashed([(90 + 680 * 10 / 12, 185), (90 + 680 * 10 / 12, 480)], GREYD, 4) + plot(90, 480, 680, 300, 12, [3, 3, 2, 2, 1, 1, 1, 1, 0, 0, 0, 0], GREY, r=11) + plot(90, 480, 680, 300, 12, [3, 3, 2, 2, 1, 1, 1, 1, 0, 0, 3, 3], RED, r=6) + t(640, 245, 'a knot is tied in,|the feeling is back', 24, RED, 'end') + t(108, 420, 'grey: nothing is|changed (control)', 24, GREYD, 'start') + t(770, 590, 'an example, people differ', 23, GREYD, 'end'))
save('expl.19', HEAD('Did she hear the difference?') + rect(100, 160, 410, 320, '#e4eef8', 0) + rect(510, 160, 260, 320, '#fbe3dc', 0) + t(305, 198, '“ba” “ba” “ba” “ba”', 27, '#2f6fa0') + t(640, 198, '“pa” “pa” “pa”', 27, RED) + thin(100, 480, 770, 480, INK, 4) + arr(100, 480, 100, 120) + t(90, 105, 'how fast she sucks', 25, a='start') + t(435, 515, 'time') + path('M125,250 Q250,270 330,360 T500,440', 'none', 8, '#2f6fa0') + path('M500,440 L545,250 Q640,270 750,330', 'none', 8, RED) + t(215, 410, 'she gets used|to it', 25) + t(640, 400, 'fast again: she|noticed the change', 24) + t(400, 570, 'The shape of the result, without real numbers', 24, GREYD))
save('expl.20', HEAD('Quick birds and slow birds') + rect(20, 78, 370, 500, '#eaf4dd', 16) + rect(410, 78, 370, 500, '#f3e3da', 16) + t(205, 118, 'quick with quick', 28, TEAL) + t(595, 118, 'slow with slow', 28, TEAL) + g(TIT(.8), 120, 185) + flip(TIT(.8), 290, 185) + g(TIT(.8), 510, 185) + flip(TIT(.8), 680, 185) + arr(205, 235, 205, 315) + arr(595, 235, 595, 315) + t(300, 285, '4 generations', 25) + t(690, 285, '4 generations', 25)
     + rect(265, 420, 66, 50, RED, 8) + g(TIT(.85), 150, 425) + rect(700, 420, 66, 50, RED, 8) + g(TIT(.8), 515, 425) + t(205, 510, 'chicks go to the new|thing soon') + t(595, 510, 'chicks wait for|a long time'))
pers = lambda x, y, s, c='#4a7fb0': g(kid(c, arms=((-50, 130), (50, 130))) + rect(-38, 150, 32, 110, '#39456b', 6) + rect(6, 150, 32, 110, '#39456b', 6), x, y, s)
def meas(x1, x2, y): return thin(x1, y, x2, y, TEAL, 5) + thin(x1, y - 12, x1, y + 12, TEAL, 5) + thin(x2, y - 12, x2, y + 12, TEAL, 5)
save('expl.21', f'<rect y="40" width="800" height="250" fill="#efe6d6"/><rect y="310" width="800" height="290" fill="#dff0f7"/><rect y="220" width="800" height="70" fill="#c9bfae"/><rect y="520" width="800" height="80" fill="#b9d98a"/>' + t(400, 32, 'How close before she flies?', 29) + pers(90, 95, .58) + g(pigeon_fly(), 250, 205, .55) + meas(95, 225, 265) + t(480, 130, 'busy street: she lets|a person come close', 27) + t(430, 272, 'short flight distance', 26, TEAL) + pers(90, 385, .58) + g(pigeon_fly(), 690, 400, .55) + meas(95, 660, 548) + t(390, 400, 'quiet field: she flies off while|the person is still far away', 27) + t(380, 588, 'long flight distance', 26, TEAL))
junco = lambda c: bird(c, '#f2eee6', '#f0c9a8', .8, None)
cage = lambda x, inner: inner + rect(x, 270, 300, 190, 'none', 10) + ''.join(thin(x + k * 30, 270, x + k * 30, 460, GREYD, 2.5) for k in range(1, 10)) + thin(x + 10, 440, x + 290, 440, BROWN, 6)
save('expl.21.0', HEAD('Same life, different families') + ''.join(rect(75 + k * 48, 170 - h, 40, h + 20, '#b9bed0', 2) for k, h in enumerate((50, 80, 40, 70))) + poly([(500, 190), (580, 95), (625, 145), (670, 80), (755, 190)], '#9db98a') + t(180, 222, 'from a city') + t(625, 222, 'from the mountains') + arr(180, 232, 180, 264) + arr(625, 232, 625, 264) + cage(40, g(junco('#5d6070'), 190, 396)) + cage(470, g(junco('#5d6070'), 620, 396)) + t(400, 340, 'same|cage,|food|and care', 25, TEAL) + t(400, 515, 'The city birds were still bolder,|so part of the difference stayed.', 27))
shape = lambda: path('M-30,-14 Q-28,-90 10,-150 Q30,-100 26,-14 Q90,-12 140,-9 Q156,0 140,9 Q90,12 26,14 Q30,100 10,150 Q-28,90 -30,14 L-58,12 Q-74,0 -58,-12Z', '#2b2f45')
save('expl.22', HEAD('One shape, pulled two ways') + ''.join(rect(x, 80, 370, 490, '#dff0f7', 16) + thin(x, 220, x + 370, 220, GREYD, 3) for x in (20, 410)) + flip(shape(), 225, 220, .82) + g(shape(), 575, 220, .82) + arr(140, 380, 270, 380, TEAL, 8) + arr(530, 380, 660, 380, TEAL, 8) + t(205, 430, 'short end first:|short neck, long tail,') + t(595, 430, 'long end first:|long neck, short tail,') + t(205, 520, 'like a hawk', 30, RED) + t(595, 520, 'like a goose', 30, TEAL))
save('expl.24', ground(480, '#e6d3a8') + g(calf('#a9713f').replace('#f4e6cf', '#c98f5a'), 500, 310, 1.35) + el(415, 372, 34, 20, '#f4b6a8') + ''.join(rect(x, 384, 10, 22, '#f4b6a8', 5) for x in (396, 411, 426)) + g(calf(), 150, 398, .74) + t(400, 560, 'A calf finds the milk, and nobody has shown her how.', 27))

# ========== words
people = lambda x, y, s, c, h='short', grey=False: g(kid(c, h).replace('#2a2230', '#c9c6bd') if grey else kid(c, h), x, y, s)
save('term.10', HEAD('Three generations') + people(330, 112, .66, '#8a5ab0', grey=True) + people(470, 112, .66, '#4a7fb0', grey=True) + arr(400, 222, 400, 255) + people(330, 300, .66, '#e8743b', 'plaits') + people(470, 300, .66, '#4caf7a') + arr(400, 412, 400, 445) + people(400, 502, .55, RED, 'plaits') + t(110, 160, 'grandparents', 28) + t(110, 360, 'parents', 28) + t(110, 540, 'child', 28))
save('term.17', HEAD('A time when seeing develops best') + rect(50, 260, 700, 60, '#fff', 10) + rect(50, 260, 230, 60, YEL, 10) + ''.join(thin(50 + k * 700 / 24, 320, 50 + k * 700 / 24, 338, INK, 3) for k in range(0, 25, 4)) + ''.join(t(50 + k * 700 / 24, 372, str(k)) for k in range(0, 25, 4)) + t(400, 420, 'age in years') + t(165, 215, 'the first years:|sensitive period for sight', 26, TEAL).replace('x="165"', 'x="215"') + t(560, 232, 'later years', 26) + t(400, 520, 'The edge is not sharp. It becomes harder bit by bit.', 25))
save('term.20', HEAD('After minute 10') + rect(20, 78, 370, 490, '#fbe3dc', 16) + rect(410, 78, 370, 490, '#e4eef8', 16) + t(205, 120, 'first child', 28) + t(595, 120, 'second child', 28) + band(205, 215) + band(595, 215) + t(205, 300, 'band on the left wrist') + t(595, 300, 'band on the left wrist') + arr(205, 320, 205, 360) + arr(595, 320, 595, 360) + g(band(0, 0), 205, 420) + g(band(0, 0), 595, 420) + t(205, 505, 'moved to the|right wrist', 27, RED) + t(595, 505, 'left where it was:|the control', 27, TEAL))

# ========== steps
save('flow.e1', rect(25, 25, 750, 550, '#efd9a8', 24) + ''.join(rect(70, 90 + k * 60, 230, 34, '#f08a9a', 4) for k in range(2)) + t(185, 245, '2 soft cotton strips') + timer(430, 145, 1.1) + t(430, 245, 'timer') + paper(570, 75, 90, 120) + paper(610, 90, 90, 120) + t(640, 250, '2 sheets of paper') + pencil(190, 380, -20) + pencil(190, 430, -20, RED) + t(190, 510, '2 pencils') + circ(560, 400, 20, BLUE) + dot(560, 400, 7, '#1f2440') + t(560, 510, 'a small bead'))
slip = lambda x, y, s, c, w=150: rect(x, y, w, 62, c, 8) + t(x + w / 2, y + 40, s, 25)
cols = (('BORN', '#cfe8b4'), ('LEARNED', '#bfe0f2'), ('BOTH', '#f7dd9a'))
save('setup.g1.0', HEAD('3 slips for each player') + ''.join(rect(330 + k * 4, 205 - k * 5, 150, 200, '#fff', 12) for k in range(6)) + t(425, 270, '16|cards', 30) + ''.join(''.join(slip(x + (k % 2) * 142 + (71 if k == 2 else 0), y + (70 if k == 2 else 0), s, c, 136) for k, (s, c) in enumerate(cols)) for x, y in ((16, 90), (506, 90), (16, 420), (506, 420))) + t(150, 265, 'player 1') + t(650, 265, 'player 2') + t(150, 595 - 8, 'player 3') + t(650, 587, 'player 4') + scissors(400, 500))
save('setup.g1.1', HEAD('Choose in secret, then turn over together', 30) + people(400, 130, .8, '#8a5ab0', 'plaits') + rect(355, 190, 90, 110, '#fff', 8) + t(400, 255, 'front', 24) + t(560, 150, 'the reader', 26) + ''.join(people(x, 380, .7, c, h) + rect(x - 60, 510, 120, 54, '#c9bfae', 8) for x, c, h in ((140, RED, 'short'), (400, '#4caf7a', 'plaits'), (660, '#4a7fb0', 'short'))) + t(400, 595, 'slips lie face down', 25))
tally = lambda x, y, n: ''.join(thin(x + k * 16, y - 24, x + k * 16, y, INK, 4) for k in range(n))
save('setup.g1.2', HEAD('Count, then find the hardest card') + paper(60, 90, 360, 470) + ''.join(t(90, 160 + k * 100, f'player {k + 1}', 27, a='start') + tally(250, 160 + k * 100, n) + thin(80, 185 + k * 100, 400, 185 + k * 100, '#c9c6bd', 2) for k, n in enumerate((7, 9, 6, 8))) + rect(520, 170, 200, 270, '#fff', 14) + t(620, 340, '?', 100, RED) + t(620, 490, 'Which card was|hardest to decide?', 26))
em = lambda n=12, x0=100, w=670, y0=470, h=340: axes(x0, y0, w, h, [str(k) for k in range(1, n + 1)], '0123', 'minute', 'how strongly I feel it')
save('setup.e1.3', em() + dashed([(100 + 670 * 10 / 12, 150), (100 + 670 * 10 / 12, 470)], RED, 4) + dashed([(100 + 670 * 11 / 12, 190), (100 + 670 * 11 / 12, 470)], BLUE, 4) + t(645, 150, 'band moved', 24, RED, 'end') + t(770, 180, 'knot', 24, '#2f6fa0', 'end') + pencil(300, 320, 30, RED) + pencil(420, 320, 30, BLUE) + t(400, 582, 'one colour for each of you'))
plate = lambda x, y, s=1: g(el(0, 0, 105, 30, '#d5dbe2') + el(0, -3, 74, 18, '#eef2f6'), x, y, s)
bowl = lambda x, y, s=1: g(path('M-62,-26 Q-56,40 0,42 Q56,40 62,-26Z', '#c9ced8') + el(0, -26, 62, 16, '#eef2f6'), x, y, s)
spoon = lambda x1, y1, x2, y2: thin(x1, y1, x2, y2, INK, 15) + thin(x1, y1, x2, y2, '#c9ced8', 8) + el(x2, y2, 24, 14, '#c9ced8', math.degrees(math.atan2(y2 - y1, x2 - x1)))
save('setup.e2.0', HEAD('Who taps, who listens?') + g(kid(RED, 'plaits', True), 180, 200, 1.3) + g(kid('#4caf7a', 'short', False, ((-96, 118), (58, 100))), 600, 200, 1.3) + rect(20, 385, 760, 30, '#a9794a', 6) + rect(60, 415, 26, 185, '#a9794a', 2) + rect(714, 415, 26, 185, '#a9794a', 2) + plate(360, 362) + bowl(700, 340, .9) + spoon(475, 353, 400, 335) + t(180, 110, 'listener, eyes closed') + t(600, 110, 'tapper') + t(400, 480, 'a steel plate, a steel bowl and a spoon'))
def taps(key, title, n, foot):
    b = HEAD(title)
    for k in range(15): x = 65 + k * 48; b += circ(x, 250, 20, GREY if k < n else ORG) + t(x, 310, str(k + 1), 23) + (arr(x, 395, x, 325, TEAL, 5) if (k + 1) % 3 == 0 else '')
    b += t(400, 430, 'at each arrow, the listener says a number from 0 to 3', 27, TEAL) + plate(150, 510, .7) + circ(260, 505, 18, GREY) + t(290, 514, 'a tap on the plate', 26, a='start') + t(400, 165, 'one tap every 2 seconds')
    save(key, b + (bowl(580, 500, .6) + circ(645, 505, 18, ORG) + t(672, 514, 'the bowl', 26, a='start') if n < 15 else ''))
taps('setup.e2.1', 'Round A: plate, then bowl', 12, '')
taps('setup.e2.2', 'Round B: the plate until the end', 15, '')
save('setup.e2.3', axes(100, 470, 670, 340, ['3', '6', '9', '12', '15'], '0123', 'after tap', 'how much I noticed it') + pencil(280, 320, 30, ORG) + pencil(460, 320, 30, GREY) + t(280, 390, 'Round A', 26, '#b8651a') + t(460, 390, 'Round B', 26, GREYD))
save('setup.a1.0', '<rect width="800" height="600" fill="#dff0f7"/>' + rect(560, 330, 260, 290, '#d9c3a0', 2) + g(pigeon(), 670, 284, .75) + rect(-10, -10, 250, 620, '#efe6d6', 0) + rect(20, 420, 260, 24, '#a9794a', 4) + g(kid(RED, 'plaits', False, ((-40, 120), (70, 118))), 130, 260, 1.15) + g(paper(-44, -56, 88, 60), 185, 415) + meas(250, 600, 500) + t(420, 480, 'at least 5 metres', 28, TEAL) + t(520, 60, 'Watch and write.|Put out no food.', 28))
save('setup.a1.1', paper(40, 30, 720, 540) + thin(400, 30, 400, 570, INK, 4) + thin(40, 300, 760, 300, INK, 4) + ''.join(t(x, y, s, 27) for (x, y), s in zip(((220, 75), (580, 75), (220, 345), (580, 345)), ('1. What set it off|just now?', '2. How did it grow|in her own life?', '3. What is it|good for?', '4. How did her whole|kind come to do it?'))) + ''.join(thin(x, y + k * 42, x + 300, y + k * 42, '#d9d2bd', 3) for x in (70, 430) for y in (175, 445) for k in range(3)))
def table(x, y, cols, rows, rh=40):
    W_ = sum(w for _, w in cols); b = rect(x, y, W_, rh * (rows + 1), '#fff', 2); cx = x
    for s, w in cols: b += t(cx + w / 2, y + rh * .7, s, 24) + (thin(cx, y, cx, y + rh * (rows + 1), INK, 3) if cx > x else ''); cx += w
    return b + ''.join(thin(x, y + rh * k, x + W_, y + rh * k, INK, 3) for k in range(1, rows + 1))
save('setup.a2.0', HEAD('The first field') + grid(40, 110, 10, 6, 36) + t(220, 362, '10 squares long') + t(415, 225, '6 wide', 26, INK, 'start') + t(215, 420, 'How many squares are inside?', 25, TEAL) + table(440, 290, (('length', 110), ('width', 110), ('area', 110)), 4) + t(495, 360, '10') + t(605, 360, '6') + t(715, 360, '?', 28, RED))
save('setup.a2.1', HEAD('The length stays 10. The width changes.') + ''.join(grid(60, y, 10, r, 30) + t(385, y + r * 15 + 9, f'width {r}', 27, a='start') for y, r in ((90, 6), (300, 3), (425, 1))) + t(640, 190, 'How many squares|are in each field?', 27, TEAL) + t(400, 515, 'Then try width 0. After that, go back to width 6|and change the length.', 26))
save('setup.p1.0', HEAD('Same place, same time, every day') + rect(60, 420, 680, 24, '#a9794a', 4) + rect(100, 444, 24, 156, '#a9794a', 2) + rect(676, 444, 24, 156, '#a9794a', 2) + g(kid('#4caf7a', 'plaits', False, ((-52, 108), (52, 108))), 270, 240, 1.3) + poly([(190, 372), (270, 386), (350, 372), (350, 412), (270, 420), (190, 412)], '#fff') + thin(270, 386, 270, 420, INK, 3) + timer(600, 365, 1.1) + path('M665,330 q14,30 0,62 M685,316 q20,46 0,90', 'none', 5, GREYD) + t(600, 290, 'tick, tick') + t(400, 540, '10 minutes of reading'))
save('setup.p1.1', HEAD('My numbers, from 0 to 3') + table(60, 110, (('day', 120), ('minute 1', 140), ('minute 5', 140), ('minute 7', 140), ('minute 10', 140)), 5, 64) + ''.join(t(120, 216 + k * 64, str(k + 1), 28) for k in range(5)) + ''.join(thin(480, 190 + k * 64, 560, 222 + k * 64, '#c9c6bd', 4) for k in range(4)) + t(400, 545, 'minute 7 is only for day 5'))
chair = rect(-34, -70, 12, 150, BROWN, 2) + rect(-34, 0, 84, 14, BROWN, 2) + rect(38, 14, 12, 66, BROWN, 2)
save('setup.p1.2', HEAD('What stays the same each day?') + ''.join(rect(x, y, 350, 220, '#fff', 16) for x in (40, 410) for y in (90, 340)) + g(chair, 205, 180) + t(215, 292, 'the same chair') + circ(585, 185, 62, '#fff') + thin(585, 185, 585, 145, INK, 6) + thin(585, 185, 560, 205, INK, 6) + t(585, 292, 'the same time') + timer(215, 440, .95) + t(215, 542, 'the same tick') + path('M540,415 h26 l34,-30 v110 l-34,-30 h-26Z', GREY) + path('M622,412 q16,28 0,56', 'none', 6) + t(585, 542, 'just as loud'))
save('setup.p1.3', axes(110, 470, 640, 340, ['day 1', 'day 2', 'day 3', 'day 4'], '0123', 'one dot for each day', 'my number at minute 1') + pencil(430, 300, 30))
save('setup.p1.4', HEAD('Day 5') + thin(70, 300, 730, 300, INK, 5) + ''.join(thin(70 + k * 66, 288, 70 + k * 66, 312, INK, 4) + t(70 + k * 66, 350, str(k), 25) for k in range(11)) + t(400, 390, 'minutes') + ''.join(thin(80 + k * 33, 220, 80 + k * 33, 260, GREYD, 6) for k in range(12)) + ''.join(thin(480 + k * 16, 220, 480 + k * 16, 260, ORG, 6) for k in range(16)) + t(265, 190, 'the old tick', 27, GREYD) + t(600, 190, 'a faster tick', 27, '#b8651a') + ''.join(arr(70 + k * 66, 470, 70 + k * 66, 405 if k != 5 and k != 7 else 405, TEAL, 5) for k in (1, 7, 10)) + arr(400, 470, 400, 405, TEAL, 5) + t(400, 515, 'write a number at minutes 1, 5, 7 and 10', 27, TEAL))
def tree(x, y, r=46): return ''.join(circ(x + r * .6 * math.cos(a), y + r * .6 * math.sin(a), r * .55, '#6fb04e') for a in [k * math.pi / 3 for k in range(6)]) + circ(x, y, 9, '#7a5230')
def ruler(x, y, cm, u, rot=0): return g(rect(0, 0, cm * u + 30, 46, '#f7e3a0', 4) + ''.join(thin(10 + k * u, 0, 10 + k * u, 18, INK, 3) + t(10 + k * u, 40, str(k), 23) for k in range(cm + 1)), x, y, 1, rot)
ring = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="14 10"/>'
save('setup.c1.0', paper(60, 75, 680, 470) + tree(400, 310) + ''.join(circ(400 + 190 * math.cos(a), 310 + 190 * math.sin(a), 7, RED) for a in [k * math.pi / 6 for k in range(8, 13)]) + ruler(390, 316, 5, 38) + t(400, 48, 'Mark 5 centimetres from the trunk', 30) + t(190, 440, '1 centimetre here =|1 metre outside', 26, TEAL).replace('x="190"', 'x="235"') + t(400, 585, 'seen from above', 25))
seat = lambda x, y, w=44, f=ORG: rect(x, y, w, w * .7, f, 5)
save('setup.c1.1', HEAD('Where could they go?') + paper(30, 90, 470, 420) + tree(265, 300, 38) + ring(265, 300, 150) + ''.join(seat(560 + (k % 3) * 66, 120 + (k // 3) * 56) for k in range(6)) + t(650, 262, '6 seats') + seat(610, 290, 74, '#8a5ab0') + t(650, 375, 'a grown-up’s place', 25) + rect(550, 400, 200, 22, '#7a9a5a', 3) + t(650, 452, 'a low screen', 25) + rect(550, 475, 200, 30, '#d9c3a0', 3) + t(650, 540, 'a path', 25) + t(265, 550, 'nobody inside the circle', 26, RED))
save('setup.c1.2', HEAD('Measure every seat') + paper(40, 80, 720, 440) + tree(250, 290) + ring(250, 290, 200).replace('5"', '4"', 1) + ruler(240, 296, 6, 40) + seat(470, 262, 52) + t(560, 250, 'one seat', 26).replace('x="560"', 'x="590"') + t(250, 420, 'the trunk is at 0', 25).replace('x="250"', 'x="250"') + t(400, 565, 'At least 5 centimetres? Then look at the next one.', 27))
