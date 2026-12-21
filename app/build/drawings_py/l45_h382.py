"""Code-drawn set-up pictures and flat-lays for Science units (batch h382).
python3 app/build/drawings_py/l45_h382.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
WATER, GLASS, WOOD, PAPER = '#7cc4ee', '#e8f6fc', '#d9a566', '#ffffff'
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 50, s, 't')
def table(y=470, f='#d9b27c'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{body}</g>'
def drop(x, y, s=1, f=WATER): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def glass(x, y, w, h, lvl=.6, wc=WATER, lab=None, oil=0, line_=False):
    """clear tumbler, top-left x,y; water fills lvl of height; oil layer fraction on top of water"""
    b = f'<path class="o" d="M{x},{y} L{x+w},{y} L{x+w-6},{y+h} L{x+6},{y+h}Z" fill="{GLASS}"/>'
    if lvl:
        wy = y + h * (1 - lvl); inset = 6 * (1 - (1 - lvl))
        b += f'<path d="M{x+6*(1-lvl)+1},{wy} L{x+w-6*(1-lvl)-1},{wy} L{x+w-6-1},{y+h-2} L{x+6+1},{y+h-2}Z" fill="{wc}" stroke="{INK}" stroke-width="2"/>'
        if oil: b += f'<rect x="{x+6*(1-lvl)+1}" y="{wy-oil}" width="{w-12*(1-lvl)-2}" height="{oil}" fill="#f2cf4a" stroke="{INK}" stroke-width="2"/>'
    if line_: b += f'<line x1="{x-5}" y1="{y+h*(1-lvl)}" x2="{x+w+5}" y2="{y+h*(1-lvl)}" stroke="{RED}" stroke-width="4"/>'
    if lab: b += T(x + w / 2, y + h + 32, lab, 't')
    return b
def katori(x, y, w=90, h=36, lvl=.5, fc=STEEL, f2=WATER):
    b = f'<path class="o" d="M{x},{y} L{x+w},{y} Q{x+w-8},{y+h} {x+w/2},{y+h} Q{x+8},{y+h} {x},{y}Z" fill="{fc}"/>'
    if f2: b += f'<ellipse cx="{x+w/2}" cy="{y+3}" rx="{w/2-5}" ry="5" fill="{f2}" stroke="{INK}" stroke-width="2"/>'
    return b
def ruler_h(x, y, w, mm=True):
    b = rect(x, y, w, 34, '#f6e08a', 3)
    for k in range(0, int(w) - 6, 12): b += thin(x + 6 + k, y, x + 6 + k, y + (16 if k % 60 == 0 else 9), INK, 2)
    return b
def ruler_v(x, y, h):
    b = rect(x, y, 34, h, '#f6e08a', 3)
    for k in range(0, int(h) - 6, 12): b += thin(x, y + 6 + k, x + (16 if k % 60 == 0 else 9), y + 6 + k, INK, 2)
    return b
def pencil(x, y, L=130, rot=0):
    b = poly([(0, -8), (L, -8), (L + 24, 0), (L, 8), (0, 8)], YEL) + poly([(L, -8), (L + 24, 0), (L, 8)], '#f2d3a0') + poly([(L + 16, -3), (L + 24, 0), (L + 16, 3)], INK) + rect(-16, -8, 16, 16, PINK, 3)
    return sc(b, x, y, 1, rot)
def sheet(x, y, w, h, rot=0, lines=0, f=PAPER):
    b = f'<rect class="o" x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="{f}"/>' + ''.join(thin(-w / 2 + 10, -h / 2 + 16 + k * 14, w / 2 - 10, -h / 2 + 16 + k * 14, '#9bb8d8', 2) for k in range(lines))
    return sc(b, x, y, 1, rot)
def book(x, y, w=110, h=26, col='#4aa3df', rot=0):
    b = rect(-w / 2, -h / 2, w, h, col, 3) + rect(-w / 2 + 6, -h / 2 + 4, w - 8, h - 8, '#fff6e0', 2) + thin(-w / 2 + 6, -h / 2 + 12, w / 2 - 4, -h / 2 + 12, '#c9b17a', 2)
    return sc(b, x, y, 1, rot)
def coin(x, y, r=18): return circ(x, y, r, '#e0b84a') + f'<circle cx="{x}" cy="{y}" r="{r*.62}" fill="none" stroke="{INK}" stroke-width="2"/>'
def arrowd(x1, y1, x2, y2): return arrow(x1, y1, x2, y2)
def cell_holder(x, y):
    return rect(x, y, 150, 44, '#555a70', 6) + rect(x + 8, y + 8, 60, 28, '#d9a73a', 14) + rect(x + 80, y + 8, 60, 28, '#d9a73a', 14) + T(x + 22, y + 28, '+', 's') + T(x + 128, y + 28, '−', 's')
def led(x, y, on=False, col=RED):
    b = f'<path class="o" d="M{x-18},{y+30} L{x-18},{y} A18,18 0 0 1 {x+18},{y} L{x+18},{y+30}Z" fill="{col}"/>' + thin(x - 8, y + 30, x - 8, y + 66, INK, 3) + thin(x + 8, y + 30, x + 8, y + 52, INK, 3)
    if on: b += ''.join(thin(x + 30 * math.cos(a), y - 4 + 30 * math.sin(a), x + 44 * math.cos(a), y - 4 + 44 * math.sin(a), '#f2a516', 4) for a in (-2.4, -1.57, -.75))
    return b
def bulb(x, y, on=False, dim=False):
    c = '#ffe27a' if on else ('#e0b86a' if dim else '#e8eef2')
    b = circ(x, y, 28, c) + rect(x - 16, y + 24, 32, 22, GREY, 3)
    b += f'<path d="M{x-8},{y+24} L{x-8},{y} Q{x},{y-14} {x+8},{y} L{x+8},{y+24}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    if on: b += ''.join(thin(x + 40 * math.cos(a), y + 40 * math.sin(a), x + 56 * math.cos(a), y + 56 * math.sin(a), '#f2a516', 4) for a in [k * math.pi / 4 - math.pi for k in range(5)])
    return b
def wire(pts, col=RED): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
def tick(x, y): return f'<path d="M{x-10},{y} l8,10 l14,-20" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x, y): return thin(x - 10, y - 10, x + 10, y + 10, RED, 6) + thin(x + 10, y - 10, x - 10, y + 10, RED, 6)

# ---------- flat-lay objects: each centred on (0,0), about 130 x 100 ----------
def o_notebook(): return rect(-48, -44, 96, 88, '#4aa3df', 6) + rect(-40, -37, 84, 74, '#fff', 3) + ''.join(thin(-30, -22 + k * 16, 34, -22 + k * 16, '#9bb8d8', 2) for k in range(4)) + ''.join(dot(-48, -30 + k * 20, 4) for k in range(4))
def o_notebook_cols(): return o_notebook() + thin(-5, -37, -5, 37, RED, 2) + thin(15, -37, 15, 37, RED, 2)
def o_pencil(): return pencil(-58, 0, 100, -18)
def o_eraser(): return rect(-30, -18, 60, 36, '#6fb6e8', 6) + rect(-30, -18, 28, 36, PINK, 6)
def o_ruler(): return sc(ruler_h(-60, -17, 120), 0, 0, 1, -12)
def o_scissors(): return sc(thin(-10, 0, 40, -30, INK, 7) + thin(-10, 0, 40, 30, INK, 7) + thin(-10, 0, 40, -30, STEEL, 3) + thin(-10, 0, 40, 30, STEEL, 3) + f'<ellipse class="o" cx="-34" cy="-16" rx="18" ry="12" fill="{RED}" transform="rotate(30 -34 -16)"/><ellipse class="o" cx="-34" cy="16" rx="18" ry="12" fill="{RED}" transform="rotate(-30 -34 16)"/>', 0, 0, 1)
def o_paper(n=1): return ''.join(sheet(-6 * k + 6, 6 * k - 6, 80, 100, -4 * k) for k in range(n - 1, -1, -1))
def o_a4(): return o_paper(2)
def o_newspaper(): return sc(rect(-52, -46, 104, 92, '#eae4d0', 3) + rect(-42, -38, 84, 14, '#6b6b78', 2) + ''.join(thin(-42, -12 + k * 11, 42, -12 + k * 11, '#8a8a98', 3) for k in range(5)), 0, 0, 1, -4)
def o_cup(f=WATER, n=1): return glass(-26, -42, 52, 84, .6 if f else 0, f or WATER)
def o_cups(): return glass(-62, -36, 44, 72, .55) + glass(-18, -36, 44, 72, .55) + glass(26, -36, 44, 72, .55)
def o_bowl(f='#e8b058', fill=None):
    b = f'<path class="o" d="M-60,-10 L60,-10 Q55,38 0,42 Q-55,38 -60,-10Z" fill="{f}"/>'
    if fill: b += f'<ellipse cx="0" cy="-10" rx="56" ry="9" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
    return b
def o_plate(): return f'<ellipse class="o" cx="0" cy="8" rx="64" ry="26" fill="{STEEL}"/><ellipse cx="0" cy="6" rx="42" ry="14" fill="#e3e7ee" stroke="{INK}" stroke-width="2"/>'
def o_coin(): return coin(0, 0, 30)
def o_jar(f=WATER, lid=RED, oil=False):
    b = f'<rect class="o" x="-30" y="-34" width="60" height="78" rx="10" fill="{GLASS}"/><rect x="-27" y="-6" width="54" height="47" rx="7" fill="{f}" stroke="{INK}" stroke-width="2"/>' + rect(-32, -48, 64, 18, lid, 5)
    return b
def o_bottle_oil(): return f'<path class="o" d="M-18,-48 L18,-48 L18,-30 Q34,-20 34,0 L34,44 L-34,44 L-34,0 Q-18,-20 -18,-30Z" fill="#f6d54a"/>' + rect(-14, -58, 28, 14, RED, 3)
def o_torch(): return sc(rect(-60, -16, 80, 32, '#e8593b', 8) + poly([(20, -16), (54, -30), (54, 30), (20, 16)], '#4a4f66') + rect(-30, -20, 12, 8, '#ffd84a', 2), 0, 0, 1, -10) + ''.join(thin(66, y, 96, y + (y * .4), '#f2a516', 4) for y in (-14, 0, 14))
def o_balloon(): return el(0, -10, 38, 46, '#e8593b') + poly([(-6, 34), (6, 34), (0, 42)], '#e8593b') + curve_plain('M0,42 Q-14,60 4,72')
def curve_plain(d): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="3"/>'
def o_tissue(): return sc(rect(-44, -26, 88, 52, '#fff', 12) + curve_plain('M-30,-10 Q-10,0 10,-10 T40,-8') + curve_plain('M-30,8 Q-10,18 10,8 T40,10'), 0, 0, 1, -5)
def o_beans(col='#f0d490', n=14, ring=None):
    pts = [(-40, -20), (-14, -28), (14, -22), (40, -16), (-34, 4), (-8, -4), (20, 2), (44, 8), (-36, 26), (-10, 22), (14, 28), (38, 30), (0, 8), (-22, -10)]
    return ''.join(el(x, y, 9, 6, col, k * 25) for k, (x, y) in enumerate(pts[:n]))
def o_beans2(): return o_beans('#f5e6c8', 7).replace('<ellipse', '<ellipse', 1) + ''.join(el(x, y, 9, 6, '#6b3a22', k * 30) for k, (x, y) in enumerate([(-30, 30), (-4, 28), (22, 32), (-44, 8), (40, 28), (46, 6), (-18, 12)]))
def o_calc(): return rect(-34, -48, 68, 96, '#4a4f66', 8) + rect(-26, -40, 52, 20, '#cfe9d0', 3) + ''.join(circ(-18 + c * 18, -4 + r * 20, 6, '#e8e8ee') for r in range(3) for c in range(3))
def o_thread(): return rect(-20, -30, 40, 12, '#c9a36a', 3) + rect(-20, 18, 40, 12, '#c9a36a', 3) + rect(-18, -18, 36, 36, '#e8593b', 2) + curve_plain('M18,-4 Q60,0 70,30') 
def o_straw(): return sc(rect(-60, -6, 120, 12, '#f2a6b8', 6) + thin(-40, -6, -40, 6, '#fff', 3) + thin(0, -6, 0, 6, '#fff', 3) + thin(40, -6, 40, 6, '#fff', 3), 0, 0, 1, -15)
def o_tape(): return circ(0, 0, 36, '#f6e08a') + circ(0, 0, 16, CREAM) + rect(20, 22, 44, 22, '#f6e08a', 2)
def o_stone(): return path('M-40,20 Q-48,-20 -10,-30 Q30,-36 44,0 Q54,26 20,30 Z', '#a8a8b2')
def o_stones(): return sc(o_stone(), -26, 8, .5) + sc(o_stone(), 26, -10, .45) + sc(o_stone(), 26, 26, .4) + sc(o_stone(), -20, -22, .35)
def o_grass(): return ''.join(f'<path class="o" d="M{x},34 Q{x+d},0 {x+d*2},-34 Q{x+d*2+10},0 {x+18},34Z" fill="#7ab648"/>' for x, d in ((-40, -8), (-22, 6), (-4, -4), (14, 8), (30, -2)))
def o_plant(): return rect(-30, 6, 60, 44, '#c9663c', 6) + rect(-36, 0, 72, 14, '#d9774a', 4) + ''.join(el(x, y, 20, 9, '#5fae4a', r) for x, y, r in ((-20, -14, -40), (20, -14, 40), (0, -34, 90), (-24, -34, -60), (24, -34, 60))) + thin(0, 0, 0, -34, '#3b7a2c', 4)
def o_dominoes(): return ''.join(sc(rect(-8, -26, 16, 52, '#fff', 3) + thin(-8, 0, 8, 0, INK, 2) + dot(0, -12, 2.5) + dot(0, 12, 2.5), -50 + k * 25, 4 + (k % 2) * 2, 1, -10 + k * 5) for k in range(5))
def o_lids(): return sc(o_plate(), -22, -14, .8) + sc(o_plate(), 22, 18, .8)
def o_rope(): return f'<path d="M-50,10 C-60,-40 40,-50 50,0 C60,34 -10,44 -20,4" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M-50,10 C-60,-40 40,-50 50,0 C60,34 -10,44 -20,4" fill="none" stroke="{ORG}" stroke-width="5" stroke-linecap="round"/>' + rect(-62, 4, 14, 30, RED, 5) + rect(40, -12, 14, 30, RED, 5)
def o_lemon(): return el(0, 0, 40, 28, '#f6e24a', -10) + poly([(36, -10), (46, -6), (38, 0)], '#f6e24a')
def o_card(): return sc(rect(-44, -32, 88, 64, '#bfe3f5', 6) + rect(-34, -22, 38, 8, '#fff', 2) + ''.join(thin(-34, -4 + k * 10, 34, -4 + k * 10, '#fff', 3) for k in range(3)), 0, 0, 1, -5)
def o_clock(): return circ(0, 0, 40, '#fff') + ''.join(thin(34 * math.sin(a), -34 * math.cos(a), 28 * math.sin(a), -28 * math.cos(a), INK, 3) for a in [k * math.pi / 6 for k in range(12)]) + thin(0, 0, 0, -26, INK, 4) + thin(0, 0, 18, 8, RED, 4)
def o_slips(): return ''.join(sheet(-39 + k * 26, -8 + (k % 2) * 16, 34, 50, -8 + k * 8) for k in range(4))
def o_pen(): return sc(rect(-52, -7, 90, 14, '#4a4f66', 6) + poly([(38, -7), (54, 0), (38, 7)], STEEL) + rect(-52, -7, 18, 14, '#4aa3df', 3), 0, 0, 1, -20)
def o_pens(): return sc(o_pen(), 0, -10, 1) + sc(o_pen(), 8, 14, 1, 14).replace('#4a4f66', '#e8593b')
def o_colpencils(): return ''.join(sc(poly([(0, -6), (80, -6), (96, 0), (80, 6), (0, 6)], c) + poly([(80, -6), (96, 0), (80, 6)], '#f2d3a0'), -50, -22 + k * 14, 1, -6 + k * 3) for k, c in enumerate((RED, BLUE, GREEN, YEL, ORG)))
def o_cardboard(): return sc(rect(-48, -34, 96, 68, '#c9a36a', 3) + ''.join(thin(-44 + k * 14, -20, -44 + k * 14, 22, '#a9854a', 2) for k in range(7)), 0, 0, 1, -6)
def o_chairs(): return ''.join(f'<path class="o n" d="M{x},{y} L{x},{y-40} L{x+30},{y-40} L{x+30},{y} M{x},{y-18} L{x+30},{y-18}"/>' for x, y in ((-60, 38), (28, 38)))
def o_nuts(): return ''.join(el(x, y, 14, 9, '#c9a36a', r) for x, y, r in ((-30, -6, 20), (0, 6, -10), (26, -8, 30), (-16, 22, 0), (16, 24, 40)))
def o_pot(): return f'<path class="o" d="M-40,-10 L40,-10 L34,34 Q0,42 -34,34Z" fill="{STEEL}"/><ellipse cx="0" cy="-10" rx="40" ry="8" fill="#e3e7ee" stroke="{INK}" stroke-width="2"/>'
def o_phone(): return rect(-24, -44, 48, 88, '#2a2f45', 10) + rect(-18, -34, 36, 60, '#bfe3f5', 3) + circ(0, 35, 4, GREY)
def o_ground(): return f'<path class="o" d="M-60,10 Q-30,-16 0,-4 Q30,-18 60,10 L60,36 L-60,36Z" fill="#9a6a3c"/>' + ''.join(dot(x, y, 3, '#6b4a2a') for x, y in ((-30, 20), (0, 14), (28, 22), (14, 28), (-14, 28)))
def o_camera(): return rect(-40, -26, 80, 52, '#4a4f66', 8) + circ(0, 2, 20, '#bfe3f5') + circ(0, 2, 10, '#4aa3df') + rect(-30, -34, 22, 10, GREY, 3)
def o_cells(): return cell_holder(-70, -18).replace('150', '150')
def o_wire(): return wire([(-60, 20), (-20, -20), (20, 20), (60, -16)]) + wire([(-60, 34), (60, 34)], BLUE)
def o_ledr(): return sc(led(0, -8, False), 0, -6, .9)
def o_resistor(): return thin(-60, 0, 60, 0, INK, 4) + rect(-30, -13, 60, 26, '#e8c88a', 10) + ''.join(thin(x, -13, x, 13, c, 6) for x, c in ((-18, BROWN), (-6, '#222'), (6, RED), (20, '#c9a020')))
def o_bulbh(): return bulb(0, -10, False) 
def o_peg(): return rect(-8, -34, 16, 68, '#d9a566', 4)
def o_salt(c='#fff'): return o_bowl('#e8b058') + f'<path class="o" d="M-48,-10 Q0,-48 48,-10Z" fill="{c}"/>'
def o_spoon(): return sc(thin(-40, 0, 40, 0, INK, 10) + thin(-40, 0, 40, 0, '#c9ced8', 5) + f'<ellipse class="o" cx="52" cy="0" rx="18" ry="12" fill="#c9ced8"/>', 0, 0, 1, -20)
def o_ghee(): return o_jar('#f6e08a', '#4aa3df')
def o_tsp(): return sc(thin(-40, 0, 30, 0, INK, 8) + thin(-40, 0, 30, 0, '#c9ced8', 4) + f'<ellipse class="o" cx="42" cy="0" rx="14" ry="10" fill="#c9ced8"/>', 0, 0, 1, -20)
def o_lemon_half(): return circ(0, 0, 34, '#f6e24a') + circ(0, 0, 24, '#fff6b0') + ''.join(thin(0, 0, 22 * math.cos(a * math.pi / 4), 22 * math.sin(a * math.pi / 4), '#f6e24a', 3) for a in range(8))
def o_potato(): return el(0, 0, 44, 30, '#c9a36a', -10) + dot(-14, -6, 3, '#8a6a3a') + dot(12, 8, 3, '#8a6a3a')
def o_knife(): return sc(rect(-18, -8, 60, 16, '#c9ced8', 3) + rect(-62, -10, 46, 20, '#4a4f66', 6), 0, 0, 1, -15)
def o_board(): return rect(-56, -34, 112, 68, '#d9a566', 6) + rect(-50, -28, 100, 56, '#e8be82', 3)
def o_foodcol(): return rect(-16, -10, 32, 44, '#fff', 6) + rect(-12, -26, 24, 18, RED, 4) + circ(0, 12, 10, RED)
def o_colored_bottle(): return rect(-16, -10, 32, 46, '#f6d54a', 6) + rect(-12, -26, 24, 18, '#4aa3df', 4)
def o_soap(): return rect(-24, -20, 48, 62, '#8ad6a8', 10) + rect(-12, -36, 24, 18, '#4aa3df', 3) + rect(-6, -46, 28, 10, '#4aa3df', 3)
def o_bangle(): return circ(0, 0, 38, '#e0b84a') + circ(0, 0, 28, CREAM)
def o_tailor(): return sc(rect(-66, -10, 132, 20, '#f2e8b0', 4) + ''.join(thin(-60 + k * 10, -10, -60 + k * 10, -2 - (k % 5 == 0) * 4, INK, 2) for k in range(13)), 0, 0, 1, -8)
def o_lemon_whole(): return o_lemon()
def o_peppercorn(): return ''.join(circ(x, y, 7, '#3a2c28') for x, y in ((-30, -8), (-8, 4), (14, -10), (30, 8), (0, -24), (-20, 18)))
def o_khus(): return ''.join(dot(-36 + (k * 23) % 72, -26 + (k * 17) % 52, 4, '#8a6a3a') for k in range(24))
def o_sandfine(): return o_khus().replace('#8a6a3a', '#ffffff') + f'<path class="o" d="M-44,26 Q0,-30 44,26Z" fill="#fff"/>'
def o_puri(): return ''.join(circ(x, y, r, '#fff1d0') for x, y, r in ((-26, -8, 14), (4, -16, 16), (28, 2, 14), (-8, 12, 15), (16, 26, 12), (-38, 20, 11)))
def o_rice_bowl(): return o_bowl('#e8b058', '#fff1d0') + o_puri().replace('translate', 'translate')
def o_tray(): return rect(-60, -24, 120, 48, '#c9ced8', 8) + rect(-52, -17, 104, 34, '#e3e7ee', 5)
def o_bags(): return sc(book(0, 0, 100, 22, RED), 0, -14) + sc(book(0, 0, 100, 22, GREEN), 4, 12)
def o_slip(): return sheet(0, 0, 60, 76, -6, 3)
def o_cone(): return poly([(-30, -34), (30, -34), (0, 40)], '#fff')
def o_booklet(): return o_card()
def o_toothbrush(): return sc(rect(-58, -6, 90, 12, '#4aa3df', 6) + rect(30, -12, 30, 12, '#fff', 3) + ''.join(thin(34 + k * 6, -12, 34 + k * 6, -22, '#e8593b', 3) for k in range(5)), 0, 0, 1, -10)
def o_fridgeshelf(): return rect(-56, -30, 112, 60, '#d6eaf3', 4) + thin(-56, 0, 56, 0, INK, 3)
def o_helper_none(): return ''
def o_dice(): return rect(-24, -24, 48, 48, '#fff', 8) + dot(-11, -11, 4) + dot(11, 11, 4) + dot(0, 0, 4) + dot(11, -11, 4) + dot(-11, 11, 4)
def o_pin(): return circ(0, -14, 10, RED) + thin(0, -4, 0, 30, INK, 4)
def o_keys(): return circ(-24, -6, 14, '#e0b84a') + rect(-6, -10, 44, 8, '#e0b84a', 2) + thin(22, -2, 22, 8, INK, 3) + thin(32, -2, 32, 10, INK, 3)
def o_magnet(): return f'<path class="o" d="M-34,34 L-34,-4 A34,34 0 0 1 34,-4 L34,34 L14,34 L14,-4 A14,14 0 0 0 -14,-4 L-14,34Z" fill="{RED}"/>' + rect(-34, 22, 20, 12, '#e8e8ee', 1) + rect(14, 22, 20, 12, '#e8e8ee', 1)
def o_clip(): return f'<path d="M-30,10 L-30,-18 A10,10 0 0 1 -10,-18 L-10,22 A16,16 0 0 0 22,22 L22,-10" fill="none" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>'

def flat(uid, key, items, cols=None):
    n = len(items); cols = cols or (3 if n <= 6 else 4)
    rows = math.ceil(n / cols); cw = 800 / cols; rh = 540 / rows
    s = 1.8 if n <= 2 else 1.4 if n <= 4 else 1.15 if n <= 6 else 1.0
    b = ''
    for k, (lab, fn) in enumerate(items):
        r, c = divmod(k, cols); last = n - r * cols if r == rows - 1 else cols; cx = cw * c + cw / 2 + (cols - last) * cw / 2; cy = 35 + rh * r + rh / 2 - 12
        b += sc(fn(), cx, cy, s) + T(cx, cy + 66 * s + 12, lab, 's')
    put(uid, key, b)

def o_window(): return rect(-48, -48, 96, 96, '#8a6a3a', 4) + rect(-40, -40, 80, 80, '#bfe3f5', 2) + thin(0, -40, 0, 40, '#8a6a3a', 5) + thin(-40, 0, 40, 0, '#8a6a3a', 5)
def o_jug(): return f'<path class="o" d="M-28,-40 L28,-40 L34,40 L-34,40Z" fill="{GLASS}"/><path d="M-30,0 L30,0 L33,38 L-33,38Z" fill="{WATER}" stroke="{INK}" stroke-width="2"/>' + thin(34, -20, 52, -20, INK, 5) + thin(52, -20, 52, 12, INK, 5) + thin(34, 12, 52, 12, INK, 5)
def o_strainer(): return f'<path class="o" d="M-40,-6 L40,-6 Q36,34 0,36 Q-36,34 -40,-6Z" fill="#e3e7ee"/>' + thin(-40, -6, -64, -14, INK, 6) + ''.join(dot(x, y, 2, GREY) for x, y in ((-18, 8), (0, 14), (18, 8), (-6, 24), (10, 24)))
def o_leaves(): return ''.join(el(x, y, 22, 10, c, r) for x, y, r, c in ((-24, -8, -30, '#b8864a'), (14, -14, 20, '#9a7a3a'), (0, 14, 70, '#c9a050'), (30, 16, -40, '#a06a30'), (-34, 18, 30, '#8a6a30')))
def o_twigs(): return ''.join(thin(-50, y, 50, y + d, '#6b4a2a', 5) for y, d in ((-14, 8), (6, -10), (24, 4)))
def o_date(): return el(0, 0, 32, 20, '#6b3a22', -15) + thin(-14, -6, 14, 6, '#4a2a18', 2)
def o_groundnut(): return el(-14, 0, 26, 15, '#d9b27c', 8) + el(18, 6, 26, 15, '#d9b27c', -8) + thin(0, -6, 0, 14, '#a9854a', 2)
def o_nutshell(): return o_groundnut()
def o_envelope(): return rect(-44, -28, 88, 56, '#fff', 4) + f'<path d="M-44,-28 L0,6 L44,-28" fill="none" stroke="{INK}" stroke-width="3"/>'
def o_long_strip(): return sc(rect(-70, -9, 140, 18, '#fff', 2) + ''.join(thin(-60 + k * 20, -9, -60 + k * 20, -3, INK, 2) for k in range(7)), 0, 0, 1, -8)
def o_steel_tumbler(): return f'<path class="o" d="M-26,-40 L26,-40 L22,40 L-22,40Z" fill="{STEEL}"/><ellipse cx="0" cy="-40" rx="26" ry="6" fill="#e3e7ee" stroke="{INK}" stroke-width="2"/>'
def o_two_glass(): return o_cups()
def o_sugar(): return o_salt('#fff')
def o_turmeric(): return o_salt('#f2b520')
def o_water(): return o_cup()
def o_cup_empty(): return glass(-26, -42, 52, 84, 0)
def o_cells_holder(): return cell_holder(-75, -22)
def o_bulb_holder(): return bulb(0, -12, False) + rect(-30, 30, 60, 16, '#555a70', 4)

# ---------------- flat-lays ----------------
flat('sci.weather.forecasting.L5', 'flow.p1', [('Notebook', o_notebook), ('Window', o_window)])
flat('sci.weather.monsoon-and-oceans.L5', 'flow.p1', [('Notebook in columns', o_notebook_cols), ('Phone', o_phone)])
U = 'sci.what-is-life.edge-of-life.L5'
flat(U, 'flow.e1', [('A4 paper', o_a4), ('Ruler in mm', o_ruler), ('Pencil', o_pencil), ('Eraser', o_eraser), ('Scissors', o_scissors), ('Notebook', o_notebook)])
flat(U, 'flow.e2', [('Clear cups', o_cups), ('Water', o_jug), ('Cooking oil', o_bottle_oil), ('Salt', o_salt), ('Ghee', o_ghee), ('Teaspoons', o_tsp), ('White paper', o_paper)], 4)
flat(U, 'flow.a1', [('Vaccination card', o_card), ('Pencil', o_pencil), ('Notebook', o_notebook)])
flat(U, 'flow.a2', [('Newspaper', o_newspaper), ('Plain paper', o_paper), ('Ruler', o_ruler), ('Measuring tape', o_tailor), ('Pen', o_pen)])
flat(U, 'flow.a3', [('Wide plate', o_plate), ('Puffed rice', o_rice_bowl), ('Spoon', o_spoon)])
flat(U, 'flow.a4', [('Jars with lids', o_jar), ('Water', o_jug), ('Cooking oil', o_bottle_oil), ('Liquid soap', o_soap), ('Clock', o_clock), ('Notebook', o_notebook)])
flat(U, 'flow.a5', [('Plain paper', o_paper), ('Colour pencils', o_colpencils), ('Notebook', o_notebook)])
flat(U, 'flow.a6', [('Paper slips', o_slips), ('Pen', o_pen), ('Clock', o_clock)])
flat(U, 'flow.c1', [('Thin cardboard', o_cardboard), ('Scissors', o_scissors), ('Pencil', o_pencil), ('Paper', o_paper), ('Ruler', o_ruler)])
U = 'sci.what-is-life.inside-a-cell.L5'
flat(U, 'flow.e1', [('Large potato', o_potato), ('Food colour', o_foodcol), ('Steel tumbler', o_steel_tumbler), ('Water', o_jug), ('Knife and board', lambda: o_board() + sc(o_knife(), 0, 0, .8)), ('Ruler in mm', o_ruler), ('Spoon', o_spoon)], 4)
flat(U, 'flow.a1', [('Paper strip', o_long_strip), ('Coin', o_coin), ('Small token', lambda: circ(0, 0, 16, '#8fd0a0')), ('Ruler', o_ruler)])
flat(U, 'flow.a2', [('Dish-wash liquid', o_soap), ('Water', o_jug), ('Sugar', o_sugar), ('Wide plate', o_plate), ('Plain bangle', o_bangle), ('Drinking straw', o_straw), ('Pencil', o_pencil)], 4)
flat(U, 'flow.a3', [('Newspaper', o_newspaper), ('Steel tumbler', o_steel_tumbler), ('Tailor tape', o_tailor), ('Paper', o_paper), ('Pencil', o_pencil)])
flat(U, 'flow.p1', [('Newspaper', o_newspaper), ('Plate', o_plate), ('Lemon', o_lemon), ('Rajma beans', lambda: o_beans('#8a2f2a', 9)), ('Peppercorns', o_peppercorn), ('Khus khus', o_khus), ('Fine salt', o_sandfine), ('Sewing thread', o_thread)], 4)
flat(U, 'flow.c1', [('Thread', o_thread), ('Two chairs', o_chairs), ('Straw', o_straw), ('Groundnuts', o_nuts), ('Paper square', lambda: sheet(0, 0, 60, 60, -6)), ('Sticky tape', o_tape), ('Balloon', o_balloon), ('Stiff paper', o_cardboard)], 4)
flat('sci.animals.birds.L4', 'flow.a4', [('Notebook page', o_notebook), ('Pencil', o_pencil), ('Four slips', o_slips), ('Dry grass', o_grass)])
flat('sci.animals.insects.L4', 'flow.a3', [('Plain paper', o_paper)])
flat('sci.body.gut-and-bladder-health.L4', 'flow.a6', [('Balloon', o_balloon), ('Clean tissue', o_tissue)])
flat('sci.body.keeping-balance.L4', 'flow.a4', [('Coin', o_coin), ('Small stone', o_stone)])
flat('sci.body.messages-in-the-body.L4', 'flow.c1', [('Dominoes', o_dominoes), ('Two steel plates', o_lids), ('Paper', o_paper), ('Pencil', o_pencil)])
flat('sci.body.skeleton.L4', 'flow.a5', [('Groundnut in shell', o_groundnut), ('A date', o_date), ('Pencil', o_pencil), ('Notebook page', o_notebook)])
flat('sci.body.skeleton.L4', 'flow.p1', [('Notebook', o_notebook), ('Pencil', o_pencil), ('Skipping rope', o_rope)])
flat('sci.community.community-and-helpers.L4', 'flow.p1', [('Notebook', o_notebook), ('Pens', o_pens), ('Sheet of card', o_cardboard)])
flat('sci.ecology.how-ecosystems-change.L4', 'flow.p1', [('A patch of ground', o_ground), ('Notebook', o_notebook), ('Phone camera', o_phone), ('Four stones', o_stones)], 4)
flat('sci.ecology.interdependence.L4', 'flow.c1', [('Plate of soil', lambda: o_plate() + o_khus().replace('#8a6a3a', '#6b4a2a')), ('Dry leaves', o_leaves), ('Twigs', o_twigs), ('Tea strainer', o_strainer), ('Jug', o_jug), ('Clear glasses', o_cups)])
flat('sci.ecology.levels-of-life.L4', 'flow.a3', [('Potted plant', o_plant), ('Three papers', o_paper), ('Coloured pens', o_colpencils)])
flat('sci.ecology.populations.L4', 'flow.a1', [('Pale beans', lambda: o_beans('#f0d490')), ('Dark beans', lambda: o_beans('#6b3a22')), ('Paper, pencil', lambda: o_paper() + sc(o_pencil(), 0, 10, .8)), ('Calculator', o_calc)])
flat('sci.electricity.conductors-and-insulators.L4', 'flow.e1', [('Two AA cells', o_cells_holder), ('Wires', o_wire), ('Red LEDs', o_ledr), ('100 ohm resistor', o_resistor), ('Torch bulb', o_bulb_holder), ('Small cups', o_cups), ('Drinking water', o_jug)], 4)
flat('sci.light.lasers.L4', 'flow.ch1', [('Small torch', o_torch)])

# ================= set-up pictures =================
def abc_glasses(labs='ABC', lvl=.6, oils=(0, 0, 0), y=160, h=260, extra=''):
    b = table(y + h + 12)
    for k, l in enumerate(labs):
        x = 130 + k * 220
        b += glass(x, y, 140, h, lvl, oil=oils[k], line_=True) + T(x + 70, y + h + 56, l, 't')
    return b

U = 'sci.water.water-cycle.L5'
put(U, 'setup.e1.0', abc_glasses() + T(400, 100, 'same height, red line marks the level', 's'))
b = table(470) + glass(290, 230, 220, 260, .65, lab=None) + T(400, 530, 'A', 't')
for k, (x0, x1) in enumerate(((330, 300), (365, 350), (400, 400), (435, 450), (470, 500))):
    b += thin(x0 + 10, 470, x1, 140, '#3b7a2c', 6) + el(x1 - 22, 160 + k * 18, 26, 11, '#5fae4a', -30) + el(x1 + 24, 140 + k * 14, 26, 11, '#5fae4a', 30)
b += T(400, 80, 'leaves stay above the rim', 's') + thin(290, 232, 510, 232, INK, 3)
put(U, 'setup.e1.1', b)
b = abc_glasses(oils=(16, 16, 0)) + T(180, 110, 'oil on top', 's') + T(400, 110, 'oil on top', 's') + T(620, 110, 'open', 's')
put(U, 'setup.e1.2', b)
b = f'<rect class="o" x="40" y="60" width="720" height="360" fill="#bfe3f5"/>' + circ(660, 130, 46, '#ffd84a') + ''.join(thin(660 + 62 * math.cos(a), 130 + 62 * math.sin(a), 660 + 84 * math.cos(a), 130 + 84 * math.sin(a), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)])
b += rect(20, 410, 760, 30, '#d9a566', 4) + table(440)
for k, l in enumerate('ABC'):
    x = 90 + k * 170
    b += glass(x, 190, 120, 220, .55) + thin(x - 4, 190 + 220 * .4, x + 124, 190 + 220 * .4, RED, 4) + T(x + 60, 480, l, 't')
b += ruler_v(600, 190, 220) + T(660, 300, 'ruler', 's', 'start') + T(300, 100, 'bright windowsill', 's')
put(U, 'setup.e1.3', b)
# bowl pictures
def bowl(cx, cy, w, h, water=True, f='#e8b058'):
    b = f'<path class="o" d="M{cx-w/2},{cy} L{cx+w/2},{cy} Q{cx+w/2-20},{cy+h} {cx},{cy+h} Q{cx-w/2+20},{cy+h} {cx-w/2},{cy}Z" fill="{f}"/>'
    return b
b = table(440) + bowl(400, 260, 440, 190, f=STEEL)
b += f'<ellipse cx="400" cy="270" rx="212" ry="22" fill="{WATER}" stroke="{INK}" stroke-width="3"/>' + ''.join(dot(260 + (k * 53) % 280, 266 + (k * 7) % 12, 3, '#fff') for k in range(14))
b += sc(o_spoon(), 440, 235, 1.1) + sc(o_jug(), 110, 385, 1.2) + sc(o_salt(), 680, 400, 1.0) + T(110, 480, 'warm water', 's') + T(680, 480, 'salt', 's') + T(400, 110, 'stir until the salt is gone', 's')
put(U, 'setup.e2.0', b)
b = table(470) + bowl(400, 290, 440, 170, f=STEEL) + f'<ellipse cx="400" cy="300" rx="212" ry="18" fill="{WATER}" stroke="{INK}" stroke-width="3"/>'
b += f'<ellipse class="o" cx="400" cy="272" rx="240" ry="26" fill="#dfe3ea"/><ellipse cx="400" cy="266" rx="210" ry="16" fill="#eef1f6" stroke="{INK}" stroke-width="2"/>'
for x, y, r in ((330, 240, 10), (380, 226, 4), (440, 228, -8), (490, 242, 12), (400, 196, 6), (350, 190, -6), (455, 188, 10), (415, 150, -12)):
    b += f'<rect class="o" x="{x-26}" y="{y-26}" width="52" height="52" rx="8" fill="#e3f5fc" transform="rotate({r} {x} {y})" style="stroke-width:3"/>'
b += T(130, 190, 'ice cubes', 's') + thin(180, 195, 290, 215, INK, 2) + T(660, 260, 'steel plate', 's') + T(600, 350, 'salt water', 's') + T(400, 540, 'plate covers the bowl', 's')
put(U, 'setup.e2.1', b)
b = f'<path class="o" d="M120,110 L680,110 L650,150 L150,150Z" fill="#dfe3ea"/>' + T(400, 90, 'underside of the plate', 's')
for k, (x, r) in enumerate(((190, 7), (230, 12), (275, 8), (330, 16), (400, 10), (460, 19), (520, 9), (580, 14), (625, 8))):
    b += f'<path class="o" d="M{x},{150} q-{r*.8},{r*1.4} 0,{r*1.9} q{r*.8},-{r*.5} 0,-{r*1.9}Z" fill="{WATER}" style="stroke-width:3"/>'
for x, y in ((330, 262), (460, 290), (275, 330), (580, 310)): b += drop(x, y, .55)
b += bowl(400, 400, 440, 130, f=STEEL) + f'<ellipse cx="400" cy="410" rx="212" ry="14" fill="{WATER}" stroke="{INK}" stroke-width="3"/>' + T(660, 250, 'drops join', 's') + T(660, 290, 'and fall back', 's') + T(400, 590, 'small drops join into bigger drops', 's').replace('590', '574')
put(U, 'setup.e2.2', b)

# ---- ice ages ----
U = 'sci.weather.ice-ages.L5'
def seeds(x0, x1, y, n=9, col='#c9a020'): return ''.join(el(x0 + (x1 - x0) * (k + .5) / n, y, 6, 4.5, col) for k in range(n))
b = table(500) + glass(280, 120, 140, 370, .0) + f'<path d="M287,{490-70} L413,{490-70} L411,488 L289,488Z" fill="{WATER}" stroke="{INK}" stroke-width="2"/>' + seeds(292, 408, 478)
b += ruler_v(470, 190, 300) + T(540, 330, 'ruler', 's', 'start') + f'<path d="M440,{490-70} L450,{490-70} L450,488 L440,488" fill="none" stroke="{INK}" stroke-width="3"/>' + T(150, 410, 'layer 1:', 's') + T(150, 436, 'water 2 cm deep', 's') + thin(215, 440, 262, 450, INK, 2)
b += T(150, 250, 'mustard seeds', 's') + thin(150, 270, 288, 474, INK, 2) + T(350, 80, 'clear plastic tumbler', 's')
put(U, 'setup.e1.0', b)
b = f'<rect class="o" x="120" y="70" width="560" height="440" rx="18" fill="#e3f3fa"/><rect x="146" y="96" width="508" height="388" rx="8" fill="#f4fbfe" stroke="{INK}" stroke-width="3"/>' + thin(146, 300, 654, 300, INK, 5)
b += glass(330, 180, 70, 120, .0) + f'<path d="M336,250 L394,250 L392,298 L338,298Z" fill="{WATER}" stroke="{INK}" stroke-width="2"/>' + seeds(340, 390, 289, 6)
b += rect(420, 230, 76, 44, '#fff', 4) + T(458, 250, 'Mon', 's') + T(458, 270, '8 am', 's') + thin(400, 262, 420, 252, INK, 2)
for x, y in ((190, 150), (550, 140), (210, 380), (580, 400), (470, 360)): b += ''.join(thin(x - 18 * math.cos(a), y - 18 * math.sin(a), x + 18 * math.cos(a), y + 18 * math.sin(a), '#7cc4ee', 4) for a in (0, 1.05, 2.1))
b += T(400, 560, 'tumbler in the freezer', 's') + T(260, 340, 'shelf', 's')
put(U, 'setup.e1.1', b)
cols = ('#9ad3f0', '#b6e0f4', '#8ac8ea', '#a7d9f2', '#98cff0')
b = table(500) + glass(280, 70, 160, 420, 0)
for k in range(5):
    y1 = 484 - k * 78
    b += f'<rect x="290" y="{y1-76}" width="140" height="76" fill="{cols[k]}" stroke="{INK}" stroke-width="2"/>' + seeds(294, 426, y1 - 66, 9)
    b += T(250, y1 - 28, str(k + 1), 't', 'end')
b += ''.join(dot(300 + (k * 29) % 120, 410 + (k % 3) * 20, 3, '#8a6a3a') for k in range(5)) + ''.join(dot(310 + (k * 37) % 110, 250 + (k % 3) * 18, 2.5, '#222') for k in range(5)) + ''.join(dot(320 + (k * 41) % 100, 170 + (k % 2) * 16, 2.5, '#222') for k in range(4))
b += T(520, 150, 'seeds', 's', 'start') + T(520, 176, 'start each layer', 's', 'start') + thin(515, 160, 435, 148, INK, 2) + T(520, 330, 'brown flecks', 's', 'start') + thin(515, 326, 410, 415, INK, 2) + T(520, 260, 'black specks', 's', 'start') + thin(515, 256, 410, 255, INK, 2) + T(520, 90, 'oldest at the bottom', 's', 'start')
put(U, 'setup.e1.2', b)
# ---- monsoon ----
U = 'sci.weather.monsoon-and-oceans.L5'
top = [(115 + i * 6, 410 - 70 * math.exp(-i / 14) - 14 * math.exp(-i / 45) * math.sin(i / 5.5 + 1.0)) for i in range(0, 98)]
b = table(470) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in top)} 697,466 115,466" fill="{WATER}" stroke="{INK}" stroke-width="3"/>'
b += f'<path class="o n" d="M100,330 L100,470 L712,470 L712,330" style="stroke-width:6"/>'
b += curve('M600,260 C520,170 300,170 230,260') + T(430, 135, 'the heap slides back', 's') + T(400, 530, 'count the sloshes until the water is still', 's') + T(650, 400, 'tray', 's')
put(U, 'setup.e1.3', b)
# ---- cells divide: pudina ----
U = 'sci.what-is-life.cells-divide.L5'
def pleaf(x, y, up=True, r=0, s=1): return el(x, y + (-24 if up else 24) * s, 17 * s, 30 * s, '#5fae4a', 0 if up else 0) 
b = table(420, '#d9b27c') + f'<path d="M100,330 C300,350 500,300 720,320" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M100,330 C300,350 500,300 720,320" fill="none" stroke="#7ab648" stroke-width="9" stroke-linecap="round"/>'
def sy(x): return 330 + (20 * math.sin((x - 100) / 640 * math.pi * 1.1)) * (1 if x < 400 else .5) - (x - 100) * 0  # roughly along the curve
def stem_y(x): return 330 + 17 * math.sin((x - 100) / 640 * math.pi) * 0.9 - (x - 100) * 0.012 * 1 if False else 330 + (x - 100) * 0.02 - 0.0 * x
for x in (150, 280):
    yy = stem_y(x)
    b += el(x, yy - 34, 17, 32, '#5fae4a', 0) + el(x, yy + 34, 17, 32, '#5fae4a', 0) + circ(x, yy, 9, '#4a8a38')
b += el(98, 328, 16, 14, '#5fae4a') + circ(380, stem_y(380), 9, '#4a8a38') + circ(600, stem_y(600), 9, '#4a8a38') + el(660, stem_y(660) - 26, 38, 18, '#5fae4a', -20) + thin(600, stem_y(600), 640, stem_y(640) - 10, '#4a8a38', 5)
for x in (330, 430, 540): b +=  f'<line x1="{x}" y1="232" x2="{x}" y2="410" stroke="{RED}" stroke-width="4" stroke-dasharray="9 7"/>'
for lab, x in (('A', 215), ('B', 380), ('C', 485), ('D', 640)): b += T(x, 470, lab, 't')
b += T(215, 190, 'two nodes', 's') + T(215, 214, 'and leaves', 's') + T(380, 190, 'one node', 's') + T(380, 214, 'no leaves', 's') + T(485, 190, 'no node', 's') + T(640, 190, 'one leaf', 's')
put(U, 'setup.e1.0', b)
b = table(470) + glass(90, 190, 170, 280, .45)
for k, x in enumerate((125, 150, 175, 200, 225)):
    b += thin(x, 440, x + (k - 2) * 8, 215, '#3b7a2c', 6) + el(x + (k - 2) * 8 - 20, 220, 20, 10, '#5fae4a', -30) + el(x + (k - 2) * 8 + 20, 208, 20, 10, '#5fae4a', 30)
b += T(175, 520, 'A', 't')
for x, lab, kind in ((330, 'B', 'node'), (490, 'C', 'bare'), (650, 'D', 'leaf')):
    b += katori(x, 400, 120, 44, f2=WATER) + T(x + 60, 520, lab, 't')
    if kind == 'node': b += f'<path d="M{x+30},398 L{x+82},394" stroke="#7ab648" stroke-width="10" stroke-linecap="round"/>' + circ(x + 56, 394, 7, '#4a8a38')
    if kind == 'bare': b += f'<path d="M{x+32},398 L{x+86},396" stroke="#7ab648" stroke-width="10" stroke-linecap="round"/>'
    if kind == 'leaf': b += el(x + 60, 396, 34, 13, '#5fae4a', -8)
b += T(500, 340, 'pieces lie in shallow water', 's') + T(175, 150, 'lower nodes under water', 's')
put(U, 'setup.e1.1', b)
b = rect(160, 70, 480, 460, '#fff', 8) + ''.join(thin(180, 130 + k * 66, 620, 130 + k * 66, '#9bb8d8', 2) for k in range(6)) + thin(200, 70, 200, 530, RED, 2) + T(400, 108, 'tosses', 's')
rows = ('M F F M', 'F F M F', 'M M F F', 'F M M F', 'M F M M')
news = (1, 1, 1, 0, 1)
for k, (r, nw) in enumerate(zip(rows, news)):
    y = 170 + k * 66
    b += T(420, y + 8, r, 't') + (tick(580, y) if nw else '')
b += T(400, 570, 'tick each new result', 's')
put(U, 'setup.e2.2', b)
# ---- cells (teeth) ----
U = 'sci.what-is-life.cells.L5'
b = table(430, '#cfe0e6') + f'<ellipse class="o" cx="190" cy="300" rx="150" ry="60" fill="#fff"/><ellipse cx="190" cy="312" rx="100" ry="30" fill="#d6e6ee" stroke="{INK}" stroke-width="3"/>' + rect(170, 190, 16, 70, GREY, 4) + rect(130, 180, 70, 14, GREY, 4)
b += f'<path class="o" d="M320,420 L430,420 L420,452 Q375,462 330,452Z" fill="{STEEL}"/>'.replace('420 L430,420 L420,452 Q375,462 330,452', '380 L430,380 L420,420 Q375,432 330,420')
b += f'<ellipse cx="375" cy="382" rx="52" ry="7" fill="#e8593b" stroke="{INK}" stroke-width="2"/>' + sc(o_foodcol(), 500, 395, 1) + sc(o_toothbrush(), 610, 415, 1) + sc(o_torch(), 715, 395, .6) + T(375, 480, 'red water', 's') + T(500, 480, 'food colour', 's') + T(610, 520, 'toothbrush', 's') + T(715, 480, 'torch', 's') + T(190, 390, 'basin', 's')
put(U, 'setup.e1.0', b)
def tooth(x, y, w, h, stain, up=True):
    d = 1 if up else -1
    b = f'<path class="o" d="M{x-w/2},{y} Q{x-w/2-4},{y+d*h*.7} {x-w/4},{y+d*h} Q{x},{y+d*h*.85} {x+w/4},{y+d*h} Q{x+w/2+4},{y+d*h*.7} {x+w/2},{y}Z" fill="#fffdf5"/>'
    if stain: b += f'<path d="M{x-w/2+1},{y} L{x+w/2-1},{y} L{x+w/2-1},{y+d*stain*h*.28} L{x-w/2+1},{y+d*stain*h*.28}Z" fill="{RED}" opacity=".85"/>'
    return b
b = rect(40, 40, 720, 520, '#fff', 10)
for r, (gy, up) in enumerate(((100, True), (360, False))):
    b += rect(60, gy - (0 if up else 0), 680, 26, '#f4a6b8', 6) if up else rect(60, gy + 100, 680, 26, '#f4a6b8', 6)
    scs = ((0, 2, 1, 0, 3, 1), (1, 0, 0, 2, 1, 3))[r]
    for k, sct in enumerate(scs):
        x = 140 + k * 100
        b += tooth(x, gy + 26, 66, 100, sct, True) if up else tooth(x, gy + 100, 66, 100, sct, False)
        b += rect(x - 26, (gy + 150) if up else (gy + 135), 52, 44, '#fff6e0', 6) + T(x, (gy + 182) if up else (gy + 167), str(sct), 't')
put(U, 'setup.e1.3', b)

# ---- edge of life ----
U = 'sci.what-is-life.edge-of-life.L5'
b = table(520, '#d9b27c') + rect(60, 70, 680, 330, '#fff', 4)
for k in range(6): b += rect(80, 86 + k * 52, 640, 44, '#fffdf5', 2, 'style="stroke-width:3"')
b += thin(100, 108, 290, 108, RED, 5) + thin(100, 98, 100, 118, INK, 3) + thin(290, 98, 290, 118, INK, 3) + T(520, 116, 'Original, 100 mm', 's')
b += sc(ruler_h(0, 0, 340), 80, 430, 1) + sc(pencil(0, 0, 150, -10), 480, 470, 1) + T(400, 44, 'one sheet cut into 6 strips', 's')
put(U, 'setup.e1.0', b)
b = T(140, 36, 'Chain A: each line copies the one above', 's', 'start')
lens = (190, 194, 189, 197, 203, 199, 206, 211, 205, 214)
for k, L in enumerate(lens):
    y = 56 + k * 54
    b += rect(140, y, 560, 30, '#fffdf5', 2) + thin(160, y + 15, 160 + L, y + 15, INK, 5) + thin(160, y + 5, 160, y + 25, INK, 3) + thin(160 + L, y + 5, 160 + L, y + 25, INK, 3) + T(110, y + 24, str(k + 1), 't', 'end')
    if k < 9: b += poly([(412, y + 33), (428, y + 33), (420, y + 47)], INK)
put(U, 'setup.e1.2', b)
b = table(520, '#d9b27c')
for k, (lab, y) in enumerate((('salt', 0), ('sugar', 0), ('turmeric', 0), ('ghee', 0))):
    x = 40 + k * 190
    b += glass(x, 345, 140, 150, .5, '#f2cf4a') + glass(x, 150, 140, 150, .5, WATER) + T(x + 70, 545, lab, 't')
b += T(40, 130, 'water (back row)', 's', 'start') + T(40, 330, 'oil (front row)', 's', 'start')
b = b.replace('y="140"', 'y="140"')
put(U, 'setup.e2.0', b)
# ---- inside a cell ----
U = 'sci.what-is-life.inside-a-cell.L5'
b = table(500, '#d9b27c') + rect(200, 120, 400, 360, '#e8dcc0', 14) + rect(260, 180, 280, 240, '#fff', 4)
b += f'<path d="M200,120 L600,120 L600,480 L200,480Z" fill="none"/>'
b = table(500, '#d9b27c') + rect(190, 130, 420, 350, '#b8864a', 20) + rect(240, 180, 320, 250, '#fff6e8', 6) + rect(240, 180, 320, 250, 'none', 6, 'style="stroke-width:3"')
b = table(500) + rect(190, 130, 420, 340, '#d99090', 8) + rect(250, 190, 300, 220, '#fff6e8', 4) + T(400, 310, 'white middle', 's')
b += ruler_h(130, 100, 270) + f'<path d="M190,86 L190,100 M250,86 L250,100" stroke="{INK}" stroke-width="3"/>' + T(220, 70, 'rim', 's') + T(640, 250, 'coloured rim', 's', 'start') + thin(635, 245, 600, 250, INK, 2) + T(400, 540, 'cut in half: measure the rim in mm', 's')
put(U, 'setup.e1.2', b)
def cube(x, y, s, col='#e8c88a'):
    return f'<polygon class="o" points="{x},{y} {x+s},{y-s*.5} {x+2*s},{y} {x+s},{y+s*.5}" fill="{col}"/><polygon class="o" points="{x},{y} {x+s},{y+s*.5} {x+s},{y+s*1.5} {x},{y+s}" fill="#d9b570"/><polygon class="o" points="{x+s},{y+s*.5} {x+2*s},{y} {x+2*s},{y+s} {x+s},{y+s*1.5}" fill="#c9a360"/>'
b = table(480) + sc(o_plate(), 130, 420, 1.2) + cube(95, 340, 38) + sc(o_pot(), 400, 410, 1.4) + cube(364, 316, 34, '#f6e3b0') + T(130, 540, 'raw', 't') + T(400, 540, 'boiled', 't') + T(670, 540, 'grated', 't')
for k in range(3): b += f'<path d="M{370+k*30},280 q-12,-20 0,-38 q12,-18 0,-36" fill="none" stroke="#9aa3b0" stroke-width="5" stroke-linecap="round"/>'
b += sc(o_plate(), 670, 420, 1.2) + f'<path class="o" d="M610,420 Q640,330 680,350 Q720,340 740,420Z" fill="#f2dfa8"/>' + ''.join(thin(625 + k * 12, 405, 632 + k * 12, 370 + (k % 3) * 10, '#d9b570', 3) for k in range(8))
b += T(400, 120, 'three equal cubes', 's')
put(U, 'setup.e2.0', b)
b = table(480)
for k, (lab, mode) in enumerate((('raw', 'bub'), ('boiled', 'none'), ('grated', 'foam'))):
    x = 90 + k * 230
    b += glass(x, 160, 150, 300, .55, '#d9f0f8')
    if mode == 'bub':
        b += sc(cube(0, 0, 26, '#e8c88a'), x + 50, 340, 1) + ''.join(circ(x + 38 + (j * 17) % 70, 330 + (j * 29) % 40 - 40 * 0, 4, '#fff') for j in range(7))
    if mode == 'none': b += sc(cube(0, 0, 26, '#f6e3b0'), x + 50, 380, 1)
    if mode == 'foam':
        b += f'<path d="M{x+4},300 L{x+146},300 L{x+142},{250-90} L{x+8},{250-90}Z" fill="#fff" stroke="{INK}" stroke-width="2" style="display:none"/>' + ''.join(circ(x + 22 + (j * 31) % 108, 262 - (j * 13) % 60 + (0 if j % 2 else -10), 14 + (j % 3) * 3, '#fff') for j in range(14)) + f'<path d="M{x+20},400 q20,-12 40,0 t40,0 t40,0 L{x+120},430 L{x+30},430Z" fill="#f2dfa8" stroke="{INK}" stroke-width="2"/>'
    b += T(x + 75, 530, lab, 't')
b += ruler_v(740, 140, 320) + T(400, 100, 'measure the foam with a ruler', 's').replace('400', '330')
put(U, 'setup.e2.2', b)

# ---- keys and kingdoms ----
U = 'sci.classification.keys-and-kingdoms.L4'
def qbox(x, y, s, w=150, h=46, f='#fff', lw=None): return rect(x - w / 2, y - h / 2, w, h, f, 10) + T(x, y + 8, s, 's')
b = qbox(400, 90, 'Is it round?', 180) + qbox(220, 230, 'Is it dark?', 170) + qbox(580, 230, 'Is it big?', 170)
b += thin(340, 113, 250, 207, INK, 3) + thin(460, 113, 550, 207, INK, 3) + T(280, 150, 'yes', 's') + T(520, 150, 'no', 's')
for x, nm, mk in ((110, 'Rajma', 'tick'), (330, 'Chana', 'cross'), (490, 'Moong', 'tick'), (680, 'Peas', 'cross')):
    px = 220 if x < 400 else 580
    b += thin(px, 253, x, 360, INK, 3) + rect(x - 60, 360, 120, 46, '#fdf0c8', 10) + T(x, 392, nm, 's') + (tick if mk == 'tick' else cross)(x, 450)
b += f'<ellipse cx="220" cy="230" rx="112" ry="40" fill="none" stroke="{RED}" stroke-width="6"/>' + T(30, 140, 'the stranger went', 's', 'start') + T(110, 166, 'a different way here', 's', 'start').replace('110', '30') 
put(U, 'setup.e1.3', b)
b = qbox(400, 70, '?', 70, 40)
for x in (200, 600): b += thin(400, 90, x, 150, INK, 3) + qbox(x, 170, '?', 70, 40)
for x in (100, 300, 500, 700):
    px = 200 if x < 400 else 600
    b += thin(px, 190, x, 250, INK, 3) + qbox(x, 270, '?', 70, 40)
for k in range(8):
    x = 55 + k * 90; px = 100 + (k // 2) * 200
    b += thin(px, 290, x, 400, INK, 3) + rect(x - 38, 400, 76, 42, '#fdf0c8', 8) + T(x, 429, 'name', 's')
b += T(400, 510, 'each question splits the group in half', 's')
put(U, 'setup.e2.0', b)
b = ''
names = ('rajma', 'chana', 'moong', 'peas')
for k, nm in enumerate(names):
    x, y = 30 + k * 110, 90 + k * 115
    b += qbox(x + 80, y, f'Is it {nm}?', 190, 46) + (arrow(x + 80, y + 24, x + 80 + 100, y + 115 - 24) if k < 3 else '') + rect(x + 250, y - 23, 150, 46, '#fdf0c8', 10) + T(x + 325, y + 8, nm.capitalize(), 's') + arrow(x + 176, y, x + 246, y) + T(x + 211, y - 10, 'yes', 's')
b += T(100, 570, 'if not, go on to the next question', 's', 'start')
put(U, 'setup.e2.1', b.replace(f'{90+0*150+80}', f'{90+0*150+80}'))

# ---- ecosystems ----
U = 'sci.ecology.how-ecosystems-change.L4'
KINDS = (('barnacle', '#d9d4c4'), ('limpet', '#b8a8d8'), ('snail', '#e8a85a'), ('anemone', '#f08a9a'), ('mussel', '#4a5a9a'))
def board(x0, y0, cs=62, rows=4, cols=5, pat=lambda r, c: (r + c) % 5):
    b = ''
    for r in range(rows):
        for c in range(cols): b += f'<rect x="{x0+c*cs}" y="{y0+r*cs}" width="{cs}" height="{cs}" fill="{KINDS[pat(r, c)][1]}" stroke="{INK}" stroke-width="3"/>'
    return b
def legend(y, items=KINDS):
    b = ''; w = 800 / len(items)
    for k, (n, c) in enumerate(items): b += circ(w * k + 30, y, 12, c) + T(w * k + 50, y + 8, n, 's', 'start')
    return b
b = board(50, 120) + board(440, 120) + T(205, 90, 'Board A', 't') + T(595, 90, 'Board B', 't') + coin(600 + 30, 150 + 32, 24).replace('#e0b84a', '#f5c96a') + T(700, 420, '', 's')
b += T(595, 430, 'coin = starfish', 's') + legend(540) + thin(595, 440, 630, 190, INK, 0)
put(U, 'setup.e1.0', b)
b = rect(100, 140, 120, 120, '#fff', 14) + dot(130, 170, 12) + dot(160, 200, 12) + dot(190, 230, 12) + T(160, 310, 'roll a dice', 's')
for k, (n, c) in enumerate(KINDS[:4]): b += T(350, 160 + k * 70, str(k + 1), 't') + circ(410, 152 + k * 70, 20, c) + T(450, 160 + k * 70, n, 't', 'start')
put(U, 'setup.e1.2', b.replace(T(160, 310, 'roll a dice', 's'), T(160, 310, 'dice shows 3', 's')))
mus = {(0, 1), (1, 3), (2, 0), (3, 2), (2, 4)}
b = board(130, 70, 100, 4, 5, lambda r, c: 4 if (r, c) in mus else ((r * 2 + c) % 4))
def sq(r, c): return (130 + c * 100 + 50, 70 + r * 100 + 50)
for (r, c) in sorted(mus):
    for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        rr, cc = r + dr, c + dc
        if 0 <= rr < 4 and 0 <= cc < 5 and (rr, cc) not in mus:
            x1, y1 = sq(r, c); x2, y2 = sq(rr, cc)
            b += arrow(x1 + (x2 - x1) * .15, y1 + (y2 - y1) * .15, x1 + (x2 - x1) * .72, y1 + (y2 - y1) * .72).replace('class="o"', 'class="o" stroke="#fff6e0"')
            break
b += legend(520)
put(U, 'setup.e1.3', b)
b = f'<rect class="o" x="20" y="40" width="760" height="300" fill="#bfe3f5"/>' + circ(690, 110, 40, '#ffd84a') + rect(0, 340, 800, 30, '#d9a566', 4) + table(370)
b += rect(70, 380, 280, 70, '#5a3a22', 10) + ''.join(dot(90 + (k * 37) % 240, 392 + (k * 11) % 40, 4, '#3a2412') for k in range(14)) + T(210, 490, 'soil', 't')
b += rect(450, 380, 280, 70, '#e8d08a', 10) + ''.join(sc(sheet(0, 0, 36, 20, k * 30 - 40, 2), 470 + (k * 53) % 240, 400 + (k * 17) % 30, .8) for k in range(6)) + T(590, 490, 'sand and torn newspaper', 't')
b += T(400, 520 + 30, '', 's')
put(U, 'setup.e2.0', b)
b = table(480, '#b8864a') + rect(300, 380, 150, 110, '#5a3a22', 8, '') + ''.join(dot(320 + (k * 29) % 110, 410 + (k * 17) % 60, 4, '#3a2412') for k in range(10))
b = table(480) + rect(250, 400, 180, 90, '#5a3a22', 8) + f'<path class="o" d="M340,400 Q338,330 345,285" fill="none" style="stroke-width:9;stroke:#3b7a2c"/>' + el(318, 288, 30, 13, '#5fae4a', -20) + el(372, 280, 30, 13, '#5fae4a', 20) + ruler_v(500, 160, 330)
b += T(560, 440, 'mm', 's', 'start') + T(180, 300, 'count and measure', 's', 'start').replace('180', '60') + T(60, 330, 'the sprouts', 's', 'start')
put(U, 'setup.e2.2', b)
# ---- levels of life: tumblers A and B ----
U = 'sci.ecology.levels-of-life.L4'
def two_tumblers(stems=False, oil=False, bag=False, drops=False, ruler=False, sill=False, lvlA=.75):
    b = ''
    if sill: b += f'<rect class="o" x="20" y="70" width="760" height="390" fill="#bfe3f5"/>' + circ(700, 140, 40, '#ffd84a') + rect(0, 460, 800, 24, '#d9a566', 4) + table(484)
    else: b += table(470)
    for k, lab in enumerate('AB'):
        x = 200 + k * 300; y = 230; w = 170; h = 230
        lvl = lvlA if k == 0 else .75
        b += glass(x, y, w, h, lvl, oil=14 if oil else 0) + rect(x + w - 44, y + 60, 28, 110, '#f6e08a', 2, 'style="stroke-width:2"') + thin(x - 6, y + h * .25, x + w + 6, y + h * .25, RED, 4)
        if stems and k == 0:
            for j in range(6): b += thin(x + 40 + j * 18, y + h - 8, x + 34 + j * 20, y - 80, '#3b7a2c', 5) + el(x + 24 + j * 20, y - 80 + (j % 2) * 20, 22, 10, '#5fae4a', -30) + el(x + 50 + j * 20, y - 66 + (j % 2) * 16, 22, 10, '#5fae4a', 30)
        if bag and k == 0:
            b += f'<path d="M{x-12},{y-120} Q{x+85},{y-150} {x+w+12},{y-120} L{x+w-4},{y+10} Q{x+85},{y+30} {x+4},{y+10}Z" fill="#ffffff" fill-opacity=".45" stroke="{INK}" stroke-width="3"/>' + rect(x + 70, y + 6, 30, 10, ORG, 3)
            if drops: b += ''.join(drop(x + 10 + (j * 41) % 150, y - 90 + (j * 23) % 80, .35) for j in range(6))
        b += T(x + w / 2, 540, lab, 't')
    return b
put(U, 'setup.e1.0', two_tumblers() + T(400, 120, 'tape on the side, pen line at the water level', 's'))
put(U, 'setup.e1.1', two_tumblers(stems=True, oil=True) + T(400, 40, 'oil floats on the water in both', 's'))
put(U, 'setup.e1.2', two_tumblers(stems=True, oil=True, bag=True, sill=True) + T(400, 44, 'bright sill, away from a fan', 's'))
b = two_tumblers(stems=True, oil=True, bag=True, drops=True, sill=True, lvlA=.66) + ruler_v(70, 270, 190) + T(400, 44, 'drops inside the bag', 's')
b += thin(190, 230 + 230 * .25, 190, 230 + 230 * .34, INK, 4) + thin(182, 230 + 230 * .25, 198, 230 + 230 * .25, INK, 3) + thin(182, 230 + 230 * .34, 198, 230 + 230 * .34, INK, 3) + T(150, 300, 'gap', 's', 'end')
put(U, 'setup.e1.3', b)
# ---- populations ----
U = 'sci.ecology.populations.L4'
b = ''
b += f'<ellipse class="o" cx="210" cy="320" rx="170" ry="80" fill="{STEEL}"/><ellipse cx="210" cy="316" rx="130" ry="52" fill="#e3e7ee" stroke="{INK}" stroke-width="2"/>' + T(210, 210, 'Plate B, years 1 to 3', 't') + T(210, 440, 'empty', 's')
b += f'<ellipse class="o" cx="590" cy="320" rx="170" ry="80" fill="{STEEL}"/><ellipse cx="590" cy="316" rx="130" ry="52" fill="#e3e7ee" stroke="{INK}" stroke-width="2"/>' + T(590, 210, 'Plate B, year 4', 't') + T(590, 440, '24 beans', 's')
b += ''.join(el(530 + c * 24, 296 + r * 14, 10, 6, '#f0d490', (r * 6 + c) * 33) for r in range(4) for c in range(6)) + arrow(380, 320, 410, 320)
put(U, 'setup.e2.2', b + T(400, 100, 'nothing falls in until year 4', 's'))

# ---- electricity: conductors ----
U = 'sci.electricity.conductors-and-insulators.L4'
b = table(560) + sc(cell_holder(0, 0), 100, 460, 1) + sc(led(0, 0, False), 380, 190, 1)
b += wire([(100, 482), (70, 482), (70, 256), (372, 256)]) + wire([(388, 242), (430, 262)]) + wire([(380 + 60, 262), (440, 262)], '#e8593b')
b += thin(430, 262, 548, 262, INK, 5) + rect(460, 247, 70, 30, '#e8c88a', 12) + ''.join(thin(x, 247, x, 277, c, 6) for x, c in ((478, BROWN), (492, '#222'), (506, RED), (520, '#c9a020')))
b += wire([(548, 262), (700, 262), (700, 482), (250, 482)], BLUE)
b += T(300, 236, 'long leg', 's', 'end') + T(430, 214, 'short leg', 's', 'start') + T(495, 320, 'resistor', 's') + T(175, 540, 'two cells', 's') + T(380, 150, 'LED', 's') + T(150, 440, '+', 't') + T(228, 440, '−', 't')
put(U, 'setup.e1.0', b)
b = table(400)
for k, l in enumerate('ABCDE'):
    x = 40 + k * 150
    b += glass(x, 180, 110, 160, .5, ('#d9f0f8', '#d9f0f8', '#f4f0c8', '#f6e86a', '#e8eef2')[k]) + T(x + 55, 380, l, 't')
b += sc(o_tsp(), 120, 460, 1) + sc(o_salt(), 280, 480, .9) + sc(o_salt('#fff'), 460, 480, .9) + sc(o_lemon_half(), 620, 480, 1)
b += T(120, 545, 'teaspoon', 's') + T(280, 545, 'salt', 's') + T(460, 545, 'sugar', 's') + T(620, 545, 'lemon', 's') + T(400, 120, 'five identical cups, half full', 's')
put(U, 'setup.e1.2', b)
b = f'<rect class="o" x="150" y="410" width="500" height="20" rx="4" fill="#4a4f66"/>' + bulb(400, 170, False, True).replace('#e0b86a', '#f0a850') + ''.join(thin(400 + 46 * math.cos(a), 170 + 46 * math.sin(a), 400 + 58 * math.cos(a), 170 + 58 * math.sin(a), '#f2a516', 3) for a in (-2.4, -1.57, -.75))
b += wire([(380, 240), (300, 300), (150, 330), (150, 410)]) + wire([(420, 240), (500, 300), (650, 330), (650, 410)])
b += circ(150, 412, 8, '#c9ced8') + circ(650, 412, 8, '#c9ced8') + T(400, 460, 'pencil lead', 's') + T(400, 500, 'wire ends on the two ends of the lead', 's') + T(400, 70, 'dim orange', 't')
put(U, 'setup.e2.1', b)
# ---- switches ----
U = 'sci.electricity.switches.L4'
def pin(x, y): return circ(x, y, 14, RED) + circ(x - 4, y - 4, 4, '#fff')
def clipshape(x1, y1, x2, y2): return f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M{x1},{y1} L{x2},{y2}" stroke="#d4d8e2" stroke-width="6" stroke-linecap="round"/>'
b = rect(180, 290, 440, 190, '#c9a36a', 8) + sc(cell_holder(0, 0), 90, 110, 1) + sc(bulb(0, 0, False), 600, 150, 1)
b += wire([(90, 132), (50, 132), (50, 380), (270, 380)]) + wire([(600, 196), (600, 380), (530, 380)], BLUE) + wire([(240, 132), (560, 132), (560, 150)], '#e8593b')
b += pin(270, 380) + pin(530, 380) + clipshape(270, 380, 470, 340) + T(400, 520, 'clip hooked round one pin', 's')
put(U, 'setup.e1.0', b)
def swsym(x, y, closed=False):
    return pin(x - 28, y) + pin(x + 28, y) + (clipshape(x - 28, y, x + 28, y) if closed else clipshape(x - 28, y, x + 18, y - 28))
b = rect(40, 100, 340, 380, '#c9a36a', 8) + rect(420, 100, 340, 380, '#c9a36a', 8) + T(210, 70, 'in a row', 't') + T(590, 70, 'side by side', 't')
b += wire([(60, 300), (100, 300)]) + swsym(130, 300) + wire([(160, 300), (240, 300)]) + wire([(100, 300), (102, 300)]) + swsym(270, 300) + wire([(300, 300), (330, 300)]) + sc(bulb(0, 0, False), 345, 300, .6)
b += wire([(440, 300), (470, 300), (470, 200), (500, 200)]) + wire([(470, 300), (470, 400), (500, 400)]) + swsym(530, 200) + swsym(530, 400) + wire([(560, 200), (650, 200), (650, 400), (560, 400)]) + wire([(650, 300), (680, 300)]) + sc(bulb(0, 0, False), 695, 300, .6)
b += T(400, 540, 'guess the bulb before each try', 's')
put(U, 'setup.e1.1', b)
def card3(x0, cp):
    # top pin, A (left), B (right); cp: 'A' or 'B' = where clip points
    tx, ty = x0 + 100, 170; ax, ay = x0 + 30, 320; bx, by = x0 + 170, 320
    ex, ey = (ax, ay) if cp == 'A' else (bx, by)
    return rect(x0 - 10, 110, 220, 260, '#c9a36a', 8) + clipshape(tx, ty, tx + (ex - tx) * .8, ty + (ey - ty) * .8) + pin(tx, ty) + pin(ax, ay) + pin(bx, by) + T(ax, ay + 40, 'A', 's') + T(bx, by + 40, 'B', 's')
def foil(pts): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/><polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="#dfe3ea" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
b = card3(40, 'A') + card3(560, 'B')
b = rect(30, 110, 220, 260, '#c9a36a', 8) + rect(550, 110, 220, 260, '#c9a36a', 8)
# card 1: top (140,170) A(70,320) B(210,320); card 2: top (660,170) B(590,320) A(730,320)
b += foil([(70, 320), (70, 500), (730, 500), (730, 320)]) + foil([(210, 320), (210, 440), (590, 440), (590, 320)])
b += clipshape(140, 170, 100, 270) + clipshape(660, 170, 700, 270) + pin(140, 170) + pin(660, 170) + pin(70, 320) + pin(210, 320) + pin(590, 320) + pin(730, 320)
b += T(70, 360, 'A', 's') + T(210, 360, 'B', 's') + T(590, 360, 'B', 's') + T(730, 360, 'A', 's') + T(400, 560, 'A joined to A, B joined to B', 's')
put(U, 'setup.e1.2', b)
b = rect(30, 190, 220, 230, '#c9a36a', 8) + rect(550, 190, 220, 230, '#c9a36a', 8)
b += foil([(70, 390), (70, 520), (730, 520), (730, 390)]) + foil([(210, 390), (210, 480), (590, 480), (590, 390)])
b += pin(140, 250) + pin(660, 250) + pin(70, 390) + pin(210, 390) + pin(590, 390) + pin(730, 390) + clipshape(140, 250, 108, 345) + clipshape(660, 250, 692, 345)
b += sc(cell_holder(0, 0), 250, 70, 1) + sc(bulb(0, 0, True), 560, 100, 1)
b += wire([(250, 92), (140, 92), (140, 250)]) + wire([(400, 92), (528, 100)], '#e8593b') + wire([(560, 146), (660, 146), (660, 250)], BLUE) + T(325, 150, 'cell', 's') + T(560, 190, 'bulb glows', 's')
put(U, 'setup.e1.3', b)

# ---- energy sources and saving ----
U = 'sci.energy.sources-and-saving.L4'
def bagged_stack(x, y, w, n):
    b = ''
    cols = (BLUE, RED, GREEN, YEL, '#9a6ad8', ORG)
    for k in range(n): b += rect(x, y - (k + 1) * 36, w, 36, cols[k % 6], 4)
    return b + f'<rect x="{x-8}" y="{y-n*36-8}" width="{w+16}" height="{n*36+8}" rx="8" fill="#ffffff" fill-opacity=".35" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>'
py = 290
b = table(500) + bagged_stack(90, 500, 140, 6) + bagged_stack(570, 500, 140, 6)
b += rect(100, py - 8, 600, 16, YEL, 6) + circ(400, py + 112, 78, '#e8d6a8') + circ(400, py + 112, 8, GREY) + ''.join(thin(400, py + 112, 400 + 68 * math.cos(a), py + 112 + 68 * math.sin(a), '#c9b17a', 4) for a in [k * math.pi / 4 for k in range(8)])
b += rect(452, py - 20, 30, 40, '#f6e08a', 4) + ''.join(thin(456, py - 14 + k * 8, 478, py - 14 + k * 8, '#c0562b', 2) for k in range(4)) + thin(470, py + 20, 470, py + 150, INK, 3) + f'<path d="M470,{py+150} q10,0 10,-14 q0,-12 -12,-6" fill="none" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>'
b += T(160, 150, 'bagged books', 's') + T(400, 110, 'pencil', 's') + T(620, 150, 'taped ring with thread', 's') + thin(520, 160, 478, 262, INK, 2) + T(400, 535, 'paper clip hook', 's') + thin(430, 518, 470, 440, INK, 2) + T(400, 582, 'the wheel hangs clear of the floor', 's')
put(U, 'setup.e1.1', b)
b = rect(110, 80, 580, 390, '#fff', 8) + ''.join(thin(110, 150 + k * 80, 690, 150 + k * 80, '#9bb8d8', 3) for k in range(4)) + thin(400, 80, 400, 470, '#9bb8d8', 3) + thin(255, 150, 255, 470, '#9bb8d8', 3) + thin(545, 150, 545, 470, '#9bb8d8', 3)
b += T(330, 128, 'joules', 's') + T(470, 128, 'watts', 's') + T(180, 208, 'fast set', 's', 'middle') + T(180, 288, 'slow set', 's')
b = rect(110, 80, 580, 360, '#fff', 8) + thin(290, 80, 290, 440, INK, 3) + thin(490, 80, 490, 440, INK, 3) + thin(110, 150, 690, 150, INK, 3) + thin(110, 295, 690, 295, INK, 3)
b += T(390, 125, 'joules', 't') + T(590, 125, 'watts', 't') + T(200, 232, 'fast set', 's') + T(200, 372, 'slow set', 's') + ''.join(thin(330, y, 450, y, '#9bb8d8', 3) + thin(530, y, 650, y, '#9bb8d8', 3) for y in (232, 372)) + sc(pencil(0, 0, 100, -20), 440, 500, 1) + T(400, 560, 'work them out and write them in', 's')
put(U, 'setup.e2.2', b)
# ---- energy transfers ----
U = 'sci.energy.transfers.L4'
b = table(460) + f'<polygon class="o" points="110,430 590,330 700,356 220,456" fill="#d9a566"/>' + f'<polyline points="150,442 650,342" fill="none" stroke="{INK}" stroke-width="3"/>'
for d, lab in ((120, '10'), (250, '20'), (380, '30')):
    x = 110 + d * 1.0 + 0; y = 430 - d * .21 + 0
    b += thin(x + 56, y + 20 - 56 * .21 + 0, x + 56, y - 4 - 56 * .21 + 0, RED, 4)
b = table(470) + f'<polygon class="o" points="90,420 560,310 690,340 220,460" fill="#d9a566"/><polyline points="155,440 625,325" fill="none" stroke="{INK}" stroke-width="3"/>'
for x, y, lab in ((190, 432, '10 cm'), (330, 398, '20 cm'), (470, 364, '30 cm')):
    b += thin(x, y - 18, x, y + 20, RED, 5) + T(x + 6, y + 60, lab, 's')
b += T(110, 500, 'bottom end', 's', 'start') + T(400, 100, 'cereal-box card folded into a long V', 's') + T(400, 540, 'marks from the bottom end', 's')
put(U, 'setup.e1.0', b)
def ramp_side(x0=100):
    b = table(450) + ''.join(book(560, 440 - k * 26, 130, 26, c) for k, c in enumerate((BLUE, GREEN, RED)))
    b += f'<polygon class="o" points="{x0},446 {x0},436 640,{440-78-6} 640,{440-78+6}" fill="#d9a566"/>'.replace(f'{x0},446 {x0},436', f'{x0},448 {x0},432')
    return b
b = ramp_side() + rect(90, 430, 60, 20, '#f6e08a', 2) + T(120, 495, 'tape', 's') + f'<path d="M740,442 L750,442 L750,362 L740,362" fill="none" stroke="{INK}" stroke-width="3"/>' + T(700, 330, '10 cm', 't') + T(620, 520, 'books', 's') + T(400, 120, 'top end rests on the books', 's')
put(U, 'setup.e1.1', b)
b = ramp_side(80).replace('560', '640') if False else table(450)
b += f'<polygon class="o" points="80,200 80,214 420,436 420,450" fill="#d9a566"/>'
b += f'<ellipse cx="540" cy="452" rx="120" ry="22" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"/>'
b += f'<path class="o" d="M470,440 L610,440 L592,340 L488,340Z" fill="#fffdf5"/>' + f'<rect class="o" x="470" y="396" width="26" height="44" fill="{INK}" style="stroke-width:3"/>' + f'<ellipse cx="540" cy="340" rx="52" ry="9" fill="#e8e8ee" stroke="{INK}" stroke-width="3"/>'
b += T(520, 300, 'upside-down cup', 's') + T(300, 520, 'doorway faces the ramp', 's') + T(680, 500, 'pencil outline', 's', 'middle').replace('680', '690') + T(110, 160, 'ramp', 's')
put(U, 'setup.e1.2', b)
b = rect(60, 100, 440, 300, '#fff', 8) + thin(280, 100, 280, 400, INK, 3) + thin(60, 170, 500, 170, INK, 3) + thin(60, 250, 500, 250, INK, 3) + thin(60, 330, 500, 330, INK, 3)
b += T(170, 148, 'mark', 't') + T(390, 148, 'slide', 't') + ''.join(T(170, 220 + k * 80, lab, 's') + thin(310, 222 + k * 80, 470, 222 + k * 80, '#9bb8d8', 3) for k, lab in enumerate(('10 cm', '20 cm', '30 cm')))
b += ''.join(rect(580 + k * 60, 480 - h, 44, h, c, 3) for k, (h, c) in enumerate(((70, BLUE), (150, GREEN), (230, RED)))) + thin(560, 482, 780, 482, INK, 4) + T(670, 530, 'draw the bars', 's') + T(280, 450, 'try each mark three times', 's')
put(U, 'setup.e1.4', b)
b = table(470, '#d9b27c') + rect(40, 100, 580, 36, '#d9a566', 8) + rect(70, 136, 36, 334, '#b8864a', 4) + rect(596, 94, 30, 20, '#f6e08a', 2) + thin(610, 110, 610, 400, INK, 3)
b += sc(o_keys(), 610, 430, 1.5) + T(560, 76, 'thread taped to the table edge', 's', 'end') + T(560, 330, 'keys just above the floor', 's', 'end')
put(U, 'setup.e2.0', b)
b = table(470, '#d9b27c') + rect(100, 40, 320, 30, '#d9a566', 8) + rect(200, 34, 30, 20, '#f6e08a', 2) + thin(215, 56, 215, 385, INK, 3) + sc(o_keys(), 215, 410, 1.5) + rect(120, 460, 620, 34, '#fff', 3)
for x, lab in ((215, '0'), (415, '10'), (615, '20')): b += thin(x, 460, x, 494, INK, 3) + T(x, 540, lab, 't')
b += T(330, 120, 'thread taped to the table edge', 's', 'start') + T(560, 440, 'paper strip, marks in cm', 's')
put(U, 'setup.e2.1', b)

# ---- evolution ----
def tree_pic(order, y_top=130, y_bot=400, x0=60, x1=340, ycol=INK):
    """order: nested tuple of tip names, e.g. (('A','B'),('C',('D','E')))"""
    tips = []
    def leaves(n):
        if isinstance(n, str): tips.append(n)
        else: leaves(n[0]), leaves(n[1])
    leaves(order)
    n = len(tips); step = (x1 - x0) / (n - 1)
    pos = {t: x0 + k * step for k, t in enumerate(tips)}
    def depth(n): return 0 if isinstance(n, str) else 1 + max(depth(n[0]), depth(n[1]))
    D = depth(order); b = ''
    def draw(n):
        nonlocal b
        if isinstance(n, str): return pos[n], y_top
        xa, ya = draw(n[0]); xb, yb = draw(n[1])
        y = y_top + (y_bot - y_top) * (depth(n) / D) * .9 + (y_bot - y_top) * .08
        b += f'<path d="M{xa},{ya} L{xa},{y} L{xb},{y} L{xb},{yb}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        return (xa + xb) / 2, y
    rx, ry = draw(order)
    b += thin(rx, ry, rx, ry + 40, INK, 5)
    for t in tips: b += T(pos[t], y_top - 14, t, 't')
    return b
U = 'sci.evolution.family-tree-of-life.L4'
b = tree_pic((('A', 'B'), ('C', ('D', 'E'))), x0=60, x1=340) + tree_pic(((('E', 'D'), 'C'), ('A', 'B')), x0=460, x1=740)
b += thin(400, 80, 400, 500, GREY, 3) + T(200, 570, 'first tree', 's') + T(600, 570, 'two forks swung round', 's') + T(400, 40, 'same cousins, new order of the tips', 's')
put(U, 'setup.e1.3', b)
U = 'sci.evolution.human-origins.L4'
SEEDC = ('#e8593b', '#f6c744', '#4a8a38', '#4aa3df', '#8a4a2a', '#9a6ad8', '#f28c28', '#f4a6b8')
b = f'<circle class="o" cx="300" cy="300" r="240" fill="{STEEL}"/><circle cx="300" cy="300" r="205" fill="#e3e7ee" stroke="{INK}" stroke-width="3"/>'
for k, c in enumerate(SEEDC):
    a = k * math.pi / 4 + .2; cx, cy = 300 + 135 * math.cos(a), 300 + 135 * math.sin(a)
    for j in range(5): b += el(cx + 20 * math.cos(j * 1.26), cy + 20 * math.sin(j * 1.26), 9, 6, c, j * 36)
b += sc(o_jar('#fff'), 680, 330, 1.6).replace('#fff', '#fff') + ''.join(el(650 + (k * 17) % 60, 340 + (k * 23) % 80, 7, 5, SEEDC[k % 8], k * 30) for k in range(18)) + T(680, 480, 'spare jar', 's') + T(300, 570, '8 kinds, 5 of each = 40 seeds', 's')
put(U, 'setup.e1.0', b)
b = rect(60, 100, 680, 320, '#fff', 8) + thin(60, 180, 740, 180, INK, 3) + thin(60, 260, 740, 260, INK, 3) + thin(60, 340, 740, 340, INK, 3) + ''.join(thin(x, 100, x, 420, INK, 3) for x, in ((230,), (400,), (570,)))
b += ''.join(T(145 + k * 170, 152, lab, 's') for k, lab in enumerate(('start', 'stop 1', 'stop 2', 'stop 3')))
for r, row in enumerate(((8, 7, 6, 5), (8, 7, 5, 4), (8, 6, 6, 4))): b += ''.join(T(145 + k * 170, 312 - 80 + 80 * r + 0 + 0 + 0 + 0 + 0 + 0 + 0 + 0 + 8 - 8 + 0 + 8 + 0 + 52 - 52, str(v), 't') for k, v in enumerate(row))
b += T(400, 480, 'kinds left at each stop', 's') + T(400, 520, 'repeat the whole test three times', 's')
put(U, 'setup.e1.3', b)
# ---- forces: everyday e3.2 ----
U = 'sci.forces.everyday-forces.L4'
b = table(470) + ''.join(rect(260, 400 - k * 18, 220, 18, ('#d9e8f6', '#f6e0d9', '#e0f0d9')[k % 3], 2) for k in range(5)) + rect(260, 400, 220, 70, '#d9e8f6', 2)
b = table(470) + ''.join(rect(220, 330 + k * 22, 260, 22, ('#d9e8f6', '#f6e0d9', '#e0f0d9')[k % 3], 2) for k in range(6))
b = b.replace(rect(220, 330 + 5 * 22, 260, 22, '#e0f0d9', 2), rect(220, 330 + 5 * 22, 260, 22, '#e0f0d9', 2))
b += sc(o_magnet(), 360, 300, 1.0, 180).replace('rotate(180)', 'rotate(180)') + arrow(460, 300, 560, 300) + f'<path d="M360,490 L600,490" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>'
b += sc(o_clip(), 360, 500, .6) + arrow(400, 500, 520, 500).replace('class="o"', 'class="o" style="stroke-width:3"') + ruler_v(110, 330, 132) + T(400, 150, 'slide the magnet slowly along the top', 's') + T(400, 195, 'does the clip follow underneath?', 's') + T(400, 560, 'add squares of card until it stops', 's')
put(U, 'setup.e3.2', b)
# ---- orbits e1.0 ----
U = 'sci.gravity.orbits.L4'
b = rect(-10, 80, 820, 330, '#d9b27c', 0) + rect(-10, 410, 820, 190, '#c9a36a', 0) + thin(-10, 410, 810, 410, INK, 5)
b += sc(ruler_h(0, 0, 540), 130, 345, 1) + pin(150, 361) + coin(250, 440, 22) + coin(520, 440, 22) + T(150, 320, 'pin', 's') + T(250, 500, 'near the pin', 's') + T(520, 500, 'far from the pin', 's') + T(400, 130, 'ruler along the table edge', 's') + T(400, 40, 'coins touch the front of the ruler', 's')
put(U, 'setup.e1.0', b)
# ---- habitats e1.0 ----
U = 'sci.habitats.where-life-lives.L4'
b = rect(-10, 380, 820, 220, '#ece4d4', 0)
for k in range(0, 900, 100): b += thin(k - 10, 380, k - 100, 600, '#cfc4ac', 3)
for y in (440, 510, 570): b += thin(-10, y, 810, y, '#cfc4ac', 3)
b += thin(-10, 380, 810, 380, INK, 5) + book(630, 361, 190, 36, BLUE) + book(630, 325, 190, 36, GREEN)
b += sc(book(0, 0, 440, 20, RED), 455, 332, 1, -10.5) + rect(215, 392, 60, 22, '#f6e08a', 2) + T(245, 444, 'tape across the floor', 's') + arrow(210, 480, 40, 480) + T(125, 520, 'clear path ahead', 's')
b += T(500, 235, 'hardbound book ramp', 's') + f'<path d="M745,306 L755,306 L755,380 L745,380" fill="none" stroke="{INK}" stroke-width="3"/>' + T(770, 335, '8-10', 's', 'end') + T(770, 362, 'cm', 's', 'end') + T(640, 440, 'two stacked books', 's')
put(U, 'setup.e1.0', b)

# ---- diseases and medicines ----
U = 'sci.health.diseases-and-medicines.L4'
b = table(470) + sc(o_newspaper(), 400, 300, 3.4) 
b = table(470) + sc(rect(-300, -190, 600, 380, '#eae4d0', 3) + rect(-270, -170, 280, 36, '#6b6b78', 3) + ''.join(thin(-270, -110 + k * 26, 270, -110 + k * 26, '#8a8a98', 4) for k in range(10)), 400, 280, 1, -2)
for k in range(6): b += rect(120 + k * 106, 130, 74, 300, '#fff', 2) if False else sc(rect(-37, -150, 74, 300, '#fff', 2), 140 + k * 100, 290, 1, k * 1.5 - 4)
b += sc(o_scissors(), 700, 500, 1.2) + T(330, 40, 'six strips of white paper on newspaper', 's') + T(300, 545, '3 cm wide, 15 cm long', 's')
put(U, 'setup.e1.0', b)
# ---- enzymes ----
U = 'sci.life-chemistry.enzymes.L4'
def porridge(x, y, lab):
    return katori(x, y, 200, 90, f2=None) + f'<path class="o" d="M{x+18},{y+4} Q{x+100},{y-62} {x+182},{y+4}Z" fill="#f2e6c8"/>' + T(x + 100, y + 140, lab, 't')
b = table(420) + porridge(120, 280, 'A') + porridge(480, 280, 'B') + sc(o_spoon(), 400, 450, 1.0, -5) + T(400, 100, 'two spoons of cooled porridge in each katori', 's') + T(400, 560, 'steel katoris, labelled A and B', 's')
put(U, 'setup.e1.0', b)
def apple(x, y, s=1, col='#f6e8a8'):
    return sc(f'<path class="o" d="M-34,-8 Q-34,-36 0,-36 Q34,-36 34,-8 Q30,26 0,34 Q-30,26 -34,-8Z" fill="{col}"/><circle cx="0" cy="-6" r="6" fill="#8a6a3a"/>', x, y, s)
b = table(470)
for k, (lab, kind) in enumerate((('plain', ''), ('lemon juice', 'lemon'), ('under water', 'water'), ('in the fridge', 'fridge'))):
    cx = 100 + k * 200
    if kind == 'fridge':
        b += rect(cx - 80, 160, 160, 300, '#e8eef2', 12) + thin(cx - 80, 280, cx + 80, 280, INK, 4) + apple(cx, 250, 1.1) + thin(cx + 60, 200, cx + 60, 250, INK, 5) + thin(cx + 60, 300, cx + 60, 340, INK, 5) + T(cx, 140, 'fridge', 's')
    elif kind == 'water':
        b += glass(cx - 70, 280, 140, 180, .7) + apple(cx, 400, 1.0) + T(cx, 140, '', 's')
    else:
        b += sc(o_plate(), cx, 420, 1.2) + apple(cx, 390, 1.2) + (sc(o_lemon_half(), cx + 70, 330, .9) + ''.join(drop(cx + 20 + j * 20, 300 + j * 5, .35, '#f6e24a') for j in range(2)) if kind == 'lemon' else '')
    b += T(cx, 530, lab, 's')
b += T(400, 80, 'one piece for each way to treat it', 's')
put(U, 'setup.e2.1', b)
# ---- viruses ----
U = 'sci.microorganisms.viruses.L4'
def cupfull(x, y, col, lab, grains=None):
    b = glass(x, y, 140, 170, .6, col)
    if grains: b += ''.join(dot(x + 24 + (k * 37) % 92, y + 100 + (k * 19) % 56, 3, grains) for k in range(16))
    return b + sc(o_spoon(), x + 90, y - 5, .9, 80).replace('rotate(80)', 'rotate(80)') + T(x + 70, y + 215, lab, 's')
b = table(450) + cupfull(80, 220, '#f2e0a0', 'rava in water', '#c9a050') + cupfull(330, 220, '#e8d6b8', 'atta in water', '#b89868') + cupfull(580, 220, '#a8602a', 'strong tea')
b += T(400, 120, 'stir each one before every pour', 's')
put(U, 'setup.e1.0', b)
cloth = lambda x, y, w: f'<path class="o" d="M{x-10},{y} L{x+w+10},{y} L{x+w+10},{y+14} L{x-10},{y+14}Z" fill="#fff"/>' + ''.join(thin(x - 4 + k * 12, y + 2, x - 4 + k * 12, y + 12, '#c9c0a8', 2) for k in range((w + 20) // 12))
b = table(480) + glass(280, 280, 150, 190, 0) + cloth(280, 276, 150) + rect(272, 306, 166, 10, '#e8593b', 4) + rect(272, 276, 6, 10, '#e8593b', 2)
b += f'<path d="M433,112 Q405,200 358,274" fill="none" stroke="{WATER}" stroke-width="10" stroke-linecap="round"/>' + sc(o_jug(), 480, 130, 1.1, -25) + T(530, 290, 'cloth held tight with a rubber band', 's', 'start').replace('530', '450') + T(355, 530, 'two layers of cotton cloth', 's') + T(130, 330, 'rubber band', 's') + thin(200, 322, 270, 312, INK, 2)
put(U, 'setup.e1.2', b)
b = table(480)
for k, col in enumerate(('#e8d6a0', '#dccaa8', '#a8602a')):
    x = 70 + k * 250
    b += glass(x, 330, 140, 140, .35, col) + poly([(x - 10, 214), (x + 150, 214), (x + 70, 336)], '#fff') + f'<ellipse cx="{x+70}" cy="214" rx="80" ry="10" fill="#e8e8ee" stroke="{INK}" stroke-width="3"/>' + drop(x + 70, 360, .55, col)
    b += drop(x + 70, 340, .4, col)
b += T(400, 130, 'a paper cone stands in each tumbler', 's') + T(400, 560, 'pour one mixture in each cone', 's')
put(U, 'setup.e1.3', b)
def bottle2(x, y, soapdrops=False, state='layers'):
    b = f'<path class="o" d="M{x-34},{y+20} L{x-34},{y+210} L{x+34},{y+210} L{x+34},{y+20} Q{x+34},{y} {x+14},{y-6} L{x+14},{y-26} L{x-14},{y-26} L{x-14},{y-6} Q{x-34},{y} {x-34},{y+20}Z" fill="{GLASS}"/>'
    if state == 'layers': b += f'<rect x="{x-32}" y="{y+90}" width="64" height="118" fill="{WATER}" stroke="{INK}" stroke-width="2"/><path d="M{x-33},{y+40} L{x-33},{y+90} L{x+33},{y+90} L{x+33},{y+40}Z" fill="#f2cf4a" stroke="{INK}" stroke-width="2"/>'
    if state == 'oil': b += f'<rect x="{x-32}" y="{y+120}" width="64" height="88" fill="{WATER}" stroke="{INK}" stroke-width="2"/><path d="M{x-33},{y+70} L{x-33},{y+120} L{x+33},{y+120} L{x+33},{y+70}Z" fill="#f2cf4a" stroke="{INK}" stroke-width="2"/>'
    if state == 'cloud': b += f'<rect x="{x-32}" y="{y+40}" width="64" height="168" fill="#efe2a0" stroke="{INK}" stroke-width="2"/>' + ''.join(circ(x - 20 + (k * 17) % 40, y + 60 + (k * 31) % 130, 5, '#fff7c8').replace('class="o"', 'class="o" style="stroke-width:1.5"') for k in range(10))
    return b + rect(x - 18, y - 36, 36, 14, RED, 3)
b = table(490) + bottle2(260, 200) + bottle2(540, 200) + ''.join(drop(540 + (k - 1) * 14, 110 + k * 26, .45, '#8ad6a8') for k in range(3)) + T(260, 540, 'water + oil', 's') + T(540, 540, 'water + oil + soap', 's') + sc(o_soap(), 650, 120, .8) + T(400, 70, 'a few drops of soap go into one bottle', 's')
put(U, 'setup.e2.0', b)
b = table(490) + bottle2(260, 200, state='oil') + bottle2(540, 200, state='cloud') + T(260, 540, 'oil in a clear layer', 's') + T(540, 540, 'cloudy mix', 's') + T(400, 70, 'after 5 minutes', 't')
put(U, 'setup.e2.2', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
