"""Code-drawn MAPS, globes and plans (batch h472) from Natural Earth (public domain) and PB2002 plates. India and its
neighbours use India's own point of view (ne_10m_admin_0_countries_ind). Diagrams (globes, sky, plans) need no data.
python3 app/build/drawings_py/map_h472.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
import map_h443 as M
from l45_h320 import Globe, Flat, T, pin, arrowl, thickline, pts, rings_of, mark, label, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE, NIGHT
from map_h443 import Fmap, centred, india, region, pathd, fin, ell, smooth, parrow, clock, W, GREEN, TAN, SAND, BROWN, GEO
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
CREAM, PAPER = '#fff6e0', '#f3e6c4'
SKY, DEEP = '#7fc4ea', '#2b6fa8'

def tx(f, lo, la, s, dx=0, dy=0, a='middle', c='s'): x, y = f.P(lo, la); return T(x + dx, y + dy, s, c, a)
def title(s): return T(400, 40, s, 't')
def rect(x, y, w, h, fill, r=0, sw=4): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def circ(x, y, r, fill, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
def poly(ps, fill, sw=4, op=1): return f'<polygon points="{pts(ps)}" fill="{fill}" fill-opacity="{op}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def ellipse(x, y, rx, ry, fill, sw=4, rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" transform="rotate({rot} {x} {y})"/>'
def river_lines(names, bbox=None):
    o = []
    for ft in json.load(open(GEO + 'ne_10m_rivers.geojson'))['features']:
        if ft['properties'].get('name') in names:
            g = ft['geometry']; o += g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
    return o
def rivers_on(f, lines, col=BLUE, w=3): return ''.join(thickline([f.P(*p) for p in l], col, w) for l in lines)

# Western Ghats: west edge from the coast hills, about 0.55 degrees wide; the Palghat gap is at about 10.8N 76.7E
GH_N = [(73.35, 21.0), (73.3, 20.0), (73.3, 19.0), (73.45, 18.0), (73.8, 16.8), (74.1, 15.8), (74.6, 14.8), (74.9, 13.8), (75.4, 12.8), (75.8, 12.0), (76.2, 11.4), (76.5, 11.0)]
GH_S = [(76.95, 10.5), (77.05, 9.7), (77.25, 8.9), (77.45, 8.3)]
def ghats(f, col='#a0693a', op=.85):
    o = ''
    for seg in (GH_N, GH_S):
        w = [(x, y) for x, y in seg]; e = [(x + .6, y) for x, y in seg][::-1]
        o += f'<polygon points="{pts([f.P(*p) for p in w + e])}" fill="{col}" fill-opacity="{op}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    return o

# ---------- small drawings ----------
def bird(x, y, s=1, col='#e8a23b', flip=1):
    return (f'<g transform="translate({x} {y}) scale({s * flip} {s})">'
            f'<path d="M-60,10 L-100,-6 L-96,24 Z" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<ellipse cx="-8" cy="14" rx="62" ry="36" fill="{col}" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="52" cy="-14" r="26" fill="{col}" stroke="{INK}" stroke-width="4"/>'
            f'<polygon points="74,-20 100,-10 74,-4" fill="#f6c744" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<circle cx="58" cy="-20" r="4.5" fill="{INK}"/>'
            f'<path d="M-30,6 C-20,-50 20,-62 36,-60 C30,-30 20,0 12,28 Z" fill="#c9852a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<line x1="-4" y1="48" x2="-6" y2="68" stroke="{INK}" stroke-width="4"/><line x1="14" y1="48" x2="18" y2="68" stroke="{INK}" stroke-width="4"/></g>')
def sunball(x, y, r=30):
    rays = ''.join(f'<line x1="{x+math.cos(a)*(r+8):.0f}" y1="{y+math.sin(a)*(r+8):.0f}" x2="{x+math.cos(a)*(r+24):.0f}" y2="{y+math.sin(a)*(r+24):.0f}" stroke="#f2a516" stroke-width="5" stroke-linecap="round"/>' for a in [k * math.pi / 6 for k in range(12)])
    return rays + circ(x, y, r, '#ffd84a')
def star(x, y, r=18, fill='#ffd84a', sw=3):
    p = [(x + (r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 5), y - (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 5)) for k in range(10)]
    return poly(p, fill, sw)
def leafshape(x, y, s=1, rot=0, col='#4fae45'):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-26,0 C-14,-26 14,-26 26,0 C14,26 -14,26 -26,0Z" fill="{col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<line x1="-26" y1="0" x2="20" y2="0" stroke="{INK}" stroke-width="2.5"/></g>')
def bubbles(xs, col, r=7): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="2.5"/>' for x, y in xs)
def deer(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><g stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">'
            f'<line x1="-26" y1="14" x2="-28" y2="48" fill="none"/><line x1="-12" y1="16" x2="-12" y2="48"/><line x1="18" y1="16" x2="20" y2="48"/><line x1="30" y1="12" x2="34" y2="48"/>'
            f'<ellipse cx="0" cy="2" rx="40" ry="20" fill="#b9793f"/><path d="M28,-6 L44,-34 L60,-30 L54,-14 L36,6Z" fill="#b9793f"/>'
            f'<ellipse cx="62" cy="-34" rx="14" ry="9" fill="#b9793f" transform="rotate(-20 62 -34)"/>'
            f'<polyline points="52,-40 46,-62 38,-76 M46,-62 54,-78 M58,-42 62,-64 72,-78 M62,-64 56,-80" fill="none"/></g>'
            f'<circle cx="64" cy="-37" r="3" fill="{INK}"/></g>')
def mushroom(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-9,0 L-7,-26 L7,-26 L9,0 Z" fill="#f4ecd6" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<path d="M-34,-24 C-34,-62 34,-62 34,-24 Z" fill="#d6573b" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<circle cx="-12" cy="-40" r="4.5" fill="#fff6e0"/><circle cx="8" cy="-46" r="4" fill="#fff6e0"/><circle cx="18" cy="-34" r="3.5" fill="#fff6e0"/></g>')
def tree(x, y, s=1, col='#2f8f46'):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-5" y="-14" width="10" height="26" fill="#8a5a2b" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="0" cy="-30" r="22" fill="{col}" stroke="{INK}" stroke-width="3.5"/></g>')
def camel(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">'
            f'<g fill="none"><line x1="-30" y1="14" x2="-32" y2="52"/><line x1="-16" y1="16" x2="-16" y2="52"/><line x1="22" y1="16" x2="24" y2="52"/><line x1="36" y1="12" x2="40" y2="52"/></g>'
            f'<path d="M-46,4 C-46,-20 -34,-24 -26,-14 C-22,-30 -6,-30 -2,-12 C8,-4 30,-2 40,-12 L52,-40 L50,-54 L66,-56 L72,-46 L56,-40 L54,-8 C44,14 -10,22 -46,4Z" fill="#d9a85a"/>'
            f'<circle cx="62" cy="-50" r="2.6" fill="{INK}"/></g>')
def pictog(x, y, s, col, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{col}</g>'
def cloud(x, y, s=1, col='#e6eef5'):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50,20 C-72,20 -72,-8 -48,-8 C-48,-36 -8,-44 4,-20 C24,-34 56,-20 48,6 C66,8 62,30 44,30 L-44,30 C-48,30 -50,24 -50,20Z" fill="{col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/></g>')
def bolt(x, y, s=1): return f'<polygon points="{pts([(x+8*s,y),(x-12*s,y+26*s),(x,y+26*s),(x-8*s,y+52*s),(x+16*s,y+20*s),(x+4*s,y+20*s)])}" fill="#ffd84a" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
def ship(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-44,0 L44,0 L30,22 L-30,22 Z" fill="{BROWN}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<line x1="0" y1="0" x2="0" y2="-62" stroke="{INK}" stroke-width="4"/><path d="M4,-60 L40,-14 L4,-14Z" fill="#fff" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<path d="M-4,-52 L-32,-14 L-4,-14Z" fill="#fff" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/></g>')
def plane(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round" fill="#e9eef4">'
            f'<path d="M-44,-6 L-14,-6 L-34,-34 L-22,-34 L12,-6 L40,-6 C52,-6 52,6 40,6 L12,6 L-22,34 L-34,34 L-14,6 L-44,6 L-52,-8Z"/></g>')
def mosq(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
            f'<g fill="none"><line x1="-6" y1="8" x2="-22" y2="34"/><line x1="0" y1="8" x2="-2" y2="38"/><line x1="8" y1="8" x2="20" y2="34"/></g>'
            f'<ellipse cx="-30" cy="-14" rx="26" ry="9" fill="#dbe9f4" transform="rotate(-25 -30 -14)"/><ellipse cx="-4" cy="-24" rx="26" ry="9" fill="#dbe9f4" transform="rotate(-70 -4 -24)"/>'
            f'<ellipse cx="0" cy="0" rx="22" ry="9" fill="#6b5b53"/><circle cx="26" cy="0" r="8" fill="#6b5b53"/><line x1="33" y1="2" x2="52" y2="12" fill="none"/></g>')
def rbc(x, y, r, sickle=False):
    if not sickle: return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r}" fill="#d9343c" stroke="{INK}" stroke-width="3.5"/><ellipse cx="{x}" cy="{y}" rx="{r*.42}" ry="{r*.42}" fill="#b9222b"/>'
    return f'<path d="M{x-r*1.2},{y-r*.2} C{x-r*.4},{y-r*1.3} {x+r*.8},{y-r*1.2} {x+r*1.3},{y+r*.9} C{x+r*.5},{y-r*.2} {x-r*.3},{y-r*.3} {x-r*1.2},{y-r*.2}Z" fill="#d9343c" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'

def dipole(cx, cy, R, col=PURPLE, Ls=(1.5, 2.0), w=3.5):
    o = ''
    for Lk in Ls:
        for sgn in (-1, 1):
            ps = []
            for k in range(-80, 81, 4):
                la = math.radians(k); r = Lk * math.cos(la) ** 2
                if r >= 1.0: ps.append((cx + sgn * R * r * math.cos(la), cy - R * r * math.sin(la)))
            if len(ps) > 2: o += thickline(ps, col, w)
    return o
def wavy(x, y, n=3, col='#7a8fa0'):
    return ''.join(thickline([(x + dx + 10 * math.sin(k / 1.6 + i), y + 8 - k * 5) for k in range(0, 13)] if False else [(x + 28 * i - 28 + 9 * math.sin(k / 1.5 + i), y + 24 - k * 5) for k in range(0, 11)], col, 4) for i in range(n) for dx in (0,))

# ---- 1. migration: how a bird finds its way
g = Globe(672, 330, 52, 15, 78)
body = bird(400, 320, 1)
body += sunball(120, 110) + T(120, 190, 'Sun')
body += star(680, 108, 26) + star(620, 70, 12) + star(735, 70, 11) + T(680, 178, 'Stars')
body += f'<path d="M50,310 C40,270 100,255 140,275 C190,265 200,320 160,345 C120,370 60,360 50,310Z" fill="{SKY}" stroke="{INK}" stroke-width="4"/>' + cloud(95, 305, .5, '#fff') + T(118, 410, 'Blue sky')
body += g.full(g.lat(0, col='#ffffff', w=2)) + dipole(672, 330, 52) + T(672, 430, 'Earth’s magnet')
body += wavy(120, 520, 3) + T(120, 575, 'Smell')
body += poly([(600, 560), (665, 470), (690, 500), (715, 460), (770, 560)], '#8aa86a') + T(685, 590, 'Hill')
for (x, y) in ((190, 160), (610, 150), (205, 318), (580, 330), (200, 480), (590, 470)):
    pass
for a, b in (((330, 270), (185, 160)), ((470, 265), (600, 150)), ((300, 320), (215, 322)), ((505, 322), (618, 330)), ((340, 372), (200, 480)), ((460, 372), (600, 490))):
    body += arrowl([a, b], INK, 4, '2 8')
put('sci.animal-behaviour.migration.L5', 'expl.0', title('How a bird finds its way') + body)

# ---- 2. goitre valley: schematic plan
body = f'<rect x="30" y="70" width="520" height="500" rx="10" fill="#e8f0d2" stroke="{INK}" stroke-width="4"/>'
def ridge(x, y, w, h): return poly([(x, y + h), (x + w * .3, y + h * .3), (x + w * .5, y + h * .6), (x + w * .75, y), (x + w, y + h)], '#b9a98a', 3.5)
body += ''.join(ridge(40 + i * 62, 80 + (i % 2) * 14, 90, 60) for i in range(0, 4)) + ''.join(ridge(230 + i * 68, 80 + (i % 2) * 14, 90, 60) for i in range(0, 4))
body += ''.join(ridge(40 + i * 62, 500 + (i % 2) * 8, 90, 60) for i in range(0, 4)) + ''.join(ridge(230 + i * 68, 500 + (i % 2) * 8, 90, 60) for i in range(0, 4))
body += thickline([(290, 150), (270, 220), (300, 290), (275, 360), (300, 430), (280, 500)], BLUE, 12)
def village(x, y):
    return ''.join(rect(x + dx, y + dy, 30, 24, '#f5e1b8', 0, 3) + poly([(x + dx - 4, y + dy), (x + dx + 15, y + dy - 16), (x + dx + 34, y + dy)], '#c0553d', 3) for dx, dy in ((0, 0), (44, 12), (16, 40)))
def sack(x, y, col, txt):
    return (f'<path d="M{x-24},{y-30} C{x-30},{y-6} {x-30},{y+22} {x-20},{y+34} L{x+20},{y+34} C{x+30},{y+22} {x+30},{y-6} {x+24},{y-30} L{x+10},{y-36} L{x-10},{y-36} Z" fill="{col}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>')
body += village(70, 190) + village(380, 380)
body += sack(190, 215, '#fff', '') + sack(222, 235, '#fff', '') + T(205, 290, 'iodised salt', 's') 
body += sack(436, 420, '#e0cfa6', '') + sack(468, 440, '#e0cfa6', '') + T(452, 500, 'plain sacks', 's')
body += circ(95, 175, 0, 'none', 0)
# neck with thyroid
nx = 670
body += f'<path d="M{nx-52},120 L{nx-52},330 C{nx-52},380 {nx-130},380 {nx-130},430 L{nx-130},520 L{nx+130},520 L{nx+130},430 C{nx+130},380 {nx+52},380 {nx+52},330 L{nx+52},120Z" fill="#e8b98f" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
body += f'<path d="M{nx-52},120 C{nx-30},150 {nx+30},150 {nx+52},120" fill="none" stroke="{INK}" stroke-width="4"/>'
body += f'<path d="M{nx-22},235 L{nx-22},360" stroke="{INK}" stroke-width="3" fill="none" stroke-dasharray="3 8"/>'
body += f'<path d="M{nx},260 C{nx-30},218 {nx-84},232 {nx-82},276 C{nx-80},330 {nx-30},334 {nx},296 C{nx+30},334 {nx+80},330 {nx+82},276 C{nx+84},232 {nx+30},218 {nx},260Z" fill="#c9507f" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
body += T(nx, 565, 'swollen thyroid') + T(nx, 100, 'neck')
for xx, yy in ((190, 150),):
    pass
body += arrowl([(405, 320), (210, 262)], INK, 3, '2 7') if False else ''
put('sci.body.messages-in-the-body.L5', 'expl.5', title('Two villages in a Himalayan valley') + body)

# ---- 3. day and night globe
cx, cy, R = 400, 330, 215
g = Globe(cx, cy, R, 18, 78)
night = f'<path d="M{cx},{cy-R} A{R},{R} 0 0 1 {cx},{cy+R} Z" fill="{NIGHT}" fill-opacity=".62"/>'
body = sunball(70, 330, 34) + g.full(night + f'<line x1="{cx}" y1="{cy-R}" x2="{cx}" y2="{cy+R}" stroke="{INK}" stroke-width="3" stroke-dasharray="8 8"/>')
lit = [(310, 250, -20), (270, 350, 15), (330, 430, 30), (350, 180, 10)]
body += ''.join(leafshape(x, y, 1.1, r) for x, y, r in lit)
body += bubbles([(286, 214), (372, 214), (300, 306), (250, 310), (350, 392), (360, 466), (306, 468), (386, 206)], '#bfe6ff', 8)
dark = [(500, 200, 20), (560, 270, -10), (520, 450, 25)]
body += ''.join(leafshape(x, y, 1.1, r, '#2e6b3a') for x, y, r in dark) + deer(470, 380, .9) + mushroom(555, 405, 1.1)
body += bubbles([(540, 170), (470, 230), (595, 232), (610, 300), (440, 330), (590, 352), (520, 482), (576, 464), (470, 440)], '#b9a3c9', 8)
body += circ(180, 578, 9, '#bfe6ff', 3) + T(198, 586, 'oxygen out', 's', 'start') + circ(400, 578, 9, '#b9a3c9', 3) + T(418, 586, 'carbon dioxide out', 's', 'start')
body += T(310, 110, 'Day', 't') + T(530, 110, 'Night', 't')
put('sci.day-night-seasons.day-and-night.L5', 'expl.16', body)

# ---- 4. Earth's bulge and India's drift
ex, ey, erx, ery = 230, 320, 175, 135
body = f'<circle cx="{ex}" cy="{ey}" r="{(erx+ery)//2}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="4 8"/>'
body += f'<ellipse cx="{ex}" cy="{ey}" rx="{erx}" ry="{ery}" fill="{OCEAN}" stroke="{INK}" stroke-width="4"/>'
body += f'<path d="M{ex-erx+4},{ey-12} A{erx},{ery} 0 0 1 {ex+erx-4},{ey-12} L{ex+erx-4},{ey+12} A{erx},{ery} 0 0 0 {ex-erx+4},{ey+12}Z" fill="{ORG}" fill-opacity=".45"/>'
body += f'<line x1="{ex}" y1="{ey-ery-26}" x2="{ex}" y2="{ey+ery+26}" stroke="{INK}" stroke-width="3.5"/>'
body += f'<line x1="{ex-erx}" y1="{ey}" x2="{ex+erx}" y2="{ey}" stroke="{RED}" stroke-width="3.5" stroke-dasharray="8 6"/>'
body += T(ex, ey + ery + 62, 'Earth’s bulge, made larger') + T(ex + erx - 8, ey - 22, 'bulge', 's', 'end') + T(ex, ey - ery - 36, 'axis', 's')
f = Fmap(470, 130, 330, 67, 99, 5.5, 37.5)
a0, a1 = f.P(77.2, 12), f.P(84.5, 22)
body += india(f, {'_all': '#d7ebb8'}) + fin(f, arrowl([a0, a1], RED, 8)) + tx(f, 84, 9.5, 'about 5 cm', 0, 0, 'start') + tx(f, 84, 9.5, 'a year', 0, 26, 'start')
put('sci.day-night-seasons.time-zones.L5', 'expl.18', body)

def turbine(x, y, s=1, rot=0):
    h = 50 * s; o = f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-h}" stroke="{INK}" stroke-width="{max(2, 3*s):.1f}" stroke-linecap="round"/>'
    for k in range(3):
        a = math.radians(rot + 120 * k - 90); o += f'<line x1="{x}" y1="{y-h}" x2="{x+h*.62*math.cos(a):.1f}" y2="{y-h+h*.62*math.sin(a):.1f}" stroke="{INK}" stroke-width="{max(2, 3*s):.1f}" stroke-linecap="round"/>'
    return o + f'<circle cx="{x}" cy="{y-h}" r="{3*s+1:.1f}" fill="{INK}"/>'
def monkey(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M-24,40 C-70,50 -90,0 -70,-30 C-60,-48 -40,-40 -46,-26 C-52,-10 -44,12 -20,24" fill="none" stroke-width="10"/>'
            f'<circle cx="-68" cy="-34" r="12" fill="#d8d2c4"/>'
            f'<ellipse cx="0" cy="0" rx="34" ry="46" fill="#3a3030"/><path d="M-20,-4 C-10,30 20,30 26,-4" fill="#4d4040" stroke="none"/>'
            f'<line x1="-14" y1="40" x2="-26" y2="62" stroke-width="9"/><line x1="16" y1="40" x2="30" y2="62" stroke-width="9"/>'
            f'<path d="M24,-24 C48,-10 52,14 40,30" fill="none" stroke-width="9"/>'
            f'<circle cx="0" cy="-62" r="34" fill="#c9c4b6"/><circle cx="0" cy="-60" r="20" fill="#5a4640"/><ellipse cx="0" cy="-52" rx="9" ry="6" fill="#7a6258" stroke-width="2.5"/>'
            f'<circle cx="-7" cy="-66" r="3" fill="#fff6e0" stroke-width="1"/><circle cx="7" cy="-66" r="3" fill="#fff6e0" stroke-width="1"/></g>')

# ---- 5. biodiversity hotspots
HOT = [(-72, -10), (-90, 15), (-72, 19), (-45, -22), (-50, -14), (-71, -35), (-78, 3), (-120, 36), (47, -19), (-5, 6), (19, -34), (18, -30), (31, -28), (35, 0), (47, 8), (39, -6),
       (15, 38), (44, 42), (50, 36), (72, 40), (87, 28), (75, 13), (99, 20), (108, 2), (122, -3), (122, 13), (102, 29), (137, 36), (158, -8), (165, -21.5), (172, -42), (117, -32),
       (-150, -17), (-106, 28), (-85, 32), (152, -30)]
assert len(HOT) == 36
f = Flat(20, 90, 760, 420, -180, 180, -70, 80)
glow = ''.join(f'<circle cx="{f.P(*p)[0]:.1f}" cy="{f.P(*p)[1]:.1f}" r="15" fill="{RED}" fill-opacity=".28"/><circle cx="{f.P(*p)[0]:.1f}" cy="{f.P(*p)[1]:.1f}" r="8" fill="{RED}" fill-opacity=".9" stroke="#ffd0c0" stroke-width="1.5"/>' for p in HOT)
mx, my = f.P(75, 13)
lens = f'<line x1="{mx+27:.0f}" y1="{my+27:.0f}" x2="{mx+66:.0f}" y2="{my+66:.0f}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="{mx:.0f}" cy="{my:.0f}" r="38" fill="#ffffff" fill-opacity=".35" stroke="{INK}" stroke-width="6"/>'
put('sci.ecology.biodiversity.L5', 'expl.4', f.base() + f.end(glow) + lens + title('36 places where life is richest') + T(mx + 34, my - 48, 'Western Ghats', 's', 'start'))

# ---- 6. Palghat gap and wind
f = Fmap(30, 70, 470, 72.5, 80.5, 7, 14.5)
gp = f.P(76.7, 10.8)
flow = ''.join(parrow(f, ll, BLUE, 7) for ll in ([(74.0, 12.6), (75.6, 11.4), (76.7, 10.9), (78.4, 11.2), (79.6, 11.8)], [(74.0, 10.9), (75.6, 10.8), (76.7, 10.8), (78.6, 10.7), (79.8, 10.7)], [(74.0, 9.3), (75.6, 10.2), (76.7, 10.7), (78.4, 10.2), (79.6, 9.6)]))
tur = ''.join(turbine(*f.P(lo, la), .5 + .12 * k, 18 * k) for k, (lo, la) in enumerate([(77.55, 11.5), (77.85, 11.25), (77.55, 10.3), (77.85, 10.05), (78.1, 10.8)]))
body = region(f, '#d7ebb8') + f.end(ghats(f) + flow + tur) + title('Wind through a gap in the hills')
body += tx(f, 75.2, 13.2, 'Western Ghats', -34, -10, 'end') + tx(f, 76.7, 10.8, 'gap', 0, 40)
gx, gy, gw, gh = 560, 150, 210, 250
body += f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy+gh}" stroke="{INK}" stroke-width="4"/><line x1="{gx}" y1="{gy+gh}" x2="{gx+gw}" y2="{gy+gh}" stroke="{INK}" stroke-width="4"/>'
body += thickline([(gx + gw * t, gy + gh - gh * t ** 3) for t in [k / 24 for k in range(25)]], RED, 6)
body += T(gx + gw / 2, gy + gh + 34, 'wind speed') + f'<text class="s" transform="translate({gx-14} {gy+gh/2}) rotate(-90)" text-anchor="middle">power</text>' + T(gx + gw / 2 - 12, gy - 20, '2× wind = 8× power')
put('sci.energy.sources-and-saving.L4', 'expl.10', body)

# ---- 7. sickle cell and malaria
f = Fmap(30, 70, 500, 67, 99, 5.5, 37.5)
cen = {s: '#f6a85a' for s in ('Madhya Pradesh', 'Chhattisgarh', 'Odisha', 'Maharashtra')}
nx, ny = f.P(76.7, 11.4)
body = india(f, {'_all': '#d7ebb8', **cen}) + fin(f, f'<circle cx="{nx:.0f}" cy="{ny:.0f}" r="13" fill="#f6a85a" stroke="{INK}" stroke-width="3.5"/>') + tx(f, 75.6, 11.2, 'Nilgiris', 0, 4, 'end')
body += tx(f, 80, 22, 'Central India', 0, 0)
body += rbc(630, 190, 44) + T(630, 270, 'round') + rbc(640, 360, 44, True) + T(640, 440, 'curved') + mosq(640, 520, 1.5) + T(640, 580, 'Mosquito') if False else ''
body += rbc(630, 170, 44) + T(630, 250, 'round') + rbc(638, 340, 44, True) + T(638, 420, 'curved') + mosq(630, 500, 1.4) + T(630, 575, 'Mosquito')
put('sci.evolution.inheritance.L4', 'expl.13', title('Where the curved cell is common') + body)

# ---- 8. magnetic equator on a globe
g = Globe(400, 330, 225, 18, 78)
me = [(30, 3), (45, 5), (58, 8), (68, 9), (77, 9), (86, 9.5), (95, 7), (105, 3), (115, -1), (125, -3)]
body = g.full(g.lat(0, col='#ffffff', w=3, dash='9 7') + g.curve(smooth(me, 8), PURPLE, 7)) + title('A line across southern India')
ip = g.at(77, 9)
body += T(ip[0] - 6, ip[1] - 20, 'magnetic equator', 's', 'middle') + (T(*(lambda p: (p[0], p[1] + 28))(g.at(60, 0)), 'equator', 's') if g.at(60, 0) else '')
put('sci.forces.fields.L5', 'term.27', body)

# ---- 9. India in ten patches
f = centred(520, 67, 99, 5.5, 37.5, 60)
groups = [(['Ladakh'], '#cfe1f2'), (['Jammu and Kashmir', 'Himachal Pradesh', 'Uttarakhand', 'Sikkim'], '#8fb4e0'), (['Rajasthan'], '#f2d98a'),
          (['Punjab', 'Haryana', 'Delhi', 'Chandigarh', 'Gujarat'], '#e8b45e'), (['Uttar Pradesh', 'Bihar', 'West Bengal'], '#b3dc7a'),
          (['Madhya Pradesh', 'Chhattisgarh', 'Maharashtra', 'Telangana', 'Karnataka', 'Andhra Pradesh', 'Jharkhand', 'Tamil Nadu'], '#d9a577'),
          (['Kerala', 'Goa', 'Odisha', 'Puducherry', 'Dadra and Nagar Haveli and Daman and Diu'], '#5fc2b8'),
          (['Assam', 'Arunachal Pradesh', 'Meghalaya', 'Nagaland', 'Manipur', 'Mizoram', 'Tripura'], '#c79be0'), (['Andaman and Nicobar', 'Lakshadweep'], '#f08a7a')]
fl = {s: c for ss_, c in groups for s in ss_}
cx_, cy_ = f.P(71.3, 27.0); tx_, ty_ = f.P(75.4, 12.6)
body = india(f, {'_all': '#cccccc', **fl}) + fin(f, ghats(f, '#2f8f46', .95)) + camel(cx_ + 10, cy_ - 22, 1.0) + tree(tx_ - 34, ty_ + 4, 1.0, '#1f7a38') + title('India in ten kinds of land')
put('sci.habitats.lands-and-lives.L5', 'term.0', body)

# ---- 10. macaque and the Ghats
f = Fmap(405, 100, 420, 67, 99, 5.5, 37.5)
body = f'<line x1="30" y1="400" x2="340" y2="392" stroke="#7a5230" stroke-width="16" stroke-linecap="round"/><path d="M200,396 C230,350 250,330 290,320" stroke="#7a5230" stroke-width="9" fill="none" stroke-linecap="round"/>' + leafshape(300, 312, 1.0, -30) + leafshape(70, 392, 1.0, 20) + monkey(160, 318, 1.5)
body += india(f, {'_all': '#e8ecd6'}) + fin(f, ghats(f, '#2f8f46', .95)) + tx(f, 78.5, 13.5, 'Western Ghats', 10, 0, 'start').replace('Western Ghats', 'Ghats')
put('sci.habitats.where-life-lives.L4', 'term.19', body + title('A home in the Western Ghats'))

# ---- 11. an old survey map (made up for the lesson)
body = f'<rect x="14" y="14" width="772" height="572" fill="{PAPER}" stroke="#8a6a3a" stroke-width="5"/><rect x="30" y="30" width="740" height="540" fill="none" stroke="#8a6a3a" stroke-width="2"/>'
river = smooth([(60, 470), (150, 420), (230, 400), (300, 330), (360, 300), (440, 240), (520, 190), (600, 120)], 8)
body += thickline(river, '#6aa7d4', 9) + thickline([(x + 26, y + 10) for x, y in river], '#6b4a2a', 3, '9 7')
for (x, y, n, a) in ((130, 470, 'Camp', 'middle'), (265, 450, 'Ford', 'middle'), (335, 380, 'Well', 'middle'), (455, 300, 'Hill', 'middle'), (575, 230, 'Cairn', 'middle')):
    body += circ(x + 22, y - 18 if False else y - 28, 7, INK, 2) + T(x + 22, y + 2, n, 's', 'middle')
rows = ['12.4', '15.1', '19.8', '23.0', '27.6']
for c, hd in enumerate(('mile', 'feet', 'deg')):
    body += T(615 + c * 52, 340, hd, 's', 'middle').replace('class="s"', 'class="s" font-size="15"')
    for r, v in enumerate(rows): body += T(615 + c * 52, 380 + r * 34, f'{int(float(v) * (1 + c * 3.3)) if c else v}', 's', 'middle')
body += T(150, 100, 'Survey of the river road', 't', 'start')
put('sci.how-we-know.models-and-diagrams.L3', 'story.3', body)

# ---- 12. a chamber of 100 seats beside the south of India
f = Fmap(410, 110, 400, 67, 99, 5.5, 37.5)
south = ('Andhra Pradesh', 'Telangana', 'Karnataka', 'Kerala', 'Tamil Nadu', 'Puducherry')
body = india(f, {'_all': '#e6eed2'}) + fin(f) + ''.join(f'<g fill="#f6a85a" fill-opacity=".35" stroke="{RED}" stroke-width="3" stroke-linejoin="round" fill-rule="evenodd">{pathd(f, M.ST[n])}</g>' for n in south)
seats = ''
for k in range(100):
    r, c = divmod(k, 10); col = '#f6a85a' if k < 14 else '#9fb7d6'
    seats += f'<rect x="{50 + c * 32}" y="{150 + r * 36}" width="24" height="26" rx="6" fill="{col}" stroke="{INK}" stroke-width="2.5"/>'
put('sci.india.government-and-rights.L5', 'expl.6', title('100 seats, 14 coloured') + seats + body)

# ---- 13. state lines laid over the six physical divisions
f = Fmap(30, 80, 480, 67, 99, 5.5, 37.5)
def polyll(f, ll, col, op=1): return f'<polygon points="{pts([f.P(*p) for p in ll])}" fill="{col}" fill-opacity="{op}"/>'
C_MT, C_PL, C_PT, C_DS, C_CO, C_IS = '#b79b78', '#a8d36f', '#e3b072', '#f2dc8f', '#5fc2b8', '#f08a7a'
plains = [(74.0, 32.4), (76, 31), (78, 30), (80, 28.8), (83, 27.5), (86, 26.9), (89, 26.7), (92, 27.6), (96.5, 28.2), (96.5, 26.8), (92.5, 25.7), (91, 24.2), (89.5, 21.5), (88, 21.5), (86.8, 22.8), (85, 24), (82, 24.5), (79, 25.5), (77.3, 26.5), (75.5, 28.3), (74.5, 29.5), (74, 31)]
mount = [(72.5, 37.8), (100, 37.8), (100, 28.4), (96.5, 28.2), (92, 27.6), (89, 26.7), (86, 26.9), (83, 27.5), (80, 28.8), (78, 30), (76, 31), (74.0, 32.4), (72.5, 33)]
nehills = [(92.5, 25.7), (96.5, 26.8), (99, 26), (99, 21.5), (92.2, 21.8), (91.3, 23.8)]
desert = [(68.8, 23.4), (69.8, 27.6), (71.8, 29.4), (74.2, 29.8), (74.8, 28), (74.2, 26), (73.4, 24.4), (71.5, 23.6)]
ew = [(77.5, 8.1), (78.2, 8.9), (79.2, 10.3), (79.9, 10.3), (79.9, 11.5), (80.3, 13.1), (80.1, 15.2), (81.2, 16.5), (82.3, 17.0), (83.4, 18.1), (84.8, 19.3), (86.4, 20.2), (87.0, 21.3)]
wc = [(72.0, 23.0), (72.6, 21.5), (72.8, 19.8), (73.2, 18.0), (73.7, 16.0), (74.4, 14.5), (74.9, 13.0), (75.6, 11.8), (76.3, 10.2), (77.0, 8.7), (77.5, 8.1)]
coast = ew + [(lo + 0.6, la) for lo, la in ew][::-1]
coast = [(lo + .7, la) for lo, la in ew] + [(lo - 1.1, la) for lo, la in ew][::-1]
wcs = [(lo - .9, la) for lo, la in wc] + [(lo + .9, la) for lo, la in wc][::-1]
clipid = 'ind13'
cl = f'<clipPath id="{clipid}">{"".join(f"<path d=\"{f.path(r)}\"/>" for r in M.IND_RINGS)}</clipPath>'
lay = polyll(f, [(66, 5), (100, 5), (100, 38), (66, 38)], C_PT) + polyll(f, plains, C_PL) + polyll(f, desert, C_DS) + polyll(f, mount, C_MT) + polyll(f, nehills, C_MT) + polyll(f, coast, C_CO) + polyll(f, wcs, C_CO)
lay += ''.join(f'<g fill="{C_IS}">{pathd(f, M.ST[n])}</g>' for n in ('Andaman and Nicobar', 'Lakshadweep'))
nb = [r for c in M.CN if c['properties']['ADM0_A3'] != 'IND' for r in rings_of(c['geometry']) if M.inbox(r, (f.lon0, f.lon1, f.lat0, f.lat1))]
stl = ''.join(f'<g fill="none" stroke="#3a3560" stroke-width="1.6" stroke-linejoin="round">{pathd(f, rs)}</g>' for rs in M.ST.values())
kav = rivers_on(f, river_lines(('Cauvery',)), '#1f6fd0', 5)
body = (f'<defs><clipPath id="{f.id}"><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}"/></clipPath>{cl}</defs><rect x="{f.x}" y="{f.y}" width="{f.w}" height="{f.h}" fill="{OCEAN}"/>'
        f'<g clip-path="url(#{f.id})"><g fill="{SAND}" stroke="#b9ad86" stroke-width="1">{pathd(f, nb)}</g><g clip-path="url(#{clipid})">{lay}</g>{stl}'
        f'<g fill="none" stroke="{L.COAST}" stroke-width="2">{pathd(f, M.IND_RINGS)}</g>{kav}</g>')
body += f'<rect x="{f.x-12}" y="{f.y-10}" width="{f.w+24}" height="{f.h+20}" rx="10" fill="#ffffff" fill-opacity=".14" stroke="{INK}" stroke-width="4" stroke-dasharray="14 8"/>'
lg = [('Mountains', C_MT), ('Northern plains', C_PL), ('Plateau', C_PT), ('Desert', C_DS), ('Coastal plains', C_CO), ('Islands', C_IS)]
for k, (n, c) in enumerate(lg):
    body += f'<rect x="545" y="{150 + k * 44}" width="28" height="28" rx="5" fill="{c}" stroke="{INK}" stroke-width="3"/>' + T(584, 172 + k * 44, n, 's', 'start')
body += f'<line x1="545" y1="430" x2="573" y2="430" stroke="#1f6fd0" stroke-width="5"/>' + T(584, 438, 'Kaveri', 's', 'start') + T(545, 490, 'State lines on', 's', 'start') + T(545, 516, 'a clear sheet', 's', 'start')
put('sci.india.states-and-features.L5', 'expl.11', body + title('Two maps laid over each other'))

# ---- 14. a globe and a model body
g = Globe(210, 320, 130, 15, 78)
tx0 = 590
torso = (f'<path d="M{tx0-70},150 C{tx0-110},170 {tx0-110},240 {tx0-90},300 C{tx0-84},400 {tx0-70},460 {tx0-50},500 L{tx0+50},500 C{tx0+70},460 {tx0+84},400 {tx0+90},300 C{tx0+110},240 {tx0+110},170 {tx0+70},150 Z" fill="#f3d3b0" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
torso += f'<path d="M{tx0-62},196 C{tx0-82},230 {tx0-60},300 {tx0-14},280 C{tx0-8},240 {tx0-18},210 {tx0-30},196Z" fill="#e88aa0" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
torso += f'<path d="M{tx0+62},196 C{tx0+82},230 {tx0+60},300 {tx0+14},280 C{tx0+8},240 {tx0+18},210 {tx0+30},196Z" fill="#e88aa0" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
torso += f'<path d="M{tx0-6},232 C{tx0-30},228 {tx0-26},276 {tx0},292 C{tx0+26},276 {tx0+30},228 {tx0+6},232 Z" fill="{RED}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
torso += f'<path d="M{tx0-50},330 C{tx0-70},380 {tx0-30},420 {tx0+20},400 C{tx0+60},380 {tx0+40},330 {tx0},330Z" fill="#e8b24a" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
torso += rect(tx0 - 90, 500, 180, 18, '#8a5a2b', 4)
put('sci.life-chemistry.enzymes.L4', 'term.16', g.full(g.lat(0, col='#fff', w=2) + g.lon(78, col='#fff', w=2)) + T(210, 500, 'small globe') + torso + T(tx0, 555, 'toy body model') + title('Small models of big things'))

# ---- 15. sundials at Chennai and Jaipur, gnomon parallel to the axis
roll = 23.4
g = Globe(400, 330, 200, 18, 78, roll)
ax = (math.sin(math.radians(roll)), -math.cos(math.radians(roll)))
axis = f'<line x1="{400-ax[0]*250:.0f}" y1="{330-ax[1]*250:.0f}" x2="{400+ax[0]*250:.0f}" y2="{330+ax[1]*250:.0f}" stroke="{RED}" stroke-width="5" stroke-dasharray="14 8"/>'
body = g.full(g.lat(0, col='#fff', w=2)) + axis
for (lo, la, nm, off) in ((80.27, 13.08, 'Chennai', (70, 40)), (75.8, 26.9, 'Jaipur', (-70, -4))):
    x, y = g.at(lo, la)
    L_ = 58
    body += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="16" ry="9" fill="#fff6e0" stroke="{INK}" stroke-width="3.5"/>' + thickline([(x, y), (x + ax[0] * L_, y + ax[1] * L_)], INK, 6)
    body += pin(x, y, RED, 5) + T(x + off[0], y + off[1], nm)
body += T(400 + ax[0] * 262, 330 + ax[1] * 262 - 10, 'axis', 's') + title('Gnomons point along the axis')
put('sci.light.shadows.L5', 'expl.7', body)

# ---- 16. magnetic equator across southern India, dip needles
f = centred(520, 67, 99, 5.5, 37.5, 60)
mq = smooth([(70.5, 8.0), (73.5, 8.2), (76.9, 8.5), (79.5, 9.5), (82.5, 10.6), (86, 11.2)], 8)
def dial(x, y, ang, r=34):
    a = math.radians(ang)
    return (circ(x, y, r, '#fff6e0', 3.5) + f'<line x1="{x-math.cos(a)*r*.75:.1f}" y1="{y-math.sin(a)*r*.75:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#eee" stroke-width="7" stroke-linecap="round"/>'
            f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+math.cos(a)*r*.75:.1f}" y2="{y+math.sin(a)*r*.75:.1f}" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>' + f'<circle cx="{x}" cy="{y}" r="3.5" fill="{INK}"/>')
def rocket(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"><path d="M0,-40 C14,-24 14,10 10,26 L-10,26 C-14,10 -14,-24 0,-40Z" fill="#fff"/>'
            f'<circle cx="0" cy="-8" r="6" fill="{SKY}"/><path d="M-10,12 L-22,30 L-10,26Z M10,12 L22,30 L10,26Z" fill="{RED}"/><path d="M-6,26 L0,44 L6,26Z" fill="#f6c744"/></g>')
th, de = f.P(76.87, 8.53), f.P(77.2, 28.6)
body = india(f, {'_all': '#d7ebb8'}) + fin(f, thickline([f.P(*p) for p in mq], PURPLE, 6)) + pin(*th, RED, 7) + pin(*de, RED, 7)
body += dial(th[0] - 90, th[1] - 8, 0) + thickline([th, (th[0] - 56, th[1] - 6)], INK, 2.5) + dial(de[0] - 80, de[1] + 6, 42) + thickline([de, (de[0] - 46, de[1] + 6)], INK, 2.5)
body += rocket(th[0] + 2, th[1] - 62, .8) + T(th[0] - 90, th[1] - 52, 'level') + T(de[0] - 82, de[1] + 62, 'tilted') + tx(f, 86, 11.8, 'magnetic equator', 0, -20, 'middle') + T(th[0] + 14, th[1] + 26, 'Thumba', 's', 'start')
put('sci.magnets.compass-and-earth.L5', 'expl.16', body + title('The needle lies flat on the line'))

# ---- 17. slime mould and railway (same dots)
nodes = [(.12, .5), (.28, .18), (.32, .72), (.48, .42), (.52, .9), (.62, .14), (.72, .6), (.9, .3), (.88, .86)]
edges_s = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 5), (3, 6), (2, 4), (5, 7), (6, 7), (6, 8), (4, 8)]
edges_r = edges_s + [(1, 5)]
edges_r = [e for e in edges_r if e != (6, 7)] + [(7, 8)]
def panel(x0, kind):
    w_, h_ = 330, 330; y0 = 150
    P = [(x0 + a * w_, y0 + b * h_) for a, b in nodes]
    o = rect(x0 - 12, y0 - 20, w_ + 24, h_ + 40, '#fffaf0', 10, 4)
    es = edges_s if kind == 's' else edges_r
    for i, j in es:
        (ax_, ay_), (bx_, by_) = P[i], P[j]; mx_, my_ = (ax_ + bx_) / 2, (ay_ + by_) / 2; nx_, ny_ = -(by_ - ay_), bx_ - ax_; ln = math.hypot(nx_, ny_) or 1; wob = 7 * math.sin(i * 7 + j * 3)
        if kind == 's':
            o += f'<path d="M{ax_:.1f},{ay_:.1f} Q{mx_+nx_/ln*wob:.1f},{my_+ny_/ln*wob:.1f} {bx_:.1f},{by_:.1f}" fill="none" stroke="#f2c230" stroke-width="9" stroke-linecap="round"/>'
        else:
            o += thickline([P[i], P[j]], INK, 5) + thickline([P[i], P[j]], '#fff6e0', 2, '' ) + thickline([P[i], P[j]], INK, 9, '2 12', 'opacity="0.6"')
    for (px, py) in P:
        o += (f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="15" ry="11" fill="#e7c98a" stroke="{INK}" stroke-width="2.5"/>' if kind == 's' else '') + circ(round(px, 1), round(py, 1), 8, '#fff', 4)
    return o
body = panel(40, 's') + panel(430, 'r') + T(205, 120, 'Slime mould and oat flakes', 't') + T(595, 120, 'Railway lines', 't') + T(400, 575, 'Same towns, nearly the same pattern')
put('sci.mind.thinking-without-brains.L5', 'expl.8', body)

# ---- 18. a country and a city, each with a ruler
f = Fmap(40, 110, 330, 67, 99, 5.5, 37.5)
km_px = (99 - 67) * math.cos(math.radians(21.5)) * 111.3 / f.w
def ruler(x, y, wpx, lab):
    o = f'<rect x="{x}" y="{y}" width="{wpx}" height="22" fill="#f6d77a" stroke="{INK}" stroke-width="3.5"/>'
    for k in range(11): o += f'<line x1="{x+wpx*k/10:.1f}" y1="{y}" x2="{x+wpx*k/10:.1f}" y2="{y+(14 if k % 5 == 0 else 9)}" stroke="{INK}" stroke-width="2.5"/>'
    return o + T(x + wpx / 2, y + 52, lab, 's')
body = india(f, {'_all': '#d7ebb8'}) + fin(f) + ruler(60, 500, 1000 / km_px, '1000 km') + T(40 + f.w / 2, 98, 'A whole country', 't')
cx0 = 450; cy0 = 110
blocks = ''
rng = [(0, 0), (1, 0), (2, 0), (0, 1), (2, 1), (0, 2), (1, 2), (2, 2), (3, 0), (3, 1), (3, 2), (4, 0), (4, 2)]
city = f'<rect x="{cx0}" y="{cy0}" width="330" height="330" fill="#f1ead0" stroke="{INK}" stroke-width="4"/>'
city += f'<path d="M{cx0},{cy0+250} C{cx0+90},{cy0+180} {cx0+190},{cy0+300} {cx0+330},{cy0+210}" stroke="{BLUE}" stroke-width="26" fill="none"/>'
for gx_ in range(0, 5):
    for gy_ in range(0, 5):
        bx_, by_ = cx0 + 14 + gx_ * 64, cy0 + 14 + gy_ * 64
        if (gx_, gy_) == (2, 2): city += f'<rect x="{bx_}" y="{by_}" width="50" height="50" fill="#9ad07a" stroke="{INK}" stroke-width="2.5"/>'
        elif by_ + 50 > cy0 + 190 and by_ < cy0 + 280 and 0 <= gx_ <= 4 and gy_ in (3,): continue
        else: city += f'<rect x="{bx_}" y="{by_}" width="50" height="50" fill="#e9b27a" stroke="{INK}" stroke-width="2.5"/>'
body += city + ruler(cx0, 500, 100, '1 km') + T(cx0 + 165, 98, 'One city', 't')
put('sci.patterns-symmetry.fractals-and-spirals.L4', 'term.0', body)

# ---- 19. India's forests as patches with a plant in each
f = Fmap(30, 70, 500, 67, 99, 5.5, 37.5)
C_RF, C_DC, C_TH, C_MG, C_MF = '#1f7a45', '#a8d36f', '#d8c27a', '#2fa6a0', '#6f9fc0'
fills = {}
for s_ in ('Gujarat', 'Rajasthan', 'Punjab', 'Haryana'): fills[s_] = C_TH
for s_ in ('Madhya Pradesh', 'Chhattisgarh', 'Jharkhand', 'Odisha', 'Maharashtra', 'Telangana', 'Karnataka', 'Andhra Pradesh'): fills[s_] = C_DC
for s_ in ('Assam', 'Meghalaya', 'Mizoram', 'Nagaland', 'Manipur', 'Tripura', 'Andaman and Nicobar', 'Kerala', 'Goa'): fills[s_] = C_RF
for s_ in ('Himachal Pradesh', 'Uttarakhand', 'Sikkim', 'Arunachal Pradesh', 'Jammu and Kashmir', 'Ladakh'): fills[s_] = C_MF
sx_, sy_ = f.P(89.0, 21.9)
body = india(f, {'_all': '#e4e4d6', **fills}) + fin(f, ghats(f, C_RF, .95) + f'<circle cx="{sx_:.0f}" cy="{sy_:.0f}" r="12" fill="{C_MG}" stroke="{INK}" stroke-width="3.5"/>')
items = [('mountain forest', C_MF, (77.5, 31.4), 600, 140), ('thorn scrub', C_TH, (71.5, 26.5), 600, 220), ('deciduous', C_DC, (79, 21), 600, 300), ('rainforest', C_RF, (75.0, 13.5), 600, 380), ('mangrove', C_MG, (89.0, 21.9), 600, 460)]
for n, c, (lo, la), lx, ly in items:
    p = f.P(lo, la)
    body += thickline([p, (lx - 40, ly - 6)], INK, 2.5, '4 6') + circ(*[round(v, 1) for v in p], 5, '#fff', 2.5) + tree(lx - 14, ly + 10, .8, c) + T(lx + 26, ly + 8, n, 's', 'start')
put('sci.planet-earth.landforms.L5', 'expl.23', body + title('India’s forests'))

# ---- 20. egg, cracked globe, soft layer under a stiff slab
PLT = [ft['geometry'] for ft in json.load(open(GEO + 'PB2002_plates.json'))['features']]
g = Globe(560, 195, 130, 15, 60)
cr = ''
for geo in PLT:
    for r in rings_of(geo):
        seg = [r[0]]
        for a, b in zip(r, r[1:]):
            if abs(b[0] - a[0]) > 180: cr += g.curve([tuple(q) for q in seg], '#7a2a1a', 4); seg = []
            seg.append(b)
        cr += g.curve([tuple(q) for q in seg], '#7a2a1a', 4)
ex, ey = 150, 195
egg = (f'<path d="M{ex},{ey-100} C{ex+78},{ey-100} {ex+84},{ey+90} {ex},{ey+100} C{ex-84},{ey+90} {ex-78},{ey-100} {ex},{ey-100}Z" fill="#fffdf4" stroke="#d9b48a" stroke-width="12" stroke-linejoin="round"/>'
       f'<circle cx="{ex}" cy="{ey+18}" r="34" fill="#f6c744" stroke="{INK}" stroke-width="3.5"/>'
       f'<path d="M{ex-60},{ey-62} l14,18 l-12,10 l16,20 M{ex+56},{ey-40} l-16,16 l14,12 M{ex-40},{ey+70} l16,-12 l-8,-12 l18,-8" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>')
sx0, sy0 = 90, 385
side = (f'<rect x="{sx0}" y="{sy0+56}" width="620" height="90" rx="6" fill="#f6a23b" stroke="{INK}" stroke-width="4"/><rect x="{sx0+10}" y="{sy0+70}" width="600" height="60" rx="6" fill="#ffd84a" fill-opacity=".7"/>'
        f'<path d="M{sx0},{sy0+56} L{sx0},{sy0+10} L{sx0+620},{sy0+10} L{sx0+620},{sy0+56} Z" fill="#8a6a50" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
        + arrowl([(sx0 + 120, sy0 + 100), (sx0 + 260, sy0 + 100)], INK, 4) + arrowl([(sx0 + 480, sy0 + 100), (sx0 + 360, sy0 + 100)], INK, 4)
        + T(sx0 + 310, sy0 + 40, 'stiff slab', 's').replace('class="s"', 'class="s" fill="#fff"') + T(sx0 + 310, sy0 + 190, 'soft, glowing layer below'))
put('sci.planet-earth.structure-of-earth.L5', 'expl.3', title('Egg shell, Earth’s shell') + egg + g.full(cr) + T(ex, 330, 'cracked egg') + T(560, 352, 'cracked Earth') + side)

# ---- 21. foods that sailed to India
def chilli(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-30,-14 C0,-24 34,-4 50,32 C22,16 -10,14 -30,12Z" fill="{RED}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M-30,-14 L-44,-22 L-42,10 L-30,12Z" fill="{GREEN}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></g>'
def tomato(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})"><circle r="26" fill="#e8403a" stroke="{INK}" stroke-width="4"/><path d="M-14,-22 L0,-14 L14,-22 L6,-10 L16,-2 L0,-6 L-16,-2 L-6,-10Z" fill="{GREEN}" stroke="{INK}" stroke-width="3" stroke-linejoin="round" transform="translate(0 -8) scale(.9)"/></g>'
def potato(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-34,0 C-36,-26 6,-30 30,-18 C42,-6 34,24 8,26 C-18,28 -32,18 -34,0Z" fill="#c99a5c" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><circle cx="-8" cy="-6" r="2.6" fill="#8a6234"/><circle cx="12" cy="8" r="2.6" fill="#8a6234"/><circle cx="-14" cy="12" r="2.6" fill="#8a6234"/></g>'
def groundnut(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s}) rotate(-20)"><path d="M-34,0 C-34,-16 -16,-14 -8,-10 C0,-6 8,-6 16,-10 C34,-16 36,16 16,10 C8,6 0,6 -8,10 C-16,14 -34,16 -34,0Z" fill="#e2c28a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></g>'
fw = Flat(330, 150, 450, 250, -100, 105, -45, 57.5)
route = [(-97, 19), (-60, 27), (-25, 34), (-12, 36), (-24, 20), (-24, 5), (-5, -8), (10, -28), (20, -37), (40, -30), (60, -15), (70, 8), (72.8, 15)]
rp = [fw.P(*p) for p in smooth(route, 8)]
shp = fw.P(-24, 14)
plate = circ(135, 330, 112, '#fff', 5) + circ(135, 330, 86, '#eef3f8', 3)
foods = chilli(98, 298, 1.1) + tomato(176, 300, 1.2) + potato(100, 372, 1.2) + groundnut(176, 372, 1.2)
dots = ''.join(thickline([src, (shp[0] - 26, shp[1] + 8)], INK, 3, '3 9') for src in ((210, 300), (220, 340), (210, 372), (150, 262)))
body = plate + foods + fw.base() + fw.end(arrowl(rp, RED, 4, '10 7')) + dots + ship(shp[0], shp[1] - 4, .85) + T(135, 480, 'Food in India today') + T(555, 430, 'A sea route from the Americas', 's') + title('Foods that travelled')
put('sci.seeds-and-life-cycles.seed-dispersal.L3', 'expl.15', body)

# ---- 22. stepped hills of the Western Ghats and the Deccan lava patch
body = f'<defs><clipPath id="sc22"><rect x="30" y="70" width="470" height="480"/></clipPath></defs><g clip-path="url(#sc22)"><rect x="30" y="70" width="470" height="480" fill="#bfe3f5"/><circle cx="420" cy="140" r="34" fill="#ffd84a"/>'
def steps(x0, ys, wd, base=550):
    pts_ = [(x0, base)]
    x = x0
    for y in ys: pts_ += [(x, y), (x + wd, y)]; x += wd
    return pts_ + [(x, base)]
H1 = steps(30, [360, 300, 240, 300, 370], 54); H2 = steps(210, [430, 360, 290, 230, 300, 370, 440], 46)
body += poly(H1 + [(300, 550)], '#5b5566', 4) + poly(H2 + [(532, 550)], '#3f3a46', 4)
body += poly([(10, 550), (10, 480), (520, 480), (520, 550)], '#2f4f3a', 4)
for x0_, ys_, wd_ in ((30, [360, 300, 240, 300, 370], 54), (210, [430, 360, 290, 230, 300, 370, 440], 46)):
    for k in range(len(ys_) - 1):
        if ys_[k + 1] > ys_[k]:
            xw = x0_ + wd_ * (k + 1) - 3
            body += f'<line x1="{xw}" y1="{ys_[k]}" x2="{xw}" y2="{ys_[k+1]}" stroke="#fff" stroke-width="5" stroke-linecap="round"/><ellipse cx="{xw+10}" cy="{ys_[k+1]+2}" rx="16" ry="5" fill="#fff" opacity=".85"/>'
body += '</g>' + f'<rect x="30" y="70" width="470" height="480" fill="none" stroke="{INK}" stroke-width="4"/>'
f = Fmap(515, 150, 290, 67, 99, 5.5, 37.5)
trap = [(73.0, 21.6), (74.5, 22.5), (76.5, 22.8), (78.5, 22.0), (79.5, 21.0), (79.0, 19.5), (77.5, 18.0), (76.5, 16.5), (75.5, 15.5), (74.5, 15.5), (73.8, 16.5), (73.2, 18.5)]
body += india(f, {'_all': '#d7ebb8'}) + fin(f, f'<polygon points="{pts([f.P(*p) for p in trap])}" fill="#5b5566" fill-opacity=".75" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>') + T(f.x + f.w / 2 - 10, 120, 'Lava rock', 't') + tx(f, 76.2, 19.3, 'Deccan', 0, 6).replace('class="s"', 'class="s" style="fill:#fff;stroke:#3f3a46"')
put('sci.sky.moons-asteroids-comets.L5', 'expl.18', body + T(265, 110, 'Steps in the Ghats', 't'))

# ---- 23. sky round the Pole Star, circle size = latitude
body = f'<rect x="20" y="60" width="760" height="520" rx="16" fill="{NIGHT}" stroke="{INK}" stroke-width="4"/>'
px, py, rr = 400, 320, 130
for r_ in (60, 95, 190, 245):
    body += f'<circle cx="{px}" cy="{py}" r="{r_}" fill="none" stroke="#6d79b8" stroke-width="2" stroke-dasharray="3 9"/>'
body += f'<circle cx="{px}" cy="{py}" r="{rr}" fill="#ffffff" fill-opacity=".08" stroke="#ffd84a" stroke-width="5"/>'
body += f'<line x1="{px}" y1="{py}" x2="{px+rr}" y2="{py}" stroke="#ffd84a" stroke-width="4"/>'
body += star(px, py, 15, '#fff6c0', 3)
ins = [(330, 270), (455, 255), (360, 385), (445, 395), (410, 240)]; outs = [(180, 150), (270, 495), (610, 170), (650, 440), (540, 520), (140, 380), (700, 300), (330, 120)]
body += ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>' for x, y in ins + outs)
def sk(x, y, s, a='middle', col='#fff'): return T(x, y, s, 's', a).replace('class="s"', f'class="s" style="fill:{col};stroke:{NIGHT}"')
body += sk(px, py + 36, 'Pole Star') + sk(px + rr / 2, py - 8, 'latitude') + sk(px, py + rr + 40, 'never sets', 'middle', '#ffd84a') + sk(700, 205, 'sets', 'middle') + sk(220, 520, 'sets') + sk(560, 130, 'sets')
body += T(400, 40, 'The circle is as big as your latitude', 't')
put('sci.sky.stargazing.L4', 'expl.3', body)

# ---- 24. boom carpet over the sea
f = Fmap(60, 90, 440, 66, 80.5, 11, 23)
fp_ = [(79.5, 17.0), (73.35, 17.0)]; sp_ = [(73.35, 17.0), (67.0, 17.0)]
carpet = f'<polygon points="{pts([f.P(73.35, 18.1), f.P(67.0, 18.9), f.P(67.0, 15.1), f.P(73.35, 15.9)])}" fill="{RED}" fill-opacity=".3" stroke="{RED}" stroke-width="2.5" stroke-dasharray="8 6"/>'
pl = f.P(73.35, 17.0)
body = region(f, '#d7ebb8') + f.end(carpet + thickline([f.P(*p) for p in fp_], INK, 5, '3 11') + arrowl([f.P(*p) for p in sp_], INK, 5)) + plane(pl[0] - 6, pl[1] - 4, .62, 180)
body += tx(f, 77.5, 17.0, 'over land', 0, -18) + tx(f, 69.5, 17.0, 'over sea', 0, -52) + tx(f, 69.5, 15.9, 'boom carpet', 0, 40, 'middle', 's')
put('sci.sound.doppler-and-shock.L5', 'expl.21', body + title('Where the sonic boom falls'))

# ---- 25. the first light: a smooth curve and a mottled sky
body = f'<line x1="60" y1="480" x2="60" y2="140" stroke="{INK}" stroke-width="4"/><line x1="60" y1="480" x2="380" y2="480" stroke="{INK}" stroke-width="4"/>'
def planck(t): return (t ** 3) / (math.exp(t) - 1)
mxv = max(planck(.2 + k * .01) for k in range(0, 400))
cv = [(60 + 320 * (t / 6.0), 480 - 320 * planck(t) / mxv) for t in [.1 + k * .05 for k in range(0, 119)]]
body += thickline(cv, '#e8593b', 6) + ''.join(circ(round(60 + 320 * t / 6.0, 1), round(480 - 320 * planck(t) / mxv, 1), 6, '#fff', 3) for t in (.6, 1.0, 1.5, 2.0, 2.5, 3.0, 3.6, 4.3, 5.0, 5.7))
body += T(220, 530, 'colour of the glow') + f'<text class="s" transform="translate(30 310) rotate(-90)" text-anchor="middle">brightness</text>' + T(220, 110, 'Dots sit on the curve', 't')
import random
rnd = random.Random(7); ox, oy, orx, ory = 590, 310, 175, 95
mot = ''
cols = ['#e07a4a', '#3d6fc8', '#c9a0b8', '#6fa0d8', '#f0a060']
for _ in range(420):
    a = rnd.uniform(0, 6.283); r_ = math.sqrt(rnd.uniform(0, 1)); x = ox + orx * r_ * math.cos(a); y = oy + ory * r_ * math.sin(a)
    mot += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.uniform(6, 15):.1f}" fill="{rnd.choice(cols)}" fill-opacity=".55"/>'
body += f'<defs><clipPath id="ov25"><ellipse cx="{ox}" cy="{oy}" rx="{orx}" ry="{ory}"/></clipPath></defs><ellipse cx="{ox}" cy="{oy}" rx="{orx}" ry="{ory}" fill="#c9a0b8"/><g clip-path="url(#ov25)">{mot}</g><ellipse cx="{ox}" cy="{oy}" rx="{orx}" ry="{ory}" fill="none" stroke="{INK}" stroke-width="4"/>'
body += T(ox, 450, 'the whole sky, flattened') + T(ox, 110, 'Slight warm and cool patches', 't').replace('Slight warm and cool patches', 'Warm and cool patches')
put('sci.story-of-universe.big-bang.L4', 'expl.8', body)

# ---- 26. tiny plastic specks everywhere
f = Flat(20, 70, 760, 330, -180, 180, -65, 80)
def spark(x, y, r=5, col='#ff4fc8'):
    return f'<polygon points="{pts([(x, y-r*1.6), (x+r*.4, y-r*.4), (x+r*1.6, y), (x+r*.4, y+r*.4), (x, y+r*1.6), (x-r*.4, y+r*.4), (x-r*1.6, y), (x-r*.4, y-r*.4)])}" fill="{col}" stroke="none"/>'
rl = river_lines(('Ganges', 'Brahmaputra', 'Indus', 'Chang Jiang', 'Mekong', 'Nile', 'Amazonas', 'Mississippi', 'Congo', 'Danube', 'Volga', 'Niger', 'Paraná'))
sp = ''.join(thickline([f.P(*p) for p in l], BLUE, 2) for l in rl); cc = ['#ff4fc8', '#00c2ff', '#ffd400', '#7cff4f']
k = 0
for l in rl:
    for p in l[::22]:
        x, y = f.P(*p); sp += spark(x, y, 3.8, cc[k % 4]); k += 1
rs = random.Random(3)
for _ in range(60):
    lo, la = rs.uniform(-170, 170), rs.uniform(-55, 70)
    if not any(M.inbox(r, (lo - .1, lo + .1, la - .1, la + .1)) and False for r in L.LAND_RINGS):
        pass
ocean_pts = [(-150, 20), (-140, -10), (-170, 35), (-120, 5), (-160, -30), (-30, 25), (-40, -10), (-20, 40), (-50, 45), (-15, -25), (70, -10), (85, -20), (60, -30), (95, -5), (-175, 5), (150, 10), (170, -10), (140, -20), (-100, -30), (-90, 10), (-60, -40), (30, -35), (60, 5)]
for i, (lo, la) in enumerate(ocean_pts): x, y = f.P(lo, la); sp += spark(x, y, 3.4, cc[i % 4])
ev = f.P(86.9, 28.0)
sp += poly([(ev[0] - 14, ev[1] + 8), (ev[0], ev[1] - 20), (ev[0] + 14, ev[1] + 8)], '#fff', 3) + spark(ev[0] + 18, ev[1] - 6, 4, '#ff4fc8') + spark(ev[0] - 18, ev[1] - 2, 4, '#00c2ff')
def mini(x, y, sh, nm):
    return rect(x - 85, y - 55, 170, 120, '#e6f3fa', 12, 4) + sh + T(x, y + 98, nm, 's')
fish = (f'<path d="M-52,0 C-30,-30 20,-30 44,0 C20,30 -30,30 -52,0Z" fill="#7aa6c8" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M44,0 L70,-20 L70,20Z" fill="#7aa6c8" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><circle cx="-34" cy="-6" r="3.6" fill="{INK}"/>'
        + spark(-10, 0, 3.4, '#ff4fc8') + spark(14, 6, 3.4, '#ffd400') + spark(2, -8, 3.2, '#00c2ff'))
bird_ = (f'<path d="M-60,10 C-40,-30 -10,-24 0,-4 C10,-24 40,-30 60,10 C40,-8 14,-6 0,10 C-14,-6 -40,-8 -60,10Z" fill="#f4f4f4" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><circle cx="0" cy="2" r="9" fill="#f4f4f4" stroke="{INK}" stroke-width="3.5"/>'
         + spark(0, 3, 3.2, '#ff4fc8'))
turtle = (f'<ellipse cx="0" cy="0" rx="40" ry="30" fill="#6aa86a" stroke="{INK}" stroke-width="4"/><circle cx="52" cy="-2" r="10" fill="#6aa86a" stroke="{INK}" stroke-width="3.5"/>'
          f'<ellipse cx="-14" cy="-34" rx="20" ry="9" fill="#6aa86a" stroke="{INK}" stroke-width="3.5" transform="rotate(-20 -14 -34)"/><ellipse cx="-14" cy="34" rx="20" ry="9" fill="#6aa86a" stroke="{INK}" stroke-width="3.5" transform="rotate(20 -14 34)"/>'
          + spark(-8, -4, 3.4, '#ffd400') + spark(12, 6, 3.2, '#00c2ff') + spark(-18, 8, 3, '#ff4fc8'))
row = ''.join(mini(x, 480, f'<g transform="translate({x} 480)">{sh}</g>', nm) for x, sh, nm in ((190, fish, 'fish'), (400, bird_, 'seabird'), (610, turtle, 'turtle')))
put('sci.waste.reduce-reuse-recycle.L3', 'expl.4', f.base() + f.end(sp) + row + T(400, 52, 'Tiny plastic specks are everywhere', 't').replace('52', '48'))

# ---- 27. three equal beams of sunlight on a side view of the Earth
cx, cy, R, hw = 500, 320, 200, 18
body = ''
def hitx(y): return cx - math.sqrt(max(R * R - (y - cy) ** 2, 0))
body += sunball(48, 320, 26)
body += circ(cx, cy, R, OCEAN) + f'<line x1="{cx}" y1="{cy-R-26}" x2="{cx}" y2="{cy+R+26}" stroke="{INK}" stroke-width="3.5"/>' + T(cx, cy - R - 34, 'N', 's')
body += f'<line x1="{cx-R}" y1="{cy}" x2="{cx+R}" y2="{cy}" stroke="#fff" stroke-width="2.5" stroke-dasharray="8 8"/>'
for la, nm, col, op in ((0, 'Equator', '#ff3b1f', 1), (22, 'India', '#ff7a2a', .9), (64, 'Pole', '#ffb48a', .85)):
    y = cy - R * math.sin(math.radians(la)); y1, y2 = y - hw, y + hw
    x1, x2 = hitx(y1), hitx(y2)
    body += f'<polygon points="{pts([(140, y1), (x1, y1), (x2, y2), (140, y2)])}" fill="#ffe680" fill-opacity=".75"/><line x1="140" y1="{y1}" x2="{x1:.1f}" y2="{y1}" stroke="#f2a516" stroke-width="2"/><line x1="140" y1="{y2}" x2="{x2:.1f}" y2="{y2}" stroke="#f2a516" stroke-width="2"/>'
    body += f'<path d="M{x1:.1f},{y1:.1f} A{R},{R} 0 0 0 {x2:.1f},{y2:.1f}" fill="none" stroke="{col}" stroke-width="11" stroke-linecap="round" stroke-opacity="{op}"/>' + T(220, y - hw - 8, nm, 's')
put('sci.weather.climate-change.L4', 'expl.2', body + title('Same beam, different patches'))

# ---- 28. big boxes over south India
f = Fmap(30, 90, 420, 72, 80, 8, 14)
sx_ = lambda lo: f.P(lo, 8)[0]; sy_ = lambda la: f.P(72, la)[1]
grid = ''.join(f'<line x1="{sx_(lo):.1f}" y1="{f.y}" x2="{sx_(lo):.1f}" y2="{f.y+f.h}" stroke="#3a3560" stroke-width="3"/>' for lo in (74, 76, 78)) + ''.join(f'<line x1="{f.x}" y1="{sy_(la):.1f}" x2="{f.x+f.w}" y2="{sy_(la):.1f}" stroke="#3a3560" stroke-width="3"/>' for la in (10, 12))
bx0, by0, bx1, by1 = sx_(74), sy_(14), sx_(76), sy_(12)
hl = f'<rect x="{bx0:.1f}" y="{by0:.1f}" width="{bx1-bx0:.1f}" height="{by1-by0:.1f}" fill="{RED}" fill-opacity=".18" stroke="{RED}" stroke-width="6"/>'
st_ = f.P(74.55, 13.55); ci = f.P(74.86, 12.87)
icons = cloud(st_[0], st_[1], .5) + bolt(st_[0] - 4, st_[1] + 10, .6) + pin(*[round(v, 1) for v in ci], '#f6c744', 7)
gh_pt = f.P(75.4, 13.0)
body = region(f, '#d7ebb8') + f.end(grid + hl + ghats(f) + icons)
lab = [('storm', st_, 190), ('city', ci, 270), ('Ghats', gh_pt, 350)]
for n, p, ly in lab:
    body += thickline([p, (590, ly - 8)], INK, 2.5, '4 6') + T(596, ly, n, 's', 'start')
body += T((bx0 + bx1) / 2, by0 - 12, 'one box', 's') + title('One box holds all of these')
put('sci.weather.climate-science.L5', 'expl.14', body)

# ---- 29. a screen with swirling arrows over India
f = Fmap(224, 100, 360, 67, 99, 5.5, 37.5)
sw = M.spiral(f, 88.6, 16.4, .25, 2.0, 0.5, 1.7, True, 60)
body = rect(120, 64, 560, 430, '#34395a', 22, 5) + f'<rect x="142" y="86" width="516" height="386" rx="8" fill="{OCEAN}"/>' + rect(340, 494, 120, 36, '#34395a', 6, 4) + rect(280, 530, 240, 18, '#34395a', 8, 4)
mon = [[(63, 7), (68, 11), (72, 14.6)], [(64, 2), (70, 6), (75, 9.4)], [(84, 6), (88, 10), (89.5, 12.5)]]
arrs = ''.join(parrow(f, ll, BLUE, 7) for ll in mon) + arrowl(sw, '#b03a8a', 6)
body += india(f, {'_all': '#d7ebb8'}) + fin(f, arrs)
put('sci.weather.monsoon-and-oceans.L4', 'term.43', body)

# ---- 30. warmest water in the middle of the Pacific, and India's dry fields
fp = Flat(20, 80, 760, 330, 120, 290, -35, 45, shift=True)
pc = fp.P(200, 0); pe = fp.P(-79, -9)
body = fp.base() + fp.end(ell(fp, 200, 0, 30, 8, ORG, .75)) + T(pc[0], pc[1] - 36, 'warmest water in the middle', 's') + pin(*[round(v, 1) for v in pe], INK, 6) + T(pe[0] - 14, pe[1] + 30, 'Peru', 's', 'end')
fx, fy, fw_, fh_ = 440, 440, 340, 140
body += f'<rect x="{fx}" y="{fy}" width="{fw_}" height="{fh_}" rx="12" fill="#d7a35e" stroke="{INK}" stroke-width="4"/>'
for (x1_, y1_, x2_, y2_) in ((470, 520, 540, 500), (540, 500, 580, 470), (540, 500, 560, 560), (620, 560, 660, 520), (660, 520, 720, 540), (660, 520, 700, 466), (500, 466, 520, 440)):
    body += f'<polyline points="{x1_},{y1_} {(x1_+x2_)//2+6},{(y1_+y2_)//2-4} {x2_},{y2_}" fill="none" stroke="#7a4a1c" stroke-width="3.5" stroke-linecap="round"/>'
body += f'<path d="M740,520 C736,490 744,470 752,450" stroke="#8a6a2a" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M742,490 C730,484 724,476 722,466 M746,478 C756,474 764,466 766,456" stroke="#8a6a2a" stroke-width="4" fill="none" stroke-linecap="round"/>'
body += T(610, fy - 12, '2002 monsoon failed', 's')
put('sci.weather.monsoon-and-oceans.L5', 'term.25', body + title('A warm patch far from Peru'))

# ---- 31. a globe with the spin speed and a curving wind
g = Globe(400, 330, 215, 15, 78)
def eastward(la, lo0, lo1, col, w):
    ps = [g.P(lo, la)[:2] for lo in range(lo0, lo1 + 1, 4)]; return arrowl(ps, col, w)
dl = g.at(77.2, 28.6)
wp = [g.P(lo, la)[:2] for lo, la in smooth([(84, 0), (84, 9), (86, 16), (92, 22), (102, 26)], 8)]
body = g.full(g.lat(0, col='#ffffff', w=2, dash='7 6')) + eastward(0, 40, 118, RED, 9) + eastward(28.6, 62, 98, ORG, 5) + arrowl(wp, '#2c5fd8', 7)
body += pin(*dl, INK, 6) + T(dl[0] - 10, dl[1] - 16, 'Delhi: slower', 's', 'end') + T(*(lambda p: (p[0] - 90, p[1] + 36))(g.P(40, 0)), 'ground moves fast', 's', 'start')
body += T(g.P(90, 12)[0] + 20, g.P(90, 12)[1] - 4, 'wind bends right', 's', 'start')
put('sci.weather.wind-and-air.L5', 'expl.9', body + title('Why wind bends'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
