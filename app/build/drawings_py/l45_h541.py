"""Code-drawn flat-lays and diagrams for Science L2 units (light, materials, order-chaos, rocks, plants, sky, sound, dimensions).
python3 app/build/drawings_py/l45_h541.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, leaf, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, WHITE, DK = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#ffffff', '#2a2f45'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=6, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def rot(body, x, y, a, s=1): return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">{body}</g>'
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sine(x0, y0, L, amp, wlen, ph=0, step=6): return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wlen) + ph)) for i in range(0, int(L) + 1, step)]
def waves(x, y, n=3, s=1, col=INK):
    return ''.join(f'<path d="M{x+k*14*s},{y-14*s} Q{x+k*14*s+9*s},{y} {x+k*14*s},{y+14*s}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linecap="round"/>' for k in range(n))
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 22), y + math.sin(a) * (r + 22), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def moon(x, y, r=40, full=True):
    b = circ(x, y, r, '#f4f1d8')
    if full: b += ''.join(circ(x + dx, y + dy, rr, '#cfcbb0').replace('class="o"', '') for dx, dy, rr in ((-12, -10, 9), (10, 6, 12), (-8, 16, 7), (14, -18, 6)))
    return b
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)

# ---------- props: each centred on 0,0 within about 150 x 110 ----------
def tumbler(): return poly([(-30, -50), (30, -50), (24, 50), (-24, 50)], STEEL) + thin(-16, -38, -13, 38, WHITE, 5) + el(0, -50, 30, 7, '#e6e9ef')
def plate(): return el(0, 8, 70, 38, STEEL) + el(0, 8, 48, 24, '#e6e9ef')
def bowl(f=STEEL, inner='#e6e9ef'): return path('M-62,-10 Q-60,52 0,52 Q60,52 62,-10Z', f) + el(0, -10, 62, 14, inner)
def spoon(): return el(-40, 0, 24, 15, STEEL) + rect(-18, -5, 70, 10, STEEL, 5)
def pencil(): return rect(-60, -9, 100, 18, YEL, 2) + poly([(40, -9), (66, 0), (40, 9)], '#f3d9b0') + poly([(58, -3), (66, 0), (58, 3)], DK) + rect(-68, -9, 14, 18, PINK, 3)
def paper(cols=0, rows=0, lines=3):
    b = rect(-48, -58, 96, 116, WHITE, 3)
    if cols:
        for k in range(1, cols): b += thin(-48 + k * 96 / cols, -58, -48 + k * 96 / cols, 58, INK, 2)
        for k in range(1, rows or 3): b += thin(-48, -58 + k * 116 / (rows or 3), 48, -58 + k * 116 / (rows or 3), INK, 2)
    else:
        for k in range(lines): b += thin(-32, -34 + k * 24, 32, -34 + k * 24, '#9aa', 3)
    return b
def torch(): return rect(-52, -14, 70, 28, RED, 6) + poly([(18, -14), (50, -30), (50, 30), (18, 14)], '#444b66') + el(50, 0, 6, 30, '#fff3b8')
def ruler():
    b = rect(-70, -14, 140, 28, '#f3d27a', 3)
    return b + ''.join(thin(-60 + k * 12, -14, -60 + k * 12, -4 if k % 2 else 2, INK, 2) for k in range(11))
def tape(): return circ(0, 0, 38, '#e8c86a') + circ(0, 0, 16, CREAM)
def scissors(): return thin(-40, -30, 40, 30, STEEL, 9) + thin(-40, 30, 40, -30, STEEL, 9) + circ(-48, -34, 12, RED).replace('fill="#e8593b"', 'fill="none" style="stroke-width:6"') + circ(-48, 34, 12, RED).replace('fill="#e8593b"', 'fill="none" style="stroke-width:6"')
def shoebox(win=False, lid=False):
    b = poly([(-70, -20), (70, -20), (60, 44), (-60, 44)], '#c98b4f') + rect(-76, -34, 152, 22, '#d9a066', 3)
    return sc(b + (rect(-30, -31, 60, 16, SKY, 2) if win else ''), 0, 0, .82)
def bottle(f='#9fd6e8', fill=0, label=None):
    b = path('M-20,-8 Q-20,-26 -9,-34 L-9,-50 L9,-50 L9,-34 Q20,-26 20,-8 L20,50 L-20,50Z', f'{f}')
    if fill: b += f'<rect x="-18" y="{50-fill}" width="36" height="{fill-2}" fill="#5fb4e6" opacity=".85"/>'
    return b
def jug(): return path('M-34,-40 L34,-40 L40,48 L-40,48Z', '#9fd6e8') + f'<rect x="-37" y="-6" width="74" height="52" fill="#5fb4e6" opacity=".85"/>' + path('M34,-30 Q64,-26 52,10', 'none')
def cup(water=True): return poly([(-30, -30), (30, -30), (24, 36), (-24, 36)], WHITE) + (f'<polygon points="-28,-8 28,-8 24,34 -24,34" fill="#5fb4e6" opacity=".85"/>' if water else '')
def coin(f='#e8c86a', r=18): return circ(0, 0, r, f) + circ(0, 0, r * .6, f).replace('class="o"', 'fill-opacity="0" stroke="#7a5b10" stroke-width="2"')
def string_coil(): return ''.join(f'<ellipse cx="0" cy="{k*5}" rx="{40-k*3}" ry="{20-k*1.5}" fill="none" stroke="#e8d6a8" stroke-width="5"/>' for k in range(-3, 4)) + f'<ellipse cx="0" cy="0" rx="40" ry="20" fill="none" stroke="{INK}" stroke-width="2" opacity=".4"/>'
def lemon(): return el(0, 0, 44, 32, '#f6e04a') + poly([(-44, 0), (-52, -3), (-50, 5)], '#f6e04a')
def lemon_half(): return circ(0, 0, 36, '#f6e04a') + circ(0, 0, 26, '#fff3a0').replace('class="o"', '') + ''.join(thin(0, 0, 24 * math.cos(a), 24 * math.sin(a), '#f6e04a', 3) for a in [k * math.pi / 4 for k in range(8)])
def potato(): return el(0, 0, 44, 32, '#c99a5e', -15) + dot(-12, -6, 3, '#8a6535') + dot(14, 6, 3, '#8a6535') + dot(2, 14, 3, '#8a6535')
def carrot(): return poly([(-56, -12), (50, 0), (-56, 12)], ORG).replace('class="o"', 'class="o"') + ''.join(thin(-30 + k * 24, -8 + k * 2, -24 + k * 24, 6, '#c8661a', 2) for k in range(3)) + el(-62, -6, 12, 8, GREEN, -30) + el(-64, 6, 12, 8, GREEN, 30)
def brinjal(): return path('M-52,-8 Q-50,-34 -10,-30 Q50,-24 52,6 Q50,30 -10,22 Q-50,16 -52,-8Z', '#6a3a8a') + el(-48, -10, 14, 12, GREEN)
def cucumber(): return el(0, 0, 56, 20, '#4a9a3a', -10) + ''.join(dot(-26 + k * 16, -8 + k * -2 + (k % 2) * 8, 2.5, '#cfe8a8') for k in range(4))
def palak(): return el(0, 0, 50, 34, '#3f9a3a', -20) + thin(-44, 12, 44, -12, '#bfe3a0', 3)
def tomato(): return circ(0, 4, 36, '#e8493b') + poly([(-14, -30), (0, -22), (14, -30), (4, -38), (-4, -38)], GREEN)
def onion(): return el(0, 6, 34, 34, '#c46f8a') + poly([(-8, -26), (0, -50), (8, -26)], '#d9b27a') + thin(0, -24, 0, 36, '#a85676', 2)
def cauli(): return ''.join(circ(-24 + (k % 3) * 24, -10 + (k // 3) * 22 + (k % 2) * 4, 18, '#f4f1e4') for k in range(6)) + el(0, 32, 40, 14, '#6fae4a')
def rajma_pile(n=8): return ''.join(el(-30 + (k % 4) * 20, -14 + (k // 4) * 24, 10, 7, '#a02a2a', 20 * (k % 3)) for k in range(n))
def dal(): return bowl('#fdf0c0') + ''.join(dot(-32 + (k % 5) * 16, -10 + (k % 3) * 2, 4, '#e8b020') for k in range(10))
def chana(): return ''.join(el(-30 + (k % 4) * 20, -14 + (k // 4) * 22, 9, 8, '#d9a860') for k in range(8))
def clay(): return el(0, 10, 40, 32, '#d9794a') + dot(-10, 0, 3, '#a85630')
def book(): return rect(-52, -42, 104, 84, '#4a7fc1', 4) + rect(-44, -42, 8, 84, '#2f5a95', 0) + thin(-20, -20, 36, -20, WHITE, 3)
def books(): return rect(-58, 10, 116, 26, '#4a7fc1', 3) + rect(-52, -16, 104, 26, '#e8593b', 3) + rect(-46, -42, 92, 26, '#7ab648', 3)
def mirror(): return circ(0, -8, 32, '#d6eef7') + rect(-7, 22, 14, 40, '#a9794a', 4) + thin(-14, -18, -4, -28, WHITE, 4)
def lamp():
    return poly([(-30, -50), (30, -50), (46, -6), (-46, -6)], '#f6c744') + rect(-5, -6, 10, 54, STEEL, 2) + el(0, 52, 36, 10, STEEL) + circ(48, 30, 8, RED)
def rubberband(): return '<ellipse cx="0" cy="0" rx="40" ry="22" fill="none" stroke="#e8593b" stroke-width="7"/><ellipse cx="0" cy="0" rx="40" ry="22" fill="none" stroke="#1f2440" stroke-width="1.5" opacity=".5"/>'
def foil(): return poly([(-50, -34), (50, -40), (56, 34), (-44, 40)], '#e4e8ee') + thin(-30, -20, 10, 20, WHITE, 4) + thin(10, -26, 34, 4, '#aab', 3)
def cloth(f='#f3e6d0'): return poly([(-50, -36), (50, -40), (54, 36), (-46, 40)], f) + ''.join(thin(-40, -20 + k * 14, 44, -22 + k * 14, '#d8c7a8', 2) for k in range(5))
def newspaper(): return rect(-52, -40, 104, 80, '#e8e6dc', 2) + rect(-42, -32, 36, 12, DK, 1) + ''.join(thin(-42 + (k % 2) * 48, -8 + (k // 2) * 14, -6 + (k % 2) * 48, -8 + (k // 2) * 14, '#888', 3) for k in range(6))
def butter(): return poly([(-50, -34), (50, -38), (54, 34), (-46, 38)], '#f6efd8')
def poly_bag(): return path('M-40,-44 L40,-44 L46,44 L-46,44Z', '#e3f4fa') + thin(-30, -30, -24, 30, WHITE, 4)
def cardboard(): return rect(-56, -32, 112, 64, '#c9a06a', 3) + thin(-56, -8, 56, -8, '#a9794a', 2)
def jar(): return rect(-30, -36, 60, 78, '#dff3fa', 8) + rect(-34, -48, 68, 14, '#6b6b78', 4)
def clip(): return '<path class="o n" d="M-26,-18 L26,-18 A10,10 0 0 1 26,2 L-18,2 A6,6 0 0 1 -18,-10 L20,-10" style="stroke-width:3.5;stroke:#5a5f72"/>'
def match_box(): return rect(-40, -22, 80, 44, '#c1442e', 4) + rect(-40, -4, 80, 8, '#f3d27a', 0)
def candle(): return rect(-12, -34, 24, 70, '#f6efd8', 3) + thin(0, -34, 0, -46, INK, 3)
def egg_tray(): return rect(-60, -20, 120, 44, '#cfc7b4', 6) + ''.join(el(-36 + k * 36, -4, 15, 11, '#a9a28e') for k in range(3))
def sponge(): return rect(-44, -26, 88, 52, '#f2d23a', 8) + ''.join(dot(-26 + (k % 4) * 17, -10 + (k // 4) * 20, 4, '#d9b020') for k in range(8))
def timer(): return circ(0, 0, 40, '#e8593b') + circ(0, 0, 28, WHITE) + thin(0, 0, 0, -20, INK, 4) + thin(0, 0, 12, 8, INK, 3)
def pillow(): return path('M-58,-30 Q0,-44 58,-30 Q66,0 58,30 Q0,44 -58,30 Q-66,0 -58,-30Z', '#cfe3f5')
def phone(): return rect(-24, -44, 48, 88, DK, 8) + rect(-18, -34, 36, 62, '#8fd0f0', 2) + circ(0, 36, 3, WHITE)
def clockface(): return circ(0, 0, 40, WHITE) + thin(0, 0, 0, -26, INK, 4) + thin(0, 0, 18, 10, INK, 3) + thin(0, -40, 0, -34, INK, 3) + dot(0, 0, 3)
def pot(plant=True):
    b = poly([(-34, -4), (34, -4), (26, 48), (-26, 48)], '#c9663a') + rect(-38, -16, 76, 16, '#d9794a', 3)
    return (thin(0, -16, 0, -48, GREEN, 5) + el(-16, -44, 18, 9, '#5fae4a', -25) + el(16, -50, 18, 9, '#5fae4a', 25) + b) if plant else b
def bindi(): return circ(0, 0, 8, '#c01a2a')
def moong(): return ''.join(thin(-24 + k * 16, 20, -24 + k * 16 + (k % 2) * 4, -10 - (k % 3) * 8, '#e8e6b0', 4) + dot(-24 + k * 16 + (k % 2) * 4, -12 - (k % 3) * 8, 4, GREEN) for k in range(4))
def tray(f='#7ab0d8'): return rect(-58, -10, 116, 48, f, 4)
def carton(): return rect(-56, -50, 112, 100, '#c9a06a', 4) + thin(-56, -22, 56, -22, '#a9794a', 3) + rect(-14, -22, 28, 10, '#a9794a', 1)
def tissuebox(): return rect(-50, -24, 100, 48, '#8fc4e6', 4) + el(0, -24, 22, 6, DK)
def pinsheet(): return rect(-58, -44, 116, 88, '#2a2f45', 3) + ''.join(dot(-36 + (k * 23) % 72, -26 + (k * 37) % 56, 1.5 + k % 3, '#fff6e0') for k in range(10))
def pin(): return circ(-16, 0, 8, RED) + thin(-8, 0, 42, 0, STEEL, 4)
def pencil_up(): return rot(pencil(), 0, -20, -90, .9) + el(0, 26, 34, 22, '#d9794a')
def beads(n=14): return f'<path d="M-62,-30 Q0,50 62,-30" fill="none" stroke="{INK}" stroke-width="2"/>' + ''.join(circ(-56 + k * (112 / (n - 1)), -26 + 76 * ((k / (n - 1)) * (1 - k / (n - 1))) * 1.0 * 1.0 / 1 * 0.45 * 4 / 4 * 1, 7, '#e8593b' if k % 2 else '#f6c744').replace('class="o"', 'class="o" style="stroke-width:2"') for k in range(n))
def lid(): return circ(0, 0, 30, '#c9ced8') + circ(0, 0, 22, '#e6e9ef')
def crayons(): return ''.join(rot(rect(-34, -6, 68, 12, c, 2), 0, -22 + k * 14, 0) for k, c in enumerate((RED, YEL, BLUE, GREEN)))
def dice(): return rect(-24, -24, 48, 48, WHITE, 8) + ''.join(dot(x, y, 4) for x, y in ((-12, -12), (12, 12), (0, 0), (-12, 12), (12, -12)))
def steel_tiffin(): return rect(-34, 12, 68, 34, STEEL, 4) + rect(-34, -22, 68, 34, STEEL, 4) + rect(-34, -52, 68, 30, STEEL, 4) + thin(40, -50, 40, 44, INK, 3)
def plastic_box(): return rect(-52, -20, 104, 56, '#e3f4fa', 8) + rect(-52, -30, 104, 14, '#9fd6e8', 4)
def salt(): return bowl(WHITE) + ''.join(rect(-24 + (k % 4) * 14, -26 + (k // 4) * 8, 8, 8, WHITE, 1) for k in range(8))
def rice(): return bowl('#e6e9ef') + ''.join(el(-28 + (k % 5) * 14, -22 + (k // 5) * 7, 5, 2.5, '#fffdf0', 20 * (k % 3)).replace('class="o"', '') for k in range(15))
def chalk(): return rot(rect(-30, -8, 60, 16, WHITE, 4), 0, -16, -20) + rot(rect(-30, -8, 60, 16, '#f4a6b8', 4), 0, 6, 12) + rot(rect(-30, -8, 60, 16, '#bfe3f5', 4), 10, 24, -8)
def slate(): return poly([(-60, 30), (60, 30), (46, -40), (-46, -40)], '#6b7280')
def stone(): return el(0, 0, 54, 34, '#9aa0ab', -8) + dot(-10, -6, 3, '#6b7280') + dot(16, 8, 3, '#6b7280')
def grind(): return el(0, 6, 62, 34, '#8b909a') + el(0, 2, 36, 16, '#6f7480')
def haldi_cup(): return poly([(-26, -28), (26, -28), (20, 32), (-20, 32)], WHITE) + f'<polygon points="-24,-6 24,-6 20,30 -20,30" fill="#f2c200"/>'
def dropper(): return rect(-8, -34, 16, 52, '#9fd6e8', 3) + el(0, -40, 12, 10, '#e8593b') + poly([(-4, 18), (4, 18), (0, 36)], '#9fd6e8')
def masala_box(): return circ(0, 0, 52, STEEL) + ''.join(circ(34 * math.cos(a), 34 * math.sin(a), 11, c) for a, c in zip([k * math.pi / 3 for k in range(6)], ('#d33', '#e8a020', '#9a6a2a', '#5fae4a', '#f6c744', '#6a3a2a'))) + circ(0, 0, 10, '#e6e9ef')
def clove(): return poly([(-8, 4), (8, 4), (0, -22)], '#7a4a2a') + circ(0, -26, 6, '#7a4a2a')
def cinnamon(): return rot(rect(-30, -8, 60, 16, '#a9612a', 8), 0, 0, -10)
def pepper(): return circ(0, 0, 9, '#2a2f45')
def jar_with_stem(): return rect(-34, -10, 68, 66, '#dff3fa', 8) + f'<rect x="-32" y="14" width="64" height="40" fill="#5fb4e6" opacity=".7"/>' + thin(0, 52, 0, -34, GREEN, 5) + el(-16, -30, 16, 8, '#5fae4a', -25) + el(16, -36, 16, 8, '#5fae4a', 25) + el(-14, -6, 14, 7, '#5fae4a', -20) + thin(0, 50, -14, 58, WHITE, 3) + thin(0, 50, 12, 58, WHITE, 3)
def sprig(): return thin(0, 40, 0, -26, GREEN, 5) + el(-14, -20, 14, 8, '#5fae4a', -25) + el(14, -26, 14, 8, '#5fae4a', 25) + el(-12, 2, 14, 8, '#5fae4a', -20) + el(12, 10, 14, 8, '#5fae4a', 20)
def window(): return rect(-52, -52, 104, 104, SKY, 4) + thin(0, -52, 0, 52, INK, 4) + thin(-52, 0, 52, 0, INK, 4)
def curtain(): return poly([(-40, -50), (40, -50), (30, 50), (-30, 50)], '#e8593b') + ''.join(thin(-24 + k * 16, -50, -18 + k * 14, 50, '#b8402a', 2) for k in range(4))
def switch(): return rect(-24, -34, 48, 68, '#f2efe6', 6) + rect(-8, -16, 16, 30, '#cfcbb8', 3)
def starcard(): return rect(-30, -30, 60, 60, WHITE, 3) + poly([(0, -22), (6, -6), (22, -6), (9, 4), (14, 20), (0, 10), (-14, 20), (-9, 4), (-22, -6), (-6, -6)], YEL)
def papercat(): return poly([(-26, 26), (-26, -10), (-16, -26), (-8, -10), (8, -10), (16, -26), (26, -10), (26, 26)], WHITE)

def fl(uid, key, items, cols, head=None, bgc='#f4ead2', scale=1.0):
    """tidy flat-lay: items = [(prop name or callable, label)], laid on a plain table in a grid."""
    rows = -(-len(items) // cols)
    top = 90 if head else 30
    ch = (580 - top) / rows
    cw = 800 / cols
    body = f'<rect x="14" y="14" width="772" height="572" rx="18" fill="{bgc}" stroke="{INK}" stroke-width="3"/>' + (title(head) if head else '')
    for i, (p, lab) in enumerate(items):
        r, c = divmod(i, cols)
        cx, cy = cw * (c + .5), top + ch * (r + .5)
        s = min(cw * .85 / 150, ch * .66 / 110, 1.35) * scale
        art = p()
        body += sc(art, cx, cy - 14, s) + T(cx, cy + 62 * s + 8, lab, 's')
    put(uid, key, body, '#fff6e0')

# ---------- more props ----------
def fork(): return rect(-60, -5, 70, 10, STEEL, 5) + ''.join(rect(8 + 0, -16 + k * 10, 42, 6, STEEL, 3) for k in range(3))
def strainer(): return path('M-44,-6 A44,44 0 0 0 44,-6Z', '#e6e9ef') + rect(44, -12, 30, 10, STEEL, 4).replace('x="44"', 'x="40"') + ''.join(dot(-24 + k * 16, 8 + (k % 2) * 10, 2.5) for k in range(4))
def holeplate(): return circ(0, 0, 46, '#f6efd8') + circ(-14, -8, 6, '#fff6e0') + circ(14, 8, 6, '#fff6e0')
def wallpiece(): return rect(-60, -46, 120, 92, '#efe3c8', 4)
def napkins(): return rect(-40, -34, 80, 68, '#fbf7f0', 3) + rot(rect(-40, -34, 80, 68, '#fbf7f0', 3), 4, 0, 8) + thin(-30, 0, 30, 0, '#dcd2bc', 2)
def thickcloth(): return cloth('#6b4a8a')
def toy(): return circ(0, 6, 28, YEL) + circ(-6, -30, 16, YEL) + poly([(2, -30), (22, -26), (2, -20)], ORG) + dot(-10, -34, 3)
def knife(): return rect(-60, -6, 56, 12, '#6b4a2a', 4) + poly([(-4, -8), (60, -2), (-4, 8)], '#e6e9ef')
def threebox(): return ''.join(rect(-60 + k * 42, -20 + (k % 2) * 6, 38, 46, '#e3f4fa', 5) + rect(-62 + k * 42, -26 + (k % 2) * 6, 42, 10, '#9fd6e8', 3) for k in range(3))
def turmeric(): return bowl('#f6f0e0') + el(0, -12, 40, 10, '#e8a800')
def zipbag(): return rect(-40, -44, 80, 88, '#eef8fb', 6) + rect(-40, -34, 80, 8, '#4aa3df', 2) + thin(-26, -10, -20, 28, WHITE, 4)
def feather(): return rot(el(0, 0, 56, 16, '#2a8f8a') + thin(-60, 0, 66, 0, INK, 3), 0, 0, -15)
def featherruler(): return ruler() + rot(el(0, 0, 40, 11, '#2a8f8a') + thin(-40, 0, 44, 0, INK, 2), 56, -26, -30) + rect(30, -16, 18, 8, '#e8c86a', 1)
def stringloop(): return f'<path class="o n" d="M-64,30 Q-20,-30 20,10 T64,-20" style="stroke:#c9a75a;stroke-width:5"/>' + circ(64, -20, 12, 'none').replace('fill="none"', 'fill="none"')
def strip(): return rect(-60, -10, 120, 20, WHITE, 2)
def chair(): return rect(-30, -16, 60, 12, '#c98b4f', 3) + rect(-30, -56, 8, 42, '#c98b4f', 2) + rect(-30, -56, 40, 8, '#c98b4f', 2) + rect(-28, -4, 8, 46, '#a9794a', 1) + rect(20, -4, 8, 46, '#a9794a', 1)
def papersheets(): return rect(-48, -42, 96, 84, WHITE, 3) + rot(rect(-48, -42, 96, 84, WHITE, 3), 6, 4, 6) + thin(-20, -10, 30, -10, '#9aa', 3)
def sheets_on_news(): return sc(newspaper(), -6, 6, 1.1) + sc(papersheets(), 8, -6, .8)
def plate_scatter(): return plate() + rajma_pile(8)
def plate_row(): return plate() + ''.join(el(-40 + k * 11, 8, 4.5, 6, '#a02a2a') for k in range(8))
def tumbler_beans(): return tumbler() + ''.join(el(-14 + (k % 3) * 14, -58 - (k // 3) * 6, 6, 5, '#a02a2a') for k in range(6))
def paperleaves(): return ''.join(el(-24 + k * 22, -10 + (k % 2) * 22, 22, 13, '#f6efd8', -30 + 25 * k) for k in range(4))
def clips(): return ''.join(sc(clip(), 0, -26 + k * 22, .9) for k in range(3))
def target(): return newspaper() + circ(0, 0, 26, 'none').replace('fill="none"', 'fill="none"') + circ(0, 0, 10, 'none')
def sil_flowerbowl(): return bowl('#e6e9ef')
def bowl_water(): return bowl() + el(0, -8, 56, 11, '#5fb4e6')
def towel(): return rect(-48, -34, 96, 68, '#e8b2c2', 4) + ''.join(thin(-48, -14 + k * 20, 48, -14 + k * 20, WHITE, 3) for k in range(2))
def jug_small(): return sc(jug(), 0, 0, .85)
def tissuetray(): return tray() + rect(-48, -22, 96, 30, '#fbf7f0', 4) + ''.join(dot(-36 + (k * 17) % 70, -16 + (k * 7) % 18, 3, '#6b4a2a') for k in range(9))
def shoebox_hole(): return shoebox() + el(60, 10, 8, 13, DK) + rect(-16, -20, 10, 46, '#e8c86a', 1)
def sprout_potato(): return potato() + thin(-10, -28, -14, -52, GREEN, 5) + thin(10, -28, 14, -52, GREEN, 5) + circ(-14, -54, 5, '#9bd36b') + circ(14, -54, 5, '#9bd36b')
def soilcup(): return cup(False) + f'<polygon points="-28,-6 28,-6 24,34 -24,34" fill="#6b4a2a"/>'
def cardstrips(): return ''.join(rect(-50, -28 + k * 16, 100, 12, '#c9a06a', 2) for k in range(4))
def moongcup(): return cup(False) + moong()
def boxwin(): return cardboard() + rect(-22, -22, 44, 30, SKY, 2)
def stackwhite(): return ''.join(rect(-46 + k * 3, -30 + k * 8, 92, 60, WHITE, 3) for k in range(3))
def pot_bindi(): return pot() + circ(-22, 18, 8, '#c01a2a')
def paper_days(): return paper(3, 4)
def songcard(f='#e8d7ff'): return rect(-48, -34, 96, 68, f, 8) + circ(-14, 12, 8, DK).replace('class="o"', 'class="o"') + thin(-8, 10, -8, -18, INK, 4) + thin(-8, -18, 14, -10, INK, 4)
def bottle_glass(): return bottle('#bfe0cf')
def bottle_half(): return bottle('#d6eef7', 28)
def bottle_rice(): return bottle('#d6eef7') + ''.join(dot(-10 + (k % 4) * 7, 40 - (k // 4) * 6, 3, '#fffdf0') for k in range(10))
def bottle_empty(): return bottle('#d6eef7')
def boxes_bands(): return ''.join(rect(-56 + k * 36, 22 - (k + 1) * 14, 34 + k * 6, 20 + (k + 1) * 14, '#c9a06a', 3) + thin(-56 + k * 36, 4, -22 + k * 36 + k * 6, 4, '#e8593b', 5) for k in range(3))
def bottles_water(): return ''.join(sc(bottle('#d6eef7', 14 + k * 14), -44 + k * 44, 0, .85) for k in range(3))
def bowls_spoon(): return sc(bowl(), -16, 6, .8) + sc(bowl(), 16, -12, .6) + sc(spoon(), 30, 34, .7)
def drum(): return poly([(-40, -20), (40, -20), (34, 30), (-34, 30)], '#c9663a') + el(0, -20, 40, 10, '#f4e1b0')
def veena(): return rot(el(-40, 8, 32, 26, '#b5651d') + rect(-14, 0, 90, 10, '#8a5a2b', 3) + circ(-40, 8, 8, '#2a2f45') + thin(-40, 0, 76, 4, '#fff6e0', 2) + circ(76, 5, 8, '#b5651d'), 0, 0, -12)
def tabla(): return poly([(-60, 30), (-60, -10), (-20, -10), (-20, 30)], '#c9663a') + el(-40, -10, 20, 7, '#f4e1b0') + path('M10,30 Q0,-10 20,-12 L58,-12 Q74,-10 64,30Z', '#b5651d') + el(40, -12, 22, 7, '#2a2f45')
def flute(): return rect(-64, -8, 128, 16, '#d9b060', 8) + ''.join(dot(-26 + k * 20, 0, 4, DK) for k in range(4)) + dot(-48, 0, 5, DK)
def boxdrum(): return rect(-50, -30, 100, 60, '#c9a06a', 4) + thin(-50, -8, 50, -8, '#e8593b', 5) + thin(-50, 8, 50, 8, '#e8593b', 5)
def bigcarton_label(): return carton()
def hooted(f): return f + waves(-6, -70, 3, .8)
def chair_unused(): return ''
def card_unused(): return ''
def slide_books(): return books() + poly([(-60, -40), (70, 30), (70, 38), (-60, -32)], '#c9a06a')
def match_coins(): return match_box() + circ(-14, -34, 10, '#e8c86a') + circ(14, -34, 10, '#e8c86a')
def knifeboard(): return rect(-64, -30, 128, 60, '#d9a066', 6) + sc(knife(), 0, 0, .9)
def cucumber_slices(): return ''.join(circ(-30 + k * 30, 0, 14, '#9bd36b') for k in range(3))
def potatoes2(): return sc(potato(), -26, 8, .8) + sc(potato(), 28, -10, .8)
def card_flat(): return rect(-56, -40, 112, 80, '#f0b8c8', 3)
def cut_shapes(): return circ(-26, 0, 20, '#f0b8c8') + rect(8, -20, 40, 40, '#f0b8c8', 2)
def stack100(): return rect(-30, -50, 60, 100, WHITE, 2) + ''.join(thin(-30, -46 + k * 6, 30, -46 + k * 6, '#c6c9d4', 1.5) for k in range(16))
def single_sheet(): return rect(-24, -10, 48, 60, WHITE, 2)
def cube_closed(): return rect(-28, -28, 56, 56, '#c9a06a', 3) + thin(-28, -10, 28, -10, '#a9794a', 2)
def cross_net(): return sc(''.join(rect(-18, -54 + k * 36, 36, 36, '#c9a06a', 0) for k in range(4)) + rect(-54, -18, 36, 36, '#c9a06a', 0) + rect(18, -18, 36, 36, '#c9a06a', 0), 0, 0, .7)
def coin_tower(): return ''.join(el(0, 44 - k * 4.5, 24, 6, '#e8c86a') for k in range(20))
def card_stack(): return ''.join(rect(-24, 44 - k * 5, 48, 5, WHITE, 1) for k in range(20))
def card_pile(): return ''.join(rot(rect(-24, -16, 48, 32, WHITE, 2), (k - 3) * 6, (k % 3) * 6, k * 25) for k in range(6))
def pulli(): return circ(0, 0, 36, '#4aa3df') + dot(-12, -6, 6, WHITE) + dot(12, -6, 6, WHITE) + dot(-12, -6, 3) + dot(12, -6, 3)
def tube_plate(): return rect(-24, -20, 48, 60, '#f6efd8', 4) + el(0, -22, 58, 14, STEEL)
def sheet_rolled(): return rot(rect(-40, -28, 80, 56, WHITE, 3), 0, 0, 0)

# ---------- flat-lays ----------
L = 'sci.light.'
fl(L + 'light-sources.L2', 'flow.old1', [(lamp, 'table lamp'), (switch, 'switch'), (mirror, 'hand mirror'), (pencil, 'pencil'), (lambda: paper(2, 3), 'dim | bright'), (curtain, 'curtain')], 3)
fl(L + 'shadows.L2', 'flow.c1', [(spoon, 'spoon'), (spoon, 'spoon'), (fork, 'fork'), (strainer, 'tea strainer'), (holeplate, 'plate, 2 holes'), (tape, 'cellotape'), (pencil, 'pencil'), (torch, 'torch'), (wallpiece, 'plain wall')], 3)
fl(L + 'transparent-opaque.L2', 'flow.c1', [(lambda: shoebox(True), 'shoebox'), (papercat, 'paper cat'), (newspaper, 'newspaper'), (napkins, 'paper napkins'), (cloth, 'thin cloth'), (thickcloth, 'thick cloth'), (foil, 'kitchen foil')], 4)
M = 'sci.materials.'
fl(M + 'natural-and-made.L2', 'flow.c1', [(lambda: shoebox(True), 'shoebox'), (toy, 'small toy'), (butter, 'butter paper'), (poly_bag, 'clear packet'), (lambda: paper(), 'white paper'), (lambda: bottle('#f6e08a'), 'oil bottle'), (cloth, 'thin white cloth'), (scissors, 'scissors'), (tape, 'tape'), (torch, 'torch')], 4)
fl('sci.microorganisms.microbes-everywhere.L2', 'flow.c1', [(potato, 'boiled potato'), (knife, 'clean knife'), (threebox, '3 clear boxes'), (salt, 'salt'), (lemon_half, 'lemon half'), (turmeric, 'turmeric'), (zipbag, 'zip bag')], 4)
fl('sci.mind.sense-of-self.L2', 'flow.c1', [(featherruler, 'feather on ruler'), (stringloop, 'string with loop'), (tape, 'sticky tape'), (feather, 'feather'), (strip, 'paper strip'), (chair, 'chair')], 3)
fl(M + 'properties.L2', 'flow.c1', [(lambda: shoebox(True), 'shoebox'), (lambda: paper(0, 0, 0) + ''.join(dot(-30 + (k * 19) % 60, -40 + (k * 31) % 80, 3, '#2a2f45') for k in range(8)), 'dotted paper'), (poly_bag, 'clear polythene'), (foil, 'foil'), (lambda: butter() + ''.join(thin(-44, -28 + k * 12, 44, -28 + k * 12, '#9aa', 1.5) + thin(-40 + k * 12, -34, -40 + k * 12, 34, '#9aa', 1.5) for k in range(6)), 'mosquito net'), (strainer, 'tea strainer'), (tape, 'tape'), (scissors, 'scissors'), (spoon, 'teaspoon'), (cup, 'cup of water'), (tray, 'tray')], 4)
fl(M + 'using-materials.L2', 'flow.c1', [(slide_books, 'card slide, books'), (match_coins, 'matchbox, coins'), (poly_bag, 'plastic sheet'), (foil, 'foil'), (newspaper, 'newspaper'), (butter, 'butter paper'), (candle, 'unlit candle'), (tape, 'tape'), (ruler, 'ruler')], 3)
O = 'sci.order-chaos.order-and-chaos.L2'
fl(O, 'flow.e2', [(haldi_cup, 'haldi water'), (dropper, 'dropper'), (sheets_on_news, 'paper on newspaper'), (ruler, '30 cm ruler'), (pencil, 'pencil')], 3)
fl(O, 'flow.a1', [(tumbler_beans, '10 rajma beans'), (plate_scatter, 'scattered heap'), (plate_row, 'neat row'), (paper, 'paper'), (pencil, 'pencil')], 3)
fl(O, 'flow.c1', [(paperleaves, 'paper leaves'), (clips, 'paper clips'), (scissors, 'scissors'), (target, 'newspaper target'), (crayons, 'crayons')], 3)
R = 'sci.planet-earth.rocks.L2'
fl(R, 'flow.c1', [(chalk, '5 chalk sticks'), (steel_tiffin, 'steel tiffin'), (plastic_box, 'plastic box'), (salt, 'salt crystals'), (rice, 'dry rice'), (cup, 'cup of water')], 3)
P = 'sci.plants.'
fl(P + 'plant-parts.L2', 'flow.e1', [(bowl_water, 'bowl of water'), (potato, 'potato'), (carrot, 'carrot'), (brinjal, 'brinjal'), (cucumber, 'cucumber'), (palak, 'palak leaf'), (chana, 'dry chana'), (spoon, 'spoon'), (towel, 'towel')], 3)
fl(P + 'plant-senses.L2', 'flow.p1', [(window, 'window'), (pot_bindi, 'pot, red bindi'), (phone, 'phone'), (paper_days, 'days table'), (pencil, 'pencil')], 3)
fl(P + 'plant-senses.L2', 'flow.c1', [(moongcup, 'young moong'), (paper, 'white paper'), (foil, 'foil'), (plate, 'steel plate'), (boxwin, 'box, window'), (tape, 'sticky tape'), (scissors, 'scissors')], 4)
fl(P + 'what-plants-need.L2', 'flow.p1', [(tissuetray, 'tray 1: rai seeds'), (tissuetray, 'tray 2: rai seeds'), (spoon, 'spoon'), (jug_small, 'jug of water'), (scissors, 'clean scissors')], 3)
fl(P + 'what-plants-need.L2', 'flow.c1', [(shoebox_hole, 'shoebox, hole, wall'), (sprout_potato, 'sprouting potato'), (soilcup, 'damp soil'), (scissors, 'scissors'), (tape, 'sticky tape'), (cardstrips, 'cardboard strips')], 3)
S = 'sci.sky.sun-moon-stars.L2'
fl(S, 'flow.e1', [(pinsheet, 'pinhole paper'), (pin, 'pin'), (pencil, 'pencil'), (torch, 'torch'), (stackwhite, '3 thin sheets'), (curtain, 'curtain'), (switch, 'switch')], 4)
fl(S, 'flow.a3', [(lambda: paper(3, 1), 'paper folded in 3'), (crayons, 'coloured pencils')], 2)
So = 'sci.sound.music.L2'
fl(So, 'flow.e2', [(phone, 'phone'), (clockface, 'clock, seconds hand'), (lambda: songcard('#cfe3ff'), 'slow lullaby'), (lambda: songcard('#ffd6d0'), 'fast dance song'), (paper, 'paper'), (pencil, 'pencil')], 3)
fl(So, 'flow.a4', [(bottle_glass, 'empty glass bottle'), (bottle_half, 'water to the middle'), (jug, 'jug of water')], 3)
fl(So, 'flow.p1', [(carton, 'big carton drum'), (boxdrum, 'small box drum'), (lambda: tissuebox() + thin(-50, -6, 50, -6, '#e8593b', 5), 'tissue box, band'), (bottle_rice, 'rice shaker'), (bottle_empty, 'empty bottle'), (tape, 'cellotape'), (crayons, 'crayons')], 4)
fl(So, 'flow.c1', [(boxes_bands, '3 boxes, bands'), (bottles_water, '3 bottles, water'), (bowls_spoon, 'steel bowls, spoon'), (tape, 'cellotape')], 2)
Sm = 'sci.sound.sound-moves.L2'
fl(Sm, 'flow.ch1', [(lambda: shoebox(), 'shoebox, lid'), (timer, 'wind-up timer'), (pillow, 'pillow cover'), (newspaper, 'newspaper'), (lambda: ''.join(circ(-30 + (k % 3) * 30, -18 + (k // 3) * 26, 15, '#fbf7f0') for k in range(6)), 'cotton wool'), (sponge, 'sponge'), (egg_tray, 'egg tray'), (tape, 'tape'), (scissors, 'scissors')], 3)
fl(Sm, 'flow.a1', [(tumbler, 'steel tumbler'), (spoon, 'steel spoon'), (rubberband, 'rubber band'), (lambda: plate() + ''.join(dot(-36 + (k % 5) * 18, -4 + (k // 5) * 20, 4, '#fffdf0') for k in range(10)), 'plate, rice')], 4)
D = 'sci.space-time.dimensions.L2'
fl(D, 'flow.e1', [(cucumber, 'cucumber'), (carrot, 'carrot'), (potatoes2, '2 potatoes'), (knifeboard, 'knife, board'), (papersheets, '2 blank sheets'), (pencil, 'pencil'), (plate, 'steel plate')], 4)
fl(D, 'flow.e2', [(card_flat, 'thin flat card'), (bowl, 'steel bowl'), (scissors, 'scissors'), (ruler, 'ruler'), (cut_shapes, 'cut circle, square')], 3)
fl(D, 'flow.a1', [(stack100, '100 sheets'), (single_sheet, 'one sheet'), (book, 'notebook'), (ruler, 'ruler'), (pencil, 'pencil')], 3)
fl(D, 'flow.a2', [(cube_closed, 'box, closed'), (cross_net, 'same box, flat'), (pencil, 'pencil'), (paper, 'paper'), (tape, 'sticky tape')], 3)
fl(D, 'flow.a3', [(coin_tower, '20 coins'), (card_stack, '20 cards, stacked'), (card_pile, 'cards, loose pile'), (ruler, 'ruler')], 4)
fl(D, 'flow.p1', [(lambda: paper() , 'big blank sheet'), (pencil, 'pencil'), (pulli, 'coin: Pulli')], 3)
fl(D, 'flow.c1', [(paper, 'flat sheet'), (tape, 'sticky tape'), (plate, 'steel plate'), (ruler, 'ruler'), (tube_plate, 'plate on tube')], 3)

# ---------- diagrams ----------
def rr(x, y, w, h, f, r=14): return rect(x, y, w, h, f, r)
def ell_o(cx, cy, rx, ry, f): return el(cx, cy, rx, ry, f)
def frame(x, y, w, h, f='#fffaf0'): return rect(x, y, w, h, f, 16)
def ar(x1, y1, x2, y2, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#a)"/>'
def fat(x1, y1, x2, y2, col=INK, w=6, hs=14):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - hs * math.cos(a), y2 - hs * math.sin(a)
    h = f'<polygon points="{x2},{y2} {bx - hs * .6 * math.sin(a):.1f},{by + hs * .6 * math.cos(a):.1f} {bx + hs * .6 * math.sin(a):.1f},{by - hs * .6 * math.cos(a):.1f}" fill="{col}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
    return f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' + h
def hare(x, y, s=1, f=GREY, o=True):
    cl = 'o' if o else 'o n'
    b = f'<ellipse class="{cl}" cx="{x}" cy="{y}" rx="{34*s}" ry="{22*s}" fill="{f}"/>' + f'<circle class="{cl}" cx="{x+34*s}" cy="{y-14*s}" r="{14*s}" fill="{f}"/>'
    b += f'<ellipse class="{cl}" cx="{x+30*s}" cy="{y-44*s}" rx="{5*s}" ry="{22*s}" fill="{f}" transform="rotate(-8 {x+30*s} {y-44*s})"/>' + f'<ellipse class="{cl}" cx="{x+42*s}" cy="{y-44*s}" rx="{5*s}" ry="{22*s}" fill="{f}" transform="rotate(12 {x+42*s} {y-44*s})"/>'
    return b + f'<circle class="{cl}" cx="{x-36*s}" cy="{y-2*s}" r="{8*s}" fill="{f}"/>'

# --- how we know
HK = 'sci.how-we-know.asking-questions.L2'
road = 'M60,300 L140,276 L200,300 L260,274 L330,302 L400,278 L460,302 L540,276 L610,300 L680,276 L740,300 L740,470 L60,470Z'
sole_teeth = 'M90,196 L710,196 L710,250 ' + ' '.join(f'L{700-k*40},{250+ (26 if k%2==0 else 0)}' for k in range(0, 16)) + ' L90,250Z'
put(HK, 'term.6', title('Grip: sole on road') + path('M80,160 Q400,130 720,160 L720,215 L80,215Z', '#7a4a2a')
    + path('M80,215 L720,215 L720,250 ' + ' '.join(f'L{720-k*40},{250+(34 if k%2==0 else 0)}' for k in range(1, 17)) + ' L80,250Z', '#d9794a')
    + path('M60,300 L120,300 ' + ' '.join(f'L{120+k*40},{(300 if k%2 else 296)}' for k in range(1, 16)) + ' L740,470 L60,470Z', '#9aa0ab', extra='opacity="0"')
    + path('M60,320 L100,276 L120,284 L160,250 L200,284 L240,250 L280,284 L320,250 L360,284 L400,250 L440,284 L480,250 L520,284 L560,250 L600,284 L640,250 L680,284 L720,250 L740,284 L740,470 L60,470Z', '#8f8f98')
    + ''.join(dot(100 + k * 83, 340 + (k % 3) * 40, 5, '#6b6b78') for k in range(8))
    + ''.join(ar(630 - k * 90, 268, 590 - k * 90, 268, 4) for k in range(6)) + T(120, 190, 'sole', 't') + T(120, 430, 'road', 't'))
# bottle packed with rice and pencil
def grains(x0, x1, y0, y1, skip=None):
    b = ''
    k = 0
    for yy in range(y0, y1, 15):
        for xx in range(x0 + (7 if (yy // 15) % 2 else 0), x1, 17):
            if skip and skip(xx, yy): continue
            b += f'<ellipse cx="{xx}" cy="{yy}" rx="7" ry="3.8" fill="#fffdf0" stroke="#7a6a4a" stroke-width="1.5" transform="rotate({(k*47)%180} {xx} {yy})"/>'
            k += 1
    return b
put(HK, 'expl.4', T(590, 52, 'Rice grips the pencil', 't') + path('M250,150 L250,120 L350,120 L350,150 Q420,170 430,230 L430,540 Q430,560 410,560 L190,560 Q170,560 170,540 L170,230 Q180,170 250,150Z', '#e3f4fa')
    + grains(182, 420, 240, 552, lambda x, y: 270 < x < 330 and y < 560) + rect(280, 70, 40, 470, YEL, 3) + poly([(280, 70), (320, 70), (300, 30)], '#f3d9b0') + poly([(292, 46), (308, 46), (300, 30)], DK)
    + ar(236, 300, 272, 300) + ar(364, 300, 328, 300) + ar(236, 400, 272, 400) + ar(364, 400, 328, 400) + ar(236, 490, 272, 490) + ar(364, 490, 328, 490)
    + T(560, 330, 'rice', 't') + ar(520, 320, 430, 300) + T(560, 130, 'pencil', 't') + ar(520, 120, 330, 110) + T(560, 450, 'grip', 't') + ar(525, 440, 380, 400))
def tumbler_batter(cx, top, puffed):
    b = poly([(cx - 70, 150), (cx + 70, 150), (cx + 56, 480), (cx - 56, 480)], '#e8eaef')
    bt = 380 if not puffed else top
    wl_ = 70 - (480 - bt) * 14 / 330
    b += f'<polygon points="{cx-56+ (480-bt)*0:.0f},480 {cx+56},480 {cx+wl_:.0f},{bt} {cx-wl_:.0f},{bt}" fill="#f6ecd2" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    if puffed: b += ''.join(circ(cx - 40 + (k * 29) % 80, bt - 6 + (k * 13) % 14, 6, '#fffaf0') for k in range(6)) + ''.join(circ(cx - 30 + (k * 31) % 60, bt + 30 + (k * 37) % 120, 5, '#fffaf0').replace('class="o"', 'class="o" style="stroke-width:2.5"') for k in range(6))
    return b + f'<polygon points="{cx-70},150 {cx+70},150 {cx+56},480 {cx-56},480" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + f'<polygon points="{cx-58},388 {cx+58},388 {cx+57},408 {cx-57},408" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
put(HK, 'story.4', title('Same batter, same band') + tumbler_batter(220, 190, True) + tumbler_batter(580, 0, False) + T(220, 535, 'same start', 't') + T(580, 535, 'same start', 't') + T(220, 130, 'later: puffed up', 's') + T(580, 130, 'later: flat', 's'))
# --- light
LS = 'sci.light.light-sources.L2'
def eye(cx, cy, pr, w=130):
    return f'<path class="o" d="M{cx-w},{cy} Q{cx},{cy-95} {cx+w},{cy} Q{cx},{cy+95} {cx-w},{cy}Z" fill="#fff"/>' + circ(cx, cy, 52, '#8a5a2b') + circ(cx, cy, pr, '#14182a') + circ(cx - 14, cy - 14, 6, '#fff')
put(LS, 'term.6', eye(210, 330, 34) + eye(590, 330, 13) + moon(210, 120, 40) + sun(590, 120, 34) + T(210, 480, 'dim light', 't') + T(590, 480, 'bright light', 't') + ar(300, 540, 232, 350, 3).replace('<line', '<line style="display:none"') + T(400, 560, 'pupil', 't') + ar(400, 535, 255, 340) + ar(400, 535, 570, 335))
put(LS, 'flow.a3', rect(60, 40, 680, 440, WHITE, 6) + sun(130, 130, 36) + T(130, 205, 'Sun', 's') + moon(400, 300, 32) + T(400, 358, 'Moon', 's')
    + circ(660, 400, 48, '#4aa3df') + path('M630,390 Q650,370 670,388 Q690,400 676,420 Q650,430 630,410Z', GREEN) + rect(636, 340, 44, 40, SKY, 3, 'transform="rotate(-8 658 360)"') + T(660, 470, 'Earth', 's') + T(660, 330, 'window', 's')
    + fat(160, 150, 385, 272, YEL, 8, 20) + fat(432, 300, 620, 348, YEL, 8, 20)
    + '<path d="M120,520 Q200,570 300,530 T500,540 T700,530" fill="none" stroke="#c9a75a" stroke-width="6" stroke-linecap="round"/>' + T(400, 590, 'string along the path', 's') + rot(crayons(), 90, 520, -90, 1) )
# --- natural and made
NM = 'sci.materials.natural-and-made.L2'
def peel(f, dark=False):
    b = f'<path class="o" d="M-60,-24 Q-20,50 62,-34 L72,-28 Q10,76 -70,-12Z" fill="{f}"/>' + rect(60, -44, 14, 14, '#6b4a2a', 3)
    return b + (''.join(dot(-24 + k * 18, 12 + (k % 2) * 6 - (k - 2) ** 2 * 3, 3, '#14100a') for k in range(5)) if dark else '')
def soilbed(x, y, w): return rect(x, y, w, 70, '#6b4a2a', 8) + ''.join(dot(x + 20 + (k * 37) % (w - 30), y + 14 + (k * 23) % 50, 4, '#4a3018') for k in range(7))
def panel(i, lab): return frame(30 + i * 190, 150, 175, 300) + T(117 + i * 190, 500, lab, 't')
def worm(x, y): return f'<path class="o n" d="M{x},{y} q10,-14 20,0 t20,0 t20,0" style="stroke:#d9788a;stroke-width:9"/>'
put(NM, 'term.9', title('A banana peel goes back to soil') + ''.join(panel(i, l) for i, l in enumerate(('yellow', 'brown', 'black', 'soil'))) + sc(peel('#f6d23a'), 117, 300, .9) + sc(peel('#a9792a'), 307, 300, .9) + sc(peel('#3a2f22', True), 497, 300, .9)
    + soilbed(600, 350, 150) + ''.join(el(620 + (k * 41) % 110, 372 + (k * 17) % 40, 7, 4, '#5a4528', 20 * k) for k in range(6)) + worm(640, 345) + ''.join(ar(205 + i * 190, 300, 225 + i * 190, 300) for i in range(3)))
def leafbig(torn=0):
    b = el(0, 0, 70, 44, '#4fa042', -10)
    b += thin(-62, 14, 62, -14, '#bfe3a0', 3)
    if torn: b += ''.join(circ(-30 + k * 22, -14 + (k % 2) * 18, 7, '#fffaf0').replace('class="o"', '') for k in range(4)) + f'<path d="M-6,-40 L8,-6" stroke="{INK}" stroke-width="4"/>'
    return b
put(NM, 'term.10', title('A banana leaf plate goes back to soil') + ''.join(panel(i, l) for i, l in enumerate(('whole', 'torn', 'pieces', 'soil'))) + sc(leafbig(), 117, 300, 1.1) + sc(leafbig(1), 307, 300, 1.1)
    + ''.join(el(470 + (k % 3) * 36, 270 + (k // 3) * 36, 14, 9, '#4fa042', 30 * k) for k in range(6)) + rect(600, 350, 150, 70, '#6b4a2a', 8) + thin(675, 350, 675, 306, GREEN, 6) + el(655, 304, 18, 9, '#5fae4a', -25) + el(695, 298, 18, 9, '#5fae4a', 25) + ''.join(dot(620 + (k * 37) % 110, 364 + (k * 23) % 44, 4, '#4a3018') for k in range(6)) + ''.join(ar(205 + i * 190, 300, 225 + i * 190, 300) for i in range(3)))
# --- properties flow.a1
def smallhead(x, y, s): return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:700 19px sans-serif;fill:#1f2440">{s}</text>'
put(M + 'properties.L2', 'flow.a1', rect(14, 14, 772, 572, '#f4ead2', 18) + ''.join(sc(f(), 110 + i * 193, 105, .9) + T(110 + i * 193, 190, lab, 's') for i, (f, lab) in enumerate(((tumbler, 'steel tumbler'), (poly_bag, 'polythene bag'), (rubberband, 'rubber band'), (lambda: cloth('#f6f2e8'), 'cotton hanky'))))
    + rect(60, 230, 680, 330, WHITE, 4) + ''.join(thin(60 + 136 * k, 230, 60 + 136 * k, 560, INK, 2) for k in range(1, 5)) + ''.join(thin(60, 230 + 66 * k, 740, 230 + 66 * k, INK, 2) for k in range(1, 5))
    + ''.join(smallhead(60 + 136 * (k + 1) + 68, 270, h) for k, h in enumerate(('see-through', 'waterproof', 'stretchy', 'strong'))) + rot(pencil(), 700, 575, -20, .7))
# --- testing materials flow.a3
TM = 'sci.materials.testing-materials.L2'
def result_sheet(x, name, strips):
    b = rect(x, 80, 230, 280, WHITE, 4) + T(x + 115, 112, name, 's') + thin(x, 126, x + 230, 126, INK, 2) + ''.join(thin(x, 126 + 58 * k, x + 230, 126 + 58 * k, INK, 2) for k in range(1, 5)) + thin(x + 115, 126, x + 115, 360, INK, 2)
    for k, c in enumerate(strips): b += c(x + 20, 140 + 58 * k)
    return b
def strp(c): return lambda x, y: rect(x, y + 6, 80, 12, c, 3)
def sq(c): return lambda x, y: rect(x + 8, y, 36, 36, c, 2)
put(TM, 'flow.a3', result_sheet(25, 'Stretch', (strp('#e8593b'), strp('#f3e6d0'), strp('#9fd6e8'))) + result_sheet(285, 'Spot', (sq('#e4e8ee'), strp('#f3e6d0'), strp('#9fd6e8'))) + result_sheet(545, 'Bottle Lift', (strp('#e8593b'), strp('#f3e6d0'), strp('#9fd6e8')))
    + ''.join(rect(40 + k * 100, 410, 85, 58, ['#ffe9a8', '#cfe9ff', '#e2f5c8'][k % 3], 6) + thin(52 + k * 100, 430, 112 + k * 100, 430, '#9aa', 3) + thin(52 + k * 100, 446, 100 + k * 100, 446, '#9aa', 3) for k in range(6)) + T(340, 520, 'six small job cards', 's') + rot(pencil(), 700, 500, -25, 1))
# --- cause and effect term.1
def domino(x, y, a=0, w=44, h=92): return f'<g transform="rotate({a} {x} {y})">' + rect(x - w / 2, y - h, w, h, WHITE, 6) + thin(x - w / 2 + 5, y - h / 2, x + w / 2 - 5, y - h / 2, INK, 3) + dot(x, y - h * .75, 5) + dot(x, y - h * .25, 5) + '</g>'
put('sci.order-chaos.cause-and-effect.L2', 'term.1', rect(20, 440, 760, 20, '#c9b17a', 4) + domino(150, 440) + T(150, 520, 'cause', 't') + ar(215, 380, 290, 380, 5)
    + f'<g transform="translate(470 440)"><rect class="o" x="0" y="-44" width="92" height="44" rx="6" fill="#fff"/><line x1="46" y1="-44" x2="46" y2="0" stroke="{INK}" stroke-width="3"/><circle cx="23" cy="-22" r="5" fill="{INK}"/><circle cx="69" cy="-22" r="5" fill="{INK}"/></g>' + T(516, 520, 'effect', 't'))
# --- chance story.4 tally
def tally(x, y, n):
    b = ''
    for g_ in range(n // 5):
        gx = x + g_ * 70
        b += ''.join(thin(gx + k * 12, y, gx + k * 12, y + 46, INK, 5) for k in range(4)) + thin(gx - 8, y + 38, gx + 46, y + 8, INK, 5)
    for k in range(n % 5): b += thin(x + (n // 5) * 70 + k * 12, y, x + (n // 5) * 70 + k * 12, y + 46, INK, 5)
    return b
def tally_stroke(x, y): return ''.join(thin(x + k * 18, y, x + k * 18, y + 50, INK, 5) for k in range(5))
put('sci.order-chaos.chance.L2', 'story.4', rect(60, 30, 680, 540, WHITE, 6) + ''.join(thin(60, 90 + 40 * k, 740, 90 + 40 * k, '#9ec3e8', 2) for k in range(12)) + thin(110, 30, 110, 570, '#e8a0a0', 3)
    + T(160, 150, 'six', 't', 'start') + tally_stroke(260, 120) + thin(255, 160, 340, 128, INK, 5).replace('5', '5') + T(160, 360, 'not six', 't', 'start') + ''.join(tally(280 + (k % 3) * 135 if False else 270, 330, 0) for k in range(0)) + ''.join(
        ''.join(thin(270 + (g_ % 3) * 140 + k * 22, 300 + (g_ // 3) * 90 + 0, 270 + (g_ % 3) * 140 + k * 22, 346 + (g_ // 3) * 90, INK, 5) for k in range(4)) + thin(262 + (g_ % 3) * 140, 338 + (g_ // 3) * 90, 346 + (g_ % 3) * 140, 306 + (g_ // 3) * 90, INK, 5) for g_ in range(5)) + rot(pencil(), 660, 540, -20, 1.2))

# --- order and chaos
put(O, 'term.8', rect(20, 100, 400, 440, '#fbf1d8', 8) + rect(440, 100, 340, 440, '#e9f0f7', 8) + rect(412, 330, 40, 210, CREAM, 0) + T(220, 140, 'kitchen', 's') + T(610, 140, 'next room', 's')
    + rect(70, 430, 160, 90, '#c9ced8', 6) + rect(90, 410, 120, 20, STEEL, 6) + circ(150, 405, 0, 'none') + path('M105,410 Q105,360 150,360 Q195,360 195,410Z', '#8f8f98') + rect(190, 380, 44, 10, '#6b4a2a', 3)
    + ''.join(circ(125 + k * 18, 366, 5, '#f6f0c0').replace('class="o"', 'class="o" style="stroke-width:2.5"') for k in range(3))
    + ''.join(dot(x, y, 5, '#9b59b6') for x, y in ((120, 330), (150, 320), (180, 335), (135, 300), (165, 290), (110, 270), (190, 300), (150, 255), (210, 270), (230, 330), (250, 300), (130, 225), (180, 230), (220, 235), (270, 260), (290, 330), (320, 290), (300, 380), (340, 340), (360, 400), (270, 200), (330, 240)))
    + ''.join(dot(x, y, 5, '#9b59b6') for x, y in ((420, 400), (470, 360), (510, 410), (560, 380), (620, 420), (680, 390), (540, 330), (610, 340)))
    + fat(300, 470, 410, 470, '#9b59b6', 6, 18) + T(240, 580, 'diffusion', 't') + T(40, 175, 'onion smell spreads', 's', 'start'))
put(O, 'flow.a3', rect(14, 14, 772, 572, '#f4ead2', 18) + rect(60, 420, 520, 140, '#e3f4fa', 10) + rect(70, 430, 500, 20, '#c9ced8', 4) + path('M150,420 L150,120 Q150,70 220,70 L330,70 L330,92 L230,92 Q180,92 180,130 L180,420Z', '#8f8f98') + path('M310,92 L350,92 L350,130 L310,130Z', '#6b6b78')
    + drop(330, 168, 1.1) + ''.join(dot(330, 226 + k * 26, 4 + (k < 1) * 0, BLUE) for k in range(0)) + el(330, 400, 90, 28, STEEL) + el(330, 396, 66, 18, '#e6e9ef') + f'<ellipse cx="330" cy="396" rx="26" ry="8" fill="none" stroke="{BLUE}" stroke-width="4"/><ellipse cx="330" cy="396" rx="48" ry="13" fill="none" stroke="{BLUE}" stroke-width="3" opacity=".7"/>'
    + ''.join(dot(330 + dx, 360 + dy, 4, BLUE) for dx, dy in ((-30, -6), (34, -10), (-8, -22), (14, -18))) + T(95, 110, 'tap', 's') + T(330, 330, 'one drop at a time', 's').replace('330', '420', 1) + ''.join(dot(330 + (k % 2) * 0, 0, 0) for k in range(0))
    + rect(590, 420, 150, 22, '#9fd6e8', 6) + T(665, 480, 'bucket lid', 's') + T(330, 470, 'plate', 's').replace('y="470"', 'y="530"'))
# diary
def diary_page(x, head, items):
    b = rect(x, 120, 340, 380, WHITE, 6) + T(x + 170, 168, head, 's') + thin(x + 14, 184, x + 326, 184, INK, 3)
    for k, it in enumerate(items): b += sc(it(), x + 90 + (k % 2) * 160, 250 + (k // 2) * 120, .8)
    return b
put(O, 'flow.p1', diary_page(40, 'same every time', (lambda: circ(0, 0, 30, YEL) + ''.join(thin(34 * math.cos(a), 34 * math.sin(a), 48 * math.cos(a), 48 * math.sin(a), '#f2a516', 4) for a in [k * math.pi / 4 for k in range(8)]), lambda: moon(0, 0, 32, False), lambda: rect(-30, -26, 60, 52, '#c9a06a', 4), lambda: potato())) + diary_page(420, 'never twice', (lambda: path('M-30,20 Q-30,-40 20,-30 Q40,0 10,30Z', '#e8d9a8'), lambda: ''.join(el(-14 + k * 14, -6 + (k % 2) * 10, 7, 5, '#5fae4a', 20 * k) for k in range(3)), lambda: drop(0, 0, 1.3), lambda: ''.join(thin(-30, -20 + k * 14, 30, -20 + k * 14 + (k % 2) * 6, BLUE, 4) for k in range(4))))
    + thin(390, 120, 390, 500, INK, 5) + sc(crayons(), 200, 550, .9) + rot(pencil(), 560, 552, 0, .9) )
# --- rocks
put(R, 'term.8', rect(20, 440, 760, 130, '#e9e0c8', 4) + el(400, 450, 330, 24, STEEL).replace('class="o"', 'class="o"') + rect(180, 340, 400, 100, WHITE, 40) + path('M330,340 Q420,330 480,340 Q500,390 470,440 L350,440 Q300,390 330,340Z', '#a89a78') + ''.join(dot(250 + (k * 53) % 300, 360 + (k * 29) % 70, 2.5, '#b9ad92') for k in range(12))
    + drop(420, 250, 1.4) + fat(420, 292, 420, 338, BLUE, 5, 12) + T(140, 300, 'chalk', 's') + T(640, 300, 'damp patch', 's') + ar(590, 310, 500, 380) + T(640, 520, 'absorb', 't')
    + ''.join(fat(x, y, x2, y2, '#6b4a8a', 3, 9) for x, y, x2, y2 in ((330, 520, 372, 450), (440, 520, 432, 454), (500, 520, 462, 454))) + T(180, 500, 'water sinks into tiny gaps', 's', 'start').replace('x="180" y="500"', 'x="400" y="560"').replace('start', 'middle'))
tile = poly([(180, 290), (560, 190), (580, 232), (200, 332)], '#6b7280')
put(R, 'term.9', rect(20, 470, 760, 110, '#d9c9a0', 4) + T(400, 530, 'dry underneath', 's') + path('M170,300 L560,196', 'none') + g(tile, 0, 0) + ''.join(drop(250 + k * 85, 290 - (70 + k * 85) * 100 / 380 - 14, .6) for k in range(4)) + ''.join(thin(210 + k * 85, 258 - k * 22, 250 + k * 85 + 40, 247 - k * 22 - 10, '#4a7fc1', 4) for k in range(0))
    + drop(200, 372, .8) + drop(205, 430, .7) + T(400, 100, 'waterproof', 't') + ''.join(thin(240 + k * 60, 410, 240 + k * 60 + 14, 450, '#4a7fc1', 3) for k in range(0)) + T(600, 330, 'wet, dark top', 's') + ar(560, 312, 480, 262) + thin(230, 430, 560, 430, GREY, 2).replace('stroke-width="2"', 'stroke-width="0"'))
def doorstep(): return rect(-60, 0, 120, 30, '#9aa0ab', 3) + rect(-44, -24, 88, 24, '#8b909a', 3)
def counter(): return rect(-64, -16, 128, 22, '#6a5f5a', 3) + dot(-30, -8, 2.5, '#cfc') + dot(20, -4, 2.5, '#fff') + dot(44, -10, 2.5, '#caa') + rect(-52, 6, 12, 36, '#a9794a', 2) + rect(40, 6, 12, 36, '#a9794a', 2)
put(R, 'flow.a1', rect(40, 50, 720, 270, WHITE, 6) + ''.join(thin(40 + 240 * k, 50, 40 + 240 * k, 320, INK, 2) for k in (1, 2)) + thin(40, 102, 760, 102, INK, 3) + T(160, 88, 'Where', 's') + T(400, 88, 'Which rock', 's') + T(640, 88, 'What the job needs', 's').replace('font', 'font') + rot(pencil(), 700, 290, -15, .8)
    + sc(doorstep(), 150, 450, 1.0) + T(150, 520, 'stone doorstep', 's') + sc(counter(), 400, 450, 1.0) + T(400, 520, 'granite counter', 's') + sc(grind(), 650, 460, 1.0) + T(650, 520, 'grinding stone', 's'))
# --- plants
sheetlab = lambda x, lab: rect(x - 54, 40, 108, 84, WHITE, 3) + T(x, 92, lab, 's')
items6 = [(tomato, 'tomato'), (carrot, 'carrot'), (dal, 'toor dal'), (onion, 'onion'), (cauli, 'cauliflower'), (palak, 'palak leaf')]
put(P + 'plant-parts.L2', 'flow.a1', rect(14, 14, 772, 572, '#f4ead2', 18) + ''.join(sheetlab(80 + i * 128, l) for i, l in enumerate(('root', 'stem', 'leaf', 'flower', 'fruit', 'seed'))) + ''.join(sc(f(), 100 + (i % 3) * 230, 250 + (i // 3) * 170, 1.0) + T(100 + (i % 3) * 230, 250 + (i // 3) * 170 + 80, lab, 's') for i, (f, lab) in enumerate(items6)) + rot(pencil(), 700, 540, -20, .8))
spiceplate = lambda: plate() + sc(clove(), -26, 8, .8) + sc(cinnamon(), 4, 10, .8) + sc(pepper(), 36, 10, 1.2)
put(P + 'plant-parts.L2', 'flow.a2', rect(14, 14, 772, 572, '#f4ead2', 18) + sc(masala_box(), 210, 190, 1.6) + T(210, 330, 'masala box', 's') + sc(spiceplate(), 590, 190, 1.7) + T(590, 330, 'clove, cinnamon, pepper', 's')
    + ''.join(rect(40 + i * 125, 410, 112, 70, WHITE, 6) + T(96 + i * 125, 455, l, 's') for i, l in enumerate(('root', 'stem', 'leaf', 'flower', 'fruit', 'seed'))) + T(400, 540, 'six paper labels', 's'))
put(P + 'plant-parts.L2', 'flow.p1', rect(250, 150, 220, 380, '#e3f4fa', 22) + rect(256, 280, 208, 244, '#8fcdf0', 18).replace('class="o"', 'class="o" style="stroke:none"') + path('M250,150 L250,510 Q250,530 270,530 L450,530 Q470,530 470,510 L470,150', 'none') + thin(360, 460, 360, 90, GREEN, 8) + thin(360, 460, 360, 90, '#9bd36b', 3)
    + leaf(318, 120, 40, 20, -25, '#5fae4a') + leaf(402, 100, 40, 20, 25, '#5fae4a') + leaf(322, 210, 38, 18, -20, '#5fae4a') + circ(360, 400, 11, '#7a5a2a')
    + ''.join(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#fffaf0" stroke-width="5" stroke-linecap="round"/>' for d in ('M360,410 Q330,440 318,490', 'M360,410 Q362,450 356,500', 'M360,410 Q396,440 404,486', 'M360,410 Q340,460 296,470'))
    + T(80, 392, 'bump: a leaf', 's', 'start') + T(80, 418, 'was joined here', 's', 'start') + ar(262, 405, 345, 402) + T(560, 480, 'new white roots', 's') + ar(560, 450, 412, 450) + T(360, 580, 'money plant in water', 't')
    + sc(sprig(), 660, 420, 1.7) + T(660, 540, 'mint sprig', 's'))
def goat(x, y, s=1):
    b = ''.join(rect(x + dx * s, y + 30 * s, 12 * s, 72 * s, '#d8cfbc', 3) for dx in (-60, -40, 40, 56))
    b += el(x, y, 78 * s, 44 * s, '#f3ece0') + el(x + 94 * s, y - 20 * s, 26 * s, 20 * s, '#f3ece0', 25)
    b += path(f'M{x+94*s},{y-38*s} Q{x+82*s},{y-72*s} {x+60*s},{y-66*s}', 'none') + path(f'M{x+104*s},{y-38*s} Q{x+104*s},{y-74*s} {x+84*s},{y-78*s}', 'none')
    b += el(x + 78 * s, y - 34 * s, 16 * s, 8 * s, '#e8e0d0', -30) + dot(x + 100 * s, y - 28 * s, 3.5 * s) + dot(x + 116 * s, y - 14 * s, 3 * s) + path(f'M{x+108*s},{y-2*s} L{x+104*s},{y+22*s} L{x+116*s},{y+4*s}Z', '#f3ece0')
    return b + path(f'M{x-76*s},{y-12*s} Q{x-96*s},{y-22*s} {x-90*s},{y-40*s}', 'none')
def mimosa(x, y, s=1):
    b = f'<path class="o n" d="M{x},{y} L{x},{y-170*s}" style="stroke:#5a7a3a;stroke-width:6"/>'
    for k in range(5):
        yy = y - 40 * s - k * 30 * s
        b += thin(x, yy, x - 28 * s, yy + 34 * s, GREEN, 4) + thin(x, yy, x + 28 * s, yy + 34 * s, GREEN, 4) + ''.join(thin(x + d * 4 * s, yy + 4 * s, x + d * 6 * s, yy + 30 * s, '#9bd36b', 5) for d in (-5, -4, 4, 5))
        b += thin(x, yy + 10 * s, x - 6 * s, yy + 14 * s, '#7a4a2a', 3) + thin(x, yy + 10 * s, x + 6 * s, yy + 14 * s, '#7a4a2a', 3)
    return b + dot(x, y - 176 * s, 10, '#f4a6b8')
put(P + 'plant-senses.L2', 'expl.3', rect(0, 470, 800, 130, '#bfdc8a', 0) + goat(330, 380, 1.1) + mimosa(600, 470, 1.55) + fat(465, 320, 538, 312, ORG, 5, 16) + T(600, 130, 'touch-me-not', 't') + T(730, 300, 'prickles', 's') + ar(720, 312, 612, 395) + T(330, 560, 'goat', 's'))

# --- sky
def moonphase(cx, cy, r, f, waxing=True):
    rx = r * abs(1 - 2 * f)
    sw = 0 if f < .5 else 1
    lit = f'M{cx},{cy-r} A{r},{r} 0 0 1 {cx},{cy+r} A{rx:.1f},{r} 0 0 {sw} {cx},{cy-r}Z'
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#3a4060" stroke="{INK}" stroke-width="3"/>'
    b += f'<path d="{lit}" fill="#f4f1d8"' + ('' if waxing else f' transform="translate({2*cx} 0) scale(-1 1)"') + '/>'
    return b + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="3"/>'
Z = '♈♉♊♋♌♍♎♏♐♑♒♓'
zod = ''.join(circ(400 + 232 * math.sin(math.radians(k * 30)), 310 - 232 * math.cos(math.radians(k * 30)), 34, WHITE) + f'<text x="{400+232*math.sin(math.radians(k*30)):.0f}" y="{310-232*math.cos(math.radians(k*30))+13:.0f}" text-anchor="middle" style="font:700 38px sans-serif;fill:#1f2440">{Z[k]}&#xFE0E;</text>' for k in range(12))
put(S, 'term.29', circ(400, 310, 160, '#1f2440') + ''.join(dot(300 + (k * 71) % 200, 200 + (k * 53) % 220, 2 + k % 2, '#fff6e0') for k in range(16)) + sc(sun(0, 0, 24), 340, 390, .9) + moon(470, 390, 22, False) + circ(400, 430, 9, ORG) + circ(520, 330, 8, '#e8593b') + zod
    + f'<text x="400" y="340" text-anchor="middle" style="font:800 170px sans-serif;fill:#fff6e0;stroke:#1f2440;stroke-width:9px;paint-order:stroke">?</text>')
HP = [(-20, -80, 14, 44, -12), (20, -85, 14, 44, 12), (0, -22, 30, 26, 0), (0, 55, 55, 62, 0), (52, 100, 16, 14, 0)]
def moonface(cx, cy, r=130, outline=False):
    b = circ(cx, cy, r, '#f4f1d8')
    b += ''.join(f'<ellipse cx="{cx+x}" cy="{cy+y}" rx="{a}" ry="{bb}" fill="#c4bfa0" transform="rotate({ro} {cx+x} {cy+y})"/>' for x, y, a, bb, ro in HP)
    b += ''.join(f'<circle cx="{cx-70+k*47}" cy="{cy+40+(k%2)*30}" r="{9+k%3*3}" fill="#d6d1b4"/>' for k in range(2))
    if outline: b += ''.join(f'<ellipse cx="{cx+x}" cy="{cy+y}" rx="{a+4}" ry="{bb+4}" fill="none" stroke="{INK}" stroke-width="6" transform="rotate({ro} {cx+x} {cy+y})" stroke-linejoin="round"/>' for x, y, a, bb, ro in HP[:4])
    return b + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
put(S, 'expl.6', moonface(210, 290) + moonface(590, 290, outline=True) + T(210, 480, 'the same face', 't') + T(590, 480, 'a hare', 't') + fat(350, 290, 440, 290, ORG, 6, 16))
def airplane(x, y, s=1): return g(el(0, 0, 40, 9, '#e6e9ef') + poly([(-6, 0), (-26, -34), (-16, -34), (14, 0)], '#e6e9ef') + poly([(-6, 0), (-26, 34), (-16, 34), (14, 0)], '#e6e9ef') + poly([(-34, 0), (-44, -14), (-38, -14), (-26, 0)], '#e6e9ef') + dot(-26, -34, 5, '#e8593b') + dot(-26, 34, 5, '#3acf6a') + dot(-44, -12, 4, '#fff'), x, y, s)
put(S, 'expl.8', rect(0, 0, 800, 600, '#14182f', 0) + ''.join(dot((k * 137) % 780 + 10, (k * 89) % 360 + 20, 2 + k % 2, '#fff6e0') for k in range(26)) + path('M0,470 Q120,430 220,470 T440,460 T640,470 T800,450 L800,600 L0,600Z', '#2a2f45')
    + ''.join(thin(150 + a, 170 + b_, 150 + a * 2.2, 170 + b_ * 2.2, '#fff6e0', 4) for a, b_ in ((0, -34), (0, 34), (34, 0), (-34, 0), (24, 24), (-24, -24), (24, -24), (-24, 24))) + dot(150, 170, 14, '#fffbe0') + T(150, 260, 'star', 't').replace('stroke:#fff6e0', '')
    + circ(300, 420, 18, '#fff6c0') + T(300, 395, 'Venus', 't') .replace('y="395"', 'y="372"') + dashed([(470, 90), (700, 170)], '#cfd8ff', 4) + rect(690, 160, 40, 18, '#cfd8ff', 3, 'transform="rotate(20 710 169)"') + T(600, 70, 'satellite', 't') + airplane(560, 320, 1.4) + dashed([(660, 320), (780, 320)], '#fff6e0', 3) + T(560, 400, 'aeroplane', 't'))
tw = ''.join(circ(80 + k * 54, 270, 22, '#f4f1d8') for k in range(12))
put(S, 'expl.9', T(400, 50, 'twelve Moon months', 't') + ''.join(moonphase(52 + k * 61, 110, 24, [.1, .3, .5, .75, 1, .75, .5, .3, .1, .02, .1, .3][k], k < 5 or k > 8) for k in range(12)) + T(400, 190, '354 days', 't')
    + circ(210, 400, 110, WHITE) + path('M210,400 L210,290 A110,110 0 0 1 320,400Z', '#9bd36b') + path('M210,400 L320,400 A110,110 0 0 1 210,510Z', '#f6c744') + path('M210,400 L210,510 A110,110 0 0 1 100,400Z', '#e8a05a') + path('M210,400 L100,400 A110,110 0 0 1 210,290Z', '#bfe3f5') + circ(210, 400, 110, 'none') + T(210, 548, 'one year: 365 days', 't')
    + rect(430, 330, 300, 36, '#f4f1d8', 6) + T(580, 322, '354 days', 's') + rect(430, 420, 330, 36, '#bfe3f5', 6) + rect(730, 420, 30, 36, '#e8593b', 0) + T(580, 410, '365 days', 's') + fat(745, 520, 745, 462, '#e8593b', 5, 14) + T(745, 555, '11 days', 't'))
# Jaipur
def tick_arc(cx, cy, r, d0, d1, n): return ''.join(thin(cx + r * math.cos(math.radians(d0 + (d1 - d0) * k / n)), cy - r * math.sin(math.radians(d0 + (d1 - d0) * k / n)), cx + (r - 14) * math.cos(math.radians(d0 + (d1 - d0) * k / n)), cy - (r - 14) * math.sin(math.radians(d0 + (d1 - d0) * k / n)), INK, 2) for k in range(n + 1))
def astro(x, y, s): return sc(circ(0, 0, 34, '#d9b060') + circ(0, 0, 22, '#f0d890') + thin(-22, 0, 22, 0, INK, 3) + thin(0, -22, 0, 22, INK, 3) + circ(0, -42, 9, '#d9b060').replace('fill="#d9b060"', 'fill="none"'), x, y, s)
def teles(x, y, s): return sc(rot(rect(-50, -9, 100, 18, '#4a7fc1', 4) + rect(-60, -12, 14, 24, '#2f5a95', 3), 0, -6, -20) + thin(0, 6, -22, 56, INK, 5) + thin(0, 6, 22, 56, INK, 5) + thin(0, 6, 0, 56, INK, 5), x, y, s)
put(S, 'expl.13', rect(0, 0, 800, 600, '#8fcdf0', 0) + rect(0, 400, 800, 200, '#e9e0c8', 0) + path('M330,400 L330,260 A180,180 0 0 0 150,400Z', '#e8c9a0') + path('M470,400 L470,260 A180,180 0 0 1 650,400Z', '#e8c9a0') + tick_arc(330, 400, 180, 90, 180, 16) + tick_arc(470, 400, 180, 90, 0, 16)
    + rect(330, 140, 140, 260, '#d9a066', 4) + poly([(330, 400), (470, 230), (470, 262), (330, 432)], '#e8c9a0').replace('class="o"', 'class="o" style="display:none"') + ''.join(poly([(335 + k * 25, 395 - k * 25), (335 + k * 25 + 25, 395 - k * 25), (335 + k * 25 + 25, 370 - k * 25)], '#f3dbb0') for k in range(0)) + poly([(334, 396), (372, 396), (466, 160), (466, 190)], '#f3dbb0') + ''.join(thin(340 + k * 13, 394 - k * 33, 366 + k * 13 + 4, 394 - k * 33, '#a9794a', 3) for k in range(7)) + path('M345,140 L345,110 Q400,70 455,110 L455,140Z', '#c1442e') + T(400, 456, 'Jaipur', 't')
    + rect(60, 480, 680, 108, '#fffaf0', 10) + astro(180, 522, .9) + T(180, 574, 'astrolabe', 's') + teles(400, 510, .7) + T(400, 574, 'telescope', 's') + sc(circ(0, 0, 28, '#e8c9a0') + thin(-28, 0, 28, 0, INK, 3) + thin(0, 0, 18, -20, INK, 4), 620, 524, 1.0))
put(S, 'flow.e2', rect(14, 14, 772, 572, '#f4ead2', 18) + rect(190, 130, 540, 290, WHITE, 4) + path('M300,290 L690,262 L690,318Z', '#8f8f98').replace('class="o"', 'class="o" style="stroke-width:0"') + circ(300, 290, 20, '#d9794a') + circ(300, 290, 8, YEL)
    + rect(30, 240, 110, 100, '#4a7fc1', 6) + rect(40, 262, 90, 18, '#e8593b', 6) + poly([(130, 262), (190, 250), (190, 298), (130, 280)], '#fff3b8').replace('class="o"', 'class="o" style="stroke-width:2"') + T(85, 365, 'torch on books', 's') + T(500, 120, 'pencil in clay, long shadow', 's')
    + sc(ruler(), 400, 470, 1.3) + T(400, 520, 'ruler', 's') + sc(string_coil(), 640, 480, .9) + T(640, 530, 'string', 's') + ''.join(sc(clip(), 270 + k * 52, 372, .9) for k in range(6)) + T(430, 446, 'paper clips beside the shadow', 's'))
put(S, 'flow.a1', rect(14, 14, 772, 572, '#f4ead2', 18) + ''.join(rect(40 + k * 90, 90, 80, 84, '#fffaf0', 4) + moonphase(80 + k * 90, 132, 30, [.12, .3, .5, .75, 1, .75, .5, .12][k], k < 5) for k in range(8)) + T(400, 224, 'eight Moons, thin crescent to full and back', 's')
    + sc(lid(), 180, 380, 1.5) + T(180, 460, 'round lid', 's') + sc(crayons(), 400, 380, 1.5) + T(400, 460, 'dark crayon', 's') + sc(pencil(), 620, 380, 1.2) + T(620, 460, 'pencil', 's'))
put(S, 'flow.a2', rect(14, 14, 772, 572, '#f4ead2', 18) + rect(40, 50, 440, 500, WHITE, 4) + moonface(260, 280, 150).replace('#c4bfa0', '#b9b9b9') + T(260, 500, 'Moon circle, grey smudges', 's')
    + sc(lid(), 600, 120, 1.2) + T(600, 175, 'lid', 's') + sc(crayons(), 600, 280, 1.4) + T(600, 340, 'soft crayon', 's') + rot(pencil(), 640, 420, -10, 1) + T(640, 470, 'pencil', 's') + circ(540, 440, 9, WHITE) + circ(522, 418, 6, WHITE) + circ(630, 520, 62, WHITE) + sc(hare(0, 0, .55), 600, 535, 1))
put(S, 'flow.p1', rect(14, 14, 772, 572, '#f4ead2', 18) + rect(40, 60, 520, 440, WHITE, 6) + T(300, 100, 'five nights', 't') + ''.join(thin(40 + 140 + 76 * k, 120, 40 + 140 + 76 * k, 480, INK, 2) for k in range(0, 5)) + thin(40, 120, 560, 120, INK, 3) + thin(40, 300, 560, 300, INK, 3) + thin(180, 120, 180, 480, INK, 3)
    + ''.join(T(218 + 76 * k, 152, str(k + 1), 's') for k in range(5)) + T(110, 224, 'Moon', 's') + T(110, 250, 'shape', 's') + T(110, 390, 'lights', 's') + T(110, 416, 'I count', 's') + ''.join(circ(218 + 76 * k, 224, 26, 'none').replace('fill="none"', 'fill="#fffaf0"').replace('class="o"', 'class="o" style="stroke-width:2.5;stroke-dasharray:5 4"') for k in range(5))
    + ''.join(rect(194 + 76 * k, 350, 48, 70, '#fffaf0', 4) for k in range(5)) + rect(600, 70, 170, 210, '#1f2440', 6) + rect(612, 82, 146, 186, '#2a2f55', 2) + thin(685, 82, 685, 268, '#fff6e0', 4) + thin(612, 175, 758, 175, '#fff6e0', 4) + moonphase(650, 130, 20, .15) + dot(730, 118, 2.5, '#fff6e0') + dot(716, 210, 2.5, '#fff6e0') + T(685, 312, 'window', 's')
    + rot(pencil(), 640, 400, -20, 1) + sc(crayons(), 700, 480, 1.2))
put(S, 'flow.ch1', rect(14, 14, 772, 572, '#f4ead2', 18) + '<path d="M50,160 Q400,230 750,160" fill="none" stroke="#c9a75a" stroke-width="5"/>' + ''.join(circ(50 + k * 700 / 29, 160 + 35 * 4 * (k / 29) * (1 - k / 29) * 1.0 + 0, 10, ['#e8593b', '#f6c744', '#4aa3df'][k % 3]).replace('class="o"', 'class="o" style="stroke-width:2.5"') for k in range(30))
    + T(400, 250, 'one metre, thirty beads', 's') + sc(clip(), 313, 210, 1.3) + sc(bowl(), 200, 400, 1.3) + ''.join(dot(165 + (k * 17) % 70, 392 + (k * 7) % 12, 6, ['#9aa', '#caa', '#aca'][k % 3]) for k in range(9)) + T(200, 480, 'bowl of pebbles', 's') + fat(280, 400, 400, 400, ORG, 6, 18) + sc(bowl(), 480, 400, 1.3) + T(480, 480, 'empty bowl', 's') + sc(paper(), 640, 400, 1.0) + rot(pencil(), 700, 520, -20, .8) + T(640, 480, 'paper', 's').replace('y="480"', 'y="490"').replace('x="640"', 'x="610"'))

# --- music term.1
fl(So, 'term.1', [(lambda: sc(veena(), -14, 4, .9) + waves(58, 0, 3, 1.1), 'veena'), (lambda: sc(tabla(), -10, 4, .9) + waves(50, -4, 3, 1.1), 'tabla pair'), (lambda: sc(flute(), -8, 0, .85) + waves(66, 0, 3, 1.1), 'bamboo flute'), (lambda: sc(boxdrum(), -10, 0, .75) + waves(52, 0, 3, 1.1), 'box drum')], 2)
def moth(): return el(-14, -12, 18, 10, '#d9b99a', -30) + el(14, -12, 18, 10, '#d9b99a', 30) + el(0, 4, 6, 14, '#8a6a4a') + thin(-2, -12, -12, -26, INK, 2) + thin(2, -12, 12, -26, INK, 2)
def ant_(): return ''.join(thin(k * 14 + 2, 2, k * 14 - 6, 16, INK, 2) + thin(k * 14 + 2, -2, k * 14 - 6, -16, INK, 2) for k in range(3)) + el(0, 0, 8, 6, '#6b4a3a') + el(14, 0, 9, 7, '#6b4a3a') + el(30, 0, 13, 9, '#6b4a3a') + thin(-6, -3, -14, -12, INK, 2)
# --- sound moves
def ear_cs(x, y, s=1, aid=False, sensor=False):
    b = path('M-90,-70 Q-130,-20 -100,40 Q-80,90 -40,60 Q-60,20 -50,-20 Q-40,-60 -90,-70Z', '#f0c8a8')
    b += path('M-40,-24 L250,-24 L250,24 L-40,24Z', '#fbe3d0') + thin(-40, -24, 250, -24, INK, 5) + thin(-40, 24, 250, 24, INK, 5)
    b += f'<path class="o" d="M250,-30 Q268,0 250,30Z" fill="#f4a6b8"/>'
    b += ''.join(circ(290 + k * 30, -4 + (k % 2) * 8, 11 - k * 1.5, '#d9c9a0') for k in range(3))
    b += circ(420, 20, 44, '#f4b6c6') + f'<path d="M420,20 m0,0 a8,8 0 1 1 8,8 a16,16 0 1 1 -16,-24 a26,26 0 1 1 26,34" fill="none" stroke="#c46f8a" stroke-width="5" stroke-linecap="round"/>'
    b += thin(448, -14, 520, -40, '#e8c04a', 6)
    if aid: pass
    if sensor: b += circ(238, 0, 11, '#4aa3df') + waves(222, 0, 1, .6, INK)
    return sc(b, x, y, s)
put(Sm, 'term.2', ear_cs(230, 330, 1.0) + waves(20, 330, 3, 1.1) + waves(62, 330, 3, 1.1) + T(560, 190, 'eardrum', 't') + ar(540, 206, 484, 312) + T(250, 190, 'ear canal', 't') + ar(270, 206, 330, 312))
put(Sm, 'term.28', ear_cs(230, 340, 1.0, sensor=True) + fat(20, 340, 150, 340, ORG, 8, 22) + T(80, 285, 'sound', 't') + T(560, 190, 'sensor', 't') + ar(545, 206, 474, 328))
put(Sm, 'term.23', rect(0, 0, 800, 600, '#fffaf0', 0) + circ(400, 300, 230, '#f0c8a8') + path('M350,150 Q250,170 270,300 Q290,420 380,430 Q450,430 450,360 Q420,340 440,300 Q460,220 410,170Z', '#e8b896') + path('M330,215 Q290,250 310,330 Q330,380 380,380', 'none') + path('M380,260 Q350,280 370,320', 'none') + circ(400, 300, 0, '#000')
    + path('M470,170 Q530,260 480,380 Q470,400 455,392 Q490,290 445,185Z', '#e6d3b8') + circ(440, 288, 10, DK) + path('M440,296 Q400,330 380,305', 'none', 6, '#bfa88a') + dot(500, 210, 4, DK) + waves(560, 210, 3, 1.1) + waves(590, 210, 3, 1.1) + T(620, 300, 'hearing aid', 't').replace('x="620"', 'x="620"') + ar(600, 312, 492, 290) + T(300, 540, 'small microphone', 's') + ar(380, 520, 495, 215))
def cochlea(x, y, s=1):
    pts = ' '.join(f'{(78 - 5.4 * t) * math.cos(t * .8):.0f},{(78 - 5.4 * t) * math.sin(t * .8):.0f}' for t in range(0, 14))
    b = f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/><polyline points="{pts}" fill="none" stroke="#f4b6c6" stroke-width="32" stroke-linecap="round" stroke-linejoin="round"/>'
    return sc(b, x, y, s)
def hairs(x, y, n=7, lean=1):
    b = rect(x, y, n * 34 + 10, 40, '#d9a0b4', 8)
    for k in range(n): b += f'<path d="M{x+25+k*34},{y} q{lean*16},-26 {lean*34},-58" fill="none" stroke="#2a2f45" stroke-width="6" stroke-linecap="round"/>' + circ(x + 25 + k * 34, y + 24, 6, '#fff6e0')
    return b
put(Sm, 'term.24', rect(0, 0, 800, 600, '#fffaf0', 0) + sc(cochlea(0, 0, 1) , 190, 270, 1.15) + dashed([(250, 215), (330, 150)], GREY, 3) + dashed([(250, 340), (330, 450)], GREY, 3) + rect(320, 150, 440, 300, '#fffaf0', 24) + hairs(360, 330) + ''.join(wl(sine(350, 200 + k * 24, 400, 8, 70, k), BLUE, 4) for k in range(2))
    + fat(430, 255, 430, 292, BLUE, 5, 14) + fat(740, 350, 765, 350, ORG, 6, 14) + T(560, 505, 'hair cells', 't') + ar(560, 480, 540, 375) + T(190, 470, 'snail-shaped cochlea', 's'))
def mosq(x, y, s=1):
    b = ''.join(thin(-10 + k * 8, 14, -26 + k * 20, 60, INK, 3) for k in range(3))
    b += el(-14, -26, 36, 12, '#cfe8ff', -30).replace('class="o"', 'class="o" style="opacity:.8"') + el(18, -28, 36, 12, '#cfe8ff', 25).replace('class="o"', 'class="o" style="opacity:.8"')
    return sc(b + el(0, 6, 34, 11, '#7a6a5a', -8) + circ(34, 0, 11, '#7a6a5a') + thin(44, 2, 74, 16, INK, 3) + dot(36, -4, 2.5, WHITE) + thin(-34, 10, -54, 20, '#7a6a5a', 8), x, y, s)
put(Sm, 'term.18', thin(300, 100, 300, 560, INK, 6) + thin(500, 100, 500, 560, INK, 6) + ''.join(thin(300, 130 + k * 60, 500, 130 + k * 60, INK, 5) for k in range(8)) + sc(mosq(0, 0, 1), 400, 80, 1.0) 
    + wl(sine(500, 60, 200, 10, 24), RED, 4) + wl(sine(500, 90, 200, 10, 24, 1), RED, 4) + T(610, 150, 'high pitch', 't') + g(path('M-70,10 Q-92,-12 -58,-22 Q-52,-56 -14,-48 Q14,-70 46,-44 Q86,-42 78,-8 Q96,18 58,24 Q40,40 6,24 Q-30,40 -70,10Z', '#8f8f98'), 400, 450, 1.1) + wl(sine(30, 490, 230, 24, 160), BLUE, 6) + wl(sine(30, 540, 230, 24, 160, 1), BLUE, 6) + T(110, 440, 'low pitch', 't'))
def drum_side(x, y, s=1): return sc(poly([(-60, -10), (60, -10), (50, 70), (-50, 70)], '#c9663a') + el(0, -10, 60, 14, '#f4e1b0') + thin(-30, 10, -22, 70, '#f4e1b0', 3) + thin(30, 10, 22, 70, '#f4e1b0', 3), x, y, s)
def ear_ext(x, y, s=1): return sc(path('M-40,-70 Q-90,-30 -60,30 Q-40,80 10,60 Q-10,30 0,-10 Q10,-50 -40,-70Z', '#f0c8a8') + path('M-36,-40 Q-60,-10 -40,30 Q-24,50 -10,40', 'none') + circ(-4, 14, 8, '#c9967a'), x, y, s)
put(Sm, 'term.21', drum_side(110, 250, 1.1) + ear_ext(690, 300, 1.3) + thin(200, 260, 630, 260, INK, 4).replace('stroke-width="4"', 'stroke-width="4" stroke-dasharray="3 12"') + T(420, 225, 'air', 't')
    + f'<path d="M200,340 L630,340" stroke="#c9a75a" stroke-width="7" stroke-linecap="round"/>' + T(420, 325, 'string', 't') + rect(200, 410, 430, 60, '#c9a06a', 6) + ''.join(thin(220 + k * 60, 420, 240 + k * 60, 460, '#a9794a', 2) for k in range(7)) + T(420, 510, 'wood', 't') + waves(190, 260, 2, 1.0))
def brickwall(x, y, w, h): return rect(x, y, w, h, '#c1442e', 4) + ''.join(thin(x, y + k * 40, x + w, y + k * 40, '#7a2a1a', 3) for k in range(1, int(h // 40)))
put(Sm, 'term.12', brickwall(660, 40, 100, 520) + T(710, 590, 'wall', 't') + circ(150, 130, 24, RED) + T(150, 90, 'ball', 't') + fat(185, 135, 640, 190, ORG, 5, 16) + dashed([(640, 190), (300, 270)], ORG, 5)
    + ''.join(f'<path d="M{520+k*45},{380-k*10} Q{545+k*45},{420} {520+k*45},{460+k*10}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>' for k in range(3))
    + ''.join(f'<path d="M{470-k*45},{380-k*10} Q{445-k*45},{420} {470-k*45},{460+k*10}" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linecap="round" opacity="{1-k*.25}"/>' for k in range(3)) + T(350, 520, 'echo', 't') + T(580, 520, 'sound', 's') + ar(300, 420, 230, 420))
def horn(x, y, s=1): return sc(poly([(-30, -20), (40, -50), (40, 50), (-30, 20)], '#e8593b') + rect(-60, -20, 32, 40, '#6b6b78', 4), x, y, s)
put(Sm, 'term.17', rect(380, 90, 60, 420, '#e6e9ef', 8) + ''.join(thin(380, 130 + k * 55, 420 - (k % 2) * 0, 130 + k * 55, INK, 3) for k in range(8)) + rect(380, 330, 60, 180, '#9bd36b', 8) + rect(380, 210, 60, 120, '#f6c744', 0) + rect(380, 90, 60, 120, '#e8593b', 8) + T(410, 560, 'decibels', 't')
    + horn(190, 160, 1.3) + waves(260, 160, 4, 1.8, INK) + g(path('M-50,-40 L50,-40 L50,20 L10,20 L-10,44 L-14,20 L-50,20Z', WHITE) + ''.join(dot(-20 + k * 20, -10, 4) for k in range(3)), 190, 470, .8) + T(600, 160, 'loud', 't') + T(600, 470, 'whisper', 't') + fat(560, 400, 560, 200, ORG, 6, 18))
put(Sm, 'expl.0', rect(30, 430, 740, 20, '#c9b17a', 4) + sc(drum_side(0, 0, 1), 190, 330, 1.6) + ''.join(el(130 + k * 36, 276 - (k % 2) * 36 - (k == 2) * 16, 9, 5, '#fffdf0', 25 * k) + thin(130 + k * 36, 290, 130 + k * 36, 268 - (k % 2) * 36 - (k == 2) * 16, INK, 2) for k in range(4)) + T(190, 500, 'drum', 't')
    + rect(480, 340, 240, 100, '#c9a06a', 6) + thin(490, 360, 710, 360, RED, 6) + ''.join(f'<line x1="490" y1="390" x2="710" y2="390" stroke="{RED}" stroke-width="6" opacity="{o}" transform="translate(0 {d})"/>' for o, d in ((1, 0), (.45, -16), (.45, 16))) + thin(490, 420, 710, 420, RED, 6) + T(600, 500, 'rubber band', 't')
    + f'<path d="M600,270 q-10,10 0,20 q10,10 0,20" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>' + f'<path d="M570,300 q-10,10 0,20 q10,10 0,20" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
def room(x, soft):
    b = rect(x, 90, 340, 360, '#fffaf0', 6) + rect(x + 12, 102, 316, 336, '#eef3f9', 4)
    if soft: b += poly([(x + 12, 102), (x + 70, 102), (x + 60, 400), (x + 12, 400)], '#e8593b') + poly([(x + 328, 102), (x + 270, 102), (x + 280, 400), (x + 328, 400)], '#e8593b') + el(x + 120, 420, 40, 14, '#4aa3df') + el(x + 230, 418, 40, 14, '#f6c744')
    b += circ(x + 170, 270, 14, ORG)
    return b
put(Sm, 'expl.5', room(40, 0) + room(420, 1) + T(210, 500, 'bare room', 't') + T(590, 500, 'soft room', 't')
    + wl([(210, 270), (60, 150), (350, 210), (70, 360), (350, 330), (250, 130)], BLUE, 4) + wl([(210, 270), (350, 150), (60, 280), (340, 400), (150, 430)], BLUE, 3)
    + wl([(590, 270), (460, 170)], BLUE, 4) + wl([(590, 270), (720, 180)], BLUE, 3) + wl([(590, 270), (470, 380)], BLUE, 3) + wl([(590, 270), (700, 390)], BLUE, 3) + ''.join(wl([(480 + k * 10, 200 + k * 10)], '#fff', 1) for k in range(0)) + wl([(470, 380), (520, 330)], '#bfe3f5', 3) + wl([(700, 390), (660, 330)], '#bfe3f5', 3).replace('3"', '3" stroke-dasharray="6 8"'))
hammer = lambda: rot(rect(-8, -50, 16, 60, '#6b4a2a', 3) + rect(-18, -64, 36, 22, '#8f8f98', 4), 0, 0, 20)
def plate_col(x, amp, lab): return T(x + 120, 110, lab, 't') + sc(hammer(), x + 120, 215, 1) + rect(x, 250, 240, 34, STEEL, 6) + wl(sine(x - 10, 400, 260, amp, 65), BLUE, 5)
put(Sm, 'expl.7', plate_col(30, 10, 'tap gently') + plate_col(300, 44, 'strike hard') + rect(620, 110, 40, 400, '#e6e9ef', 8) + rect(620, 110, 40, 110, '#e8593b', 8) + rect(620, 400, 40, 110, '#9bd36b', 8) + T(715, 150, 'loud', 't') + T(715, 500, 'quiet', 't') + fat(590, 400, 590, 190, ORG, 6, 18) + T(640, 570, 'loudness', 's'))
put(Sm, 'expl.8', sc(mosq(0, 0, 1.3), 160, 200, 1) + wl(sine(250, 160, 130, 18, 22), RED, 4) + wl(sine(250, 200, 130, 18, 22, 1.5), RED, 4) + T(210, 330, 'fast shake,', 's') + T(210, 358, 'high sound', 's')
    + sc(drum_side(0, 0, 1), 560, 200, 1.5) + wl(sine(640, 150, 140, 34, 140), BLUE, 6) + wl(sine(640, 200, 140, 34, 140, 1), BLUE, 6) + T(600, 360, 'slow shake,', 's') + T(600, 388, 'low sound', 's'))
def tree(x, y, s=1, a=0): return g(rect(-10, -150, 20, 150, '#7a4a2a', 3) + circ(0, -170, 54, '#5fae4a') + circ(-34, -140, 34, '#4f9a3f') + circ(34, -140, 34, '#4f9a3f'), x, y, s, a)
def footprint(x, y): return sc(el(0, 0, 14, 28, '#c9a06a', 8) + ''.join(circ(-14 + k * 9, -36 - (k in (1, 2)) * 4, 4.5, '#c9a06a') for k in range(4)), x, y, 1)
put(Sm, 'expl.12', rect(0, 470, 800, 130, '#bfdc8a', 0) + tree(110, 480, .8) + tree(690, 470, .7) + tree(190, 470, .6) + tree(300, 500, 1.2, 70) + ''.join(f'<path d="M{480+k*46},{380-k*34} Q{515+k*46},{440} {480+k*46},{500+k*34}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>' for k in range(3))
    + f'<text x="640" y="360" text-anchor="middle" style="font:800 150px sans-serif;fill:#1f2440;stroke:#fff6e0;stroke-width:8px;paint-order:stroke">?</text>' + footprint(600, 540) + T(400, 580, 'no one to hear it', 's'))

def spoon_string(): return string_coil() + sc(spoon(), 0, 6, .7)
def tablecorner(): return rect(-60, -30, 120, 60, '#d9a066', 6) + sc(ruler(), 0, -4, .8)
def zipwater(): return zipbag() + '<polygon points="-36,0 36,0 40,40 -40,40" fill="#5fb4e6" opacity=".7"/>'
def cups_thread(): return sc(cup(False), -50, 0, .8) + sc(cup(False), 50, 0, .8) + thin(-20, 0, 20, 0, '#c9a75a', 4)
def measure(): return circ(0, 0, 34, '#f3d27a') + circ(0, 0, 12, CREAM) + rect(30, -6, 34, 12, '#f3d27a', 2)
def roomdraw(bed): 
    b = rect(-50, -40, 100, 80, WHITE, 4)
    return b + (rect(-44, 6, 60, 26, '#4aa3df', 3) + rect(30, -32, 14, 40, '#e8593b', 2) if bed else ''.join(thin(-50, -40 + k * 20, 50, -40 + k * 20, '#9aa', 2) + thin(-50 + k * 25, -40, -50 + k * 25, 40, '#9aa', 2) for k in range(1, 4)))
def sheets3(): return ''.join(rot(rect(-30, -40, 60, 80, WHITE, 3) + circ(0, -8, 12, '#f0c8a8') + thin(-18, 24, 18, 24, '#9aa', 3), (k - 1) * 40, 0, (k - 1) * 8) for k in range(3))
fl(Sm, 'flow.e1', [(spoon_string, 'spoon on string'), (tablecorner, 'table edge, ruler'), (zipwater, 'zip bag of water'), (tape, 'tape'), (pencil, 'pencil'), (lambda: paper(2, 4), 'results table')], 3)
fl(Sm, 'flow.a2', [(cups_thread, 'two cups, thread'), (pencil, 'pencil'), (paper, 'paper'), (measure, '3 m tape measure')], 2)
fl(Sm, 'flow.a3', [(pillow, 'pillow'), (sheets3, '3 ear-care sheets'), (crayons, 'crayons'), (lambda: roomdraw(False), 'bare bathroom'), (lambda: roomdraw(True), 'bedroom')], 3)
def lemon_slice(r): return circ(0, 0, r, '#f6e04a') + circ(0, 0, r * .8, '#fff3a0').replace('class="o"', '') + ''.join(thin(0, 0, r * .75 * math.cos(a), r * .75 * math.sin(a), '#f6e04a', 3) for a in [k * math.pi / 4 for k in range(8)])
put(D, 'story.4', rect(60, 330, 680, 150, '#d9a066', 20) + ''.join(sc(lemon_slice(r), 130 + k * 108, 390, 1) for k, r in enumerate((16, 34, 50, 50, 34, 16))) + T(400, 560, 'six slices from one lemon', 't') + T(400, 120, 'each slice is a flat round face', 's'))
put('sci.motion.kinds-of-motion.L2', 'story.3', rect(0, 0, 800, 600, '#1f2440', 0) + rect(0, 470, 800, 130, '#3a3f5a', 0) + sc(phone(), 90, 505, .8) + poly([(110, 470), (130, 470), (330, 130), (170, 130)], '#fff3b8').replace('class="o"', 'class="o" style="stroke-width:0;opacity:.35"') + circ(250, 250, 110, '#fff3b8').replace('class="o"', 'class="o" style="stroke-width:0;opacity:.35"')
    + ''.join(dot(250 + 98 * math.cos(a), 250 + 70 * math.sin(a) * 1.0, 3, '#fff6e0') for a in [k * math.pi / 10 for k in range(20)]) + f'<ellipse cx="250" cy="250" rx="98" ry="70" fill="none" stroke="#fff6e0" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round"/>' + sc(moth(), 348, 250, 1.8) + T(250, 395, 'moth: round and round', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"')
    + rect(630, 330, 110, 140, '#2a2f55', 6) + T(685, 320, 'kitchen', 's') + dashed([(300, 450), (600, 450)], '#fff6e0', 4) + fat(560, 450, 612, 450, '#fff6e0', 5, 16) + sc(ant_(), 400, 440, 2.4) + T(450, 500, 'ant: straight', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
