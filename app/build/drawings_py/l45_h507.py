"""Code-drawn pictures for Science L5 units (pendulums, infinity, zero, earth, plants, seeds, senses, sky) and set-up flat-lays.
python3 app/build/drawings_py/l45_h507.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def cloud(x, y, s=1, f='#fff'): return sc(el(0, 0, 60, 28, f) + el(-35, 8, 35, 22, f) + el(38, 8, 38, 22, f), x, y, s)

# ---------- flat-lay objects (drawn around 0,0, about 140 wide, 100 high) ----------
def o_plate(): return el(0, 5, 70, 40, STEEL) + el(0, 5, 48, 26, '#e3e7ee')
def o_plate_with(f, n=0): return o_plate() + ''.join(circ(-24 + 12 * (k % 5), -2 + 12 * (k // 5), 9, f) for k in range(n or 0))
def o_cup(w=0): return path('M-34,-45 L34,-45 L26,45 L-26,45Z', '#eef8fc') + (path('M-31,-10 L31,-10 L26,45 L-26,45Z', SKY) if w else '') + thin(-26, -35, -20, 30, '#fff', 6)
def o_notebook(): return rect(-48, -55, 96, 110, '#7aa7d6', 6) + rect(-40, -47, 88, 94, '#fff', 3) + ''.join(thin(-30, -30 + 16 * k, 38, -30 + 16 * k, '#9bb', 2) for k in range(5))
def o_pencil(): return g(poly([(-70, -8), (50, -8), (70, 0), (50, 8), (-70, 8)], YEL) + poly([(50, -8), (70, 0), (50, 8)], '#f1d3a5') + poly([(62, -3), (70, 0), (62, 3)], INK) + rect(-78, -8, 14, 16, PINK, 3), 0, 0, 1, -15)
def o_paper(): return poly([(-55, -45), (45, -45), (55, -35), (55, 45), (-55, 45)], '#fff') + ''.join(thin(-40, -22 + 14 * k, 38, -22 + 14 * k, '#bbb', 2) for k in range(4))
def o_lens(): return g(rect(-8, 18, 16, 60, BROWN, 7), 0, 0, 1, -40) + g(circ(0, 0, 30, '#dff3fb'), -10, -12) + thin(-26, -34, -16, -42, '#fff', 5)
def o_tape(): return circ(0, 0, 38, '#d8ecf3') + circ(0, 0, 16, CREAM) + thin(38, 4, 70, 30, '#a8cddc', 8)
def o_knife(): return poly([(-70, -10), (20, -14), (40, 0), (-70, 10)], '#dfe3ea') + rect(20, -12, 56, 24, BROWN, 8)
def o_soils(): return sc(path('M-70,30 Q-55,-20 -38,30Z', '#6b4a2f') + path('M-28,30 Q-8,-30 14,30Z', '#c9a46a') + path('M24,30 Q42,-15 62,30Z', '#b8b0a4'), 0, 0, 1.4)
def o_slips(n=16): return ''.join(rect(-50 + (k % 4) * 26, -40 + (k // 4) * 24, 34, 18, '#fff', 2) for k in range(min(n, 16)))
def o_slips_big(): return o_slips()
def o_hibiscus(c=RED): return ''.join(el(math.sin(a) * 28, -math.cos(a) * 28, 22, 30, c, math.degrees(a)) for a in [k * 2 * math.pi / 5 for k in range(5)]) + circ(0, 0, 11, '#7b1d1d') + thin(0, 0, 0, 30, '#f6c744', 7)
def o_flower(c=PINK, ctr=YEL, n=6): return ''.join(el(math.sin(a) * 30, -math.cos(a) * 30, 14, 26, c, math.degrees(a)) for a in [k * 2 * math.pi / n for k in range(n)]) + circ(0, 0, 12, ctr)
def o_marigold(): return ''.join(el(math.sin(a) * 26, -math.cos(a) * 26, 12, 22, ORG, math.degrees(a)) for a in [k * 2 * math.pi / 12 for k in range(12)]) + ''.join(el(math.sin(a) * 14, -math.cos(a) * 14, 9, 14, '#f7a823', math.degrees(a)) for a in [k * 2 * math.pi / 8 for k in range(8)]) + circ(0, 0, 8, '#e8841b')
def o_gourd(): return el(0, 0, 66, 28, '#6fb04a', -15) + thin(-40, 12, 40, -20, '#4c8a34', 3) + thin(-48, 0, 30, -26, '#4c8a34', 3)
def o_pod(n=5): return path('M-70,0 Q0,-36 70,0 Q0,28 -70,0Z', '#7cc24e') + ''.join(circ(-44 + k * 22, -4, 9, '#b4e07c') for k in range(n))
def o_pod_open(): return path('M-70,-6 Q0,-40 70,-6 L70,-2 Q0,-22 -70,-2Z', '#7cc24e') + path('M-70,2 Q0,-12 70,2 Q0,32 -70,2Z', '#7cc24e') + ''.join(circ(-44 + k * 22, 0, 9, '#b4e07c') for k in range(5))
def o_potato(): return el(0, 0, 55, 36, '#c9a46a', -10) + dot(-15, -8, 3, '#8a6a3a') + dot(18, 6, 3, '#8a6a3a') + dot(-5, 14, 3, '#8a6a3a')
def o_ginger(): return path('M-60,15 Q-50,-10 -20,-8 Q-10,-30 10,-22 Q22,-34 36,-18 Q60,-10 56,12 Q30,30 -10,26 Q-40,34 -60,15Z', '#d8b37a') + path('M36,-18 Q42,-34 46,-40', 'none', 6, '#e8a0a0')
def o_onion(): return el(0, 8, 42, 36, '#c97b5a') + path('M-6,-26 Q0,-48 8,-26', '#e0b88a') + thin(-18, -16, -22, 36, '#a85c3e', 2) + thin(8, -26, 14, 40, '#a85c3e', 2)
def o_garlic(): return path('M0,-40 Q10,-20 36,-4 Q40,34 0,38 Q-40,34 -36,-4 Q-10,-20 0,-40Z', '#fffaf0') + thin(0, -38, 0, 36, '#d8cfc0', 2) + thin(-20, -10, -16, 32, '#d8cfc0', 2) + thin(20, -10, 16, 32, '#d8cfc0', 2)
def o_carrot(top=1): return poly([(-50, -8), (50, -4), (60, 4), (-50, 14)], ORG).replace('<polygon', '<polygon', 1) if False else path('M-60,-14 L40,-6 Q70,2 40,10 L-60,16Z', ORG) + (''.join(path(f'M-60,{y} Q-84,{y+d} -92,{y+d*2}', 'none', 5, '#4aa03a') for y, d in ((-8, -14), (0, 0), (8, 14))) if top else '')
def o_sweet(): return el(0, 0, 58, 26, '#b05a78', -8) + thin(-30, 2, 40, -12, '#8a3f5b', 2)
def o_mint(): return thin(0, 50, 0, -10, '#4a8a3a', 5) + ''.join(el(-18 if k % 2 else 18, 30 - k * 14, 16, 9, '#5fae4a', 30 if k % 2 else -30) for k in range(4)) + el(0, -22, 14, 22, '#5fae4a')
def o_boxsmall(): return rect(-30, -22, 60, 44, '#d9a066', 4) + rect(-34, -32, 68, 14, '#c78a4f', 3)
def o_boxbig(): return rect(-56, -34, 112, 74, '#d9a066', 4) + rect(-62, -48, 124, 16, '#c78a4f', 3)
def o_rice(c='#f3ead2'): return path('M-60,30 Q-40,-30 0,-34 Q40,-30 60,30Z', c) + ''.join(dot(-30 + (k * 17) % 60, -4 + (k * 11) % 30, 3.5, '#d2c6a6') for k in range(14))
def o_bag(): return rect(-36, -24, 72, 62, '#e8c27a', 6) + path('M-18,-24 Q0,-62 18,-24', 'none', 5)
def o_scale(): return rect(-52, 6, 104, 34, '#c9ced8', 6) + circ(0, -14, 32, '#fff') + thin(0, -14, 14, -30, RED, 4)
def o_ruler(): return rect(-70, -14, 140, 28, '#f6d86a', 3) + ''.join(thin(-62 + 10 * k, -14, -62 + 10 * k, -14 + (12 if k % 5 == 0 else 7), INK, 2) for k in range(13))
def o_coin(): return circ(0, 0, 30, '#e0b43a') + circ(0, 0, 21, '#e8c458')
def o_katori(): return path('M-44,-20 L44,-20 Q40,34 0,34 Q-40,34 -44,-20Z', STEEL) + el(0, -20, 44, 10, '#e3e7ee')
def o_phone(): return rect(-24, -48, 48, 96, '#2a2f45', 10) + rect(-19, -38, 38, 70, '#bfe3f5', 3)
def o_cards(n=3): return ''.join(g(rect(-28, -38, 56, 76, '#fff', 4) + thin(-16, -14, 16, -14, '#bbb', 2) + thin(-16, 0, 16, 0, '#bbb', 2), -30 + k * 30, 0, 1, -12 + 12 * k) for k in range(n))
def o_scissors(): return g(rect(-4, -50, 8, 56, '#dfe3ea', 3), 0, 0, 1, -14) + g(rect(-4, -50, 8, 56, '#dfe3ea', 3), 0, 0, 1, 14) + circ(-24, 36, 12, RED) + circ(24, 36, 12, RED)
def o_map(): return path('M-70,-40 L-24,-30 L24,-40 L70,-30 L70,40 L24,30 L-24,40 L-70,30Z', '#bfe3f5') + path('M-50,-10 Q-30,-28 -10,-12 Q-14,10 -36,14Z', '#9bd06a') + path('M10,0 Q30,-22 52,-6 Q44,22 22,20Z', '#9bd06a')
def o_stick(): return poly([(-70, -5), (70, -5), (70, 5), (-70, 5)], '#b98a52')
def o_hanger(): return path('M-60,30 L0,-8 L60,30Z', 'none', 5) + path('M0,-8 Q0,-30 10,-34', 'none', 5) + path('M-60,30 L60,30', 'none', 5)
def o_sock(): return path('M-22,-48 L18,-48 L18,10 Q50,18 44,40 Q-4,50 -22,20Z', '#e9dcc8')
def o_drumstick(): return path('M-70,-6 L60,-14 L70,0 L60,14 L-70,6Z', '#7a4f2a')
def o_coconut(): return circ(0, 0, 42, '#7a5230') + ''.join(thin(-20 + k * 14, -30, -26 + k * 15, 30, '#a67c4e', 3) for k in range(4))
def o_tomato(): return circ(0, 4, 38, RED) + poly([(-14, -34), (0, -22), (14, -34), (0, -42)], '#4aa03a')
def o_chilli(): return path('M-50,-20 Q10,-30 52,20 Q10,0 -50,-8Z', RED) + rect(-60, -22, 16, 14, '#4aa03a', 4)
def o_tamarind(): return path('M-70,0 Q-30,-26 0,-10 Q30,10 70,-8 Q40,26 0,18 Q-40,6 -70,0Z', '#a0724a')
def o_groundnut(): return ''.join(el(-30 + k * 30, 0, 22, 14, '#d9b27a', 8) + thin(-30 + k * 30, -12, -30 + k * 30, 12, '#b08a5a', 2) for k in range(3))
def o_cotton(): return circ(-14, 0, 24, '#fff') + circ(14, 0, 24, '#fff') + circ(0, -16, 24, '#fff')
def o_marker(): return rect(-60, -10, 120, 20, '#2a2f45', 8) + rect(-60, -10, 30, 20, RED, 6)
def o_string(): return path('M-60,10 Q-30,-40 0,0 Q30,40 60,-10', 'none', 5, '#c8553d')
def o_brush(): return thin(-60, 30, 40, -20, BROWN, 9) + path('M38,-22 Q60,-40 70,-34 Q60,-14 42,-16Z', '#444')
def o_flour_turmeric(): return o_plate() + circ(-16, 4, 18, '#fffdf5') + circ(14, 4, 14, '#f0b323')
def o_rope_grid(): return rect(-60, -46, 120, 92, '#fff', 3) + ''.join(thin(-60 + 24 * k, -46, -60 + 24 * k, 46, '#9bb', 2) for k in range(1, 5)) + ''.join(thin(-60, -46 + 23 * k, 60, -46 + 23 * k, '#9bb', 2) for k in range(1, 4))
def o_pencils3(): return ''.join(g(rect(-60, -5, 120, 10, c, 3), 0, -18 + 16 * i, 1, 0) for i, c in enumerate((RED, BLUE, GREEN)))
def o_slips_n(): return ''.join(rect(-56 + (k % 5) * 24, -38 + (k // 5) * 20, 20, 16, '#fff', 2) + '' for k in range(25))
def o_reel(c='#8a1f2d'): return rect(-30, -34, 60, 12, '#b98a52', 3) + rect(-30, 22, 60, 12, '#b98a52', 3) + rect(-22, -24, 44, 48, c, 4) + ''.join(thin(-22, -16 + 8 * k, 22, -16 + 8 * k, '#5a1019', 2) for k in range(5))
def o_basket(): return path('M-60,-8 L60,-8 L48,40 L-48,40Z', '#c89b5a') + ''.join(thin(-50 + 20 * k, -8, -44 + 18 * k, 40, '#8a6a3a', 2) for k in range(6))
def o_bean(): return ''.join(el(-44 + k * 30, 0, 18, 8, '#7cc24e', 25 - 12 * k) for k in range(4))

def flat(uid, key, items):
    n = len(items); rows = 1 if n <= 3 else (2 if n <= 8 else 3); cols = math.ceil(n / rows)
    s = {1: 1.5, 2: 1.1, 3: .9}[rows] * (1 if cols <= 3 else .85); ch = 560 / rows
    b = '<rect x="0" y="0" width="800" height="600" fill="#e9d3a8"/><rect x="20" y="20" width="760" height="560" rx="18" fill="#f8ecd0" stroke="#1f2440" stroke-width="3"/>'
    for i, (fn, lab) in enumerate(items):
        r, c = divmod(i, cols); inrow = min(cols, n - r * cols)
        cx = 400 + (c - (inrow - 1) / 2) * (720 / cols); cy = 20 + ch * r + ch / 2 - 14
        b += sc(fn(), cx, cy, s) + T(cx, cy + 62 * s + 22, lab, 's')
    put(uid, key, b, '#e9d3a8')

# ---------- flat-lays ----------
flat('sci.planet-earth.soil-and-crops.L5', 'flow.a1', [(o_soils, '3 soils'), (lambda: o_cup(1), 'water'), (o_paper, 'paper'), (o_notebook, 'notebook')])
flat('sci.planet-earth.soil-and-crops.L5', 'flow.a2', [(o_slips, '16 slips'), (o_pencil, 'pencil'), (lambda: o_paper() + sc(o_paper(), 14, 10, 1), '4 sheets')])
flat('sci.plants.flower-parts-and-sexes.L5', 'flow.e1', [(o_hibiscus, 'hibiscus'), (lambda: o_flower(), 'second flower'), (o_gourd, 'gourd'), (o_tape, 'tape'), (o_lens, 'hand lens'), (o_plate, 'plate'), (o_knife, 'knife'), (o_paper, 'paper'), (o_pencil, 'pencil')])
flat('sci.plants.flower-parts-and-sexes.L5', 'flow.p1', [(o_notebook, 'notebook'), (o_tape, 'tape'), (o_lens, 'hand lens'), (lambda: o_hibiscus() + sc(o_flower(YEL), 60, 30, .5) + sc(o_flower('#fff'), -60, 30, .5), '7 flowers')])
flat('sci.plants.flower-parts-and-sexes.L5', 'flow.ch1', [(o_flour_turmeric, 'model pollen'), (o_tape, 'tape'), (o_brush, 'soft brush'), (o_pencil, 'pencil'), (o_paper, 'paper'), (o_lens, 'hand lens')])
flat('sci.plants.new-plants-without-seeds.L5', 'flow.e1', [(o_mint, 'mint'), (lambda: o_cup(1), '2 cups'), (o_knife, 'knife'), (o_ruler, 'ruler'), (o_lens, 'hand lens'), (o_paper, 'paper'), (o_tape, 'tape')])
flat('sci.plants.new-plants-without-seeds.L5', 'flow.e2', [(o_potato, 'potato'), (o_ginger, 'ginger'), (o_onion, 'onion'), (o_garlic, 'garlic'), (o_carrot, 'carrot top'), (o_sweet, 'sweet potato'), (o_plate, 'saucers')])
flat('sci.plants.new-plants-without-seeds.L5', 'flow.a2', [(o_potato, 'potato'), (o_ginger, 'ginger'), (o_onion, 'onion'), (o_garlic, 'garlic'), (o_carrot, 'carrot'), (o_knife, 'knife'), (o_paper, 'paper'), (o_pencil, 'pencil')])
flat('sci.plants.new-plants-without-seeds.L5', 'flow.ch2', [(o_rope_grid, 'grid'), (o_pencils3, '3 pencils'), (o_slips_n, '25 slips'), (o_notebook, 'notebook'), (o_pencil, 'pencil')])
flat('sci.plants.plant-variety.L5', 'flow.a3', [(o_paper, 'paper')])
flat('sci.plants.plant-variety.L5', 'flow.a4', [(o_phone, 'phone camera'), (o_lens, 'hand lens'), (o_notebook, 'notebook'), (o_pencil, 'pencil')])
flat('sci.plants.plant-variety.L5', 'flow.a6', [(o_map, 'world map'), (o_scissors, 'scissors')])
flat('sci.seeds-and-life-cycles.pollination.L5', 'flow.e1', [(o_pod, 'peas in pod'), (o_bean, 'flat beans'), (o_plate, 'steel plate'), (o_lens, 'hand lens'), (o_notebook, 'notebook'), (o_pencil, 'pencil')])
flat('sci.seeds-and-life-cycles.pollination.L5', 'flow.a1', [(o_hibiscus, 'hibiscus'), (lambda: o_paper().replace('#fff', '#fff') + ''.join(f'<circle cx="0" cy="0" r="{r}" fill="none" stroke="{INK}" stroke-width="3"/>' for r in (14, 26, 38)), '4 rings'), (o_tape, 'tape'), (lambda: rect(-50, -36, 100, 72, '#2a2f45', 4), 'dark paper'), (o_lens, 'hand lens'), (o_knife, 'blade')])
flat('sci.seeds-and-life-cycles.pollination.L5', 'flow.a6', [(o_marigold, 'marigold'), (o_plate, 'steel plate'), (o_lens, 'hand lens'), (o_notebook, 'notebook'), (o_pencil, 'pencil')])
flat('sci.seeds-and-life-cycles.seed-dispersal.L5', 'flow.a1', [(o_drumstick, 'drumstick'), (o_coconut, 'coconut'), (o_tomato, 'tomato'), (o_tamarind, 'tamarind pod'), (o_groundnut, 'groundnuts'), (o_cotton, 'cotton'), (lambda: o_cup(1), 'water'), (o_plate, 'steel plate')])
flat('sci.seeds-and-life-cycles.seed-dispersal.L5', 'flow.a3', [(o_sock, 'woollen sock'), (o_lens, 'hand lens'), (o_paper, 'white paper'), (o_tape, 'tape'), (lambda: thin(-50, 20, 50, -20, '#8f8f98', 6) + thin(-50, 30, 50, -10, '#8f8f98', 6), 'tweezers')])
flat('sci.seeds-and-life-cycles.seed-dispersal.L5', 'flow.a5', [(o_notebook, 'notebook'), (o_pencil, 'pencil'), (o_rice, 'rice')])
flat('sci.senses.more-senses.L5', 'flow.e1', [(o_cards, 'index cards'), (o_marker, 'dark marker'), (o_pencil, 'pencil'), (o_paper, 'record sheet')])
flat('sci.senses.perception.L5', 'flow.e1', [(o_boxsmall, 'small box'), (o_boxbig, 'big box'), (lambda: o_rice(), 'rice, 1 kg'), (o_scale, 'kitchen scale'), (o_bag, '2 cloth bags'), (o_paper, 'paper'), (o_pencil, 'pencil')])
flat('sci.senses.perception.L5', 'flow.e2', [(o_paper, 'white paper'), (o_pencil, 'pencil'), (o_coin, 'coin')])
flat('sci.senses.perception.L5', 'flow.a2', [(lambda: o_cup(1), 'clear tumbler'), (o_stick, 'straight stick'), (o_ruler, 'ruler')])
flat('sci.senses.perception.L5', 'flow.ch1', [(o_boxsmall, 'small box'), (o_boxbig, 'large box'), (o_rice, 'rice or dal'), (o_bag, '2 cloth bags'), (o_hanger, 'hanger'), (o_string, 'string'), (o_ruler, 'ruler'), (o_pencil, 'pencil')])
flat('sci.sky.exploring-space.L5', 'flow.a2', [(o_phone, 'phone'), (o_paper, 'paper'), (o_pencil, 'pencil')])
flat('sci.sky.solar-system.L5', 'flow.p1', [(o_cards, '24 cards'), (o_slips, 'paper slips'), (o_notebook, 'notebook'), (o_pencil, 'pencil')])
flat('sci.planet-earth.volcanoes-and-earthquakes.L5', 'flow.c1', [(o_paper, 'paper'), (o_pencil, 'pencil'), (o_phone, 'phone')])

# ---------- diagrams ----------
U = 'sci.motion.swings-and-pendulums.L5'
put(U, 'term.46', title('A real pendulum and its model')
    + rect(60, 90, 300, 14, BROWN, 4) + thin(210, 104, 130, 360, INK, 4) + circ(130, 372, 34, '#d9a526') + el(120, 360, 10, 8, '#f6e07a') + T(210, 470, 'real', 't')
    + circ(520, 100, 8, INK) + thin(520, 100, 430, 360, INK, 4) + circ(430, 360, 14, INK) + f'<path d="M430,360 A275,275 0 0 0 610,360" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + dashed([(520, 100), (520, 380)], GREY, 2) + T(560, 470, 'model', 't')
    + thin(400, 130, 400, 520, GREY, 2))
put(U, 'story.4', rect(0, 0, 800, 600, '#16203f', 0, 'stroke="none"') + stars(60)
    + rect(0, 400, 800, 200, '#c9b17a', 0) + f'<path class="o" d="M60,400 A340,300 0 0 1 740,400Z" fill="#3a4a7a"/>' + f'<path d="M300,400 A100,230 0 0 1 500,400Z" fill="#0d1230" stroke="#1f2440" stroke-width="4"/>'
    + circ(400, 250, 6, '#fff6e0') + circ(360, 300, 4, '#fff6e0') + circ(440, 330, 5, '#fff6e0') + circ(420, 220, 3, '#fff6e0') + circ(380, 200, 3, '#fff6e0')
    + ''.join(rect(400 + 30 * math.cos(a) - 7, 105 + 8 * math.sin(a) - 9, 14, 18, '#c9ced8', 3) for a in [k * math.pi / 3 for k in range(6)])
    + thin(400, 118, 250, 440, '#d9d9e0', 3) + circ(242, 458, 26, '#d9a526') + el(234, 450, 8, 6, '#f6e07a')
    + ''.join(rect(150 + 85 * k, 500, 14, 36, '#b05a3a', 3) for k in range(8) if k != 1) + g(rect(-7, -18, 14, 36, '#b05a3a', 3), 252, 530, 1, 70) + T(400, 580, 'a ball on a wire, turning with the Earth', 's'))
U = 'sci.nothing-and-forever.infinity.L5'
put(U, 'term.14', ground(0, '#fff6e0').replace('x="-10" y="0"', 'x="-10" y="0"') + poly([(0, 0), (330, 200), (330, 400), (0, 600)], '#e7d3a8') + poly([(800, 0), (470, 200), (470, 400), (800, 600)], '#e7d3a8') + poly([(0, 600), (330, 400), (470, 400), (800, 600)], '#b98a52') + poly([(0, 0), (330, 200), (470, 200), (800, 0)], '#d9c394')
    + rect(330, 200, 140, 200, '#fff6e0', 0)
    + ''.join(f'<g opacity="{o}">' + poly([(x0, y0), (x1, y1), (x1, y1 + h1), (x0, y0 + h0)], '#8a5a2b') + '</g>' for x0, y0, x1, y1, h0, h1, o in ((30, 130, 100, 168, 400, 330, 1), (120, 180, 170, 207, 270, 225, .85), (186, 215, 220, 235, 190, 160, .6), (234, 243, 255, 255, 130, 108, .4)))
    + ''.join(f'<g opacity="{o}">' + poly([(x0, y0), (x1, y1), (x1, y1 + h1), (x0, y0 + h0)], '#8a5a2b') + '</g>' for x0, y0, x1, y1, h0, h1, o in ((770, 130, 700, 168, 400, 330, 1), (680, 180, 630, 207, 270, 225, .85), (614, 215, 580, 235, 190, 160, .6), (566, 243, 545, 255, 130, 108, .4)))
    + T(65, 290, '1', 't') + T(145, 280, '2', 't') + T(203, 285, '3', 't') + T(735, 290, '4', 't') + T(655, 280, '5', 't') + T(597, 285, '6', 't')
    + rect(112, 88, 20, 26, '#fff', 3) + circ(122, 76, 14, '#ffd84a') + poly([(116, 60), (128, 60), (122, 46)], INK) + T(400, 575, '...and on, and on', 's'))
put(U, 'story.4', title('Door n goes to door 2n') + ''.join(rect(60 + 112 * k, 280, 80, 140, '#c8553d', 6) + circ(60 + 112 * k + 62, 355, 5, YEL) + T(100 + 112 * k, 335, str(k + 1), 't') for k in range(6))
    + curve('M100,270 Q156,200 212,270') + curve('M212,270 Q324,130 436,270') + curve('M324,430 Q492,560 660,430'))
U = 'sci.nothing-and-forever.zero.L5'
put(U, 'expl.1', title('Five minus five is zero') + path('M60,200 L740,200 Q770,200 770,230 L770,360 Q770,390 740,390 L60,390 Q30,390 30,360 L30,230 Q30,200 60,200Z', '#d9c07a') + ''.join(thin(60, 215 + 22 * k, 740, 215 + 22 * k, '#b79c52', 2) for k in range(8)) + circ(95, 295, 10, CREAM) + circ(705, 295, 10, CREAM)
    + T(400, 320, '५ − ५ = ०', 't').replace('class="t"', 'class="t" style="font-size:64px"') + g(rect(-90, -7, 160, 14, '#8a5a2b', 4) + poly([(70, -7), (95, 0), (70, 7)], '#8a5a2b'), 560, 480, 1, -20) + T(400, 560, 'palm leaf and a stylus', 's'))
put(U, 'expl.5', title('12 divided by 0 = ?') + rect(150, 100, 500, 190, '#2f3a4f', 12) + rect(150, 100, 500, 190, 'none', 12, 'stroke-width="12"') + T(400, 215, '12 ÷ 0 = ?', 't').replace('class="t"', 'class="t" style="font-size:72px;fill:#fff6e0;stroke:#2f3a4f"')
    + ''.join(path('M{0},330 h130 a12,12 0 0 1 12,12 v50 a12,12 0 0 1 -12,12 h-60 l-14,22 l-4,-22 h-52 a12,12 0 0 1 -12,-12 v-50 a12,12 0 0 1 12,-12Z'.format(x), '#fff') + T(x + 71, 378, a, 't') for x, a in ((70, '0?'), (330, '12?'), (590, 'infinity?')))
    + rect(180, 470, 440, 90, '#fff', 6) + T(400, 528, 'no number fits', 't'))
U = 'sci.planet-earth.earth-shared-home.L5'
def penguin(x, y, s=1, facing=0):
    return sc(el(0, 0, 18, 30, '#2a2f45') + el(0, 6, 11, 22, '#fff') + circ(0, -30, 11, '#2a2f45') + poly([(-4, -28), (4, -28), (0, -20)], ORG) + el(0, -37, 4, 3, YEL) + dot(-4, -32, 1.8, '#fff') + dot(4, -32, 1.8, '#fff'), x, y, s)
b = rect(0, 0, 800, 600, '#dfeaf2', 0, 'stroke="none"') + ''.join(thin((k * 97) % 800, (k * 53) % 600, (k * 97) % 800 + 40, (k * 53) % 600 + 12, '#fff', 4) for k in range(34)) + rect(0, 250, 800, 350, '#f4f8fb', 0, 'stroke="none"') + thin(0, 250, 800, 250, '#aac', 3)
pts = [(300 + 40 * (k % 6) + (20 if (k // 6) % 2 else 0), 330 + 44 * (k // 6)) for k in range(24)]
b += ''.join(penguin(x, y, 1.25) for x, y in sorted(pts, key=lambda p: p[1]))
b += ''.join(penguin(x, y, .95) for x, y in ((90, 440), (150, 400), (680, 430), (740, 390)))
b += arrow(60, 480, 190, 440) + arrow(60, 390, 190, 390) + arrow(740, 500, 610, 460) + arrow(730, 360, 610, 380)
put(U, 'story.4', b + T(400, 570, 'birds from the edge move to the middle', 's'), '#dfeaf2')

U = 'sci.planet-earth.landforms.L5'
layers = ''.join(rect(70 + 30 * k, 380 - 50 * k, 660 - 60 * k, 50, c, 0) for k, c in enumerate(('#2b2b33', '#3a3a45', '#2b2b33', '#3a3a45', '#2b2b33')))
put(U, 'term.22', rect(0, 0, 800, 600, '#cfe9f7', 0, 'stroke="none"') + rect(70, 430, 660, 110, '#a9794a', 0) + layers
    + path('M365,180 L365,430 L435,430 L435,180Z', '#ff8a1f') + path('M330,180 Q400,60 470,180 Q400,150 330,180Z', '#ff6a1a') + path('M300,185 Q340,150 365,180Z', '#ff8a1f') + path('M435,180 Q470,150 520,186 L430,200Z', '#ff8a1f')
    + path('M170,230 Q250,200 330,182 L330,200 Q250,222 190,232Z', '#ff8a1f') + path('M470,182 Q560,205 640,232 L620,236 Q550,214 470,200Z', '#ff8a1f')
    + T(400, 580, 'about 66 million years ago', 't') + T(400, 100, 'western India', 's').replace('y="100"', 'y="95"').replace('x="400"', 'x="640"') + T(150, 460, 'layer on layer', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1f2440"'))
def tuft(x, y, h=24, c='#4aa03a', n=4): return ''.join(thin(x + 4 * (k - n / 2), y, x + 7 * (k - n / 2), y - h + 3 * (k % 2), c, 3.5) for k in range(n))
U = 'sci.planet-earth.soil-and-crops.L5'
put(U, 'term.36', rect(0, 0, 800, 600, '#d6ecf5', 0, 'stroke="none"') + rect(0, 100, 800, 500, '#8f7a52', 0) + rect(20, 130, 260, 270, '#7fb04a', 10) + rect(300, 130, 480, 440, '#9aa6a0', 10) + rect(310, 140, 460, 420, '#a89a78', 6)
    + ''.join(tuft(40 + 18 * (k % 13), 170 + 26 * (k // 13) + 10, 30, '#2f8a2f') for k in range(52))
    + ''.join(tuft(340 + 70 * (k % 6), 210 + 85 * (k // 6) + 20, 34, '#58b43a', 3) for k in range(24))
    + ''.join(f'<path d="M{330+60*k},{180+85*r} q20,-8 40,0" fill="none" stroke="#fff" stroke-width="2.5" opacity=".6"/>' for k in range(6) for r in range(4))
    + g(''.join(thin(-14 + 4 * k, 0, -18 + 7 * k, -40, '#4aa03a', 4) for k in range(5)) + rect(-18, -10, 36, 8, '#e8c27a', 3), 150, 480, 1.6, -8) + T(150, 430, 'nursery bed', 's') + T(540, 595, 'main field: seedlings pushed into mud', 's').replace('y="595"', 'y="590"') + T(150, 530, 'bundle ready', 's').replace('x="150"', 'x="150"'))
put(U, 'term.53', rect(0, 0, 800, 600, '#ffe2a8', 0, 'stroke="none"') + circle if False else rect(0, 0, 800, 600, '#ffd9a0', 0, 'stroke="none"') + sun(110, 120, 44) + ground(430, '#d8b868')
    + ''.join(thin(40 + 24 * k, 440, 40 + 24 * k + 5, 290, '#d9a526', 5) + el(40 + 24 * k + 6, 275, 6, 20, '#e8b830', 8) for k in range(32))
    + g(''.join(thin(-100, 4 * k, 90, 4 * k + 2 * (k % 2), '#d9a526', 5) for k in range(-4, 5)) + ''.join(el(100 + 3 * k, 4 * k, 24, 6, '#e8b830') for k in range(-4, 5)) + rect(-14, -22, 18, 44, '#a06a2a', 6), 330, 505, 1, -4)
    + '<path d="M590,470 A55,55 0 0 0 525,545" fill="none" stroke="#1f2440" stroke-width="22" stroke-linecap="round"/><path d="M590,470 A55,55 0 0 0 525,545" fill="none" stroke="#dfe3ea" stroke-width="12" stroke-linecap="round"/>' + g(rect(-4, -8, 70, 16, BROWN, 7), 600, 466, 1, -35)
    + T(400, 580, 'harvest', 't'))
# ---------- sky ----------
def atom(x, y, r=100, nuc=7, n=70):
    b = ''.join(f'<circle cx="{x + r * math.sqrt((k + .5) / n) * math.cos(k * 2.4):.0f}" cy="{y + r * math.sqrt((k + .5) / n) * math.sin(k * 2.4):.0f}" r="{2.5 + (k % 3)}" fill="#7aa7d6" opacity=".55"/>' for k in range(n))
    return circ(x, y, r, '#e8f2fb').replace('class="o"', 'class="o" style="stroke-dasharray:6 8;stroke-width:3"') + b + dot(x, y, nuc, '#1f2440')
def satellite(x, y, s=1):
    return sc(rect(-110, -16, 80, 32, '#2f6fa8', 2) + rect(30, -16, 80, 32, '#2f6fa8', 2) + ''.join(thin(-110 + 20 * k, -16, -110 + 20 * k, 16, '#bfe3f5', 2) + thin(30 + 20 * k + 10, -16, 30 + 20 * k + 10, 16, '#bfe3f5', 2) for k in range(4)) + thin(-30, 0, 30, 0, INK, 5) + rect(-30, -28, 60, 56, '#d9d9e0', 6) + circ(0, 36, 12, '#bfe3f5') + rect(-16, -42, 32, 14, '#d9a526', 3), x, y, s)
def scroll(x, y, r=1): return sc(rect(-18, -8, 36, 16, '#f1e6c0', 6) + circ(-18, 0, 8, '#e0cf9a') + circ(18, 0, 8, '#e0cf9a'), x, y, r)
LT = ' style="fill:#fff6e0;stroke:#0d1230"'
put('sci.sky.history-of-astronomy.L5', 'expl.3', title('Weighing 49 against 77')
    + poly([(400, 300), (370, 540), (430, 540)], '#8a5a2b') + thin(180, 240, 620, 280, INK, 8) + circ(400, 260, 12, YEL) + thin(180, 240, 130, 340, INK, 3) + thin(180, 240, 250, 340, INK, 3) + thin(620, 280, 570, 420, INK, 3) + thin(620, 280, 690, 420, INK, 3)
    + path('M120,340 L260,340 Q250,380 190,380 Q130,380 120,340Z', '#c9a46a') + path('M560,420 L700,420 Q690,460 630,460 Q570,460 560,420Z', '#c9a46a')
    + ''.join(scroll(150 + 30 * (k % 3), 328 - 14 * (k // 3), .8) for k in range(6)) + ''.join(scroll(585 + 28 * (k % 4), 408 - 14 * (k // 4), .8) for k in range(12))
    + T(190, 430, '49', 't') + T(630, 510, '77', 't') + g(rect(-60, -9, 120, 18, '#d9a526', 4) + rect(40, -12, 30, 24, '#8a5a2b', 3) + circ(-64, 0, 12, '#bfe3f5'), 120, 130, 1, -25) + T(400, 580, 'a balance of evidence', 's'))
U = 'sci.sky.moons-asteroids-comets.L5'
b = rect(0, 0, 800, 600, '#cfe0f0', 0, 'stroke="none"') + ground(500, '#8f7a52') + thin(400, 500, 400, 260, '#6b4a2f', 22)
for x1, y1, x2, y2, a, k in ((400, 330, 270, 270, 25, 0), (400, 300, 540, 240, -25, 0), (400, 400, 280, 380, 30, 1), (400, 380, 530, 340, -30, 1)):
    b += thin(x1, y1, x2, y2, '#6b4a2f', 12) + (el(x2 + (-30 if x2 < 400 else 30), y2 - 20, 60, 36, '#4a9a3a', a) if k == 0 else '')
b += el(400, 190, 70, 50, '#4a9a3a') + g(thin(-20, 0, 20, 0, '#6b4a2f', 9), 230, 420, 1, 20) + g(thin(-20, 0, 20, 0, '#6b4a2f', 9), 560, 470, 1, -30) + g(thin(-20, 0, 20, 0, '#6b4a2f', 9), 300, 470, 1, 100)
b += '<path d="M740,40 Q620,70 560,110" fill="none" stroke="#fff6e0" stroke-width="26" stroke-linecap="round"/><path d="M740,40 Q620,70 560,110" fill="none" stroke="#bfe3f5" stroke-width="12" stroke-linecap="round"/>' + circ(552, 116, 20, '#fff6e0')
put(U, 'term.44', b + T(400, 575, 'mass extinction', 't'))
put(U, 'term.49', rect(0, 0, 800, 600, '#0d1230', 0, 'stroke="none"') + stars(40) + g(path('M-30,40 L30,40 L0,-30Z', '#d9d9e0') + thin(-20, 40, -34, 70, '#d9d9e0', 6) + thin(20, 40, 34, 70, '#d9d9e0', 6) + thin(0, -30, 0, -60, INK, 5) + circ(0, -62, 8, '#d9d9e0'), 110, 440, 1, 0) + T(110, 560, 'telescope', 's').replace('class="s"', 'class="s"' + LT)
    + satellite(400, 250, .6) + T(400, 330, 'spacecraft', 's').replace('class="s"', 'class="s"' + LT) + path('M640,240 Q690,200 730,250 Q760,300 700,330 Q640,320 620,280Z', '#8a8f98') + circ(680, 270, 12, '#6b6f78') + T(690, 370, 'asteroid', 's').replace('class="s"', 'class="s"' + LT)
    + dashed([(150, 380), (350, 270)], '#fff6e0', 3) + dashed([(450, 250), (610, 260)], '#fff6e0', 3) + '<path d="M560,150 Q700,60 780,160" fill="none" stroke="#7fc2e8" stroke-width="4" stroke-dasharray="8 7"/><path d="M560,150 Q700,110 780,200" fill="none" stroke="#fff6e0" stroke-width="4"/>' + T(400, 80, 'planetary defence', 't').replace('class="t"', 'class="t"' + LT) + T(670, 130, 'path nudged', 's').replace('class="s"', 'class="s"' + LT), '#0d1230')
def panel(x, lab, n, bg): return rect(x, 100, 340, 400, bg, 12) + ''.join(arrow(x + 50 + 60 * k, 480 - n, x + 50 + 60 * k, 480) for k in range(5)) + T(x + 170, 545, lab, 't')
put(U, 'term.56', title('Air pressing down') + panel(40, 'room', 60, '#eef3f7') + rect(60, 130, 300, 30, '#d9c08a', 0) + panel(420, 'Titan', 90, '#e8923a')
    + ''.join(circ(480 + 70 * k, 220 + 40 * (k % 2), 30, '#c9783a').replace('class="o"', 'class="o" style="stroke:none;opacity:.6"') for k in range(4)) + rect(440, 440, 300, 40, '#8a5a3a', 0) + rect(60, 440, 300, 40, '#c9b17a', 0) + T(570, 175, 'orange haze', 's') + T(400, 585, 'about 1.5 times as strong on Titan', 's'))
put(U, 'story.0', rect(0, 0, 800, 600, '#e8f2e0', 0, 'stroke="none"') + el(400, 330, 260, 90, '#3f9a7a') + el(400, 330, 200, 55, '#5fb8a0') + path('M0,600 Q200,430 420,460 Q600,480 800,560 L800,610 L0,610Z', '#c9a46a') + path('M380,610 Q420,520 500,480', 'none', 30, '#e0c690')
    + ''.join(thin(x, 600, x - 6, 110, '#6b4a2f', 26) + el(x, 90, 70, 60, '#4a9a3a') for x in (80, 230, 610, 730)) + ''.join(thin(x, 600, x + 4, 200, '#6b4a2f', 18) + el(x, 190, 50, 40, '#6fbf4a') for x in (170, 680)))
U = 'sci.sky.other-worlds.L5'
put(U, 'term.39', title('A microbe smaller than sand') + circ(260, 335, 170, '#fff').replace('class="o"', 'class="o" style="stroke-width:7"') + circ(250, 320, 50, '#2f9a8a') + circ(240, 310, 12, '#7fd3c5') + thin(380, 470, 450, 540, '#8a5a2b', 22) + T(250, 118, 'seen through a lens', 's')
    + ''.join(circ(560 + 14 * (k % 4) - 20, 250 + 12 * (k // 4), 5, '#c9b17a') for k in range(12)) + path('M580,330 Q640,270 700,320 Q730,380 660,410 Q590,400 580,330Z', '#d9c08a') + circ(690, 330, 3, '#2f9a8a') + T(650, 450, 'a grain of sand', 's') + T(690, 300, 'microbe', 's') + T(250, 540, 'cyanobacteria', 't'))
put(U, 'term.62', title('Sunlight splits water') + sun(130, 140, 36) + arrow(180, 190, 230, 250).replace('class="o"', 'class="o" style="stroke:#f2a516"')
    + circ(300, 340, 56, '#f26a5a') + dot(300, 340, 5) + circ(248, 410, 32, '#fff') + dot(248, 410, 4) + circ(352, 410, 32, '#fff') + dot(352, 410, 4) + T(300, 500, 'water', 's')
    + arrow(400, 340, 490, 340) + circ(560, 250, 32, '#fff') + dot(560, 250, 4) + circ(560, 430, 32, '#fff') + dot(560, 430, 4) + circ(690, 340, 56, '#f26a5a') + dot(690, 340, 5)
    + T(630, 205, 'hydrogen', 's') + T(630, 485, 'hydrogen', 's') + T(690, 430, 'oxygen', 's'))
put(U, 'term.63', rect(0, 0, 800, 600, '#141a3a', 0, 'stroke="none"') + stars(30) + sun(110, 110, 44) + atom(480, 340, 150, 8) + circ(540, 290, 11, '#ffd84a') + dot(540, 290, 4) + T(600, 230, 'electron', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#141a3a"')
    + ''.join(arrow(180, 160 + 50 * k, 300 + 20 * k, 220 + 70 * k).replace('class="o"', 'class="o" style="stroke:#ffd84a"') for k in range(3)) + ''.join(circ(250 + 30 * k, 170 + 60 * k, 8, '#ffd84a') for k in range(3)) + T(480, 540, 'electron', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#141a3a"') + T(230, 300, 'solar wind', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#141a3a"'))
put(U, 'story.2', rect(0, 0, 800, 600, '#f4e8d0', 0, 'stroke="none"') + rect(0, 440, 800, 160, '#8a6a4a', 0) + rect(200, 380, 400, 60, '#c9ced8', 8) + circ(260, 410, 22, '#2a2f45') + circ(340, 410, 22, '#2a2f45') + path('M280,380 L280,290 Q280,260 320,260 L480,260 Q520,260 520,290 L520,380Z', STEEL) + rect(270, 250, 260, 14, '#8f8f98', 5)
    + rect(385, 215, 30, 40, '#2a2f45', 4) + ''.join(el(400 + 14 * math.sin(k), 190 - 24 * k, 26 + 6 * k, 18, '#fff').replace('class="o"', 'class="o" style="stroke-width:3"') for k in range(5)) + rect(530, 280, 70, 14, '#2a2f45', 6) + T(400, 580, 'steam jets out: the weight lifts', 's'))
put(U, 'story.3', rect(0, 0, 800, 600, '#6b4a2f', 0, 'stroke="none"') + rect(80, 40, 640, 480, '#d6ecf5', 0) + path('M80,360 Q400,300 720,360 L720,520 L80,520Z', '#b99a62') + path('M80,170 L260,90 L400,190 L520,70 L720,200 L720,330 L80,330Z', '#8a93a8') + path('M260,90 L330,150 L240,160Z', '#fff') + path('M520,70 L600,140 L480,150Z', '#fff') + path('M400,190 L440,270 L360,280Z', '#fff')
    + path('M400,300 L480,520 L320,520Z', '#e8f4fa') + thin(80, 280, 720, 280, '#6b4a2f', 14) + rect(80, 40, 640, 480, 'none', 0, 'stroke-width="16"') + rect(90, 540, 200, 40, '#c9ced8', 6) + rect(310, 540, 100, 40, '#c9ced8', 6) + T(540, 575, 'ice cone, then glacier up high', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
