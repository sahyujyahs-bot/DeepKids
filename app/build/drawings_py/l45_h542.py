"""Code-drawn pictures for Science units (space, time, states, weather, life, perception, and many Level 1 set-up cards).
python3 app/build/drawings_py/l45_h542.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
WATER, WHITE = '#9fd3f0', '#ffffff'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def rot(body, a, x=0, y=0): return f'<g transform="rotate({a} {x} {y})">{body}</g>'
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def sun(x, y, r=40, k=1): return ''.join(thin(x + math.cos(a) * (r + 8 * k), y + math.sin(a) * (r + 8 * k), x + math.cos(a) * (r + 24 * k), y + math.sin(a) * (r + 24 * k), '#f2a516', 5 * k if k < 1 else 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd23f')
def stars(n=40):
    return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def ruled(x, y, w, n, gap=14, col='#9bb3d6'): return ''.join(thin(x, y + i * gap, x + w, y + i * gap, col, 2) for i in range(n))

# ---------- objects for flat-lays: each is drawn around (0,0), about 110 px across ----------
def o_paper(): return rect(-42, -52, 84, 104, WHITE, 4) + ruled(-30, -30, 60, 6, 16)
def o_paper_blank(): return rect(-42, -52, 84, 104, WHITE, 4)
def o_papers(): return rot(rect(-42, -52, 84, 104, '#f4f4ee', 4), -8) + rot(rect(-42, -52, 84, 104, WHITE, 4), 6) + ruled(-26, -28, 52, 5, 16)
def o_pencil(): return rot(rect(-8, -62, 16, 100, YEL, 3) + poly([(-8, 38), (8, 38), (0, 62)], '#f1cf9f') + poly([(-3, 54), (3, 54), (0, 62)], INK) + rect(-8, -62, 16, 14, PINK, 3) + thin(0, -48, 0, 38, '#c99a1e', 2), 30)
def o_crayons():
    b = rect(-52, -20, 104, 56, '#e8593b', 6)
    for i, c in enumerate((BLUE, YEL, GREEN, ORG)): b += rot(rect(-34 + i * 24, -50, 14, 46, c, 3) + poly([(-34 + i * 24, -50), (-20 + i * 24, -50), (-27 + i * 24, -64)], c), 0)
    return b + thin(-50, 6, 50, 6, '#fff6e0', 3)
def o_crayon(c=BLUE): return rot(rect(-8, -50, 16, 90, c, 3) + poly([(-8, -50), (8, -50), (0, -68)], c), 40)
def o_katori(f='#fdfbf4', r=44): return circ(0, 0, r, STEEL) + circ(0, 0, r - 12, '#a9b2bf') + circ(0, 0, r - 16, f)
def o_katori_empty(): return o_katori('#8e98a6')
def o_katori_soil(): return o_katori('#7a4f2e')
def o_katori_rice(): return o_katori('#fffdf2') + ''.join(el(dx, dy, 5, 2.5, '#e9e2c9', a) for dx, dy, a in ((-12, -8, 20), (8, -12, -30), (-4, 6, 50), (14, 8, 0), (-16, 12, -20)))
def o_plate(f=None):
    b = circ(0, 0, 54, STEEL) + circ(0, 0, 40, '#d9dde4')
    return b + (circ(0, 0, 26, f) if f else '')
def o_plate_rice(): return o_plate('#fffdf2')
def o_tumbler(f=WATER, lvl=.65):
    top = 50 - 100 * lvl
    return path('M-34,-50 L34,-50 L28,50 L-28,50Z', '#e9f4fa') + path(f'M{-29 - (1-lvl)*5:.0f},{top:.0f} L{29 + (1-lvl)*5:.0f},{top:.0f} L28,50 L-28,50Z', f)
def o_tumbler_steel(): return path('M-34,-50 L34,-50 L28,50 L-28,50Z', STEEL) + thin(-20, -40, -16, 40, WHITE, 5)
def o_salt_water(): return o_tumbler('#d6ecf5')
def o_jug(): return path('M-34,-55 L34,-55 L40,50 L-40,50Z', '#e9f4fa') + path('M-40,-30 Q-72,-30 -70,0 Q-68,24 -38,24', 'none') + path('M-37,-8 L37,-8 L40,50 L-40,50Z', WATER)
def o_bottle(f=WATER, cap='#e8593b'): return rect(-24, -20, 48, 76, '#e9f4fa', 12) + rect(-24, 12, 48, 44, f, 8) + rect(-10, -48, 20, 28, '#e9f4fa', 4) + rect(-13, -58, 26, 12, cap, 3)
def o_bottle_empty(): return o_bottle('#e9f4fa')
def o_spray(): return rect(-24, -6, 48, 62, '#e9f4fa', 10) + rect(-24, 22, 48, 34, WATER, 8) + rect(-10, -28, 20, 22, GREY, 3) + path('M-12,-40 L30,-40 L30,-28 L-12,-28Z', '#4aa3df') + thin(34, -34, 52, -40, INK, 3) + ''.join(dot(60 + k * 8, -44 + (k % 2) * 8 - k * 3, 2.5, BLUE) for k in range(3))
def o_torch(): return rot(rect(-50, -14, 70, 28, YEL, 6) + rect(20, -20, 24, 40, GREY, 4) + poly([(44, -20), (44, 20), (68, 34), (68, -34)], '#fff3b0') + circ(-36, 0, 5, ORG), 0)
def o_spoon(): return rot(el(0, -34, 16, 22, STEEL) + rect(-4, -14, 8, 76, STEEL, 3), 20)
def o_tspoon(): return o_spoon()
def o_cup(): return path('M-34,-30 L34,-30 L26,38 L-26,38Z', '#fffdf5') + path('M-32,-14 L32,-14', 'none') + el(0, -30, 34, 8, '#e9f4fa')
def o_cup_water(): return path('M-34,-30 L34,-30 L26,38 L-26,38Z', '#fffdf5') + path('M-31,-6 L31,-6 L26,38 L-26,38Z', WATER) + el(0, -30, 34, 8, '#e9f4fa')
def o_book(c='#4aa3df'): return rect(-48, -36, 96, 72, c, 4) + rect(-40, -30, 80, 8, WHITE, 2) + thin(-40, 20, 40, 20, WHITE, 3)
def o_book_small(): return o_book('#e8593b')
def o_books(): return rect(-48, 8, 96, 30, '#4aa3df', 4) + rect(-42, -22, 84, 30, '#7ab648', 4) + rect(-36, -50, 72, 28, ORG, 4)
def o_towel(): return rect(-52, -30, 104, 62, '#f4a6b8', 8) + ''.join(thin(-52, y, 52, y, '#fff6e0', 3) for y in (-12, 6, 22))
def o_cloth(c='#f28c28'): return poly([(-52, -20), (-10, -40), (50, -30), (56, 12), (6, 40), (-48, 28)], c) + thin(-30, -6, 28, -8, '#fff6e0', 3)
def o_cloth_cotton(): return poly([(-48, -34), (46, -34), (46, 34), (-48, 34)], '#f7f1e3') + ''.join(thin(-48, y, 46, y, '#d8cfb8', 2) for y in (-18, 0, 18))
def o_cloth_rain(): return poly([(-48, -34), (46, -34), (46, 34), (-48, 34)], '#4aa3df') + ''.join(drop(x, y, .35, '#bfe3f5') for x, y in ((-24, -10), (6, 6), (28, -12), (-6, -16)))
def o_cloth_wool(): return poly([(-48, -34), (46, -34), (46, 34), (-48, 34)], '#c8553d') + ''.join(f'<path d="M-44,{y} q8,-8 16,0 t16,0 t16,0 t16,0 t16,0 t16,0" fill="none" stroke="#f4a6b8" stroke-width="3"/>' for y in (-18, 0, 18))
def o_silk(): return poly([(-48, -30), (46, -34), (46, 34), (-48, 30)], '#8e44ad') + thin(-40, -8, 38, -14, '#d7b2e8', 4) + thin(-40, 12, 38, 8, '#d7b2e8', 4)
def o_ball(): return circ(0, 0, 36, '#e8593b') + path('M-34,-8 Q0,-30 34,-8', 'none') + path('M-34,10 Q0,-12 34,10', 'none')
def o_clock(): return circ(0, 0, 50, WHITE) + ''.join(thin(*pol(0, 0, 42, k * 30), *pol(0, 0, 48, k * 30), INK, 3) for k in range(12)) + thin(0, 0, *pol(0, 0, 32, 0), INK, 4) + thin(0, 0, *pol(0, 0, 24, 120), INK, 5) + dot(0, 0, 4)
def o_timer(): return rect(-30, -50, 60, 100, '#2b3347', 10) + rect(-24, -40, 48, 58, '#cfe9ff', 4) + T(0, 4, '1:00', 's') + circ(0, 36, 6, '#8f98ad')
def o_phone(): return rect(-30, -52, 60, 104, '#2b3347', 10) + rect(-24, -40, 48, 78, '#cfe9ff', 3) + circ(0, 44, 4, '#8f98ad')
def o_phone_sound(): return o_phone() + path('M-12,-10 L-4,-10 L6,-20 L6,10 L-4,0 L-12,0Z', INK, extra='') + path('M12,-10 q8,10 0,20', 'none') + path('M17,-16 q14,16 0,32', 'none')
def o_phone_cam(): return o_phone() + circ(0, -10, 12, '#fff') + circ(0, -10, 6, INK)
def o_balloon(): return path('M0,-52 C34,-52 40,-12 24,16 C14,32 -14,32 -24,16 C-40,-12 -34,-52 0,-52Z', '#e8593b') + poly([(-6, 32), (6, 32), (0, 40)], '#e8593b') + path('M0,40 q10,10 -4,22 q-8,8 2,16', 'none')
def o_leaf(): return el(0, 0, 50, 28, '#5fae4a', -25) + thin(-36, 18, 34, -20, '#2e6f2a', 3)
def o_pebble(): return el(0, 4, 30, 22, '#9aa0a8') + el(-8, -2, 6, 3, '#c6cbd2')
def o_seed(): return el(0, 0, 14, 11, '#a9b85a') + thin(-8, 0, 8, 0, '#6b7a2c', 2)
def o_potato(): return path('M-44,0 C-48,-26 -10,-36 20,-30 C50,-24 54,6 40,24 C20,40 -34,36 -44,0Z', '#c89a5a') + dot(-12, -8, 3, '#8a6330') + dot(14, 4, 3, '#8a6330') + dot(-4, 18, 3, '#8a6330') + dot(26, -14, 3, '#8a6330')
def o_potato_sprout(): return o_potato() + path('M-30,-26 q-4,-24 8,-38', 'none', 5, '#e6e0b8') + path('M-8,-32 q2,-24 -4,-38', 'none', 5, '#e6e0b8') + path('M14,-30 q10,-18 20,-24', 'none', 5, '#e6e0b8')
def o_shoebox(): return rect(-58, -36, 116, 72, '#d9b98a', 4) + rect(-50, -28, 100, 56, '#b88f5c', 2) + thin(-14, -28, -14, 8, '#d9b98a', 7) + thin(16, 28, 16, -8, '#d9b98a', 7)
def o_tape(): return circ(0, 0, 34, '#e9c46a') + circ(0, 0, 16, CREAM) + poly([(30, 14), (56, 8), (52, 26), (30, 28)], '#e9c46a')
def o_scissors(): return thin(-30, -40, 22, 30, GREY, 6) + thin(30, -40, -22, 30, GREY, 6) + circ(-24, 40, 14, '#e8593b') + circ(24, 40, 14, '#e8593b') + circ(-24, 40, 6, CREAM) + circ(24, 40, 6, CREAM)
def o_ruler(): return rot(rect(-60, -14, 120, 28, YEL, 3) + ''.join(thin(-52 + k * 12, -14, -52 + k * 12, -4 - (k % 2) * -4, INK, 2) for k in range(10)), -10)
def o_string(): return circ(0, 0, 32, '#e8593b') + circ(0, 0, 20, CREAM) + path('M30,10 q30,10 20,30 q-10,14 -34,10', 'none', 4, '#e8593b')
def o_stick(): return rot(rect(-5, -60, 10, 120, '#a9794a', 3), 12)
def o_straw(): return rot(rect(-5, -62, 10, 124, '#4aa3df', 3), -14) + rot(thin(0, -52, 0, 52, '#fff', 2), -14)
def o_plant():
    b = poly([(-28, 18), (28, 18), (22, 56), (-22, 56)], '#c8553d') + rect(-32, 8, 64, 14, '#d9715a', 3) + thin(0, 8, 0, -30, '#3b7a2c', 5)
    return b + leaf_(-22, -20, -30) + leaf_(24, -26, 30) + leaf_(0, -50, 0) + leaf_(-22, 0, -50) + leaf_(24, -4, 50)
def leaf_(x, y, a): return rot(el(x, y, 20, 10, '#5fae4a'), a, x, y)
def o_doll(): return poly([(-8, -52), (8, -52), (8, -34), (28, -22), (28, -8), (10, -20), (10, 6), (22, 40), (10, 40), (0, 14), (-10, 40), (-22, 40), (-10, 6), (-10, -20), (-28, -8), (-28, -22), (-8, -34)], '#e9e1cf') + ''.join(thin(-6, y, 6, y, '#9aa0a8', 2) for y in (-44, -40))
def o_banana(): return path('M-52,-20 Q-10,40 50,-28 Q56,-36 46,-38 Q0,24 -46,-34 Q-56,-30 -52,-20Z', '#f6d447')
def o_carrot(): return poly([(-50, -12), (40, -4), (46, 4), (-50, 12)], '#f28c28') + poly([(-50, -12), (-62, -20), (-52, -2)], '#5fae4a') + poly([(-50, 12), (-64, 18), (-52, 0)], '#5fae4a') + thin(-20, -4, -10, 6, '#c76a14', 3) + thin(8, -2, 16, 6, '#c76a14', 3)
def o_carrot_slices(): return ''.join(el(x, y, 18, 18, '#f28c28') for x, y in ((-30, -14), (4, 10), (30, -12)))
def o_idli(): return path('M-44,10 Q-44,-30 0,-30 Q44,-30 44,10 Q0,26 -44,10Z', '#fffdf2') + thin(-24, -4, 24, -4, '#e9e2c9', 2)
def o_idli_bowl(): return o_katori('#e6a14a') + path('M-18,6 Q-18,-14 0,-14 Q18,-14 18,6 Q0,14 -18,6Z', '#fffdf2')
def o_roti(): return circ(0, 0, 46, '#f0c987') + ''.join(dot(x, y, 4, '#c58a3a') for x, y in ((-18, -10), (14, -18), (10, 14), (-14, 18), (26, 2)))
def o_biscuit(): return circ(0, 0, 30, '#d9a05b') + ''.join(dot(x, y, 3, '#8a5a24') for x, y in ((-10, -10), (10, -10), (-10, 10), (10, 10), (0, 0)))
def o_cucumber(): return ''.join(circ(x, y, 18, '#7ab648') + circ(x, y, 10, '#d7ecb0') for x, y in ((-30, 0), (10, -14), (14, 24)))
def o_egg(): return el(0, 0, 28, 36, '#f7efe0')
def o_marble(): return circ(0, 0, 18, '#4aa3df') + circ(-6, -6, 5, '#bfe3f5')
def o_lemon(): return el(0, 0, 36, 26, '#f6e24a') + poly([(32, -4), (44, 0), (32, 4)], '#f6e24a')
def o_dough(): return circ(0, 0, 30, '#f2e3c0') + el(-8, -8, 8, 5, WHITE)
def o_knife(): return rot(poly([(-6, -64), (6, -64), (6, 14), (-6, 14)], STEEL) + rect(-8, 14, 16, 50, '#a9794a', 4), 28)
def o_pot(): return path('M-50,-30 L50,-30 L44,44 L-44,44Z', STEEL) + rect(-56, -42, 112, 16, '#a9b2bf', 5) + rect(-10, -56, 20, 14, '#2b3347', 4)
def o_khichdi(): return path('M-50,-20 L50,-20 L44,44 L-44,44Z', STEEL) + el(0, -20, 50, 12, '#e9c46a') + ''.join(dot(x, -20, 3, '#c58a3a') for x in (-24, -6, 14, 30))
def o_mirror(): return circ(0, -14, 36, '#cfe9ff') + rect(-7, 20, 14, 46, '#a9794a', 4)
def o_tiffin(): return rect(-34, -50, 68, 28, STEEL, 4) + rect(-34, -22, 68, 28, '#a9b2bf', 4) + rect(-34, 6, 68, 28, STEEL, 4) + path('M-34,-50 L-34,-62 L34,-62 L34,-50', 'none') + thin(-20, 34, 20, 34, INK, 4)
def o_curd(): return o_katori('#fffdf5')
def o_dal(): return o_katori('#e6a14a')
def o_ghee(): return o_katori('#f2d56a')
def o_salt(): return rect(-24, -34, 48, 68, '#fffdf5', 8) + rect(-16, -46, 32, 14, GREY, 3) + T(0, 8, 'salt', 's')
def o_sugar(): return rect(-24, -34, 48, 68, '#fffdf5', 8) + rect(-16, -46, 32, 14, '#e8593b', 3) + T(0, 8, 'sugar', 's').replace('class="s"', 'class="s" style="font-size:15px"')
def o_clay(): return el(0, 4, 36, 20, '#c8553d') + el(-6, -4, 10, 5, '#d9715a')
def o_cardhole(): return rect(-30, -50, 60, 100, '#f2e3c0', 4) + circ(0, 0, 14, CREAM) + rect(-36, 46, 72, 12, '#c8553d', 4)
def o_fan(): return circ(0, 0, 8, '#2b3347') + ''.join(rot(el(0, -26, 12, 26, '#4aa3df'), a) for a in (0, 120, 240))
def o_box(): return rect(-46, -34, 92, 72, '#d9b98a', 4) + rect(-46, -34, 92, 22, '#c9a374', 4) + rect(-14, -34, 28, 12, '#e9c46a', 2)
def o_bucket(): return path('M-44,-40 L44,-40 L34,50 L-34,50Z', '#4aa3df') + el(0, -40, 44, 10, '#2f7fb8') + path('M-44,-40 Q0,-86 44,-40', 'none')
def o_tissue(): return poly([(-50, -10), (-20, -20), (10, -8), (50, -18), (46, 18), (10, 10), (-20, 22), (-50, 12)], '#fce4ec')
def o_marigold(): return ''.join(el(*pol(0, 0, 20, a), 9, 14, '#f6a21b', a) for a in range(0, 360, 45)) + circ(0, 0, 10, '#d97a0b')
def o_rose(): return ''.join(el(*pol(0, 0, 16, a), 9, 14, '#e8486b', a) for a in range(0, 360, 60)) + circ(0, 0, 10, '#b82a4c')
def o_pori(): return ''.join(el(x, y, 7, 5, '#fff3d6', a) for x, y, a in ((-12, -8, 20), (8, -12, -30), (-4, 6, 50), (14, 8, 0), (-18, 14, -20), (20, -2, 60)))
def o_peel(): return path('M-40,0 Q-10,-30 30,-14 Q44,0 20,14 Q-14,30 -40,0Z', '#f6d447')
def o_wrapper(): return poly([(-40, -20), (36, -26), (44, 10), (-30, 28)], '#e8593b') + thin(-22, -10, 28, -14, '#fff6e0', 3)
def o_soil(): return o_katori('#6b4a2a')
def o_tub(): return rect(-48, -34, 96, 68, '#e9f4fa', 10) + rect(-48, 4, 96, 30, '#7a4f2e', 8) + rect(-52, -42, 104, 12, '#cfe9ff', 5)
def o_magnifier(): return circ(-10, -10, 30, '#e9f4fa') + rot(rect(14, 16, 12, 44, '#a9794a', 4), -45, 14, 16)
def o_toy(): return circ(0, 6, 26, '#c8956a') + circ(-18, -22, 12, '#c8956a') + circ(18, -22, 12, '#c8956a') + dot(-8, 2, 3) + dot(8, 2, 3) + el(0, 14, 7, 4, '#f4a6b8')
def o_car(): return rect(-42, -4, 84, 30, '#e8593b', 10) + rect(-22, -26, 44, 26, '#e8593b', 8) + circ(-24, 28, 11, INK) + circ(24, 28, 11, INK) + rect(-16, -22, 14, 16, '#cfe9ff', 3) + rect(2, -22, 14, 16, '#cfe9ff', 3)
def lamp_(c): return circ(0, 0, 34, c) + circ(0, 0, 14, '#fff6e0')
def o_lamp_red(): return lamp_('#e8593b')
def o_lamp_amber(): return lamp_('#f6a21b')
def o_lamp_green(): return lamp_('#5fae4a')
def o_sheet_circle(): return circ(0, 0, 44, '#cfe9ff')
def o_chappal(): return path('M-14,-52 C10,-52 20,-30 16,0 C12,36 6,56 -12,56 C-30,56 -34,30 -26,0 C-24,-20 -28,-48 -14,-52Z', '#4aa3df') + thin(-12, -30, 10, -10, '#fff6e0', 4)
def o_katori_cards(): return rect(-36, -28, 72, 56, '#fff', 4) + rect(-30, -22, 72, 56, '#f2e3c0', 4)
def o_heart(): return path('M0,26 C-44,-6 -30,-40 0,-18 C30,-40 44,-6 0,26Z', '#e8593b')
def o_stars(): return ''.join(poly([(x, y - 14), (x + 4, y - 4), (x + 14, y - 4), (x + 6, y + 3), (x + 9, y + 14), (x, y + 8), (x - 9, y + 14), (x - 6, y + 3), (x - 14, y - 4), (x - 4, y - 4)], '#f6c744') for x, y in ((-26, -10), (24, -14), (0, 22)))
def o_notebook(): return rect(-46, -54, 92, 108, '#7ab648', 6) + rect(-38, -46, 76, 92, WHITE, 3) + ''.join(circ(-46, y, 4, INK) for y in (-36, -12, 12, 36)) + ruled(-30, -30, 60, 6, 14)
def o_notebook_grid(): return rect(-46, -54, 92, 108, WHITE, 4) + ''.join(thin(-46 + k * 23, -54, -46 + k * 23, 54, '#9bb3d6', 2) for k in range(1, 4)) + ''.join(thin(-46, -54 + k * 18, 46, -54 + k * 18, '#9bb3d6', 2) for k in range(1, 6))
def o_sweater(): return poly([(-30, -40), (-14, -46), (0, -36), (14, -46), (30, -40), (60, -4), (44, 12), (30, -2), (30, 44), (-30, 44), (-30, -2), (-44, 12), (-60, -4)], '#c8553d')
def o_dupatta(): return path('M-52,-30 Q-20,-50 10,-30 T52,-30 L52,28 Q20,48 -10,28 T-52,28Z', '#e8486b')
def o_card(t='', c='#f2e3c0'): return rect(-34, -26, 68, 52, c, 4) + (T(0, 7, t, 's') if t else '')
def o_cards(): return rot(o_card('', '#cfe9ff'), -10) + rot(o_card('', '#fde2a0'), 8)
def o_gecko(): return el(0, 0, 40, 12, '#8aa05a') + circ(44, 0, 12, '#8aa05a') + thin(-40, 0, -64, 8, '#8aa05a', 8) + ''.join(thin(x, y, x + dx, y + dy, '#8aa05a', 5) for x, y, dx, dy in ((-14, 6, -8, 18), (-14, -6, -8, -18), (20, 6, 8, 18), (20, -6, 8, -18))) + dot(48, -3, 2.5)
def o_ant(): return el(-20, 0, 12, 9, '#3a3a3a') + circ(0, 0, 8, '#3a3a3a') + el(22, 0, 13, 10, '#3a3a3a') + ''.join(thin(x, 0, x - 4, 16, '#3a3a3a', 2) + thin(x, 0, x - 4, -16, '#3a3a3a', 2) for x in (-4, 2, 8))
def o_spider(): return circ(0, 0, 14, '#5a4636') + circ(0, -20, 8, '#5a4636') + ''.join(thin(0, 0, sx * 36, y, '#5a4636', 3) for sx in (-1, 1) for y in (-22, -8, 8, 22))
def o_fan_wall(): return rect(-14, -50, 28, 100, WHITE, 6) + circ(0, -24, 7, '#e8593b') + rect(-6, 6, 12, 28, '#cfd3da', 3)
def o_sheets3(): return rot(rect(-34, -46, 68, 92, '#e8e3d0', 3), -12) + rot(rect(-34, -46, 68, 92, '#f4f0e2', 3), 0) + rot(rect(-34, -46, 68, 92, WHITE, 3), 12)
def o_frayed(): return o_cloth_cotton() + ''.join(thin(46 + k * 3, -30 + k * 14, 56 + k * 3, -26 + k * 14, '#d8cfb8', 2) for k in range(4))
def o_matweave():
    b = rect(-46, -46, 92, 92, '#fff6e0', 3)
    for i in range(5):
        b += rect(-46, -42 + i * 18, 92, 10, '#4aa3df', 1)
    for j in range(5):
        b += rect(-42 + j * 18, -46, 10, 92, '#e8593b', 1)
    return b
def o_spoon_plate(): return o_plate() + rot(rect(-4, -34, 8, 62, STEEL, 3) + el(0, -40, 12, 16, STEEL), 40)

CELLS = {1: (1, 1), 2: (2, 1), 3: (3, 1), 4: (2, 2), 5: (3, 2), 6: (3, 2), 7: (4, 2), 8: (4, 2), 9: (3, 3)}
def flat(items, cols=None):
    """items: list of (object name or ready-made svg, label[, scale]) laid out evenly with short labels under each."""
    n = len(items); cols, rows = (cols, -(-n // cols)) if cols else CELLS[n]; cw, ch = 800 / cols, 560 / rows
    s0 = min(cw / 150, ch / 150, 1.6); b = ''
    for i, it in enumerate(items):
        name, label = it[0], it[1]; s = s0 * (it[2] if len(it) > 2 else 1)
        cx, cy = cw * (i % cols) + cw / 2, 20 + ch * (i // cols) + ch / 2 - 14
        b += sc(globals()['o_' + name]() if not name.startswith('<') else name, cx, cy, s) + T(round(cx), round(cy + 66 * s0 + 24), label, 's')
    return b
def fl(uid, key, items, cols=None): put(uid, key, flat(items, cols))

# extra objects
def o_katori_water(): return o_katori(WATER)
def o_crayon_grey(): return o_crayon('#8f8f98')
def o_crayon_blue(): return o_crayon(BLUE)
def o_crayon_red(): return o_crayon(RED)
def o_soap(): return rect(-30, -18, 60, 36, '#f4a6b8', 12) + thin(-14, -6, 14, -6, WHITE, 4)
def o_hanger(): return path('M0,-34 q0,-14 12,-14 q12,0 12,12 q0,8 -12,14 L0,-6 L-52,26 L52,26 L0,-6', 'none') + thin(-52, 26, 52, 26, INK, 4)
def o_chair(): return rect(-30, -50, 60, 40, '#a9794a', 4) + rect(-30, -8, 60, 14, '#c9a374', 3) + thin(-26, 6, -26, 46, INK, 5) + thin(26, 6, 26, 46, INK, 5)
def o_tray(): return rect(-58, -38, 116, 76, STEEL, 12) + rect(-46, -28, 92, 56, '#dfe3ea', 8)
def o_bin_green(): return path('M-34,-36 L34,-36 L28,48 L-28,48Z', '#5fae4a') + rect(-40, -46, 80, 12, '#3f8a2f', 4)
def o_bin_blue(): return path('M-34,-36 L34,-36 L28,48 L-28,48Z', '#4aa3df') + rect(-40, -46, 80, 12, '#2f7fb8', 4)
def o_bag(): return path('M-34,-10 Q-44,40 -20,48 L20,48 Q44,40 34,-10 Q20,-22 0,-16 Q-20,-22 -34,-10Z', '#6b7a8a') + path('M-10,-16 q-4,-22 6,-24 M10,-16 q4,-22 -6,-24', 'none')
def o_peg(): return rot(rect(-8, -50, 16, 100, '#c9a374', 3) + thin(0, -50, 0, 8, INK, 2) + rect(-10, -4, 20, 8, '#a9794a', 2), 25)
def o_pillow(): return path('M-52,-28 Q0,-40 52,-28 Q60,0 52,28 Q0,40 -52,28 Q-60,0 -52,-28Z', '#f4a6b8')
def o_cap(): return circ(0, 0, 18, '#e8593b') + circ(0, 0, 11, '#c93f23')
def o_beans(): return ''.join(el(x, y, 9, 6, '#a0522d', a) for x, y, a in ((-14, -6, 20), (8, -12, -30), (-2, 8, 50), (18, 6, 0)))
def o_grass(): return ''.join(thin(-30 + i * 8, 30, -34 + i * 11 + (i % 3) * 6, -30 - (i % 4) * 8, '#c9b25a', 4) for i in range(8))
def o_packet(): return rect(-36, -46, 72, 92, '#f28c28', 4) + rect(-28, -30, 56, 34, '#fff6e0', 3) + ruled(-22, -22, 44, 3, 10, INK)
def o_folder(): return rect(-46, -34, 92, 68, '#e9c46a', 4) + rect(-46, -42, 36, 12, '#e9c46a', 3)
def o_newspaper(): return rect(-48, -48, 96, 96, '#e3dfd3', 3) + rect(-40, -40, 80, 16, '#b8b3a3', 2) + ruled(-40, -14, 80, 6, 11, '#8a8676')
def o_flag(): return rect(-4, -56, 8, 116, '#a9794a', 2) + poly([(4, -56), (50, -42), (4, -28)], '#e8593b')
def o_slope(): return poly([(-56, 30), (56, 30), (56, -34)], '#d9b98a') + thin(-56, 30, 56, -34, INK, 4)
def o_clothes_line(): return thin(-56, -30, 56, -30, INK, 3) + poly([(-30, -30), (-10, -30), (-14, 8), (-26, 8)], '#4aa3df') + poly([(10, -30), (36, -30), (30, 14), (14, 14)], '#e8593b')
def o_sheet_label(t): return rect(-42, -52, 84, 104, WHITE, 4) + T(0, 6, t, 's')
def o_sticky(): return rect(-20, -20, 40, 40, '#f6e24a', 3)
def o_petal_plate(): return circ(0, 0, 58, STEEL) + circ(0, 0, 46, '#dfe3ea') + ''.join(el(*pol(0, 0, 36, a), 7, 11, '#f6a21b', a) for a in range(0, 360, 30)) + ''.join(el(*pol(0, 0, 20, a), 6, 10, '#e8486b', a) for a in range(15, 375, 45))

# ---------- custom flat-lay pieces ----------
def cloud(x, y, s=1, f=WHITE):
    return g(path('M-50,16 Q-66,16 -64,0 Q-62,-14 -44,-12 Q-40,-36 -14,-34 Q4,-52 28,-34 Q58,-34 56,-6 Q70,-2 64,12 Q60,18 50,16Z', f), x, y, s)
def c_window(sky=SKY, clouds=(), inner=''):
    b = rect(-52, -58, 104, 116, sky, 4) + inner
    for x, y, s, f in clouds: b += cloud(x, y, s, f)
    return b + thin(0, -58, 0, 58, '#fff6e0', 6) + thin(-52, 0, 52, 0, '#fff6e0', 6) + rect(-52, -58, 104, 116, 'none', 4)
def c_window_cloudy(): return c_window(SKY, ((-12, -22, .36, WHITE), (14, 22, .36, '#9aa3ad'), (22, -28, .26, '#9aa3ad')))
def c_window_grey(): return c_window('#aeb7c2', ((-8, -16, .38, '#8f98a3'), (12, 22, .36, '#8f98a3')))
def c_window_tree(): return c_window(SKY, (), thin(0, 58, 0, -4, '#7a4f2e', 8) + circ(0, -24, 26, '#5fae4a') + circ(-18, -10, 16, '#5fae4a') + circ(18, -10, 16, '#5fae4a'))
def c_window_road(): return c_window('#cfe9ff', (), rect(-52, 20, 104, 38, '#8f98a3', 0) + dashed([(-52, 40), (52, 40)], '#fff6e0', 3))
def c_window_rain():
    return c_window('#aeb7c2', (), ''.join(drop(x, y, s, '#e9f4fa') for x, y, s in ((-30, -20, .5), (10, -30, .36), (32, 6, .6), (-14, 20, .4), (-34, 34, .3), (22, 40, .34)))) 
def c_table_wg(): return rect(-46, -54, 92, 108, WHITE, 4) + thin(0, -54, 0, 54, INK, 3) + thin(-46, -30, 46, -30, INK, 3) + T(-23, -37, 'White', 's').replace('class="s"', 'class="s" style="font-size:15px"') + T(23, -37, 'Grey', 's').replace('class="s"', 'class="s" style="font-size:15px"')
def c_paper_text(*lines):
    return rect(-46, -54, 92, 108, WHITE, 4) + ''.join(T(0, -22 + i * 24, t, 's').replace('class="s"', 'class="s" style="font-size:16px"') for i, t in enumerate(lines))
def c_plabel(t, f='#d9dde4'): return circ(0, 0, 54, STEEL) + circ(0, 0, 42, f) + T(0, 7, t, 's').replace('class="s"', 'class="s" style="font-size:' + ('15' if len(t) > 3 else '24') + 'px"')
def c_tree(open_):
    b = rect(-8, 0, 16, 56, '#7a4f2e', 2) + el(0, -16, 52, 28, '#cde7b4' if False else '#5fae4a')
    if open_:
        b += ''.join(thin(x, -16, x + dx, -16 + dy, '#2e6f2a', 3) for x, dx, dy in ((-24, -14, -8), (-8, -8, -14), (8, 8, -14), (24, 14, -8)))
        return b
    return rect(-8, 0, 16, 56, '#7a4f2e', 2) + ''.join(thin(x, -34, x + dx, -4, '#2e6f2a', 6) for x, dx in ((-36, 6), (-18, 4), (0, 0), (18, -4), (36, -6)))
def c_panel(inner, bgc, moon=False):
    b = rect(-52, -58, 104, 116, bgc, 4) + inner
    return b + (circ(30, -36, 12, '#fff3b0') if moon else sun(30, -36, 9, .5))
def c_raintree_day(): return c_panel(c_tree(True), '#bfe3f5')
def c_raintree_night(): return c_panel(c_tree(False), '#2b3a67', True)
def c_maze_box(): return rect(-58, -36, 116, 72, '#d9b98a', 4) + rect(-50, -28, 100, 56, '#b88f5c', 2) + thin(-14, -28, -14, 8, '#d9b98a', 7) + thin(16, 28, 16, -8, '#d9b98a', 7) + dot(-38, 12, 7, '#c89a5a')
def c_dream(): return rect(-46, -54, 92, 108, WHITE, 4) + circ(24, -30, 12, '#f6c744') + path('M-30,10 L-14,-10 L2,10Z', ORG) + rect(-26, 10, 24, 18, '#f4a6b8', 2) + path('M-40,36 q12,-8 24,0', 'none', 2, '#9bb3d6') + dashed([(-40, 44), (40, 44)], '#9bb3d6', 2)
def c_booklet(): return rect(-44, -50, 88, 100, '#4aa3df', 4) + circ(0, 0, 22, WHITE) + circ(0, 0, 10, INK) + circ(4, -4, 3, WHITE) + thin(-44, -30, -44, 30, '#e8593b', 5)
def c_bigsign(): return rect(-56, -42, 112, 84, WHITE, 4) + ''.join(rect(-48 + i * 32, -34, 28, 68, c, 3) for i, c in enumerate(('#e8593b', '#f6c744', '#4aa3df')))
def c_strip(): return rect(-56, -12, 112, 24, '#f4a6b8', 2) + thin(-40, -12, -40, 12, INK, 2) + thin(40, -12, 40, 12, INK, 2)
def c_wordcard(): return rect(-48, -34, 96, 68, WHITE, 6) + T(0, 8, 'SUN', 't')
def c_confetti(): return ''.join(rot(rect(x - 8, y - 6, 16, 12, c, 1), a, x, y) for x, y, c, a in ((-24, -16, '#e8593b', 20), (10, -24, '#4aa3df', -30), (26, 4, '#f6c744', 50), (-8, 12, '#7ab648', 10), (-30, 22, '#f4a6b8', -20), (18, 26, '#e8593b', 70)))
def c_speaker(): return rect(-24, -36, 48, 72, '#2b3347', 8) + circ(0, 8, 14, GREY) + circ(0, -16, 6, GREY) + path('M34,-8 q14,10 0,20', 'none') + path('M44,-18 q22,18 0,40', 'none')
def c_clothesrow(): return rect(-46, -54, 92, 108, WHITE, 4) + thin(-36, -32, 36, -32, '#9bb3d6', 2) + poly([(-34, -28), (-18, -28), (-14, -8), (-38, -8)], '#4aa3df') + poly([(-8, -28), (10, -28), (14, -4), (-12, -4)], '#e8593b') + path('M16,-28 Q34,-24 36,6 L18,8Z', '#f6c744') + ruled(-34, 20, 68, 3, 12)
def c_weatherchart(): return rect(-46, -54, 92, 108, WHITE, 4) + sun(-26, -32, 7, .3) + cloud(0, -30, .22, '#cfd6de') + drop(26, -30, .5) + ''.join(thin(-40, y, 40, y, '#9bb3d6', 2) for y in (-8, 12, 32)) + thin(-8, -10, -8, 42, '#9bb3d6', 2) + thin(16, -10, 16, 42, '#9bb3d6', 2)
def c_windowbox(): return rect(-58, -36, 116, 72, '#d9b98a', 4) + circ(-24, 0, 16, '#cfe9ff') + circ(24, 0, 16, '#e9c46a') + circ(24, 0, 9, '#fff6e0')
def c_house(v):
    b = poly([(-34, -4), (0, -34), (34, -4)], '#c8553d') + rect(-28, -4, 56, 40, '#f2e3c0', 2) + rect(-8, 12, 16, 24, '#a9794a', 2)
    return rect(-46, -54, 92, 108, WHITE, 4) + g(b, 0, 12, .85) + {'hot': sun(-26, -38, 7, .3), 'rain': drop(-22, -34, .5) + drop(22, -32, .4), 'cold': ''.join(thin(x, -44, x, -28, '#4aa3df', 4) for x in (-28, 0, 28)), 'wind': path('M-34,-40 q20,-12 40,0 q14,6 8,14', 'none', 3, '#8f98a3')}[v]
def c_safari(): return rect(-46, -54, 92, 108, WHITE, 4) + g(poly([(-34, -4), (0, -34), (34, -4)], '#c8553d') + rect(-28, -4, 56, 40, '#f2e3c0', 2), 0, -14, .7) + ''.join(rect(-36, 18 + i * 12, 8, 8, WHITE, 1) + thin(-24, 24 + i * 12, 34, 24 + i * 12, '#9bb3d6', 2) for i in range(3))
def c_sunpatch(): return rect(-58, -54, 116, 108, '#d9b98a', 4) + poly([(-30, -54), (30, -54), (50, 20), (-10, 20)], '#fff3b0') + ''.join(rect(x - 9, y - 9, 18, 18, '#f6e24a', 2) for x, y in ((-12, -8), (8, 4), (28, 14)))
def c_stopline(): return rect(-56, -50, 112, 100, '#e9e1cf', 4) + rect(-54, -6, 108, 12, WHITE, 0) + ''.join(thin(x, 12, x + 8, 28, '#8f8f98', 3) for x in (-30, -14, 2))
def c_steps(): return ''.join(rect(-56 + i * 28, -14, 26, 28, '#f2e3c0', 2) + T(-43 + i * 28, 6, str(i + 1), 's').replace('class="s"', 'class="s" style="font-size:16px"') for i in range(4))
def c_sign_stop(): return poly([(-20, -44), (20, -44), (44, -20), (44, 20), (20, 44), (-20, 44), (-44, 20), (-44, -20)], '#e8593b') + T(0, 8, 'STOP', 's').replace('class="s"', 'class="s" style="font-size:20px;fill:#fff;stroke:none"')
def c_sign_school(): return poly([(0, -50), (46, 0), (0, 50), (-46, 0)], '#f6e24a') + T(0, 6, 'School', 's').replace('class="s"', 'class="s" style="font-size:16px;stroke:none"')
def c_sign_zebra(): return rect(-44, -44, 88, 88, '#4aa3df', 8) + ''.join(rect(-30 + i * 17, -26, 10, 52, WHITE, 1) for i in range(4))
def c_zebra(): return rect(-56, -42, 112, 84, '#8f98a3', 4) + ''.join(rect(-48, -34 + i * 18, 96, 10, WHITE, 1) for i in range(4))
def c_phone112(): return rect(-30, -52, 60, 104, '#c9a374', 10) + rect(-24, -42, 48, 56, '#e9f4fa', 3) + T(0, -10, '112', 's') + ''.join(circ(x, y, 5, WHITE) for x in (-14, 0, 14) for y in (26, 38))
def c_tally(): return rect(-46, -54, 92, 108, WHITE, 4) + ''.join(T(-40, -26 + i * 28, t, 's', 'start').replace('class="s"', 'class="s" style="font-size:14px"') + thin(-40, -20 + i * 28, 40, -20 + i * 28, '#9bb3d6', 2) for i, t in enumerate(('Walkers', 'Cyclists', 'Vehicles')))
def c_house3(v):
    b = poly([(-34, -4), (0, -34), (34, -4)], '#c8553d') + rect(-28, -4, 56, 40, '#f2e3c0', 2)
    b += rect(-8, 12, 16, 24, '#a9794a', 2) if v != 1 else ''
    b += rect(10, 2, 12 if v != 2 else 7, 12 if v != 2 else 7, '#bfe3f5', 1) + rect(-24, 2, 12, 12, '#bfe3f5', 1)
    return b
def c_qpaper(): return rect(-46, -54, 92, 108, WHITE, 4) + ''.join(T(-26, -26 + i * 30, f'{i+1}?', 's') + thin(-6, -26 + i * 30, 36, -26 + i * 30, '#9bb3d6', 2) for i in range(3))
def c_postcard(): return rect(-52, -36, 104, 72, '#fff', 4) + rect(26, -30, 20, 24, '#4aa3df', 1) + circ(10, -14, 12, 'none') + thin(-40, -6, 0, -6, '#9bb3d6', 2) + thin(-40, 8, 20, 8, '#9bb3d6', 2) + thin(-40, 22, 20, 22, '#9bb3d6', 2)
def c_inland(): return rect(-48, -40, 96, 80, '#a8d8f0', 4) + thin(-48, -40, 0, 0, INK, 2) + thin(48, -40, 0, 0, INK, 2) + rect(24, -34, 18, 20, '#e8593b', 1)
def c_cupphone(): return g(thin(-40, 0, 40, 0, '#a9794a', 3) + path('M-70,-24 L-34,-24 L-40,24 L-64,24Z', '#fffdf5') + path('M70,-24 L34,-24 L40,24 L64,24Z', '#fffdf5') + el(-52, -24, 18, 6, '#e9f4fa') + el(52, -24, 18, 6, '#e9f4fa'), 0, 0, .75)
def c_concentric(): return rect(-46, -54, 92, 108, WHITE, 4) + circ(0, 4, 40, '#fde2a0') + circ(0, 10, 28, '#f4a6b8') + circ(0, 16, 14, '#e8593b')
def c_carditem(kind):
    b = rect(-36, -44, 72, 88, WHITE, 6)
    if kind == 'feed': b += el(0, 14, 22, 8, STEEL) + path('M-22,14 Q0,36 22,14', STEEL) + rot(rect(-3, -28, 6, 34, STEEL, 2), 20)
    if kind == 'hug': b += o_heart().replace('<path', '<path transform="scale(.9)"', 1)
    if kind == 'mend': b += poly([(-20, -20), (20, -20), (20, 20), (-20, 20)], '#4aa3df') + dashed([(-14, 0), (14, 0)], '#fff', 3) + thin(-6, -10, 6, 10, '#fff6e0', 3)
    return b
def c_steps_field(): return rect(-46, -54, 92, 108, WHITE, 4) + rect(-40, -48, 80, 26, '#a8d070', 2) + ''.join(thin(-30 + i * 14, -34, -22 + i * 14, -24, '#5a8a2a', 3) for i in range(5)) + dashed([(0, 18), (-10, 0), (6, -10), (0, -20)], '#6a7a9a', 3) + circ(0, 34, 12, '#e9f4fa') + el(0, 34, 4, 2.5, '#e9e2c9')
def c_thanks(): return rect(-52, -40, 104, 80, '#fff', 4) + sun(0, -12, 12, .5) + T(0, 26, 'Thank you', 's').replace('class="s"', 'class="s" style="font-size:16px"')
def c_tenplates(): return ''.join(circ(-40 + (i % 5) * 20, -8 + (i // 5) * 28, 9, '#e9f4fa') for i in range(10))
def c_teeth(): return rect(-46, -34, 92, 68, WHITE, 4) + ''.join(rect(-36 + i * 13, -22, 11, 18, '#fffdf5', 3) for i in range(6)) + ''.join(rect(-36 + i * 13, 6, 12, 14, '#fffdf5', 5) for i in range(6))
def c_height(): return rect(-24, -56, 48, 112, '#a9794a', 3) + rect(-24, -56, 48, 112, 'none') + rect(-18, -50, 36, 100, '#d9b98a', 2) + thin(-12, -20, 12, -20, '#e9c46a', 6) + rect(-36, -34, 72, 10, '#4aa3df', 2) + ''.join(thin(-18, y, -8, y, INK, 2) for y in range(-10, 40, 10))
def c_firstfood(): return rect(-46, -54, 92, 108, WHITE, 4) + g(o_bottle(), -16, -16, .5) + g(o_katori('#e6a14a'), 18, -14, .5) + T(0, 34, '?', 't')
def c_onegrain(): return o_plate() + el(0, 0, 8, 4, '#fffdf2', 20)
def c_sevenboxes(): return rect(-46, -54, 92, 108, WHITE, 4) + ''.join(rect(-34 + (i % 2) * 38, -44 + (i // 2) * 24, 28, 18, '#f2e3c0', 2) for i in range(7))
def c_fourbowls(): return ''.join(g(o_katori_empty(), x, y, .55) for x, y in ((-26, -26), (26, -26), (-26, 26), (26, 26)))
def c_cards4(): return ''.join(rot(o_card('', c), a, x, y) for x, y, a, c in ((-20, -14, -8, '#cfe9ff'), (20, -14, 6, '#fde2a0'), (-20, 24, 4, '#d6efc0'), (20, 24, -6, '#f4a6b8')))
def c_sheets4(): return ''.join(rot(rect(x - 24, y - 32, 48, 64, WHITE, 3), a, x, y) for x, y, a in ((-30, -4, -8), (-10, 0, -3), (10, -2, 3), (30, 2, 9)))

# ---------- flat-lay slots ----------
U = 'sci.weather.clouds-and-rain.L2'
fl(U, 'flow.a1', [('spray', 'Mist spray'), ('torch', 'Torch'), ('spoon', 'Steel spoon'), ('cup_water', 'Cup of water')])
fl(U, 'flow.a2', [(c_table_wg(), 'Two columns'), ('pencil', 'Pencil'), (c_window_cloudy(), 'Window')], 3)
fl(U, 'flow.a3', [(c_window_rain(), 'Rainy window'), ('paper', 'Paper'), ('pencil', 'Pencil')])
fl(U, 'flow.p1', [('notebook_grid', 'Four weeks'), ('crayon_grey', 'Grey'), ('crayon_blue', 'Blue'), (c_window_grey(), 'Grey sky')])
fl(U, 'flow.c1', [('doll', 'Paper doll'), ('spray', 'Spray bottle'), ('katori_empty', 'Katori'), ('book', 'Book'), ('cloth', 'Cloth')])
U = 'sci.what-is-life.signs-of-life.L2'
fl(U, 'flow.a1', [(c_plabel('ALIVE', '#d6efc0'), 'Alive'), (c_plabel('NOT ALIVE', '#e6e0d8'), 'Not alive'), (c_plabel('?', '#fde2a0'), 'Not sure'), ('katori_empty', 'Empty bowl'), ('seed', 'Dry moong', 2), ('pebble', 'Pebble'), ('leaf', 'Leaf')], 4)
fl(U, 'flow.a3', [('timer', 'One minute'), ('paper', 'Paper'), ('pencil', 'Pencil')])
fl(U, 'flow.a4', [(c_raintree_day(), 'Day'), (c_raintree_night(), 'Night'), ('phone_cam', 'Phone'), ('paper', 'Paper'), ('pencil', 'Pencil')])
fl(U, 'flow.p1', [('potato_sprout', 'Sprouted potato'), (c_maze_box(), 'Box and walls'), ('tape', 'Tape'), ('scissors', 'Scissors'), ('katori_soil', 'Damp soil')])
fl(U, 'flow.c1', [('plant', 'Potted plant'), ('stick', 'Thin stick'), ('straw', 'Straw'), ('paper', 'Paper'), ('phone_cam', 'Phone')])
U = 'sci.what-is-real.consciousness.L2'
fl(U, 'flow.a1', [('phone_sound', 'Soft sound'), ('paper_blank', 'Paper'), ('crayons', 'Crayons')])
fl(U, 'flow.a4', [(c_dream(), 'Half a dream'), ('crayons', 'Crayons')])
fl(U, 'flow.p1', [(c_booklet(), 'Little book'), ('pencil', 'Pencil'), ('crayons', 'Crayons')])
fl(U, 'flow.c1', [(c_bigsign(), 'Big sign'), ('crayons', 'Crayons'), ('string', 'String'), ('tape', 'Tape'), (c_strip(), 'Paper strip')])
U = 'sci.what-is-real.perception-and-reality.L2'
fl(U, 'flow.a3', [(c_window_tree(), 'Tree outside'), ('paper', 'Paper'), ('pencil', 'Pencil'), (c_speaker(), 'Unseen sound')])
fl(U, 'flow.a4', [(c_wordcard(), 'Word card'), ('clock', 'Clock'), ('pencil', 'Pencil')])
fl(U, 'flow.old1', [('sheets3', 'Newspaper'), (c_confetti(), 'Paper bits'), ('timer', 'Timer'), ('pencil', 'Pencil'), ('paper', 'Paper')])
fl(U, 'flow.p1', [('papers', 'Paper'), ('crayons', 'Crayons'), ('balloon', 'Balloon')])
fl(U, 'flow.c1', [('bottle_empty', 'Bottle, cap'), ('bucket', 'Water bucket'), ('tissue', 'Tissue strip'), ('balloon', 'Balloon'), ('towel', 'Towel')])
U = 'sci.basic-needs.clothes.L1'
fl(U, 'flow.e2', [('cloth_cotton', 'Cotton'), ('cloth_rain', 'Raincoat cloth'), ('cloth_wool', 'Wool'), ('plate', 'Steel plate'), ('tspoon', 'Teaspoon'), ('cup_water', 'Water'), ('timer', 'Timer')], 4)
fl(U, 'flow.a1', [(c_clothesrow(), 'Clothes for all'), ('crayons', 'Crayons'), ('pencil', 'Pencil')])
fl(U, 'flow.a2', [('cloth_cotton', 'Cotton'), ('silk', 'Silk scrap'), ('bucket', 'Water'), ('soap', 'Soap'), (o_clothes_line(), 'Washing line'), ('paper', 'Care labels'), ('pencil', 'Pencil')], 4)
fl(U, 'flow.a3', [('matweave', 'Paper mat'), ('scissors', 'Scissors'), ('ruler', 'Ruler'), ('tape', 'Tape'), ('frayed', 'Frayed cloth')])
fl(U, 'flow.a4', [('sweater', 'Woollen'), ('cloth_cotton', 'Cotton'), ('silk', 'Silk'), ('dupatta', 'Dupatta'), ('cloth_rain', 'Plastic'), (o_sheet_label('Plant'), 'Plant'), (o_sheet_label('Animal'), 'Animal'), (o_sheet_label('Made'), 'Made by people')], 4)
fl(U, 'flow.p1', [(c_weatherchart(), 'Weather chart'), ('pencil', 'Pencil'), ('crayons', 'Crayons')])
fl(U, 'flow.ch1', [('doll', 'Paper child'), ('bag', 'Plastic bag'), ('newspaper', 'Newspaper'), ('leaf', 'Big leaf'), ('tape', 'Tape'), ('string', 'String'), ('tray', 'Tray'), ('cup_water', 'Water')], 4)
U = 'sci.basic-needs.my-house.L1'
fl(U, 'flow.e1', [(c_windowbox(), 'Box, two windows'), ('tissue', 'Tissue strip'), ('fan', 'Table fan'), ('ruler', 'Ruler'), ('paper', 'Paper'), ('pencil', 'Pencil')])
fl(U, 'flow.a2', [(c_house('hot'), 'Hot weather'), (c_house('rain'), 'Rain'), (c_house('cold'), 'Cold'), (c_house('wind'), 'Wind'), ('crayons', 'Crayons')])
fl(U, 'flow.a3', [(c_safari(), 'Safari list'), ('pencil', 'Pencil'), ('gecko', 'Gecko'), ('ant', 'Ant', 1.6), ('spider', 'Spider')])
fl(U, 'flow.p1', [(c_sunpatch(), 'Sunny patch'), ('torch', 'Torch'), ('notebook', 'Notebook'), ('pencil', 'Pencil')])
fl(U, 'flow.ch1', [('box', 'Shoe box'), ('doll', 'Paper child'), ('katori', 'Steel bowl'), ('spoon', 'Steel spoon'), ('tissue', 'Tissue strip'), ('fan', 'Fan'), ('tape', 'Tape'), ('clay', 'Clay')], 4)
U = 'sci.basic-needs.staying-safe.L1'
fl(U, 'flow.e1', [('tumbler', 'Plain water'), ('salt_water', 'Salt water'), ('tumbler', 'Sugar water'), ('tspoon', 'Teaspoon'), ('katori_empty', 'Saucer'), ('katori_empty', 'Saucer'), ('katori_empty', 'Saucer')], 4)
fl(U, 'flow.a1', [(o_sheet_label('Alone'), 'Safe alone'), (o_sheet_label('Adult'), 'With a grown-up'), (o_sheet_label('Wait'), 'Wait'), ('cards', 'Picture cards'), ('pencil', 'Pencil')])
fl(U, 'flow.a2', [('paper', 'Paper'), ('pencil', 'Pencil'), ('crayons', 'Crayons')])
fl(U, 'flow.a4', [('toy', 'Toy'), ('toy', 'Toy'), ('toy', 'Toy'), ('chair', 'Chair'), ('chair', 'Chair'), ('peel', 'Banana peel'), ('wrapper', 'Paper scrap')], 4)
fl(U, 'flow.p1', [(c_sevenboxes(), 'Seven boxes'), ('crayon_red', 'Crayon'), ('cloth', 'Folded cloth')])
fl(U, 'flow.ch1', [('box', 'Carton shelf'), ('bottle_empty', 'Bottle, cap on'), ('bottle_empty', 'Bottle, cap on'), ('books', 'Small books'), ('tape', 'Tape'), ('paper', 'Paper'), ('pencil', 'Pencil')], 4)
U = 'sci.community.festivals-around-me.L1'
fl(U, 'flow.e1', [('pori', 'Puffed rice', 2), (c_fourbowls(), 'Four bowls'), ('torch', 'Torch'), ('paper_blank', 'White squares'), ('tape', 'Tape'), ('phone_sound', 'Phone song')], 3)
fl(U, 'flow.a2', [('spoon_plate', 'Plate, spoon'), (g(circ(0, 0, 36, '#fff') + path('M-14,-6 q0,-18 14,-18 q14,0 14,16 q0,10 -10,14 q-4,6 -10,6 q-6,0 -8,-8', 'none') + path('M-2,-6 q6,-8 10,2', 'none'), 0, 0, 1), 'Listen'), (circ(0, 0, 40, '#cfe9ff') + T(0, 8, 'Shh', 't'), 'Quiet')])
fl(U, 'flow.a3', [('petal_plate', 'Marigold and rose', .85)])
fl(U, 'flow.p1', [('tub', 'Tub, lid'), ('soil', 'Damp soil'), ('peel', 'Banana peel'), ('wrapper', 'Plastic wrapper'), ('spoon', 'Spoon')])
fl(U, 'flow.c1', [('torch', 'Torch'), (c_cards4(), 'Four cards'), ('tape', 'Tape'), ('paper_blank', 'White paper'), ('bottle', 'Water bottle'), ('plate', 'Steel plate')])
fl(U, 'flow.c2', [(c_sheets4(), 'Four sheets'), ('tape', 'Tape'), ('pori', 'Pori', 2), ('katori_empty', 'Katori'), ])
U = 'sci.community.getting-around.L1'
fl(U, 'flow.e1', [(c_stopline(), 'Cloth stop line'), ('chappal', 'Chappal'), ('pencil', 'Pencil'), ('paper', 'Paper')])
fl(U, 'flow.e2', [('ball', 'Ball'), ('book', 'Book ramp'), ('towel', 'Folded towel'), ('chappal', 'Marker')])
fl(U, 'flow.a2', [('lamp_red', 'Red'), ('lamp_amber', 'Amber'), ('lamp_green', 'Green'), (c_steps(), 'Four steps', 1.3)], 3)
fl(U, 'flow.a3', [(c_sign_stop(), 'Stop'), (c_sign_school(), 'School ahead'), (c_sign_zebra(), 'Zebra crossing'), ('crayon_red', 'Red crayon'), ('scissors', 'Scissors')])
fl(U, 'flow.a4', [(c_zebra(), 'Zebra crossing'), ('car', 'Toy car'), ('car', 'Toy car'), ('box', 'Toy bus box'), ('pencil', 'Pencil')])
fl(U, 'flow.a5', [('tray', 'Flat tray'), ('lemon', 'Lemon'), ('katori', 'Katori')])
fl(U, 'flow.a6', [(c_phone112(), 'Pretend phone'), ('paper', 'Paper'), ('pencil', 'Pen')])
fl(U, 'flow.p1', [(c_window_road(), 'Window on road'), (c_tally(), 'Tally sheet'), ('pencil', 'Pencil'), ('clock', 'Clock')])
fl(U, 'flow.ch1', [('tape', 'Paper tape'), ('car', 'Toy car'), ('car', 'Toy car'), ('book', 'Book'), ('toy', 'Small toy'), ('spoon', 'Steel spoon'), ('katori', 'Katori')], 4)
U = 'sci.community.sending-messages.L1'
fl(U, 'flow.e1', [('pencil', 'Pencil'), ('paper', 'Plain paper'), ('folder', 'Folder'), ('cards', 'Paper slips'), ('tape', 'Tape')])
fl(U, 'flow.a2', [('newspaper', 'Newspaper'), ('paper', 'Made-up headline'), ('pencil', 'Pencil'), ('crayons', 'Crayons')])
fl(U, 'flow.a3', [(c_qpaper(), 'Three questions'), ('pencil', 'Pencil')])
fl(U, 'flow.p1', [(c_postcard(), 'Postcard'), (c_inland(), 'Inland letter'), ('pencil', 'Pen'), ('paper', 'Journey notes')])
fl(U, 'flow.ch1', [(c_cupphone(), 'Cups and thread'), ('torch', 'Torch'), ('flag', 'Paper flag'), ('paper', 'Paper'), ('pencil', 'Pencil')])
U = 'sci.family.my-family.L1'
fl(U, 'flow.e1', [('paper_blank', 'Big sheet'), ('pencil', 'Pencil'), ('crayon_red', 'Red'), ('crayon_blue', 'Blue'), ('paper', 'Second sheet')])
fl(U, 'flow.a1', [(c_carditem('feed'), 'Feeding'), (c_carditem('hug'), 'Hugging'), (c_carditem('mend'), 'Mending'), ('paper', 'Paper'), ('pencil', 'Pencil')])
fl(U, 'flow.a2', [(g(o_paper_blank() + o_heart(), 0, 0, 1), 'Paper, heart'), ('pencil', 'Pencil'), ('katori_water', 'Bowl of water'), ('spoon', 'Spoon')])
fl(U, 'flow.a4', [(c_concentric(), 'Three circles'), ('pencil', 'Pencil'), ('crayon_red', 'Crayon'), ('crayon_blue', 'Crayon')])
fl(U, 'flow.p1', [('notebook', 'Five pages'), ('pencil', 'Pencil'), ('stars', 'Star stickers')])
fl(U, 'flow.ch1', [(c_cupphone(), 'Cups and string'), ('pencil', 'Sharp pencil'), ('paper', 'Paper'), ('crayon_red', 'Crayon')])
fl(U, 'flow.ch2', [('roti', 'Paper roti'), ('roti', 'Paper roti'), ('roti', 'Paper roti'), ('pencil', 'Pencil'), ('cap', 'Bottle caps', 1.6), ('beans', 'Beans', 1.6)], 3)
U = 'sci.food.caring-for-food.L1'
fl(U, 'flow.e1', [('plate_rice', 'One helping'), ('spoon', 'Spoon'), ('plate', 'Plate'), ('plate', 'Plate'), ('plate', 'Plate'), ('paper', 'Leftovers note'), ('pencil', 'Pencil')], 4)
fl(U, 'flow.a1', [(c_steps_field(), 'Back to the field'), (c_onegrain(), 'One grain'), ('crayons', 'Crayons'), ('pencil', 'Pencil')])
fl(U, 'flow.a3', [(c_thanks(), 'Thank-you card'), ('crayon_red', 'Crayon'), ('pencil', 'Pencil')])
fl(U, 'flow.p1', [('peel', 'Fruit peel'), ('plate', 'Small plate'), ('katori_soil', 'Plant-pot soil'), ('spoon', 'Water spoon'), ('magnifier', 'Magnifier'), ('paper', 'Paper'), ('pencil', 'Pencil')], 4)
fl(U, 'flow.c1', [('paper', 'Torn paper'), (c_tenplates(), 'Ten plates', 1), ('katori_empty', 'Katori'), ('cards', 'Cards'), ('pencil', 'Pencil')])
U = 'sci.food.food-for-all-ages.L1'
fl(U, 'flow.e1', [('carrot', 'Raw carrot'), ('carrot_slices', 'Soft carrot'), ('katori_empty', 'Katori'), ('katori_empty', 'Katori'), ('tissue', 'Tissue'), ('paper', 'Paper'), ('pencil', 'Pencil')], 4)
fl(U, 'flow.a1', [('banana', 'Ripe banana'), ('plate', 'Plate'), ('spoon', 'Spoon'), ('toy', 'Toy baby'), ('tissue', 'Tissue'), ('paper', 'Paper')])
fl(U, 'flow.a4', [('straw', 'Drinking straw'), ('dough', 'Atta dough', 1.4), ('knife', 'Blunt knife')])
fl(U, 'flow.a5', [('toy', 'Soft toy'), ('spoon', 'Spoon'), ('katori', 'Katori'), ('paper', 'Paper')])
fl(U, 'flow.p1', [('paper', 'Paper'), ('packet', 'Food packet'), ('crayons', 'Crayons'), ('pencil', 'Pencil')])
fl(U, 'flow.ch1', [('spoon', 'Spoon'), ('katori_rice', 'Curd rice'), ('cloth', 'Cloth strip'), ('towel', 'Damp cloth'), ('paper', 'Paper'), ('pencil', 'Pencil')])
U = 'sci.food.food-through-life.L1'
fl(U, 'flow.e1', [('banana', 'Banana'), ('katori_rice', 'Cooked rice'), ('idli', 'Plain idli'), ('idli_bowl', 'Idli, sambar'), ('biscuit', 'Biscuit'), ('carrot', 'Raw carrot'), ('carrot_slices', 'Soft carrot')], 4)
fl(U, 'flow.a1', [('jug', 'One litre'), ('tumbler_steel', 'Tumbler'), ('salt', 'Salt'), ('sugar', 'Sugar'), ('spoon', 'Spoon'), ('knife', 'Flat knife'), ('bottle', 'Cooled water')], 4)
fl(U, 'flow.a2', [(c_firstfood(), 'First food?'), ('crayons', 'Crayons'), ('dal', 'Bowl of dal')])
fl(U, 'flow.a3', [('tspoon', 'Teaspoon'), ('katori', 'Katori'), ('tumbler', 'Tumbler'), ('marble', 'Marble', 2), ('egg', 'Hen egg'), ('katori', 'Big bowl', 1.7)])
fl(U, 'flow.a4', [('pot', 'Pot, lid'), ('katori_rice', 'Rice'), ('dal', 'Dal'), ('ghee', 'Ghee'), ('salt', 'Salt'), ('spoon', 'Spoon')])
fl(U, 'flow.a5', [('mirror', 'Hand mirror'), ('idli', 'Plain idli'), ('tumbler', 'Water'), (c_teeth(), 'Teeth picture'), ('paper', 'Paper'), ('pencil', 'Pencil')])
fl(U, 'flow.p1', [(c_height(), 'Door frame'), ('book', 'Flat book'), ('pencil', 'Pencil'), ('ruler', 'Ruler')])
fl(U, 'flow.c1', [('khichdi', 'Khichdi pot'), ('katori_rice', 'Bowl'), ('curd', 'Curd'), ('spoon', 'Spoon'), ('paper', 'Paper'), ('pencil', 'Pencil')])
fl(U, 'flow.c2', [('tumbler_steel', 'Steel tumbler'), ('string', 'Coloured string'), ('paper', 'Paper'), ('tape', 'Tape')])
fl(U, 'flow.p2', [('notebook', 'Notebook'), ('crayons', 'Crayons'), ('book', 'Picture book'), ('phone', 'Phone')])
U = 'sci.food.healthy-food.L1'
fl(U, 'flow.c1', [('tiffin', 'Tiffin box'), ('bottle', 'Water bottle'), ('roti', 'Roti'), ('cucumber', 'Cucumber'), ('banana', 'Banana'), ('curd', 'Curd'), ('paper', 'Paper'), ('pencil', 'Pencil')], 4)
U = 'sci.forces.changing-motion.L1'
fl(U, 'flow.a1', [('fan', 'Ceiling fan'), ('fan_wall', 'Switch, knob'), ('paper', 'Paper'), ('pencil', 'Pencil')])
fl(U, 'flow.c1', [('ball', 'Rolling ball'), ('slope', 'Slope'), ('towel', 'Folded towel'), ('pillow', 'Pillow'), ('tape', 'Tape stop line')])
U = 'sci.animals.birds.L1'
fl(U, 'flow.a4', [('grass', 'Dry grass'), ('pebble', 'Stone egg'), ('pebble', 'Stone egg'), ('peg', 'Clothes peg')])
U = 'sci.waste.sorting-waste.L2'
fl(U, 'flow.a2', [('paper_blank', 'Paper'), ('crayons', 'Crayons'), ('bin_green', 'Green bin'), ('bin_blue', 'Blue bin'), ('bag', 'Bags at door')], 3)


# ---------- diagrams and scenes ----------
def tube(d, w, col): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def dashed_ell(cx, cy, rx, ry, col=INK): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="3.5" stroke-dasharray="9 8"/>'

# space: pumpkin and lemon
U = 'sci.space-time.space.L2'
b = rect(-10, 410, 820, 40, '#a9794a', 0) + rect(-10, 450, 820, 30, '#8a5f36', 0)
pump = el(250, 318, 112, 88, '#f28c28') + ''.join(f'<path d="M250,232 Q{250+k*55},318 250,404" fill="none" stroke="#c76a14" stroke-width="4"/>' for k in (-1.6, -.8, .8, 1.6)) + rect(238, 214, 24, 28, '#6b8a3a', 6) + path('M262,226 q30,-20 44,-4', 'none', 5, '#5fae4a')
lemon = el(570, 382, 40, 28, '#f6e24a') + poly([(606, 378), (624, 382), (606, 388)], '#f6e24a') + path('M548,372 q12,-6 24,-2', 'none', 3, '#d9c21a')
b += pump + lemon + dashed_ell(250, 318, 134, 108) + dashed_ell(572, 382, 56, 44)
b += T(250, 510, 'Pumpkin', 't') + T(572, 510, 'Lemon', 't') + T(400, 70, 'Dotted line: the space each one takes', 's')
put(U, 'term.9', b, '#fbeed2')
b = ''
x0, y0, tw = 190, 90, 80
for r in range(4):
    for c in range(6): b += f'<rect class="o" x="{x0 + c * tw}" y="{y0 + r * tw}" width="{tw}" height="{tw}" fill="#fffdf5" style="stroke-width:3"/>'
b += rect(x0 - 50, y0 + 3 * tw - 10, 48, 90, '#a9794a', 4) + circ(x0 - 14, y0 + 3 * tw + 36, 5, YEL) + T(x0 - 96, y0 + 3 * tw + 40, 'Door', 's')
b += rect(x0 - 50, y0 + 4 * tw + 10, 6 * tw + 50, 34, '#8f98a3', 0) + T(x0 + 3 * tw, y0 + 4 * tw + 35, 'Wall', 's')
b += circ(x0 + 2 * tw + tw / 2, y0 + 2 * tw + tw / 2, 24, '#f6c744') + circ(x0 + 2 * tw + tw / 2, y0 + 2 * tw + tw / 2, 14, '#e9a91d')
b += f'<line class="o" x1="{x0 + 6}" y1="{y0 + 4 * tw - 24}" x2="{x0 + 3 * tw - 6}" y2="{y0 + 4 * tw - 24}" style="stroke:#e8593b;stroke-width:2.5" marker-end="url(#a)"/>' + T(x0 + 1.5 * tw, y0 + 4 * tw - 34, '3 across', 's')
b += f'<line class="o" x1="{x0 + 3 * tw + 22}" y1="{y0 + 4 * tw - 6}" x2="{x0 + 3 * tw + 22}" y2="{y0 + 2 * tw + 10}" style="stroke:#4aa3df;stroke-width:2.5" marker-end="url(#a)"/>' + T(x0 + 3 * tw + 40, y0 + 3 * tw + 8, '2 along', 's', 'start')
put(U, 'term.10', b)

# time: Earth spinning, Earth orbiting
U = 'sci.space-time.time.L2'
def earth(r):
    return circ(0, 0, r, '#4aa3df') + el(-r * .25, -r * .2, r * .3, r * .22, '#5fae4a', -20) + el(r * .3, r * .3, r * .26, r * .18, '#5fae4a', 30) + el(r * .35, -r * .35, r * .14, r * .1, '#5fae4a', 10)
b = rot('<path class="o n" d="M-160,0 A160,46 0 0 1 160,0" style="stroke-width:3"/>' + thin(0, -170, 0, 170, INK, 5) + earth(110) + thin(0, -170, 0, -110, INK, 5) + thin(0, 110, 0, 170, INK, 5) + circ(0, -170, 6, INK) + circ(0, 170, 6, INK) + '<path class="o n" d="M-160,0 A160,46 0 0 0 150,16" marker-end="url(#a)" style="stroke-width:3"/>', 23)
b = sc(b, 290, 310) + T(290, 524, 'Earth', 't') + T(430, 108, 'Tilted axis', 's')
top = poly([(-46, -14), (46, -14), (0, 70)], '#e8593b') + rect(-50, -26, 100, 16, '#c93f23', 6) + rect(-5, -64, 10, 40, '#a9794a', 3) + circ(0, -68, 8, '#a9794a') + thin(-30, 22, 30, 22, '#fff6e0', 4)
b += sc(top, 620, 340, 1.2) + '<path class="o n" d="M570,236 Q620,206 670,236" marker-end="url(#a)" style="stroke-width:3"/>' + T(620, 524, 'Spinning top', 't')
put(U, 'term.9', b)
orb = '<ellipse cx="400" cy="300" rx="320" ry="205" fill="none" stroke="#1f2440" stroke-width="3.5" stroke-dasharray="10 8"/>'
b = orb + sun(400, 300, 72) + f'<path class="o n" d="M{400 + 320 * math.cos(math.radians(-62)):.0f},{300 + 205 * math.sin(math.radians(-62)):.0f} A320,205 0 0 1 {400 + 320 * math.cos(math.radians(-30)):.0f},{300 + 205 * math.sin(math.radians(-30)):.0f}" style="stroke-width:3" marker-end="url(#a)"/>'
ex, ey = 400 + 320 * math.cos(math.radians(25)), 300 + 205 * math.sin(math.radians(25))
b += sc(earth(16), round(ex), round(ey)) + T(400, 312, 'Sun', 't').replace('class="t"', 'class="t"') + T(round(ex) - 4, round(ey) + 42, 'Earth', 's') + T(400, 575, 'Not to scale: the Sun is far, far bigger', 's')
put(U, 'term.10', b)

# solids, liquids, gases
U = 'sci.states.solids-liquids-gases.L2'
b = ''
for i, name in enumerate(('Solid', 'Liquid', 'Gas')):
    x = 30 + i * 255
    b += rect(x, 130, 240, 290, '#fffdf5', 10) + T(x + 120, 470, name, 't')
dots = ''
for r_ in range(7):
    for c in range(6): dots += circ(30 + 30 + 30 * c + 0, 130 + 30 + 36 * 0 + r_ * 38, 0, 'none')[:0] + circ(30 + 30 + c * 36, 130 + 36 + r_ * 38, 18, '#4aa3df')
b += dots
import random
rnd = random.Random(7); lq = []
for r_ in range(7):
    for c in range(6):
        lq.append((255 + 30 + 30 + c * 36 + rnd.randint(-5, 5) + (r_ % 2) * 12 - 6, 130 + 40 + r_ * 38 + rnd.randint(-6, 6)))
b += ''.join(circ(x, y, 15, '#4aa3df') for x, y in lq if 270 < x < 480)
gx = 30 + 510
for k, (dx, dy) in enumerate(((50, 50), (170, 70), (90, 140), (190, 190), (50, 230), (140, 250))):
    b += circ(gx + dx, 130 + dy, 14, '#4aa3df') + thin(gx + dx + 20, 130 + dy - 12, gx + dx + 34, 130 + dy - 24, INK, 3) + thin(gx + dx - 20, 130 + dy + 12, gx + dx - 34, 130 + dy + 24, INK, 3)
put(U, 'expl.5', b)

# signs of life term.6: two glasses
U = 'sci.what-is-life.signs-of-life.L2'
def glass(cx, fill, extra=''):
    return path(f'M{cx-75},180 L{cx+75},180 L{cx+52},440 L{cx-52},440Z', '#f3fafd') + path(f'M{cx-69},250 L{cx+69},250 L{cx+52},440 L{cx-52},440Z', fill) + extra
b = glass(210, '#cfe9f7')
mk = glass(590, '#eeebde')
mk += ''.join(circ(590 + dx, 360 + dy, 4, '#e3e0d2') for dx, dy in ((-30, -50), (10, -30), (30, 20), (-10, 40), (-34, 10), (26, -60), (0, -8), (-20, 70)))
mk += rot(rect(612, 120, 14, 300, '#e8593b', 4), 8, 619, 270) + ''.join(circ(*pol(590, 250, 0, 0), 0, 'none') for _ in ()) + ''.join(circ(x, y, r, 'none') for x, y, r in ((640, 232, 9), (664, 214, 6), (676, 240, 5)))
b += mk + T(210, 510, 'Before', 't') + T(590, 510, 'After blowing', 't')
put(U, 'term.6', b)

# perception
U = 'sci.what-is-real.perception-and-reality.L2'
def ml(x0, x1, y, inward):
    f = 1 if inward else -1
    b = thin(x0, y, x1, y, INK, 6)
    for xe, d in ((x0, 1), (x1, -1)):
        b += thin(xe, y, xe + d * 30 * f, y - 28, INK, 6) + thin(xe, y, xe + d * 30 * f, y + 28, INK, 6)
    return b
b = ml(200, 600, 190, False) + ml(200, 600, 340, True)
b += dashed([(200, 120), (200, 440)], '#8f8f98', 2) + dashed([(600, 120), (600, 440)], '#8f8f98', 2)
rul = rect(180, 470, 440, 40, '#f6e9a8', 4) + ''.join(thin(200 + k * 20, 470, 200 + k * 20, 486 if k % 5 else 496, INK, 2) for k in range(21))
b += rul + T(400, 95, 'Which line is longer?', 't') + T(400, 560, 'Same length', 's')
put(U, 'term.10', b)
# chameleon
b = ''.join(el(*a, '#4f8f3a', r) for *a, r in ((120, 130, 120, 50, -20), (680, 120, 120, 48, 25), (110, 470, 120, 52, 20), (700, 480, 110, 48, -15)))
b += el(400, 350, 330, 190, '#6fa845', -8) + thin(100, 400, 700, 300, '#4f8f3a', 5)
b += tube('M300,330 C240,350 190,330 192,376 C194,412 248,410 246,380 C244,358 220,362 224,376', 22, '#7ab34f')
for x, y, dx, dy in ((330, 330, -14, 54), (470, 322, 8, 56)):
    b += tube(f'M{x},{y} Q{x+dx},{y+30} {x+dx*2},{y+dy}', 16, '#7ab34f') + circ(x + dx * 2, y + dy, 9, '#7ab34f')
b += el(400, 295, 112, 58, '#85bd57', -4)
b += ''.join(poly([(300 + i * 28, 240 + abs(i - 3) * 2 - 6 + (i * 2)), (312 + i * 28, 226 + i * 2), (324 + i * 28, 242 + i * 2)], '#6aa047')[:0] for i in range(7))
b += el(515, 270, 54, 42, '#85bd57', 8) + poly([(480, 240), (520, 205), (560, 240)], '#6fa845') + poly([(555, 280), (600, 292), (556, 306)], '#85bd57')
b += circ(520, 262, 18, '#a8d67a') + circ(520, 262, 9, '#f6e24a') + circ(526, 262, 4, INK)
for x, y in ((340, 280), (390, 255), (440, 290), (370, 320)): b += circ(x, y, 10, '#6fa845')
for x, y, dx, dy in ((340, 340, -20, 50), (460, 332, 14, 50)):
    b += tube(f'M{x},{y} Q{x+dx},{y+20} {x+dx*1.5},{y+dy}', 16, '#85bd57') + circ(x + dx * 1.5, y + dy, 8, '#85bd57')
b += T(400, 570, 'Chameleon on a leaf', 't')
put(U, 'term.11', b, '#e9f2d6')
# wasp and hoverfly, from above
def wing(x, y, rx, ry, a): return el(x, y, rx, ry, '#e8f4fb', a, 'opacity=".85"')
def legs(y, w=48):
    return ''.join(thin(sx * 14, y + k * 14, sx * w, y + k * 22 + 10, INK, 4) for sx in (-1, 1) for k in (-1, 0, 1))
def wasp():
    b = legs(-48) + wing(-48, -66, 18, 64, -30) + wing(48, -66, 18, 64, 30) + wing(-40, -50, 12, 46, -18) + wing(40, -50, 12, 46, 18)
    b += thin(-6, -112, -26, -154, INK, 3) + thin(6, -112, 26, -154, INK, 3)
    b += rect(-5, -24, 10, 30, INK, 2) + el(0, 60, 28, 64, '#f6c744') + ''.join(f'<path d="M-28,{y} Q0,{y+10} 28,{y}" fill="none" stroke="{INK}" stroke-width="12"/>' for y in (36, 66, 96))
    b += el(0, 60, 28, 64, 'none') + el(0, -48, 22, 28, '#2b2b33') + circ(0, -96, 20, '#f6c744') + circ(-12, -100, 6, INK) + circ(12, -100, 6, INK)
    return b
def hover():
    b = legs(-40) + wing(-60, -50, 24, 70, -50) + wing(60, -50, 24, 70, 50)
    b += thin(-5, -104, -12, -126, INK, 3) + thin(5, -104, 12, -126, INK, 3)
    b += el(0, 26, 34, 62, '#f6c744') + ''.join(f'<path d="M-34,{y} Q0,{y+10} 34,{y}" fill="none" stroke="{INK}" stroke-width="12"/>' for y in (2, 34, 66))
    b += el(0, 26, 34, 62, 'none') + el(0, -40, 26, 28, '#6b5a3a') + circ(0, -86, 20, '#a9794a') + circ(-16, -88, 13, '#c0392b') + circ(16, -88, 13, '#c0392b')
    return b
b = el(400, 320, 380, 220, '#7ab648', -6) + thin(40, 340, 760, 300, '#5a9a3a', 5)
b += sc(wasp(), 210, 330, 1.3) + sc(hover(), 590, 330, 1.3) + T(210, 560, 'Wasp', 't') + T(590, 560, 'Hoverfly', 't')
b += thin(300, 322, 240, 322, INK, 3) + T(352, 328, 'Thin waist', 's')
put(U, 'term.12', b, '#e9f2d6')

# sending messages roots.0: the same house copied three times
U = 'sci.community.sending-messages.L1'
b = ''
for i, v in enumerate((0, 1, 2)):
    b += sc(rect(-46, -54, 92, 108, WHITE, 4) + g(c_house3(v), 0, 4, 1), 130 + i * 270, 290, 2.1) + T(130 + i * 270, 480, ('Copy ' + str(i + 1)), 't')
b += arrow(235, 290, 285, 290) + arrow(505, 290, 555, 290)
put(U, 'roots.0', b)

# festivals roots.0: one torch, four sheets, four heaps of pori
U = 'sci.community.festivals-around-me.L1'
b = rect(580, 70, 150, 400, '#e9e1cf', 4) + poly([(190, 270), (580, 130), (580, 410)], '#fff3b0') + el(655, 270, 66, 122, '#fff3b0')
b += rect(110, 340, 130, 36, '#4aa3df', 4) + rect(120, 306, 110, 34, '#7ab648', 4) + rect(100, 376, 150, 34, ORG, 4)
b += g(o_torch(), 170, 268, 1.2)
b += ''.join(rect(595 + c * 64, 190 + r * 84, 56, 76, WHITE, 3) for c in range(2) for r in range(2))
b += sc(circ(0, 0, 84, STEEL) + circ(0, 0, 70, '#dfe3ea') + ''.join(g(o_pori(), x, y, 1.1) for x, y in ((-30, -28), (30, -28), (-30, 30), (30, 30))), 400, 470, .8)
b += T(180, 460, 'One torch', 's') + T(400, 575, 'Four small heaps of pori', 's') + T(655, 52, 'Four sheets in the lit patch', 's')
put(U, 'roots.0', b)

# animals
def ant_side(x, y, s=1, load=''):
    b = ''.join(thin(lx, 8, lx + dx, 34, INK, 4) for lx, dx in ((-22, -16), (-4, 0), (14, 18))) + ''.join(thin(lx, -2, lx + dx, -30, INK, 4) for lx, dx in ((-22, -16), (-4, 0), (14, 18)))
    b += el(-34, 0, 24, 17, '#3a3a3a') + el(2, 0, 14, 11, '#3a3a3a') + el(34, -2, 18, 14, '#3a3a3a')
    b += thin(46, -10, 62, -30, INK, 3) + dot(42, -6, 3, WHITE)
    return g(b + load, x, y, s)
def grain(x, y, s=1, a=0): return g(rot(el(0, 0, 40, 13, '#fffdf2') + thin(-30, 0, 28, 0, '#e9e2c9', 2), a), x, y, s)
U = 'sci.food.caring-for-food.L1'
b = rect(0, 0, 800, 600, '#d9c9a8', 0) + ''.join(thin(0, y, 800, y, '#c2b08a', 3) for y in (120, 240, 360, 480)) + ''.join(thin(x + (y // 120 % 2) * 70, y, x + (y // 120 % 2) * 70, y + 120, '#c2b08a', 3) for y in (0, 120, 240, 360) for x in range(60, 800, 140))
b += rect(0, 440, 800, 160, '#a9794a', 0) + thin(0, 440, 800, 440, INK, 4)
b += '<path d="M690,440 L705,380 L695,330 L712,270 L704,230" fill="none" stroke="#1f2440" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/><path d="M690,440 L705,380 L695,330 L712,270 L704,230" fill="none" stroke="#2b2b33" stroke-width="10" stroke-linecap="round"/>'
b += ant_side(450, 420, 1.5) + grain(500, 380, 1.4, -28)
for x in (290, 150, 40): b += ant_side(x, 420, 1.1)
b += rect(0, 515, 800, 85, '#8a5f36', 0) + T(400, 570, 'A grain of rice, a crack in the wall', 's')
put(U, 'story.2', b)

# gecko by a tube light
U = 'sci.basic-needs.my-house.L1'
def gecko_wall():
    b = tube('M0,60 C-30,110 30,150 -10,200', 18, '#8aa05a')
    for sx in (-1, 1):
        for y in (-40, 70):
            b += tube(f'M{sx*20},{y} L{sx*58},{y-14} L{sx*76},{y+8}', 12, '#8aa05a') + ''.join(circ(sx * 76 + sx * k * 8, y + 8 + k * 6, 4, '#8aa05a') for k in (0, 1, 2))
    b += el(0, 20, 30, 70, '#8aa05a') + el(0, -70, 26, 32, '#8aa05a') + circ(-13, -80, 8, '#f6e24a') + circ(13, -80, 8, '#f6e24a') + dot(-13, -80, 3) + dot(13, -80, 3)
    b += ''.join(dot(x, y, 4, '#6b7f3f') for x, y in ((-12, 0), (12, 14), (-6, 34), (8, -14), (0, 52)))
    return b
b = rect(0, 0, 800, 600, '#3b4a6b', 0) + ''.join(thin(0, y, 800, y, '#33415e', 3) for y in (150, 300, 450))
b += circ(400, 130, 170, '#4d5f86')[:0] + el(400, 120, 300, 90, '#5b6e99') + rect(130, 90, 540, 56, '#fffdf0', 14) + rect(112, 96, 24, 44, '#8f98a3', 4) + rect(664, 96, 24, 44, '#8f98a3', 4)
b += sc(gecko_wall(), 330, 305, 1.05)
moth = el(0, 0, 10, 4, '#d9c9a8') + el(-22, -8, 22, 14, '#e9dcc0', -20) + el(22, -8, 22, 14, '#e9dcc0', 20) + thin(0, -6, -10, -22, INK, 2) + thin(0, -6, 10, -22, INK, 2)
b += g(moth, 600, 230, 1.2)
b += T(400, 570, 'Gecko, tube light and a moth', 's')
put(U, 'story.2', b)

# ice: bare vs blanket
U = 'sci.basic-needs.clothes.L1'
ice = lambda w, h: rect(-w / 2, -h / 2, w, h, '#d6eefa', 8) + thin(-w / 2 + 8, -h / 2 + 8, -w / 2 + 8, h / 2 - 12, WHITE, 5)
b = el(210, 420, 150, 44, STEEL) + el(210, 420, 124, 32, '#dfe3ea') + el(210, 424, 110, 22, '#9fd3f0') + g(ice(70, 44), 210, 400, 1) + ''.join(drop(x, y, .45) for x, y in ((120, 360), (290, 372)))
blank = path('M470,430 Q470,300 600,290 Q730,300 730,430 Q600,470 470,430Z', '#c8553d') + ''.join(f'<path d="M{490 + k * 4},{440 - k * 36} Q600,{455 - k * 40} {710 - k * 4},{440 - k * 36}" fill="none" stroke="#f4a6b8" stroke-width="3" stroke-dasharray="14 8"/>' for k in range(4))
b += blank + g(ice(60, 40), 600, 314, 1)[:0] + el(600, 300, 56, 26, '#a8362a') + g(ice(56, 34), 600, 296, 1)
b += path('M470,430 Q480,330 560,310 L600,330 L560,430Z', '#d9715a', extra='opacity=".0"')
b += T(210, 510, 'Bare ice, melting', 's') + T(600, 510, 'Ice in a blanket', 's') + T(400, 90, 'Which ice stays whole?', 't')
put(U, 'story.2', b, '#fbeed2')

# crows on a wet window grill
def crow(x, y, s=1, feather=False, flip=1):
    b = poly([(-50, 4), (-104, 30), (-100, 14), (-110, -2)], '#2b2b33') + el(0, 0, 62, 34, '#2b2b33', -8) + el(-6, 6, 40, 18, '#3a3a46', -8)
    b += circ(58, -30, 22, '#2b2b33') + poly([(72, -40), (108, -28), (74, -18)], '#4a4a55') + circ(62, -36, 5, WHITE) + dot(63, -36, 2.5)
    b += thin(-8, 32, -10, 62, '#4a4a55', 6) + thin(14, 32, 16, 62, '#4a4a55', 6)
    if feather: b += poly([(-14, -28), (-6, -66), (2, -26)], '#2b2b33')
    return g(b, x, y, s) if flip == 1 else f'<g transform="translate({x} {y}) scale(-{s} {s})">{b}</g>'
U = 'sci.classification.sorting-living-things.L1'
b = rect(0, 0, 800, 600, '#aab3c0', 0)
b += ''.join(f'<line x1="{x}" y1="{y}" x2="{x - 14}" y2="{y + 30}" stroke="#e9f4fa" stroke-width="3" stroke-linecap="round"/>' for x in range(30, 820, 70) for y in (30, 160, 300, 440) if (x + y) % 3)
b += crow(250, 330, 1.45, False, 1) + crow(560, 322, 1.2, True, -1)
b += rect(40, 400, 720, 26, '#6b7480', 4) + ''.join(rect(x, 426, 18, 170, '#6b7480', 3) for x in range(80, 760, 130)) + ''.join(circ(x + 9, 440, 4, '#e9f4fa') for x in range(80, 760, 130))
b += rect(40, 340, 0, 0, 'none')[:0]
b += T(400, 66, 'Two crows, wet grill, grey sky', 's')
put(U, 'story.4', b)

# hens and chicks
def chick(x, y, s=1, flip=1):
    b = thin(-6, 22, -8, 38, '#e8a13a', 4) + thin(8, 22, 10, 38, '#e8a13a', 4) + circ(0, 4, 24, '#f6d447') + circ(14, -14, 14, '#f6d447') + poly([(24, -16), (38, -12), (24, -8)], '#f28c28') + dot(18, -18, 3)
    return f'<g transform="translate({x} {y}) scale({s * flip} {s})">{b}</g>'
def hen_side(x, y, s=1):
    b = ''.join(poly([(-60, -10), (-100 - k * 6, -50 + k * 22), (-56, 16)], '#2b2b33') for k in range(3))
    b += thin(-10, 44, -12, 90, '#e8a13a', 8) + thin(18, 44, 20, 90, '#e8a13a', 8) + thin(-26, 90, 6, 90, '#e8a13a', 6) + thin(2, 90, 34, 90, '#e8a13a', 6)
    b += el(0, 0, 72, 48, '#2b2b33') + el(-6, 8, 44, 24, '#3a3a46') + path('M44,-24 Q70,-40 66,-76', '#2b2b33', 26)[:0]
    b += el(58, -48, 20, 32, '#2b2b33', 20) + circ(74, -78, 18, '#2b2b33') + poly([(88, -80), (112, -72), (88, -66)], '#f6c744') + circ(78, -84, 4, WHITE) + dot(79, -84, 2)
    b += poly([(66, -94), (72, -112), (78, -96), (84, -110), (88, -92)], '#e8593b') + el(88, -58, 6, 12, '#e8593b')
    return g(b, x, y, s)
U = 'sci.basic-needs.staying-safe.L1'
b = rect(0, 0, 800, 600, '#cfe9ff', 0) + rect(0, 380, 800, 220, '#e3cfa1', 0) + thin(0, 380, 800, 380, INK, 4)
b += rect(0, 380, 800, 20, '#cdb581', 0)
shadow = '<g opacity=".45" fill="#3a2f1c"><ellipse cx="690" cy="470" rx="14" ry="36"/><path d="M676,450 Q620,430 560,462 Q620,458 676,478Z"/><path d="M704,450 Q760,430 820,462 Q760,458 704,478Z"/><path d="M680,500 L690,548 L700,500Z"/><path d="M676,500 L664,540 L688,512Z"/></g>'
b += shadow + T(690, 580, 'Kite shadow', 's')
b += poly([(200, 420), (200, 340), (330, 290), (400, 280), (470, 290), (600, 340), (600, 420)], '#2b2b33')
b += path('M205,420 L205,350 Q210,330 330,296 Q400,276 470,296 Q590,330 595,350 L595,420Z', '#2b2b33')
b += ''.join(thin(260 + k * 40, 330 - (k % 2) * 6, 250 + k * 44, 410, '#4a4a55', 3) for k in range(9))
b += '<path d="M250,420 Q250,360 400,350 Q550,360 550,420Z" fill="#6b4a3a" stroke="#1f2440" stroke-width="4"/>'
for x in (300, 360, 440, 500): b += chick(x, 396, .7, 1 if x < 400 else -1)
b += circ(400, 252, 34, '#2b2b33') + poly([(420, 252), (450, 262), (420, 268)], '#f6c744') + circ(412, 244, 5, WHITE) + dot(413, 244, 2.5) + poly([(380, 226), (388, 202), (396, 224), (404, 200), (412, 224)], '#e8593b') + el(430, 290, 7, 14, '#e8593b')
put(U, 'story.2', b)
b = rect(0, 0, 800, 600, '#cfe9ff', 0) + rect(0, 400, 800, 200, '#e3cfa1', 0) + thin(0, 400, 800, 400, INK, 4) + rect(0, 380, 800, 20, '#cdb581', 0)
pot = path('M190,440 Q150,300 280,260 Q410,300 370,440 Q280,470 190,440Z', '#c8553d') + el(280, 262, 66, 20, '#a8362a') + path('M220,330 Q280,350 340,330', 'none', 3, '#e9a28f')
b += chick(176, 400, 1.5, -1)[:0] + sc(chick(0, 0, 1, 1), 135, 372, 1.7) + pot + hen_side(600, 360, 1.3)[:0]
b += '<g transform="translate(610 330) scale(-1.4 1.4)">' + hen_side(0, 0, 1)[len('<g transform="translate(0 0) rotate(0) scale(1)">'):-4] + '</g>'
b += T(400, 570, 'The chick peeps. The hen is coming.', 's')
put(U, 'story.3', b)

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')
