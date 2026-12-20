"""Code-drawn MAPS and globes (batch h443) from Natural Earth (public domain). India and its neighbours use India's own
point of view (ne_10m_admin_0_countries_ind); states come from admin_1 drawn over the whole India outline.
python3 app/build/drawings_py/map_h443.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
from l45_h320 import (Globe, Flat, T, pin, arrowl, thickline, pts, rings_of, mark, label, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE, NIGHT)
from insects_l3 import wrap

GEO = '/tmp/claude-0/s/794424003747/scratchpad/geo/'
GREEN, TAN, SAND, BROWN, W = '#5fae4a', '#e3d3a0', '#ece3c8', '#a0693a', '#ffffff'
out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)

CN = json.load(open(GEO + 'ne_10m_admin_0_countries_ind.geojson'))['features']
IND_RINGS = [r for f in CN if f['properties']['ADM0_A3'] == 'IND' for r in rings_of(f['geometry'])]
ST = {}
for f in json.load(open(GEO + 'ne_10m_admin_1_states_provinces.geojson'))['features']:
    if f['properties']['adm0_a3'] == 'IND': ST[f['properties']['name']] = rings_of(f['geometry'])
def inbox(r, b):
    xs = [p[0] for p in r]; ys = [p[1] for p in r]
    return max(xs) >= b[0] and min(xs) <= b[1] and max(ys) >= b[2] and min(ys) <= b[3]
def pathd(f, rings): return ''.join(f'<path d="{f.path(r)}"/>' for r in rings)

def Fmap(x, y, h, lon0, lon1, lat0, lat1):
    w = h * (lon1 - lon0) * math.cos(math.radians((lat0 + lat1) / 2)) / (lat1 - lat0)
    return Flat(x, y, round(w), h, lon0, lon1, lat0, lat1)
def centred(h, lon0, lon1, lat0, lat1, y=70):
    w = h * (lon1 - lon0) * math.cos(math.radians((lat0 + lat1) / 2)) / (lat1 - lat0)
    return Fmap(round(400 - w / 2), y, h, lon0, lon1, lat0, lat1)

def region(f, land=LAND, sea=OCEAN):
    """land of the whole region from India's view, no borders (coast only)"""
    b = (f.lon0, f.lon1, f.lat0, f.lat1)
    rs = [r for c in CN for r in rings_of(c['geometry']) if inbox(r, b)]
    return (f'<defs><clipPath id="{f.id}"><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}"/></clipPath></defs>'
            f'<rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="{sea}"/><g clip-path="url(#{f.id})">'
            f'<g fill="{land}" stroke="{L.COAST}" stroke-width="1.2" fill-rule="evenodd">{pathd(f, rs)}</g>')
def india(f, fills=None, labels=False):
    """India with its states over the whole outline; neighbours in sand"""
    b = (f.lon0, f.lon1, f.lat0, f.lat1); fills = fills or {}
    nb = [r for c in CN if c['properties']['ADM0_A3'] != 'IND' for r in rings_of(c['geometry']) if inbox(r, b)]
    base = fills.get('_all', LAND)
    s = (f'<defs><clipPath id="{f.id}"><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}"/></clipPath></defs>'
         f'<rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="{OCEAN}"/><g clip-path="url(#{f.id})">'
         f'<g fill="{SAND}" stroke="#b9ad86" stroke-width="1" fill-rule="evenodd">{pathd(f, nb)}</g>'
         f'<g fill="{fills.get("Jammu and Kashmir", base)}" stroke="none" fill-rule="evenodd">{pathd(f, IND_RINGS)}</g>')
    for n, rs in ST.items():
        if n in ('Jammu and Kashmir',) and False: continue
        s += f'<g fill="{fills.get(n, base)}" stroke="#7aa05a" stroke-width="1" fill-rule="evenodd">{pathd(f, rs)}</g>'
    s += f'<g fill="none" stroke="{L.COAST}" stroke-width="2" fill-rule="evenodd">{pathd(f, IND_RINGS)}</g>'
    return s
def fin(f, extra=''): return f.end(extra)

def clock(x, y, r, h, m, face=W):
    a, b = math.radians((h % 12 + m / 60) * 30), math.radians(m * 6)
    ticks = ''.join(f'<line x1="{x+math.sin(k*1.5708)*r*.8:.1f}" y1="{y-math.cos(k*1.5708)*r*.8:.1f}" x2="{x+math.sin(k*1.5708)*r*.93:.1f}" y2="{y-math.cos(k*1.5708)*r*.93:.1f}" stroke="{INK}" stroke-width="3"/>' for k in range(4))
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{face}" stroke="{INK}" stroke-width="4"/>{ticks}'
            f'<line x1="{x}" y1="{y}" x2="{x+math.sin(a)*r*.5:.1f}" y2="{y-math.cos(a)*r*.5:.1f}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
            f'<line x1="{x}" y1="{y}" x2="{x+math.sin(b)*r*.78:.1f}" y2="{y-math.cos(b)*r*.78:.1f}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y}" r="3" fill="{INK}"/>')
def sat(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-34" y="-7" width="22" height="14" fill="#7fb7e6" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="12" y="-7" width="22" height="14" fill="#7fb7e6" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="-12" y="-11" width="24" height="22" rx="3" fill="#f6c744" stroke="{INK}" stroke-width="3.5"/></g>')
def ell(f, lo, la, rlo, rla, col, op=.55, n=40):
    ps = [f.P(lo + rlo * math.cos(2 * math.pi * k / n), la + rla * math.sin(2 * math.pi * k / n)) for k in range(n)]
    return f'<polygon points="{pts(ps)}" fill="{col}" fill-opacity="{op}" stroke="{col}" stroke-width="2"/>'
def spiral(f, lo, la, r0, r1, a0, turns, ccw=True, n=40):
    ps = []
    for k in range(n + 1):
        t = k / n; r = r0 + (r1 - r0) * t; a = a0 + (1 if ccw else -1) * turns * 2 * math.pi * t
        ps.append(f.P(lo + r * math.cos(a) * 1.0, la + r * math.sin(a)))
    return ps
def path_ll(f, ll): return [f.P(*p) for p in ll]
def smooth(ll, n=6):
    """Catmull-Rom through lon/lat points"""
    o = []
    P = [ll[0]] + ll + [ll[-1]]
    for i in range(1, len(P) - 2):
        for k in range(n):
            t = k / n
            o.append(tuple(.5 * (2 * P[i][j] + (-P[i-1][j] + P[i+1][j]) * t + (2*P[i-1][j] - 5*P[i][j] + 4*P[i+1][j] - P[i+2][j]) * t*t + (-P[i-1][j] + 3*P[i][j] - 3*P[i+1][j] + P[i+2][j]) * t**3) for j in (0, 1)))
    o.append(ll[-1]); return o
def parrow(f, ll, col, w=8, dash=None): return arrowl(path_ll(f, smooth(ll)), col, w, dash)

# ---------- globe helpers ----------
def GL(uid, key, title, lat0=15, lon0=0, R=240, layers=None, extra='', cy=320):
    g = Globe(400, cy, R, lat0, lon0)
    put(uid, key, g.full(layers(g) if layers else '') + T(400, 46, title, 't') + (extra(g) if callable(extra) else extra))
    return g
def orbit_globe(uid, key, title, sat_on=True):
    cx, cy, R = 400, 320, 150; rx, ry = 270, 80
    g = Globe(cx, cy, R, 20, 78)
    rot = f'transform="rotate(-22 {cx} {cy})"'
    back = f'<path d="M{cx-rx},{cy} A{rx},{ry} 0 0 1 {cx+rx},{cy}" fill="none" stroke="{ORG}" stroke-width="8" stroke-dasharray="3 12" stroke-linecap="round" {rot}/>'
    front = f'<path d="M{cx-rx},{cy} A{rx},{ry} 0 0 0 {cx+rx},{cy}" fill="none" stroke="{ORG}" stroke-width="8" stroke-dasharray="3 12" stroke-linecap="round" {rot}/>'
    a = math.radians(125); sx, sy = cx + rx * math.cos(a), cy + ry * math.sin(a)
    c, s = math.cos(math.radians(-22)), math.sin(math.radians(-22))
    px, py = cx + (sx - cx) * c - (sy - cy) * s, cy + (sx - cx) * s + (sy - cy) * c
    put(uid, key, back + g.full() + front + (sat(px, py, 1.3) if sat_on else '') + T(400, 46, title, 't'))

# ================= sky: festivals =================
f = Fmap(250, 70, 480, 67, 99, 5.5, 37.5)
fest = [('Baisakhi', 75.3, 30.9, 'Punjab'), ('Bohag Bihu', 93.0, 26.2, 'Assam'), ('Pohela Boishakh', 87.8, 23.2, 'West Bengal'), ('Pongal', 78.6, 11.0, 'Tamil Nadu'), ('Vishu', 76.5, 10.4, 'Kerala')]
sx, sy = 120, 110
thr = ''.join(thickline([(sx, sy), f.P(lo, la)], '#f2a516', 3, '6 6') for _, lo, la, _ in fest)
labs = [('Baisakhi', -10, -16, 'end'), ('Bohag Bihu', 0, -18, 'middle'), ('Pohela Boishakh', 12, 36, 'middle'), ('Pongal', 16, 12, 'start'), ('Vishu', -16, 18, 'end')]
body = india(f, {'_all': '#d7ebb8'}) + fin(f, thr + ''.join(pin(*f.P(lo, la), RED, 8) for _, lo, la, _ in fest)) \
      + ''.join(T(f.P(lo, la)[0] + dx, f.P(lo, la)[1] + dy, n, 's', a) for (n, lo, la, _), (_, dx, dy, a) in zip(fest, labs))
put('sci.sky.sun-moon-stars.L4', 'expl.10', body + L.sun_at(sx, sy).replace('r="40"', 'r="34"') + T(400, 40, 'New-year festivals, one Sun', 't'))

# ================= sound =================
orbit_globe('sci.sound.doppler-and-shock.L4', 'term.37', 'A satellite going round the Earth')
orbit_globe('sci.space-time.relativity.L4', 'term.16', 'A ring-shaped path round the Earth', False)

# ================= space-time dimensions =================
U = 'sci.space-time.dimensions.L4'
GL(U, 'term.41', 'Rings round a globe', 12, layers=lambda g: ''.join(g.lat(la, col=W if la else RED, w=3 if la else 5) for la in range(-75, 76, 15)))
GL(U, 'term.42', 'Lines from pole to pole', 18, 60, layers=lambda g: ''.join(g.lon(lo, col=W, w=2.5) for lo in range(-180, 180, 15)))
f = centred(500, 2, 32, 57, 72, 70)
put(U, 'term.37', region(f, '#cfe5b0') + f.end() + T(400, 40, 'A wiggly coastline', 't'))
# map pin with clock
pinsvg = (f'<path d="M280,520 C220,430 190,390 190,330 A90,90 0 1 1 370,330 C370,390 340,430 280,520Z" fill="{RED}" stroke="{INK}" stroke-width="5"/>'
          f'<circle cx="280" cy="330" r="34" fill="#fff6e0" stroke="{INK}" stroke-width="4"/>') + clock(560, 300, 120, 4, 20)
put(U, 'term.28', pinsvg + T(280, 560, 'Where') + T(560, 460, 'When') + T(400, 46, 'A place and a time', 't'))

# ================= space =================
U = 'sci.space-time.space.L4'
GL(U, 'term.9', 'The Equator cuts the Earth in two halves', 14, layers=lambda g: g.shade(-180, 180, 0, 90, ORG, .4) + g.shade(-180, 180, -90, 0, PURPLE, .35) + g.lat(0, col=RED, w=7),
   extra=lambda g: T(130, 120, 'North half') + T(130, 540, 'South half'))
GL(U, 'term.10', 'The Equator and the two Poles', 14, layers=lambda g: g.lat(0, col=RED, w=7) + mark(g, 0, 90, INK, 9) + (pin(*g.at(0, -90) or (0, 0), INK, 9) if g.at(0, -90) else ''),
   extra=lambda g: T(400, 104, 'North Pole') + T(560, g.at(30, 0)[1] - 14, 'Equator'))
g = Globe(400, 320, 235, 90, 0)
put(U, 'term.11', g.full(''.join(g.lon(lo, col=W, w=3) for lo in range(0, 360, 30)) + g.lat(0, col=RED, w=5)) + pin(400, 320, INK, 8) + T(400, 46, 'Looking down at the top of the Earth', 't') + T(400, 355, 'North Pole') + T(400, 585, 'Equator (red) is the edge'))
g = Globe(400, 330, 225, 32, 42)
tri = g.shade(0, 90, 0, 90, YEL, .5)
edge = lambda a: ''.join(a)
lines = g.lon(0, col=INK, w=4) + g.lon(90, col=INK, w=4) + g.lat(0, col=INK, w=4)
def sq(g, lo, la):
    x, y = g.at(lo, la); return f'<rect x="{x-8:.0f}" y="{y-8:.0f}" width="16" height="16" fill="#fff6e0" stroke="{INK}" stroke-width="3"/>'
put(U, 'expl.3', g.full(tri + lines) + sq(g, 0, 0) + sq(g, 90, 0) + sq(g, 0, 90).replace('', '') if False else
    g.full(tri + lines + sq(g, 4, 3) + sq(g, 86, 3)) + pin(*g.at(0, 90), RED, 8) + T(400, 46, 'A triangle with three square corners', 't')
    + T(400, 585, '90° + 90° + 90° = 270°') + T(*(lambda p: (p[0] - 20, p[1] - 14))(g.at(0, 90)), 'North Pole'))
f = Fmap(100, 55, 520, 67, 99, 5.5, 37.5)
nodes = [(80.27, 13.08), (77.4, 14.9), (81.0, 16.4), (77.2, 18.3), (81.2, 20.0), (77.0, 21.7), (81.2, 23.4), (76.8, 25.1), (80.6, 26.8), (76.6, 28.4), (78.03, 30.32)]
tr = ''.join(f'<polygon points="{pts([f.P(*nodes[i]), f.P(*nodes[i+1]), f.P(*nodes[i+2])])}" fill="{YEL}" fill-opacity=".45" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>' for i in range(len(nodes) - 2))
put(U, 'term.16', india(f) + fin(f, tr + pin(*f.P(*nodes[0]), RED, 8) + pin(*f.P(*nodes[-1]), RED, 8)) + T(f.P(80.3, 13)[0] + 66, f.P(80.3, 13)[1] + 24, 'Chennai') + T(f.P(78, 30.3)[0] + 100, f.P(78, 30.3)[1] + 28, 'Himalaya foothills')
    + T(400, 40, 'A chain of triangles up India', 't'))

# ================= time =================
U = 'sci.space-time.time.L4'
f = centred(500, 67, 99, 5.5, 37.5, 60)
put(U, 'term.10', india(f) + fin(f, clock(*f.P(79.5, 22.5), 62, 10, 10)) + T(400, 40, 'One clock for all of India', 't'))
f = centred(500, 67, 99, 5.5, 37.5, 60)
a, b = f.P(82.5, 30.5), f.P(82.5, 11.0)
put(U, 'term.11', india(f) + fin(f, thickline([(a[0], f.y), (a[0], f.y + f.h)], RED, 5, '10 8') + pin(*f.P(82.6, 25.2), INK, 9) + pin(*f.P(83.2, 17.7), INK, 9))
    + T(f.P(82.6, 25.2)[0] + 16, f.P(82.6, 25.2)[1] - 12, 'Station', 's', 'start') + T(f.P(83.2, 17.7)[0] + 16, f.P(83.2, 17.7)[1] + 6, 'Station', 's', 'start')
    + T(a[0], 590, '82.5°E: the line for India time') + T(400, 40, 'One line, two stations', 't'))
f = Fmap(260, 190, 340, 67, 99, 5.5, 37.5)
phone = f.P(77.2, 28.6); phs = f'<rect x="{phone[0]-12:.0f}" y="{phone[1]-20:.0f}" width="24" height="38" rx="5" fill="#fff6e0" stroke="{INK}" stroke-width="3.5"/>'
sats = [(240, 90), (400, 70), (570, 100)]
ln = ''.join(thickline([s, (phone[0], phone[1] - 18)], BLUE, 3, '5 7') for s in sats)
put(U, 'term.26', india(f) + fin(f) + ln + phs + ''.join(sat(x, y) for x, y in sats) + T(400, 40, 'Satellites tell the phone the time', 't'))
U2 = 'sci.space-time.time.L2'
f = Flat(20, 130, 760, 380, -180, 180, -90, 90)
bands = ''.join(f'<rect x="{f.P(max(-180, 15*k-7.5), 90)[0]:.1f}" y="{f.y}" width="{f.P(min(180, 15*k+7.5), 90)[0]-f.P(max(-180, 15*k-7.5), 90)[0]:.1f}" height="{f.h}" fill="{["#ffd9a8", "#cfe8ff"][k % 2]}" fill-opacity=".5"/>' for k in range(-12, 13))
ck = [(0, 52, 12, 0, 'London'), (-74, 41, 7, 0, 'New York'), (82.5, 22, 17, 30, 'India'), (139.7, 36, 21, 0, 'Tokyo'), (151, -34, 22, 0, 'Sydney')]
cl = ''.join(clock(*f.P(lo, la), 30 if n == 'India' else 24, h, m, '#ffe08a' if n == 'India' else W) for lo, la, h, m, n in ck)
cl += ''.join(T(f.P(lo, la)[0], f.P(lo, la)[1] + (52 if n == 'India' else 44), n) for lo, la, h, m, n in ck if n != 'London') + T(f.P(0, 52)[0], f.P(0, 52)[1] + 44, 'London')
put(U2, 'term.11', f.base() + bands + f.end(cl) + T(400, 70, 'Different times at once', 't') + T(400, 560, 'Each band is one hour of the clock'))
U = 'sci.space-time.relativity.L4'
f = Fmap(200, 90, 490, 60, 100, -5, 30)
boat = f.P(73.5, 11)
bt = (f'<polygon points="{boat[0]-26:.0f},{boat[1]:.0f} {boat[0]+26:.0f},{boat[1]:.0f} {boat[0]+16:.0f},{boat[1]+14:.0f} {boat[0]-16:.0f},{boat[1]+14:.0f}" fill="{BROWN}" stroke="{INK}" stroke-width="3.5"/>'
      f'<line x1="{boat[0]}" y1="{boat[1]}" x2="{boat[0]}" y2="{boat[1]-34}" stroke="{INK}" stroke-width="4"/><rect x="{boat[0]-6}" y="{boat[1]-44}" width="12" height="10" fill="{RED}" stroke="{INK}" stroke-width="3"/>')
ss = [(120, 60), (330, 40), (540, 40), (720, 80)]
put(U, 'expl.12', region(f) + f.end() + ''.join(thickline([s, (boat[0], boat[1] - 44)], BLUE, 3, '5 7') for s in ss) + bt + ''.join(sat(x, y, .9) for x, y in ss) + T(400, 584, 'A ring of satellites above India', 's') + T(boat[0] - 10, boat[1] + 38, 'Boat'))
# ================= big view: perception =================
g = Globe(210, 320, 170, 15, 75)
f = Flat(430, 190, 350, 260, -180, 180, -90, 90)
put('sci.what-is-real.perception-and-reality.L4', 'term.29', g.full() + f.base() + f.end() + T(210, 530, 'Globe') + T(605, 530, 'Flat map') + T(400, 46, 'One Earth, two pictures', 't'))

# ================= climate / weather =================
U = 'sci.weather.climate-change.L4'
GL(U, 'term.5', 'The Equator', 15, layers=lambda g: g.lat(0, col=RED, w=6), extra=lambda g: T(640, g.at(40, 0)[1] - 14, 'Equator'))
GL(U, 'term.6', 'A line every 30 degrees', 12, 0, layers=lambda g: ''.join(g.lat(la, col=W if la else RED, w=3) for la in (-60, -30, 0, 30, 60)),
   extra=lambda g: ''.join(label(g, 38, la, f'{abs(la)}°{"N" if la > 0 else "S" if la < 0 else ""}', 0, -8) for la in (-60, -30, 0, 30, 60)))
g = Globe(400, 320, 235, 90, 0)
flag = f'<line x1="400" y1="320" x2="400" y2="245" stroke="{INK}" stroke-width="5"/><polygon points="400,245 450,262 400,280" fill="{RED}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
put(U, 'term.7', g.full(''.join(g.lon(lo, col=W, w=2) for lo in range(0, 360, 30)) + ''.join(g.lat(la, col=W, w=2) for la in (30, 60))) + flag + T(400, 46, 'The Earth from above the North Pole', 't') + T(400, 345 + 20, 'North Pole'))
f = centred(500, 67, 99, 5.5, 37.5, 60)
cn = f.P(0, 0); ca = f.P(78, 23.44); cb = f.P(99, 23.44)
cl = thickline([(f.x, f.P(0, 23.44)[1]), (f.x + f.w, f.P(0, 23.44)[1])], RED, 4, '10 8')
put(U, 'term.8', india(f) + fin(f, cl) + T(400, 40, 'Tropic of Cancer', 't') + T(f.x + 120, f.P(0, 23.44)[1] - 10, 'Tropic of Cancer', 's', 'start'))
nag = f.P(79.09, 21.15)
put(U, 'term.10', india(f) + fin(f, pin(*nag, RED, 11)) + T(nag[0], nag[1] + 38, 'A town far from the sea') + T(400, 40, 'An inland town', 't'))
arr = ''.join(parrow(f, ll, BLUE, 9) for ll in ([(66, 8), (71, 12), (74, 15)], [(68, 3), (74, 8), (77.5, 10)], [(67, 14), (71, 19), (73.5, 22)]))
put(U, 'term.14', india(f) + fin(f, arr) + T(400, 40, 'Winds from the south-west', 't'))
# regions
reg = {'North': (['Jammu and Kashmir', 'Ladakh', 'Himachal Pradesh', 'Punjab', 'Haryana', 'Delhi', 'Uttarakhand', 'Chandigarh', 'Uttar Pradesh'], '#f6c744', (77.5, 31.2)),
       'West': (['Rajasthan', 'Gujarat', 'Maharashtra', 'Goa', 'Dadra and Nagar Haveli and Daman and Diu'], '#f28c28', (72, 25.2)),
       'Centre': (['Madhya Pradesh', 'Chhattisgarh'], '#e8a2c0', (80, 23.2)),
       'East': (['Bihar', 'Jharkhand', 'Odisha', 'West Bengal'], '#4aa3df', (85.2, 22.2)),
       'North-east': (['Assam', 'Arunachal Pradesh', 'Manipur', 'Meghalaya', 'Mizoram', 'Nagaland', 'Tripura', 'Sikkim'], '#9a7fd1', (93.5, 27.8)),
       'South': (['Andhra Pradesh', 'Telangana', 'Karnataka', 'Kerala', 'Tamil Nadu', 'Puducherry'], '#7fc56a', (77.8, 14.5))}
fills = {s: c for _, (ss_, c, _) in reg.items() for s in ss_}
def regions(f): return india(f, {**fills, '_all': '#cccccc'})
rl = ''.join(T(*f.P(*pos), n, 's') for n, (_, _, pos) in reg.items())
put(U, 'term.19', regions(f) + fin(f) + rl + T(400, 40, 'India in regions', 't'))
def panel(x, h, ll_arrows, title, cols):
    f = Fmap(x, 120, h, 67, 99, 5.5, 37.5)
    return f, india(f) + fin(f, ''.join(parrow(f, ll, c, 8) for ll, c in zip(ll_arrows, cols))) + T(x + f.w / 2, 100, title, 't')
f1, p1 = panel(60, 380, [[(66, 8), (71, 12), (76, 15)], [(68, 3), (74, 8), (77.5, 10)], [(86, 10), (88, 16), (87, 21)]], 'June to September', [BLUE] * 3)
f2, p2 = panel(430, 380, [[(96, 21), (89, 17), (82, 12.6)], [(96, 14), (90, 12), (84, 10.5)]], 'October to December', [ORG] * 2)
put(U, 'expl.6', p1 + p2)
# Pacific
fp = Flat(20, 110, 760, 400, 120, 290, -45, 45, shift=True)
def pacific(uid, key, title, layers, extra=''):
    put(uid, key, fp.base() + fp.end(layers) + T(400, 60, title, 't') + extra)
pl = lambda s, x, y: T(*fp.P(x, y), s, 's')
pacific(U, 'term.16', 'A warm patch off South America', ell(fp, 255, -3, 22, 9, RED, .6), pl('Peru', 282, -12))
U2 = 'sci.weather.natural-events.L4'
pacific(U2, 'term.18', 'A warm patch in the Pacific', ell(fp, 235, 0, 38, 10, RED, .55), pl('Peru', 282, -12))
U3 = 'sci.weather.monsoon-and-oceans.L4'
pacific(U3, 'term.35', 'Warm water spreads east to Peru', ell(fp, 160, 0, 30, 9, RED, .45) + ell(fp, 240, 0, 38, 9, RED, .55) + parrow(fp, [(185, -2), (215, -2), (255, -4)], ORG, 7), pl('Peru', 282, -12))
pacific(U3, 'term.36', 'Cool water in the east', ell(fp, 265, -4, 22, 10, BLUE, .55), pl('Peru', 284, -12))
pacific(U3, 'term.39', 'Warm in the west, cool in the east', ell(fp, 155, 2, 28, 10, RED, .55) + ell(fp, 262, -4, 22, 9, BLUE, .55))
U4 = 'sci.weather.clouds-and-rain.L3'
pacific(U4, 'term.37', 'A warm patch in the Pacific', ell(fp, 235, 0, 38, 10, RED, .55), pl('Peru', 282, -12))
GL('sci.weather.natural-events.L4', 'term.31', 'The warm belt round the Earth', 12, 80, layers=lambda g: g.shade(-180, 180, -25, 25, ORG, .45) + g.lat(0, col=W, w=2))
# bands on globes
U = 'sci.weather.climate-change.L4'
GL(U, 'term.20', 'The hot band round the middle', 12, layers=lambda g: g.shade(-180, 180, -23.44, 23.44, RED, .55) + g.lat(0, col=W, w=2))
GL(U, 'term.21', 'The mild bands', 12, layers=lambda g: g.shade(-180, 180, 23.44, 66.56, GREEN, .55) + g.shade(-180, 180, -66.56, -23.44, GREEN, .55))
g1, g2 = Globe(215, 330, 170, 40, 0), Globe(590, 330, 170, -40, 0)
put(U, 'term.22', g1.full(g1.shade(-180, 180, 66.56, 90, W, .95)) + g2.full(g2.shade(-180, 180, -90, -66.56, W, .95)) + T(400, 46, 'White caps at the top and bottom', 't') + T(215, 540, 'North') + T(590, 540, 'South'))
f = Flat(20, 130, 760, 380, -180, 180, 0, 90)
f = Flat(20, 150, 760, 380, -180, 180, 0, 90)
put(U, 'term.23', f.base() + f.end(f'<rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.P(0,66.56)[1]-f.y:.0f}" fill="{W}" fill-opacity=".92"/>') + T(400, 100, 'The north half, with ice on top', 't') + T(400, f.y + 38, 'Ice'))
g = Globe(400, 320, 235, 18, 30)
bandcols = ['#e8593b', '#f28c28', '#f6c744', '#9ad07a', '#5fae4a', '#4aa3df', '#a8d4f0', '#ffffff']
def blend(g):
    s = ''
    for i, la in enumerate(range(0, 90, 9)): s += g.shade(-180, 180, la, la + 9, bandcols[i % 8], .5, 3) + g.shade(-180, 180, -la - 9, -la, bandcols[i % 8], .5, 3)
    return s
pencil = f'<g transform="translate(620 150) rotate(35)"><rect x="-8" y="-60" width="16" height="90" fill="{YEL}" stroke="{INK}" stroke-width="3.5"/><polygon points="-8,30 8,30 0,52" fill="#f2d2a0" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/></g>'
put(U, 'expl.10', g.full(blend(g) + g.lat(40, col=INK, w=4, dash='4 8')) + pencil + T(400, 46, 'Colours blend: where is the line?', 't'))

# ================= monsoon =================
U = 'sci.weather.monsoon-and-oceans.L4'
f = centred(500, 62, 100, 3, 38, 60)
lab = lambda x, y, s: T(*f.P(x, y), s, 's')
put(U, 'term.0', india(f) + fin(f, parrow(f, [(66, 7), (72, 11), (76, 16)], BLUE, 14) + parrow(f, [(82, 25), (80, 20), (77, 14)], ORG, 14).replace(f'M', 'M')) + T(400, 585, 'Blue: summer, from the sea. Orange: winter, from the land.', 's') + T(400, 40, 'Winds change with the season', 't'))
put(U, 'term.7', india(f) + fin(f, ell(f, 73, 26.5, 8, 5, RED, .12) + ell(f, 73, 26.5, 5, 3, RED, .15) + ell(f, 73, 26.5, 2.4, 1.5, RED, .2) + T(*f.P(73, 26.5), 'L', 't').replace('t"', 't" style="font-size:54px;fill:#e8593b"')) + T(400, 40, 'A low over Rajasthan', 't'))
f = Fmap(100, 80, 480, 40, 110, -45, 30)
H = f.P(75, -28)
put(U, 'term.8', region(f) + f.end(ell(f, 75, -28, 14, 9, BLUE, .15) + ell(f, 75, -28, 8, 5, BLUE, .2) + T(*H, 'H', 't').replace('t"', 't" style="font-size:54px;fill:#4aa3df"')) + T(400, 52, 'A high over the southern Indian Ocean', 't'))
f = Fmap(200, 90, 480, 35, 80, -8, 30)
put(U, 'term.12', region(f) + f.end(parrow(f, [(43, -1), (50, 9), (60, 11), (72, 13)], BLUE, 10)) + T(400, 52, 'Wind from Somalia across the Arabian Sea', 't') + T(*f.P(41, 6), 'Somalia', 's', 'end'))
GL(U, 'term.9', 'The Equator', 15, layers=lambda g: g.lat(0, col=RED, w=7), extra=lambda g: T(640, g.at(40, 0)[1] - 14, 'Equator'))
g = Globe(400, 320, 235, 20, 20)
st = [g.P(20, la) for la in (5, 25, 50)]
cur = [g.P(20 + 26 * math.sin(math.pi / 2 * t) ** 2, 5 + 50 * t) for t in [i / 12 for i in range(13)]]
put(U, 'term.13', g.full(arrowl([(st[0][0] - 40, st[0][1]), (st[2][0] - 40, st[2][1])], INK, 6) + arrowl([(p[0], p[1]) for p in cur], RED, 6)) + T(400, 46, 'Straight, and turned', 't') + T(180, 470, 'Straight path') + T(640, 330, 'Path turned right'))
g = Globe(400, 320, 235, 15, 60)
cloud = lambda x, y: f'<g fill="{W}" stroke="{INK}" stroke-width="3"><circle cx="{x}" cy="{y}" r="16"/><circle cx="{x+16}" cy="{y+4}" r="13"/><circle cx="{x-16}" cy="{y+5}" r="12"/></g>'
put(U, 'term.25', g.full(''.join(cloud(*g.at(lo, 4)[:2]) for lo in range(5, 145, 20) if g.at(lo, 4))) + T(400, 46, 'A line of clouds near the Equator', 't'))
f = centred(500, 62, 100, 3, 38, 60)
gh = [(73.2, 20.5), (73.4, 18.5), (73.7, 16.5), (74.3, 14.5), (75.3, 12.5), (76.2, 11), (76.9, 10), (77.2, 8.6)]
ff = centred(500, 67, 99, 5.5, 37.5, 60)
put(U, 'term.16', india(ff) + fin(ff, thickline([ff.P(*p) for p in gh], BROWN, 14, extra='stroke-opacity=".9"')) + T(*ff.P(66, 14), 'Western Ghats', 's', 'start') + T(400, 40, 'The hills of the west coast', 't'))
put(U, 'term.17', india(ff) + fin(ff, parrow(ff, [(73, 7), (71.6, 12), (71.8, 17), (71.2, 21)], BLUE, 9)) + T(400, 40, 'Wind along the west coast', 't'))
put(U, 'term.18', india(ff) + fin(ff, parrow(ff, [(89, 8), (88, 15), (87, 20), (83, 24.6), (78, 27.8)], BLUE, 9)) + T(400, 40, 'Across the bay, then west along the Ganga', 't'))
put(U, 'term.24', india(ff) + fin(ff, parrow(ff, [(98, 22), (91, 17), (85, 13.5), (81, 12)], ORG, 9)) + T(400, 40, 'Winds from the north-east to Tamil Nadu', 't'))
f = Fmap(200, 80, 480, 35, 80, -10, 30)
put(U, 'term.29', region(f) + f.end(parrow(f, [(41, -2), (47, 5), (51, 11)], BLUE, 10)) + T(400, 52, 'Water flowing along a coast', 't'))
put(U, 'expl.0', india(ff) + fin(ff, parrow(ff, [(66, 8), (71, 12), (75, 16)], BLUE, 12) + parrow(ff, [(86, 26), (82, 20), (79, 14)], ORG, 12)) + T(400, 585, 'Blue: June to September. Orange: October to February.', 's') + T(400, 40, 'Two monsoons', 't'))
f = Fmap(180, 80, 480, 35, 85, -25, 25)
put(U, 'expl.3', region(f) + f.end(parrow(f, [(57, -20), (50, -10), (44, 0), (50, 8), (62, 11), (75.5, 10.5)], BLUE, 9) + ''.join(thickline([(f.P(lo, 4)[0] + dx, f.P(lo, 4)[1] - k * 9) for k in range(4) for dx in [0]][:0] or [(f.P(lo, la)[0], f.P(lo, la)[1]), (f.P(lo, la)[0] + 6, f.P(lo, la)[1] - 18), (f.P(lo, la)[0] - 3, f.P(lo, la)[1] - 32)], '#7fb7e6', 3) for lo, la in [(52, -8), (62, 5), (68, 8), (46, 3)])) + T(400, 46, 'The wind that crosses the sea to Kerala', 't') + T(*f.P(57, -20), 'Mauritius', 's').replace('<text', '<text dy="30"') + T(*f.P(76, 10), 'Kerala', 's', 'start').replace('<text', '<text dx="14" dy="30"'))
# isochrones
iso = [('1 June', [(73, 9.8), (77.4, 10.5)]), ('10 June', [(72.4, 19), (76, 18.8), (80, 18), (85, 20), (90, 22)]), ('15 June', [(70.5, 22.5), (75, 22), (80, 21.7), (85, 24), (91, 25.2)]),
       ('20 June', [(70, 25.5), (76, 25), (81, 25.8), (88, 27), (92, 27.2)]), ('29 June', [(70, 28.7), (76, 29), (81, 29.4), (88, 29.4), (92, 29.2)]), ('8 July', [(69.4, 26), (71.2, 28.4), (73.4, 30.2)])]
isos = ''
for n, ll in iso:
    isos += thickline(path_ll(ff, smooth(ll, 5)), '#1f5fa8', 3.5, '8 6') + T(ff.P(*ll[-1])[0] + 8, ff.P(*ll[-1])[1] + 5, n, 's', 'start').replace('class="s"', 'class="s" style="font-size:16px"')
put(U, 'expl.6', india(ff) + fin(ff, isos + parrow(ff, [(66, 8), (70, 10), (74, 12)], BLUE, 8)) + T(400, 40, 'Average date the rains arrive', 't'))
dry = thickline(path_ll(ff, smooth([(93, 28), (89, 24.5), (87.5, 21.5)])), '#d9a44a', 9)
put(U, 'expl.8', india(ff) + fin(ff, dry + parrow(ff, [(87.5, 21.5), (86, 17.5), (82, 13.6), (80.2, 12.2)], BLUE, 9)) + T(400, 40, 'November: dry wind turns wet over the bay', 't'))
# expl.11
def sea_panel(x, ll, col, title):
    f = Fmap(x, 190, 190, 45, 100, -5, 28)
    return region(f) + f.end(parrow(f, ll, col, 8)) + T(x + f.w / 2, 165, title, 't')
f1 = Fmap(30, 150, 250, 45, 100, -5, 28)
put(U, 'expl.11', sea_panel(40, [(52, 4), (65, 5), (80, 5), (95, 7)], BLUE, 'July') + sea_panel(450, [(95, 6), (80, 4), (65, 4), (52, 5)], ORG, 'January') + T(400, 470, 'The sea flows east in July, west in January', 's'))
f = Fmap(100, 80, 480, 30, 110, -25, 30)
put(U, 'expl.14', region(f) + f.end(ell(f, 50, -2, 14, 10, RED, .45) + ell(f, 98, -3, 10, 8, BLUE, .45) + parrow(f, [(58, 0), (64, 6), (71, 13)], BLUE, 9)) + T(400, 52, 'Warm near Africa, cool near Sumatra', 't') + T(*f.P(50, -2), 'Warm', 's') + T(*f.P(98, -3), 'Cool', 's'))

# ================= weather =================
U = 'sci.weather.weather.L4'
f = centred(500, 62, 100, 3, 38, 60)
Lp, Hp = f.P(78, 26), f.P(88, 11)
puts = lambda ch, p, col: T(p[0], p[1] + 18, ch, 't').replace('t"', 't" style="font-size:54px;fill:%s"' % col)
put(U, 'term.28', india(ff) + fin(ff, ''.join(ell(ff, 78, 26, r, r * .7, RED, .1) for r in (3, 5.5, 8)) + ''.join(ell(ff, 87, 11, r, r * .7, BLUE, .1) for r in (3, 5.5, 8)) + puts('L', ff.P(78, 26), RED) + puts('H', ff.P(87, 11), BLUE)
    + parrow(ff, [(84, 13), (81, 18), (79, 23)], INK, 5) + parrow(ff, [(89, 14), (85, 21), (81, 25)], INK, 5)) + T(400, 40, 'Air goes from High to Low', 't'))
g = Globe(400, 320, 235, 25, 78)
sp = ''.join(arrowl([g.P(78 + (r * math.cos(a)) * 1.0, 24 + r * math.sin(a))[:2] for r, a in [(22 - 17 * t / 20, a0 + 4.0 * t / 20) for t in range(21)]], BLUE, 5) for a0 in (0, 2.1, 4.2))
put(U, 'term.30', g.full(sp) + T(400, 46, 'Air spirals into a low', 't'))
sp2 = ''.join(arrowl(path_ll(ff, [(78 + (9 - 7 * t / 20) * math.cos(a0 + 4.0 * t / 20) * 1.1, 26 + (9 - 7 * t / 20) * math.sin(a0 + 4.0 * t / 20)) for t in range(21)]), BLUE, 5) for a0 in (0.5, 2.6, 4.7))
cl2 = ''.join(cloud(*ff.P(lo, la)) for lo, la in [(75, 30), (83, 29)])
put(U, 'expl.16', india(ff) + fin(ff, sp2 + parrow(ff, [(70, 13), (73, 17), (74.5, 21)], INK, 5, '8 6') + cl2 + ''.join(ell(ff, 78, 26, r, r * .75, RED, .08) for r in (3, 6)) + puts('L', ff.P(78, 26), RED) + puts('H', ff.P(69, 11), BLUE)) + T(400, 40, 'High to Low, spiralling in', 't'))
U = 'sci.weather.clouds-and-rain.L3'
def season(x, h, title, arrows, cols):
    f = Fmap(x, 120, h, 67, 99, 5.5, 37.5)
    return india(f) + fin(f, ''.join(parrow(f, ll, c, 8) for ll, c in zip(arrows, cols))) + T(x + f.w / 2, 100, title, 't')
put(U, 'expl.16', season(60, 380, 'January', [[(80, 24), (79, 17), (77, 11)], [(86, 22), (88, 15)]], [ORG] * 2) + season(430, 380, 'July', [[(66, 8), (71, 12), (75, 17)], [(86, 9), (88, 16), (87.5, 21)]], [BLUE] * 2))

# ================= misc India / world =================
f = centred(500, 67, 99, 5.5, 37.5, 60)
def panelsvg(x, y, w=44): return f'<polygon points="{x-w/2},{y+14} {x+w/2},{y+14} {x+w/2+8},{y-14} {x-w/2+8},{y-14}" fill="#2a4a9a" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/><line x1="{x+4}" y1="{y-14}" x2="{x-4}" y2="{y+14}" stroke="{W}" stroke-width="2"/>'
sp = [('Bhadla', 72.4, 27.5), ('Modhera', 72.13, 23.58), ('Kochi', 76.27, 9.93)]
body = india(f) + fin(f, ''.join(panelsvg(*f.P(lo, la)) for _, lo, la in sp))
body += ''.join(T(f.P(lo, la)[0] - 30, f.P(lo, la)[1] + (6 if n != 'Kochi' else 6), n, 's', 'end') for n, lo, la in sp)
body += f'<circle cx="560" cy="420" r="36" fill="#fff6e0" stroke="{INK}" stroke-width="4"/><circle cx="572" cy="412" r="32" fill="#f4e6b0"/>' + f'<rect x="520" y="480" width="70" height="36" rx="5" fill="{GREEN}" stroke="{INK}" stroke-width="4"/><rect x="590" y="489" width="8" height="18" fill="{INK}"/>'
put('sci.energy.using-the-sun.L3', 'expl.14', body + T(400, 40, 'Where India catches the Sun', 't'))
egg = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="13" ry="17" fill="#fff6e0" stroke="{INK}" stroke-width="3.5"/>'
bone = lambda x, y: f'<g transform="translate({x} {y}) rotate(-30)"><rect x="-26" y="-5" width="52" height="10" fill="#fff6e0" stroke="{INK}" stroke-width="3.5"/><circle cx="-28" cy="-6" r="7" fill="#fff6e0" stroke="{INK}" stroke-width="3.5"/><circle cx="-28" cy="6" r="7" fill="#fff6e0" stroke="{INK}" stroke-width="3.5"/><circle cx="28" cy="-6" r="7" fill="#fff6e0" stroke="{INK}" stroke-width="3.5"/><circle cx="28" cy="6" r="7" fill="#fff6e0" stroke="{INK}" stroke-width="3.5"/></g>'
def coil(x, y):
    p = [(x + (3 + 2.2 * t) * 1.0 * math.cos(t * 1.1) * 2.2 / 2.2 * 1.6, y + (3 + 2.2 * t) * math.sin(t * 1.1) * 1.6) for t in [i * .25 for i in range(30)]]
    return f'<circle cx="{x}" cy="{y}" r="22" fill="#f2d2a0" stroke="{INK}" stroke-width="3.5"/>' + thickline([(x + (2 + 1.45 * t) * math.cos(t * 1.15), y + (2 + 1.45 * t) * math.sin(t * 1.15)) for t in [i * .2 for i in range(40)]], INK, 2.5)
fl = [('Egg: Gujarat', egg, 73.3, 22.9, 36), ('Bone: Madhya Pradesh', bone, 79.9, 23.2, 36), ('Shell: Tamil Nadu', coil, 79.2, 11.2, 36)]
body = india(f) + fin(f, ''.join(fn(*f.P(lo, la)) for _, fn, lo, la, _ in fl))
body += T(f.P(73.3, 22.9)[0] - 20, f.P(73.3, 22.9)[1] + 40, 'Egg', 's', 'end') + T(f.P(79.9, 23.2)[0], f.P(79.9, 23.2)[1] - 24, 'Bone') + T(f.P(79.2, 11.2)[0] + 30, f.P(79.2, 11.2)[1] + 36, 'Shell')
put('sci.evolution.fossils-and-extinction.L2', 'expl.3', body + T(400, 40, 'Fossils found in India', 't'))
# chilli journey
fw = Flat(20, 130, 760, 380, -180, 180, -60, 80)
chilli = f'<g transform="translate(110 200) rotate(25)"><path d="M0,0 C30,-4 56,8 76,34 C54,24 30,16 0,16Z" fill="{RED}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M0,0 L-14,-6 L-12,16 L0,16Z" fill="{GREEN}" stroke="{INK}" stroke-width="4"/></g>'
route = [(-100, 19), (-60, 27), (-25, 34), (-12, 36), (-24, 20), (-24, 5), (-5, -8), (10, -28), (20, -37), (40, -30), (60, -15), (70, 8), (72, 14)]
put('sci.seeds-and-life-cycles.seed-dispersal.L3', 'term.28', fw.base() + fw.end(arrowl(path_ll(fw, smooth(route)), RED, 5)) + T(400, 80, 'From the Americas to India', 't') + T(*fw.P(-100, 8), 'Americas', 's') + T(*fw.P(80, 5), 'India', 's').replace('<text', '<text dy="20"') + chilli.replace('translate(110 200)', 'translate(120 440)'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
