"""Pictures for sci.animals.courtship-and-mates.L4: python3 app/build/drawings_py/rw_courtship_l4.py <out folder>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from insects_l3 import INK, wrap, el, circ, dot, line, poly, g
from l45_h4 import rect, path, dashed, thin, ground, drop
from l5_two_strands import big, TEAL
from people_scene import person, SKIN
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
CREAM, SKY, NIGHT, GRASS, RED, GOLD, BLUE = '#fdf6e3', '#d8ecf5', '#232c55', '#a9c77c', '#d5452f', '#f4c542', '#2563b8'
PC, PG, BR, BR2, WATER = '#1f5fb0', '#2f8f6b', '#a5754a', '#7d5636', '#7cc4ee'
W = '#ffffff'
def put(k, body, bg=CREAM): open(f'{OUT}/{k}.svg', 'w').write(wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body))
def F(b, x, y, s=1, flip=False, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">{b}</g>'
def t(x, y, s, n=27, c=INK, a='middle'): return ''.join(big(x, y + i * n * 1.2, l, n, c, a) for i, l in enumerate(s.split('|')))
def ar(x1, y1, x2, y2, c=RED, w=6):
    a = math.atan2(y2 - y1, x2 - x1); h = 18; q = lambda d: (x2 - h * math.cos(a + d), y2 - h * math.sin(a + d))
    p, r = q(.5), q(-.5); return thin(x1, y1, x2 - 8 * math.cos(a), y2 - 8 * math.sin(a), c, w) + f'<polygon points="{x2},{y2} {p[0]:.0f},{p[1]:.0f} {r[0]:.0f},{r[1]:.0f}" fill="{c}"/>'
def waves(x, y, c='#fff', flip=False, n=3): return F(''.join(path(f'M{i*16},{-14-i*9} q{12+i*4},{14+i*9} 0,{28+i*18}', w=5, col=c) for i in range(n)), x, y, 1, flip)
def legs(xs, y, h, c='#c98a4a', w=6): return ''.join(thin(x, y, x, y + h, c, w) + thin(x - 7, y + h, x + 11, y + h, c, w - 1) for x in xs)
# ---- birds, all facing right, the middle of the body at 0,0
def pigeon(puff=False, bow=False):
    hx, hy = (82, 6) if bow else (62, -58)
    b = poly([(-60, -4), (-122, 22), (-116, 44), (-50, 24)], '#5d6678') + legs((-6, 16), 34, 34, '#d8574e') + el(0, 0, 70, 42, '#8f99ab', -8)
    b += path('M-58,2 Q-10,-34 34,0 Q-6,30 -58,2Z', '#aab3c2') + line([(-36, 10), (-14, -14)], 7) + line([(-14, 14), (8, -12)], 7)
    b += path(f'M30,-28 Q{hx-20},{hy-16} {hx+6},{hy-8} L{hx+14},{hy+16} Q{hx+4},{hy+40} 50,26Z', '#3f9a84') if not puff else el((34 + hx) / 2 + 4, (hy - 6) / 2, 40, 34, '#3f9a84', 30) + el((34 + hx) / 2 + 8, (hy + 6) / 2 + 6, 24, 14, '#8a5fa8', 30)
    return b + circ(hx, hy, 23, '#7d879b') + poly([(hx + 20, hy - 4), (hx + 42, hy + 6), (hx + 18, hy + 10)], '#3a3a44') + circ(hx + 6, hy - 4, 5, '#e8743b')
def crest(x, y, c=PG): return ''.join(thin(x, y, x - 16 + i * 9, y - 30, INK, 3) + dot(x - 16 + i * 9, y - 32, 5, c) for i in range(4))
def peahen(look=0):
    return poly([(-56, -8), (-142, 20), (-134, 42), (-44, 26)], BR2) + legs((-4, 22), 38, 46, '#8d8577') + el(0, 4, 74, 40, BR, -8) + path('M34,30 Q66,18 60,-18 L36,-6Z', '#f4ead6') + path('M26,-16 Q46,-50 50,-86 L76,-84 Q76,-30 62,10 Q40,10 26,-16Z', PG) + crest(60, -110, PG) + circ(64, -94, 21, '#b98a5c') + poly([(82, -98), (106, -88), (82, -84)], '#8d8577') + dot(70, -97, 4)
def eye(x, y, s=1): return circ(x, y, 13 * s, '#b98a35') + f'<circle cx="{x}" cy="{y}" r="{9*s}" fill="#2aa3a0"/><circle cx="{x}" cy="{y+2*s}" r="{5*s}" fill="#1b2a6b"/>'
def peacock(L=210):
    b = path(f'M-30,-20 Q{-60-L*.3},6 {-60-L},52 Q{-50-L*.9},82 {-60-L*.8},78 Q{-40-L*.3},62 -24,26Z', '#4f9a5a')
    n = max(2, int(L / 32)); b += ''.join(eye(-62 - L + i * L / n * .92 + 20, 52 - i * 30 / n + (8 if i % 2 else -2), .72) for i in range(n))
    return b + legs((-2, 22), 36, 48, '#8d8577') + el(2, 2, 66, 40, PC, -8) + path('M-50,0 Q-10,-26 30,4 Q-8,28 -50,0Z', '#c9b48c') + path('M28,-18 Q46,-50 50,-88 L78,-86 Q80,-30 62,12 Q40,10 28,-18Z', PC) + crest(62, -112, '#2aa3a0') + circ(66, -96, 21, PC) + path('M62,-104 h18', w=4, col=W) + poly([(84, -100), (108, -90), (84, -86)], '#8d8577') + dot(72, -97, 4)
def fan(r=230, back=False, n=17):
    b = f'<path class="o" d="M{-r},20 A{r},{r} 0 0 1 {r},20 Q0,110 {-r},20Z" fill="#5fa85e"/>'
    for k, q in enumerate((1, .74, .5)):
        m = n - k * 4
        for i in range(m):
            a = math.pi * (i + .5) / m; x, y = -r * q * .92 * math.cos(a), 20 - r * q * .92 * math.sin(a)
            b += thin(0, 20, x, y, '#3c7d4a', 3)
        for i in range(m):
            a = math.pi * (i + .5) / m; x, y = -r * q * .92 * math.cos(a), 20 - r * q * .92 * math.sin(a); b += eye(x, y, (1.1 - k * .15) * r / 230)
    if back:
        b += ''.join(F(el(0, -62, 15, 60, '#8a5a34'), 0, 58, 1, rot=a) for a in (-62, -42, -22, 0, 22, 42, 62)) + legs((-22, 14), 88, 54, '#8d8577') + el(0, 62, 46, 42, '#6b4a32')
        return b
    return b + legs((-22, 14), 92, 52, '#8d8577') + path('M-46,62 Q-44,110 0,112 Q44,110 46,62 Q34,10 18,-34 L-18,-34 Q-34,10 -46,62Z', PC) + crest(-2, -74, '#2aa3a0') + circ(0, -52, 24, PC) + dot(-10, -54, 4, W) + dot(10, -54, 4, W) + dot(-10, -54, 2.6) + dot(10, -54, 2.6) + poly([(-7, -46), (7, -46), (0, -30)], '#d9cdb4')
def crane(pose='stand'):
    G = '#aeb8c6'; b = ''
    b += (thin(-14, 30, -34, 84, '#d88b82', 7) + thin(12, 30, -2, 90, '#d88b82', 7)) if pose == 'leap' else legs((-14, 12), 30, 96, '#d88b82', 7)
    if pose == 'leap' or pose == 'wings': b += path('M-20,-14 Q-90,-70 -96,-130 Q-30,-110 14,-20Z', '#c7cfda') + path('M0,-14 Q30,-90 96,-120 Q86,-60 34,-6Z', '#c7cfda')
    b += poly([(-46, 0), (-88, 26), (-40, 28)], '#8893a5') + el(0, 6, 58, 32, G, -10)
    if pose == 'bow': n = [(44, 0), (82, 24), (98, 74)]; h = (100, 84); bk = [(h[0] - 8, h[1] + 10), (h[0] + 8, h[1] + 62), (h[0] + 10, h[1] + 6)]
    else: n = [(42, -8), (62, -60), (60, -118)]; h = (62, -128); bk = [(h[0] + 12, h[1] - 10), (h[0] + 68, h[1] - 14), (h[0] + 12, h[1] + 8)]
    return b + line(n, 22) + line(n, 15, f'stroke="{G}"') + line(n[1:], 15, f'stroke="{RED}"') + poly(bk, '#8a8a6a') + circ(*h, 17, RED) + dot(h[0] + 3, h[1] - 3, 3.6)
def weaver(male=True, wings=False):
    b = (poly([(-10, -6), (-58, -66), (28, -14)], '#c9a06a') if wings else '') + poly([(-30, 4), (-66, 14), (-62, 26), (-24, 18)], BR2) + legs((-4, 10), 18, 16, '#c98a7a', 4) + el(0, 0, 36, 22, '#f2d98a' if male else '#d9bb8c', -12)
    b += path('M-30,2 Q-6,-20 18,-4 Q-4,14 -30,2Z', BR2)
    return b + circ(30, -20, 17, GOLD if male else '#c19a68') + (path('M22,-20 Q34,-22 46,-16 Q38,-6 28,-8Z', '#4a3324') if male else thin(20, -24, 42, -26, BR2, 4)) + poly([(44, -24), (62, -15), (43, -12)], '#4a3a30') + dot(34, -23, 3.2)
def widow(L, join=False):
    b = ''.join(path(f'M-26,{y} Q{-30-L*.5},{y-8+k*6} {-34-L},{y+k*14}', w=8, col='#15151d') for k, y in ((-1, 2), (0, 8), (1, 14)))
    if join: b += thin(-60, -8, -60, 28, GOLD, 7)
    return b + legs((-4, 10), 18, 16, '#8d8577', 4) + el(0, 0, 40, 23, '#23232e', -14) + el(2, -8, 15, 8, RED, -14) + path('M-10,-2 Q4,4 16,-4', w=5, col=W) + circ(34, -22, 18, '#23232e') + poly([(50, -28), (70, -18), (49, -14)], '#aeb8c6') + dot(39, -25, 3.4, W)
def frog(f='#7d9a4a', sac=None, s2=None):
    b = el(-36, 26, 40, 18, f, -14) + path('M-60,42 h48', w=9, col=f) + el(0, 6, 60, 32, f, -14) + path('M20,24 L26,46 h22', w=10, col=f)
    if s2: b += circ(28, 30, 22, s2)
    if sac: b += circ(54, 20, 24, sac)
    b += el(42, -16, 34, 22, f) + circ(40, -36, 13, f) + circ(40, -38, 8, W) + dot(42, -38, 4) + path('M30,-8 Q56,-2 72,-14', w=3)
    return b
def bat(): return path('M0,0 Q-30,-46 -92,-40 Q-74,-20 -84,6 Q-58,-8 -46,16 Q-26,0 -8,24Z', '#7c5a74') + path('M0,0 Q30,-46 92,-40 Q74,-20 84,6 Q58,-8 46,16 Q26,0 8,24Z', '#7c5a74') + el(0, 10, 15, 26, '#5d4058') + poly([(-14, -14), (-16, -42), (-2, -24)], '#5d4058') + poly([(14, -14), (16, -42), (2, -24)], '#5d4058') + circ(0, -12, 16, '#5d4058') + dot(-6, -14, 3, W) + dot(6, -14, 3, W)
def king(fish=False):
    b = poly([(-34, 6), (-66, 24), (-34, 24)], BLUE) + legs((0, 10), 22, 12, RED, 5) + el(0, 0, 40, 26, '#2f86d4', -10) + path('M-14,20 Q20,34 36,2 Q16,2 -14,20Z', '#e88a3a') + circ(32, -24, 22, '#2f86d4') + el(20, -12, 9, 6, '#e88a3a') + poly([(50, -32), (98, -22), (50, -16)], '#2a2a33') + dot(38, -27, 4)
    return b + (fishy(104, -22, .5) if fish else '')
def fishy(x, y, s=1, f='#c3ccd6', flip=False): return F(poly([(-34, 0), (-66, -22), (-66, 22)], f) + el(0, 0, 44, 22, f) + dot(26, -5, 4) + path('M10,-16 q8,16 0,32', w=3), x, y, s, flip)
def robin(sing=False, f='#1f2230'):
    b = poly([(-26, -4), (-76, -64), (-56, -76), (-10, -14)], f) + legs((-4, 12), 22, 24, '#4a4a55', 5) + el(0, 0, 40, 25, f, -16) + path('M-20,18 Q10,34 34,4 Q12,0 -20,18Z', W) + path('M-26,-4 Q-4,-12 14,2', w=8, col=W) + circ(32, -26, 20, f)
    return b + (poly([(48, -36), (72, -44), (50, -26)], '#3a3a44') + poly([(50, -24), (70, -18), (48, -16)], '#3a3a44') if sing else poly([(49, -32), (74, -24), (49, -18)], '#3a3a44')) + dot(38, -30, 3.6, W)
def hornbill(): return poly([(-36, 10), (-112, 62), (-92, 78), (-20, 32)], W) + thin(-92, 42, -74, 64, INK, 14) + legs((0, 14), 30, 22, '#8d8577', 6) + el(0, 0, 56, 34, '#23232e', -30) + line([(34, -30), (54, -64)], 32) + line([(34, -30), (54, -64)], 24, 'stroke="#f4e6b0"') + circ(56, -76, 24, '#23232e') + path('M70,-92 Q126,-92 142,-50 Q104,-70 70,-64Z', GOLD) + path('M46,-98 Q70,-120 108,-94 Q80,-88 58,-92Z', '#f2a33a') + circ(62, -78, 5, RED)
def jacana(): return legs((-8, 14), 28, 54, '#9aa37a', 6) + thin(-24, 82, 2, 82, '#9aa37a', 5) + thin(0, 82, 40, 82, '#9aa37a', 5) + poly([(-40, 2), (-70, -4), (-40, 22)], '#8a3a2a') + el(0, 2, 50, 30, '#23323a', -10) + path('M-42,2 Q-4,-34 28,0 Q-6,22 -42,2Z', '#b98a4a') + line([(34, -10), (50, -44)], 28) + line([(34, -10), (50, -44)], 20, 'stroke="#23323a"') + circ(52, -54, 19, '#23323a') + path('M46,-64 Q34,-62 30,-52', w=6, col=W) + poly([(68, -60), (94, -50), (68, -46)], GOLD) + dot(58, -57, 3.4, W)
def alba(): return el(0, 4, 56, 32, W, -6) + path('M-62,0 Q-10,-28 24,2 Q-14,24 -62,0Z', '#5b5560') + line([(36, -8), (48, -48)], 30) + line([(36, -8), (48, -48)], 22, 'stroke="#ffffff"') + circ(50, -58, 23, W) + poly([(70, -66), (114, -54), (112, -44), (70, -48)], '#e8b0a0') + el(58, -62, 8, 5, '#77707c') + dot(58, -62, 3.6)
def chick(f='#d9b36a'): return legs((-3, 7), 12, 10, '#c98a4a', 4) + el(0, 0, 20, 15, f) + circ(16, -14, 12, f) + poly([(26, -18), (38, -12), (26, -9)], '#8d6a3a') + dot(19, -16, 2.8)
def nest(done=False):
    st = ''.join
    if done:
        b = path('M-12,-150 L12,-150 Q16,-90 46,-60 Q96,-10 70,46 Q56,70 34,70 L34,150 L-16,150 L-16,66 Q-70,50 -66,-6 Q-62,-56 -12,-150Z', '#c9a94e')
        return b + st(path(f'M{-50+i*6},{-20+i*20} q50,{22-i*3} {104-i*10},{-6}', w=3, col='#937426') for i in range(4)) + st(path(f'M-12,{84+i*18} q22,8 42,0', w=3, col='#937426') for i in range(4)) + el(9, 150, 25, 9, '#4a3a1e')
    b = path('M-10,-150 L10,-150 Q14,-100 40,-76 Q92,-36 92,24 Q74,40 56,24 Q50,-6 22,-14 Q-6,-10 -18,30 Q-52,44 -74,20 Q-82,-40 -40,-78 Q-14,-100 -10,-150Z', '#9dbb4e')
    return path('M-42,28 Q4,76 76,26', w=26) + path('M-42,28 Q4,76 76,26', w=18, col='#9dbb4e') + b + st(path(f'M{-60+i*10},{-10-i*22} q60,{-24+i*4} {132-i*22},0', w=3, col='#5f7d2a') for i in range(4))
def print3(x, y, a=0): return F(path('M0,10 L0,-14 M0,0 L-10,-12 M0,0 L10,-12', w=4, col=BR2), x, y, 1, rot=a)
def topcock(x, y): return F(f'<path class="o" d="M-64,-10 A66,66 0 0 1 64,-10 L0,26Z" fill="#5fa85e"/>' + ''.join(eye(-52 * math.cos(math.pi * (i + .5) / 6), -8 - 52 * math.sin(math.pi * (i + .5) / 6), .62) for i in range(6)) + el(0, 20, 16, 28, PC) + circ(0, 50, 11, PC) + poly([(-5, 58), (5, 58), (0, 72)], '#d9cdb4'), x, y)
# ---- things
def sheet(x, y, n, w=150, h=200):
    c, r = {4: (2, 2), 8: (2, 4), 16: (4, 4)}[n]
    return rect(x, y, w, h, W, 4) + ''.join(f'<circle cx="{x + w*(i+.5)/c:.0f}" cy="{y + h*(j+.5)/r:.0f}" r="{w*.055:.1f}" fill="{RED}"/>' for i in range(c) for j in range(r))
def dart(x, y, s=1, tail=0, rot=0):
    b = ''.join(rect(-62 - 132 * (i + 1), -11, 138, 22, '#e6e1d2', 1) + ''.join(thin(-56 - 132 * (i + 1) + 8, k, -72 - 132 * i, k, '#9a9a94', 2) for k in (-4, 3)) for i in range(tail))
    if tail: b += rect(-76, -15, 22, 30, '#f2dfa0', 2)
    if tail > 1: b += rect(-206, -15, 22, 30, '#f2dfa0', 2)
    return F(b + poly([(80, 0), (-60, -48), (-44, 0), (-60, 48)], W) + line([(80, 0), (-44, 0)], 3) + line([(80, 0), (-54, -20)], 2) + line([(80, 0), (-54, 20)], 2), x, y, s, rot=rot)
def book(x, y, w=150, h=190): return rect(x, y, w, h, W, 6) + f'<rect x="{x+4}" y="{y+4}" width="16" height="{h-8}" fill="{RED}"/>' + ''.join(thin(x + 34, y + 36 + i * 28, x + w - 14, y + 36 + i * 28, '#a9bccd', 3) for i in range(int((h - 50) / 28) + 1))
def pencil(x, y, rot=-35, s=1): return g(rect(-60, -9, 100, 18, GOLD, 2) + poly([(40, -9), (66, 0), (40, 9)], '#f4e0c0') + poly([(58, -3), (66, 0), (58, 3)], INK) + rect(-74, -9, 16, 18, '#e88a9a', 3), x, y, s, rot)
def tape(x, y, s=1): return F(circ(0, 0, 46, '#f2dfa0') + circ(0, 0, 24, CREAM) + poly([(30, 34), (74, 58), (64, 74), (18, 48)], '#f2dfa0'), x, y, s)
def sciss(x, y, s=1, rot=0): return g(line([(-10, 0), (90, -24)], 12) + line([(-10, 0), (90, 24)], 12) + line([(-10, 0), (88, -23)], 6, 'stroke="#c3ccd6"') + line([(-10, 0), (88, 23)], 6, 'stroke="#c3ccd6"') + el(-38, -22, 26, 17, 'none', 28) + el(-38, 22, 26, 17, 'none', -28), x, y, s, rot)
def clock(x, y, r=56, txt=None): return circ(x, y, r, W) + ''.join(dot(x + r * .8 * math.cos(i * math.pi / 2), y + r * .8 * math.sin(i * math.pi / 2), 4) for i in range(4)) + line([(x, y), (x, y - r * .6)], 5) + line([(x, y), (x + r * .42, y + r * .16)], 5) + (t(x, y + r + 34, txt, 26) if txt else '')
def phone(x, y): return rect(x, y, 84, 156, INK, 12) + rect(x + 8, y + 16, 68, 118, SKY, 4) + circ(x + 42, y + 75, 16, W)
def tumbler(x, y): return poly([(x - 34, y - 90), (x + 34, y - 90), (x + 46, y), (x - 46, y)], '#c9d0d8') + thin(x - 28, y - 70, x - 36, y - 14, W, 6)
def spoon(x1, y1, x2, y2): a = math.degrees(math.atan2(y2 - y1, x2 - x1)); return line([(x1, y1), (x2, y2)], 9) + line([(x1, y1), (x2, y2)], 4, 'stroke="#c9d0d8"') + el(x2, y2, 18, 11, '#c9d0d8', a)
def cap(x, y, f, r=26): return circ(x, y, r, f) + circ(x, y, r * .62, f)
def hand(x, y, rot=0, s=1): return g(rect(-26, 0, 52, 120, SKIN, 20) + ''.join(rect(-29 + i * 15, -40 + (8 if i in (0, 3) else 0), 14, 56, SKIN, 7) for i in range(4)) + rect(26, 2, 15, 42, SKIN, 7), x, y, s, rot)
def table(heads, rows, x0, y0, ws, rh=84):
    b = ''; X = [x0]
    for w_ in ws: X.append(X[-1] + w_)
    b += rect(x0, y0, X[-1] - x0, rh * (len(rows) + 1), W, 6)
    for i, x in enumerate(X[1:-1]): b += thin(x, y0, x, y0 + rh * (len(rows) + 1), INK, 4)
    for r, row in enumerate([heads] + rows):
        if r: b += thin(x0, y0 + rh * r, X[-1], y0 + rh * r, INK, 4)
        b += ''.join(t((X[i] + X[i + 1]) / 2, y0 + rh * r + rh / 2 + 10, c, 27) for i, c in enumerate(row) if c)
    return b
def q(x, y, n=90): return big(x, y, '?', n, TEAL)
def pn(x, y, w, h, f=W): return rect(x, y, w, h, f, 14)
LEDGE = rect(-10, 430, 820, 180, '#d9c3a0', 0)
# ================= cards
COCK = ground(470, GRASS) + F(fan(300), 400, 350)
put('hook', COCK, SKY); put('term.3', COCK, SKY); put('expl.2', COCK, SKY)
PIG = LEDGE + F(pigeon(True, True), 240, 355, 1.5) + F(pigeon(), 590, 350, 1.4, True) + t(230, 500, 'male: puffs up his neck|and bows') + t(600, 500, 'the other pigeon|watches')
for k in ('expl.0', 'term.0', 'spot.0'): put(k, PIG, SKY)
put('expl.0.0', circ(140, 210, 70, '#ffe6a8') + circ(140, 210, 22, '#f0b64c') + t(140, 330, 'egg cell|from the mother') + big(245, 228, '+', 56) + F(el(0, 0, 20, 13, '#7fb2d9') + path('M-20,0 q-20,-18 -40,0 t-40,0', w=5), 395, 210) + t(365, 330, 'sperm cell|from the father') + ar(440, 210, 500, 210) + circ(590, 210, 72, '#ffe6a8') + circ(590, 210, 26, '#8fc2a0') + t(600, 330, 'one new cell') + ar(590, 360, 590, 410) + F(chick('#f4d774'), 585, 480, 2.4) + t(400, 480, 'many days later,|a chick', 27))
def blocks(y, L, f): return ''.join(rect(a, y, w, 46, f, 5) for a, w in L)
put('expl.1.0', t(400, 52, 'Three frogs in one pond', 32, W) + ''.join(F(frog(f, sac='#f4ead6'), 90, y + 20, .95) + t(90, y + 96, n, 25, W) for y, f, n in ((130, '#6f9a4a', 'frog 1'), (290, '#b98a4a', 'frog 2'), (450, '#5a8f8a', 'frog 3'))) + blocks(118, [(200, 130), (430, 130), (660, 110)], '#9fd07a') + blocks(278, [(200, 36), (250, 36), (390, 36), (440, 36), (580, 36), (630, 36)], '#f0c27a') + blocks(438, [(200 + k + i * 22, 13) for k in (0, 210, 420) for i in range(5)], '#8fdcd4') + ar(200, 560, 760, 560, W, 5) + t(480, 592, 'time', 26, W), NIGHT)
BACK = ground(490, GRASS) + F(fan(290, True), 400, 320, 1) + ar(610, 556, 455, 372, RED) + t(600, 586, 'real tail: short and brown', 26) + t(150, 560, 'the train', 30) + ar(150, 528, 190, 300)
put('expl.2.0', BACK, SKY); put('term.4', BACK, SKY)
def rods(x, gap, f, lab, sub): return ''.join(el(x + i * 44, 300 + j * gap, 17, 12, '#6b4a32') for j in range(5) for i in range(5)) + ar(x - 20, 110, x + 50, 262, '#e0b820', 8) + ar(x + 110, 262, x + 190, 110, f, 10) + t(x + 200, 95, lab, 28, f) + t(x + 88, 555, sub, 26)
put('expl.3.0', t(115, 90, 'white light', 26) + t(510, 90, 'white light', 26) + rods(115, 38, '#1f5fd0', 'blue', 'rows close together') + rods(510, 50, '#1f8a4a', 'green', 'rows a little wider apart') + t(400, 40, 'brown rods inside a feather, hugely enlarged', 28))
put('expl.4.0', ground(520, '#c9b17a') + thin(400, 250, 400, 522, '#5b5560', 16) + F(robin(True), 395, 205, 1.5) + waves(530, 150, TEAL) + F(robin(f='#77808f'), 660, 430, 1.25, True) + F(robin(), 120, 430, 1.25) + ar(520, 280, 610, 360, TEAL) + ar(290, 250, 180, 350, RED) + t(660, 250, 'to a female:|here I am', 29, TEAL) + t(140, 230, 'to another male:|this place is taken', 27, RED) + t(400, 570, 'one song, two listeners', 28), '#fde3bd')
put('expl.5.0', ''.join(thin(40, y + 62, 760, y + 62, BR2, 9) + ''.join(F(robin(i < 7, '#2b6f8f' if i < 7 else '#b9bcc4'), 95 + (i % 5) * 148, y + 12, .8) + (waves(95 + (i % 5) * 148 + 64, y - 16, TEAL, n=2) if i < 7 else '') for i in R) for y, R in ((170, range(5)), (370, range(5, 10)))) + t(400, 60, '10 kinds of songbirds', 32) + t(230, 500, 'blue: females sing (7)', 28, '#2b6f8f') + t(590, 500, 'grey: no record of|females singing (3)', 27, '#6b6f7a'))
def duo(x, p, lab, s=.66): return pn(x, 70, 250, 440, '#eef6fb') + f'<rect x="{x+4}" y="430" width="242" height="60" fill="{WATER}"/>' + F(crane(p), x + 54, 365 - (46 if p == 'leap' else 0), s) + F(crane(p), x + 196, 365 - (46 if p == 'leap' else 0), s, True) + t(x + 125, 552, lab, 27)
put('expl.6.0', duo(14, 'bow', 'both bow', .5) + duo(275, 'wings', 'both spread wings', .48) + duo(536, 'leap', 'both leap', .48))
put('expl.7.0', thin(40, 70, 760, 70, BR2, 14) + F(nest(), 210, 222, 1.25) + F(nest(True), 560, 222, 1.1) + t(200, 440, 'half built:|she checks it now', 28) + t(560, 440, 'finished', 28) + ar(700, 330, 592, 378, RED) + t(700, 310, 'way in', 27) + ar(420, 200, 500, 226, RED) + t(395, 180, 'egg room', 27), '#eaf4dd')
ring = lambda r, n, L, f: ''.join(thin(360 + r * math.cos(k * 2 * math.pi / n), 300 + r * math.sin(k * 2 * math.pi / n), 360 + (r + L) * math.cos(k * 2 * math.pi / n), 300 + (r + L) * math.sin(k * 2 * math.pi / n), f, 8) for k in range(n))
put('expl.8.0', circ(360, 300, 200, '#efdcae') + ring(105, 26, 82, '#c9a765') + circ(360, 300, 88, '#f6e9c6') + F(fishy(0, 0, .22, '#8d8577'), 600, 300, 1) + thin(160, 535, 560, 535, INK, 4) + thin(160, 523, 160, 547, INK, 4) + thin(560, 523, 560, 547, INK, 4) + t(360, 580, '2 metres', 30) + t(672, 225, 'the pufferfish,|12 centimetres', 26) + ar(650, 268, 612, 290), '#e6cf9a')
steps = [(90, 520, 20), (130, 470, 35), (165, 420, 20), (190, 360, 50), (260, 350, 90), (320, 375, 100), (370, 350, 50), (440, 340, 90), (510, 365, 100), (570, 350, 60), (610, 330, 20)]
put('expl.9.0', ''.join(topcock(x, 150) + t(x, 60, f'peacock {n}', 27) for x, n in ((190, 1), (400, 2), (620, 3))) + ''.join(print3(*p) for p in steps) + F(el(0, 0, 24, 40, BR) + circ(0, -48, 13, PG) + poly([(-5, -58), (5, -58), (0, -72)], '#d9cdb4') + poly([(-14, 34), (14, 34), (8, 74), (-8, 74)], BR2), 628, 345) + t(690, 460, 'the peahen|stays here', 27) + t(190, 560, 'she starts here', 27), '#dfe9bd')
BOX = lambda x, y, lab, b: pn(x, y, 360, 265) + b + t(x + 180, y + 245, lab, 28)
put('expl.10.0', BOX(25, 20, 'same species', F(frog(sac='#f4ead6'), 165, 125, 1.15) + waves(270, 120, TEAL)) + BOX(415, 20, 'healthy', thin(595, 210, 595, 110, PG, 8) + ''.join(thin(595, 200 - i * 12, 595 + k * (30 + i * 3), 185 - i * 12, PG, 4) for i in range(6) for k in (-1, 1)) + eye(595, 95, 3.6)) + BOX(25, 310, 'builds well', F(nest(), 200, 420, .72)) + BOX(415, 310, 'finds food', F(king(True), 565, 430, 1.35)))
put('expl.11.0', f'<rect y="430" width="800" height="170" fill="#2f6f86"/>' + F(frog(sac='#f4ead6'), 390, 410, 1.5) + waves(520, 400, W) + waves(290, 400, W, True) + F(frog('#a98a5a'), 690, 480, 1, True) + t(630, 570, 'a female frog hears him', 25, W) + F(bat(), 170, 150, 1.35) + t(190, 260, 'a bat hears him too', 27, W) + dashed([(270, 380), (200, 290)], W, 4) + t(330, 540, 'the caller', 26, W) + dot(660, 100, 40, '#fdf3cf'), NIGHT)
gen = [(0, 'long ago', (26, 40, 30, 52, 34), (1, 3)), (1, 'later', (70, 88, 64, 100, 80), (1, 3)), (2, 'today', (150, 158, 152, 162, 148), (1, 3))]
b = ''
for r, lab, Ls, ch in gen:
    y = 100 + r * 185
    b += t(20, y + 10, lab, 28, a='start')
    for i, L in enumerate(Ls):
        x = 245 + i * 122
        if i in ch: b += el(x - L * .2, y + 2, 59, 70, '#ffe9a8')
        b += F(peacock(L), x, y, .38)
    if r < 2: b += ar(75, y + 40, 75, y + 130, TEAL)
put('expl.12.0', b + t(470, 585, 'yellow: chosen by the most peahens', 27))
WB = [('cut short', 50, False), ('cut and glued back', 200, True), ('left alone', 200, False), ('made extra long', 330, True)]
put('expl.13.0', ''.join(t(30, 92 + i * 138, n, 28, a='start') + F(widow(L, j), 690, 88 + i * 138, 1.05) + (thin(20, 138 + i * 138, 780, 138 + i * 138, '#d8cba8', 3) if i < 3 else '') for i, (n, L, j) in enumerate(WB)) + t(400, 590, 'yellow: where the tail was glued', 26), '#eef3da')
def gnest(x, y): return path(f'M{x-20},{y} Q{x},{y-44} {x+20},{y} Q{x},{y+20} {x-20},{y}Z', '#b98a4a') + el(x, y - 8, 7, 8, '#4a3324')
def patch(x, y, n, L, lab, j): return rect(x, y, 360, 225, '#b9d183', 16) + F(widow(L, j), x + 290, y + 60, .6) + ''.join(gnest(x + 50 + i * 62, y + 170) for i in range(n)) + t(x + 180, y + 262, lab, 26)
put('expl.13.1', patch(25, 15, 1, 50, 'cut short', False) + patch(415, 15, 2, 200, 'cut and glued back', True) + patch(25, 310, 2, 200, 'left alone', False) + patch(415, 310, 4, 330, 'extra long: most nests', True), '#eef3da')
M = 'JFMAMJJASOND'; X0 = 215; cw = 47
def bar(y, a, z, f, lab): return rect(X0 + a * cw, y, (z - a) * cw, 44, f, 8) + t(20, y + 32, lab, 26, a='start')
put('expl.14.0', ''.join(t(X0 + (i + .5) * cw, 70, m, 28) + thin(X0 + i * cw, 90, X0 + i * cw, 520, '#dccfae', 2) for i, m in enumerate(M)) + f'<rect x="{X0+5*cw}" y="90" width="{4*cw}" height="430" fill="#cfe6f3"/>' + t(X0 + 7 * cw, 560, 'monsoon rain in much of India', 26, BLUE) + bar(115, 2, 8, '#3a3a4a', 'koel') + bar(195, 4, 8, '#2aa3a0', 'peacock') + bar(275, 5, 8, GOLD, 'bullfrog') + bar(355, 4, 9, '#9dbb4e', 'baya weaver') + bar(435, 0, 12, '#8f99ab', 'city pigeon') + t(110, 70, 'month', 26))
trunk = rect(300, 30, 70, 200, BR2, 4) + el(335, 118, 9, 44, INK)
put('expl.15.0', BOX(25, 20, 'hornbill: both parents', f'<g>{rect(290, 30, 86, 180, "#8a6a48", 4)}</g>' + el(318, 112, 9, 42, INK) + F(hornbill(), 150, 150, .8) + circ(276, 106, 12, RED)) + BOX(415, 20, 'peafowl: mother alone', F(peahen(), 560, 150, .78) + ''.join(F(chick('#c9a06a'), 660 + i * 42, 195, .8) for i in range(2))) + BOX(25, 310, 'jacana: father alone', f'<rect x="30" y="455" width="350" height="62" fill="{WATER}"/>' + el(180, 496, 130, 16, '#6fae5a') + F(jacana(), 140, 418, .9) + F(chick('#d9a35a'), 220, 478, .7) + F(chick('#d9a35a'), 268, 478, .7)) + BOX(415, 310, 'albatross: two females', F(alba(), 500, 440, .95) + F(alba(), 690, 440, .95, True) + F(chick('#8d8577'), 590, 488, .95)))
BUB = lambda x, y, b, l: el(x, y, 112, 80, W) + b + t(x, y + 112, l, 26)
put('expl.16.0', ground(520, GRASS) + F(peahen(), 380, 440, 1.25) + BUB(140, 130, F(chick('#f4d774'), 135, 140, 1.9), 'he is healthy') + BUB(400, 95, eye(400, 78, 2.6) + thin(400, 112, 400, 150, PG, 7), 'he is beautiful') + BUB(660, 130, circ(660, 130, 34, '#7a3fa0') + dot(650, 118, 7, W) + thin(660, 96, 668, 78, PG, 6), 'he catches my eye,|like a berry') + dot(300, 290, 9, W) + dot(455, 265, 9, W) + dot(545, 300, 9, W), SKY)
# ================= flashcards, intro, story, worksheet
put('term.1', ground(430, GRASS) + F(peahen(), 190, 340, 1.25) + F(peacock(260), 640, 335, 1.25) + t(190, 510, 'peahen') + t(600, 510, 'peacock, train folded'), SKY)
put('term.5', ''.join(pn(20 + i * 260, 60, 240, 440) for i in range(3)) + thin(140, 410, 140, 190, PG, 9) + ''.join(thin(140, 380 - i * 22, 140 + k * (34 + i * 4), 356 - i * 22, PG, 4) for i in range(8) for k in (-1, 1)) + eye(140, 160, 4.4) + F(path('M-40,120 Q-60,20 -40,-20 L40,-20 Q60,20 50,120Z', '#e8a24a') + path('M-36,-50 Q-46,-96 -20,-84 Q-14,-112 4,-88 Q20,-112 26,-82 Q50,-90 38,-46Z', RED) + circ(0, -32, 42, '#e8a24a') + poly([(36, -42), (70, -30), (36, -18)], GOLD) + el(26, 2, 10, 18, RED) + dot(12, -38, 5), 385, 290) + F(frog('#f0cf3a', '#2f6fc0', '#2f6fc0'), 650, 290, 1.25) + t(140, 470, 'eyespot feather', 26) + t(400, 470, 'rooster\'s comb', 26) + t(660, 470, 'blue throat sacs', 26))
put('intro', ground(430, '#cfb37a') + ''.join(F(fan(118, n=11), x, 300, 1) for x in (150, 400, 650)) + F(peahen(), 245, 505, .85), '#f6e7bf')
def helmet(x, y, s, bird=None): return F(nest(), x, y, s) + (F(weaver(), x + 6, y + 84 * s + 6, s * 1.1) if bird else '')
story = f'<rect y="430" width="800" height="170" fill="#b7cf7a"/>' + ''.join(thin(i * 23, 470 + (i * 37) % 110, i * 23 + 6, 448 + (i * 37) % 110, '#6f9a3a', 4) for i in range(36)) + path('M70,600 Q110,380 150,110 L186,110 Q160,390 160,600Z', '#8a6a48')
story += ''.join(F(path('M0,0 Q90,-46 200,16 Q92,-6 0,14Z', '#5f9a4a'), 165, 105, 1.05, rot=a) for a in (-100, -60, -25, 5, 180, 215, 250)) + path('M165,100 Q440,30 770,130', w=16) + path('M165,100 Q440,30 770,130', w=9, col='#5f9a4a')
story += el(480, 520, 170, 44, '#b3a58e') + rect(310, 470, 340, 52, '#b3a58e', 0) + el(480, 470, 170, 42, '#b3a58e') + el(480, 470, 138, 29, '#2f5f78')
story += ''.join(helmet(x, y, .47, k == 2) for k, (x, y) in enumerate(((270, 148), (358, 135), (446, 131), (534, 135), (622, 146), (710, 166))))
put('spot.5', story, '#fbe9c4')
def strand(d): return path(d, w=11) + path(d, w=5, col='#c9dd72')
inside = F(path('M-42,28 Q4,76 76,26', w=26) + path('M-42,28 Q4,76 76,26', w=18, col='#9dbb4e'), 400, 240, 2.2) + path('M352,310 Q384,216 448,214 Q510,222 524,296 Q470,372 352,310Z', '#56702a')  # the strap and the hollow
inside += F(weaver(False), 424, 282, 1.45) + F(nest().split('<path', 3)[0] + '<path' + '<path'.join(nest().split('<path')[3:]), 400, 240, 2.2) + strand('M512,259 Q548,278 560,236 Q566,206 540,190')
put('story.2', '<rect y="520" width="800" height="80" fill="#b7cf7a"/>' + el(400, 575, 330, 48, '#b3a58e') + el(400, 570, 280, 33, '#2f5f78') + path('M-10,40 Q380,-50 810,70', w=22) + path('M-10,40 Q380,-50 810,70', w=14, col='#5f9a4a')
    + ''.join(helmet(x, y, .6) for x, y in ((90, 122), (710, 145))) + thin(400, 0, 400, -6) + inside + f'<g transform="translate(408 424) scale(1.45 -1.45)">{weaver()}</g>', '#fbe9c4')
put('ws.ws-stretch.14', f'<rect y="500" width="800" height="100" fill="{WATER}"/>' + thin(60, 90, 740, 60, BR2, 11) + F(nest(), 380, 285, 1.35) + ''.join(circ(x, y, 27, W) + big(x, y + 11, n, 32) + ar(x + dx, y + dy, a, c) for x, y, n, a, c, dx, dy in ((640, 150, '1', 590, 76, -14, -24), (150, 230, '2', 312, 250, 28, 3), (640, 420, '3', 415, 300, -26, -12))), '#eaf4dd')
# ================= covers
GR = lambda b, w=760: pn(20, 40, w, 520, '#f3e2bd') + b
put('flow.a1', GR(rect(70, 80, 430, 330, SKY, 6) + rect(50, 400, 470, 30, BR, 4) + F(pigeon(), 270, 330, 1.05) + book(580, 130) + pencil(640, 410) + t(280, 500, 'a window with pigeons') + t(650, 500, 'paper and pencil', 26)))
put('flow.a2', GR(phone(160, 150) + F(path('M-90,-50 L80,-66 L92,54 L-78,70Z', '#8fc2e8') + path('M-70,-34 L64,-48 L74,40 L-62,54Z', w=4, col=W), 430, 230) + t(202, 370, 'a phone', 27) + t(430, 370, 'a handkerchief', 27) + rect(570, 170, 180, 120, '#d9c3a0', 4) + t(660, 340, 'clear floor,|3 steps wide', 27)))
put('flow.a3', GR(rect(70, 130, 270, 190, '#c98a6a', 6) + rect(86, 146, 238, 158, '#dba888', 4) + t(205, 370, 'a mat', 28) + clock(450, 220, 62, 'a timer') + book(580, 130) + pencil(650, 380) + t(650, 470, 'paper and pencil', 26)))
put('flow.c1', GR(F(rect(0, 0, 120, 160, W, 3), 80, 80) + rect(110, 100, 120, 160, W, 3) + t(155, 305, 'two sheets of paper', 25) + ''.join(g(rect(-10, -50, 20, 90, c, 3) + poly([(-10, -50), (10, -50), (0, -74)], c), 330 + i * 34, 190) for i, c in enumerate((RED, GOLD, BLUE, PG))) + t(385, 305, 'colours', 26) + tape(620, 170) + t(620, 305, 'tape', 26) + sciss(150, 420) + t(170, 510, 'scissors', 26) + rect(330, 350, 200, 120, '#f8f3e6', 3) + ''.join(thin(350 + i * 40, 352, 350 + i * 40, 468, '#ddd2b8', 3) for i in range(5)) + t(430, 510, 'a plain bedsheet', 26) + F(person(0, 0, 1, TEAL, grown=True), 660, 400, .55) + t(660, 540, 'a watcher', 26)))
put('flow.e2', GR(rect(70, 80, 130, 180, W, 3) + t(135, 305, 'paper', 26) + ''.join(rect(260, 100 + i * 50, 270, 28, '#e6e1d2', 2) + ''.join(thin(272, 100 + i * 50 + k, 518, 100 + i * 50 + k, '#9a9a94', 2) for k in (9, 18)) for i in range(3)) + t(395, 305, '3 newspaper strips', 26) + tape(640, 165) + t(650, 305, 'tape', 26) + rect(60, 385, 250, 40, GOLD, 3) + ''.join(thin(70 + i * 24, 385, 70 + i * 24, 400, INK, 3) for i in range(10)) + t(185, 480, 'ruler', 26) + sciss(390, 400) + t(410, 480, 'scissors', 26) + book(550, 340, 90, 110) + pencil(700, 400, -60, .8) + t(640, 500, 'paper and pencil', 25)))
put('flow.p1', GR(rect(70, 90, 300, 290, '#fbd9a0', 6) + circ(180, 300, 44, GOLD) + f'<rect x="74" y="310" width="292" height="66" fill="#8a7a9a"/>' + line([(220, 92), (220, 378)], 8) + rect(50, 372, 340, 26, BR, 4) + t(220, 460, 'a window or balcony', 27) + clock(480, 220, 58, 'a clock') + book(590, 130) + t(665, 380, 'a page for|three days', 26)))
# ================= steps: g1
TBL = '#d9b27c'
def tb(b, bg=CREAM): return f'<rect y="400" width="800" height="200" fill="{TBL}"/>' + thin(0, 400, 800, 400, INK, 4) + b
def card(x, y, l, n=26, f='#fff3c4'): return rect(x, y, 112, 150, f, 8) + t(x + 56, y + 66, l, n)
put('setup.g1.0', rect(-10, -10, 820, 620, TBL, 0) + ''.join(card(28 + i * 126, 60, l, 23) for i, l in enumerate(('Indian|bullfrog', 'Field|cricket', 'Koel', 'House|gecko', 'Magpie|robin', 'Tailor-|bird'))) + t(400, 260, 'six call cards') + tumbler(300, 480) + spoon(620, 400, 480, 450) + t(300, 530, 'steel tumbler, upside down', 26) + t(590, 530, 'spoon', 26), TBL)
def csheet(x, y): return rect(x, y, 196, 130, W, 4) + t(x + 98, y + 34, 'code sheet', 24) + ''.join(thin(x + 18, y + 56 + i * 20, x + 90, y + 56 + i * 20, '#a9bccd', 5) + ''.join(dot(x + 110 + k * 16, y + 56 + i * 20, 5) for k in range(1 + (i * 2) % 4)) for i in range(4))
def pair(l, r, things, bub=''): return person(0, 0) and ''
GRP = lambda hl, hr, mr='smile': F(person(0, 0, 1, TEAL, hl, 'bun', grown=True), 170, 250, 1.25) + F(person(0, 0, 1, '#e88a3a', hr, 'plait', mouth=mr), 620, 275, 1.25)
def scene(extra, hl, hr, mr='smile'): return f'{GRP(hl, hr, mr)}<rect y="400" width="800" height="200" fill="{TBL}"/>' + thin(0, 400, 800, 400, INK, 4) + extra
put('setup.g1.1', scene(tumbler(330, 530) + spoon(262, 392, 330, 430) + circ(258, 390, 13, SKIN) + rect(70, 300, 58, 78, '#7fb0c8', 5) + circ(92, 372, 13, SKIN) + csheet(510, 430) + waves(395, 440, RED) + t(130, 590, 'caller', 26) + t(430, 590, 'listener looks for the code', 0), (( -60, 96), (70, 112)), ((-40, 92), (40, 92))) + t(190, 50, 'the caller hides the card', 26) + t(600, 50, 'the listener looks|for the code', 27))
put('setup.g1.2', scene(tumbler(440, 530) + spoon(520, 388, 440, 430) + circ(524, 386, 13, SKIN) + csheet(560, 440) + waves(370, 440, RED, True) + rect(20, 455, 190, 105, '#5d6678', 10) + circ(70, 508, 32, '#c9d0d8') + circ(160, 508, 32, '#c9d0d8') + t(115, 590, 'loud music', 26), ((-40, 92), (40, 92)), ((-78, 90), (44, 92))) + t(620, 60, 'knocks the code back|through the noise', 27))
put('setup.g1.3', scene(tumbler(330, 530) + spoon(262, 392, 330, 430) + circ(258, 390, 13, SKIN) + csheet(510, 430), ((-44, 92), (70, 112)), ((-84, 6), (40, 92)), 'flat') + rect(470, 60, 300, 90, W, 20) + t(620, 115, 'not my kind', 34, RED) + t(190, 60, 'a stranger calls:|2, 4', 29) + g(hand(0, 0, 0, .32), 516, 268))
# ---- e1
put('setup.e1.0', ''.join(sheet(70 + i * 240, 170, n, 180, 250) + t(160 + i * 240, 470, f'{n} spots', 30) for i, n in enumerate((4, 8, 16))) + q(400, 130) , TBL)
put('setup.e1.1', sheet(70, 110, 8, 250, 340) + f'<rect x="206" y="288" width="108" height="156" fill="{W}"/>' + circ(262, 322, 15, RED) + hand(290, 385, -12, 1.1) + circ(262, 322, 15, RED) + t(190, 560, 'spread the dots evenly') + rect(470, 110, 250, 340, '#f3efe4', 4) + big(595, 310, '8', 110) + pencil(690, 360, 130) + t(600, 560, 'number on the back'), TBL)
put('setup.e1.2', F(person(0, 0, 1, '#e88a3a', ((-20, 84), (30, 84)), 'plait'), 400, 110, 1) + rect(355, 168, 88, 62, W, 4) + ''.join(thin(366, 184 + k * 15, 430, 184 + k * 15, '#a9bccd', 3) for k in range(3)) + rect(110, 232, 580, 230, BR, 10) + ''.join(sheet(165 + i * 180, 250, n, 120, 160) for i, n in enumerate((8, 16, 4))) + g(hand(0, 0, 0, .75), 240, 480) + rect(330, 490, 440, 84, W, 20) + t(550, 542, 'Which one looks best to you?', 27) + t(180, 130, 'you write it down', 26) + t(120, 560, 'the chooser', 26), '#efe0c2')
put('setup.e1.3', table(['train', 'picks'], [['4 spots', ''], ['8 spots', ''], ['16 spots', '']], 90, 40, [200, 420], 68) + table(['left', 'middle', 'right'], [['', '', '']], 90, 400, [207, 207, 206], 68) + t(400, 350, 'count by train', 27, TEAL) + t(400, 575, 'count by place', 27, TEAL), TBL)
put('setup.e1.4', F(person(0, 0, 1, '#e88a3a', ((-40, 60), (48, 10)), 'plait'), 400, 260, 1.3) + pn(30, 110, 240, 230) + t(150, 165, 'by the spots?', 29) + ''.join(sheet(50 + i * 70, 200, n, 58, 78) for i, n in enumerate((4, 8, 16))) + pn(530, 110, 240, 230) + t(650, 165, 'by the place?', 29) + t(650, 245, 'left, middle,|right', 27) + q(400, 120) + t(400, 545, 'What made people choose?', 31))
# ---- e2
put('setup.e2.0', ''.join(dart(600, y, 1, n) + t(150 if n < 1 else 130, y + 10, l, 29) for y, n, l in ((120, 0, 'no tail'), (300, 1, '30 cm tail'), (480, 2, '60 cm tail'))) + q(730, 320, 100), '#e9eef2')
P = lambda x, n, b: t(x + 90, 50, n, 30, TEAL) + b
put('setup.e2.1', P(10, '1', rect(40, 80, 130, 200, W, 2) + f'<line x1="105" y1="80" x2="105" y2="280" stroke="{RED}" stroke-width="4" stroke-dasharray="9 7"/>') + P(205, '2', poly([(300, 80), (365, 145), (365, 280), (235, 280), (235, 145)], W) + poly([(300, 80), (365, 145), (300, 145)], '#dfe7ee') + poly([(300, 80), (235, 145), (300, 145)], '#dfe7ee')) + P(400, '3', poly([(495, 80), (545, 200), (560, 280), (430, 280), (445, 200)], W) + poly([(495, 80), (552, 240), (495, 200)], '#dfe7ee') + poly([(495, 80), (438, 240), (495, 200)], '#dfe7ee')) + P(595, '4', dart(690, 180, 1, 0, -90)) + t(105, 320, 'fold, open', 25) + t(300, 320, 'corners in', 25) + t(495, 320, 'edges in', 25) + t(690, 320, 'fold in half,|wings down', 25) + ''.join(rect(130, 400 + i * 48, 420, 32, '#e6e1d2', 2) + ''.join(thin(142, 400 + i * 48 + k, 538, 400 + i * 48 + k, '#9a9a94', 2) for k in (10, 20)) for i in range(3)) + t(340, 575, '30 cm', 28) + t(645, 475, '3 strips,|3 cm wide', 28))
put('setup.e2.2', ground(430, '#dcc69c') + ''.join(thin(x, 432, x - 30, 600, '#c4ab7c', 3) for x in range(260, 820, 90)) + poly([(200, 432), (240, 432), (210, 600), (165, 600)], RED) + F(person(0, 0, 1, '#3f8fb0', ((-44, 70), (76, -8))), 110, 300, 1.1) + dart(262, 282, .75, 0, -4) + dashed([(330, 268), (450, 250), (560, 320), (620, 455)], '#8893a5', 4) + dart(640, 500, .8, 0) + ar(230, 560, 702, 560, RED, 5) + t(470, 592, 'measure to the nose', 25) + t(330, 408, 'start line', 26) + ar(290, 418, 236, 470, INK, 4), '#eaf1f4')
put('setup.e2.3', dart(500, 230, 1.55, 1) + thin(200, 320, 406, 320, INK, 4) + thin(200, 308, 200, 332, INK, 4) + thin(406, 308, 406, 332, INK, 4) + t(303, 365, '30 cm tail', 30) + ar(420, 130, 400, 200) + t(440, 110, 'tape under the back end', 28) + t(400, 500, 'five throws, the same gentle push', 29), '#e9eef2')
put('setup.e2.4', dart(620, 230, 1.35, 2) + thin(180, 310, 538, 310, INK, 4) + thin(180, 298, 180, 322, INK, 4) + thin(538, 298, 538, 322, INK, 4) + t(355, 355, '60 cm tail: two strips', 30) + ar(340, 130, 356, 200) + t(330, 110, 'tape the strips together', 28) + t(400, 480, 'five throws with the long tail,|then three with no tail', 29), '#e9eef2')
put('setup.e2.5', ''.join(rect(75 + i * 135, 220, 110, 110, W, 8) for i in range(5)) + f'<circle cx="400" cy="275" r="82" fill="none" stroke="{RED}" stroke-width="8"/>' + t(130, 190, 'smallest', 27) + t(670, 190, 'biggest', 27) + t(400, 410, 'the middle one', 31, RED) + t(400, 90, 'the five numbers of one row, in order', 30))
# ---- a1, a2, a3, p1, c1
put('setup.a1.2', rect(70, 70, 660, 400, W, 8) + thin(70, 270, 730, 270, INK, 4) + thin(470, 70, 470, 470, INK, 4) + t(270, 180, 'Bows', 34) + t(270, 365, 'The other|pigeon stays', 34) + q(600, 200, 80) + q(600, 400, 80) + t(400, 545, 'Count the strokes in each row.', 29))
def dancer(x, y, pose, f='#e88a3a', s=.62, flip=False):
    H = {'arms': ((-98, 14), (98, 14)), 'turn': ((-60, 40), (60, 40)), 'knee': ((-60, 50), (60, 50)), 'leap': ((-92, -34), (92, -34)), 'toss': ((-46, 70), (62, -62)), 'ready': ((-46, 66), (46, 66))}
    if pose == 'bow': return F(''.join(rect(a, 75, 19, 102, '#3b4260', 7) for a in (-22, 3)) + line([(0, 84), (62, 32)], 64) + line([(0, 84), (62, 32)], 56, f'stroke="{f}"') + line([(56, 50), (66, 120)], 19) + line([(56, 50), (66, 120)], 12, f'stroke="{SKIN}"') + circ(98, 20, 29, SKIN) + path('M74,4 a29,29 0 0 1 50,2 q-20,4 -26,26 q-14,-4 -24,-28Z', '#2b1d16') + dot(112, 30, 3.5), x, y, s, flip)
    b = person(0, 0, 1, f, H[pose])
    if pose == 'knee': b = person(0, 0, 1, f, H[pose]).replace(rect(3, 110 * .68 - 10, 19, 102, '#3b4260', 7), line([(12, 78), (56, 92), (50, 150)], 24) + line([(12, 78), (56, 92), (50, 150)], 17, 'stroke="#3b4260"'))
    if pose == 'toss': b += path('M44,-116 q30,-20 54,4 q-6,20 -34,20Z', '#8fc2e8')
    if pose == 'turn': b += path('M-56,196 a58,16 0 1 0 100,-10', w=6, col=RED) + poly([(36, 176), (62, 178), (48, 200)], RED)
    if pose == 'leap': b += el(0, 216, 50, 8, '#d9c3a0')
    return F(b, x, y - (16 if pose == 'leap' else 0), s, flip)
put('setup.a2.0', ''.join(pn(20 + (i % 3) * 260, 15 + (i // 3) * 290, 240, 280) + dancer(125 + (i % 3) * 260 - (20 if p == 'bow' else -12), 118 + (i // 3) * 290, p) + t(140 + (i % 3) * 260, 278 + (i // 3) * 290, f'{i+1} {l}', 27) for i, (p, l) in enumerate((('bow', 'bow'), ('arms', 'spread arms'), ('turn', 'turn round'), ('knee', 'lift one knee'), ('leap', 'leap'), ('toss', 'toss')))))
def crouch(x, flip, f): return F(line([(-12, 70), (34, 110), (2, 168)], 24) + line([(-12, 70), (34, 110), (2, 168)], 17, 'stroke="#3b4260"') + line([(10, 70), (54, 110), (24, 168)], 24) + line([(10, 70), (54, 110), (24, 168)], 17, 'stroke="#3b4260"') + rect(-32, 0, 64, 84, f, 16) + line([(20, 20), (-6, 60), (-44, 70)], 20) + line([(20, 20), (-6, 60), (-44, 70)], 13, f'stroke="{SKIN}"') + circ(6, -30, 31, SKIN) + path('M-27,-32 a33,33 0 0 1 66,0 q-20,-18 -34,-15 q-20,1 -32,15Z', '#2b1d16') + dot(20, -27, 3.6) + path('M14,-14 q9,6 16,-1', w=3), x, 260, 1.25, flip)
put('setup.a2.2', ground(470, '#dcc69c') + crouch(230, False, '#e88a3a') + crouch(570, True, '#3f8fb0') + t(400, 80, 'practise 3 times', 34) + t(400, 560, 'bent knees: a leap is coming', 29))
put('setup.a2.3', ''.join(pn(60 + i * 360, 120, 320, 330) + t(220 + i * 360, 180, f'round {i+1}', 34) + rect(160 + i * 360, 215, 120, 120, CREAM, 8) + t(220 + i * 360, 400, 'out of 6 moves', 27) for i in range(2)) + t(400, 70, 'moves that were out of step', 31) + t(400, 530, 'Did practice change anything?', 30))
put('setup.a3.0', cap(180, 260, '#2f86d4', 74) + cap(620, 260, RED, 74) + q(400, 300, 150) + t(180, 390, 'small blue things', 29) + t(620, 390, 'small red things', 29) + t(400, 500, 'smaller than your palm', 29))
put('setup.a3.1', rect(290, 130, 480, 330, '#dba888', 8) + el(410, 300, 92, 76, '#eac4a8') + el(650, 300, 92, 76, '#eac4a8') + t(410, 425, 'blue heap', 27) + t(650, 425, 'red heap', 27) + cap(400, 290, '#2f86d4', 22) + F(person(0, 0, 1, '#d85a8a', ((-44, 70), (96, 40)), 'plait'), 140, 240, 1.3) + cap(272, 284, '#2f86d4', 18) + rect(300, 30, 170, 70, INK, 10) + big(385, 78, '3:00', 42, W) + t(620, 78, 'for each colour', 28) + t(400, 560, 'first blue, then red', 29))
curve = lambda x, c: el(x, 330, 165, 105, '#dba888') + ''.join(cap(x - 120 + 40 * k, 352 - 62 * math.sin(math.pi * k / 6), c, 19 - 6 * (k % 2)) for k in range(7)) + cap(x, 372, c, 24)
put('setup.a3.2', t(400, 60, 'Lay out the colour that was harder to find', 32) + curve(190, '#2f86d4') + t(400, 425, 'or', 34) + curve(610, RED) + F(person(0, 0, 1, '#4f9a6a', ((-34, 84), (34, 84)), 'bun', grown=True, mouth='o'), 400, 165, .95) + t(400, 510, 'What does your visitor notice first?', 30))
hawk = path('M0,-14 C-26,-44 -74,-40 -104,-8 C-78,-14 -66,-6 -58,10 C-40,0 -22,4 -12,14 L-22,48 L0,40 L22,48 L12,14 C22,4 40,0 58,10 C66,-6 78,-14 104,-8 C74,-40 26,-44 0,-14Z', '#8a5a3a') + circ(0, -20, 15, '#a5754a') + poly([(-5, -28), (5, -28), (0, -42)], GOLD) + ''.join(thin(x, 2, x + 4, 14, '#5d3a22', 3) for x in (-70, -50, 46, 66))
put('setup.g2.2', ''.join(pn(25 + 122 * i, 90, 108, 150, '#fff3cf') + t(79 + 122 * i, 155, f'{i+1}|point' + ('s' if i else ''), 27) for i in range(3)) + t(205, 60, 'this turn', 28) + pn(425, 70, 170, 210, '#f7d3cc') + t(510, 112, 'HAWK', 32, RED) + F(hawk, 510, 185, .72) + ar(618, 175, 690, 175) + t(735, 192, '0', 64, RED) + pn(120, 310, 560, 250) + t(400, 352, 'Score page', 30) + ''.join(rect(150 + 125 * i, 375, 125, 62, '#fff3cf', 0) + t(212 + 125 * i, 415, f'turn {i+1}', 27) + rect(150 + 125 * i, 437, 125, 92, W, 0) for i in range(4)) + t(212, 498, '5', 44) + t(337, 498, '0', 44, RED) + pencil(430, 505, -215, .8), '#dcc69c')
put('setup.p1.2', table(['', 'morning', 'midday'], [['day 1', '', ''], ['day 2', '', ''], ['day 3', '', '']], 90, 70, [180, 220, 220], 100) + t(400, 540, 'the number of calls in five minutes', 29))
SH = lambda x, y, w, h: rect(x, y, w, h, '#f8f3e6', 3) + ''.join(thin(x + 30 + i * 52, y + 4, x + 30 + i * 52, y + h - 4, '#e6dcc4', 3) for i in range(int(w / 52)))
put('setup.c1.0', ground(470, '#dcc69c') + SH(400, 60, 360, 330) + ''.join(f'<rect x="{x}" y="160" width="120" height="120" rx="10" fill="none" stroke="{TEAL}" stroke-width="5" stroke-dasharray="12 9"/>' + q(x + 60, 250, 80) for x in (435, 605)) + t(495, 330, 'open:|seen', 27) + t(665, 330, 'shut:|not seen', 27) + F(person(0, 0, 1, '#e88a3a', hair='plait'), 90, 290, 1.1) + ''.join(el(170 + i * 62, 530 + (i % 2) * 14, 17, 8, BR2) + t(170 + i * 62, 580, str(i + 1), 24) for i in range(5)) + t(630, 550, '5 big steps away', 28))
put('setup.c1.1', rect(40, 60, 190, 250, W, 3) + t(135, 360, 'paper', 27) + ''.join(g(rect(-12, -50, 24, 100, c, 3) + poly([(-12, -50), (12, -50), (0, -78)], c), 290 + i * 38, 200) for i, c in enumerate((RED, GOLD, BLUE, PG))) + t(345, 360, 'colours', 27) + tape(510, 190, 1.1) + t(515, 360, 'tape', 27) + sciss(660, 190) + t(680, 360, 'scissors', 27) + pn(60, 410, 320, 120) + t(220, 482, 'open: 2 seconds', 31) + pn(420, 410, 320, 120) + t(580, 482, 'shut: 2 seconds', 31))
put('setup.c1.3', table(['turn', '1', '2', '3', '4', '5', '6'], [['open or shut', '', '', '', '', '', ''], ['seen?', '', '', '', '', '', '']], 40, 70, [204, 86, 86, 86, 86, 86, 86], 84) + pn(40, 380, 720, 130) + t(70, 455, 'I will change:', 31, TEAL, 'start') + thin(300, 460, 720, 460, '#a9bccd', 4))
