"""Code-drawn MAPS (batch h467) from Natural Earth (public domain): India with its own outline, rivers, coasts.
python3 app/build/drawings_py/map_h467.py <out dir>   writes <unit id>__<slot key>.svg"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map_h443 as M
from map_h443 import GEO, india, region, fin, Fmap, centred, parrow, smooth, ell, path_ll, clock
from l45_h320 import Globe, T, pin, thickline, arrowl, pts, mark, label, INK, OCEAN, LAND, RED, ORG, YEL, BLUE, W
from insects_l3 import wrap
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
RIV = '#1f6fb5'

# ---- Tropic of Cancer
U = 'sci.planet-earth.landforms.L5'
f = centred(500, 67, 99, 5.5, 37.5, 60)
y = f.P(0, 23.44)[1]; xa, xb = f.P(69.2, 0)[0], f.P(93.1, 0)[0]
body = india(f) + fin(f, thickline([(xa, y), (xb, y)], RED, 4, '10 8') + pin(xa, y, RED, 9) + pin(xb, y, RED, 9))
put(U, 'term.8', body + T(xa - 10, y - 16, 'Gujarat', 's', 'start') + T(xb + 4, y - 16, 'Mizoram', 's', 'middle')
    + T(f.P(80, 0)[0], y + 34, 'Tropic of Cancer') + T(400, 40, 'The Tropic of Cancer crosses India', 't'))

# ---- 82.5 E line, Jaipur and Kolkata
U = 'sci.sky.history-of-astronomy.L4'
a = f.P(82.5, 0)[0]
jp, kl = f.P(75.79, 26.91), f.P(88.36, 22.57)
body = india(f) + fin(f, thickline([(a, f.y), (a, f.y + f.h)], RED, 4, '10 8') + clock(jp[0], jp[1], 34, 10, 10) + clock(kl[0], kl[1], 34, 10, 10))
put(U, 'term.12', body + T(jp[0] - 40, jp[1] + 6, 'Jaipur', 's', 'end') + T(kl[0] + 40, kl[1] + 6, 'Kolkata', 's', 'start')
    + T(a, 590, '82.5°E') + T(400, 40, 'One line, one time', 't'))

# ---- rivers of northern India
RF = json.load(open(GEO + 'ne_10m_rivers.geojson'))['features']
def river(fm, names, w, col=RIV):
    s = ''
    for ft in RF:
        n = ft['properties'].get('name') or ''
        if n in names:
            g = ft['geometry']; ls = g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
            for l in ls:
                if any(fm.lon0 - 2 < p[0] < fm.lon1 + 2 and fm.lat0 - 2 < p[1] < fm.lat1 + 2 for p in l):
                    s += f'<path d="{fm.path(l, False)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return s
f = Fmap(120, 70, 480, 66, 98, 20, 37.5)
f = Fmap(round(400 - 480 * 32 * math.cos(math.radians(28.75)) / 17.5 / 2), 70, 480, 66, 98, 20, 37.5)
plain = {s: '#8fcf6a' for s in ['Punjab', 'Haryana', 'Delhi', 'Uttar Pradesh', 'Bihar', 'West Bengal', 'Assam']}
big = ['Ganges', 'Indus', 'Brahmaputra']
small = ['Yamuna', 'Sutlej', 'Chambal', 'Gandak', 'Son', 'Jhelum', 'Chenab', 'Ravi', 'Beas']
fills = {'_all': '#e6d9a8', **plain}
lab = lambda lo, la, s, dx=0, dy=0, an='middle': T(f.P(lo, la)[0] + dx, f.P(lo, la)[1] + dy, s, 's', an)
body = india(f, fills) + fin(f, river(f, small, 2.5) + river(f, big, 5)) + lab(72.5, 33.2, 'Indus', -6, 0, 'end') + lab(80.5, 25.9, 'Ganga', 6, 18, 'start') \
    + lab(92.5, 26.9, 'Brahmaputra', 0, -16) + lab(77.6, 27.3, 'Yamuna', 0, 0, 'end') + lab(84.5, 25.3, 'Son', 6, 22, 'start')
put('sci.water.rivers.L5', 'expl.10', body + T(400, 40, 'Rivers from the Himalaya to the plain', 't'))

# ---- Kanyakumari and the Equator
g = Globe(400, 320, 235, 12, 77)
kk = g.P(77.55, 8.08); eq = g.P(77.55, 0)
body = g.full(g.lat(0, col=RED, w=6, dash='14 10') + thickline([kk[:2], eq[:2]], INK, 4) + mark(g, 77.55, 8.08, RED, 9))
put('sci.weather.wind-and-air.L5', 'term.17', body + T(kk[0] - 18, kk[1] - 14, 'Kanyakumari', 's', 'end') + T(g.P(95, 0)[0], g.P(95, 0)[1] + 34, 'Equator') + T(400, 46, 'India reaches almost to the Equator', 't'))

# ---- monsoon sea lanes
f = Fmap(150, 90, 480, 40, 82, 0, 30)
def ship(x, y, flip=1):
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({flip} 1)"><path d="M-24,0 L24,0 L15,14 L-15,14Z" fill="#a0693a" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<line x1="0" y1="0" x2="0" y2="-34" stroke="{INK}" stroke-width="4"/><polygon points="0,-34 22,-8 0,-8" fill="#fff6e0" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/></g>')
win = [(75.5, 13), (68, 15.5), (60, 17.5), (52, 19)]
sumr = [(53, 12.5), (60, 11), (68, 9.8), (75.5, 9.4)]
body = region(f) + f.end(parrow(f, win, ORG, 8) + parrow(f, sumr, BLUE, 8))
sw, ss = f.P(66, 15.8), f.P(64, 10.3)
body += ship(sw[0], sw[1] - 26, 1) + ship(ss[0], ss[1] + 28, -1)
put('sci.weather.wind-and-air.L5', 'expl.17', body + T(*f.P(60, 20.8), 'Winter, sailing west', 's') + T(*f.P(60, 4.2), 'Summer, sailing east', 's')
    + T(f.P(76.5, 8)[0] + 30, f.P(76.5, 8)[1] + 30, 'Kerala') + T(f.P(49, 24)[0], f.P(49, 24)[1], 'Arabia') + T(400, 50, 'Sailing with the monsoon winds', 't'))

# ---- swell across the Indian Ocean
f = Fmap(round(400 - 480 * 64 * math.cos(math.radians(-18)) / 88 / 2), 70, 480, 38, 102, -62, 26)
fh = f
body = region(f) + f.end(ell(f, 62, -50, 9, 5, RED, .35)
    + ''.join(parrow(f, [(62 + dx * .5, -46), (66 + dx, -30), (70 + dx * .6, -14), (74.5 + dx * .2, 4), (76.2, 8.8)], BLUE, 5) for dx in (-9, 0, 9)))
put('sci.sound.waves.L5', 'story.3', body + T(*f.P(62, -57), 'Far storm', 's') + T(f.P(76.4, 8.5)[0] + 44, f.P(76.4, 8.5)[1] + 40, 'Kerala') + T(*f.P(70, -22), 'Long swell', 's', 'start') + T(400, 50, 'A storm far away, waves at the coast', 't'))

# ---- helpful microbes map
f = centred(500, 67, 99, 5.5, 37.5, 60)
def jar(x, y): return f'<rect x="{x-14}" y="{y-16}" width="28" height="32" rx="6" fill="#e8593b" stroke="{INK}" stroke-width="3.5"/><rect x="{x-11}" y="{y-24}" width="22" height="9" fill="#f6c744" stroke="{INK}" stroke-width="3"/>'
def fish(x, y): return f'<ellipse cx="{x}" cy="{y}" rx="17" ry="9" fill="#9fb4c2" stroke="{INK}" stroke-width="3.5"/><polygon points="{x+14},{y} {x+28},{y-10} {x+28},{y+10}" fill="#9fb4c2" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
def veg(x, y): return f'<line x1="{x-24}" y1="{y-10}" x2="{x+24}" y2="{y-10}" stroke="{INK}" stroke-width="3"/>' + ''.join(f'<ellipse cx="{x+d}" cy="{y+4}" rx="6" ry="13" fill="#5fae4a" stroke="{INK}" stroke-width="3"/>' for d in (-16, 0, 16))
def smoke(x, y): return f'<rect x="{x-20}" y="{y-4}" width="40" height="22" fill="#a0693a" stroke="{INK}" stroke-width="3.5"/>' + thickline([(x-8, y-8), (x-14, y-20), (x-6, y-32)], '#777', 3.5) + thickline([(x+8, y-8), (x+14, y-20), (x+6, y-32)], '#777', 3.5)
items = [(jar, 79.5, 15.8, 'Andhra Pradesh', 0, 44), (fish, 76.4, 10.2, 'Kerala', -26, 40), (veg, 75.0, 33.5, 'Kashmir', 0, 50), (smoke, 94.4, 26.0, 'Nagaland', 0, 46)]
ic = ''.join(fn(*f.P(lo, la)) for fn, lo, la, *_ in items)
lb = ''.join(T(f.P(lo, la)[0] + dx, f.P(lo, la)[1] + dy, n) for _, lo, la, n, dx, dy in items)
put('sci.microorganisms.helpful-microbes.L5', 'expl.12', india(f) + fin(f, ic) + lb + T(400, 40, 'Food kept and made by microbes', 't'))

# ---- heritage
f = Fmap(165, 90, 480, 67, 99, 5.5, 37.5)
mon = [('Golden Temple', 74.88, 31.62), ('Red Fort', 77.24, 28.66), ('Taj Mahal', 78.04, 27.17), ('Khajuraho', 79.92, 24.85), ('Sanchi', 77.74, 23.48),
       ('Victoria', 88.34, 22.54), ('Konark', 86.09, 19.89), ('Gateway', 72.83, 18.92), ('Ajanta', 75.7, 20.55), ('Charminar', 78.47, 17.36),
       ('Hampi', 76.46, 15.34), ('Meenakshi', 78.12, 9.92)]
L = sorted([m for m in mon if m[1] < 78], key=lambda m: -m[2]); R = sorted([m for m in mon if m[1] >= 78], key=lambda m: -m[2])
body = india(f); ov = ''; lt = ''
for side, col in ((L, 'l'), (R, 'r')):
    for i, (n, lo, la) in enumerate(side):
        p = f.P(lo, la); ly = 120 + i * 62 if col == 'l' else 120 + i * 62 + 20
        lx = 155 if col == 'l' else 628
        ov += thickline([(lx + (8 if col == 'l' else -8), ly - 6), p], '#555', 2) + pin(*p, RED, 7)
        lt += T(lx, ly, n, 's', 'end' if col == 'l' else 'start')
put('sci.india.heritage.L5', 'expl.7', body + fin(f, ov) + lt + T(400, 40, 'Monuments of India', 't'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
