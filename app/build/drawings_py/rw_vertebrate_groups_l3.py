"""Drawings for sci.animals.vertebrate-groups.L3: python3 rw_vertebrate_groups_l3.py <out dir>   writes <key>.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, INK
from l45_h4 import rect, path, thin, dashed, sun, clock, drop
from l5_two_strands import big, TEAL
OUT = {}
CREAM, SKY, NIGHT, TABLE, RED, BLUE, GREEN, YEL, GREY, WATER, SAND, WALL = '#fff6e0', '#d7ecf7', '#c9d3ea', '#f0c98d', '#d8432f', '#2f7fb5', '#7ab648', '#f6c744', '#c9ced8', '#9fd3ee', '#ecd6a2', '#dba27c'
SKIN, HAIR = '#b9794f', '#2a2130'
def bg(c): return f'<rect width="800" height="600" fill="{c}"/>'
def put(k, b, c=CREAM): OUT[k] = wrap(bg(c) + b)
def box(x, y, w, h, f, r=14): return rect(x, y, w, h, f, r)
def arr(x1, y1, x2, y2, col=RED, w=7):
    a = math.atan2(y2 - y1, x2 - x1); h = w * 2.6; bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    p = [(x2, y2)] + [(bx + s * h * .62 * math.sin(a), by - s * h * .62 * math.cos(a)) for s in (1, -1)]
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}"/>'
def wave(x, y, h=60, col=RED, w=6):  # a wavy heat line going up
    return f'<path d="M{x},{y} q-14,{-h/4} 0,{-h/2} q14,{-h/4} 0,{-h/2}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def beads(pts, r=7): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' for x, y in pts)
def eye(x, y, r=6): return f'<circle cx="{x}" cy="{y}" r="{r+4}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' + dot(x + 1, y, r * .7)
# animals, all facing right, about 200 wide, feet or belly near y=60
def fish(f='#8fb0c9'):
    return poly([(-70, 0), (-118, -42), (-106, 0), (-118, 42)], '#6e93b0') + path('M-10,-44 L20,-78 L48,-40Z', '#6e93b0') + path('M0,42 L-14,70 L30,42Z', '#6e93b0') + path('M-82,0 Q-20,-72 60,-34 Q92,-16 100,0 Q92,20 60,34 Q-20,72 -82,0Z', f) + ''.join(path(f'M{x},{y} q12,9 0,18', w=2.5) for x, y in ((-44, -10), (-20, -26), (-20, 2), (6, -32), (6, -6), (6, 18))) + path('M50,-32 Q34,0 50,32', w=4) + eye(74, -10) + path('M100,2 L86,8', w=3)
def frog(f='#7ab648'):
    return path('M-70,52 Q-96,8 -40,0 Q-10,10 -14,52Z', '#659c3a') + path('M-62,48 Q-60,-20 20,-44 Q84,-58 96,-18 Q96,10 60,16 Q50,50 10,54Z', f) + path('M-84,58 L-10,58 Q-4,48 -20,46 L-56,44', '#659c3a') + path('M44,14 L52,58 L82,58', w=9) + path('M44,14 L52,58 L82,58', w=4, col='#659c3a') + circ(58, -48, 15, f) + dot(60, -48, 8) + path('M94,-10 Q72,0 56,-6', w=3)
def lizard(f='#b08a58', spots=True):
    return path('M-58,8 Q-120,18 -168,-14 Q-120,44 -50,30Z', f) + ''.join(path(d, w=11) + path(d, w=5, col=f) for d in ('M-36,26 L-58,48 L-40,58', 'M44,26 L66,46 L86,54', 'M-16,28 L-22,54 L-2,58', 'M30,28 L28,54 L48,58')) + path('M-64,18 Q-50,-14 10,-14 Q46,-14 62,-22 Q96,-34 122,-8 Q116,12 80,14 Q50,32 0,34 Q-50,34 -64,18Z', f) + (''.join(dot(x, 4, 5, '#7c5c34') for x in (-34, -10, 14, 38)) + path('M-30,-12 l8,-11 l8,10 l8,-12 l8,11 l8,-12 l8,11 l8,-12 l8,10 l8,-12 l8,8', w=3) if spots else '') + eye(92, -14, 5)
def bird(f='#8d97a6', neck='#5f8f86', beak='#4a4a55', puff=0):
    b = path('M-60,4 L-128,22 L-122,44 L-50,30Z', f) + ''.join(path(f'M{x},48 L{x},76 L{x+16},76 M{x},76 L{x-10},76', w=4, col='#c8553d') for x in (-8, 14))
    if puff: b += ''.join(circ(-4 + 76 * math.cos(a), 6 + 52 * math.sin(a), 15, f) for a in [k * math.pi / 8 for k in range(16)])
    return b + el(-4, 6, 76 if puff else 70, 52 if puff else 44, f, -8) + poly([(88, -42), (112, -34), (88, -28)], beak) + circ(64, -38, 27, neck) + path('M-62,0 Q-10,-28 34,8 Q-8,38 -62,0Z', '#b9c1cc' if f == '#8d97a6' else '#3b3f4a' if f == '#575c68' else '#8a5a35') + eye(72, -44, 4.5)
def dog(f='#c98f55', pant=False):
    legs = ''.join(rect(x, 14, 17, 62, f, 6) for x in (-64, -40, 28, 52))
    return path('M-70,-22 Q-112,-50 -96,-76', w=14) + path('M-70,-22 Q-112,-50 -96,-76', w=7, col=f) + legs + el(-4, -4, 78, 34, f) + path('M52,-14 L70,-66 L104,-60 Q112,-52 140,-46 Q148,-34 138,-28 L102,-22 L84,10Z', f) + path('M74,-64 Q52,-66 54,-28 Q72,-26 82,-52Z', '#8a5a35') + dot(140, -42, 7) + dot(104, -48, 5) + (path('M116,-26 Q112,10 126,10 Q138,8 132,-28Z', '#ef8fa0') if pant else path('M138,-30 Q124,-24 114,-30', w=3))
def cow(f='#f7f1e6', patch='#a4683a', horns=False, udder=False, s=1):
    b = path('M-92,-30 Q-116,0 -104,40', w=5) + dot(-104, 44, 7) + ''.join(rect(x, 26, 20, 64, f, 5) for x in (-84, -56, 40, 66))
    if udder: b += path('M-44,34 Q-26,66 -6,34Z', '#f4b0b6') + thin(-32, 50, -32, 60) + thin(-20, 50, -20, 60)
    b += rect(-96, -42, 190, 80, f, 34)
    if patch: b += el(-46, -14, 24, 16, patch) + el(24, 4, 28, 16, patch)
    b += path('M78,-36 L96,-62 Q128,-74 142,-52 L156,-22 Q152,-4 130,-8 L96,0Z', f) + el(150, -16, 13, 12, '#eab2a8') + el(88, -62, 20, 9, f, -20) + dot(122, -44, 5)
    return b + (path('M104,-66 Q70,-98 92,-116 Q92,-92 116,-68Z', '#5b5560') if horns else '')
def elephant(f='#a3a3b3'):
    return ''.join(rect(x, 20, 34, 72, f, 8) for x in (-96, -56, 20, 60)) + path('M-112,20 Q-122,-78 -10,-82 Q70,-84 100,-40 L100,36 Q0,62 -106,44Z', f) + path('M84,-64 Q150,-86 164,-22 Q170,40 156,82 L138,82 Q146,30 126,8 Q92,10 84,-10Z', f) + path('M58,-66 Q106,-86 112,-34 Q106,22 72,24 Q36,-4 58,-66Z', '#bdbdca') + dot(136, -40, 5) + path('M132,2 Q150,14 168,2', w=8, col='#fff8e8') + path('M-112,-10 Q-130,10 -124,36', w=4)
def mouse(f='#a8a0a0'):
    return path('M-50,24 Q-100,36 -124,4', w=4) + path('M-54,30 Q-56,-26 6,-24 Q44,-24 74,18 Q70,32 40,32Z', f) + circ(26, -24, 15, '#efb6bd') + dot(48, 4, 4) + dot(74, 18, 5) + ''.join(thin(x, 32, x, 42, w=5) for x in (-30, -12, 22, 40))
def snake(f='#8a7f3f'): return f'<path d="M-96,26 Q-70,-22 -40,10 T20,10 T76,-10" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M-96,26 Q-70,-22 -40,10 T20,10 T76,-10" fill="none" stroke="{f}" stroke-width="22" stroke-linecap="round"/>' + dot(80, -14, 4)
def turtle(f='#7f9a63'): return ''.join(el(x, 34, 24, 10, f, r) for x, r in ((-46, -20), (46, 20))) + el(92, 0, 24, 17, f) + path('M-76,26 Q-66,-46 6,-46 Q70,-40 78,26Z', '#8a7448') + ''.join(path(p, w=3) for p in ('M-40,26 L-26,-38', 'M2,26 L2,-46', 'M44,26 L32,-38', 'M-62,0 L68,0')) + dot(100, -5, 4)
def croc(f='#8b8a5a'): return path('M-160,24 Q-90,-22 20,-20 L70,-26 L164,2 L164,16 L70,24 Q-60,44 -160,24Z', f) + ''.join(poly([(x, -14), (x + 9, -28), (x + 18, -15)], f) for x in range(-84, 40, 20)) + ''.join(path(f'M{x},28 l-8,24 l22,0', w=8, col=f) for x in (-50, 36)) + dot(72, -16, 5) + path('M164,10 L84,12', w=3)
def penguin(): return el(0, 0, 34, 62, '#2f3340') + el(4, 10, 24, 48, '#fff') + circ(4, -62, 22, '#2f3340') + poly([(22, -66), (44, -60), (22, -56)], YEL) + dot(12, -66, 4, '#fff') + el(-10, 64, 16, 7, YEL) + el(20, 64, 16, 7, YEL) + el(5, 52, 13, 10, '#f7f1e0')
def jelly(x, y, r=17): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff1fa" stroke="{BLUE}" stroke-width="3"/>' + dot(x, y, r * .34)
def clump(cx, cy, s=1, n=9):
    P = [(0, 0), (-32, 2), (32, 2), (-16, -26), (16, -26), (-48, 26), (-16, 28), (16, 28), (48, 26), (0, -52)]
    return ''.join(jelly(cx + x * s, cy + y * s, 17 * s) for x, y in P[:n])
# things
def thermo(x, y, h=200, frac=.6, col=RED):
    top = y - h; lv = y - 14 - (h - 30) * frac
    return rect(x - 11, top, 22, h, '#fff', 11) + f'<line x1="{x}" y1="{y}" x2="{x}" y2="{lv}" stroke="{col}" stroke-width="9"/>' + circ(x, y + 6, 19, col) + ''.join(thin(x + 3, top + 24 + k * (h - 60) / 5, x + 10, top + 24 + k * (h - 60) / 5, w=2) for k in range(6))
def digital(x, y, s='?', rot=0): return g(rect(-70, -17, 120, 34, '#eef3fa', 12) + rect(-46, -11, 62, 22, '#cfe3c6', 3) + big(-15, 8, s, 20) + rect(50, -7, 40, 14, GREY, 6), x, y, 1, rot)
def bottle(x, y, w=100, h=190, coat=None, lid=True):
    b = rect(x - w * .2, y - h - 20, w * .4, 34, '#e9f2f7', 4) + rect(x - w / 2, y - h, w, h, '#f6bd8e', 20)
    if lid: b += rect(x - w * .25, y - h - 40, w * .5, 26, RED, 5)
    if coat: b += rect(x - w / 2 - 7, y - h * .72, w + 14, h * .72 + 6, '#e6c98f' if coat == 'dry' else '#7f93b8', 14) + ''.join(thin(x - w / 2 + 6 + k * (w - 12) / 5, y - h * .66, x - w / 2 + 6 + k * (w - 12) / 5, y - 6, '#a98c52' if coat == 'dry' else '#53658c', 3) for k in range(6)) + rect(x - w / 2 - 10, y - h * .76, w + 20, 18, '#c96f4a' if coat == 'dry' else '#3f5484', 8)
    if coat == 'wet': b += ''.join(drop(x + k, y - 30 + j, .5) for k, j in ((-30, -30), (4, -60), (30, -10), (-8, 0)))
    return b
def tumbler(x, y, w=110, h=140): return path(f'M{x-w/2},{y-h} L{x-w/2+12},{y} L{x+w/2-12},{y} L{x+w/2},{y-h}Z', GREY) + el(x, y - h, w / 2, 13, WATER)
def spoon(x, y, rot=0, s=1): return g(rect(20, -6, 150, 12, GREY, 6) + el(0, 0, 36, 24, GREY) + el(-2, -2, 24, 14, '#e4e8ef'), x, y, s, rot)
def fist(x, y, s=1): return g(rect(-150, -24, 110, 48, '#f28c28', 8) + rect(-52, -40, 92, 78, SKIN, 22) + ''.join(rect(18, -38 + k * 19, 34, 19, SKIN, 9) for k in range(4)), x, y, s)
def child(x, y, s=1, shirt='#4f9f93', hair='long', arms=''):
    h = path('M-46,-8 Q-52,-64 0,-64 Q52,-64 46,-8 L46,44 L-46,44Z', HAIR) if hair == 'long' else ''
    cap = path('M-43,-6 Q-46,-58 0,-58 Q46,-58 43,-6 Q24,-32 0,-32 Q-24,-32 -43,-6Z', HAIR)
    return g(h + rect(-12, 30, 24, 26, SKIN, 4) + rect(-54, 50, 108, 130, shirt, 30) + el(0, 0, 41, 45, SKIN) + cap + dot(-15, 2, 5) + dot(15, 2, 5) + path('M-13,19 Q0,30 13,19', w=3.5) + arms, x, y, s)
def arm(d, shirt='#4f9f93'): return path(d, w=34) + path(d, w=27, col=shirt)
def hand(x, y): return circ(x, y, 17, SKIN)
def wall(y, x0=0, x1=800):
    b = rect(x0 - 6, y, x1 - x0 + 12, 640 - y, WALL, 2)
    for r, yy in enumerate(range(y + 50, 620, 50)): b += thin(x0, yy, x1, yy, '#a8714d', 3)
    for r, yy in enumerate(range(y, 600, 50)):
        for x in range(x0 + 60 + (r % 2) * 55, x1, 110): b += thin(x, yy + 3, x, yy + 48, '#a8714d', 3)
    return b
def table(y=440, f=TABLE): return rect(-10, y, 820, 200, f, 0)
def grid(x, y, cw, rh, rows, f='#fffdf5'):
    b, yy = '', y
    for r in range(rows):
        xx = x
        for w in cw: b += rect(xx, yy, w, rh, f, 0); xx += w
        yy += rh
    return b
def qm(x, y, s=60, col=TEAL): return big(x, y, '?', s, col)
def bowl(x, y, w=170): return path(f'M{x-w/2},{y} Q{x-w*.36},{y+w*.42} {x},{y+w*.42} Q{x+w*.36},{y+w*.42} {x+w/2},{y}Z', GREY) + el(x, y, w / 2, 16, '#e9edf3')
def heap(x, y, w, h): return path(f'M{x - w / 2},{y} C{x - w * .36},{y - h * .5} {x - w * .16},{y - h} {x},{y - h} C{x + w * .16},{y - h} {x + w * .36},{y - h * .5} {x + w / 2},{y}Z', '#b98552')
O2 = lambda x, y: f'<circle cx="{x}" cy="{y}" r="8" fill="{BLUE}"/>'
GRP = [('Fish', lambda: fish(), SKY, .78), ('Amphibians', lambda: frog(), '#dff0d3', .85), ('Reptiles', lambda: lizard(), '#f6e6c2', .7), ('Birds', lambda: bird(), '#e4ecf6', .78), ('Mammals', lambda: dog(), '#f8e0d4', .72)]

def cards():
    # hook, and the answer picture
    put('hook', sun(690, 90, 46) + wall(360) + g(lizard(), 250, 300, 1.05) + g(bird(), 560, 286, 1), SKY)
    two = box(20, 20, 370, 560, '#e4ecf6') + box(410, 20, 370, 560, '#fdeebd') + big(205, 70, 'Pigeon', 34) + big(595, 70, 'Lizard', 34)
    two += g(bird(), 210, 290, 1.25) + ''.join(wave(x, 320, 44) for x in (180, 205, 230)) + ''.join(el(x, y, 10, 6, '#d9a441', 20) for x, y in ((330, 400), (350, 412), (316, 414), (336, 424), (304, 400), (358, 396))) + arr(330, 385, 300, 285) + big(205, 480, 'eats food (grain),', 27) + big(205, 516, 'heat is made inside', 27, RED)
    two += sun(690, 150, 40) + arr(655, 190, 615, 270) + arr(690, 212, 650, 290) + rect(440, 380, 310, 40, WALL, 4) + g(lizard(), 590, 330, .9) + big(595, 480, 'heat comes from', 27) + big(595, 516, 'outside, from the sun', 27, RED)
    put('expl.4', two)
    # 0 five groups
    b = ''
    for i, (n, a, f, s) in enumerate(GRP):
        x, y = ((140, 160), (400, 160), (660, 160), (270, 440), (530, 440))[i]
        b += box(x - 122, y - 120, 244, 250, f) + g(a(), x + (14 if i == 2 else 0 if i != 4 else -12), y - 10, s) + big(x, y + 108, n, 31)
    put('expl.0', b)
    b = path('M300,600 L300,330 Q300,250 360,236 L440,236 Q500,250 500,330 L500,600Z', '#a9d5cb') + rect(374, 180, 52, 70, SKIN, 6) + el(400, 120, 74, 80, HAIR) + path('M300,330 Q250,420 262,560', w=40) + path('M300,330 Q250,420 262,560', w=33, col='#a9d5cb') + path('M500,330 Q550,420 538,560', w=40) + path('M500,330 Q550,420 538,560', w=33, col='#a9d5cb')
    for k in range(17): b += f'<rect x="{386+2*math.sin(k/3):.0f}" y="{196+k*22}" width="28" height="17" rx="6" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += big(130, 330, 'Backbone:', 30) + big(130, 368, 'a chain of', 27) + big(130, 402, 'small bones', 27) + arr(212, 345, 372, 345, INK, 5) + big(660, 200, 'starts under', 27) + big(660, 234, 'the head', 27) + arr(580, 210, 428, 210, INK, 5) + big(670, 520, 'goes down to', 27) + big(670, 554, 'the buttocks', 27) + arr(578, 530, 428, 550, INK, 5)
    put('expl.0.0', b)
    def sk(i, x, y):
        r = 92; c = f'<clipPath id="k{i}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>'; b = ''
        if i == 0: b = bg('#8fb0c9') + ''.join(path(f'M{x-120+c2*44+(r2%2)*22},{y-110+r2*32} a22,26 0 0 0 44,0', '#a9c6da', 3) for r2 in range(8) for c2 in range(6))
        if i == 1: b = bg('#7ab648') + ''.join(f'<ellipse cx="{x+a}" cy="{y+c2}" rx="{q}" ry="{q*.7}" fill="#568a30"/>' for a, c2, q in ((-50, -30, 20), (20, -50, 14), (40, 10, 24), (-20, 40, 18), (-66, 30, 10))) + ''.join(f'<ellipse cx="{x+a}" cy="{y+c2}" rx="16" ry="6" fill="#fff" opacity=".75"/>' for a, c2 in ((-20, -10), (50, -36), (10, 66), (-60, 4)))
        if i == 2: b = bg('#9a7643') + ''.join(poly([(x - 120 + c2 * 36 + (r2 % 2) * 18, y - 110 + r2 * 24), (x - 102 + c2 * 36 + (r2 % 2) * 18, y - 128 + r2 * 24), (x - 84 + c2 * 36 + (r2 % 2) * 18, y - 110 + r2 * 24), (x - 102 + c2 * 36 + (r2 % 2) * 18, y - 86 + r2 * 24)], '#c29b60') for r2 in range(10) for c2 in range(7))
        if i == 3: b = bg('#8d97a6') + ''.join(path(f'M{x-130+c2*62+(r2%2)*31},{y-120+r2*50} q31,90 62,0', '#b9c1cc', 3) + thin(x - 99 + c2 * 62 + (r2 % 2) * 31, y - 120 + r2 * 50, x - 99 + c2 * 62 + (r2 % 2) * 31, y - 80 + r2 * 50, w=2) for r2 in range(5) for c2 in range(5))
        if i == 4: b = bg('#c98f55') + ''.join(f'<path d="M{x-110+(k*37)%220},{y-110+(k*53)%220} q8,16 2,34" fill="none" stroke="{"#8a5a35" if k%2 else "#e7b982"}" stroke-width="4"/>' for k in range(90))
        return c + f'<g clip-path="url(#k{i})">{b}</g><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="5"/>'
    b = ''
    for i, (x, y, n, t) in enumerate(((140, 130, 'Fish', 'scales'), (400, 130, 'Amphibians', 'soft, damp skin'), (660, 130, 'Reptiles', 'dry scales'), (270, 410, 'Birds', 'feathers'), (530, 410, 'Mammals', 'hair or fur'))): b += sk(i, x, y) + big(x, y + 126, n, 28) + big(x, y + 156, t, 25, TEAL)
    put('expl.0.1', b)
    # 1 fish gills
    b = g(fish(), 400, 290, 2.7) + path('M540,206 Q498,290 540,374 Q556,290 540,206Z', '#e24b4b') + ''.join(path(f'M{516-abs(k)*-4},{290+k*22} l26,0', w=3) for k in range(-3, 4))
    b += arr(780, 296, 682, 296, BLUE, 10) + arr(520, 360, 420, 480, BLUE, 10) + big(694, 440, 'water goes in', 27) + big(694, 472, 'at the mouth', 27) + big(560, 130, 'red gills', 30, RED) + thin(556, 142, 540, 220, INK, 4) + big(300, 530, 'water goes out under the flap', 28)
    put('expl.1', b, '#e2f2fa')
    b = f'<rect width="800" height="270" fill="#cfe9f6"/>' + rect(-10, 270, 820, 26, '#f3a3a3', 0) + rect(-10, 296, 820, 180, '#d8432f', 0) + big(400, 56, 'water flowing past the gill', 30) + arr(60, 90, 300, 90, BLUE, 9) + ''.join(O2(x, y) for x, y in ((90, 140), (170, 190), (250, 140), (340, 200), (430, 130), (520, 180), (600, 120), (700, 190), (400, 90), (560, 226)))
    b += ''.join(O2(x, 380 + (x % 3) * 20) for x in (200, 330, 560, 690)) + ''.join(arr(x, 224, x, 350, INK, 5) for x in (190, 350, 520, 680)) + f'<text x="180" y="456" style="font:700 30px sans-serif;fill:#fff">blood inside the gill</text>' + big(300, 530, 'the thin skin of the gill', 28) + thin(120, 508, 100, 290, INK, 4) + O2(560, 520) + big(580, 530, '= oxygen', 28, a='start')
    put('expl.1.0', b)
    # 2 frogs
    tad = path('M-20,0 Q-90,-26 -150,8 Q-90,26 -20,10Z', '#6b6257') + el(18, 2, 50, 36, '#6b6257') + eye(44, -8, 5) + path('M8,-16 q-16,-12 -26,-4 M6,-4 q-18,-4 -28,6 M8,10 q-16,4 -22,14', w=5, col=RED)
    lungs = el(-8, 8, 13, 25, '#f4a6b8', 30) + el(20, -2, 13, 25, '#f4a6b8', 30)
    b = box(20, 20, 370, 560, '#cfe9f6') + box(410, 20, 370, 560, '#e7f2da') + big(205, 72, 'Tadpole (baby frog)', 31) + g(tad, 262, 280, 1.45) + big(205, 470, 'lives in water,', 28) + big(205, 506, 'breathes with gills', 28, RED) + big(140, 190, 'gills', 28, RED) + thin(160, 200, 240, 264, INK, 4)
    b += big(595, 72, 'Grown-up frog', 31) + el(590, 362, 165, 34, '#5fae4a') + g(frog() + lungs, 590, 278, 1.5) + big(500, 190, 'lungs', 28, '#b34a68') + thin(520, 200, 574, 272, INK, 4) + ''.join(drop(x, y, .6) for x, y in ((512, 282), (664, 322), (500, 330))) + big(595, 470, 'breathes with lungs', 28, '#b34a68') + big(595, 506, 'and through damp skin', 28)
    put('expl.2', b)
    b = f'<rect width="800" height="150" fill="#eef7fb"/><rect y="150" width="800" height="90" fill="#9fd3ee"/><rect y="240" width="800" height="70" fill="#7ab648"/><rect y="310" width="800" height="170" fill="#d8432f"/>' + ''.join(thin(0, y, 800, y, INK, 4) for y in (150, 240, 310, 480))
    b += big(24, 60, 'air', 30, a='start') + big(24, 205, 'thin layer of water', 30, a='start') + big(24, 285, "the frog's thin skin", 30, a='start') + f'<text x="24" y="450" style="font:700 30px sans-serif;fill:#fff">blood</text>' + ''.join(O2(x, y) for x, y in ((430, 50), (500, 100), (580, 40), (660, 90), (740, 50), (470, 190), (620, 200), (560, 400), (700, 420), (440, 430))) + ''.join(arr(x, 120, x, 370, INK, 6) for x in (530, 740)) + O2(300, 536) + big(322, 546, '= oxygen', 30, a='start')
    put('expl.2.0', b)
    # 3 lungs
    L = lambda x, y, s=1: el(x, y, 15 * s, 24 * s, '#f4a6b8', 30) + el(x + 24 * s, y - 2, 15 * s, 24 * s, '#f4a6b8', 30)
    b = ''
    for i, (n, a, l, s) in enumerate((('Reptiles', lizard(), L(16, 8, .7), .85), ('Birds', bird(), L(10, 4, .8), .95), ('Mammals', dog(), L(20, -4, .9), .85))): b += box(14 + i * 262, 90, 248, 330, ('#f6e6c2', '#e4ecf6', '#f8e0d4')[i]) + g(a + l, 138 + i * 262 + (-12 if i == 2 else 16 if i == 0 else 6), 240, s * .82) + big(138 + i * 262, 392, n, 31)
    b += el(210, 486, 15, 24, '#f4a6b8', 30) + el(236, 484, 15, 24, '#f4a6b8', 30) + big(270, 496, '= lungs, inside the chest', 29, a='start')
    put('expl.3', b)
    b = g(bird('#a9794a', '#a9794a', '#d9a441'), 380, 290, 3.1) + ''.join(el(x, y, rx, ry, '#cfe8f7', r) for x, y, rx, ry, r in ((520, 250, 30, 38, 10), (300, 300, 50, 32, -10), (220, 340, 36, 22, -10), (480, 340, 34, 26, 20))) + el(390, 270, 34, 24, '#f08fa8', -10) + el(400, 312, 34, 24, '#f08fa8', -10)
    b += big(150, 80, 'pale blue: air sacs', 29, BLUE) + thin(170, 92, 288, 274, INK, 4) + big(470, 80, 'pink: lungs', 29, '#b34a68') + thin(450, 92, 396, 248, INK, 4) + big(400, 580, 'The air sacs push air through the lungs.', 28)
    put('expl.3.1', b)
    # 4 day chart
    X = lambda h: 130 + (h - 6) * 34; Y = lambda t: 470 - (t - 10) * 11.5
    liz = [(6, 18), (7, 20), (8, 26), (9, 32), (10, 35), (11, 36), (12, 36), (14, 35), (16, 34), (17, 32), (18, 29), (20, 24), (22, 21), (24, 20)]
    b = ''.join(thin(130, Y(t), 742, Y(t), '#d8cbb0', 2) + big(116, Y(t) + 9, str(t), 25, a='end') for t in (10, 20, 30, 40)) + thin(130, 90, 130, 470, INK, 4) + thin(130, 470, 742, 470, INK, 4) + ''.join(big(X(h), 506, s, 25) for h, s in ((6, '6 am'), (12, 'noon'), (18, '6 pm'), (23.4, 'midnight')))
    b += f'<polyline points="{" ".join(f"{X(h)},{Y(t)}" for h, t in liz)}" fill="none" stroke="#a3742f" stroke-width="8" stroke-linejoin="round"/>' + f'<polyline points="{X(6)},{Y(38.4)} {X(12)},{Y(38.7)} {X(18)},{Y(38.7)} {X(24)},{Y(38.3)}" fill="none" stroke="{TEAL}" stroke-width="8"/>' + big(660, 118, 'dog', 30, TEAL) + big(330, 330, 'lizard', 30, '#a3742f') + big(20, 50, 'How warm the body is, in °C', 29, a='start') + big(436, 556, 'time of day', 28)
    put('expl.4.0', b)
    # 5 sun and shade
    def bush(x, y): return ''.join(circ(x + a, y + c2, 36, '#5fae4a') for a, c2 in ((-44, 0), (0, -26), (44, 0), (0, 14)))
    b = ''
    for i, (t, f) in enumerate((('Morning', '#fdeebd'), ('Noon', '#fbd98a'), ('Late afternoon', '#fde0b8'))):
        x = 14 + i * 262; b += box(x, 20, 248, 480, f) + sun(x + (60, 124, 190)[i], 90 if i != 1 else 78, 30) + rect(x + 4, 380, 240, 116, WALL, 2) + big(x + 124, 176, t, 29)
        b += (g(bush(0, 0), x + 188, 316, .66) if i != 1 else bush(x + 124, 280)) + thin(x + (188 if i != 1 else 124), 330, x + (188 if i != 1 else 124), 380, '#6b4a3a', 9) + g(lizard(), x + (86 if i != 1 else 134), 355, .42)
        b += big(x + 124, 448, ('in the sun', 'in the shade', 'in the sun again')[i], 27)
    b += big(400, 556, 'The lizard moves, to be not too cold and not too hot.', 28)
    put('expl.5.0', b)
    # 6 insulation
    b = ''.join(path(f'M{x-14},{y} h28 M{x},{y-14} v28 M{x-10},{y-10} l20,20 M{x+10},{y-10} l-20,20', w=3, col='#fff') for x, y in ((90, 100), (250, 60), (640, 80), (730, 210), (110, 300), (560, 40))) + g(bird(puff=1), 400, 300, 2) + rect(-10, 452, 820, 160, WALL, 0) + big(400, 530, 'The pigeon has puffed up the feathers.', 30)
    put('expl.6', b, NIGHT)
    b = f'<rect width="800" height="180" fill="{NIGHT}"/><rect y="180" width="800" height="210" fill="#f4ecd9"/><rect y="390" width="800" height="210" fill="#f0a58c"/>' + thin(0, 390, 800, 390, INK, 4)
    for k in range(9): b += path(f'M{50+k*88},390 Q{20+k*88},280 {64+k*88},190 Q{104+k*88},280 {50+k*88},390Z', '#b9c1cc', 3) + thin(50 + k * 88, 390, 64 + k * 88, 196, w=2)
    b += big(24, 56, 'cold air outside', 30, a='start') + big(24, 150, 'feathers, with still air between them', 30, a='start') + thin(300, 162, 300, 250, INK, 4) + big(24, 560, 'warm skin', 30, a='start') + ''.join(arr(x, 530, x, 404, RED, 12) for x in (270, 400, 530, 660)) + ''.join(arr(x, 250, x, 110, RED, 4) for x in (620, 708)) + big(690, 560, 'heat', 30, RED)
    put('expl.6.0', b)
    # 7 cooling
    b = ''
    for i, (t, f) in enumerate((('Buffalo: water and mud', '#dff0f8'), ('Elephant: big thin ears', '#fdeebd'), ('Dog: panting', '#f8e0d4'), ('Lizard: shade', '#e7f2da'))):
        x, y = 14 + (i % 2) * 392, 14 + (i // 2) * 292; b += box(x, y, 380, 280, f) + big(x + 190, y + 258, t, 28)
        if i == 0: b += g(cow('#5d5a66', None, True), x + 180, y + 140, .95) + path(f'M{x+20},{y+150} q40,-14 80,0 t80,0 t80,0 t80,0 L{x+360},{y+230} L{x+20},{y+230}Z', '#9a7b56')
        if i == 1: b += g(elephant(), x + 170, y + 120, .95) + path(f'M{x+300},{y+36} q20,14 14,36 M{x+326},{y+30} q24,20 18,46', w=4, col=BLUE)
        if i == 2: b += g(dog(pant=True), x + 170, y + 130, 1.1) + ''.join(path(f'M{x+322+k*14},{y+92-k*12} q12,-10 6,-24', w=4, col=BLUE) for k in range(2))
        if i == 3: b += bush(x + 190, y + 86) + el(x + 190, y + 196, 130, 18, '#9fb58a') + g(lizard(), x + 200, y + 168, .7)
    put('expl.7', b)
    b = f'<rect y="360" width="800" height="240" fill="#d99a6c"/>' + thin(0, 360, 800, 360, INK, 4) + path('M250,360 Q270,270 400,270 Q530,270 550,360Z', WATER) + ''.join(arr(x, 510, x, 340, RED, 11) for x in (330, 400, 470)) + ''.join(arr(x, 250, x + d, 110, BLUE, 7) for x, d in ((330, -40), (400, 0), (470, 40))) + big(400, 60, 'the water dries into the air', 30, BLUE) + big(400, 556, 'heat goes from the skin into the water', 30, RED) + big(120, 420, 'warm skin', 29) + big(655, 320, 'a drop of water', 29)
    put('expl.7.0', b)
    # 8 food
    b = box(20, 20, 370, 480, '#f8e0d4') + box(410, 20, 370, 480, '#fdeebd') + g(mouse(), 215, 180, 1.4) + heap(205, 440, 300, 170) + g(snake(), 595, 190, 1.4) + heap(595, 440, 62, 32) + big(205, 74, 'Mouse', 32) + big(595, 74, 'Snake', 32) + big(205, 480, 'food for one week', 27) + big(595, 480, 'food for one week', 27) + big(400, 550, 'They weigh the same. (The heaps are not exact sizes.)', 26)
    put('expl.8', b)
    # 9 cold-blooded
    b = box(20, 20, 370, 500, '#fdeebd') + box(410, 20, 370, 500, '#e4f0e0') + sun(90, 100, 34) + path('M40,440 Q150,330 290,440Z', '#a9a4a0') + g(lizard(), 160, 350, .8) + thermo(330, 400, 260, .85) + big(190, 490, '40 °C, heat from the sun', 27) + g(child(0, 0, 1), 530, 210, 1.05) + ''.join(circ(560 + k, 70 + abs(k) * .2, 42, '#5fae4a') for k in (-70, -25, 25, 70)) + g(child(0, 0, 1), 530, 210, 1.05) + thermo(710, 400, 260, .76) + big(595, 490, '37 °C, heat from food', 27) + big(400, 570, 'The lizard is warmer now!', 30)
    put('expl.9', b)
    # 10 eggs
    b = box(20, 20, 370, 560, '#e2f2fa') + box(410, 20, 370, 560, '#f6e6c2') + f'<rect x="24" y="210" width="362" height="250" fill="#9fd3ee"/>' + clump(205, 340, 1.7, 10) + big(205, 74, "Frog's eggs", 32) + big(205, 130, 'jelly, no shell', 28) + big(205, 510, 'laid in water', 28) + path('M450,390 Q595,500 740,390 Q700,470 595,472 Q490,470 450,390Z', '#c49a52') + ''.join(thin(460 + k * 20, 400 + (k % 3) * 10, 500 + k * 18, 440 - (k % 4) * 8, '#8a6428', 4) for k in range(13)) + ''.join(el(x, 356, 38, 50, '#f5e3cb') for x in (530, 595, 660)) + path('M462,404 Q595,474 728,404', w=8, col='#8a6428') + big(595, 74, "Hen's eggs", 32) + big(595, 130, 'with a shell', 28) + big(595, 530, 'laid on dry land', 28)
    put('expl.10', b)
    b = el(400, 300, 168, 220, '#eadbc0') + el(400, 300, 152, 204, '#f9fbfc') + circ(400, 370, 82, YEL) + g(el(0, 0, 50, 38, '#efb0a8', -20) + circ(44, -34, 27, '#efb0a8') + poly([(66, -40), (84, -32), (66, -26)], '#d9a441') + dot(50, -38, 5) + path('M-20,-4 q20,20 36,0', w=3), 380, 258, 1)
    b += ''.join(f'<circle cx="{400+160*math.cos(a):.0f}" cy="{300+212*math.sin(a):.0f}" r="5" fill="{INK}"/>' for a in [k * math.pi / 14 for k in range(28)]) + arr(660, 130, 540, 180, BLUE, 7) + arr(700, 250, 572, 268, BLUE, 7) + big(690, 110, 'air goes in', 28, BLUE) + big(120, 120, 'shell with', 28) + big(120, 154, 'tiny holes', 28) + thin(196, 140, 284, 158, INK, 4) + big(110, 260, 'chick', 28) + thin(150, 254, 336, 254, INK, 4) + big(110, 400, 'yolk: food', 28) + thin(190, 394, 322, 380, INK, 4) + big(690, 430, 'egg white:', 28) + big(690, 464, 'mostly water', 28) + thin(604, 426, 520, 400, INK, 4)
    put('expl.10.0', b)
    # 11 milk
    calf = g(cow('#c98f55', None), 0, 0, .55)
    b = rect(-10, 470, 820, 140, '#9cc46a', 0) + g(cow(udder=True), 420, 290, 2) + g(calf, 262, 400, 1.15) + big(400, 556, 'The calf drinks milk from the cow.', 31)
    b = rect(-10, 470, 820, 140, '#9cc46a', 0) + g(cow(udder=True), 430, 290, 2) + g(calf, 255, 410, 1.1) + big(400, 556, 'The calf drinks milk from the cow.', 31)
    put('expl.11', b, SKY)
    # 13 nests
    b = f'<rect width="800" height="150" fill="{SKY}"/>'
    for i, (f, t, m) in enumerate((('#dcc48e', 'cooler sand', 'more males'), ('#eeb06a', 'warmer sand', 'more females'))):
        x = i * 400; b += rect(x - 2, 150, 404, 460, f, 0) + path(f'M{x+90},150 Q{x+60},400 {x+200},410 Q{x+340},400 {x+310},150Z', '#f7ebcf') + ''.join(circ(x + 200 + a, 370 - c2, 24, '#fff') for a, c2 in ((-48, 0), (0, 10), (48, 0), (-26, 44), (26, 44), (0, 84))) + big(x + 200, 480, t, 31) + big(x + 200, 530, m, 31, TEAL)
    b += big(200, 90, 'turtle nest', 29) + big(600, 90, 'turtle nest', 29)
    put('expl.13.0', b)
    # 14 sun paths
    b = sun(100, 110, 50) + arr(150, 190, 220, 330, '#e39a10', 9) + path('M110,480 Q230,370 350,480Z', '#a9a4a0') + g(lizard(), 230, 396, .8) + big(230, 524, 'straight from the sun', 27) + arr(180, 100, 330, 100, '#e39a10', 9) + rect(346, 50, 150, 100, '#b9d98a', 6) + ''.join(path(f'M{362+k*17},140 q-4,-40 6,-76', w=4, col='#4f8a2c') for k in range(8)) + big(420, 186, 'rice plants', 27) + arr(510, 100, 600, 100, RED, 7) + el(680, 120, 70, 14, GREY) + el(664, 104, 34, 17, '#fff') + el(706, 104, 34, 17, '#fff') + big(680, 166, 'idli', 27) + arr(680, 186, 680, 250, RED, 7) + child(620, 320, .95) + big(620, 560, 'by way of plants and food', 27)
    put('expl.14', b)

def think():
    b = ''
    for i, (t, f) in enumerate((('1. What I think', '#fdeebd'), ('2. What I saw', '#e2f2fa'), ('3. Why it happened', '#e7f2da'))): b += box(60, 40 + i * 178, 680, 160, f) + big(90, 90 + i * 178, t, 32, a='start') + thin(90, 132 + i * 178, 710, 132 + i * 178, '#a89c84', 3) + thin(90, 172 + i * 178, 710, 172 + i * 178, '#a89c84', 3)
    return b
def steps():
    for k in ('setup.e1.5', 'setup.e2.3', 'setup.e3.3'): put(k, think())
    Q = lambda t, a, s, f: box(110, 90, 260, 360, '#fff') + g(a, 240, 230, s) + big(240, 410, t, 29) + box(430, 90, 260, 360, f)
    put('setup.g1.2', Q('Garden lizard', lizard(), .6, '#fdeebd') + big(560, 170, 'WARM', 36) + big(560, 240, 'Own heat, or', 27) + big(560, 276, 'from outside?', 27) + qm(560, 400, 90) + big(400, 530, 'What is your answer?', 30))
    bat = path('M0,-10 Q-60,-70 -130,-40 Q-120,0 -128,30 Q-100,14 -84,34 Q-60,14 -44,36 Q-20,20 0,40 Q20,20 44,36 Q60,14 84,34 Q100,14 128,30 Q120,0 130,-40 Q60,-70 0,-10Z', '#6a5a5a') + el(0, 10, 24, 38, '#8a6a55') + circ(0, -34, 22, '#8a6a55') + poly([(-20, -46), (-22, -76), (-4, -54)], '#8a6a55') + poly([(20, -46), (22, -76), (4, -54)], '#8a6a55') + dot(-8, -36, 4) + dot(8, -36, 4)
    b = box(280, 30, 240, 290, '#fff') + g(bat, 400, 160, .8) + big(400, 290, 'Bat', 32) + qm(580, 200, 100) + ''.join(box(12 + i * 157, 400, 148, 150, GRP[i][2]) + big(86 + i * 157, 484, GRP[i][0], 23) for i in range(5))
    put('setup.g1.4', b)
    b = grid(90, 90, [200, 260, 160], 100, 3) + big(190, 150, 'Player', 30) + big(420, 150, 'Points', 30) + big(630, 150, 'Bonus', 30) + big(190, 252, 'Player 1', 29) + big(190, 352, 'Player 2', 29) + ''.join(thin(x, 220, x, 262, INK, 5) for x in (330, 352, 374, 396)) + thin(320, 256, 408, 226, INK, 5) + ''.join(thin(x, 320, x, 362, INK, 5) for x in (330, 352, 374, 396)) + thin(320, 356, 408, 326, INK, 5) + ''.join(thin(x, 220, x, 262, INK, 5) for x in (440, 462)) + thin(440, 320, 440, 362, INK, 5) + thin(630, 320, 630, 362, INK, 5) + big(400, 460, 'One line = 1 point', 30) + big(400, 510, 'Points + bonus = total', 30)
    put('setup.g1.5', b)
    b = el(400, 490, 330, 66, '#e6d3a5') + child(170, 270, 1, '#e59ab0') + child(400, 220, 1, '#4f9f93', 'short') + child(630, 270, 1, '#6a93d4') + ''.join(el(x, y, 20, 12, '#fff', r) for x, y, r in ((340, 500, 20), (390, 520, -10), (440, 495, 30), (400, 480, 0), (470, 524, 10), (320, 530, -20))) + big(400, 588, 'paper grains', 27)
    put('setup.g2.2', b)
    sweater = path('M-130,-80 L-50,-110 Q0,-84 50,-110 L130,-80 L170,70 L110,86 L90,10 L90,120 L-90,120 L-90,10 L-110,86 L-170,70Z', '#c96f6f') + ''.join(path(f'M-84,{y} l14,12 l14,-12 l14,12 l14,-12 l14,12 l14,-12 l14,12 l14,-12 l14,12 l14,-12 l14,12 l14,-12', w=4, col='#f3d9c0') for y in (-20, 30, 80))
    put('setup.e1.0', table(300) + g(sweater, 320, 290, 1.3) + g(fist(0, 0), 660, 190, 1, 130).replace('#f28c28', '#4f9f93') + big(400, 560, 'Is the wool warm, or as cool as the room?', 30))
    b = bottle(110, 420, 120, 210, lid=False) + thermo(110, 380, 300, .6) + grid(212, 130, [140, 100, 84, 78, 78, 84], 76, 4) + big(282, 178, 'Bottle', 26) + big(402, 178, 'Start', 26, RED) + ''.join(big(x, 178, t, 25) for x, t in ((494, '5 min'), (575, '10'), (653, '15'), (734, '20'))) + ''.join(big(282, 254 + i * 76, t, 26) for i, t in enumerate(('bare', 'dry sock', 'wet sock'))) + rect(355, 209, 94, 224, 'none', 8, 'style="stroke:#d8432f;stroke-width:7"') + big(400, 520, 'Write the first number of each bottle', 29) + big(400, 556, "in the column 'Start'.", 29)
    put('setup.e1.2', b)
    def minus(names, y0=70):
        b = ''
        for i, n in enumerate(names): yy = y0 + i * 110; b += big(30, yy + 54, n, 28, a='start') + ''.join(box(x, yy, 130, 84, '#fff', 8) for x in (200, 390, 620)) + big(360, yy + 56, '−', 44) + big(570, yy + 56, '=', 44)
        return b + big(265, y0 - 20, 'start', 27) + big(455, y0 - 20, 'last', 27) + big(685, y0 - 20, 'cooled', 27, TEAL)
    b = minus(('bare', 'dry sock', 'wet sock'), 60) + ''.join(f'<rect x="{x}" y="450" width="90" height="90" rx="4" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>' + big(x + 45, 576, t, 26) for x, t in ((180, 'bare'), (355, 'dry sock'), (530, 'wet sock'))) + big(400, 420, 'Then draw a bar for each', 27)
    put('setup.e1.4', b)
    put('setup.a4.2', minus(('big', 'small'), 160) + g(elephant(), 250, 500, .6) + g(mouse(), 560, 520, .55))
    put('setup.e2.0', sun(690, 90, 44) + wall(390) + g(lizard(), 380, 306, 1.5) + qm(640, 290, 110), SKY)
    b = ''
    for i, t in enumerate(('in the open', 'in water', 'in the shell')): x = 140 + i * 260; b += bowl(x, 330, 200) + f'<ellipse cx="{x}" cy="318" rx="84" ry="46" fill="#fff" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>' + qm(x, 342, 64) + big(x, 470, t, 30)
    b += g(circ(0, 0, 62, '#ffffff66') + rect(-9, 62, 18, 90, '#8a5a35', 6), 150, 200, 1, 210).replace('#ffffff66', '#e6f3fa') + big(470, 110, 'Soft and wet?', 32) + big(470, 156, 'Or hard and dry?', 32) + big(400, 550, 'Look, touch, and write a word for each.', 29)
    put('setup.e3.2', b)
    b = box(14, 120, 240, 300, '#f8e0d4') + box(546, 120, 240, 300, '#e9edf3') + fist(180, 250, .95) + spoon(610, 250, 0, .85) + big(134, 380, 'makes heat', 28) + big(666, 364, 'gets heat', 28) + big(666, 396, 'from outside', 28) + g(bird('#575c68', '#575c68'), 352, 110, .6) + g(lizard(), 470, 190, .45) + g(dog(), 330, 330, .6) + g(fish(), 470, 440, .6) + qm(400, 270, 70) + big(400, 556, 'Who is like the hand? Who is like the spoon?', 30)
    put('setup.a1.2', b)
    def chart(n):
        cw = [152] * 5; b = grid(20, 30, cw, 150, 1, '#fdeebd') + grid(20, 180, cw, 290 if not n else 250, 1)
        for i in range(5): b += g(GRP[i][1](), 96 + i * 152 + (-4 if i == 4 else 4), 90, .48) + big(96 + i * 152, 162, GRP[i][0], 24)
        return b
    put('setup.a2.1', chart(0) + big(400, 530, 'One tick for each animal you see.', 30) + big(400, 568, 'Write what the animal is doing.', 28))
    put('setup.a2.2', chart(1) + grid(20, 430, [152] * 5, 80, 1, '#dff0d3') + ''.join(qm(96 + i * 152, 486, 44) for i in range(5)) + big(400, 562, 'Count the ticks. Write the number here.', 30))
    put('flow.a2', chart(0) + big(400, 540, 'Who lives near your home?', 32))
    b = ''
    for i, n in enumerate(('the air', 'my body')): y = 90 + i * 220; b += big(30, y + 62, n, 30, a='start') + ''.join(box(x, y, 130, 100, '#fff', 8) for x in (190, 390, 620)) + big(355, y + 62, '−', 46) + big(570, y + 62, '=', 46) + big(255, y - 16, 'highest', 27) + big(455, y - 16, 'lowest', 27) + big(685, y - 16, 'changed by', 27, TEAL)
    put('setup.a5.2', b + big(400, 530, 'Which changed more?', 32))
    b = ''.join(box(40, 40 + i * 172, 720, 160, '#fffdf5') for i in range(3)) + g(croc(), 200, 120, .8) + g(snake('#6b5a2e'), 190, 292, 1) + g(penguin(), 190, 466, .78)
    for i, t in enumerate(('Mugger crocodile', 'King cobra', 'Emperor penguin')): b += big(360, 90 + i * 172, t, 30, a='start') + big(360, 134 + i * 172, 'how many?', 26, TEAL, 'start') + big(540, 134 + i * 172, 'looked after by?', 26, TEAL, 'start') + thin(360, 176 + i * 172, 500, 176 + i * 172, '#a89c84', 3) + thin(540, 176 + i * 172, 730, 176 + i * 172, '#a89c84', 3)
    put('setup.a6.2', b)
    ice = lambda x, y, s=1: g(rect(-34, -34, 68, 68, '#d3ecf8', 8) + path('M-20,-14 L-6,-24', w=4, col='#fff'), x, y, s)
    b = ''
    for i, t in enumerate(('bare', 'wool', 'foil', 'cotton wool')): x = 105 + i * 196; b += bowl(x, 220, 150) + (ice(x, 190, .9) if i == 0 else rect(x - 38, 140, 76, 84, '#c96f6f', 12) + thin(x - 34, 170, x + 34, 170, '#f3d9c0', 6) if i == 1 else poly([(x - 42, 220), (x - 34, 156), (x + 2, 140), (x + 40, 160), (x + 44, 220)], '#dfe3ea') + thin(x - 10, 150, x + 4, 214, '#9aa3b2', 3) if i == 2 else ''.join(circ(x + a, 196 - c2, 26, '#fff') for a, c2 in ((-26, 0), (26, 0), (0, 24)))) + big(x, 340, t, 28) + box(x - 66, 370, 132, 84, '#fff', 8) + big(x, 424, 'min', 25, '#8d8471')
    put('setup.c1.2', b + big(400, 520, 'How many minutes did each cube last?', 30))
    put('flow.c1', bowl(230, 360, 220) + ice(230, 310, 1.3) + bowl(570, 360, 220) + rect(514, 230, 112, 130, '#c96f6f', 16) + thin(518, 280, 622, 280, '#f3d9c0', 9) + thin(518, 310, 622, 310, '#f3d9c0', 9) + big(230, 520, 'bare ice cube', 31) + big(570, 520, 'ice cube in wool', 31) + qm(400, 260, 110))
    sp = lambda x, y, s=1: g(rect(-80, -42, 160, 84, '#f2cf4a', 14) + ''.join(el(a, c2, 9, 6, '#cfa726') for a, c2 in ((-50, -16), (-10, 14), (30, -12), (54, 18), (-44, 22))), x, y, s)
    put('setup.c2.0', table(380) + sp(170, 330) + sp(400, 330) + rect(540, 250, 220, 130, '#d9b98a', 4) + rect(530, 232, 240, 36, '#c9a06c', 4) + big(170, 440, 'bare sponge', 29) + big(400, 440, 'my frog', 29) + big(650, 440, 'shoebox', 29) + ''.join(drop(x, 410 - 130, .6) for x in (120, 200, 350, 440)) + big(400, 540, 'Both sponges hold the same amount of water.', 29))
    b = sun(680, 80, 44) + rect(-10, 420, 820, 200, '#d9c7a2', 0) + sp(170, 378) + rect(330, 250, 430, 170, '#d9b98a', 4) + rect(350, 270, 390, 146, '#efdcb8', 2) + rect(354, 376, 382, 38, '#7a5535', 6) + sp(520, 340, .8) + path('M420,290 L444,372 L596,372 L620,290Z', '#c8693f') + rect(410, 272, 220, 26, '#c8693f', 6) + ''.join(el(x, 374, 30, 13, '#5fae4a', r) for x, r in ((386, 20), (660, -20), (706, 15))) + big(170, 480, 'bare sponge', 29) + big(545, 470, 'shoebox with the other sponge', 28) + big(545, 506, 'under a clay pot, damp soil', 28) + big(545, 542, 'and leaves', 28)
    b = b.replace(sp(520, 340, .8), '').replace(path('M420,290 L444,372 L596,372 L620,290Z', '#c8693f'), path('M420,290 L444,372 L596,372 L620,290Z', '#c8693f') + path('M480,372 Q520,306 560,372Z', '#5a3a28') + g(el(0, 0, 34, 16, '#f2cf4a'), 520, 360))
    put('setup.c2.1', b, SKY)
    # first pictures of activities
    put('flow.a1', table(420) + grip(300, 250, 1.6) + spoon(520, 490, 0, 1.2) + big(230, 384, 'round part inside your fist', 29) + big(600, 560, 'one on the table', 29))
    put('flow.a5', digital(230, 200, '? °C').replace('translate(230 200)', 'translate(230 200) scale(1.9)') + thermo(600, 320, 250, .5) + big(230, 300, 'for your body', 30) + big(600, 390, 'for the air', 30) + big(400, 490, 'morning and evening, for 3 days', 31))
    put('flow.e1', table(400) + bottle(150, 440, 130, 240) + bottle(400, 440, 130, 240, 'dry') + bottle(650, 440, 130, 240, 'wet') + big(150, 510, 'bare', 31) + big(400, 510, 'dry sock', 31) + big(650, 510, 'wet sock', 31) + big(400, 568, 'Which stays warm the longest?', 30))
    b = bowl(140, 320, 210) + clump(140, 290, .9) + bowl(400, 320, 210) + clump(400, 300, .9) + f'<ellipse cx="400" cy="316" rx="100" ry="20" fill="#4aa3df" opacity=".45"/>' + el(660, 290, 78, 104, '#f0d9bb') + path('M584,290 l20,-12 l22,14 l22,-14 l22,14 l22,-14 l24,14 l22,-12', w=4) + rect(636, 262, 46, 56, '#fdf3c4', 4) + big(140, 470, 'in the open', 30) + big(400, 470, 'in water', 30) + big(660, 470, 'in an eggshell', 30) + big(400, 550, 'What will they be like tomorrow?', 30)
    put('flow.e3', b)
    put('term.17', g(dog(pant=True), 360, 320, 2.1) + sun(110, 90, 40) + ''.join(path(f'M{660+k*26},{250-k*26} q22,-18 10,-46', w=5, col=BLUE) for k in range(3)) + big(400, 560, 'Water dries off the tongue and takes heat away.', 28), '#fdeebd')

def grip(x, y, s=1):  # a fist round the bowl of a spoon: only the handle shows; the dashes show the round part inside
    return g(rect(29, -130, 13, 120, GREY, 6) + fist(0, 0) + f'<ellipse cx="32" cy="2" rx="17" ry="33" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 5"/>', x, y, s)
def checked():
    """Pictures put right after the check of 2 January 2027."""
    b = path('M214,620 L214,420 Q190,270 300,250 L500,250 Q610,270 586,420 L586,620Z', SKIN) + rect(362, 180, 76, 90, SKIN, 10) + path('M312,140 C300,30 500,30 488,140 C490,190 470,214 400,214 C330,214 310,190 312,140Z', HAIR) + el(308, 142, 13, 22, SKIN) + el(492, 142, 13, 22, SKIN)
    b += path('M270,330 Q330,360 340,430 M530,330 Q470,360 460,430', w=3, col='#8a5232') + ''.join(rect(379, 236 + k * 30, 42, 23, '#fffdf0', 9) for k in range(11)) + path('M205,572 L595,572 L600,620 L200,620Z', '#4f6fae')
    put('term.1', b + big(690, 330, 'backbone', 32) + line([(612, 320), (428, 320)], 4), '#efe4cd')
    b = path('M180,620 Q180,360 330,350 L470,350 Q620,360 620,620Z', '#f29a38') + rect(372, 260, 84, 110, SKIN, 12)
    b += ''.join(g(path('M-12,-88 C-70,-80 -108,10 -96,92 C-70,118 -24,104 -10,76Z', '#f29aae'), 400, 470, 1).replace('<g transform="', f'<g transform="translate({800 if k < 0 else 0} 0) scale({k} 1) ') for k in (-1, 1))
    b += path('M330,190 C330,70 510,60 516,180 C518,250 470,290 420,290 C380,290 344,284 340,262 L340,232 L304,222 Q300,212 330,190Z', SKIN) + path('M334,166 C316,60 540,30 530,190 C528,232 512,250 500,256 C496,200 470,180 470,150 C420,160 370,150 334,166Z', HAIR) + dot(364, 190, 7) + path('M344,256 Q360,262 372,254', w=4)
    b += f'<path d="M334,224 Q410,216 404,290 L400,400 M400,400 L362,440 M400,400 L438,440" fill="none" stroke="{BLUE}" stroke-width="9" stroke-dasharray="14 8" stroke-linejoin="round"/>' + arr(110, 222, 298, 222, BLUE, 10)
    put('term.8', b + big(150, 190, 'air goes in', 32, BLUE) + big(150, 268, 'the nose', 32, BLUE) + big(695, 480, 'lungs', 32) + line([(648, 470), (474, 470)], 4) + big(640, 320, 'windpipe', 32) + line([(562, 314), (412, 318)], 4), '#efe4cd')
    put('setup.a1.0', table(400) + grip(380, 290, 1.25) + spoon(300, 470, 0, 1.2) + big(400, 60, 'Hold one tight, round part in your fist', 33) + big(400, 556, 'Leave the other on the table', 31))
    card = lambda a, x, y, r: g(box(-45, -62, 90, 124, '#fff', 8) + g(a, 0, 4, .28), x, y, 1, r)
    b = rect(-10, 440, 820, 200, '#e3cfa6', 0) + child(262, 200, 1.35, '#e59ab0') + path('M204,300 Q120,340 118,262', w=36) + path('M204,300 Q120,340 118,262', w=28, col='#e59ab0') + ''.join(card(a, x, y, r) for a, x, y, r in ((fish(), 74, 176, -18), (lizard(), 112, 164, 0), (bird(), 150, 176, 18))) + hand(116, 240)
    b += path('M320,300 Q380,380 436,384', w=36) + path('M320,300 Q380,380 436,384', w=28, col='#e59ab0') + rect(330, 420, 450, 24, '#d9a05b', 6) + ''.join(rect(x, 444, 20, 130, '#d9a05b', 4) for x in (360, 730)) + box(440, 190, 200, 226, '#fff') + big(540, 300, 'BREATHE', 34) + hand(446, 384)
    b += ''.join(box(650 + k * 5, 396 - k * 9, 110, 20, '#3f9d93', 5) for k in range(3)) + path('M706,350 C706,250 690,222 660,222', w=7, col=RED) + poly([(672, 206), (650, 222), (674, 238)], RED)
    put('setup.g1.1', b + big(470, 76, 'Turn over a question card', 33), '#efe4cd')
    b = box(60, 24, 680, 552, '#fffdf5') + thin(60, 300, 740, 300) + g(fish(), 212, 160, 1) + big(212, 266, 'rohu', 28) + ''.join(f'<circle cx="{400 + k % 12 * 26}" cy="{80 + k // 12 * 26}" r="8" fill="#fbe3a6" stroke="{INK}" stroke-width="2.5"/>' for k in range(60)) + big(543, 236, 'many tiny eggs', 30)
    b += g(cow(udder=True), 200, 410, 1.05) + big(200, 556, 'the mother', 30) + g(cow('#c98f55', None), 540, 440, .6) + big(540, 556, 'one calf', 30)
    put('setup.a6.1', b, '#efe4cd')
    b = table(450) + f'{clock(100, 110, 62, 1 / 6)}' + big(100, 208, 'every 10', 28) + big(100, 240, 'minutes', 28) + bottle(290, 480, 170, 300, lid=False) + thermo(290, 420, 330, .55) + bottle(480, 480, 90, 160, lid=False) + thermo(480, 440, 240, .45)
    b += child(670, 220, 1.25, '#f29a38', 'short') + path('M612,312 Q560,350 524,290', w=34) + path('M612,312 Q560,350 524,290', w=26, col='#f29a38') + hand(508, 270)
    put('setup.a4.1', b + big(290, 530, 'big bottle', 29) + big(490, 530, 'small bottle', 29) + big(450, 62, 'Measure both', 36), '#efe4cd')
    b = table(430) + path('M130,360 Q150,560 400,560 Q650,560 670,360Z', GREY) + path('M128,362 C150,250 260,120 400,112 C540,120 650,250 672,362 Q400,430 128,362Z', '#f3ead2')
    b += ''.join(circ(400 + a, c2, 30, '#fff') for a, c2 in ((-210, 322), (-150, 262), (-96, 200), (-34, 160), (34, 160), (96, 200), (150, 262), (210, 322), (-120, 330), (-60, 250), (60, 250), (120, 330), (0, 210), (-170, 350), (170, 350), (0, 352), (-62, 366), (62, 366)))
    b += ''.join(path(f'M{x},{y} q{d * 30},-14 {d * 66},{e}', w=5, col='#c99a2e') for x, y, d, e in ((190, 300, 1, -30), (230, 350, 1, -18), (300, 180, 1, -34), (330, 300, 1, 24), (480, 170, 1, 22), (560, 270, 1, 40), (600, 340, -1, -20), (500, 320, -1, -26), (430, 210, -1, -24), (360, 140, 1, -6), (260, 250, 1, 26), (540, 220, -1, 20)))
    b += f'<path d="M376,186 h48 v34 h16 q12,0 12,14 v176 q0,14 -14,14 h-76 q-14,0 -14,-14 v-176 q0,-14 12,-14 h16Z" fill="#f6bd8e" fill-opacity=".7" stroke="{RED}" stroke-width="5" stroke-dasharray="11 8"/>'
    b += big(400, 62, 'Cover the bottle all over, the top too', 33) + big(675, 150, 'dry grass and', 27) + big(675, 182, 'cotton wool', 27) + line([(640, 194), (566, 250)], 4) + big(118, 150, 'warm water', 27) + big(118, 182, 'bottle inside', 27) + line([(180, 194), (348, 262)], 4) + big(716, 500, 'bowl', 28) + line([(676, 490), (640, 478)], 4)
    put('setup.p1.1', b, '#efe4cd')
cards(); steps(); checked()
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, v in OUT.items(): open(f'{o}/{k}.svg', 'w').write(v)
    print(len(OUT))
