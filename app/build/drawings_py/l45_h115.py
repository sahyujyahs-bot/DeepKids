"""Code-drawn diagrams for Science L5 units: what is light, shadows, refraction, living light.
python3 app/build/drawings_py/l45_h115.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, g, INK
from l45_h4 import rect, thin, dashed, T, pol, sine, wl, sun, drop, RED, BLUE, GREEN, YEL, GREY

out = {}
WL, SH, RF, LL = 'sci.light.what-is-light.L5', 'sci.light.shadows.L5', 'sci.light.refraction.L5', 'sci.light.living-light.L5'
BEAM, VIO, DARK = '#ffe58a', '#8a4fd0', '#1c2447'
def put(uid, key, body, bgc='#fff6e0'): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def tag(x, y, s, a='middle'): return T(x, y, s, 's', a)
def arr(x1, y1, x2, y2, col=INK, w=5):
    a = math.atan2(y2 - y1, x2 - x1); L = 11 + w * 2
    p = [(x2, y2), (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45)), (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))]
    return thin(x1, y1, x2 - L * .6 * math.cos(a), y2 - L * .6 * math.sin(a), col, w) + f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in p)}" fill="{col}"/>'
def torch(x, y, rot=0, s=1):
    return g(rect(-70, -16, 90, 32, '#5b6b8c', 6) + poly([(20, -16), (58, -34), (58, 34), (20, 16)], '#c9ced8') + rect(-60, -10, 24, 20, '#e8593b', 4), x, y, s, rot)
def bulb(x, y, r=26): return circ(x, y, r, '#ffe66b') + rect(x - 12, y + r - 4, 24, 20, GREY, 4)
def waveline(x0, y0, L, amp, wlen, col=BLUE, w=6, ph=0): return wl(sine(x0, y0, L, amp, wlen, ph, 4), col, w)
def magnet(x, y, w=240, h=70): return rect(x, y, w / 2, h, RED, 6) + rect(x + w / 2, y, w / 2, h, BLUE, 6) + T(x + w / 4, y + h / 2 + 9, 'N', 't') + T(x + 3 * w / 4, y + h / 2 + 9, 'S', 't')

# ---- what is light ----
put(WL, 'intro', '<polygon class="o" points="40,60 760,60 760,560 40,560" fill="#2a3358"/>'
    + torch(110, 250, -18) + torch(110, 400, 14)
    + f'<polygon points="165,232 700,150 700,240" fill="{BEAM}" opacity=".55"/><polygon points="165,392 700,470 700,540" fill="{BEAM}" opacity=".55"/>'
    + thin(165, 232, 700, 195, BEAM, 4) + thin(165, 392, 700, 505, BEAM, 4)
    + el(700, 195, 22, 52, '#fff6c8') + el(700, 505, 22, 36, '#fff6c8') + tag(400, 100, 'Light goes straight, in a clean beam', 'middle').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'))
put(WL, 'term.1', '<rect x="40" y="60" width="720" height="480" rx="20" fill="#9fd4f2" class="o"/>'
    + ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="#fff" stroke-width="{7 - i}"/>' for i, r in enumerate((50, 110, 170, 230)))
    + drop(400, 300, 1.3) + el(560, 240, 42, 20, '#5fae4a', -20) + tag(400, 580, 'A pebble drops: rings spread out'))
def crest_wave(extra):
    return thin(60, 300, 740, 300, GREY, 3) + waveline(80, 300, 640, 90, 320, BLUE, 7) + extra
put(WL, 'term.2', crest_wave(''.join(dot(x, 210, 12, RED) for x in (320, 640)) + T(320, 170, 'crest', 't') + T(640, 170, 'crest', 't')))
put(WL, 'term.3', crest_wave(''.join(dot(x, 390, 12, GREEN) for x in (160, 480)) + T(160, 450, 'trough', 't') + T(480, 450, 'trough', 't')))
put(WL, 'term.4', crest_wave(dot(320, 210, 12, RED) + dot(640, 210, 12, RED) + thin(320, 150, 640, 150, INK, 4) + thin(320, 135, 320, 165) + thin(640, 135, 640, 165) + T(480, 125, 'one wavelength', 't')))
def arcs(cx, cy, radii, a0, a1, col=BLUE, w=6):
    return ''.join(f'<path d="M{cx+r*math.cos(math.radians(a0)):.0f},{cy+r*math.sin(math.radians(a0)):.0f} A{r},{r} 0 0 1 {cx+r*math.cos(math.radians(a1)):.0f},{cy+r*math.sin(math.radians(a1)):.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' for r in radii)
put(WL, 'term.7', rect(240, 60, 40, 190, GREY, 4) + rect(240, 350, 40, 190, GREY, 4)
    + ''.join(thin(60, y, 230, y, BLUE, 6) for y in (260, 300, 340)) + arcs(260, 300, (100, 170, 240, 310), -45, 45)
    + tag(140, 230, 'wave in') + tag(560, 585, 'it spreads in a fan beyond the gap'))
put(WL, 'term.8', rect(300, 60, 200, 480, '#8b6b4a', 8) + rect(385, 140, 30, 120, '#fff6e0', 4) + rect(385, 340, 30, 120, '#fff6e0', 4)
    + thin(420, 200, 530, 200, INK, 2.5) + thin(420, 400, 530, 400, INK, 2.5) + T(540, 208, 'slit', 's', 'start') + T(540, 408, 'slit', 's', 'start') + T(210, 310, 'card', 't'))
def field_curves(cx, cy, hw, ks):
    for k in ks:
        for sg in (-1, 1):
            yield [(cx + hw, cy), (cx + hw + 60 * k, cy + sg * 110 * k), (cx - hw - 60 * k, cy + sg * 110 * k), (cx - hw, cy)]
def field(cx, cy, hw, ks, col='#7a8aa3'):
    return ''.join(f'<path d="M{p[0][0]},{p[0][1]} C{p[1][0]},{p[1][1]} {p[2][0]},{p[2][1]} {p[3][0]},{p[3][1]}" fill="none" stroke="{col}" stroke-width="4"/>' for p in field_curves(cx, cy, hw, ks))
def filings(cx, cy, hw, ks):
    b = ''
    for p in field_curves(cx, cy, hw, ks):
        for i in range(1, 14):
            t = i / 14; u = 1 - t
            x = sum(c * q[0] for c, q in zip((u ** 3, 3 * u * u * t, 3 * u * t * t, t ** 3), p))
            y = sum(c * q[1] for c, q in zip((u ** 3, 3 * u * u * t, 3 * u * t * t, t ** 3), p))
            dx = sum(c * (b2[0] - a[0]) for c, a, b2 in zip((u * u, 2 * u * t, t * t), p, p[1:]))
            dy = sum(c * (b2[1] - a[1]) for c, a, b2 in zip((u * u, 2 * u * t, t * t), p, p[1:]))
            b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="9" ry="2.5" fill="#4a4f66" transform="rotate({math.degrees(math.atan2(dy, dx)):.0f} {x:.0f} {y:.0f})"/>'
    return b
put(WL, 'term.9', field(400, 300, 120, (1, 1.6, 2.2)) + magnet(280, 270, 240, 60)
    + circ(400, 80, 38, '#fff') + poly([(366, 80), (400, 70), (400, 90)], '#7a8aa3') + poly([(434, 80), (400, 70), (400, 90)], RED)
    + T(460, 90, 'compass', 's', 'start') + tag(400, 580, 'The needle lines up with the push around the magnet'))
put(WL, 'term.11', filings(400, 300, 120, (1, 1.6, 2.2, 2.8)) + magnet(280, 270, 240, 60) + tag(400, 580, 'Iron filings show the curved lines'))
put(WL, 'term.10', '<path class="o" d="M400,60 C500,60 520,170 470,230 C440,265 430,270 400,280 C370,270 360,265 330,230 C280,170 300,60 400,60Z" fill="#e8593b"/>'
    + thin(400, 280, 410, 330, INK, 3) + thin(60, 520, 740, 520, '#8b6b4a', 10)
    + ''.join(f'<rect class="o" x="{x}" y="{y}" width="30" height="10" rx="2" fill="#fff" transform="rotate({r} {x+15} {y+5})" style="stroke-width:3"/>' for x, y, r in ((300, 504, 10), (370, 400, -20), (430, 440, 30), (520, 504, -8), (340, 460, 15)))
    + tag(400, 580, 'A rubbed balloon pulls scraps of paper up'))
put(WL, 'term.14', rect(40, 480, 720, 60, '#7ab648', 0)
    + circ(150, 320, 30, '#c0392b') + arr(190, 320, 300, 320, INK, 6) + tag(150, 400, 'slow') + T(250, 290, 'short arrow', 's')
    + circ(150, 200, 30, '#c0392b') + arr(190, 200, 600, 200, INK, 6) + tag(150, 150, 'fast') + T(400, 170, 'long arrow', 's')
    + tag(400, 585, 'Faster ball: longer arrow, more push'))
put(WL, 'term.34', rect(240, 400, 320, 24, '#c9ced8', 4) + rect(240, 424, 320, 10, '#8f8f98', 2) + dashed([(400, 400), (400, 190)], GREY, 3) + torch(150, 160, 30) + thin(190, 175, 400, 400, BEAM, 8) + thin(400, 400, 640, 175, BEAM, 8)
    + arr(310, 300, 360, 352, '#d98a00', 6) + arr(440, 352, 500, 295, '#d98a00', 6)
    + tag(400, 175, 'equal angles') + tag(400, 475, 'mirror'))
put(WL, 'term.28', ''.join(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{BEAM}" stroke-width="7" stroke-linecap="round"/>' for a in range(-80, 81, 20) for x, y, x2, y2 in [(*pol(400, 330, 100, a), *pol(400, 330, 210, a))])
    + '<path class="o" d="M350,330 L350,380 L450,380 L450,330 A50,50 0 0 0 350,330Z" fill="#e8593b"/>'
    + rect(358, 380, 84, 34, GREY, 4) + thin(375, 414, 375, 470) + thin(425, 414, 425, 470) + tag(400, 540, 'LED'))

def metal(x, y, w=300): return rect(x, y, w, 40, '#b9c0cc', 4) + rect(x, y + 40, w, 14, '#95a0b2', 2)
put(WL, 'term.16', torch(160, 150, 35) + f'<polygon points="215,175 330,330 450,330 280,140" fill="{VIO}" opacity=".35"/>' + thin(210, 172, 390, 330, VIO, 7)
    + metal(250, 330, 320) + ''.join(arr(x, 320, x + dx, 200, '#d98a00', 4) for x, dx in ((420, 30), (480, 50), (540, 70)))
    + T(690, 240, 'electrons', 't') + tag(410, 440, 'metal plate') + tag(400, 585, 'Violet light knocks tiny electrons out of the metal'))
put(WL, 'term.15', torch(160, 150, 35) + thin(210, 172, 390, 330, BEAM, 7) + metal(250, 330, 320) + dot(450, 250, 10, '#d98a00') + arr(450, 240, 480, 170, '#d98a00', 4)
    + T(500, 160, 'a tiny dot leaves', 's', 'start') + tag(410, 440, 'metal') + tag(400, 585, 'Light shines on metal and a dot leaves it'))
put(WL, 'term.17', torch(130, 300, 0, 1.4) + ''.join(dot(260 + i * 26 + (i % 3) * 6, 300 + math.sin(i * 2.1) * (6 + i * 3.5), 5 + (i % 2), '#d98a00') for i in range(20))
    + tag(400, 520, 'a stream of tiny dots of light'))
put(WL, 'term.31', ''.join(dot(80 + i * 28, 300, 7, '#d98a00') for i in range(25)) + arr(60, 380, 740, 380, INK, 5) + tag(400, 450, 'a ray drawn as tiny dots'))
put(WL, 'term.32', f'<polygon points="400,150 270,400 530,400" fill="#cfe8f7" class="o"/>' + thin(100, 330, 340, 290, '#fff', 12).replace('#fff', '#d98a00').replace('stroke-width="12"', 'stroke-width="6"')
    + thin(340, 290, 450, 320, '#d98a00', 6) + thin(450, 320, 720, 440, '#d98a00', 6) + tag(150, 280, 'beam in') + tag(660, 470, 'beam bent') + tag(400, 460, 'prism'))
put(WL, 'term.36', rect(330, 60, 140, 480, '#d8dde6', 4) + circ(400, 300, 9, '#fff6e0') + torch(100, 300, 0, 1) + ''.join(thin(190, 300 + k * 18, 330, 300 + k * 6, BEAM, 5) for k in (-2, -1, 0, 1, 2))
    + ''.join(thin(470, 300, 740, 300 + k * 100, BEAM, 5) for k in (-2, -1, 0, 1, 2)) + tag(400, 585, 'a sheet of foil with a tiny hole'))
put(WL, 'term.22', circ(400, 300, 28, RED) + f'<circle cx="400" cy="300" r="130" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="8 8"/>' + circ(400, 170, 14, BLUE)
    + arr(470, 180, 540, 240, INK, 4) + tag(400, 585, 'a tiny centre with a smaller ball circling it'))
put(WL, 'term.21', circ(400, 300, 22, RED) + ''.join(dot(400 + r * math.cos(a), 300 + r * math.sin(a), 4, BLUE) for r, a in ((50 + (k * 37) % 150 * (1 if k % 3 else 0.5), k * 2.4) for k in range(130)))
    + tag(400, 585, 'where things are likely to be'))
put(WL, 'term.29', circ(110, 300, 50, BLUE) + el(110, 300, 50, 18, 'none') + dot(690, 300, 14, YEL) + arr(180, 300, 660, 300, INK, 5) + tag(110, 390, 'Earth') + tag(690, 350, 'star') + tag(410, 260, 'one light year', 't'))
def ripple_tank(cx, cy, radii):
    return ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-width="6"/>' for r in radii)
put(WL, 'expl.2', '<rect x="40" y="60" width="720" height="440" rx="20" fill="#9fd4f2" class="o"/>' + ripple_tank(330, 280, (40, 100, 160, 220)) + drop(330, 280, 1.2)
    + el(600, 150, 40, 18, '#5fae4a', -20) + thin(430, 262, 430, 298, INK, 3) + thin(490, 262, 490, 298, INK, 3) + thin(432, 280, 488, 280, INK, 3)
    + T(460, 340, 'one wavelength', 's') + tag(400, 560, 'Water seen from above: the leaf only bobs up and down'))
def ribbon(x0, x1, y, amp, wlen, dx, dy, col):
    pts = [(x, y + 0) for x in range(x0, x1 + 1, 6)]
    wave = [(x + dx * amp * math.sin(2 * math.pi * (x - x0) / wlen), y + dy * amp * math.sin(2 * math.pi * (x - x0) / wlen)) for x, _ in pts]
    fill = ''.join(thin(x, y, wx, wy, col, 2) for (x, _), (wx, wy) in list(zip(pts, wave))[::2])
    return fill + wl(wave, col, 6)
put(WL, 'expl.5', thin(120, 300, 740, 300, INK, 4) + ribbon(130, 730, 300, 120, 300, 0, 1, BLUE) + ribbon(130, 730, 300, 110, 300, -.55, .4, RED)
    + rect(90, 200, 30, 200, GREY, 6) + arr(560, 520, 730, 520, INK, 5) + tag(400, 530, 'moving together') + T(250, 120, 'electric', 't') + T(550, 125, 'magnetic', 't')
    + dot(190, 120, 10, BLUE).replace('cx="190"', 'cx="170"') + dot(450, 125, 10, RED))
def packets(x, y, n, w, f): return ''.join(rect(x + i * (w + 22), y, w, w, f, 4) for i in range(n))
put(WL, 'expl.10', rect(600, 80, 60, 420, '#b9c0cc', 4) + packets(80, 150, 4, 28, RED) + arr(380, 164, 560, 164, INK, 4) + ''.join(rect(80 + i * 66, 400, 44, 44, VIO, 4) for i in range(4)) + arr(380, 422, 560, 422, INK, 4)
    + tag(300, 125, 'small red packets: nothing happens') + tag(300, 380, 'larger violet packets: dots knocked out')
    + ''.join(arr(600, 420, 520, 420 + k * 50, '#d98a00', 3) + dot(512, 420 + k * 52, 8, '#d98a00') for k in (-1, 1)))
put(WL, 'expl.0', thin(400, 60, 400, 540, INK, 4) + rect(180, 60, 40, 200, GREY, 4) + rect(180, 340, 40, 200, GREY, 4) + rect(580, 60, 40, 200, GREY, 4) + rect(580, 340, 40, 200, GREY, 4)
    + ''.join(dot(x, y, 6, '#8b5a2b') for y in (280, 300, 320) for x in (40, 80, 120, 150)) + ''.join(dot(x, y, 6, '#8b5a2b') for y in (280, 300, 320) for x in (250, 290, 330, 360))
    + arcs(600, 300, (70, 130, 190), -60, 60) + ''.join(thin(430, y, 570, y, BLUE, 6) for y in (270, 300, 330))
    + tag(200, 585, 'grains go straight on') + tag(600, 585, 'ripples spread out'))
put(WL, 'expl.1', bulb(110, 160, 30) + ''.join(dot(160 + i * 38, 190 + i * 28.5, 6, '#d98a00') for i in range(10)) + ''.join(dot(532 + k * 38, 470 - k * 28.5, 6, '#d98a00') for k in range(1, 7))
    + rect(380, 470, 280, 24, '#c9ced8', 4) + rect(380, 494, 280, 10, '#8f8f98', 2)
    + tag(520, 540, 'mirror') + tag(250, 380, 'dots fly straight'))

def falling(uid, caption):
    put(uid, 'term.35' if uid == WL else 'term.32', rect(40, 500, 720, 50, GREEN, 0) + g(rect(-12, -80, 24, 130, '#f6c744', 4) + poly([(-12, 50), (12, 50), (0, 78)], '#e9c79b') + rect(-12, -100, 24, 20, '#f4a6b8', 4), 400, 250, 1, 15)
        + arr(560, 150, 560, 400, RED, 8) + tag(560, 440, 'down') + tag(400, 585, caption))
def molecule(uid, key):
    put(uid, key, circ(400, 260, 56, RED) + circ(300, 370, 36, '#cfe8f7') + circ(500, 370, 36, '#cfe8f7') + tag(400, 270, 'O') + tag(300, 378, 'H') + tag(500, 378, 'H') + tag(400, 520, 'one bent molecule'))
falling(WL, 'A pencil falls: a pull towards the Earth'); falling(SH, 'A pencil falls towards the Earth'); falling(RF, 'A pencil falls towards the Earth')
molecule(WL, 'term.23'); molecule(SH, 'term.31')

# ---- shadows ----
GRASS = '#7ab648'
def land(y=480): return rect(-10, y, 820, 640 - y, GRASS, 0)
def sunray(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#f2a516" stroke-width="5" stroke-dasharray="3 10" stroke-linecap="round"/>'
def pencil(x, y, h, w=26): return rect(x - w / 2, y - h, w, h - 22, '#f6c744', 3) + poly([(x - w / 2, y - 22), (x + w / 2, y - 22), (x, y)], '#e9c79b') + rect(x - w / 2, y - h - 14, w, 14, '#f4a6b8', 3)
def shadowbar(x1, x2, y): return f'<polygon points="{x1},{y} {x2},{y} {x2 + 10},{y + 22} {x1 + 10},{y + 22}" fill="#4a4f66" opacity=".55"/>'
def earth(cx, cy, r, equator=True):
    b = circ(cx, cy, r, '#4aa3df') + ''.join(el(cx + dx * r, cy + dy * r, w * r, h * r, GREEN, rot) for dx, dy, w, h, rot in ((-.3, -.45, .3, .2, 20), (.35, -.1, .25, .35, -10), (-.4, .35, .22, .15, 0)))
    return b + (f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .22}" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="14 8"/>' if equator else '')
put(SH, 'term.0', land() + pencil(250, 480, 150) + shadowbar(262, 520, 468) + thin(190, 330, 190, 480, INK, 3) + thin(180, 330, 200, 330) + thin(180, 480, 200, 480)
    + T(100, 410, 'pencil', 's') + thin(262, 530, 520, 530, INK, 3) + thin(262, 520, 262, 540) + thin(520, 520, 520, 540) + T(390, 570, 'shadow', 's') + T(400, 130, 'pencil height  \u00f7  shadow length', 't'))
put(SH, 'term.1', thin(250, 440, 580, 440, INK, 6) + thin(250, 440, 520, 250, INK, 6) + dot(250, 440, 9, RED) + f'<path class="o n" d="M330,440 A80,80 0 0 0 316,392" marker-end="url(#a)"/>' + tag(250, 490, 'meeting point') + tag(400, 540, 'two lines and the turn between them'))
put(SH, 'term.2', circ(400, 300, 190, '#fff') + thin(400, 110, 400, 490, INK, 5) + thin(210, 300, 590, 300, INK, 5) + '<polyline points="430,300 430,270 400,270" fill="none" stroke="#1f2440" stroke-width="3"/>' + T(480, 255, '90\u00b0', 't') + tag(400, 560, 'a circle in four quarters'))
put(SH, 'term.3', land() + thin(300, 480, 300, 280, '#8b5a2b', 14) + shadowbar(300, 560, 468) + sun(90, 100, 36) + sunray(130, 138, 560, 480)
    + '<path class="o n" d="M500,480 A60,60 0 0 1 512,443" style="stroke-width:3"/>' + T(450, 440, 'angle', 's') + T(380, 570, 'the Sun\'s height angle is at the shadow tip', 's'))
put(SH, 'term.4', rect(0, 0, 800, 330, '#ffe3b0', 0) + f'<path d="M280,330 A120,120 0 0 1 520,330Z" fill="#ffb347" stroke="{INK}" stroke-width="4"/>' + rect(-10, 330, 820, 310, GRASS, 0) + thin(-10, 330, 810, 330, INK, 4)
    + tag(400, 400, 'far line of the ground') + tag(400, 570, 'The Sun touches the far line'))
def beam_to(x, y): return sunray(x - 190, y - 250, x, y)
put(SH, 'term.5', land(470) + pencil(200, 470, 100) + rect(380, 360, 26, 110, '#e9c79b', 3) + ''.join(thin(380, 365 + k * 18, 393, 365 + k * 18, INK, 2.5) for k in range(5))
    + rect(580, 410, 20, 60, '#8b5a2b', 3) + circ(590, 370, 55, '#5fae4a') + beam_to(200, 370) + beam_to(393, 360) + beam_to(590, 315)
    + tag(200, 520, 'pencil') .replace('y="520"', 'y="525"') + tag(393, 525, 'ruler') + tag(590, 525, 'tree') + tag(400, 585, 'Sunbeams run side by side'))
put(SH, 'term.10', earth(400, 300, 190) + tag(400, 560, 'equator: the line round the middle'))
put(SH, 'term.11', g(earth(0, 0, 160, False) + thin(0, -230, 0, 230, INK, 5) + f'<ellipse cx="0" cy="0" rx="160" ry="35" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="14 8"/>', 400, 300, 1, 23.5)
    + f'<path class="o n" d="M520,150 C600,110 650,160 620,210" marker-end="url(#a)"/>' + tag(640, 270, 'spin') + tag(250, 70, 'leaning axis') + tag(400, 585, 'The Earth leans and spins'))
put(SH, 'term.12', dashed([(400, 90), (400, 520)], GREY, 4) + g(thin(0, -240, 0, 240, '#8b5a2b', 14) + circ(0, -240, 12, RED), 400, 300, 1, 23.5)
    + '<path class="o n" d="M400,170 A130,130 0 0 1 452,184" style="stroke-width:3"/>' + T(500, 160, '23.5\u00b0', 't') + tag(400, 575, 'a pole leaning from the upright'))
put(SH, 'term.13', sun(100, 300, 70) + ''.join(arr(190, y, 440, y, '#f2a516', 4) for y in (260, 300, 340)) + earth(600, 300, 140) + tag(100, 420, 'Sun') + tag(600, 490, 'Earth') + tag(400, 575, 'Light lies along the equator'))
put(SH, 'term.14', land() + rect(300, 240, 20, 240, '#8b5a2b', 3) + ''.join(thin(300, 480 - k * 20, 320, 480 - k * 20, INK, 2.5) for k in range(1, 12))
    + shadowbar(310, 360, 468) + sun(310, 90, 30) + thin(210, 240, 210, 480, INK, 3) + thin(200, 240, 220, 240) + thin(200, 480, 220, 480) + T(150, 370, '12 units', 's') + T(440, 440, 'short noon shadow', 's', 'start') + tag(400, 570, 'The Sun is high: the shadow is short'))
put(SH, 'term.16', '<polygon class="o" points="120,450 600,450 700,530 220,530" fill="#d8dde6"/>' + ''.join(thin(x1, 455, x2, 525, GREY, 3) for x1, x2 in ((200, 280), (270, 330), (340, 370), (410, 410), (480, 450), (550, 530)))
    + poly([(290, 490), (345, 490), (290, 300)], '#e8593b') + f'<polygon points="345,490 290,490 420,505 475,505" fill="#4a4f66" opacity=".5"/>' + T(150, 300, 'slanted stick', 's', 'start') + thin(250, 310, 285, 340, INK, 2.5)
    + T(520, 400, 'plate with hour marks', 's') + tag(400, 585, 'A sundial'))
put(SH, 'term.17', '<polygon class="o" points="120,450 600,450 700,530 220,530" fill="#d8dde6"/>' + ''.join(thin(x1, 455, x2, 525, GREY, 3) for x1, x2 in ((200, 280), (270, 330), (340, 370), (480, 450), (550, 530))) + thin(410, 455, 410, 525, RED, 6)
    + poly([(290, 490), (345, 490), (290, 300)], '#e8593b') + f'<polygon points="345,490 290,490 430,520 485,520" fill="#4a4f66" opacity=".5"/>'.replace('430,520 485,520', '400,520 455,520') + T(520, 400, 'the shadow touches an hour line', 's') + thin(500, 410, 430, 490, INK, 2.5) + tag(400, 585, 'Read the hour where the shadow lands'))
put(SH, 'term.18', '' + ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="#8fa0d8" stroke-width="2" stroke-dasharray="4 8"/>' for r in (60, 120, 180, 240))
    + ''.join(circ(*pol(400, 300, r, a), 7, '#fff6c8') for r, a in ((60, 30), (60, 120), (120, 80), (120, 250), (180, 140), (180, 310), (240, 20), (240, 250))) + circ(400, 300, 12, '#ffe66b') + tag(400, 355, 'still star').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"')
    + tag(400, 585, 'The other stars circle round one still star').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:none"'), DARK)
put(SH, 'term.21', rect(-10, 500, 820, 140, GRASS, 0) + ''.join(dot(400 + 90 * math.sin(2 * t / 20 * math.pi), 300 - 170 * math.sin(t / 20 * math.pi), 8, '#f2a516') for t in range(0, 40)) + tag(400, 585, 'The Sun\'s noon spot over a year draws a tall thin 8'))
put(SH, 'term.26', '<polygon class="o" points="120,470 400,250 680,470" fill="#c97b4a"/>' + rect(120, 470, 560, 70, '#e9c79b', 4) + g(rect(-110, -14, 220, 28, '#2f5fb0', 4) + ''.join(thin(k * 55, -14, k * 55, 14, '#bfe3f5', 2) for k in (-1, 0, 1)), 300, 330, 1, -38)
    + ''.join(sunray(300 + o * .8 - 250 * .6 * 1.1, 330 - o * .6 - 250 * .8 * 1.1, 300 + o * .8 - 14 * .6, 330 - o * .6 - 14 * .8) for o in (-70, 0, 70))
    + '<polyline points="288,314 299,293 313,303" fill="none" stroke="#1f2440" stroke-width="3"/>' + tag(400, 585, 'the beam meets the panel squarely'))
put(SH, 'term.30', sun(100, 300, 70) + circ(480, 300, 22, '#c9ced8') + circ(680, 300, 70, '#4aa3df') + f'<polygon points="500,280 640,300 500,320" fill="#2a2f45" opacity=".5"/>' + dot(640, 300, 12, '#2a2f45')
    + ''.join(thin(190, y, 460, 300 + (y - 300) * .15, '#f2a516', 3) for y in (250, 300, 350)) + tag(100, 410, 'Sun') + tag(480, 360, 'Moon') + tag(680, 410, 'Earth') + tag(400, 560, 'Not to scale'))
put(SH, 'term.33', '<path class="o" d="M120,470 A280,280 0 0 1 680,470Z" fill="#bfe3f5" opacity=".85"/>' + ''.join(thin(*pol(400, 470, 280, 90 - a), *pol(400, 470, 280 - (22 if a % 90 == 0 else 12 if a % 30 == 0 else 7), 90 - a), INK, 3) for a in range(0, 181, 10))
    + thin(60, 470, 740, 470, INK, 5) + thin(400, 470, *pol(400, 470, 320, 40), RED, 6) + '<path class="o n" d="M520,470 A120,120 0 0 0 492,395" style="stroke-width:3"/>' + T(540, 420, 'angle', 's', 'start') + tag(400, 560, 'A protractor on a drawn angle'))
def hour_shadow(h, lat=13):
    H = math.radians((h - 12) * 15); phi = math.radians(lat)
    az = math.degrees(math.atan2(math.sin(H), math.cos(H) * math.sin(phi)))
    alt = math.asin(math.cos(phi) * math.cos(H))
    return az, min(1 / math.tan(alt), 2.2)
def hours_top_view():
    b = ''
    for h, lab in ((8, '8'), (9, '9'), (10, '10'), (11, '11'), (12, '12'), (13, '1'), (14, '2'), (15, '3'), (16, '4')):
        az, ln = hour_shadow(h); L = 150 * ln + 20
        x, y = 400 + L * math.sin(math.radians(az)), 470 - L * math.cos(math.radians(az))
        b += thin(400, 470, x, y, '#4a4f66', 6) + T(400 + (L + 28) * math.sin(math.radians(az)), 470 - (L + 28) * math.cos(math.radians(az)) + 7, lab, 's')
    return b + circ(400, 470, 14, '#8b5a2b')
put(SH, 'expl.6', hours_top_view() + tag(110, 360, 'morning: close together', 'start') + tag(400, 300, 'near noon: they swing wide') + tag(400, 575, 'Top view of an upright stick: the hour shadows'))
put(SH, 'summary', land() + rect(40, 330, 70, 150, '#c98a52', 3) + rect(52, 230, 46, 100, '#d9a066', 3) + poly([(52, 230), (98, 230), (75, 170)], '#c98a52') + rect(65, 130, 20, 40, '#e8593b', 3)
    + shadowbar(110, 508, 468) + '<path class="o" d="M580,480 Q590,450 600,450 Q610,450 620,480Z" fill="#e0c9a0"/>' + pencil(600, 450, 70, 18) + shadowbar(610, 724, 468)
    + sunray(30, 93, 508, 480) + sunray(510, 307, 724, 480) + sun(58, 46, 22)
    + tag(100, 530, 'temple tower') + tag(600, 530, 'pencil') + tag(400, 585, 'One Sun, one slant: tall things, long shadows'))
def books(x, y, n): return ''.join(rect(x, y - 28 * (i + 1), 140, 28, ['#2f5fb0', '#e8593b', '#5fae4a'][i % 3], 3) for i in range(n))
put(SH, 'setup.e1.0', land(470) + rect(380, 468, 300, 8, '#fff', 0) + '<path class="o" d="M590,468 Q600,425 620,425 Q640,425 650,468Z" fill="#e0c9a0"/>' + pencil(620, 425, 110, 18)
    + books(60, 470, 3) + torch(130, 340, 8, .9) + dashed([(190, 360), (620, 360)], '#f2a516', 4) + dashed([(190, 345), (620, 335)], '#f2a516', 4).replace('(', '(') + thin(40, 340, 40, 470, INK, 3) + thin(30, 340, 50, 340) + thin(30, 470, 50, 470) + T(40, 300, '30 cm', 's', 'start').replace('x="40"', 'x="70"')
    + thin(130, 540, 620, 540, INK, 3) + thin(130, 530, 130, 550) + thin(620, 530, 620, 550) + tag(375, 580, '60 cm') + shadowbar(630, 740, 462))
put(SH, 'setup.e1.1', ''.join(thin(40 + k * 40, 60, 40 + k * 40, 500, '#cfd8e6', 2) for k in range(19)) + ''.join(thin(40, 60 + k * 40, 760, 60 + k * 40, '#cfd8e6', 2) for k in range(12))
    + thin(40, 500, 760, 500, INK, 5) + thin(300, 500, 300, 460, '#e8593b', 8) + circ(60, 380, 12, '#ffe66b') + thin(60, 380, 420, 500, INK, 3)
    + T(318, 450, '1 cm', 's', 'start') + T(40, 340, 'lamp 3 cm up', 's', 'start') + T(180, 535, '6 cm', 's') + thin(60, 520, 300, 520, INK, 3) + thin(60, 512, 60, 528) + thin(300, 512, 300, 528) + T(500, 560, 'shadow tip: where the ruled line meets the floor', 's'))
put(SH, 'setup.e1.2', land(470) + '<path class="o" d="M130,470 Q140,425 160,425 Q180,425 190,470Z" fill="#e0c9a0"/>' + pencil(160, 425, 110, 18) + shadowbar(190, 520, 462) + dot(520, 470, 8, RED)
    + rect(120, 520, 560, 40, '#f6c744', 3) + ''.join(thin(120 + k * 28, 520, 120 + k * 28, 520 + (24 if k % 5 == 0 else 14), INK, 2) for k in range(21)) + tag(400, 585, 'ruler from the pencil\'s foot to the shadow tip').replace('y="585"', 'y="590"'))
put(SH, 'setup.e1.3', land(470) + '<rect class="o" x="100" y="450" width="600" height="24" fill="#c9a06a"/>' + '<path class="o" d="M200,450 Q210,415 230,415 Q250,415 260,450Z" fill="#e0c9a0"/>' + pencil(230, 415, 120, 18)
    + '<path class="o" d="M430,450 Q440,415 460,415 Q480,415 490,450Z" fill="#e0c9a0"/>' + rect(450, 270, 20, 150, '#e9c79b', 3) + ''.join(thin(450, 285 + k * 22, 462, 285 + k * 22, INK, 2) for k in range(6))
    + sun(120, 90, 32) + shadowbar(250, 340, 458).replace('fill="#4a4f66"', 'fill="#4a4f66"') + shadowbar(470, 640, 458) + tag(230, 520, 'pencil') + tag(460, 520, 'ruler') + tag(400, 585, 'side by side, in the same sunlight'))
put(SH, 'setup.e1.4', '<rect x="60" y="60" width="680" height="480" rx="6" fill="#fffdf5" class="o"/>' + thin(200, 440, 200, 160, INK, 6) + thin(200, 440, 600, 440, INK, 6) + thin(200, 160, 600, 440, '#f2a516', 5).replace('stroke-width="5"', 'stroke-width="5" stroke-dasharray="3 10"')
    + T(150, 300, 'stick', 's') + T(400, 480, 'shadow', 's') + '<path class="o n" d="M520,440 A80,80 0 0 0 534,396" style="stroke-width:3"/>'.replace('534,396', '540,396') + T(560, 400, 'angle at the tip', 's', 'start').replace('x="560"', 'x="470"').replace('y="400"', 'y="370"') + circ(600, 440, 10, RED))

# ---- refraction ----
GLASS = '#cfe8f7'
def lens(cx, cy, h=170, w=45): return f'<path class="o" d="M{cx},{cy - h} Q{cx + w},{cy} {cx},{cy + h} Q{cx - w},{cy} {cx},{cy - h}Z" fill="{GLASS}"/>'
def ray_pair(x0, cx, fx, cy, ys, col='#d98a00', w=5): return ''.join(thin(x0, y, cx, y, col, w) + thin(cx, y, fx, cy, col, w) for y in ys)
def dim(x1, x2, y, label, ly=None):
    return thin(x1, y, x2, y, INK, 3) + thin(x1, y - 10, x1, y + 10) + thin(x2, y - 10, x2, y + 10) + T((x1 + x2) / 2, ly or y + 34, label, 's')
put(RF, 'term.3', ray_pair(60, 330, 620, 300, (190, 245, 300, 355, 410)) + lens(330, 300) + dot(620, 300, 10, RED) + tag(620, 345, 'meet here') + tag(400, 560, 'Parallel rays meet at a point behind the lens'))
put(RF, 'term.4', ray_pair(60, 250, 560, 300, (200, 250, 300, 350, 400)) + lens(250, 300) + rect(556, 150, 12, 300, '#fff', 3) + dot(562, 300, 9, '#ffe66b') + dim(250, 562, 500, 'gap from lens to card') + tag(562, 130, 'card'))
put(RF, 'term.5', ray_pair(60, 250, 650, 300, (200, 250, 300, 350, 400)) + lens(250, 300) + dot(650, 300, 10, RED) + dim(250, 650, 470, 'focal length = 0.5 m') + tag(400, 550, 'power = 1 \u00f7 0.5 = 2 dioptres') + tag(650, 250, 'focus'))
put(RF, 'term.6', ray_pair(40, 230, 370, 170, (100, 135, 170, 205, 240)) + lens(230, 170, 90, 70) + dot(370, 170, 8, RED) + dim(230, 370, 275, 'thick lens: short focal length', 300).replace('y="300"', 'y="300"')
    + ray_pair(40, 230, 530, 440, (370, 405, 440, 475, 510)) + lens(230, 440, 90, 28) + dot(530, 440, 8, RED) + dim(230, 530, 550, 'thin lens: long focal length', 580))
put(RF, 'term.0', rect(40, 440, 720, 110, '#8b6b4a', 0) + '<path class="o" d="M300,250 L500,250 L480,500 L320,500Z" fill="#e8f6ff"/>' + '<path d="M304,310 L496,310 L480,500 L320,500Z" fill="#7cc4ee" opacity=".75"/>' + thin(304, 310, 496, 310, '#fff', 4)
    + thin(560, 60, 440, 300, '#f6c744', 22).replace('stroke="#f6c744"', 'stroke="#1f2440"') + thin(560, 60, 440, 300, '#f6c744', 14) + thin(420, 340, 380, 420, '#1f2440', 30) + thin(420, 340, 380, 420, '#f6c744', 22)
    + tag(640, 300, 'pencil looks broken').replace('x="640"', 'x="620"') + tag(620, 330, 'at the water line'))
put(RF, 'term.2', circ(210, 300, 70, '#bfe3f5') + ''.join(thin(40, y, 150 + (y - 300) * .35, y * .75 + 75, '#d98a00', 4) + thin(150 + (y - 300) * .35, y * .75 + 75, 340, 300, '#d98a00', 4) for y in (250, 275, 325, 350))
    + dot(340, 300, 8, RED) + rect(520, 230, 40, 140, '#bfe3f5', 3) + ''.join(thin(430, y, 700, y, '#d98a00', 4) for y in (250, 275, 325, 350)) + tag(210, 410, 'round bottle') + tag(540, 410, 'flat pane') + tag(400, 560, 'Round: rays meet. Flat: they stay side by side.'))
def arrow_up(x, y, h, col): return thin(x, y, x, y - h, INK, 14) + thin(x, y, x, y - h, col, 8) + poly([(x - 20, y - h), (x + 20, y - h), (x, y - h - 28)], col)
put(RF, 'term.8', arrow_up(150, 450, 70, RED) + T(400, 360, '\u00d7 5', 't').replace('class="t"', 'class="t" style="font-size:64px"') + arr(250, 400, 540, 400, INK, 6) + arrow_up(640, 450, 350, RED) + tag(150, 500, 'small') + tag(640, 500, 'five times bigger'))
def eye_front(cx, cy, pr, dome=False):
    b = f'<path class="o" d="M{cx-170},{cy} Q{cx},{cy-120} {cx+170},{cy} Q{cx},{cy+120} {cx-170},{cy}Z" fill="#fff"/>' + circ(cx, cy, 78, '#4a8fc7') + circ(cx, cy, pr, '#1f2440')
    return b + (f'<circle cx="{cx}" cy="{cy}" r="88" fill="#bfe3f5" opacity=".55" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>' if dome else '')
put(RF, 'term.9', eye_front(400, 290, 30, True) + thin(500, 215, 560, 140, INK, 2.5) + tag(560, 120, 'clear dome') + tag(400, 560, 'The front of the eye is a clear dome'))
put(RF, 'term.10', eye_front(210, 290, 58).replace('Q210,170', 'Q210,170') + eye_front(590, 290, 18) + tag(210, 440, 'wide pupil') + tag(590, 440, 'narrow pupil'))
def eye_side(cx, cy, rx, ry, focus_x, ret_on=True):
    ret = f'<path d="M{cx+rx*.55},{cy-ry*.82} A{rx},{ry} 0 0 1 {cx+rx*.55},{cy+ry*.82}" fill="none" stroke="#e86f8a" stroke-width="16" stroke-linecap="round"/>'
    b = f'<ellipse class="o" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fffdf5"/>' + ret + f'<path class="o" d="M{cx-rx-25},{cy-60} Q{cx-rx+20},{cy} {cx-rx-25},{cy+60}" fill="#bfe3f5" style="stroke-width:4"/>'
    return b + lens(cx - rx + 70, cy, 70, 18)
def eye_rays(cx, cy, rx, fx, end=None, solid_to=None):
    lx = cx - rx + 70; b = ''
    for k in (-45, -20, 20, 45):
        b += thin(cx - rx - 120, cy + k, lx, cy + k, '#d98a00', 4)
        if solid_to:
            yy = cy + k + (cy - (cy + k)) * (solid_to - lx) / (fx - lx)
            b += thin(lx, cy + k, solid_to, yy, '#d98a00', 4) + f'<line x1="{solid_to}" y1="{yy:.0f}" x2="{fx}" y2="{cy}" stroke="#d98a00" stroke-width="3" stroke-dasharray="6 8"/>'
        else: b += thin(lx, cy + k, fx, cy, '#d98a00', 4)
        if end: b += thin(fx, cy, end, cy - k * (end - fx) / (fx - lx), '#d98a00', 4)
    return b
put(RF, 'term.11', eye_side(430, 300, 230, 190, 0) + thin(580, 190, 650, 120, INK, 2.5) + tag(650, 100, 'back layer') + tag(400, 575, 'The back layer catches the picture'))
put(RF, 'term.14', eye_side(470, 300, 290, 170, 0) + eye_rays(470, 300, 290, 600, 665) + dot(600, 300, 9, RED) + tag(560, 560, 'too long: rays meet before the back'))
put(RF, 'term.15', eye_side(450, 300, 200, 170, 0) + eye_rays(450, 300, 200, 700, None, 640) + dot(700, 300, 9, RED) + tag(450, 560, 'too short: rays meet behind the back'))
put(RF, 'term.17', circ(210, 300, 90, GLASS) + circ(210, 300, 90, 'none') + tag(210, 440, 'clear lens') + circ(590, 300, 90, '#e8e4dc') + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="22" fill="#fff" opacity=".75"/>' for x, y in ((560, 270), (610, 310), (570, 330), (620, 260))) + tag(590, 440, 'cloudy lens') + tag(400, 560, 'Light cannot pass the cloudy lens'))
put(RF, 'term.29', rect(0, 0, 800, 300, '#cfe8f7', 0) + rect(0, 300, 800, 300, '#4aa3df', 0) + thin(0, 300, 800, 300, INK, 4) + '<path class="o" d="M560,305 L650,305 L635,330 L575,330Z" fill="#8b5a2b"/>' + thin(605, 305, 605, 250, INK, 4) + poly([(605, 255), (605, 300), (645, 300)], '#fff')
    + tag(605, 360, 'ship at the far line') + tag(400, 575, 'The sea, seen from the shore'))
put(RF, 'term.22', wl(sine(60, 300, 680, 70, 170, 0, 4), BLUE, 7) + thin(145, 180, 315, 180, INK, 3) + thin(145, 170, 145, 190) + thin(315, 170, 315, 190) + tag(230, 160, 'one length') + tag(400, 560, 'A wave with one wavelength marked'))

def bottle2(x, y): return rect(x - 30, y - 40, 60, 120, '#bfe3f5', 14) + rect(x - 14, y - 62, 28, 22, '#4aa3df', 3)
def cyl_row(y, R, label):
    cx = 330; f = cx + 2 * R
    return (torch(120, y, 0, .8) + ''.join(thin(175, y + k * R, cx - R * .8, y + k * R, '#d98a00', 4) + thin(cx - R * .8, y + k * R, f, y, '#d98a00', 4) for k in (-.6, -.3, .3, .6))
        + circ(cx, y, R, '#bfe3f5') + rect(f - 6, y - 70, 12, 140, '#fff', 3) + thin(f, y - 40, f, y + 40, '#ffe66b', 8) + T(f + 40, y + 8, label, 's', 'start'))
put(RF, 'summary', cyl_row(170, 28, 'thin bottle: card close') + cyl_row(420, 64, 'fat bottle: card far') + tag(400, 585, 'Seen from above: a far torch, a bottle, a card behind'))
put(RF, 'setup.e1.0', rect(40, 400, 720, 30, '#c9a06a', 4) + torch(150, 350, 0, .9) + bottle2(560, 340) + thin(210, 350, 530, 350, '#d98a00', 3) + dim(120, 580, 480, '3 metres or more') + tag(560, 262, 'bottle of water') + tag(150, 300, 'torch') + tag(400, 585, 'Dim the room'))
put(RF, 'setup.e1.1', rect(40, 440, 720, 30, '#c9a06a', 4) + bottle2(300, 380) + rect(430, 330, 14, 110, '#fff', 3) + thin(437, 340, 437, 430, '#ffe66b', 8)
    + dim(330, 437, 520, 'bottle to card') + tag(520, 300, 'card with a bright line') + tag(300, 290, 'bottle') + tag(400, 585, 'Slide the card back until the line is thinnest'))
put(RF, 'setup.e1.2', ''.join(rect(cx - w / 2, 200, w, 200, '#bfe3f5', 20) + rect(cx - 14, 170, 28, 30, '#4aa3df', 3) + thin(cx - w / 2, 440, cx + w / 2, 440, INK, 4) + thin(cx - w / 2, 430, cx - w / 2, 450) + thin(cx + w / 2, 430, cx + w / 2, 450) + T(cx, 490, lab, 's')
        for cx, w, lab in ((160, 90, 'thin'), (400, 130, 'middle'), (640, 190, 'wide')))
    + tag(400, 560, 'Measure each bottle across, with a ruler under it'))
put(RF, 'setup.e1.3', rect(60, 90, 680, 420, '#f1ede0', 6) + ''.join(dot(100 + (k % 17) * 38, 130 + (k // 17) * 38, 5, '#4a4f66') for k in range(17 * 10) if (400 - (100 + (k % 17) * 38)) ** 2 + (300 - (130 + (k // 17) * 38)) ** 2 > 110 ** 2)
    + circ(400, 300, 100, '#bfe3f5').replace('fill="#bfe3f5"', 'fill="#bfe3f5" fill-opacity=".6"') + ''.join(dot(400 + dx, 300 + dy, 15, '#4a4f66') for dx, dy in ((-50, -45), (50, -45), (-50, 45), (50, 45), (0, 0)))
    + tag(400, 560, 'Looking down through the drop: the dots look bigger'))
# ---- living light ----
def lt(x, y, s, a='middle'): return T(x, y, s, 's', a).replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1c2447"')
GLOW = '#d8ff6a'
def firefly(x, y, sc_=1, lit=True):
    b = (f'<ellipse cx="-62" cy="8" rx="70" ry="52" fill="{GLOW}" opacity=".45"/><ellipse cx="-62" cy="8" rx="46" ry="34" fill="{GLOW}" opacity=".6"/>' if lit else '')
    b += ''.join(thin(sx, 22, sx + d, 62, INK, 4) for sx, d in ((-10, -10), (8, 0), (26, 12))) + el(-60, 8, 44, 26, GLOW if lit else '#bcc68a') + el(0, 4, 40, 24, '#4a3a2f') + circ(46, 6, 18, '#2f2420') + dot(54, 0, 4, '#fff')
    b += el(-12, -22, 58, 12, '#d9e8f5', -12) + thin(56, -8, 78, -34, INK, 3)
    return g(b, x, y, sc_)
put(LL, 'term.7', rect(0, 0, 800, 600, DARK, 0) + firefly(400, 280, 1.9) + lt(400, 520, 'A firefly flashes in complete darkness'), DARK)
put(LL, 'term.6', rect(0, 0, 800, 600, DARK, 0) + ''.join(f'<circle cx="{x}" cy="{y}" r="44" fill="{GLOW}" opacity=".25"/>' + poly([pol(x, y, 22 if k % 2 else 10, k * 36) for k in range(10)], GLOW) for x, y in ((180, 160), (400, 120), (610, 200), (300, 300), (500, 340)))
    + lt(400, 520, 'Glow stars shine long after the light goes off'), DARK)
put(LL, 'term.14', rect(0, 0, 800, 600, DARK, 0) + rect(0, 250, 800, 350, '#1d3b6b', 0) + ''.join(wl(sine(0, 300 + k * 70, 800, 14, 180, k, 4), '#4a7fc0', 5) for k in range(4))
    + ''.join(dot(60 + (k * 97) % 700, 300 + (k % 4) * 70, 7, '#7fe9ff') + f'<circle cx="{60 + (k * 97) % 700}" cy="{300 + (k % 4) * 70}" r="14" fill="#7fe9ff" opacity=".3"/>' for k in range(14)) + lt(400, 550, 'Sea sparkle: plankton flash when the water moves'), DARK)
def wave_bars():
    b = ''
    for y, wlen, col, e, lab in ((140, 90, BLUE, 120, 'blue'), (300, 106, GREEN, 102, 'green'), (460, 130, RED, 83, 'red')):
        b += wl(sine(40, y, 480, 40, wlen, 0, 4), col, 7) + T(560, y - 8, lab, 't', 'start') + rect(560, y + 6, e * 1.6, 26, col, 4)
    return b
put(LL, 'expl.0', wave_bars() + tag(400, 585, 'longer bar = more energy in each bit of light'))
put(LL, 'term.0', ''.join(wl(sine(60, y, 600, 45, wlen, 0, 4), col, 7) + T(740, y + 8, lab, 's', 'end') for y, wlen, col, lab in ((140, 90, BLUE, 'blue'), (300, 106, GREEN, 'green'), (460, 130, RED, 'red'))) + tag(400, 560, 'Blue: shortest wave. Red: longest.'))
def highlighter(x, y, rot, glow):
    b = (f'<ellipse cx="0" cy="0" rx="118" ry="44" fill="{GLOW}" opacity=".4"/>' if glow else '') + rect(-110, -22, 170, 44, '#ffe94a', 8) + rect(-110, -22, 40, 44, '#2f5fb0', 8) + poly([(60, -20), (100, -10), (100, 10), (60, 20)], '#d8c93a')
    return g(b, x, y, 1, rot)
def glowstar(x, y, r=34): return f'<circle cx="{x}" cy="{y}" r="{r * 2}" fill="{GLOW}" opacity=".3"/>' + poly([pol(x, y, r if k % 2 == 0 else r * .5, k * 36) for k in range(10)], GLOW)
put(LL, 'summary', ''.join(rect(30 + k * 255, 60, 230, 340, DARK, 14) for k in range(3)) + highlighter(145, 230, -20, True).replace('scale(1)', 'scale(.8)') + glowstar(400, 200, 46) + firefly(675, 250, .75) + el(660, 320, 60, 18, '#5fae4a', -8)
    + tag(145, 450, 'fed by light') + tag(400, 450, 'fed by stored light') + tag(655, 450, 'fed by chemistry') + tag(400, 555, 'Three kinds of glow'))
put(LL, 'setup.e1.0', rect(0, 0, 800, 600, '#8f96b8', 0) + rect(80, 120, 640, 360, '#fff', 6) + thin(130, 220, 400, 220, '#ffe94a', 26) + thin(130, 340, 400, 340, '#f6c744', 12) + glowstar(570, 280, 44).replace(GLOW, '#cfe86a')
    + tag(265, 180, 'highlighter line') + tag(265, 400, 'crayon line') + tag(570, 360, 'glow sticker') + tag(400, 560, 'A dim room'))
put(LL, 'setup.e2.0', rect(60, 300, 680, 220, '#fff', 6) + ''.join(rect(cx - 45, 80, 90, 150, '#2a2f45', 14) + rect(cx - 37, 96, 74, 110, col, 4) + thin(cx, 230, cx, 300, GREY, 3) + poly([pol(cx, 410, 36 if k % 2 == 0 else 18, k * 36) for k in range(10)], '#cfe86a') for cx, col in ((160, '#4a8fff'), (400, '#4ac36b'), (640, '#e8593b')))
    + tag(400, 575, 'Three stickers, three coloured screens'))
put(LL, 'setup.e2.1', rect(0, 0, 800, 600, DARK, 0) + rect(60, 160, 680, 280, '#2a3358', 6) + ''.join(f'<circle cx="{cx}" cy="300" r="{r}" fill="{GLOW}" opacity="{o}"/>' + poly([pol(cx, 300, 36 if k % 2 == 0 else 18, k * 36) for k in range(10)], GLOW) for cx, r, o in ((160, 100, .55), (400, 80, .3), (640, 60, .12)))
    + lt(400, 500, 'Compare the glows side by side'), DARK)
put(LL, 'expl.1', rect(0, 0, 800, 600, DARK, 0) + f'<polygon points="400,60 150,500 650,500" fill="#6aa8ff" opacity=".2"/>' + circ(400, 70, 28, '#6aa8ff') + circ(220, 330, 75, '#2a1414') + poly([(220, 255), (200, 235), (225, 245), (245, 228), (240, 255)], '#2f6f3a')
    + thin(430, 330, 700, 330, GLOW, 34) + thin(430, 330, 700, 330, '#fff6a8', 14) + lt(220, 450, 'tomato: nearly black') + lt(565, 450, 'highlighter: glows green') + lt(400, 560, 'Both under a blue light'), DARK)
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
