"""Code-drawn maps, globes, sky and plan pictures (batch h474). Real places come from Natural Earth (public domain),
India and its neighbours from India's own point of view. Places not in the data are drawn from lat/lon noted in comments.
Schematic ones (plans, tables, sky) need no data.
python3 app/build/drawings_py/map_h474.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
from l45_h320 import (Globe, Flat, T, pin, arrowl, thickline, pts, rings_of, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE, NIGHT)
import map_h443 as M
from map_h443 import Fmap, centred, india, region, fin, ell, spiral, smooth, path_ll, sat, SAND, GREEN, TAN, BROWN, W, ST, CN, IND_RINGS, pathd
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def big(x, y, s, size=60, col=INK, a='middle'):
    return f'<text class="s" x="{x}" y="{y}" text-anchor="{a}" style="font-size:{size}px;font-weight:800;fill:{col}">{s}</text>'
def box(x, y, w, h, fill, rx=6, sw=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def circ(x, y, r, fill, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def fish(x, y, s=1, col='#c9d4dc', rot=0, flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({sx} {s})"><polygon points="-26,0 -44,-13 -44,13" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="0" rx="30" ry="13" fill="{col}" stroke="{INK}" stroke-width="4"/><circle cx="16" cy="-3" r="3" fill="{INK}"/>'
            f'<path d="M-6,-12 Q0,-22 8,-12" fill="{col}" stroke="{INK}" stroke-width="3"/></g>')
def frame(x, y, r=14): return circ(x, y, r, '#fffdf2', 3.5) + f'<circle cx="{x}" cy="{y}" r="{r-5}" fill="none" stroke="#c9b98a" stroke-width="2" stroke-dasharray="2 4"/>'
def Fi(h, lon0, lon1, lat0, lat1, x=None, y=70):
    return centred(h, lon0, lon1, lat0, lat1, y) if x is None else Fmap(x, y, h, lon0, lon1, lat0, lat1)

# ---------- 1. salmon loop: schematic map ----------
def salmon():
    sea = 'M800,330 C720,350 640,400 560,440 C500,480 440,540 400,600 L800,600Z'
    river = [(95, 120), (140, 130), (175, 165)]
    river2 = [(285, 232), (340, 262), (385, 315), (450, 335), (515, 390), (560, 440)]
    gravel = ''.join(f'<circle cx="{95+dx}" cy="{118+dy}" r="5" fill="#b9ad86" stroke="{INK}" stroke-width="2"/>' for dx, dy in [(-24, 8), (-12, 16), (0, 6), (-30, 22), (-6, 26)])
    eggs = ''.join(f'<circle cx="{95+dx}" cy="{118+dy}" r="3.4" fill="{ORG}"/>' for dx, dy in [(-20, 14), (-8, 20), (-14, 8)])
    b = f'<rect x="20" y="70" width="760" height="520" rx="10" fill="{LAND}" stroke="{INK}" stroke-width="4"/>'
    b += '<defs><clipPath id="sal"><rect x="20" y="70" width="760" height="520" rx="10"/></clipPath></defs><g clip-path="url(#sal)">'
    b += f'<path d="{sea}" fill="{OCEAN}" stroke="{INK}" stroke-width="4"/>'
    b += thickline(smooth_pts([(60, 108)] + river + [(230, 215)]), BLUE, 14) + thickline(smooth_pts([(230, 215)] + river2), BLUE, 18)
    b += f'<ellipse cx="230" cy="215" rx="62" ry="40" fill="{BLUE}" stroke="{INK}" stroke-width="4"/>'
    b += gravel + eggs + '</g>'
    # young fish going down, red fish coming back up
    b += fish(228, 215, .5, '#c9d4dc', 10) + fish(405, 320, .55, '#c9d4dc', 40) + fish(650, 500, 1.5, '#d9e2e8', 0, True)
    up = smooth_pts([(700, 450), (600, 450), (545, 425), (500, 385), (445, 352), (395, 330), (350, 290), (310, 262), (300, 235)])
    b += arrowl([(x + 4, y - 20) for x, y in up], RED, 5, '2 10') + fish(470, 340, .75, RED, -30)
    b += arrowl([(120, 160), (175, 190), (185, 200)], '#5a7a9a', 4) if False else ''
    b += T(34, 185, 'Eggs in gravel', 's', 'start') + T(230, 290, 'Lake') + T(480, 280, 'River', 's') + T(640, 560, 'Ocean')
    b += T(400, 52, 'A fish that comes home', 't')
    put('sci.animals.animal-life-cycles.L5', 'expl.5', b)
def smooth_pts(p, n=6): return M.path_ll(type('I', (), {'P': staticmethod(lambda a, b: (a, b))}), smooth(p, n))
salmon()

# ---------- 2. ways to send words ----------
def comms():
    g = Globe(400, 320, 92, 22, 78)
    b = g.full()
    cx, cy = 400, 320
    ends = [(150, 180), (650, 180), (400, 500)]
    for x, y in ends: b = thickline([(x, y), (cx, cy)], ORG, 5, '4 10') + b
    # phone with SMS bubble
    b += box(110, 120, 70, 120, '#e8e4cf', 12) + box(118, 136, 54, 78, '#fffdf2', 3, 3) + circ(145, 227, 4, INK, 2)
    b += poly([(120, 100), (176, 100), (176, 136), (146, 136), (132, 152), (134, 136), (120, 136)], '#ffd84a', 3.5) + T(148, 125, 'SMS', 's')
    # laptop with email
    b += box(590, 120, 120, 76, '#fffdf2', 6) + poly([(574, 202), (726, 202), (712, 226), (588, 226)], '#c9d4dc', 4)
    b += box(618, 140, 64, 40, '#ffd84a', 3, 3) + f'<polyline points="618,142 650,164 682,142" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
    b += T(650, 262, 'Email')
    # fax
    b += poly([(366, 460), (396, 438), (404, 438), (434, 460)], '#fffdf2', 4) + box(350, 470, 100, 54, '#c9d4dc', 8) + box(372, 482, 46, 8, INK, 2, 2) + circ(432, 497, 5, RED, 2)
    b += T(400, 560, 'Fax') + T(145, 270, 'Phone')
    put('sci.community.transport-and-communication.L3', 'expl.9', b)
comms()

# ---------- 3. globe cut at the equator ----------
def halves():
    g = Globe(400, 310, 185, 0, 78)
    one = g.full()
    gap = 26
    b = ('<defs><clipPath id="hn"><rect x="0" y="0" width="800" height="310"/></clipPath><clipPath id="hs"><rect x="0" y="310" width="800" height="300"/></clipPath></defs>'
         f'<g transform="translate(0 {-gap})"><g clip-path="url(#hn)">{one}</g></g>'
         f'<g transform="translate(0 {gap})"><g clip-path="url(#hs)">{one}</g></g>')
    b += thickline([(215, 310 - gap), (585, 310 - gap)], RED, 5) + thickline([(215, 310 + gap), (585, 310 + gap)], RED, 5)
    b += T(400, 52, 'North half', 't') + T(400, 590, 'South half', 't') + T(650, 316, 'Equator', 's')
    b += arrowl([(615, 305), (590, 297)], INK, 3) if False else ''
    put('sci.day-night-seasons.time-zones.L5', 'term.5', b)
halves()

# ---------- 4. biodiversity hotspots ----------
def hotspots():
    f = Flat(20, 100, 760, 355, -180, 180, -65, 90)
    spots = [(-45, -22, 5, 6), (-120, 36, 3, 4), (19, -34, 3, 1.6), (-72, 19, 6, 3), (45, 42, 4, 2), (-50, -14, 6, 8), (-72, -36, 1.5, 6),
             (39, -6, 1.5, 6), (155, -7, 6, 3), (35, -2, 3, 9), (-5, 6, 8, 2.5), (88, 28, 8, 3), (47, 8, 5, 5), (100, 18, 5, 8), (47, 36, 6, 3),
             (137, 36, 4, 5), (47, -19, 3, 6), (-107, 28, 4, 6), (31, -29, 2, 3), (15, 38, 15, 4), (-90, 15, 8, 5), (72, 40, 6, 4), (102, 30, 3, 5),
             (165.5, -21.5, 1.5, 1.5), (172, -42, 3, 5), (-80, 32, 4, 5), (122, 12, 2, 6), (-170, -12, 5, 6), (117, -32, 3, 3), (18, -30, 2, 3),
             (108, 0, 8, 6), (-72, -10, 3, 14), (-79, 3, 2, 8), (122, -3, 5, 4), (76, 11, 1.3, 5), (152, -28, 2, 6)]
    assert len(spots) == 36
    rs = [r for c in CN for r in rings_of(c['geometry'])]
    b = f.base(rs) + f.end(''.join(ell(f, *s, RED, .8, 24) for s in spots))
    # Western Ghats shown larger in a circle
    px, py = f.P(76, 11); cx, cy, R = 620, 400, 62
    b += thickline([(px + 4, py + 6), (cx - R * .7, cy - R * .6)], INK, 3, '4 6') + circ(cx, cy, R, OCEAN, 4)
    strip = [(cx - 14, cy - 40), (cx - 18, cy - 10), (cx - 10, cy + 20), (cx - 2, cy + 44)]
    b += thickline(strip, RED, 26) + thickline([(cx + 36, cy - 44), (cx + 30, cy), (cx + 38, cy + 40)], '#3d6b3a', 3) 
    b += T(cx, cy + R + 30, 'Western Ghats', 's') + T(400, 52, '36 hotspots on Earth', 't')
    put('sci.ecology.biodiversity.L5', 'term.11', b)
hotspots()

# ---------- 5. round table ----------
def table():
    cx, cy = 400, 320
    b = circ(cx, cy, 170, '#e7c88f', 5) + circ(cx, cy, 140, '#f2dba8', 3)
    for k in range(6):
        a = math.radians(k * 60 - 90)
        x, y = cx + 215 * math.cos(a), cy + 215 * math.sin(a)
        b += f'<g transform="translate({x:.1f} {y:.1f}) rotate({k*60})">{box(-34, -26, 68, 52, "#a97a4a", 14)}<rect x="-34" y="-30" width="68" height="14" rx="6" fill="#8a5d33" stroke="{INK}" stroke-width="4"/></g>'
        cxn, cyn = cx + 118 * math.cos(a), cy + 118 * math.sin(a)
        b += f'<g transform="translate({cxn:.1f} {cyn:.1f}) rotate({k*60})">{box(-26, -12, 52, 24, "#fffdf2", 3, 3)}<line x1="-16" y1="0" x2="16" y2="0" stroke="#9aa0b5" stroke-width="3" stroke-linecap="round"/></g>'
    g = Globe(cx, cy, 72, 20, 78)
    b += g.full() + T(400, 44, 'Six chairs, one Earth', 't')
    put('sci.ecology.levels-of-life.L5', 'expl.8', b)
table()

# ---------- 6. gigawatt ----------
def giga():
    f = Fi(470, 67, 98, 6, 37.5, 40, 65)
    b = india(f, {'_all': '#f6e7a0'}) + fin(f)
    b += big(615, 250, '500', 120, RED) + big(615, 330, 'GW', 80) + T(615, 400, '500 000 MW', 's') + T(400, 44, 'India’s power aim', 't')
    put('sci.energy.sources-and-saving.L5', 'term.29', b)
giga()

# ---------- 7. lumpy globe (geoid) ----------
def lumpy():
    cx, cy, R = 400, 320, 215
    g = Globe(cx, cy, R, 5, 78)
    rnd = [.97, .90, .96, .88, .97, .91, .98, .89, .95, .92, .98, .90, .96, .87, .97, .93]
    n = len(rnd); ps = []
    for k in range(120):
        a = 2 * math.pi * k / 120; t = k / 120 * n; i = int(t); u = t - i; u = u * u * (3 - 2 * u)
        r = R * (rnd[i % n] * (1 - u) + rnd[(i + 1) % n] * u) * .98
        ps.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d = 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in ps) + 'Z'
    hx, hy = g.P(78, -2)[:2]
    hole = (f'<radialGradient id="hol"><stop offset="0" stop-color="#1b4fa8" stop-opacity=".95"/><stop offset=".6" stop-color="#2f78d0" stop-opacity=".6"/><stop offset="1" stop-color="#4aa3df" stop-opacity="0"/></radialGradient>'
            f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="70" fill="url(#hol)"/>')
    b = f'<defs><clipPath id="lp"><path d="{d}"/></clipPath>{hole[:hole.index("<circle")]}</defs>'
    b += f'<g clip-path="url(#lp)">{g.full()}{hole[hole.index("<circle"):]}</g><path d="{d}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    b += arrowl([(600, 520), (hx + 28, hy + 14)], INK, 4) + T(640, 556, 'Deep hollow', 's') + T(400, 46, 'Earth’s lumpy gravity', 't')
    put('sci.forces.fields.L4', 'expl.11', b)
lumpy()

# ---------- 8. pinned portraits ----------
def portraits():
    f = Flat(20, 150, 760, 360, -180, 180, -60, 80)
    rs = [r for c in CN for r in rings_of(c['geometry'])]
    places = [('United States', -98, 39, 190), ('Spain', -3.7, 40.3, 320), ('France', 2.3, 46.6, 410), ('Germany', 10.4, 51.1, 500), ('Lithuania', 23.9, 55.2, 590), ('Japan', 138, 36, 700)]
    b = f.base(rs); ex = ''
    fy = 96
    for n, lo, la, fx in places:
        pass
    b += f.end(ex)
    for n, lo, la, fx in places:
        x, y = f.P(lo, la); b += thickline([(fx, fy + 18), (x, y)], '#8a6a3a', 2.5) + pin(x, y, RED, 5) + frame(fx, fy, 22)
    b += thickline([(p[3], fy) for p in places], ORG, 4, '2 9')
    # medal in the corner
    mx, my = 60, 560
    b += poly([(mx - 14, my - 34), (mx - 2, my - 34), (mx + 4, my - 8), (mx - 8, my - 8)], BLUE, 3) + poly([(mx + 14, my - 34), (mx + 2, my - 34), (mx - 4, my - 8), (mx + 8, my - 8)], RED, 3)
    b += circ(mx, my + 8, 20, '#f6c744', 4)
    b += T(400, 44, 'Pioneers around the world', 't')
    put('sci.frontiers.medicine-of-tomorrow.L5', 'expl.12', b)
portraits()

# ---------- 9. freedom struggle: regions joined to one knot ----------
def threads():
    f = Fi(490, 67, 98, 6, 37.5, 20, 75)
    b = india(f, {'_all': '#d7ebb8'})
    spots = [(78.7, 10.4), (76.5, 9.9), (79.6, 17.2), (75.4, 19.6), (71.6, 22.6), (87.6, 23.6), (92.4, 26.6), (95.2, 25.4), (75.2, 31.0)]
    kx, ky = f.P(79.3, 22.3)
    ex = ''.join(thickline([f.P(*s), (kx, ky)], ORG, 3) for s in spots)
    ex += f'<circle cx="{kx:.0f}" cy="{ky:.0f}" r="11" fill="{RED}" stroke="{INK}" stroke-width="4"/>'
    ex += ''.join(frame(*f.P(*s), 13) for s in spots)
    b += fin(f, ex) + T(640, 250, 'Every region,', 't') + T(640, 286, 'one struggle', 't')
    put('sci.india.freedom-struggle.L5', 'expl.20', b)
threads()

# ---------- 10. 1956 and 2024 ----------
def eras():
    s56 = {'Andhra Pradesh': 'Andhra', 'Telangana': 'Andhra', 'Assam': 'Assam', 'Arunachal Pradesh': 'Assam', 'Meghalaya': 'Assam', 'Mizoram': 'Assam', 'Nagaland': 'Assam',
           'Bihar': 'Bihar', 'Jharkhand': 'Bihar', 'Maharashtra': 'Bombay', 'Gujarat': 'Bombay', 'Jammu and Kashmir': 'JK', 'Ladakh': 'JK', 'Kerala': 'Kerala',
           'Madhya Pradesh': 'MP', 'Chhattisgarh': 'MP', 'Tamil Nadu': 'Madras', 'Karnataka': 'Mysore', 'Odisha': 'Orissa', 'Punjab': 'Punjab', 'Haryana': 'Punjab',
           'Rajasthan': 'Rajasthan', 'Uttar Pradesh': 'UP', 'Uttarakhand': 'UP', 'West Bengal': 'WB'}
    def colour(groups):
        vs = {g: {(round(x, 1), round(y, 1)) for n in ms for r in ST[n] for x, y in r} for g, ms in groups.items()}
        pal = ['#f6c744', '#9ad07a', '#f4a98e', '#8fc7ea', '#c9a7e3', '#f2b36b', '#a8dcc8', '#e9c0d8', '#d9d27a', '#7fd0c0']
        col = {}
        for g in sorted(groups, key=lambda g: -len(vs[g])):
            bad = {col[h] for h in col if len(vs[g] & vs[h]) >= 2}
            col[g] = next(c for c in pal if c not in bad)
        return col
    pal = ['#f6c744', '#9ad07a', '#f4a98e', '#8fc7ea', '#c9a7e3', '#f2b36b', '#a8dcc8', '#e9c0d8']
    names = sorted(set(s56.values())); assert len(names) == 14
    g1 = {}
    for k, v in s56.items(): g1.setdefault(v, []).append(k)
    c1 = colour(g1)
    fills1 = {k: c1[v] for k, v in s56.items()}
    for k in ST:
        fills1.setdefault(k, '#ece3c8')
    fills1['_all'] = '#ece3c8'
    uts = {'Andaman and Nicobar', 'Chandigarh', 'Dadra and Nagar Haveli and Daman and Diu', 'Delhi', 'Jammu and Kashmir', 'Ladakh', 'Lakshadweep', 'Puducherry'}
    states = [k for k in ST if k not in uts]; assert len(states) == 28
    c2 = colour({k: [k] for k in states})
    fills2 = dict(c2)
    for k in ST:
        fills2.setdefault(k, '#ece3c8')
    fills2['_all'] = '#ece3c8'
    fa = Fmap(40, 110, 400, 67, 98, 6, 37.5); fb = Fmap(430, 110, 400, 67, 98, 6, 37.5)
    b = india(fa, fills1) + fin(fa) + india(fb, fills2) + fin(fb)
    b += T(fa.x + fa.w / 2, 80, '1956: 14 states', 't') + T(fb.x + fb.w / 2, 80, '2024: 28 states', 't')
    put('sci.india.states-and-features.L5', 'expl.0', b)
eras()

# ---------- 11. houses of India ----------
def house_toda(x, y):
    return (f'<g transform="translate({x} {y})"><path d="M-44,34 L-44,0 A44,40 0 0 1 44,0 L44,34Z" fill="#d9b77a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-30,34 L-30,18 A12,14 0 0 1 -6,18 L-6,34Z" fill="{INK}"/><path d="M-44,0 A44,40 0 0 1 44,0" fill="none" stroke="#8a6a3a" stroke-width="3" stroke-dasharray="6 5"/></g>')
def house_santal(x, y):
    return (f'<g transform="translate({x} {y})">' + poly([(-52, -6), (0, -40), (52, -6)], '#d9b24a', 4) + box(-42, -6, 84, 42, '#e7d2b0', 2)
            + box(-34, 22, 68, 8, RED, 1, 2) + box(-34, 8, 68, 8, '#fffdf2', 1, 2) + box(-8, 12, 16, 24, '#8a5d33', 2, 3) + '</g>')
def house_naga(x, y):
    return (f'<g transform="translate({x} {y})">' + poly([(-60, 34), (-60, 6), (-30, -34), (50, -8), (60, 6), (60, 34)], '#c9a24a', 4)
            + f'<path d="M-60,6 L-30,-34 M-60,6 L60,6" stroke="{INK}" stroke-width="3" fill="none"/>' + box(-12, 16, 22, 18, '#5a3a1a', 2, 3)
            + ''.join(f'<line x1="{px}" y1="6" x2="{px}" y2="34" stroke="{INK}" stroke-width="4"/>' for px in (-40, 30, 46)) + '</g>')
def house_bhil(x, y):
    return (f'<g transform="translate({x} {y})">' + box(-32, -2, 64, 36, '#e0c79a', 3) + poly([(-44, 0), (0, -44), (44, 0)], '#c9a24a', 4)
            + box(-8, 12, 16, 22, '#5a3a1a', 2, 3) + '</g>')
def houses():
    f = Fmap(165, 70, 480, 67, 98, 6, 37.5)
    b = india(f, {'_all': '#d7ebb8'}) + fin(f)
    spec = [('Bhil', 74.0, 22.5, 90, 200, house_bhil), ('Toda', 76.7, 11.4, 90, 430, house_toda), ('Naga', 94.4, 26.0, 720, 170, house_naga), ('Santal', 87.0, 23.6, 720, 400, house_santal)]
    for n, lo, la, hx, hy, fn in spec:
        x, y = f.P(lo, la)
        b += thickline([(x, y), (hx + (45 if hx < 400 else -45), hy)], '#8a6a3a', 2.5, '5 6') + pin(x, y, RED, 7) + fn(hx, hy) + T(hx, hy + 72, n, 's')
    b += T(400, 44, 'Homes of India', 't')
    put('sci.india.unity-in-diversity.L5', 'expl.3', b)
houses()

# ---------- 12. leaf glow and satellite ----------
def glow():
    b = ''
    sx, sy = 90, 120
    b += ''.join(f'<line x1="{sx+math.cos(a)*40:.0f}" y1="{sy+math.sin(a)*40:.0f}" x2="{sx+math.cos(a)*58:.0f}" y2="{sy+math.sin(a)*58:.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 5 for k in range(10)])
    b += circ(sx, sy, 30, '#ffd84a')
    b += thickline([(130, 150), (190, 250)], '#f2a516', 5, '2 12')
    lx, ly = 210, 380
    leaf = f'M{lx-130},{ly+40} C{lx-110},{ly-100} {lx+60},{ly-150} {lx+150},{ly-120} C{lx+130},{ly} {lx+30},{ly+90} {lx-130},{ly+40}Z'
    for w, op in ((34, .12), (24, .18), (14, .3)):
        b += f'<path d="{leaf}" fill="none" stroke="{RED}" stroke-opacity="{op}" stroke-width="{w}" stroke-linejoin="round"/>'
    b += f'<path d="{leaf}" fill="#5fae4a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    b += f'<path d="M{lx-120},{ly+36} C{lx-30},{ly-10} {lx+60},{ly-60} {lx+140},{ly-112}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    b += ''.join(f'<path d="M{lx-70+i*40},{ly+8-i*20} l{20},{-40}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for i in range(3))
    b += T(lx, 500, 'Leaf', 's')
    # satellite and patchwork
    gx, gy, cw, ch = 480, 300, 66, 52
    shades = ['#fbe1d6', '#f7c1ae', '#f2977c', '#e0604a', '#b8301f', '#8c1e12']
    rnd = random.Random(3)
    for r in range(4):
        for c in range(4):
            v = min(5, max(0, int(2.5 + (c - 1.5) * .8 + (r - 1.5) * .5 + rnd.uniform(-1.4, 1.4))))
            b += f'<rect x="{gx+c*cw}" y="{gy+r*ch+(r*0)}" width="{cw-6}" height="{ch-6}" rx="4" fill="{shades[v]}" stroke="{INK}" stroke-width="3"/>'
    b += sat(620, 130, 2.0) + thickline([(590, 168), (520, 296)], '#f2a516', 4, '2 10') + thickline([(650, 168), (720, 296)], '#f2a516', 4, '2 10')
    b += T(620, 80, 'Satellite', 's')
    for i, c in enumerate(shades): b += f'<rect x="{500+i*34}" y="540" width="34" height="22" fill="{c}" stroke="{INK}" stroke-width="2.5"/>'
    b += T(500, 534, 'pale', 's', 'start') + T(704, 534, 'deep red', 's', 'end') + T(400, 44, 'Plants glow, satellites see', 't')
    put('sci.light.living-light.L5', 'expl.15', b)
glow()

# ---------- 13. the whole sky, an egg-shaped map ----------
def cmb(uid, key, seed, words, title):
    cx, cy, rx, ry = 400, 310, 340, 175
    rnd = random.Random(seed)
    b = f'<defs><clipPath id="egg{seed}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath></defs><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#e9e4cf"/><g clip-path="url(#egg{seed})">'
    cols = ['#4aa3df', '#6bb7e8', '#8fc7ea', '#f6c744', '#f28c28', '#f4a98e', '#2f78d0']
    for _ in range(420):
        a, rr = rnd.uniform(0, 2 * math.pi), math.sqrt(rnd.random())
        x, y = cx + rx * rr * math.cos(a), cy + ry * rr * math.sin(a)
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(9, 26):.0f}" fill="{rnd.choice(cols)}" fill-opacity="{rnd.uniform(.35, .7):.2f}"/>'
    b += f'</g><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="5"/>'
    b += box(cx - 120, cy - 28, 240, 56, '#fff6e0', 14, 3) + big(cx, cy + 12, words, 30)
    b += circ(300, 545, 11, '#4aa3df', 3) + T(320, 553, 'cooler', 's', 'start') + circ(470, 545, 11, '#f28c28', 3) + T(490, 553, 'warmer', 's', 'start') + T(400, 54, title, 't')
    put(uid, key, b)
cmb('sci.light.what-is-light.L4', 'expl.14', 11, 'oldest light', 'The whole sky, flattened')
cmb('sci.story-of-universe.dark-matter-and-energy.L5', 'expl.8', 23, 'the oldest light', 'The whole sky, flattened')

# ---------- 14. grid: generators, dial, lamp, turbine ----------
def grid():
    f = Fmap(20, 70, 480, 67, 98, 6, 37.5)
    b = india(f, {'_all': '#f6e7a0'})
    gens = {'Bhakra': (76.4, 31.4), 'Tarapur': (72.7, 19.8), 'Korba': (82.7, 22.4), 'Neyveli': (79.5, 11.6), 'Talcher': (85.2, 21.0), 'Kudankulam': (77.7, 8.2)}
    P = {k: f.P(*v) for k, v in gens.items()}
    mesh = [('Bhakra', 'Tarapur'), ('Bhakra', 'Korba'), ('Tarapur', 'Korba'), ('Tarapur', 'Neyveli'), ('Korba', 'Talcher'), ('Korba', 'Neyveli'), ('Talcher', 'Neyveli'), ('Neyveli', 'Kudankulam')]
    ex = ''.join(thickline([P[a], P[c]], BLUE, 3.5) for a, c in mesh)
    for k, p in P.items():
        if k == 'Kudankulam': continue
        ex += circ(*p, 12, ORG, 3.5) + f'<path d="M{p[0]-7:.0f},{p[1]:.0f} q3.5,-8 7,0 t7,0" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    hx, hy = f.P(75.8, 27.0)
    ex += thickline([(hx, hy + 12), (P['Bhakra'][0] + 40, P['Bhakra'][1] + 120), (P['Tarapur'][0] + 70, P['Tarapur'][1] + 20), (P['Neyveli'][0] - 10, P['Neyveli'][1] - 70), (P['Kudankulam'][0] - 4, P['Kudankulam'][1] - 14)], RED, 4, '8 7') if False else ''
    b += fin(f, ex)
    # house and lamp (on map near Jaipur) and arrow along the wires to a distant turbine
    ax, ay = hx, hy
    b += poly([(ax - 20, ay + 20), (ax - 20, ay + 2), (ax, ay - 12), (ax + 20, ay + 2), (ax + 20, ay + 20)], '#fffdf2', 3.5) + circ(ax, ay + 8, 5, '#ffd84a', 2.5)
    b += ''.join(f'<line x1="{ax+math.cos(a)*10:.0f}" y1="{ay+8+math.sin(a)*10:.0f}" x2="{ax+math.cos(a)*17:.0f}" y2="{ay+8+math.sin(a)*17:.0f}" stroke="#f2a516" stroke-width="2.5"/>' for a in [k * math.pi / 4 for k in range(8)])
    tx, ty = P['Kudankulam']
    path = [(ax + 4, ay + 22), P['Korba'], P['Neyveli'], (tx, ty - 14)]
    b += arrowl(path, RED, 4, '8 7')
    b += thickline([(tx, ty - 12), (tx, ty + 14)], INK, 5) + ''.join(thickline([(tx, ty - 12), (tx + math.cos(a) * 20, ty - 12 + math.sin(a) * 20)], INK, 5) for a in (-1.57, .52, 2.62)) + circ(tx, ty - 12, 4, INK, 2)
    # dial
    dx, dy, r = 625, 200, 95
    b += circ(dx, dy, r, '#fffdf2', 5)
    for k in range(-5, 6):
        a = math.radians(-90 + k * 12)
        b += f'<line x1="{dx+math.cos(a)*(r-6):.1f}" y1="{dy+math.sin(a)*(r-6):.1f}" x2="{dx+math.cos(a)*(r-(20 if k==0 else 14)):.1f}" y2="{dy+math.sin(a)*(r-(20 if k==0 else 14)):.1f}" stroke="{INK}" stroke-width="{4 if k==0 else 2.5}"/>'
    b += thickline([(dx, dy + 30), (dx + 2, dy - 56)], RED, 5) + circ(dx, dy + 30, 7, INK, 2) + big(dx, dy + 78, '50', 34, INK) + T(dx, dy + 128, 'Every generator in step', 's') if False else ''
    b += thickline([(dx, dy + 30), (dx + 2, dy - 56)], RED, 5) + circ(dx, dy + 30, 7, INK, 2) + big(dx, dy + 70, '50', 34) + T(dx, dy + 124, 'one beat for all', 's') + T(400, 44, 'One grid, one beat', 't')
    put('sci.magnets.electricity-from-magnets.L5', 'expl.15', b)
grid()

# ---------- 15. cyclones on a globe ----------
def cyclones():
    g = Globe(380, 320, 235, 0, 82)
    b = g.full() 
    for sgn, la0 in ((1, 17), (-1, -17)):
        for off in (0, math.pi):
            ps = []
            for k in range(41):
                t = k / 40; r = 15 - 13 * t; a = off + sgn * t * 2.2 * math.pi
                lo, la = 87 + r * math.cos(a) * 1.05, la0 + r * math.sin(a)
                ps.append(g.P(lo, la)[:2])
            b += arrowl(ps, RED if sgn > 0 else PURPLE, 6)
        b += circ(*g.P(87, la0)[:2], 6, '#fff6e0', 3)
    b += T(560, 150, 'Anticlockwise', 's', 'start') if False else ''
    b = b.replace('</g><circle', '</g><circle', 1)
    x1, y1 = g.P(87, 30)[:2]; x2, y2 = g.P(87, -30)[:2]
    b += T(712, 130, 'North:', 's') + T(712, 158, 'anticlockwise', 's') + T(712, 500, 'South:', 's') + T(712, 528, 'clockwise', 's') + T(400, 44, 'Spin of the storms', 't')
    put('sci.motion.spinning.L5', 'expl.17', b)
cyclones()

# ---------- 16. Western Ghats strip ----------
GHATS = [(73.5, 21.0), (73.3, 20.0), (73.4, 19.0), (73.6, 18.0), (73.9, 17.0), (74.3, 16.0), (74.4, 15.3), (74.6, 14.5), (75.0, 13.6), (75.5, 12.6), (76.2, 11.5),
         (76.8, 10.5), (77.1, 9.5), (77.3, 8.5), (77.5, 8.1)]  # crest of the range: Tapi 21N, Mahabaleshwar 17.9N, Coorg 12.4N, Nilgiris 11.4N, Anamalai 10.3N, Agasthyamalai 8.6N
def ghats():
    f = Fmap(40, 70, 500, 68, 80.5, 6.5, 22.5)
    sm = smooth(GHATS, 5)
    xy = [f.P(*p) for p in sm]
    b = region(f, '#efe6c4') + thickline(xy, '#4f9a4a', 20)
    for i in range(0, len(xy), 3):
        x, y = xy[i]; b += poly([(x - 9, y + 7), (x, y - 11), (x + 9, y + 7)], '#2f7a3a', 2.5)
    sub = [p for p in sm if 11.0 <= p[1] <= 16.2]
    west = [(lo - .45, la) for lo, la in sub]; east = [(lo + .9, la) for lo, la in sub][::-1]
    ring = [f.P(*p) for p in west + east]
    b += f'<polygon points="{pts(ring)}" fill="{RED}" fill-opacity=".2" stroke="{RED}" stroke-width="6" stroke-dasharray="1 12" stroke-linecap="round" stroke-linejoin="round"/>'
    b += fin(f)
    ex, ey = f.P(75.6, 13.6)
    b += thickline([(ex + 34, ey), (470, 280)], INK, 2.5) + T(470, 280, 'Western Ghats,', 's', 'start') + T(470, 308, 'proposed', 's', 'start') + T(470, 336, 'protected area', 's', 'start')
    b += T(100, 300, 'Arabian Sea') if False else ''
    put('sci.planet-earth.landforms.L5', 'term.41', b)
ghats()

# ---------- 17. stepped hills and the Deccan lava ----------
DECCAN = [(69.7, 22.2), (71.0, 23.3), (73.5, 23.7), (75.5, 24.5), (78.0, 23.5), (80.0, 23.4), (82.0, 22.8), (81.0, 21.0), (79.5, 19.5), (79.0, 18.0), (77.0, 16.5),
          (75.5, 15.5), (74.0, 15.5), (73.2, 16.5), (73.0, 19.0), (72.8, 20.8), (72.0, 21.5), (70.5, 21.0)]  # broad extent of the Deccan Traps, drawn simply
def hills():
    b = box(20, 150, 470, 360, '#cfe8f5', 8) + f'<rect x="24" y="440" width="462" height="66" fill="#9ad07a"/>'
    base = 470
    def hill(cx, ws, h, cols):
        s = ''; y = base
        for i, w in enumerate(ws):
            y -= h; s += f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="{h}" fill="{cols[i % 2]}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
        return s + f'<rect x="{cx-ws[-1]/2}" y="{y-9}" width="{ws[-1]}" height="12" rx="5" fill="#6bbd55" stroke="{INK}" stroke-width="3.5"/>'
    b += hill(330, [150, 120, 92, 66], 40, ['#4b4550', '#6a6270']) + hill(150, [170, 138, 108, 80], 34, ['#4b4550', '#6a6270']) + hill(420, [90, 70, 52], 26, ['#6a6270', '#4b4550'])
    b += hill(250, [210, 170, 130], 22, ['#6a6270', '#4b4550']) if False else ''
    b += T(255, 130, 'Western Ghats: flat tops, many layers', 's') if False else T(255, 540, 'Layers of lava rock', 's')
    f = Fmap(505, 160, 300, 67, 98, 6, 37.5)
    m = india(f, {'_all': '#efe6c4'}) + fin(f, f'<polygon points="{pts([f.P(*p) for p in DECCAN])}" fill="{BROWN}" fill-opacity=".62" stroke="{BROWN}" stroke-width="3"/>')
    b += m + T(f.x + f.w / 2, 148, 'Deccan lava', 's') + T(400, 54, 'Steps of old lava', 't')
    put('sci.planet-earth.rocks.L4', 'expl.4', b)
hills()

# ---------- 18. Himalaya belt, volcano, plate ----------
def flame(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0,-30 C14,-12 18,-2 14,10 C10,22 -10,22 -14,10 C-18,-2 -6,-10 0,-30Z" fill="{ORG}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<path d="M0,-8 C7,0 8,6 5,12 C2,16 -3,16 -5,12 C-7,6 -3,0 0,-8Z" fill="#ffd84a"/></g>')
def quakes():
    f = Fmap(30, 70, 480, 62, 102, 3, 38.5)
    b = india(f, {'_all': '#f0e8c8'})
    belt = [(74.6, 35.2), (77, 34), (79, 31.8), (81, 30.4), (84, 28.8), (87, 27.9), (91, 27.9), (94, 28.8), (96, 29.4)]  # Nanga Parbat, Nanda Devi, Everest, Namcha Barwa
    ex = thickline([f.P(*p) for p in smooth(belt, 5)], RED, 26, extra='stroke-opacity=".5"') if False else ''
    xy = [f.P(*p) for p in smooth(belt, 5)]
    ex = f'<polyline points="{pts(xy)}" fill="none" stroke="{RED}" stroke-opacity=".45" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
    ex += thickline(xy, RED, 4, '10 8')
    ex += arrowl([f.P(77.5, 12.5), f.P(79.5, 22.5)], PURPLE, 9)
    ex += flame(*[v - o for v, o in zip(f.P(93.9, 12.3), (0, 14))], 1.0)
    b += fin(f, ex)
    kx = 560
    b += f'<rect x="{kx}" y="150" width="34" height="18" fill="{RED}" fill-opacity=".5" stroke="{RED}" stroke-width="2"/>' + T(kx + 46, 168, 'Himalaya:', 's', 'start') + T(kx + 46, 194, 'many quakes', 's', 'start')
    b += flame(kx + 17, 300, .8) + T(kx + 46, 296, 'Barren Island:', 's', 'start') + T(kx + 46, 322, 'a volcano', 's', 'start')
    b += arrowl([(kx, 430), (kx + 34, 400)], PURPLE, 7) + T(kx + 46, 410, 'India moves', 's', 'start') + T(kx + 46, 436, 'north', 's', 'start')
    b += T(400, 44, 'Where India shakes', 't')
    put('sci.planet-earth.volcanoes-and-earthquakes.L5', 'expl.1', b)
quakes()

# ---------- 19. NavIC ----------
def navic():
    f = centred(330, 67, 98, 6, 37.5, 230)
    b = india(f, {'_all': '#d7ebb8'}) + fin(f)
    tx = [f.P(lo, la) for lo, la in [(72, 28), (76, 16), (79, 30), (83, 18), (86, 28), (90, 24), (80, 9)]]
    for i, (px, py) in enumerate(tx):
        sx, sy = 120 + i * 93, 150 - 60 * math.sin(math.pi * i / 6)
        b += thickline([(sx, sy + 16), (px, py)], '#f2a516', 3, '3 9') + sat(sx, sy, 1.15)
    b += T(400, 48, 'NavIC: seven satellites', 't') if False else T(400, 48, 'NavIC watches over India', 't')
    put('sci.sky.exploring-space.L5', 'term.19', b)
navic()

# ---------- 20. beam across a star map ----------
def starmap():
    rnd = random.Random(5)
    b = f'<rect x="20" y="70" width="760" height="500" rx="10" fill="{NIGHT}" stroke="{INK}" stroke-width="4"/><defs><clipPath id="sm"><rect x="20" y="70" width="760" height="500" rx="10"/></clipPath></defs><g clip-path="url(#sm)">'
    for k in range(1, 8): b += f'<line x1="{20+k*95}" y1="70" x2="{20+k*95}" y2="570" stroke="#4a5590" stroke-width="1.5"/>'
    for k in range(1, 5): b += f'<line x1="20" y1="{70+k*100}" x2="780" y2="{70+k*100}" stroke="#4a5590" stroke-width="1.5"/>'
    for _ in range(110):
        b += f'<circle cx="{rnd.uniform(30,770):.0f}" cy="{rnd.uniform(80,560):.0f}" r="{rnd.choice([1.5,2,2,3]):.1f}" fill="#fff6e0" fill-opacity="{rnd.uniform(.5,1):.2f}"/>'
    b += '</g>'
    b += thickline([(150, 400), (640, 200)], '#ffd84a', 16, extra='stroke-opacity=".28"') + arrowl([(150, 400), (640, 200)], '#ffe27a', 6)
    b += circ(130, 410, 26, '#ffd84a', 4) + circ(670, 190, 14, '#e8593b', 4)
    b += T(130, 470, 'Sun', 's') + T(670, 150, 'TRAPPIST-1', 's') + box(300, 345, 200, 38, '#fff6e0', 10, 3) + T(400, 372, '40 light-years', 's')
    b += T(400, 48, 'Light crosses the sky map', 't')
    put('sci.sky.other-worlds.L5', 'term.44', b)
starmap()

# ---------- 21. neutron star on a city plan ----------
def cityplan():
    rnd = random.Random(9)
    b = '<defs><clipPath id="cp"><rect x="20" y="70" width="760" height="490" rx="10"/></clipPath></defs>'
    b += f'<rect x="20" y="70" width="760" height="490" rx="10" fill="#f4ecd0" stroke="{INK}" stroke-width="4"/><g clip-path="url(#cp)">'
    cols = ['#e3d3a0', '#c9d9a8', '#e6c6a0', '#d4cbb0', '#b9d3b0']
    for gx in range(20, 780, 80):
        for gy in range(70, 560, 80):
            b += f'<rect x="{gx+8}" y="{gy+8}" width="{rnd.choice([56,64])}" height="{rnd.choice([56,64])}" rx="4" fill="{rnd.choice(cols)}"/>'
    b += '<path d="M110,60 C170,200 80,400 150,570" fill="none" stroke="#8fc7ea" stroke-width="26"/></g>'
    cx, cy, R = 400, 300, 150
    b += circ(cx, cy, R + 14, '#4a5590', 0) .replace('fill="#4a5590"', 'fill="#5a66b0" fill-opacity=".35"') + circ(cx, cy, R, '#39426e', 5)
    b += f'<circle cx="{cx-50}" cy="{cy-55}" r="46" fill="#ffffff" fill-opacity=".18"/>'
    b += arrowl([(cx, cy + 190), (cx - R, cy + 190)], INK, 4) .replace('', '') if False else ''
    b += thickline([(cx - R, cy + R + 28), (cx + R, cy + R + 28)], INK, 4) + thickline([(cx - R, cy + R + 16), (cx - R, cy + R + 40)], INK, 4) + thickline([(cx + R, cy + R + 16), (cx + R, cy + R + 40)], INK, 4)
    b += T(cx, cy + R + 66, '20 km', 't') + T(cx, cy + 8, 'neutron star', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#39426e"')
    b += T(400, 52, 'A star the size of a city', 't')
    put('sci.sky.stars-and-galaxies.L5', 'term.35', b)
cityplan()

# ---------- 22. rings of galaxies ----------
def rings():
    rnd = random.Random(21)
    b = f'<rect x="20" y="70" width="760" height="500" rx="10" fill="{NIGHT}" stroke="{INK}" stroke-width="4"/><defs><clipPath id="rg"><rect x="20" y="70" width="760" height="500" rx="10"/></clipPath></defs><g clip-path="url(#rg)">'
    gal = []
    for _ in range(150):
        x, y = rnd.uniform(30, 770), rnd.uniform(80, 560); gal.append((x, y))
        b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(3,6):.1f}" ry="{rnd.uniform(1.5,3):.1f}" transform="rotate({rnd.randint(0,170)} {x:.0f} {y:.0f})" fill="{rnd.choice(["#fff6e0","#ffe9a8","#bfe3f5"])}"/>'
    R = 105
    cs = [(220, 200), (560, 180), (400, 430), (680, 450), (130, 470)]
    for x, y in cs: b += f'<circle cx="{x}" cy="{y}" r="{R}" fill="none" stroke="#bfe3f5" stroke-opacity=".6" stroke-width="3" stroke-dasharray="3 9" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="5" fill="#ffd84a"/>'
    b += '</g>' + thickline([(400, 430), (400 + R, 430)], '#ffd84a', 4) + T(400, 560, '500 million light-years', 's').replace('class="s"', 'class="s" style="fill:#1f2440"') if False else ''
    b += '</g>' + thickline([(400, 430), (400 + R, 430)], '#ffd84a', 4) + box(250, 508, 300, 40, '#fff6e0', 10, 3) + T(400, 536, '500 million light-years', 's') + T(400, 48, 'Rings of equal size', 't')
    put('sci.sound.sound-moves.L5', 'expl.20', b)
rings()

# ---------- 23. thin water in the air, one metre of rain ----------
def vapour():
    g = Globe(230, 330, 150, 15, 78)
    b = g.full() + f'<circle cx="230" cy="330" r="157" fill="none" stroke="#2f78d0" stroke-width="8"/>'
    b += thickline([(230, 150), (230, 172)], INK, 3) if False else ''
    b += arrowl([(330, 150), (292, 182)], INK, 3) + box(300, 112, 150, 40, '#fff6e0', 10, 3) + T(375, 141, '25 mm', 's')
    b += T(230, 540, 'Water in the air', 's')
    gx, top, bot = 600, 130, 500; h = bot - top
    b += f'<rect x="{gx-26}" y="{top}" width="52" height="{h}" rx="6" fill="#bfe3f5" stroke="{INK}" stroke-width="5"/>'
    for k in range(11):
        y = bot - h * k / 10
        b += f'<line x1="{gx+26}" y1="{y:.0f}" x2="{gx+40}" y2="{y:.0f}" stroke="{INK}" stroke-width="{4 if k in (0,10) else 2.5}"/>'
    y25 = bot - h * .025
    b += f'<line x1="{gx-26}" y1="{y25:.0f}" x2="{gx+26}" y2="{y25:.0f}" stroke="#2f78d0" stroke-width="5"/>'
    b += T(gx + 52, top + 8, '1 m', 's', 'start') + T(gx + 52, bot + 6, '0', 's', 'start') + T(gx, 540, 'Rain in a year', 's') + T(400, 44, 'A little in the air, a lot in a year', 't')
    put('sci.water.water-cycle.L5', 'expl.1', b)
vapour()

# ---------- 24. thermometers feeding one number ----------
def thermo(x, y, s=1, col=RED):
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({s})"><rect x="-5" y="-30" width="10" height="38" rx="5" fill="#fffdf2" stroke="{INK}" stroke-width="3.5"/>'
            f'<circle cx="0" cy="12" r="9" fill="{col}" stroke="{INK}" stroke-width="3.5"/><rect x="-2" y="-12" width="4" height="22" fill="{col}"/></g>')
def ship(x, y):
    return (f'<g transform="translate({x:.0f} {y:.0f})">' + poly([(-18, 0), (18, 0), (11, 11), (-11, 11)], '#fffdf2', 3) + poly([(-2, -2), (-2, -22), (12, -2)], '#ffd84a', 3) + '</g>')
def buoy(x, y):
    return f'<g transform="translate({x:.0f} {y:.0f})">' + thickline([(0, 0), (0, -18)], INK, 3) + circ(0, -20, 4, RED, 2.5) + f'<ellipse cx="0" cy="4" rx="11" ry="7" fill="{ORG}" stroke="{INK}" stroke-width="3"/></g>'
def climate():
    g = Globe(250, 330, 195, 15, 25)
    b = g.full()
    items = [('t', 15, 8), ('t', 30, 42), ('t', 20, -5), ('t', 48, 8), ('s', -25, 38), ('s', 60, -12), ('s', 5, -18), ('b', -30, 5), ('b', 70, 6), ('b', -15, -30)]
    tx, ty = 645, 330
    lines = items_s = ''
    pos = []
    for k, lo, la in items:
        p = g.at(lo, la)
        if p: pos.append((k, p))
    for k, p in pos: lines += thickline([p, (612, 330 + (p[1] - 330) * .3)], '#8a6a3a', 2, '4 6')
    sh = ''
    for k, p in pos:
        sh += thermo(p[0], p[1] - 10, 1.0) if k == 't' else ship(*p) if k == 's' else buoy(*p)
    b += lines + sh
    b += box(615, 130, 60, 260, '#fffdf2', 24) + f'<rect x="637" y="200" width="16" height="190" fill="{RED}"/>' + circ(645, 410, 44, RED, 5)
    b += box(637, 200, 16, 8, RED, 0, 0)
    b += big(645, 100, '15 °C', 38) + T(400, 44, 'Many readings, one number', 't') if False else big(645, 112, '15 °C', 38) + T(400, 44, 'Many readings, one number', 't')
    b += T(250, 560, 'land, ships and buoys', 's')
    put('sci.weather.climate-change.L5', 'expl.0', b)
climate()

# ---------- 25. three small panels ----------
def panels():
    b = ''
    xs = [20, 280, 540]
    for x, t in zip(xs, ('Sea breeze', 'Rain band', 'Himalaya wall')):
        b += box(x, 100, 240, 400, '#fffdf2', 12) + T(x + 120, 80, t, 's')
    # 1: sea breeze
    x = 20
    b += f'<rect x="{x+4}" y="380" width="116" height="116" fill="#9ad07a"/><rect x="{x+120}" y="380" width="116" height="116" fill="{OCEAN}"/>' + thickline([(x + 4, 380), (x + 236, 380)], INK, 3)
    b += sun_small(x + 70, 160) + arrowl([(x + 70, 360), (x + 70, 230)], ORG, 5) + arrowl([(x + 215, 340), (x + 105, 340)], BLUE, 6)
    b += T(x + 62, 448, 'land') + T(x + 178, 448, 'sea')
    # 2: globe with rain band north
    g = Globe(400, 300, 100, 20, 78)
    b += g.full(g.shade(40, 140, 12, 26, '#2f78d0', .55, 2) + g.lat(0, col=INK, w=2.5, dash='5 6')) + T(400, 440, 'north of the Equator', 's') + T(400, 150, 'rain band', 's') if False else ''
    b += g.full(g.shade(40, 140, 12, 26, '#2f78d0', .6, 2) + g.lat(0, col=INK, w=2.5, dash='5 6')) + T(400, 440, 'above India', 's')
    # 3: wall
    x = 540
    b += poly([(x + 60, 480), (x + 120, 230), (x + 180, 480)], '#8d8a99', 4) + poly([(x + 104, 290), (x + 120, 230), (x + 136, 290), (x + 124, 282), (x + 114, 292)], '#ffffff', 3)
    b += arrowl([(x + 10, 420), (x + 70, 340), (x + 108, 300)], BLUE, 6) + arrowl([(x + 230, 250), (x + 190, 300), (x + 180, 380)], PURPLE, 6)
    b += T(x + 58, 450, 'moist', 's') + T(x + 196, 232, 'cold,', 's') + T(x + 196, 256, 'dry', 's')
    b += cloud(x + 50, 280)
    put('sci.weather.clouds-and-rain.L3', 'expl.17', b)
def sun_small(x, y):
    rays = ''.join(f'<line x1="{x+math.cos(a)*28:.0f}" y1="{y+math.sin(a)*28:.0f}" x2="{x+math.cos(a)*40:.0f}" y2="{y+math.sin(a)*40:.0f}" stroke="#f2a516" stroke-width="5" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
    return rays + circ(x, y, 22, '#ffd84a', 4)
def cloud(x, y):
    return f'<g transform="translate({x} {y})"><path d="M-30,0 C-44,0 -44,-20 -26,-20 C-24,-38 6,-40 10,-22 C30,-26 36,0 18,0Z" fill="#fff" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/></g>'
panels()

# ---------- 26. a normal season, two different districts ----------
def districts():
    f = Fmap(30, 80, 470, 67, 98, 6, 37.5)
    b = india(f, {'_all': '#bfe0a0'}) + fin(f)
    mx, my = f.P(79.0, 22.0)
    cx, cy, R = 625, 290, 135
    b += thickline([(mx, my), (cx - 95, cy - 100)], INK, 3) + circ(mx, my, 12, 'none', 4).replace('fill="none"', 'fill="none"')
    b += f'<defs><clipPath id="mg"><circle cx="{cx}" cy="{cy}" r="{R-4}"/></clipPath></defs><circle cx="{cx}" cy="{cy}" r="{R}" fill="#fffdf2"/><g clip-path="url(#mg)">'
    b += f'<path d="M{cx-160},{cy-150} L{cx+8},{cy-150} L{cx-6},{cy-50} L{cx+14},{cy+40} L{cx-4},{cy+150} L{cx-160},{cy+150}Z" fill="#2f78d0"/>'
    b += ''.join(thickline([(cx - 130 + i * 6, cy - 80 + j * 60), (cx - 110 + i * 6, cy - 90 + j * 60), (cx - 90 + i * 6, cy - 80 + j * 60), (cx - 70 + i * 6, cy - 90 + j * 60)], '#bfe3f5', 4) for i in (0, 1) for j in range(4))
    b += f'<path d="M{cx+8},{cy-150} L{cx+160},{cy-150} L{cx+160},{cy+150} L{cx-4},{cy+150} L{cx+14},{cy+40} L{cx-6},{cy-50}Z" fill="#c08a4c"/>'
    for pts_ in ([(cx + 40, cy - 80), (cx + 70, cy - 40), (cx + 60, cy - 10), (cx + 90, cy + 30)], [(cx + 100, cy - 100), (cx + 110, cy - 50), (cx + 135, cy - 20)], [(cx + 50, cy + 60), (cx + 80, cy + 90), (cx + 70, cy + 120)], [(cx + 70, cy - 40), (cx + 110, cy - 30)]):
        b += thickline(pts_, '#5a3a1a', 4)
    b += f'</g><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="8"/>'
    b += thickline([(cx + 106, cy + 106), (cx + 170, cy + 170)], '#8a5d33', 22) + T(cx - 70, 495, 'flood', 's') + T(cx + 70, 495, 'dry', 's') + T(265, 570, 'a normal season overall', 's') if False else ''
    b += thickline([(cx + 106, cy + 106), (cx + 165, cy + 165)], '#8a5d33', 22) + T(cx - 70, 480, 'flood', 's') + T(cx + 70, 480, 'dry', 's') + T(400, 44, 'Normal on the map, not in every district', 't') if False else thickline([(cx + 106, cy + 106), (cx + 165, cy + 165)], '#8a5d33', 22) + T(cx - 70, 480, 'flood', 's') + T(cx + 70, 480, 'dry', 's') + T(400, 44, 'Normal overall, not everywhere', 't')
    put('sci.weather.monsoon-and-oceans.L4', 'expl.16', b)
districts()

# ---------- 27. a cell as a city plan ----------
def cell():
    cx, cy = 400, 320
    b = f'<ellipse cx="{cx}" cy="{cy}" rx="360" ry="240" fill="#f9e9c0" stroke="{INK}" stroke-width="6" stroke-dasharray="14 6"/>'
    # roads (the endoplasmic reticulum)
    b += thickline([(120, 360), (200, 400), (290, 430), (410, 440), (520, 420)], '#c9c2d9', 16) + thickline([(610, 190), (650, 240), (660, 290)], '#c9c2d9', 16)
    # nucleus: town hall
    b += circ(330, 270, 82, '#e3b76a', 5) + circ(330, 270, 30, '#b9803a', 4) + poly([(300, 200), (330, 168), (360, 200)], '#e3b76a', 4)
    # power stations
    for x, y in ((560, 300), (610, 390), (160, 250)):
        b += box(x - 30, y - 10, 60, 40, '#d4cbb0', 3) + box(x + 12, y - 36, 12, 28, '#8a8a98', 2, 3) + circ(x - 8, y + 10, 8, '#ffd84a', 2.5)
    # golgi: post office stack
    for i in range(3): b += f'<rect x="{490-i*6}" y="{172+i*18}" width="{90+i*12}" height="12" rx="6" fill="#e8593b" stroke="{INK}" stroke-width="3"/>'
    # ribosomes: small workshops
    for x, y in ((150, 300), (180, 330), (230, 450), (300, 480), (480, 480), (540, 460), (650, 340), (660, 230)):
        b += poly([(x - 9, y + 8), (x - 9, y - 4), (x, y - 12), (x + 9, y - 4), (x + 9, y + 8)], '#8fc7ea', 2.5)
    # recycling bin
    b += circ(240, 170, 20, '#9ad07a', 4)
    b += T(330, 380, 'Nucleus', 's') + T(560, 350, 'Power', 's') + T(536, 160, 'Post office', 's') + T(262, 522, 'Workshops', 's') + T(240, 140, 'Recycling', 's') + T(400, 44, 'A cell is a busy city', 't')
    put('sci.what-is-life.inside-a-cell.L4', 'expl.0', b)
cell()

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
