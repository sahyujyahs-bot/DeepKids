"""Pictures for How animals send messages (L4), rewritten lesson: python3 rw_animal_communication_l4.py <out>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el
from l45_h4 import rect, path, dashed
from l5_two_strands import big

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SKY, PAPER, NIGHT, GRASS, EARTH = '#d6ecf7', '#fff6e0', '#1d2550', '#9cc870', '#c9a46b'
OR, BL, SKIN, SKIN2, HAIR = '#e2762a', '#2f7fc4', '#b9774a', '#8f5836', '#2a2033'
def save(k, *b): open(f'{OUT}/{k}.svg', 'w').write(wrap(''.join(b)))
def bg(f): return f'<rect x="-10" y="-10" width="820" height="620" fill="{f}"/>'
def at(b, x, y, s=1, rot=0, flip=False): return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">{b}</g>'
def W(x, y, s, size=27, col=INK, a='middle'): return big(x, y, s, size, col, a)
def arr(x1, y1, x2, y2, col=INK, w=5):
    t = math.atan2(y2 - y1, x2 - x1); h = 9 + w * 1.8
    p = [(x2, y2)] + [(x2 - h * math.cos(t + s * .5), y2 - h * math.sin(t + s * .5)) for s in (1, -1)]
    return f'<line x1="{x1}" y1="{y1}" x2="{x2 - h*.7*math.cos(t)}" y2="{y2 - h*.7*math.sin(t)}" stroke="{col}" stroke-width="{w}"/><polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in p)}" fill="{col}"/>'
def arcs(x, y, d, n=3, r0=26, gap=20, span=38, col=OR, w=5):
    o = ''
    for k in range(n):
        r = r0 + gap * k; a, b = math.radians(d - span), math.radians(d + span)
        o += f'<path d="M{x+r*math.cos(a):.1f},{y+r*math.sin(a):.1f} A{r},{r} 0 0 1 {x+r*math.cos(b):.1f},{y+r*math.sin(b):.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    return o
def ring(x, y, r, col=OR): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="4"/>'
def st(pts, col, w): return f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def limb(pts, col, w): return st(pts, INK, w + 7) + st(pts, col, w)

# ---------- animals, each drawn facing right round (0, 0)
def dog(col, growl=False, low=False):
    b = ''.join(limb([(x, 20), (x, 78)], col, 15) for x in (-62, -38, 34, 58))
    b += path('M-78,-6 Q-112,-22 -118,-62' if not low else 'M-76,8 Q-104,24 -84,56', 'none', 17, INK) + path('M-78,-6 Q-112,-22 -118,-62' if not low else 'M-76,8 Q-104,24 -84,56', 'none', 10, col)
    b += el(-4, 6, 82, 34, col) + path('M46,-4 L66,-62 L104,-50 L88,10 Z', col)
    b += path('M62,-80 Q84,-100 112,-84 L150,-66 Q158,-54 146,-46 L108,-38 Q74,-36 62,-80 Z', col)
    b += path('M70,-82 L66,-112 L92,-92 Z', col) + dot(108, -72, 4.5) + dot(151, -62, 7)
    b += (path('M116,-46 L150,-50 L147,-40 L118,-36 Z', '#fff', 3) + st([(124, -46), (128, -39), (133, -47), (138, -40), (143, -48)], INK, 2.5) + st([(99, -84), (115, -78)], INK, 4)) if growl else st([(122, -44), (146, -50)], INK, 3)
    return b
def moth(male=False, wings='#f3e7cd', A='#f3e7cd'):
    b = path('M-8,-6 Q-60,-78 -110,-52 Q-104,-8 -18,8 Z', wings) + path('M-12,4 Q-80,0 -92,40 Q-50,56 -8,16 Z', wings)
    b += st([(-96, -42), (-40, -14)], '#c9b48a', 3) + st([(-84, 34), (-30, 14)], '#c9b48a', 3)
    b += ''.join(st([(x, 8), (x + 6, 26), (x + 14, 30)], INK, 4) for x in (2, 14, 26))
    b += path('M34,-6 Q36,14 8,16 Q-30,20 ' + ('-52,12' if male else '-62,-14') + ' Q-30,-8 4,-12 Z', '#e9d7b0') + circ(40, 0, 13, '#e9d7b0') + dot(45, -2, 4)
    for dx, dy in ((34, -40), (52, -26)) if male else ((26, -28), (38, -20)):
        b += st([(44, -10), (44 + dx, -10 + dy)], A, 3)
        for t in range(1, 7) if male else range(1, 5):
            x, y = 44 + dx * t / 6.5, -10 + dy * t / 6.5; L = 11 if male else 5
            b += st([(x - L, y - L * .5), (x, y), (x + L * .5, y + L)], A, 2.5)
    return b
def frog(leg=False, sac=False, col='#7a5536'):
    b = ''
    if leg:
        b += limb([(-40, 10), (-84, -6), (-132, -28)], col, 12)
        b += path('M-132,-28 L-186,-66 Q-184,-42 -196,-34 Q-186,-22 -192,-4 Q-172,-8 -132,-20 Z', '#ffffff')
        b += st([(-134, -26), (-184, -62)], col, 4) + st([(-134, -25), (-194, -34)], col, 4) + st([(-134, -23), (-190, -7)], col, 4)
    else: b += path('M-58,24 Q-84,-16 -34,-18 Q-4,6 -34,30 Z', col) + limb([(-58, 28), (-14, 32)], col, 8)
    b += limb([(34, 10), (28, 34), (44, 38)], col, 9)
    b += path('M-56,24 Q-58,-20 4,-40 Q34,-60 64,-44 Q92,-30 84,-16 Q60,8 30,20 Q-10,34 -56,24 Z', col)
    b += path('M30,20 Q62,8 82,-16 Q60,-12 34,-2 Q16,10 30,20 Z', '#e8dcc0', 3)
    if sac: b += circ(66, 8, 25, '#ffffff')
    return b + circ(44, -48, 11, '#f0e0a0') + dot(46, -48, 5.5) + dot(78, -32, 2.5)
def bat(col='#7b5f86'):
    w = 'M-4,-4 Q-34,-78 -128,-62 Q-116,-38 -122,-12 Q-100,-22 -84,2 Q-62,-12 -46,16 Q-28,2 -6,16 Z'
    b = path(w, col) + at(path(w, col), 0, 0, 1, 24, True).replace('scale(-1 1)', 'scale(-.8 .9)')
    b += el(0, 8, 20, 32, '#9a7ca6') + path('M4,-32 L-4,-66 L18,-42 Z', '#c79bb0') + path('M20,-38 L30,-70 L38,-34 Z', '#c79bb0')
    return b + circ(20, -24, 19, '#9a7ca6') + dot(28, -28, 3.5) + path('M34,-18 L42,-14 L33,-10 Z', '#3a2030', 2)
def spider():
    b = ''
    for s in (-1, 1):
        for a, r in ((-62, 56), (-25, 52), (16, 52), (56, 58)):
            x, y = s * math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r
            b += st([(0, -8), (x * .6, y * .6 - 15), (x, y)], INK, 4.5)
    return b + el(0, 16, 15, 20, '#7b4a2c') + circ(0, -9, 10, '#5b3520')
def fly(): return el(0, 0, 15, 10, '#4a5560') + circ(16, -1, 8, '#b0413a') + path('M0,-4 Q-26,-26 -30,-8 Q-20,0 0,-4 Z', '#dfeaf2', 2.5) + ''.join(st([(x, 7), (x + 5, 18)], INK, 2.5) for x in (-6, 2, 10))
def lizard(fan=True):
    c = '#a9814f'; b = path('M-60,14 Q-120,24 -168,4 Q-120,2 -60,-6 Z', c)
    b += limb([(-44, 12), (-66, 34), (-50, 44)], c, 9) + limb([(24, 8), (36, 42), (52, 44)], c, 9)
    b += path('M-66,14 Q-30,24 24,12 L52,-20 Q60,-52 84,-50 L112,-40 Q118,-32 108,-28 L82,-22 Q60,10 30,20 Z', c)
    if fan: b += path('M100,-28 Q138,-6 106,30 Q72,48 44,10 Q62,-14 82,-24 Z', '#3b6fd0') + path('M92,-22 Q114,-4 96,18 Q76,28 60,6 Z', '#e8692c', 3)
    return b + dot(90, -41, 4)
def bird(body='#1f2030', eye='#d9302c', tail='long', beak='#cfd8b0', spots=False, mouth=False):
    t = {'long': 'M-40,10 L-132,50 L-126,66 L-30,28 Z', 'fork': 'M-40,8 L-128,30 L-144,20 L-120,50 L-132,74 L-104,58 L-30,28 Z'}[tail]
    b = path(t, body) + st([(-4, 32), (-6, 56)], INK, 4) + st([(12, 32), (14, 56)], INK, 4)
    b += path('M-50,10 Q-40,-28 16,-34 Q30,-68 60,-58 Q82,-46 70,-20 Q58,36 0,36 Q-40,36 -50,10 Z', body)
    b += path('M74,-50 L106,-50 L76,-40 Z', beak, 3) + path('M76,-36 L100,-24 L72,-30 Z', beak, 3) if mouth else path('M74,-48 L104,-36 L72,-32 Z', beak, 3)
    if spots: b += ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#f4ead2"/>' for x, y in ((-30, 4), (-12, -10), (-10, 12), (8, 0), (12, 20), (28, -14), (30, 8), (44, -6), (-70, 26), (-95, 38), (46, 14)))
    return b + circ(54, -44, 7, eye) + dot(55, -44, 3)
def monkey(call=False, col='#b9b3a8', face='#3a3238'):
    b = path('M-26,52 Q-76,60 -66,112', 'none', 13, INK) + path('M-26,52 Q-76,60 -66,112', 'none', 7, col)
    b += path('M-34,62 Q-44,-8 -4,-20 Q36,-8 32,62 Z', col) + limb([(20, 4), (34, 32), (22, 58)], col, 10) + limb([(-18, 4), (-28, 34), (-10, 58)], col, 10)
    b += circ(4, -42, 27, col) + circ(-22, -42, 9, face) + el(12, -38, 18, 20, face) + f'<circle cx="8" cy="-45" r="4" fill="#fff"/><circle cx="21" cy="-45" r="4" fill="#fff"/>' + dot(9, -45, 2) + dot(22, -45, 2)
    return b + (el(18, -28, 6, 8, '#d9605a') if call else st([(10, -29), (23, -29)], '#fff', 2.5))
def tiger(spray=False):
    c = '#ef9b3a'; b = ''.join(limb([(x, 20), (x, 92)], c, 20) for x in (-84, -56, 52, 80))
    T = 'M-104,-8 Q-136,-30 -124,-98 Q-120,-122 -104,-118' if spray else 'M-104,-2 Q-150,14 -166,56 Q-170,74 -154,78'
    b += path(T, 'none', 21, INK) + path(T, 'none', 14, c) + el(-4, 0, 110, 42, c) + circ(112, -32, 38, c) + circ(90, -64, 12, c) + circ(130, -66, 12, c)
    b += el(128, -18, 20, 14, '#fff') + dot(110, -40, 4.5) + dot(130, -40, 4.5) + poly([(122, -26), (136, -26), (129, -18)], '#c9605a')
    for x in range(-80, 70, 24): b += path(f'M{x},-38 Q{x+10},-14 {x-2},4 Q{x+4},-16 {x-6},-37 Z', INK, 1)
    for x in (-60, -12, 36): b += path(f'M{x},40 Q{x+6},22 {x-2},12 Q{x+14},24 {x+8},39 Z', INK, 1)
    return b + st([(104, -66), (108, -54)], INK, 4) + st([(118, -68), (118, -56)], INK, 4) + st([(82, -36), (94, -32)], INK, 4) + st([(82, -22), (94, -20)], INK, 4)
def dolphin(num=False, river=False):
    c = '#8fb2c6'; b = path('M-380,-10 Q-200,-120 20,-112 Q96,-106 118,-46 L214,-22 Q232,-12 214,0 L110,26 Q-60,120 -380,90 Z', c)
    return b + st([(110, -14), (212, -12)], INK, 4) + circ(74, -28, 8, '#fff') + dot(76, -28, 4) + path('M-64,-122 Q-50,-112 -34,-122', 'none', 7, INK)
def tree(x, y, h=300, w=56, leaves=True):
    b = path(f'M{x-w/2},{y} L{x-w/2+8},{y-h} L{x+w/2-8},{y-h} L{x+w/2},{y} Z', '#8a5f3c')
    return b + (el(x, y - h - 20, 130, 82, '#5d9a4c') if leaves else '')
def rock(x, y, w, h): return path(f'M{x-w},{y} Q{x-w*.8},{y-h} {x-w*.1},{y-h} Q{x+w*.85},{y-h*1.02} {x+w},{y} Z', '#6c6a78')
def moon(x=720, y=80): return circ(x, y, 34, '#f5e9b8')

# ---------- people: side view, facing right, head centre at (x, y)
def face(x, y, skin=SKIN, blind=False, shh=False, long=False, r=46, look=True):
    b = path(f'M{x-10},{y-r} Q{x-r-26},{y-20} {x-r+2},{y+86} L{x-2},{y+70} Z', HAIR) if long else ''
    b += circ(x, y, r, skin) + path(f'M{x+r-3},{y-4} L{x+r+13},{y+9} L{x+r-5},{y+14} Z', skin, 4) + path(f'M{x-r+1},{y+14} Q{x-r-8},{y-r-10} {x+6},{y-r-6} Q{x+r-2},{y-r+2} {x+r-4},{y-18} Q{x},{y-26} {x-18},{y+6} Z', HAIR)
    b += circ(x - 10, y + 8, 8, skin)
    b += rect(x - r + 2, y - 16, 2 * r - 2, 22, '#f2c043', 5) if blind else dot(x + 26, y - 3, 4.5)
    return b + (circ(x + 34, y + 25, 6, '#8a3630') if shh else st([(x + 20, y + 26), (x + 35, y + 25)], INK, 4))
def sitter(x, y, top='#2f9c8c', **k):
    b = limb([(x - 12, y + 190), (x + 88, y + 196), (x + 92, y + 300)], '#3f5aa6', 34) + path(f'M{x+74},{y+300} h36 q24,2 24,18 h-60 Z', INK)
    b += rect(x - 70, y + 214, 130, 14, '#a3713f', 4) + st([(x - 58, y + 230), (x - 58, y + 316)], '#7a5230', 9) + st([(x + 44, y + 230), (x + 44, y + 316)], '#7a5230', 9)
    b += rect(x - 14, y + 36, 24, 26, k.get('skin', SKIN), 4) + rect(x - 46, y + 54, 88, 152, top, 28)
    return b + face(x, y, **k)
def helper(x, y, top='#7a55b5', skin=SKIN2, hand=None):  # faces left
    b = limb([(x - 18, y + 210), (x - 20, y + 318)], '#3b3f63', 30) + limb([(x + 18, y + 210), (x + 20, y + 318)], '#3b3f63', 30)
    b += rect(x - 14, y + 36, 26, 28, skin, 4) + rect(x - 50, y + 56, 100, 166, top, 28) + at(face(0, 0, skin, long=True), x, y, 1, 0, True)
    return b
def plate(x, y): return el(x, y, 10, 62, '#dfe5ec') + el(x - 1, y, 4, 42, '#b8c2cc')
def kid(x, y, s=1, top='#2f9c8c', towel=False, arms='down', back=False, skin=SKIN, hair='short', dress=False, legs='#3f5aa6'):  # front view, head centre (x, y)
    b = ''.join(limb([(q, 150), (q, 226)], skin if dress else legs, 20) for q in (-16, 16))
    b += ''.join(path(f'M{q-14},226 h28 v12 h-32 Z', INK) for q in (-16, 18))
    A = {'down': [[(-40, 62), (-58, 104), (-54, 142)], [(40, 62), (58, 104), (54, 142)]], 'up': [[(-38, 62), (-76, 20), (-70, -52)], [(38, 62), (76, 20), (70, -52)]], 'book': [[(-40, 62), (-54, 104), (-16, 118)], [(40, 62), (54, 104), (20, 112)]], 'one': [[(-40, 62), (-58, 104), (-54, 142)], [(38, 62), (76, 30), (74, -40)]]}[arms]
    b += path('M-36,46 Q0,36 36,46 L' + ('58,178 L-58,178' if dress else '40,160 L-40,160') + ' Z', top)
    for p in A: b += limb(p, top, 17) + circ(*p[-1], 11, skin)
    if hair == 'long': b += path('M-38,-8 Q-50,60 -30,64 L30,64 Q50,60 38,-8 Z', HAIR)
    if hair == 'plaits': b += limb([(-34, 10), (-42, 66)], HAIR, 9) + limb([(34, 10), (42, 66)], HAIR, 9)
    b += rect(-10, 28, 20, 20, skin, 4) + circ(0, 0, 36, skin if not back else HAIR)
    if not back: b += path('M-37,2 Q-40,-44 0,-42 Q40,-44 37,2 Q20,-22 0,-24 Q-20,-22 -37,2 Z', HAIR) + dot(-13, 4, 4) + dot(13, 4, 4) + path('M-10,17 Q0,25 10,17', 'none', 3.5, INK)
    if towel: b += path('M-26,40 Q0,58 26,40 L32,92 L18,92 L14,58 Q0,64 -14,58 L-18,92 L-32,92 Z', '#fff', 3.5)
    return at(b, x, y, s)
def note(x, y, w, h): return rect(x, y, w, h, '#fffdf4', 10)
def table(x, y, cols, rows, rh=72, hh=58, size=26):
    w = sum(c[1] for c in cols); b = note(x, y, w, hh + rh * len(rows)) + f'<rect x="{x+3}" y="{y+3}" width="{w-6}" height="{hh-3}" fill="#dfeaf7" rx="8"/>'; cx = x
    for n, (t, cw) in enumerate(cols):
        b += W(cx + cw / 2, y + hh / 2 + 9, t, size)
        if n: b += st([(cx, y), (cx, y + hh + rh * len(rows))], INK, 3)
        cx += cw
    for r, t in enumerate(rows): b += st([(x, y + hh + rh * r), (x + w, y + hh + rh * r)], INK, 3) + W(x + cols[0][1] / 2, y + hh + rh * r + rh / 2 + 9, t, size)
    return b
def lab(x, y, s, f, col=INK, size=27): w = len(s) * size * .56 + 20; return f'<rect x="{x-w/2}" y="{y-size}" width="{w}" height="{size+12}" rx="8" fill="{f}"/>' + W(x, y, s, size, col)
def box(x, y): return rect(x, y, 34, 34, '#fff', 5)

# ---------- things
def t_note(): return rect(-46, -62, 92, 124, '#fffdf4', 6) + f'<rect x="-46" y="-62" width="14" height="124" fill="#d9503c"/>' + ''.join(st([(-22, y), (36, y)], '#9ab8d6', 3) for y in range(-36, 50, 20))
def t_pencil(): return at(path('M-62,-10 h100 l26,10 l-26,10 h-100 Z', '#f2c043') + poly([(50, -5), (64, 0), (50, 5)], INK) + rect(-66, -10, 14, 20, '#e58a9a', 3), 0, 0, 1, -30)
def t_cloth(f='#f2c043'): return path('M-70,-40 Q-20,-58 26,-42 Q56,-36 70,-48 L64,44 Q20,30 -16,46 Q-44,54 -66,42 Z', f) + st([(-40, -38), (-36, 36)], '#c9962a', 3) + st([(24, -34), (20, 30)], '#c9962a', 3)
def t_plate(): return circ(0, 0, 62, '#dfe5ec') + circ(0, 0, 46, '#eef2f6')
def t_spoon(): return at(st([(-4, 0), (70, 0)], INK, 13) + st([(-4, 0), (70, 0)], '#dfe5ec', 7) + el(-26, 0, 28, 18, '#dfe5ec'), 0, 0, 1, -35)
def t_chair(): return rect(-34, -66, 68, 62, '#b97d46') + rect(-42, -4, 84, 16, '#b97d46', 4) + st([(-34, 14), (-34, 64)], '#7a5230', 10) + st([(34, 14), (34, 64)], '#7a5230', 10)
def t_string(c): return path('M-60,-10 Q-30,-40 0,-10 T60,-10', 'none', 9, INK) + path('M-60,-10 Q-30,-40 0,-10 T60,-10', 'none', 5, c)
def t_clove(): return at(rect(-34, -6, 54, 12, '#6b3d22', 5) + circ(28, 0, 14, '#7d4a2a') + st([(24, -16), (34, -22)], INK, 5) + st([(24, 16), (34, 22)], INK, 5), 0, 0, 1, -20)
def t_bottle(): return rect(-18, -70, 36, 26, '#4a6d9c', 4) + path('M-20,-44 h40 l16,24 v80 h-72 v-80 Z', '#eef6fa') + rect(-30, 0, 60, 30, '#fff', 3)
def t_clock(frac=0, r=62):
    b = circ(0, 0, r, '#fffdf4')
    if frac >= 1: b += f'<circle r="{r-6}" fill="#f6c58f"/>'
    elif frac: a = frac * 2 * math.pi; q = r - 6; b += f'<path d="M0,0 L0,{-q} A{q},{q} 0 {int(frac>.5)} 1 {q*math.sin(a):.1f},{-q*math.cos(a):.1f} Z" fill="#f6c58f"/>'
    return b + ''.join(st([(math.sin(k*math.pi/6)*r*.84, -math.cos(k*math.pi/6)*r*.84), (math.sin(k*math.pi/6)*r*.74, -math.cos(k*math.pi/6)*r*.74)], INK, 4) for k in range(12)) + dot(0, 0, 6)
def t_ruler(): return at(rect(-80, -14, 160, 28, '#f2d27a', 3) + ''.join(st([(x, -14), (x, -3)], INK, 2.5) for x in range(-70, 80, 14)), 0, 0, 1, -18)
def t_radio(): return rect(-58, -36, 116, 76, '#3d6c8c') + circ(-24, 4, 22, '#dfe5ec') + rect(12, -18, 34, 16, '#f5e9b8', 3) + circ(28, 18, 8, '#dfe5ec') + st([(40, -36), (62, -78)], INK, 4)
def t_torch(): return at(rect(-60, -14, 76, 28, '#d9503c', 5) + poly([(16, -16), (44, -28), (44, 28), (16, 16)], '#4a5560'), 0, 0, 1, -20)
def t_paper(): return rect(-54, -38, 108, 76, '#eceae2', 3) + W(0, -14, 'NEWS', 24) + ''.join(st([(-42, y), (42, y)], '#9a978c', 3) for y in (0, 12, 24))
def t_tumbler(): return path('M-32,-46 h64 l-8,92 h-48 Z', '#dfe5ec') + el(0, -46, 32, 9, '#b8c2cc')
def t_squares(): return ''.join(rect(-88 + 46 * (n % 4), -44 + 48 * (n // 4), 38, 38, '#fffdf4', 3) for n in range(8))
def flat(k, things):
    n = len(things); rows = [things] if n < 4 else [things[:(n + 1) // 2], things[(n + 1) // 2:]]; b = bg(PAPER) + rect(30, 40, 740, 520, '#ead2a0', 18)
    for r, row in enumerate(rows):
        for c, (t, lab) in enumerate(row):
            x = 400 + (c - (len(row) - 1) / 2) * (720 / len(row)); y = 270 if len(rows) == 1 else 160 + 255 * r
            b += at(t, x, y) + W(x, y + 110, lab, 24)
    save(k, b)

P, N = t_pencil(), t_note()
flat('flow.a1', [(rect(-74, -66, 148, 120, '#bfe3f5', 4) + st([(0, -66), (0, 54)], INK, 6) + rect(-86, 54, 172, 12, '#a3713f', 3), 'a window'), (N, 'notebook page'), (P, 'pencil')])
flat('flow.a2', [(t_string('#d9503c') + at(t_string('#3d7fc4'), 0, 28) + at(t_string('#4a9a4a'), 0, 56), '3 pieces of string'), (at(t_chair(), -66, 0, .7) + at(t_chair(), 0, 0, .7) + at(t_chair(), 66, 0, .7), '3 chairs'), (P, 'pencil')])
flat('flow.a3', [(t_cloth(), 'bright cloth'), (N, 'notebook page'), (P, 'pencil')])
flat('flow.c1', [(t_torch(), 'torch'), (circ(0, 0, 44, '#d98a8a') + ''.join(path(f'M-40,{y} Q0,{y-26} 40,{y}', 'none', 3) for y in (-8, 10, 26)), 'string, 5 m'), (t_cloth(), 'bright cloth'), (t_chair(), 'chair'), (at(t_plate(), -24, 0, .8) + at(t_spoon(), 50, 0, .8), 'plate, spoon'), (t_paper(), 'old paper'), (t_radio(), 'music')])
flat('flow.e1', [(t_squares(), '8 paper squares'), (t_bottle(), 'vinegar'), (t_clove(), '1 clove'), (t_spoon(), 'steel spoon'), (at(t_plate(), -26, 0, .8) + at(t_plate(), 26, 12, .8), '2 plates'), (t_cloth(), 'cloth'), (P, 'pencil'), (t_clock() + st([(0, 0), (0, -38)], INK, 5) + st([(0, 0), (22, 12)], INK, 6), 'clock')])
flat('flow.e2', [(t_plate(), 'steel plate'), (t_cloth(), 'cloth'), (t_ruler(), 'ruler'), (P, 'pencil'), (N, 'notebook page')])
flat('flow.p1', [(N, 'notebook page'), (P, 'pencil'), (t_cloth(), 'bright cloth'), (t_spoon(), 'spoon'), (t_tumbler(), 'steel tumbler')])

# ---------- opening, story
forest = bg('#f3e3b8') + ''.join(rect(x, 60, 26, 380, '#c7a877', 2) for x in (30, 690, 750)) + f'<rect x="-10" y="430" width="820" height="180" fill="{EARTH}"/>'
save('hook', forest, tree(170, 470, 330, 84), at(tiger(True), 462, 420, 1.2), ''.join(dot(x, y, 5, '#3d8f9c') for x, y in ((296, 308), (278, 318), (262, 306), (246, 320), (230, 312), (284, 296), (252, 296))), W(430, 580, 'She sprays her smell on the tree.', 30))
save('intro', forest, tree(190, 470, 330, 84), path('M172,300 Q196,286 216,302 Q222,350 206,372 Q196,356 188,370 Q172,340 172,300 Z', '#5a3a20', 3), dashed([(330, 260), (214, 318)]), W(340, 250, 'her smell on the bark', 28, a='start'), at(tiger(), 560, 430, .85), arr(690, 560, 770, 560), W(530, 570, 'She has walked on.', 28))
save('summary', bg(NIGHT), moon(), path('M60,420 Q240,300 520,400 Q300,520 60,420 Z', '#5d9a4c'), st([(80, 418), (500, 402)], '#3f7434', 5), at(moth(), 300, 360, 1.25, 0, True), at(moth(True), 640, 440, 1.25, 0, True), st([(540, 490), (800, 500)], '#7a5230', 24))
def stream(): return bg('#8fbf7a') + ''.join(el(x, y, 90, 70, f) for x, y, f in ((60, 60, '#5d9a4c'), (230, 30, '#4f8a44'), (420, 50, '#6aa858'), (600, 24, '#4f8a44'), (760, 70, '#5d9a4c'))) + path('M300,130 Q420,110 500,130 L700,610 L40,610 Z', '#dff0f8', 4) + ''.join(path(f'M{x},{y} q26,-14 52,0 t52,0', 'none', 4, '#8fbcd4') for x, y in ((330, 190), (280, 280), (400, 340), (220, 420), (430, 470), (200, 540), (400, 570))) 
NE = dict(top='#d9503c', hair='plaits', dress=True); AU = dict(top='#3f8f5f', hair='long', dress=True, skin=SKIN)
save('story.0', stream(), rock(150, 470, 130, 60), rock(650, 440, 130, 60), kid(150, 200, .95, towel=True, **NE), kid(650, 160, 1.05, arms='book', **AU), at(t_note(), 652, 284, .5), rock(400, 300, 50, 40), lab(150, 560, 'Nethra', '#fffdf4'), lab(645, 540, 'Sudha Chikkamma', '#fffdf4'))
save('story.3', stream(), rock(230, 590, 190, 90), rock(640, 300, 90, 40), path('M100,290 Q230,330 360,290 L366,216 Q230,262 94,216 Z', '#ffffff'), kid(230, 290, .95, arms='up', **NE), path('M163,240 Q100,190 60,236 L74,300 Q110,262 163,250 Z', '#fff') + path('M297,240 Q360,190 400,236 L386,300 Q350,262 297,250 Z', '#fff'), kid(640, 110, .62, **AU))
WET = bg('#cfe6f0') + ''.join(path(f'M{x},{y} q30,-16 60,0 t60,0', 'none', 5, '#ffffff') for x in range(-20, 800, 130) for y in (60, 120, 180, 560))
save('story.2', WET, rock(400, 610, 340, 210), at(frog(sac=True), 380, 340, 2.2), W(400, 570, 'The skin under his chin swells when he calls.', 27, '#fff'))
save('story.4', WET, rock(420, 610, 350, 210), at(frog(leg=True), 500, 350, 1.9), W(420, 570, 'one back leg stretched out, toes spread', 27, '#fff'))
save('expl.6.0', WET, rock(420, 610, 350, 210), at(frog(leg=True, sac=True), 500, 350, 1.9), W(250, 170, 'white skin between the toes', 27), dashed([(190, 182), (166, 216)]), W(420, 570, 'He calls, and he spreads his foot.', 27, '#fff'))

# ---------- cards
g1 = f'<rect x="-10" y="400" width="820" height="210" fill="{GRASS}"/>'
save('expl.0.0', bg(SKY), g1, at(dog('#c98a4f', True), 190, 340, 1.15), el(300, 436, 42, 12, '#e9c98c') + dot(290, 434, 4, '#a8783a') + dot(312, 437, 4, '#a8783a'), at(dog('#8a7466', low=True), 640, 340, 1.05, 0, True), arr(385, 250, 475, 250, OR, 8), W(430, 190, 'signal:', 28, OR), W(430, 222, 'her growl', 28, OR), W(180, 500, 'sender', 32), W(180, 540, 'She has the roti.', 26), W(640, 500, 'receiver', 32), W(630, 540, 'He hears it, backs away.', 24))
def ant(): 
    b = ''.join(st([(0, 2), (x * .6, -13), (x, 18)], INK, 3) for x in (-26, -14, 4)) + ''.join(st([(0, 2), (x * .5 + 2, -9), (x, 19)], INK, 3) for x in (14, 28))
    return b + el(-26, 0, 20, 12, '#5b3520') + el(0, 0, 11, 8, '#5b3520') + circ(20, -2, 10, '#5b3520') + st([(26, -8), (36, -20), (46, -12)], INK, 3)
def quad(parts):
    b = bg(PAPER)
    for n, (f, body, lab) in enumerate(parts):
        x, y = 16 + 392 * (n % 2), 14 + 292 * (n // 2)
        b += rect(x, y, 376, 280, f, 14) + at(body, x + 188, y + 118) + W(x + 188, y + 258, lab, 27)
    return b
save('expl.1', quad([('#f6e2b0', ''.join(dot(x, 42, 5, OR) for x in range(-160, 170, 26)) + ''.join(at(ant(), x, 20, 1.1) for x in (-120, 0, 120)), 'smell: an ant trail'), ('#dff0cf', el(-10, 74, 130, 26, '#9a948c') + at(lizard(), 0, 20, 1.15), 'sight: a throat fan'), (SKY, st([(-170, 66), (170, 66)], '#7a5230', 12) + at(bird(mouth=True), -30, 8, 1) + arcs(70, -40, -10, 3), 'sound: a koel calls'), ('#f8dccf', at(monkey(col='#b08a5f', face='#dba88a'), -52, 10, 1.1) + at(monkey(col='#b08a5f', face='#dba88a'), 62, 10, 1.1, 0, True) + limb([(-28, 18), (26, 14)], '#b08a5f', 11), 'touch: grooming')]))
nose = path('M-16,-76 Q-24,-10 -48,24 Q-56,58 -18,54 Q0,68 18,54 Q56,58 48,24 Q24,-10 16,-76', SKIN) + el(-18, 42, 9, 6, '#5a3020') + el(18, 42, 9, 6, '#5a3020')
eye = path('M-92,0 Q0,-82 92,0 Q0,70 -92,0 Z', '#fff') + circ(0, -4, 34, '#6b3d22') + dot(0, -4, 16) + dot(8, -12, 5, '#fff') + path('M-96,-50 Q0,-112 92,-52', 'none', 12, HAIR)
ear = path('M34,66 Q-4,92 -14,48 Q-60,6 -38,-46 Q-8,-96 40,-64 Q72,-30 46,8 Q30,34 34,66 Z', SKIN) + path('M-20,-34 Q12,-72 36,-36 Q44,-8 18,10 Q-2,26 8,46', 'none', 5) 
hand = ''.join(limb([(x, 20), (x * 1.25, y)], SKIN, 19) for x, y in ((-36, -42), (-12, -66), (13, -64), (37, -44))) + limb([(40, 54), (78, 12)], SKIN, 20) + path('M-50,6 Q0,-8 50,6 L42,84 L-38,84 Z', SKIN)
save('term.2', quad([('#f6e2b0', nose, 'smell'), ('#dff0cf', eye, 'sight'), (SKY, ear, 'sound'), ('#f8dccf', hand, 'touch')]))
ante = ''.join(st([(0, 60), (s * 24, 0), (s * 62, -48)], INK, 5) + ''.join(st([(s * (14 + 9 * k), 24 - 14 * k), (s * (30 + 9 * k), 22 - 14 * k)], INK, 3) + st([(s * (14 + 9 * k), 24 - 14 * k), (s * (8 + 9 * k), 6 - 14 * k)], INK, 3) for k in range(5)) for s in (-1, 1)) + circ(0, 74, 20, '#e9d7b0') + dot(-8, 70, 4) + dot(8, 70, 4)
skin = path('M-140,20 Q0,-6 140,20 V74 H-140 Z', SKIN) + ''.join(path(f'M{x},{14-abs(x)*-.06} Q{x+6},-24 {x+22},-40', 'none', 3.5) for x in range(-110, 120, 36))
save('expl.1.0', quad([('#f6e2b0', at(nose, -84, 0, .9) + at(ante, 80, 0, 1), 'smell: nose or antennae'), ('#dff0cf', eye, 'sight: eyes'), (SKY, ear, 'sound: ears'), ('#f8dccf', skin, 'touch: skin and hairs')]))
night = bg(NIGHT)
def drift(pts): return ''.join(dot(x, y, 6, '#ffd257') for x, y in pts)
D = [(250 + 21 * k, 262 + 34 * math.sin(k * 1.9) + k * 2) for k in range(13)]
save('expl.2.0', night, path('M10,370 Q150,280 290,360 Q150,440 10,370 Z', '#5d9a4c'), at(moth(), 130, 320, 1.15, 0, True), st([(530, 372), (800, 372)], '#7a5230', 24), at(moth(True), 660, 320, 1.15, 0, True), drift(D), arr(270, 130, 500, 130, '#bfe0f5', 7), W(385, 108, 'the wind blows this way', 27, '#fff'), arr(620, 440, 520, 440, OR, 7), W(600, 488, 'He walks against the wind.', 27, '#fff'), W(150, 488, 'female', 30, '#fff'), W(400, 560, 'yellow dots: her pheromone', 27, '#ffd257'))
save('term.3', night, path('M90,420 Q270,300 450,400 Q270,510 90,420 Z', '#5d9a4c'), at(moth(), 270, 360, 1.6, 0, True), drift([(430 + 24 * k, 306 + 40 * math.sin(k * 1.7)) for k in range(14)]), arr(480, 180, 680, 180, '#bfe0f5', 7), W(580, 155, 'wind', 30, '#fff'), W(560, 470, 'yellow dots: her pheromone', 27, '#ffd257'))
b = st([(60, 480), (700, 200)], INK, 15) + st([(60, 480), (700, 200)], '#b08a5f', 8)
for k in range(13):
    x, y = 105 + 45 * k, 460 - 19.7 * k; L = 120 - abs(k - 6) * 9
    b += st([(x, y), (x + L * .25, y - L)], '#7a5a3a', 5) + st([(x, y), (x + L * .62, y + L * .78)], '#7a5a3a', 5)
save('expl.2.1', bg(PAPER), b, ''.join(circ(x, y, 9, '#ffd257') for x, y in ((210, 340), (262, 350), (330, 260), (408, 300), (452, 210), (560, 190), (350, 440), (470, 380), (590, 330), (130, 400))), W(210, 60, 'one antenna of the male', 28), dashed([(330, 72), (500, 190)]), W(480, 540, 'yellow dots: pheromone caught on the hairs', 26))
def bark(x): return rect(x, 320, 320, 130, '#8a5f3c', 10) + ''.join(path(f'M{x+20},{y} q70,-16 140,0 t140,0', 'none', 4, '#6b4528') for y in (360, 392, 424))
b = bg(SKY) + bark(50) + bark(430)
for x, y in ((90, 306), (150, 308), (100, 210), (150, 160), (210, 236), (255, 190), (300, 130), (330, 220), (200, 110)): b += circ(x, y, 7, '#ffd257')
for x, y in ((130, 290), (180, 215), (235, 285), (285, 245)): b += arr(x, y, x + 14, y - 46, BL, 4)
for k in range(9): b += circ(464 + 31 * k, 306, 14, '#c9762a')
save('expl.3.0', b, circ(600, 200, 14, '#c9762a') + arr(594, 280, 598, 228, BL, 4), W(210, 54, 'light molecules', 30), W(590, 54, 'heavy, oily molecules', 30), W(210, 500, 'Most have left already.', 27), W(590, 500, 'Most are still on the bark.', 27), W(400, 565, 'Brown: bark of a tree. Dots drawn much too big.', 25))
def eyeliz(x, y, s=1, fl=True): return at(lizard(False), x, y, s, 0, fl)
save('expl.4.0', bg('#fbe9b5'), ''.join(f'<rect x="-10" y="{y}" width="820" height="{h}" fill="#d9b67a"/>' for y, h in ((200, 92), (500, 120))), st([(0, 300), (800, 300)], INK, 4), at(lizard(), 180, 150, .9), eyeliz(630, 150, .9), arr(300, 118, 530, 118, OR, 6), W(415, 60, 'She sees him.', 28), W(400, 262, 'Light goes straight to her eyes.', 27), at(lizard(), 180, 450, .9), rock(405, 500, 70, 160), eyeliz(630, 450, .9), st([(300, 418), (336, 418)], OR, 6), st([(328, 404), (344, 432)], '#c0392b', 7), st([(344, 404), (328, 432)], '#c0392b', 7), W(620, 352, 'She sees only the rock.', 27), W(400, 565, 'The rock stops the light.', 27))
b = bg(SKY) + f'<rect x="-10" y="470" width="820" height="140" fill="{GRASS}"/>' + ''.join(ring(400, 300, r) for r in (95, 165, 235, 305, 375)) + tree(585, 500, 330, 50, False)
for x, y, fl in ((120, 340, False), (700, 360, True), (250, 130, False)): b += at(monkey(), x, y, .85, 0, fl)
save('expl.7.0', b, at(monkey(True), 400, 320, 1.15), lab(400, 505, 'She barks.', GRASS, INK, 30), lab(690, 535, 'behind a tree', GRASS), lab(400, 580, 'Orange rings: the sound goes out on all sides.', GRASS))
b = bg(PAPER) + W(400, 50, 'How many times the air shakes in 1 second', 30) + arr(50, 480, 770, 480, INK, 5) + W(70, 575, 'slow shaking: low sound', 25, a='start') + W(740, 575, 'fast: high sound', 25, a='end')
for x, t in ((100, '14'), (215, '20'), (540, '20,000'), (710, '120,000')): b += st([(x, 470), (x, 492)], INK, 4) + W(x, 522, t, 25)
b += rect(100, 380, 150, 50, '#9aa3b5', 8) + W(262, 414, 'elephant rumbles', 26, a='start') + rect(215, 240, 325, 50, '#f0b878', 8) + W(378, 274, 'what human ears hear', 26) + rect(540, 110, 170, 50, '#a78bc0', 8) + W(625, 96, 'bat calls', 26)
b += dashed([(215, 294), (215, 470)]) + dashed([(540, 164), (540, 470)]) + W(128, 200, 'infrasound', 27, BL) + W(128, 230, 'too low for us', 24, BL) + W(655, 250, 'ultrasound', 27, BL) + W(655, 280, 'too high for us', 24, BL)
save('expl.8.0', b)
SEA = bg('#7fc0de')
def dol(c='#7d9fb5'): 
    return path('M-110,10 Q-60,-52 20,-46 Q62,-44 76,-18 L112,-8 Q116,2 104,6 L70,12 Q0,54 -110,10 Z', c) + path('M-106,10 L-154,-22 L-140,10 L-156,40 Z', c) + path('M-20,-46 L-44,-84 L10,-48 Z', c) + path('M14,26 L-8,66 L40,24 Z', c) + dot(56, -18, 4.5) + st([(74, 2), (106, 0)], INK, 3)
wav = 'q16,-44 32,0 t32,0 q20,-70 40,0'
save('expl.9', SEA, at(dol(), 220, 200, 1.25), path('M400,190 ' + wav, 'none', 7, '#fff'), W(600, 270, 'her own whistle', 28, '#fff'), at(dol('#8f8fb0'), 220, 420, 1.25), path('M400,410 ' + wav, 'none', 7, '#fff'), W(600, 490, 'a friend copies it', 28, '#fff'), W(400, 560, 'White line: how the whistle goes up and down.', 27))
def web(cx, cy, R=250):
    A = [math.radians(a) for a in range(0, 360, 45)]; b = ''.join(st([(cx, cy), (cx + R * math.cos(a), cy + R * math.sin(a))], '#8a8fa0', 3) for a in A)
    return b + ''.join(st([(cx + r * math.cos(a), cy + r * math.sin(a)) for a in A + A[:1]], '#8a8fa0', 2.5) for r in range(70, R, 45))
wv = [(400 + math.cos(-math.pi/4) * r + math.sin(r / 5) * 6 * .7, 290 + math.sin(-math.pi/4) * r + math.sin(r / 5) * 6 * .7) for r in range(30, 205, 3)]
save('expl.10.0', bg(PAPER), web(400, 290), st(wv, '#d9302c', 5), at(spider(), 400, 290, 1.1), at(fly(), 540, 152, 1.5), W(665, 120, 'fly', 30), W(660, 226, 'shaking', 27, '#d9302c', 'start') + W(660, 256, 'thread', 27, '#d9302c', 'start') + dashed([(652, 226), (500, 204)], '#d9302c'), W(400, 585, 'The spider feels it with her feet.', 28))
def shout(y, wx, t1, t2, c):
    b = f'<rect x="-10" y="{y+118}" width="820" height="30" fill="{GRASS}"/>' + at(face(0, 0, shh=True), 70, y + 30, .9) + rect(38, y + 76, 60, 44, c, 10) + rect(wx, y - 50, 30, 168, '#b0715a', 2)
    return b + arr(140, y, wx - 10, y, OR, 6) + arr(wx - 10, y + 46, 140, y + 46, BL, 6) + W((140 + wx) / 2, y + 92, t1, 26) + W(wx + 44, y + 20, t2, 27, a='start')
b = bg(SKY) + shout(150, 330, '34 metres', 'Echo after one fifth of a second', '#2f9c8c').replace('Echo after one fifth of a second', 'echo comes back after') + W(374, 205, 'one fifth of a second', 27, a='start')
b += shout(430, 590, '170 metres', 'echo after', '#d9503c') + W(634, 485, '1 second', 27, a='start')
save('expl.11.0', b, W(160, 50, 'Orange: the shout.', 27, OR, 'start') + W(440, 50, 'Blue: the echo.', 27, BL, 'start'))
save('expl.12', night, at(bat(), 180, 290, 1.25), at(moth(), 640, 300, 1, 0, True), arcs(230, 262, 0, 5, 50, 40, 26), arcs(590, 290, 180, 4, 40, 34, 20, '#7cc4f2'), W(330, 130, 'orange: her call going out', 28, '#ffb27a'), W(470, 450, 'blue: the echo coming back', 28, '#9ad4f7'), W(180, 410, 'bat', 30, '#fff'), W(650, 400, 'moth', 30, '#fff'))
def bt(y, x, d, t): return at(bat(), 120, y, .8) + at(moth(), x, y, .62, 0, True) + arr(190, y - 32, x - 52, y - 32, '#ffb27a', 5) + arr(x - 52, y + 2, 190, y + 2, '#9ad4f7', 5) + W((190 + x - 50) / 2, y - 50, d, 26, '#fff') + W(x - 50, y + 84, t, 26, '#fff', 'end' if x > 500 else 'middle')
save('expl.12.0', night, W(400, 50, 'How long does the echo take?', 30, '#fff'), bt(190, 410, '1 m 70 cm', '10 thousandths of a second'), st([(40, 310), (760, 310)], '#6a73a8', 3), bt(430, 670, '3 m 40 cm', '20 thousandths of a second'), W(400, 575, 'Orange: call. Blue: echo.', 26, '#fff'))
mud = bg('#b08a5a')
gr = path('M-250,0 Q-120,-92 30,-74 Q92,-70 108,-22 L300,-26 Q312,-18 300,-8 L112,12 Q20,76 -130,50 Q-210,34 -250,0 Z', '#9b9aa0') + path('M-240,2 L-318,-40 L-296,4 L-314,52 Z', '#9b9aa0') + path('M-80,-70 L-110,-92 L-24,-80 Z', '#9b9aa0') + path('M30,40 L-24,118 L76,104 L72,30 Z', '#9b9aa0') + dot(86, -28, 3.5) + st([(108, -8), (298, -16)], INK, 3) + ''.join(st([(x, -18), (x + 3, -9)], '#fff', 3) for x in range(190, 296, 13))
save('expl.13', mud, at(gr, 370, 300, 1.15), W(250, 120, 'a tiny eye', 28), dashed([(330, 116), (464, 258)]), W(620, 210, 'a long, thin snout', 28), dashed([(640, 222), (650, 266)]), W(400, 540, 'Ganges river dolphin, in muddy water', 30))
melon = '<ellipse cx="80" cy="-68" rx="30" ry="25" fill="#f5dd8a" stroke="#2b2440" stroke-width="3"/>'; jaw = path('M206,0 L112,20 Q60,40 -20,34', 'none', 15, '#f5dd8a')
inside = dolphin() + melon + jaw + path('M-48,-112 Q-34,-76 6,-70', 'none', 6, '#5a7286') + circ(18, -68, 12, '#e8593b') + circ(-34, 32, 12, '#3a5fa8')
save('expl.13.0', bg('#cfe8f4'), at(inside, 330, 320, 1.25), arr(470, 222, 700, 190, OR, 6), W(700, 168, 'clicks go out', 27, OR, 'end'), arr(760, 400, 614, 336, BL, 6), W(790, 440, 'echoes come in', 27, BL, 'end'), W(190, 70, 'Clicks are made here.', 27), dashed([(250, 84), (348, 222)]), W(520, 110, 'lump of fat', 27), dashed([(480, 122), (434, 206)]), W(560, 515, 'fat in the lower jaw', 27), dashed([(500, 488), (474, 358)]), W(200, 515, 'ear, deep inside', 27), dashed([(250, 488), (284, 378)]), W(110, 150, 'blowhole', 27) + dashed([(180, 148), (250, 166)]) )
def num(x, y, n): return circ(x, y, 24, '#fff') + W(x, y + 10, n, 30)
save('ws.ws-stretch.14', bg('#cfe8f4'), at(inside, 330, 320, 1.25), num(300, 90, '1'), dashed([(306, 114), (348, 222)]), num(480, 110, '2'), dashed([(470, 132), (434, 206)]), num(520, 500, '3'), dashed([(512, 476), (480, 358)]))
save('ws.ws-core.13', bg('#fffdf4'), at(bat(), 150, 300, 1), at(moth(A=INK), 660, 300, 1, 0, True), W(150, 430, 'bat', 30), W(660, 430, 'moth', 30), W(400, 560, 'Draw the call and the echo between them.', 27))
Y, NO = '#3c9a4a', '#cf4436'
b = bg(PAPER) + note(20, 30, 760, 540); xs = [20, 150, 300, 465, 635, 780]
for n, (a, c) in enumerate((('works in', 'the dark'), ('goes round', 'corners'), ('stays after', 'she has left'), ('gets there', 'at once'))): m = (xs[n + 1] + xs[n + 2]) / 2; b += W(m, 78, a, 24) + W(m, 108, c, 24)
for x in xs[1:-1]: b += st([(x, 30), (x, 570)], INK, 3)
for r, (t, m) in enumerate((('smell', 'yyyn'), ('sight', 'nnny'), ('sound', 'yyny'), ('touch', 'ynny'))):
    y = 130 + 110 * r; b += st([(20, y), (780, y)], INK, 3) + W(85, y + 65, t, 30)
    for n, v in enumerate(m): b += W((xs[n + 1] + xs[n + 2]) / 2, y + 66, 'yes' if v == 'y' else 'no', 30, Y if v == 'y' else NO)
save('expl.14', b)
pud = night + f'<rect x="-10" y="420" width="820" height="190" fill="#3a4a3a"/>' + el(390, 470, 150, 34, '#4f78a8')
save('expl.15.0', pud, ''.join(ring(440, 420, r, '#ffb27a') for r in (70, 140, 210, 280)), at(frog(sac=True, col='#8a6a48'), 380, 440, 1.1), at(frog(col='#a5845c'), 690, 470, .95, 0, True), at(bat(), 130, 180, 1), lab(380, 550, 'He calls.', '#3a4a3a', '#fff'), lab(680, 550, 'a female frog', '#3a4a3a', '#fff'), W(92, 300, 'hungry bat', 28, '#fff'), W(560, 60, "orange rings: his call", 27, '#ffb27a'))
tm = path('M-14,-44 Q16,-54 22,-12 L16,58 Q0,70 -16,58 L-22,-12 Z', '#e8dcc0') + st([(0, -40), (0, 60)], INK, 3) + ''.join(dot(x, y, 4.5) for x, y in ((-10, -14), (10, -6), (-9, 14), (9, 24), (-7, 40))) + circ(0, -52, 11, '#c9762a') + st([(-4, -62), (-16, -80)], INK, 3) + st([(4, -62), (16, -80)], INK, 3)
save('expl.15.1', night, moon(), at(bat(), 210, 190, 1.15), arcs(260, 170, 10, 4, 44, 32, 26, '#ffb27a'), dashed([(520, 200), (540, 320)], '#fff'), arr(540, 300, 548, 350, '#fff', 5), at(tm, 560, 430, 1.1, 180), W(240, 330, "bat's call", 28, '#ffb27a'), W(480, 560, 'The tiger moth drops with folded wings.', 27, '#fff'))
def meer(): return ''.join(limb([(x, 20), (x + 8, 44)], '#d2b184', 7) for x in (-30, -16, 22, 34)) + path('M-40,8 Q-74,0 -92,-18', 'none', 7, INK) + el(0, 4, 46, 20, '#d2b184') + circ(50, -14, 17, '#d2b184') + dot(54, -18, 6, '#3a2a20') + path('M62,-14 L76,-8 L62,-4 Z', '#d2b184', 3) + circ(40, -28, 5, '#3a2a20')
grub = path('M-20,6 Q-14,-14 4,-10 Q24,-8 22,8 Q0,18 -20,6 Z', '#fbe9c0') + dot(18, 2, 3)
sand = lambda y: f'<rect x="-10" y="{y}" width="820" height="100" fill="#e2b06a"/>'
b = bg('#fbe9c8') + sand(210) + sand(510) + st([(-10, 300), (810, 300)], INK, 4) + st([(30, 130), (210, 120)], '#7a5230', 12)
b += at(bird(tail='fork', beak='#3a3a44', mouth=True), 130, 76, .8) + arcs(222, 40, 10, 3, 14, 16) + el(700, 232, 62, 20, '#6b4528') + at(meer(), 560, 200, .9) + at(meer(), 420, 200, .9) + at(grub, 300, 238, 1) + W(40, 285, '1', 32) + W(520, 90, 'False alarm! They run to their hole.', 26) + W(300, 280, 'dropped grub', 24) + W(700, 282, 'hole', 24)
b += at(bird(tail='fork', beak='#3a3a44'), 330, 460, 1) + at(grub, 448, 428, .9) + el(700, 532, 62, 20, '#6b4528') + W(40, 585, '2', 32) + W(400, 370, 'The drongo takes the grub.', 27)
save('expl.16.0', b)

# ---------- steps
def q(k, *b): save('setup.' + k, bg(PAPER), *b)
def page(title): return note(90, 40, 620, 520) + W(400, 90, title, 30)
q('a1.2', table(110, 60, [('channel', 250), ('how many?', 330)], ['smell', 'sight', 'sound', 'touch'], 92, 70, 30), W(400, 560, 'Write the number of strokes in each row.', 27))
q('a2.3', W(210, 70, 'wind', 36), W(590, 70, 'fly', 36), st([(400, 40), (400, 400)], '#c9b48a', 4), ''.join(st([(x, 250), (x + 300, 250)], INK, 9) + st([(x, 250), (x + 300, 250)], c, 5) for x, c in ((60, '#d9503c'), (440, '#3d7fc4'))), at(t_pencil(), 210, 184, 1, 120), W(210, 350, '1 slow pluck', 30), ''.join(at(t_pencil(), x, 196, .8, 120) for x in (510, 590, 670)), W(590, 350, '3 quick plucks', 30), W(400, 480, 'The code for your six messages', 27))
q('a2.4', f'<rect x="-10" y="420" width="820" height="200" fill="#e6d3a8"/>', at(hand, 400, 190, 1.4), ''.join(path(f'M{x},{y} q50,-30 100,0 t100,0 t80,10', 'none', 9, INK) + path(f'M{x},{y} q50,-30 100,0 t100,0 t80,10', 'none', 5, c) for x, y, c in ((60, 460, '#d9503c'), (260, 510, '#3d7fc4'), (470, 460, '#4a9a4a'))), W(400, 575, 'The strings lie loose on the floor.', 27), W(620, 210, '?', 90, OR))
q('a3.3', table(110, 70, [('size', 300), ('right, out of 3', 280)], ['one finger', 'whole hand', 'arm and cloth'], 110, 72, 30), W(400, 540, 'Write how many were read correctly.', 27))
q('c1.1', W(400, 70, 'Three messages, three signals', 30), ''.join(rect(40 + 250 * n, 130, 220, 330, f, 14) + W(150 + 250 * n, 185, t, 34) + rect(62 + 250 * n, 215, 176, 200, '#fffdf4', 8) + W(150 + 250 * n, 340, '?', 70, OR) for n, (t, f) in enumerate((('come', '#cfe8c4'), ('stay', '#cfe2f5'), ('danger', '#f7cfc4')))), W(400, 530, 'Draw or write your own signal in each box.', 27))
q('c1.3', page('Make it better'), W(130, 160, 'What went wrong?', 28, a='start'), rect(130, 180, 540, 90, '#fff', 6), W(130, 320, 'What I will change:', 28, a='start'), rect(130, 340, 540, 90, '#fff', 6), W(130, 510, '3 more tests:', 28, a='start'), ''.join(box(360 + 80 * n, 482) for n in range(3)))
q('g1.3', ''.join(rect(30 + 190 * n, 60, 170, 270, '#fffaf0', 12, 'stroke-dasharray="10 8"') + W(115 + 190 * n, 105, t, 30) for n, t in enumerate(('smell', 'sight', 'sound', 'touch'))), ''.join(rect(335 + 5 * n, 380 - 4 * n, 120, 160, '#2f9c8c', 8) for n in range(4)), W(560, 470, '20 cards to sort', 28, a='start'))
def heap(c, n, rx, ry): return ''.join(el(((k * 37) % 70) - 35, ((k * 23) % 34) - 12, rx, ry, c, k * 41) for k in range(n))
q('g2.3', ''.join(rect(x - 78, 190, 156, 156, '#fffdf4', 4) + st([(x, 192), (x, 344)], '#d8cfb4', 3) + st([(x - 76, 268), (x + 76, 268)], '#d8cfb4', 3) + at(h, x, 268) + W(x, 400, t, 27) for x, h, t in ((110, at(t_clove(), 0, 0, .8), 'clove'), (303, heap('#a8823f', 16, 9, 3.5), 'cumin'), (497, heap('#4a2c1c', 30, 6, 6), 'coffee'), (690, heap('#9dbb6a', 1, 26, 13) + heap('#3a2a20', 9, 4, 4), 'cardamom'))), W(400, 100, 'One packet of each smell, opened', 30))
bowl = path('M-80,-20 Q-70,56 0,56 Q70,56 80,-20 Z', '#dfe5ec') + el(0, -20, 80, 20, '#f7ecc0')
q('e1.0', at(bowl, 190, 300), W(190, 410, 'vinegar', 30), at(t_clove(), 420, 300, 1.8), W(420, 410, 'clove', 30), at(t_clock(1, 90), 650, 290), W(650, 430, '1 hour later', 30), W(400, 110, 'Which smell will still be there?', 32))
b = ''
for n in range(4):
    x = 120 + 187 * n; v = n == 1; b += rect(x - 75, 300, 150, 150, '#fffdf4', 4) + W(x - 46, 336, f'V{n+1}', 27) + ''.join(path(f'M{x},{y-16} Q{x+14},{y+8} {x},{y+12} Q{x-14},{y+8} {x},{y-16} Z', '#f0c860' if v else '#9fd0ec', 3) for y in (150, 185, 220, 255, 290)) + W(x, 110, 'vinegar' if v else 'water', 28, '#a8761a' if v else BL)
q('e1.2', b, W(400, 530, '5 drops on each square', 30))
for k, f, t in (('e1.6', .5, '30 minutes'), ('e1.7', 1, '60 minutes')): q(k, at(t_clock(f, 170), 400, 250), W(400, 500, t + ' after the marks were made', 30))
def three(title, rows): return page(title) + ''.join(W(130, 150 + 140 * n, t, 28, a='start') + rect(130, 165 + 140 * n, 540, 76, '#fff', 6) for n, t in enumerate(rows))
q('e1.8', three('What my table shows', ('What I thought would happen:', 'What I found:', 'Why I think so:')))
FL = '<rect x="-10" y="505" width="820" height="110" fill="#e6d3a8"/>'
q('e2.0', FL, sitter(200, 190), at(t_plate(), 560, 250, 1.5), W(560, 390, 'steel plate', 28), W(400, 60, 'Can you find it by sound alone?', 32), W(370, 180, '?', 80, OR))
SH = lambda x, y: W(x, y, 'shhh', 32, OR)
q('e2.1', FL, sitter(270, 190, shh=True), limb([(280, 280), (380, 300), (424, 240)], '#2f9c8c', 20), plate(440, 196), circ(428, 244, 13, SKIN), SH(360, 100), arr(560, 150, 470, 150, BL, 6), arr(470, 250, 560, 250, BL, 6), W(580, 158, 'closer', 28, a='start'), W(580, 258, 'then back', 28, a='start'), W(400, 570, 'eyes open', 28))
def turn(cm, quiet=False, x=180, z=28):
    f = x + 59; p = f + cm * 4 + 8; h = p + 190
    b = FL + sitter(x, 190, blind=True, shh=not quiet) + helper(h, 180) + plate(p, 196) + limb([(h - 20, 262), (h - 90, 290), (p + 14, 250)], '#7a55b5', 20) + circ(p + 12, 244, 13, SKIN2)
    return b + st([(f, 110), (p, 110)], INK, 4) + st([(f, 100), (f, 120)], INK, 4) + st([(p, 100), (p, 120)], INK, 4) + W((f + p) / 2, 88, f'{cm} cm', z) + (W(x - 50, 60, 'no sound at all', 30) if quiet else SH(x - 20, 96))
q('e2.3', turn(30)); q('e2.4', turn(60)); q('e2.5', turn(10, True, 230))
half = lambda b, x: f'<g transform="translate({x} 110) scale(.74)">{b}</g>'
noP = sitter(130, 190, blind=True, shh=True) + plate(462, 300) + helper(400, 180) + limb([(420, 270), (452, 300), (440, 340)], '#7a55b5', 20)
yes = turn(10, x=130, z=35).replace(FL, '')
q('e2.2', '<rect x="-10" y="484" width="820" height="126" fill="#e6d3a8"/>', half(yes, -10), half(noP + SH(110, 96), 400), st([(398, 60), (398, 480)], '#a3895a', 4), W(195, 60, 'plate', 32), W(600, 60, 'no plate', 32), W(400, 585, 'The helper steps forward every time.', 27))
