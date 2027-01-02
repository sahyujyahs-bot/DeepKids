"""Pictures for sci.animals.animal-babies.L1: python3 app/build/drawings_py/rw_animalbabies_l1.py <out dir> writes <slot key>.svg."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g, arrow, curve, leaf, butterfly
from l45_h4 import rect, path, dashed, thin, tube
from l5_two_strands import big
out = {}
SKIN, HAIR, RED, GREEN, BLUE, YEL, PINK, GREY, SAND, WOOD, PAPER = '#b17a50', '#2b2233', '#d8452e', '#7ab648', '#4aa3df', '#f6c744', '#f2b5a7', '#9aa6b5', '#ecd29a', '#d9a04a', '#fffdf5'
def bg(f): return f'<rect width="800" height="600" fill="{f}"/>'
def floor(y, f='#dcb877'): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{f}"/>' + thin(0, y, 800, y, INK, 4)
def flip(b, x, y, s=1): return f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
def num(x, y, n, r=26): return circ(x, y, r, '#fff') + big(x, y + 10, n, 30)
def ribbon(pts, ws, f):  # a body that gets thinner along a curve
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
        L.append((round(x - dy / n * ws[i], 1), round(y + dx / n * ws[i], 1))); R.append((round(x + dy / n * ws[i], 1), round(y - dx / n * ws[i], 1)))
    return poly(L + R[::-1], f)
def person(x, base, H, heads, leg, top, bot, hair='short', baby=False, arms='down'):
    h = H / heads; t = base - H; hip = base - H * leg; sh = t + h * (1.0 if baby else 1.18); w = h * (.48 if baby else .62 if heads < 7 else .8); lw = h * (.36 if baby else .4)
    b = ''.join(tube(f'M{x + k * w * .48},{hip} L{x + k * w * .5},{base - lw * .5}', lw, bot if not baby else SKIN) for k in (-1, 1))
    al = (hip - sh) * (1.0 if not baby else .8)
    if arms == 'down': b += ''.join(tube(f'M{x + k * w * .85},{sh + lw * .4} L{x + k * w * 1.15},{sh + al}', lw * .7, SKIN) for k in (-1, 1))
    if arms == 'up': b += ''.join(tube(f'M{x + k * w * .8},{sh + lw * .4} L{x + k * w * 1.1},{t - h * .9}', lw * .7, SKIN) for k in (-1, 1))
    if not baby: b += rect(x - h * .15, t + h * .85, h * .3, h * .45, SKIN, 4)
    b += rect(x - w, sh, 2 * w, hip - sh + h * .18, top, h * .2)
    if baby: b += path(f'M{x - w},{hip - h * .15} L{x + w},{hip - h * .15} L{x + w * .9},{hip + h * .2} L{x},{hip + h * .38} L{x - w * .9},{hip + h * .2}Z', '#fff')
    rx = h * (.42 if baby else .38); cy = t + h / 2
    if hair == 'long': b = el(x, cy + h * .25, rx * 1.15, h * .62, HAIR) + b
    if hair == 'bun': b = circ(x, t + h * .02, h * .17, HAIR) + b
    b += el(x, cy, rx, h / 2, SKIN)
    b += path(f'M{x - rx},{cy - h * .03} Q{x - rx * .9},{t - h * .04} {x},{t} Q{x + rx * .9},{t - h * .04} {x + rx},{cy - h * .03} Q{x + rx * .5},{t + h * .2} {x},{t + h * .2} Q{x - rx * .5},{t + h * .2} {x - rx},{cy - h * .03}Z', HAIR) if not baby else path(f'M{x - rx * .6},{t + h * .1} Q{x},{t - h * .03} {x + rx * .6},{t + h * .1} Q{x},{t + h * .17} {x - rx * .6},{t + h * .1}Z', HAIR, 2)
    return b + dot(x - rx * .42, cy + h * .08, h * .045) + dot(x + rx * .42, cy + h * .08, h * .045) + path(f'M{x - rx * .3},{cy + h * .24} Q{x},{cy + h * .34} {x + rx * .3},{cy + h * .24}', 'none', 3)
def baby(x, base, H): return person(x, base, H, 4, .33, '#f6e08a', '#fff', baby=True)
def child(x, base, H, hair='long', top='#e8903b', bot='#3f6fae', arms='down'): return person(x, base, H, 6, .44, top, bot, hair, arms=arms)
def adult(x, base, H, hair='bun', top='#2f9c8f', bot='#6b4c8a'): return person(x, base, H, 7.5, .5, top, bot, hair)
def strips(x, base, h, n, w=40):
    b = ''; k = 0
    while k < int(n): b += rect(x - w / 2, base - h * (k + 1), w, h, PAPER, 2) + big(x, base - h * (k + .5) + 9, k + 1, 25); k += 1
    return b + (rect(x - w / 2, base - h * n, w, h * (n - k), PAPER, 2) + big(x + w / 2 + 6, base - h * n + 20, 'half', 23, a='start') if n > k else '')
def pigeon(): # faces right, feet at 0,0
    return line([(-8, -28), (-8, 0), (8, 0)], 5, 'stroke="#d9624f"') + line([(14, -28), (14, 0), (30, 0)], 5, 'stroke="#d9624f"') + poly([(-60, -75), (-140, -50), (-136, -24), (-50, -42)], '#6d7a8c') + el(0, -62, 72, 42, GREY, -12) + path('M52,-60 Q40,-110 58,-128 Q80,-150 98,-122 Q100,-100 84,-70Z', '#5f8f86') + circ(82, -128, 24, '#7d8a9c') + poly([(104, -134), (130, -124), (104, -118)], '#3a3a44') + dot(88, -133, 6, '#e8743b') + dot(88, -133, 3) + el(-14, -66, 50, 24, '#b7c0cc', -8) + thin(-40, -52, 12, -62, INK, 5) + thin(-34, -66, 14, -76, INK, 5)
def squab():  # just hatched: pink skin, thin yellow fluff, shut eyes, big beak
    f = ''.join(thin(70 * math.cos(a) - 6, -44 + 42 * math.sin(a), 92 * math.cos(a) - 6, -44 + 60 * math.sin(a), '#e0ae1f', 4) for a in [math.radians(d) for d in range(170, 372, 13)])
    return el(-4, -42, 74, 42, PINK) + f + el(-20, -40, 30, 14, '#eba393', 20) + tube('M46,-60 L70,-92', 22, PINK) + circ(76, -106, 32, PINK) + ''.join(thin(66 + k * 9, -134, 62 + k * 11, -156, '#e0ae1f', 4) for k in (-2, -1, 0, 1, 2)) + path('M102,-118 L146,-104 Q140,-92 104,-90Z', '#5b5560') + path('M76,-108 Q84,-100 94,-108', 'none', 4)
def nest(x, y, w=150, f='#8a5a33'):
    return path(f'M{x - w},{y - 20} Q{x},{y + 80} {x + w},{y - 20} Q{x},{y + 20} {x - w},{y - 20}Z', f) + ''.join(thin(x - w + 20 + k * w / 4.4, y - 14 + (k % 3) * 6, x - w + 70 + k * w / 4.4, y + 18 - (k % 2) * 22, '#c48a52', 4) for k in range(8))
def tadpole(x, y, s=1, legs=0, front=0, tail=130, f='#4a4038'):
    b = ribbon([(-20 - i * tail / 10, 10 * math.sin(i * .8)) for i in range(11)], [14, 20, 22, 21, 19, 16, 13, 10, 7, 4, 1], '#8a7a66') if tail else ''
    if legs: b += tube('M-22,16 L-44,42 L-20,52', 8, f) + tube('M-22,-16 L-44,-42 L-20,-52', 8, f)
    if front: b += tube('M30,24 L44,44', 7, f) + tube('M30,-24 L44,-44', 7, f)
    return g(b + el(14, 0, 48, 32, f) + circ(40, -14, 7, '#fff') + dot(42, -14, 3.5) + circ(40, 14, 7, '#fff') + dot(42, 14, 3.5), x, y, s)
def frog(x, y, s=1, f='#6fae45'):
    return g(el(-52, 18, 42, 26, f, -20) + tube('M-60,34 L-90,48 L-40,50', 13, f) + el(0, 0, 74, 46, f, -18) + tube('M34,22 L40,50 L64,50', 12, f) + circ(38, -44, 18, f) + circ(42, -46, 9, '#fff') + dot(44, -46, 5) + path('M50,-18 Q72,-16 78,-26', 'none', 4), x, y, s)
def spawn(x, y, n=7, r=17): return ''.join(f'<circle cx="{x + r * 1.7 * (i % 3) + (r * .8 if (i // 3) % 2 else 0)}" cy="{y + r * 1.5 * (i // 3)}" r="{r}" fill="#dff2f5" stroke="{INK}" stroke-width="2.5"/>' + dot(x + r * 1.7 * (i % 3) + (r * .8 if (i // 3) % 2 else 0), y + r * 1.5 * (i // 3), 6) for i in range(n))
def fly(x, y, s=1, rot=0):
    return g(''.join(line([(k * 14, 10), (k * 20 - 6, 34)], 3) for k in (-1, 0, 1)) + el(-22, 0, 32, 17, '#8a6a3c', 8) + circ(14, -4, 17, '#b58a4c') + circ(34, -4, 14, '#c89a5a') + circ(39, -7, 7, RED) + el(-26, -18, 40, 12, '#eef6fa', 14), x, y, s, rot)
def maggot(x, y, s=1, rot=0):
    return g(ribbon([(-45 + i * 9, 6 * math.sin(i * .6)) for i in range(11)], [6, 11, 13, 14, 14, 13, 12, 10, 8, 6, 3], '#fbf6e6') + ''.join(thin(-30 + k * 14, -9 + k, -30 + k * 14, 9 + k, '#b9ae90', 2) for k in range(5)), x, y, s, rot)
def case(x, y, s=1, rot=0): return g(el(0, 0, 40, 18, '#9a5b2c') + ''.join(thin(k * 13, -14, k * 13, 14, '#5d3415', 2.5) for k in (-2, -1, 0, 1, 2)), x, y, s, rot)
def banana(x, y, s=1, rot=0, f='#f0c93f', flesh='#f7ecc0'):  # a piece with the peel on, cut across
    return g(path('M-62,-44 Q10,-10 78,-50 L92,-2 Q10,66 -74,18Z', f) + path('M-58,-16 Q10,24 84,-24', 'none', 3, '#a8802a') + el(-68, -13, 17, 32, flesh, 12) + ''.join(dot(-68 + a, -13 + b, 2.5, '#8a6a3a') for a, b in ((-4, -6), (4, 0), (-2, 7))) + dot(5, 16, 5, '#8a5a2b') + dot(40, 0, 6, '#8a5a2b') + dot(-20, 6, 4, '#8a5a2b'), x, y, s, rot)
def jar(x, y, w, h, cloth=False):
    b = rect(x, y, w, h, '#e3f1f6', 22) + rect(x - 6, y - 14, w + 12, 22, '#cfe3ea', 6)
    return b + (path(f'M{x - 20},{y + 52} Q{x - 12},{y - 32} {x + w / 2},{y - 34} Q{x + w + 12},{y - 32} {x + w + 20},{y + 52} L{x + w - 10},{y + 30} L{x + w / 2},{y + 46} L{x + 10},{y + 30}Z', '#fff') + rect(x - 10, y + 4, w + 20, 14, RED, 7) if cloth else '')
def dog(f='#c98d4f'):  # stands, faces right, feet at 0
    b = tube('M-150,-150 Q-190,-190 -180,-225', 16, f) + ''.join(rect(x, -90, 30, 90, f, 10) for x in (-140, -100, 70, 110)) + el(0, -130, 170, 80, f) + tube('M130,-170 L175,-215', 54, f)
    return b + el(195, -235, 58, 48, f) + el(244, -222, 34, 24, '#e6bd8c') + dot(272, -230, 9) + circ(205, -248, 7, INK) + el(160, -240, 18, 40, '#8f5d2c', 15)
def pup(x, y, s=1, rot=0, f='#dba568'): return g(el(0, 0, 46, 26, f) + circ(40, -6, 20, f) + el(28, -4, 8, 16, '#8f5d2c') + dot(48, -9, 3) + dot(59, -3, 4) + tube('M-44,-6 Q-58,-14 -58,-26', 6, f) + tube('M-20,22 L-20,32', 8, f) + tube('M18,22 L18,32', 8, f), x, y, s, rot)
def hen(f='#c8743a'):
    return poly([(-90, -120), (-160, -190), (-120, -195), (-130, -225), (-80, -190), (-50, -150)], '#8d4a22') + el(0, -80, 120, 76, f) + path('M60,-100 Q70,-190 110,-190 L140,-150 Q130,-80 90,-50Z', f) + circ(118, -185, 32, f) + path('M96,-212 Q92,-240 108,-226 Q114,-250 124,-228 Q140,-244 138,-212Z', RED) + poly([(148, -192), (176, -180), (147, -172)], YEL) + el(146, -160, 8, 15, RED) + dot(126, -190, 5) + el(-14, -82, 66, 36, '#a85c2b', -8)
def chick(x, y, s=1, f=YEL): return g(line([(-8, 30), (-8, 46)], 4) + line([(8, 30), (8, 46)], 4) + el(0, 6, 36, 30, f) + circ(22, -28, 22, f) + poly([(42, -32), (58, -26), (42, -20)], '#e8743b') + dot(27, -32, 3.5) + el(-8, 6, 18, 11, '#e3ab25', 15), x, y, s)
def cow(s, x, y, leg, f='#f0e2cf', horn=True):
    b = ''.join(rect(k, -leg - 20, 26, leg + 20, f, 8) + rect(k, -14, 26, 14, INK, 3) for k in (-120, -84, 62, 98))
    b += tube('M-130,-%d Q-160,-%d -150,-%d' % (leg + 80, leg + 50, leg), 7, f) + rect(-135, -leg - 115, 265, 115, f, 46) + el(-50, -leg - 70, 44, 28, '#a8683c') + el(50, -leg - 50, 34, 24, '#a8683c') + tube(f'M115,{-leg - 90} L165,{-leg - 130}', 50, f) + el(190, -leg - 140, 48, 32, f, 25) + el(216, -leg - 126, 20, 20, PINK, 25) + dot(192, -leg - 152, 5) + el(148, -leg - 158, 26, 11, f, 20)
    return g(b + (path(f'M168,{-leg - 166} Q160,{-leg - 200} 180,{-leg - 205}', 'none', 8, '#6b5a44') + path(f'M190,{-leg - 162} Q196,{-leg - 196} 214,{-leg - 196}', 'none', 8, '#6b5a44') if horn else ''), x, y, s)
def caterp(x, y, s=1, rot=0, f='#8cc152'): return g(''.join(line([(-60 + i * 24, 12), (-60 + i * 24, 26)], 4) for i in range(6)) + ''.join(circ(-60 + i * 20, 0, 17, f) for i in range(7)) + circ(82, -2, 17, '#e8743b') + dot(88, -6, 3) + dot(78, -6, 3), x, y, s, rot)
def seahorse(pouch=None, f='#e9b04a'):  # faces right, about 420 tall, top at 0
    P = [(10, 60), (-10, 105), (-14, 150), (0, 200), (14, 245), (4, 295), (-18, 335), (-20, 375), (6, 398), (34, 388), (34, 362), (14, 358)]
    W_ = [22, 30, 42, 52, 46, 30, 21, 17, 13, 10, 7, 3]
    Q, V = [], []
    for i in range(len(P) - 1):
        for t in range(5): a = t / 5; Q.append((P[i][0] * (1 - a) + P[i + 1][0] * a, P[i][1] * (1 - a) + P[i + 1][1] * a)); V.append(W_[i] * (1 - a) + W_[i + 1] * a)
    b = poly([(-44, 130), (-96, 110), (-100, 170), (-46, 190)], '#f6d98c') + ribbon(Q, V, f) + el(22, 42, 40, 32, f, 10) + rect(54, 40, 54, 18, f, 8) + poly([(-6, 18), (-4, -14), (12, 2), (24, -18), (34, 14)], f) + circ(32, 36, 9, '#fff') + dot(34, 36, 5) + ''.join(path(f'M{-44 + k * 3},{140 + k * 30} Q0,{154 + k * 30} {34 + k * 6},{140 + k * 30}', 'none', 2.5, '#a8752a') for k in range(3))
    if pouch: b += el(52, 250, 40, 62, '#fbe4b4') + ''.join(circ(36 + 17 * (i % 3) - (8 if (i // 3) % 2 else 0), 212 + 19 * (i // 3), 8, '#ef8a3c') for i in range(13))
    return b
def book(x, y, w=120): return rect(x - w / 2, y - 20, w, 20, '#3f6fae', 4) + thin(x - w / 2 + 8, y - 6, x + w / 2 - 4, y - 6, '#fff', 4)
def pencil(x, y, rot=0, s=1): return g(rect(0, -7, 120, 14, YEL, 3) + poly([(0, -7), (-22, 0), (0, 7)], '#f3dfb4') + dot(-19, 0, 4) + rect(110, -7, 16, 14, '#e88a8a', 3), x, y, s, rot)
def scissors(x, y, s=1, rot=0): return g(path('M-8,-10 L60,-95 L70,-88 L10,2Z', '#c3cad4') + path('M8,-10 L-60,-95 L-70,-88 L-10,2Z', '#dbe0e7') + circ(0, -6, 6, INK) + f'<circle cx="-26" cy="32" r="22" fill="none" stroke="{RED}" stroke-width="13"/><circle cx="26" cy="32" r="22" fill="none" stroke="{RED}" stroke-width="13"/>', x, y, s, rot)
def crayon(x, y, c, rot=0): return g(rect(0, -11, 90, 22, c, 4) + poly([(90, -11), (112, 0), (90, 11)], c) + rect(18, -11, 50, 22, PAPER, 0), x, y, 1, rot)
def hand(x, y, flipx=1): return f'<g transform="translate({x} {y}) scale({flipx} 1)">' + tube('M0,0 L90,10 L170,10', 34, SKIN) + circ(0, 0, 24, SKIN) + tube('M-4,-10 L-26,-16', 9, SKIN) + tube('M-4,4 L-28,2', 9, SKIN) + '</g>'
def phone(x, y, w, h): return rect(x, y, w, h, '#2b2f3c', 26) + rect(x + 12, y + 26, w - 24, h - 52, '#cfe8dc', 6)
def lemon(x, y, s=1): return g(el(0, 0, 50, 37, YEL) + el(50, 0, 9, 9, YEL) + el(-50, 0, 8, 8, YEL), x, y, s)
def doorpaper(y0=40): return rect(210, 15, 380, 530, WOOD, 6) + ''.join(rect(290, y0 + i * 122, 220, 124, '#f4efe2', 0) for i in range(4)) + dot(555, 300, 10, '#7a5230')
# ---- opening
d = rect(560, 60, 200, 480, WOOD, 4) + rect(585, 90, 150, 170, '#c68d38', 4) + rect(585, 300, 150, 200, '#c68d38', 4) + dot(742, 300, 9, INK)
out['hook'] = wrap(bg('#eaf3ee') + floor(540) + d + baby(90, 540, 125) + arrow(155, 430, 205, 430) + baby(300, 540, 250) + arrow(415, 330, 465, 330) + baby(655, 540, 400) + big(80, 385, 'baby', 30) + big(270, 262, 'bigger baby', 30) + big(655, 42, 'giant baby', 30))
out['summary'] = wrap(bg('#eaf3ee') + floor(430) + nest(160, 420, 130) + g(squab(), 145, 425, 1.1) + arrow(330, 300, 430, 300) + big(385, 270, '4 weeks', 28) + g(pigeon(), 600, 430, 1.3) + big(165, 540, 'just hatched', 32) + big(600, 540, 'the same bird', 32))
out['term.1'] = wrap(bg('#eaf3ee') + floor(430) + g(pigeon(), 150, 430, .97) + flip(pigeon(), 655, 430, .97) + nest(405, 425, 125) + g(squab(), 395, 425, .85) + big(150, 240, 'parent', 32) + big(660, 240, 'parent', 32) + big(405, 285, 'chick', 32))
# ---- cards
out['expl.1'] = wrap(bg('#eef4e6') + floor(470) + g(dog(), 168, 470, .76) + circ(165, 372, 56, '#f9d9c8') + pup(153, 349, .56, 10) + pup(175, 374, .56, 180) + pup(153, 399, .56, -5) + el(620, 470, 130, 22, '#c9a25a') + ''.join(el(x, 462, 25, 20, '#fbf3e4') for x in (550, 595, 640, 685)) + g(hen(), 605, 462, 1) + big(205, 545, 'puppies inside', 30) + big(205, 580, 'the mother', 30) + big(600, 545, 'chicks inside', 30) + big(600, 580, 'the eggs', 30) + big(205, 75, 'They will be born.', 32) + big(600, 75, 'They will hatch.', 32))
egg = el(230, 290, 165, 205, '#fbf3e4') + el(230, 290, 148, 188, '#fdf9ee') + el(255, 380, 62, 48, '#f2b632')
inchick = el(215, 290, 74, 88, '#f3d98a', 15) + circ(255, 205, 48, '#f3d98a') + poly([(290, 222), (325, 240), (286, 246)], '#e8743b') + dot(270, 203, 6) + el(200, 295, 30, 50, '#e0bd5e', 15) + tube('M190,372 Q210,415 245,420', 9, '#e8a04a')
half = path('M470,390 L500,350 L530,385 L565,345 L600,385 L635,345 L670,390 Q680,490 570,500 Q460,490 470,390Z', '#fbf3e4')
out['expl.1.0'] = wrap(egg + inchick + line([(150, 82), (168, 112)], 3) + big(140, 70, 'shell', 30) + line([(360, 470), (300, 400)], 3) + big(372, 505, 'yolk', 30) + big(215, 560, 'chick growing inside', 30) + chick(572, 320, 1.9) + half + path('M610,120 L640,90 L690,110 L700,160 L670,150 L650,175 L635,145Z', '#fbf3e4') + big(575, 560, 'chick hatching', 30))
def plant(x, y, h): return path(f'M{x},{y} Q{x - 30},{y - h / 2} {x + 10},{y - h}', 'none', 12, '#3f8a52') + el(x - 18, y - h * .5, 30, 10, '#4fa362', -35) + el(x + 20, y - h * .7, 30, 10, '#4fa362', 35)
out['expl.3'] = wrap(bg('#bfe3ea') + f'<rect y="520" width="800" height="80" fill="#a98b5b"/>' + plant(735, 530, 380) + tadpole(470, 290, 2.3, tail=150) + line([(530, 170), (510, 222)], 3) + big(535, 155, 'round body', 32) + line([(165, 180), (240, 262)], 3) + big(160, 165, 'long tail', 32) + big(440, 430, 'no legs yet', 32))
out['expl.3.0'] = wrap(bg('#dff0f2') + spawn(70, 120, 8) + big(115, 245, 'eggs', 30) + arrow(190, 150, 240, 150) + tadpole(405, 150, 1.1, tail=95) + big(390, 245, 'tadpole', 30) + arrow(485, 150, 535, 150) + tadpole(700, 150, 1.1, 1, tail=95) + big(660, 245, 'back legs grow', 30) + arrow(660, 280, 620, 340) + tadpole(540, 430, 1.15, 1, 1, 60, '#5d7a3c') + big(535, 545, 'front legs, short tail', 30) + arrow(420, 430, 350, 430) + frog(200, 420, 1.35) + big(190, 545, 'frog, no tail', 30))
pup_ = lambda x, y: thin(x - 90, y - 90, x + 90, y - 100, '#7a5230', 12) + el(x, y - 10, 30, 66, '#9fc46a') + thin(x - 24, y - 40, x + 24, y - 40, '#e0b53a', 5) + ''.join(thin(x - 26, y + k, x + 26, y + k, '#5f8a3a', 2.5) for k in (0, 18, 34)) + thin(x, y - 92, x, y - 74, INK, 5)
out['expl.3.1'] = wrap(leaf(190, 150, 110, 52, -8) + ''.join(el(150 + i * 26, 142 + (i % 2) * 14, 8, 10, '#fff6c9') for i in range(4)) + big(190, 250, 'eggs on a leaf', 30) + arrow(330, 140, 430, 140) + leaf(610, 165, 130, 50, 0) + caterp(600, 118, 1.15) + big(610, 250, 'caterpillar', 30) + arrow(610, 275, 610, 335) + pup_(610, 455) + big(610, 565, 'pupa', 30) + arrow(470, 440, 350, 440) + butterfly(190, 430, 1.5) + big(190, 565, 'butterfly', 30) + arrow(190, 320, 190, 272))
out['expl.4'] = wrap(bg('#e8e0d0') + banana(400, 330, 3.3, 0, '#9a6a34', '#c9a878') + maggot(300, 330, 1.2, 20) + maggot(430, 375, 1.2, -5) + maggot(570, 290, 1.1, -30) + maggot(390, 440, 1, 5) + line([(560, 170), (568, 262)], 3) + big(560, 155, 'maggot', 34) + big(400, 565, 'maggots on a rotten banana', 32))
out['expl.4.0'] = wrap(fly(400, 110, 1.9) + big(400, 222, 'fly', 30) + curve('M500,120 Q600,140 630,200') + banana(640, 290, 1, 0) + ''.join(el(625 + i * 18, 276 + (i % 2) * 10, 5, 9, '#fff') for i in range(4)) + big(640, 385, 'eggs on fruit', 30) + curve('M640,410 Q620,480 520,500') + maggot(400, 490, 1.7) + big(400, 560, 'maggot', 30) + curve('M290,500 Q190,480 165,400') + case(160, 300, 1.7) + big(160, 375, 'brown case', 30) + curve('M165,240 Q190,140 290,115'))
meat = lambda x, y: el(x, y, 70, 34, '#b5483c') + el(x - 10, y - 4, 36, 14, '#d98377')
out['expl.4.1'] = wrap(bg('#efe9dc') + floor(470) + jar(100, 190, 220, 280) + meat(210, 430) + maggot(180, 415, .45) + maggot(225, 432, .45, 30) + maggot(250, 412, .45, -30) + fly(200, 360, .6) + fly(265, 130, .6, 10) + jar(480, 190, 220, 280, True) + meat(590, 430) + fly(560, 135, .6) + fly(640, 138, .6) + big(210, 530, 'open jar:', 30) + big(210, 566, 'maggots on the meat', 30) + big(590, 530, 'covered jar:', 30) + big(590, 566, 'no maggots', 30) + big(590, 90, 'cloth keeps flies out', 30))
H = 480; h = H / 7.5; X = 500
heads = ''.join(f'<ellipse cx="{X}" cy="{560 - h * (k + .5)}" rx="{h * .38}" ry="{h / 2}" fill="#fff" stroke="{INK}" stroke-width="3"/>' + big(X, 560 - h * (k + .5) + 10, k + 1, 28) for k in range(7)) + f'<path d="M{X - h * .38},{560 - h * 7.5} A{h * .38},{h / 2} 0 0 0 {X + h * .38},{560 - h * 7.5}Z" fill="#fff" stroke="{INK}" stroke-width="3"/>' + big(X + 40, 560 - h * 7.5 + 24, 'and a half', 28, a='start')
out['expl.5'] = wrap(floor(560) + adult(280, 560, H) + heads + big(560, 350, 'copies of', 28, a='start') + big(560, 384, 'their head', 28, a='start') + dashed([(300, 80), (480, 80)]))
k = 2.95
out['expl.5.0'] = wrap(floor(510) + strips(50, 510, 12.5 * k, 4, 36) + baby(125, 510, 50 * k) + strips(270, 510, 115 / 6 * k, 6) + child(370, 510, 115 * k) + strips(540, 510, 160 / 7.5 * k, 7.5) + adult(690, 510, 160 * k) + big(100, 555, 'newborn', 30) + big(325, 555, 'child of 6', 30) + big(640, 555, 'grown-up', 30) + big(100, 590, '4 heads', 28, RED) + big(325, 590, '6 heads', 28, RED) + big(640, 590, '7 and a half', 28, RED))
def brace(x, y0, y1, c): return thin(x, y0, x, y1, c, 8) + thin(x - 12, y0, x + 12, y0, c, 6) + thin(x - 12, y1, x + 12, y1, c, 6)
out['expl.6'] = wrap(floor(500) + baby(230, 500, 400) + adult(560, 500, 400) + brace(90, 103, 197, RED) + brace(90, 370, 497, '#2f7d3a') + brace(690, 103, 152, RED) + brace(690, 302, 497, '#2f7d3a') + big(62, 160, 'head', 28, RED, 'end').replace('x="62"', 'x="74"') + big(74, 442, 'legs', 28, '#2f7d3a', 'end') + big(708, 138, 'head', 28, RED, 'start') + big(708, 410, 'legs', 28, '#2f7d3a', 'start') + big(230, 548, 'newborn baby', 30) + big(560, 548, 'grown-up', 30) + big(400, 46, 'Drawn at the same height to compare', 30))
bar = lambda x, v, f, l: rect(x, 500 - v * 5, 90, v * 5, f, 4) + big(x + 45, 490 - v * 5, f'{v} cm', 30) + big(x + 45, 535, l, 28)
out['expl.6.0'] = wrap(bar(80, 12, '#f2a08e', 'baby') + bar(215, 22, RED, 'grown-up') + bar(470, 17, '#a9d49a', 'baby') + bar(620, 80, '#2f7d3a', 'grown-up') + thin(50, 500, 340, 500, INK, 4) + thin(440, 500, 750, 500, INK, 4) + big(190, 582, 'Head', 36, RED) + big(595, 582, 'Legs', 36, '#2f7d3a'))
out['expl.7'] = wrap(bg('#dcefdc') + floor(500, '#8cc07a') + cow(1.25, 275, 500, 105) + cow(.72, 625, 500, 140, '#d9a873', False) + big(270, 560, 'cow', 34) + big(620, 560, 'calf, one day old', 34))
bird = flip(tube('M-60,-60 L-130,-100', 20, '#5b4636') + el(0, -60, 78, 44, '#7a5d46', -14) + circ(76, -104, 32, '#2b2233') + poly([(104, -112), (146, -96), (104, -90)], YEL) + dot(84, -110, 5, '#fff') + el(-14, -62, 50, 24, '#5b4636', -10) + line([(0, -20), (0, 10)], 5) + line([(24, -22), (24, 10)], 5) + fly(158, -92, .45), 590, 330, 1.25)
gape = lambda x, y: tube(f'M{x},{y + 90} L{x},{y + 20}', 30, PINK) + circ(x, y, 30, PINK) + poly([(x - 24, y - 12), (x - 30, y - 62), (x, y - 20)], YEL) + poly([(x + 24, y - 12), (x + 30, y - 62), (x, y - 20)], YEL) + path(f'M{x - 24},{y - 12} L{x},{y - 20} L{x + 24},{y - 12} Q{x},{y + 8} {x - 24},{y - 12}Z', '#e8593b') + dot(x - 14, y + 6, 4) + dot(x + 14, y + 6, 4)
out['expl.8'] = wrap(bg('#dcecf2') + thin(0, 470, 800, 440, '#7a5230', 34) + gape(170, 300) + gape(260, 275) + gape(350, 300) + nest(260, 395, 190) + bird.replace('330)', '425)') + big(230, 560, 'hungry chicks', 32) + big(620, 560, 'parent with food', 32))
ld = tube('M130,420 L60,440 L20,420', 18, '#c98d4f') + el(350, 400, 240, 88, '#d79f62') + tube('M560,380 L620,330', 60, '#c98d4f') + el(645, 300, 62, 50, '#c98d4f') + el(700, 314, 36, 25, '#e6bd8c') + dot(730, 306, 9) + circ(655, 288, 7, INK) + el(608, 300, 18, 44, '#8f5d2c', 12) + tube('M540,450 L640,480', 26, '#c98d4f') + tube('M170,450 L90,490', 28, '#c98d4f') + ''.join(el(210 + i * 90, 462, 9, 12, PINK) for i in range(4))
out['expl.8.0'] = wrap(bg('#e6e2d6') + floor(430, '#c9c2b2') + ld + ''.join(pup(190 + i * 92, 512, .95, -62, ['#dba568', '#8f5d2c', '#e6c79a', '#b9793d'][i]) for i in range(4)) + big(400, 120, 'puppies drinking milk', 34))
out['expl.9'] = wrap(bg('#eaf3ee') + floor(450) + g(pigeon(), 165, 450, 1.05) + el(500, 420, 20, 14, '#fff') + el(565, 420, 20, 14, '#fff') + flip(pigeon().replace('stroke-width="5"', 'stroke-width="5"'), 530, 428, 1.25) + nest(540, 428, 170) + big(185, 535, 'one comes back', 32) + big(560, 535, 'one sits on the eggs', 32) + big(400, 70, 'They take turns', 36))
out['expl.9.0'] = wrap(bg('#bfe3ea') + plant(90, 590, 420) + g(seahorse(True), 340, 55, 1.2) + line([(560, 300), (450, 330)], 3) + big(570, 296, 'pouch on the', 32, a='start') + big(570, 332, "father's belly", 32, a='start') + line([(560, 430), (425, 365)], 3) + big(570, 446, 'eggs', 32, a='start'))
tur = tube('M90,10 L130,44', 20, '#7d8a5a') + tube('M-70,14 L-110,44', 18, '#7d8a5a') + el(150, -14, 34, 25, '#7d8a5a') + dot(162, -20, 5) + path('M-120,18 Q-90,-80 10,-80 Q110,-70 122,18Z', '#5f6b43') + path('M-60,10 L-30,-60 M0,14 L10,-76 M60,12 L50,-64', 'none', 4)
out['expl.10'] = wrap(bg('#1f2b4d') + ''.join(dot((i * 173) % 800, (i * 61) % 200, 2.5, '#fff6e0') for i in range(26)) + circ(690, 80, 36, '#fbf0c4') + '<rect y="215" width="800" height="60" fill="#35618a"/>' + f'<rect y="275" width="800" height="325" fill="{SAND}"/>' + thin(0, 275, 800, 275, INK, 4) + path('M170,275 Q180,360 150,420 Q130,520 260,525 Q390,520 370,420 Q335,360 345,275Z', '#8a6a40') + ''.join(circ(185 + 36 * (i % 5) + (16 if (i // 5) % 2 else 0), 500 - 31 * (i // 5), 18, '#fff') for i in range(14)) + g(tur, 530, 262, 1.1) + line([(460, 460), (370, 460)], 3) + big(470, 458, 'eggs in the sand', 32, a='start') + big(470, 496, '(cut open to show them)', 25, a='start') + big(590, 372, 'mother turtle', 32))
pc = lambda x, y, s=1, op=0: g(el(0, -70, 46, 70, '#8a6a4f') + circ(0, -150, 30, '#8a6a4f') + (poly([(24, -160), (62, -178), (28, -148)], INK) + poly([(26, -146), (58, -136), (24, -138)], INK) if op else poly([(24, -156), (56, -150), (24, -142)], INK)) + dot(10, -156, 4) + el(-22, -70, 12, 44, '#74573f', 8), x, y, s)
kp = g(el(0, -120, 62, 118, '#3c4657') + el(16, -110, 44, 104, '#fff') + circ(0, -255, 40, INK) + el(-4, -226, 22, 15, '#f2a72e') + poly([(30, -276), (100, -298), (36, -258)], INK) + poly([(34, -256), (92, -240), (30, -244)], '#e8903b') + dot(12, -264, 5, '#fff') + el(-44, -130, 14, 72, '#2f3848', 8), 110, 540, 1.1)
wave = lambda x, y, k: ''.join(path(f'M{x + i * 18 * k},{y - 16 - i * 8} Q{x + (i * 18 + 14) * k},{y} {x + i * 18 * k},{y + 16 + i * 8}', 'none', 4, RED) for i in range(3))
out['expl.11'] = wrap(bg('#dfeaf0') + floor(450, '#c9cfc6') + ''.join(pc(380 + i * 85, 450, .8) for i in range(5)) + ''.join(pc(340 + i * 95, 530, 1) for i in (1, 2, 3, 4)) + flip(pc(0, 0, 1, 1), 340, 530) + kp + wave(232, 245, 1) + wave(262, 372, -1) + big(200, 60, 'parent calls', 32) + big(330, 585, 'this chick calls back', 32))
# ---- things needed
out['flow.a1'] = wrap(rect(90, 120, 380, 380, PAPER, 6) + crayon(540, 170, RED, 8) + crayon(540, 240, GREEN, -6) + crayon(540, 310, BLUE, 4) + crayon(540, 380, YEL, -8) + crayon(540, 450, '#8a5a33', 6) + big(280, 550, 'paper', 32) + big(600, 550, 'crayons', 32))
nb = baby(0, 0, 120)
out['flow.e1'] = wrap(''.join(rect(50 + i * 52, 60, 38, 200, PAPER, 2) for i in range(3)) + big(120, 300, '3 paper strips', 28) + pencil(290, 130, 12) + big(345, 300, 'pencil', 28) + scissors(530, 180, 1.1) + big(530, 300, 'scissors', 28) + f'<circle cx="690" cy="160" r="46" fill="none" stroke="{INK}" stroke-width="34"/><circle cx="690" cy="160" r="46" fill="none" stroke="{YEL}" stroke-width="27"/>' + big(690, 300, 'tape', 28) + rect(40, 370, 190, 140, '#3f6fae', 8) + rect(60, 390, 150, 100, '#5d8cc8', 4) + big(135, 555, 'hard-cover book', 28) + ''.join(rect(290 + i * 14, 360 + i * 14, 190, 130, '#efece2', 2) for i in range(3)) + ''.join(thin(330, 408 + i * 18, 490, 408 + i * 18, '#a9a596', 4) for i in range(5)) + big(405, 555, 'old newspaper', 28) + phone(600, 345, 130, 185) + g(nb, 665, 498) + big(665, 570, 'baby photo', 28))
out['flow.p1'] = wrap(jar(60, 170, 190, 280) + big(155, 510, 'clean jar', 30) + banana(385, 190, .95) + big(385, 290, 'ripe banana', 30) + rect(560, 110, 170, 140, '#dfe7ef', 6) + ''.join(thin(560, 130 + i * 24, 730, 130 + i * 24, '#a9bccd', 3) for i in range(5)) + big(645, 290, 'thin cloth', 30) + f'<ellipse cx="385" cy="410" rx="70" ry="34" fill="none" stroke="{RED}" stroke-width="12"/>' + big(385, 510, 'rubber band', 30) + tube('M665,430 L715,480', 16, '#7a5230') + circ(630, 395, 52, '#dff0f7') + big(645, 530, 'magnifying glass', 30))
# ---- steps
rows = ''.join(rect(90, 190 + i * 110, 620, 110, PAPER, 0) + thin(330, 190 + i * 110, 330, 300 + i * 110, INK, 3) + thin(530, 190 + i * 110, 530, 300 + i * 110, INK, 3) + big(210, 257 + i * 110, t, 32) + big(430, 262 + i * 110, '?', 46, RED) for i, t in enumerate(('Grown-up', 'Me', 'Baby')))
out['setup.e1.0'] = wrap(rect(90, 100, 620, 90, '#f2dfa6', 0) + big(210, 155, 'Who', 32) + big(430, 155, 'My guess', 32) + big(620, 155, 'Found', 32) + thin(330, 100, 330, 190, INK, 3) + thin(530, 100, 530, 190, INK, 3) + rows + big(400, 65, 'How many heads tall?', 36))
sh = 160 / 7.5 * 2.9
out['setup.e1.2'] = wrap(floor(545) + doorpaper(45) + thin(300, 545 - 464, 500, 545 - 464, RED, 7) + line([(620, 62), (505, 79)], 3) + big(625, 50, 'height line', 28, a='start') + ''.join(thin(340, 545 - sh * i, 460, 545 - sh * i, INK, 4) for i in (1, 2)) + big(330, 545 - sh * .4, '1', 30) + big(330, 545 - sh * 1.4, '2', 30) + rect(375, 545 - sh * 3, 50, sh, '#ffe28a', 2) + line([(615, 380), (430, 390)], 3) + big(620, 376, 'head strip,', 28, a='start') + big(620, 410, 'moved up', 28, a='start') + arrow(400, 335, 400, 250))
out['setup.e1.3'] = wrap(floor(545) + doorpaper(45) + child(400, 545, 350) + book(400, 197, 110) + thin(300, 198, 340, 198, RED, 6) + thin(460, 198, 500, 198, RED, 6) + hand(560, 190) + pencil(528, 184, -6, .7) + big(104, 190, 'book flat', 30) + big(104, 226, 'on the head', 30) + line([(182, 180), (342, 186)], 3) + big(700, 130, 'mark the', 30) + big(700, 160, 'height', 30))
out['setup.e1.4'] = wrap(phone(260, 20, 280, 560) + baby(385, 510, 400) + rect(462, 112, 34, 100, '#ffe28a', 2) + line([(570, 150), (500, 160)], 3) + big(575, 140, 'strip as long', 28, a='start') + big(575, 174, "as the baby's", 28, a='start') + big(575, 208, 'head', 28, a='start') + arrow(479, 230, 479, 490) + big(575, 400, 'move it down', 28, a='start') + big(575, 434, 'to the heels', 28, a='start') + big(130, 290, 'photo of a', 28) + big(130, 324, 'newborn baby', 28))
out['setup.a1.0'] = wrap(bg(WOOD) + rect(70, 60, 500, 480, PAPER, 6) + dashed([(320, 60), (320, 540)]) + dashed([(70, 300), (570, 300)]) + num(110, 100, 1) + num(360, 100, 2) + num(110, 340, 3) + num(360, 340, 4) + crayon(620, 150, RED, 20) + crayon(625, 260, GREEN, -15) + crayon(620, 370, BLUE, 10) + crayon(625, 470, '#8a5a33', -10))
tally = ''.join(thin(200 + i * 34, 250, 200 + i * 34, 340, '#3f6fae', 8) for i in range(9))
out['setup.a2.2'] = wrap(bg(WOOD) + rect(110, 90, 580, 400, PAPER, 8) + big(400, 175, 'My trips', 42) + tally + pencil(530, 320, -40, 1.3) + big(400, 420, 'one line for each trip', 32))
out['setup.a3.2'] = wrap(floor(545) + child(400, 545, 470) + brace(520, 78, 150, RED) + brace(520, 340, 540, '#2f7d3a') + big(550, 128, 'head?', 38, RED, 'start') + big(550, 452, 'legs?', 38, '#2f7d3a', 'start'))
out['setup.g1.2'] = wrap(''.join(rect(90, 50 + i * 175, 250, 140, '#fff', 12) + big(215, 130 + i * 175, t, 34) + arrow(365, 120 + i * 175, 445, 120 + i * 175) + rect(470, 50 + i * 175, 240, 140, '#eef4e6', 12) + big(590, 142 + i * 175, '?', 64, RED) for i, t in enumerate(('Tadpole', 'Caterpillar', 'Maggot'))) + big(400, 582, 'What will they look like as grown-ups?', 30))
out['setup.g2.2'] = wrap(bg('#bfe3ea') + g(seahorse(f='#c98bb0'), 150, 60, 1.1) + flip(seahorse(), 650, 60, 1.1) + ''.join(circ(370 + 24 * (i % 4) + (12 if (i // 4) % 2 else 0), 260 + 22 * (i // 4), 10, '#ef8a3c') for i in range(12)) + big(410, 350, 'eggs', 32) + big(410, 220, '?', 70, RED) + big(150, 570, 'mother', 34) + big(650, 570, 'father', 34))
out['setup.p1.0'] = wrap(bg('#efe9dc') + floor(460) + jar(90, 190, 200, 270) + banana(190, 425, .85) + fly(200, 130, .5, 20) + fly(270, 90, .5, 10) + fly(160, 330, .5) + arrow(345, 320, 435, 320) + jar(500, 190, 200, 270, True) + banana(600, 425, .85) + fly(560, 320, .5) + fly(640, 290, .5) + fly(610, 360, .5) + big(190, 510, 'open: wait for', 30) + big(190, 546, '3 or 4 flies', 30) + big(600, 510, 'then cloth and', 30) + big(600, 546, 'rubber band', 30))
out['setup.p1.1'] = wrap(bg('#efe9dc') + floor(520) + jar(270, 110, 270, 410, True) + banana(410, 470, 1.15) + line([(175, 400), (330, 445)], 5, f'stroke="{RED}"') + big(100, 360, 'Day 4:', 32) + big(100, 398, 'look here', 32) + line([(630, 245), (530, 260)], 5, f'stroke="{RED}"') + big(710, 220, 'Day 7:', 32) + big(710, 258, 'look here', 32) + tube('M655,455 L710,520', 18, '#7a5230') + circ(620, 410, 56, '#dff0f7'))
out['setup.p1.2'] = wrap(rect(300, 30, 200, 130, '#fff', 12) + num(330, 60, 1) + rect(560, 225, 200, 130, '#fff', 12) + num(590, 255, 2) + rect(300, 430, 200, 130, '#fff', 12) + num(330, 460, 3) + rect(40, 225, 200, 130, '#fff', 12) + num(70, 255, 4) + curve('M515,95 Q630,110 655,205') + curve('M660,370 Q640,480 520,495') + curve('M285,495 Q160,480 140,375') + curve('M140,210 Q165,110 282,95') + big(400, 285, 'Draw what you saw', 30) + big(400, 322, 'in the jar', 30))
rope = lambda x, y, c: tube(f'M{x},{y} q30,-16 60,0 t60,0', 12, c)
out['setup.c1.0'] = wrap(bg('#efe2c8') + lemon(160, 160) + lemon(280, 185) + big(220, 260, 'two lemons', 30) + ''.join(rect(430 + i * 12, 90 + i * 12, 160, 110, '#f4f1e6', 2) for i in range(3)) + ''.join(thin(470, 135 + i * 18, 600, 135 + i * 18, '#a9a596', 4) for i in range(4)) + big(525, 262, 'newspaper', 30) + path('M60,370 Q150,340 230,375 L220,480 Q140,500 70,475Z', '#d06a8a') + big(145, 545, 'cloth', 30) + rope(290, 400, '#e6c27a') + rope(290, 440, '#e6c27a') + big(350, 545, 'string', 30) + ''.join(thin(450 + i * 14, 380 + i * 26, 590 - i * 6, 400 + i * 20, '#7a5230', 9) for i in range(4)) + big(515, 545, 'twigs', 30) + path('M640,360 L770,360 Q760,460 705,460 Q650,460 640,360Z', '#c3cad4') + thin(632, 350, 778, 470, RED, 11) + thin(778, 350, 632, 470, RED, 11) + big(705, 545, 'no bowl', 30, RED))
# ---- worksheets
T_, B_ = '#9db7d9', '#5f7a9c'
def same(x, kind):
    a = dict(b=(4, .33), c=(6, .44), g=(7.5, .5))[kind]; return person(x, 490, 400, a[0], a[1], T_, B_, 'short', kind == 'b').replace('#fff"', '#9db7d9"') if kind == 'b' else person(x, 490, 400, a[0], a[1], T_, B_, 'short')
out['ws.ws-core.5'] = wrap(floor(490) + same(140, 'c') + same(400, 'g') + same(660, 'b') + ''.join(num(x, 45, i + 1) + rect(x - 45, 512, 90, 70, '#fff', 8) for i, x in enumerate((140, 400, 660))))
out['ws.ws-stretch.3'] = wrap(path('M90,330 Q200,110 480,150 Q650,180 730,330 Q600,360 560,300 Q520,380 440,350 Q300,500 90,330Z', '#6fae45') + thin(90, 330, 700, 320, '#3f7d35', 6) + g(''.join(line([(-60 + i * 24, 12), (-60 + i * 24, 27)], 4) for i in range(6)) + ''.join(circ(-62 + i * 20, 0, 18, '#f6f0df') for i in range(8)) + circ(94, 0, 17, '#e0d3b4') + dot(102, -4, 3.5), 330, 235, 1.8) + big(400, 520, 'silkworm on a mulberry leaf', 32))
out['ws.ws-stretch.8'] = wrap(bg('#efe9dc') + floor(520) + jar(230, 110, 300, 410, True) + banana(385, 450, 1.25) + maggot(372, 448, .75, -5) + case(480, 300, .8, 70) + fly(330, 230, .9) + line([(150, 190), (290, 225)], 4) + num(122, 180, 1, 32) + line([(630, 270), (497, 298)], 4) + num(660, 262, 2, 32) + line([(140, 420), (338, 449)], 4) + num(112, 410, 3, 32))
# ---- practice
mat = lambda x: el(x, 505, 115, 20, '#8db8a0')
curl = el(0, -50, 75, 48, '#7aa88f') + circ(72, -42, 36, SKIN) + path('M40,-62 Q60,-92 100,-70 Q80,-60 60,-28 Q40,-40 40,-62Z', HAIR) + tube('M-50,-16 L40,-14', 22, '#4f7a66') + tube('M20,-50 L62,-8', 16, SKIN)
kneel = tube('M0,-60 L0,-16 L-70,-14', 26, '#4f7a66') + rect(-34, -165, 68, 115, '#7aa88f', 18) + tube('M-20,-145 L-28,-80', 15, SKIN) + tube('M22,-145 L30,-80', 15, SKIN) + el(0, -205, 30, 39, SKIN) + path('M-30,-208 Q-26,-248 0,-246 Q26,-248 30,-208 Q0,-232 -30,-208Z', HAIR) + dot(-11, -200, 3.5) + dot(11, -200, 3.5) + path('M-9,-186 Q0,-178 9,-186', 'none', 3)
out['roots.0'] = wrap(bg('#eef4ec') + mat(140) + g(curl, 125, 505, 1) + arrow(260, 420, 310, 420) + mat(400) + g(kneel, 415, 505, 1) + arrow(500, 420, 550, 420) + mat(665) + child(665, 505, 330, 'short', '#7aa88f', '#4f7a66', 'up') + big(140, 575, 'curl up small', 30) + big(400, 575, 'kneel', 30) + big(665, 575, 'stretch up', 30))

# a nest of twisted newspaper ropes, coiled; the rim is 2w wide, centred on 0, 0
def rope(y, w, h=32): return tube(f'M{-w},{y} Q0,{y + 42} {w},{y}', h, '#e9e7df') + ''.join(thin(x - 7, y + 21 * (1 - (x / w) ** 2) - 11, x + 7, y + 21 * (1 - (x / w) ** 2) + 11, '#8d8a84', 3) for x in range(int(-w) + 16, int(w) - 8, 26))
def coilnest(inside=''): return f'<path d="M-120,0 Q0,-62 120,0" fill="none" stroke="{INK}" stroke-width="32" stroke-linecap="round"/><path d="M-120,0 Q0,-62 120,0" fill="none" stroke="#d8d5cb" stroke-width="26" stroke-linecap="round"/>' + el(0, 4, 112, 24, '#a9a59b') + inside + rope(82, 78) + rope(48, 108) + rope(14, 132)
def walker(x, base, H, top, bot): return child(x, base, H, 'short', top, bot, arms='none')
b = bg('#efe4cd') + floor(470) + big(400, 74, 'Carry the nest across the room', 34) + walker(290, 520, 400, '#f29a38', '#4b4470')
b += g(coilnest(lemon(-44, -14, .74) + lemon(44, -12, .74)), 290, 318, 1) + ''.join(tube(f'M{290 + k * 46},222 Q{290 + k * 176},280 {290 + k * 146},372', 26, '#f29a38') + circ(290 + k * 132, 378, 18, SKIN) for k in (-1, 1))
out['setup.c1.2'] = wrap(b + big(610, 320, 'walk slowly', 32) + thin(520, 360, 690, 360, RED, 8) + poly([(688, 342), (722, 360), (688, 378)], RED))
def teddy(x, y, s=1): return g(circ(-20, -62, 12, '#c08a58') + circ(20, -62, 12, '#c08a58') + el(0, 12, 32, 38, '#c08a58') + circ(0, -40, 30, '#c08a58') + el(0, -32, 13, 10, '#ecd2ae') + dot(-10, -46, 3.5) + dot(10, -46, 3.5) + dot(0, -36, 4) + ''.join(el(a, b_, 12, 15, '#c08a58') for a, b_ in ((-26, 46), (26, 46))), x, y, s)
b = bg('#efe4cd') + floor(440)
for x, top, hair in ((140, '#f29a38', 'bun'), (660, '#d8523a', 'short')):
    b += child(x, 500, 380, hair, top, '#4b4470', arms='none') + teddy(x, 300, 1.05) + ''.join(tube(f'M{x + k * 42},208 Q{x + k * 88},262 {x + k * 34},318', 22, top) + circ(x + k * 32, 318, 15, SKIN) for k in (-1, 1))
b += child(400, 500, 380, 'long', '#4aa3df', '#4b4470', arms='none') + rect(300, 222, 200, 124, '#fffdf5', 10) + big(400, 276, 'animal', 30) + big(400, 312, 'card', 30)
b += ''.join(tube(f'M{400 + k * 42},208 Q{400 + k * 150},240 {400 + k * 116},322', 22, '#4aa3df') + circ(400 + k * 104, 326, 15, SKIN) for k in (-1, 1))
out['setup.g2.0'] = wrap(b + big(400, 560, 'Each player has a soft toy baby. One person reads.', 29))
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for key, v in out.items(): open(os.path.join(sys.argv[1], key + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
