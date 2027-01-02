"""Pictures for Clothes L1. python3 app/build/drawings_py/rw_clothes_l1.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g
from l45_h4 import rect, path, dashed, thin, barrow, sun, drop
from l5_two_strands import big, TEAL

D = {}
RED, BLUE, GREEN, YEL, ORG, PINK, SKY, STEEL, CREAM = '#dd4b39', '#4a8fd0', '#6aa84f', '#f6c744', '#f0913a', '#f2a3b7', '#cfe6f3', '#c9ced8', '#fff6e0'
SK, SK2, HAIR, WOOL, ICE, GOLD, TABLE, WHITE = '#b5763f', '#8f5a2f', '#2a1c2b', '#c8455f', '#bfe3f5', '#e0a92e', '#f3c069', '#ffffff'
def put(k, b, bg=CREAM): D[k] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + b)
def title(s, size=32): return big(400, 52, s, size)
def heat(x1, y1, x2, y2, w=12):
    if w > 6: return barrow(x1, y1, x2, y2, RED, w)
    a = math.atan2(y2 - y1, x2 - x1); q = [(x2, y2)] + [(x2 - 20 * math.cos(a + d), y2 - 20 * math.sin(a + d)) for d in (.5, -.5)]
    return thin(x1, y1, x2 - 12 * math.cos(a), y2 - 12 * math.sin(a), RED, w) + f'<polygon points="{" ".join(f"{u:.0f},{v:.0f}" for u, v in q)}" fill="{RED}"/>'
def tb(pts, w, f):
    p = ' '.join(f'{x},{y}' for x, y in pts); a = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'<polyline points="{p}" {a} stroke="{INK}" stroke-width="{w + 7}"/><polyline points="{p}" {a} stroke="{f}" stroke-width="{w}"/>'
def table(y=330): return rect(-10, y, 820, 300, TABLE, 0)

def checks(x, y, w, h, col, st=14):
    return ''.join(thin(x + k, y, x + k, y + h, col, 2) for k in range(st, int(w), st)) + ''.join(thin(x, y + k, x + w, y + k, col, 2) for k in range(st, int(h), st))

def fig(x, y, s=1, top=ORG, bot='pants', col='#5b5aa0', sk=SK, hair='short', arms=((-52, -105), (52, -105)), sleeve='short', scarf=None, head=None, shirt=True):
    """A person, feet at (x, y), about 300 tall at s=1."""
    b = ''
    if hair == 'long': b += f'<path class="o" d="M-42,-262 Q-54,-190 -40,-176 L40,-176 Q54,-190 42,-262Z" fill="{HAIR}"/>'
    if hair == 'bun': b += circ(0, -318, 17, HAIR)
    if bot not in ('veshti', 'lungi', 'phiran', 'saree'):
        lc = col if bot == 'pants' else sk
        b += ''.join(tb([(k, -96), (k, -12)], 24, lc) for k in (-17, 17))
    b += ''.join(el(k, -6, 20, 9, '#3b3b55') for k in (-20, 20))
    if bot == 'shorts': b += path('M-33,-110 L33,-110 L38,-58 L4,-58 L0,-80 L-4,-58 L-38,-58Z', col)
    if bot == 'kilt': b += path('M-33,-110 L33,-110 L46,-52 L-46,-52Z', col) + ''.join(thin(k * .75, -108, k, -54, '#fff', 2) for k in (-30, -15, 0, 15, 30)) + thin(-38, -80, 38, -80, '#fff', 2)
    if bot == 'skirt': b += path('M-32,-112 L32,-112 L58,-40 L-58,-40Z', col)
    if bot in ('veshti', 'lungi'):
        b += path('M-34,-112 L34,-112 L42,-16 L-42,-16Z', col)
        b += (thin(18, -108, 24, -20, GOLD, 6) + thin(-38, -23, 38, -23, GOLD, 6)) if bot == 'veshti' else checks(-34, -110, 68, 92, '#fff3b0')
    if bot == 'saree': b += path('M-34,-112 L34,-112 L46,-16 L-46,-16Z', col) + thin(-42, -24, 42, -24, GOLD, 7)
    if shirt and bot != 'phiran': b += path('M-34,-205 Q0,-216 34,-205 L36,-102 L-36,-102Z', top)
    if bot == 'phiran': b += path('M-36,-206 Q0,-216 36,-206 L60,-30 L-60,-30Z', col) + thin(-56, -42, 56, -42, GOLD, 5) + thin(0, -206, 0, -160, GOLD, 4)
    if bot == 'saree': b += path('M34,-205 L8,-208 L-38,-112 L10,-106Z', col) + thin(8, -207, -37, -113, GOLD, 5)
    for (ax, ay), sx in zip(arms, (-32, 32)):
        ex, ey = (sx + ax) / 2 + (-12 if sx < 0 else 12), (-192 + ay) / 2
        sc = top if bot != 'phiran' else col
        b += tb([(sx, -190), (ex, ey), (ax, ay)], 17, sk if sleeve == 'short' else sc)
        if sleeve == 'short': b += tb([(sx, -190), ((sx + ex) / 2, (-190 + ey) / 2)], 20, sc)
        b += circ(ax, ay, 11, sk)
    b += rect(-10, -222, 20, 18, sk, 4)
    if scarf: b += f'<path class="o" d="M-50,-250 Q-56,-316 0,-318 Q56,-316 50,-250 Q56,-190 30,-176 L-30,-176 Q-56,-190 -50,-250Z" fill="{scarf}"/>'
    b += el(0, -254, 37, 41, sk)
    if scarf: pass
    elif head == 'turban': b += f'<path class="o" d="M-46,-268 Q-58,-326 0,-330 Q58,-326 46,-268 Q0,-290 -46,-268Z" fill="{RED}"/>' + path('M-44,-280 Q0,-322 44,-286', w=3) + path('M-34,-304 Q6,-326 46,-300', w=3) + path('M44,-272 L64,-226 L48,-222 L38,-262Z', RED)
    elif head == 'cap': b += f'<path class="o" d="M-40,-268 Q-40,-312 0,-312 Q40,-312 40,-268Z" fill="#7a5a3c"/>'
    else: b += f'<path class="o" d="M-40,-254 Q-46,-304 0,-304 Q46,-304 40,-254 Q28,-280 0,-280 Q-28,-280 -40,-254Z" fill="{HAIR}"/>'
    b += dot(-13, -252, 4.5) + dot(13, -252, 4.5) + path('M-12,-234 Q0,-224 12,-234', w=3)
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'

def knit(x, y, w, h, c='#fff'): return ''.join(path(f'M{x + i * 18 + 4},{y + j * 18 + 4} l5,7 l5,-7', w=2, col=c) for i in range(int(w // 18)) for j in range(int(h // 18)))
def sweater(x, y, s=1, f=WOOL): return g(path('M-50,-60 L-20,-70 Q0,-56 20,-70 L50,-60 L96,20 L66,38 L50,6 L50,80 L-50,80 L-50,6 L-66,38 L-96,20Z', f) + knit(-46, -42, 96, 110) + thin(-48, 68, 48, 68, '#fff', 3), x, y, s)
def shirt(x, y, s=1, f=WHITE): return g(path('M-46,-60 L-18,-68 L0,-50 L18,-68 L46,-60 L82,-14 L58,8 L46,-8 L46,80 L-46,80 L-46,-8 L-58,8 L-82,-14Z', f) + thin(0, -48, 0, 78, INK, 2) + ''.join(dot(7, k, 3) for k in (-26, 2, 30, 58)), x, y, s)
def raincoat(x, y, s=1): return g(path('M-46,-54 Q0,-120 46,-54 L84,30 L58,42 L50,20 L56,104 L-56,104 L-50,20 L-58,42 L-84,30Z', YEL) + el(0, -62, 22, 20, '#b98a1c') + thin(0, -40, 0, 102, INK, 3) + ''.join(dot(9, k, 4) for k in (-14, 18, 50, 82)), x, y, s)
def cube(x, y, a=60, f=ICE):
    h = a * .32
    return poly([(x - a / 2, y - a / 2), (x + a / 2, y - a / 2), (x + a / 2, y + a / 2), (x - a / 2, y + a / 2)], f) + poly([(x - a / 2, y - a / 2), (x - a / 2 + h, y - a / 2 - h), (x + a / 2 + h, y - a / 2 - h), (x + a / 2, y - a / 2)], '#e6f5fc') + poly([(x + a / 2, y - a / 2), (x + a / 2 + h, y - a / 2 - h), (x + a / 2 + h, y + a / 2 - h), (x + a / 2, y + a / 2)], '#93c9e6')
def plate(x, y, r=120): return el(x, y, r, r * .36, STEEL) + el(x, y - 3, r * .76, r * .25, '#e6eaf0')
def sock(x, y, s=1): return g(path('M-46,-100 L26,-100 L26,-10 L92,16 Q116,52 74,62 L-26,62 Q-50,56 -46,20Z', WOOL) + knit(-42, -64, 66, 110) + rect(-52, -112, 84, 26, '#f4e3d0', 6), x, y, s)
def bundle(x, y, s=1): return g(path('M-84,26 Q-96,-54 -20,-62 Q60,-70 84,-20 Q96,26 60,34 L-60,36Z', WOOL) + knit(-62, -44, 126, 72) + path('M-60,-34 Q10,-10 82,-16', w=3), x, y, s)
def timer(x, y, t='10:00', s=1): return g(rect(-44, -80, 88, 160, '#3b3b55', 14) + rect(-34, -62, 68, 118, '#e8f2f8', 4) + big(0, 8, t, 24), x, y, s)
def paper(x, y, w, h, b=''): return rect(x, y, w, h, WHITE, 4) + b
def pencil(x, y, rot=30, s=1): return g(rect(-70, -9, 120, 18, YEL, 2) + poly([(50, -9), (78, 0), (50, 9)], '#f3d9b0') + rect(-86, -9, 18, 18, PINK, 3), x, y, s, rot)
def boll(x, y, s=1): return g(path('M0,26 L0,80', w=8, col='#7a5a3c') + poly([(-62, -4), (-40, 40), (0, 52), (40, 40), (62, -4), (20, 22), (0, 8), (-20, 22)], '#8a6a42') + circ(-30, -14, 32, WHITE) + circ(30, -14, 32, WHITE) + circ(0, -40, 32, WHITE) + circ(0, 4, 30, WHITE), x, y, s)
def cocoon(x, y, s=1, hole=False): return g(el(0, 0, 58, 34, '#fbf7ea') + ''.join(path(f'M{-44 + k * 5},{-14 + k * 10} Q0,{-26 + k * 12} {44 - k * 5},{-12 + k * 10}', w=2, col='#b9b09a') for k in range(4)) + (el(56, 0, 9, 15, '#4a3a2c') if hole else ''), x, y, s)
def sheep(x, y, s=1, wool=True):
    b = ''.join(tb([(k, 30), (k, 92)], 13, '#4a4550') for k in (-52, -30, 32, 54))
    b += ''.join(circ(dx, dy, 33, '#f6efe0') for dx, dy in ((-60, 0), (60, 2), (-36, 28), (0, 34), (36, 28), (-38, -28), (0, -38), (38, -28))) + el(0, 0, 66, 38, '#f6efe0').replace('class="o"', '')
    b += el(-98, -24, 26, 34, '#4a4550', 20) + el(-74, -46, 17, 8, '#4a4550', 25) + dot(-104, -30, 5, WHITE) + dot(-105, -30, 2.5)
    return g(b, x, y, s)
def leafm(x, y, s=1): return g(path('M-170,0 Q-90,-84 30,-76 Q130,-60 176,0 Q110,74 10,78 Q-100,74 -170,0Z', GREEN) + thin(-165, 0, 170, 0, '#3f7a2c', 4) + ''.join(thin(k, 0, k + 34, -52, '#3f7a2c', 3) + thin(k, 0, k + 34, 52, '#3f7a2c', 3) for k in (-100, -40, 20, 80)), x, y, s)
def worm(x, y, s=1):
    b = ''.join(dot(-84 + k * 20, 20, 5, '#b8a888') for k in (0, 1, 2, 5, 6, 7, 9))
    b += ''.join(el(96 - k * 19, 0 - 4 * math.sin(k * .7), 17, 19, '#f5efdc') for k in range(10)) + el(-98, -4, 19, 18, '#dcc9a0') + dot(-106, -6, 3.5)
    return g(b, x, y, s)
def factory(x, y, s=1): return g(rect(38, -96, 20, 70, RED, 2) + path('M-70,50 L-70,-20 L-36,-44 L-36,-20 L-2,-44 L-2,-20 L70,-20 L70,50Z', '#aab4c4') + ''.join(rect(k, 4, 22, 20, '#e8f2f8', 2) for k in (-54, -14, 26)) + el(60, -112, 20, 12, '#dfe3ea'), x, y, s)
def pump(x, y, s=1): return g(rect(-80, 34, 170, 12, '#8a6a42', 3) + thin(0, 34, -18, -40, INK, 7) + thin(0, 34, 18, -40, INK, 7) + tb([(-70, -28), (74, -58)], 12, '#e0a92e') + path('M-84,-44 L-60,-34 L-70,0 L-90,-8Z', '#e0a92e') + thin(-76, -4, -76, 34, INK, 4) + rect(-84, 46, 16, 60, '#3a2c20', 0), x, y, s)
def spool(x, y, s=1, f=BLUE): return g(rect(-34, -42, 68, 12, '#c98d4e', 4) + rect(-26, -30, 52, 60, f, 4) + ''.join(thin(-25, k, 25, k + 4, '#fff', 2) for k in range(-22, 28, 10)) + rect(-34, 30, 68, 12, '#c98d4e', 4), x, y, s)
def hnd(x, y, rot=0, s=1, sk=SK): return g(rect(-22, 34, 44, 60, ORG, 6) + rect(-25, -22, 50, 62, sk, 18) + ''.join(tb([(k, -14), (k, -38)], 9, sk) for k in (-17, -5, 7, 18)) + tb([(-24, 14), (-40, -4)], 10, sk), x, y, s, rot)
def cross(x, y, r=60): return thin(x - r, y - r, x + r, y + r, RED, 11) + thin(x + r, y - r, x - r, y + r, RED, 11)
def battery(x, y, s=1): return g(rect(-22, -46, 44, 92, '#3f7a5c', 6) + rect(-22, -46, 44, 24, GOLD, 6) + rect(-9, -58, 18, 12, STEEL, 2) + big(0, 18, '+', 34, WHITE), x, y, s)
def flame(x, y, s=1): return g(path('M0,-58 C40,-14 44,20 24,46 Q0,62 -24,46 C-44,20 -22,0 0,-58Z', ORG) + path('M0,-10 C18,12 18,30 8,42 Q0,48 -8,42 C-18,28 -8,10 0,-10Z', YEL, 3), x, y, s)
def garment_pants(x, y, s=1, f='#8d7cc4'): return g(path('M-40,-60 L40,-60 L50,70 L14,70 L0,-20 L-14,70 L-50,70Z', f), x, y, s)
def frock(x, y, s=1, f=PINK): return g(path('M-26,-64 L-12,-64 Q0,-50 12,-64 L26,-64 L28,-14 L64,70 L-64,70 L-28,-14Z', f) + thin(-28, -14, 28, -14, INK, 3), x, y, s)
def box(x, y, w, h, f=WHITE): return rect(x, y, w, h, f, 14)

# opening
put('hook', title('Where does the warmth come from?') + fig(180, 560, 1.5, WOOL, 'pants', sleeve='long') + g(knit(-50, -300, 100, 150), 180, 560) + flame(400, 200, 1.2) + cross(400, 200, 66) + big(400, 300, 'no fire', 28) + battery(400, 410) + cross(400, 410, 66) + big(400, 510, 'no battery', 28)
    + cube(640, 330, 100) + big(640, 210, '?', 80, TEAL) + big(640, 440, 'What would it', 27) + big(640, 474, 'do to ice?', 27))
def layers(y0=100, h=400):
    b = rect(40, y0, 210, h, SK, 0) + rect(250, y0, 200, h, WOOL, 0) + rect(450, y0, 320, h, SKY, 0) + knit(256, y0 + 6, 190, h - 10)
    return b
put('intro.0', title('Your heat gets out slowly') + layers() + ''.join(heat(60, y, 246, y, 15) for y in (160, 240, 320, 400, 470)) + ''.join(thin(262, y, 440, y, YEL, 7) for y in (240, 400)) + ''.join(heat(450, y, 560, y, 5) for y in (240, 400))
    + big(145, 545, 'your body', 28) + big(350, 545, 'sweater', 28) + big(610, 545, 'cold air', 28) + big(660, 250, 'a little heat', 24) + big(660, 280, 'gets out', 24))
put('summary', table() + plate(190, 410, 130) + cube(185, 380, 80) + plate(470, 410, 130) + cube(465, 380, 80) + sock(680, 400, 1) + big(400, 130, 'Two ice cubes and a woollen sock.', 32) + big(400, 180, 'What will the wool do to the ice?', 32))

# cards
cells = [('weather', raincoat(0, -4, .66)), ('safety', g(path('M-44,-70 L-18,-70 L0,-30 L18,-70 L44,-70 L50,70 L-50,70Z', ORG) + rect(-50, 0, 100, 16, YEL, 0) + rect(-50, 36, 100, 16, YEL, 0) + thin(0, -30, 0, 70), 0, 0)),
    ('work', shirt(0, -8, .85) + poly([(0, -50), (9, -38), (5, 6), (0, 16), (-5, 6), (-9, -38)], BLUE)), ('custom', g(rect(-70, -56, 140, 112, '#f7edd2', 4) + rect(-70, 34, 140, 22, GOLD, 0) + rect(40, -56, 12, 112, GOLD, 0), 0, 0)), ('comfort', shirt(-44, -6, .62, '#bcd8ee') + garment_pants(50, 4, .8, '#bcd8ee'))]
b = title('Five reasons to wear clothes')
for k, (n, p) in enumerate(cells):
    x, y = (150 + k * 250, 190) if k < 3 else (275 + (k - 3) * 250, 430)
    b += box(x - 112, y - 108, 224, 216) + f'<g transform="translate({x} {y - 12})">{p}</g>' + big(x, y + 94, n, 28)
put('expl.0.0', b)
b = title('A thin cotton cloth, seen from the side') + rect(-10, 420, 820, 200, SK, 0) + big(400, 530, 'skin', 30, WHITE) + ''.join(drop(x, 398, .95) for x in (150, 330, 510, 690))
b += ''.join(rect(x, 210, 96, 30, '#f4ead2', 14) for x in range(-20, 800, 140)) + big(120, 190, 'cotton cloth', 26)
b += ''.join(barrow(x, 120, x, 330, BLUE, 9) for x in (238, 518)) + big(330, 130, 'air gets in', 26, '#2c6ba8') + big(400, 360, 'sweat', 26)
b += ''.join(barrow(x, 360, x, 130, TEAL, 7) for x in (658,)) + big(660, 112, 'sweat dries', 26, TEAL)
put('expl.1.0', b)
def heatkid(x, out): return fig(x, 540, 1.35, WOOL if not out else '#f4ead2', 'pants', sleeve='long' if not out else 'short')
put('expl.2', title('A sweater slows your heat') + heatkid(400, False) + ''.join(heat(400 + s * 105, y, 400 + s * 200, y, 5) for s in (-1, 1) for y in (290, 400)) + big(150, 200, 'only a little', 28) + big(150, 234, 'heat gets out', 28) + ''.join(thin(400 + s * 12, 300 + k * 30, 400 + s * 38, 300 + k * 30, YEL, 7) for s in (-1, 1) for k in range(3)) + big(655, 300, 'cold', 28, '#2c6ba8') + big(655, 334, 'air', 28, '#2c6ba8') + big(400, 578, 'yellow lines: heat under the sweater', 25), SKY)
put('expl.2.0', title('On a cold day, in a thin shirt') + heatkid(400, True) + ''.join(heat(400 + s * 110, y, 400 + s * 235, y - 10, 15) for s in (-1, 1) for y in (200, 280, 360, 440)) + big(90, 320, 'cold air', 28, '#2c6ba8') + big(715, 320, 'cold air', 28, '#2c6ba8') + big(400, 578, 'red arrows: your heat going out', 27), SKY)
b = title('Inside a sweater, much bigger than real') + rect(0, 90, 150, 420, SK, 0) + rect(650, 90, 150, 420, SKY, 0) + rect(150, 90, 500, 420, '#eaf4fa', 0)
for k in range(6):
    b += tb([(172 + k * 90, 96), (202 + k * 90, 170), (164 + k * 90, 250), (206 + k * 90, 330), (168 + k * 90, 420), (196 + k * 90, 504)], 20, WOOL)
b += ''.join(thin(x, y, x + 26, y - 12, WOOL, 3) for k in range(6) for x, y in ((206 + k * 90, 180), (176 + k * 90, 262), (210 + k * 90, 340), (176 + k * 90, 432)))
b += heat(20, 300, 140, 300, 16) + heat(655, 300, 745, 300, 5) + big(75, 250, 'your heat', 25, WHITE) + big(725, 250, 'cold air', 25) + big(75, 545, 'skin', 28) + big(400, 545, 'woollen threads, with still air', 26) + big(400, 577, 'in the gaps between them', 26)
put('expl.2.1', b)
def cutsock(x, y, s=1, n=8):
    b = circ(0, 0, 150, WOOL) + ''.join(path(f'M{125 * math.cos(a) - 6:.0f},{125 * math.sin(a) - 4:.0f} l6,8 l6,-8', w=2, col='#fff') for a in [k * math.pi / 14 for k in range(28)]) + circ(0, 0, 92, '#fbeef0') + cube(-8, 8, 84)
    return g(b, x, y, s)
def inward(x, y, r0, r1, w, angs): return ''.join(heat(x + r0 * math.cos(math.radians(a)), y + r0 * math.sin(math.radians(a)), x + r1 * math.cos(math.radians(a)), y + r1 * math.sin(math.radians(a)), w) for a in angs)
put('expl.3', title('Ice inside wool, cut open to look in') + cutsock(400, 320) + inward(400, 320, 260, 160, 15, (20, 160, 200, 340)) + inward(400, 320, 142, 82, 4, (20, 160)) + big(105, 330, 'warm room', 29) + big(695, 330, 'warm room', 29) + big(400, 545, 'red arrows: heat', 27))
put('expl.3.0', title('Which way is the heat going?') + thin(400, 90, 400, 560, INK, 3) + fig(200, 490, 1.1, WOOL, 'pants', sleeve='long') + ''.join(heat(200 + s * 82, y, 200 + s * 165, y, 9) for s in (-1, 1) for y in (270, 370)) + cutsock(600, 320, .72) + inward(600, 320, 195, 122, 9, (20, 90, 160, 200, 340, 270)) + big(200, 540, 'heat from your body', 27) + big(200, 573, 'goes out slowly', 27) + big(600, 540, 'heat from the room', 27) + big(600, 573, 'goes in slowly', 27))
def third(k, f): return rect(k * 267 - 1, 80, 269, 420, f, 0)
b = title('Clothes that suit the place') + third(0, '#dcebf5') + third(1, '#fde7b5') + third(2, '#f6d49a') + poly([(20, 440), (100, 240), (170, 440)], '#9fb2c8') + poly([(74, 304), (100, 240), (124, 304)], WHITE)
b += fig(150, 480, 1.05, BLUE, 'phiran', '#7d4b5c', SK, head='cap', sleeve='long') + sun(330, 140, 28) + fig(415, 480, 1.05, '#f4ead2', 'veshti', '#fffdf5', SK2) + sun(595, 140, 28) + path('M534,430 Q620,380 700,420 Q760,400 800,430 L800,498 L534,498Z', '#e0ac5c') + fig(680, 480, 1.05, WHITE, 'pants', '#efe6d2', SK2, head='turban', sleeve='long')
b += big(133, 538, 'phiran', 29) + big(133, 572, 'Kashmir', 25) + big(400, 538, 'mundu', 29) + big(400, 572, 'Kerala', 25) + big(667, 538, 'turban', 29) + big(667, 572, 'Rajasthan', 25)
put('expl.6.0', b)
put('expl.7.0', title('Who can wear what?') + fig(140, 480, 1.25, WHITE, 'lungi', '#3f8f7c', SK2) + fig(400, 480, 1.25, '#3b4a6b', 'kilt', '#a33b3b', '#e6b58c') + fig(660, 480, 1.25, GREEN, 'shorts', BLUE, SK, 'long') + big(140, 530, 'a man in a lungi', 26) + big(140, 564, 'South India', 24) + big(400, 530, 'a man in a kilt', 26) + big(400, 564, 'Scotland', 24) + big(660, 530, 'a girl in shorts', 26))
def cupboard(x, y): return rect(x, y, 380, 400, '#c98d4e', 6) + rect(x + 18, y + 18, 344, 364, '#f0dcb8', 2) + thin(x + 18, y + 48, x + 362, y + 48, INK, 6)
put('expl.8', title('Which one shall I wear today?') + cupboard(380, 120) + frock(462, 256, .85) + garment_pants(575, 246, .9, BLUE) + shirt(685, 240, .65, YEL) + rect(420, 400, 130, 30, TEAL, 8) + rect(420, 434, 130, 30, '#8d7cc4', 8) + big(640, 445, 'scarves', 25) + thin(398, 466, 742, 466, INK, 4) + fig(200, 560, 1.45, '#f4ead2', 'pants', '#5b5aa0', SK, 'long', arms=((-52, -105), (76, -190))))
put('expl.8.0', title('Both wear a scarf. Who chose it?') + thin(400, 90, 400, 570, INK, 3) + fig(150, 560, 1.15, TEAL, 'pants', '#e9dfc8', SK, scarf='#8d7cc4', sleeve='long') + f'<path class="o" d="M215,120 Q290,70 365,120 Q395,170 350,215 Q290,240 235,210 Q190,170 215,120Z" fill="#fff"/>' + big(292, 158, 'I want to', 25) + big(292, 190, 'wear this.', 25) + circ(222, 236, 8, WHITE)
    + fig(520, 560, 1.15, ORG, 'pants', '#e9dfc8', SK2, scarf='#8d7cc4', sleeve='long') + rect(672, 300, 14, 260, '#8a6a42', 0) + rect(592, 150, 186, 160, '#f7d8d2', 6) + big(685, 200, 'You must!', 26, RED) + big(685, 244, 'Or you will', 24) + big(685, 276, 'be punished.', 24))
put('expl.9', fig(170, 560, 1.5, RED, 'saree', '#3f8f7c', SK2, 'bun') + fig(400, 560, 1.5, BLUE, 'pants', '#efe6d2', SK, scarf=PINK, sleeve='long') + fig(630, 560, 1.5, '#8d7cc4', 'pants', '#3b4a6b', SK2, 'long'))
b = title('Three rules that women had to follow')
for k, (p, w, r1, f) in enumerate((('Travancore', 'before 1859', 'must NOT cover', '#fbe3c0'), ('Iran', '1936', 'must NOT cover', '#d9ecd2'), ('Iran', 'since the 1980s', 'must cover', '#d5e6f5'))):
    y = 100 + k * 160
    b += box(40, y, 720, 136, f) + big(70, y + 60, p, 32, a='start') + big(70, y + 100, w, 26, a='start') + barrow(330, y + 68, 420, y + 68, INK, 8) + big(590, y + 62, 'Women', 28) + big(590, y + 100, r1, 30, RED)
put('expl.9.0', b)
def woven(x, y, n=5, a=50, c1='#f4ead2', c2=BLUE):
    b = ''.join(rect(x + i * a + 7, y - 14, a - 14, n * a + 28, c1, 6) for i in range(n))
    for j in range(n):
        b += ''.join(rect(x + i * a - 2, y + j * a + 8, a + 4, a - 16, c2, 6) for i in range(n) if (i + j) % 2 == 0)
        b += rect(x - 26, y + j * a + 8, 26, a - 16, c2, 6) + rect(x + n * a, y + j * a + 8, 26, a - 16, c2, 6)
        for i in range(n):
            if (i + j) % 2: b += rect(x + i * a + 7, y + j * a - 2, a - 14, a + 4, c1, 6)
    return b
def loops(x, y, c=WOOL):
    b = ''
    for j in range(5):
        pts = f'M{x - 30},{y + j * 52 + 44} '
        for i in range(4): pts += f'C{x + i * 72 + 24},{y + j * 52 + 44} {x + i * 72 - 14},{y + j * 52 - 16} {x + i * 72 + 24},{y + j * 52 - 16} C{x + i * 72 + 62},{y + j * 52 - 16} {x + i * 72 + 24},{y + j * 52 + 44} {x + i * 72 + 60},{y + j * 52 + 44} '
        b += path(pts, w=19, col=INK) + path(pts, w=12, col=c)
    return b
put('expl.12.0', title('Two ways to make cloth') + thin(400, 90, 400, 570, INK, 3) + woven(75, 150) + loops(480, 160) + big(200, 490, 'weaving', 31) + big(200, 530, 'threads go over and under', 25) + big(600, 490, 'knitting', 31) + big(600, 530, 'loops go through loops', 25))
fib = ''.join(path(f'M640,{300 + k * 3} C690,{300 + k * 4} 720,{300 + k * 22} 775,{300 + k * 34}', w=3, col='#8d7b55') for k in range(-4, 5))
put('expl.13', title('Look closer and closer at a shirt') + shirt(130, 300, 1.3, '#f4ead2') + circ(360, 300, 110, '#fff') + f'<clipPath id="c"><circle cx="360" cy="300" r="107"/></clipPath><g clip-path="url(#c)">{woven(260, 200, 5, 40, "#f4ead2", "#e3d2a6")}</g>' + circ(360, 300, 110, 'none') + thin(175, 290, 250, 290, INK, 4) + thin(470, 300, 500, 300, INK, 4) + tb([(505, 300), (640, 300)], 22, '#e3d2a6') + ''.join(thin(512 + k * 18, 309, 524 + k * 18, 291, '#8d7b55', 3) for k in range(7)) + fib + big(130, 470, 'shirt', 29) + big(360, 470, 'threads, crossed', 27) + big(575, 400, 'one thread', 27) + big(700, 510, 'fibres', 29))
b = ''
for k, (a, n1, c, n2) in enumerate(((boll(0, -8, .62), 'cotton plant', shirt(0, 0, .6), 'shirt'), (sheep(8, -14, .55), 'sheep', sweater(0, 0, .62), 'sweater'), (leafm(0, 14, .48) + worm(0, -8, .6), 'silkworm', g(rect(-62, -40, 124, 80, '#b33a7c', 4) + rect(-62, 22, 124, 18, GOLD, 0) + rect(-62, -40, 14, 80, GOLD, 0), 0, 0), 'silk saree'), (pump(0, -14, .56), 'oil from the ground', raincoat(0, -2, .52), 'raincoat'))):
    y = 76 + k * 150
    b += rect(-10, y - 75, 820, 150, (CREAM, '#f7e9cf')[k % 2], 0) + f'<g transform="translate(120 {y})">{a}</g>' + big(212, y + 10, n1, 27, a='start') + barrow(478, y, 540, y, INK, 7) + f'<g transform="translate(618 {y})">{c}</g>' + big(678, y + 10, '', 25)
b += ''.join(big(688, 84 + k * 150, n, 25, a='start') for k, n in enumerate(('shirt', 'sweater', 'saree')) ) + big(674, 534, 'raincoat', 25, a='start')
put('expl.13.0', b)
def wheel(x, y, s=1): return g(circ(0, 0, 70, 'none') + ''.join(thin(0, 0, 70 * math.cos(k * math.pi / 4), 70 * math.sin(k * math.pi / 4), INK, 3) for k in range(8)) + circ(0, 0, 10, '#c98d4e') + thin(0, 0, 0, 100, '#8a6a42', 9) + rect(-150, 98, 240, 14, '#c98d4e', 3) + thin(-130, 98, -130, 20, '#8a6a42', 7) + thin(-130, 24, 0, -70, INK, 2) + spool(-130, 30, .4, WHITE), x, y, s)
b = title('From boll to cloth')
for k, (n, p) in enumerate((('1. pick the fluff', boll(0, 0, 1)), ('2. take out the seeds', circ(-50, 0, 38, WHITE) + circ(-14, -20, 36, WHITE) + ''.join(el(50 + dx, dy, 11, 15, '#5a4030', 20) for dx, dy in ((0, 0), (34, 14), (10, 34), (40, -22)))), ('3. spin it into thread', wheel(26, -20, .82)), ('4. weave it into cloth', woven(-75, -84, 4, 38, WHITE, '#f0e3c0')))):
    x, y = 210 + (k % 2) * 380, 190 + (k // 2) * 260
    b += box(x - 180, y - 110, 360, 236) + f'<g transform="translate({x} {y - 8})">{p}</g>' + big(x, y + 110, n, 26)
put('expl.14.1', b)
def moth(x, y, s=1): return g(el(-46, -14, 46, 26, '#f7f1e0', 20) + el(46, -14, 46, 26, '#f7f1e0', -20) + el(-32, 22, 30, 20, '#efe6cc', -20) + el(32, 22, 30, 20, '#efe6cc', 20) + el(0, 6, 14, 36, '#e6d8b4') + path('M-6,-28 Q-20,-46 -30,-50', w=4) + path('M6,-28 Q20,-46 30,-50', w=4), x, y, s)
bro = ''.join(path(f'M{470 + (k % 3) * 100},{400 + (k // 3) * 40} q20,-16 40,0 t30,0', w=4, col='#8d7b55') for k in range(6))
put('expl.15.0', title('Why do people use whole cocoons?') + thin(400, 90, 400, 570, INK, 3) + cocoon(150, 210, 1.3) + path('M222,206 C330,150 380,260 300,300 C200,340 60,290 70,360 C80,430 330,350 340,420 C340,470 120,440 70,460', w=4, col='#8d7b55') + big(200, 520, 'whole cocoon:', 27) + big(200, 554, 'one long thread', 27) + cocoon(510, 210, 1.3, True) + moth(690, 210, 1) + bro + big(600, 520, 'the moth has come out:', 26) + big(600, 554, 'short pieces', 27))
def curl(y, a): return ' '.join(f'{x:.0f},{y + a * math.sin(x / 14 + y):.0f}' for x in range(440, 771, 5))
st_ = ''.join(tb([(40, 200 + k * 26), (360, 200 + k * 26)], 14, '#c9a878') for k in range(8))
cu = ''.join(f'<polyline points="{curl(170 + k * 62, 22)}" fill="none" stroke="{INK}" stroke-width="17" stroke-linecap="round"/><polyline points="{curl(170 + k * 62, 22)}" fill="none" stroke="#f6efe0" stroke-width="11" stroke-linecap="round"/>' for k in range(5))
put('expl.16.0', title('Hairs, much bigger than real') + rect(425, 125, 360, 330, '#d9edf8', 10) + st_ + cu + big(200, 500, 'straight hairs:', 27) + big(200, 534, 'almost no gaps', 27) + big(600, 500, 'curly wool hairs:', 27) + big(600, 534, 'air (blue) in the gaps', 27))
b = title('From oil to a raincoat')
for k, (n, p) in enumerate((('oil is pumped up', pump(0, -10, 1)), ('a factory', factory(0, 10, 1.1)), ('thread', spool(0, 0, 1.2, YEL)), ('a raincoat', raincoat(0, -4, .78)))):
    x, y = 210 + (k % 2) * 380, 190 + (k // 2) * 260
    b += box(x - 170, y - 110, 340, 236) + f'<g transform="translate({x} {y - 12})">{p}</g>' + big(x, y + 110, f'{k + 1}. {n}', 27)
put('expl.17', b)
put('expl.17.0', title('How plastic becomes fibres') + rect(230, 110, 300, 150, '#aab4c4', 10) + rect(248, 150, 264, 92, '#f4b04a', 4) + big(380, 206, 'melted plastic', 28) + rect(220, 260, 320, 26, '#6d7688', 4) + ''.join(dot(260 + k * 40, 273, 7, WHITE) for k in range(7)) + ''.join(path(f'M{260 + k * 40},288 C{260 + k * 40},380 {340 + k * 13},400 {350 + k * 10},470', w=4, col='#d98d1f') for k in range(7)) + g(rect(-120, -36, 240, 72, '#f7d99a', 30) + ''.join(thin(-90 + k * 20, -34, -90 + k * 20, 34, '#d98d1f', 3) for k in range(10)), 380, 500) + big(560, 282, 'plate with tiny holes', 25, a='start').replace('x="560"', 'x="552"') + big(540, 380, 'thin strings cool', 25, a='start') + big(540, 412, 'and become fibres', 25, a='start') + big(520, 508, 'wound on a roll', 25, a='start'))
b = thin(400, 30, 400, 580, INK, 3) + big(200, 60, 'Cotton is tough', 32) + big(600, 60, 'Silk is delicate', 32)
def ic(kind):
    if kind == 'soap': return rect(-34, -18, 68, 38, PINK, 12) + circ(20, -30, 9, WHITE) + circ(36, -20, 6, WHITE)
    if kind == 'rub': return shirt(0, 0, .42)
    if kind == 'sun': return sun(0, 0, 20)
    if kind == 'fold': return rect(-36, 2, 72, 20, BLUE, 6) + rect(-36, -20, 72, 20, WHITE, 6)
    if kind == 'cold': return drop(0, 4, 1.2)
    if kind == 'twist': return path('M-36,-14 Q-10,16 0,0 Q10,-16 36,14 L36,-14 Q10,16 0,0 Q-10,-16 -36,14Z', PINK) + cross(0, 0, 28)
    if kind == 'shade': return path('M-38,4 Q0,-50 38,4Z', TEAL) + thin(0, 4, 0, 30, INK, 5)
    return rect(-38, -22, 76, 44, WHITE, 4) + rect(-20, -14, 40, 28, '#b33a7c', 3)
for c, rows in enumerate(([('soap', 'soap and water'), ('rub', 'rub it clean'), ('sun', 'dry in the Sun'), ('fold', 'fold when dry')], [('cold', 'cold water, mild soap'), ('twist', 'never twist it'), ('shade', 'dry in the shade'), ('wrap', 'wrap in cotton')])):
    for k, (i, n) in enumerate(rows): b += f'<g transform="translate({66 + c * 400} {150 + k * 118})">{ic(i)}</g>' + big(122 + c * 400, 160 + k * 118, n, 25, a='start')
put('expl.19.0', b)
def arm(y, f, hairs, hc, n, L):
    b = path(f'M-10,{y - 62} L600,{y - 46} Q740,{y} 600,{y + 46} L-10,{y + 62}Z', f)
    return b + ''.join(thin(50 + (k * 67) % 560, y - 56 + (k * 37) % 112, 50 + (k * 67) % 560 + L, y - 52 + (k * 37) % 112 + L * .5, hc, 4 if n > 50 else 2) for k in range(n))
put('expl.21.0', arm(190, SK, 1, '#6b4526', 26, 12) + ''.join(drop(x, 180 + (x % 50), .6) for x in (130, 250, 390, 510)) + arm(440, '#6b5245', 1, '#1d1614', 190, 40) + big(400, 90, 'a human arm: thin hair and sweat', 30) + big(400, 340, "an ape's arm: thick fur", 30))
put('expl.21', title('Can you see the tiny hairs?') + fig(220, 590, 1.7, ORG, 'shorts', BLUE, SK, 'short', arms=((-52, -105), (62, -175))) + circ(570, 320, 165, SK) + ''.join(thin(460 + (k * 61) % 220, 220 + (k * 47) % 200, 472 + (k * 61) % 220, 206 + (k * 47) % 200, '#5f3c20', 2.5) for k in range(24)) + thin(345, 290, 406, 300, INK, 4) + big(570, 540, 'skin, seen much bigger', 27))

# things needed and steps
def things(items, head=None):
    b = ''; n = len(items); per = math.ceil(n / 2) if n > 3 else n; rows = 1 if n <= 3 else 2
    for k, (p, name) in enumerate(items):
        r, i = divmod(k, per); m = per if r == 0 else n - per
        x = 800 / m * (i + .5); y = (290 if rows == 1 else 150 + r * 280)
        b += f'<g transform="translate({x:.0f} {y})">{p}</g>' + big(x, y + 122, name, 25)
    return b
crayons = ''.join(g(rect(-10, -50, 20, 90, c, 3) + poly([(-10, -50), (0, -76), (10, -50)], c), -48 + k * 32, 10) for k, c in enumerate((RED, YEL, GREEN, BLUE)))
blank = rect(-52, -70, 104, 140, WHITE, 3)
scis = tb([(-30, -66), (22, 30)], 8, STEEL) + tb([(30, -66), (-22, 30)], 8, STEEL) + circ(-28, 50, 20, 'none').replace('fill="none"', f'fill="none" style="stroke:{RED};stroke-width:10"') + circ(28, 50, 20, 'none').replace('fill="none"', f'fill="none" style="stroke:{RED};stroke-width:10"')
ruler = rect(-80, -16, 160, 34, YEL, 2) + ''.join(thin(-70 + k * 14, -16, -70 + k * 14, -4 if k % 2 else 2, INK, 2) for k in range(11))
tape = circ(0, 0, 44, '#e7c56a') + circ(0, 0, 22, CREAM) + rect(30, 24, 46, 16, '#e7c56a', 0)
frayed = rect(-60, -46, 112, 92, '#f4ead2', 2) + ''.join(thin(52, k, 70, k + 5, '#8d7b55', 3) for k in range(-40, 44, 10))
put('flow.a1', things([(blank, 'paper'), (crayons, 'crayons'), (pencil(0, 0, -50), 'pencil')]))
put('flow.a3', things([(rect(-66, -50, 92, 120, BLUE, 2) + rect(-26, -72, 92, 120, YEL, 2), '2 sheets of paper'), (scis, 'scissors'), (ruler, 'ruler'), (pencil(0, 0, -50), 'pencil'), (tape, 'tape'), (frayed, 'old cotton cloth')]))
pile = ''.join(rect(-64 + (k % 2) * 6, 40 - k * 30, 124, 30, c, 8) for k, c in enumerate((BLUE, WOOL, WHITE, GREEN, ORG)))
def sheet(n, w=170, h=200): return rect(-w / 2, -h / 2, w, h, WHITE, 3) + big(0, -h / 2 + 40, n, 27)
put('flow.a4', f'<g transform="translate(400 130)">{pile}</g>' + big(400, 244, '5 clothes with labels', 27) + ''.join(f'<g transform="translate({110 + k * 193} 430)">{sheet(n)}</g>' for k, n in enumerate(('Plant', 'Animal', 'Factory', 'Not sure'))))
put('flow.e1', title('Which ice cube melts first?') + table(560) .replace(TABLE, CREAM) .replace('class="o"', '') + f'<g transform="translate(0 20)">' + cube(150, 190, 66) + cube(270, 190, 66) + big(215, 275, '2 ice cubes', 26) + plate(520, 170, 84) + plate(660, 210, 84) + big(600, 280, '2 plates', 26) + sock(160, 430, .85) + big(170, 536, 'woollen sock', 26) + timer(400, 420) + big(400, 536, 'timer', 26) + g(blank, 600, 420) + pencil(680, 430, -60, .8) + big(640, 536, 'paper and pencil', 26) + '</g>')
put('setup.e1.2', table(300) + plate(200, 430, 150) + big(200, 420, '?', 70, TEAL) + plate(580, 430, 160) + bundle(580, 400, 1.25) + hnd(470, 330, 130, .9) + hnd(700, 325, -130, .9) + timer(390, 190, '0:00', 1) + big(200, 530, 'bare ice', 27) + big(580, 530, 'open the wool a little', 27), SKY)
def grid(x, y, cols, rows, h=70, hh=70):
    b = rect(x, y, sum(w for w, _ in cols), hh + h * len(rows), WHITE, 3); cx = x
    for w, n in cols: b += big(cx + w / 2, y + hh / 2 + 10, n, 27) + (thin(cx, y, cx, y + hh + h * len(rows), INK, 3) if cx > x else ''); cx += w
    for k, r_ in enumerate(rows): b += thin(x, y + hh + k * h, cx, y + hh + k * h, INK, 3) + (r_ if r_.startswith('<') else big(x + cols[0][0] / 2, y + hh + k * h + h / 2 + 10, r_, 28)).replace('YY', str(y + hh + k * h + h / 2))
    return b
put('setup.e1.3', grid(70, 90, [(180, 'minutes'), (230, 'bare ice'), (230, 'wrapped ice')], ['10', '20', '30', '40'], 84, 80) + pencil(700, 520, -40), TABLE)
put('setup.e1.4', rect(110, 90, 580, 400, WHITE, 4) + el(260, 270, 110, 44, 'none') + el(540, 270, 110, 44, 'none') + big(260, 380, 'bare ice', 28) + big(540, 380, 'wrapped ice', 28) + pencil(690, 510, -140), TABLE)
def clothpl(x, y, f, k=False): return plate(x, y, 118) + poly([(x - 66, y - 18), (x + 58, y - 24), (x + 68, y + 14), (x - 58, y + 20)], f) + (g(knit(-50, -14, 110, 30), x, y) if k else '')
put('setup.e2.1', table(300) + clothpl(150, 440, '#fdf8ea') + clothpl(400, 440, YEL) + clothpl(650, 440, WOOL, True) + big(150, 530, 'cotton', 27) + big(400, 530, 'raincoat', 27) + big(650, 530, 'wool', 27) + tb([(176, 300), (290, 230)], 9, STEEL) + el(158, 312, 32, 15, STEEL, -12) + el(158, 309, 24, 9, '#8fc8ea', -12) + hnd(310, 219, 240, .95) + big(560, 150, 'one teaspoon on each', 29), SKY)
put('setup.e2.2', rect(70, 120, 660, 320, WHITE, 4) + ''.join(rect(105 + k * 210, 170, 170, 150, '#fbf7ec', 3) + big(190 + k * 210, 375, n, 27) for k, n in enumerate(('cotton', 'raincoat', 'wool'))) + pencil(660, 500, -150), TABLE)
def tee(f): return path('M-30,-28 L-12,-32 Q0,-22 12,-32 L30,-28 L46,-6 L32,4 L28,-4 L28,32 L-28,32 L-28,-4 L-32,4 L-46,-6Z', f)
rows = [f'<g transform="translate(155 YY)">{p}</g>' for p in (tee(GREEN), g(path('M-30,-26 L30,-26 L36,26 L6,26 L0,0 L-6,26 L-36,26Z', BLUE), 0, 0), frock(0, 0, .44), garment_pants(0, 0, .48), g(path('M-24,-28 L24,-28 L32,28 L-32,28Z', '#3f8f7c') + checks(-24, -26, 48, 52, '#fff3b0', 10), 0, 0))]
put('setup.a1.1', grid(70, 50, [(170, 'clothes'), (150, 'girls'), (150, 'boys'), (180, 'grown-ups')], rows, 84, 70) + pencil(745, 400, -75, .8), TABLE)
put('setup.a1.2', g(rect(-210, -230, 420, 460, WHITE, 4), 330, 300, 1, -3) + ''.join(g(rect(-60, -11, 100, 22, c, 3) + poly([(40, -11), (66, 0), (40, 11)], c), 660, 220 + k * 90, 1, -20 + k * 14) for k, c in enumerate((RED, GREEN, BLUE))), TABLE)
def tag(x, n): return thin(x, 130, x + 30, 60, INK, 3) + f'<path class="o" d="M{x - 130},170 L{x - 80},110 L{x + 80},110 L{x + 130},170 L{x + 130},510 L{x - 130},510Z" fill="#fff"/>' + circ(x, 136, 9, TABLE) + big(x, 220, n, 34) + ''.join(big(x - 100, 290 + k * 58, f'{k + 1}.', 26, a='start') + thin(x - 66, 292 + k * 58, x + 105, 292 + k * 58, '#9fb2c8', 3) for k in range(4))
put('setup.a2.2', tag(210, 'Cotton') + tag(500, 'Silk') + pencil(715, 330, -70, 1.1), TABLE)
put('setup.a4.0', f'<g transform="translate(400 130) scale(1.1)">{pile}</g>' + ''.join(f'<g transform="translate({110 + k * 193} 420)">{sheet(n, 176, 260)}</g>' for k, n in enumerate(('Plant', 'Animal', 'Factory', 'Not sure'))), '#ead9b8')
put('setup.a4.2', grid(150, 90, [(300, 'sheet'), (200, 'how many?')], ['Plant', 'Animal', 'Factory', 'Not sure'], 84, 80).replace('>Plant<', '>Plant<') + pencil(725, 420, -70), TABLE)
def page(n, s=1, extra=''): return rect(-110, -200, 220, 400, WHITE, 6) + big(0, -158, str(n), 38, TEAL) + rect(-90, -136, 180, 140, '#eef6fb', 4) + rect(-90, 20, 180, 150, '#fdf6e6', 4)
def daypage(n, x, extra): return f'<g transform="translate({x} 300) scale(1.25)">{page(n)}</g>' + big(x, 240, 'weather', 28, '#8ea4b8') + big(x, 430, 'clothes', 28, '#b9a67c') + extra
win = rect(40, 120, 260, 280, '#8a6a42', 4) + rect(56, 136, 228, 248, SKY, 0) + el(150, 230, 46, 26, WHITE) + el(195, 240, 44, 24, WHITE) + thin(170, 136, 170, 384, '#8a6a42', 9) + thin(56, 260, 284, 260, '#8a6a42', 9)
put('setup.p1.0', daypage(1, 400, pencil(650, 430, -60)), TABLE)
put('setup.p1.2', daypage(3, 560, win), '#f3dfc0')
put('setup.p1.3', daypage(4, 560, rect(40, 100, 270, 420, SKY, 4) + el(130, 180, 50, 26, WHITE) + el(180, 190, 46, 24, WHITE) + hnd(180, 400, 20, 1.6)), '#f3dfc0')
put('setup.p1.4', ''.join(f'<g transform="translate({84 + k * 158} 300) scale(.68)">{page(k + 1)}</g>' for k in range(5)) + big(400, 110, 'look along the top row, then the bottom row', 28), TABLE)
def pchild(b='', s=1, x=0, y=0, rot=0): return g(circ(0, -78, 32, WHITE) + path('M-22,-48 L-96,-30 L-96,-6 L-26,-14 L-30,90 L-4,90 L0,40 L4,90 L30,90 L26,-14 L96,-6 L96,-30 L22,-48Z', WHITE) + b, x, y, s, rot)
tray = rect(30, 190, 360, 350, STEEL, 20) + rect(50, 210, 320, 310, '#e6eaf0', 12)
bag = path('M-50,-40 L-50,-80 Q-36,-96 -24,-80 L-24,-44 L24,-44 L24,-80 Q36,-96 50,-80 L50,-40 L60,80 L-60,80Z', '#dbeaf2')
news = rect(-56, -66, 112, 132, '#efece2', 2) + ''.join(thin(-44, k, 44, k, '#8f8f98', 3) for k in range(-30, 60, 14)) + rect(-44, -56, 88, 14, '#8f8f98', 0)
bleaf = path('M-80,30 Q-60,-60 80,-50 Q70,50 -80,30Z', GREEN) + thin(-78, 30, 70, -44, '#3f7a2c', 4)
put('setup.ch1.0', big(400, 70, 'What will you make the shield from?', 31) + tray + pchild(x=210, y=370, s=1.25) + big(210, 578, 'paper child, face down', 25) + g(bag, 500, 220, .9) + big(500, 324, 'plastic bag', 24) + g(news, 690, 210, .9) + big(690, 304, 'newspaper', 24) + g(bleaf, 500, 430, .8) + big(500, 510, 'leaf', 24) + g(tape, 680, 430, .9) + big(680, 510, 'tape', 24), TABLE)
shield = path('M-44,-118 Q0,-134 44,-118 L54,40 L-54,40Z', '#d8cfe8') + big(0, -20, '?', 62, TEAL)
put('setup.ch1.1', rect(200, 300, 420, 290, STEEL, 20) + rect(220, 318, 380, 254, '#e6eaf0', 12) + pchild(shield, .95, 410, 462) + g(path('M-46,-40 L46,-40 L36,44 L-36,44Z', BLUE), 560, 70, .9) + big(660, 80, 'water', 26, a='start') + hnd(400, 90, 180, 1.1) + ''.join(drop(x, y, .45) for x, y in ((370, 175), (410, 190), (445, 172), (385, 235), (430, 245), (350, 222))) + rect(110, 140, 34, 200, YEL, 2) + ''.join(thin(110, 150 + k * 20, 126, 150 + k * 20, INK, 2) for k in range(10)) + big(95, 250, '20 cm', 27, a='end').replace('x="95"', 'x="98"') + big(690, 440, 'your', 26) + big(690, 472, 'shield', 26), TABLE)
put('setup.ch1.2', rect(180, 110, 440, 460, STEEL, 20) + rect(200, 130, 400, 420, '#e6eaf0', 12) + pchild(x=400, y=350, s=1.7) + big(400, 232, '?', 50, TEAL) + big(400, 370, '?', 60, TEAL) + thin(435, 218, 640, 200, INK, 3) + big(700, 208, 'head', 28) + thin(440, 360, 640, 360, INK, 3) + big(700, 370, 'back', 28) + big(400, 70, 'Are they dry?', 32), TABLE)
idea = [('a cape', path('M-44,-118 Q0,-134 44,-118 L64,50 L-64,50Z', '#dbeaf2')), ('leaves like roof tiles', ''.join(el(-26 + (k % 2) * 52, 34 - (k // 2) * 44, 34, 30, GREEN) for k in range(8))), ('a cap with a long flap', path('M-40,-124 Q0,-140 40,-124 L34,-60 L40,46 L-40,46 L-34,-60Z', ORG) + path('M-34,-60 Q0,-48 34,-60', w=3))]
put('setup.ch1.3', big(400, 70, 'Three other ideas', 32) + ''.join(pchild(p, 1.05, 135 + k * 265, 320) + big(135 + k * 265, 478, n, 23) for k, (n, p) in enumerate(idea)), '#f7e0b0')
put('setup.g1.2', grid(140, 130, [(260, 'player 1'), (260, 'player 2')], [' ', ' '], 120, 80).replace(thin(140, 330, 660, 330, INK, 3), '') + pencil(600, 520, -150) + big(400, 80, 'Who has the most points?', 32), TABLE)

# flashcards
put('term.5', raincoat(400, 320, 2.1) + ''.join(drop(x, y, .7) for x, y in ((180, 130), (620, 130), (240, 220), (570, 230), (330, 250), (470, 320), (340, 400), (460, 470), (190, 400), (640, 420), (300, 90), (520, 90))), '#dbe7ef')
def cleaf(x, y, s, rot): return g(path('M0,40 Q-60,30 -66,-16 Q-36,-8 -26,-14 Q-26,-56 0,-74 Q26,-56 26,-14 Q36,-8 66,-16 Q60,30 0,40Z', GREEN) + thin(0, 40, 0, -50, '#3f7a2c', 3), x, y, s, rot)
put('term.26', path('M400,590 Q390,380 400,120', w=11, col='#5f7a35') + path('M397,470 Q270,450 240,380', w=8, col='#5f7a35') + path('M397,420 Q560,400 580,320', w=8, col='#5f7a35') + path('M397,530 L320,500', w=6, col='#5f7a35') + path('M397,500 L500,475', w=6, col='#5f7a35') + path('M396,290 L318,262', w=6, col='#5f7a35') + path('M396,240 L480,206', w=6, col='#5f7a35') + cleaf(300, 480, 1.1, -40) + cleaf(520, 450, 1.2, 40) + cleaf(300, 230, 1, -30) + cleaf(500, 180, 1, 40) + boll(400, 130, 1.15) + boll(240, 310, 1) + boll(580, 250, 1))
put('term.29', leafm(400, 350, 2) + worm(400, 300, 2) + big(400, 580, 'on a mulberry leaf', 30))
put('term.32', rect(-10, 430, 820, 180, '#a9cf78', 0) + sheep(430, 310, 2), SKY)
put('term.34', f'<g transform="translate(140 270)">{pump(0, 0, 1.2)}</g>' + barrow(250, 280, 315, 280, INK, 8) + factory(410, 290, 1.2) + barrow(510, 280, 575, 280, INK, 8) + raincoat(675, 280, 1) + big(140, 440, 'oil', 29) + big(410, 440, 'factory', 29) + big(675, 440, 'raincoat', 29))

if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k, v in D.items(): open(os.path.join(o, k + '.svg'), 'w').write(v)
    print(len(D))
