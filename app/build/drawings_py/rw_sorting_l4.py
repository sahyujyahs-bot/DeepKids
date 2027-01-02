"""Drawings for sci.classification.sorting-living-things.L4.  python3 app/build/drawings_py/rw_sorting_l4.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, arrow
from l45_h4 import rect, path, dashed, sc, thin
from l5_two_strands import big
R, B, G, Y, SEA, CARD, MUD = '#e2574c', '#4aa3df', '#5aa845', '#f6c744', '#cfeaf5', '#fffdf5', '#c9a06a'
out = {}
def b_(x, y, s, size=26, col=INK, a='middle'): return big(x, y, s, size, col, a)
def col(x, y, lines, size=24, gap=30, c=INK, a='middle'): return ''.join(b_(x, y + k * gap, s, size, c, a) for k, s in enumerate(lines))
def red(d, w=9): return path(d, 'none', w, R)
def qm(x, y, s=70): return b_(x, y, '?', s, R)
def rot(body, x, y, s=1, a=0): return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">{body}</g>'
def ticks(x, y, yes):
    return path(f'M{x-16},{y} L{x-4},{y+14} L{x+18},{y-16}', 'none', 8, '#2e8b3d') if yes else path(f'M{x-14},{y-14} L{x+14},{y+14} M{x+14},{y-14} L{x-14},{y+14}', 'none', 8, R)

# animals, about 200 wide, facing right, drawn round (0,0)
def dolphin(f='#8fa9bf'):
    return (path('M-95,-2 L-128,-16 Q-138,-8 -122,2 Q-138,10 -126,14 L-95,6 Z', f) + path('M-5,-42 Q-18,-76 -40,-74 Q-32,-56 -36,-38 Z', f)
        + path('M-98,2 C-60,-44 20,-58 66,-24 Q76,-14 108,-10 Q116,-4 108,2 Q84,8 66,14 C20,40 -50,26 -98,2 Z', f) + path('M18,20 Q6,58 -18,62 Q-16,36 -4,22 Z', f) + dot(58, -12, 5) + path('M74,2 Q88,0 104,-2', 'none', 3) + dot(40, -41, 4))
def shark(f='#9aa3ad'):
    return (path('M-92,0 L-132,-48 Q-112,-4 -126,36 L-92,8 Z', f) + path('M0,-38 L-26,-78 Q-34,-52 -40,-34 Z', f)
        + path('M-98,2 C-60,-40 20,-50 72,-24 Q104,-12 112,-4 Q96,14 66,18 C20,36 -50,24 -98,2 Z', f) + path('M14,20 L-16,60 Q-20,36 -12,22 Z', f) + dot(74, -12, 5) + path('M76,10 Q88,8 96,2', 'none', 3) + ''.join(path(f'M{38-k*9},-16 Q{32-k*9},-2 {38-k*9},12', 'none', 3) for k in range(4)))
def penguin_swim():
    return path('M-90,0 L-116,-10 L-112,14 Z', '#2b2f45') + path('M-98,2 C-60,-38 20,-46 66,-20 Q84,-14 110,-4 Q88,8 66,12 C20,36 -50,26 -98,2 Z', '#2b2f45') + path('M-80,8 C-40,26 20,30 60,12 Q20,8 -80,8 Z', CARD) + path('M16,4 Q0,46 -30,50 Q-24,20 -8,4 Z', '#444a68') + dot(62, -10, 5, '#fff') + path('M84,-12 L110,-4 L86,4 Z', Y)
def penguin():
    return el(0, 0, 44, 72, '#2b2f45') + el(6, 12, 28, 54, CARD) + circ(4, -74, 28, '#2b2f45') + poly([(28, -80), (54, -72), (28, -66)], Y) + dot(14, -80, 4, '#fff') + el(-38, 4, 11, 42, '#2b2f45', 12) + el(44, 4, 11, 42, '#2b2f45', -12) + el(-16, 74, 17, 7, Y) + el(18, 74, 17, 7, Y)
def rohu(f='#d9a86a'):
    sq = ''.join(path(f'M{-50+c*24},{-16+r*16} q8,8 0,16', 'none', 2, '#a87b42') for c in range(4) for r in range(3))
    return path('M-78,0 L-120,-40 Q-106,0 -120,40 Z', f) + path('M-20,-38 L-2,-66 L26,-38 Z', f) + el(0, 0, 90, 42, f) + sq + path('M52,-30 Q38,0 52,30', 'none', 4) + dot(68, -10, 5) + path('M84,12 L74,12', 'none', 3) + path('M20,26 L2,52 L38,36 Z', f) + path('M-30,36 L-46,56 L-14,40 Z', f)
def frog(f='#6fb64a'):
    return el(-34, 24, 30, 20, f, -20) + el(0, 0, 56, 38, f) + circ(28, -32, 15, f) + circ(50, -26, 14, f) + dot(30, -34, 6) + dot(53, -27, 6) + path('M34,2 Q52,8 60,-4', 'none', 3) + path('M30,26 L42,48 L58,48', 'none', 8, f) + path('M-46,38 L-10,50 L-46,54', 'none', 8, f) + el(6, 18, 34, 15, '#dcebb0')
def gecko(f='#c9a877'):
    legs = ''.join(path(d, 'none', 10, f) for d in ('M-30,10 L-46,38 L-58,40', 'M34,8 L44,36 L58,38', 'M-26,-8 L-42,-34 L-54,-34', 'M34,-10 L46,-36 L60,-36'))
    return path('M-44,0 Q-90,10 -112,-22', 'none', 12, f) + legs + el(0, 0, 54, 18, f) + el(66, -2, 26, 17, f) + dot(76, -9, 4) + ''.join(dot(-34 + k * 14, -3 + (k % 2) * 8, 3, '#8a6a3c') for k in range(6))
def crow(f='#3b3f52', legs=True):
    return (path('M-10,34 L-14,62 M10,34 L12,62', 'none', 5, '#6d6d6d') if legs else '') + path('M-46,8 L-100,26 L-94,40 L-36,28 Z', f) + el(0, 4, 54, 34, f, -10) + circ(48, -26, 24, '#6f7488') + poly([(68, -36), (104, -22), (68, -16)], '#2b2f45') + dot(54, -32, 4, '#fff') + path('M-40,2 Q-10,34 24,12 Q0,-12 -40,2 Z', '#2b2f45')
def cow(f='#e0b98a'):
    return path('M-60,-20 Q-82,0 -78,34', 'none', 5) + ''.join(rect(x, 18, 15, 50, f, 4) for x in (-52, -32, 24, 42)) + rect(-62, -34, 124, 62, f, 26) + el(76, -36, 26, 22, f) + el(92, -28, 13, 13, '#f3d6bd') + path('M62,-54 Q56,-76 70,-76 M84,-56 Q92,-76 80,-78', 'none', 5) + el(52, -46, 13, 7, f, 20) + dot(74, -42, 4) + el(-8, 30, 15, 9, '#f3a9a0')
def cat(f='#f0a04b'):
    return path('M-44,16 Q-92,6 -80,-36', 'none', 12, f) + ''.join(rect(x, 16, 13, 42, f, 5) for x in (-42, -24, 20, 36)) + rect(-50, -18, 100, 48, f, 22) + poly([(40, -44), (44, -74), (60, -52)], f) + poly([(66, -52), (84, -72), (84, -42)], f) + circ(62, -30, 27, f) + dot(54, -34, 4) + dot(72, -34, 4) + path('M58,-20 Q63,-15 68,-20', 'none', 3) + ''.join(path(f'M{-30+k*18},-17 L{-28+k*18},2', 'none', 4, '#b96a1e') for k in range(3))
def bat(f='#7a5a48'):
    w = 'M0,-8 C-30,-52 -76,-62 -112,-44 Q-96,-22 -100,6 Q-82,-8 -70,16 Q-52,0 -38,24 Q-22,8 -8,26 Z'
    w2 = 'M0,-8 C30,-52 76,-62 112,-44 Q96,-22 100,6 Q82,-8 70,16 Q52,0 38,24 Q22,8 8,26 Z'
    fin = ''.join(path(d, 'none', 3) for d in ('M-14,-16 L-60,-46 L-100,4', 'M-60,-46 L-70,14', 'M-60,-46 L-38,22', 'M14,-16 L60,-46 L100,4', 'M60,-46 L70,14', 'M60,-46 L38,22'))
    return path(w, '#a88470') + path(w2, '#a88470') + fin + el(0, 8, 18, 32, f) + poly([(-16, -32), (-16, -58), (-2, -42)], f) + poly([(16, -32), (16, -58), (2, -42)], f) + circ(0, -30, 18, f) + dot(-7, -32, 3.5) + dot(7, -32, 3.5)
def snake(f='#b98a4e'):
    return path('M-100,24 Q-76,-28 -48,10 T4,10 T54,0 Q66,-26 84,-28', 'none', 24, INK) + path('M-100,24 Q-76,-28 -48,10 T4,10 T54,0 Q66,-26 84,-28', 'none', 17, f) + el(92, -30, 20, 13, f) + dot(98, -34, 3.5) + ''.join(dot(x, y, 5, '#6b4a26') for x, y in ((-76, -8), (-46, 12), (-20, 26 - 20), (8, 12), (32, 20), (56, -4)))
def caecilian(f='#6a5570'):
    p = 'M-100,16 Q-60,-30 -20,4 T60,0 L92,-14'
    return path(p, 'none', 26, INK) + path(p, 'none', 19, f) + dot(90, -17, 3, '#fff') + ''.join(thin(x, y - 8, x + 2, y + 8, '#4d3d52', 2) for x, y in ((-70, -9), (-54, -12), (-36, -5), (-20, 4), (0, 16), (20, 18), (40, 12)))
def seahorse(f='#e6b23c'):
    return path('M4,20 Q20,60 -6,70 Q-26,70 -18,54', 'none', 14, INK) + path('M4,20 Q20,60 -6,70 Q-26,70 -18,54', 'none', 8, f) + el(0, -4, 22, 38, f, -8) + path('M-20,-4 L-38,-14 L-36,12 Z', '#f6d98a') + circ(8, -52, 19, f) + rect(22, -56, 32, 11, f, 5) + dot(13, -56, 4) + path('M-4,-68 L-2,-82 L6,-72 L14,-82 L14,-68', f)
def turtle(f='#7fa36a'):
    return el(54, -2, 22, 15, f) + dot(62, -6, 3.5) + path('M20,10 Q26,54 -6,62 Q-2,30 0,14 Z', f) + path('M-36,8 L-70,30 L-46,24 Z', f) + path('M-54,8 Q-44,-42 6,-42 Q46,-38 48,8 Z', '#8a6a3c') + path('M-20,-34 L-14,8 M14,-40 L16,8 M-48,-12 L44,-12', 'none', 3)
def croc(f='#7d8b55'):
    return path('M-50,-6 L-122,10 L-50,20 Z', f) + ''.join(rect(x, 14, 15, 24, f, 4) for x in (-36, 26)) + rect(-56, -18, 110, 38, f, 16) + path('M44,-16 Q60,-26 72,-12 L124,0 L124,12 L48,18 Z', f) + dot(62, -12, 4) + path('M62,8 l8,-6 l8,6 l8,-6 l8,6 l8,-6 l8,6', 'none', 3) + ''.join(poly([(-48 + k * 18, -17), (-39 + k * 18, -29), (-30 + k * 18, -17)], f) for k in range(5))
def lungfish(f='#8f8a5c'):
    return path('M-70,0 Q-112,-4 -126,8 Q-108,18 -70,14 Z', f) + path('M-90,4 C-50,-36 40,-38 88,-10 Q102,2 84,12 C40,34 -50,32 -90,4 Z', f) + dot(72, -8, 4) + path('M92,4 L76,6', 'none', 3) + path('M46,-22 Q34,2 46,24', 'none', 4) + path('M24,24 Q16,56 -12,62 Q-10,38 4,24 Z', '#b0a974') + path('M-46,22 Q-56,46 -76,48 Q-70,30 -62,18 Z', '#b0a974')
def ant(f='#6b3a2a'):
    return ''.join(path(f'M{x},6 L{x+d},34 L{x+d*1.6},50', 'none', 4) + path(f'M{x},-6 L{x+d},-24 L{x+d*1.8},-20', 'none', 4) for x, d in ((-12, -14), (0, 0.1), (12, 14))) + el(-48, 0, 32, 22, f) + el(0, 0, 22, 14, f) + circ(36, -4, 20, f) + path('M46,-20 L58,-44 L74,-46 M50,-14 L70,-30 L84,-26', 'none', 4) + dot(44, -8, 4, '#fff')
def spider(f='#4d4660'):
    return ''.join(path(f'M{s*14},{y} L{s*(44+k*3)},{y-26+k*12} L{s*(64)},{y+6+k*12}', 'none', 4) for s in (-1, 1) for k, y in enumerate((-10, -4, 2, 8))) + el(0, 24, 26, 30, f) + circ(0, -14, 18, f) + dot(-6, -20, 3, '#fff') + dot(6, -20, 3, '#fff')
def crab(f='#e2704c'):
    return ''.join(path(f'M{s*36},{8+k*6} L{s*(62+k*2)},{k*10} L{s*(72)},{24+k*12}', 'none', 4) for s in (-1, 1) for k in range(4)) + ''.join(path(f'M{s*36},-10 L{s*62},-32', 'none', 6) + path(f'M{s*62},-32 Q{s*50},-62 {s*68},-60 L{s*68},-46 L{s*82},-58 Q{s*88},-34 {s*62},-32 Z', f) for s in (-1, 1)) + el(0, 0, 48, 28, f) + dot(-12, -14, 4) + dot(12, -14, 4)
def snail():
    return path('M-70,34 Q-30,16 30,20 Q44,-6 60,-4 Q78,2 70,22 Q60,38 -70,34 Z', '#d9b98a') + circ(-6, -6, 36, '#c98a3c') + path('M-6,-6 q12,-8 14,6 q-4,20 -24,12 q-18,-16 0,-34 q24,-12 36,10', 'none', 3) + path('M62,-4 L64,-26 M70,0 L82,-20', 'none', 4) + dot(64, -28, 4) + dot(83, -22, 4)
def worm(f='#d98a8a'):
    p = 'M-96,16 Q-56,-26 -14,8 T92,-4'
    return path(p, 'none', 24, INK) + path(p, 'none', 17, f) + ''.join(thin(x, y - 8, x, y + 8, '#a85c5c', 2.5) for x, y in ((-78, 0), (-64, -8), (-50, -10), (-36, -6), (-22, 2), (-6, 14), (10, 21), (26, 24), (44, 22), (60, 14), (74, 6)))
def jelly(): return ''.join(path(f'M{-34+k*17},0 q-10,24 0,44 q10,18 0,34', 'none', 4, '#9a5fb0') for k in range(5)) + path('M-52,6 Q-48,-54 0,-54 Q48,-54 52,6 Q26,-6 0,6 Q-26,-6 -52,6 Z', '#e0b6ec')
def star(): return poly([(math.sin(k * math.pi / 5) * (62 if k % 2 == 0 else 25), -math.cos(k * math.pi / 5) * (62 if k % 2 == 0 else 25)) for k in range(10)], '#f08a4b') + ''.join(dot(math.sin(k * 2 * math.pi / 5) * q, -math.cos(k * 2 * math.pi / 5) * q, 4, '#8a3f14') for k in range(5) for q in (16, 32, 46))
def sponge(): return path('M-50,54 Q-64,-20 -44,-50 Q-22,-62 -14,-36 Q0,-66 22,-50 Q34,-20 40,-34 Q62,-30 54,54 Z', '#ecd06a') + ''.join(el(x, y, 8, 6, '#8a6a1c') for x, y in ((-34, -28), (-34, 6), (-8, -10), (14, -30), (16, 14), (38, 0), (-14, 32), (36, 34)))
def tadpole(legs=False, f='#55633a'):
    return path('M-18,0 Q-60,-22 -94,0 Q-60,18 -18,6 Z', '#8a9960') + (path('M-10,16 L-26,34 L-12,40', 'none', 7, f) if legs else '') + el(14, 0, 36, 25, f) + dot(32, -7, 5, '#fff')
def butterfly(): return el(-36, -22, 34, 26, '#f28c28', 25) + el(36, -22, 34, 26, '#f28c28', -25) + el(-26, 22, 24, 20, '#f2b53a', -20) + el(26, 22, 24, 20, '#f2b53a', 20) + el(0, 2, 7, 36, INK)
def dugong(f='#a59482'):
    return path('M-112,-4 Q-150,-26 -160,-14 Q-152,2 -130,6 Q-152,12 -156,24 Q-136,28 -108,10 Z', f) + path('M-116,2 C-70,-44 30,-54 84,-26 Q116,-14 122,8 Q124,26 106,24 Q96,34 76,26 C20,48 -60,36 -116,2 Z', f) + path('M34,30 Q24,62 0,64 Q4,42 14,32 Z', f) + dot(84, -10, 5) + el(108, -18, 5, 3, INK) + path('M100,26 Q110,16 120,14', 'none', 3)
def child(x, y, s=1, shirt='#3a9188'):
    return sc(rect(-26, 0, 52, 90, shirt, 16) + circ(0, -32, 32, '#b97a4f') + path('M-32,-36 Q-28,-68 0,-68 Q28,-68 32,-36 Q12,-52 -32,-36 Z', '#2b2433') + dot(-10, -30, 3.5) + dot(10, -30, 3.5) + path('M-9,-16 Q0,-9 9,-16', 'none', 3), x, y, s)

# ---------- cards
b = b_(400, 50, 'The rule: animals that fly are birds', 32) + rect(250, 90, 300, 400, '#e6f2dc', 18) + b_(400, 126, 'passes the rule')
b += sc(crow(), 395, 220) + b_(400, 312, 'crow: belongs here', 24) + sc(bat(), 400, 385) + b_(400, 446, 'bat: let in by mistake', 24, R) + sc(penguin(), 130, 270) + b_(130, 380, 'penguin:', 24, R) + b_(130, 410, 'a bird, left out', 24, R) + b_(670, 250, '1 bird is left out', 24) + b_(670, 290, '1 animal is let in', 24) + b_(670, 330, 'who is not a bird', 24) + b_(400, 545, 'A rule can go wrong in both ways, so count both.', 26)
out['expl.0'] = b
def spines():
    s = b_(400, 46, 'The backbone is drawn in red', 30)
    s += sc(rohu(), 150, 150) + red('M88,148 L196,148') + b_(150, 232, 'rohu')
    s += sc(gecko(), 400, 155) + red('M286,140 Q315,163 358,155 L470,153') + b_(400, 232, 'gecko')
    s += sc(crow(), 640, 150) + red('M560,172 Q610,140 664,140 L686,126') + b_(640, 240, 'crow')
    s += sc(cow(), 240, 350, 1.1) + red('M176,326 L296,324 L322,310') + b_(240, 458, 'cow')
    return s
out['expl.1'] = spines() + rect(400, 280, 380, 290, '#f3e8d2', 16) + b_(590, 316, 'no backbone') + sc(ant(), 490, 380, .8) + b_(490, 450, 'ant', 24) + sc(snail(), 690, 380, .9) + b_(690, 450, 'snail', 24) + sc(worm(), 590, 500, .9) + b_(590, 556, 'earthworm', 24) + b_(210, 530, 'These four have a backbone.', 24)
out['term.0'] = spines() + sc(frog(), 560, 350, 1.3) + red('M494,346 Q540,318 586,322') + b_(560, 458, 'frog') + b_(400, 540, 'All five are vertebrates.', 28)
b = b_(400, 52, 'Twenty circles for twenty kinds of animal', 30)
small = [ant, snail, worm, jelly, star, spider, crab, butterfly]
for k in range(20):
    x, y = 110 + (k % 5) * 145, 128 + (k // 5) * 100
    b += circ(x, y, 46, Y if k == 7 else '#ece6d8') + sc((rohu if k == 7 else small[(k * 3) % 8])(), x, y, .38 if k == 7 else .42)
out['expl.2'] = b + circ(150, 520, 16, Y) + b_(176, 529, '1 kind has a backbone', 25, INK, 'start') + circ(480, 520, 16, '#ece6d8') + b_(506, 529, '19 kinds have none', 25, INK, 'start') + b_(400, 574, 'Each circle stands for about 75,000 kinds.', 24)
def gillpic(x, y, s):
    g = rohu() + path('M50,-31 Q28,0 50,31 Q66,0 50,-31 Z', '#f7b0a5') + ''.join(path(f'M{44+k*5},{-22+k*2} Q{34+k*6},0 {44+k*5},{22-k*2}', 'none', 3.5, '#c0261c') for k in range(4))
    return sc(g, x, y, s)
def lungpic(x, y, s): return sc(dolphin('#b9cedd') + el(20, -12, 24, 11, '#f08a8a', -6) + el(12, 4, 24, 10, '#f5a6a6', -6), x, y, s)
b = f'<rect x="0" y="0" width="800" height="600" fill="{SEA}"/>' + f'<rect x="0" y="0" width="800" height="330" fill="#fff6e0"/>' + thin(0, 330, 800, 330, B, 5)
b = f'<rect width="800" height="600" fill="{SEA}"/><rect width="800" height="92" fill="#fff6e0"/>' + thin(0, 92, 800, 92, B, 5) + b_(180, 50, 'air', 28) + b_(60, 128, 'water', 26, '#1d5f86')
b += lungpic(260, 215, 1.5) + thin(320, 153, 380, 66, INK) + b_(390, 74, 'blowhole: air goes in here', 24, INK, 'start') + thin(284, 200, 500, 250, INK) + b_(510, 258, 'two lungs', 26, INK, 'start') + b_(560, 190, 'dolphin', 28) + gillpic(260, 440, 1.5) + thin(338, 440, 500, 420, INK) + b_(510, 418, 'red gills, under', 26, INK, 'start') + b_(510, 448, 'the flap', 26, INK, 'start') + arrow(470, 500, 400, 460) + b_(480, 520, 'water goes in at the mouth', 24, INK, 'start') + b_(250, 560, 'rohu', 28)
out['expl.3'] = b
b = b_(400, 46, 'Five groups, and the clues for each', 32)
for k, (n, a, c1, c2, f) in enumerate((('Fish', rohu, ['gills', 'all her life'], ['fins'], SEA), ('Amphibian', frog, ['moist skin'], ['soft jelly', 'eggs'], '#e0f0d4'), ('Reptile', gecko, ['dry scales'], ['lungs'], '#f5e6c8'), ('Bird', crow, ['feathers'], ['eggs with', 'hard shells'], '#e6e4f2'), ('Mammal', cow, ['milk for', 'her babies'], ['some hair'], '#fbe0d4'))):
    x = 84 + k * 158
    b += rect(x - 74, 80, 148, 470, f, 14) + b_(x, 122, n, 25) + sc(a(), x, 220, .6) + col(x, 330, c1) + b_(x, 400, 'and', 23, '#6b6b7a') + col(x, 444, c2)
out['expl.4'] = b
b = b_(400, 46, 'What covers the body', 32)
def skin(k, body, n1, n2):
    x = 84 + k * 158
    return rect(x - 72, 90, 144, 300, '#fff', 14) + f'<svg x="{x-70}" y="92" width="140" height="296" viewBox="0 0 140 296">{body}</svg>' + b_(x, 436, n1, 24) + b_(x, 468, n2, 24)
fs = f'<rect width="140" height="296" fill="#b9cbd4"/>' + ''.join(path(f'M{c*35-(r%2)*17},{r*26} a18,20 0 0 0 35,0', '#dfe9ee', 3) for r in range(13, -2, -1) for c in range(6))
ms = f'<rect width="140" height="296" fill="#7fb85c"/>' + ''.join(el(20 + (k * 47) % 110, 20 + (k * 61) % 260, 13, 9, '#4f8a38') for k in range(8)) + ''.join(el(36 + (k * 53) % 90, 34 + (k * 71) % 240, 7, 3, '#eaf7ff', -20) for k in range(7))
ds = f'<rect width="140" height="296" fill="#a98450"/>' + ''.join(poly([(c * 30 - (r % 2) * 15, r * 19), (c * 30 + 15 - (r % 2) * 15, r * 19 - 17), (c * 30 + 30 - (r % 2) * 15, r * 19), (c * 30 + 15 - (r % 2) * 15, r * 19 + 17)], '#cfae78' if c % 2 else '#bf9a5e') for r in range(17) for c in range(6))
ft = f'<rect width="140" height="296" fill="#c9c7dd"/>' + ''.join(path(f'M{20+c*50+(r%2)*25},{r*62-10} q22,34 0,84 q-22,-50 0,-84 Z M{20+c*50+(r%2)*25},{r*62-10} v88', '#5a5f80', 3) for r in range(5, -1, -1) for c in range(-1, 3))
hr = f'<rect width="140" height="296" fill="#e0b98a"/>' + ''.join(thin((k * 23) % 140, (k * 17) % 296 - 10, (k * 23) % 140 + 7, (k * 17) % 296 + 24, '#8a5c30' if k % 2 else '#b9814a', 3) for k in range(150))
out['expl.4.0'] = b + skin(0, fs, 'fish:', 'wet scales') + skin(1, ms, 'amphibian:', 'moist skin') + skin(2, ds, 'reptile:', 'dry scales') + skin(3, ft, 'bird:', 'feathers') + skin(4, hr, 'mammal:', 'hair') + b_(400, 545, 'Drawn close up, and not to the same scale', 24)
b = b_(400, 44, 'Each of them breaks an easy rule', 32)
plat = lambda: path('M-60,0 Q-112,-22 -118,4 Q-108,24 -60,16 Z', '#8a6a4a') + el(0, 4, 66, 30, '#9a7650') + el(66, 0, 28, 20, '#9a7650') + path('M84,-8 Q124,-10 124,6 Q118,16 84,12 Z', '#5a5a66') + dot(68, -8, 4) + el(-34, 36, 17, 8, '#5a5a66') + el(34, 36, 17, 8, '#5a5a66')
for k, (n, a, t) in enumerate((('platypus', plat, ['lays eggs,', 'but is a mammal']), ("Russell's viper", snake, ['babies born live,', 'but is a reptile']), ('caecilian', caecilian, ['looks like a worm,', 'but is an amphibian']), ('seahorse', seahorse, ['a head like a horse,', 'but is a fish']), ('penguin', penguin, ["can't fly,", 'but is a bird']), ('sea turtle', turtle, ['lives in the sea,', 'but is a reptile']))):
    x, y = 138 + (k % 3) * 262, 76 + (k // 3) * 262
    b += rect(x - 126, y, 252, 248, CARD, 14) + sc(a(), x, y + 82 + (8 if k == 4 else 0), .78 if k not in (3, 4) else .7) + b_(x, y + 176, n, 25) + col(x, y + 206, t, 23, 27)
out['expl.5'] = b
b = f'<rect width="800" height="600" fill="{SEA}"/>' + b_(400, 46, 'Checking a dolphin, clue by clue', 32) + lungpic(390, 290, 2)
b += thin(470, 206, 520, 130) + b_(530, 128, 'blowhole (her nose)', 25, INK, 'start') + thin(420, 268, 330, 130) + b_(320, 120, 'lungs inside', 25) + thin(585, 292, 620, 400) + col(640, 430, ['many kinds of dolphin:', 'a few hairs at birth']) + thin(300, 330, 240, 440) + col(190, 470, ['milk for her baby,', 'from under here']) + b_(400, 555, 'No gills and no scales', 28, R) 
out['expl.6'] = b
b = b_(400, 46, 'Two tails, seen from the side', 32) + rect(20, 80, 370, 440, SEA, 16) + rect(410, 80, 370, 440, SEA, 16)
b += sc(rohu(), 225, 270, 1.25) + b_(205, 126, 'rohu: tail stands upright', 25) + f'<path class="o" d="M60,400 L340,400" marker-end="url(#a)"/><path class="o" d="M340,400 L60,400" marker-end="url(#a)"/>' + col(205, 445, ['it moves', 'from side to side'])
b += sc(dolphin(), 615, 270, 1.1) + b_(595, 126, 'dolphin: tail lies flat', 25) + f'<path class="o" d="M455,340 L455,195" marker-end="url(#a)"/><path class="o" d="M455,195 L455,340" marker-end="url(#a)"/>' + col(595, 445, ['it moves', 'up and down'])
out['expl.6.1'] = b
b = f'<rect width="800" height="600" fill="{SEA}"/>' + b_(400, 48, 'Nearly the same shape, three different groups', 30)
for y, a, n, t in ((175, shark, 'shark: a fish', 'has gills'), (340, dolphin, 'dolphin: a mammal', 'feeds her baby milk'), (500, penguin_swim, 'penguin: a bird', 'has feathers')): b += sc(a(), 220, y, 1.2) + b_(600, y - 6, n, 28) + b_(600, y + 30, t, 25)
out['expl.7'] = b
b = b_(400, 46, 'Three wings, built in three ways', 32)
bw = path('M10,20 L70,-60 L230,-110 Q205,-20 215,60 Q170,40 150,110 Q110,70 70,120 Q50,70 10,60 Z', '#cda48c') + path('M10,30 L60,-50 L90,-40', 'none', 9, CARD) + ''.join(path(d, 'none', 6, CARD) for d in ('M90,-40 L226,-106', 'M90,-40 L214,58', 'M90,-40 L150,106', 'M90,-40 L70,116'))
cw = path('M10,30 L50,-40 Q90,-70 130,-60 L230,-20 L222,0 L236,14 L222,30 L226,48 L200,56 L196,76 L168,74 L160,96 L130,86 L116,106 L92,90 L74,106 L10,70 Z', '#5a5f80') + ''.join(thin(70 + k * 24, -40 + k * 7, 76 + k * 24, 84 - k * 7, '#2b2f45', 3) for k in range(6))
fw = path('M10,20 Q40,-90 150,-100 Q230,-90 210,-10 Q180,40 120,40 Q150,90 90,110 Q30,110 10,40 Z', '#f5a742') + ''.join(path(d, 'none', 3) for d in ('M10,28 L150,-96', 'M10,28 L204,-40', 'M10,28 L180,20', 'M10,34 L120,80', 'M10,34 L70,106'))
for x, w, n, t in ((20, bw, 'bat', ['skin between', 'long finger bones']), (284, cw, 'crow', ['rows of', 'feathers']), (540, fw, 'butterfly', ['a thin stiff sheet,', 'no bones'])): b += sc(w, x, 240, 1) + b_(x + 120, 420, n, 28) + col(x + 120, 460, t, 25)
out['expl.7.0'] = b + b_(400, 560, 'Not drawn to the same scale', 23)
# limbs, top joint at (0,0), hanging down
def seg(x1, y1, x2, y2, c, w=16): return thin(x1, y1, x2, y2, INK, w + 7) + thin(x1, y1, x2, y2, c, w)
def arm(r=R, l=B, g=G):
    return seg(0, 0, 0, 120, r, 20) + seg(-12, 144, -14, 240, l, 12) + seg(12, 144, 14, 240, l, 12) + ''.join(circ(-16 + k * 16, 262, 8, g) for k in range(3)) + ''.join(seg(-26 + k * 13, 284, -38 + k * 19, 350 - (30 if k == 0 else abs(k - 2) * 8), g, 7) for k in range(5))
def batw(r=R, l=B, g=G):
    return path('M0,0 L-34,84 L46,178 L96,380 Q50,330 26,376 Q0,320 -34,350 Q-50,290 -72,300 Q-50,160 0,0 Z', '#ecd3c4') + seg(0, 0, -34, 80, r, 16) + seg(-28, 98, 42, 176, l, 13) + seg(-38, 104, -14, 136, l, 5) + circ(50, 188, 8, g) + seg(62, 184, 80, 168, g, 5) + ''.join(seg(52, 200, x, y, g, 5) for x, y in ((92, 370), (26, 368), (-32, 342), (-68, 294)))
def flip(r=R, l=B, g=G):
    return path('M-30,-10 Q-70,120 -40,260 Q0,350 40,330 Q54,200 34,-10 Z', '#cfdde6') + seg(0, 10, 0, 48, r, 26) + seg(-16, 76, -18, 126, l, 18) + seg(16, 76, 18, 126, l, 18) + ''.join(circ(-24 + k * 16, 156, 8, g) for k in range(4)) + ''.join(seg(x0, 180 + j * 24, x0 + 1, 190 + j * 24, g, 7) for x0, n in ((-34, 2), (-16, 5), (2, 6), (20, 4), (36, 2)) for j in range(n))
def croww(r=R, l=B, g=G):
    return path('M0,-6 L-36,88 L34,190 L74,370 L40,350 L30,372 L8,340 L-8,356 L-22,318 L-40,328 L-46,280 L-66,280 L-62,120 Z', '#d3d3e0') + seg(0, 0, -34, 82, r, 16) + seg(-26, 100, 34, 186, l, 8) + seg(-44, 112, 20, 196, l, 12) + circ(36, 208, 8, g) + seg(42, 228, 56, 296, g, 13) + seg(58, 312, 64, 338, g, 7) + seg(56, 212, 66, 232, g, 6)
def four(c=True, n=4):
    a = {} if c else dict(r='#e8e2d0', l='#e8e2d0', g='#e8e2d0')
    L = [('your arm', arm), ("bat's wing", batw), ("dolphin's flipper", flip), ("crow's wing", croww)]
    L = L if n == 4 else L[1:] if n == 3 else L[:2]
    st = 800 / n
    return ''.join(rect(st * k + 8, 74, st - 16, 412, CARD, 14) + sc(f(**a), st * k + st / 2, 96, .97) + b_(st * k + st / 2, 520, nm, 24) for k, (nm, f) in enumerate(L))
key = circ(34, 562, 13, R) + b_(56, 570, 'upper bone', 24, INK, 'start') + circ(252, 562, 13, B) + b_(274, 570, 'two lower bones', 24, INK, 'start') + circ(508, 562, 13, G) + b_(530, 570, 'wrist, hand, fingers', 24, INK, 'start')
out['expl.8'] = b_(400, 46, 'The same bones in four limbs (not to scale)', 30) + four() + key
out['term.13'] = b_(400, 46, 'The same bones in two limbs (not to scale)', 30) + four(n=2) + key
out['setup.a2.2'] = b_(400, 46, 'The bones inside three limbs (not to scale)', 30) + four(False, 3) + b_(400, 566, 'Start at the top of each one, and go down.', 25)
fin = path('M-40,-10 Q-60,140 -20,330 Q40,220 50,-10 Z', '#c3c9d0') + ''.join(seg(x, 10, x - 4, 60, '#9aa3ad', 14) for x in (-24, 4, 30)) + ''.join(thin(-34 + k * 9, 84, -36 + k * 6, 300 - abs(k - 2) * 26, '#5d6671', 3) for k in range(9))
out['expl.8.0'] = b_(400, 46, 'Alike outside, different inside', 32) + rect(20, 74, 370, 400, CARD, 14) + rect(410, 74, 370, 400, CARD, 14) + sc(flip(), 110, 100, 1) + sc(fin, 505, 100, 1) + col(290, 150, ['upper bone'], 24) + col(290, 220, ['two lower', 'bones'], 24) + col(290, 300, ['wrist and', 'finger bones'], 24) + col(680, 150, ['rods of', 'cartilage'], 24) + col(680, 300, ['thin, stiff', 'fibres'], 24) + thin(222, 142, 150, 130) + thin(224, 214, 142, 200) + thin(222, 300, 158, 290) + thin(630, 150, 560, 150) + thin(620, 300, 540, 290) + b_(205, 520, "dolphin's flipper", 27) + b_(595, 520, "shark's fin", 27)
def who(a, x, y, s, n): return sc(a(), x, y, s) + b_(x, y + 66, n, 23)
b = rect(20, 20, 760, 560, '#e3eef5', 16) + b_(110, 60, '1 backbone', 25) + rect(190, 70, 570, 490, '#e0f0d4', 16) + b_(290, 108, '2 four limbs', 25) + rect(360, 120, 385, 425, '#f7ebc8', 16) + b_(460, 156, '3 sealed egg', 25) + rect(510, 300, 220, 232, '#fbd9cb', 16) + b_(620, 336, '4 hair and milk', 25)
b += who(rohu, 104, 200, .6, 'rohu') + who(shark, 104, 360, .6, 'shark') + who(frog, 272, 300, .85, 'frog') + who(gecko, 440, 220, .6, 'gecko') + who(crow, 630, 210, .7, 'crow') + who(cat, 620, 400, .65, 'cat') + b_(620, 504, 'and you', 25)
out['expl.9'] = b
# one tree: each animal branches off the trunk; marks say which clue begins there
def tree(names, draw=True):
    s = path('M90,560 L676,128', 'none', 12, '#8a6234')
    pts = [(190, 486, 90, 300), (320, 390, 210, 190), (460, 287, 350, 110)]
    return s, pts
b, pts = tree(0)
for (x, y, x2, y2) in pts: b += path(f'M{x},{y} L{x2},{y2}', 'none', 12, '#8a6234')
b += path('M405,198 L455,126', 'none', 10, '#8a6234')
b += sc(rohu(), 90, 250, .62) + b_(90, 206, 'fish') + sc(frog(), 205, 140, .8) + b_(205, 92, 'amphibians') + sc(gecko(), 345, 76, .5) + b_(345, 40, 'reptiles') + sc(crow(), 490, 92, .55) + b_(490, 40, 'birds') + sc(cat(), 705, 92, .6) + b_(705, 36, 'mammals')
for x, y, n in ((138, 525, '1 backbone'), (258, 436, '2 four limbs'), (390, 339, '3 sealed egg'), (580, 199, '4 hair and milk')): b += dot(x, y, 15, R) + b_(x + 28, y + 24, n, 26, INK, 'start')
out['expl.9.0'] = b + b_(630, 440, 'A red dot is where a clue', 24) + b_(630, 470, 'begins. All the animals', 24) + b_(630, 500, 'above the dot have it.', 24) + b_(630, 560, 'bottom: long ago, top: today', 24)
b = b_(400, 46, 'Who is the lungfish more closely related to?', 30) + sc(lungfish(), 400, 200, 1.5) + b_(400, 320, 'lungfish') + sc(rohu(), 150, 420, 1.1) + b_(150, 520, 'rohu') + sc(cow(), 650, 410, 1.1) + b_(650, 520, 'cow') + arrow(330, 320, 230, 380) + arrow(470, 320, 560, 370) + qm(250, 330, 50) + qm(540, 320, 50)
out['expl.10'] = b
t = '#8a6234'
b = b_(400, 40, 'Which lines meet first?', 32) + path('M400,560 L400,500 M400,500 L120,200 M400,500 L720,200 M478,427 L300,200 M590,322 L490,200', 'none', 12, t)
b += sc(shark(), 120, 150, .7) + b_(110, 90, 'shark') + sc(rohu(), 300, 150, .7) + b_(300, 90, 'rohu') + sc(lungfish(), 490, 155, .72) + b_(490, 90, 'lungfish') + sc(cow(), 700, 140, .72) + b_(700, 72, 'cow')
b += dot(590, 322, 15, R) + dot(478, 427, 15, B) + b_(612, 340, 'these two', 24, INK, 'start') + b_(612, 368, 'meet here', 24, INK, 'start') + b_(504, 446, 'rohu meets them here,', 24, INK, 'start') + b_(504, 474, 'longer ago', 24, INK, 'start') + b_(140, 200 + 260, 'top: today', 24) + b_(140, 560, 'bottom: long ago', 24)
out['expl.10.0'] = b
b = b_(400, 46, 'Six big groups with no backbone', 32)
for k, (a, n, g_, c) in enumerate(((ant, 'ant', 'arthropod', 'jointed legs'), (snail, 'snail', 'mollusc', 'one muscular foot'), (worm, 'earthworm', 'annelid', 'body of rings'), (jelly, 'jellyfish', 'cnidarian', 'stinging tentacles'), (star, 'starfish', 'echinoderm', 'spiny skin, tube feet'), (sponge, 'sponge', 'sponge', 'body full of holes'))):
    x, y = 138 + (k % 3) * 262, 70 + (k // 3) * 262
    b += rect(x - 126, y, 252, 250, CARD, 14) + sc(a(), x, y + 84, .82) + b_(x, y + 178, n + (': ' + g_ if n != g_ else ''), 23) + b_(x, y + 216, c, 24, '#a8412e')
out['expl.11'] = b
b = b_(400, 50, 'One frog, from egg to grown-up', 32) + ''.join(circ(70 + (k % 3) * 34 + (k // 3 % 2) * 16, 210 + (k // 3) * 30, 20, '#e4f1ee') + dot(70 + (k % 3) * 34 + (k // 3 % 2) * 16, 210 + (k // 3) * 30, 7) for k in range(9)) + b_(110, 330, 'soft eggs')
b += sc(tadpole(), 325, 230, .75) + b_(290, 330, 'tadpole') + sc(tadpole(True), 505, 230, .9) + b_(480, 330, 'back legs grow') + path('M560,460 Q530,455 510,470', 'none', 10, '#6fb64a') + sc(frog(), 620, 440, .9) + col(600, 530, ['young frog, with', 'a little tail left']) + sc(frog(), 250, 440, 1.3) + b_(250, 540, 'grown frog')
b += arrow(192, 235, 240, 235) + arrow(368, 235, 400, 235) + arrow(560, 250, 620, 360) + arrow(490, 440, 370, 440)
out['expl.12'] = b
# ---------- intro, summary, flashcards
b = f'<rect width="800" height="600" fill="#fff6e0"/>' + sc(dolphin(), 400, 210, 1.5) + b_(400, 60, 'Who does the dolphin belong with?', 32) + rect(20, 320, 330, 250, SEA, 16) + sc(shark(), 185, 430, 1.1) + b_(185, 540, 'with the shark?') + rect(450, 320, 330, 250, '#fbe6d6', 16) + sc(cat(), 540, 440, .8) + sc(bat(), 692, 430, .65) + b_(615, 540, 'with the cat and the bat?')
out['hook'] = b
out['summary'] = f'<rect width="800" height="600" fill="#f7dcb8"/>' + b_(400, 80, 'Which two belong together?', 34) + rect(-10, 420, 820, 200, '#b9694a', 0) + sc(bat(), 150, 300, 1.25) + sc(crow(), 400, 352, 1.1) + sc(cat(), 660, 350, 1.2) + b_(150, 490, 'bat', 30, '#fff') + b_(400, 490, 'crow', 30, '#fff') + b_(640, 490, 'cat', 30, '#fff')
out['term.7'] = f'<rect width="800" height="600" fill="{SEA}"/>' + gillpic(380, 300, 2.7) + thin(515, 300, 620, 130) + b_(620, 110, 'red gills', 30) + b_(400, 530, 'The flap is lifted. Water flows out over the gills.', 27)
out['term.8'] = f'<rect width="800" height="600" fill="{SEA}"/>' + lungpic(390, 300, 2.6) + thin(430, 290, 330, 110) + b_(320, 92, 'two lungs', 30) + thin(494, 190, 570, 110) + b_(600, 92, 'blowhole', 30) + b_(400, 530, 'She comes up and breathes air.', 28)
out['term.9'] = rect(180, 50, 440, 130, CARD, 14) + col(400, 106, ['Does she have', 'feathers?'], 34, 42) + rect(50, 230, 330, 300, '#e6f2dc', 16) + rect(420, 230, 330, 300, '#f7ddd6', 16) + sc(crow(), 210, 360, 1.2) + b_(215, 500, 'yes: a bird', 28) + sc(bat(), 585, 370, 1.2) + b_(585, 500, 'no: not a bird', 28)
out['term.10'] = rect(60, 60, 400, 130, CARD, 14) + col(260, 116, ['Rule: animals that', 'fly are birds'], 32, 42) + sc(penguin(), 610, 300, 2) + col(250, 320, ['He has feathers,', 'so he is a bird.', "But he can't fly,", 'so the rule breaks.'], 28, 42)
out['term.12'] = f'<rect width="800" height="600" fill="{SEA}"/>' + sc(shark(), 400, 150, 1.45) + b_(400, 275, 'shark: a fish, with gills', 28) + sc(dolphin(), 400, 425, 1.45) + b_(400, 560, 'dolphin: a mammal, with lungs', 28)
out['term.14'] = b_(400, 60, 'Jointed legs, and a hard skeleton outside', 30) + sc(ant(), 150, 280, 1.3) + sc(spider(), 400, 280, 1.5) + sc(crab(), 650, 280, 1.3) + col(150, 420, ['ant', '6 legs'], 28, 36) + col(400, 420, ['spider', '8 legs'], 28, 36) + col(650, 420, ['crab', '10 legs, with', 'the two claws'], 28, 36)
b = path('M400,540 L400,430 M400,430 L90,170 M400,430 L710,170 M324,366 L250,170 M560,296 L400,170 M640,229 L560,170', 'none', 12, t)
b = path('M400,520 L400,460 M400,460 L90,170 M400,460 L710,170 M490,376 L250,170 M570,301 L410,170 M468,218 L530,170', 'none', 12, t)
for x, n, a in ((90, 'fish', rohu), (250, 'amphibians', frog), (400, 'reptiles', gecko), (545, 'birds', crow), (710, 'mammals', cow)): b += sc(a(), x, 120, .5) + b_(x, 62, n, 24)
out['term.17'] = b + sc(path('M-40,0 Q0,-20 50,-2 Q0,20 -40,0 L-66,-16 L-66,16 Z', '#f3b7c0') + dot(32, -4, 3), 400, 535, 1) + b_(590, 520, 'a small swimming', 24) + b_(590, 548, 'ancestor, long ago', 24)
# ---------- story
def net(): return ''.join(thin(x, 60, x + 50, 420, '#c9a25a', 3) for x in range(150, 690, 46)) + ''.join(path(f'M140,{y} Q400,{y-26} 720,{y}', 'none', 3, '#c9a25a') for y in range(100, 430, 46))
sea = f'<rect width="800" height="600" fill="#8fd0c0"/><rect width="800" height="50" fill="#fff6e0"/>' + thin(0, 50, 800, 50, '#2c7d8c', 5)
out['story.2'] = sea + rot(dugong(), 410, 250, 2.1, -14) + net() + ''.join(circ(x, 50, 13, R) for x in range(160, 720, 110)) + b_(400, 530, 'Her snout pushes up against the net.', 28)
out['story.3'] = f'<rect width="800" height="600" fill="#8fd0c0"/>' + path('M-10,140 Q260,90 470,150 Q600,190 620,300 Q630,400 560,420 Q500,440 440,410 Q250,500 -10,500 Z', '#a59482') + el(540, 196, 20, 11, INK, 25) + el(572, 216, 18, 10, INK, 30) + dot(390, 220, 14) + dot(394, 216, 4, '#fff') + path('M470,412 Q520,370 600,372', 'none', 5) + ''.join(thin(590 - k * 16, 388 + k * 3, 604 - k * 18, 440 + k * 2, INK, 3) for k in range(7)) + thin(566, 200, 640, 120) + b_(640, 104, 'two nostrils', 27) + thin(560, 436, 620, 500) + b_(640, 530, 'whiskers', 27) + b_(220, 330, 'no gills on her side', 27)
out['story.5'] = sea + rot(dugong(), 420, 220, 1.9, -8) + rot(dugong(), 330, 430, 1, -8) + b_(400, 560, 'The mother and her calf come up to breathe.', 28)
# ---------- things you need
def mat(title, items):
    s = b_(400, 50, title, 30) + rect(20, 80, 760, 490, '#ecd6ab', 16); n = len(items)
    for k, (d, l) in enumerate(items):
        c = n if n < 4 else 3; r = k // c; m = min(c, n - r * c); x = 400 + (k % c - (m - 1) / 2) * 245; y = (270 if n < 4 else 190 + r * 235)
        s += sc(d, x, y) + col(x, y + 90, l, 24, 28)
    return s
paper = rect(-45, -60, 90, 116, '#fff', 4) + ''.join(thin(-30, -36 + k * 22, 30, -36 + k * 22, '#b8cfe0', 3) for k in range(4))
def pencil(c=Y, dx=0): return rot(rect(-50, -8, 84, 16, c, 2) + poly([(34, -8), (56, 0), (34, 8)], '#f5dcb4'), dx, 0, 1, -40)
cards8 = ''.join(rect(-70 + (k % 4) * 36, -56 + (k // 4) * 56, 30, 48, (Y, '#9ad0c2', '#f3b7c0', '#b9c9ec')[k % 4], 4) for k in range(8))
glass = path('M-34,-56 L34,-56 L26,56 L-26,56 Z', '#fff') + path('M-31,-22 L31,-22 L26,54 L-26,54 Z', '#a9d8ee')
phone = rect(-28, -56, 56, 112, '#2b2f45', 10) + rect(-22, -44, 44, 86, '#dff0fa', 4) + circ(0, -4, 17, '#fff') + path('M0,-4 L0,-15 M0,-4 L8,0', 'none', 3)
out['flow.a2'] = mat('Feel your own arm: what you need', [(paper, ['paper']), (pencil(R, -34) + pencil(B) + pencil(G, 34), ['red, blue and', 'green pencils'])])
out['flow.a3'] = mat('No Backbone: what you need', [(cards8, ['8 animal cards,', 'numbers 17 to 24']), (paper, ['paper']), (pencil(), ['pencil'])])
cube = poly([(-26, -14), (0, -28), (26, -14), (0, 0)], '#fff') + poly([(-26, -14), (0, 0), (0, 30), (-26, 16)], '#f1ede2') + poly([(26, -14), (0, 0), (0, 30), (26, 16)], '#e2dccb')
rpin = rot(rect(-50, -12, 100, 24, '#c98f52', 10) + rect(-72, -6, 20, 12, '#a86f36', 5) + rect(52, -6, 20, 12, '#a86f36', 5), 0, 0, 1, -25)
out['flow.e3'] = mat('Lump or Powder: what you need', [(sc(glass, -50, 0, .8) + sc(glass, 8, 0, .8) + sc(glass, 66, 0, .8), ['3 glasses of', 'warm water']), (sc(cube, -56, 0) + cube + sc(cube, 56, 0), ['3 lumps of', 'sugar']), (rect(-56, -44, 112, 88, '#7fb6dc', 6) + ''.join(thin(-36 + k * 24, -42, -36 + k * 24, 42, '#fff', 3) for k in range(4)), ['a clean cloth']), (rpin, ['rolling pin']), (phone, ['phone timer'])])
# ---------- Rule Test
RULES = ['Live in water = fish', 'Fly = birds', 'Born live = mammals', 'Scales = reptiles', 'Hair and milk = mammals']
def table(sumup=False):
    X = [30, 385, 515, 645, 775]; s = rect(X[0], 90, 745, 420, CARD, 8) + rect(X[0], 90, 745, 78, '#f9e6ae', 8) + b_(200, 138, 'Rule') + col(450, 124, ['left', 'out'], 24, 28) + col(580, 124, ['let in'], 24) + col(710, 124, ['total'], 24)
    s += ''.join(thin(x, 90, x, 510) for x in X[1:-1]) + ''.join(thin(30, 168 + k * 68, 775, 168 + k * 68) for k in range(1, 5))
    return s + ''.join(b_(48, 212 + k * 68, f'{k+1}. {r}', 25, INK, 'start') for k, r in enumerate(RULES))
out['setup.e1.0'] = b_(400, 52, 'Write the five rules down the side', 30) + table() + b_(400, 560, 'Leave the other boxes empty for now.', 26)
out['setup.e1.7'] = b_(400, 52, 'Add across each row', 30) + table() + b_(450, 560, 'left out') + b_(516, 560, '+', 32, R) + b_(580, 560, 'let in') + b_(646, 560, '=', 32, R) + b_(710, 560, 'total')
NM = ['bat', 'dolphin', 'platypus', 'penguin', 'ostrich', 'crow', 'viper', 'turtle', 'gecko', 'crocodile', 'bullfrog', 'caecilian', 'rohu', 'whale shark', 'seahorse', 'perch']
b = f'<rect width="800" height="600" fill="#e6cfa0"/>'
for k, n in enumerate(NM):
    x, y = 24 + (k % 4) * 124, 30 + (k // 4) * 138
    b += rect(x, y, 114, 124, CARD, 8) + col(x + 57, y + 34, n.split(' '), 23, 25) + ''.join(thin(x + 16, y + 78 + j * 14, x + 98, y + 78 + j * 14, '#b8b4a6', 4) for j in range(3))
out['setup.e1.1'] = b + rect(540, 30, 236, 256, '#fff', 4) + b_(658, 76, 'Passes', 30) + rect(540, 306, 236, 256, '#fff', 4) + b_(658, 352, 'Does not pass', 28)
LN = ['Moves', 'Home', 'Cover', 'Breathes with', 'Young']
def one(marks, ask):
    s = f'<rect width="800" height="600" fill="#e6cfa0"/>' + rect(40, 40, 400, 520, CARD, 16) + b_(240, 94, 'An animal card', 28) + thin(60, 116, 420, 116)
    for k, n in enumerate(LN):
        y = 140 + k * 82
        s += (rect(56, y, 368, 68, '#ffe9a0', 10) if n in marks else '') + b_(74, y + 44, n + ':', 26, INK, 'start') + thin(270 if n == 'Breathes with' else 180, y + 48, 404, y + 48, '#b8b4a6', 5)
    return s + col(620, 110, ask, 28, 38) + rect(480, 300, 290, 110, '#fff', 4) + b_(625, 364, 'yes: Passes', 28) + rect(480, 440, 290, 110, '#fff', 4) + b_(625, 504, 'no: Does not pass', 28)
out['setup.e1.2'] = one(['Home'], ['Rule 1', 'Does the Home line', 'say water, river,', 'stream, pond or sea?'])
out['setup.e1.3'] = one(['Moves'], ['Rule 2', 'Does the Moves', 'line say flies?'])
out['setup.e1.4'] = one(['Young'], ['Rule 3', 'Does the Young line', 'say born live?'])
out['setup.e1.5'] = one(['Cover'], ['Rule 4', 'Does the Cover line', 'say scales?'])
out['setup.e1.6'] = one(['Cover', 'Young'], ['Rule 5', 'Hair or fur in Cover,', 'and milk in Young?', 'She needs both.'])
out['setup.e1.8'] = b_(400, 56, 'Four new rules to test', 32) + ''.join(rect(60, 90 + k * 118, 680, 98, CARD, 10) + col(400, 130 + k * 118, r, 27, 34) for k, r in enumerate((['1. Animals with a backbone', 'who breathe with gills are fish.'], ['2. Animals with feathers', 'are birds.'], ['3. Animals who feed their babies', 'milk are mammals.'], ['4. Animals with dry scales', 'and lungs are reptiles.'])))
# ---------- other steps
def grid(x, y, cols, rows, w=170, h=90, first=230):
    X = [x, x + first] + [x + first + w * (k + 1) for k in range(len(cols) - 1)]; H = h * (len(rows) + 1); Wd = first + w * (len(cols) - 1)
    return rect(x, y, Wd, H, CARD, 6) + rect(x, y, Wd, h, '#f9e6ae', 6) + ''.join(thin(a, y, a, y + H) for a in X[1:-1]) + ''.join(thin(x, y + h * (k + 1), x + Wd, y + h * (k + 1)) for k in range(len(rows))) + b_(x + first / 2, y + h / 2 + 9, cols[0]) + ''.join(b_(X[k] + w / 2, y + h / 2 + 9, c) for k, c in enumerate(cols) if k) + ''.join(b_(x + first / 2, y + h * (k + 1) + h / 2 + 9, r) for k, r in enumerate(rows))
out['setup.e2.0'] = b_(400, 70, 'How many seconds can you hold your breath?', 30) + rect(60, 110, 680, 80, CARD, 10) + b_(90, 160, 'My guess: ________   because ________', 27, INK, 'start') + grid(60, 240, ['', 'try 1', 'try 2'], ['after resting', 'after star jumps'], 220, 90, 240)
b = f'<rect width="800" height="600" fill="{SEA}"/><rect width="800" height="150" fill="#fff6e0"/>' + thin(0, 150, 800, 150, B, 5) + rect(-10, 150, 215, 460, '#dcc08c', 0) + b_(400, 50, 'Who has to come up for air?', 32) + child(100, 250, 1) + b_(100, 400, 'you, on land') + sc(dolphin(), 300, 280, .8) + col(300, 372, ['river', 'dolphin']) + sc(penguin_swim(), 500, 280, .75) + b_(500, 376, 'penguin') + sc(rohu(), 690, 280, .8) + b_(690, 376, 'rohu') + ''.join(qm(x, 130, 50) for x in (100, 300, 500, 690)) + b_(500, 520, 'Never hold your breath in water.', 27)
out['setup.e2.4'] = b
out['setup.e3.0'] = f'<rect width="800" height="600" fill="#ecd6ab"/>' + b_(400, 70, 'Three lumps of the same size', 32) + ''.join(sc(cube, x, 260, 2) + b_(x, 400, n, 28) for x, n in ((150, 'keep whole'), (400, 'break'), (650, 'crush'))) + b_(400, 520, 'Which will disappear in the water first?', 28)
def trio(): return ''.join(sc(glass, x, 230, 2) for x in (150, 400, 650))
out['setup.e3.1'] = f'<rect width="800" height="600" fill="#ecd6ab"/>' + b_(400, 60, 'The same amount of warm water in each', 30) + trio() + sc(cube, 150, 450, 1.3) + ''.join(sc(cube, 340 + (k % 3) * 58, 430 + (k // 3) * 44, .6) for k in range(6)) + path('M570,484 Q650,390 730,484 Z', '#fff') + b_(150, 550, 'whole', 28) + b_(400, 550, '6 pieces', 28) + b_(650, 550, 'powder', 28)
out['setup.e3.4'] = ''.join(rect(60, 40 + k * 180, 680, 156, CARD, 12) + b_(90, 86 + k * 180, n, 28, INK, 'start') + thin(90, 128 + k * 180, 700, 128 + k * 180, '#b8cfe0', 3) + thin(90, 168 + k * 180, 700, 168 + k * 180, '#b8cfe0', 3) for k, n in enumerate(('What I think now:', 'What I saw:', 'Why I think it happened:')))
b = grid(40, 120, ['', 'bat', 'crow', 'cat'], ['moves', 'cover', 'babies'], 150, 95, 150)
out['setup.a1.3'] = b_(400, 60, "Which row shows the bat's relatives?", 32) + b + ''.join(qm(710, 282 + k * 95, 60) for k in range(3))
out['setup.a1.2'] = b_(400, 50, 'Which two are the same in each row?', 32) + ''.join(rect(95 + k * 215, 80, 180, 170, CARD, 12) + sc(a(), 185 + k * 215, 150, .66) + b_(185 + k * 215, 236, n, 28) for k, (n, a) in enumerate((('bat', bat), ('crow', crow), ('cat', cat)))) + rect(95, 275, 610, 305, CARD, 10) + ''.join(b_(130, 340 + k * 96, n, 30, INK, 'start') + circ(430, 330 + k * 96, 42, '#fff') + circ(560, 330 + k * 96, 42, '#fff') + b_(495, 342 + k * 96, '+', 34) for k, n in enumerate(('moves', 'cover', 'babies')))
out['setup.a2.3'] = rect(60, 50, 500, 500, '#fff', 6) + thin(310, 60, 310, 540, '#d8d2c2') + b_(185, 100, 'my arm', 28) + b_(435, 100, "bat's wing", 28) + ''.join(rot(pencil(c), 606, 150 + k * 160, .9, 0) + col(658, 142 + k * 160, n, 23, 28, INK, 'start') for k, (c, n) in enumerate(((R, ['above', 'the elbow']), (B, ['below', 'the elbow']), (G, ['wrist, hand', 'and fingers']))))
def back(x, y, a=0): return rot(rect(-50, -66, 100, 132, '#3aaa9c', 10) + b_(0, 14, '?', 44, '#fff'), x, y, 1, a)
out['setup.a3.2'] = f'<rect width="800" height="600" fill="#e6cfa0"/>' + b_(400, 60, 'Turn the cards over and check', 32) + rect(90, 150, 200, 260, CARD, 12) + b_(190, 200, 'front', 28) + ''.join(thin(116, 240 + k * 34, 264, 240 + k * 34, '#b8b4a6', 5) for k in range(5)) + path('M320,240 Q400,170 480,240', 'none', 7, R) + poly([(470, 222), (500, 252), (462, 254)], R) + rect(510, 150, 200, 260, CARD, 12) + b_(610, 200, 'back', 28) + col(610, 270, ['the group', 'and why'], 27, 36) + b_(400, 500, 'How many piles did you make?', 30) + b_(400, 550, 'Are they all one family?', 30)
def trunk(x=300):
    s = rect(x - 17, 70, 34, 500, '#a8763f', 8)
    for k, n in enumerate(('hair and milk', 'sealed egg', 'four limbs', 'backbone')):
        y = 130 + k * 120
        s += path(f'M{x-10},{y} L{x-130},{y-34} M{x+10},{y} L{x+130},{y-34}', 'none', 13, '#a8763f') + rect(x - 100, y - 6, 200, 44, '#fbe9b0', 8) + b_(x, y + 25, n, 25)
    return s
out['setup.a5.0'] = rect(20, 20, 560, 560, '#fff', 6) + trunk() + arrow(660, 520, 660, 120) + col(690, 250, ['start', 'at the', 'bottom'], 25, 34, INK, 'start')
out['setup.a5.1'] = rect(20, 20, 560, 560, '#fff', 6) + trunk() + ''.join(rect(610, 24 + k * 70, 170, 56, CARD, 6) + b_(695, 61 + k * 70, n, 26) for k, n in enumerate(('rohu', 'shark', 'frog', 'gecko', 'crocodile', 'crow', 'cat', 'you')))
out['setup.a5.2'] = b_(400, 54, 'The crocodile is closer to the crow', 30) + b_(400, 92, 'than to the gecko.', 30) + sc(croc(), 160, 200, .95) + b_(160, 275, 'crocodile') + sc(crow(), 410, 195, .95) + b_(410, 285, 'crow') + sc(gecko(), 650, 200, .95) + b_(650, 275, 'gecko') + qm(400, 410, 90) + path('M400,560 L400,440', 'none', 16, '#a8763f') + rect(300, 500, 200, 48, '#fbe9b0', 8) + b_(400, 533, 'sealed egg', 26) + b_(160, 420, 'How will you draw', 25) + b_(160, 452, 'the twigs?', 25)
out['setup.c1.2'] = b_(400, 60, 'Could some other animal break your rule?', 30) + rect(60, 110, 680, 110, CARD, 10) + b_(90, 175, 'My rule: _________________________', 30, INK, 'start') + rect(290, 270, 220, 270, CARD, 14) + qm(400, 440, 140) + b_(400, 512, 'not in the pack', 26)
out['setup.c2.2'] = b_(400, 60, 'Swap your lists', 32) + child(110, 290, 1.3) + child(690, 290, 1.3, '#d9622b') + rect(210, 190, 150, 200, CARD, 8) + b_(285, 230, 'my aliens', 25) + rect(440, 190, 150, 200, CARD, 8) + b_(515, 230, 'my aliens', 25) + ''.join(thin(232 + o, 262 + k * 28, 338 + o, 262 + k * 28, '#b8b4a6', 4) for o in (0, 230) for k in range(4)) + arrow(285, 430, 515, 430) + arrow(515, 470, 285, 470) + b_(400, 560, 'Can you find an alien who breaks a rule?', 28)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], f'{k}.svg'), 'w').write(wrap(v))
