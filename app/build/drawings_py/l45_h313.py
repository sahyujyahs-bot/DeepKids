"""Code-drawn diagrams for Science L5 units (genetics, lasers, light fingerprints, India identity, molecules...).
python3 app/build/drawings_py/l45_h313.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a'
SPEC = ['#e8302a', '#f28c28', '#f6e03a', '#4caf50', '#3a8fe0', '#3b3bb0', '#8a3fc0']
def put(uids, key, body, bgc=CREAM):
    for u in (uids if isinstance(uids, (list, tuple)) else [uids]):
        out[f'{u}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', w=None, col=None, extra=''):
    st = ''.join([f'stroke-width:{w};' if w else '', f'stroke:{col};' if col else ''])
    return f'<path class="o" d="{d}" fill="{f}"' + (f' style="{st}"' if st else '') + f' {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def sc(body, x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
def pol(cx, cy, r, deg): a = math.radians(deg); return (cx + r * math.sin(a), cy - r * math.cos(a))
def sine(x0, y0, L, amp, wl, ph=0, step=5):
    return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wl) + ph)) for i in range(0, int(L) + 1, step)]
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ground(y, f='#c9b17a'): return f'<rect class="o" x="-10" y="{y}" width="820" height="{620-y}" fill="{f}"/>'
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def lab(x, y, s, tx, ty, a='middle'): return T(tx, ty, s, 's', a) + thin(x, y, tx, ty - 6 if ty > y else ty + 6, INK, 2)

# ---------- reusable bodies ----------
def atom(cx=400, cy=310, s=1):
    b = circ(0, 0, 150, '#d9ecfa') + circ(0, 0, 12, RED)
    for x, y in ((90, -60), (-100, 40), (20, 110)): b += circ(x, y, 11, BLUE)
    return sc(b, cx, cy, s)
def orbit_body(cx=400, cy=330):
    b = f'<circle cx="0" cy="0" r="130" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + circ(0, 0, 18, RED)
    x, y = pol(0, 0, 130, 50)
    b += circ(x, y, 14, BLUE) + f'<path class="o n" d="M{pol(0,0,130,70)[0]:.0f},{pol(0,0,130,70)[1]:.0f} A130,130 0 0 1 {pol(0,0,130,110)[0]:.0f},{pol(0,0,130,110)[1]:.0f}" marker-end="url(#a)"/>'
    return sc(b, cx, cy)
def spectrum(x, y, w, h, dim=False):
    n = len(SPEC); bw = w / n
    return ''.join(f'<rect x="{x+i*bw:.0f}" y="{y}" width="{bw+1:.0f}" height="{h}" fill="{c}"/>' for i, c in enumerate(SPEC)) + f'<rect class="o n" x="{x}" y="{y}" width="{w}" height="{h}"/>'
def band_ends(x, y, w, h): return T(x, y + h + 34, 'red', 's', 'start') + T(x + w, y + h + 34, 'violet', 's', 'end')
def magnet(cx, cy, s=1):
    b = f'<path d="M-60,70 L-60,-20 A60,60 0 0 1 60,-20 L60,70" fill="none" stroke="{INK}" stroke-width="46" stroke-linecap="butt"/>' + f'<path d="M-60,70 L-60,-20 A60,60 0 0 1 60,-20 L60,70" fill="none" stroke="{RED}" stroke-width="34" stroke-linecap="butt"/>'
    b += f'<rect x="-77" y="55" width="34" height="30" fill="{STEEL}" stroke="{INK}" stroke-width="4"/><rect x="43" y="55" width="34" height="30" fill="{STEEL}" stroke="{INK}" stroke-width="4"/>'
    return sc(b, cx, cy, s)
def clip(cx, cy, rot=0):
    return f'<g transform="translate({cx} {cy}) rotate({rot})"><path d="M-14,20 L-14,-26 A14,14 0 0 1 14,-26 L14,26 A22,22 0 0 1 -30,26 L-30,-14" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><path d="M-14,20 L-14,-26 A14,14 0 0 1 14,-26 L14,26 A22,22 0 0 1 -30,26 L-30,-14" fill="none" stroke="{STEEL}" stroke-width="4" stroke-linecap="round"/></g>'
def leaf_big(cx, cy, s=1):
    b = el(0, 0, 200, 100, '#5fae4a', -20) + f'<line x1="-170" y1="68" x2="170" y2="-68" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    return sc(b, cx, cy, s)
def leaf_zoom(): 
    b = circ(0, 0, 130, '#bfe7a5') + ''.join(el(x, y, 28, 18, '#2e8b3a', r) for x, y, r in ((-55, -40, 20), (35, -55, -30), (-20, 25, 5), (60, 25, 40), (-65, 60, -20), (10, 85, 10)))
    return b
def watermark_note(cx, cy, pale=True):
    b = rect(cx-230, cy-110, 460, 220, '#cfe6c8', 12) + rect(cx-210, cy-90, 420, 180, '#dff0d8', 8, 'style="stroke-width:2"')
    b += circ(cx-110, cy-5, 62, '#e9f5e3' if pale else '#cfe6c8') + el(cx-110, cy+5, 28, 38, '#b9d8b0') + circ(cx-110, cy-35, 18, '#b9d8b0')
    b += T(cx+100, cy-20, '10', 't') + rect(cx+30, cy+25, 140, 10, '#c9ced8', 5)
    return b
def sunray(cx, cy, n=8, r=34):
    return ''.join(thin(cx+math.cos(a)*(r+8), cy+math.sin(a)*(r+8), cx+math.cos(a)*(r+30), cy+math.sin(a)*(r+30), '#f2a516', 5) for a in [k*2*math.pi/n for k in range(n)]) + circ(cx, cy, r, '#ffd84a')
def bulb(cx, cy, s=1, glow=True):
    b = (circ(0, 0, 80, '#fff3b0') if glow else circ(0, 0, 80, '#e8f4fa')) + rect(-30, 70, 60, 50, STEEL, 6)
    b += f'<path d="M-18,70 L-18,10 Q-9,-20 0,10 Q9,-20 18,10 L18,70" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    if glow: b += f'<path d="M-18,10 Q-9,-20 0,10 Q9,-20 18,10" fill="none" stroke="#f28c28" stroke-width="3"/>'
    return sc(b, cx, cy, s)
def ruler_nm(x, y, w=640):
    b = rect(x, y, w, 60, '#f6e3a1', 4)
    for i in range(5):
        xx = x + 30 + i * (w - 60) / 4
        b += thin(xx, y, xx, y + 26, INK, 3) + T(xx, y + 52, ['0', '20 000', '40 000', '60 000', '80 000'][i], 's')
    return b + T(x + w / 2, y + 92, 'nanometres (nm)', 's')
def bohr_levels(x, y, w):
    return ''.join(thin(x, y + k * 110, x + w, y + k * 110, INK, 6) for k in range(3))

# ================= LIGHT: lasers + fingerprints =================
LA, LF = 'sci.light.lasers.L5', 'sci.light.light-fingerprints.L5'
NUC = T(400, 300, 'nucleus', 's')
put(LA, 'term.3', title('An atom (a simple picture)') + atom() + T(400, 350, 'nucleus', 's') + T(580, 215, 'electron', 's', 'start') + thin(575, 222, 500, 248, INK, 2) + T(400, 545, 'tiny: far smaller than a speck of dust', 's'))
put(LF, 'term.12', title('An atom (a simple picture)') + atom() + T(400, 350, 'nucleus', 's') + T(580, 215, 'electron', 's', 'start') + thin(575, 222, 500, 248, INK, 2))
for u in (LA, LF):
    put(u, 'term.4' if u == LA else 'term.13', title('An electron around the centre') + orbit_body() + T(400, 372, 'nucleus', 's') + T(560, 200, 'electron', 's', 'start') + T(400, 545, 'a simple picture of its path', 's'))
def levels3(extra=''):
    return bohr_levels(160, 150, 400) + T(580, 160, 'level 3', 's', 'start') + T(580, 270, 'level 2', 's', 'start') + T(580, 380, 'level 1', 's', 'start') + extra
put(LA, 'term.14', title('Up fast, a short fall, a long wait') + levels3(arrow(200, 375, 200, 160) + T(180, 280, 'light', 's', 'end') + arrow(300, 155, 300, 265) + T(325, 215, 'short', 's', 'start') + circ(430, 252, 16, BLUE) + T(430, 320, 'waits a long time', 's')))
put(LA, 'term.13', title('An atom on the middle step') + levels3(circ(360, 250, 18, BLUE)) + circ(660, 500, 50, '#fff') + thin(660, 500, 660, 466, INK, 5) + thin(660, 500, 682, 510, INK, 5) + T(660, 575, 'waiting', 's'))
put(LA, 'term.9', title('Light goes in and does not come out') + atom(540, 320, .75) + wl(sine(40, 320, 250, 22, 70, 0), '#e8302a', 7) + f'<polygon points="305,320 285,305 285,335" fill="#e8302a" stroke="{INK}" stroke-width="3"/>' + T(160, 410, 'light in', 's') + T(540, 520, 'taken in by the atom', 's'))
put(LF, 'term.15', title('Steps inside an atom') + levels3(arrow(250, 150, 250, 375) + wl(sine(300, 270, 150, 12, 40, 0, 3), '#e8302a', 5) + T(250, 120, 'drops down', 's') + T(300, 320, 'gives out light', 's', 'start')))
put(LF, 'term.14', title('Same ball: high, then low') + path('M60,180 L700,480 L700,520 L60,520Z', '#c9b17a') + circ(110, 140, 34, ORG) + circ(640, 440, 34, ORG) + arrow(160, 160, 570, 330) + T(170, 100, 'more stored energy', 's', 'start') + T(640, 390, 'less', 's'))
put(LF, 'term.51', title('A ray bouncing off a mirror') + rect(120, 480, 560, 24, '#bfe3f5', 4) + dashed([(400, 480), (400, 160)], INK, 3) + thin(180, 170, 394, 470, '#f2a516', 7) + arrow(406, 470, 600, 190) + T(230, 300, 'in', 's') + T(580, 300, 'out', 's') + T(400, 150, 'same angle both sides', 's') + T(400, 550, 'mirror', 's'))
# spectrum
GRAD = '<defs><linearGradient id="gr"><stop offset="0" stop-color="#e8302a"/><stop offset=".2" stop-color="#f28c28"/><stop offset=".35" stop-color="#f6e03a"/><stop offset=".55" stop-color="#4caf50"/><stop offset=".72" stop-color="#3a8fe0"/><stop offset=".86" stop-color="#3b3bb0"/><stop offset="1" stop-color="#8a3fc0"/></linearGradient></defs>'
put(LF, 'term.0', title('Light split into colours') + spectrum(80, 220, 640, 160) + band_ends(80, 220, 640, 160))
put(LF, 'term.7', title('A smooth band of colours') + GRAD + '<rect class="o" x="80" y="220" width="640" height="160" fill="url(#gr)"/>' + band_ends(80, 220, 640, 160) + T(400, 500, 'a hot glowing wire gives every colour', 's'))
put(LF, 'term.8', title('Bright lines on a dark band') + rect(80, 220, 640, 160, '#15172b', 4) + ''.join(f'<rect x="{x}" y="220" width="9" height="160" fill="{c}"/>' for x, c in ((190, '#8a3fc0'), (270, '#3a8fe0'), (400, '#4caf50'), (610, '#e8302a'))) + '<rect class="o n" x="80" y="220" width="640" height="160"/>' + band_ends(80, 220, 640, 160) + T(400, 500, 'a glowing gas gives only some colours', 's'))
put(LF, 'term.9', title('A rainbow crossed by dark lines') + spectrum(80, 220, 640, 160) + ''.join(f'<rect x="{x}" y="220" width="{w}" height="160" fill="#15172b"/>' for x, w in ((150, 9), (220, 10), (330, 8), (410, 10), (480, 9), (600, 10), (680, 9))) + '<rect class="o n" x="80" y="220" width="640" height="160"/>' + band_ends(80, 220, 640, 160) + T(400, 500, 'cooler gas takes out some colours', 's'))
put(LF, 'term.10', title('One bright line') + rect(80, 250, 640, 160, '#15172b', 4) + '<rect x="560" y="250" width="10" height="160" fill="#e8302a"/>' + arrow(565, 160, 565, 245) + T(565, 140, 'one colour', 's') + band_ends(80, 250, 640, 160))
put(LF, 'term.28', title('A line moved towards red') + rect(80, 150, 640, 110, '#15172b', 4) + '<rect x="430" y="150" width="9" height="110" fill="#4caf50"/>' + T(400, 135, 'in the lab', 's') + rect(80, 330, 640, 110, '#15172b', 4) + '<rect x="360" y="330" width="9" height="110" fill="#4caf50"/>' + T(400, 310, 'from a far galaxy', 's') + dashed([(434, 335), (434, 440)], '#fff6e0', 2) + thin(432, 395, 384, 395, '#fff6e0', 5) + '<polygon points="374,395 390,383 390,407" fill="#fff6e0"/>' + T(110, 480, 'red', 's', 'start') + T(690, 480, 'violet', 's', 'end'))
put(LF, 'term.33', title('Light we cannot see') + spectrum(320, 230, 400, 140) + f'<rect class="o" x="80" y="230" width="240" height="140" fill="#fff6e0" style="stroke-dasharray:10 8"/>' + T(200, 300, 'beyond red', 's') + T(200, 330, '(infrared)', 's') + T(340, 410, 'red', 's') + T(700, 410, 'violet', 's') + T(520, 190, 'we can see', 's') + T(200, 190, 'we cannot', 's'))
put(LF, 'term.1', title('Long wave, short wave') + wl(sine(60, 220, 680, 40, 340, 0, 4), '#e8302a', 7) + wl(sine(60, 440, 680, 40, 85, 0, 3), '#8a3fc0', 7) + thin(60, 160, 400, 160, INK, 3) + T(230, 150, 'one wave', 's') + T(400, 330, 'red: long waves', 's') + T(400, 520, 'violet: short waves', 's') + thin(60, 380, 145, 380, INK, 3))
# hair + ruler
put(LA, 'term.19', title('A hair beside a ruler') + ruler_nm(80, 330) + rect(80, 230, 640, 60, '#3b2a20', 28) + T(400, 268, 'a hair: about 80 000 nm wide', 's').replace('class="s"', 'class="s" fill="#fff6e0" style="fill:#fff6e0;stroke:#3b2a20"'))
put(LF, 'term.2', title('A hair and a light wave') + ruler_nm(80, 360) + rect(80, 250, 640, 60, '#3b2a20', 28) + T(400, 288, 'hair: about 80 000 nm wide', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#3b2a20"') + wl(sine(110, 200, 40, 12, 20, 0, 2), '#3a8fe0', 5) + T(130, 170, 'a light wave: about 500 nm', 's', 'start'))
put(LF, 'term.3', title('A prism makes a rainbow') + f'<polygon class="o" points="330,430 470,430 400,190" fill="#dff1f7" opacity=".9"/>' + thin(80, 380, 345, 330, '#fffbe6', 12) + thin(80, 380, 345, 330, INK, 3) + ''.join(thin(440, 330, 720, 250 + i * 28, c, 10) for i, c in enumerate(SPEC)) + T(190, 330, 'white light', 's') + T(400, 520, 'prism', 's'))
put(LF, 'term.5', title('Light through a thin gap') + rect(380, 120, 40, 360, '#15172b', 4) + rect(380, 290, 40, 20, '#fff6e0', 0) + thin(80, 300, 380, 300, '#f2a516', 12) + thin(420, 300, 700, 300, '#f2a516', 12) + T(230, 270, 'light', 's') + T(400, 520, 'black card with a thin gap', 's') + thin(400, 500, 400, 316, INK, 2))
put(LF, 'term.11', title('Four jars of gas') + ''.join(rect(60 + i * 180, 220, 130, 220, '#e8f4fa', 14) + rect(80 + i * 180, 190, 90, 36, STEEL, 6) + T(125 + i * 180, 520, n, 's') + T(125 + i * 180, 345, sy, 't') for i, (n, sy) in enumerate((('hydrogen', 'H'), ('iron', 'Fe'), ('gold', 'Au'), ('sodium', 'Na')))))
put(LF, 'term.16', title('A glowing wire') + bulb(400, 270, 1.6) + ''.join(thin(*pol(400, 270, 150, a), *pol(400, 270, 190, a), '#f2a516', 6) for a in range(0, 360, 30)) + T(400, 570, 'a hot wire gives out light', 's'))
put(LF, 'term.17', title('Light goes in, none comes out') + rect(500, 160, 220, 300, '#15172b', 10) + ''.join(thin(80, 260 + i * 40, 490, 300, '#f2a516', 6) for i in range(3)) + T(610, 310, 'black cloth', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#15172b"') + T(260, 500, 'light in', 's') + T(610, 520, 'none back', 's'))
put(LF, 'term.18', title('Salt and a yellow-orange lamp') + rect(140, 380, 240, 40, '#e8e8ee', 8) + ''.join(el(190 + k * 22, 372 - (k % 2) * 6, 11, 8, '#fff') for k in range(7)) + T(260, 460, 'a pinch of salt', 's') + bulb(580, 300, 1.2) + f'<circle cx="580" cy="300" r="96" fill="#ffb347" opacity=".45"/>' + T(580, 500, 'yellow-orange light', 's'))
put(LF, 'term.19', title('One electron: the simplest atom') + circ(400, 300, 150, '#d9ecfa') + circ(400, 300, 14, RED) + circ(520, 240, 12, BLUE) + T(400, 345, 'nucleus', 's') + T(540, 215, 'one electron', 's', 'start') + T(400, 520, 'hydrogen', 't'))
put(LF, 'term.20', title('Helium: a balloon gas and a Sun gas') + ''.join(circ(150 + i * 90, 260 - (i % 2) * 40, 52, c) + thin(150 + i * 90, 312 - (i % 2) * 40, 150 + i * 90, 470, INK, 3) for i, c in enumerate((RED, YEL, BLUE))) + sunray(600, 270, 12, 56) + T(250, 540, 'in balloons', 's') + T(600, 440, 'in the Sun', 's'))
put(LF, 'term.22', title('Spectroscope on a flame') + f'<path class="o" d="M110,470 q-40,-70 0,-130 q14,40 40,10 q40,70 -40,120Z" fill="{ORG}"/>' + rect(250, 270, 240, 100, '#6b6b78', 12) + rect(240, 300, 20, 40, '#15172b', 3) + thin(150, 360, 240, 320, '#f2a516', 6) + rect(530, 280, 200, 80, '#15172b', 4) + ''.join(f'<rect x="{x}" y="280" width="6" height="80" fill="{c}"/>' for x, c in ((570, '#f2a516'), (610, '#f2a516'), (680, '#3a8fe0'))) + T(370, 410, 'spectroscope', 's') + T(630, 400, 'lines', 's'))
put(LF, 'term.23', title("Dark lines in the Sun's colours") + spectrum(80, 230, 640, 150) + ''.join(f'<rect x="{x}" y="230" width="5" height="150" fill="#15172b"/>' + T(x + 2, 220, l, 's') for x, l in ((88, 'A'), (116, 'B'), (144, 'C'), (300, 'D'), (392, 'E'), (480, 'F'), (700, 'H'))) + band_ends(80, 230, 640, 150))
def ion(ph):
    return circ(0, 0, 90, '#d9ecfa') + circ(0, 0, 11, RED) + circ(50, -50, 10, BLUE) + circ(-60, 20, 10, BLUE)
put(LF, 'term.24', title('An electron flying away') + sc(circ(0, 0, 110, '#d9ecfa') + circ(0, 0, 12, RED) + circ(-60, 30, 11, BLUE), 270, 320) + circ(500, 220, 12, BLUE) + arrow(430, 270, 600, 150) + T(560, 330, 'electron leaves', 's') + T(270, 480, 'atom', 's'))
put(LF, 'term.25', title('A hot star: electrons fly off') + sunray(150, 130, 10, 50) + sc(circ(0, 0, 90, '#d9ecfa') + circ(0, 0, 11, RED), 400, 380) + sc(circ(0, 0, 90, '#d9ecfa') + circ(0, 0, 11, RED), 620, 450, .8) + ''.join(circ(x, y, 10, BLUE) + arrow(x - 56, y + 62, x - 16, y + 12) for x, y in ((470, 230), (330, 250), (560, 320), (700, 360))) + T(400, 520, 'atoms in a hot star', 's'))
put(LF, 'term.26', title('Stars: hottest to coolest') + ''.join(circ(110 + i * 96, 300, 38 - (i % 3) * 3, c) + T(110 + i * 96, 400, l, 't') for i, (l, c) in enumerate((('O', '#9fc4ff'), ('B', '#b8d4ff'), ('A', '#e6efff'), ('F', '#fff6c9'), ('G', '#ffe066'), ('K', '#ffb347'), ('M', '#e8593b')))) + T(110, 480, 'blue-white', 's') + T(690, 480, 'red', 's'))
put(LF, 'term.27', title('Waves squeezed ahead, stretched behind') + rect(0, 470, 800, 20, GREY, 0) + rect(280, 330, 250, 100, '#4aa3df', 14) + rect(450, 280, 80, 70, '#4aa3df', 10) + circ(320, 450, 20, INK) + circ(480, 450, 20, INK) + ''.join(f'<path d="M{x},{250} q-{18},{60} 0,{120}" fill="none" stroke="{INK}" stroke-width="3"/>' for x in (570, 600, 626, 650)) + ''.join(f'<path d="M{x},{250} q-{18},{60} 0,{120}" fill="none" stroke="{INK}" stroke-width="3"/>' for x in (240, 190, 130, 60)) + arrow(300, 215, 460, 215) + T(630, 230, 'squeezed', 's') + T(150, 230, 'stretched', 's'))
put(LF, 'term.31', title('A leaf takes red and blue, gives back green') + leaf_big(430, 350, 1.2) + arrow(90, 160, 330, 270) + arrow(90, 330, 320, 340) + T(110, 140, 'red', 's', 'start') + T(110, 320, 'blue', 's', 'start') + arrow(560, 250, 700, 150) + T(700, 140, 'green', 's', 'end'))
for u in (LA, LF):
    put(u, 'term.60' if u == LA else 'term.32', title('Zoom in on a leaf') + leaf_big(250, 430, .8) + sc(leaf_zoom(), 560, 290, 1.1) + thin(330, 380, 450, 310, INK, 2) + T(560, 500, 'tiny green parts', 's'))
put(LF, 'term.35', title('A bar magnet and its field') + ''.join(f'<path d="M330,270 C{330-55*k},{270-95*k} {470+55*k},{270-95*k} 470,270" fill="none" stroke="{INK}" stroke-width="3"/><path d="M330,330 C{330-55*k},{330+95*k} {470+55*k},{330+95*k} 470,330" fill="none" stroke="{INK}" stroke-width="3"/>' for k in (1, 2, 3)) + rect(300, 270, 100, 60, RED, 6) + rect(400, 270, 100, 60, BLUE, 6) + T(350, 308, 'N', 't') + T(450, 308, 'S', 't'))

# ---- more light pictures (same two units) ----
def gravity_ball(): return title('A ball falls toward the ground') + ground(470, '#c9b17a') + circ(400, 190, 44, ORG) + arrow(400, 250, 400, 440) + T(500, 330, 'pulled down', 's', 'start')
put(LA, 'term.53', gravity_ball()); put(LF, 'term.41', gravity_ball())
def three_things(): return title('A stone, water and a balloon') + ground(460, '#c9b17a') + el(190, 430, 70, 38, '#8f8f98') + rect(330, 340, 100, 120, '#e8f4fa', 10) + rect(334, 380, 92, 76, '#7cc4ee', 6) + circ(600, 390, 70, PINK) + T(190, 520, 'stone', 's') + T(380, 520, 'water', 's') + T(600, 520, 'balloon', 's') + arrow(190, 150, 190, 330) + arrow(380, 150, 380, 330) + arrow(600, 150, 600, 290) + T(400, 120, 'the pull of Earth acts on all', 's')
put(LA, 'term.54', three_things()); put(LF, 'term.42', three_things())
def magnet_clip(): return title('A magnet holds a paper clip') + magnet(400, 300, 2.0) + clip(280, 515, 0) + T(280, 585, 'paper clip', 's') + T(400, 150, 'magnet', 's')
put(LA, 'term.52', magnet_clip()); put(LA, 'term.61', magnet_clip()); put(LF, 'term.50', magnet_clip())
def tyre(): return title('Air pushes outward on a tyre') + circ(400, 320, 190, '#2b2b33') + circ(400, 320, 118, CREAM) + circ(400, 320, 40, STEEL) + ''.join(arrow(*[round(v) for v in pol(400, 320, 55, a)], *[round(v) for v in pol(400, 320, 105, a)]) for a in range(0, 360, 45)) + T(400, 575, 'air pushes out on every side', 's')
put(LA, 'term.56', tyre()); put(LF, 'term.52', tyre())
put(LA, 'term.55', title('Moon and Earth in dark space') + f'<rect x="0" y="0" width="800" height="600" fill="#15172b"/>' + stars(50) + T(400, 52, 'Moon and Earth in dark space', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#15172b"') + circ(300, 340, 150, '#3a8fe0') + path('M230,270 q40,-40 90,-10 q30,40 -10,60 q-60,10 -80,-50Z', '#5fae4a') + path('M300,410 q40,-20 60,20 q-20,40 -50,20Z', '#5fae4a') + circ(620, 190, 40, '#d8d8de') + circ(608, 180, 8, '#b9b9c2') + T(300, 540, 'Earth', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#15172b"') + T(620, 262, 'Moon', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#15172b"'))
put(LA, 'term.57', title('A pink crystal rod') + f'<polygon class="o" points="190,340 250,300 590,300 640,340 590,380 250,380" fill="#f4a6c4"/><polygon points="250,300 590,300 640,340 190,340" fill="#fbd0e1" stroke="{INK}" stroke-width="4"/>' + thin(300, 330, 560, 330, '#fff', 4) + T(400, 460, 'a rod of crystal', 's'))
put(LA, 'term.51', title('A red crystal in a rock') + path('M130,430 Q150,260 300,230 Q470,190 620,260 Q700,330 660,450 Z', '#8f8f98') + f'<polygon class="o" points="330,330 370,250 430,260 460,350 410,410 350,400" fill="#e0344a"/><polygon points="370,250 430,260 410,330 350,330" fill="#f2788a" stroke="{INK}" stroke-width="3"/>' + T(530, 200, 'ruby crystal', 's') + thin(500, 210, 440, 290, INK, 2) + T(300, 520, 'rock', 's'))
put(LA, 'term.58', title('Light comes as tiny packets') + ''.join(circ(110 + i * 70, 300 + (12 if i % 2 else -12), 20, '#ffd84a') for i in range(9)) + arrow(80, 410, 700, 410) + T(400, 480, 'a stream of packets of light', 's'))
put(LA, 'term.45', title('Packets gather in one spot') + ''.join(circ(*c, 18, '#ffd84a') + (arrow(c[0] + (400 - c[0]) * .1, c[1] + (300 - c[1]) * .1, c[0] + (400 - c[0]) * .55, c[1] + (300 - c[1]) * .55)) for c in ((120, 140), (120, 300), (120, 460), (700, 140), (700, 460), (400, 80), (400, 520))) + circ(400, 300, 34, '#f2a516') + T(400, 585, 'many packets, one small spot', 's'))
# eye
def eye(cataract=False):
    b = circ(380, 300, 160, '#fff') + f'<path class="o" d="M520,210 Q640,300 520,390 Q560,300 520,210Z" fill="#bfe3f5"/>' + el(480, 300, 30, 62, '#ffe9a8' if not cataract else '#e8e8ee') + el(520, 300, 8, 36, '#15172b')
    if cataract: b += el(480, 300, 18, 38, '#c9c3b6')
    return b
put(LA, 'term.33', title('The clear front of the eye') + eye() + T(640, 200, 'cornea', 's', 'start') + thin(640, 210, 590, 262, INK, 2) + T(480, 500, 'lens', 's') + thin(480, 475, 480, 370, INK, 2))
put(LA, 'term.34', title('A cloudy patch in the eye lens') + eye(True) + T(480, 500, 'cloudy patch in the lens', 's') + thin(480, 475, 480, 330, INK, 2) + T(640, 200, 'cornea', 's', 'start') + thin(640, 210, 590, 262, INK, 2))
put(LF, 'term.44', title('A chip that glows white') + rect(250, 300, 300, 60, '#2b2b33', 6) + rect(310, 240, 180, 60, YEL, 14) + ''.join(thin(*pol(400, 270, 80, a), *pol(400, 270, 130, a), '#f2a516', 6) for a in range(-80, 90, 40)) + T(400, 440, 'tiny chip, yellow coating', 's'))
put(LF, 'term.45', title('A glass bulb with a thin wire') + bulb(400, 270, 2.0) + T(400, 575, 'glowing wire inside', 's'))
put(LF, 'term.47', title('A gold medal on a ribbon') + f'<polygon class="o" points="330,80 400,260 470,80 530,80 440,300 360,300 270,80" fill="{RED}"/>' + circ(400, 380, 100, '#f6c744') + circ(400, 380, 70, '#ffd84a') + T(400, 395, '1', 't'))
put(LF, 'term.48', title('A planet on a ring round the Sun') + sunray(400, 300, 14, 50) + f'<circle cx="400" cy="300" r="190" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="8 7"/>' + circ(400 + 190, 300, 24, BLUE) + T(400, 560, 'its path round the Sun', 's') + T(590, 240, 'planet', 's', 'start'))
put(LF, 'term.49', title('A rock with shiny crystals') + path('M130,430 Q150,260 300,230 Q470,190 620,260 Q700,330 660,450 Z', '#8f8f98') + ''.join(f'<polygon class="o" points="{x},{y} {x+14},{y-50} {x+34},{y-42} {x+36},{y}" fill="#eaf4fb"/>' for x, y in ((230, 340), (330, 300), (440, 350), (520, 310), (380, 400))) + T(400, 520, 'quartz crystals', 's'))
put(LF, 'term.39', title('Our galaxy, seen from above') + f'<rect x="0" y="0" width="800" height="600" fill="#15172b"/>' + stars(40) + ''.join(f'<polyline points="' + ' '.join(f'{400+r*math.cos(a0+r*0.012):.0f},{320+r*0.8*math.sin(a0+r*0.012):.0f}' for r in range(20, 260, 8)) + '" fill="none" stroke="#c9d3ff" stroke-width="10" stroke-linecap="round" opacity=".7"/>' for a0 in (0, math.pi / 2, math.pi, 3 * math.pi / 2)) + circ(400, 320, 24, '#ffe9a8') + circ(*[round(v) for v in (400+190*math.cos(1.0+190*0.012), 320+190*.8*math.sin(1.0+190*0.012))], 8, '#f2a516') + T(210, 345, 'the Sun', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#15172b"'))
put(LF, 'term.40', title('A galaxy and its invisible halo') + f'<rect x="0" y="0" width="800" height="600" fill="#15172b"/>' + stars(30) + f'<circle cx="400" cy="320" r="215" fill="none" stroke="#fff6e0" stroke-width="4" stroke-dasharray="10 9"/>' + el(400, 320, 150, 40, '#c9d3ff') + circ(400, 320, 30, '#ffe9a8') + T(400, 60, 'A galaxy and its invisible halo', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#15172b"') + T(400, 585, 'halo: we cannot see it', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#15172b"'))
put(LF, 'term.46', title('A tiny dot goes through a wall') + rect(360, 130, 80, 340, '#a9794a', 4) + circ(180, 300, 22, BLUE) + arrow(220, 300, 320, 300) + circ(620, 300, 22, BLUE) + T(180, 360, 'electron', 's') + T(620, 360, 'comes out', 's') + T(400, 520, 'tunnelling: a real effect of tiny things', 's'))

# ================= GENETICS, LIFE CHEMISTRY, COLOUR, INVISIBLE LIGHT =================
DNA, SYN, ENZ, MOL, EN, COL, INV = 'sci.genetics.dna-and-rna.L5', 'sci.frontiers.synthetic-life.L5', 'sci.life-chemistry.enzymes.L5', 'sci.life-chemistry.molecules-of-life.L5', 'sci.life-chemistry.energy-currency.L5', 'sci.light.colour.L5', 'sci.light.invisible-light.L5'
def letters_page():
    rows = ['TACGGATTCA', 'GCATTAGCCA', 'ATGCCGTAAT', 'CGTAGGCTAA']
    b = rect(110, 110, 580, 380, '#fff', 12)
    glow = {(0, 1), (0, 2), (0, 3), (2, 0), (2, 1), (2, 2)}
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            x, y = 160 + c * 54, 175 + r * 80
            if (r, c) in glow: b += circ(x, y - 8, 28, '#ffe680')
            b += T(x, y, ch, 't')
    return b
put(SYN, 'term.15', title('Letters that spell a message') + letters_page() + T(400, 540, 'glowing letters make words', 's'))
def enzyme_blob(cx, cy, s=1):
    return sc(path('M-120,-70 C-60,-130 80,-120 120,-60 C150,-10 110,20 70,10 C40,0 40,-30 10,-30 C-30,-30 -20,10 -50,30 C-90,60 -150,50 -150,0 C-150,-30 -140,-55 -120,-70Z', '#f4a6b8'), cx, cy, s)
def cut_enzyme():
    left = ''.join(circ(60 + i * 44, 372, 17, '#4aa3df') for i in range(8)) + thin(60, 372, 368, 372, INK, 4)
    right = ''.join(circ(447 + i * 44, 372, 17, '#4aa3df') for i in range(8)) + thin(447, 372, 755, 372, INK, 4)
    return title('An enzyme cuts a chain') + enzyme_blob(400, 290, 1.3) + left + right + T(400, 105, 'enzyme', 't') + arrow(408, 470, 408, 395) + T(408, 510, 'cut here', 's')
for u, k in ((DNA, 'term.9'), (EN, 'term.26')): put(u, k, cut_enzyme())
put(DNA, 'term.22', title('Adding repeats to a chromosome tip') + rect(60, 250, 330, 80, '#c8a2e8', 40) + ''.join(rect(400 + i * 52, 270, 46, 40, c, 6) for i, c in enumerate(('#ffd84a', '#7cc4ee', '#ffd84a', '#7cc4ee'))) + enzyme_blob(520, 170, .6) + T(680, 150, 'enzyme', 's') + arrow(520, 205, 520, 255) + T(220, 400, 'chromosome', 's') + T(520, 400, 'repeats added', 's') + T(520, 435, 'at the tip', 's'))
put(DNA, 'term.43', title('Two parts close round the message') + el(400, 205, 210, 105, '#f4a6b8') + el(400, 440, 150, 75, '#bfe3f5') + ''.join(rect(290 + i * 70, 255, 54, 44, '#fff', 8) + T(317 + i * 70, 286, l, 's') for i, l in enumerate('APE')) + wl(sine(30, 336, 740, 9, 80, 0), '#4aa3df', 6) + T(110, 190, 'big part', 's') + T(110, 470, 'small part', 's') + T(690, 380, 'message strand', 's', 'end') + T(400, 560, 'three seats for the message', 's'))
coil = ''.join(f'<ellipse cx="{150+i*38}" cy="300" rx="22" ry="52" fill="none" stroke="#8a3fc0" stroke-width="10" stroke-linecap="round"/>' for i in range(14))
put(DNA, 'term.48', title('A long bar: DNA rolled up like thread') + rect(120, 235, 520, 130, '#e8d8f6', 60) + coil + T(400, 470, 'a very long thread, coiled up', 's') + T(400, 120, 'chromosome', 's'))
put(DNA, 'term.51', title('A palm leaf with a seed drawn on it') + rect(90, 220, 620, 170, '#e8c98a', 14) + thin(110, 235, 690, 235, '#b98a45', 2) + circ(400, 305, 52, '#fff1c9') + path('M400,255 C440,290 440,330 400,355 C360,330 360,290 400,255Z', '#7ab648') + thin(400, 260, 400, 350, INK, 2) + circ(170, 305, 12, CREAM) + circ(630, 305, 12, CREAM) + T(400, 460, 'a seed: palm-leaf writing', 's'))
put(DNA, 'story.3', title('A palm leaf, one small correction') + rect(60, 190, 680, 200, '#e8c98a', 14) + wl(sine(90, 250, 600, 8, 50, 0, 4), INK, 4) + wl(sine(90, 290, 600, 8, 50, 1, 4), INK, 4) + wl(sine(90, 330, 600, 8, 50, 2, 4), INK, 4) + f'<path d="M705,300 l16,-16 M705,284 l16,16" stroke="{RED}" stroke-width="4"/>' + T(620, 440, 'scratched correction', 's') + thin(640, 410, 710, 330, INK, 2))
put(COL, 'term.19', title('A cell with two X threads') + circ(400, 300, 190, '#d9f0c2') + circ(400, 300, 110, '#f4d7f4') + ''.join(f'<path d="M{x-28},{260} L{x+28},{340} M{x+28},{260} L{x-28},{340}" stroke="#8a3fc0" stroke-width="16" stroke-linecap="round"/>' for x in (350, 450)) + T(350, 372, 'X', 't') + T(450, 372, 'X', 't') + T(400, 570, 'cell, with its thread-like parts', 's'))
put(COL, 'term.23', title('Sea water with tiny green dots') + rect(250, 170, 300, 340, '#e8f4fa', 22) + rect(256, 230, 288, 274, '#7cc4ee', 18) + thin(256, 230, 544, 230, INK, 3) + ''.join(circ(x, y, 7, '#2e8b3a') for x, y in ((300, 300), (360, 360), (430, 320), (470, 420), (330, 440), (400, 280), (500, 350), (290, 380))) + T(400, 130, 'sea water', 't') + T(400, 560, 'tiny green living algae float in it', 's'))
put(MOL, 'term.8', title('Sugarcane juice and sugar crystals') + path('M270,200 L530,200 L500,500 Q400,520 300,500Z', '#e8f4fa') + path('M280,260 L520,260 L496,492 Q400,512 304,492Z', '#c9e87a') + ''.join(f'<polygon class="o" points="{x},{y} {x+22},{y-12} {x+40},{y+6} {x+22},{y+22}" fill="#fff"/>' for x, y in ((130, 470), (180, 500))) + T(400, 160, 'sugarcane juice', 's') + T(160, 560, 'sugar crystals', 's'))
def blob(d, f): return path(d, f)
put(MOL, 'term.14', title('Glycogen stored in liver and muscle') + path('M80,160 C150,100 330,100 390,200 C400,250 330,280 250,270 C150,260 60,220 80,160Z', '#a05a3a') + path('M450,160 C520,120 720,130 750,210 C760,250 650,280 560,260 C480,240 420,200 450,160Z', '#e0645a') + T(240, 195, 'liver', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#a05a3a"') + T(600, 205, 'muscle', 't').replace('class="t"', 'class="t" style="fill:#fff6e0;stroke:#e0645a"') + thin(240, 280, 340, 380, INK, 2) + thin(600, 270, 470, 380, INK, 2) + circ(400, 460, 100, '#fff') + thin(400, 405, 400, 515, INK, 3) + thin(400, 440, 450, 420, INK, 3) + thin(400, 480, 350, 480, INK, 3) + thin(400, 480, 455, 505, INK, 3) + ''.join(circ(x, y, 10, '#ffd84a') for x, y in ((400, 405), (400, 440), (400, 480), (400, 515), (450, 420), (350, 480), (455, 505))) + T(400, 590, 'branched chains of beads: glycogen', 's'))
put(MOL, 'term.17', title('A beetle and its hard shell') + ''.join(thin(300, y, 210, y + dy, INK, 5) for y, dy in ((280, -30), (340, 0), (400, 30))) + ''.join(thin(500, y, 590, y + dy, INK, 5) for y, dy in ((280, -30), (340, 0), (400, 30))) + el(400, 380, 100, 130, '#2e6f95') + thin(400, 260, 400, 510, INK, 4) + circ(400, 250, 40, '#3b3b4a') + thin(385, 215, 350, 160, INK, 4) + thin(415, 215, 450, 160, INK, 4) + T(400, 575, 'wing cases: a hard shell of chitin', 's'))
put(EN, 'term.33', title('Charged dots either side of a membrane') + rect(0, 270, 800, 60, '#f4c28f', 0) + thin(0, 270, 800, 270, INK, 4) + thin(0, 330, 800, 330, INK, 4) + T(400, 312, 'membrane', 's') + ''.join(circ(x, 190, 26, '#ffd84a') + T(x, 202, '+', 't') for x in (300, 500)) + ''.join(circ(x, 440, 26, '#ffd84a') + T(x, 452, '+', 't') for x in (300, 500)) + T(120, 190, 'outside', 's') + T(120, 440, 'inside', 's'))
put(ENZ, 'story.2', title('Two tea leaves on a steel table') + rect(0, 380, 800, 220, '#c9ced8', 0) + thin(0, 380, 800, 380, INK, 4) + el(180, 360, 90, 40, '#a05a2c', -15) + el(380, 360, 90, 40, '#5fae4a', 10) + T(180, 440, 'copper-brown', 's') + T(380, 440, 'still green', 's') + rect(560, 270, 130, 120, STEEL, 20) + path('M690,310 C740,310 740,360 690,360', 'none', 8) + path('M560,300 L520,270 L540,260 L570,285', STEEL) + ''.join(f'<path d="M{x},250 q-14,-28 0,-56 q14,-28 0,-56" fill="none" stroke="#9aa3b5" stroke-width="5" stroke-linecap="round"/>' for x in (600, 625, 650)) + T(625, 430, 'kettle', 's'))
# ---- invisible light ----
put(INV, 'term.14', title('A pinhole blurs two close dots into one') + circ(80, 270, 14, RED) + circ(80, 310, 14, BLUE) + rect(300, 100, 40, 160, '#6b6b78', 4) + rect(300, 340, 40, 160, '#6b6b78', 4) + T(320, 560, 'pinhole', 's') + thin(95, 270, 520, 295, '#f2a516', 3) + thin(95, 310, 520, 305, '#f2a516', 3) + circ(560, 300, 55, '#e8d0ef') + T(560, 400, 'one blur', 's'))
put(INV, 'term.15', title('Three openings') + circ(150, 300, 100, '#fff') + circ(150, 300, 36, INK) + T(150, 450, 'pupil', 's') + el(400, 300, 40, 110, '#bfe3f5') + T(400, 450, 'lens', 's') + path('M580,200 Q650,430 720,200Z', STEEL) + thin(650, 330, 650, 400, INK, 5) + T(650, 450, 'dish', 's') + T(400, 540, 'each is an opening that light passes through', 's'))
put(INV, 'term.23', title('A mesh dish: holes smaller than the waves') + path('M170,170 Q400,520 630,170 Z', '#c9ced8') + ''.join(thin(x, 190, x + (400 - x) * .08, 390, '#8f8f98', 1) for x in range(180, 640, 24)) + ''.join(thin(190 + dx, 220 + dx * 0 + (abs(dx - 210) ** 2) // 600 * 0, 610 - 0, 220, '#8f8f98', 1) for dx in ()) + ''.join(wl(sine(x - 10, 80, 20, 10, 20, 0, 2), '#3a8fe0', 5) for x in (250, 400, 550)) + ''.join(arrow(x, 105, x, 160) for x in (250, 400, 550)) + T(400, 540, 'waves are bigger than the holes', 's') + T(400, 580, 'so the mesh works like a solid dish', 's'))
put(INV, 'term.32', title('Webb sunshield, tennis-court size') + rect(110, 230, 580, 260, '#6bb36b', 6) + thin(110, 360, 690, 360, '#fff', 4) + thin(400, 230, 400, 490, '#fff', 4) + f'<polygon class="o" points="110,360 390,215 690,360 390,505" fill="#cfd5e6" opacity=".92"/>' + T(400, 345, 'sunshield', 't') + T(400, 540, 'tennis court', 's') + T(400, 130, 'about the same size', 's'))
put('sci.light.invisible-light.L5', 'flow.a1', title('See the invisible: remote and phone camera') + rect(70, 150, 150, 330, '#2b2b33', 26) + ''.join(circ(145, 210 + i * 56, 18, c) for i, c in enumerate((RED, BLUE, GREEN, YEL, GREY))) + rect(300, 350, 90, 40, '#d8b24a', 6) + rect(400, 350, 90, 40, '#d8b24a', 6) + T(395, 420, 'two cells', 's') + rect(540, 160, 170, 300, '#4a4f66', 26) + rect(556, 190, 138, 240, '#bfe3f5', 10) + circ(625, 175, 8, INK) + T(145, 530, 'remote', 's') + T(625, 530, 'phone', 's'))
put('sci.light.invisible-light.L5', 'flow.a2', title('Which holes stop which waves?') + circ(190, 290, 100, '#fff') + ''.join(thin(190 + x, 190 + 0, 190 + x, 390, '#8f8f98', 2) + thin(90, 290 + x, 290, 290 + x, '#8f8f98', 2) for x in (-60, -30, 0, 30, 60)) + rect(310, 280, 24, 24, STEEL, 4) + path('M300,290 L270,330', 'none', 14, STEEL) + rect(400, 360, 330, 130, '#c9ced8', 10) + ''.join(circ(430 + i * 24, 440 + (i % 2) * 12, 7, '#e8e0b0') for i in range(12)) + ''.join(circ(430 + i * 50, 390, 12, c) for i, c in enumerate((RED, BLUE, YEL, GREEN, ORG, PINK))) + T(190, 440, 'strainer', 's') + T(565, 540, 'tray: rice, lentils, beads', 's'))

# ================= INDIA: national identity (banknote) =================
NI = 'sci.india.national-identity.L5'
def note(cx=400, cy=300, tilt=0):
    b = rect(-230, -115, 460, 230, '#c9dcc0', 12) + rect(-212, -97, 424, 194, '#dcead4', 8, 'style="stroke-width:2"')
    b += circ(-110, 0, 60, '#e9f2e3') + el(-110, 0, 34, 42, '#b7cfae')
    b += T(105, -30, '10', 't') + rect(60, 10, 140, 12, '#b7cfae', 5) + rect(60, 36, 100, 12, '#b7cfae', 5)
    b += rect(20, -97, 14, 194, '#9aa3b5', 0, 'style="stroke-width:2"')
    return f'<g transform="translate({cx} {cy}) rotate({tilt})">{b}</g>'
def mark(x, y, n, tx, ty):
    return thin(x, y, tx, ty, INK, 2) + circ(tx, ty, 18, '#ffd84a') + T(tx, ty + 8, str(n), 's')
put(NI, 'term.19', title('A ten-rupee note, flat') + note() + mark(290, 300, 1, 110, 520) + mark(500, 280, 2, 560, 480) + mark(425, 200, 3, 425, 110) + T(400, 565, '1 portrait   2 value   3 thread', 's'))

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'svgs')
