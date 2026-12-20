"""Code-drawn pictures for Science L4 units (molecules of life, light, magnets, materials, human nature).
python3 app/build/drawings_py/l45_h518.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
DARK, WOOD, WHITE = '#1b2140', '#d9b27c', '#ffffff'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def TW(x, y, s, a='middle'): return f'<text class="s" x="{x}" y="{y}" text-anchor="{a}" style="fill:#fff6e0;stroke:#1b2140">{s}</text>'
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1, rot=0): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * i / wlen + ph)) for i in range(0, int(L) + 1, step)]
def table(y=400): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{WOOD}"/>'
def sunb(x, y, r=40):
    return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 26), y + math.sin(a) * (r + 26), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd23f')
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%560}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def hexa(cx, cy, r, f='#ffd9a0', rot=0):
    pts = [(cx + r * math.cos(math.radians(60 * k + rot)), cy + r * math.sin(math.radians(60 * k + rot))) for k in range(6)]
    return poly([(round(x, 1), round(y, 1)) for x, y in pts], f)

# ---------- small objects, each drawn about the origin, roughly 120 x 90 ----------
def pencil(c=YEL): return sc(rect(-62, -9, 100, 18, c, 3) + poly([(38, -9), (62, 0), (38, 9)], '#f0d2a0') + poly([(54, -3), (62, 0), (54, 3)], INK) + rect(-72, -9, 12, 18, PINK, 3), 0, 0, 1, -18)
def ruler(w=130): return rect(-w / 2, -14, w, 28, '#f6d77a', 3) + ''.join(thin(-w / 2 + 10 + k * 10, -14, -w / 2 + 10 + k * 10, -6 - (4 if k % 5 == 0 else 0) + 0, INK, 2) for k in range(int((w - 20) / 10) + 1))
def tape(): return circ(0, 0, 34, '#f2c94c') + circ(0, 0, 14, CREAM)
def paper(w=80, h=100, lines=True): return rect(-w / 2, -h / 2, w, h, WHITE, 3) + (''.join(thin(-w / 2 + 10, -h / 2 + 18 + k * 14, w / 2 - 10, -h / 2 + 18 + k * 14, '#b9c2d6', 2) for k in range((h - 24) // 14)) if lines else '')
def stack(): return rect(-30, -34, 80, 100, '#eee', 3).replace('<rect', '<rect transform="translate(8 -8)"', 1) + rect(-40, -40, 80, 100, WHITE, 3) + ''.join(thin(-30, -22 + k * 14, 30, -22 + k * 14, '#b9c2d6', 2) for k in range(5))
def notebook(c=BLUE): return rect(-45, -50, 90, 100, c, 5) + rect(-30, -32, 66, 70, WHITE, 3) + ''.join(circ(-45, -36 + k * 18, 4, INK) for k in range(5))
def torch(col=RED): return rect(-58, -14, 66, 28, col, 6) + poly([(8, -22), (46, -34), (46, 34), (8, 22)], STEEL) + poly([(46, -28), (70, -40), (70, 40), (46, 28)], '#fff2a8') + rect(-30, -20, 14, 6, YEL, 2)
def mirror(): return circ(0, -12, 36, '#dff1fb') + circ(0, -12, 24, '#fff') + rect(-8, 24, 16, 42, '#c99a4a', 5)
def book(c=BLUE, w=110, h=34): return rect(-w / 2, -h / 2, w, h, c, 4) + rect(-w / 2 + 6, -h / 2 + 5, w - 12, h - 10, WHITE, 2) + thin(-w / 2 + 6, 0, w / 2 - 6, 0, '#b9c2d6', 2)
def books(): return sc(book(BLUE), 0, 22) + sc(book(RED, 100), 4, -14)
def magnet(c=RED): return f'<path d="M-34,40 L-34,-4 A34,34 0 0 1 34,-4 L34,40" fill="none" stroke="{INK}" stroke-width="34" stroke-linejoin="round"/><path d="M-34,40 L-34,-4 A34,34 0 0 1 34,-4 L34,40" fill="none" stroke="{c}" stroke-width="26"/>' + rect(-47, 22, 26, 22, STEEL, 2) + rect(21, 22, 26, 22, STEEL, 2)
def flatmag(): return rect(-52, -26, 104, 52, '#4b5266', 5) + rect(-52, -26, 52, 52, RED, 5)
def nail(L=100): return thin(-L / 2 + 6, 0, L / 2, 0, INK, 9) + thin(-L / 2 + 6, 0, L / 2 - 2, 0, '#b0b6c3', 5) + rect(-L / 2 - 6, -12, 12, 24, '#b0b6c3', 3) + poly([(L / 2 - 4, -4), (L / 2 + 8, 0), (L / 2 - 4, 4)], INK)
def coin(): return circ(0, 0, 26, '#e3b341') + circ(0, 0, 17, '#f2cf6a')
def coins(): return sc(coin(), -22, 14) + sc(coin(), 22, 14) + sc(coin(), 0, -16)
def cup(c='#5fa8d8', fill=None): return path('M-32,-34 L32,-34 L26,34 L-26,34Z', c) + (rect(-28, -10, 56, 40, '#7cc4ee', 3, 'style="stroke-width:0"') if fill else '') + path('M32,-18 Q58,-18 56,6 Q54,24 28,22', 'none', 7)
def mug(): return rect(-34, -34, 60, 68, '#e8593b', 6) + path('M26,-16 Q52,-16 50,6 Q48,24 26,20', 'none', 7)
def spoon(): return el(-42, 0, 26, 16, STEEL) + rect(-16, -5, 78, 10, STEEL, 4)
def scissors(): return thin(-30, -30, 40, 30, INK, 7) + thin(-30, 30, 40, -30, INK, 7) + circ(-34, -28, 14, RED) + circ(-34, 28, 14, RED) + circ(0, 0, 4, YEL)
def string(c='#c98a4a'): return f'<path d="M-60,20 C-40,-40 -10,40 10,-10 S50,-30 60,10" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M-60,20 C-40,-40 -10,40 10,-10 S50,-30 60,10" fill="none" stroke="{c}" stroke-width="4.5" stroke-linecap="round"/>'
def knotstring(): return thin(-62, 0, 62, 0, INK, 6) + ''.join(circ(-50 + k * 25, 0, 6, '#c98a4a') for k in range(5))
def bowl(f='#e7a07a'): return path('M-52,-6 L52,-6 Q48,42 0,42 Q-48,42 -52,-6Z', f)
def jug(): return path('M-30,-40 L26,-40 L34,40 L-38,40Z', '#9fd3ee') + path('M26,-30 Q54,-30 52,-4 Q50,20 32,18', 'none', 6) + rect(-34, 8, 66, 32, '#7cc4ee', 2, 'style="stroke-width:0"')
def glass(w='#7cc4ee', fill=True): return path('M-26,-40 L26,-40 L20,40 L-20,40Z', '#e6f4fb') + (path('M-23,-6 L23,-6 L20,40 L-20,40Z', w, 0, None, 'style="stroke-width:0"') if fill else '')
def glassdrop(col): return path('M-26,-40 L26,-40 L20,40 L-20,40Z', '#e6f4fb') + path('M-23,-6 L23,-6 L20,40 L-20,40Z', col, extra='style="stroke-width:0"')
def kscale(): return rect(-52, 8, 104, 36, '#b9c2d6', 6) + el(0, 4, 40, 10, STEEL) + rect(-24, 20, 48, 14, '#cfe8a8', 3) + T(0, 33, '0.0', 's').replace('class="s"', 'class="s" style="font-size:14px"')
def ball(c=RED): return circ(0, 0, 30, c) + f'<path d="M-24,-18 Q0,0 -24,18 M24,-18 Q0,0 24,18" fill="none" stroke="#fff6e0" stroke-width="3"/>'
def tubec(): return rect(-48, -26, 96, 52, '#d9b27c', 4) + el(48, 0, 12, 26, '#a9794a') + ''.join(thin(-30 + k * 28, -26, -30 + k * 28, 26, '#b58a52', 2) for k in range(3))
def lens(): return circ(-10, -12, 34, '#dff1fb') + circ(-10, -12, 24, '#fff') + thin(14, 12, 54, 44, INK, 12) + thin(14, 12, 54, 44, '#8a5a2b', 6)
def specs(): return circ(-26, 0, 22, '#e6f4fb') + circ(26, 0, 22, '#e6f4fb') + thin(-4, -4, 4, -4, INK, 4) + thin(-48, -4, -64, -14, INK, 4) + thin(48, -4, 64, -14, INK, 4)
def watch(): return circ(0, 0, 36, WHITE) + thin(0, 0, 0, -22, INK, 4) + thin(0, 0, 16, 8, INK, 4) + ''.join(thin(*pp(0, 0, 28, k * 90, 33), col=INK, w=3) if False else '' for k in range(4)) + rect(-8, -50, 16, 12, STEEL, 3)
def pp(cx, cy, r, d, r2=None): a = math.radians(d); return (cx + r * math.sin(a), cy - r * math.cos(a))
def matchbox(): return rect(-40, -24, 80, 48, '#e8593b', 4) + rect(-40, -24, 80, 14, '#f6c744', 4) + thin(-30, 14, 30, 14, '#3b2a1a', 3)
def matchboxes(): return sc(matchbox(), -22, 16, .75) + sc(matchbox(), 22, 16, .75) + sc(matchbox(), 0, -18, .75)
def tag(s, c='#fff'): return poly([(-44, -22), (28, -22), (48, 0), (28, 22), (-44, 22)], c) + circ(-30, 0, 4, INK) + T(6, 7, s, 's').replace('class="s"', 'class="s" style="font-size:16px"')
def tiffin(): return rect(-40, -44, 80, 26, STEEL, 6) + rect(-40, -16, 80, 26, '#e5e8ee', 6) + rect(-40, 12, 80, 26, STEEL, 6) + path('M-30,-44 Q0,-76 30,-44', 'none', 6)
def beans(): return ''.join(el(x, y, 9, 6, '#a9794a', r) for x, y, r in ((-24, -10, 20), (0, -16, -20), (24, -8, 10), (-12, 10, -10), (14, 14, 30), (-34, 14, 0), (36, 20, -20)))
def card(w=90, h=60, s=None): return rect(-w / 2, -h / 2, w, h, WHITE, 4) + (T(0, 7, s, 's').replace('class="s"', 'class="s" style="font-size:16px"') if s else ''.join(thin(-w / 2 + 10, -h / 2 + 14 + k * 11, w / 2 - 10, -h / 2 + 14 + k * 11, '#8f98ad', 2) for k in range(4)))
def cell(): return rect(-14, -40, 28, 80, '#f2a516', 5) + rect(-8, -50, 16, 12, STEEL, 2) + thin(0, -30, 0, -18, INK, 3) + thin(-6, -24, 6, -24, INK, 3)
def wire(c=RED): return f'<path d="M-60,10 C-30,-40 0,50 30,0 S50,-20 60,0" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M-60,10 C-30,-40 0,50 30,0 S50,-20 60,0" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>'
def led(c=RED): return path('M-18,10 L-18,-14 A18,18 0 0 1 18,-14 L18,10Z', c) + rect(-24, 10, 48, 6, c, 2) + thin(-8, 16, -8, 46, INK, 4) + thin(8, 16, 8, 46, INK, 4)
def motor(): return rect(-40, -26, 70, 52, '#8f98ad', 8) + rect(30, -5, 34, 10, STEEL, 2) + thin(-40, -8, -62, -26, RED, 5) + thin(-40, 8, -62, 26, INK, 5)
def disc(): return circ(0, 0, 44, '#dfe6f2') + circ(0, 0, 30, '#c9a8f0') + circ(0, 0, 12, CREAM)
def band(): return f'<ellipse cx="0" cy="0" rx="40" ry="26" fill="none" stroke="{INK}" stroke-width="14"/><ellipse cx="0" cy="0" rx="40" ry="26" fill="none" stroke="#f28c28" stroke-width="7"/>'
def chair(): return rect(-30, -50, 60, 56, '#c99a4a', 6) + rect(-30, 6, 60, 12, '#a9794a', 3) + thin(-24, 18, -24, 50, INK, 6) + thin(24, 18, 24, 50, INK, 6)
def sticker(): return circ(0, 0, 18, RED)
def clip(): return f'<path d="M-30,-20 L30,-20 A12,12 0 0 1 30,4 L-20,4 A8,8 0 0 1 -20,-12 L22,-12" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><path d="M-30,-20 L30,-20 A12,12 0 0 1 30,4 L-20,4 A8,8 0 0 1 -20,-12 L22,-12" fill="none" stroke="{STEEL}" stroke-width="3.5" stroke-linecap="round"/>'
def clips(): return sc(clip(), 0, -14, .8) + sc(clip(), 6, 22, .8, 6)
def phone(): return rect(-26, -50, 52, 100, DARK, 10) + rect(-20, -38, 40, 70, '#8fd0ee', 3) + circ(0, 41, 4, STEEL)
def remote(): return rect(-24, -52, 48, 104, '#4b5266', 10) + ''.join(circ(-8 + (k % 2) * 16, -26 + (k // 2) * 20, 6, c) for k, c in enumerate((RED, YEL, GREEN, BLUE, '#fff', RED))) + rect(-6, -60, 12, 8, '#8a1f1f', 2)
def flower(): return thin(0, 10, 0, 60, '#3f8f3a', 7) + ''.join(el(math.cos(a) * 24, math.sin(a) * 24 - 14, 16, 11, PINK, math.degrees(a)) for a in [k * math.pi / 3 for k in range(6)]) + circ(0, -14, 11, YEL)
def pencils3(): return sc(pencil(RED), 0, -22, .8, 0) + sc(pencil(BLUE), 0, 4, .8, 0) + sc(pencil(GREEN), 0, 30, .8, 0)
def pens(): return ''.join(sc(rect(-44, -7, 78, 14, c, 4) + rect(34, -7, 14, 14, INK, 3), 0, -24 + k * 26, .85, -6 + k * 5) for k, c in enumerate((INK, RED, GREEN)))
def pen(c=RED): return sc(rect(-44, -7, 78, 14, c, 4) + rect(34, -7, 14, 14, INK, 3), 0, 0, 1.1, -14)
def glue(): return rect(-14, -40, 28, 70, '#8fd0ee', 6) + rect(-8, -52, 16, 14, ORG, 3) + T(0, 8, 'GLUE', 's').replace('class="s"', 'class="s" style="font-size:11px"')
def bottle(c=RED): return rect(-16, -20, 32, 56, c, 8) + rect(-8, -38, 16, 18, WHITE, 3)
def mound(c=WHITE, dots=True): return path('M-56,34 Q-20,-44 0,-44 Q20,-44 56,34Z', c) + (''.join(dot(x, y, 2.5, '#c9bfa5') for x, y in ((-10, -10), (12, -4), (-26, 14), (4, 12), (28, 18), (-6, 26))) if dots else '')
def plate(): return el(0, 12, 66, 22, STEEL) + el(0, 8, 48, 13, '#e5e8ee')
def thali(): return el(0, 10, 62, 24, STEEL) + el(0, 4, 50, 15, '#e5e8ee')
def lemon(): return el(0, 0, 32, 24, '#f7e04a', -12)
def cloth(c='#d8a0d8'): return path('M-56,-24 Q-28,-38 0,-24 T56,-24 L56,26 Q28,40 0,26 T-56,26Z', c)
def sack(): return path('M-40,-30 Q-40,-44 0,-44 Q40,-44 40,-30 L48,40 L-48,40Z', '#e8d8b0') + T(0, 14, 'rice', 's')
def whisk(): return rect(-44, -7, 40, 14, '#8a5a2b', 4) + ''.join(el(24, 0, 34, 6 + k * 8, 'none') for k in range(3)).replace('class="o"', 'class="o n"')
def cardboard(): return rect(-52, -36, 104, 72, '#c99a4a', 3) + ''.join(thin(-40, -20 + k * 14, 40, -20 + k * 14, '#a9794a', 2) for k in range(4))
def thread(): return circ(0, 0, 26, '#f4a6b8') + circ(0, 0, 10, CREAM) + wl([(-26, 8), (-52, 26), (-64, 20)], '#f4a6b8', 4)
def skewer(): return thin(-60, 0, 60, 0, INK, 7) + thin(-60, 0, 60, 0, '#c99a4a', 3.5)
def window(): return rect(-48, -48, 96, 96, '#bfe3f5', 4) + thin(0, -48, 0, 48, INK, 4) + thin(-48, 0, 48, 0, INK, 4)
def scarf(c='#e8593b'): return cloth(c)
def tray(): return rect(-52, -24, 104, 48, STEEL, 8) + rect(-44, -16, 40, 32, '#e5e8ee', 6) + rect(4, -16, 40, 32, '#e5e8ee', 6)
def tally(): return rect(-46, -36, 92, 72, WHITE, 3) + ''.join(thin(-34, -20 + k * 14, 34, -20 + k * 14, '#8f98ad', 2) for k in range(4)) + ''.join(thin(-30 + k * 7, -24, -30 + k * 7, -12, INK, 2) for k in range(4)) + thin(-32, -12, -9, -24, INK, 2)
def tinbox(): return rect(-40, -26, 80, 52, STEEL, 8) + rect(-40, -26, 80, 14, '#e5e8ee', 6)
def paperstrip(): return rect(-44, -9, 88, 18, '#fff', 2) + thin(-34, 0, 34, 0, '#b9c2d6', 2)
def longstrip(): return rect(-64, -8, 128, 16, '#fff', 2) + thin(-54, 0, 54, 0, '#b9c2d6', 2)
def tubesp(): return sc(tubec(), 0, -14, .65) + sc(tubec(), 0, 22, .65)
def sunfilm(c='#f28c28'): return rect(-34, -24, 68, 48, c, 6, 'opacity="0.75"')
def sandmound(c='#e8d19a'): return mound(c, False)
def saltbowl(): return bowl('#e5e8ee') + path('M-34,-4 Q0,-34 34,-4Z', '#fff')
def cups5(): return ''.join(sc(path('M-20,-24 L20,-24 L16,24 L-16,24Z', '#5fa8d8'), -48 + k * 24, 0 if k % 2 == 0 else 18, .6) for k in range(5))

def flat(uid, key, ttl, items):
    n = len(items); cols = n if n <= 3 else 2 if n == 4 else 3 if n <= 6 else 4; rows = math.ceil(n / cols)
    cw, ch = 780 / cols, 480 / rows
    s = 1.5 if n <= 3 else 1.25 if n == 4 else 1.05 if rows == 2 else 0.9
    body = rect(10, 78, 780, 500, '#f3e1bd', 14) + title(ttl)
    for i, (ob, lab) in enumerate(items):
        r, c = divmod(i, cols); cx, cy = 10 + cw * (c + .5), 90 + ch * (r + .5) - 14 * s
        body += sc(ob, cx, cy, s) + T(cx, cy + 74 * s, lab)
    put(uid, key, body)

# ---------- flat-lays ----------
U = 'sci.light.how-we-see.L4'
flat(U, 'flow.e2', 'Near pencil, far pencil', [(longstrip(), 'paper strip, 1 m'), (tape(), 'tape'), (sc(pencil(), 0, -12) + sc(pencil(RED), 0, 16), '2 blunt pencils'), (chair(), 'chair'), (ruler(), 'ruler'), (notebook(), 'results table')])
flat(U, 'flow.a1', 'Hole in your hand', [(paper(), 'plain paper'), (tape(), 'tape'), (pencil(), 'pencil'), (notebook(), 'notebook')])
flat(U, 'flow.a2', 'How wide can you see?', [(stack(), '12 sheets'), (chair(), 'chair'), (string(), 'string, 1 m'), (pen(RED), 'red pen'), (sticker(), 'sticker or mark'), (pencil(), 'pencil'), (notebook(), 'results table')])
flat(U, 'flow.a3', 'Near point', [(card(100, 70), 'card, small writing'), (ruler(), 'ruler'), (pencil(), 'pencil'), (notebook(), 'results table')])
flat(U, 'flow.a4', 'A ruler at arm\'s length', [(ruler(), '30 cm ruler'), (knotstring(), 'tape measure'), (pencil(), 'pencil'), (notebook(), 'results table')])
flat(U, 'flow.p1', 'A bird in a cage', [(cardboard(), 'stiff card'), (sc(pencil(), 0, 0), 'pencil'), (mug(), 'mug or glass'), (pens(), 'felt pens'), (glue(), 'glue or tape'), (string(), 'string or wool'), (sc(paper(60, 80), 0, 0), 'notepad'), (pen(INK), 'pen')])
flat(U, 'flow.c1', 'Readable from the far end', [(sc(paper(), -10, 0) + sc(paper(), 10, 6), 'chart paper'), (pens(), 'thick pens'), (ruler(), 'ruler'), (knotstring(), 'string, knots'), (pencil(), 'pencil'), (notebook(), 'notebook')])
U = 'sci.light.invisible-light.L4'
flat(U, 'flow.a2', 'What would a bee draw?', [(flower(), 'a flower'), (paper(), 'paper'), (pencils3(), 'coloured pencils')])
flat(U, 'flow.ch1', 'Light round the corner', [(remote(), 'remote'), (phone(), 'phone, front camera'), (mirror(), 'hand mirror'), (books(), 'books'), (tape(), 'tape'), (ruler(), 'ruler'), (torch(), 'torch')])
U = 'sci.light.lasers.L4'
flat(U, 'flow.e1', 'The spreading spot test', [(torch(), 'LED torch'), (knotstring(), 'tape measure'), (string(), 'string'), (tape(), 'paper tape'), (tubesp(), 'paper tubes'), (sunfilm('#e8593b'), 'red wrapper')])
U = 'sci.light.living-light.L4'
flat(U, 'flow.a1', 'The little black windows', [(watch(), 'timer'), (paper(), 'paper'), (pencil(), 'pencil')])
flat(U, 'flow.a3', 'The crowd and the signal', [(bottle(GREEN), 'food colour'), (glassdrop('#cfe9f6'), '1 small glass'), (jug(), '1 big jug, 2 L'), (spoon(), 'tablespoon'), (glassdrop('#cfe9f6'), 'one more glass'), (cup(), 'half cup water')])
flat(U, 'flow.c1', 'The unforgeable flash', [(torch(), 'torch'), (torch('#4b5266'), 'second torch'), (sunfilm('#e8593b'), 'red film'), (paper(), 'paper'), (pencil(), 'pencil'), (watch(), 'watch')])
U = 'sci.light.refraction.L4'
flat(U, 'flow.e2', 'An eye that needs spectacles', [(lens(), 'hand magnifier'), (card(100, 70), 'white card'), (ruler(150), 'long ruler'), (specs(), 'short-sight specs'), (specs(), 'reading specs')])
flat(U, 'flow.p1', 'Two-lens telescope', [(specs(), 'reading specs +2'), (lens(), 'strong hand lens'), (tubesp(), 'two sliding tubes'), (tape(), 'strong tape'), (ruler(), 'ruler')])
U = 'sci.magnets.electricity-from-magnets.L4'
flat(U, 'flow.p1', 'A hand-turned generator', [(motor(), 'toy motor'), (led(), 'red LED'), (disc(), 'old CD or lid'), (pencil(), 'pencil'), (band(), '2 rubber bands'), (tape(), 'sticky tape'), (wire(), '2 clip leads'), (ruler(), 'ruler')])
flat(U, 'flow.ch1', 'A steadier light', [(motor(), 'toy motor'), (led(), 'red LED'), (thread(), 'thread'), (cardboard(), 'cardboard'), (whisk(), 'egg beater'), (paper(), 'paper'), (pencil(), 'pencil')])
U = 'sci.magnets.electromagnets.L4'
flat(U, 'flow.ch1', 'The scrap-yard crane', [(nail(), 'iron nail'), (wire(), 'wire, 2 m'), (cell(), '1.5 V cell'), (ruler(), 'ruler'), (tape(), 'tape'), (clips(), 'pins or clips'), (tray(), 'two plates')])
U = 'sci.magnets.magnets-and-materials.L4'
flat(U, 'flow.e2', 'The hanging V', [(magnet(), 'strong magnet'), (sc(nail(50), 0, -14) + sc(nail(50), 0, 14), '2 short nails'), (sc(nail(90), 0, -14) + sc(nail(90), 0, 14), '2 long nails'), (ruler(), '30 cm ruler'), (paper(), 'paper'), (bowl(), 'small bowl')])
flat(U, 'flow.a3', 'Two faces of a fridge magnet', [(flatmag(), 'fridge magnet'), (sc(plate(), 0, 0) + sc(clips(), 0, -8, .6), 'staples on plate'), (scissors(), 'scissors'), (pencil(), 'pencil'), (stack(), 'thin paper')])
flat(U, 'flow.a4', 'Magnet against the Earth', [(magnet(), 'strong magnet'), (nail(), 'steel nail'), (sc(cup(), 0, 0, .8) + thin(-24, -30, -24, -50, INK, 3), 'cup and thread'), (sack(), 'rice'), (spoon(), 'spoon'), (kscale(), 'kitchen scale'), (tape(), 'tape')])
flat(U, 'flow.c1', 'Lift the heaviest load', [(magnet(), 'flat magnet'), (nail(), 'steel nail'), (string(), 'thread'), (kscale(), 'kitchen scale'), (spoon(), 'tablespoon'), (tape(), 'tape')])
flat(U, 'flow.c2', 'The gentle gate', [(cardboard(), 'cardboard'), (tape(), 'tape'), (flatmag(), 'small magnet'), (clips(), 'paper clips'), (ruler(), 'ruler'), (scissors(), 'scissors')])
U = 'sci.materials.separating-mixtures.L4'
flat(U, 'flow.a1', 'Can we unmix it?', [(sc(plate(), 0, 6) + sc(sandmound(), -20, -10, .5) + sc(mound(), 22, -10, .5), 'sand and salt'), (glassdrop('#cfe9f6'), 'clear tumblers'), (cloth('#e7d8b8'), 'cloth or filter'), (glassdrop('#fff'), 'milk'), (lemon(), 'lemon or vinegar'), (sc(bowl('#e5e8ee'), 0, 0), 'baking soda'), (bottle('#cfe9f6'), 'vinegar'), (lens(), 'magnifier')])
flat(U, 'flow.p1', 'A salt pan on a windowsill', [(thali(), '2 steel thalis'), (jug(), '1 L water'), (saltbowl(), '6 tsp salt'), (skewer(), 'skewer'), (ruler(), 'mm ruler'), (lens(), 'magnifier')])
U = 'sci.materials.testing-materials.L4'
flat(U, 'flow.e2', 'The secret code test', [(cloth(), 'old soft cloth'), (scissors(), 'scissors'), (tag('Premium'), 'paper labels'), (tape(), 'tape or band'), (coin(), 'coin'), (scarf(), 'scarf')])
flat(U, 'flow.a3', 'The eight matchboxes', [(matchboxes(), '8 matchboxes'), (coins(), '40 coins'), (bowl(), 'bowl'), (paper(), 'paper'), (pencil(), 'pencil')])
flat(U, 'flow.p1', 'Our family test report', [(tally(), 'claim sheet'), (sc(tag('A'), -4, -22, .8) + sc(tag('B'), 4, 22, .8), 'secret code tags'), (cup(), 'medicine cup'), (paper(), 'paper'), (pencil(), 'pencil')])
flat(U, 'flow.c1', 'Steady hands', [(ball(), 'bouncy ball'), (tubec(), 'cardboard tube'), (tape(), 'masking tape'), (scissors(), 'scissors'), (paper(), 'paper'), (pencil(), 'pencil')])
U = 'sci.materials.using-materials.L4'
flat(U, 'flow.a3', 'Before plastic', [(paper(), 'paper'), (pencil(), 'pencil'), (phone(), 'camera or phone')])
U = 'sci.me-and-others.human-nature.L4'
flat(U, 'flow.e1', 'The extra tap test', [(tinbox(), 'steel box, tight lid'), (paperstrip(), 'folded paper strip'), (spoon(), 'steel spoon'), (tally(), 'tally sheet')])
flat(U, 'flow.e2', 'The sharing game', [(beans(), '10 chits or beans'), (tally(), 'tally sheet'), (pencil(), 'pencil')])
flat(U, 'flow.ch1', 'One tap, five households', [(cups5(), '5 cups as pots'), (phone(), 'phone timer'), (sc(paperstrip(), 0, -18) + sc(paperstrip(), 0, 18), '5 slips of paper'), (pencil(), 'pencil')])

# ---------- diagrams ----------
def beads(pts, step=19, r=8, cols=(RED, BLUE, GREEN, YEL, '#c07ae0')):
    segs, acc, res, k = [], 0.0, [], 0
    d = 0.0; nxt = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        while nxt <= d + L:
            t = (nxt - d) / L if L else 0
            res.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t)); nxt += step
        d += L
    body = wl(pts, INK, 3)
    for i, (x, y) in enumerate(res): body += circ(round(x), round(y), r, cols[i % len(cols)])
    return body
def cow(c='#fff', patch='#3b2a1a'):
    b = ''.join(rect(x, 18, 9, 34, c, 3) for x in (-38, -22, 20, 36)) + thin(52, -8, 66, 22, INK, 4)
    b += el(0, 0, 52, 30, c) + el(-14, -4, 14, 10, patch) + el(20, 8, 12, 9, patch)
    b += el(-62, -14, 20, 16, c) + el(-72, -8, 9, 6, PINK) + dot(-66, -20, 3) + poly([(-58, -28), (-50, -42), (-48, -26)], c) + thin(-64, -28, -68, -38, INK, 4)
    return b
def bubble(x, y, w, s, sub, tail=(0, 40)):
    return poly([(x - 14, y + 26), (x + 14, y + 26), (x + tail[0], y + tail[1] + 26)], WHITE) + el(x, y, w, 34, WHITE) + T(x, y + 6, s, 't') + T(x, y - 44, sub, 's')
def finger(): return path('M-20,-90 Q-24,-100 -2,-102 Q22,-100 20,-90 L18,40 L-18,40Z', '#e0a374') + path('M-10,-86 Q0,-92 10,-86', 'none', 3)

U = 'sci.life-chemistry.molecules-of-life.L4'
put(U, 'term.2', table(430) + el(250, 478, 200, 56, STEEL) + el(250, 470, 168, 40, '#e5e8ee') + sc(mound(), 180, 452, 1.5) + el(325, 445, 74, 26, '#e0b070') + ''.join(dot(x, y, 3.5, '#b5772f') for x, y in ((295, 442), (330, 436), (355, 448), (318, 454))) 
    + sc(bowl('#e7a07a'), 620, 462, 1.4) + sc(mound('#fff'), 620, 448, .8) + sc(rect(-8, -8, 16, 16, '#fff', 3), 606, 410, .7, 20) + sc(rect(-8, -8, 16, 16, '#fff', 3), 640, 414, .7, -15)
    + path('M110,270 V245 H700 V270', 'none') + thin(405, 245, 405, 218, INK, 4) + T(405, 200, 'carbohydrate', 't') + thin(180, 270, 180, 300, INK, 3) + thin(325, 270, 325, 300, INK, 3) + thin(620, 270, 620, 300, INK, 3)
    + T(180, 330, 'rice', 's') + T(325, 330, 'roti', 's') + T(620, 330, 'sugar', 's'))

pod = path('M80,250 Q300,170 560,240 Q300,330 80,250Z', '#6fae3f') + path('M110,250 Q300,205 530,243 Q300,296 110,250Z', '#e6efc4') + ''.join(circ(160 + k * 55, 250 - 4 * math.sin(k), 11, '#f4f8dc') for k in range(7))
strings = ''.join(wl(sine(540, 245 + k * 18, 200, 8, 70, k), '#c9b559', 6) for k in range(3)) + ''.join(wl(sine(110 + k * 40, 420 + k * 34, 480 - k * 20, 9, 90, k * 1.7), '#c9b559', 6) for k in range(4))
put(U, 'term.14', rect(40, 110, 720, 450, '#c99a4a', 14) + pod + strings + T(400, 170, 'fibre', 't') + arrow(400, 185, 400, 232) .replace('class="o"', 'class="o"') + arrow(470, 185, 640, 250) + arrow(330, 185, 280, 405))

fk = rect(-6, 0, 12, 150, STEEL, 4) + rect(-28, -44, 56, 52, STEEL, 6) + ''.join(rect(x, -90, 10, 56, STEEL, 3) for x in (-28, -9, 9, 18)[:3]) + rect(18, -90, 10, 56, STEEL, 3)
bcol = ('#e8593b', '#f28c28', '#f6c744', '#7ab648', '#2fa89a', '#4aa3df', '#5b5fd0', '#c07ae0', '#f4a6b8')
put(U, 'term.24', table(440) + el(190, 500, 170, 50, STEEL) + el(190, 494, 140, 36, '#e5e8ee') + sc(mound(), 150, 484, 1.2) + path('M200,490 Q230,462 270,476 Q282,500 240,508 Q205,510 200,490Z', '#e8b92e')
    + sc(fk, 560, 330, 1, 0) + ''.join(circ(526 + (k % 3) * 34, 194 - (k // 3) * 34 + 0, 16, bcol[k]) for k in range(9)) + T(400, 60, 'nine essential amino acids', 't')
    + f'<path class="o n" d="M300,470 C380,380 380,300 470,250" marker-end="url(#a)"/>' + T(190, 420, 'rice and dal', 's'))

chain_f = [(x, 160 + r * 38) if d else (x, 160 + r * 38) for r in range(5) for d in (1,) for x in ((100, 300) if r % 2 == 0 else (300, 100))]
chain_f = sum([[(100, 160 + r * 38), (290, 160 + r * 38)] if r % 2 == 0 else [(290, 160 + r * 38), (100, 160 + r * 38)] for r in range(5)], [])
tang = [(600 + 80 * math.sin(3 * t) + 35 * math.sin(7 * t), 245 + 85 * math.cos(2 * t) + 35 * math.sin(5 * t)) for t in [i * 0.06 for i in range(0, 105)]]
put(U, 'term.29', rect(24, 90, 362, 480, '#fff', 14) + rect(414, 90, 362, 480, '#fff', 14)
    + beads(chain_f, 17, 8) + path('M80,360 L310,360 L290,420 L100,420Z', '#4b5266') + rect(300, 372, 70, 14, '#4b5266', 4)
    + ''.join(path(f'M{x},500 Q{x - 12},470 {x},448 Q{x + 14},470 {x},500Z', ORG) for x in (130, 195, 260)) + T(205, 540, 'folded', 't')
    + beads(tang, 17, 8) + el(600, 455, 120, 44, STEEL) + path('M520,450 Q540,420 600,430 Q680,420 690,455 Q680,485 620,484 Q550,486 520,450Z', WHITE) + T(595, 548, 'denatured', 't'))

U = 'sci.light.colour.L4'
cl = '<defs><clipPath id="cr"><circle cx="330" cy="230" r="95"/></clipPath></defs>'
put(U, 'story.3', rect(130, 80, 540, 330, WHITE, 6) + ''.join(thin(130 + k * 54, 84, 130 + k * 54, 406, '#e3e6ee', 3) for k in range(1, 10)) + cl
    + circ(330, 230, 95, '#e8493b').replace('class="o"', 'style="stroke:none"') + circ(470, 230, 95, '#3fb35a').replace('class="o"', 'style="stroke:none"')
    + '<circle cx="470" cy="230" r="95" fill="#ffe94a" clip-path="url(#cr)"/>' + T(285, 236, 'red', 's') + T(515, 236, 'green', 's') + T(400, 236, 'yellow', 's')
    + ''.join(poly([(x - 38, 470), (x + 38, 470), (x + 30, 430), (x - 30, 430)], c) for x, c in ((300, '#e8593b'), (500, '#3fb35a'))) + ''.join(rect(x - 46, 470, 92, 40, '#4b5266', 6) for x in (300, 500)) + T(400, 560, 'two coloured lights on a white curtain', 's'))

U = 'sci.light.how-we-see.L4'
body = rect(60, 96, 680, 28, '#c99a4a', 4) + T(400, 82, 'wall', 's')
for ex, col, wx, nm in ((310, BLUE, 498, 'left eye sees it here'), (490, RED, 302, 'right eye sees it here')):
    body += f'<line x1="{ex}" y1="520" x2="{wx}" y2="124" stroke="{col}" stroke-width="5" stroke-dasharray="10 7"/>' + circ(wx, 124, 12, col)
body += circ(400, 330, 22, YEL) + T(470, 336, 'pencil', 's', 'start')
body += circ(310, 530, 34, WHITE) + circ(490, 530, 34, WHITE) + dot(311, 516, 12) + dot(489, 516, 12) + T(310, 590, 'left eye', 's') + T(490, 590, 'right eye', 's')
body += arrow(400, 190, 508, 190).replace('x2="508"', 'x2="512"') + arrow(400, 190, 292, 190) + T(400, 240, 'the jump', 't') + T(498, 154, 'left eye', 's', 'start').replace('x="498"', 'x="512"') + T(302, 154, 'right eye', 's', 'end').replace('x="302"', 'x="288"')
put(U, 'expl.7', body)
bars_ = ''.join(rect(100 + (k * 53) % 300, 120 + r * 34, 140 + (k * 37) % 160, 14, '#8f98ad', 7, 'style="stroke:none"') for r in range(12) for k in [r * 3 + 1])
bars_ += ''.join(rect(430 + (k * 41) % 120, 120 + r * 34, 120 + (k * 29) % 140, 14, '#8f98ad', 7, 'style="stroke:none"') for r in range(12) for k in [r * 5 + 2])
fl = '<defs><filter id="bl"><feGaussianBlur stdDeviation="4"/></filter><clipPath id="sh"><circle cx="400" cy="300" r="85"/></clipPath></defs>'
put(U, 'expl.10', rect(60, 90, 680, 440, WHITE, 12) + fl + f'<g filter="url(#bl)">{bars_}</g>' + circ(400, 300, 88, WHITE) + f'<g clip-path="url(#sh)">{bars_}</g>'
    + '<circle cx="400" cy="300" r="88" fill="none" stroke="#f6c744" stroke-width="7"/>' + '<text x="400" y="322" text-anchor="middle" style="font:700 40px sans-serif;fill:#1f2440;paint-order:stroke;stroke:#fff;stroke-width:10px">DEEP</text>' + T(400, 568, 'sharp: only a small spot', 's') + T(160, 150, 'blurred', 's'))

U = 'sci.light.invisible-light.L4'
put(U, 'term.45', stars(60) + sunb(110, 300, 55) + circ(690, 300, 60, '#3a86d9') + path('M650,270 Q680,250 700,275 Q690,300 660,296Z', '#5fae4a') + path('M700,320 Q730,320 735,345 Q710,360 695,340Z', '#5fae4a')
    + thin(190, 300, 622, 300, '#ffe14a', 8) + poly([(622, 286), (644, 300), (622, 314)], '#ffe14a') + TW(400, 262, 'space') + dashed([(200, 340), (610, 340)], '#fff6e0', 3) + TW(400, 378, 'a wide dark gap') + TW(110, 400, 'Sun') + TW(690, 400, 'Earth'), DARK)
bone = lambda x1, y1, x2, y2: f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#e9eef7" stroke-width="22" stroke-linecap="round"/>' + circ(x1, y1, 16, '#e9eef7').replace('class="o"', 'style="stroke:none"') + circ(x2, y2, 17, '#e9eef7').replace('class="o"', 'style="stroke:none"')
put(U, 'story.2', rect(100, 80, 600, 400, '#2a2f45', 16) + rect(124, 104, 552, 352, '#0e1a2e', 8) + rect(360, 480, 80, 50, '#4b5266', 4) + rect(290, 524, 220, 22, '#4b5266', 8)
    + bone(240, 150, 380, 360) + bone(310, 140, 440, 340) + ''.join(circ(x, y, r, '#c9d4e8').replace('class="o"', 'style="stroke:none"') for x, y, r in ((370, 395, 18), (415, 385, 18), (460, 380, 17), (400, 430, 15)))
    + '<polyline points="345,282 362,290 352,300 370,308" fill="none" stroke="#0e1a2e" stroke-width="4"/>' + TW(520, 150, 'X-ray') + T(620, 300, 'crack', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#0e1a2e"') + f'<line x1="590" y1="296" x2="378" y2="296" stroke="#fff6e0" stroke-width="3" stroke-dasharray="6 6"/>', '#dfe6f2')

U = 'sci.light.lasers.L4'
wv = lambda y: wl(sine(60, y, 680, 36, 120, math.pi / 2), BLUE, 6)
cx = [60 + 120 * k for k in range(1, 7)]
boot = lambda x: rect(x - 14, 380, 22, 60, '#7a4a2a', 5) + path(f'M{x-14},440 L{x+30},440 Q{x+34},470 {x+24},474 L{x-14},474Z', '#7a4a2a')
put(U, 'term.11', title('in step') + wv(160) + wv(270) + ''.join(thin(x - 120 + 120 - 0, 100, x, 500, 0) if False else f'<line x1="{x}" y1="100" x2="{x}" y2="480" stroke="{INK}" stroke-width="3" stroke-dasharray="6 8"/>' for x in [120 + 120 * k for k in range(0, 6)])
    + thin(40, 480, 760, 480, INK, 5) + ''.join(boot(x - 4) for x in [120 + 120 * k for k in range(0, 6)]))
put(U, 'term.32', sunb(130, 130, 50) + rect(150, 330, 520, 130, '#e0a374', 60) + el(310, 395, 66, 34, '#9a5a30') + el(500, 395, 66, 34, '#e0502e')
    + ''.join(wl([(x0 + t * (x1 - x0) / 40 + 7 * math.sin(t * .9) * (y1 - y0) / 220, y0 + t * (y1 - y0) / 40 - 7 * math.sin(t * .9) * (x1 - x0) / 220) for t in range(41)], '#7a3fc0', 4) for x0, y0, x1, y1 in ((190, 150, 300, 320), (220, 130, 480, 320), (170, 175, 330, 330))) + ''.join(poly([(x1 - 11, y1 - 14), (x1 + 11, y1 - 14), (x1, y1 + 2)], '#7a3fc0') for x1, y1 in ((300, 322), (480, 322), (330, 326)))
    + T(310, 500, 'tanned', 's') + T(500, 500, 'burnt', 's') + T(560, 120, 'ultraviolet', 't') + T(560, 160, 'from the Sun', 's'))
pits = ''.join(el(420 + k * 46, 300, 12, 8, '#4b5266') for k in range(7))
dots6 = ''.join(circ(110 + (k // 3) * 40, 330 + (k % 3) * 36 - 36, 11, '#e0b070') for k in range(6)) + ''.join(circ(250 + (k // 3) * 40, 330 + (k % 3) * 36 - 36, 11, '#e0b070') for k in range(0))
put('sci.light.lasers.L4', 'story.2', rect(40, 270, 280, 150, '#c99a4a', 8) + ''.join(circ(70 + (k // 3) * 44 + (k // 3 // 2) * 16, 310 + (k % 3) * 36, 10, '#f3d9a0') for k in range(12)) + sc(path('M-22,-90 L22,-90 L22,20 A22,22 0 0 1 -22,20Z', '#e0a374') + path('M-12,-6 Q0,-16 12,-6', 'none', 3), 112, 300, 1, 25) + T(180, 460, 'fingertip', 's')
    + circ(560, 300, 190, '#dfe6f2') + rect(380, 282, 360, 36, '#c9ced8', 3, 'style="stroke-width:0"') + pits + circ(420 + 46 * 3, 300, 22, '#fff5a0').replace('class="o"', 'style="stroke:none"') + dot(420 + 46 * 3, 300, 8, '#e8593b')
    + T(560, 150, 'zoomed in', 's') + T(560, 440, 'laser spot on pits', 's') + thin(320, 330, 380, 380, INK, 3))

U = 'sci.light.light-carries-messages.L4'
bursts = [(250, 262, 18), (290, 330, 24), (360, 395, 30), (420, 520, 38), (545, 580, 46), (610, 700, 52)]
put(U, 'term.9', stars(40) + rect(-10, 410, 820, 200, '#1d3a6b', 0) + ''.join(wl(sine(-10 + k * 30, 440 + (k % 3) * 40, 820, 6, 60, k), '#3a64a8', 3) for k in range(4))
    + rect(40, 330, 260, 14, '#8a5a2b', 4) + ''.join(rect(60 + k * 80, 330, 12, 90, '#8a5a2b', 3) for k in range(4))
    + rect(110, 214, 110, 116, '#5a6176', 10) + ''.join(rect(122, 228 + k * 18, 86, 8, '#f2c94c' if k % 2 else '#2a2f45', 2) for k in range(5)) + circ(165, 206, 14, STEEL) + thin(220, 270, 252, 250, INK, 7) + circ(256, 248, 9, RED)
    + ''.join(poly([(x0 + 18, 262 + 0 - h * .3), (x1, 262 - h), (x1, 262 + h), (x0 + 18, 262 + h * .3)], '#ffe14a') for x0, x1, h in ((230, 270, 8), (290, 330, 10), (350, 390, 14)) if False)
    + ''.join(poly([(x0, 274 - h // 3), (x1, 274 - h), (x1, 274 + h), (x0, 274 + h // 3)], '#ffe97a').replace('class="o"', 'style="stroke:none"') for x0, x1, h in ((235, 300, 12), (320, 360, 14), (380, 400, 16), (420, 540, 22), (560, 580, 26), (600, 700, 30)))
    + path('M670,400 L780,400 L760,440 L690,440Z', '#2a2f45') + rect(724, 330, 8, 70, INK, 2) + rect(704, 372, 36, 28, '#3b4260', 2) + dot(716, 385, 4, '#f2c94c') + T(400, 560, 'short and long flashes', 's'))
def morse2(x0, y, seq, gaps, c='#ffd84a'):
    x = x0; b = ''
    for ch, gp in zip(seq, gaps):
        w = 14 if ch == '.' else 46
        b += rect(x, y, w, 14, c, 7, 'style="stroke:none"'); x += w + gp
    return b
put(U, 'term.41', rect(40, 130, 520, 110, DARK, 10) + morse2(70, 178, '.-.-..-.', [20] * 8) + rect(40, 330, 520, 110, DARK, 10) + morse2(70, 378, '-..-.-..', [10, 36, 14, 8, 30, 12, 40, 10])
    + T(300, 100, 'same bits?', 't') + '<text x="600" y="300" text-anchor="middle" style="font:700 90px sans-serif;fill:#1f2440">?</text>' + sc(notebook(YEL), 690, 500, .8) + T(300, 480, 'neat or jumbled: same flashes', 's') )

U = 'sci.light.light-in-space.L4'
sky = '<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2140"/><stop offset=".6" stop-color="#7a3a5a"/><stop offset="1" stop-color="#f28c28"/></linearGradient></defs>'
bld = ''.join(rect(x, y, w, 600 - y, '#1c1a2e', 0) for x, y, w in ((0, 420, 140), (130, 380, 160), (280, 440, 120), (390, 400, 170), (550, 450, 120), (660, 390, 150)))
tanks = ''.join(rect(x, y, 34, 36, '#2e2b45', 6) + rect(x + 3, y - 8, 28, 10, '#2e2b45', 4) for x, y in ((40, 384), (200, 344), (430, 364), (700, 354)))
wins = ''.join(rect(x, y, 14, 18, '#ffd24a', 2, 'style="stroke:none"') for x, y in ((150, 440), (190, 470), (230, 440), (300, 480), (580, 480), (700, 450), (740, 490), (420, 470)))
put(U, 'story.0', sky + '<rect width="800" height="600" fill="url(#sk)"/>' + stars(25) + circ(560, 160, 62, '#5d6584').replace('class="o"', 'style="stroke:none"') + '<path d="M560,98 A62,62 0 0 0 560,222 A80,80 0 0 1 560,98Z" fill="#fff4c9" stroke="#1f2440" stroke-width="3"/>' + bld + tanks + wins + T(560, 260, 'thin crescent', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1b2140"') + T(740, 120, 'dim grey disc', 's', 'end').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1b2140"'))

U = 'sci.light.living-light.L4'
enz = '<path class="o" d="M150,300 C130,150 300,90 420,130 C560,90 680,170 650,300 C670,420 560,510 430,490 C330,510 260,500 220,450 C190,420 270,360 340,360 C390,340 340,290 300,310 C240,330 220,280 150,300Z" fill="#a98be0"/>'
lucif = hexa(362, 300, 26, '#ffe97a', 30) + hexa(409, 300, 26, '#ffe97a', 30) + circ(436, 275, 11, '#ffe97a') + circ(332, 330, 9, ORG)
put(U, 'term.2', enz + lucif + T(500, 330, 'enzyme', 't') + T(380, 400, 'luciferin', 't').replace('<text', '<text') + T(400, 80, 'a big curled molecule holds a small one', 's'))
def neuron(x, y, ang, L, d):
    if d == 0 or L < 14: return ''
    x2, y2 = x + L * math.cos(ang), y + L * math.sin(ang)
    return f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#7dff9a" stroke-width="{1.8 * d + 1:.0f}" stroke-linecap="round"/>' + neuron(x2, y2, ang - .5, L * .7, d - 1) + neuron(x2, y2, ang + .45, L * .7, d - 1)
nd = ''.join(neuron(400 + 40 * math.cos(a), 300 + 40 * math.sin(a), a, 90, 3) for a in (-2.6, -1.9, -1.2, 2.1, 2.9, 0.3))
put(U, 'term.19', '<defs><filter id="gl"><feGaussianBlur stdDeviation="9"/></filter></defs>' + f'<g filter="url(#gl)">{nd}<circle cx="400" cy="300" r="48" fill="#7dff9a"/></g>' + nd + circ(400, 300, 42, '#3ee06a') + circ(400, 300, 16, '#1b7a3a')
    + poly([(0, 40), (0, 110), (330, 280), (350, 230)], '#4aa3df').replace('class="o"', 'opacity=".45" style="stroke:none"') + TW(100, 70, 'blue light') + T(400, 440, 'GFP', 't').replace('class="t"', 'class="t" style="fill:#7dff9a;stroke:#0b1a14"') + TW(400, 480, 'nerve cell glowing green'), '#0b1a2e')

U = 'sci.light.what-is-light.L4'
put(U, 'term.0', rect(40, 60, 720, 480, '#e9e1d0', 10) + rect(70, 90, 240, 300, '#a9dcf5', 6) + thin(190, 90, 190, 390, INK, 5) + thin(70, 240, 310, 240, INK, 5) + sunb(120, 130, 28)
    + ''.join(thin(x0, y0, x0 + 280, y0 + 230, '#ffd84a', 6) for x0, y0 in ((60, 80), (110, 80), (60, 140), (60, 200), (60, 260)) if False)
    + ''.join(thin(x0, y0, x0 + 300, y0 + 250, '#ffb300', 5) for x0, y0 in ((160, 60), (230, 60), (300, 60), (100, 130), (100, 200)))
    + rect(60, 390, 280, 22, '#a9794a', 4) + path('M180,390 L172,300 L238,300 L230,390Z', STEEL) + el(205, 300, 33, 8, '#e5e8ee') + rect(40, 412, 720, 128, '#c99a4a', 0)
    + ''.join(wl([(205 + 18 * (k - 1) + 7 * math.sin(i / 5 + k), 280 - i * 2.2) for i in range(0, 26)], RED, 4) for k in range(3)) + T(205, 220, 'heat', 's') + T(520, 130, 'straight parallel sunbeams', 's') + T(400, 470, 'floor', 's'))
star = poly([(round(200 + (70 if k % 2 == 0 else 35) * math.cos(k * math.pi / 8)), round(210 + (70 if k % 2 == 0 else 35) * math.sin(k * math.pi / 8))) for k in range(16)], '#fff2a0')
put(U, 'term.13', stars(50) + star + wl(sine(300, 190, 440, 18, 12, 0, 2), '#c07ae0', 3) + wl(sine(300, 230, 440, 18, 12, 1, 2), '#c07ae0', 3) + TW(520, 150, 'gamma rays') + TW(520, 280, 'very short waves, tightly packed')
    + wl(sine(100, 440, 600, 36, 120, 0, 4), '#7dff9a', 6) + TW(400, 540, 'visible light: much longer waves'), DARK)
U = 'sci.magnets.compass-and-earth.L4'
put(U, 'story.3', rect(0, 0, 800, 600, '#e8d19a', 0) + ''.join(dot((k * 97) % 800, (k * 61) % 560 + 20, 3, '#c9b17a') for k in range(60)) + f'<circle cx="190" cy="320" r="90" fill="none" stroke="{INK}" stroke-width="40"/><circle cx="190" cy="320" r="90" fill="none" stroke="#a5522a" stroke-width="30"/>'
    + '<path class="o" d="M80,380 Q190,330 300,380 L300,420 L80,420Z" fill="#e8d19a"/>' + circ(580, 330, 130, STEEL) + circ(580, 330, 108, '#8fd0ee') + el(590, 345, 70, 30, '#4cae4a', -10) + thin(520, 330, 640, 330, INK, 5) + poly([(520, 330), (550, 322), (550, 338)], RED)
    + dashed([(300, 330), (500, 330)], INK, 3) + T(190, 200, 'rusty iron ring', 's') + T(190, 450, 'sand scraped aside', 's') + T(580, 500, 'needle on a leaf, in a tiffin box', 's') + T(400, 80, 'the needle swings towards the iron', 's'))
U = 'sci.magnets.electromagnets.L4'
nails = ''.join(f'<g transform="translate(400 310) rotate({k*17}) translate(120 0)">{thin(0, 0, 60 + (k % 3) * 10, 0, INK, 8)}{thin(0, 0, 60 + (k % 3) * 10, 0, "#b0b6c3", 4)}</g>' for k in range(21))
put(U, 'story.2', '<circle cx="400" cy="310" r="100" fill="none" stroke="#1f2440" stroke-width="64"/><circle cx="400" cy="310" r="100" fill="none" stroke="#3b3f52" stroke-width="54"/>' + nails + ''.join(dot(400 + 140 * math.cos(k * .7), 310 + 140 * math.sin(k * .7), 3, '#7a5a3a') for k in range(9)) + T(400, 90, 'ring magnet furred with nails', 't') + T(400, 540, 'and iron dust', 's'))
U = 'sci.materials.properties.L4'
put(U, 'story.3', rect(0, 480, 800, 120, '#c99a4a', 0) + path('M330,200 L360,200 L368,300 L380,480 L330,480Z', '#7fae4a') + path('M410,200 L440,200 L440,480 L388,480 L396,300Z', '#7fae4a') + ''.join(thin(372 + k * 6, 210 + k * 20, 380 + k * 5, 290 + k * 22, '#e8d9a8', 3) for k in range(3)) + ''.join(thin(x1, y, x2, y, INK, 5) for x1, x2, y in ((330, 440, 350), (330, 440, 420)))
    + poly([(300, 190), (500, 170), (500, 200), (300, 206)], '#d7dbe6') + rect(500, 168, 70, 34, '#8a5a2b', 6) + el(640, 100, 54, 38, '#9aa0ad') + f'<path class="o n" d="M610,140 C560,160 540,150 520,140" marker-end="url(#a)"/>'
    + T(400, 560, 'the split runs straight along the fibres', 's') + T(640, 170, 'stone', 's') + T(300, 150, 'knife', 's') + T(250, 400, 'bamboo', 's'))

U = 'sci.materials.testing-materials.L4'
marks = ''.join(rect(626, 240 + (k * 17) % 70 + k * 2, 68, 7, c, 2) for k, c in enumerate((RED, BLUE, GREEN, ORG, '#c07ae0') * 2))
put(U, 'expl.0', rect(0, 500, 800, 100, '#c99a4a', 0) + rect(620, 100, 80, 400, '#f6d77a', 4) + ''.join(thin(620, 110 + k * 20, 650 if k % 5 else 670, 110 + k * 20, INK, 2) for k in range(20)) + marks + sc(ball(RED), 300, 150, .9)
    + dashed([(300, 190), (300, 480)], INK, 3) + '<ellipse cx="300" cy="500" rx="40" ry="8" fill="#a9794a"/>' + T(400, 60, 'ten drops, ten different bounces', 't') + T(150, 180, 'finger', 's') + thin(190, 175, 260, 158, INK, 3) + T(150, 260, 'spin', 's') + thin(190, 255, 265, 170, INK, 3) + T(150, 420, 'dust', 's') + thin(190, 420, 270, 495, INK, 3) + T(150, 560, 'spot on the floor', 's', 'start').replace('x="150"', 'x="270"') + T(660, 540, 'wall ruler', 's'))
def pan(x, y, w, ex, ey): return thin(x - w // 2, y, ex, ey, INK, 3) + thin(x + w // 2, y, ex, ey, INK, 3) + el(x, y, w // 2 + 6, 10, STEEL)
U = 'sci.materials.using-materials.L4'
put(U, 'term.1', rect(385, 230, 30, 300, '#4b5266', 4) + rect(320, 520, 160, 26, '#4b5266', 6) + thin(130, 250, 670, 170, INK, 10) + circ(400, 210, 14, YEL)
    + pan(130, 380, 170, 130, 250) + pan(670, 300, 170, 670, 170) + rect(85, 330, 90, 40, STEEL, 3) + rect(625, 292, 90, 8, STEEL, 2)
    + T(130, 450, 'stronger, heavier', 's') + T(670, 370, 'lighter, weaker', 's'))
SKIN = '#e0a374'
def brailledots(x, y, pat, r=14, gap=44):
    b = ''
    for k in range(6):
        cx, cy = x + (k // 3) * gap, y + (k % 3) * gap
        b += (circ(cx + 2, cy + 3, r, '#a9794a').replace('class="o"', 'style="stroke:none"') + circ(cx, cy, r, '#f7e3b4')) if pat[k] else circ(cx, cy, r / 3, '#a9794a').replace('class="o"', 'style="stroke:none"')
    return b
put(U, 'term.2', table(440) + rect(80, 260, 350, 200, '#c99a4a', 10) + brailledots(130, 300, '111010', 14, 42) + brailledots(230, 300, '110110', 14, 42) + brailledots(330, 300, '100111', 14, 42) + sc(finger(), 200, 250, 1.1, 20)
    + rect(500, 300, 200, 160, '#4aa3df', 8) + rect(500, 300, 28, 160, '#2a6ea8', 4) + brailledots(580, 340, '111010', 10, 32) + brailledots(640, 340, '101101', 10, 32) + T(255, 500, 'raised dots on card', 's') + T(600, 500, 'the same dots on a book', 's'))
U = 'sci.making-things.paper.L4'
put(U, 'term.29', rect(90, 120, 340, 340, '#f3d9a0', 14) + brailledots(190, 190, '111011', 24, 80) + sc(finger(), 190, 170, 1.4, 12) + rect(520, 100, 220, 330, '#8f98ad', 12) + rect(540, 130, 80, 80, STEEL, 8) + rect(640, 130, 80, 80, STEEL, 8) + rect(540, 240, 80, 80, STEEL, 8)
    + circ(580, 170, 22, '#e5e8ee') + circ(680, 170, 22, '#e5e8ee') + brailledots(560, 258, '101000', 6, 18).replace('r="6"', 'r="6"') + T(260, 520, 'six raised dots', 't') + T(630, 480, 'lift button panel', 's'))
U = 'sci.me-and-others.human-nature.L4'
def dosa(f, rim, thick): return el(0, 0, 90, 60, rim) + el(0, -2, 80, 50, f) + ''.join(circ(x, y, 4 + (thick), '#fff6e0').replace('class="o"', 'style="stroke:#c9a46a;stroke-width:2"') for x, y in ((-30, -10), (10, 14), (30, -16), (-6, -22))) if thick else el(0, 0, 90, 60, rim) + el(0, -2, 80, 50, f) + ''.join(thin(x1, y1, x2, y2, '#b87a2a', 3) for x1, y1, x2, y2 in ((-50, 0, 40, -10), (-40, 18, 30, 20), (-30, -24, 30, -26)))
def tawa(x, f, thick): return sc(el(0, 0, 118, 80, '#3b3f4e') + rect(110, -8, 90, 16, '#8a5a2b', 6) + dosa(f, '#c99a4a' if thick else '#d6a24c', thick), x, 270)
put(U, 'term.18', tawa(120, '#f3e3b8', 4).replace('translate(120 270)', 'translate(120 270) scale(.68)') + tawa(375, '#e8b44a', 0).replace('translate(375 270)', 'translate(375 270) scale(.68)') + tawa(630, '#d38a2a', 0).replace('translate(630 270)', 'translate(630 270) scale(.68)')
    + T(150, 380, 'pale, thick', 's') + T(405, 380, 'golden, thinner', 's') + T(660, 380, 'crisp, thin', 's') + sc(bowl('#f3ece0'), 150, 450, 1.1) + el(150, 440, 46, 8, '#fffaf0') + sc(rect(-5, -4, 80, 8, STEEL, 4) + circ(-12, 0, 18, STEEL), 640, 450, 1) + '<ellipse cx="660" cy="446" rx="0" ry="0"/>'
    + T(150, 520, 'fermented batter', 's') + T(640, 500, 'ladle', 's') + arrow(120, 555, 680, 555) + T(400, 590, 'many cooks, many years', 't'))
fence = ''.join(rect(600, 120 + k * 0, 0, 0, 'none') for k in range(0)) + rect(596, 110, 14, 190, '#a9794a', 3) + rect(596, 470, 14, 100, '#a9794a', 3) + thin(603, 150, 603, 300, '#a9794a', 5) + thin(603, 470, 603, 560, '#a9794a', 5)
put(U, 'term.34', rect(0, 0, 800, 600, '#9bd36b', 0) + el(520, 400, 80, 46, '#c9a46a').replace('class="o"', 'style="stroke:#a9794a;stroke-width:3"') + ''.join(thin(x, y, x + 5, y - 14, '#4f9a3a', 3) for x in range(40, 560, 38) for y in (170, 270, 520))
    + sc(cow(), 160, 220, .9) + sc(cow('#c9a070', '#fff'), 330, 160, .8) + sc(cow('#fff', '#8a5a2b'), 230, 360, .9) + sc(cow('#3b2a1a', '#fff'), 400, 480, .85)
    + fence + sc(cow('#e8d0a8', '#8a5a2b'), 690, 400, .8) + sc(cow('#fff', '#3b2a1a'), 700, 515, .75) + sc(cow('#c9a070', '#3b2a1a'), 700, 255, .75) + rect(646, 338, 14, 76, '#a9794a', 2) + rect(560, 336, 90, 40, '#fff6e0', 4) + T(605, 365, 'grazing', 's').replace('class="s"', 'class="s" style="font-size:16px"') + T(400, 40, 'worn bare patch near the gate', 's'))
def tree_(x, y, s=1): return sc(path('M-20,0 L-14,-110 L14,-110 L20,0Z', '#8a5a2b') + circ(0, -150, 80, '#4cae4a') + circ(-60, -110, 50, '#5fbf4a') + circ(60, -110, 50, '#5fbf4a') + circ(0, -200, 50, '#5fbf4a'), x, y, s)
def bub2(x, y, s, sub): return el(x, y, 74, 36, WHITE) + poly([(x - 10, y + 32), (x + 12, y + 32), (x + 6, y + 56)], WHITE) + T(x, y + 8, s, 't') + T(x, y - 48, sub, 's')
put(U, 'expl.9', rect(0, 500, 800, 100, '#8bc34a', 0) + tree_(400, 540, 1.05) + bub2(130, 200, 'maram', 'Tamil') + bub2(670, 200, 'ped', 'Hindi') + bub2(120, 440, 'gachh', 'Bengali') + bub2(680, 440, 'tree', 'English'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
