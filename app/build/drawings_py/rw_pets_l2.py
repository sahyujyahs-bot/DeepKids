"""Code-drawn pictures for Looking after pets, street animals and visiting birds (L2): python3 app/build/drawings_py/rw_pets_l2.py <out dir>"""
import os, sys
OUT = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, circ, dot, line, poly, wrap  # noqa: E402
from l45_h4 import dashed, drop, el, g, path, rect, sun, thin  # noqa: E402
from l5_two_strands import big  # noqa: E402
out, PINK, RED, WATER, WOOD, STEEL = {}, '#f08a9b', '#d8432f', '#8fcdf0', '#c98f52', '#ccd6de'
CREAM, WALL, GRASS, SAND, SKIN, CLAY = '#fff6e0', '#f7e3c0', '#b7d98a', '#dcc08a', '#a8693f', '#c9713f'
def put(k, body, bg=CREAM): out[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body)
def floor(y, f=SAND): return f'<rect x="0" y="{y}" width="800" height="{600 - y}" fill="{f}"/>' + thin(0, y, 800, y, INK, 3)
def sil(parts, col, w=8):  # several shapes joined into one, with one outline: 'd' is filled, ('d', width) is a thick line
    a = b = ''
    for p in parts:
        if isinstance(p, str):
            a += f'<path d="{p}" fill="{INK}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
            b += f'<path d="{p}" fill="{col}"/>'
        else:
            s = f'<path d="{p[0]}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke='
            a += s + f'"{INK}" stroke-width="{p[1] + w}"/>'
            b += s + f'"{col}" stroke-width="{p[1]}"/>'
    return a + b
def E(x, y, rx, ry): return f'M{x - rx},{y} a{rx},{ry} 0 1 0 {2 * rx},0 a{rx},{ry} 0 1 0 {-2 * rx},0Z'
def flip(b, x, y, s=1): return f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'
def at(b, x, y, s=1, left=False): return flip(b, x, y, s) if left else g(b, x, y, s)
def arr(x1, y1, x2, y2, col=INK, w=7):
    import math
    a = math.atan2(y2 - y1, x2 - x1); c, s = math.cos(a), math.sin(a); h = w * 2.6
    bx, by = x2 - h * c, y2 - h * s
    return thin(x1, y1, bx, by, col, w) + f'<polygon points="{x2},{y2} {bx - h * .6 * s},{by + h * .6 * c} {bx + h * .6 * s},{by - h * .6 * c}" fill="{col}"/>'
def up(x, y, col, h=70): return arr(x, y, x, y - h, col)
def tick(x, y, s=1): return path(f'M{x - 14 * s},{y} l{10 * s},{12 * s} l{20 * s},{-26 * s}', w=8 * s, col='#2f9e4f')
def cross(x, y, s=1): return thin(x - 13 * s, y - 13 * s, x + 13 * s, y + 13 * s, RED, 8 * s) + thin(x + 13 * s, y - 13 * s, x - 13 * s, y + 13 * s, RED, 8 * s)
def num(x, y, n): return circ(x, y, 25, '#ffd84a') + big(x, y + 10, n, 28)

# ---- animals, facing right, feet at y = 0
def head(col, mouth='soft', ear='flop', notch=False):
    d = '#7a4a22' if col != '#8a5a34' else '#5d3a1e'
    b = path('M-10,-22 L-20,-62 L16,-34Z', d) if ear == 'up' and not notch else ''
    b += sil([E(0, 0, 36, 32), ('M18,10 L50,16', 26)], col)
    if mouth == 'pant':
        b += path('M30,22 L62,24 L46,40 L28,36Z', '#8a2a33', 3) + path('M36,32 C34,62 38,80 48,80 C58,80 58,58 54,32Z', PINK, 3) + thin(46, 38, 47, 66, '#c85f72', 2)
    elif mouth == 'teeth':
        b += path('M30,24 L62,20 L60,32 L34,36Z', '#fff', 3) + thin(40, 23, 40, 35, INK, 2) + thin(48, 22, 48, 34, INK, 2) + thin(55, 21, 55, 33, INK, 2)
    elif mouth != 'none':
        b += path('M34,26 Q48,32 60,24' if mouth == 'soft' else 'M34,28 L58,26', w=3)
    b += el(62, 8, 9, 7, INK) + dot(14, -8, 5.5)
    if mouth == 'teeth': b += thin(4, -20, 22, -14, INK, 4)
    if ear == 'up':
        b += path('M-24,-20 L-34,-66 L-22,-57 L-26,-42 L-10,-49 L4,-30Z', col, 4) if notch else path('M-24,-20 L-34,-66 L4,-30Z', col, 4)
    elif ear == 'back': b += path('M-16,-24 L-54,-22 L-22,-4Z', d, 4)
    else: b += path('M-12,-26 C-34,-22 -38,8 -26,20 C-14,18 -6,-4 -4,-24Z', d, 4)
    return b
def dog(col='#c98f52', tail='mid', mouth='soft', ear='flop', low=0, legup=False, wound=False, notch=False):
    far = '#a06f3c'; h = low
    t = {'mid': 'M-92,-128 C-120,-140 -140,-150 -150,-170', 'high': 'M-92,-132 L-112,-215', 'wag': 'M-92,-128 C-125,-130 -150,-150 -160,-165',
         'tuck': 'M-90,-118 C-112,-90 -90,-60 -50,-62'}[tail]
    b = sil([(f'M-62,{-88 + h} L-66,-8 L-58,-8', 19), (f'M62,{-88 + h} L54,-8 L62,-8', 19)], far)
    parts = [f'M-100,{-112 + h} C-100,{-152 + h} -60,{-150 + h} 0,{-146 + h} C50,{-146 + h} 80,{-162 + h} 98,{-140 + h} C108,{-110 + h} 92,{-78 + h} 60,{-74 + h} C20,{-72 + h} -20,{-90 + h} -60,{-76 + h} C-90,{-68 + h} -100,{-85 + h} -100,{-112 + h}Z',
             (f'M-80,{-94 + h} L-{72 if h == 0 else 90},{-46 + h * .7} L-88,-8 L-78,-8', 21), (f'M84,{-130 + h} L{112 if h == 0 else 122},{-176 + h * 1.35}', 42)]
    parts.append(('M76,-92 L94,-52 L76,-34', 20) if legup else (f'M76,{-92 + h} L76,-8 L86,-8', 21))
    if tail != 'tuck': parts.append((t, 13))
    b += sil(parts, col)
    if tail == 'tuck': b += path('M-96,-84 C-112,-50 -84,-34 -44,-46', w=21) + path('M-96,-84 C-112,-50 -84,-34 -44,-46', w=13, col=far)
    if tail == 'wag': b += path('M-172,-120 Q-186,-150 -176,-184', w=4) + path('M-190,-124 Q-204,-152 -194,-186', w=4)
    if wound: b += path('M-82,-66 l14,8 l-10,6 l12,8', w=5, col=RED)
    return b + g(head(col, mouth, ear, notch), 122, -190 + h * 1.35)
def doglie(col='#c98f52', mouth='pant', ear='flop'):
    return sil([('M-118,-20 C-150,-10 -170,-14 -186,-24', 13)], col) + sil(['M-120,-10 C-136,-70 -80,-92 -20,-84 C30,-80 60,-92 84,-70 C100,-40 90,-6 70,-6 L-100,-6Z', ('M60,-14 L140,-10', 20), ('M-90,-14 L-40,-10', 22), ('M70,-62 L94,-104', 40)], col) + path('M-60,-8 C-104,-20 -96,-62 -60,-64', w=4) + g(head(col, mouth, ear), 104, -122)
def cat(col='#9aa0ad', eyes='open', ears='up', tail='curl', dull=False):  # sitting, seen from the front
    t = 'M50,-16 C100,-8 110,-50 92,-70' if tail == 'curl' else 'M46,-20 C100,-20 96,-70 140,-84'
    b = sil([(t, 15)], col)
    er = ['M-44,-150 L-46,-206 L-6,-176Z', 'M44,-150 L46,-206 L6,-176Z'] if ears == 'up' else ['M-36,-160 L-78,-158 L-44,-136Z', 'M36,-160 L78,-158 L44,-136Z']
    b += sil(['M-34,-100 C-70,-60 -66,-4 -46,-4 L46,-4 C66,-4 70,-60 34,-100Z', E(0, -140, 50, 42), *er], col)
    b += path('M-18,-6 L-18,-46 M18,-6 L18,-46', w=4)
    for x in (-20, 20):
        if eyes == 'half': b += path(f'M{x - 12},-146 Q{x},-136 {x + 12},-146', w=5)
        else: b += el(x, -146, 11, 11 if eyes == 'wide' else 9, '#d9e86a') + el(x, -146, 3 if eyes == 'open' else 6, 8, INK)
    if eyes == 'wide': b += thin(-34, -164, -10, -156, INK, 4) + thin(34, -164, 10, -156, INK, 4)
    b += poly([(-6, -130), (6, -130), (0, -122)], PINK) + (path('M-12,-112 Q0,-122 12,-112', w=3) if eyes == 'wide' else path('M-12,-118 Q-6,-112 0,-120 Q6,-112 12,-118', w=3))
    for s in (-1, 1): b += thin(s * 22, -126, s * 62, -132, INK, 2) + thin(s * 22, -122, s * 62, -118, INK, 2)
    if tail == 'lash': b += path('M150,-60 Q164,-84 152,-110', w=4) + path('M166,-58 Q182,-84 168,-114', w=4)
    return b
def catlie(col='#9aa0ad'): # curled up, awake but dull
    return sil(['M-90,-8 C-112,-70 -40,-92 20,-80 C80,-76 104,-40 92,-8Z', E(72, -48, 38, 32), 'M44,-62 L40,-98 L68,-78Z', 'M84,-78 L106,-96 L104,-60Z', ('M-80,-16 C-40,4 20,0 50,-10', 15)], col) + path('M52,-50 L66,-48 M82,-48 L96,-50', w=5) + poly([(70, -38), (80, -38), (75, -32)], PINK)
def bird(col, wing, beak='#3a3f52', tail=44, neck=None, belly=None, patch=None, open_=False, legs='#8a6a4a', hook=False):  # about 120 long
    b = thin(-4, -26, -4, 0, legs, 6) + thin(12, -26, 12, 0, legs, 6) + thin(-10, 0, 6, 0, legs, 5) + thin(8, 0, 24, 0, legs, 5)
    if hook: bk = path('M62,-92 C86,-92 88,-72 78,-62 C74,-70 66,-72 60,-72Z', beak, 4)
    elif open_: bk = poly([(60, -94), (96, -100), (62, -84)], beak) + poly([(62, -80), (92, -68), (58, -72)], beak) + path('M63,-84 L62,-79', w=3, col='#c9505f')
    else: bk = poly([(60, -90), (90, -80), (60, -72)], beak)
    b += bk + sil([f'M-40,-50 L{-44 - tail},{-34 + (20 if tail > 60 else 0)} L{-38 - tail},{-20 + (20 if tail > 60 else 0)} L-26,-28Z', 'M-46,-50 C-30,-84 20,-84 40,-70 C50,-40 24,-22 -6,-22 C-30,-22 -44,-34 -46,-50Z', E(44, -82, 23, 21), ('M26,-62 L40,-76', 28)], col)
    if neck: b += f'<ellipse cx="32" cy="-66" rx="17" ry="13" fill="{neck}" transform="rotate(-40 32 -66)"/>'
    if belly: b += f'<ellipse cx="8" cy="-36" rx="26" ry="10" fill="{belly}"/>'
    if patch: b += el(54, -84, 9, 6, patch)
    return b + path('M20,-62 C-4,-70 -30,-60 -58,-38 C-24,-28 12,-34 20,-62Z', wing, 4) + dot(50, -88, 4, '#fff' if col in ('#2b2f3d', '#4a3328') else INK)
def crow(o=False): return bird('#2b2f3d', '#1f2330', '#3a3f52', 50, '#8b8b93', None, None, o, '#3a3f52')
def sparrow(): return bird('#b98a5c', '#7d5230', '#5a4a3a', 34, None, '#ece0cc')
def myna(): return bird('#6b4a36', '#4a3328', '#f2c230', 40, '#2b2f3d', None, '#f2c230', False, '#f2c230')
def pigeon(c='#8d98a8'): return bird(c, '#a9b3c0', '#4a4f5c', 42, '#4f8a78', None, None, False, '#d0605a')
def parrot(): return bird('#58b848', '#3f9a38', RED, 84, None, None, None, False, '#8a8a8a', True)
def fly(s=1): return sil(['M-40,0 L-130,26 L-128,14 Z', 'M-46,0 C-20,-20 30,-20 44,-8 C40,12 -20,16 -46,0Z', E(48, -8, 18, 16)], '#58b848') + path('M14,-10 C4,-50 -24,-74 -50,-80 C-50,-50 -36,-20 -16,-6Z', '#3f9a38', 4) + path('M60,-18 C80,-16 80,0 72,6 L62,0Z', RED, 4) + dot(52, -12, 3.5)
def hen(col='#b8602e', wing='#8f4520'):
    b = thin(-6, -36, -6, 0, '#e0a030', 7) + thin(20, -36, 20, 0, '#e0a030', 7) + thin(-16, 0, 8, 0, '#e0a030', 6) + thin(10, 0, 34, 0, '#e0a030', 6)
    b += path('M44,-142 C44,-160 54,-158 56,-148 C60,-164 70,-160 68,-146 C78,-154 84,-142 74,-132Z', RED, 4) + poly([(80, -126), (104, -116), (80, -108)], '#f2c230')
    b += sil(['M-60,-70 C-90,-100 -100,-140 -74,-146 C-56,-142 -50,-110 -30,-94 C10,-98 30,-110 40,-130 L74,-118 C76,-80 60,-34 6,-32 C-36,-32 -60,-50 -60,-70Z', E(62, -122, 24, 22)], col)
    return b + path('M76,-106 C86,-100 84,-86 76,-88 C70,-92 70,-100 76,-106Z', RED, 3) + path('M24,-78 C0,-92 -30,-84 -46,-68 C-30,-48 10,-46 24,-78Z', wing, 4) + dot(68, -126, 4.5)
def cow(col='#f4ead8', udder=True, horns=True):
    b = sil([('M-84,-110 L-84,-10', 24), ('M84,-110 L84,-10', 24)], '#cdbfa6')
    if udder: b += path('M-64,-76 C-64,-46 -20,-46 -18,-76Z', PINK, 4)
    b += path('M-128,-160 C-146,-120 -144,-90 -140,-66', w=7) + el(-140, -58, 8, 14, INK)
    if horns: b += path('M168,-196 C160,-226 172,-240 184,-246 C180,-226 184,-210 186,-198Z', '#d9cba8', 4)
    b += sil(['M-130,-150 C-130,-182 -60,-176 10,-172 C40,-170 50,-204 80,-196 C104,-188 110,-170 122,-160 C126,-110 100,-76 60,-76 L-90,-76 C-120,-76 -130,-110 -130,-150Z', ('M-106,-100 L-106,-10', 26), ('M64,-100 L64,-10', 26), ('M104,-140 L160,-176', 50), E(176, -172, 32, 28), ('M190,-158 L214,-134', 34)], col)
    b += path('M150,-184 C120,-190 116,-172 122,-166 C136,-162 148,-170 150,-184Z', '#d9c3a0', 4) + dot(184, -178, 5.5) + el(226, -130, 5, 7, INK)
    return b + rect(-118, -12, 24, 12, INK, 2) + rect(52, -12, 24, 12, INK, 2)
def calf(): return f'<g transform="scale(.55)">{cow("#e8c79a", False, False)}</g>'
def mouse(): return sil([('M-46,-12 C-80,-4 -90,-26 -110,-16', 5)], '#d99aa4') + sil(['M-50,-4 C-56,-50 10,-56 50,-14 L56,-4Z', E(8, -44, 14, 14)], '#9a9aa2') + dot(34, -22, 4) + dot(56, -10, 5)

# ---- people
def person(shirt='#3f8fd2', hands=((-60, -120), (60, -120)), hair='short', h=1, face='front', eyes='open', legs='#3b4a6b', skin=SKIN, smile=True, extra=''):
    b = sil([('M-18,-110 L-20,-14', 26), ('M18,-110 L20,-14', 26)], legs) + el(-26, -6, 20, 10, '#7a4a22') + el(26, -6, 20, 10, '#7a4a22')
    if hair == 'bun': b += circ(0 if face == 'front' else -30, -318 if face == 'front' else -300, 18, '#2b2230')
    if hair == 'plait': b += sil([('M-34,-250 L-46,-190', 14)], '#2b2230')
    b += sil(['M-40,-212 C-30,-222 30,-222 40,-212 L46,-104 L-46,-104Z'], shirt) + rect(-9, -228, 18, 18, skin, 3)
    for s, (x, y) in zip((-1, 1), hands):
        sx = s * 36
        b += sil([(f'M{sx},-198 Q{(sx + x) / 2 + s * 10},{(-198 + y) / 2 + 12} {x},{y}', 17), E(x, y, 12, 12)], skin) + sil([(f'M{sx},-200 L{sx + (x - sx) * .22},{-196 + (y + 196) * .28}', 24)], shirt)
    b += circ(0, -262, 42, skin)
    if face == 'front':
        b += path('M-42,-262 C-46,-316 46,-316 42,-262 C34,-286 10,-290 0,-290 C-14,-290 -34,-286 -42,-262Z', '#2b2230', 4)
        ex = (-15, 15)
    else:
        b += path('M14,-302 C-30,-318 -54,-280 -40,-236 C-26,-240 -20,-262 -16,-280 C0,-284 10,-290 14,-302Z', '#2b2230', 4) + path('M40,-268 L50,-256 L40,-252', skin, 4)
        ex = (20,)
    for x in ex: b += path(f'M{x - 8},-262 Q{x},-254 {x + 8},-262', w=4) if eyes == 'closed' else dot(x, -262, 5)
    b += path(('M-12,-242 Q0,-232 12,-242' if smile else 'M-10,-238 L10,-238') if face == 'front' else ('M16,-240 Q26,-234 34,-242' if smile else 'M18,-238 L34,-238'), w=4)
    return b + extra
def finger(x, y, rot=0, s=1, skin=SKIN):  # a pointing finger whose tip is at x, y; rot 0 points down
    return g(sil([('M0,-12 L0,-64', 20), ('M6,-96 L40,-210', 46), 'M-16,-60 C-20,-110 20,-130 44,-104 C50,-80 40,-56 24,-54Z'], skin) + path('M14,-62 Q18,-76 14,-88 M28,-62 Q32,-76 28,-88', w=3), x, y, s, rot)

# ---- things
def tum(x, y, cloth=None, s=1, band=True):  # a steel tumbler standing on y
    b = poly([(-44, -150), (44, -150), (35, 0), (-35, 0)], STEEL) + el(0, -150, 44, 9, WATER)
    if cloth:
        f = '#5f86b8' if cloth == 'wet' else '#f3e9cf'
        b += poly([(-49, -120), (49, -120), (43, -12), (-43, -12)], f) + path('M-20,-116 L-17,-18 M12,-116 L10,-18 M34,-116 L30,-18', w=2)
        if band: b += rect(-50, -82, 100, 12, '#e0455a', 6)
    return g(b, x, y, s)
def jug(): return path('M46,-96 C92,-100 92,-30 44,-34', w=14, col=INK) + path('M46,-96 C92,-100 92,-30 44,-34', w=7, col=STEEL) + poly([(-50, -130), (-70, -146), (48, -130), (48, 0), (-48, 0)], STEEL) + rect(-46, -92, 92, 90, WATER, 4)
def fan(): return rect(-10, -90, 20, 84, '#8b95a8', 2) + rect(-50, -12, 100, 14, '#8b95a8', 4) + circ(0, -160, 78, '#e8f0f5') + ''.join(g(path('M0,0 C-30,-20 -26,-66 0,-66 C22,-60 16,-20 0,0Z', '#6fb3dd', 4), 0, -160, 1, a) for a in (0, 120, 240)) + circ(0, -160, 11, INK)
def clock(x, y, r, mins=15, text=True):
    import math
    a = math.radians(mins * 6); b = circ(x, y, r, '#fff') + f'<path d="M{x},{y} L{x},{y - r + 6} A{r - 6},{r - 6} 0 0 1 {x + (r - 6) * math.sin(a)},{y - (r - 6) * math.cos(a)}Z" fill="#ffb84d"/>'
    for k in range(12): c, s = math.cos(k * math.pi / 6), math.sin(k * math.pi / 6); b += thin(x + c * r * .84, y + s * r * .84, x + c * r * .93, y + s * r * .93, INK, 4)
    b += thin(x, y, x, y - r * .7, INK, 6) + dot(x, y, 7)
    return b + (big(x, y + r + 40, f'{mins} minutes', 28) if text else '')
def ruler(x, y, mm=40, px=6, w=52):  # standing on y, with 0 at the bottom
    b = rect(x, y - mm * px - 26, w, mm * px + 26, '#ffd35c', 3)
    for k in range(mm + 1): b += thin(x, y - k * px, x + (26 if k % 10 == 0 else 15 if k % 5 == 0 else 9), y - k * px, INK, 2.5 if k % 10 == 0 else 1.5)
    return b + ''.join(big(x + 38, y - k * px + 8, str(k), 23) for k in range(0, mm + 1, 10))
def tub(x, y, w, h, water, mark=True):
    return rect(x + 5, y - water, w - 10, water - 3, WATER, 2) + path(f'M{x},{y - h} L{x + 4},{y} L{x + w - 4},{y} L{x + w},{y - h}', w=5) + (thin(x + 3, y - mark, x + w - 3, y - mark, RED, 6) if mark else '')
def dishcut(x, y, w=420, dep=90, stone=True, water=60):  # a shallow dish cut open; y is its base
    b = path(f'M{x - w / 2},{y - dep} C{x - w / 2 + 10},{y} {x - w / 2 + 60},{y} {x - w / 2 + 80},{y} L{x + w / 2 - 80},{y} C{x + w / 2 - 60},{y} {x + w / 2 - 10},{y} {x + w / 2},{y - dep} L{x + w / 2 - 22},{y - dep} C{x + w / 2 - 34},{y - 24} {x + w / 2 - 70},{y - 20} {x + w / 2 - 90},{y - 20} L{x - w / 2 + 90},{y - 20} C{x - w / 2 + 70},{y - 20} {x - w / 2 + 34},{y - 24} {x - w / 2 + 22},{y - dep}Z', CLAY)
    k = y - 20 - water; i = w / 2 - 30
    b = path(f'M{x - i},{k} C{x - i + 14},{y - 22} {x - i + 40},{y - 20} {x - i + 60},{y - 20} L{x + i - 60},{y - 20} C{x + i - 40},{y - 20} {x + i - 14},{y - 22} {x + i},{k}Z', WATER, 3) + b
    return b + (path(f'M{x - 70},{y - 20} L{x - 62},{k - 14} Q{x},{k - 28} {x + 60},{k - 14} L{x + 72},{y - 20}Z', '#9a958c') if stone else '')
def dish(x, y, s=1, water=True, stone=True):  # a clay dish seen a little from above, standing on y
    b = path('M-120,-46 C-110,0 -70,0 -50,0 L50,0 C70,0 110,0 120,-46Z', CLAY) + el(0, -46, 120, 24, CLAY) + el(0, -44, 104, 18, WATER if water else '#a85a30')
    return g(b + (path('M-34,-40 L-28,-62 Q0,-72 28,-60 L36,-40 Q0,-30 -34,-40Z', '#9a958c', 4) if stone else ''), x, y, s)
def bowl(x, y, fill, s=1):  # a steel bowl cut open, so the water level shows
    b = poly([(-80, -80), (80, -80), (60, 0), (-60, 0)], STEEL)
    if fill: k = 70 * fill; b += f'<polygon points="{-58 - k * .25},{-4 - k} {58 + k * .25},{-4 - k} 57,-4 -57,-4" fill="{WATER}"/>' + thin(-58 - k * .25, -4 - k, 58 + k * .25, -4 - k, '#3a8fc8', 4)
    return g(b, x, y, s)
def page(x, y, w, h, f='#fffdf6'): return rect(x, y, w, h, f, 6)
def pencil(x, y, rot=0): return g(rect(-60, -9, 100, 18, '#ffc93c', 2) + poly([(40, -9), (66, 0), (40, 9)], '#f5dcb0') + rect(-74, -9, 14, 18, PINK, 2) + dot(62, 0, 4), x, y, 1, rot)
def box(x, y, w, h, t, f='#fff', size=26): return rect(x, y, w, h, f, 10) + big(x + w / 2, y + h / 2 + size * .35, t, size)
def tap(x, y, L=120): return sil([(f'M{x - 90},{y} L{x},{y} L{x},{y + 30}', 26)], STEEL) + rect(x - 50, y - 44, 16, 30, STEEL, 2) + rect(x - 68, y - 52, 52, 14, '#4f8fd0', 6) + f'<rect x="{x - 9}" y="{y + 46}" width="18" height="{L}" fill="{WATER}"/>'
def arm(x, y, s=1, rot=0): return g(sil([('M-190,0 L-20,0', 44), 'M-30,-26 C0,-36 30,-32 40,-22 L44,14 C30,26 -10,26 -30,20Z', ('M30,-16 L72,-14', 15), ('M34,0 L80,2', 15), ('M32,14 L70,18', 15), ('M-4,-24 L26,-44', 15)], SKIN), x, y, s, rot)
def soap(x, y): return rect(x - 40, y - 24, 80, 48, '#f6a7b8', 14) + big(x, y + 9, 'soap', 24)
def syringe(x, y, rot=0): return g(thin(0, 46, 0, 84, '#7b8594', 4) + rect(-13, -40, 26, 84, '#e8f4fb', 4) + rect(-9, 0, 18, 40, WATER, 2) + rect(-3, -66, 6, 30, INK, 1) + rect(-16, -74, 32, 9, INK, 3), x, y, 1, rot)
def brick(x, y): return rect(x, y, 130, 56, '#c0563a', 4) + ''.join(el(x + 30 + 35 * k, y + 28, 10, 8, '#8a3a26') for k in range(3))
def stones(x, y): return path(f'M{x - 46},{y} Q{x - 40},{y - 40} {x - 6},{y - 30} Q{x + 6},{y} {x - 46},{y}Z', '#a7a297') + path(f'M{x},{y} Q{x + 10},{y - 50} {x + 44},{y - 28} Q{x + 60},{y} {x},{y}Z', '#8d887d')
def cloth(x, y, f='#f3e9cf'): return path(f'M{x - 62},{y - 40} Q{x},{y - 54} {x + 58},{y - 40} L{x + 64},{y + 38} Q{x},{y + 26} {x - 58},{y + 42}Z', f) + path(f'M{x - 40},{y - 18} L{x + 40},{y - 20} M{x - 38},{y + 6} L{x + 42},{y + 4}', w=2)
def tape(x, y): return circ(x, y, 38, '#ffc93c') + circ(x, y, 18, CREAM) + poly([(x + 20, y + 30), (x + 62, y + 48), (x + 52, y + 64), (x + 2, y + 38)], '#ffc93c')
def spray(x, y): return rect(x - 30, y - 70, 60, 100, '#bfe3f5', 12) + rect(x - 12, y - 92, 24, 24, '#4f8fd0', 3) + path(f'M{x - 36},{y - 116} L{x + 22},{y - 116} L{x + 22},{y - 92} L{x - 24},{y - 92}Z', '#4f8fd0') + path(f'M{x - 20},{y - 92} L{x - 34},{y - 66}', w=6)
def bag(x, y): return rect(x - 60, y - 44, 120, 84, '#dff1f6', 4) + path(f'M{x - 44},{y - 30} L{x - 10},{y - 32} M{x + 10},{y + 24} L{x + 44},{y + 20}', w=3, col='#fff')
def news(x, y): return rect(x - 58, y - 42, 116, 84, '#efeee6', 3) + thin(x - 46, y - 26, x + 46, y - 26, INK, 7) + ''.join(thin(x - 46, y - 8 + 13 * k, x + 46, y - 8 + 13 * k, '#8b8b93', 3) for k in range(4))
def house(x, y, s=1): return g(rect(-60, -80, 120, 80, '#e8b070', 2) + poly([(-78, -80), (0, -140), (78, -80)], '#c0563a') + rect(-16, -46, 32, 46, '#7a4a22', 2), x, y, s)
def catbox(x, y, strip=True, door='right', s=1):  # a box on its side with its front cut away; the doorway is the gap in the right wall
    b = rect(-170, -210, 340, 210, '#d9a766', 2) + rect(-152, -192, 304, 176, '#8a6436', 1)
    b += f'<rect x="150" y="-124" width="26" height="108" fill="{CREAM}"/>' + thin(152, -124, 170, -124, INK, 4) + thin(152, -16, 170, -16, INK, 4)
    if strip: b += path('M20,-190 L20,-100', w=14, col='#fff') + rect(-100, -28, 130, 12, '#fff', 2)
    return g(b, x, y, s)
def qm(x, y, s=70): return big(x, y, '?', s, '#c0392b')
def things(items):  # what an activity needs, each with its name
    n = len(items); per = 4 if n > 6 else 3 if n > 4 else 2 if n == 4 else n; rows = [items[i:i + per] for i in range(0, n, per)]; b = ''
    H = 600 / len(rows)
    for r, row in enumerate(rows):
        for c, (name, d) in enumerate(row):
            x = 800 / len(row) * (c + .5); y = H * (r + .5)
            b += g(d, x, y - 22, .78 if len(rows) == 3 else 1) + big(x, y + (78 if len(rows) == 3 else 104), name, 24)
    return b
FIVE = ['food', 'water', 'shelter', 'space', 'company']

# ==== opening and cards
put('hook', floor(430) + f'<ellipse cx="330" cy="470" rx="300" ry="60" fill="#b79a66"/>' + g(doglie(), 320, 480, 1.35) + bowl(660, 530, 0, .95) + big(660, 570, 'empty', 27) + sun(700, 90, 44) + rect(-10, -10, 480, 90, '#a8703c', 4) + big(230, 60, 'shade', 27, '#fff'), '#fdeec6')
put('summary', floor(430) + f'<ellipse cx="330" cy="470" rx="300" ry="60" fill="#b79a66"/>' + g(doglie('#b98a5c'), 320, 480, 1.35) + bowl(650, 540, .85, 1) + at(sparrow(), 690, 250, 1.1, True) + rect(590, 250, 230, 184, '#d98f63', 2), '#fdeec6')
def list5(x, y, ok, gap=70): return ''.join(big(x, y + k * gap + 10, FIVE[k], 30, a='start') + (tick if ok[k] else cross)(x - 40, y + k * gap) for k in range(5))
put('expl.0.0', floor(430, '#e6d2b0') + rect(40, 60, 190, 330, '#b07a4a', 4) + dot(205, 230, 9, '#ffd84a') + big(135, 46, 'shut door', 25) + el(300, 480, 150, 28, '#d8a0a8') + at(dog(mouth='flat'), 330, 480, 1) + bowl(110, 560, .6, .7) + g(poly([(-80, -80), (80, -80), (60, 0), (-60, 0)], STEEL) + el(0, -80, 70, 14, '#a8703c'), 250, 560, .7) + big(110, 590, 'water', 24) + big(250, 590, 'food', 24) + big(410, 540, 'bed', 24) + page(540, 110, 236, 390) + list5(606, 160, [1, 1, 1, 0, 0]), WALL)
put('expl.1.0', g(rect(-90, -60, 180, 120, '#6b3f22', 8) + ''.join(rect(-82 + 42 * (k % 4), -52 + 54 * (k // 4), 38, 48, '#7d4c2a', 3) for k in range(8)), 210, 160) + big(210, 270, 'chocolate', 30)
    + ''.join(circ(590 + dx, 110 + dy, 24, '#6a3f8f') for dx, dy in ((-44, 0), (0, -6), (44, 0), (-22, 38), (22, 38), (0, 76))) + path('M590,82 Q596,56 616,48', w=7, col='#7a4a22') + big(590, 270, 'grapes', 30)
    + ''.join(el(150 + 40 * (k % 4) + 14 * (k // 4), 420 + 34 * (k // 4), 19, 13, '#5a3348', 20 * k) + thin(142 + 40 * (k % 4) + 14 * (k // 4), 420 + 34 * (k // 4), 158 + 40 * (k % 4) + 14 * (k // 4), 420 + 34 * (k // 4), '#8a6078', 3) for k in range(8)) + big(210, 550, 'raisins', 30)
    + path('M590,350 C580,376 524,390 524,436 C524,486 656,486 656,436 C656,390 600,376 594,350Z', '#c9637f') + path('M590,380 C560,410 560,460 580,478 M592,380 C622,410 620,460 602,478', w=3) + big(590, 550, 'onion', 30))
put('expl.1.1', thin(267, 60, 267, 540, '#d9c9a3', 4) + thin(533, 60, 533, 540, '#d9c9a3', 4) + at(cat(), 120, 400, 1.05) + path('M130,470 Q170,436 214,466 L240,446 L240,496 L214,476 Q170,506 130,470Z', '#8fb8cf') + dot(150, 466, 4) + big(130, 560, 'meat or fish', 28)
    + at(cow(udder=True), 388, 400, .66) + ''.join(path(f'M{330 + 16 * k},500 q{-6 + 3 * (k % 4)},-26 {-8 + 4 * (k % 5)},-48', w=6, col='#4f9a3c') for k in range(10)) + big(400, 560, 'grass and hay', 28)
    + at(hen(), 660, 400, 1.15) + ''.join(el(590 + 17 * (k % 5), 450 + 16 * (k // 5), 7, 5, '#e0b040', 30 * k) for k in range(10)) + ''.join(el(704 + 17 * (k % 4), 452 + 18 * (k // 4), 7, 6, '#8d887d') for k in range(8)) + big(624, 520, 'grain', 25) + big(732, 520, 'grit', 25) + big(668, 560, 'and green leaves', 26))
HAND = sil(['M-60,150 C-70,60 -80,20 -66,-30 C-20,-54 40,-50 76,-30 C86,30 70,90 64,150Z', ('M-52,-30 L-62,-130', 30), ('M-16,-44 L-18,-164', 30), ('M22,-44 L26,-156', 30), ('M58,-26 L72,-116', 28), ('M-66,40 L-120,-16', 32)], SKIN)
put('expl.2', at(person('#e8743b', ((-54, -130), (96, -226)), 'bun', face='side', smile=False), 300, 570, 1.5) + f'<ellipse cx="450" cy="226" rx="26" ry="14" fill="{WATER}" stroke="{INK}" stroke-width="3"/>' + path('M382,210 L414,212 M384,226 L412,228', w=5, col='#6fb3dd') + arr(590, 220, 492, 226) + big(680, 212, 'wet back', 29) + big(680, 246, 'of the hand', 29))
def handwet(extra): return g(HAND, 400, 420, 1.15) + f'<ellipse cx="402" cy="470" rx="62" ry="44" fill="{WATER}" stroke="#3a8fc8" stroke-width="4"/>' + extra
put('expl.2.0', handwet(''.join(circ(x, y, 9, '#4fa8e0') for x, y in ((380, 440), (420, 410), (360, 380), (440, 350), (395, 330), (350, 290), (450, 270), (405, 240), (370, 190), (440, 170), (400, 120), (340, 130), (470, 100), (420, 60))) + arr(560, 170, 448, 168) + big(675, 160, 'tiny drops going', 27) + big(675, 192, 'into the air', 27) + arr(590, 470, 470, 470) + big(680, 480, 'wet skin', 28)))
put('expl.2.1', handwet(up(372, 440, '#2f86c8', 130) + up(432, 440, '#2f86c8', 130) + up(342, 460, RED, 130) + up(402, 460, RED, 130) + up(462, 460, RED, 130) + up(610, 200, '#2f86c8', 60) + big(640, 180, 'water', 29, a='start') + up(610, 300, RED, 60) + big(640, 280, 'warmth', 29, a='start')))
put('expl.3.0', g(head('#c98f52', 'pant'), 300, 260, 3.4) + sil([('M140,420 L220,330', 150)], '#c98f52') + g(head('#c98f52', 'pant'), 300, 260, 3.4) + ''.join(up(x, y, c, 76) for x, y, c in ((520, 430, '#2f86c8'), (556, 470, RED), (592, 430, '#2f86c8'), (520, 540, RED), (592, 540, '#2f86c8'))) + up(640, 130, '#2f86c8', 60) + big(664, 110, 'water', 28, a='start') + up(640, 220, RED, 60) + big(664, 200, 'warmth', 28, a='start') + arr(330, 530, 420, 510) + big(250, 540, 'wet tongue', 28))
put('expl.3.1', f'<rect x="0" y="330" width="800" height="270" fill="#9a7b52"/>' + path('M150,360 C160,240 300,190 420,210 C540,214 590,280 600,360Z', '#4a4650') + sil([('M560,280 L640,250', 70), E(660, 236, 54, 42), ('M680,246 L724,280', 46)], '#4a4650') + path('M640,204 C560,150 530,190 520,216 C560,196 600,200 632,222Z', '#6b6570') + path('M676,200 C740,150 716,110 690,104 C706,136 690,170 656,200Z', '#6b6570') + path('M622,226 C590,216 580,240 590,250 C606,252 620,244 622,226Z', '#5a5560', 4) + dot(678, 226, 7, '#fff') + dot(679, 226, 4) + el(742, 288, 6, 8, INK) + path('M180,300 Q240,250 330,262 Q300,300 180,330Z', '#8a6b45', 3) + path('M420,250 Q480,250 520,290 Q480,320 430,300Z', '#8a6b45', 3) + path('M40,400 Q100,386 160,400 M300,440 Q380,424 460,440 M560,410 Q640,396 720,410', w=5, col='#7a5f3c') + big(400, 520, 'muddy water', 30) + arr(250, 190, 250, 268) + big(250, 176, 'wet mud on her back', 28), '#d8ecf5')
put('expl.3.2', bowl(140, 360, .95, 1.25) + bowl(400, 360, .5, 1.25) + bowl(660, 360, 0, 1.25) + big(140, 430, 'morning', 30) + big(400, 430, 'evening of', 30) + big(400, 466, 'a cool day', 30) + big(660, 430, 'evening of', 30) + big(660, 466, 'a hot day', 30) + sun(660, 130, 36) + path('M350,150 C330,110 380,90 400,110 C420,80 470,110 450,150Z', '#dfe7ec'))
put('expl.4.0', floor(390) + rect(90, 90, 620, 30, '#9aa7b3', 3) + rect(110, 120, 16, 280, '#8a6436', 2) + rect(674, 120, 16, 280, '#8a6436', 2) + el(400, 480, 210, 68, '#cbab72', 0, 'stroke-dasharray="10 12"') + rect(388, 330, 24, 150, '#8a6436', 3) + at(dog('#b98a5c', 'mid', 'flat'), 480, 510, .95) + ''.join(el(408 + 21 * k, 416 - 9 * k + (10 if 1 < k < 5 else 0), 12, 7, STEEL, -20) for k in range(8)) + rect(556, 346, 26, 34, '#c0392b', 5) + big(400, 74, 'roof', 29) + big(400, 586, 'the chain reaches only this far', 28))
put('expl.6.0', at(dog('#d9a766', 'wag', 'soft'), 150, 440, .7) + at(dog('#8a5a34', 'high', 'teeth', 'up'), 400, 440, .7) + at(dog('#b98a5c', 'tuck', 'flat', 'back', 30), 645, 440, .7) + thin(20, 441, 780, 441, INK, 3) + big(150, 500, 'friendly', 31) + big(405, 500, 'keep away', 31) + big(650, 500, 'scared', 31))
put('expl.6.1', at(cat('#d9a766', 'half'), 180, 460, 1.55) + at(cat('#9aa0ad', 'wide', 'flat', 'lash'), 500, 460, 1.55) + big(190, 530, 'feels safe', 32) + big(510, 530, 'upset', 32))
GROWN = dict(shirt='#7a5fa8', hair='bun', legs='#5b4a80')
put('expl.7', floor(540) + at(person('#e8743b', ((-56, -120), (66, -170)), face='side'), 150, 550, 1.15) + at(person(hands=((-120, -130), (56, -120)), **GROWN), 690, 550, 1.45) + path('M516,362 Q490,400 484,420', w=7, col='#c0392b') + at(dog('#d9a766', 'mid', 'soft'), 430, 556, .85, True) + rect(200, 60, 330, 90, '#fff', 30) + big(365, 102, 'May I meet', 29) + big(365, 134, 'your dog?', 29) + poly([(215, 146), (255, 149), (205, 190)], '#fff'), '#eaf3e0')
def panel3(a, b, c, nums=True): return ''.join(rect(12 + 264 * k, 70, 250, 440, f, 14) for k, f in enumerate(('#eaf3e0', '#fdeed0', '#e3eef8'))) + a + b + c + (''.join(num(46 + 264 * k, 104, str(k + 1)) for k in range(3)) if nums else '')
put('expl.7.0', panel3(at(person('#e8743b', ((-36, -110), (50, -150)), face='side'), 72, 480, .8) + at(person(hands=((-60, -120), (40, -110)), **GROWN), 200, 480, .95), at(person('#e8743b', ((-36, -110), (62, -84)), face='side'), 395, 480, 1.05), at(person('#e8743b', ((-36, -110), (62, -84)), face='side'), 590, 480, .85) + at(dog('#d9a766', 'mid', 'soft', low=10), 704, 480, .44, True)) + big(137, 556, 'ask', 30) + big(400, 556, 'stand sideways', 29) + big(664, 556, 'let the dog smell', 27))
FOLD = sil([('M-34,-196 L-50,-150 L24,-142', 17), ('M34,-196 L50,-146 L-24,-158', 17)], SKIN)
put('expl.7.1', floor(520) + flip(person('#e8743b', ((-30, -150), (30, -150)), face='side', smile=False, extra=FOLD), 250, 535, 1.35) + at(dog('#8a5a34', 'mid', 'flat', 'up'), 600, 550, .95, True) + arr(190, 180, 90, 180) + big(110, 156, 'looks away', 28) + big(480, 180, 'stands still', 28) + big(480, 214, 'like a tree', 28) + arr(400, 200, 320, 230), '#eaf3e0')
put('expl.8.0', tap(330, 120, 330) + rect(120, 470, 420, 24, STEEL, 8) + arm(330, 300, 1.5) + f'<path d="M318,166 h24 v110 h-24z" fill="{WATER}"/>' + ''.join(circ(x, y, r, '#fff') for x, y, r in ((270, 282, 14), (292, 268, 18), (318, 276, 15), (345, 270, 17), (368, 284, 12), (300, 298, 12))) + soap(190, 440) + clock(650, 240, 92) + path('M240,324 l16,10', w=5, col=RED), '#e3f0f6')
def four(a, t, n=True): return ''.join(rect(10 + 197 * k, 130, 188, 300, f, 14) for k, f in enumerate(('#e3f0f6', '#fdeed0', '#eaf3e0', '#f6e3e8'))) + ''.join(a) + ''.join(big(104 + 197 * k, 474, s, 27) for k, s in enumerate(t)) + (''.join(num(42 + 197 * k, 162, str(k + 1)) for k in range(4)) if n else '')
DOC = person('#ffffff', ((-50, -130), (50, -130)), 'bun', legs='#4a8a7a', extra=path('M-16,-210 C-24,-160 10,-150 12,-166', w=4))
STEPS = [g(tap(0, 0, 130), 116, 220, .8) + arm(96, 340, .55), at(person('#e8743b', ((-40, -110), (40, -230)), smile=False), 62, 420, .62) + at(person(**GROWN), 62 + 84, 420, .68), ]
STEPS = [STEPS[0], g(STEPS[1], 200, 0), at(DOC, 498, 420, .85), sil([('M640,340 L760,340', 34)], SKIN) + syringe(700, 236)]
put('expl.8.1', four(STEPS, ['wash', 'tell', 'doctor', 'injections']))
put('expl.9.0', sil([('M150,620 L330,400', 190)], '#c98f52') + g(head('#c98f52', 'soft', 'up', True), 380, 360, 3.6) + arr(520, 130, 322, 178) + big(620, 120, 'notch in', 31) + big(620, 156, 'the ear', 31))
def cage(x, y, w, h): return rect(x, y, w, h, '#f5f0e2', 24) + rect(x + w / 2 - 18, y - 28, 36, 28, '#8b95a8', 6) + thin(x + 10, y + h * .76, x + w - 10, y + h * .76, '#8a6436', 12)
def bars(x, y, w, h, n=9): return ''.join(thin(x + w / n * k, y + 4, x + w / n * k, y + h - 4, '#59627a', 4) for k in range(1, n)) + rect(x, y, w, h, 'none', 24)
put('expl.11.1', cage(50, 90, 430, 420) + at(parrot(), 260, 408, 1.5) + bowl(120, 404, .6, .45) + g(poly([(-80, -80), (80, -80), (60, 0), (-60, 0)], STEEL) + el(0, -80, 70, 14, '#e0b040'), 420, 404, .45) + bars(50, 90, 430, 420) + page(540, 110, 236, 390) + list5(606, 160, [1, 1, 1, 0, 0]))
put('expl.12.0', dishcut(400, 430, 560, 120, True, 84) + at(sparrow(), 395, 306, 1.3) + thin(690, 326, 690, 410, INK, 4) + thin(680, 326, 700, 326, INK, 4) + thin(680, 410, 700, 410, INK, 4) + big(700, 460, 'two fingers', 27) + big(700, 490, 'deep', 27) + big(400, 484, 'flat stone', 28) + thin(400, 458, 400, 392, INK, 3) + big(180, 484, 'water', 28) + thin(190, 458, 210, 380, INK, 3))
put('expl.12.1', rect(0, 400, 800, 60, '#b9a08a', 2) + rect(0, 460, 800, 140, '#d3bda6', 0) + ''.join(at(pigeon(('#8d98a8', '#a7a0a8', '#76828f')[k % 3]), 50 + 104 * k, 396, .9, k % 2 == 1) for k in range(8)) + ''.join(at(pigeon(), 120 + 190 * k, 250 - 30 * (k % 2), .7, k % 2 == 0) for k in range(0)) + ''.join(el(40 + 47 * k, 412, 6, 4, '#e0b040') for k in range(16)) + ''.join(path(f'M{70 + 97 * k},404 q-8,{40 + 14 * (k % 3)} 2,{60 + 20 * (k % 3)} q12,-20 6,{-60 - 14 * (k % 3)}Z', '#fff', 3) for k in range(8)) + arr(262, 566, 262, 506) + big(360, 578, 'droppings', 29) + arr(560, 200, 560, 300) + big(560, 180, 'a crowd of pigeons', 30), '#dcebf3')
put('expl.13.0', ''.join(rect(14 + 392 * (k % 2), 14 + 292 * (k // 2), 380, 280, f, 14) for k, f in enumerate(('#fdeed0', '#eaf3e0', '#e3f0f6', '#f6e3e8'))) + at(cat('#d9a766', 'half'), 110, 232, .95) + g(poly([(-80, -80), (80, -80), (60, 0), (-60, 0)], STEEL) + path('M-70,-80 Q0,-124 70,-80Z', '#a8703c'), 290, 232, .9) + big(204, 276, 'not eating', 29) + at(dog(legup=True, mouth='flat'), 585, 236, .86) + big(596, 276, 'limping', 29) + at(dog('#b98a5c', wound=True, mouth='flat', tail='mid'), 200, 526, .84) + arr(60, 400, 122, 462, RED, 6) + big(204, 570, 'a wound', 29) + at(catlie(), 596, 524, 1.3) + big(596, 570, 'very quiet and dull', 29))
put('expl.13.1', rect(150, 170, 500, 320, '#d9a766', 4) + rect(172, 206, 456, 262, '#8a6436', 2) + rect(130, 130, 540, 46, '#c9924f', 4) + ''.join(circ(250 + 100 * k, 153, 10, INK) for k in range(4)) + path('M190,466 Q400,410 610,466Z', '#f3e9cf') + at(myna(), 390, 446, 1.5) + big(400, 90, 'air holes in the lid', 30) + arr(400, 100, 352, 138) + big(400, 540, 'soft cloth', 30) + arr(400, 512, 400, 462))
put('expl.14.0', path('M70,400 C40,330 50,270 90,256 L190,256 C230,270 240,330 210,400Z', CLAY) + el(140, 256, 52, 14, '#e0b040') + ''.join(el(90 + 20 * k, 414 + 8 * (k % 2), 7, 5, '#e0b040') for k in range(6)) + arr(250, 340, 320, 340) + at(mouse(), 430, 400, .95) + arr(510, 340, 580, 340) + at(cat('#b98a5c'), 670, 404, 1.05) + big(140, 470, 'grain', 31) + big(420, 470, 'mouse', 31) + big(680, 470, 'cat', 31))

# ==== the Wet Cloth Test
TABLE = floor(470, '#d9a766')
def names(a='wet cloth', b='dry cloth', x=270, x2=530): return big(x, 530, a, 30) + big(x2, 530, b, 30)
put('setup.e1.0', TABLE + tum(300, 470, s=1.1) + tum(610, 470, s=1.1) + path('M291,242 C284,260 290,280 292,306', w=13, col='#6fb3dd') + g(jug(), 430, 320, 1, -35) + big(430, 110, 'warm water', 30) + big(420, 540, 'the same amount in both', 30))
put('setup.e1.1', TABLE + tum(270, 470, 'wet', 1.2) + tum(530, 470, 'dry', 1.2) + qm(400, 400, 110) + names())
put('setup.e1.2', TABLE + tum(270, 470, 'wet', 1.2) + tum(530, 470, 'dry', 1.2) + arr(400, 250, 335, 370) + arr(400, 250, 468, 370) + big(400, 232, 'rubber bands', 30) + names())
put('setup.e1.3', TABLE + at(fan(), 130, 470, 1.25) + tum(560, 470, 'wet', .95) + tum(690, 470, 'dry', .95) + ''.join(arr(250, 230 + 50 * k, 340, 230 + 50 * k, '#6fa8c8', 5) for k in range(3)) + thin(130, 520, 625, 520, INK, 4) + thin(130, 508, 130, 532, INK, 4) + thin(625, 508, 625, 532, INK, 4) + big(378, 560, '1 metre', 30) + big(560, 300, 'wet', 28) + big(690, 300, 'dry', 28))
put('setup.e1.4', TABLE + clock(190, 240, 120) + tum(460, 470, 'wet', 1.15) + tum(650, 470, 'dry', 1.15) + names(x=460, x2=650))
put('setup.e1.5', at(person('#e8743b', ((-54, -130), (118, -146)), 'bun', eyes='closed', smile=False), 250, 640, 1.5) + f'<rect x="0" y="520" width="800" height="80" fill="#d9a766"/>' + thin(0, 520, 800, 520, INK, 3) + tum(450, 540, None, .85) + tum(620, 540, None, .85) + sil([('M424,420 L446,406', 14)], SKIN) + big(560, 250, 'eyes closed,', 30) + big(560, 286, 'one finger in', 30) + qm(535, 390, 60))
put('setup.e1.6', page(170, 50, 460, 500) + ''.join(big(200, 110 + 160 * k, t, 31, a='start') + thin(200, 156 + 160 * k, 600, 156 + 160 * k, '#9fb3c8', 3) + thin(200, 196 + 160 * k, 600, 196 + 160 * k, '#9fb3c8', 3) for k, t in enumerate(('I thought:', 'I saw:', 'Why I think so:'))) + pencil(690, 420, -60))
# ==== the Vanishing Water
put('setup.e2.0', floor(480, '#d9a766') + tub(200, 480, 380, 300, 120, 120) + ruler(330, 476, 40, 6) + arr(660, 330, 586, 358, RED) + big(690, 280, 'your line', 29) + big(690, 314, 'at the top', 29) + big(110, 360, 'water', 29) + arr(150, 364, 222, 400) + big(390, 540, '20 millimetres deep', 31) + rect(-10, -10, 1, 1, CREAM, 0))
ROOM = f'<rect width="400" height="600" fill="#a9a3bd"/><rect x="400" width="400" height="600" fill="#fff3c4"/>' + f'<rect x="0" y="460" width="800" height="140" fill="#d9a766"/>' + thin(0, 460, 800, 460, INK, 3) + thin(400, 0, 400, 460, INK, 4)
put('setup.e2.1', ROOM + rect(600, 60, 150, 170, '#cfe9f7', 4) + sun(675, 140, 32) + '<polygon points="600,230 750,230 700,456 430,456" fill="#ffe27a" opacity=".7"/>' + tub(90, 480, 220, 170, 76, 76) + tub(480, 480, 220, 170, 76, 76) + big(200, 540, 'in the shade', 30) + big(590, 540, 'in the sunlight', 30))
put('setup.e2.2', floor(480, '#d9a766') + at(person('#e8743b', ((-30, -120), (-34, -116)), face='side'), 220, 590, 1.35) + tub(440, 480, 260, 200, 84, False) + thin(443, 396, 697, 396, RED, 6) + f'<rect x="446" y="399" width="248" height="78" fill="{WATER}"/>' + big(650, 166, 'your line', 29) + arr(650, 180, 590, 386, RED) + big(570, 540, 'only look', 30), WALL)
put('setup.e2.3', floor(430, '#d9a766') + path('M60,130 L64,430 L376,430 L380,130', w=5) + thin(63, 310, 377, 310, RED, 6) + f'<rect x="66" y="310" width="308" height="117" fill="{WATER}" opacity=".25"/>' + ruler(190, 427, 40, 6) + finger(216, 166, 0, .8) + big(220, 500, 'How deep is it now?', 29) + page(440, 130, 330, 240) + big(500, 210, '20 −', 36) + rect(556, 166, 80, 62, '#fff', 6) + big(662, 210, '=', 36) + rect(684, 166, 70, 62, '#fff', 6) + big(596, 262, 'deep now', 24) + big(716, 262, 'gone', 24) + big(604, 330, 'in millimetres', 25))
put('setup.e2.4', page(60, 70, 460, 300) + ''.join(thin(60, 70 + 100 * k, 520, 70 + 100 * k, INK, 3) for k in (1, 2)) + thin(250, 70, 250, 370, INK, 3) + big(384, 132, 'water gone', 29) + big(155, 232, 'shade', 29) + big(155, 332, 'sun', 29) + floor(480) + at(sparrow(), 660, 480, 1.35, True) + qm(680, 270, 100))
# ==== the card game
def backs(x, y, n=4): return ''.join(rect(x + 7 * k, y - 7 * k, 150, 200, '#3f8fd2', 10) for k in range(n)) + qm(x + 75 + 7 * (n - 1), y + 124 - 7 * (n - 1), 80).replace('#c0392b', '#fff')
put('setup.g1.0', backs(120, 220) + page(380, 140, 120, 330) + ''.join(thin(380, 140 + 66 * k, 500, 140 + 66 * k, INK, 3) for k in range(1, 5)) + ''.join(big(440, 181 + 66 * k, t, 24) for k, t in enumerate(FIVE)) + g(circ(-30, 90, 28, 'none') + circ(30, 90, 28, 'none') + poly([(-20, 66), (22, -90), (34, -84), (-8, 74)], STEEL) + poly([(20, 66), (-22, -90), (-34, -84), (8, 74)], STEEL), 650, 300, 1.1) + big(206, 480, '24 cards', 29))
put('setup.g1.1', ''.join(box(20 + 155 * k, 220, 142, 130, t, f, 28) for k, (t, f) in enumerate(zip(FIVE, ('#ffd9a0', '#bfe3f5', '#f5c4b0', '#cfe8b5', '#e3d0f0')))))
put('setup.g1.2', floor(470, '#d9a766') + at(person('#e8743b', ((-40, -110), (70, -170)), 'plait', face='side'), 170, 640, 1.35) + flip(person('#3fa77a', ((-40, -110), (50, -232)), face='side', smile=False), 640, 640, 1.35) + rect(240, 370, 74, 100, '#fff', 6) + ''.join(thin(252, 394 + 16 * k, 302, 394 + 16 * k, '#8b8b93', 3) for k in range(4)) + backs(325, 392, 2) + qm(570, 170, 70), '#eaf3e0')
put('setup.g1.3', page(170, 80, 460, 420) + big(400, 140, 'Name: ________', 30) + ''.join(rect(200 + 102 * (k % 4), 180 + 84 * (k // 4), 92, 70, '#fff', 6) + big(246 + 102 * (k % 4), 206 + 84 * (k // 4), str(k + 1), 23, '#8b8b93') for k in range(12)) + big(400, 472, 'Total: ____', 30) + pencil(700, 400, -60))
# ==== activities
put('setup.a1.0', at(dog(), 150, 270, .78) + at(cat(), 420, 270, 1.05) + at(hen(), 650, 270, 1.3) + at(cow(), 230, 530, .95) + at(crow(), 620, 520, 1.6) + thin(20, 272, 780, 272, INK, 3) + thin(20, 532, 780, 532, INK, 3))
put('setup.a1.1', page(40, 30, 720, 540) + at(dog(), 390, 390, .9) + ''.join(el(x, y, 84, 54, '#fff') + big(x, y + 84, t, 27) for (x, y), t in zip(((150, 110), (400, 100), (650, 110), (150, 440), (650, 440)), FIVE)))
put('setup.a1.2', page(90, 50, 620, 500) + thin(400, 50, 400, 550, INK, 3) + thin(90, 130, 710, 130, INK, 3) + big(245, 104, 'My animal', 32) + big(555, 104, 'Me', 32) + ''.join(thin(120, 205 + 78 * k, 370, 205 + 78 * k, '#9fb3c8', 3) + thin(430, 205 + 78 * k, 620, 205 + 78 * k, '#9fb3c8', 3) + rect(640, 170 + 78 * k, 44, 40, '#fff', 4) for k in range(5)))
put('setup.a1.3', ''.join(box(30 + 255 * k, 90, 230, 130, t, f, 32) for k, (t, f) in enumerate(zip(FIVE[:3], ('#ffd9a0', '#bfe3f5', '#f5c4b0')))) + ''.join(box(60 + 450 * k, 300, 230, 130, t, f, 32) for k, (t, f) in enumerate(zip(FIVE[3:], ('#cfe8b5', '#e3d0f0')))) + qm(400, 430, 170))
FOURS = sil([('M-60,-70 L-70,-8 L-110,-8', 24), ('M60,-90 L66,-8', 18), ], SKIN) + sil([('M-60,-84 L-64,-20', 28)], '#3b4a6b') + sil(['M-84,-104 C-60,-124 50,-130 78,-116 L74,-70 L-80,-66Z'], '#e8743b') + circ(108, -130, 42, SKIN) + path('M74,-120 C62,-180 130,-196 148,-150 C124,-160 96,-156 74,-120Z', '#2b2230', 4) + dot(128, -130, 5) + path('M122,-110 Q132,-104 142,-112', w=4)
put('setup.a2.0', floor(500, '#e6d2b0') + at(FOURS, 230, 530, 1.35) + qm(210, 290, 90) + flip(person('#3fa77a', ((-40, -110), (52, -226)), 'plait', face='side'), 620, 560, 1.35), '#eaf3e0')
put('setup.a2.1', at(person('#3fa77a', ((-30, -318), (30, -318)), 'short'), 400, 590, 1.75) + big(150, 90, 'hands as ears', 30) + arr(250, 84, 328, 62), '#eaf3e0')
CUSH = path('M-90,-10 Q-110,-60 -90,-110 Q0,-130 90,-110 Q110,-60 90,-10 Q0,6 -90,-10Z', PINK) + path('M-70,-30 Q0,-16 70,-30 M-70,-92 Q0,-106 70,-92', w=3)
put('setup.a2.2', floor(510, '#e6d2b0') + at(person('#e8743b', ((-36, -110), (70, -84)), face='side'), 250, 540, 1.45) + at(CUSH, 560, 550, 1.1) + big(560, 340, 'the cushion is', 29) + big(560, 374, 'the dog', 29), '#eaf3e0')
put('setup.a2.3', page(60, 50, 680, 480) + rect(90, 90, 300, 300, '#fff') + rect(412, 90, 300, 300, '#fff') + big(240, 430, 'friendly', 31) + big(562, 430, 'keep away', 31) + thin(100, 490, 380, 490, '#9fb3c8', 3) + thin(422, 490, 702, 490, '#9fb3c8', 3) + pencil(560, 300, -35))
PILES = ['Harms a dog', 'Right for a cat', 'Right for a cow', 'Right for a hen', 'Not for any of them']
def sheets(y, h=150):
    o = ''
    for k, t in enumerate(PILES):
        w = t.split(' '); a, b = (' '.join(w[:2]), ' '.join(w[2:])); x = 10 + 157 * k
        o += page(x, y, 148, h) + big(x + 74, y + 36, a, 24) + big(x + 74, y + 66, b, 24)
    return o
put('setup.a3.0', ''.join(rect(40 + 122 * (k % 6), 70 + 92 * (k // 6), 104, 66, '#ffe9a8', 4) for k in range(12)) + big(400, 300, '12 slips', 30) + sheets(360, 200))
put('setup.a3.1', sheets(360, 200) + sil([('M560,-10 L470,110', 46), ('M470,110 L440,150', 22), ('M484,120 L470,160', 20)], SKIN) + rect(350, 140, 150, 90, '#ffe9a8', 4) + qm(425, 212, 70) + arr(425, 250, 425, 340))
put('setup.a3.2', sheets(200, 300) + ''.join(rect(28 + 157 * k + 8 * j, 300 + 52 * j, 104, 42, '#ffe9a8', 4) for k in range(5) for j in range(3)) + sil([('M640,420 L720,540', 20)], '#8a6436') + f'<circle cx="590" cy="350" r="86" fill="#dff1f6" opacity=".55"/>' + f'<circle cx="590" cy="350" r="86" fill="none" stroke="{INK}" stroke-width="12"/>' + big(400, 130, 'Which one surprised you?', 32))
put('setup.a4.0', four(STEPS, ['wash', 'tell', 'doctor', 'injections']))
put('setup.a4.1', at(person('#e8743b', ((-8, -150), (10, -146)), eyes='closed'), 400, 580, 1.75) + ''.join(path(f'M{400 + s * 60},300 q{s * 16},16 0,36', w=5) for s in (-1, 1)) + big(620, 130, 'What comes', 30) + big(620, 166, 'first?', 30), '#e3f0f6')
put('setup.a4.2', page(40, 90, 480, 420) + ''.join(rect(62 + 226 * (k % 2), 112 + 198 * (k // 2), 208, 178, '#fff', 6) + num(94 + 226 * (k % 2), 144 + 198 * (k // 2), str(k + 1)) for k in range(4)) + clock(660, 260, 100))
put('setup.a4.3', page(140, 60, 520, 480) + ''.join(big(180, 140 + 150 * k, t, 32, a='start') + thin(180, 196 + 150 * k, 620, 196 + 150 * k, '#9fb3c8', 3) for k, t in enumerate(('At home:', 'Outside:', 'Doctor:'))) + pencil(700, 470, -60))
put('setup.a5.0', floor(450) + at(dog('#b98a5c', 'mid', 'flat'), 170, 480, 1) + at(pigeon(), 660, 480, 1.7, True) + bowl(430, 500, 0, .8) + qm(430, 300, 130), '#eaf3e0')
put('setup.a5.1', at(person('#e8743b', face='side'), 190, 560, 1.25) + flip(person(face='side', **GROWN), 610, 560, 1.5) + arr(320, 150, 480, 150, '#2f9e4f') + arr(480, 210, 320, 210, RED) + big(400, 110, 'change sides', 30))
put('setup.a5.2', page(110, 50, 580, 500) + thin(400, 50, 400, 340, INK, 3) + thin(110, 120, 690, 120, INK, 3) + big(255, 98, 'For', 32) + big(545, 98, 'Against', 32) + ''.join(thin(140 + 290 * c, 180 + 56 * k, 370 + 290 * c, 180 + 56 * k, '#9fb3c8', 3) for c in (0, 1) for k in range(3)) + rect(140, 350, 520, 170, '#fff8d8') + big(400, 400, 'Both would say yes to:', 30) + thin(170, 470, 630, 470, '#9fb3c8', 3))
put('setup.a5.3', f'<rect y="420" width="800" height="180" fill="#a9a59c"/>' + thin(0, 420, 800, 420, INK, 3) + ''.join(rect(20 + 265 * k, 190 + 30 * (k % 2), 210, 230 - 30 * (k % 2), f, 2) + rect(50 + 265 * k, 240, 50, 60, '#cfe9f7', 2) + rect(140 + 265 * k, 240, 50, 60, '#cfe9f7', 2) + rect(95 + 265 * k, 340, 56, 80, '#7a4a22', 2) for k, f in enumerate(('#f0c08a', '#cfe0b0', '#f2b8a8'))) + ''.join(rect(60 + 150 * k, 506, 80, 12, '#fff', 2) for k in range(5)) + qm(400, 160, 130), '#dcebf3')
put('setup.a6.0', '<rect width="800" height="330" fill="#c9d6de"/>' + rect(0, 60, 800, 22, '#8a6436', 2) + rect(-10, 250, 820, 360, '#e0a87c', 2) + dish(400, 250, 1, False, False) + at(cat('#4a4650'), 660, 590, .75) + arr(250, 560, 250, 290) + big(250, 590, 'high up', 30) + big(140, 130, 'shade', 32) + big(560, 590, 'cat', 28))
put('setup.a6.1', dish(330, 440, 2.3) + sil([('M700,330 L700,240', 30), ('M738,330 L738,232', 30), 'M680,330 L760,330 L758,420 L684,420Z', ('M720,410 L720,520', 52)], SKIN) + big(330, 530, 'flat stone, and water', 30) + big(716, 190, 'two fingers', 26))
put('setup.a6.2', floor(470, '#e0a87c') + dish(560, 480, 1.1) + rect(140, 180, 250, 190, '#fff') + rect(256, 370, 18, 110, '#8a6436', 2) + big(265, 232, 'Wash me', 31) + big(265, 274, 'and fill me', 31) + big(265, 316, 'every day', 31), '#dcebf3')
SIT = sil([('M-10,-26 L70,-40 L100,-8', 27)], '#3b4a6b') + el(112, -6, 20, 10, '#7a4a22') + sil(['M-40,-140 C-30,-150 26,-150 32,-140 L34,-16 L-44,-16Z'], '#e8743b') + sil([('M20,-120 Q40,-70 66,-60', 17)], SKIN) + g(person(face='side', hands=((0, 0), (0, 0))).split('<circle class="o" cx="0" cy="-262"')[1].join(['<circle class="o" cx="0" cy="-262"', '']), 0, 76)
put('setup.a6.3', floor(500, '#e6d2b0') + at(SIT, 170, 540, 1.3) + rect(560, 330, 250, 280, '#e0a87c', 2) + dish(680, 330, .7) + dashed([(300, 330), (570, 300)]) + big(430, 280, 'sit far away', 29) + big(430, 380, 'keep still', 29), '#dcebf3')
CARD = page(130, 60, 540, 480, '#fff8d8')
put('setup.a7.0', CARD + ''.join(rect(150 + 320 * (k % 2), 80 + 290 * (k // 2), 180, 150, '#fff', 6) + num(178 + 320 * (k % 2), 108 + 290 * (k // 2), str(k + 1)) for k in range(4)) + thin(200, 300, 600, 300, '#9fb3c8', 3) + pencil(560, 180, -40))
put('setup.a7.1', CARD + ''.join(rect(150 + 320 * (k % 2), 80 + 290 * (k // 2), 180, 150, '#fff', 6) for k in range(4)) + big(160, 282, 'Vet:', 30, a='start') + thin(226, 286, 520, 286, '#9fb3c8', 3) + big(160, 338, 'Phone:', 30, a='start') + thin(266, 342, 520, 342, '#9fb3c8', 3) + rect(690, 220, 90, 170, '#3b4a6b', 14) + rect(700, 240, 70, 120, '#cfe9f7', 4) + dot(735, 376, 7, '#fff'))
put('setup.a7.2', floor(440, GRASS) + at(myna(), 560, 500, 1.3) + at(person('#e8743b', ((-54, -120), (54, -120)), 'plait', face='side', smile=False), 170, 560, 1.35) + qm(560, 300, 120), '#dcebf3')
put('setup.a7.3', rect(200, 30, 400, 560, '#dfe9ee', 18) + thin(200, 210, 600, 210, INK, 4) + rect(560, 110, 14, 70, '#8b95a8', 4) + rect(560, 250, 14, 110, '#8b95a8', 4) + page(260, 260, 240, 210, '#fff8d8') + ''.join(rect(272 + 128 * (k % 2), 274 + 110 * (k // 2), 88, 70, '#fff', 4) for k in range(4)) + circ(380, 264, 15, RED) + thin(300, 364, 460, 364, '#9fb3c8', 3), WALL)
# ==== projects
put('setup.p1.0', dishcut(400, 430, 600, 130, True, 90) + thin(136, 320, 190, 320, RED, 8) + thin(610, 320, 664, 320, RED, 8) + arr(160, 250, 166, 306, RED) + big(190, 230, 'your line, inside', 29) + ruler(520, 410, 24, 4.5, 50) + big(400, 500, 'a dish cut open, so that you can see inside', 28) + big(560, 220, 'ruler', 28) + arr(556, 232, 548, 268))
COLS = ['Day', 'Time', 'Who came', 'How many', 'Water left']; CX = [30, 110, 220, 400, 580, 770]
put('setup.p1.1', rect(30, 50, 740, 500, '#fff', 4) + ''.join(big((CX[k] + CX[k + 1]) / 2, 94, t, 28) for k, t in enumerate(COLS)) + ''.join(thin(x, 50, x, 550, INK, 3) for x in CX[1:5]) + ''.join(thin(30, 116 + 62 * k, 770, 116 + 62 * k, INK, 3) + big(70, 157 + 62 * k, str(k + 1), 28) for k in range(7)))
put('setup.p1.2', four([ruler(74, 390, 24, 7), dish(301, 380, .7, True, False) + g(rect(-14, -110, 28, 90, '#4f8fd0', 6) + rect(-34, -24, 68, 26, '#fff', 3) + path('M-24,2 L-26,22 M-8,2 L-8,24 M8,2 L8,24 M24,2 L26,22', w=5), 320, 330, 1, 25), dish(498, 400, .7, False, False) + g(jug(), 555, 290, .5, -35) + path('M484,251 L480,368', w=9, col='#6fb3dd'), path('M620,290 Q695,220 770,290 Q695,360 620,290Z', '#fff') + circ(695, 290, 30, '#8a5a34') + dot(695, 290, 14)], ['measure', 'wash', 'fill', 'watch']))
put('setup.p1.3', page(160, 50, 480, 500) + rect(200, 90, 400, 320, '#fff') + big(400, 260, 'my visitor', 30, '#8b8b93') + big(210, 470, 'Name:', 30, a='start') + thin(310, 474, 600, 474, '#9fb3c8', 3) + pencil(690, 330, -50))
put('setup.p2.0', page(110, 40, 580, 520) + big(140, 98, 'What has to be done every day?', 30, a='start') + ''.join(big(140, 176 + 84 * k, t, 30, a='start') + thin(290, 180 + 84 * k, 660, 180 + 84 * k, '#9fb3c8', 3) for k, t in enumerate(FIVE)))
put('setup.p2.1', floor(520) + at(person('#e8743b', ((-20, -140), (34, -146)), 'plait', face='side', extra=rect(8, -184, 54, 66, '#fff', 4)), 150, 560, 1.25) + flip(person(hands=((-46, -110), (60, -130)), face='side', **GROWN), 400, 560, 1.5) + at(dog('#d9a766'), 620, 570, .85) + rect(20, 40, 340, 90, '#fff', 30) + big(190, 80, 'How many minutes', 28) + big(190, 112, 'does the walk take?', 28) + poly([(120, 127), (160, 128), (150, 168)], '#fff'), '#eaf3e0')
put('setup.p2.2', rect(20, 80, 760, 420, '#fff', 4) + ''.join(thin(150 + 90 * k, 80, 150 + 90 * k, 500, INK, 3) + big(195 + 90 * k, 124, t, 28) for k, t in enumerate(('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'))) + ''.join(thin(20, 145 + 71 * k, 780, 145 + 71 * k, INK, 3) + big(85, 190 + 71 * k, t, 26) for k, t in enumerate(FIVE)) + big(400, 556, 'Minutes for one day: ____', 30))
put('setup.p2.3', floor(520) + rect(140, 130, 520, 400, '#f0c08a', 2) + poly([(100, 130), (400, 20), (700, 130)], '#c0563a') + rect(190, 210, 210, 170, '#cfe9f7', 4) + g(head('#c98f52', 'flat'), 285, 340, 1.3) + sil([('M262,375 L276,350', 50)], '#c98f52') + g(head('#c98f52', 'flat'), 285, 330, 1.3) + f'<rect x="186" y="380" width="220" height="40" fill="#f0c08a"/>' + rect(190, 210, 210, 170, 'none', 4) + rect(480, 270, 120, 260, '#7a4a22', 2) + rect(560, 390, 30, 36, '#ffd84a', 4) + path('M566,390 C566,366 584,366 584,390', w=5) + big(620, 590, 'locked', 28), '#dcebf3')
put('setup.p2.4', box(50, 200, 210, 200, 'Yes', '#cfe8b5', 44) + box(295, 200, 210, 200, 'No', '#f5c4b0', 44) + box(540, 200, 210, 200, 'Not yet', '#ffe9a8', 44))
# ==== challenges
def tray(x, y, w=460): return rect(x - w / 2, y, w, 22, '#8b95a8', 8)
put('setup.ch1.0', floor(480, '#e6d2b0') + tray(380, 480) + bowl(360, 480, .7, 1.7) + finger(500, 352, 75, 1) + big(360, 300, 'a light bowl of water', 29) + big(660, 440, 'push gently', 29))
put('setup.ch1.1', poly([(50, 130), (300, 130), (270, 230), (80, 230)], '#7fb8d8') + big(175, 276, 'wide tub', 29) + brick(480, 160) + big(545, 276, 'brick', 29) + stones(110, 440) + stones(200, 446) + big(160, 500, 'stones', 29) + g(path('M-110,-40 L-80,0 L80,0 L110,-40Z', CLAY), 400, 440) + big(400, 500, 'saucer', 29) + cloth(660, 410) + big(660, 500, 'cloth', 29))
put('setup.ch1.2', tap(360, 110, 240) + bowl(370, 470, .5, 1.6) + g(rect(-14, -150, 28, 110, '#4f8fd0', 6) + rect(-40, -44, 80, 30, '#fff', 3) + path('M-30,-14 L-32,10 M-10,-14 L-10,12 M10,-14 L10,12 M30,-14 L32,10', w=5), 640, 440, 1.1, 20) + big(640, 520, 'brush', 29), '#e3f0f6')
put('setup.ch1.3', floor(480, '#d9a766') + path('M330,480 C330,340 400,300 510,300 C620,300 690,340 690,480Z', '#e3d0f0') + path('M400,478 Q410,400 430,360 M600,478 Q600,400 580,350', w=3) + at(person('#e8743b', ((-54, -120), (88, -180)), 'plait'), 180, 640, 1.45) + big(510, 540, 'your bowl is under here', 29) + qm(510, 420, 80), '#eaf3e0')
put('setup.ch2.0', floor(470, '#e6d2b0') + catbox(260, 480, s=1.15) + flip(fan(), 680, 480, 1.1) + ''.join(arr(580, 250 + 60 * k, 496, 250 + 60 * k, '#6fa8c8', 5) for k in range(3)) + arr(240, 180, 276, 292) + big(200, 170, 'paper strip', 28) + big(240, 540, 'paper towel', 28) + arr(226, 512, 226, 462) + big(470, 190, 'doorway', 28) + arr(470, 204, 462, 340))
put('setup.ch2.1', floor(470, '#e6d2b0') + catbox(260, 480, s=1.15) + ''.join(dot(x, y, 6, '#4fa8e0') for x, y in ((590, 262), (560, 244), (560, 284), (528, 228), (528, 266), (528, 306), (494, 210), (494, 254), (494, 296), (494, 336))) + spray(660, 380).replace('NaN', '') + sil([('M800,420 L716,386', 46), ('M716,370 L636,356', 18), ('M716,390 L640,384', 18)], SKIN) + big(600, 180, '20 sprays', 30) + big(260, 540, 'plain box', 28))
put('setup.ch2.2', catbox(170, 320, False, s=.85) + tape(430, 130) + big(440, 220, 'tape', 28) + bag(650, 130) + big(650, 220, 'plastic sheet', 28) + news(430, 350) + big(430, 440, 'newspaper', 28) + cloth(650, 350) + big(650, 440, 'cloth', 28) + rect(330, 490, 130, 14, '#fff', 2) + big(395, 546, 'dry paper towel', 28) + big(170, 370, 'box', 28))
put('setup.ch2.3', floor(480, '#e6d2b0') + catbox(250, 490, False, s=1.15) + at(cat('#d9a766'), 620, 520, 1.25) + qm(620, 220, 100), '#eaf3e0')
# ==== flashcards
put('term.1', floor(440) + at(dog(mouth='flat'), 270, 470, 1.25) + bowl(620, 500, 0, 1.1) + big(620, 556, 'empty', 30), '#fdeec6')
put('term.2', at(cow(), 210, 400, .95) + ''.join(path(f'M{270 + 13 * k},470 q{-10 + 5 * (k % 5)},-22 {-16 + 7 * (k % 6)},-44', w=6, col='#d9b040') for k in range(12)) + big(210, 540, 'cow: grass and hay', 29) + at(cat(), 570, 400, 1.35) + path('M560,452 Q610,410 664,446 L696,422 L696,480 L664,456 Q610,494 560,452Z', '#8fb8cf') + dot(584, 446, 5) + big(600, 540, 'cat: meat or fish', 29))
put('term.4', floor(400) + at(hen(), 330, 430, 2) + ''.join(el(520 + 34 * (k % 6), 440 + 26 * (k // 6), 10, 8, '#8d887d') for k in range(14)) + big(610, 556, 'tiny stones: grit', 30), '#eaf3e0')
put('term.5', thin(80, 200, 720, 200, INK, 6) + path('M220,202 Q400,214 580,202 L586,480 Q400,500 214,480Z', '#7fb0dc') + path('M290,220 L286,470 M370,224 L368,478 M450,224 L452,478 M520,220 L524,470', w=3) + ''.join(rect(x, 184, 16, 44, '#d9a766', 3) for x in (250, 530)) + ''.join(up(x, 180, '#2f86c8', 90) for x in (310, 400, 490)) + big(400, 556, 'water goes into the air', 31))
put('term.6', floor(360) + sun(120, 100, 44) + el(400, 470, 290, 74, '#cbab72', 0, 'stroke-dasharray="10 12"') + el(400, 474, 170, 42, WATER) + ''.join(up(x, 440, '#2f86c8', 110) for x in (310, 400, 490)) + big(400, 586, 'dotted line: the puddle before', 28))
put('term.8', floor(430) + '<ellipse cx="380" cy="480" rx="330" ry="64" fill="#b79a66"/>' + g(doglie(), 370, 500, 1.6), '#fdeec6')
put('term.11', floor(380) + '<ellipse cx="400" cy="490" rx="230" ry="60" fill="#b08a50"/>' + g(f'<svg x="-130" y="-170" width="260" height="140" viewBox="-130 -170 260 140">{hen()}</svg>', 400, 560, 2) + '<ellipse cx="400" cy="530" rx="170" ry="26" fill="#b08a50"/>' + ''.join(circ(x, y, r, '#cbab72') for x, y, r in ((180, 330, 13), (230, 270, 9), (160, 400, 9), (640, 380, 12), (600, 440, 9), (670, 310, 8), (280, 210, 11), (210, 440, 12), (620, 260, 10), (560, 200, 7))), '#eaf3e0')
put('term.12', rect(40, 430, 720, 22, '#8a6436', 10) + at(parrot(), 230, 428, 1.35) + at(parrot(), 455, 428, 1.35) + at(parrot(), 680, 428, 1.35), '#dcebf3')
put('term.13', ''.join(rect(20 + 130 * k, 430 - 40 * (k % 3), 110, 260, ('#a8703c', '#8f5f3c', '#b98050')[k % 3], 2) + rect(44 + 130 * k, 460 - 40 * (k % 3), 24, 30, '#ffe27a', 2) + rect(84 + 130 * k, 460 - 40 * (k % 3), 24, 30, '#ffe27a', 2) for k in range(6)) + ''.join(at(fly(), x, y, .8) for x, y in ((180, 130), (390, 90), (610, 140), (270, 250), (490, 240), (700, 270))), '#f8b878')
put('term.14', floor(430) + ''.join(at(hen(c, w), 115 + 190 * k, 440, .76) + num(120 + 190 * k, 500, str(k + 1)) for k, (c, w) in enumerate((('#b8602e', '#8f4520'), ('#e8d8b0', '#c9b080'), ('#8d8d96', '#6b6b75'), ('#7a4a30', '#5a3320')))) + ''.join(arr(160 + 190 * k, 250, 280 + 190 * k, 250) for k in range(3)) + big(400, 200, 'each arrow means: can peck', 30), '#eaf3e0')
put('term.20', floor(430, GRASS) + house(660, 430, 1.5) + at(cow(), 250, 470, 1.05) + at(hen(), 560, 540, 1), '#dcebf3')
put('term.21', floor(430, GRASS) + at(cow(), 300, 480, 1.25) + at(calf(), 610, 530, 1.15), '#dcebf3')
put('term.24', cage(220, 90, 360, 420) + at(parrot(), 400, 408, 1.5) + bars(220, 90, 360, 420))
put('term.25', '<rect width="800" height="600" fill="#f0c08a"/>' + rect(120, 50, 560, 400, '#cfe9f7', 4) + rect(70, 450, 660, 40, '#b9a08a', 4) + at(crow(), 300, 448, 1.9) + dish(560, 450, .85))
put('term.26', '<rect width="800" height="600" fill="#f0c08a"/>' + poly([(210, 190), (400, 90), (590, 190)], '#8a5a34') + rect(250, 190, 300, 320, '#b98050', 4) + circ(400, 300, 46, '#3a2a1e') + rect(385, 380, 110, 12, '#7a4a22', 4) + at(sparrow(), 440, 380, 1.1, True))
put('term.30', floor(430, GRASS) + at(hen('#8a5a34', '#5d3a1e'), 170, 460, 1.3) + at(hen('#f4ead8', '#dcc8a0'), 620, 460, 1.3) + arr(330, 330, 480, 330) + big(200, 520, 'red junglefowl,', 29) + big(200, 554, 'a wild hen', 29) + big(600, 520, 'village hen', 29) + big(400, 210, 'over thousands', 29) + big(400, 246, 'of years', 29), '#dcebf3')
put('term.32', drop(170, 300, 2.6) + big(150, 440, 'a drop of spit', 28) + dashed([(215, 290), (335, 150)]) + dashed([(215, 320), (335, 460)]) + circ(500, 300, 200, '#e3f4fb') + ''.join(g(path('M-36,-18 L10,-18 A18,18 0 0 1 10,18 L-36,18Z', '#a86fc0', 4) + ''.join(thin(-28 + 16 * k, s * 20, -28 + 16 * k, s * 30, INK, 3) for k in range(3) for s in (-1, 1)), x, y, 1.1, r) for x, y, r in ((440, 200, 20), (580, 240, 110), (480, 330, -30), (600, 380, 60), (420, 420, 150))) + big(500, 560, 'rabies germs, drawn very, very big', 28))
put('term.34', circ(400, 300, 230, '#fff') + circ(400, 300, 190, '#f5f0e2') + path('M230,270 C240,170 380,140 400,200 C420,290 330,350 270,340 C240,330 228,300 230,270Z', '#fffdf6') + ''.join(el(270 + 24 * (k % 5) + 8 * (k // 5), 220 + 26 * (k // 5), 9, 4, '#fff', 35 * k) for k in range(20)) + circ(480, 220, 72, '#8b95a8') + circ(480, 220, 58, '#f2b83a') + path('M300,400 C330,350 480,340 530,380 C530,440 430,470 380,466 C330,460 300,440 300,400Z', '#7fb050') + ''.join(circ(340 + 34 * (k % 5), 400 + 26 * (k // 5), 10, ('#e8743b', '#4f8a3c')[k % 2]) for k in range(10)) + big(80, 200, 'rice', 29) + thin(112, 206, 250, 260, INK, 3) + big(716, 150, 'dal', 29) + thin(690, 150, 520, 200, INK, 3) + big(690, 560, 'vegetables', 29) + thin(650, 530, 510, 420, INK, 3))
put('story.3', '<rect width="800" height="600" fill="#efd9b4"/>' + rect(-10, 430, 820, 180, '#d98f63', 2) + path('M560,440 C540,300 560,160 640,90 C720,60 800,90 820,140 L820,440Z', '#5fa04a') + ''.join(el(600 + 60 * (k % 4), 160 + 66 * (k // 4), 34, 18, '#7fbf5c', 35 * k) for k in range(15)) + ''.join(g(''.join(el(0, -26, 17, 26, RED).join([f'<g transform="rotate({72 * j})">', '</g>']) for j in range(5)) + path('M0,0 L22,-34', w=6, col='#f2c230') + dot(0, 0, 7, '#8a1f2a'), x, y) for x, y in ((640, 160), (740, 260), (610, 340))) + sil(['M566,420 L500,440 L504,420 L560,396Z'], '#6b4a36') + g(path('M-150,-44 C-140,0 -90,0 -60,0 L60,0 C90,0 140,0 150,-44Z', STEEL) + el(0, -44, 150, 30, STEEL) + el(0, -42, 128, 22, WATER), 270, 480))
# ==== what you need
CR = ''.join(rect(-50, -44 + 24 * k, 90, 18, c, 3) + poly([(40, -44 + 24 * k), (58, -35 + 24 * k), (40, -26 + 24 * k)], c) for k, c in enumerate((RED, '#ffc93c', '#4f8fd0', '#5fa04a')))
PAPER = page(-50, -64, 100, 130) + ''.join(thin(-34, -36 + 24 * k, 34, -36 + 24 * k, '#9fb3c8', 3) for k in range(3))
BAND = '<ellipse cx="0" cy="0" rx="46" ry="24" fill="none" stroke="#1f2440" stroke-width="13"/><ellipse cx="0" cy="0" rx="46" ry="24" fill="none" stroke="#e0455a" stroke-width="6"/>'
JUG, TUM = g(jug(), 0, 64, .9), tum(0, 70, None, .85)
put('flow.e1', things([('tumbler', TUM), ('tumbler', TUM), ('cotton cloth', cloth(0, 0)), ('cotton cloth', cloth(0, 0)), ('rubber band', BAND), ('rubber band', BAND), ('warm water', JUG), ('fan', g(fan(), 0, 68, .62)), ('clock', clock(0, 0, 58, 0, False)), ('thermometer', rect(-9, -70, 18, 110, '#fff', 9) + rect(-4, -10, 8, 50, RED, 2) + circ(0, 48, 18, RED))]))
put('flow.a3', things([('12 slips', ''.join(rect(-96 + 50 * (k % 4), -60 + 42 * (k // 4), 42, 34, '#ffe9a8', 3) for k in range(12))), ('pencil', pencil(0, 0, -25)), ('5 sheets of paper', ''.join(page(-90 + 24 * k, -60 + 8 * k, 80, 100) for k in range(5)))]))
put('flow.a4', things([('clock', clock(0, 0, 66, 0, False)), ('paper and pencil', PAPER + pencil(60, 30, -40)), ('soap', soap(0, 0))]))
put('flow.a5', things([('paper', PAPER), ('pencil', pencil(0, 0, -25))]))
put('flow.ch1', things([('wide bowl', bowl(0, 44, 0, 1)), ('saucer', path('M-90,-10 L-66,30 L66,30 L90,-10Z', CLAY)), ('brick', brick(-65, -20)), ('flat stones', stones(0, 30)), ('old cloth', cloth(0, 0)), ('rubber band', BAND), ('jug of water', JUG), ('tray', rect(-90, -30, 180, 70, '#8b95a8', 10) + rect(-74, -18, 148, 46, STEEL, 6))]))
put('flow.ch2', things([('cardboard box', poly([(-70, -20), (0, -50), (70, -20), (0, 12)], '#e0b47a') + poly([(-70, -20), (0, 12), (0, 76), (-70, 42)], '#d9a766') + poly([(70, -20), (0, 12), (0, 76), (70, 42)], '#b98050')), ('old cloth', cloth(0, 0)), ('tape', tape(0, 0)), ('plastic sheet', bag(0, 0)), ('spray bottle', g(spray(0, 50), 0, 0, .9)), ('fan', g(fan(), 0, 68, .62)), ('paper strip', rect(-70, -8, 140, 20, '#fff', 2)), ('paper towel', rect(-50, -44, 100, 88, '#fff', 4) + path('M-30,-20 h60 M-30,0 h60 M-30,20 h60', w=3, col='#c9d6de'))]))

os.makedirs(OUT, exist_ok=True)
for k, s in out.items(): open(os.path.join(OUT, k + '.svg'), 'w').write(s)
print(len(out), 'drawings')
