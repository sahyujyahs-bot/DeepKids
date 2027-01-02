"""Drawings for sci.animals.vertebrate-groups.L2: python3 rw_vertebrate_groups_l2.py <out folder>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g, arrow, curve
from l45_h4 import rect, path, dashed
from l5_two_strands import big
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
BG, BONE, PAD, SKIN, BROWN, RED, BLUE = '#f6f0e0', '#fffdf5', '#f09ab0', '#b9794f', '#8a5a36', '#d8402f', '#3f7fc4'
def save(k, *b): open(f'{OUT}/{k}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{BG}"/>' + ''.join(b)))
def lab(x, y, s, size=27, a='middle', col=INK): return big(x, y, s, size, col, a)
def ptr(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="3"/>' + dot(x2, y2, 6)
def box(x, y, n): return rect(x, y - 24, 190, 48, '#fff', 6) + circ(x + 24, y, 17, '#ffd977') + lab(x + 24, y + 9, str(n), 25)
def tags(items, blank):
    """Labels with pointer lines: (x of the near edge, y, word, target x, target y, side)"""
    b = ''
    for n, (x, y, w, tx, ty, side) in enumerate(items, 1):
        b += ptr(x, y, tx, ty)
        if blank: b += box(x if side == 'r' else x - 190, y, n)
        else: b += lab(x + (8 if side == 'r' else -8), y + 9, w, 27, 'start' if side == 'r' else 'end')
    return b
# ---------- animals, each drawn round (0, 0) and facing right ----------
def fish(body='#9fb9cc', gills=False, bones=False):
    b = poly([(-150, 0), (-235, -75), (-215, 0), (-235, 75)], '#7f9db3') + path('M-60,-78 L-10,-130 L70,-75 Z', '#7f9db3') + path('M-20,78 L-50,120 L40,76 Z', '#7f9db3')
    b += path('M-165,0 Q-60,-110 90,-78 Q180,-50 215,0 Q180,50 90,78 Q-60,110 -165,0 Z', '#f3ead2' if bones else body)
    if bones:
        for k in range(15):
            x = 88 - k * 16; h = 50 - abs(k - 4) * 3.2
            if k < 13: b += line([(x, -8), (x - 14, -h)], 3) + line([(x, 8), (x - 14, h)], 3)
            b += rect(x - 7, -9, 13, 18, BONE, 4)
        return b + path('M98,-45 Q175,-40 212,0 Q175,40 98,45 Z', BONE) + circ(160, -14, 9, '#fff') + dot(162, -14, 4)
    for r, (x0, n) in enumerate([(-10, 4), (-60, 7), (-90, 8), (-60, 7), (-10, 4)]):
        for c in range(n): b += f'<path d="M{x0+c*21-18},{-52+r*25} q-12,12 0,24" fill="none" stroke="#56758c" stroke-width="2.5"/>'
    if gills:
        b += path('M118,-62 Q82,0 118,62 Q150,40 152,0 Q150,-40 118,-62 Z', '#b32431')
        b += ''.join(f'<path d="M{112+k*10},{-44+k*5} Q{92+k*12},0 {112+k*10},{44-k*5}" fill="none" stroke="#ff9d96" stroke-width="5"/>' for k in range(4))
        b += path('M118,-62 Q70,-50 58,0 Q70,50 118,62 Q82,0 118,-62 Z', '#c4d6e2')
    else: b += path('M128,-62 Q92,0 128,62', 'none')
    return b + circ(172, -20, 13, '#fff') + dot(174, -20, 6) + path('M214,0 L190,8', 'none')
def crow():
    b = line([(-10, 88), (-14, 165)], 7) + line([(30, 88), (30, 165)], 7)
    for x in (-14, 30): b += line([(x - 20, 168), (x, 165), (x + 26, 168)], 6)
    b += path('M-95,10 L-235,70 L-225,100 L-75,70 Z', '#22242c')
    b += path('M-110,20 Q-80,-70 20,-75 Q95,-70 100,10 Q80,95 -10,95 Q-90,90 -110,20 Z', '#33363f')
    b += path('M15,-75 Q50,-130 100,-60 L102,10 Q50,20 15,-75 Z', '#8d8f98')
    b += path('M135,-112 L215,-92 L137,-78 Z', '#15161b') + circ(95, -100, 46, '#22242c') + circ(108, -110, 9, '#fff') + dot(110, -110, 4.5)
    b += path('M35,-30 Q-40,-55 -100,0 Q-150,40 -190,78 Q-60,90 20,40 Q50,10 35,-30 Z', '#15161b')
    return b + ''.join(f'<path d="M{10-k*34},{2+k*12} q-45,12 -75,42" fill="none" stroke="#6b6f7c" stroke-width="3.5"/>' for k in range(3))
def eye2(y, d, r=9): return ''.join(circ(s * d, y, r, '#fff') + dot(s * d, y, r * .5) for s in (-1, 1))
def tadpole(legs=False):
    b = path('M0,20 Q-26,70 4,108 Q22,140 0,170 Q34,140 24,104 Q8,70 20,20 Z', '#4c4f58')
    if legs: b += path('M-22,24 L-52,40 L-34,66 L-52,76', 'none', 9, '#4c4f58') + path('M22,24 L52,40 L34,66 L52,76', 'none', 9, '#4c4f58')
    return b + el(0, -8, 34, 44, '#4c4f58') + eye2(-34, 16, 7)
def frog(tail=0, f='#6ba644'):
    b = path('M-6,50 Q-10,80 0,96 Q12,80 8,50 Z', f) if tail else ''
    for s in (-1, 1):
        b += path(f'M{s*30},35 L{s*82},8 L{s*50},64 L{s*86},80', 'none', 21, INK) + path(f'M{s*30},35 L{s*82},8 L{s*50},64 L{s*86},80', 'none', 14, f)
        b += path(f'M{s*30},-25 L{s*66},-18 L{s*70},-58', 'none', 18, INK) + path(f'M{s*30},-25 L{s*66},-18 L{s*70},-58', 'none', 11, f)
    return b + path('M0,-82 Q44,-78 42,-30 Q52,50 0,62 Q-52,50 -42,-30 Q-44,-78 0,-82 Z', f) + eye2(-56, 28, 11)
def lizard(f='#b08a4a', snout=0, scales=True):  # from above, head to the right
    b = path('M-70,-16 Q-150,-26 -230,18 Q-150,10 -70,18 Z', f)
    for x, d in ((-45, -1), (45, 1)):
        for s in (-1, 1): b += path(f'M{x},{s*18} L{x+d*26},{s*52} L{x+d*50},{s*56}', 'none', 15, INK) + path(f'M{x},{s*18} L{x+d*26},{s*52} L{x+d*50},{s*56}', 'none', 8, f)
    b += el(0, 0, 84, 30, f) + path(f'M70,-18 Q100,-34 {140+snout},-9 Q{152+snout},0 {140+snout},9 Q100,34 70,18 Z', f)
    if scales: b += ''.join(f'<path d="M{-62+k*17},{-9+r*17} q8,9 16,0" fill="none" stroke="{INK}" stroke-width="2"/>' for r in range(2) for k in range(7))
    return b + circ(108, -15, 6, '#fff') + circ(108, 15, 6, '#fff') + dot(109, -15, 3) + dot(109, 15, 3)
def goat(f='#a9744c', horns=True, udder=True, head='up'):
    b = ''.join(rect(x, 50, 20, 105, f, 6) for x in (-112, -82, 62, 92)) + path('M-125,-35 L-150,-62 L-118,-52 Z', f)
    if udder: b += path('M-76,55 Q-72,98 -50,96 Q-26,96 -24,55 Z', '#f2b6a6') + path('M-60,94 L-58,112 L-48,112 L-46,94 Z', '#f2b6a6')
    b += rect(-130, -50, 255, 115, f, 50)
    if head == 'up': hx, hy, r = 150, -85, 0; b += poly([(75, -40), (118, -95), (165, -60), (118, 20)], f)
    else: hx, hy, r = 150, -52, -38; b += poly([(80, -35), (140, -75), (160, -35), (115, 20)], f)
    h = (path('M-8,-25 Q-20,-75 -52,-80 Q-34,-55 -28,-20 Z', '#d9cba8') if horns else '') + path('M-30,-22 Q20,-44 62,-4 Q70,18 50,22 Q0,26 -28,18 Z', f) + path('M-22,-16 Q-62,-8 -58,22 Q-30,16 -14,-2 Z', '#8c5b38') + circ(12, -10, 6, '#fff') + dot(13, -10, 3) + dot(58, 6, 3)
    return b + g(h, hx, hy, 1, r)
def cow(): return goat('#f4efe6', True, True)
def shark():
    return path('M-210,-90 L-150,-5 L-205,60 L-120,18 Z', '#8796a6') + path('M-10,-50 L-40,-115 L55,-52 Z', '#8796a6') + path('M-160,0 Q-20,-85 130,-45 Q200,-22 220,0 Q150,42 40,48 Q-70,48 -160,0 Z', '#8796a6') + path('M30,40 L-20,98 L75,45 Z', '#8796a6') + ''.join(line([(90 + k * 12, -16), (86 + k * 12, 16)], 3) for k in range(4)) + circ(165, -16, 7, '#fff') + dot(166, -16, 4)
def bat():
    b = ''
    for s in (-1, 1): b += path(f'M{s*18},-25 Q{s*90},-95 {s*210},-60 Q{s*190},-10 {s*175},40 Q{s*135},5 {s*110},52 Q{s*75},18 {s*45},60 Q{s*35},35 {s*15},40 Z', '#5a4038') + line([(s * 30, -28), (s * 120, -62), (s * 110, 52)], 3)
    return b + el(0, 8, 32, 58, '#a8622f') + path('M-22,-62 L-20,-98 L-4,-74 Z', '#5a4038') + path('M22,-62 L20,-98 L4,-74 Z', '#5a4038') + circ(0, -55, 27, '#a8622f') + eye2(-58, 10, 5)
def flycrow():
    b = path('M-14,40 L-32,118 L32,118 L14,40 Z', '#22242c')
    for s in (-1, 1): b += path(f'M{s*12},-28 Q{s*80},-75 {s*200},-50 L{s*182},-28 L{s*196},-12 L{s*168},-4 L{s*174},16 L{s*140},16 L{s*136},36 Q{s*70},30 {s*14},38 Z', '#22242c') + ''.join(f'<path d="M{s*(50+k*35)},-28 L{s*(62+k*35)},20" stroke="#6b6f7c" stroke-width="3"/>' for k in range(3))
    return b + el(0, 5, 27, 55, '#33363f') + circ(0, -52, 22, '#22242c') + path('M-9,-68 L0,-100 L9,-68 Z', '#15161b')
def dolphin():
    return path('M-170,0 L-235,-48 L-215,0 L-235,42 Z', '#8d8f98') + path('M-180,0 Q-60,-72 70,-50 Q115,-40 125,-14 L232,-6 L232,6 L122,16 Q60,55 -40,42 Q-120,30 -180,0 Z', '#9a9ca6') + path('M-30,-56 L-50,-76 L0,-60 Z', '#8d8f98') + path('M40,30 L0,92 L75,66 L80,28 Z', '#8d8f98') + path('M232,0 L130,3', 'none', 3) + dot(104, -8, 5) + path('M58,-58 L74,-54', 'none', 6)
# ---------- people and things ----------
def child_back():
    """A child from behind: 7 neck bones, 12 + 5 in the back, and the joined ones at the bottom"""
    b = circ(-137, 96, 19, SKIN) + circ(137, 96, 19, SKIN) + path('M-48,-142 Q-118,-130 -124,-80 L-150,80 L-122,88 L-92,-40 Z', SKIN) + path('M48,-142 Q118,-130 124,-80 L150,80 L122,88 L92,-40 Z', SKIN)
    b += path('M-26,-190 L-26,-150 Q-90,-140 -92,-90 L-78,110 L-88,160 L88,160 L78,110 L92,-90 Q90,-140 26,-150 L26,-190 Z', SKIN)
    b += path('M-90,140 L-96,255 L-12,255 L0,205 L12,255 L96,255 L90,140 Z', '#3f7fc4')
    b += circ(0, -232, 54, SKIN) + path('M-56,-222 Q-64,-294 0,-292 Q64,-294 56,-222 Q40,-192 0,-190 Q-40,-192 -56,-222 Z', '#2b2330')
    y = -196
    for k in range(24):
        h, w = (9, 20) if k < 7 else (11, 26) if k < 19 else (14, 34)
        b += f'<rect x="{-w/2}" y="{y}" width="{w}" height="{h-1}" rx="4" fill="{BONE}" stroke="{INK}" stroke-width="2.5"/>'; y += h + 2
    return b + f'<path d="M-20,{y} L20,{y} L4,{y+40} L-4,{y+40} Z" fill="{BONE}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
def hand(rot=0, sleeve='#2f8f7a'):
    """A closed hand that points up, its wrist below"""
    b = rect(-24, 34, 48, 62, sleeve, 6) + rect(-30, -28, 60, 66, SKIN, 22) + ''.join(line([(-14 + k * 14, -26), (-14 + k * 14, 0)], 3) for k in range(3)) + el(-32, 4, 11, 22, SKIN, -18)
    return f'<g transform="rotate({rot})">{b}</g>'
def person(shirt, hair='short', s=1, face=True):
    b = rect(-34, 70, 30, 125, '#4b5a86', 8) + rect(4, 70, 30, 125, '#4b5a86', 8) + rect(-44, -45, 88, 130, shirt, 24) + rect(-66, -35, 24, 95, SKIN, 12) + rect(42, -35, 24, 95, SKIN, 12)
    if hair == 'bun': b += circ(0, -142, 17, '#2b2330')
    b += circ(0, -85, 42, SKIN) + path('M-43,-88 Q-40,-134 0,-132 Q40,-134 43,-88 Q20,-112 0,-112 Q-20,-112 -43,-88 Z', '#2b2330')
    return b + dot(-14, -82, 5) + dot(14, -82, 5) + path('M-13,-62 Q0,-52 13,-62', 'none', 3)
def straw(n, L, gap=8, h=24):
    w = (L - gap * (n - 1)) / n; b = ''
    for k in range(n):
        x = -L / 2 + k * (w + gap); b += rect(x, -h / 2, w, h, '#fff', 4)
        m = max(1, int(w // 34))
        b += ''.join(f'<path d="M{x+w*(j+.5)/m-6},{h/2-2} l12,{-h+4}" stroke="#2fa79b" stroke-width="8"/>' for j in range(m))
    return b
def wool(L): return f'<line x1="{-L/2}" y1="0" x2="{L/2}" y2="0" stroke="#7a4fb0" stroke-width="6" stroke-linecap="round"/>'
def tumbler(): return path('M-62,-100 L-48,90 Q0,104 48,90 L62,-100 Z', '#c3ccd8') + el(0, -100, 62, 15, '#dde4ec') + path('M-40,-70 L-32,70', 'none', 7, '#f2f6fa')
def scissors(): return line([(-20, 30), (40, -60)], 9) + line([(20, 30), (-40, -60)], 9) + f'<circle cx="-30" cy="48" r="20" fill="none" stroke="#d8402f" stroke-width="10"/><circle cx="30" cy="48" r="20" fill="none" stroke="#d8402f" stroke-width="10"/>'
def pencil_paper(): return rect(-50, -60, 100, 120, '#fff', 4) + ''.join(line([(-34, -36 + k * 22), (20, -36 + k * 22)], 2) for k in range(4)) + g(rect(-50, -8, 88, 16, '#f2b73c', 2) + poly([(38, -8), (58, 0), (38, 8)], '#f3ddb5'), 30, 20, 1, -50)
def tape(): return circ(0, 0, 40, '#e9d6a0') + circ(0, 0, 22, BG) + path('M30,26 L78,40', 'none', 12, '#e9d6a0')
def ball(): return ''.join(f'<ellipse cx="0" cy="0" rx="46" ry="{r}" transform="rotate({a})" fill="{"#a784cf" if k == 0 else "none"}" stroke="#7a4fb0" stroke-width="4"/>' for k, (r, a) in enumerate([(46, 0), (18, 30), (32, 30), (20, -50)])) + path('M30,36 Q70,60 96,36', 'none', 5, '#7a4fb0')
def things(items):
    b, n = '', len(items); cols = 3 if n <= 6 else 4
    for k, (d, s) in enumerate(items):
        x, y = 800 / cols * (k % cols + .5), 125 + 275 * (k // cols); b += g(d, x, y)
        for j, t in enumerate(s.split('|')): b += lab(x, y + 128 + j * 30, t, 25)
    return b
def mat(x, y, w, h, s, size=27):
    b = rect(x, y, w, h, '#fff', 6)
    for j, t in enumerate(s.split('|')): b += lab(x + w / 2, y + 44 + j * 32, t, size)
    return b
DOUGH = '#ecd9ac'
# ---------- intro and cards ----------
save('hook', '<rect width="800" height="330" fill="#f7c58a"/><rect y="330" width="800" height="270" fill="#7fb6c9"/>', path('M-10,330 Q100,318 200,330 T400,330 T600,330 T810,330', 'none'),
     g(bat(), 215, 160, .85), g(flycrow(), 595, 160, .85), lab(215, 290, 'bat'), lab(595, 296, 'crow'), g(dolphin(), 215, 450, .8), g(fish(), 620, 450, .58), lab(235, 570, 'river dolphin'), lab(600, 570, 'fish'))
def back(blank): return g(child_back(), 400, 318) + tags([(560, 158, 'neck', 411, 150, 'r'), (560, 290, 'backbone', 414, 262, 'r'), (240, 330, 'one vertebra', 386, 328, 'l'), (560, 430, 'hips', 470, 440, 'r')], blank)
save('expl.0', back(False)); save('ws.ws-core.6', back(True))
def necks(bones):
    b = path('M150,600 Q150,470 232,455 L232,360 L312,360 L312,455 Q394,470 394,600 Z', '#e0635a') + rect(238, 340, 68, 122, SKIN, 10) + circ(272, 270, 84, SKIN) + path('M186,276 Q180,176 272,178 Q364,176 358,276 Q330,222 272,222 Q214,222 186,276 Z', '#2b2330') + dot(246, 272, 7) + dot(298, 272, 7) + path('M248,310 Q272,328 296,310', 'none')
    b += path('M500,600 L572,150 L650,150 L700,600 Z', '#e9b452') + ''.join(el(x, y, r, r * .8, '#a8672c') for x, y, r in ((560, 330, 13), (652, 260, 13), (545, 470, 15), (672, 420, 15), (678, 540, 17), (528, 560, 15)))
    b += line([(592, 92), (588, 52)], 8) + line([(620, 92), (622, 52)], 8) + dot(588, 48, 10) + dot(622, 48, 10) + path('M560,112 Q600,74 650,100 L724,148 Q742,176 712,184 L630,182 Q560,180 560,112 Z', '#e9b452') + path('M566,104 L520,86 L548,126 Z', '#e9b452') + dot(636, 122, 7) + dot(718, 160, 4)
    if bones:
        b += ''.join(rect(252, 346 + k * 16, 40, 13, BONE, 4) for k in range(7)) + ''.join(rect(588, 192 + k * 57, 46, 50, BONE, 10) for k in range(7))
        b += lab(112, 400, '7 bones') + lab(450, 300, '7 bones')
    else: b += lab(112, 420, '?', 70, col=RED) + lab(450, 330, '?', 70, col=RED)
    return b
save('expl.0.0', necks(True)); save('setup.a2.0', necks(False))
def spine(x, y, a, n, da, hw, hh, front, backg, spike=True):
    """Bones of a back seen from the side (front on the right), from the bottom up; each one is tipped da degrees more"""
    b = pads = ''; prev = None
    for k in range(n):
        t = math.radians(a + k * da); ux, uy = math.cos(t), math.sin(t); vx, vy = math.sin(t), -math.cos(t)  # u to the front, v up
        if prev:
            fx, fy, bx, by, pvx, pvy = prev; x0, y0 = fx + pvx * front, fy + pvy * front; x, y = x0 - ux * hw + vx * hh, y0 - uy * hw + vy * hh
            pads += poly([(fx, fy), (bx, by), (x - ux * hw - vx * hh, y - uy * hw - vy * hh), (x + ux * hw - vx * hh, y + uy * hw - vy * hh)], PAD)
        P = lambda u, v: (x + ux * u * hw + vx * v * hh, y + uy * u * hw + vy * v * hh)
        if spike: b += poly([P(-1, .5), P(-1.9, .1), P(-1.9, -.5), P(-1, -.4)], '#efe3c4')
        b += poly([P(-1, -1), P(1, -1), P(1, 1), P(-1, 1)], BONE); prev = (*P(1, 1), *P(-1, 1), vx, vy)
    return pads + b, prev
s1, _ = spine(200, 440, 0, 3, 0, 72, 34, 26, 26); s2, _ = spine(540, 440, 0, 3, 10, 72, 34, 10, 34)
save('expl.1', lab(200, 90, 'standing straight'), lab(580, 90, 'bending forward'), s1, s2, lab(70, 530, 'back', 25), lab(290, 530, 'front', 25), lab(420, 530, 'back', 25), lab(640, 530, 'front', 25),
     ptr(330, 395, 262, 393), lab(338, 403, 'soft pad', 25, 'start'), ptr(330, 338, 262, 346), lab(338, 344, 'bone', 25, 'start'), ptr(694, 372, 616, 392), lab(720, 332, 'squeezed', 24), lab(720, 360, 'thinner', 24))
s1, _ = spine(150, 530, 0, 19, 0, 20, 9, 5, 5, False); s2, _ = spine(330, 530, 0, 19, 6.5, 20, 9, 3, 6, False)
save('expl.1.0', s1, s2, lab(150, 50, 'straight', 27), lab(520, 130, 'bent forward', 27), lab(540, 500, 'Each bone is tipped only', 25), lab(540, 532, 'a little more than the last.', 25))
def topview():
    return path('M-36,-36 L-120,-70 L-128,-40 L-60,10 Z', '#efe3c4') + path('M36,-36 L120,-70 L128,-40 L60,10 Z', '#efe3c4') + path('M-22,-62 L-12,-150 L12,-150 L22,-62 Z', '#efe3c4') + circ(0, -14, 64, '#efe3c4') + el(0, 78, 88, 66, BONE) + circ(0, -14, 34, '#4b4350') + circ(0, -14, 21, '#f6c744')
b = ''.join(path(f'M520,{150+k*82} L430,{170+k*82} L430,{188+k*82} L520,{192+k*82} Z', '#efe3c4') for k in range(5)) + '<rect class="o" x="522" y="88" width="32" height="460" fill="#f6c744"/>'
b += ''.join(rect(556, 138 + k * 82, 104, 58, BONE, 10) + (rect(558, 198 + k * 82, 100, 20, PAD, 8) if k < 4 else '') + path(f'M508,{150+k*82} L508,{192+k*82}', 'none') for k in range(5))
save('expl.2', b, g(topview(), 200, 290), lab(200, 92, 'one bone, seen from above', 25), lab(590, 52, 'five bones from the side,', 25), lab(590, 80, 'cut open', 25), ptr(200, 490, 200, 284), lab(200, 520, 'hole, with the', 25), lab(200, 550, 'spinal cord inside', 25), ptr(470, 568, 538, 540), lab(462, 578, 'spinal cord', 25, 'end'))
def prawn():
    b = ''.join(line([(-40 + k * 26, 20), (-56 + k * 26, 84)], 4) for k in range(5)) + path('M118,-34 Q190,-90 226,-40', 'none', 3) + path('M118,-28 Q200,-40 222,20', 'none', 3)
    b += poly([(-142, 70), (-190, 82), (-168, 112), (-176, 142), (-126, 112)], '#e8743b')
    for k, (x, y, r) in enumerate([(-138, 72, 24), (-128, 34, 30), (-100, -2, 36), (-60, -24, 41), (-14, -32, 45)]): b += circ(x, y, r, '#f2975a' if k % 2 else '#f4a86f')
    return b + path('M-14,-78 Q90,-84 150,-32 Q90,16 -10,14 Q20,-32 -14,-78 Z', '#f2975a') + dot(106, -42, 8)
save('expl.3.0', g(fish(bones=True), 225, 260, .85), g(prawn(), 585, 270, .88), lab(225, 90, 'fish'), lab(600, 90, 'prawn'), lab(225, 440, 'hard bones inside', 27), lab(600, 440, 'hard shell outside,', 27), lab(600, 474, 'no bones inside', 27))
save('expl.3.1', lab(400, 62, '20 kinds of animals'), *[circ(160 + 120 * (k % 5), 145 + 92 * (k // 5), 34, '#e0635a' if k == 7 else '#fff') for k in range(20)], dot(210, 508, 16, '#e0635a'), lab(240, 517, 'has a backbone', 27, 'start'), circ(210, 556, 15, '#fff'), lab(240, 565, 'no backbone', 27, 'start'))
def ar(d): return f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="9" stroke-linecap="round"/>'
def head(x, y, r): return f'<g transform="translate({x} {y}) rotate({r})"><path d="M0,-17 L30,0 L0,17 Z" fill="{BLUE}"/></g>'
save('expl.4.0', '<rect width="800" height="600" fill="#dcedf5"/>', g(fish(gills=True), 340, 300, 1.35), ar('M770,300 L672,300'), head(676, 300, 180), ar('M428,400 Q405,450 360,486'), head(364, 482, 138), ar('M428,200 Q405,150 360,114'), head(364, 118, 222),
     lab(700, 262, 'water in', 27), lab(300, 530, 'water out', 27), lab(300, 92, 'water out', 27), ptr(560, 480, 502, 330), lab(570, 510, 'red gills', 27), ptr(560, 120, 436, 262), lab(570, 106, 'flap, drawn open', 27))
def fishlab(blank): return g(fish(), 400, 300, 1.15) + tags([(600, 130, 'gill flap', 528, 262, 'r'), (250, 110, 'fin', 400, 190, 'l'), (540, 490, 'scales', 400, 330, 'r'), (200, 480, 'tail', 160, 330, 'l')], blank)
save('expl.4.1', fishlab(False)); save('ws.ws-stretch.6', fishlab(True))
eggs = ''.join(circ(x, y, 23, '#e6f3f4') + dot(x, y, 8) for x, y in [(-44, -30), (0, -46), (44, -28), (-60, 12), (-20, 2), (24, 6), (62, 14), (-34, 44), (10, 48), (48, 50)])
st = [(eggs, 130, 140, 'eggs in jelly'), (tadpole(), 400, 100, 'tadpole'), (tadpole(True), 670, 100, 'back legs grow'), (frog(1), 250, 410, 'tail gets shorter'), (frog(), 560, 410, 'grown frog')]
save('expl.5.0', '<rect width="800" height="308" fill="#dcedf5"/>', *[g(d, x, y, .9 if n else 1.1) + lab(x, 290 if y < 300 else 548, f'{n+1}. {s}', 26) for n, (d, x, y, s) in enumerate(st)], arrow(225, 150, 320, 150), arrow(480, 150, 575, 150), arrow(375, 400, 440, 400))
def crowlab(blank): return g(crow(), 400, 300, 1.05) + tags([(600, 110, 'beak', 600, 202, 'r'), (230, 130, 'feathers', 425, 232, 'l'), (200, 250, 'wing', 330, 330, 'l'), (560, 440, 'legs', 433, 430, 'r')], blank)
save('expl.8.0', crowlab(False)); save('ws.ws-challenge.7', crowlab(True))
save('expl.9.0', '<rect y="500" width="800" height="100" fill="#cfd8a4"/>', g(goat('#a9744c'), 430, 285, 1.4), g(goat('#d9b48a', False, False, 'suck'), 245, 432, .68), lab(560, 560, 'mother goat'), lab(215, 560, 'kid'))
web = lambda x, y, r: g(path('M-20,0 Q-34,48 -30,60 L-10,50 L4,64 L16,50 L34,58 Q32,40 20,0 Z', '#4a3b33'), x, y, 1, r)
save('expl.10', web(480, 205, 200), web(480, 372, -20), web(290, 215, 160), web(290, 362, 20), path('M250,262 Q120,200 90,288 Q120,376 250,314 Z', '#6b4a33'), el(390, 288, 180, 92, '#7c573c'), path('M520,232 Q600,226 622,256 Q716,232 730,288 Q716,344 622,320 Q600,350 520,344 Z', '#7c573c'), path('M622,254 Q716,232 730,288 Q716,344 622,322 Q636,288 622,254 Z', '#5d6470'), circ(590, 258, 7, '#fff'), dot(591, 258, 4), circ(590, 318, 7, '#fff'), dot(591, 318, 4), dot(700, 276, 4), dot(700, 300, 4),
     *[f'<path d="M{270+k%9*30},{235+k//9*26} l-10,7" stroke="#4a3323" stroke-width="3"/>' for k in range(45)], ptr(390, 130, 390, 212), lab(390, 116, 'fur'), ptr(680, 160, 680, 250), lab(680, 146, 'flat beak'), ptr(290, 480, 286, 410), lab(290, 510, 'webbed foot'), ptr(130, 160, 130, 250), lab(130, 146, 'flat tail'))
rows = [('Fish', 'scales|(most)', 'gills', 'soft eggs in|water (most)', 'no', '#cfe2f2'), ('Amphibians', 'bare,|damp skin', 'gills, later|lungs and skin', 'soft eggs in|water (most)', 'no', '#d5e8c4'), ('Reptiles', 'dry scales', 'lungs', 'eggs on land|(most)', 'no', '#ecdcb9'), ('Birds', 'feathers', 'lungs', 'eggs with a|hard shell', 'no', '#f6cfc8'), ('Mammals', 'hair or fur', 'lungs', 'born, not in|eggs (most)', 'yes', '#fbe5a0')]
X = [10, 168, 322, 500, 676, 790]
b = ''.join(lab((X[k] + X[k + 1]) / 2, 40 if '|' in s else 54, s.split('|')[0], 23) + (lab((X[k] + X[k + 1]) / 2, 68, s.split('|')[1], 23) if '|' in s else '') for k, s in enumerate(['Group', 'What covers|the body', 'Breathes|with', 'How babies|start', 'Mother’s|milk?']))
for r, row in enumerate(rows):
    y = 86 + r * 101; b += rect(10, y, 780, 95, row[5], 6)
    for k in range(5):
        p = row[k].split('|'); b += ''.join(lab((X[k] + X[k + 1]) / 2, y + (56 if len(p) == 1 else 42 + 30 * j), t, 23) for j, t in enumerate(p))
save('expl.11.0', b, *[f'<line x1="{x}" y1="86" x2="{x}" y2="585" stroke="{INK}" stroke-width="2"/>' for x in X[1:5]])
tips = [('shark', g(shark(), 0, 0, .26)), ('sardine', g(fish(), 0, 0, .25)), ('frog', g(frog(), 0, 0, .4)), ('cow', g(cow(), 0, 0, .24)), ('lizard', g(lizard(scales=False), 0, 0, .3)), ('crocodile', g(lizard('#6f8a4a', 50, False), 0, 0, .29)), ('crow', g(crow(), 0, -6, .24))]
Y = [75 + 74 * k for k in range(7)]; tw = lambda *p: f'<polyline points="{" ".join(f"{a},{c}" for a, c in p)}" fill="none" stroke="#8a5a36" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>'
b = ''; cur, nx = (Y[5] + Y[6]) / 2, [430, 350, 275, 205, 140, 75]
b += tw((530, Y[5]), (nx[0], Y[5]), (nx[0], Y[6]), (530, Y[6]))
for n, k in enumerate((4, 3, 2, 1, 0), 1): b += tw((530, Y[k]), (nx[n], Y[k]), (nx[n], cur), (nx[n - 1], cur)); cur = (Y[k] + cur) / 2
b += tw((nx[5], cur), (30, cur))
save('expl.12', b, *[g(d, 595, Y[k]) + lab(660, Y[k] + 9, s, 25, 'start') for k, (s, d) in enumerate(tips)], arrow(190, 568, 480, 568), lab(180, 577, 'long ago', 25, 'end'), lab(492, 577, 'today', 25, 'start'))
# ---------- things needed ----------
save('flow.a1', g(person('#e0635a'), 280, 333, 1.1), g(person('#2f8f7a', 'bun'), 520, 275, 1.4), lab(280, 592, 'you'), lab(520, 592, 'a grown-up'))
save('flow.e1', things([(straw(1, 210), 'a straight straw'), (ball(), 'wool'), (tape(), 'sticky tape'), (g(tumbler(), 0, 0, .9), 'a steel tumbler'), (scissors(), 'scissors'), (pencil_paper(), 'pencil and paper')]))
cards = ''.join(rect(-88 + k % 6 * 30, -55 + k // 6 * 40, 24, 32, '#fff', 3) for k in range(18))
save('flow.e2', *[g(d, x, y) + lab(x, y + 138, s, 25) for d, x, y, s in [(cards, 200, 140, '18 small cards'), (''.join(g(rect(-14, -60, 28, 110, c, 4) + poly([(-14, -60), (0, -88), (14, -60)], c), -84 + k * 42, 10) for k, c in enumerate(['#3f7fc4', '#5fae4a', BROWN, RED, '#f6c744'])), 600, 140, '5 crayons'), (''.join(rect(-70 + k * 12, -66 + k * 10, 96, 96, '#fff', 3) for k in range(5)), 200, 420, '5 sheets for mats'), (pencil_paper(), 600, 420, 'pencil and paper')]])
band = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="22" fill="none" stroke="{c}" stroke-width="7"/>' for x, y, c in ((-26, -20, RED), (28, 0, BLUE), (-10, 34, '#5fae4a')))
bits = rect(-70, -40, 46, 30, '#f09ab0', 4) + circ(36, -24, 28, '#fff') + rect(-40, 14, 80, 44, '#c99b62', 2)
use = [(straw(8, 180, 6), '8 pieces|of straw'), (ball(), 'wool'), (band, 'rubber bands'), (tape(), 'sticky tape'), (bits, 'eraser, cotton,|cardboard'), (el(0, 15, 60, 38, DOUGH), 'dough')]
coin = circ(0, 0, 38, '#c3ccd8') + lab(0, 13, '₹1', 32)
save('flow.c1', things(use + [(coin, 'one-rupee|coin'), (g(tumbler(), 0, 0, .8), 'steel|tumbler')])); save('setup.c1.1', things(use))
# ---------- steps ----------
save('setup.e1.1', *[g(wool(500) + straw(n, 430), 440, 110 + k * 105) + lab(110, 119 + k * 105, f'{n} piece' + 's' * (n > 1), 27) for k, n in enumerate((1, 2, 4, 8))], lab(400, 560, 'Which one will go round best?', 30))
save('setup.e1.2', g(tumbler(), 400, 290, 2.1), g(wool(420) + straw(1, 300, h=26), 400, 300), g(hand(68), 158, 306, 1.1), g(hand(-68), 642, 306, 1.1), curve('M130,215 Q160,130 270,120'), curve('M670,215 Q640,130 530,120'), lab(400, 556, 'Pull both ends softly round to the back.', 30))
b = rect(40, 40, 720, 520, '#fff', 4) + ''.join([line([(40, 150 + k * 102), (760, 150 + k * 102)], 3) for k in range(4)] + [line([(x, 40), (x, 560)], 3) for x in (200, 390, 590)])
for x, s in ((120, 'Pieces'), (295, 'How many|touch'), (490, 'Fingers in|the gap'), (675, 'Shape')):
    p = s.split('|'); b += ''.join(lab(x, (105 if len(p) == 1 else 90) + 32 * j, t, 27) for j, t in enumerate(p))
save('setup.e1.4', b, *[lab(120, 211 + k * 102, str(n), 32) for k, n in enumerate((1, 2, 4, 8))])
save('setup.e2.1', *[rect(40 + k * 250, 150, 220, 170, '#fff', 10) + ''.join(lab(150 + k * 250, 225 + 38 * j, t, 29) for j, t in enumerate(s.split('|'))) for k, s in enumerate(['Where do|they live?', 'How do|they move?', 'What covers|the body?'])], lab(400, 440, 'Which clue keeps the groups', 30), lab(400, 480, 'together best?', 30))
pile = ''.join(g(rect(-46, -30, 92, 60, '#ffe9b8', 5), 400 + k * 5, 505 - k * 5, 1, k * 3 - 4) for k in range(5)) + lab(540, 514, '18 cards, mixed', 26, 'start')
save('setup.e2.3', *[mat(30 + k * 250, 60, 240, 350, s, 28) for k, s in enumerate(['Swims', 'Walks,|crawls or|hops', 'Flies'])], pile)
save('setup.e2.4', *[mat(8 + k * 158, 60, 152, 350, s, 25) for k, s in enumerate(['Fins and|wet scales', 'Smooth or|damp skin', 'Dry scales|or a shell', 'Feathers', 'Hair or fur'])], pile)
save('setup.e2.5', rect(40, 150, 300, 220, '#fff', 8), lab(190, 240, 'Who drank', 30), lab(190, 280, 'mother’s milk?', 30), arrow(355, 260, 480, 260), mat(510, 110, 250, 310, 'Hair or fur', 30), lab(400, 510, 'Move them all to this mat.', 30))
def rings(r, step, col): return ''.join(f'<ellipse cx="0" cy="{k*step}" rx="{r*(.55 if k%2 else 1)}" ry="{r}" fill="none" stroke="{INK}" stroke-width="15"/><ellipse cx="0" cy="{k*step}" rx="{r*(.55 if k%2 else 1)}" ry="{r}" fill="none" stroke="{col}" stroke-width="9"/>' for k in range(7))
save('setup.a2.2', line([(120, 50), (680, 50)], 7), line([(260, 50), (260, 66)], 3), line([(540, 50), (540, 66)], 3), g(rings(21, 32, '#e0635a'), 260, 88), g(rings(41, 66, '#e9b452'), 540, 108), rect(190, 330, 140, 52, '#fff'), lab(260, 366, 'Me', 30), rect(620, 270, 160, 52, '#fff'), lab(700, 306, 'Giraffe', 30))
def backbone(n=16, w=20): return ''.join(line([(k * w, -8), (k * w - 12, -44 + k)], 3) + line([(k * w, 8), (k * w - 12, 44 - k)], 3) + rect(k * w - 8, -9, 16, 18, BONE, 4) for k in range(n))
save('setup.a3.0', el(400, 430, 350, 130, '#dde4ec'), el(400, 425, 290, 98, '#eef2f6'), g(path('M-190,0 Q-90,-70 60,-52 Q160,-30 190,0 Q160,30 60,52 Q-90,70 -190,0 Z', '#c98345') + circ(150, -10, 9, '#fff') + dot(150, -10, 5), 400, 430), g(poly([(330, 0), (385, -42), (372, 0), (385, 42)], '#c98345') + line([(300, 0), (345, 0)], 8) + backbone(), 445, 395, .95, -141), g(hand(120), 175, 150, 1.1), lab(560, 130, 'Hold the tail and', 29), lab(560, 168, 'lift slowly.', 29))
save('setup.a3.1', el(400, 430, 330, 110, '#dde4ec'), el(400, 425, 270, 82, '#eef2f6'), g(backbone(20, 20), 210, 250), g(hand(70), 165, 262, 1.1), g(hand(-70), 642, 262, 1.1), curve('M240,160 Q205,170 190,205'), curve('M560,160 Q595,170 610,205'), lab(400, 90, 'Bend it a little, very slowly.', 30))
z = [(-170, 0, -28), (-128, -4, 35), (-88, 6, -20), (-46, 2, 48), (-6, 4, -35), (38, 0, 12), (82, 4, -42), (122, 0, 30)]
save('setup.c1.0', '<rect y="330" width="800" height="270" fill="#e3b27c"/>', f'<polyline points="{" ".join(f"{400+x*1.5},{410+y*1.5}" for x, y, _ in z)}" fill="none" stroke="#7a4fb0" stroke-width="6"/>', *[g(straw(1, 42, h=18), 400 + x * 1.5, 410 + y * 1.5, 1.5, r) for x, y, r in z], lab(400, 200, '8 pieces on loose wool', 30))
tower = ''.join(g(straw(1, 34, h=20), 0, -18 - k * 37, 1, 90) for k in range(8))
save('setup.c1.2', rect(20, 40, 370, 520, '#fff', 10), rect(410, 40, 370, 520, '#fff', 10), lab(205, 90, 'Test 1: stand', 29), lab(595, 90, 'Test 2: bend', 29), el(205, 462, 80, 28, DOUGH), g(tower, 205, 455), el(205, 142, 32, 9, '#c3ccd8'), lab(250, 152, 'coin', 25, 'start'), lab(205, 535, 'Count to 10.', 27), g(tumbler(), 595, 290, 1.5), curve('M480,330 Q595,400 712,322'), lab(595, 535, 'Round the tumbler.', 27))
# the 20 game cards with their own photographs, so the picture names every photographer in its credit
import base64, json
UNIT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../content/units/sci/sci.animals.vertebrate-groups.L2.json')))
CARDS = [c['img']['src'] for c in next(x for x in UNIT['games'] if x['id'] == 'g1')['printables'][0]['items']]
photo = lambda src: 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../content', src), 'rb').read()).decode()
save('setup.g1.0', *[rect(14 + k % 5 * 156, 12 + k // 5 * 146, 148, 138, '#fff', 8) + f'<image x="{21 + k % 5 * 156}" y="{19 + k // 5 * 146}" width="134" height="124" preserveAspectRatio="xMidYMid slice" href="{photo(s)}"/>' for k, s in enumerate(CARDS)])
save('setup.g1.2', g(person('#2f8f7a', 'bun'), 290, 340, 1.5), rect(240, 330, 100, 130, '#ffe9b8', 8), lab(290, 405, '?', 46), g(hand(0), 232, 440, .8), g(hand(0), 352, 440, .8), rect(480, 110, 130, 80, '#fff', 30), lab(545, 161, 'Yes', 32), rect(600, 230, 130, 80, '#fff', 30), lab(665, 281, 'No', 32), lab(620, 420, 'Only yes or no!', 29), lab(290, 60, 'the keeper', 27))
save('setup.p1.0', *[lab(130, 99 + k * 100, s, 29) + g(wool(n * 42 + 40) + straw(n, n * 42, 6), 230 + n * 21, 90 + k * 100) for k, (s, n) in enumerate([('fish', 6), ('frog', 3), ('lizard', 8), ('bird', 5), ('person', 6)])], circ(690, 260, 82, DOUGH), lab(690, 385, 'dough', 29))
dfish = poly([(-60, 0), (-100, -34), (-100, 34)], DOUGH) + el(0, 0, 70, 36, DOUGH) + dot(44, -8, 5)
dbird = path('M-50,0 L-100,24 L-50,26 Z', DOUGH) + el(-8, 6, 54, 36, DOUGH) + circ(44, -28, 24, DOUGH) + path('M66,-32 L92,-24 L66,-18 Z', DOUGH) + dot(50, -32, 4)
dman = circ(0, -58, 24, DOUGH) + path('M-20,-34 L20,-34 L62,-4 L54,8 L22,-8 L24,70 L6,70 L0,24 L-6,70 L-24,70 L-22,-8 L-54,8 L-62,-4 Z', DOUGH) + dot(-8, -60, 3) + dot(8, -60, 3)
save('setup.p1.1', *[g(d, x, y, s) + lab(x, 300, t, 27) for d, x, y, s, t in [(dfish, 100, 190, .8, 'fish'), (frog(f=DOUGH), 250, 190, .75, 'frog'), (lizard(DOUGH, scales=False), 415, 190, .34, 'lizard'), (dbird, 570, 190, .8, 'bird'), (dman, 720, 190, 1, 'person')]], lab(400, 70, 'What does each one have on the outside?', 29),
     g(rect(-22, -44, 44, 88, BLUE, 10), 110, 430), lab(110, 520, 'pen cap', 27), path('M300,385 Q260,440 300,468 Q340,440 300,385 Z', '#8fc7e8'), lab(300, 520, 'water', 27), g(poly([(-50, 30), (-20, -40), (0, 20)], '#fff') + poly([(0, 30), (30, -34), (56, 26)], '#fff'), 500, 430), lab(500, 520, 'paper scraps', 27), *[path(f'M{660+k*16},390 Q{680+k*16},425 {660+k*16},465', 'none', 6, '#4b3a55') for k in range(5)], lab(695, 520, 'wool', 27))
save('ws.ws-core.2', circ(215, 290, 100, '#dde4ec'), circ(585, 290, 100, '#dde4ec'), lab(215, 300, 'tumbler', 27), lab(585, 300, 'tumbler', 27), lab(215, 540, '1 piece', 32), lab(585, 540, '8 pieces', 32))
save('ws.ws-challenge.3', circ(400, 280, 140, '#dde4ec'), lab(400, 290, 'tumbler', 29), lab(400, 550, '16 pieces', 32))
beads = lambda pts, r=8: f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{RED}" stroke-width="5"/>' + ''.join(circ(x, y, r, '#fff') for x, y in pts)
tb = lambda d, w, f: path(d, 'none', w + 7, INK) + path(d, 'none', w, f)
spine = [(round((1-t)**2*262 + 2*t*(1-t)*300 + t*t*478), round((1-t)**2*300 + 2*t*(1-t)*132 + t*t*176)) for t in [k / 15 for k in range(16)]]
save('term.0', rect(-10, 520, 820, 90, '#e0c9a0', 0), tb('M330,350 L338,510', 46, '#6a5a94'), tb('M292,350 L290,510', 46, '#7a69a8'), tb('M290,522 L318,522', 20, '#2b2330'), tb('M338,522 L366,522', 20, '#2b2330'),
     tb('M470,235 Q492,300 476,372', 28, '#d9822a'), circ(476, 384, 17, SKIN), path('M252,330 Q244,120 440,142 Q500,150 506,196 Q504,244 452,252 Q380,262 356,372 Q300,388 260,366 Z', '#f2963a'), tb('M490,190 L520,214', 30, SKIN), circ(560, 250, 58, SKIN),
     path('M505,262 Q490,196 552,190 Q612,188 620,236 Q588,222 560,240 Q552,290 528,300 Q510,288 505,262 Z', '#2b2330'), dot(592, 272, 5), path('M604,262 l14,14 l-14,4', 'none', 3), beads(spine, 9), ptr(210, 110, 296, 200), lab(190, 96, 'backbone', 32))
bk = rect(-34, 70, 30, 125, '#4b5a86', 8) + rect(4, 70, 30, 125, '#4b5a86', 8) + rect(-44, -45, 88, 130, '#f2963a', 24) + rect(-66, -35, 24, 95, SKIN, 12) + rect(42, -35, 24, 95, SKIN, 12) + rect(-14, -56, 28, 24, SKIN, 6) + circ(-42, -84, 9, SKIN) + circ(42, -84, 9, SKIN) + circ(0, -88, 42, '#2b2330')
save('term.2', rect(-10, 470, 820, 140, '#e9c27a', 0), rect(20, 70, 300, 200, '#bfe0f2', 20), g(fish('#f2a52c') + beads([(-150 + k * 25, round(-6 * math.sin(k / 10 * 3))) for k in range(11)], 9), 180, 170, .58), lab(170, 315, 'goldfish', 29),
     g(crow() + beads([(-96, 18), (-72, -8), (-46, -28), (-18, -42), (12, -52), (40, -62), (62, -78)], 10), 428, 365, .66), lab(425, 535, 'crow', 29), g(frog() + beads([(0, 48), (0, 30), (0, 12), (0, -6), (0, -24)], 7), 170, 420, .95), lab(170, 540, 'frog', 29),
     g(bk + beads([(0, -40 + k * 15) for k in range(8)], 6), 670, 250, 1.35), lab(670, 560, 'boy, from behind', 27), lab(560, 42, 'the backbone of each one', 27))
