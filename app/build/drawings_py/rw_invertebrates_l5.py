"""sci.animals.invertebrates.L5: cards, words and steps. python3 rw_invertebrates_l5.py <out folder>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1]; sys.argv = [sys.argv[0], '/tmp/_rw_inv5']; os.makedirs('/tmp/_rw_inv5', exist_ok=True)
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, arrow, curve, ant
from l45_h4 import rect, path, dashed
from l5_two_strands import big
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ln(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def st(d, col, w=5): return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ar(x1, y1, x2, y2, col='#2f6fd0', w=7):
    a = math.atan2(y2 - y1, x2 - x1); c, s = math.cos(a), math.sin(a); h = w * 2.6
    bx, by = x2 - c * h, y2 - s * h
    return ln(x1, y1, bx, by, col, w) + f'<polygon points="{x2:.0f},{y2:.0f} {bx - s*h*.6:.0f},{by + c*h*.6:.0f} {bx + s*h*.6:.0f},{by - c*h*.6:.0f}" fill="{col}"/>'
def t(x, y, s, size=28, col=INK, a='middle'): return big(x, y, s, size, col, a)
def save(k, b): open(f'{OUT}/{k}.svg', 'w').write(wrap(b))
RED, BLUE, PUR, FOOT, SHELL, OCT, GRN = '#e0453c', '#4aa3df', '#a98bd6', '#6fb3e8', '#c9a06a', '#e2793f', '#5fae4a'
SKIN, MOMSKIN, HAIR, NERVE, SAND, STEEL, PINK, YEL = '#a9714a', '#94603d', '#2a2030', '#d4252f', '#ead9b0', '#c9ced8', '#f3a9bd', '#f6c744'
# ---- animals
def octo(s=1, c=OCT, arms=True, eyes=True, mantle=True):
    b = ''
    if arms:
        for i in range(8):
            x = -98 + i * 28; e = -230 + i * 66
            b += tube(f'M{x*.5:.0f},40 C{x*.9:.0f},90 {e*.8:.0f},70 {e},{150 - abs(i-3.5)*12:.0f} q{-14 if i<4 else 14},18 {-26 if i<4 else 26},2', 17, c)
    if mantle: b += el(0, -40, 74, 92, c)
    b += el(0, 30, 62, 38, c)
    if eyes: b += circ(-26, 20, 13, '#fff') + dot(-26, 20, 6) + circ(26, 20, 13, '#fff') + dot(26, 20, 6)
    return g(b, 0, 0, s)
def star(r=100, c='#e9a23b', k=.42):
    p = [((r if i % 2 == 0 else r * k) * math.sin(i * math.pi / 5), -(r if i % 2 == 0 else r * k) * math.cos(i * math.pi / 5)) for i in range(10)]
    d = 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in p) + 'Z'
    return f'<path d="{d}" fill="{c}" stroke="{INK}" stroke-width="26" stroke-linejoin="round"/><path d="{d}" fill="{c}" stroke="{c}" stroke-width="18" stroke-linejoin="round"/>'
def sponge(c='#e5a93a', w=1): 
    return g(path('M-46,-80 C-74,-20 -64,40 -40,84 L40,84 C64,40 74,-20 46,-80Z', c) + el(0, -80, 46, 14, '#8a5a1c') + ''.join(dot(x, y, 5, '#8a5a1c') for x, y in ((-40, -40), (-10, -30), (28, -44), (-30, 0), (8, 6), (42, -4), (-36, 40), (0, 46), (32, 36))), 0, 0, 1) if w == 1 else f'<g transform="scale({w} 1)">{sponge(c)}</g>'
def jelly(c='#c7aee8'):
    return ''.join(tube(f'M{x},10 q{-12 if k%2 else 12},34 0,62 t0,{40 - abs(x)*.3:.0f}', 6, c) for k, x in enumerate((-58, -30, 0, 30, 58))) + path('M-82,14 C-84,-88 84,-88 82,14 Q62,2 42,14 Q20,2 0,14 Q-20,2 -42,14 Q-62,2 -82,14Z', c)
def snail(mant=None, body='#dfc08a', shell=SHELL):
    b = path('M-120,60 C-90,30 60,40 84,10 C90,-20 130,-16 126,18 C124,52 90,66 60,66 L-110,66Z', body) + tube('M108,-8 L100,-46', 5, body) + tube('M120,-4 L128,-42', 5, body) + dot(100, -50, 7) + dot(129, -46, 7)
    if mant: b += path('M-78,46 C-40,74 30,70 52,34 L40,20 L-66,24Z', mant)
    return b + circ(-14, -20, 66, shell) + st('M-14,-20 q14,-8 16,8 q-2,24 -28,20 q-32,-8 -24,-42 q12,-36 50,-28 q32,12 28,50', '#7d5a30', 5)
def fish(c=BLUE): return poly([(50, 0), (104, -40), (98, 42)], c) + el(0, 0, 76, 42, c) + circ(-42, -10, 9, '#fff') + dot(-43, -10, 4) + st('M-18,-30 Q4,0 -18,30', INK, 3)
def prawn(lab=False):
    L = '#f0a08a'; b = ''
    b += st('M-236,-62 C-300,-120 -330,-130 -380,-120', '#8a4fc0', 6) + st('M-236,-52 C-310,-80 -340,-76 -384,-60', '#8a4fc0', 6)
    for k in range(3): b += st(f'M{-206+k*18},8 l-10,24 l12,14', '#d4252f', 9)
    for k in range(3): b += st(f'M{-150+k*20},14 l-14,46 l-16,18', '#e88a1a', 9)
    for k in range(5): b += st(f'M{-84+k*30},16 l-20,62 l10,70 l-12,10', '#2f6fd0', 9)
    for k, (x, y) in enumerate(((94, 26), (138, 32), (180, 44), (218, 66), (250, 96))): b += tube(f'M{x},{y} l-10,46', 12, '#3f9a4c')
    b += path('M-262,-84 L-150,-76 C-60,-84 20,-70 62,-50 L62,24 C-20,26 -140,22 -214,10 C-236,0 -240,-30 -226,-56Z', L) + circ(-204, -40, 11, '#fff') + dot(-206, -40, 6)
    for k, (x, y, r) in enumerate(((84, -14, 0), (126, -8, 8), (168, 4, 18), (206, 26, 32), (238, 58, 48), (258, 96, 66))): b += g(rect(-25, -40 + k * 3, 50, 80 - k * 6, L, 14), x, y, 1, r)
    return b + g(path('M0,0 L-46,70 L-14,78Z', '#e86a9a') + path('M0,0 L46,70 L14,78Z', '#e86a9a') + path('M0,0 L-13,82 L13,82Z', L), 270, 130, 1, -8)
def crab(s=1): return g(''.join(line([(sx * 30, 4 + k * 8), (sx * 62, -6 + k * 14), (sx * 72, 22 + k * 14)], 6) for sx in (-1, 1) for k in range(4)) + line([(-30, -12), (-58, -40)], 7) + line([(30, -12), (58, -40)], 7) + circ(-60, -46, 14, RED) + circ(60, -46, 14, RED) + el(0, 4, 44, 28, RED) + circ(-13, -24, 6, '#fff') + circ(13, -24, 6, '#fff') + dot(-13, -24, 3) + dot(13, -24, 3), 0, 0, s)
def shrimp(s=1): return g(path('M-60,0 C-40,-34 30,-34 60,6 C66,24 56,34 46,30 C36,10 -30,16 -60,0Z', '#f4a07c') + st('M-58,-4 q-26,-26 -44,-22', INK, 3) + ''.join(ln(x, 10, x - 6, 30) for x in (-30, -14, 2, 18)) + dot(-44, -8, 4), 0, 0, s)
def collar(s=1, bac=True, thread=True):
    b = (st('M0,-44 q22,-36 0,-74 t0,-74', INK, 6) if thread else '') + ''.join(st(f'M{x},-36 L{x*1.5:.0f},-118', '#b0478a', 7) for x in (-36, -24, -12, 12, 24, 36)) + el(0, 0, 54, 48, '#f6c0d2') + circ(0, 6, 17, '#b0478a')
    if bac: b += ''.join(el(x, y, 9, 5, GRN, r) for x, y, r in ((-62, -92, 30), (60, -76, -20), (-58, -64, 80), (62, -106, 60)))
    return g(b, 0, 0, s)
# ---- people and things
def person(x, y, s=1, who='girl', eyes='open', arms=((-60, 150), (60, 150)), legs=False, back=False):
    sk, sh = (SKIN, '#e8862e') if who == 'girl' else (MOMSKIN, '#3c9a7a')
    b = rect(-50, 46, 100, 130, sh, 26)
    if legs: b += rect(-34, 170, 28, 90, '#4f6fb0' if who == 'girl' else '#8a4f6a', 6) + rect(6, 170, 28, 90, '#4f6fb0' if who == 'girl' else '#8a4f6a', 6)
    if who == 'girl': b = line([(-38, 10), (-58, 60), (-52, 96)], 18) + b
    else: b = circ(36, -30, 20, HAIR) + b
    b += rect(-12, 30, 24, 26, sk, 4) + circ(0, 0, 44, sk) + path('M-46,-2 C-50,-64 50,-64 46,-2 C30,-32 -12,-36 -46,-2Z', HAIR)
    b += (st('M-22,2 q7,7 14,0', INK, 4) + st('M8,2 q7,7 14,0', INK, 4)) if eyes == 'shut' else dot(-15, 2, 5) + dot(15, 2, 5)
    b += st('M-11,22 q11,8 22,0', INK, 4)
    for sx, a in zip((-42, 42), arms):
        p = f'M{sx},72 ' + ' '.join(f'L{ax},{ay}' for ax, ay in ([a] if not isinstance(a[0], tuple) else a)); e = a if not isinstance(a[0], tuple) else a[-1]
        b += tube(p, 18, sh) + circ(e[0], e[1], 13, sk)
    return g(b, x, y, s)
def table(y=470): return f'<rect x="-10" y="{y}" width="820" height="{620-y}" fill="#d9b98a" stroke="{INK}" stroke-width="4"/>'
def sheet(x, y, w, h, body=''): return rect(x, y, w, h, '#fffdf5', 4) + body
def grid(x, y, cols, rows, widths, rh=62, size=24):
    W = sum(widths); b = rect(x, y, W, rh * (len(rows) + 1), '#fffdf5', 4) + rect(x, y, W, rh, '#dcebd2', 4); cx = x
    for c, w in zip(cols, widths):
        P = c.split('|'); b += ''.join(t(cx + w / 2, y + rh / 2 + 8 + (i - (len(P) - 1) / 2) * 26, q, size) for i, q in enumerate(P)); cx += w
        if cx < x + W - 1: b += ln(cx, y, cx, y + rh * (len(rows) + 1))
    for i, r in enumerate(rows): b += ln(x, y + rh * (i + 1), x + W, y + rh * (i + 1)) + t(x + widths[0] / 2, y + rh * (i + 1.5) + 8, r, size)
    return b
def pencil(x, y, rot=0, s=1): return g(rect(-90, -11, 150, 22, '#f0b93a', 2) + poly([(60, -11), (96, 0), (60, 11)], '#f4e3c0') + dot(91, 0, 5) + rect(-108, -11, 20, 22, '#e88a92', 4), x, y, s, rot)
def chana(x, y, r=10): return circ(x, y, r, '#d9a860')
def heap(x, y, n=18, r=10):
    b, k, row = '', 0, 7
    while k < n and row > 0:
        for i in range(min(row, n - k)): b += chana(x + (i - (row - 1) / 2) * r * 2.1, y - (7 - row) * r * 1.5, r); k += 1
        row -= 1
    return b
SPOTS = [(-180, -18), (-140, 22), (-150, -38), (-110, -10), (-96, 34), (-88, -46), (-62, 6), (-50, -26), (-40, 42), (-20, -54), (-12, 12), (4, -24), (14, 48), (34, -46), (40, 10), (62, -16), (70, 38), (84, -48), (100, 4), (118, 32), (126, -26), (152, 6), (172, -14), (160, 32), (-170, 8), (-122, 46), (-6, -4), (52, 56), (106, -62), (-70, 54)]
def plate(x, y, s=1, coin=(84, 14), things=True):
    b = el(0, 0, 250, 104, STEEL) + el(0, -4, 214, 82, '#eef1f5')
    if things: b += ''.join(chana(a, c * .95, 8) for a, c in SPOTS) + (circ(coin[0], coin[1], 15, '#e8ecf2') + t(coin[0], coin[1] + 8, '1', 23) if coin else '')
    return g(b, x, y, s)
def tumbler(x, y, w=110, h=150, lvl=None, col=BLUE, glass=True):
    k = w * .1; b = f'<path d="M{x},{y} L{x+w},{y} L{x+w-k},{y+h} L{x+k},{y+h}Z" fill="{"#f4fafd" if glass else STEEL}" stroke="none"/>'
    if lvl: yy = y + h * (1 - lvl); e = k * (1 - lvl); b += f'<path d="M{x+e:.0f},{yy:.0f} L{x+w-e:.0f},{yy:.0f} L{x+w-k},{y+h} L{x+k},{y+h}Z" fill="{col}"/>'
    return b + f'<path d="M{x},{y} L{x+k},{y+h} L{x+w-k},{y+h} L{x+w},{y}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
def steel(x, y, w=110, h=140): return tumbler(x, y, w, h, glass=False) + el(x + w / 2, y, w / 2, 11, '#eef1f5')
def phone(x, y, s=1): return g(rect(-36, -66, 72, 132, '#2b3350', 12) + rect(-28, -52, 56, 100, '#e6f4fb', 4) + t(0, 8, '0:00', 23), x, y, s)
def bottle(x, y, s=1, balloon=False, band=False, rot=0):
    b = path('M-24,-150 L-24,-116 C-26,-90 -70,-90 -70,-50 L-70,120 Q-70,140 -50,140 L50,140 Q70,140 70,120 L70,-50 C70,-90 26,-90 24,-116 L24,-150Z', '#dff0f8')
    if balloon: b += path('M-22,-148 C-14,-110 -44,-80 -44,-30 C-44,20 -18,44 0,44 C18,44 44,20 44,-30 C44,-80 14,-110 22,-148Z', '#e8574a') + path('M-32,-156 L32,-156 L30,-128 L-30,-128Z', '#e8574a')
    if band: b += line([(-30, -124), (30, -124)], 8, 'stroke="#8a5a1c"')
    return g(b, x, y, s, rot)
def hand(x, y, rot=0, s=1, c=SKIN): return g(rect(-40, 112, 80, 120, '#e8862e' if c == SKIN else '#3c9a7a', 8) + ''.join(rect(-42 + k * 21, (14, 2, 4, 18)[k], 20, 74, c, 10) for k in range(4)) + rect(-42, 56, 84, 74, c, 20) + g(rect(-11, 0, 22, 62, c, 11), 56, 52, 1, 30), x, y, s, rot)
def lemon(x, y, s=1): return g(el(0, 0, 46, 34, YEL) + circ(48, 0, 9, YEL), x, y, s)
def chair(x, y, s=1, c='#c98a4a'): return g(rect(-40, -110, 80, 12, c, 4) + rect(-40, -110, 12, 190, c, 3) + rect(28, -110, 12, 190, c, 3) + rect(-40, -76, 80, 12, c, 4) + rect(-48, -10, 96, 22, c, 5) + rect(-48, 12, 13, 74, c, 3) + rect(35, 12, 13, 74, c, 3), x, y, s)
def funnel(x, y, s=1, plug=None):
    b = path('M-110,-120 L110,-120 L26,-10 L26,70 L-26,70 L-26,-10Z', '#e4f1f8')
    if plug == 'loose': b += circ(0, 24, 22, '#fff') + st('M-12,18 q12,-10 20,4 M-10,30 q12,8 20,-4', '#b9bfca', 3)
    if plug == 'firm': b += rect(-24, -12, 48, 78, '#fff', 8) + ''.join(st(f'M-18,{k} q9,-9 18,0 t18,0', '#a9b0bd', 3) for k in range(2, 62, 11))
    return g(b, x, y, s)
def qm(x, y, size=90, col=RED): return t(x, y, '?', size, col)
def things(cells, n=3):
    "what you need: (drawing, scale, word)"
    rows = -(-len(cells) // n); b = rect(16, 16, 768, 568, '#f1e0bd', 22); h = 560 / rows
    for i, (body, s, w) in enumerate(cells):
        r = i // n; m = min(n, len(cells) - r * n); x = 20 + 760 / m * (i % n + .5); y = 20 + h * (r + .5)
        b += g(body, x, y - 22, s) + t(x, y + h / 2 - 22, w, 26)
    return b
# ==== opening and cards
rock = path('M420,600 L420,300 C440,210 520,180 560,130 C640,90 740,110 810,90 L810,600Z', '#8f97a6') + path('M560,600 C540,500 590,440 570,380 C600,350 640,400 630,460 C620,520 650,560 640,600Z', '#2b3146')
save('hook', rock + g(octo(.5), 630, 215) + tube('M600,246 C560,300 596,350 600,400 C604,440 590,470 604,505', 14, OCT) + person(200, 190, 1.35, eyes='shut', arms=(((-66, 130), (-14, 118)), ((66, 130), (14, 118)))) + ''.join(circ(200, 190 + k * 1.35, 7, '#fff') for k in (84, 118, 150)) + t(200, 500, 'fingers find the hole', 28) + t(200, 536, 'of a button', 28) + f'<rect x="436" y="530" width="120" height="0"/>' + t(720, 470, 'an arm', 27, '#fff') + t(720, 504, 'in a crack', 27, '#fff'))
def six():
    c = [(sponge(), .95, 'sponges', '#fbe8b8'), (jelly(), .85, 'cnidarians', '#f9d9e4'), (snail(), .72, 'molluscs', '#e6dcf6'), (g(prawn(), 24, 0), .25, 'arthropods', '#d6ecf6'), (star(78), .95, 'echinoderms', '#fbdcc0'), (fish(), .95, 'chordates', '#dcebd2')]
    return ''.join(circ(140 + i % 3 * 260, 138 + i // 3 * 290, 112, f) + g(b, 140 + i % 3 * 260, 138 + i // 3 * 290, s) + t(140 + i % 3 * 260, 282 + i // 3 * 290, w, 29) for i, (b, s, w, f) in enumerate(c))
save('expl.0', six()); save('term.0', six())
CC = rect(0, 400, 800, 200, '#f0b7cb', 0) + t(400, 580, 'wall of the sponge', 28) + g(collar(), 400, 420, 1.75)
save('expl.1.1', CC + ar(60, 130, 250, 190) + ar(740, 130, 550, 190) + t(110, 100, 'water', 30, '#2f6fd0') + t(690, 100, 'water', 30, '#2f6fd0') + ln(560, 90, 420, 120) + t(600, 62, 'thread that beats', 28) + ln(200, 330, 320, 290) + t(110, 340, 'ring of tiny', 28) + t(110, 372, 'fingers', 28) + ln(640, 330, 520, 285) + t(690, 340, 'bacteria', 28) + t(690, 372, '(the food)', 28))
save('term.4', CC + ln(560, 90, 420, 120) + t(600, 62, 'thread that beats', 28) + ln(200, 330, 320, 290) + t(110, 340, 'ring of tiny', 28) + t(110, 372, 'fingers', 28) + ln(640, 330, 520, 285) + t(690, 340, 'food', 28) + t(690, 372, 'specks', 28))
save('expl.2', g(sponge(), 140, 290, 1.7) + g(sponge(w=.6), 400, 290, 1.7) + g(sponge(), 660, 290, 1.7) + ''.join(st(f'M{400+sx*70},{y} q{sx*16},-14 {sx*32},0 t{sx*32},0', '#8fae5a', 8) for sx in (-1, 1) for y in (190, 260, 330)) + ar(232, 290, 296, 290, INK, 6) + ar(504, 420, 568, 420, INK, 6) + t(140, 500, 'relaxed', 30) + t(400, 500, 'squeezed thin', 30) + t(660, 500, 'relaxed again', 30) + t(400, 550, 'slime carries the dirt away', 28, '#5f7d2c'))
rc = [(60, 40), (100, 90), (150, 50), (200, 100), (240, 40), (80, 150), (180, 160), (250, 140), (130, 120)]
def quad(i, b, w):
    x, y = 14 + i % 2 * 392, 12 + i // 2 * 294
    return rect(x, y, 380, 282, '#eaf4f8', 14) + g(b, x, y) + t(x + 190, y + 262, w, 27)
RS = '#d9503f'
save('expl.3', quad(0, g(sponge(RS), 190, 84, .72) + line([(60, 160), (320, 160)], 8) + ''.join(ln(x, 152, x, 168, '#fff', 3) for x in range(70, 320, 14)) + ''.join(dot(x, y, 7, RS) for x, y in ((120, 190), (160, 206), (200, 188), (240, 210), (270, 188))), '1. pressed through cloth') + quad(1, ''.join(dot(x + 30, y + 10, 8, RS) for x, y in rc), '2. loose cells') + quad(2, ''.join(dot(cx + dx, cy + dy, 9, RS) for cx, cy in ((90, 90), (200, 140), (290, 80)) for dx, dy in ((0, 0), (16, 2), (-15, 4), (6, 16), (-8, -14), (10, -14), (-6, 18))), '3. cells stick together') + quad(3, g(sponge(RS), 90, 130, .5) + g(sponge(RS), 190, 124, .6) + g(sponge(RS), 290, 134, .45), '4. small new sponges'))
def bag(flip=False):
    b = path('M-110,150 L-110,-60 C-110,-150 110,-150 110,-60 L110,150 L62,150 L62,-46 C62,-94 -62,-94 -62,-46 L-62,150Z', '#f7d9e4') + st('M-110,150 L-110,-60 C-110,-150 110,-150 110,-60 L110,150', '#c2558a', 9) + st('M-62,150 L-62,-46 C-62,-94 62,-94 62,-46 L62,150', '#3f9a7c', 9)
    b += ''.join(tube(f'M{x},154 q{18*k},40 0,70', 12, '#e88ab0') for x, k in ((-98, 1), (-74, -1), (74, 1), (98, -1)))
    return f'<g transform="scale(1 {-1 if flip else 1})">{b}</g>'
save('expl.4.0', g(f'<g transform="translate(0 70) scale(1.2 .74) translate(0 -70)">{bag()}</g>', 200, 200) + g(bag(True), 600, 330, .95) + rect(470, 478, 260, 34, '#9aa1ad', 8) + t(200, 52, 'jellyfish', 32) + t(600, 52, 'sea anemone', 32) + t(200, 262, 'stomach', 26) + t(600, 340, 'stomach', 26) + t(200, 402, 'opening', 26, RED) + ar(200, 372, 200, 318, RED) + t(600, 118, 'opening', 26, RED) + ar(600, 130, 600, 184, RED) + ln(330, 470, 300, 250, '#c2558a', 3) + ln(440, 470, 500, 420, '#c2558a', 3) + t(385, 496, 'outer', 25, '#c2558a') + t(385, 522, 'layer', 25, '#c2558a') + ln(90, 476, 128, 250, '#3f9a7c', 3) + t(90, 502, 'inner layer', 25, '#2d7a60') + t(600, 560, 'rock', 26))
def case(stage, s=1):
    b = rect(-100, -60, 200, 200, '#f6c0d2', 30) + el(0, 40, 62, 74, '#fff3c4')
    if stage < 2: b += st('M0,-28 L0,10 C40,10 40,34 0,34 C-44,34 -44,58 0,58 C38,58 38,82 0,82', '#7a3fa0', 9)
    if stage == 0: b += rect(-26, -48, 52, 15, '#8a5a1c', 5)
    else: b += g(rect(-26, -8, 52, 15, '#8a5a1c', 5), -42, -56, 1, -60)
    b += st('M54,-60 L62,-98', INK, 6)
    if stage == 2: b += st('M0,-30 L0,-170', '#7a3fa0', 11) + ''.join(ln(0, -y, sx * 15, 12 - y, INK, 4) for y in (70, 95, 120) for sx in (-1, 1))
    return g(b, 0, 0, s)
save('expl.5', g(case(0), 140, 360, 1.1) + g(case(1), 400, 360, 1.1) + g(case(2), 660, 360, 1.1) + g(shrimp(1.1), 480, 224) + g(shrimp(1.5), 672, 158) + ln(250, 210, 208, 250) + t(252, 196, 'trigger', 25) + ln(60, 226, 128, 306) + t(56, 212, 'lid', 25) + t(140, 400 + 150, '1. thread packed', 26) + t(400, 550, '2. trigger touched,', 26) + t(400, 580, 'lid opens', 26) + t(660, 550, '3. thread shoots', 26) + t(660, 580, 'into the shrimp', 26))
save('term.8', g(case(0), 210, 340, 1.35) + g(case(2), 590, 340, 1.35) + t(210, 575, 'thread coiled inside', 28) + t(590, 575, 'thread shot out', 28))
def polyp(alg=True, c='#f3a9bd', cup='#d8cdb8'):
    b = path('M-130,170 L-130,20 L-96,20 L-96,110 L96,110 L96,20 L130,20 L130,170Z', cup)
    b += ''.join(tube(f'M{x},-62 C{x*1.2:.0f},-110 {x*1.5:.0f},-120 {x*1.7:.0f},-150', 15, c) for x in (-76, -50, 50, 76))
    b += path('M-92,106 L-92,-50 Q-90,-72 -60,-70 L-26,-66 L-26,-10 C-60,0 -60,70 0,70 C60,70 60,0 26,-10 L26,-66 L60,-70 Q90,-72 92,-50 L92,106Z', c)
    if alg: b += ''.join(circ(x, y, 7, '#6d8f2a') for x, y in ((-76, -40), (-76, -10), (-78, 24), (-74, 58), (-50, 86), (-16, 90), (20, 90), (54, 84), (76, 56), (78, 20), (76, -14), (74, -44)))
    return b
save('expl.6.0', g(polyp(), 400, 270, 1.45) + ln(180, 130, 262, 110) + t(110, 120, 'tentacles', 28) + t(110, 150, 'that sting', 28) + ln(400, 70, 400, 160) + t(400, 54, 'mouth', 28) + t(400, 310, 'stomach', 27) + ln(660, 270, 522, 300) + t(715, 262, 'algae', 28, '#55721c') + ln(660, 440, 580, 440) + t(715, 440, 'limestone', 27) + t(715, 470, 'cup', 27) + t(400, 575, 'one polyp, cut open', 28))
save('expl.7', g(polyp(c='#c9a877'), 205, 270, 1.15) + g(polyp(False, '#f7f4ee', '#ffffff'), 595, 270, 1.15) + ''.join(circ(x, y, 9, '#6d8f2a') for x, y in ((470, 60), (520, 40), (690, 54), (735, 90))) + ar(560, 110, 528, 62, '#6d8f2a', 5) + ar(630, 110, 676, 66, '#6d8f2a', 5) + t(205, 510, 'algae inside,', 29) + t(205, 544, 'brown and green', 29) + t(595, 510, 'algae gone, you see', 29) + t(595, 544, 'the white limestone', 29))
mus = path('M-120,30 C-110,-50 40,-90 130,-20 C120,10 60,16 -120,30Z', SHELL) + path('M-120,34 C-60,24 60,24 128,-10 C124,60 -40,90 -120,34Z', SHELL) + path('M-104,32 C-40,14 60,16 122,-12 C60,40 -40,44 -104,32Z', PUR) + path('M-30,34 q-14,50 -50,60 q40,8 66,-56Z', FOOT)
oct2 = octo(1, FOOT, mantle=False, eyes=False) + el(0, -40, 74, 92, PUR) + el(0, 30, 62, 38, '#f1cfa8') + circ(-26, 24, 13, '#fff') + dot(-26, 24, 6) + circ(26, 24, 13, '#fff') + dot(26, 24, 6)
sn2 = path('M-120,62 L84,62 C130,62 130,40 120,36 L-100,36Z', FOOT) + path('M84,46 C84,-20 130,-20 128,20 L122,46Z', '#f1cfa8') + tube('M104,-6 L98,-44', 5, '#f1cfa8') + tube('M118,-4 L126,-40', 5, '#f1cfa8') + path('M-84,42 C-40,52 30,50 62,40 L50,10 L-74,12Z', PUR) + circ(-14, -22, 62, SHELL) + st('M-14,-22 q14,-8 16,8 q-2,22 -28,18 q-30,-8 -22,-40 q12,-34 48,-26 q30,12 26,48', '#7d5a30', 5)
save('expl.8.0', g(sn2, 150, 200, 1.05) + g(mus, 150, 420, 1) + g(oct2, 540, 200, .86) + t(150, 306, 'snail', 29) + t(210, 524, 'mussel', 29) + t(540, 410, 'octopus', 29) + ''.join(circ(x, 568, 14, c) + t(x + 24, 577, w, 27, INK, 'start') for x, c, w in ((130, PUR, 'mantle'), (350, FOOT, 'foot'), (540, SHELL, 'shell'))))
save('expl.9.0', g(prawn(), 420, 210, 1.0) + t(64, 62, '2 feelers', 27, '#8a4fc0', 'start') + t(112, 300, '3 jaws', 27, '#d4252f') + ln(160, 290, 208, 262, '#d4252f') + t(112, 372, '3 hold food', 27, '#b9690a') + ln(196, 360, 244, 306, '#b9690a') + t(340, 430, '5 walking legs', 27, '#2f6fd0') + t(540, 372, '5 paddles', 27, '#2f7a3c') + t(700, 470, '1 tail fan', 27, '#c43c74') + t(400, 530, '2 + 3 + 3 + 5 + 5 + 1 = 19 pairs', 31))
W2 = '#2f6fd0'
def arm5(r0, r1, col=W2, w=12): return ''.join(ln(r0 * math.sin(k * 2 * math.pi / 5), -r0 * math.cos(k * 2 * math.pi / 5), r1 * math.sin(k * 2 * math.pi / 5), -r1 * math.cos(k * 2 * math.pi / 5), col, w) for k in range(5))
save('expl.10.0', g(star(215), 330, 320) + g(arm5(52, 196) + f'<circle r="52" fill="none" stroke="{W2}" stroke-width="12"/>' + ''.join(dot((r * math.sin(a) + sx * 15 * math.cos(a)), (-r * math.cos(a) + sx * 15 * math.sin(a)), 6, '#fff') for a in [k * 2 * math.pi / 5 for k in range(5)] for r in range(84, 196, 26) for sx in (-1, 1)), 330, 320) + st('M364,360 L412,408', W2, 9) + circ(418, 414, 17, '#fff') + ''.join(dot(x, y, 3) for x, y in ((412, 408), (424, 410), (418, 420))) + ar(600, 500, 444, 424) + t(690, 496, 'sea water', 28, W2) + t(690, 526, 'comes in', 28, W2) + t(655, 388, 'sieve plate', 28) + ln(580, 384, 438, 408) + t(655, 180, 'ring canal', 28) + ln(580, 186, 376, 292) + t(140, 90, 'canal in each arm', 28) + ln(190, 104, 322, 170) + t(110, 560, 'white dots: tube feet', 27, INK, 'start'))
def foot(l, b1, b2): return rect(-170, -14, 340, 34, '#e9a23b', 6) + el(0, -14 - b2, b1, b2, '#9fd0f2') + rect(-15, 4, 30, l, '#9fd0f2', 12) + el(0, l + 8, 30, 12, '#e9a23b')
save('expl.10.1', g(foot(90, 46, 60), 205, 230) + g(foot(220, 28, 34), 595, 230) + ar(520, 180, 560, 196, RED) + ar(670, 180, 630, 196, RED) + ar(595, 300, 595, 400, W2) + t(205, 76, 'full bulb', 28) + t(595, 130, 'squeezed bulb', 28, RED) + t(205, 370, 'short foot', 28) + t(595, 506, 'long foot', 28) + t(400, 575, 'The same foot, a moment later', 28) + t(205, 262 + 160, '(blue is water)', 26, W2))
def ball(side): 
    a = 'M-58,-118 C-170,-80 -170,110 0,124 C170,110 170,-80 58,-118 C30,-126 24,-80 24,-30 C24,10 -24,10 -24,-30 C-24,-80 -30,-126 -58,-118Z'
    return path(a, '#dcebd2')
save('expl.11.0', g(ball(0), 205, 270, 1.15) + g(ball(1), 595, 270, 1.15) + el(205, 138, 40, 10, '#e88a1a') + el(595, 418, 40, 12, '#e88a1a') + t(205, 84, 'first dent = mouth', 29, '#b9690a') + t(595, 84, 'first dent = the other end', 27) + t(595, 466, 'new opening = mouth', 29, '#b9690a') + t(205, 520, 'most snails', 28) + t(205, 552, 'and insects', 28) + t(595, 520, 'starfish, fish', 28) + t(595, 552, 'and you', 28))
def cell5(i, body, w1, w2):
    x, y = (14 + i * 260, 12) if i < 3 else (144 + (i - 3) * 260, 306)
    return rect(x, y, 252, 282, '#fffdf5', 12) + g(body, x + 126, y + 108) + t(x + 126, y + 236, w1, 28) + t(x + 126, y + 268, w2, 25, NERVE)
pts = [(-60, -4), (-34, -40), (0, -56), (34, -40), (60, -4), (-20, -8), (20, -8), (0, -28)]
net = ''.join(ln(*pts[a], *pts[b], NERVE, 4) for a, b in ((0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (5, 1), (5, 7), (7, 1), (7, 2), (7, 3), (7, 6), (6, 3), (6, 4), (5, 6))) + ''.join(dot(x, y, 6, NERVE) for x, y in pts)
antn = g(ant('#c99a6a', '#c99a6a', '#c99a6a'), 0, 0, 1)
ant2 = ''.join(line([(x, 0), (x + (k - 1) * 22, 34), (x + (k - 1) * 40, 62)], 6) for k, x in enumerate((-14, 0, 14))) + el(62, 0, 46, 32, '#d9ac78') + el(0, 0, 30, 20, '#d9ac78') + circ(-50, -6, 26, '#d9ac78') + st('M-60,-28 L-84,-52 M-46,-32 L-56,-62', INK, 4) + ln(-50, -6, 92, 0, NERVE, 5) + dot(-50, -6, 13, NERVE) + ''.join(dot(x, 0, 7, NERVE) for x in (-14, 2, 18, 50, 72, 92))
def o12():
    b = octo(.5); 
    for i in range(8): x = (-98 + i * 28) * .25; e = (-230 + i * 66) * .5; b += st(f'M{x:.0f},20 C{x*1.8:.0f},45 {e*.8:.0f},35 {e:.0f},{(150 - abs(i-3.5)*12)*.5:.0f}', NERVE, 4)
    return b + el(0, -12, 22, 9, NERVE)
save('expl.12', cell5(0, g(sponge(), 0, 0), 'sponge', 'no nerve cells') + cell5(1, g(jelly() + net, 0, 8, .8), 'jellyfish', 'a net') + cell5(2, star(84) + f'<circle r="18" fill="none" stroke="{NERVE}" stroke-width="6"/>' + arm5(18, 76, NERVE, 5), 'starfish', 'ring and 5 nerves') + cell5(3, ant2, 'ant', 'brain and knots') + cell5(4, o12(), 'octopus', 'brain and 8 cords'))
def side():
    b = ''
    for k, (ex, ey) in enumerate(((210, -70), (262, -10), (282, 54), (268, 118), (222, 168), (160, 200), (92, 214), (36, 196))): b += tube(f'M{40},{40} C{90+k*2},{20+k*16} {ex*.8:.0f},{ey*.5+10:.0f} {ex},{ey}', 20, OCT) + ''.join(dot(40 + (ex - 40) * f, (40 + (ey - 40) * f) + 2, 4, '#fbe3cf') for f in ())
    b += tube('M-8,62 q-34,24 -56,52', 24, '#f2a876') + path('M-10,-60 C-90,-120 -250,-90 -262,0 C-262,80 -110,96 -20,60Z', OCT) + el(28, 14, 74, 72, OCT) + circ(24, -32, 24, '#fff') + rect(8, -38, 32, 12, INK, 5)
    return b
save('expl.13', g(side(), 370, 240, 1.15) + t(150, 74, 'mantle (the bag', 27) + t(150, 104, 'behind her eyes)', 27) + ln(150, 116, 180, 164) + t(420, 62, 'eye', 27) + ln(418, 72, 400, 172) + t(150, 434, 'funnel', 27) + ln(190, 410, 290, 372) + t(330, 560, 'eight arms', 27) + ln(360, 532, 420, 478) + t(660, 80, 'mouth with beak,', 27) + t(660, 110, 'hidden where', 27) + t(660, 140, 'the arms meet', 27) + ln(580, 150, 470, 270))
def heart(x, y, s=1): return g(path('M0,26 C-46,-4 -30,-38 0,-16 C30,-38 46,-4 0,26Z', RED), x, y, s)
def loop(cx, name, l, top, r):
    LO, HI = '#a9b6d6', '#2f6fd0'; a, b = cx - 88, cx + 88
    o = st(f'M{cx-50},500 L{a},500 L{a},{424 if l else 200} M{a},300 L{a},150 L{cx-40},150', LO, 10) + st(f'M{cx+40},150 L{b},150 L{b},{300 if r else 500} M{b},{424 if r else 500} L{b},500 L{cx+50},500', HI, 10)
    o += ar(a, 230, a, 196, LO, 9) + ar(b, 200, b, 236, HI, 9) + ar(a, 480, a, 436, LO, 9) + (ar(b, 436, b, 480, HI, 9) if r else ar(b, 380, b, 430, HI, 9))
    o += heart(a, 330, 1.25) + ''.join(t(a, 386 + i * 24, q, 23) for i, q in enumerate(l.split(' '))) + rect(cx - 52, 118, 104, 64, PINK, 12) + t(cx, 160, top, 26) + rect(cx - 52, 470, 104, 60, '#f1cfa8', 12) + t(cx, 509, 'body', 26)
    if r: o += heart(b, 330, 1.25) + ''.join(t(b, 386 + i * 24, q, 23) for i, q in enumerate(r.split(' ')))
    return o + t(cx, 68, name, 32)
save('expl.14.0', loop(135, 'fish', 'heart', 'gills', '') + loop(400, 'octopus', 'gill heart', 'gills', 'main heart') + loop(665, 'human', 'right half', 'lungs', 'left half') + ''.join(circ(x, 572, 12, c) + t(x + 20, 580, w, 24, INK, 'start') for x, c, w in ((120, '#a9b6d6', 'little oxygen'), (400, '#2f6fd0', 'full of oxygen'))))
armc = path('M-20,170 L600,204 Q650,290 600,374 L-20,420Z', '#f1b48c') + rect(-20, 262, 650, 46, '#fbe08a', 0) + ''.join(st(f'M{x},318 L{x},404', NERVE, 4) + circ(x, 306, 22, NERVE) + path(f'M{x-34},{420-x*.07:.0f} Q{x},{394-x*.07:.0f} {x+34},{420-x*.07:.0f} L{x+24},{452-x*.07:.0f} L{x-24},{452-x*.07:.0f}Z', '#fbe3cf') for x in (80, 200, 320, 440, 560)) 
save('expl.15', armc + ar(640, 285, 750, 285, NERVE, 8) + t(715, 232, 'on to', 27) + t(715, 262, 'the brain', 27) + t(200, 130, 'nerve cord down the middle', 28) + ln(200, 142, 200, 264) + t(560, 90, 'ganglion: a knot', 28, NERVE) + t(560, 120, 'of nerve cells', 28, NERVE) + ln(500, 132, 446, 284, NERVE) + t(140, 520, 'sucker', 28) + ln(140, 494, 190, 440) + t(470, 520, 'one knot for each sucker', 28) + t(470, 552, 'on the underside', 28))
def reach(i, d, bx):
    y = 90 + i * 180; return rect(20, y - 60, 80, 120, OCT, 30) + g(tube(d, 22, OCT), 0, y) + f'<circle cx="{bx}" cy="{y + 20}" r="44" fill="none" stroke="{RED}" stroke-width="6"/>' + t(60, y + 92, 'body', 25)
save('expl.15.0', reach(0, 'M90,0 L170,0 C226,0 226,42 180,44 C130,48 140,84 200,82 L420,82', 206) + reach(1, 'M90,0 L400,0 C456,0 456,42 410,44 L230,52', 436) + reach(2, 'M90,0 L640,0 C690,0 690,40 648,42 L600,46', 672) + t(480, 84, '1. the bend starts here', 28) + t(640, 250, '2. it moves along', 28) + t(330, 540, '3. and reaches the tip', 28))
save('expl.16', rect(0, 0, 800, 600, '#8f97a6', 0) + path('M0,120 C160,100 330,150 470,130 L470,330 C330,360 150,330 0,350Z', '#2b3146') + tube('M-10,230 C120,190 240,300 330,246', 30, OCT) + ''.join(circ(x, y, 10, '#fbe3cf') for x, y in ((60, 224), (120, 240), (180, 262), (240, 276), (296, 274))) + g(crab(.9), 404, 260) + t(210, 400, 'an arm in a dark crack', 28, '#fff') + dashed([(300, 284), (450, 440)], '#fff') + circ(610, 400, 180, '#fffdf5') + path('M470,360 Q610,290 750,360 L716,470 Q610,500 504,470Z', '#f1b48c') + ''.join(el(x, y, 13, 22, c, r) for x, y, c, r in ((520, 352, W2, -18), (566, 334, GRN, -8), (610, 328, W2, 0), (654, 334, GRN, 8), (700, 352, W2, 18))) + t(610, 420, 'one sucker', 27) + dot(530, 520, 0) + circ(506, 30, 0, 'none') + rect(480, 20, 310, 92, '#fffdf5', 12) + circ(504, 46, 11, W2) + t(524, 55, 'cells that sense touch', 23, INK, 'start') + circ(504, 84, 11, GRN) + t(524, 92, 'cells for chemicals', 23, INK, 'start'))
save('expl.17', rect(330, 90, 440, 420, '#e6f4fb', 10) + ''.join(tube(d, 44, '#ffffff') for d in ('M350,300 L470,300 L560,160 L690,160', 'M350,300 L690,300', 'M350,300 L470,300 L560,440 L690,440')) + tube('M170,268 C210,300 260,300 480,300 C520,296 540,200 570,164 L640,160', 20, OCT) + g(crab(.55), 712, 160) + g(octo(.55), 140, 250) + dashed([(158, 262), (330, 200), (680, 150)], GRN, 4) + t(480, 62, 'clear box with three paths', 28) + t(712, 232, 'food', 27) + t(150, 420, 'She looks', 27, '#3a7d2c') + t(150, 454, '(dotted line)', 25, '#3a7d2c') + t(150, 500, 'and steers', 27) + t(150, 534, 'one arm.', 27) + t(550, 550, 'the arm inside cannot sense the food', 25))
save('expl.18', g(collar(.95, False), 130, 330) + ''.join(g(collar(.42, False), 400 + 66 * math.sin(a), 270 - 66 * math.cos(a), 1, math.degrees(a)) for a in [k * math.pi / 3.5 for k in range(7)]) + path('M600,120 L640,120 L640,440 L600,440Z', '#f0b7cb') + ''.join(g(collar(.48, False), 660, y, 1, 90) for y in (160, 240, 320, 400)) + t(130, 480, 'one cell living', 27) + t(130, 510, 'on its own'.replace('its own', 'their own'), 27) + t(400, 480, 'cells of the same kind', 26) + t(400, 510, 'stuck in a ball', 26) + t(670, 480, 'collar cells in the', 26) + t(670, 510, 'wall of a sponge', 26))
# ==== words
save('term.6', circ(380, 280, 230, '#d8ecf6') + ''.join(g(path('M-90,0 Q0,-12 90,0 Q0,12 -90,0Z', '#fff'), x, y, s, r) for x, y, r, s in ((300, 150, -30, 1), (480, 180, 24, .9), (260, 380, 70, .9), (500, 390, -50, 1))) + ''.join(g(''.join(path('M-9,0 L0,-72 L9,0Z', '#fff') .replace('<path', f'<path transform="rotate({k})"') for k in (0, 120, 240)) + circ(0, 0, 8, '#fff'), x, y, 1, r) for x, y, r in ((380, 290, 10), (230, 260, 50), (530, 290, -20))) + tube('M548,444 L660,560', 26, '#8a5a1c') + t(300, 560, 'needles and three-pointed stars', 27))
leg = [(40, 420, 190, 250), (190, 250, 420, 150), (420, 150, 590, 250), (590, 250, 690, 470)]
save('term.13', ''.join(tube(f'M{a},{b} L{c},{d}', w, '#c9683a') for (a, b, c, d), w in zip(leg, (70, 62, 50, 34))) + ''.join(circ(x, y, 15, YEL) for x, y in ((190, 250), (420, 150), (590, 250))) + ar(120, 130, 176, 222, W2) + ar(420, 50, 420, 126, W2) + ar(700, 160, 612, 232, W2) + t(120, 110, 'joint', 29, W2) + t(500, 50, 'joint', 29, W2) + t(730, 142, 'joint', 29, W2) + t(330, 400, 'stiff piece', 29) + ln(330, 370, 310, 228) + t(330, 540, 'It bends only at the joints', 30))
save('term.19', el(400, 300, 190, 250, '#f3c19c') + el(400, 545, 110, 50, OCT) + ''.join(f'<g transform="translate({400+sx*120} 250)">' + path('M-22,-80 Q34,0 -22,80 Q-46,0 -22,-80Z' if sx < 0 else 'M22,-80 Q-34,0 22,80 Q46,0 22,-80Z', PINK) + ''.join(ln(-24 if sx < 0 else 24, y, -2 if sx < 0 else 2, y, '#c2558a', 3) for y in range(-50, 60, 20)) + '</g>' for sx in (-1, 1)) + heart(296, 372, 1.3) + heart(504, 372, 1.3) + heart(400, 340, 2) + t(110, 240, 'gill', 28) + ln(140, 234, 250, 240) + t(690, 240, 'gill', 28) + ln(660, 234, 550, 240) + t(96, 400, 'gill heart', 28) + ln(166, 392, 262, 374) + t(704, 400, 'gill heart', 28) + ln(634, 392, 538, 374) + t(400, 30, 'the mantle, seen from above', 27) + t(400, 430, 'main heart', 27))
# ==== things needed
PAPER = sheet(-50, -66, 100, 132); BEANS = heap(0, 20, 25, 11); TIMER = rect(-10, -76, 20, 16, RED, 3) + circ(0, 0, 60, '#fff') + ln(0, 0, 0, -40, INK, 5) + ln(0, 0, 24, 14, INK, 5)
SOCK = path('M-30,-70 L26,-70 L26,20 L70,44 Q78,74 48,74 L-4,60 Q-30,50 -30,10Z', GRN); CLOTH = path('M-70,-50 L70,-60 L78,50 L-66,58Z', '#fff') + st('M-50,20 q50,-20 100,0', '#b9bfca', 4)
NEWS = rect(-70, -56, 140, 112, '#f2f0e8', 3) + rect(-58, -44, 116, 16, '#6b7080', 2) + ''.join(ln(-58, y, 58, y, '#8a8f9c', 4) for y in range(-16, 50, 12))
SUGAR = lambda c: path('M-60,20 C-40,-50 40,-50 60,20Z', c) + el(0, 22, 76, 13, STEEL)
SPOON = g(el(0, -50, 26, 36, STEEL) + rect(-7, -16, 14, 110, STEEL, 6), 0, 0, 1, 30)
SPN = lambda c: rect(20, -9, 110, 16, STEEL, 7) + el(0, 0, 38, 20, STEEL) + el(0, -7, 31, 14, c)
STR = path('M-58,-10 L58,-10 Q50,54 0,58 Q-50,54 -58,-10Z', '#e6eaf0') + ''.join(ln(x, -6, x * .6, 50, '#8a93a3', 2) for x in range(-44, 50, 14)) + ''.join(ln(-54 + k * 4, y, 54 - k * 4, y, '#8a93a3', 2) for k, y in enumerate((8, 22, 36))) + rect(56, -18, 84, 14, '#8a5a1c', 6)
save('flow.a2', things([(g(PAPER, -30, -8) + g(PAPER, 30, 10), 1.2, '2 sheets of paper'), (pencil(0, 0, -30), 1, 'a pencil'), (heap(0, 30, 28, 11), 1.3, '50 beans')]))
save('flow.a3', things([(steel(-95, -60, 80, 110) + steel(15, -60, 80, 110), 1, '2 tumblers of water'), (SUGAR('#fff'), 1, 'sugar'), (SUGAR('#f4f4f4'), 1, 'salt'), (SPOON, .9, 'a spoon'), (g(PAPER, -20, 0) + pencil(40, 20, -50, .7), .95, 'paper, pencil'), (g(CLOTH, -50, 0, .7) + path('M0,0 L110,0 Q100,60 55,62 Q10,60 0,0Z', STEEL) + el(55, 0, 55, 10, BLUE), .9, 'towel, rinsing water')]))
save('flow.a4', things([(bottle(0, 0, 1.1), 1, 'a soft plastic bottle'), (el(0, 0, 46, 62, '#e8574a') + poly([(-10, 72), (10, 72), (0, 58)], '#e8574a'), 1.2, 'a balloon'), (f'<ellipse cx="0" cy="0" rx="56" ry="36" fill="none" stroke="#8a5a1c" stroke-width="10"/>', 1, 'a rubber band')]))
save('flow.a5', things([(el(0, 0, 110, 40, STEEL) + el(0, -4, 88, 28, '#eef1f5'), 1.1, 'a steel plate'), (lemon(0, 0, 1.3), 1, 'a lemon'), (chair(0, 10, 1), 1, 'a chair'), (TIMER, 1.1, 'a timer')], 2))
save('flow.c1', things([(pencil(0, 0, -30, .8), 1, 'pencil'), (lemon(0, 0, 1.2), 1, 'lemon'), (steel(-45, -60, 90, 120), 1, 'steel tumbler'), (SOCK, 1, 'sock'), (CLOTH, .9, 'cloth strips'.replace(' strips', '')), (st('M-60,20 C-40,-60 20,-60 30,0 C36,50 -20,50 -10,0 C0,-40 50,-30 70,30', '#8a5a1c', 7), 1, 'string'), (''.join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="24" fill="none" stroke="{c}" stroke-width="7"/>' for x, y, c in ((-24, -10, RED), (20, 10, W2))), 1.1, 'rubber bands'), (el(-34, 0, 32, 44, '#e8574a') + el(36, 0, 32, 44, BLUE), 1, '2 balloons'), (circ(-44, 0, 40, '#e8dcb0') + circ(-44, 0, 18, '#f1e0bd') + g(PAPER, 50, 0, .8), .95, 'tape, paper')]))
save('flow.e2', things([(''.join(tumbler(-118 + k * 60, -50, 52, 90) for k in range(4)), 1, '4 clear tumblers'), (tumbler(-40, -60, 80, 110, .8), 1, '1 tumbler of water'), (''.join(el(x, y, 9, 4, '#4a2f1c', r) for x, y, r in ((-20, 0, 20), (0, -12, 70), (18, 4, -30), (4, 14, 10), (-10, 20, 50), (26, -14, 0))), 1.5, 'tea leaves'), (SPN('#e8a912'), 1, 'turmeric'), (SPN('#fff'), 1, 'milk'), (STR, 1, 'tea strainer'), (CLOTH, 1, 'cotton cloth'), (NEWS, .95, 'printed page'), (g(PAPER, -16, -8, .8) + pencil(40, 0, -50, .6), .95, 'paper, pencil')]))
save('flow.p1', things([(rect(-70, -90, 140, 180, '#4a7fd0', 8) + rect(-52, -74, 108, 148, '#fffdf5', 4) + ''.join(ln(-40, y, 44, y, '#b9c6d6', 3) for y in range(-50, 70, 22)), 1, 'a notebook'), (pencil(0, -34, -16) + g(rect(-90, -9, 150, 18, RED, 2) + poly([(60, -9), (92, 0), (60, 9)], '#f4e3c0'), 0, 10, 1, -16) + g(rect(-90, -9, 150, 18, GRN, 2) + poly([(60, -9), (92, 0), (60, 9)], '#f4e3c0'), 0, 54, 1, -16), .95, 'pencils'), (circ(0, -20, 58, '#e6f4fb') + tube('M42,24 L84,72', 16, '#8a5a1c'), 1, 'a magnifying glass')]))
# ==== steps: game
def cardpic(x, y, w, h, l1, l2='', f='#fffdf5', size=28): return rect(x, y, w, h, f, 12) + t(x + w / 2, y + h / 2 + (0 if l2 else 10), l1, size) + (t(x + w / 2, y + h / 2 + 36, l2, size - 3) if l2 else '')
BOWL = heap(0, 0, 28, 11) + path('M-110,0 L110,0 Q100,86 0,90 Q-100,86 -110,0Z', STEEL)
save('setup.g1.0', table(330) + ''.join(rect(90 + k * 4, 250 - k * 4, 190, 250, '#fffdf5', 12) for k in range(5)) + t(201, 370, 'Starfish', 31) + g(BOWL, 430, 420) + t(430, 556, 'beans', 27) + sheet(580, 200, 180, 320, t(670, 240, 'Clue sheet', 27) + ''.join(ln(600, y, 740, y, '#8a93a3', 5) for y in range(280, 500, 46))) + t(190, 556, 'cards, names up', 27))
save('setup.g1.1', table(400) + person(200, 180, 1.25, arms=((-66, 180), ((90, 130), (190, 190)))) + cardpic(470, 360, 180, 210, 'Octopus') + rect(440, 60, 330, 190, '#fff', 30) + t(605, 120, 'Which group?', 31) + t(605, 170, 'Which body clue?', 31) + qm(605, 236, 54))
save('setup.g1.2', table(430) + cardpic(60, 90, 300, 270, 'TRAP CARD', '(double beans)', '#fbdcc0', 34) + t(600, 130, 'for the group', 29) + chana(570, 180, 20) + chana(630, 180, 20) + t(600, 290, 'for the clue', 29) + chana(570, 340, 20) + chana(630, 340, 20) + t(400, 520, 'any other card: 1 bean and 1 bean', 29))
save('setup.g1.3', table(400) + person(200, 180, 1.2, arms=((-50, 180), (60, 190))) + person(600, 180, 1.2, 'mom', arms=((-60, 190), (50, 180))) + heap(200, 500, 16, 14) + heap(600, 500, 16, 14) + t(400, 560, 'How many each?', 30))
# ==== steps: Boss or Hand
save('setup.e1.0', table(300) + plate(400, 400, 1.3) + qm(400, 200, 120) + t(400, 575, '30 chana and 1 coin', 29))
save('setup.e1.1', table(360) + plate(200, 470, .74) + grid(290, 20, ['Round', 'Way 1|seconds', 'Way 1|orders', 'Way 2|seconds', 'Way 3|seconds'], ['1', '2', '3'], [88, 102, 102, 102, 102], 76, 23) + sheet(440, 380, 320, 200, t(600, 418, 'Eight orders', 27) + t(600, 458, 'left, right, forward,', 25) + t(600, 494, 'back, down, pinch,', 25) + t(600, 530, 'lift, stop', 25)) + sheet(14, 60, 256, 220, t(142, 104, 'one move =', 25) + t(142, 136, 'two fingers wide', 25) + rect(106, 160, 34, 90, SKIN, 16) + rect(142, 152, 34, 98, SKIN, 16)))
save('setup.e1.2', table(400) + person(590, 160, 1.15, 'mom', arms=((-70, 130), ((74, 130), (80, 190)))) + plate(400, 470, 1.0) + phone(700, 380, .9) + person(190, 190, 1.25, eyes='shut', arms=((-70, 170), ((92, 120), (36, 170)))) + t(190, 90, 'eyes shut', 27) + t(600, 76, 'the boss', 27))
def order(y, n, seq): return t(120, y + 48, f'Round {n}', 31) + ''.join(rect(230 + k * 190, y, 150, 76, {1: '#fbdcc0', 2: '#dcebd2', 3: '#d6ecf6'}[s], 12) + t(305 + k * 190, y + 49, f'Way {s}', 31) + (ar(384 + k * 190, y + 38, 416 + k * 190, y + 38, INK, 5) if k < 2 else '') for k, s in enumerate(seq))
save('setup.e1.3', order(60, 1, (1, 2, 3)) + order(180, 2, (2, 3, 1)) + order(300, 3, (3, 1, 2)) + t(400, 450, 'Way 1: the boss orders every move', 28) + t(400, 496, 'Way 2: the hand searches alone', 28) + t(400, 542, 'Way 3: the boss says the aim, once', 28))
save('setup.e1.4', table(400) + plate(400, 470, 1.0) + person(620, 160, 1.15, 'mom', eyes='shut', arms=(((-86, 130), (-46, 206)), (70, 190))) + person(190, 190, 1.25, arms=((-70, 170), ((80, 150), (70, 100)))) + t(190, 96, 'the boss now', 27) + t(630, 76, 'eyes shut', 27))
save('setup.e1.5', grid(60, 90, ['Round', 'Way 1', 'Way 2', 'Way 3'], ['1', '2', '3', 'Total'], [170, 170, 170, 170], 84, 30) + pencil(640, 562, -12))
# ==== steps: Sea Soup
def strainer(x, y, s=1): return g(STR, x, y, s)
SOUP = '#e9cf72'
def clothon(x, y, w, n): return ''.join(st(f'M{x-26},{y-4-k*9} Q{x+w/2},{y+52-k*9} {x+w+26},{y-4-k*9}', INK, 9) + st(f'M{x-26},{y-4-k*9} Q{x+w/2},{y+52-k*9} {x+w+26},{y-4-k*9}', '#fff', 5) for k in range(n))
leaf = lambda pts: ''.join(el(x, y, 9, 4, '#4a2f1c', (x * 7) % 90) for x, y in pts)
save('setup.e2.0', strainer(130, 250, 1.1) + g(CLOTH, 400, 260, 1.2) + ''.join(g(path('M-70,-30 L70,-30 L70,-14 L-70,-14Z', '#fff'), 660, 290 - k * 20, 1.2) for k in range(4)) + ''.join(qm(x, 160, 76) for x in (130, 400, 660)) + t(130, 420, 'tea strainer', 29) + t(400, 420, 'one layer', 29) + t(400, 454, 'of cloth', 29) + t(660, 420, 'cloth folded', 29) + t(660, 454, 'in four layers', 29))
save('setup.e2.1', table(420) + g(NEWS, 210, 506, 1.5) + tumbler(140, 250, 140, 210, .75) + g(SPN('#e8a912'), 420, 200, 1.2) + t(440, 264, 'turmeric, quarter teaspoon', 25, INK, 'start').replace('x="440"', 'x="384"') + g(SPN('#fff'), 420, 330, 1.2) + t(384, 392, 'milk, 1 teaspoon', 25, INK, 'start') + leaf([(400, 90), (420, 80), (436, 96), (412, 106), (450, 84)]) + t(384, 144, 'tea leaves, a pinch', 25, INK, 'start') + t(210, 226, 'water, 200 ml', 26) + t(560, 540, 'a printed page below', 25))
def pour(x, y, col): return g(tumbler(-55, -75, 110, 150, None) + f'<path d="M-50,-20 L51,-58 L45,75 L-45,75Z" fill="{col}"/>' + f'<path d="M-55,-75 L-44,75 L44,75 L55,-75" fill="none" stroke="{INK}" stroke-width="5"/>', x, y, 1, 70)
save('setup.e2.2', table(500) + pour(210, 150, SOUP) + st('M288,180 C316,190 322,220 322,262', SOUP, 14) + tumbler(250, 330, 150, 180) + strainer(326, 282, 1.25) + hand(150, 156, 84, .8) + t(325, 560, 'tumbler 2', 27) + t(150, 290, 'tumbler 1', 27) + tumbler(560, 330, 130, 180, .22, SOUP) + t(625, 560, 'leave this much', 27) + t(625, 300, 'one finger wide', 27) + ar(730, 400, 690, 470, RED, 6))
save('setup.e2.3', table(500) + tumbler(130, 300, 150, 200) + clothon(130, 300, 150, 1) + tumbler(520, 300, 150, 200) + clothon(520, 300, 150, 4) + ar(205, 190, 205, 286, '#c99a1a') + ar(595, 170, 595, 260, '#c99a1a') + t(205, 110, 'first: one layer', 30) + t(205, 146, 'over tumbler 3', 28) + t(595, 90, 'then: four layers', 30) + t(595, 126, 'over tumbler 4', 28) + t(400, 566, 'Pour slowly. Do not squeeze the cloth.', 28))
save('setup.e2.4', table(360) + rect(40, 470, 720, 96, '#f2f0e8', 3) + ''.join(ln(60, y, 740, y, '#8a8f9c', 4) for y in range(490, 560, 16)) + ''.join(tumbler(70 + k * 180, 320, 120, 180) + t(130 + k * 180, 410, str(k + 1), 36) for k in range(4)) + ''.join(ar(130 + k * 180, 200, 130 + k * 180, 300, INK, 5) for k in range(4)) + path('M310,110 Q400,40 490,110 Q400,180 310,110Z', '#fff') + circ(400, 110, 30, '#6b4a3a') + dot(400, 110, 14) + t(640, 120, 'look down', 29))
# ==== steps: Slow Sieve
bowl = lambda x, y, s=1: g(path('M-130,0 L130,0 Q116,96 0,100 Q-116,96 -130,0Z', STEEL) + el(0, 0, 130, 16, '#eef1f5'), x, y, s)
save('setup.e3.0', table(440) + bowl(250, 430) + funnel(250, 300, 1.1) + steel(450, 330, 110, 150) + el(505, 330, 52, 10, BLUE) + ''.join(circ(x, y, 34, '#fff') for x, y in ((660, 440), (700, 446), (680, 412))) + t(250, 570, 'funnel over a bowl', 27) + t(505, 520, 'water', 27) + t(682, 520, 'cotton', 27))
save('setup.e3.1', ''.join(funnel(140 + k * 260, 240, 1.05, p) for k, p in enumerate((None, 'loose', 'firm'))) + ''.join(ar(140 + k * 260, 30, 140 + k * 260, 96) for k in range(3)) + ''.join(t(140 + k * 260, 372, a, 29) + t(140 + k * 260, 406, b, 27) for k, (a, b) in enumerate((('1. empty neck', ''), ('2. loose cotton', 'size of a walnut'), ('3. firm cotton', 'size of a lemon')))) + phone(400, 510, .95) + t(490, 520, 'time each pour', 27, INK, 'start'))
save('setup.e3.2', grid(50, 90, ['Neck', 'Seconds', 'How many times|as long'], ['empty', 'loose cotton', 'firm cotton'], [230, 200, 270], 92, 28) + pencil(650, 520, -25))
save('setup.e3.3', rect(60, 250, 120, 180, '#b98a5a', 4) + dot(160, 340, 7) + t(120, 470, 'doorway', 27) + t(120, 502, '= body', 27) + chair(330, 150, .8) + chair(330, 470, .8) + person(520, 230, .8, 'mom', arms=((-60, 130), (60, 130)), legs=True) + chair(690, 330, .8) + t(330, 250, 'gill heart', 26) + t(330, 572, 'gill heart', 26) + t(530, 470, 'gill', 26) + t(694, 432, 'main heart', 26) + ar(190, 290, 272, 190) + ar(190, 400, 272, 450) + ar(388, 170, 460, 240) + ar(388, 460, 466, 400) + ar(580, 320, 636, 326) + st('M690,206 C660,60 220,20 130,190', W2, 7) + ar(140, 176, 124, 236))
# ==== steps: activities
N15 = ['bath sponge', 'jellyfish', 'coral', 'sea anemone', 'garden snail', 'mussel', 'squid', 'octopus', 'ant', 'prawn', 'spider', 'crab', 'starfish', 'sea urchin', 'sea cucumber']
save('setup.a1.0', ''.join(g(rect(-116, -38, 232, 76, '#fffdf5', 6) + t(0, 10, w, 29), 140 + i % 3 * 260, 76 + i // 3 * 110, 1, (i * 7) % 5 - 2) for i, w in enumerate(N15)))
save('setup.a1.1', ''.join(circ(x, y, 112, f) + t(x, y + 10, f'Clue {k+1}', 30) for k, (x, y, f) in enumerate(((140, 130, '#fbe8b8'), (400, 130, '#f9d9e4'), (660, 130, '#e6dcf6'), (270, 320, '#d6ecf6'), (530, 320, '#fbdcc0')))) + ''.join(g(rect(-70, -22, 140, 44, '#fffdf5', 4), x, y, 1, r) for x, y, r in ((330, 500, 8), (430, 520, -10), (380, 548, 4), (470, 490, 14), (300, 540, -6))) + t(640, 530, '15 slips', 29))
save('setup.a1.2', cardpic(50, 220, 290, 140, 'octopus', size=36) + cardpic(460, 220, 290, 140, 'garden snail', size=36) + qm(400, 320, 90))
def oct_paper(beans=False):
    b = circ(0, 0, 90, '#fff'); k18 = 0
    for k in range(8):
        a = k * math.pi / 4 + math.pi / 8; c, s = math.cos(a), math.sin(a); b = st(f'M{78*c:.0f},{78*s:.0f} L{235*c:.0f},{235*s:.0f}', INK, 42) + st(f'M{78*c:.0f},{78*s:.0f} L{235*c:.0f},{235*s:.0f}', '#fff', 34) + b
        if beans: b += ''.join(chana(r * c, r * s, 12) for r in (118, 154, 190, 226))
    if beans: b += ''.join(chana(x, y, 11) for x, y in [(-50 + i * 25, -24) for i in range(5)] + [(-62 + i * 25, 2) for i in range(6)] + [(-37 + i * 25, 28) for i in range(4)] + [(-25 + i * 25, -50) for i in range(3)])
    else: b += dot(-28, -6, 9) + dot(28, -6, 9)
    return b
save('setup.a2.0', sheet(20, 20, 540, 560) + g(oct_paper(), 290, 300, 1.05) + heap(680, 360, 28, 14) + t(680, 430, '50 beans', 29))
save('setup.a2.1', sheet(20, 20, 540, 560) + g(oct_paper(True), 290, 300, 1.05) + t(680, 220, '18 in', 31) + t(680, 256, 'the head', 31) + t(680, 350, '4 on', 31) + t(680, 386, 'each arm', 31))
save('setup.a2.2', sheet(120, 20, 400, 560) + circ(320, 160, 105, '#fff') + dot(285, 150, 9) + dot(355, 150, 9) + st('M320,265 L320,450 M320,320 L220,380 M320,320 L420,380 M320,450 L250,550 M320,450 L390,550', INK, 7) + heap(660, 360, 28, 14) + t(660, 430, '50 beans', 29))
save('setup.a3.0', table(420) + steel(150, 290, 150, 200) + steel(500, 290, 150, 200) + g(SPN('#fff'), 200, 180, 1.3) + g(SPN('#fff'), 550, 180, 1.3) + ar(225, 212, 225, 268, INK, 5) + ar(575, 212, 575, 268, INK, 5) + t(225, 120, 'sugar', 32) + t(575, 120, 'salt', 32) + t(400, 560, 'the same amount of water in both', 27))
save('setup.a3.1', person(250, 190, 1.5, eyes='shut', arms=((-70, 180), ((100, 120), (196, 112)))) + steel(500, 372, 120, 160) + g(rect(-9, 0, 18, 44, SKIN, 9), 544, 352, 1, -4) + hand(604, 440, -84, 1, MOMSKIN) + t(560, 130, 'Sugar or salt?', 32))
save('setup.a3.2', person(400, 220, 2.0, eyes='shut', arms=((-70, 170), ((92, 120), (34, 48)))) + el(400, 276, 13, 11, '#e8657a') + rect(408, 272, 17, 44, SKIN, 8) + t(620, 90, 'Sugar or salt?', 32))
save('setup.a4.0', bottle(300, 320, 1.6, True, True) + t(620, 100, 'mouth of the balloon', 26) + t(620, 130, 'over the mouth', 26) + t(620, 160, 'of the bottle', 26) + ln(480, 110, 356, 84) + t(620, 250, 'rubber band', 27) + ln(530, 236, 352, 124) + t(620, 400, 'balloon inside', 27) + ln(520, 390, 370, 300))
save('setup.a4.1', bottle(400, 330, 1.5, True, True) + hand(308, 400, 90, 1.0) + g(f'<g transform="scale(-1 1)">{hand(0, 0, 90, 1.0)}</g>', 492, 400) + t(660, 120, 'away from faces', 28) + t(400, 580, 'squeeze hard and fast', 30))
save('setup.a4.2', bottle(200, 300, 1.35, True, True) + g(case(0), 600, 290, 1.7) + qm(400, 310, 90) + t(200, 540, 'your model', 30) + t(600, 568, 'a stinging cell', 30) + t(470, 130, 'case', 27) + ln(490, 142, 548, 262) + t(620, 130, 'thread', 27) + ln(652, 142, 638, 326))
save('setup.a5.0', g('', 0, 0) + person(150, 170, 1.15, arms=(((-20, 130), (60, 140)), ((90, 120), (120, 140))), legs=True) + person(470, 170, 1.15, 'mom', arms=(((-90, 120), (-120, 140)), ((20, 130), (-60, 140))), legs=True) + el(310, 334, 84, 20, STEEL) + lemon(310, 312, .7) + chair(690, 390, 1) + t(690, 530, 'chair, three', 26) + t(690, 560, 'big steps away', 26))
save('setup.a5.1', ln(120, 140, 120, 460, RED, 9) + t(120, 500, 'start', 29, RED) + rect(590, 250, 100, 100, '#c98a4a', 8) + t(640, 400, 'chair', 28) + dashed([(150, 260), (560, 200), (640, 170), (740, 220), (760, 300), (740, 400)], W2, 6) + dashed([(720, 430), (640, 460), (540, 430), (230, 350)], W2, 6) + ar(240, 352, 150, 332, W2) + ar(360, 230, 420, 221, W2) + el(300, 240, 60, 60, '#eef1f5').replace('rx="60"', 'rx="44"').replace('ry="60"', 'ry="44"') + lemon(300, 240, .55) + t(400, 90, 'the way, seen from above', 29))
save('setup.a5.2', grid(50, 120, ['', 'Seconds', 'Times the|lemon fell'], ['1. with orders', '2. in silence'], [260, 200, 240], 100, 30) + pencil(640, 520, -25))
# ==== steps: field book
PG = [('Sponges', 'tiny holes, no mouth', '#fbe8b8'), ('Cnidarians', 'one opening, stinging tentacles', '#f9d9e4'), ('Molluscs', 'soft body, often a shell', '#e6dcf6'), ('Arthropods', 'hard outside, jointed legs', '#d6ecf6'), ('Echinoderms', 'five parts, tube feet', '#fbdcc0')]
save('setup.p1.0', ''.join(rect(40, 20 + k * 114, 720, 102, f, 10) + t(70, 82 + k * 114, a, 31, INK, 'start') + t(300, 82 + k * 114, b, 27, INK, 'start') for k, (a, b, f) in enumerate(PG)))
cow = lambda x, y: g(el(0, 0, 46, 32, '#f4e6cf') + path('M-36,0 Q0,-10 36,0 Q0,10 -36,0Z', '#8a5a1c') + ''.join(ln(k, -12, k, 12, '#fff', 3) for k in range(-24, 30, 12)), x, y)
save('setup.p1.1', rect(0, 0, 400, 300, '#d8c0a0', 0) + g(snail(), 200, 170, 1.1) + t(200, 46, 'a snail after rain', 28) + cow(520, 130) + cow(640, 110) + cow(590, 200) + t(600, 272, 'cowrie shells', 28) + g(path('M-170,0 C-120,-70 -20,-96 60,-70 C120,-50 170,-10 180,30 C120,20 60,80 -20,60 C-90,50 -140,20 -170,0Z', '#fff6ea') + path('M-60,26 C10,0 90,-10 170,28 C110,20 60,74 -10,56Z', '#f0b9a0') + st('M40,-74 Q70,-40 60,-20 M0,-84 Q24,-50 14,-20 M-50,-72 Q-30,-46 -40,-16', '#b99a78', 4), 400, 440) + t(400, 566, 'a sangu (conch)', 28))
save('setup.p1.2', ''.join(sheet(20 + k * 260, 130, 240, 300, g(b, 140 + k * 260, 270, s)) + t(140 + k * 260, 480, w, 29) for k, (b, s, w) in enumerate(((sponge(), 1.1, 'a sponge'), (jelly(), 1.0, 'a jellyfish'), (star(84), 1, 'a starfish')))) + t(400, 80, 'pictures in a book or online', 30))
save('setup.p1.3', grid(50, 50, ['', 'Alive', 'Trace', 'Only a|picture'], [a for a, b, c in PG], [240, 150, 150, 160], 78, 28) + pencil(650, 560, -12))
# ==== steps: challenge
trio = lambda y: pencil(150, y, -8, 1.2) + lemon(400, y, 1.4) + steel(590, y - 80, 120, 150)
save('setup.c1.0', rect(0, 290, 800, 310, '#f1e0bd', 0) + t(400, 46, 'to lift', 30) + trio(160) + g(SOCK, 90, 410, .95) + g(CLOTH, 230, 410, .8) + st('M310,420 C330,350 390,350 400,410 C406,450 350,450 360,410 C370,370 420,380 440,430', '#8a5a1c', 7) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="24" fill="none" stroke="{c}" stroke-width="7"/>' for x, y, c in ((500, 396, RED), (536, 420, W2))) + circ(630, 410, 40, '#e8dcb0') + circ(630, 410, 18, '#f1e0bd') + el(708, 400, 26, 38, '#e8574a') + el(758, 410, 26, 38, BLUE) + t(400, 540, 'soft things that may touch them', 29))
save('setup.c1.1', sheet(60, 220, 420, 350, t(270, 410, 'your plan', 34, '#b9bfca')) + pencil(590, 500, -60, 1.1) + pencil(120, 110, -8, .9) + lemon(400, 110, 1.1) + steel(640, 50, 90, 120))
save('setup.c1.2', table(480) + steel(340, 260, 120, 150) + dashed([(300, 480), (300, 410), (500, 410), (500, 480)]) + ar(560, 470, 560, 330, W2) + qm(400, 190, 110) + t(400, 60, 'your gripper here', 29) + ''.join(t(620 + k * 34, 340, str(k + 1), 32, RED) for k in range(5)) + t(690, 384, 'count slowly', 25))
save('setup.c1.3', trio(200) + ''.join(rect(x - 45, 340, 90, 90, '#fffdf5', 8) for x in (150, 400, 650)) + t(400, 510, 'Which ones could you lift?', 31))

# a vase sponge cut open, with one collar cell drawn large
def sponge_cut():
    b = path('M250,120 C214,250 214,410 290,500 L510,500 C586,410 586,250 550,120Z', '#e6a3d2') + path('M312,128 C330,250 326,400 334,486 L466,486 C474,400 470,250 488,128Z', '#cfe9f7')
    b += el(400, 120, 150, 24, '#e6a3d2') + el(400, 120, 88, 13, '#9fd0ea')
    for y, k in ((210, 14), (268, 26), (326, 26), (410, 6)):
        for s in (-1, 1): b += f'<line x1="{400 + s * (150 + k)}" y1="{y}" x2="{400 + s * 74}" y2="{y}" stroke="#9fd0ea" stroke-width="12"/>'
    for y, k in ((210, 62), (268, 72), (326, 72)): b += ar(400 - 290, y, 400 - 126 - k + 20, y, W2, 9) + ar(400 + 290, y, 400 + 126 + k - 20, y, W2, 9)
    return b + ar(400, 260, 400, 44, W2, 16)
c = circ(672, 462, 92, '#ffffff') + g(''.join(ln(x * .8, 20, x, -44, INK, 4) for x in range(-32, 33, 8)) + circ(0, 40, 34, '#f6bf86') + circ(0, 44, 12, '#cf8352') + st('M0,8 C0,-20 -16,-34 -2,-52 C10,-62 -6,-70 2,-80', RED, 5), 672, 468)
save('expl.1.0', sponge_cut() + circ(486, 410, 13, 'none') + ln(499, 412, 583, 438) + c + t(190, 44, 'water jets out', 27) + t(190, 74, 'of one big opening', 27) + t(104, 124, 'water in', 27) + t(104, 154, 'through many', 27) + t(104, 184, 'small pores', 27) + t(752, 372, 'whip', 27, RED) + ln(722, 374, 680, 388, RED) + t(510, 552, 'collar', 27) + ln(540, 532, 638, 446) + t(672, 590, 'collar cell', 28) + t(270, 590, 'vase sponge, cut open', 28))
