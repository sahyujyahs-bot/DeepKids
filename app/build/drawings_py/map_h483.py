"""Code-drawn diagrams and maps (batch h483): phase maps, small scientific pictures, weather and forecasting figures for Science units.
Real places come from Natural Earth (public domain; India and its neighbours from India's own point of view); everything else is a
flat diagram. Phase-map lines for water and carbon dioxide follow the standard tables; carbon, helium and the Widom line are
schematic (the pictures say so).
python3 app/build/drawings_py/map_h483.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l45_h320 as L
import map_h443 as M
from l45_h320 import (Globe, Flat, T, pin, arrowl, thickline, pts, rings_of, INK, OCEAN, LAND, RED, ORG, YEL, PURPLE, BLUE, NIGHT)
from map_h443 import GREEN, TAN, SAND, BROWN, W, Fmap, centred, india, region, pathd, clock, smooth, path_ll, ell, sat
from insects_l3 import wrap

out = {}
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
CREAM, WATER, GREY, LGREY = '#fff6e0', '#7fb7e6', '#9aa0b4', '#d9dce6'
def poly(ps, fill, sw=4, extra=''): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def rect(x, y, w, h, fill, sw=4, rx=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
def circ(x, y, r, fill, sw=4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
def line(a, b, col=INK, w=4, dash=None): return thickline([a, b], col, w, dash)
def title(s): return T(400, 40, s, 't')
def sun(x, y, r=36):
    rays = ''.join(f'<line x1="{x+math.cos(a)*(r+8):.0f}" y1="{y+math.sin(a)*(r+8):.0f}" x2="{x+math.cos(a)*(r+24):.0f}" y2="{y+math.sin(a)*(r+24):.0f}" stroke="#f2a516" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
    return rays + circ(x, y, r, '#ffd84a')
def cloud(x, y, s=1, col='#ffffff'):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50,14 Q-66,14 -62,-4 Q-60,-20 -40,-18 Q-34,-40 -8,-38 Q16,-42 24,-22 Q50,-26 54,-2 Q64,14 46,14Z" fill="{col}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></g>')
def drop(x, y, s=1, col='#4aa3df'):
    return f'<path d="M{x},{y-14*s} Q{x+10*s},{y} {x+8*s},{y+6*s} Q{x},{y+16*s} {x-8*s},{y+6*s} Q{x-10*s},{y} {x},{y-14*s}Z" fill="{col}" stroke="{INK}" stroke-width="2.5"/>'
def rain_sym(x, y, s=1): return cloud(x, y, s) + ''.join(drop(x + dx * s, y + 40 * s, .8 * s) for dx in (-26, 0, 26))
def phone(x, y, w=70, h=130, scr='#cfe9f7'):
    return rect(x - w / 2, y - h / 2, w, h, '#3a4268', 4, 10) + rect(x - w / 2 + 7, y - h / 2 + 14, w - 14, h - 32, scr, 2)
def arc(cx, cy, r, a0, a1, col=INK, w=4, dash=None):
    p = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / 30)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / 30))) for k in range(31)]
    return thickline(p, col, w, dash)
def waves(x0, x1, y, col='#ffffff'):
    d, x = '', x0
    while x < x1:
        d += f'M{x},{y} q10,-9 20,0 t20,0 '; x += 56
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
def interp(tab, t):
    """log-interpolate pressure at temperature t from a table of (T, P) sorted by T"""
    for (t0, p0), (t1, p1) in zip(tab, tab[1:]):
        if t0 <= t <= t1: return math.exp(math.log(p0) + (math.log(p1) - math.log(p0)) * (t - t0) / (t1 - t0))
    return tab[0][1] if t < tab[0][0] else tab[-1][1]
def inv(tab, p):
    for (t0, p0), (t1, p1) in zip(tab, tab[1:]):
        if p0 <= p <= p1: return t0 + (t1 - t0) * (math.log(p) - math.log(p0)) / (math.log(p1) - math.log(p0))

class PM:
    """phase map in a rectangle: temperature across, pressure up (log scale if logp)"""
    def __init__(s, x, y, w, h, t0, t1, p0, p1, logp=True, pw=1):
        s.pw = pw
        s.x, s.y, s.w, s.h, s.t0, s.t1, s.p0, s.p1, s.logp = x, y, w, h, t0, t1, p0, p1, logp
    def X(s, t): return s.x + (t - s.t0) / (s.t1 - s.t0) * s.w
    def Y(s, p):
        if s.logp: return s.y + s.h - (math.log10(p) - math.log10(s.p0)) / (math.log10(s.p1) - math.log10(s.p0)) * s.h
        return s.y + s.h - ((p - s.p0) / (s.p1 - s.p0)) ** s.pw * s.h
    def P(s, t, p): return s.X(t), s.Y(p)
    def pg(s, ps, col, op=1): return f'<polygon points="{pts([s.P(*q) for q in ps])}" fill="{col}" fill-opacity="{op}" stroke="none"/>'
    def ln(s, ps, col=INK, w=5, dash=None): return thickline([s.P(*q) for q in ps], col, w, dash)
    def dot(s, t, p, col=RED, r=10): return pin(*s.P(t, p), col, r)
    def frame(s, tl='temperature', pl='pressure'):
        x0, y0, x1, y1 = s.x, s.y, s.x + s.w, s.y + s.h
        return (f'<rect x="{x0}" y="{y0}" width="{s.w}" height="{s.h}" fill="none" stroke="{INK}" stroke-width="4"/>'
                + arrowl([(x0, y1 + 24), (x1 - 6, y1 + 24)], INK, 4) + T((x0 + x1) / 2, y1 + 52, tl, 's')
                + arrowl([(x0 - 24, y1), (x0 - 24, y0 + 6)], INK, 4)
                + f'<text class="s" transform="translate({x0-34},{(y0+y1)/2}) rotate(-90)" text-anchor="middle">{pl}</text>')

# ---- water: standard tables (vapour pressure of water and ice in kPa)
W_VAP = [(0.01, 0.6117), (10, 1.228), (20, 2.339), (25, 3.169), (37, 6.28), (50, 12.35), (60, 19.95), (70, 31.2), (80, 47.4), (88, 65.0), (100, 101.3), (121, 205.0), (150, 476.0), (200, 1554), (250, 3976), (300, 8588), (350, 16529), (374, 22064)]
W_SUB = [(-70, 0.00026), (-60, 0.00108), (-50, 0.00394), (-40, 0.0129), (-30, 0.0381), (-20, 0.1032), (-10, 0.2599), (0.01, 0.6117)]
W_SUB = [(t, p) for t, p in W_SUB]
W_CRIT = (374, 22064)
def water_curves(m, pmax=None):
    pmax = pmax or m.p1
    vap = [(t, interp(W_VAP, t)) for t in [0.01 + k * (374 - 0.01) / 60 for k in range(61)]]
    ps = [10 ** (math.log10(m.p0) + (math.log10(pmax) - math.log10(m.p0)) * k / 40) for k in range(41)]
    sub = [(inv(W_SUB, p), p) for p in ps if W_SUB[0][1] <= p <= 0.6117]
    sub = [(t, p) for t, p in sub if t is not None]
    melt = [(0.01 - 9e-5 * (p - 0.6117), p) for p in ps if p >= 0.6117]
    return vap, sub, melt
def fill_map(m, sub, vap, melt, tc, pc, fluid=True):
    """colour the solid, liquid, gas (and dense fluid) parts and draw the three lines; sub/vap/melt run from the bottom or triple point up"""
    S = [(m.t0, m.p0)] + sub + melt + [(m.t0, m.p1)]
    Lq = [sub[-1]] + vap + [(tc, m.p1)] + melt[::-1]
    G = [(m.t1, m.p0)] + [(m.t1, pc), (tc, pc)] + vap[::-1] + sub[::-1]
    F = [(tc, pc), (m.t1, pc), (m.t1, m.p1), (tc, m.p1)]
    b = m.pg(S, '#dbe9f6') + m.pg(Lq, '#8ec5ee') + m.pg(G, '#f3e6b8') + (m.pg(F, '#e6d9f2') if fluid else '')
    return b + m.ln(sub, INK, 5) + m.ln(melt, INK, 5) + m.ln(vap, INK, 5)
def water_map(m, fluid=True):
    vap, sub, melt = water_curves(m)
    return fill_map(m, sub, vap, melt, *W_CRIT, fluid)

AIR = 101.3
def air_line(m, lab='air\u2019s push', dx=0):
    return m.ln([(m.t0, AIR), (m.t1, AIR)], '#d7263d', 3, '10 8') + T(m.x + m.w - 8 + dx, m.Y(AIR) - 8, lab, 's', 'end')
def tick(m, t, lab, dy=26): return line((m.X(t), m.y + m.h), (m.X(t), m.y + m.h + 8), INK, 3) + T(m.X(t), m.y + m.h + dy + 8, lab, 's')
# ============ phase maps ============
U = 'sci.states.phase-maps.L5'
m = PM(110, 85, 640, 400, -70, 450, 1e-3, 1e5)
b = water_map(m) + air_line(m) + m.frame() + m.dot(25, AIR, RED, 11)
b += T(*m.P(-36, 5e3), 'solid', 't') + T(*m.P(110, 8e3), 'liquid', 't') + T(*m.P(250, 8), 'gas', 't')
b += T(m.X(25) + 4, m.Y(AIR) - 20, '25 \u00b0C', 's', 'start')
b += tick(m, 0, '0') + tick(m, 100, '100') + tick(m, 374, '374')
put(U, 'term.1', b + title('Phase map of water: a spot in the liquid'))

# Widom line: the top end of the water map, drawn schematic beyond the critical point
m = PM(120, 85, 600, 400, 300, 480, 8000, 60000, logp=False)
vap = [(t, interp(W_VAP, t)) for t in [300 + k * 74 / 40 for k in range(41)]]
b = m.pg([(300, 8000)] + vap[::1] + [(480, 22064), (480, 8000)], '#f3e6b8') + m.pg(vap + [(374, 60000), (300, 60000)], '#8ec5ee') + m.pg([(374, 22064), (480, 22064), (480, 60000), (374, 60000)], '#e6d9f2')
wid = [(374, 22064), (400, 26500), (430, 31500), (460, 37500)]
b += m.ln(vap, INK, 5) + m.ln(wid, '#7a4fb3', 4, '9 9') + m.dot(374, 22064, RED, 11) + m.frame()
wp = m.P(446, 35200)
b += T(*m.P(330, 40000), 'liquid', 't') + T(*m.P(420, 12500), 'gas', 't') + T(m.X(374) + 16, m.Y(22064) + 40, 'critical point', 's', 'start')
b += T(wp[0] - 14, wp[1] - 24, 'Widom line ?', 't', 'end') + T(*m.P(430, 54000), 'one fluid', 's')
b += T(400, 575, 'Drawn as a sketch: whether this line is real is still argued over', 's')
put(U, 'term.34', b + title('Does the boiling line carry on?'))

# top end of the whole map, boiling line stops at the dot, a faint dotted line goes on
m = PM(110, 85, 640, 400, -70, 450, 1e-3, 1e5)
vap, sub, melt = water_curves(m)
b = water_map(m) + m.ln([(374, 22064), (395, 28000), (418, 36000), (438, 45000)], '#7a4fb3', 4, '3 10') + m.dot(374, 22064, RED, 11) + m.frame()
b += T(*m.P(-36, 5e3), 'solid', 't') + T(*m.P(150, 3e3), 'liquid', 't') + T(*m.P(250, 8), 'gas', 't')
q = m.P(412, 60000)
b += T(m.X(374) - 14, m.Y(22064) + 36, 'critical point', 's', 'end') + T(q[0] + 4, q[1] + 20, '?', 't').replace('class="t"', 'class="t" style="font-size:60px"')
b += T(m.X(425) , m.Y(7e4) + 130, 'dotted: a sketch', 's', 'end')
put(U, 'expl.21', b + title('Where the boiling line stops'))

# ---- carbon dioxide
C_VAP = [(-56.6, 518), (-40, 1005), (-20, 1969), (0, 3485), (20, 5729), (31, 7380)]
def co2_sub(p): return 1 / (1 / 216.55 + math.log(518 / p) / 3031) - 273.15
def small_map(m, sub, vap, melt, tc, pc, trip, tlab, tpos=None):
    return fill_map(m, sub, vap, melt, tc, pc, fluid=False)
# expl.12 two small maps: water and carbon dioxide, each with the air's pressure
wm = PM(70, 120, 300, 310, -40, 110, 0.1, 1e5)
vap = [(t, interp(W_VAP, t)) for t in [0.01 + k * 110 / 40 for k in range(41)]]
sub = [(inv(W_SUB, p), p) for p in [10 ** (-1 + k * 0.7865 / 20) for k in range(21)]]
melt = [(0.01 - 9e-5 * (p - 0.6117), p) for p in [0.6117 * 10 ** (k * 5.2 / 20) for k in range(21)]]
wm.t1 = 110
cm = PM(450, 120, 300, 310, -150, 40, 0.1, 1e5)
cvap = [(t, interp(C_VAP, t)) for t in [-56.6 + k * 87.6 / 30 for k in range(31)]]
csub = [(co2_sub(p), p) for p in [518 * 10 ** (-k * 3.714 / 24) for k in range(25)]][::-1]
cmelt = [(-56.6 + 2e-4 * (p - 518), p) for p in [518 * 10 ** (k * 2.29 / 20) for k in range(21)]]
def panel_fill(m, sub, vap, melt, tc, pc):
    vv = [q for q in vap if q[0] < m.t1]
    S = [(m.t0, m.p0)] + sub + melt + [(m.t0, m.p1)]
    Lq = [sub[-1]] + vv + [(m.t1, vv[-1][1]), (m.t1, m.p1)] + melt[::-1]
    G = [(m.t1, m.p0)] + [(m.t1, vv[-1][1])] + vv[::-1] + sub[::-1]
    return m.pg(S, '#dbe9f6') + m.pg(Lq, '#8ec5ee') + m.pg(G, '#f3e6b8') + m.ln(sub, INK, 5) + m.ln(melt, INK, 5) + m.ln(vv, INK, 5)
b = panel_fill(wm, sub, vap, melt, 374, 22064) + panel_fill(cm, csub, cvap, cmelt, 31, 7380)
for m_, tp, pp in ((wm, 0.01, 0.6117), (cm, -56.6, 518)):
    b += m_.frame('temperature', 'pressure' if m_ is wm else '') + air_line(m_, 'air\u2019s push' if m_ is wm else '') + m_.dot(tp, pp, RED, 9)
b += T(*wm.P(-24, 6e3), 'ice', 's') + T(*wm.P(62, 2e3), 'liquid', 's') + T(*wm.P(80, 8), 'gas', 's')
b += T(*cm.P(-120, 6e3), 'solid', 's') + T(*cm.P(-18, 3e4), 'liquid', 's') + T(*cm.P(-20, 6), 'gas', 's')
b += T(wm.X(0) + 14, wm.Y(0.6117) + 6, 'triple point', 's', 'start') + T(cm.X(-56.6) - 14, cm.Y(518) - 12, 'triple point', 's', 'end')
b += T(220, 90, 'water', 't') + T(600, 90, 'carbon dioxide', 't')
b += T(220, 524, 'triple point is below the air\u2019s push:', 's') + T(220, 548, 'ice can melt', 's') + T(600, 524, 'triple point is above the air\u2019s push:', 's') + T(600, 548, 'dry ice cannot melt', 's')
put(U, 'expl.12', b + T(400, 36, 'Every substance has its own map', 't'))

# ---- carbon: graphite and diamond (sketch from the Berman-Simon line, P in GPa = 0.7 + 0.0027 T(K))
m = PM(110, 90, 620, 390, 0, 2700, 0, 9, logp=False)
line_ = [(t, 0.7 + 0.0027 * (t + 273.15)) for t in (0, 2700)]
b = m.pg([(0, 0), (2700, 0), (2700, line_[1][1]), (0, line_[0][1])], '#cfd2dc') + m.pg([(0, line_[0][1]), (2700, line_[1][1]), (2700, 9), (0, 9)], '#c9e9f5')
b += m.ln(line_, INK, 5) + m.frame('temperature', 'pressure')
rx, ry = m.P(25, 0.05)
ring = circ(rx + 4, ry - 18, 12, 'none', 6) + poly([(rx - 8, ry - 30), (rx + 16, ry - 30), (rx + 22, ry - 42), (rx + 4, ry - 58), (rx - 14, ry - 42)], '#bfeaff', 3)
b += ring + arrowl([(rx + 34, ry - 34), (m.X(330), m.Y(0.95))], INK, 4, '2 9') + T(m.X(380), m.Y(0.95) + 8, 'turns to graphite, but', 's', 'start') + T(m.X(380), m.Y(0.95) + 32, 'far too slowly to see', 's', 'start')
b += T(*m.P(1700, 2.4), 'graphite', 't') + T(*m.P(700, 6.9), 'diamond', 't') + T(m.X(25), m.y + m.h + 18, 'room', 's')
b += pin(*m.P(1200, 5.5), RED, 9) + T(m.X(1200) + 16, m.Y(5.5) - 12, 'diamonds form', 's', 'start') + T(m.X(1200) + 16, m.Y(5.5) + 12, 'about 150 km down', 's', 'start')
put(U, 'expl.16', b + title('Carbon: diamond sits on the graphite side') + T(400, 580, 'A sketch; liquid and vapour not drawn', 's'))

# ---- helium: no spot where solid, liquid and gas all touch (sketch; lines not to scale)
m = PM(110, 90, 620, 400, 0, 6, 0, 4, logp=False, pw=.4)
melt = [(0, 2.5), (1, 2.52), (2, 2.75), (3, 3.1), (4, 3.6), (5, 4.2), (6, 4.9)]
vap = [(0.0, 0.0), (1.0, 0.0003), (2.17, 0.005), (3, 0.024), (4.22, 0.101), (5.19, 0.227)]
b = (m.pg([(0, 2.5), (1, 2.52), (2, 2.75), (3, 3.1), (4, 3.6), (4.67, 4), (0, 4)], '#dbe9f6')
     + m.pg([(0, 0), (0, 2.5), (1, 2.52), (2, 2.75), (3, 3.1), (4, 3.6), (4.67, 4), (6, 4), (6, 0.227), (5.19, 0.227)] + vap[::-1][1:], '#8ec5ee')
     + m.pg([(6, 0), (6, 0.227), (5.19, 0.227)] + vap[::-1][1:] + [(0, 0)], '#f3e6b8'))
b += m.ln([(0, 2.5), (1, 2.52), (2, 2.75), (3, 3.1), (4, 3.6), (4.67, 4)], INK, 5) + m.ln(vap, INK, 5) + m.dot(5.19, 0.227, RED, 9) + m.frame('temperature', 'pressure')
b += T(m.X(1.4), m.y + 42, 'solid', 't') + T(*m.P(3.2, 0.9), 'liquid', 't') + T(*m.P(2.0, 0.012), 'gas', 't')
b += T(m.X(5.19) - 12, m.Y(0.227) - 22, 'critical point', 's', 'end') + T(m.X(0) + 12, m.Y(2.5) + 30, 'solid only above', 's', 'start') + T(m.X(0) + 12, m.Y(2.5) + 54, 'about 25 \u00d7 the air\u2019s push', 's', 'start')
b += T(m.X(4.6), m.Y(2.0), 'no spot where', 's') + T(m.X(4.6), m.Y(2.0) + 26, 'all three touch', 's')
put('sci.states.phase-maps.L5', 'expl.17', b + title('Helium: liquid right down to the cold edge') + T(400, 580, 'A sketch, not to scale', 's'))

# ---- you on the water map, and the boiling line 19 km up
m = PM(110, 85, 640, 400, -70, 450, 1e-3, 1e5)
vap, sub, melt = water_curves(m)
lq = [(sub[-1][0], 0.6117)] + vap + [(374, m.p1)] + melt[::-1]
b = m.pg([(m.t0, m.p0), (m.t1, m.p0), (m.t1, m.p1), (m.t0, m.p1)], '#ece3c8') + m.pg(lq, '#8ec5ee') + m.ln(sub, INK, 4) + m.ln(melt, INK, 4) + m.ln(vap, INK, 5) + m.frame()
b += air_line(m, 'sea level') + m.ln([(37, AIR), (37, 6.28)], INK, 5, '3 9')
ax, ay = m.P(37, 7.2)
b += arrowl([(m.X(37), m.Y(AIR) + 10), (m.X(37), m.Y(6.28) - 12)], RED, 6) + m.dot(37, AIR, '#2a9d8f', 11) + pin(*m.P(37, 6.28), RED, 9)
b += T(m.X(37) + 16, m.Y(AIR) - 40, 'you, 37 \u00b0C', 't', 'start') + T(m.X(37) + 16, m.Y(6.28) + 34, 'boiling line:', 's', 'start') + T(m.X(37) + 16, m.Y(6.28) + 58, 'about 19 km up', 's', 'start')
b += T(*m.P(150, 8e3), 'liquid water', 't')
put(U, 'expl.18', b + title('Your body stays on the liquid part of the map'))

# ---- engineers choose a place on the map: four spots, each joined to a small picture
m = PM(80, 85, 430, 400, -70, 650, 1e-3, 1e5)
b = water_map(m, True) + m.frame()
def autoclave(x, y): return rect(x - 26, y - 16, 52, 32, '#9aa0b4', 3, 14) + circ(x + 12, y, 7, '#fffaf0', 2.5) + rect(x - 20, y - 28, 14, 8, '#d7263d', 2)
def pan(x, y): return poly([(x - 28, y - 14), (x + 28, y - 14), (x + 20, y + 12), (x - 20, y + 12)], '#c98b4a', 3) + ''.join(f'<circle cx="{x+dx}" cy="{y-22-dy}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>' for dx, dy, r in ((-10, 0, 5), (4, 8, 6), (14, -2, 4)))
def snow(x, y): return rect(x - 26, y - 16, 52, 32, '#bfeaff', 3, 4) + ''.join(line((x + dx - 6, y - 7), (x + dx + 6, y + 5), INK, 2.5) + line((x + dx - 6, y + 5), (x + dx + 6, y - 7), INK, 2.5) for dx in (-10, 10))
def plant(x, y): return rect(x - 26, y - 6, 52, 24, '#b8bcc8', 3) + rect(x + 4, y - 30, 12, 24, '#9aa0b4', 3) + ''.join(f'<ellipse cx="{x+10+k*6}" cy="{y-38-k*9}" rx="12" ry="6" fill="#fff" stroke="{INK}" stroke-width="2"/>' for k in range(2))
rows = [(plant, 560, 3e4, 'power station', 'beyond the boiling line'), (autoclave, 121, 205, 'hospital steriliser', 'hot water under pressure'),
        (pan, 60, 20, 'sugar pan', 'boils with little heat'), (snow, -30, 0.03, 'freeze-dryer', 'ice turns to vapour')]
for i, (fn, t, p, lab, sub_) in enumerate(rows):
    x, y = m.P(t, p); cy = 130 + i * 115
    b += line((x, y), (548, cy), INK, 2.5, '2 6') + pin(x, y, RED, 8) + rect(534, cy - 46, 252, 92, '#fffaf0', 3, 10) + fn(572, cy + 2) + T(606, cy - 4, lab, 's', 'start') + T(606, cy + 22, sub_, 's', 'start').replace('class="s"', 'class="s" style="font-size:14px"')
put(U, 'expl.20', b + T(*m.P(150, 4e-3), 'gas', 't') + title('Engineers choose a spot on the map'))

# ---- a chalk map: Chennai and Leh on the boiling line
def ct(x, y, s, size=24, a='middle', col='#f4f1e6'): return f'<text x="{x}" y="{y}" text-anchor="{a}" style="font:700 {size}px sans-serif;fill:{col};stroke:none">{s}</text>'
m = PM(120, 90, 600, 400, 0, 110, 0, 110, logp=False)
b = rect(40, 50, 720, 520, '#2f5d4a', 8, 10) + rect(40, 560, 720, 18, '#a0693a', 4)
chalk = lambda ps, w=4, d=None: thickline(ps, '#f4f1e6', w, d)
vp = [m.P(t, interp(W_VAP, t)) for t in range(10, 101, 3)] + [m.P(t, interp(W_VAP, t)) for t in (100, 102)]
b += chalk([(m.x, m.y + m.h), (m.x + m.w, m.y + m.h)], 4) + chalk([(m.x, m.y + m.h), (m.x, m.y)], 4)
b += ct(m.x + m.w / 2, 536, 'temperature', 26) + f'<text transform="translate(78,{m.y+m.h/2}) rotate(-90)" text-anchor="middle" style="font:700 26px sans-serif;fill:#f4f1e6">pressure</text>'
b += thickline([m.P(t, interp(W_VAP, t)) for t in [4 + k * 1.2 for k in range(81)]], '#ffd84a', 6)
ch, le = m.P(100, 101.3), m.P(88, 65.0)
b += chalk([(m.X(88), le[1]), (m.X(88), m.y + m.h)], 3, '6 8') + chalk([(m.X(100), ch[1]), (m.X(100), m.y + m.h)], 3, '6 8') + chalk([(m.x, le[1]), (m.X(88), le[1])], 3, '6 8') + chalk([(m.x, ch[1]), (m.X(100), ch[1])], 3, '6 8')
b += circ(*le, 11, '#ff9a8a', 3) + circ(*ch, 11, '#ff9a8a', 3)
b += ct(ch[0] - 22, ch[1] - 8, 'Chennai', 28, 'end') + ct(le[0] - 22, le[1] - 14, 'Leh', 28, 'end')
b += ct(m.X(100), m.y + m.h + 30, '100', 22) + ct(m.X(88) - 14, m.y + m.h + 30, '88', 22) + ct(m.x - 12, ch[1] + 8, '101', 22, 'end') + ct(m.x - 12, le[1] + 8, '66', 22, 'end')
b += ct(m.X(40), m.Y(75), 'the boiling line', 26, 'middle').replace('<text', '<text transform="rotate(-20 %d %d)"' % (m.X(40), m.Y(75)))
put(U, 'story.2', b + T(400, 38, 'Where water boils, on the chalk map', 't'))

# ============ small pictures: space-time, heat, mass ============
def sup(x, y, base, up, a='middle', cls='s'):
    return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{a}">{base}<tspan dy="-9" font-size="70%">{up}</tspan></text>'
def tbox(x, y, w, h, s, fill='#fffaf0', sw=3, size=None): return rect(x, y, w, h, fill, sw, 6)
def roads(x, y, w, h):
    b = rect(x, y, w, h, '#e9efd0', 4, 6)
    for k in (1, 2): b += thickline([(x + w * k / 3, y), (x + w * k / 3, y + h)], '#ffffff', 12) + thickline([(x, y + h * k / 3), (x + w, y + h * k / 3)], '#ffffff', 12)
    return b
def bldg(x, y, w=44, h=60, col='#c98b4a'): return rect(x - w / 2, y - h, w, h, col, 3) + ''.join(rect(x - w / 2 + 8 + i * 16, y - h + 10 + j * 16, 8, 9, '#ffe9a8', 1.5) for i in range(2) for j in range(3))
# dimensions expl.12: four numbers for one event
U = 'sci.space-time.dimensions.L4'
b = roads(60, 130, 400, 330) + bldg(300, 330)
b += pin(300, 264, RED, 11) + T(300, 246, 'meeting here', 's')
o = (110, 420)
b += arrowl([o, (330, 420)], '#2a6eaf', 6) + T(220, 450, '1  which street', 's') + arrowl([o, (110, 230)], '#2a9d8f', 6) + T(130, 205, '2  which building', 's', 'start') + arrowl([o, (180, 360)], '#d7263d', 6) + T(214, 368, '3  which floor', 's', 'start')
cx0, cy0 = 520, 120
b += rect(cx0, cy0, 220, 200, '#fffaf0', 4, 8) + rect(cx0, cy0, 220, 44, '#d7263d', 4, 8) + pin(cx0 + 110, cy0 + 4, '#6b6f86', 7)
b += ''.join(rect(cx0 + 14 + i * 40, cy0 + 60 + j * 34, 34, 28, '#ffffff', 2) for i in range(5) for j in range(4)) + rect(cx0 + 14 + 2 * 40, cy0 + 60 + 1 * 34, 34, 28, '#ffd84a', 3)
b += T(cx0 + 110, cy0 + 34, 'date', 's').replace('class="s"', 'class="s" style="fill:#fff;stroke:none"')
b += clock(630, 410, 58, 4, 0) + T(630, 494, '4  what time', 's')
put(U, 'expl.12', b + title('Four numbers fix one meeting'))
# dimensions expl.13: six joints, three colour bars, many weather numbers
def arm(x, y):
    segs = [(x, y), (x, y - 70), (x + 60, y - 120), (x + 130, y - 100), (x + 150, y - 40), (x + 200, y - 10)]
    b = rect(x - 40, y, 80, 22, '#6b6f86', 3) + thickline(segs, '#e8993b', 16) + thickline(segs, INK, 3)
    for i, (px, py) in enumerate(segs):
        b += circ(px, py, 14, '#fffaf0', 3) + T(px, py + 7, str(i + 1), 's').replace('class="s"', 'class="s" style="font-size:17px;stroke:none"')
    return b
b = arm(90, 330) + T(180, 388, 'robot arm: 6 numbers', 's', 'middle')
px = 480
b += rect(px, 150, 100, 100, '#c06a8a', 4) + T(px + 50, 130, 'one pixel', 's')
for i, (c, lab, v) in enumerate(((RED, 'red', 200), ('#5fae4a', 'green', 110), ('#4a7fdf', 'blue', 140))):
    bx = px + 120
    b += rect(bx, 150 + i * 36, 90, 24, '#ffffff', 2.5) + rect(bx, 150 + i * 36, v / 255 * 90, 24, c, 2.5) + T(bx + 98, 170 + i * 36, lab, 's', 'start')
b += T(px + 100, 290, 'colour: 3 numbers', 's')
f = Fmap(500, 330, 200, 67, 99, 5.5, 37.5)
b += india(f, {'_all': '#d7ebb8'}) + f.end(''.join(T(*f.P(lo, la), str(v), 's').replace('class="s"', 'class="s" style="font-size:15px"') for lo, la, v in ((77, 28, 31), (80, 26, 29), (88, 24, 33), (74, 19, 27), (78, 14, 30), (76, 10, 29), (84, 20, 28), (73, 25, 36)))) if False else ''
f = Fmap(560, 320, 200, 68, 98, 6, 37)
b += india(f, {'_all': '#d7ebb8'}) + f.end(''.join(T(*f.P(lo, la), str(v), 's').replace('class="s"', 'class="s" style="font-size:15px"') for lo, la, v in ((77, 28, 31), (80, 24, 29), (88, 24, 33), (74, 19, 27), (78, 14, 30), (76, 10, 29), (84, 19, 28), (72, 25, 36))))
b += T(520, 560, 'weather: lakhs of numbers', 's')
put(U, 'expl.13', b + title('Many numbers, many dimensions'))
# relativity term.20: phone, blue dot, four satellites
U = 'sci.space-time.relativity.L4'
b = phone(400, 440, 130, 200, '#e9efd0')
b += thickline([(350, 460), (450, 420)], '#ffffff', 9) + thickline([(440, 370), (370, 520)], '#ffffff', 9)
b += f'<circle cx="402" cy="440" r="24" fill="#4a90ff" fill-opacity=".3"/>' + circ(402, 440, 11, '#2a6eff', 3.5)
for sx, sy in ((150, 140), (330, 100), (500, 110), (660, 160)):
    b = line((sx, sy + 12), (402, 430), '#9aa0b4', 2.5) + b
    b += sat(sx, sy, 1.5)
put(U, 'term.20', b + title('Satellite navigation') + T(400, 570, 'timing signals from four satellites fix the blue dot', 's'))
# space term.7: two square corners make a straight line of 180 degrees
U = 'sci.space-time.space.L4'
b = thickline([(80, 380), (720, 380)], INK, 6) + thickline([(400, 380), (400, 150)], INK, 6)
b += thickline([(400 - 36, 380), (400 - 36, 344), (400, 344)], '#d7263d', 4) + thickline([(400 + 36, 380), (400 + 36, 344), (400, 344)], '#d7263d', 4)
b += T(340, 322, '90\u00b0', 't') + T(460, 322, '90\u00b0', 't')
b += f'<path d="M110,410 L110,420 L690,420 L690,410" fill="none" stroke="{INK}" stroke-width="4"/>' + T(400, 462, '90\u00b0 + 90\u00b0 = 180\u00b0', 't') + T(400, 498, 'together they make a straight edge', 's')
put(U, 'term.7', b + title('Degree'))

# ============ heat and mass ============
U = 'sci.states.expanding-when-hot.L3'
def beaker(x, y, w, h, fill, lvl=.7): return (f'<path d="M{x-w/2},{y-h} L{x-w/2},{y} Q{x-w/2},{y+8} {x-w/2+10},{y+8} L{x+w/2-10},{y+8} Q{x+w/2},{y+8} {x+w/2},{y} L{x+w/2},{y-h}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    f'<path d="M{x-w/2+2},{y-h*lvl} L{x-w/2+2},{y} Q{x-w/2+2},{y+6} {x-w/2+10},{y+6} L{x+w/2-10},{y+6} Q{x+w/2-2},{y+6} {x+w/2-2},{y} L{x+w/2-2},{y-h*lvl}Z" fill="{fill}"/>')
b = beaker(190, 420, 150, 170, '#f28c6a') + ''.join(f'<path d="M{190+dx},{250} q-12,-22 0,-44 q12,-22 0,-44" fill="none" stroke="#c0584a" stroke-width="5" stroke-linecap="round"/>' for dx in (-40, 0, 40))
b += T(190, 470, 'hot water', 's') + T(190, 530, 'loses', 't')
b += poly([(520, 330), (700, 330), (684, 300), (536, 300)], '#b8bcc8', 4) + circ(610, 288, 10, '#9aa0b4', 3.5) + T(610, 390, 'lid', 's') + T(610, 530, 'gains', 't')
b += arrowl([(290, 330), (500, 320)], RED, 8) + T(396, 296, 'heat', 's')
b += T(400, 128, '?', 't').replace('class="t"', 'class="t" style="font-size:78px"') + T(400, 176, 'energy', 't')
b += T(400, 574, 'the two numbers match', 's')
put(U, 'term.7', b + title('Energy: what the water loses, the lid gains'))

U = 'sci.states.expanding-when-hot.L4'
def bottle(x, y, fill): return poly([(x - 14, y - 150), (x + 14, y - 150), (x + 14, y - 112), (x + 46, y - 84), (x + 46, y), (x - 46, y), (x - 46, y - 84), (x - 14, y - 112)], fill, 4)
b = bottle(200, 420, '#fffaf0') + f'<rect x="156" y="358" width="88" height="60" fill="#8ec5ee"/>' + bottle(200, 420, 'none') + line((146, 358), (254, 358), RED, 4)
b += T(200, 462, '1 litre', 't') + T(200, 490, 'bottle', 's')
bx = 560
b += f'<path d="M{bx-90},{300} L{bx+90},{300} L{bx+70},{420} L{bx-70},{420}Z" fill="#b8bcc8" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += f'<path d="M{bx-67},{398} L{bx+67},{398} L{bx+70},{420} L{bx-70},{420}Z" fill="#8ec5ee"/>' + line((bx - 74, 398), (bx + 74, 398), RED, 4)
b += f'<path d="M{bx-90},{300} Q{bx},{230} {bx+90},{300}" fill="none" stroke="{INK}" stroke-width="5"/>' + T(bx, 462, '1 litre', 't') + T(bx, 490, 'bucket', 's')
b += T(380, 380, '=', 't').replace('class="t"', 'class="t" style="font-size:60px"') + T(400, 560, 'the same amount of water, the same volume', 's')
put(U, 'term.9', b + title('Volume'))

# invar tape
cx, cy = 380, 330
b = rect(120, 380, 520, 36, '#ffe9a8', 4) + ''.join(line((140 + k * 20, 380), (140 + k * 20, 380 + (22 if k % 5 == 0 else 12)), INK, 2.5) for k in range(26))
b += circ(cx - 160, cy - 10, 108, '#f6c744', 5) + circ(cx - 160, cy - 10, 64, '#fffaf0', 4) + rect(cx - 214, cy - 30, 108, 40, '#ffffff', 3, 4) + T(cx - 160, cy - 2, 'INVAR', 's').replace('class="s"', 'class="s" style="font-size:19px"')
b += rect(120, 380, 40, 36, '#ffe9a8', 4)[:0]
b += arrowl([(600, 500), (640, 500)], RED, 6) + T(520, 508, 'grows very little', 's', 'end') + line((630, 416), (630, 470), INK, 2.5, '3 5')
b += T(240, 470, 'tape in its case', 's')
put(U, 'term.17', f'<g transform="translate(0 -70)">{b}</g>' + title('Invar: a tape that hardly grows'))

b = rect(120, 250, 400, 250, '#f6c744', 5) + poly([(100, 250), (320, 150), (540, 250)], '#c0584a', 5) + rect(290, 340, 60, 160, '#a0693a', 4) + rect(160, 300, 80, 70, '#ffe9a8', 4) + line((200, 300), (200, 370), INK, 3) + line((160, 335), (240, 335), INK, 3)
b += line((40, 500), (760, 500), '#9a7f58', 6)
b += rect(362, 270, 150, 80, '#2f5d4a', 3, 4) + ct(437, 304, '13 m', 24) + ct(437, 338, '26 degrees', 24)
b += rect(570, 260, 40, 240, '#8a5a2b', 4) + circ(590, 220, 62, '#4f9a45', 5) + circ(540, 250, 44, '#5fae4a', 5) + circ(646, 252, 44, '#5fae4a', 5)
b += thickline([(40, 520), (760, 520)], '#555', 8) + ''.join(line((60 + k * 40, 508), (60 + k * 40, 532), '#a0693a', 6) for k in range(18)) + T(320, 120, 'yellow gate hut', 's')[:0]
put(U, 'story.3', b + title('Chalk marks on the hut wall'))

# ============ batch: scale, constants, history, atoms ============
U = 'sci.states.floating-and-sinking.L4'
b = poly([(200, 480), (600, 480), (570, 330), (230, 330)], '#9aa0b4', 5) + rect(210, 470, 380, 28, '#6b6f86', 4, 8)
b += rect(300, 350, 200, 70, '#cfe9d6', 4, 6) + ct(400, 402, '4 g', 46, 'middle', INK)
b += rect(240, 300, 320, 28, '#c8ccd8', 4, 8) + line((260, 306), (540, 306), '#ffffff', 4)
b += circ(400, 262, 54, '#d9dce6', 5) + circ(400, 262, 40, '#e8c34a', 4) + T(400, 272, '\u20b91', 't')
b += T(400, 540, 'mass', 't') + arrowl([(400, 505), (400, 520)], INK, 3)[:0] + T(400, 572, 'a one-rupee coin: about 4 grams of stuff', 's')
put(U, 'term.2', b + title('Mass, read in grams'))

U = 'sci.states.expanding-when-hot.L5'
b = rect(60, 130, 400, 220, '#fffaf0', 5, 14) + sup(260, 215, 'k = 1.380649 \u00d7 10', '\u221223', 'middle', 't').replace('<text class="t"', '<text class="t" style="font-size:36px"') + T(260, 262, 'joules per kelvin', 't') + T(260, 318, 'an exact number since 2019', 's')
b += T(260, 172, 'Boltzmann constant', 's')
tx = 600
b += rect(tx - 16, 120, 32, 260, '#fffaf0', 4, 16) + circ(tx, 400, 36, '#d7263d', 4) + rect(tx - 7, 200, 14, 190, '#d7263d', 0) + T(tx + 60, 170, 'kelvin', 't', 'start')
b += ''.join(line((tx + 16, 140 + k * 24), (tx + 30, 140 + k * 24), INK, 3) for k in range(9))
b += arrowl([(466, 240), (546, 240)], RED, 7) + T(502, 222, 'fixes', 's')
b += T(400, 470, 'k links temperature to the average', 's') + T(400, 500, 'energy of movement of the particles.', 's')
put(U, 'term.33', b + title('The number that defines the kelvin'))

U = 'sci.states.liquids-up-close.L5'
b = rect(330, 70, 140, 40, '#b8bcc8', 4, 10) + thickline([(400, 110), (400, 130)], INK, 5)
zz = [(400, 130)] + [(400 + (14 if k % 2 else -14), 130 + 14 * (k + 1)) for k in range(8)] + [(400, 262)]
b += thickline(zz, INK, 4) + rect(380, 262, 40, 120, '#e9efd0', 4, 6) + line((400, 380), (400, 410), INK, 4)
b += rect(396, 294, 8, 8, '#d7263d', 0) + line((388, 298), (412, 298), '#d7263d', 4) + ''.join(line((420, 270 + k * 10), (432, 270 + k * 10), INK, 2) for k in range(10)) + T(444, 298, '1', 's', 'start') + T(444, 338, '0', 's', 'start')
b += f'<path d="M400,430 Q340,400 330,460 Q326,520 372,530 Q400,540 428,530 Q474,520 470,460 Q460,400 400,430Z" fill="#d7263d" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + thickline([(400, 430), (404, 406)], '#6b4a2a', 6) + f'<path d="M404,418 q22,-18 36,-6 q-14,16 -36,6Z" fill="#5fae4a" stroke="{INK}" stroke-width="3"/>'
b += T(570, 330, '1 newton', 't', 'start') + T(570, 360, 'about the pull of', 's', 'start') + T(570, 384, 'one small apple', 's', 'start') + arrowl([(560, 340), (470, 320)], INK, 3)
put(U, 'term.7', b + title('A newton on a spring balance'))

U = 'sci.states.plasma.L4'
def atom(x, y, r, col, n, lab):
    b = circ(x, y, r, col, 4) + circ(x, y, 9 + (3 if n > 10 else 0) + (3 if n > 20 else 0), '#3a4268', 3)
    return b
b = ''
for i, (name, r, col, z) in enumerate((('hydrogen', 28, '#9fd0ee', 1), ('sodium', 60, '#f0b45a', 11), ('iron', 46, '#c97a6a', 26))):
    cx = 130 + i * 190
    for j, dx in enumerate((-1, 1)):
        yy = 270 + j * 120
        b += circ(cx, yy, r * .9, col, 4) + circ(cx, yy, 7 + z ** .33 * 2, '#3a4268', 3)
    b += T(cx, 190, name, 't') + T(cx, 484, f'centre: {z}', 's') + T(cx, 508, 'proton' + ('' if z == 1 else 's'), 's')
b += rect(590, 220, 170, 150, '#fffaf0', 5, 12) + T(675, 280, 'element', 't') + T(675, 316, 'one kind', 's') + T(675, 340, 'of atom', 's')
b += arrowl([(560, 296), (586, 296)], INK, 4)
put(U, 'term.16', b + title('Atoms of one element share a centre') + T(400, 570, 'same count of protons in every atom of a kind', 's'))

U = 'sci.states.properties-of-water.L5'
def tray(x, y, fill, lab): return poly([(x - 90, y - 60), (x + 90, y - 60), (x + 70, y + 20), (x - 70, y + 20)], '#b8bcc8', 4) + f'<path d="M{x-84},{y-46} L{x+84},{y-46} L{x+68},{y+8} L{x-68},{y+8}Z" fill="{fill}"/>' + T(x, y + 66, lab, 't')
b = rect(60, 130, 680, 330, '#e8f4fb', 6, 20) + T(400, 172, 'freezer', 's')
b += tray(230, 290, '#f1b090', 'hot mix') + tray(570, 290, '#f6e3d3', 'cooler mix')
b += ''.join(f'<path d="M{230+dx},{210} q-10,-18 0,-34" fill="none" stroke="#c0584a" stroke-width="4" stroke-linecap="round"/>' for dx in (-30, 0, 30))
b += T(400, 520, 'Which turns to ice cream first?', 't') + T(400, 556, 'Erasto Mpemba asked this in 1963', 's')
put(U, 'term.39', b + title('Hot or cooler: the Mpemba question'))

# ============ gas-laws: history timeline, old ideas, thin air ============
U = 'sci.states.gas-laws.L5'
def pane(x, w=170): return rect(x - w / 2, 150, w, 200, '#fffaf0', 4, 10)
b = thickline([(60, 420), (740, 420)], INK, 5)
xs = (130, 290, 450, 650)
for x, yr in zip(xs, ('1738', '1845', '1866', '1908')): b += circ(x, 420, 11, RED, 3.5) + T(x, 466, yr, 't')
# 1738: page with dots in a box
b += rect(80, 160, 100, 180, '#ffffff', 3) + rect(96, 190, 68, 68, 'none', 3) + ''.join(circ(105 + (k * 37) % 50, 200 + (k * 23) % 48, 3.5, INK, 0) for k in range(9)) + ''.join(line((92, 284 + k * 14), (168, 284 + k * 14), '#9aa0b4', 3) for k in range(4))
b += T(130, 372, 'Bernoulli\u2019s book', 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(130, 394, 'dots in a box', 's').replace('class="s"', 'class="s" style="font-size:17px"')
# 1845: paper with red stamp
b += rect(240, 160, 100, 180, '#ffffff', 3) + ''.join(line((254, 184 + k * 16), (326, 184 + k * 16), '#9aa0b4', 3) for k in range(7)) + f'<g transform="rotate(-18 290 260)"><rect x="248" y="240" width="84" height="34" rx="4" fill="none" stroke="#d7263d" stroke-width="5"/><text x="290" y="265" text-anchor="middle" style="font:800 20px sans-serif;fill:#d7263d">NO</text></g>'
b += T(290, 372, 'Waterston\u2019s paper', 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(290, 394, 'turned away', 's').replace('class="s"', 'class="s" style="font-size:17px"')
# 1866: swinging disc in a jar
b += rect(405, 150, 90, 20, '#9aa0b4', 3) + line((450, 170), (450, 250), INK, 3) + rect(404, 190, 92, 150, '#e8f4fb', 4, 8) + f'<ellipse cx="450" cy="256" rx="34" ry="7" fill="#e8c34a" stroke="{INK}" stroke-width="3.5"/>' + arc(450, 190, 100, 55, 125, INK, 2.5, '4 5') + ''.join(circ(420 + (k * 29) % 62, 205 + (k * 41) % 120, 2.2, '#6b6f86', 0) for k in range(10))
b += T(450, 372, 'the Maxwells\u2019 disc', 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(450, 394, 'slows in air', 's').replace('class="s"', 'class="s" style="font-size:17px"')
# 1908: grains seen through a microscope
b += circ(650, 250, 88, '#e8f4fb', 5) + ''.join(thickline([(650 + dx, 250 + dy), (650 + dx + 16, 250 + dy - 10), (650 + dx + 8, 250 + dy + 12), (650 + dx + 24, 250 + dy + 8)], '#9aa0b4', 2.5) + circ(650 + dx + 24, 250 + dy + 8, 8, '#a0693a', 2.5) for dx, dy in ((-50, -40), (10, -48), (-34, 18), (24, 14), (-8, -6)))
b += T(650, 372, 'Perrin\u2019s grains', 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(650, 394, 'jiggle in water', 's').replace('class="s"', 'class="s" style="font-size:17px"')
put(U, 'expl.19', b + title('Flying particles: a long road to proof'))

# old ideas: India, Greece, Egypt
def panel(x, col, lab, sub1, sub2):
    return rect(x, 110, 232, 400, col, 5, 12) + T(x + 116, 146, lab, 't') + T(x + 116, 470, sub1, 's') + T(x + 116, 496, sub2, 's')
b = panel(30, '#f3e3b8', 'India', 'we feel vayu', 'and see leaves move') + panel(284, '#f0e0c0', 'Greece', 'air thickens:', 'cloud, water, stone') + panel(538, '#efdcb0', 'Egypt', 'squeezed air has', 'tiny gaps (Hero)')
lx = 146
b += thickline([(lx, 440), (lx, 360)], '#8a5a2b', 7) + f'<path d="M{lx},360 Q{lx+40},300 {lx+110},330 Q{lx+50},350 {lx},360Z" fill="#5fae4a" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += ''.join(arrowl([(46, y), (110, y - 6)], '#2a6eaf', 5) for y in (230, 290, 350)) + T(146, 200, 'wind', 's')
fx = 400
b += f'<path d="M{fx-14},190 L{fx-14},230 L{fx-46},290 Q{fx-52},330 {fx},330 Q{fx+52},330 {fx+46},290 L{fx+14},230 L{fx+14},190" fill="#e8f4fb" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + T(fx, 312, 'air', 's')
b += arrowl([(fx, 352), (fx, 372)], INK, 4) + cloud(fx - 40, 402, .6) + drop(fx + 4, 402, 1.1) + poly([(fx + 20, 416), (fx + 36, 388), (fx + 56, 392), (fx + 66, 416)], '#9aa0b4', 3)
px = 654
b += rect(px - 40, 240, 80, 80, '#e8f4fb', 4) + ''.join(circ(px - 28 + (k * 23) % 56, 262 + (k * 17) % 40, 2.5, INK, 0) for k in range(8)) + rect(px - 40, 214, 80, 26, '#9aa0b4', 3) + line((px, 176), (px, 214), INK, 6) + line((px - 24, 176), (px + 24, 176), INK, 8)
b += T(px, 342, 'piston pump', 's')
b += poly([(px - 50, 362), (px + 40, 362), (px + 40, 396), (px - 50, 396)], '#c98b4a', 3) + ''.join(line((px - 50 + k * 15, 362), (px - 50 + k * 15, 396), INK, 2.5) for k in range(1, 6)) + poly([(px + 40, 372), (px + 66, 380), (px + 40, 384)], '#6b6f86', 3) + T(px, 420, 'bellows', 's')
put(U, 'expl.20', b + title('Old questions about air') + T(400, 580, 'three views, long before the gas rules', 's'))

# thin air on a high plateau
b = rect(30, 100, 740, 330, '#cfe9f7', 4, 8) + poly([(30, 430), (30, 380), (220, 360), (330, 250), (480, 240), (600, 268), (770, 258), (770, 430)], '#c9b87f', 4)
b += poly([(30, 430), (30, 400), (240, 396), (330, 405), (770, 410), (770, 430)], '#7fb35a', 3)[:0]
b += T(130, 410, 'plain', 's') + T(540, 296, 'high plateau', 's') + arrowl([(700, 440), (700, 262)], INK, 3)[:0]
for k in range(46): b += circ(60 + (k * 53) % 190, 120 + (k * 37) % 230, 3.5, '#6b6f86', 0)
for k in range(14): b += circ(370 + (k * 71) % 380, 120 + (k * 29) % 100, 3.5, '#6b6f86', 0)
b += T(145, 124, 'more air', 's') + T(560, 124, 'thinner air', 's')
b += rect(250, 470, 300, 90, '#fffaf0', 4, 10)
for k in range(5):
    x0 = 275 + k * 20 if False else 0
b += T(400, 505, 'a gene form that helps', 's') + T(400, 532, 'the body cope with thin air', 's')
b += line((500, 470), (540, 320), INK, 2.5, '4 5')
put(U, 'term.32', b + title('Living high up, where the air is thin'))

# ============ weather and forecasts ============
def tv(x, y, w, h, inner, col='#3a4268'): return rect(x, y, w, h, col, 5, 14) + inner + rect(x + w / 2 - 50, y + h, 100, 14, '#6b6f86', 3) + rect(x + w / 2 - 80, y + h + 12, 160, 12, '#6b6f86', 3)
def indiamap(x, y, h):
    f = Fmap(x, y, h, 67, 99, 6, 36.5)
    return f, india(f, {'_all': '#d7ebb8'})
b = tv(210, 90, 380, 400, f'<rect x="224" y="104" width="352" height="372" rx="8" fill="#bfe3f5"/>')
f, im = indiamap(232, 108, 360)
b += im + f.end(rain_sym(*f.P(76.5, 12), .75) + sun(*f.P(78, 28), 22) .replace('', '') if False else rain_sym(*f.P(75.5, 14), .7) + sun(*f.P(79, 27), 20))
put('sci.weather.clouds-and-rain.L3', 'term.39', b + title('A weather map on the television'))
f, im = indiamap(232, 108, 360)
b = tv(210, 90, 380, 400, f'<rect x="224" y="104" width="352" height="372" rx="8" fill="#bfe3f5"/>') + im + f.end(rain_sym(*f.P(75.5, 14), .7)) + rect(236, 410, 130, 52, '#fffaf0', 3, 8) + ct(301, 448, '70 %', 34, 'middle', INK)
put('sci.weather.monsoon-and-oceans.L4', 'term.40', b + title('Chance of rain, on the weather map'))
f, im = indiamap(232, 108, 360)
b = tv(210, 90, 380, 400, f'<rect x="224" y="104" width="352" height="372" rx="8" fill="#bfe3f5"/>') + im + f.end(rain_sym(*f.P(75.5, 14), .7) + rain_sym(*f.P(87, 22), .6)) + rect(236, 118, 150, 48, '#fffaf0', 3, 8) + T(311, 152, 'tomorrow', 't')
put('sci.weather.climate-science.L5', 'term.38', b + title('A forecast: rain, tomorrow'))

# monsoon onset calendar
U = 'sci.weather.monsoon-and-oceans.L4'
b = rect(50, 100, 380, 430, '#fffaf0', 5, 12) + rect(50, 100, 380, 62, '#d7263d', 5, 12) + ct(240, 144, 'JUNE', 36)
for k in range(30):
    c, r = k % 6, k // 6
    b += T(100 + c * 58, 300 + r * 46 + 6, str(k + 1), 's')
b += f'<circle cx="100" cy="306" r="24" fill="none" stroke="#d7263d" stroke-width="5"/>' + rain_sym(112, 222, .85) + T(240, 200, 'rain arrives', 's', 'start')
f = Fmap(500, 150, 300, 70, 82, 7, 21)
b += india(f, {'_all': '#d7ebb8', 'Kerala': '#ffd84a'}) + f.end(pin(*f.P(76.3, 10.2), RED, 11))
kx, ky = f.P(76.3, 10.2)
b += T(kx - 22, ky + 8, 'Kerala', 't', 'end')
put(U, 'term.19', b + title('Monsoon onset: about 1 June'))

# ---- notebooks and tables
def notebook(x, y, w, h): return rect(x, y, w, h, '#fffdf4', 5, 8) + ''.join(thickline([(x + 14, y + 40 + k * 34), (x + w - 14, y + 40 + k * 34)], '#cfe0ef', 2) for k in range((h - 50) // 34)) + thickline([(x + 44, y + 6), (x + 44, y + h - 6)], '#e8a0a0', 2) + ''.join(circ(x, y + 30 + k * 60, 7, '#9aa0b4', 2) for k in range(h // 60))
def pencil(x, y, ang=-25): return f'<g transform="translate({x} {y}) rotate({ang})"><rect x="0" y="-8" width="150" height="16" fill="#f6c744" stroke="{INK}" stroke-width="3"/><polygon points="0,-8 -26,0 0,8" fill="#f1d6a8" stroke="{INK}" stroke-width="3"/><polygon points="-18,-3 -26,0 -18,3" fill="{INK}"/><rect x="138" y="-8" width="12" height="16" fill="#e8838f" stroke="{INK}" stroke-width="3"/></g>'
tick = lambda x, y: thickline([(x - 10, y), (x - 3, y + 9), (x + 12, y - 12)], '#2a9d8f', 6)
cross = lambda x, y: thickline([(x - 9, y - 9), (x + 9, y + 9)], '#d7263d', 6) + thickline([(x - 9, y + 9), (x + 9, y - 9)], '#d7263d', 6)
U = 'sci.weather.forecasting.L3'
b = notebook(90, 70, 560, 400) + rain_sym(540, 110, .5) + sun(600, 110, 18)
cols = (270, 400, 540)
for x, h in zip(cols, ('PAATI', 'THE APP', 'ARJUN')): b += T(x, 170, h, 's')
b += line((100, 186), (640, 186), INK, 3) + ''.join(line((x - 62, 150), (x - 62, 440), INK, 2.5) for x in (334, 470))[:0]
b += line((334, 150), (334, 440), INK, 2.5) + line((470, 150), (470, 440), INK, 2.5) + line((205, 150), (205, 440), INK, 2.5)
for r, (day, marks) in enumerate((('Fri', (1, 1, 1)), ('Sat', (1, 1, 0)))):
    y = 238 + r * 80; b += T(150, y + 7, day, 's') + line((100, y + 38), (640, y + 38), '#9aa0b4', 2)
    for x, m_ in zip(cols, marks): b += tick(x, y) if m_ else cross(x, y)
b += pencil(520, 520, -12)
put(U, 'story.2', b + title('Who was right? Paati, the app or Arjun'))

U = 'sci.weather.weather.L3'
b = notebook(80, 80, 640, 420) + T(400, 140, 'Weather Diary', 't')
hs = ('Date', 'Time', 'Temperature', 'Sky', 'Wind'); xs = (140, 230, 340, 470, 570)
xe = (190, 280, 450, 520, 700)
b += ''.join(line((x, 170), (x, 470), INK, 2.5) for x in (200, 290, 465, 535)) + line((100, 200), (700, 200), INK, 3) + line((100, 440), (700, 440), '#9aa0b4', 2)
for x, h in zip((150, 245, 377, 500, 618), hs): b += T(x, 192, h, 's').replace('class="s"', 'class="s" style="font-size:18px"')
for k in range(1, 5): b += line((100, 200 + k * 48), (700, 200 + k * 48), '#9aa0b4', 2)
b += f'<text x="377" y="226" text-anchor="middle" style="font:800 20px sans-serif;fill:#d7263d;stroke:none" transform="rotate(-4 377 226)">Shade only</text>'
b += T(377, 300, 'in the shade', 's').replace('class="s"', 'class="s" style="font-size:16px;opacity:.0"') + pencil(520, 540, -10)
put(U, 'story.3', b)

U = 'sci.what-is-life.cells-divide.L5'
b = poly([(40, 560), (40, 470), (760, 470), (760, 560)], '#b8bcc8', 5) + line((40, 470), (760, 470), INK, 5) + rect(40, 440, 720, 30, '#d8dbe6', 4)
b += notebook(200, 90, 400, 350)[:0] + f'<g transform="rotate(-3 400 270)">{notebook(200, 90, 400, 350)}' + T(400, 144, 'tail, in millimetres', 's')
for k, v in enumerate((14, 11, 8, 5)): b += ct(330, 214 + k * 52, str(v), 40, 'middle', INK) + line((260, 226 + k * 52), (400, 226 + k * 52), '#cfe0ef', 2) + thickline([(430, 206 + k * 52), (430 + v * 8, 206 + k * 52)], '#6b4a2a', 7)
b += '</g>' + pencil(560, 440, -8)
put(U, 'story.4', b + title('A column of numbers, day by day'))

# climate-science: ice strip model
U = 'sci.weather.climate-science.L5'
b = ''
for k in range(10): b += rect(70 + k * 66, 300, 64, 64, '#fffaf0', 4)
for k in range(5): b += circ(102 + k * 66, 332, 20, '#ffffff', 4)
b += circ(102 + 5 * 66, 160, 20, '#ffffff', 4) + arrowl([(432, 200), (432, 290)], INK, 4, '3 8') + T(480, 210, 'lift one off', 's', 'start')
b += line((70, 470), (730, 470), INK, 4) + ''.join(line((70 + k * 82.5, 470), (70 + k * 82.5, 486), INK, 3) + T(70 + k * 82.5, 520, str(k), 's') for k in range(9))
b += pin(70 + 1 * 82.5, 440, '#4a7fdf', 14) + arrowl([(75, 420), (140, 420)], '#4a7fdf', 5) + T(110, 400, 'marker', 's')
put(U, 'setup.e1.1', b + title('Marker up to 1, one counter off'))

U = 'sci.weather.clouds-and-rain.L4'
def tumbler(x, y, fill, fog=False, lab=''):
    b = poly([(x - 56, y - 160), (x + 56, y - 160), (x + 44, y), (x - 44, y)], '#e8f4fb', 5)
    b += f'<path d="M{x-52},{y-110} L{x+52},{y-110} L{x+42},{y-4} L{x-42},{y-4}Z" fill="{fill}" fill-opacity=".85"/>' + poly([(x - 56, y - 160), (x + 56, y - 160), (x + 44, y), (x - 44, y)], 'none', 5)
    if fog: b += f'<ellipse cx="{x}" cy="{y-70}" rx="40" ry="38" fill="#d9dce6" fill-opacity=".9"/>' + ''.join(circ(x - 20 + k * 13, y - 72 + (k % 2) * 16, 3, '#ffffff', 0) for k in range(4))
    return b
b = tumbler(260, 440, '#e8f4fb') .replace('', '') + tumbler(260, 440, '#bfe3f5', True) + ice_ if False else ''
b = tumbler(250, 440, '#9fd0ee', True) + ''.join(rect(204 + k * 18, 298 + (k % 2) * 12, 16, 16, '#ffffff', 2.5, 3) for k in range(5)) + T(250, 490, 'C', 't')
b += phone(560, 340, 150, 250, '#1f2a5c') + ct(560, 360, '0:40', 54, 'middle', '#ffd84a') + T(560, 490, 'stopwatch', 's')
b += arrowl([(330, 340), (470, 340)], INK, 4)[:0] + T(250, 140, 'grey patch of fog', 's') + arrowl([(250, 150), (250, 365)], INK, 3)[:0] + line((250, 150), (252, 345), INK, 2.5, '4 5')
put(U, 'setup.e1.2', b + title('Fog patch on tumbler C at 40 seconds'))

# ============ forecasting figures ============
U = 'sci.weather.forecasting.L5'
def panelbox(x, y, w, h): return rect(x, y, w, h, '#bfe3f5', 4, 6)
fp = lambda x: Fmap(x, 130, 238, 68, 98, 6, 36.5)
# expl.11: readings, model, blended
pts_ = ((77, 28), (80, 25), (73, 22), (86, 23), (78, 18), (82, 16), (76, 12), (79, 10), (88, 26), (72, 30), (91, 22))
vals = (31, 29, 33, 28, 32, 30, 29, 31, 27, 34, 26)
def contours(f, d=0): return ''.join(f'<path d="M{f.P(66, la)[0]:.0f},{f.P(66, la)[1]:.0f} Q{f.P(80, la+4+d)[0]:.0f},{f.P(80, la+4+d)[1]-12:.0f} {f.P(100, la)[0]:.0f},{f.P(100, la)[1]:.0f}" fill="none" stroke="#d7263d" stroke-width="3" opacity=".75"/>' for la in (10, 16, 22, 28, 34))
b = ''
for i, x in enumerate((24, 288, 552)):
    f = fp(x)
    b += india(f, {'_all': '#e9efd0'})
    lay = ''
    if i == 0: lay += ''.join(circ(*f.P(lo, la), 7, '#2a6eaf', 2.5) for lo, la in pts_)
    if i == 1: lay += contours(f)
    if i == 2: lay += contours(f, 1) + ''.join(circ(*f.P(lo, la), 7, '#2a6eaf', 2.5) for lo, la in pts_)
    b += f.end(lay)
b += T(133, 470, 'readings', 't') + T(133, 500, 'scattered dots', 's') + T(397, 470, 'model', 't') + T(397, 500, 'smooth, may drift', 's') + T(661, 470, 'blended', 't') + T(661, 500, 'pulled to readings', 's')
b += T(265, 290, '+', 't').replace('class="t"', 'class="t" style="font-size:56px"')[:0] + ct(265, 270, '+', 50, 'middle', INK) + ct(529, 270, '=', 50, 'middle', INK)
put(U, 'expl.11', b + title('Readings and model blended into one start'))

# expl.16: a blank patch, a coarse grid with a hidden cloud, two paths drifting apart
b = ''
f = Fmap(30, 140, 240, 68, 98, 6, 36.5)
b += india(f, {'_all': '#e9efd0'}) + f.end(''.join(circ(*f.P(lo, la), 6, '#2a6eaf', 2.5) for lo, la in pts_ if not (74 < lo < 84 and 12 < la < 22)) + ell(f, 79, 17, 5, 5, '#ffffff', .0).replace('fill-opacity="0.0"', 'fill-opacity="0"') + f'<ellipse cx="{f.P(79,17)[0]:.0f}" cy="{f.P(79,17)[1]:.0f}" rx="34" ry="34" fill="#fffaf0" fill-opacity=".9" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' + ct(f.P(79, 17)[0], f.P(79, 17)[1] + 14, '?', 44, 'middle', INK))
b += T(150, 440, 'a patch with', 's') + T(150, 466, 'no readings', 's')
gx, gy = 300, 160
b += rect(gx, gy, 220, 220, '#bfe3f5', 4) + ''.join(line((gx + k * 55, gy), (gx + k * 55, gy + 220), INK, 2.5) + line((gx, gy + k * 55), (gx + 220, gy + k * 55), INK, 2.5) for k in (1, 2, 3))
b += cloud(gx + 82, gy + 112, .32)
b += T(410, 440, 'a cloud smaller', 's') + T(410, 466, 'than one grid box', 's')
px = 560
b += line((px, 160), (px, 380), '#e5e0cf', 0) + thickline([(580, 380), (620, 300), (640, 240), (600, 160)], '#2a6eaf', 6) + thickline([(580, 380), (640, 300), (700, 250), (770, 170)], '#d7263d', 6) + circ(580, 380, 9, INK, 3)
b += T(670, 440, 'two paths from almost', 's') + T(670, 466, 'the same start drift apart', 's')
put(U, 'expl.16', b + title('Three reasons a forecast can go wrong'))

# expl.19: big hall vs one small machine, each with a cyclone map
def cyclone(x, y, r=60):
    b = circ(x, y, r, '#bfe3f5', 4)
    for k in range(3): b += f'<path d="M{x},{y} ' + ' '.join(f'L{x+(8+k*0+j*3.2)*math.cos(j*.5+k*2.09):.1f},{y+(8+j*3.2)*math.sin(j*.5+k*2.09):.1f}' for j in range(1, 17)) + f'" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>'
    return b + circ(x, y, 7, '#bfe3f5', 3)
def rack(x, y): return rect(x, y, 44, 120, '#6b6f86', 4, 4) + ''.join(rect(x + 6, y + 10 + k * 22, 32, 14, '#9aa0b4', 2) + circ(x + 32, y + 17 + k * 22, 2.5, '#5fd07a', 0) for k in range(5))
b = rect(20, 130, 400, 330, '#e6e8f0', 5, 10) + rect(80, 150, 280, 160, '#3a4268', 5, 8) + rect(90, 160, 260, 140, '#bfe3f5', 2) + cyclone(220, 230, 54)
b += ''.join(rack(36 + k * 64, 330) for k in range(6)) + T(220, 500, 'a hall of computers', 's')
b += rect(500, 250, 230, 160, '#3a4268', 5, 12) + rect(512, 262, 206, 136, '#bfe3f5', 2) + cyclone(615, 330, 52) + rect(580, 410, 70, 14, '#6b6f86', 3) + rect(550, 424, 130, 10, '#6b6f86', 3) + T(615, 500, 'one small machine', 's')
b += T(400, 570, 'both show a similar cyclone map', 's')
put(U, 'expl.19', b + title('Big hall and small machine, similar forecast'))

# ============ El Nino model screen, storm screen ============
U = 'sci.weather.monsoon-and-oceans.L5'
f = Flat(110, 110, 360, 190, 120, 290, -35, 35, shift=True)
b = rect(90, 90, 400, 250, '#3a4268', 5, 12) + f.base() + f.end(ell(f, 235, 0, 38, 7, '#e8593b', .65) + arrowl([f.P(190, 0), f.P(240, 0)], RED, 5)) + rect(250, 340, 80, 14, '#6b6f86', 3) + rect(220, 354, 140, 10, '#6b6f86', 3)
b = b.replace(f.base(), f.base().replace('stroke-width="4"', 'stroke-width="4"'))
b += T(300, 80, 'climate model', 's') + T(285, 318, 'warm water spreading', 's', 'middle')[:0]
mon = 'JFMAMJJASOND'
b += ''.join(rect(40 + k * 56, 450, 56, 44, '#fffaf0', 3) + T(68 + k * 56, 480, mon[k], 's') for k in range(12))
b += arrowl([(470, 230), (610, 230), (610, 440)], INK, 4)[:0] + thickline([(300, 330), (300, 420), (68, 420), (68, 445)], INK, 3, '5 6')
b += f'<polygon points="{pts([(68, 450), (56, 428), (80, 428)])}" fill="{INK}"/>' + T(150, 410, 'the model\u2019s pointer: now', 's', 'start')
b += arrowl([(70, 530), (590, 530)], RED, 6) + T(330, 566, 'months before', 's')
b += pin(630, 472, '#d7263d', 14) + rect(560, 372, 200, 50, '#fffaf0', 4, 8) + T(660, 406, 'El Ni\u00f1o', 't') + line((630, 422), (630, 458), INK, 3)
put(U, 'term.32', b + title('A model sees El Ni\u00f1o coming months ahead'))

U = 'sci.what-is-real.other-minds.L4'
f, im = indiamap(232, 108, 360)
b = tv(210, 90, 380, 400, f'<rect x="224" y="104" width="352" height="372" rx="8" fill="#bfe3f5"/>') + im + f.end(cyclone(*f.P(86, 14), 46) + arrowl([f.P(86, 14), f.P(82, 15.2)], RED, 4)[:0])
b += T(400, 540, 'a storm inside the screen', 's') + T(400, 568, 'the screen stays dry', 's')
put(U, 'term.32', b + title('Simulation: a storm on a screen'))

# ============ sound map, lens, virus, rivers ============
def tree(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">' + line((0, 0), (0, 22), '#8a5a2b', 6) + circ(0, -4, 17, '#5fae4a', 3.5) + '</g>'
U = 'sci.sound.noise-and-ears.L5'
b = rect(30, 80, 740, 440, '#e3efc4', 5, 12)
for x, y in ((120, 130), (200, 480), (290, 120), (370, 480), (420, 130), (520, 480), (570, 130), (170, 410), (330, 420), (470, 420), (610, 440), (250, 190), (520, 170), (90, 450), (660, 130)): b += tree(x, y, .9)
b += rect(50, 255, 90, 80, '#c98b4a', 4) + poly([(44, 255), (95, 220), (146, 255)], '#8a5a2b', 4) + ct(95, 306, '104', 30, 'middle', INK) + T(95, 354, 'chenda shed', 's') + T(95, 378, 'at 1 m', 's')
for x, n, lab in ((200, 98, '2 m'), (285, 92, '4 m'), (370, 86, '8 m')):
    r = x - 95
    b += f'<path d="M{95+r*math.cos(-.72):.0f},{295+r*math.sin(-.72):.0f} A{r},{r} 0 0 1 {95+r*math.cos(.72):.0f},{295+r*math.sin(.72):.0f}" fill="none" stroke="#c0584a" stroke-width="4" stroke-dasharray="6 7"/>'
    b += rect(x - 32, 276, 64, 44, '#fffaf0', 3, 8) + T(x, 307, str(n), 't') + T(x, 342, lab, 's')
b += rect(440, 230, 24, 130, '#9aa0b4', 4) + T(452, 384, 'old cattle shed wall', 's') + rect(492, 276, 64, 44, '#fffaf0', 3, 8) + T(524, 307, '74', 't') + T(524, 342, 'far end', 's')
b += rect(620, 240, 120, 100, '#e8d9a8', 4) + poly([(610, 240), (680, 196), (750, 240)], '#c0584a', 4) + rect(640, 262, 44, 48, '#6b6f86', 3) + thickline([(640, 262), (684, 310)], '#9aa0b4', 6) + T(680, 362, 'house, window', 's') + T(680, 386, 'under a blanket', 's') + rect(698, 268, 36, 28, '#fffaf0', 3, 6) + ct(716, 288, '71', 22, 'middle', INK)
put(U, 'story.3', b + title('The sound falls with every step away') + T(400, 560, 'a sketch of the grove, not to scale; numbers are decibels', 's'))

U = 'sci.what-is-life.cells.L3'
b = rect(120, 330, 560, 22, '#dfe9f2', 4, 4) + f'<path d="M330,330 Q330,250 400,250 Q470,250 470,330Z" fill="#bfe3f5" stroke="{INK}" stroke-width="5"/>' + T(400, 420, 'a tiny letter under the drop', 's')
b += ct(400, 392, 'a', 40, 'middle', INK)
eye = f'<path d="M340,90 Q400,40 460,90 Q400,140 340,90Z" fill="#ffffff" stroke="{INK}" stroke-width="4"/>' + circ(400, 90, 18, '#6b4a2a', 3) + circ(400, 90, 8, INK, 0)
b += eye
b += thickline([(386, 372), (360, 330), (372, 250), (392, 140)], '#f2a516', 3) + thickline([(414, 372), (440, 330), (428, 250), (408, 140)], '#f2a516', 3)
b += thickline([(372, 250), (352, 330), (344, 400)], '#f2a516', 2, '4 6') + thickline([(428, 250), (448, 330), (456, 400)], '#f2a516', 2, '4 6')
b += T(560, 300, 'LENS', 't', 'start') + line((552, 296), (452, 285), INK, 2.5) + T(520, 98, 'EYE', 't', 'start') + line((512, 90), (474, 90), INK, 2.5)
b += T(120, 460, 'clear plastic strip', 's', 'start')[:0] + T(180, 360, 'clear strip', 's')
put(U, 'expl.4', b + title('A drop of water makes a small letter look big'))

# virus: six steps around a cell
U = 'sci.what-is-life.edge-of-life.L5'
def vir(x, y, r=11, coat=True):
    b = ''.join(line((x + r * math.cos(a), y + r * math.sin(a)), (x + (r + 8) * math.cos(a), y + (r + 8) * math.sin(a)), INK, 2.5) + circ(x + (r + 9) * math.cos(a), y + (r + 9) * math.sin(a), 2.6, '#d7263d', 0) for a in [k * math.pi / 4 for k in range(8)]) if coat else ''
    return b + (circ(x, y, r, '#f2a516', 3) if coat else '') + f'<path d="M{x-6},{y} q3,-6 6,0 t6,0" fill="none" stroke="#6b4a2a" stroke-width="2.5"/>'
def stepbox(cx, cy, n, word, icon):
    return rect(cx - 90, cy - 62, 180, 124, '#fffaf0', 4, 10) + circ(cx - 70, cy - 42, 13, '#d7263d', 2.5) + ct(cx - 70, cy - 36, str(n), 17, 'middle', '#ffffff') + icon + T(cx, cy + 52, word, 's').replace('class="s"', 'class="s" style="font-size:19px"')
def mem(cx, cy, r=90, a0=200, a1=340): return arc(cx, cy, r, a0, a1, '#2a9d8f', 7)
ic = lambda cx, cy, k: ''
icons = {}
ex = lambda cx, cy: mem(cx, cy + 62, 60, 218, 322)
icons[1] = lambda cx, cy: ex(cx, cy) + vir(cx, cy - 6, 10) + line((cx, cy + 16), (cx, cy + 22), INK, 3)[:0]
icons[2] = lambda cx, cy: ex(cx, cy) + vir(cx + 0, cy + 8, 10) + arrowl([(cx + 40, cy - 22), (cx + 18, cy + 0)], INK, 3)
icons[3] = lambda cx, cy: ex(cx, cy) + ''.join(line((cx - 20 + k * 20, cy - 18), (cx - 12 + k * 20, cy - 6), '#f2a516', 5) for k in range(3)) + f'<path d="M{cx-20},{cy+8} q8,-14 16,0 t16,0 t16,0" fill="none" stroke="#6b4a2a" stroke-width="3.5"/>'
icons[4] = lambda cx, cy: ex(cx, cy) + ''.join(f'<path d="M{cx-34+(k%2)*8},{cy-10+k*13} q8,-12 16,0 t16,0 t16,0" fill="none" stroke="#6b4a2a" stroke-width="3.5"/>' for k in range(3)) + ''.join(circ(cx + 30 + k * 8, cy - 10 + k * 12, 4, '#9aa0b4', 1.5) for k in range(3))
icons[5] = lambda cx, cy: ex(cx, cy) + vir(cx - 26, cy - 2, 9) + vir(cx + 6, cy - 12, 9) + vir(cx + 30, cy + 6, 9, True)
icons[6] = lambda cx, cy: ex(cx, cy) + vir(cx - 14, cy + 14, 9) + vir(cx + 20, cy - 12, 9) + arrowl([(cx - 8, cy + 6), (cx + 30, cy - 18)], INK, 3)
words = ('attach', 'enter', 'coat comes off', 'genome copied', 'new particles built', 'leave')
b = circ(400, 320, 70, '#a9d6a3', 5) + circ(400, 320, 24, '#f4c987', 4) + T(400, 330, 'cell', 's')
for k in range(6):
    a = math.radians(-90 + k * 60); cx, cy = 400 + 270 * math.cos(a), 320 + 205 * math.sin(a)
    b = f'<path d="M{400+78*math.cos(a):.0f},{320+78*math.sin(a):.0f} L{cx:.0f},{cy:.0f}" stroke="#c9cbd8" stroke-width="4" stroke-dasharray="4 6"/>' + b
    b += stepbox(cx, cy, k + 1, words[k], icons[k + 1](cx, cy - 14))
put(U, 'expl.2', b + T(400, 40, 'How a cell copies a virus', 't')[:0])

# ---- rivers
U = 'sci.water.rivers.L5'
b = rect(60, 90, 680, 450, '#e9efd0', 5, 12) + rect(60, 470, 680, 70, '#bfe3f5', 0)[:0]
hill = lambda x, y, s=1: poly([(x - 40 * s, y), (x, y - 36 * s), (x + 40 * s, y)], '#c9b87f', 3)
for x, y in ((120, 190), (200, 130), (330, 120), (470, 130), (590, 140), (680, 220), (110, 330), (690, 360)): b += hill(x, y, .9)
ridge = [(150, 470), (110, 360), (150, 260), (230, 190), (330, 170), (440, 175), (540, 190), (630, 250), (660, 340), (640, 440), (610, 480)]
b += f'<path d="M{" L".join("%d,%d" % p for p in ridge)}Z" fill="#c7e3a6" fill-opacity=".55"/>'
b += rect(60, 480, 680, 60, '#8ec5ee', 5, 12) + waves(80, 740, 512)
main = [(400, 490), (396, 430), (410, 370), (386, 310), (400, 250), (380, 200)]
b += thickline(main, '#2a6eaf', 12)
for br, w in (([(396, 420), (330, 400), (270, 340), (220, 300)], 8), ([(410, 360), (480, 330), (540, 300), (580, 260)], 8), ([(390, 300), (330, 270), (290, 230)], 6), ([(398, 250), (450, 230), (480, 190)], 6), ([(380, 205), (360, 170)], 5), ([(330, 400), (300, 440), (240, 450)], 5), ([(480, 330), (520, 370), (580, 390)], 5)): b += thickline(br, '#2a6eaf', w)
b += f'<path d="M{" L".join("%d,%d" % p for p in ridge)}" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="3 12" stroke-linecap="round"/>'
b += T(400, 570, 'river', 't').replace('y="570"', 'y="574"')[:0] + T(430, 400, 'river', 't', 'start') + arrowl([(470, 400), (410, 410)], INK, 3)[:0] + T(400, 590, 'dotted line: all the land that drains to the river', 's')
b += T(180, 150, 'high ground', 's')[:0] + T(530, 450, 'sea', 't')[:0] + T(120, 520, 'sea', 't', 'start')
b += T(255, 258, 'rain here', 's')[:0]
put(U, 'term.13', b + title('A river basin, from above') + T(400, 40, '', 's'))

U = 'sci.water.rivers.L5'
b = poly([(400, 270), (390, 470), (410, 470)], '#6b6f86', 3) + rect(380, 460, 40, 70, '#9aa0b4', 4) + rect(280, 530, 240, 22, '#9aa0b4', 4)
b += line((150, 270), (650, 270), INK, 8) + circ(400, 270, 14, '#c9a227', 3)
for sx in (190, 610):
    b += line((sx, 270), (sx, 340), INK, 3) + line((sx - 60, 340), (sx + 60, 340), INK, 5) + line((sx - 60, 340), (sx - 36, 400), INK, 2.5) + line((sx + 60, 340), (sx + 36, 400), INK, 2.5) + line((sx - 36, 400), (sx + 36, 400), INK, 5)
b += f'<path d="M156,376 q20,-14 40,0 t40,0 t40,0 v22 h-120z" fill="#8ec5ee" stroke="{INK}" stroke-width="3"/>' + T(190, 440, 'river', 't')
b += rect(552, 360, 80, 40, '#c0584a', 3, 4) + rect(560, 352, 80, 40, '#3a5ea8', 3, 4) + line((570, 372), (630, 372), '#ffffff', 3) + line((570, 382), (620, 382), '#ffffff', 3) + T(610, 440, 'law', 't')
b += line((650, 330), (700, 300), '#8a5a2b', 7) + rect(676, 270, 40, 22, '#8a5a2b', 3, 4)
b += rect(60, 110, 260, 90, '#fffaf0', 4, 8) + T(190, 148, 'river with rights', 't') + T(190, 182, 'a legal person', 's')
b += rect(60, 200, 8, 100, '#8a5a2b', 2)[:0]
put(U, 'term.50', b + title('A river and the law, in balance'))

# ---- quantum story map, unfinished theories
U = 'sci.the-very-small.quantum.L5'
f = Flat(30, 110, 740, 380, -180, 180, -70, 80)
def photon(x, y): return circ(x, y, 14, '#bfffc9', 3.5) + f'<path d="M{x-40},{y-32} q8,-14 16,0 t16,0 t16,0" fill="none" stroke="#2a9d8f" stroke-width="4"/>'
a, c = f.P(78, 20), f.P(-70, 40)
b = f.base() + f.end(thickline([a, ((a[0] + c[0]) / 2, a[1] - 70), c], '#6b6f86', 3, '4 8')) + photon(*a) + photon(*c)
mx, my = (a[0] + c[0]) / 2, a[1] - 52
b += ct(mx, my, '?', 70, 'middle', INK)
put(U, 'story.3', b + title('Two photons, far apart: is there a thread?'))

U = 'sci.the-very-small.unfinished-theories.L5'
b = phone(190, 340, 150, 270, '#e9efd0') + thickline([(140, 320), (240, 360)], '#ffffff', 10) + thickline([(210, 280), (160, 420)], '#ffffff', 10) + circ(190, 340, 12, '#2a6eff', 3.5)
b += sat(600, 130, 1.8) + T(600, 74, 'gravity theory', 't')
chip = rect(540, 340, 180, 130, '#3a4268', 5, 8) + ''.join(rect(552 + (k % 3) * 56, 352 + (k // 3) * 54, 44, 40, '#6b6f86', 2.5, 4) for k in range(6)) + ''.join(line((552 + k * 25, 340), (552 + k * 25, 326), INK, 4) + line((552 + k * 25, 470), (552 + k * 25, 484), INK, 4) for k in range(7))
b += chip + T(630, 516, 'quantum theory', 't')
b += arrowl([(260, 300), (520, 170)], INK, 5) + arrowl([(260, 390), (520, 400)], INK, 5)
b += thickline([(380, 100), (410, 150), (386, 200), (418, 260), (392, 320), (424, 380), (396, 440), (430, 510), (408, 570)], '#d7263d', 7)
b += T(400, 40, 'two tested theories that clash', 't')
put(U, 'summary', b)

# ============ the very small ============
U = 'sci.the-very-small.waves-of-matter.L5'
b = poly([(400, 250), (370, 400), (430, 400)], '#9aa0b4', 3) + rect(300, 400, 200, 24, '#9aa0b4', 4) + line((150, 250), (650, 250), INK, 8) + circ(400, 250, 14, '#c9a227', 3)
for sx in (170, 630):
    b += line((sx, 250), (sx - 40, 330), INK, 3) + line((sx, 250), (sx + 40, 330), INK, 3) + f'<path d="M{sx-60},330 L{sx+60},330 L{sx+46},352 L{sx-46},352Z" fill="#d9dce6" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
b += f'<path d="M110,300 q10,-16 20,0 t20,0 t14,-12 t14,12 t20,0 t20,0" fill="none" stroke="#2a9d8f" stroke-width="5" stroke-linecap="round" transform="translate(30 -10)"/>'[:0]
px = 170
b += ''.join(f'<path d="M{px-52},{300} q{8*(1)},{-30*math.exp(-((k-3.5)/2.2)**2)} 0,0' for k in range(0))
env = ' '.join(f'L{px-50+k*6.25:.1f},{314-34*math.exp(-((k-8)/3.2)**2)*math.sin(k*1.2):.1f}' for k in range(17))
b += f'<path d="M{px-50},314 {env}" fill="none" stroke="#2a9d8f" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
b += circ(630, 308, 12, '#4a7fdf', 3.5) + f'<path d="M598,308 q8,-18 16,0 M646,308 q8,-18 16,0" fill="none" stroke="#4a7fdf" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 5"/>' + circ(630, 308, 22, 'none', 2.5)[:0]
b += T(170, 150, 'photon:', 's') + T(170, 180, 'wave that acts', 's') + T(170, 206, 'as a packet', 's') + T(630, 150, 'electron:', 's') + T(630, 180, 'particle that acts', 's') + T(630, 206, 'as a wave?', 's')
b += rect(260, 450, 280, 100, '#fffdf4', 4, 6) + ''.join(line((276, 500 + k * 20), (524, 500 + k * 20), '#cfe0ef', 2.5) for k in range(3)) + T(400, 482, '1924: de Broglie asks', 's').replace('class="s"', 'class="s" style="font-size:17px"') + pencil(450, 560, -10)
put(U, 'expl.1', b + title('A guess: perhaps matter has waves too'))

b = ''
for i, x in enumerate((140, 400, 660)): b += rect(x - 118, 100, 236, 340, '#fffaf0', 4, 10)
# memory cell
x = 140
b += rect(x - 90, 140, 180, 34, '#6b6f86', 3) + T(x, 163, 'control', 's').replace('class="s"', 'class="s" style="font-size:16px;fill:#fff;stroke:none"') + rect(x - 90, 190, 180, 12, '#f6e3a0', 3) + rect(x - 60, 212, 120, 26, '#e8993b', 3) + T(x, 232, 'island', 's').replace('class="s"', 'class="s" style="font-size:16px"') + rect(x - 90, 250, 180, 12, '#f6e3a0', 3) + rect(x - 90, 270, 180, 60, '#9aa0b4', 3)
b += ''.join(circ(x - 50 + k * 50, 300, 7, '#4a7fdf', 2) for k in range(3)) + arrowl([(x, 292), (x, 246)], '#4a7fdf', 4) + T(x + 8, 358, 'thin layer', 's', 'middle')[:0]
b += T(140, 390, 'phone memory cell', 's') + T(140, 416, 'electrons cross a thin layer', 's').replace('class="s"', 'class="s" style="font-size:15px"')
# STM
x = 400
b += poly([(x - 14, 150), (x + 14, 150), (x + 3, 270), (x - 3, 270)], '#6b6f86', 3) + ''.join(circ(x - 100 + k * 33, 318, 13, '#c97a6a', 3) for k in range(7)) + arrowl([(x + 0, 282), (x, 298)], '#4a7fdf', 3) + ''.join(circ(x - 3 + (k % 2) * 6, 278 + k * 6, 3, '#4a7fdf', 0) for k in range(3))[:0]
b += T(400, 390, 'needle tip over atoms', 's') + T(400, 416, 'electrons cross the gap', 's').replace('class="s"', 'class="s" style="font-size:15px"')
b += T(x + 14, 284, 'gap', 's', 'start').replace('class="s"', 'class="s" style="font-size:15px"')
# enzyme
x = 660
b += f'<path d="M{x-80},330 Q{x-96},250 {x-40},210 Q{x},170 {x+50},200 Q{x+100},240 {x+80},310 Q{x+60},350 {x},340 Q{x-50},350 {x-80},330Z" fill="#cfa8e6" stroke="{INK}" stroke-width="4"/>'
b += poly([(x - 36, 340), (x - 4, 238), (x + 28, 340)], '#e9efd0', 3) + circ(x - 60, 296, 7, '#d7263d', 2.5) + circ(x + 60, 296, 7, '#d7263d', 2.5)[:0] + arrowl([(x - 66, 296), (x + 60, 296)], '#d7263d', 3, '3 6')[:0]
b += circ(x - 62, 300, 8, '#ffd84a', 2.5) + arrowl([(x - 50, 292), (x + 54, 292)], '#4a7fdf', 3, '3 6') + T(x, 390, 'enzyme: a hydrogen', 's') + T(x, 416, 'nucleus passes the barrier', 's').replace('class="s"', 'class="s" style="font-size:15px"')
put(U, 'expl.15', b + title('Passing through a barrier') + T(400, 490, 'tunnelling: a wave can leak through where a ball could not climb', 's'))

U = 'sci.the-very-small.molecules.L5'
b = ''
b += f'<path d="M180,330 Q220,330 250,300 Q300,250 350,300 Q380,330 420,330" fill="none" stroke="{INK}" stroke-width="5"/>'[:0]
# teaspoon
b += f'<path d="M140,360 Q140,320 190,320 Q240,320 240,360 Q240,392 190,392 Q140,392 140,360Z" fill="#e8d9a8" stroke="{INK}" stroke-width="5"/>' + thickline([(240, 356), (420, 330)], '#b8bcc8', 12) + thickline([(240, 356), (420, 330)], INK, 3)
b += ''.join(circ(160 + (k * 17) % 60, 332 + (k * 11) % 20, 3.2, '#ffffff', 0) for k in range(14)) + f'<path d="M144,342 Q190,316 236,342" fill="#fffaf0" stroke="{INK}" stroke-width="3"/>' + T(190, 430, 'one level teaspoon', 's') + T(190, 460, 'about 65 kJ', 't')
b += circ(580, 360, 36, '#fffaf0', 4) + ''.join(circ(566 + (k * 13) % 30, 350 + (k * 7) % 22, 3, '#d9dce6', 1.5) for k in range(6)) + T(580, 430, 'one gram of sugar', 's') + T(580, 460, 'about 17 kJ', 't')
b += T(400, 200, 'a kilojoule is a thousand joules of energy', 't') + ct(400, 130, '1 kJ = 1000 J', 44, 'middle', INK)
b += arrowl([(330, 360), (500, 360)], INK, 4)[:0] + T(400, 520, 'a level teaspoon is about 4 g of sugar: 4 \u00d7 17 is about 65', 's')
put(U, 'term.39', b + title('Kilojoule: food energy'))

b = f'<path d="M80,420 L260,420 Q330,420 380,200 Q410,120 440,200 Q490,420 560,420 L720,420" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
b += f'<path d="M80,420 L260,420 Q330,420 380,200 Q410,120 440,200 Q490,420 560,420 L720,420 L720,470 L80,470Z" fill="#c7e3a6" fill-opacity=".6"/>'
b += T(160, 400, 'reactants', 't') + T(640, 400, 'products', 't') + arrowl([(410, 440), (410, 140)], '#d7263d', 6) + T(430, 300, 'the hill:', 't', 'start') + T(430, 332, 'kJ for each mole', 't', 'start')
b += rect(60, 90, 250, 90, '#fffaf0', 4, 10) + T(185, 130, 'one mole', 't') + T(185, 162, '6 followed by 23 zeros', 's').replace('class="s"', 'class="s" style="font-size:17px"') + T(400, 520, 'energy', 's')[:0]
b += ''.join(circ(110 + k * 22, 440, 8, '#4a7fdf', 2.5) for k in range(5))[:0]
put(U, 'term.40', b + title('Mole: counting molecules for a reaction'))

b = rect(60, 100, 340, 250, '#3a4268', 5, 12) + rect(72, 112, 316, 226, '#bfe3f5', 2)
b += cyclone(230, 225, 56) + ''.join(arrowl([(110 + k * 90, 160 + (k % 2) * 120), (150 + k * 90, 166 + (k % 2) * 120)], INK, 3) for k in range(3))
b += rect(180, 350, 100, 12, '#6b6f86', 3) + T(230, 390, 'weather forecast', 't') + T(230, 80, 'computer screen', 's')[:0]
b += rect(450, 110, 170, 150, '#fffaf0', 4, 6) + ''.join(line((450, 160 + k * 34), (620, 160 + k * 34), '#9aa0b4', 2.5) for k in range(3)) + line((535, 110), (535, 260), '#9aa0b4', 2.5) + T(535, 142, 'rules', 't') + T(535, 285, 'model', 't')
b += arrowl([(450, 190), (400, 190)], INK, 4)
bx, by = 640, 470
b += f'<path d="M{bx},{by-100} Q{bx-46},{by-110} {bx-42},{by-150} Q{bx-38},{by-196} {bx},{by-200} Q{bx+38},{by-196} {bx+42},{by-150} Q{bx+46},{by-110} {bx},{by-100}Z" fill="#e8838f" stroke="{INK}" stroke-width="4"/>' + line((bx, by - 100), (bx, by - 50), INK, 2.5) + rect(bx - 16, by - 50, 32, 24, '#fffaf0', 3) + T(bx, by + 10, 'real weather balloon', 's') + T(bx, by + 36, 'check against real weather', 't').replace('class="t"', 'class="t" style="font-size:20px"')
b += arrowl([(620, 330), (440, 360)], INK, 3, '5 6') + arrowl([(500, 270), (500, 330)], INK, 3)[:0]
put(U, 'term.55', b + title('A simulation is checked against the real thing'))

U = 'sci.the-very-small.inside-the-atom.L4'
b = circ(400, 310, 26, INK, 0) + ct(400, 150, '?', 120, 'middle', '#d7263d') + T(400, 440, 'a point, with no parts that anyone has found', 's') + T(400, 470, 'does it have an inside? Nobody knows.', 's')
put(U, 'term.34', b + title('A fundamental particle'))

U = 'sci.the-very-small.atoms.L5'
# exclusion
def slab(y, col, lab, dir_):
    b = rect(110, y, 580, 100, col, 4, 10)
    for i in range(8):
        x = 150 + i * 72
        b += circ(x, y + 50, 24, '#fffaf0', 3) + circ(x, y + 50, 7, '#3a4268', 2) + circ(x - 12, y + 50 - 20 * dir_ * 0 + (-30 if dir_ < 0 else 30) * .0, 0, '#fff', 0)
    return b
b = slab(130, '#e8d9a8', 'hand', 1) + slab(350, '#c98b4a', 'table', -1)
b += ''.join(circ(150 + i * 72 + 22, 130 + 50, 4, '#4a7fdf', 0) + circ(150 + i * 72 - 22, 350 + 50, 4, '#4a7fdf', 0) for i in range(8))
b += arrowl([(400, 262), (400, 306)], RED, 8) + arrowl([(400, 330), (400, 290)], RED, 8)[:0] + T(400, 280, '', 's')
b += T(740, 180, 'hand', 't', 'end').replace('x="740"', 'x="680"')[:0] + T(400, 118, 'hand', 't') + T(400, 478, 'table', 't') + T(400, 330, 'electrons keep out of each other\u2019s place', 's')
b += T(400, 520, 'no two electrons in the same place', 's') + T(400, 548, 'moving the same way', 's')
b += T(400, 254, 'push', 's')
put(U, 'term.15', b + title('Why a hand cannot sink into a table'))

# helium atom, femtometre ladder, paramanu
b = ''
cx, cy = 300, 320
b += f'<circle cx="{cx}" cy="{cy}" r="170" fill="none" stroke="#9aa0b4" stroke-width="3" stroke-dasharray="3 9"/>'
for pos, col, lab in (((-9, -9), '#d7263d', 'p'), ((9, -8), '#9aa0b4', 'n'), ((-8, 9), '#9aa0b4', 'n'), ((10, 9), '#d7263d', 'p')): b += circ(cx + pos[0], cy + pos[1], 11, col, 2.5)
for a in (20, 200): b += circ(cx + 170 * math.cos(math.radians(a)), cy + 170 * math.sin(math.radians(a)), 12, '#4a7fdf', 3)
b += T(cx, 540, 'a helium atom', 't')
b += rect(500, 150, 270, 230, '#fffaf0', 4, 10) + T(635, 200, 'mass', 't') + ct(635, 262, '4.0026', 48, 'middle', INK) + T(635, 300, 'atomic mass units', 's') + T(635, 340, 'one unit is close to', 's') + T(635, 364, 'the mass of one proton', 's')
b += T(520, 430, 'red: proton   grey: neutron', 's', 'start') + T(520, 458, 'blue: electron (very light)', 's', 'start')
put(U, 'term.26', b + title('Atomic mass unit: weighing a helium atom'))

# femtometre
b = ''
b += circ(180, 300, 130, '#e8f4fb', 4) + circ(180, 300, 5, INK, 0) + T(180, 480, 'atom', 't') + T(180, 508, 'about 100 000 fm across', 's')
b += arrowl([(320, 300), (400, 300)], INK, 4) + T(360, 280, 'zoom', 's').replace('class="s"', 'class="s" style="font-size:16px"')
b += circ(530, 300, 90, '#e8f4fb', 4) + ''.join(circ(530 + dx, 300 + dy, 13, c, 2.5) for dx, dy, c in ((-14, -10, '#d7263d'), (10, -14, '#9aa0b4'), (-8, 14, '#9aa0b4'), (14, 10, '#d7263d'))) + T(530, 480, 'nucleus', 't') + T(530, 508, 'a few fm across', 's')
b += circ(690, 150, 40, '#e8f4fb', 3)[:0]
b += arrowl([(626, 300), (676, 300)], INK, 3)[:0]
b += line((670, 410), (711, 410), INK, 5) + line((670, 400), (670, 420), INK, 3) + line((711, 400), (711, 420), INK, 3) + T(690, 450, '1 fm', 't') + circ(690, 340, 35, '#d7263d', 3) + T(690, 286, 'proton', 's') + T(400, 560, 'each step zooms in a great deal; not to scale', 's')
put('sci.the-very-small.atoms.L5', 'term.37', b + title('A proton: a bit less than 1 femtometre in radius'))

# paramanu: palm-leaf strips and a drop with an uncuttable dot
leaf = lambda y: poly([(60, y), (60, y + 40), (620, y + 40), (640, y + 20), (620, y)], '#d9c27a', 3) + ''.join(line((80, y + 14 + k * 12), (610, y + 14 + k * 12), '#8a6a2b', 2) for k in range(2)) + circ(110, y + 20, 5, '#fffaf0', 2) + circ(560, y + 20, 5, '#fffaf0', 2)
b = ''.join(leaf(y) for y in (120, 180, 240)) + line((110, 100), (110, 300), '#a0693a', 4) + line((560, 100), (560, 300), '#a0693a', 4) + T(340, 330, 'old palm-leaf manuscript', 's')
b += T(340, 360, 'Kanada\u2019s school', 't')
dx, dy = 600, 400
b += f'<path d="M{dx},{dy-80} Q{dx+60},{dy-10} {dx+50},{dy+30} Q{dx+40},{dy+78} {dx},{dy+78} Q{dx-40},{dy+78} {dx-50},{dy+30} Q{dx-60},{dy-10} {dx},{dy-80}Z" fill="#bfe3f5" stroke="{INK}" stroke-width="4"/>'
b += ''.join(line((dx + 14 * math.cos(a), dy + 14 * math.sin(a) + 20), (dx + 30 * math.cos(a), dy + 30 * math.sin(a) + 20), '#f2a516', 3) for a in [k * math.pi / 4 for k in range(8)]) + circ(dx, dy + 20, 8, INK, 0)
b += T(dx, dy + 118, 'paramanu', 't') + T(dx, dy + 146, 'smallest piece of matter', 's').replace('class="s"', 'class="s" style="font-size:17px"')
b += arrowl([(340, 380), (540, 430)], INK, 3, '4 6') + T(300, 420, 'it taught the world is made of', 's', 'start')[:0]
put('sci.the-very-small.atoms.L5', 'term.46', b + title('Paramanu: the smallest piece'))

# antimatter: a round tunnel under a border (a sketch)
U = 'sci.the-very-small.antimatter.L5'
b = rect(60, 90, 680, 440, '#e9efd0', 5, 12) + f'<path d="M60,90 L420,90 Q370,200 430,300 Q490,400 440,530 L60,530Z" fill="#f1e2b8"/>' + rect(60, 90, 680, 440, 'none', 5, 12)
b += f'<path d="M420,90 Q370,200 430,300 Q490,400 440,530" fill="none" stroke="#d7263d" stroke-width="6" stroke-dasharray="14 9"/>'
b += circ(400, 310, 150, 'none', 0).replace('stroke-width="0"', 'stroke-width="0"') + f'<circle cx="400" cy="310" r="150" fill="none" stroke="#6b6f86" stroke-width="22"/><circle cx="400" cy="310" r="150" fill="none" stroke="#f6c744" stroke-width="12" stroke-dasharray="2 1"/>'
b += T(170, 140, 'France', 't') + T(640, 140, 'Switzerland', 't') + T(400, 500, 'round tunnel under the border', 's')
put(U, 'term.23', b + title('CERN: a round tunnel under a border') + T(400, 575, 'sketch, not to scale or exact shape', 's'))
#MAIN
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
