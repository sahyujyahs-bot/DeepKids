"""Code-drawn diagrams for Science units: lasers L4, light carries messages L4, light in space L4, living light L4.
python3 app/build/drawings_py/l45_h35.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, NIGHT = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#1d2347'
L4, M4, S4, V4 = 'sci.light.lasers.L4', 'sci.light.light-carries-messages.L4', 'sci.light.light-in-space.L4', 'sci.light.living-light.L4'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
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
def sine(x0, y0, L, amp, wl, ph=0, step=4):
    return [(x0 + i, y0 + amp * math.sin(2 * math.pi * (i / wl) + ph)) for i in range(0, int(L) + 1, step)]
def wl(pts, col=INK, w=5): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def beam(x1, y1, x2, y2, h1, h2, col='#ffe27a', op=.75):
    return f'<polygon points="{x1},{y1-h1} {x2},{y2-h2} {x2},{y2+h2} {x1},{y1+h1}" fill="{col}" opacity="{op}"/>'
def torch(x, y, rot=0, s=1):
    b = rect(-70, -22, 90, 44, '#5b6275', 6) + path('M20,-22 L62,-40 L62,40 L20,22Z', '#c9ced8') + rect(-50, -14, 30, 28, YEL, 4)
    return g(b, x, y, s, rot)
def sun(x, y, r=40): return ''.join(thin(x + math.cos(a) * (r + 8), y + math.sin(a) * (r + 8), x + math.cos(a) * (r + 24), y + math.sin(a) * (r + 24), '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + circ(x, y, r, '#ffd84a')
def stars(n=40, seed=0): return ''.join(f'<circle cx="{((k+seed)*173)%800}" cy="{((k+seed)*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def clock(x, y, r, frac):
    a = frac * 360; x1, y1 = pol(x, y, r, a)
    return circ(x, y, r, '#fff') + f'<path d="M{x},{y} L{x},{y-r} A{r},{r} 0 {1 if a>180 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>' + thin(x, y, x1, y1, INK, 4)
def ray(x1, y1, x2, y2, col='#f2a516', w=5, head=True):
    b = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    if head:
        a = math.atan2(y2 - y1, x2 - x1); L = 12 + w * 1.6; W = 7 + w
        p = [(x2 + math.cos(a) * 4, y2 + math.sin(a) * 4), (x2 - L * math.cos(a) + W * math.sin(a) * .6, y2 - L * math.sin(a) - W * math.cos(a) * .6), (x2 - L * math.cos(a) - W * math.sin(a) * .6, y2 - L * math.sin(a) + W * math.cos(a) * .6)]
        b += f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'
    return b
def bulb(x, y, s=1, lit=True):
    b = circ(0, 0, 36, '#ffe27a' if lit else '#dfe6ea') + rect(-18, 32, 36, 30, STEEL, 4) + path('M-12,10 L-6,-6 L0,10 L6,-6 L12,10', 'none')
    return g(b, x, y, s)
def battery(x, y, s=1):
    return g(rect(-30, -50, 60, 100, GREEN, 6) + rect(-12, -64, 24, 16, STEEL, 3) + T(0, 10, '+', 't'), x, y, s)
def moon(x, y, r=30, f='#cfd3d9'): return circ(x, y, r, f) + circ(x - r * .3, y - r * .2, r * .18, '#b7bcc4') + circ(x + r * .35, y + r * .3, r * .12, '#b7bcc4')
def earth(x, y, r=40): return circ(x, y, r, '#4aa3df') + f'<path d="M{x-r*.5},{y-r*.2} q{r*.3},-{r*.5} {r*.6},-{r*.1} q{r*.2},{r*.4} -{r*.2},{r*.6} q-{r*.4},-{r*.1} -{r*.4},-{r*.5}z" fill="#7ab648" stroke="{INK}" stroke-width="2"/>' + f'<path d="M{x+r*.2},{y+r*.35} q{r*.3},-{r*.1} {r*.4},{r*.1} q-{r*.2},{r*.3} -{r*.4},-{r*.1}z" fill="#7ab648" stroke="{INK}" stroke-width="2"/>'
def eye_side(x, y, s=1):
    """eye facing left: cornea left, lens, retina at right"""
    b = f'<path class="o" d="M-110,0 C-110,-120 100,-130 130,-10 C140,100 -30,140 -110,0Z" fill="#fff"/>'
    b += path('M-110,0 C-95,-35 -95,35 -110,0', '#bfe3f5')  # tiny cornea bulge
    b += f'<path d="M120,-70 C150,-10 130,70 60,105" fill="none" stroke="#e8593b" stroke-width="10" stroke-linecap="round"/>'
    b += el(-45, 0, 16, 42, '#cfe9f7')
    return g(b, x, y, s)

def arrowbox(x, y, w, h, label, f='#fff'):
    return rect(x, y, w, h, f, 10) + T(x + w / 2, y + h / 2 + 8, label, 's')

# ============ LASERS L4 ============
# term.0 torch beam across a dark room
put(L4, 'term.0', beam(150, 330, 800, 330, 18, 110, '#ffe27a', .55) + torch(110, 330, 0, 1.0) + rect(-10, 470, 820, 130, '#2c3359', 0) + T(400, 120, 'a beam across a dark room', 's') + T(400, 560, 'the beam shows where it goes', 's'), NIGHT)
# term.1 ripples from a pebble
b = ''.join(f'<ellipse cx="400" cy="340" rx="{r}" ry="{r*.4}" fill="none" stroke="{INK}" stroke-width="{max(3, 7-r//50)}" opacity="{1-r/380:.2f}"/>' for r in (40, 90, 150, 220, 300))
b += circ(400, 120, 22, '#8f8f98') + ray(400, 150, 400, 300, INK, 4) + T(400, 85, 'pebble', 's') + T(400, 560, 'rings of ripples move outwards', 's')
put(L4, 'term.1', rect(40, 200, 720, 300, '#bfe3f5', 40) + b)
# term.2 / term.3 crest and trough
def wavepic(label, mark):
    pts = sine(80, 330, 640, 70, 320, -math.pi / 2, 3)
    b = f'<polygon points="80,330 ' + ' '.join(f'{x},{y}' for x, y in pts) + ' 720,330" fill="none"/>'
    b += thin(60, 330, 740, 330, GREY, 3) + wl(pts, BLUE, 8)
    if mark == 'crest': x, y = 400, 260; b += circ(x, y, 12, RED) + ray(x, 170, x, y - 18, RED, 5) + T(x, 150, 'crest', 't')
    else: x, y = 240, 400; b += circ(x, y, 12, RED) + ray(x, 490, x, y + 18, RED, 5) + T(x, 535, 'trough', 't')
    return b + T(400, 90 if mark == 'trough' else 560, label, 's')
put(L4, 'term.2', wavepic('the highest line of a ripple is its crest', 'crest'))
put(L4, 'term.3', wavepic('the dip between two ripples is a trough', 'trough'))
# term.4 700 nm
pts = sine(100, 300, 600, 60, 300, -math.pi / 2, 3)
put(L4, 'term.4', thin(80, 300, 720, 300, GREY, 3) + wl(pts, RED, 8) + thin(100, 215, 400, 215, INK, 4) + thin(100, 200, 100, 230) + thin(400, 200, 400, 230) + T(250, 195, 'one wave = 700 nm', 't') + T(400, 440, 'red light: wavelength about 700 nanometres', 's') + T(400, 480, '1 nanometre = a billionth of a metre', 's'))
# term.5 100 waves across a hair
b = f'<rect x="40" y="215" width="720" height="150" rx="75" fill="#6b3f22" stroke="{INK}" stroke-width="4"/>' + wl(sine(70, 290, 660, 40, 22, 0, 1), '#ff9a8a', 3)
b += thin(70, 405, 730, 405, INK, 4) + thin(70, 392, 70, 418) + thin(730, 392, 730, 418)
put(L4, 'term.5', b + T(400, 130, 'a human hair, side on', 's') + T(400, 455, 'about 100 red waves would fit across it', 't') + T(400, 510, '(waves drawn much bigger than life)', 's'))
# term.6 sun, torch and a glass spread white light
def glass(x, y):
    return path(f'M{x-50},{y-70} L{x+50},{y-70} L{x+40},{y+70} L{x-40},{y+70}Z', '#d9f0fb') + path(f'M{x-45},{y-20} L{x+45},{y-20} L{x+40},{y+70} L{x-40},{y+70}Z', '#9fd6f3')
b = sun(110, 150, 36) + torch(110, 350, 0, .7)
cols = ['#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#8a5bd0']
b += ray(170, 150, 380, 270, '#f6e8b0', 7, False) + ray(170, 350, 380, 320, '#f6e8b0', 7, False)
b += glass(430, 300)
for i, c in enumerate(cols): b += ray(480, 290 + i * 4, 740, 220 + i * 40, c, 12, False)
put(L4, 'term.6', b + T(110, 230, 'Sun', 's') + T(110, 430, 'torch', 's') + T(430, 410, 'glass of water', 's') + T(400, 560, 'white light spreads into a rainbow band', 's'))
# term.7 red wrapper
b = torch(120, 300, 0, .9) + beam(180, 300, 380, 300, 28, 60, '#fffbe0', 1) + f'<rect x="380" y="220" width="30" height="160" fill="#e8593b" opacity=".8" stroke="{INK}" stroke-width="4"/>'
b += beam(410, 300, 700, 300, 22, 22, '#ff8a7a', .9) + ray(200, 255, 380, 240, '#4aa3df', 5) + ray(200, 345, 380, 360, '#7ab648', 5)
put(L4, 'term.7', b + T(395, 190, 'red wrapper', 's') + T(300, 150, 'green and blue are stopped', 's') + T(590, 400, 'red gets through', 's') + T(400, 520, 'a red filter lets red light through', 't'))
# term.8 black cloth absorbs
b = sun(130, 120, 34) + rect(250, 380, 300, 40, '#222', 6) + ''.join(ray(250 + i * 50, 200, 280 + i * 50, 368, '#f2a516', 6) for i in range(0, 5))
for i in range(4):
    b += wl([(300 + i * 70 + 10 * math.sin(k / 3), 370 - k * 3) for k in range(0, 28)], RED, 4)
put(L4, 'term.8', b + T(400, 460, 'black cloth', 't') + T(400, 510, 'it absorbs most light, and gets warm', 's') + T(650, 330, 'heat', 's'))
# term.9 mirror and white page both reflect
b = torch(90, 200, 25, .7) + torch(90, 440, -25, .7)
b += rect(380, 120, 14, 170, '#bfe3f5', 3) + ray(160, 235, 380, 230, '#f2a516', 5, False) + ray(386, 230, 640, 120, '#f2a516', 5)
b += rect(380, 370, 14, 170, '#fff', 3) + ray(160, 405, 380, 430, '#f2a516', 5, False)
for dy in (-90, -40, 20, 70): b += ray(394, 430, 600, 430 + dy, '#f2a516', 3)
put(L4, 'term.9', b + T(560, 100, 'mirror', 's') + T(580, 580, 'white page', 's') + T(400, 330, 'both reflect light', 't'))
# term.10 soap bubble
b = circ(400, 290, 150, 'none')
for i, c in enumerate(['#f4a6b8', '#bfe3f5', '#f6e08a', '#b9e3a5', '#cdb4f0', '#f4a6b8']):
    b += f'<path d="M{270+i*5},{210+i*40} Q400,{150+i*55} {530-i*5},{210+i*40}" fill="none" stroke="{c}" stroke-width="22" opacity=".85"/>'
b = circ(400, 290, 160, '#e9f6fb') + b + f'<circle cx="400" cy="290" r="160" fill="none" stroke="{INK}" stroke-width="5"/>' + el(330, 220, 28, 14, '#fff', -35)
put(L4, 'term.10', b + T(400, 90, 'the moving colours of a soap bubble', 's') + T(400, 530, 'come from interference', 't'))
# term.12 laser coherent vs torch
b = T(400, 80, 'torch', 't') + T(400, 330, 'laser', 't')
import random
rnd = random.Random(7)
for i in range(7):
    amp = rnd.randint(10, 22); w = rnd.randint(26, 50); ph = rnd.random() * 6
    b += wl(sine(120, 110 + i * 22, 560, amp * .6, w, ph, 3), ['#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8a5bd0', '#f28c28', '#f4a6b8'][i], 3)
for i in range(4): b += wl(sine(120, 375 + i * 40, 560, 16, 56, 0, 3), RED, 5)
put(L4, 'term.12', b + T(400, 560, 'laser waves all line up: coherent', 's') + T(400, 285, 'mixed colours, out of step', 's'))
# term.14 battery -> torch
put(L4, 'term.14', battery(150, 300, 1.3) + ray(230, 300, 320, 300, INK, 6) + torch(430, 300, 0, 1.1) + beam(500, 300, 720, 300, 20, 90, '#ffe27a', .6) + T(150, 420, 'battery', 's') + T(150, 460, 'holds energy', 's') + T(440, 400, 'torch', 's') + T(400, 540, 'the torch turns the energy into light', 's'))
# term.13 drop of water atoms
b = path('M200,130 C260,230 300,280 300,350 A100,100 0 0 1 100,350 C100,280 140,230 200,130Z', '#7cc4ee')
b += circ(600, 300, 150, '#eaf6fc')
for cx, cy in ((570, 250), (670, 330), (540, 370), (650, 230)):
    b += circ(cx, cy, 24, RED) + circ(cx - 30, cy + 22, 14, '#fff') + circ(cx + 30, cy + 22, 14, '#fff')
b += ray(300, 330, 520, 300, INK, 4)
put(L4, 'term.13', b + T(200, 490, 'one drop', 's') + T(600, 500, 'huge numbers of atoms,', 's') + T(600, 530, 'joined in small groups', 's'))
# term.42 water molecule
b = circ(400, 280, 80, RED) + circ(300, 400, 50, '#fff') + circ(500, 400, 50, '#fff')
b += T(400, 296, 'O', 't') + T(300, 415, 'H', 't') + T(500, 415, 'H', 't')
put(L4, 'term.42', b + T(400, 120, 'a molecule of water', 't') + T(400, 540, 'one oxygen atom + two hydrogen atoms', 's'))
# term.41 / term.43 Moon orbit and gravity
def orbit(grav):
    b = f'<ellipse cx="400" cy="300" rx="260" ry="200" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="10 8"/>' + earth(400, 300, 60) + moon(660, 300, 28)
    if grav: b += ray(630, 300, 480, 300, RED, 7) + T(550, 275, 'gravity pulls', 's') + T(400, 560, 'gravity holds the Moon in its orbit', 's')
    else: b += ray(660, 262, 660, 170, INK, 5) + T(400, 560, 'the Moon is in orbit round the Earth', 's') + T(400, 380, 'Earth', 's')
    return b
put(L4, 'term.41', orbit(False)); put(L4, 'term.43', orbit(True))
# atom + ladder helpers
def atom(x, y, s=1, up=False):
    b = circ(0, 0, 22, RED) + f'<ellipse cx="0" cy="0" rx="58" ry="58" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>'
    ex, ey = (40, -42) if up else (-58, 0)
    return g(b + circ(ex, ey, 9, YEL), x, y, s)
def ladder(x, y, up_dot, s=1):
    b = thin(0, 0, 0, 120, INK, 4) + thin(110, 0, 110, 120, INK, 4) + thin(0, 20, 110, 20, INK, 5) + thin(0, 100, 110, 100, INK, 5)
    b += circ(55, 6 if up_dot else 86, 10, YEL)
    return g(b, x, y, s)
def wiggle(x, y, n, amp=10, L=120, col=RED, w=5): return wl(sine(x, y, L, amp, L / n, 0, 3), col, w)
# term.15 neon sign
b = rect(70, 150, 330, 150, '#2a2f55', 20) + path('M110,225 C150,170 190,280 230,225 S310,170 360,225', 'none', 18, '#ffb36b') + path('M110,225 C150,170 190,280 230,225 S310,170 360,225', 'none', 9, '#ff7a3b')
b += ray(280, 310, 460, 360, INK, 4) + circ(580, 410, 120, '#fffaf0') + atom(580, 410, .9, True) + ray(500, 350, 540, 380, YEL, 6)
b += wiggle(650, 330, 3, 8, 60, '#ff7a3b', 6)
put(L4, 'term.15', b + T(235, 340, 'neon sign', 's') + T(580, 560, 'atom lifted, then glows', 's') + T(400, 100, 'electricity lifts the atom; it gives out an orange-red glow', 's'))
# term.16 one wave in, two out in step
b = atom(400, 300, 1.2) + wl(sine(60, 300, 240, 22, 60, 0, 3), RED, 5) + ray(310, 300, 335, 300, RED, 4)
b += wl(sine(480, 270, 260, 20, 60, 0, 3), RED, 5) + wl(sine(480, 335, 260, 20, 60, 0, 3), RED, 5)
put(L4, 'term.16', b + T(190, 400, 'one wave arrives', 's') + T(620, 400, 'two leave, in step', 's') + T(400, 520, 'crest meets crest: the waves match', 's'))
# term.17 ruby rod in flash lamp
b = f'<path d="M180,300 q20,-80 40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0" fill="none" stroke="{INK}" stroke-width="16"/><path d="M180,300 q20,-80 40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0" fill="none" stroke="#fff3a0" stroke-width="8"/>'
b = ''.join(f'<ellipse cx="{200+i*55}" cy="300" rx="22" ry="80" fill="none" stroke="{INK}" stroke-width="14"/><ellipse cx="{200+i*55}" cy="300" rx="22" ry="80" fill="none" stroke="#fff3a0" stroke-width="6"/>' for i in range(7))
b += rect(160, 275, 480, 50, '#e8593b', 22) + thin(190, 290, 610, 290, '#ff9a8a', 6)
b += ray(400, 70, 400, 195, YEL, 8) + ray(250, 90, 280, 205, YEL, 5) + ray(550, 90, 520, 205, YEL, 5) + ray(640, 300, 740, 300, RED, 7)
put(L4, 'term.17', b + T(400, 440, 'ruby rod inside a coiled flash lamp', 't') + T(400, 490, 'a bright flash pumped the first laser', 's'))
# term.18 loudspeaker
b = rect(450, 190, 90, 220, '#5b6275', 10) + circ(495, 260, 36, '#8f94a6') + circ(495, 350, 22, '#8f94a6') + path('M110,300 h40', 'none')
b += ''.join(f'<path d="M{540+i*60},{300-30-i*18} Q{570+i*60},300 {540+i*60},{330+i*18}" fill="none" stroke="{INK}" stroke-width="5"/>' for i in range(1, 4))
b += ''.join(f'<path d="M{200+i*16},{285-i*3} Q{210+i*16},300 {200+i*16},{315+i*3}" fill="none" stroke="{INK}" stroke-width="3"/>' for i in range(1, 4))
b += circ(120, 300, 22, '#8f8f98') + path('M105,300 h30', 'none')
put(L4, 'term.18', b + T(160, 380, 'small sound', 's') + T(640, 460, 'louder sound', 's') + T(495, 140, 'loudspeaker', 's') + T(400, 540, 'it amplifies: same pattern, more strength', 's'))
# term.19 shop scanner
bars = ''.join(f'<rect x="{300+i*14}" y="430" width="{w}" height="80" fill="{INK}"/>' for i, w in zip(range(0, 14, 1), (6, 3, 8, 4, 3, 7, 4, 6, 3, 8, 4, 5, 3, 7)))
b = rect(230, 120, 340, 120, '#5b6275', 18) + rect(380, 232, 40, 14, '#9fd6f3', 2) + ray(400, 246, 400, 440, '#ff3b2b', 5, False) + rect(280, 420, 240, 100, '#fff', 6) + bars.replace('x="300', 'x="300')
put(L4, 'term.19', b + circ(400, 442, 7, '#ff3b2b') + T(400, 100, 'shop scanner', 's') + T(400, 570, 'a tiny laser sits inside', 's'), CREAM)
# term.20 magnifying glass and eye lens
b = circ(230, 270, 100, '#d9f0fb') + f'<line x1="300" y1="345" x2="390" y2="440" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><line x1="300" y1="345" x2="390" y2="440" stroke="{BROWN}" stroke-width="12" stroke-linecap="round"/>' + f'<circle cx="230" cy="270" r="100" fill="none" stroke="{INK}" stroke-width="10"/>' + el(195, 235, 30, 14, '#fff', -35)
b += el(610, 270, 40, 100, '#cfe9f7') + T(610, 400, 'lens of the eye', 's') + T(260, 480, 'magnifying glass', 's')

put(L4, 'term.20', b + T(400, 90, 'both are lenses', 't') + T(400, 560, 'a lens bends light', 's'))
# eye drawing helper (facing left; light enters at left)
def eye_scene(label_cornea=False, retina=True, cataract=False):
    b = f'<path class="o" d="M230,300 C240,150 380,120 520,150 C660,190 700,400 560,470 C420,520 240,450 230,300Z" fill="#fff"/>'
    b += f'<path d="M560,160 C690,220 680,420 540,475" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>'
    b += path('M222,300 C225,240 260,215 262,300 C260,385 225,360 222,300Z', '#bfe3f5')
    b += el(330, 300, 22, 66, '#e9d27a' if cataract else '#cfe9f7')
    return b
# term.21 lens makes small picture on retina
b = eye_scene() + f'<g transform="translate(100 220)"><polygon points="0,0 30,0 15,-14" fill="{GREEN}" stroke="{INK}" stroke-width="3"/><line x1="15" y1="0" x2="15" y2="80" stroke="{INK}" stroke-width="3"/></g>'
b = eye_scene() + thin(110, 230, 110, 150, GREEN, 10) + circ(110, 142, 12, GREEN)
b += ray(122, 150, 330, 270, '#f2a516', 3, False) + ray(330, 270, 590, 340, '#f2a516', 3, False) + ray(122, 230, 330, 330, '#f2a516', 3, False) + ray(330, 330, 590, 310, '#f2a516', 3, False)
b += thin(600, 308, 600, 340, GREEN, 8) + circ(600, 346, 6, GREEN)
put(L4, 'term.21', b + T(110, 270, 'a tree', 's') + T(400, 560, 'the lens makes a small picture on the retina', 's') + T(640, 130, 'retina', 's') + T(330, 130, 'lens', 's') + T(400, 80, 'upside down, and small', 's'))
# term.22 cornea before lens
b = eye_scene() + ray(80, 300, 205, 300, '#f2a516', 6) + ray(80, 250, 205, 285, '#f2a516', 5)
b += ray(80, 350, 205, 315, '#f2a516', 5)
put(L4, 'term.22', b + T(150, 440, 'cornea', 's') + thin(160, 410, 228, 335, INK, 3) + T(330, 140, 'lens', 's') + T(400, 560, 'light passes the cornea, then the lens', 's') + T(400, 80, 'inside the eye', 't'))
# term.23 cataract
b = el(220, 300, 55, 120, '#e9d27a') + T(220, 470, 'cloudy lens', 's') + ray(310, 300, 490, 300, INK, 5) + el(580, 300, 55, 120, '#cfe9f7') + T(580, 470, 'clear new lens', 's')
b += ''.join(circ(200 + dx, 280 + dy, 6, '#fff') for dx, dy in ((0, 0), (22, 30), (-18, 40), (10, -40)))
put(L4, 'term.23', b + T(400, 110, 'cataract: the lens turns cloudy', 's') + T(400, 540, 'the surgeon replaces it with a clear one', 's'))
# term.24 echo in a hall
b = rect(60, 140, 680, 340, '#efe3c8', 6) + rect(60, 440, 680, 40, '#c9b17a', 0)
b += path('M150,360 l40,-20 v60 l-40,-20z', '#e8593b') + ''.join(f'<path d="M{210+i*45},{300-i*14} q22,{40+i*14} 0,{80+i*28}" fill="none" stroke="{INK}" stroke-width="4"/>' for i in range(4))
b += ''.join(f'<path d="M{620-i*45},{300-i*14} q-22,{40+i*14} 0,{80+i*28}" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="6 6"/>' for i in range(3))
put(L4, 'term.24', b + T(150, 420, 'HEY!', 't') + T(400, 120, 'big empty hall', 's') + T(400, 550, 'the sound hits the far wall and comes back: an echo', 's'))
# term.25 lidar over forest
b = f'<path d="M0,500 Q200,470 400,490 T800,480 V600 H0Z" fill="#c9b17a" stroke="{INK}" stroke-width="4"/>'
for x in (230, 330, 470, 560): b += ray(400, 150, x, 487, '#ff3b2b', 3, False)
for x in (130, 410, 690): b += ray(400, 150, x, 395, '#ff3b2b', 3, False)
for x in range(60, 760, 70):
    b += rect(x - 5, 440, 10, 55, BROWN, 2) + circ(x, 420, 34, '#5fae4a')
b += g(path('M-50,0 Q0,-30 50,0 Q0,24 -50,0Z', '#c9ced8') + path('M-50,0 L-70,-26 L-52,-10Z', GREY) + thin(-10, -20, 10, -20, INK, 4), 400, 120, 1.4)
put(L4, 'term.25', b + T(400, 50, 'lidar: laser pulses from the air', 's') + T(400, 585, 'some pulses reach the ground between trees', 's'), '#d9f0fb')
# barcode helpers
BW = (6, 3, 9, 4, 3, 8, 4, 6, 3, 9, 4, 5, 3, 8, 3, 6, 4, 9, 3, 5, 4, 7)
def barcode(x, y, h, sx=1):
    b, cx = '', x
    for i, w in enumerate(BW):
        w *= sx; 
        if i % 2 == 0: b += f'<rect x="{cx}" y="{y}" width="{w}" height="{h}" fill="{INK}"/>'
        cx += w + 2 * sx
    return b, cx
# term.26 biscuit packet back
bc, ex = barcode(0, 0, 100, 1.3)
b = rect(150, 110, 500, 380, '#f4b942', 10) + rect(150, 110, 500, 60, '#e8743b', 10) + T(400, 150, 'BISCUITS', 't') + rect(260, 290, ex + 60, 160, '#fff', 4) + sc(bc, 290, 310)
put(L4, 'term.26', b + T(400, 90, 'back of a biscuit packet', 's') + T(400, 540, 'a row of bars: a barcode', 't'))
# term.27 red spot sweeps barcode
bc, ex = barcode(0, 0, 200, 3.3)
b = rect(60, 120, 680, 340, '#fff', 10) + sc(bc, 90, 170) + f'<rect x="420" y="165" width="8" height="210" fill="#ff3b2b" opacity=".85"/>' + circ(424, 270, 14, '#ff3b2b')
b += ray(300, 520, 410, 520, INK, 4) + ray(550, 520, 440, 520, INK, 4)
put(L4, 'term.27', b + T(400, 90, 'the red spot sweeps across the bars', 's') + T(400, 570, 'to and fro, very fast', 's'))
# term.28 sensor turns flicker into number
pts = [(100, 400), (100, 300), (160, 300), (160, 400), (220, 400), (220, 300), (320, 300), (320, 400), (360, 400), (360, 300), (420, 300), (420, 400)]
b = wl(pts, '#ff3b2b', 6) + thin(80, 410, 460, 410, GREY, 3) + T(270, 450, 'flicker of light', 's')
b += rect(490, 270, 90, 110, '#5b6275', 12) + circ(535, 325, 22, '#9fd6f3') + T(535, 405, 'sensor', 's') + ray(580, 325, 620, 325, INK, 4)
b += rect(630, 270, 130, 110, '#1f2440', 10) + f'<text x="695" y="345" text-anchor="middle" style="font:700 34px monospace;fill:#7ae27a">0 1 1</text>'
put(L4, 'term.28', b + T(695, 405, 'a number', 's') + T(400, 120, 'light flicker becomes numbers', 't'))
# term.29 music disc read by laser
b = circ(400, 330, 190, '#c9ced8') + circ(400, 330, 150, '#e8d8f4') + circ(400, 330, 40, CREAM) + circ(400, 330, 14, '#c9ced8')
for r in (70, 95, 120, 145): b += f'<circle cx="400" cy="330" r="{r}" fill="none" stroke="#b79fd0" stroke-width="2"/>'
b += rect(515, 120, 110, 60, '#5b6275', 8) + ray(570, 180, 520, 290, '#ff3b2b', 4, False) + circ(520, 292, 8, '#ff3b2b')
put(L4, 'term.29', b + T(640, 120, 'laser', 's', 'start') + T(400, 560, 'a laser reads the disc: nothing touches it', 's') + T(400, 90, 'music disc', 't'))
# term.30 pits
b = rect(60, 260, 680, 100, '#c9ced8', 4)
for i in range(7): b += rect(90 + i * 95, 290, 40 + (i % 3) * 20, 40, '#5b6275', 8)
b += thin(90, 400, 130, 400, INK, 4) + thin(90, 388, 90, 412) + thin(130, 388, 130, 412)
put(L4, 'term.30', b + T(110, 445, '0.0005 mm', 't') + T(400, 150, 'pits in a compact disc, enlarged', 's') + T(400, 540, 'each pit is about half a thousandth of a millimetre wide', 's') + T(740, 250, '', 's'))
# term.31 TV remote infrared
b = rect(80, 240, 80, 200, '#2c3359', 14) + circ(120, 280, 14, RED) + ''.join(circ(100 + (i % 2) * 40, 330 + (i // 2) * 35, 9, '#8f94a6') for i in range(6))
for i, dy in enumerate((-45, 0, 45)): b += ray(170, 250, 440, 250 + dy * 1.5, '#c0357a', 3, False) if False else ''
b += ''.join(f'<path d="M{185+i*45},{250-20-i*8} Q{205+i*45},250 {185+i*45},{270+i*8}" fill="none" stroke="#b02c7a" stroke-width="4" stroke-dasharray="6 6"/>' for i in range(1, 5))
b += rect(540, 170, 200, 150, '#5b6275', 12) + rect(556, 186, 168, 118, '#2e3b66', 6) + rect(610, 320, 60, 16, '#5b6275', 3)
put(L4, 'term.31', b + T(380, 140, 'infrared: we cannot see it', 's') + T(640, 380, 'TV', 's') + T(400, 520, 'a remote sends pulses of infrared light', 's'))
# term.33 one watt bulb one joule per second
b = bulb(240, 260, 2.0) + ''.join(thin(240 + math.cos(a) * 110, 280 + math.sin(a) * 110, 240 + math.cos(a) * 140, 280 + math.sin(a) * 140, '#f2a516', 5) for a in [k * math.pi / 4 + .3 for k in range(8)])
b += T(240, 490, '1 watt', 't') + clock(560, 260, 80, .15 + .85 * 0) + T(560, 390, '1 second', 't') + T(400, 120, 'a one-watt bulb gives out', 's') + T(400, 520, '1 joule of energy every second', 't')
put(L4, 'term.33', b)
# term.34 camera flash pulse
b = rect(80, 230, 230, 150, '#5b6275', 18) + circ(195, 310, 52, '#8f94a6') + circ(195, 310, 30, '#2c3359') + rect(110, 205, 60, 28, YEL, 4)
b += ''.join(ray(150 + dx, 205, 150 + dx + dx * .6, 140 - abs(dx) * .2, '#f2a516', 5, False) for dx in (-40, 0, 40))
b += thin(380, 420, 740, 420, GREY, 3) + wl([(400, 420), (500, 420), (520, 250), (540, 420), (730, 420)], '#f2a516', 7) + T(560, 470, 'time', 's') + T(520, 215, 'one short pulse', 's')
put(L4, 'term.34', b + T(400, 90, 'a camera flash is a pulse of light', 't') + T(195, 430, 'camera', 's'))
# term.35 natural masers in gas clouds
b = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#c8a0e0" opacity=".75"/>' for x, y, rx, ry in ((230, 230, 140, 80), (300, 270, 150, 85), (180, 290, 110, 70), (320, 210, 100, 60)))
b += stars(30, 3)
b += ''.join(circ(x, y, 7, '#ffe27a') for x, y in ((230, 240), (290, 270), (200, 300), (330, 225))) + wl(sine(340, 250, 200, 9, 36, 0, 3), '#ffe27a', 4)
b += g(path('M-30,40 Q0,-40 30,40Z', STEEL) + thin(0, 40, 0, 80, STEEL, 6) + thin(-30, 80, 30, 80, STEEL, 6), 640, 400, 1.4)
put(L4, 'term.35', b + T(240, 130, 'gas cloud in space', 's') + T(640, 540, 'radio dish', 's') + T(400, 580, 'natural masers shine in clouds of gas', 's'), NIGHT)
# term.36 microwave oven and phone
b = rect(60, 200, 320, 210, '#d4d8e0', 12) + rect(80, 220, 210, 170, '#2c3359', 6) + rect(305, 220, 55, 170, '#9aa0b0', 6) + circ(332, 260, 12, RED)
b += ''.join(wl(sine(100, 270 + i * 50, 170, 10, 40, 0, 3), '#ff9a3b', 4) for i in range(3))
b += rect(520, 190, 100, 200, '#2c3359', 18) + rect(532, 215, 76, 140, '#7ec4ee', 4) + circ(570, 372, 7, '#8f94a6')
b += ''.join(f'<path d="M{640+i*28},{230-i*12} Q{660+i*28},290 {640+i*28},{350+i*12}" fill="none" stroke="#ff9a3b" stroke-width="5"/>' for i in range(3))
put(L4, 'term.36', b + T(220, 450, 'microwave oven', 's') + T(570, 450, 'mobile phone', 's') + T(400, 530, 'both use microwaves', 't') + T(400, 90, 'waves between radio and infrared', 's'))
# term.37 / expl.19 fusion pellet
def chamber(cx, cy, R, n=16, pellet=14):
    b = circ(cx, cy, R, '#e4e8f0')
    for k in range(n):
        a = k * 2 * math.pi / n; x1, y1 = cx + math.cos(a) * (R - 6), cy + math.sin(a) * (R - 6)
        b += ray(cx + math.cos(a) * (R - 10), cy + math.sin(a) * (R - 10), cx + math.cos(a) * (pellet + 14), cy + math.sin(a) * (pellet + 14), '#ff3b2b', 3, False)
    return b + circ(cx, cy, pellet, '#ffe27a')
put(L4, 'term.37', chamber(400, 310, 220, 20, 14) + T(400, 50, 'lasers squeeze a tiny pellet from every side', 's') + T(400, 585, 'scientists try to start fusion in the pellet', 's'))
# term.38 sensor counting photons
b = ''.join(rect(180 + i * 60, 170 + j * 60, 56, 56, '#e9eef7', 4) for i in range(7) for j in range(5))
import random as _r; rr = _r.Random(3)
for i in range(7):
    for j in range(5):
        for _ in range(rr.randint(0, 3)): b += circ(180 + i * 60 + rr.randint(10, 46), 170 + j * 60 + rr.randint(10, 46), 5, '#f2a516')
put(L4, 'term.38', b + T(400, 90, 'a camera sensor counts photons', 't') + T(400, 540, 'one by one: tiny dots of light in each square', 's'))
# term.39 hologram sticker on card
b = rect(100, 150, 600, 340, '#2f6fb0', 24) + rect(100, 215, 600, 60, '#1f2440', 0) + rect(150, 380, 250, 40, '#dfe6ee', 6)
for i, c in enumerate(['#f4a6b8', '#bfe3f5', '#f6e08a', '#b9e3a5', '#cdb4f0']):
    b += f'<path d="M{540-i*0},{330+i*0}" />'
b += '<clipPath id="hc"><rect x="530" y="290" width="130" height="100" rx="14"/></clipPath><g clip-path="url(#hc)"><rect x="530" y="290" width="130" height="100" fill="#e7dcff"/>' + ''.join(f'<path d="M{510+i*30},390 l60,-100" stroke="{c}" stroke-width="16"/>' for i, c in enumerate(['#f4a6b8', '#bfe3f5', '#f6e08a', '#b9e3a5', '#cdb4f0', '#f4a6b8', '#bfe3f5'])) + '</g>' + f'<rect x="530" y="290" width="130" height="100" rx="14" fill="none" stroke="{INK}" stroke-width="4"/>'
put(L4, 'term.39', b + T(400, 90, 'the shiny sticker on a bank card', 's') + T(400, 540, 'a simple hologram', 't'))
# ---- lasers expl ----
# expl.0 torch at three distances
b = f'<polygon points="140,300 590,205 590,395" fill="#ffe27a" opacity=".45"/>' + torch(100, 300, 0, .8)
for x, hh, op in ((250, 32, 1), (420, 64, .6), (590, 96, .35)):
    b += f'<rect x="{x}" y="{300-hh}" width="14" height="{hh*2}" fill="#f6c744" opacity="{op}" stroke="{INK}" stroke-width="3"/>'
    b += T(x + 7, 470, f'{int(hh/32)}x wide', 's') + T(x + 7, 500, ['bright', 'fainter', 'faintest'][int(hh/32) - 1], 's')
put(L4, 'expl.0', b + T(400, 80, 'twice as far: patch twice as wide, and fainter', 's') + T(400, 560, 'the same light is spread over a bigger patch', 's'))
# expl.2 red wrapper in detail
b = torch(110, 300, 0, .8) + beam(170, 300, 380, 300, 28, 90, '#fffbe0', 1) + f'<rect x="380" y="200" width="34" height="200" fill="#e8593b" opacity=".85" stroke="{INK}" stroke-width="4"/>'
b += ray(180, 250, 392, 262, GREEN, 5, False) + ray(180, 350, 392, 338, BLUE, 5, False) + dot(392, 262, 7, GREEN) + dot(392, 338, 7, BLUE)
b += ray(180, 300, 380, 300, RED, 4, False) + ray(414, 300, 700, 300, RED, 3)
put(L4, 'expl.2', b + T(397, 170, 'red wrapper', 's') + T(300, 440, 'green and blue stop inside, and warm it', 's') + T(580, 350, 'thin red beam', 's') + T(400, 80, 'white light in, red light out', 't') + T(400, 540, 'a filter does not paint light red: it removes the rest', 's'))
# expl.5 atom beside ladder, dot falls
b = atom(200, 300, 1.2) + ladder(430, 190, False, 1.2) + thin(430, 160, 430, 160) + dot(0, 0, 0)
b += T(560, 215, 'higher rung', 's', 'start') + T(560, 335, 'lower rung', 's', 'start')
b += f'<path d="M485,225 C470,255 470,275 485,305" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>' + circ(497, 226, 11, '#fff') if False else ''
b = atom(180, 300, 1.2) + ladder(400, 200, True, 1.4) + path('M474,230 C500,270 500,290 474,330', 'none', 3, INK) + ray(470, 326, 476, 335, INK, 3) + wiggle(560, 330, 3, 12, 130, RED, 6) + ray(690, 330, 725, 330, RED, 4)
b += T(570, 280, 'the dot falls,', 's', 'start') + T(570, 308, 'light leaves', 's', 'start')
put(L4, 'expl.5', b + T(180, 420, 'an atom', 's') + T(477, 400, 'two energy rungs', 's') + T(400, 540, 'falling to a lower rung gives out light', 't') + T(400, 80, 'what happens to the atom', 't'))
# expl.6 one wave in, two out, dot on lower rung
b = wl(sine(40, 300, 210, 24, 70, 0, 3), RED, 6) + atom(400, 250, 1.0) + ladder(335, 330, False, 1.0)
b += wl(sine(520, 215, 240, 22, 60, 0, 3), RED, 6) + wl(sine(520, 285, 240, 22, 60, 0, 3), RED, 6)
b += T(145, 380, 'one wave in', 's') + T(640, 380, 'two identical waves out', 's') + T(400, 490, 'dot is now on the lower rung', 's')
put(L4, 'expl.6', b + T(400, 70, 'one wave passes an excited atom', 't') + T(400, 545, 'crest above crest: the two are in step', 's'))
# expl.7 population inversion
def ladder_row(y, tops, amps, label, note):
    b = ''
    for i in range(5):
        x = 70 + i * 135
        b += ladder(x, y, tops[i], .8)
    xs = [(60, 'in')]
    return b
rowA = (False, False, False, True, False); rowB = (True, True, False, True, True)
b = ''
for y, tops, amps in ((120, rowA, (24, 20, 16, 12, 8)), (350, rowB, (8, 12, 16, 20, 24))):
    for i in range(5): b += ladder(75 + i * 140, y, tops[i], .75)
    b += wl([(30 + k * 6, y + 105 + (amps[0] + (amps[-1] - amps[0]) * k / 120) * math.sin(k / 3)) for k in range(0, 125)], RED, 5) + ray(780, y + 105, 790, y + 105, RED, 2, False) if False else ''
    b += wl([(30 + k * 6, y + 130 + (amps[0] + (amps[-1] - amps[0]) * k / 120) * math.sin(k / 2.2)) for k in range(0, 125)], RED, 5)
put(L4, 'expl.7', b + T(400, 80, 'most dots on the bottom rung: the wave shrinks', 's') + T(400, 320, 'most dots on the top rung: the wave grows', 's') + T(400, 560, 'a laser needs the second kind', 't'))
# expl.9 torch vs laser beam
b = torch(90, 170, 0, .6)
for i, c in enumerate(['#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8a5bd0']):
    for sgn in (-1, 1):
        pts = [(130 + k * 5, 170 + sgn * (k * (.2 + i * .07)) + 8 * math.sin(k / (2 + i * .4) + i)) for k in range(0, 120)]
        b += wl(pts, c, 3) if sgn == 1 or i % 2 == 0 else ''
b += T(400, 60, 'torch: a wide fan of mixed, out-of-step waves', 's')
b += rect(60, 400, 90, 50, '#5b6275', 8) + circ(155, 425, 8, RED)
for k in range(4): b += wl(sine(165, 405 + k * 14, 600, 8, 40, 0, 3), RED, 5)
b += T(400, 375, 'laser: a thin bundle of identical red waves, crests lined up', 's')
put(L4, 'expl.9', b)
# expl.11 laser to the Moon and back
b = earth(120, 380, 80) + moon(660, 200, 46) + rect(630, 220, 40, 26, '#cfe9f7', 3) if False else earth(120, 380, 80) + moon(660, 200, 46)
b += rect(180, 320, 30, 20, '#5b6275', 3) + dashed([(205, 325), (645, 215)], '#ff3b2b', 5) + dashed([(210, 345), (650, 235)], '#ff9a8a', 3)
b += rect(612, 206, 26, 20, '#c9ced8', 3)
b += rect(300, 400, 200, 120, '#fff', 14) + clock(345, 450, 30, .25) + T(445, 450, '2.5 s', 't') + T(420, 500, 'there and back', 's')
put(L4, 'expl.11', b + T(120, 490, 'laser on Earth', 's') + T(660, 140, 'mirror panel on the Moon', 's') + T(400, 60, 'a flash goes out and comes back', 't') + T(400, 570, 'the time tells the distance: about 3,84,000 km', 's'))
# expl.12 barcode with graph
bc, ex = barcode(0, 0, 140, 3.3)
b = rect(60, 90, 680, 200, '#fff', 8) + sc(bc, 90, 120) + f'<rect x="330" y="105" width="6" height="170" fill="#ff3b2b" opacity=".9"/>'
# graph: reflected light, high on white, low on black
xs, cx, pts = 90, 90, [(60, 480)]
level = 380
g_pts = [(60, 440)]
cx = 90
for i, w in enumerate(BW):
    w *= 3.3
    y = 360 if i % 2 else 470
    g_pts += [(cx, g_pts[-1][1]), (cx, y), (cx + w, y)]
    cx += w + (6.6)
g_pts = [(cx, y) for cx, y in g_pts]
b += thin(60, 500, 740, 500, GREY, 3) + wl([(x, y) for x, y in g_pts], '#ff3b2b', 5) + T(400, 560, 'high light = white gap, low light = black bar', 's') + T(400, 330, 'reflected light', 's')
b += T(400, 70, 'a red line crosses the bars', 't')
put(L4, 'expl.12', b)
# expl.15 same energy: long low vs narrow tall
b = thin(60, 380, 380, 380, INK, 4) + thin(60, 380, 60, 140, INK, 4) + T(40, 130, 'power', 's', 'start') + T(380, 410, 'time', 's', 'end')
b += f'<rect x="80" y="330" width="240" height="50" fill="#f6c744" stroke="{INK}" stroke-width="4"/>' + f'<rect x="190" y="150" width="10" height="230" fill="#f28c28" stroke="{INK}" stroke-width="4"/>' if False else ''
b = thin(60, 400, 400, 400, INK, 4) + thin(60, 400, 60, 120, INK, 4) + T(75, 125, 'power', 's', 'start') + T(400, 435, 'time', 's', 'end')
b += f'<rect x="90" y="350" width="240" height="50" fill="#f6c744" stroke="{INK}" stroke-width="4"/>'
b += f'<rect x="345" y="140" width="10" height="260" fill="#f28c28" stroke="{INK}" stroke-width="4" transform="translate(0 0)"/>'
b = thin(60, 400, 400, 400, INK, 4) + thin(60, 400, 60, 120, INK, 4) + T(75, 125, 'power', 's', 'start') + T(400, 435, 'time', 's', 'end')
b += f'<rect x="90" y="350" width="240" height="50" fill="#f6c744" stroke="{INK}" stroke-width="4"/>' + f'<rect x="345" y="140" width="48" height="260" fill="#f28c28" stroke="{INK}" stroke-width="4"/>' if False else ''
b = thin(60, 400, 400, 400, INK, 4) + thin(60, 400, 60, 120, INK, 4) + T(75, 125, 'power', 's', 'start') + T(400, 435, 'time', 's', 'end')
b += f'<rect x="90" y="360" width="240" height="40" fill="#f6c744" stroke="{INK}" stroke-width="4"/>' + f'<rect x="345" y="150" width="9" height="250" fill="#f28c28" stroke="{INK}" stroke-width="4"/>'
b += T(210, 340, 'long and low', 's') + T(270, 120, 'very narrow, very tall', 's') + T(200, 490, 'same energy', 't')
b += rect(470, 290, 270, 40, '#c9ced8', 4) + g(rect(-60, -40, 120, 50, '#5b6275', 8) + circ(0, 10, 8, RED), 590, 130, 1) + ray(590, 150, 590, 285, '#ff3b2b', 6, False)
b += path('M475,310 C520,310 540,300 560,310', 'none', 6, '#ff9a3b') if False else ''
b += f'<path d="M480,310 Q520,260 590,310 T700,310" fill="none" stroke="#ff3b2b" stroke-width="4" stroke-dasharray="6 5"/>' + T(605, 370, 'laser head cuts steel', 's')
put(L4, 'expl.15', b + T(400, 70, 'same energy, squeezed into a tiny moment', 't') + T(400, 560, 'a very strong pulse can cut a curve in steel', 's'))
# expl.16 laser cooling and tweezers
b = ''
for ang in (0, 60, 120, 180, 240, 300):
    a = math.radians(ang); x1, y1 = 220 + math.cos(a) * 170, 280 + math.sin(a) * 170
    b += ray(x1, y1, 220 + math.cos(a) * 36, 280 + math.sin(a) * 36, '#ff3b2b', 4)
b += circ(220, 280, 26, '#cfe9f7') + ''.join(dot(220 + dx, 280 + dy, 4, '#4aa3df') for dx, dy in ((-8, -6), (6, -10), (4, 8), (-10, 6), (12, 2)))
b += rect(480, 120, 36, 280, '#fff', 14) + circ(498, 400, 30, '#e8593b') + rect(491, 190, 14, 190, '#e8593b', 0) if False else ''
b += rect(480, 120, 36, 280, '#fff', 14) + rect(488, 340, 20, 56, '#7cc4ee', 6) + circ(498, 400, 24, '#7cc4ee') + T(498, 100, 'cold', 's') + T(498, 440, '', 's')
b += T(200, 480, 'six beams slow the atoms', 's') + T(200, 508, 'so they get very cold', 's') + T(498, 470, 'near the lowest mark', 's')
b += f'<ellipse cx="640" cy="300" rx="70" ry="26" fill="#9bd36b" stroke="{INK}" stroke-width="4"/>' + beam(540, 300, 640, 300, 6, 2, '#ff9a8a', .0)
b += f'<polygon points="590,120 690,120 650,290 630,290" fill="#ff3b2b" opacity=".35"/><polygon points="590,480 690,480 650,310 630,310" fill="#ff3b2b" opacity=".35"/>'
put(L4, 'expl.16', b + T(650, 530, 'one bacterium held', 's') + T(650, 556, 'in a bright beam', 's') + T(400, 60, 'light can cool atoms and hold a cell', 't'))
# expl.19 chamber and small Sun
put(L4, 'expl.19', sc(chamber(0, 0, 200, 24, 12), 280, 310, 1) + sc(sun(0, 0, 30), 640, 330, 1) + T(280, 560, 'pellet in a big chamber', 's') + T(640, 440, 'the Sun, for size', 's') + T(400, 55, 'many laser beams meet on one tiny pellet', 't'))
# expl.20 dots building bands
rr = _r.Random(11)
b = rect(60, 130, 680, 300, '#1d2347', 10)
for _ in range(1500):
    x = rr.uniform(70, 730)
    if rr.random() < (math.cos((x - 400) / 52) ** 2): b += f'<circle cx="{x:.0f}" cy="{rr.uniform(140, 420):.0f}" r="2.4" fill="#fff6e0"/>'
b += wl(sine(60, 470, 680, 22, 104, math.pi / 2, 4), '#4aa3df', 4) if False else wl([(60 + k * 4, 485 - 40 * math.cos((60 + k * 4 - 400) / 52) ** 2) for k in range(0, 171)], '#4aa3df', 5)
put(L4, 'expl.20', b + T(400, 90, 'single dots of light build bright and dark bands', 't') + T(400, 560, 'the wave decides where the dots can land', 's'))

# ============ LIGHT CARRIES MESSAGES L4 ============
def sea(y=380, col='#2c4f8c'): return f'<path d="M-10,{y} Q100,{y-14} 200,{y} T400,{y} T600,{y} T810,{y} V610 H-10Z" fill="{col}" stroke="{INK}" stroke-width="4"/>'
def boat(x, y, s=1, mast=True):
    b = path('M-70,0 L70,0 L48,36 L-48,36Z', '#a9794a') + (thin(0, 0, 0, -90, INK, 5) + path('M4,-86 L50,-20 L4,-20Z', '#fff') if mast else '')
    return g(b, x, y, s)
def lighthouse(x, y, s=1):
    b = path('M-30,0 L30,0 L20,-200 L-20,-200Z', '#fff') + path('M-27,-40 L27,-40 L24,-80 L-24,-80Z', RED) + path('M-23,-120 L23,-120 L21,-160 L-21,-160Z', RED) + rect(-26, -232, 52, 32, '#fff3a0', 3) + path('M-30,-232 L0,-262 L30,-232Z', INK) + rect(-26, -204, 52, 8, GREY, 0)
    return g(b, x, y, s)
# term.0
b = rect(-10, 0, 820, 600, NIGHT, 0) + stars(30) + sea(400) + beam(215, 210, 560, 330, 10, 70, '#ffe27a', .55) + lighthouse(190, 440, 1.0) + boat(600, 405, .6)
b += path('M60,440 Q120,400 190,440Z', '#5b5f73') if False else path('M0,440 Q100,380 200,440 L200,470 L0,470Z', '#5b5f73')
put(M4, 'term.0', b + T(400, 560, 'a lighthouse flashes towards a small boat', 's'), NIGHT)
# term.8 tall white tower on rocky coast with beam
b = rect(-10, 0, 820, 600, '#233060', 0) + stars(20, 5) + sea(430, '#2c4f8c') + path('M-10,600 L-10,470 Q80,440 160,470 L330,490 L400,600Z', '#6b6e80')
b += lighthouse(190, 470, 1.15) + beam(240, 200, 800, 170, 8, 100, '#ffe27a', .5) + path('M120,500 l30,-30 l25,30z', '#555a70')
put(M4, 'term.8', b + T(500, 560, 'a lighthouse on a rocky coast', 's'), '#233060')
# term.5 hilltop fires
def hill(x, y, w, h, col='#7ab648'): return path(f'M{x-w},{y} Q{x},{y-h*1.7} {x+w},{y}Z', col)
def fire(x, y, s=1):
    return g(path('M0,-60 C25,-30 30,-5 20,10 L-20,10 C-30,-8 -22,-30 0,-60Z', '#f28c28') + path('M0,-30 C12,-15 14,-2 8,8 L-8,8 C-14,-4 -8,-16 0,-30Z', '#ffe27a'), x, y, s)
b = rect(-10, 0, 820, 600, '#2a2f58', 0) + stars(25, 2) + hill(220, 470, 260, 190, '#3b6e3b') + hill(620, 470, 220, 120, '#3b6e3b') + rect(-10, 470, 820, 140, '#2c4a2c', 0)
b += fire(230, 345, 1.5) + fire(620, 400, .5) + dashed([(280, 340), (600, 395)], '#ffe27a', 3)
put(M4, 'term.5', b + T(230, 290, 'big fire', 's') + T(620, 370, 'far fire', 's') + T(400, 560, 'one hilltop fire sees the next', 's'), '#2a2f58')
# term.6 only the top of the boat shows over the curve of the sea
b = f'<circle cx="400" cy="1000" r="640" fill="#2c4f8c" stroke="{INK}" stroke-width="5"/>'
b += g(thin(0, 0, 0, -90, INK, 5) + path('M4,-86 L50,-20 L4,-20Z', '#fff'), 620, 366, 1) + g(path('M-60,0 L60,0 L40,30 L-40,30Z', '#a9794a'), 150, 300, .0)
b += g(boat(0, 0, .7), 190, 330, 1) if False else ''
b += boat(170, 395, .7) + f'<circle cx="400" cy="1000" r="640" fill="#2c4f8c" stroke="{INK}" stroke-width="5"/>' if False else ''
b = f'<circle cx="400" cy="1000" r="640" fill="#2c4f8c" stroke="{INK}" stroke-width="5"/>' + g(thin(0, 0, 0, -95, INK, 5) + path('M4,-90 L52,-22 L4,-22Z', '#fff'), 400, 366, 1)
b += g(thin(0, 0, 0, -95, INK, 5) + path('M4,-90 L52,-22 L4,-22Z', '#fff'), 590, 400, .8) if False else ''
put(M4, 'term.6', b + T(400, 150, 'only the top of the boat shows', 't') + T(400, 200, 'the curve of the sea hides the rest', 's') + circ(400, 140, 0, 'none') + sun(120, 100, 0) if False else b + T(400, 150, 'only the top of the boat shows', 't') + T(400, 200, 'the curve of the sea hides the rest', 's'), '#d9f0fb')
# term.7 line of sight
def hills2(blocking):
    b = hill(170, 300, 190, 130) + hill(630, 300, 190, 130) + rect(-10, 300, 820, 20, '#5fae4a', 0)
    b += dashed([(170, 205), (630, 205)], RED if blocking else GREEN, 5) + circ(170, 205, 9, '#ffe27a') + circ(630, 205, 9, '#ffe27a')
    if blocking: b += hill(400, 300, 120, 190, '#8f6b3a')
    return b
put(M4, 'term.7', sc(hills2(False), 0, 0) + sc(hills2(True), 0, 260, 1) .replace('translate(0 260)', 'translate(0 260)') + T(400, 80, 'clear line of sight', 's') + T(400, 345, 'a taller hill in between: blocked', 's') + T(400, 575, 'you see the far hill only if nothing taller is between', 's'), '#d9f0fb')
# term.10 chart of dots and dashes beside flashing torch
b = torch(110, 300, 0, .9) + beam(180, 300, 330, 300, 14, 40, '#ffe27a', .7)
rows = (('E', '.'), ('T', '-'), ('A', '.-'), ('N', '-.'))
b += rect(400, 130, 340, 330, '#fff', 10)
for i, (l, c) in enumerate(rows):
    y = 190 + i * 70
    b += T(440, y + 8, l, 't')
    x = 490
    for ch in c:
        if ch == '.': b += circ(x + 8, y, 10, INK); x += 40
        else: b += rect(x, y - 8, 50, 16, INK, 6) + ''; x += 70
put(M4, 'term.10', b + T(400, 90, 'a chart of dots and dashes', 't') + T(400, 540, 'short flash = dot, long flash = dash', 's'))
# term.11 mirror on a stand
b = hill(200, 520, 300, 150, '#c9b17a') + hill(640, 520, 250, 90, '#c9b17a') + sun(120, 120, 30)
b += g(f'<line x1="0" y1="0" x2="-30" y2="120" stroke="{INK}" stroke-width="6"/><line x1="0" y1="0" x2="30" y2="120" stroke="{INK}" stroke-width="6"/><line x1="0" y1="0" x2="0" y2="-10" stroke="{INK}" stroke-width="6"/>' + el(0, -50, 14, 46, '#bfe3f5', 25), 230, 380, 1.0)
b += ray(130, 160, 220, 335, '#f2a516', 5) + ray(260, 320, 600, 410, '#f2a516', 5)
put(M4, 'term.11', b + T(230, 220, 'mirror on a stand', 's', 'start') + T(640, 440, 'far hill', 's') + T(400, 560, 'it flashes sunlight to the far hill', 's'), '#d9f0fb')
# term.12 three switches
b = ''
for i, up in enumerate((True, False, True)):
    x = 160 + i * 240
    b += rect(x - 50, 170, 100, 220, '#e8eaf0', 14) + rect(x - 18, 250 if not up else 190, 36, 90, '#8f94a6', 8) if False else ''
    b += rect(x - 50, 170, 100, 220, '#e8eaf0', 14) + rect(x - 16, 190 if up else 285, 32, 85, '#5b6275', 8) + T(x, 430, 'on' if up else 'off', 's')
put(M4, 'term.12', b + T(400, 90, 'three switches: each is up or down', 't') + T(400, 520, 'two choices each, so 8 patterns in all', 's'))
# term.13 row of small and large dots on dark strip
b = rect(60, 230, 680, 140, '#1d2347', 20)
for i, big in enumerate((0, 1, 0, 0, 1, 1, 0, 1, 0, 0)):
    b += circ(105 + i * 65, 300, 28 if big else 11, '#ffe27a')
put(M4, 'term.13', b + T(400, 150, 'a row of small and large dots of light', 't') + T(400, 470, 'small = 0, large = 1', 's') + T(400, 520, 'a pattern that can carry a message', 's'))
# term.16 long red wave, short blue wave
b = wl(sine(60, 200, 680, 50, 340, 0, 3), RED, 7) + T(400, 300, 'long wave: red light', 's') + wl(sine(60, 430, 680, 50, 85, 0, 3), BLUE, 7) + T(400, 530, 'short wave: blue light', 's')
put(M4, 'term.16', b + T(400, 70, 'red waves are longer than blue waves', 't'))
# term.17 ruler zoom to a nanometre
b = rect(60, 140, 680, 90, '#f6e08a', 6) + ''.join(thin(80 + i * 22, 140, 80 + i * 22, 140 + (40 if i % 5 == 0 else 22), INK, 3) for i in range(30))
b += f'<polygon points="80,235 740,420 740,245 80,235" fill="none"/>' + path('M80,230 L180,330 M200,230 L730,330', 'none', 3, GREY) if False else ''
b += rect(60, 340, 680, 120, '#f6e08a', 6) + ''.join(thin(80 + i * 130, 340, 80 + i * 130, 340 + 50, INK, 4) for i in range(5)) + thin(80, 340, 80, 390, INK, 4)
b += f'<line x1="80" y1="232" x2="80" y2="340" stroke="{GREY}" stroke-width="3" stroke-dasharray="6 5"/><line x1="102" y1="232" x2="600" y2="340" stroke="{GREY}" stroke-width="3" stroke-dasharray="6 5"/>' 
b += T(340, 410, '1 nanometre', 't') + thin(80, 440, 210, 440, RED, 5)
put(M4, 'term.17', b + T(400, 80, 'zoomed in on a ruler, again and again', 't') + T(400, 540, 'one tiny tick: a billionth of a metre', 's'))
# term.18 remote with rays, phone sees them
b = rect(70, 230, 80, 220, '#2c3359', 14) + circ(110, 270, 12, '#7a2a6a') + ''.join(circ(92 + (i % 2) * 36, 320 + (i // 2) * 36, 9, '#8f94a6') for i in range(6))
b += ''.join(f'<path d="M{170+i*40},{250-i*10} Q{190+i*40},270 {170+i*40},{290+i*10}" fill="none" stroke="#b02c7a" stroke-width="4" stroke-dasharray="6 6"/>' for i in range(1, 4))
b += rect(480, 150, 180, 330, '#2c3359', 24) + rect(496, 180, 148, 250, '#101428', 6) + circ(570, 455, 10, '#8f94a6') + circ(570, 330, 28, '#e08aff') + circ(570, 330, 14, '#fff')
b += ''.join(wl(sine(380, 250 + i * 14, 80, 6, 30, 0, 3), '#b02c7a', 3) for i in range(3))
put(M4, 'term.18', b + T(110, 500, 'remote', 's') + T(570, 530, 'phone camera shows it', 's') + T(400, 90, 'infrared: invisible to us, seen by a phone camera', 's'))
# term.19 tiny laser at end of glass thread
b = path('M60,300 H520', 'none', 22, '#9fd6f3') if False else f'<line x1="260" y1="300" x2="760" y2="300" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><line x1="260" y1="300" x2="760" y2="300" stroke="#cfe9f7" stroke-width="20" stroke-linecap="round"/>'
b += rect(120, 270, 140, 60, '#5b6275', 10) + circ(255, 300, 7, RED)
b += ''.join(rect(290 + i * 90, 292, 38, 16, '#ff3b2b', 6) for i in range(5)) 
put(M4, 'term.19', b + T(190, 360, 'tiny laser', 's') + T(520, 360, 'glass thread', 's') + T(400, 150, 'flashes run down the glass thread', 't') + T(400, 520, 'each flash is a bit of the message', 's'))
# term.20 photo as numbers
rr2 = _r.Random(5); b = ''
cols = ['#4aa3df', '#7ab648', '#f6c744', '#e8593b', '#8f6b3a']
pix = [[(i * 3 + j * 5 + (i * j) % 4) % 5 for j in range(8)] for i in range(8)]
for i in range(8):
    for j in range(8): b += f'<rect x="{80+j*44}" y="{150+i*44}" width="44" height="44" fill="{cols[pix[i][j]]}" stroke="#fff" stroke-width="1"/>'
b += ''.join(T(540 + (j % 3) * 70, 190 + (j // 3) * 50, f'{[212, 38, 140, 255, 17, 96, 180, 64, 203][j]}', 's') for j in range(9)) + ray(440, 300, 510, 300, INK, 4)
put(M4, 'term.20', b + T(250, 540, 'a photo', 's') + T(620, 380, 'millions of numbers,', 's') + T(620, 408, 'one set per dot', 's') + T(400, 90, 'a photo on a phone is data', 't'))
# term.22 fibre bending with light
d = 'M70,420 C250,420 300,420 400,300 S580,160 730,160'
b = f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="44" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#9fd6f3" stroke-width="34" stroke-linecap="round"/>'
b += wl([(70, 420), (140, 440), (230, 405), (340, 376), (400, 310), (460, 255), (540, 215), (620, 148), (730, 160)], '#ff3b2b', 4)
put(M4, 'term.22', b + T(400, 80, 'a hair-thin glass thread', 't') + T(400, 540, 'light bounces along inside, even round a bend', 's'))
# term.23 / 24 fibre cut end
def fibre_end(core_only):
    b = circ(400, 300, 190, '#6b4a9a') if False else circ(400, 300, 190, '#f2a516')
    b += circ(400, 300, 130, '#bfe3f5') + circ(400, 300, 22 if core_only else 44, '#fff7b0')
    return b
put(M4, 'term.23', fibre_end(True) + ray(400, 300, 400, 300, INK, 1, False) + T(400, 80, 'a cut end of a fibre', 't') + T(400, 560, 'light travels in the tiny bright core', 's') + thin(560, 150, 412, 292, INK, 3) + T(560, 140, 'bright core', 's', 'start'))
b = fibre_end(False) + thin(570, 395, 480, 330, INK, 3) + T(580, 425, 'clear ring (cladding)', 's', 'start') + thin(240, 190, 380, 280, INK, 3) + T(220, 170, 'bright core', 's', 'end')
put(M4, 'term.24', b + T(400, 80, 'core and clear ring', 't') + T(400, 570, 'the ring keeps light in the core', 's'))
# term.26 water jet with light
b = rect(60, 220, 150, 240, '#bfe3f5', 16) + rect(80, 330, 110, 124, '#7cc4ee', 8) + circ(205, 405, 8, '#7cc4ee') + f'<path d="M205,405 C320,380 440,420 560,540" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round" />' 
b = rect(60, 180, 150, 280, '#e8f0f5', 16) + rect(66, 250, 138, 204, '#7cc4ee', 8)
d = 'M210,380 C360,370 480,420 580,540'
b += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#7cc4ee" stroke-width="30" stroke-linecap="round"/>'
b += wl([(215, 385), (270, 372), (330, 392), (390, 380), (450, 420), (505, 440), (560, 505)], '#ff3b2b', 4) + torch(40, 400, 0, .0) if False else wl([(215, 372), (270, 390), (340, 372), (410, 405), (470, 410), (520, 462), (565, 520)], '#ff3b2b', 4)
b += torch(25, 360, 0, .6) + ray(65, 360, 190, 372, '#ffe27a', 6, False)
put(M4, 'term.26', sc(b, 70, 0) + T(400, 90, 'water jet from a bottle', 't') + T(560, 330, 'light bounces from edge to edge', 's') + T(400, 570, 'the jet carries the light round the curve', 's'))
# term.27 prism
b = torch(100, 300, 0, .8) + ray(160, 300, 340, 300, '#fffbe0', 8, False) + path('M340,200 L480,200 L410,420Z', '#d9f0fb') if False else torch(100, 300, 0, .8) + ray(160, 300, 330, 310, '#f6e8b0', 8, False) + path('M330,200 L490,420 L330,420Z', '#d9f0fb')
for i, c in enumerate(['#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#8a5bd0']): b += ray(430, 340 + i * 3, 740, 280 + i * 45, c, 10, False)
put(M4, 'term.27', b + T(400, 80, 'a glass prism splits one beam', 't') + T(400, 540, 'into beams of different colours', 's'))
# term.28 80 lasers share one core
b = ''
for i in range(8):
    y = 120 + i * 50; c = ['#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#8a5bd0', '#c0357a', '#b02c2c'][i]
    b += rect(60, y - 12, 50, 24, '#5b6275', 5) + ray(110, y, 330, 300, c, 5, False)
b += f'<line x1="330" y1="300" x2="740" y2="300" stroke="{INK}" stroke-width="34" stroke-linecap="round"/><line x1="330" y1="300" x2="740" y2="300" stroke="#cfe9f7" stroke-width="24" stroke-linecap="round"/>' + ''.join(thin(360 + k * 50, 300, 395 + k * 50, 300, ['#e8593b', '#f6c744', '#4aa3df', '#8a5bd0'][k % 4], 8) for k in range(8))
put(M4, 'term.28', b + T(400, 60, '80 lasers, 80 slightly different infrared colours', 's') + T(540, 370, 'one shared core', 's') + T(400, 560, 'many messages at once', 's'))
# term.29 chip at the end of a thread with counter
b = f'<line x1="60" y1="300" x2="360" y2="300" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><line x1="60" y1="300" x2="360" y2="300" stroke="#cfe9f7" stroke-width="20" stroke-linecap="round"/>'
b += rect(360, 265, 80, 70, '#2f8f5f', 8) + ''.join(thin(375 + k * 16, 265, 375 + k * 16, 250, STEEL, 4) for k in range(4)) + rect(385, 285, 30, 30, '#101428', 3) + ray(440, 300, 520, 300, INK, 5)
b += rect(520, 240, 220, 120, '#1f2440', 12) + f'<text x="630" y="322" text-anchor="middle" style="font:700 50px monospace;fill:#7ae27a">1 0 1 1</text>'
put(M4, 'term.29', b + T(400, 410, 'chip', 's') + T(630, 395, 'counter', 's') + T(400, 120, 'a chip at the fibre end turns flashes into numbers', 's') + T(400, 540, 'the light arrives; the chip counts it', 's'))
# term.30 wavy line with small random spikes
rr3 = _r.Random(2)
pts = [(60 + k * 3, 300 + 50 * math.sin(k / 12) + (rr3.uniform(-14, 14) if k % 2 else 0)) for k in range(0, 227)]
put(M4, 'term.30', wl(pts, '#2f8f5f', 4) + wl([(60 + k * 3, 300 + 50 * math.sin(k / 12)) for k in range(227)], '#2f8f5f', 1) + T(400, 80, 'a wave with small random spikes', 't') + T(400, 520, 'noise: tiny, unwanted changes added to a signal', 's'))
# term.31 repeater
b = f'<line x1="40" y1="300" x2="760" y2="300" stroke="{INK}" stroke-width="26" stroke-linecap="round"/><line x1="40" y1="300" x2="760" y2="300" stroke="#8f94a6" stroke-width="16" stroke-linecap="round"/>' + rect(340, 250, 120, 100, '#5b6275', 12) + T(400, 308, 'box', 's')
b += wl(sine(60, 200, 200, 6, 100, 0, 3), '#f2a516', 3) + wl(sine(480, 200, 240, 28, 40, 0, 3), '#f2a516', 5) + T(160, 160, 'weak flash in', 's') + T(620, 160, 'strong flash out', 's')
put(M4, 'term.31', b + T(400, 440, 'a small box on the cable boosts the light', 's') + T(400, 80, 'a cable with a repeater', 't'))
# term.33 phone tower
b = rect(100, 300, 60, 200, '#5b6275', 8) if False else ''
b += path('M470,520 L500,200 L530,520Z', '#c9ced8') + thin(470, 520, 530, 520, INK, 4) + thin(485, 400, 520, 400, INK, 3) + circ(500, 190, 14, RED)
b += ''.join(f'<path d="M{540+i*42},{190-i*28} Q{600+i*42},190 {540+i*42},{190+i*28}" fill="none" stroke="{INK}" stroke-width="4"/>' for i in range(1, 4)) + ''.join(f'<path d="M{460-i*42},{190-i*28} Q{400-i*42},190 {460-i*42},{190+i*28}" fill="none" stroke="{INK}" stroke-width="4"/>' for i in range(1, 4))
b += rect(130, 360, 90, 160, '#2c3359', 16) + rect(140, 380, 70, 110, '#7ec4ee', 4)
put(M4, 'term.33', b + T(175, 560, 'phone', 's') + T(500, 560, 'tower', 's') + T(400, 80, 'radio waves between a phone and a tower', 't'), '#d9f0fb')
# term.34 beach building with cable from sea
b = sea(330, '#2c8fb0') + path('M-10,600 L-10,380 Q300,340 520,400 L810,420 L810,610Z', '#e8d29a')
b += rect(500, 300, 150, 110, '#fff', 4) + path('M490,300 L575,240 L660,300Z', RED) + rect(560, 340, 30, 70, '#8f6b3a', 2) + rect(610, 330, 26, 26, '#bfe3f5', 2)
b += f'<path d="M60,420 C200,440 300,520 150,420 M100,440" fill="none" stroke="{INK}" stroke-width="0"/>' + f'<path d="M0,470 C150,480 300,440 500,400" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M0,470 C150,480 300,440 500,400" fill="none" stroke="#5b6275" stroke-width="8" stroke-linecap="round"/>'
put(M4, 'term.34', b + T(240, 580, 'the sea cable comes ashore', 's') + T(575, 200, 'landing station', 's') + T(400, 70, 'where the sea cable meets land', 't'), '#d9f0fb')
# term.35 cable ship
b = sea(300, '#2c8fb0') + path('M120,300 L680,300 L630,360 L170,360Z', '#5b6275') + rect(220, 240, 90, 60, '#fff', 3) + rect(250, 200, 24, 40, RED, 2) + circ(520, 275, 45, '#2c3359') + circ(520, 275, 26, '#8f94a6')
b += f'<line x1="640" y1="300" x2="700" y2="260" stroke="{INK}" stroke-width="6"/><line x1="700" y1="260" x2="700" y2="320" stroke="{INK}" stroke-width="3"/>' + thin(700, 320, 700, 540, INK, 3) + path('M690,540 q10,-18 20,0 l-10,10z', GREY)
b += f'<path d="M40,570 H760" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M40,570 H760" stroke="#8f94a6" stroke-width="5" stroke-linecap="round"/>'
put(M4, 'term.35', b + T(400, 90, 'a cable ship with a drum of cable', 't') + T(350, 450, 'sea floor', 's') + T(600, 510, 'hook line', 's'), '#d9f0fb')
# term.36 satellite quarter second
b = earth(160, 400, 80) + f'<path d="M160,300 V250" /><rect class="o" x="580" y="100" width="40" height="40" fill="#c9ced8" rx="4"/>' + rect(530, 110, 40, 20, '#4aa3df', 2) + rect(630, 110, 40, 20, '#4aa3df', 2)
b += dashed([(215, 345), (570, 140)], YEL, 4) + dashed([(580, 150), (225, 350)], ORG, 4)
b += clock(560, 400, 55, .25) + T(560, 490, '0.25 s', 't')
put(M4, 'term.36', b + T(400, 560, 'a call through a far satellite waits a quarter of a second', 's') + T(160, 510, 'Earth', 's') + T(600, 70, 'satellite', 's'), NIGHT) if False else None
put(M4, 'term.36', b + T(400, 565, 'a call via a far satellite pauses a quarter of a second', 's') + T(150, 510, 'Earth', 's') + T(600, 70, 'satellite', 's') + stars(25, 4), NIGHT)
# term.43 torch battery
put(M4, 'term.43', battery(150, 300, 1.2) + thin(180, 300, 260, 300, INK, 5) + torch(380, 300, 0, 1.1) + beam(450, 300, 700, 300, 20, 100, '#ffe27a', .6) + T(150, 410, 'small battery', 's') + T(400, 520, 'a torch makes rays of light', 's'))
# term.45 satellite on a ring around Earth
b = earth(400, 300, 100) + f'<ellipse cx="400" cy="300" rx="250" ry="250" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="10 8"/>' + g(rect(-18, -18, 36, 36, '#c9ced8', 4) + rect(-70, -9, 44, 18, '#4aa3df', 2) + rect(26, -9, 44, 18, '#4aa3df', 2), 400, 50, 1)
put(M4, 'term.45', b + T(400, 572, 'a small satellite on its ring (orbit) round the Earth', 's'), NIGHT if False else '#16204a')
# term.46 staircase beside glowing dot
b = path('M120,480 H260 V410 H400 V340 H540 V270 H680', 'none', 8) + ''.join(f'<path d="M{120+k*140},{480-k*70} h140" stroke="{INK}" stroke-width="0"/>' for k in range(0))
b = f'<polyline points="100,500 100,430 240,430 240,360 380,360 380,290 520,290 520,220 660,220" fill="none" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>' + circ(720, 220, 30, '#ffe27a') + ''.join(thin(720 + math.cos(a) * 40, 220 + math.sin(a) * 40, 720 + math.cos(a) * 58, 220 + math.sin(a) * 58, '#f2a516', 5) for a in [k * math.pi / 4 for k in range(8)])
put(M4, 'term.46', b + T(400, 90, 'light comes in tiny steps', 't') + T(400, 560, 'each step is one tiny packet of light, a photon', 's'))
# ---- messages expl ----
# expl.0 lighthouse and boat turning from rocks
b = rect(-10, 0, 820, 600, NIGHT, 0) + stars(25, 9) + sea(400) + path('M520,600 L560,440 L640,420 L700,470 L720,600Z', '#555a70') + path('M600,470 l30,-40 l30,40z', '#6b6e80')
b += lighthouse(130, 440, .95) + beam(160, 215, 480, 300, 8, 40, '#ffe27a', .55) + boat(390, 445, .55) + ray(350, 505, 280, 500, '#ffe27a', 5)
put(M4, 'expl.0', b + T(610, 380, 'rocks', 's') + T(390, 560, 'boat turns away', 's') + T(400, 55, 'the light warns: danger here', 't') + path('M0,0', 'none') if False else b + T(620, 395, 'rocks', 's') + T(390, 555, 'boat turns away', 's') + T(400, 55, 'the light warns: danger here', 't'), NIGHT)
# expl.1 chain of hilltop towers
b = ''
for i, x in enumerate((100, 280, 460, 640)):
    h = 330 if i % 2 == 0 else 360
    b += hill(x, 480, 120, 100, '#5fae4a') + rect(x - 14, 360, 28, 50, '#a9794a', 3) + fire(x, 360, .7)
for i in range(3): b += dashed([(100 + i * 180 + 24, 330), (280 + i * 180 - 24, 330)], '#f28c28', 4)
put(M4, 'expl.1', b + T(400, 90, 'each tower sees the next', 't') + T(400, 560, 'a message passes from fire to fire over the valleys', 's'), '#2a2f58' if False else '#d9f0fb')
# expl.2 two code sheets
def codesheet(x, rows, head):
    b = rect(x, 110, 300, 380, '#fff', 10) + T(x + 150, 150, head, 's')
    for i, (pat, mean) in enumerate(rows):
        y = 210 + i * 90
        b += ''.join(circ(x + 40 + k * 40, y, 14 if c == 'L' else 7, '#f2a516') for k, c in enumerate(pat)) + T(x + 255, y + 7, mean, 's', 'end')
    return b
b = codesheet(60, (('LSL', 'storm'), ('SSS', 'help'), ('LLS', 'fish')), 'sheet A') + codesheet(440, (('LSL', 'safe'), ('SSS', 'hello'), ('LLS', 'sail')), 'sheet B')
put(M4, 'expl.2', b + T(400, 70, 'same flashes, different meanings', 't') + T(400, 540, 'big dot = long flash, small = short flash; the code sheet gives the meaning', 's'))
# expl.3 doubling tree
b = ''
for n, y in ((1, 170), (2, 320), (3, 470)):
    w = 2 ** n; sp = n * 26 + 18
    for k in range(w):
        x0 = 400 + (k - (w - 1) / 2) * sp
        for j in range(n): b += circ(x0 + (j - (n - 1) / 2) * 26, y, 10, '#ffe27a' if (k >> (n - 1 - j)) & 1 else '#c9ced8')
    b += T(400, y - 40, f'{n} lamp' + ('s' if n > 1 else '') + f': {w} patterns', 's')
put(M4, 'expl.3', b + T(400, 70, 'each extra lamp doubles the patterns', 't') + T(400, 560, 'lit = yellow, dark = grey', 's'))
# expl.4 morse and letter-frequency bars
b = ''
for i, (l, c) in enumerate((('E', '.'), ('T', '-'), ('Q', '--.-'))):
    x = (110, 340, 540)[i]; b += T(x, 150, l, 't')
    cx = x + 24
    for ch in c:
        if ch == '.': b += circ(cx, 144, 7, INK); cx += 24
        else: b += rect(cx - 6, 137, 30, 14, INK, 5); cx += 42
b += thin(120, 520, 700, 520, INK, 4) + thin(120, 520, 120, 230, INK, 4)
for i, (l, h) in enumerate((('E', 240), ('T', 175), ('Q', 14))): b += rect(190 + i * 180, 520 - h, 90, h, ['#7ab648', '#f6c744', '#e8593b'][i], 3) + T(235 + i * 180, 555, l, 's')
put(M4, 'expl.4', b + T(400, 75, 'common letters get short Morse codes', 't') + T(140, 215, 'how often each letter is used', 's', 'start'))
# expl.6 pulses along one second
b = thin(60, 300, 740, 300, GREY, 3) + T(70, 590, '0', 's') if False else thin(60, 480, 740, 480, GREY, 3)
b += T(60, 520, '0', 's', 'start') + T(740, 520, '1 second', 's', 'end') + ''.join(rect(90 + i * 130, 200, 70, 50, '#f2a516', 4) for i in range(5)) + T(60, 160, '5 wide pulses', 's', 'start')
b += T(60, 330, 'pulses too thin to count', 's', 'start') + ''.join(thin(62 + i * 8, 380, 62 + i * 8, 440, '#f2a516', 3) for i in range(85))
put(M4, 'expl.6', b + T(400, 60, 'faster pulses carry more message', 't'))
# expl.7 water jet from tank
b = rect(40, 120, 230, 380, '#e8f0f5', 8) + rect(46, 220, 218, 274, '#7cc4ee', 4) + rect(260, 330, 14, 24, '#7cc4ee', 2)
d = 'M270,342 C380,340 520,380 650,560'
b += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="36" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#7cc4ee" stroke-width="26" stroke-linecap="round"/>'
b += wl([(272, 330), (330, 348), (390, 335), (450, 372), (505, 383), (560, 435), (610, 500), (645, 548)], '#ff3b2b', 4) + ray(230, 320, 262, 336, '#ff3b2b', 4)
put(M4, 'expl.7', b + T(150, 560, 'tank with a hole', 's') + T(520, 300, 'ray zig-zags inside the jet', 's') + T(400, 70, 'water can guide light round a curve', 't'))
# expl.9 three glass blocks
b = ''
for i, (y, lab, L, op) in enumerate(((140, '20 m of old glass', 200, .15), (300, '1 km of glass from 1970', 380, .15), (460, '15 km of modern fibre', 620, .55))):
    b += rect(150, y - 30, L, 60, '#cfe9f7', 6) + rect(150, y - 30, L, 60, '#1f2440', 6, f'opacity="{.55 - op * .3 if i < 2 else .08}"') + torch(120, y, 0, .5) + beam(160, y, 150 + L, y, 8, 8, '#ffe27a', .3 if i < 2 else .6)
    b += T(150 + L + 12, y + 7, 'dim' if i < 2 else 'half bright', 's', 'start') + T(150, y - 42, lab, 's', 'start')
put(M4, 'expl.9', b + T(400, 560, 'how far light can go before it fades', 's'))
# expl.11 chain of five boxes
labs = ['vanakkam', '22 1 14', '1 0 1 1', 'radio', 'light']
b = ''
for i, lb in enumerate(labs):
    x = 40 + i * 150
    b += rect(x, 240, 120, 100, '#fff', 12) + (T(x + 60, 298, lb, 's') if i < 4 else '')
    if i < 4: b += ray(x + 122, 290, x + 148, 290, INK, 4)
b += wl(sine(430, 290, 80, 14, 40, 0, 3), BLUE, 4) if False else ''
b = ''
subs = ['the word', 'numbers', 'bits: 1s and 0s', 'radio signal', 'light pulses']
for i, lb in enumerate(['vanakkam', '22 1 14 14', '1 0 1 1 0', '', '']):
    x = 30 + i * 150
    b += rect(x, 220, 130, 110, '#fff', 12) + T(x + 65, 285, lb, 's') + T(x + 65, 370, subs[i], 's') if lb else rect(x, 220, 130, 110, '#fff', 12) + T(x + 65, 370, subs[i], 's')
    if i < 4: b += ray(x + 132, 275, x + 148, 275, INK, 4)
b += wl(sine(470, 275, 90, 16, 30, 0, 3), BLUE, 4) + ''.join(rect(628 + k * 20, 262, 10, 26, '#f2a516', 2) for k in range(5))
put(M4, 'expl.11', b + T(400, 90, 'a message becomes light on its way', 't') + T(400, 520, 'each step is turned back at the other end', 's'))
# expl.20 two rows of pulses
b = ''
for y, lab, bits in ((190, 'a poem', (1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1)), (390, 'a jumble', (0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1))):
    b += T(60, y - 50, lab, 't', 'start') + thin(60, y + 40, 740, y + 40, GREY, 3)
    for k, v in enumerate(bits): b += rect(70 + k * 56, y - 20, 36, 50, '#f2a516' if v else '#e9e3cf', 4)
    b += T(400, y + 85, '12 bits', 's')
put(M4, 'expl.20', b + T(400, 345, '?', 't') + T(400, 560, 'same number of bits: is the meaning the same?', 's') + T(400, 60, 'does the light know the meaning?', 't'))
# story.0 squid boat at night
b = rect(-10, 0, 820, 600, NIGHT, 0) + stars(20, 4) + sea(330, '#16407a') + boat(330, 335, .9) + thin(400, 350, 460, 380, INK, 4) + circ(468, 392, 22, '#ffe27a')
b += f'<ellipse cx="468" cy="480" rx="160" ry="85" fill="#ffe27a" opacity=".35"/>'
def squid(x, y, s=1): return g(el(0, 0, 22, 46, '#e8a0b0') + ''.join(thin(-12 + k * 8, 40, -14 + k * 8, 70, '#e8a0b0', 4) for k in range(4)) + dot(-8, -10, 4) + dot(8, -10, 4), x, y, s)
for x, y, r in ((400, 450, 10), (480, 470, -15), (540, 430, 20), (440, 510, 0), (520, 520, -8)): b += squid(x, y, .55).replace('rotate(0', f'rotate({r}') if False else squid(x, y, .55)
put(M4, 'story.0', b + T(400, 580, 'squid gather where the lamp shines', 's') + T(400, 55, 'a lamp over the side of a fishing boat', 't'), NIGHT)
# story.2 ship flashing lamp
b = rect(-10, 0, 820, 600, NIGHT, 0) + stars(25, 6) + sea(380) + boat(130, 385, .8) + circ(190, 320, 12, '#ffe27a')
for i, w in enumerate((10, 40, 10, 10, 40, 40)): pass
x = 260
for w in (14, 60, 14, 14, 60):
    b += rect(x, 276 + 0, w, 22, '#ffe27a', 8); x += w + 26
b += ray(210, 300, 250, 288, '#ffe27a', 3, False)
put(M4, 'story.2', b + T(400, 470, 'long and short flashes cross the dark water', 's') + T(400, 55, 'a far ship signals with a lamp', 't'), NIGHT)
# story.3 cut-away: sea floor cable
b = rect(-10, 0, 820, 230, '#d9f0fb', 0) + rect(-10, 230, 820, 250, '#2c4f8c', 0) + path('M-10,470 L810,470 L810,610 L-10,610Z', '#a9794a') + boat(400, 225, .9)
b += f'<line x1="0" y1="500" x2="800" y2="500" stroke="{INK}" stroke-width="40" stroke-linecap="round"/><line x1="0" y1="500" x2="800" y2="500" stroke="#8f94a6" stroke-width="28" stroke-linecap="round"/><line x1="0" y1="500" x2="800" y2="500" stroke="#fff7b0" stroke-width="5"/>'
put(M4, 'story.3', b + T(400, 410, 'the cable lies on the sea floor', 's') + T(400, 575, 'a thin glowing thread inside carries the light', 's') + T(150, 360, 'sea', 's'))

# ============ LIGHT IN SPACE L4 ============
def ball(x, y, r, lit_left=True, f='#f2f2f2', dark='#3a3f5c'):
    return circ(x, y, r, dark) + f'<path d="M{x},{y-r} A{r},{r} 0 0 {0 if lit_left else 1} {x},{y+r}Z" fill="{f}"/>' + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="4"/>'
PLN = [('Mercury', '#b5a79a', 11), ('Venus', '#f0d28a', 20), ('Earth', '#4aa3df', 21), ('Mars', '#e0704a', 15), ('Jupiter', '#d9a066', 48), ('Saturn', '#e8d08a', 42), ('Uranus', '#9fe0e8', 30), ('Neptune', '#4a6fd0', 29)]
# summary
b = stars(30, 3) + torch(110, 400, 0, .9) + dashed([(190, 400), (460, 400)], '#8d94c4', 3) + circ(520, 400, 50, '#fff6e0') + f'<ellipse cx="500" cy="388" rx="22" ry="12" fill="#fff"/>'
b += circ(200, 130, 26, '#ffd84a') + earth(400, 130, 22) + moon(560, 130, 12) + dashed([(235, 130), (370, 130)], '#8d94c4', 3) + dashed([(430, 130), (545, 130)], '#8d94c4', 3)
put(S4, 'summary', b + T(320, 450, 'beam: unseen in empty air', 's') + T(520, 500, 'ball glows where light lands', 's') + T(400, 205, 'Sun, Earth, Moon: the same idea in space', 's') + T(400, 565, 'light is seen only when it reaches something', 's'), NIGHT)
# term.0 sun with planets in rings
b = ''.join(f'<circle cx="400" cy="300" r="{r}" fill="none" stroke="#8d94c4" stroke-width="2"/>' for r in (60, 95, 135, 175, 220, 260)) + circ(400, 300, 32, '#ffd84a')
for r, a, c, pr in ((60, 20, '#b5a79a', 7), (95, 130, '#f0d28a', 10), (135, 240, '#4aa3df', 11), (175, 60, '#e0704a', 9), (220, 200, '#d9a066', 20), (260, 310, '#e8d08a', 17)):
    x, y = pol(400, 300, r, a); b += circ(x, y, pr, c)
put(S4, 'term.0', b + T(400, 580, 'planets go round the Sun in rings', 's'), NIGHT)
# term.1 Sun beside ring of distant stars
b = circ(200, 300, 30, '#ffd84a') + ''.join(thin(200 + math.cos(a) * 40, 300 + math.sin(a) * 40, 200 + math.cos(a) * 56, 300 + math.sin(a) * 56, '#f2a516', 4) for a in [k * math.pi / 4 for k in range(8)])
b += ''.join(circ(560 + math.cos(a) * 140, 300 + math.sin(a) * 140, 9, '#fff6e0') for a in [k * math.pi / 5 for k in range(10)]) + circ(560, 300, 5, '#fff6e0') if False else ''
b += ''.join(circ(580 + math.cos(a) * 130, 300 + math.sin(a) * 130, 8, '#fff6e0') for a in [k * math.pi / 5 for k in range(10)])
put(S4, 'term.1', b + stars(20, 7) + T(200, 400, 'the Sun: our star', 's') + T(580, 500, 'other stars, very far', 's') + T(400, 80, 'the Sun is a star among stars', 't'), NIGHT)
# term.2 eight planets in a row
b = ''
xs = [40, 100, 170, 245, 340, 460, 560, 660]
for (nm, c, r), x in zip(PLN, [48, 108, 178, 252, 340, 470, 590, 688]): b += circ(x, 300, r, c) + (f'<ellipse cx="{x}" cy="300" rx="{r*1.9}" ry="{r*.35}" fill="none" stroke="{INK}" stroke-width="4"/>' if nm == 'Saturn' else '') 
put(S4, 'term.2', b + T(400, 90, 'eight planets, different sizes', 't') + T(400, 520, 'from small Mercury to giant Jupiter', 's'), NIGHT)
# term.3 Moon beside Earth
put(S4, 'term.3', earth(250, 300, 120) + moon(580, 300, 33) + T(250, 470, 'Earth', 's') + T(580, 470, 'Moon', 's') + T(400, 80, 'the Moon is much smaller than Earth', 's'), NIGHT)
# term.4 asteroid
b = path('M280,260 L340,210 L420,222 L500,200 L560,260 L540,340 L580,390 L480,430 L400,410 L320,440 L260,370 L290,320Z', '#9a9aa8') + circ(380, 290, 28, '#82828f') + circ(470, 340, 18, '#82828f') + circ(300, 380, 12, '#82828f') + circ(520, 260, 10, '#82828f')
put(S4, 'term.4', b + stars(25, 2) + T(400, 520, 'a lumpy rock in space: an asteroid', 's'), NIGHT)
# term.5 comet
b = circ(140, 160, 30, '#ffd84a') + ''.join(thin(140 + math.cos(a) * 38, 160 + math.sin(a) * 38, 140 + math.cos(a) * 54, 160 + math.sin(a) * 54, '#f2a516', 4) for a in [k * math.pi / 4 for k in range(8)])
b += path('M360,330 L750,520 L720,430 Z', '#a9d6f0') if False else f'<polygon points="400,330 760,470 760,420" fill="#bfe3f5" opacity=".7"/>' + f'<polygon points="400,330 760,520 740,440" fill="#e0f4ff" opacity=".45"/>' + circ(400, 330, 22, '#e8eaf0')
put(S4, 'term.5', b + T(560, 380, 'tail points away from the Sun', 's') + T(400, 570, 'a comet and its long tail', 's'), NIGHT)
# term.6 ray bounces on mirror
b = rect(150, 380, 500, 22, '#bfe3f5', 4) + thin(400, 380, 400, 150, GREY, 3) + ray(180, 140, 400, 380, '#f2a516', 6) + ray(400, 380, 620, 140, '#f2a516', 6)
put(S4, 'term.6', b + T(250, 230, 'light in', 's') + T(560, 230, 'light out', 's') + T(400, 450, 'mirror', 's') + T(400, 540, 'light bounces off a mirror', 's') + T(400, 80, 'angle in = angle out', 't'))
# term.7 candle torch Sun
b = rect(130, 330, 36, 100, '#fff3c4', 4) + fire(148, 320, .7) + torch(400, 380, 0, .9) + ray(0, 0, 0, 0, '#000', 0, False) + sun(650, 350, 48)
put(S4, 'term.7', b + T(148, 480, 'candle', 's') + T(380, 480, 'torch', 's') + T(650, 480, 'Sun', 's') + T(400, 120, 'three things that give out light', 't') + T(400, 560, 'they make their own light', 's'))
# term.8 torch with fan of lines
b = torch(170, 300, 0, 1.0) + ''.join(ray(240, 300, 720, 300 + k * 85, '#f2a516', 5) for k in (-3, -2, -1, 0, 1, 2, 3)) if False else torch(170, 300, 0, 1.0) + ''.join(thin(240, 300, 720, 300 + k * 85, '#f2a516', 5) for k in (-3, -2, -1, 0, 1, 2, 3))
put(S4, 'term.8', b + T(400, 540, 'light spreads out in straight lines', 's'))
# term.9 two lamps near and far
b = g(circ(0, 0, 70, '#ffe27a') + rect(-24, 66, 48, 50, STEEL, 4), 200, 270, 1) + g(circ(0, 0, 30, '#ffe27a') + rect(-10, 28, 20, 22, STEEL, 3), 600, 270, 1)
b += ''.join(thin(200 + math.cos(a) * 85, 270 + math.sin(a) * 85, 200 + math.cos(a) * 125, 270 + math.sin(a) * 125, '#f2a516', 6) for a in [k * math.pi / 5 for k in range(10)]) + ''.join(thin(600 + math.cos(a) * 38, 270 + math.sin(a) * 38, 600 + math.cos(a) * 50, 270 + math.sin(a) * 50, '#f2a516', 3) for a in [k * math.pi / 5 for k in range(10)])
put(S4, 'term.9', b + T(200, 450, 'near: large and bright', 's') + T(600, 450, 'far: small and faint', 's') + T(400, 80, 'two lamps of the same size', 't'))
# term.10 ruler between points
b = rect(100, 320, 600, 70, '#f6e08a', 5) + ''.join(thin(120 + i * 20, 320, 120 + i * 20, 320 + (36 if i % 5 == 0 else 20), INK, 3) for i in range(29)) + circ(120, 280, 14, RED) + circ(680, 280, 14, BLUE) + dashed([(134, 280), (666, 280)], INK, 4)
put(S4, 'term.10', b + T(120, 240, 'A', 't') + T(680, 240, 'B', 't') + T(400, 460, 'a ruler measures the distance between two points', 's') + T(400, 80, 'distance', 't'))
# term.11 3x3 squares
b = ''.join(rect(260 + i * 90, 160 + j * 90, 86, 86, '#f6c744', 4) for i in range(3) for j in range(3)) + ''.join(thin(250, 160 + j * 90, 250, 160 + j * 90 + 86, INK, 0) for j in range(0))
put(S4, 'term.11', b + T(400, 90, '3 rows of 3 small squares', 't') + T(400, 490, '3 x 3 = 9 squares', 's') + T(400, 540, 'twice as far, light covers 4 times the area', 's') if False else b + T(400, 90, '3 rows of 3 small squares', 't') + T(400, 490, '3 x 3 = 9 small squares', 's'))
# term.12 / 13 ball lit by torch
b = torch(120, 300, 0, .9) + beam(190, 300, 420, 300, 14, 50, '#ffe27a', .45) + ball(560, 300, 95, True, '#fff6e0', '#3a3f5c')
put(S4, 'term.12', b + T(400, 500, 'a ball lit on one half by a torch', 's'), NIGHT)
b = torch(120, 300, 0, .9) + ball(560, 300, 95, True, '#fff6e0', '#2a2f4a') + beam(190, 300, 465, 300, 14, 40, '#ffe27a', .45) + T(610, 290, 'dark half', 's') 
put(S4, 'term.13', b + T(400, 500, 'the half away from the torch stays dark', 's'), NIGHT)
# term.14 phases
b = ''
for i, (lbl, k) in enumerate((('crescent', .35), ('half', 0), ('full', -1))):
    x = 160 + i * 240
    b += circ(x, 300, 80, '#3a3f5c')
    if lbl == 'full': b += circ(x, 300, 80, '#fff6e0')
    elif lbl == 'half': b += f'<path d="M{x},220 A80,80 0 0 1 {x},380Z" fill="#fff6e0"/>'
    else: b += f'<path d="M{x},220 A80,80 0 0 1 {x},380 A62,80 0 0 0 {x},220Z" fill="#fff6e0"/>'
    b += f'<circle cx="{x}" cy="300" r="80" fill="none" stroke="{INK}" stroke-width="4"/>' + T(x, 450, lbl, 's')
put(S4, 'term.14', b + T(400, 100, 'a lit part of the Moon: more and more', 't'), NIGHT)
# term.15 thin crescent beside faint grey disc
b = circ(400, 300, 130, '#4a5070') + '<path d="M400,170 A130,130 0 0 1 400,430 A95,130 0 0 0 400,170Z" fill="#fff6e0"/>' + f'<circle cx="400" cy="300" r="130" fill="none" stroke="{INK}" stroke-width="4"/>'
put(S4, 'term.15', b + T(400, 500, 'thin bright crescent, faint grey disc', 's') + T(400, 80, 'old Moon in the new Moon arms', 't') if False else b + T(400, 500, 'a thin bright crescent and a faint grey disc', 's'), NIGHT)
# term.16 telescope
b = stars(35, 1) + g(rect(-60, -22, 260, 44, '#5b6275', 8) + rect(200, -16, 40, 32, '#8f94a6', 4) + rect(-90, -16, 30, 32, '#8f94a6', 4), 330, 330, 1, -30) + thin(330, 340, 280, 540, STEEL, 8) + thin(330, 340, 380, 540, STEEL, 8) + thin(330, 340, 330, 540, STEEL, 8)
put(S4, 'term.16', b + T(400, 90, 'a small telescope', 't') + T(400, 585, 'pointed at the night sky', 's') if False else b + T(400, 90, 'a small telescope', 't') + T(600, 560, 'on a stand, pointed at the night sky', 's', 'end'), NIGHT)
# term.17 snow and coal under a lamp
b = g(path('M-50,0 L50,0 L30,-70 L-30,-70Z', YEL) + rect(-6, -140, 12, 70, STEEL, 2), 400, 140, 1) + beam(400, 130, 400, 130, 0, 0) + ''.join(thin(400 + k * 20, 140, 400 + k * 150, 340, '#f2a516', 3) for k in (-1, 0, 1)) if False else g(path('M-50,0 L50,0 L30,-70 L-30,-70Z', YEL) + rect(-6, -140, 12, 70, STEEL, 2), 400, 200, 1) + f'<polygon points="360,210 440,150 640,420 160,420" fill="#ffe27a" opacity=".25"/>'
b += g(path('M-80,0 Q0,-90 80,0Z', '#fff') + dot(-30, -30, 0), 230, 420, 1) + g(path('M-70,0 L-40,-55 L10,-70 L60,-40 L80,0Z', '#2a2a30'), 570, 420, 1)
put(S4, 'term.17', b + T(230, 470, 'snow: bright', 's') + T(570, 470, 'coal: dark', 's') + T(400, 560, 'same lamp, different amounts sent back', 's') )
# term.18 black and white cloth
b = sun(400, 100, 34) + rect(110, 380, 240, 40, '#222', 5) + rect(450, 380, 240, 40, '#fff', 5) + T(230, 470, 'black cloth', 's') + T(570, 470, 'white cloth', 's')
for x in (160, 230, 300): b += ray(x + 100, 190, x, 372, '#f2a516', 5)
for x in (500, 570, 640): b += ray(x - 60, 200, x, 372, '#f2a516', 5)
for x in (500, 570, 640): b += ray(x, 372, x + 70, 230, '#f2a516', 4)
put(S4, 'term.18', b + T(400, 560, 'black takes in most light; white bounces most back', 's'))
# term.19 earthshine
b = circ(400, 300, 130, '#4a5070') + '<path d="M400,170 A130,130 0 0 1 400,430 A100,130 0 0 0 400,170Z" fill="#fff6e0"/>' + f'<circle cx="400" cy="300" r="130" fill="none" stroke="{INK}" stroke-width="4"/>' + f'<ellipse cx="350" cy="300" rx="70" ry="110" fill="#8b93b8" opacity=".25"/>'
put(S4, 'term.19', b + T(400, 90, 'a crescent Moon with a faint glow on its dark part', 's') + T(400, 500, 'the glow is light that bounced off the Earth', 's'), NIGHT)
# term.20 ball with shadow cone
b = beam(60, 300, 60, 300, 0, 0) + sun(100, 300, 36) + circ(300, 300, 50, '#c9ced8') + f'<polygon points="300,250 760,285 760,315 300,350" fill="#16204a" opacity=".85"/>' + circ(300, 300, 50, '#c9ced8')
b += ''.join(thin(150, 300 + k * 14, 255, 300 + k * 40, '#f2a516', 3) for k in (-1, 0, 1))
put(S4, 'term.20', b + T(560, 380, 'shadow behind the ball', 's') + T(400, 90, 'light from the left, shadow to the right', 's') + T(400, 560, 'a cone of shadow', 's'), '#fff1c9')
# term.21 lunar eclipse line
b = sun(100, 300, 40) + earth(400, 300, 50) + f'<polygon points="400,250 700,262 700,338 400,350" fill="#16204a" opacity=".5"/>' + moon(660, 300, 32, '#7a5a5a') 
b += ray(160, 300, 345, 300, '#f2a516', 5)
put(S4, 'term.21', b + T(100, 380, 'Sun', 's') + T(400, 400, 'Earth', 's') + T(660, 380, 'Moon in shadow', 's') + T(400, 90, 'the Earth blocks sunlight from the Moon', 's') + T(400, 560, 'a lunar eclipse', 's'), '#2a2f58')
# term.22 crater
b = path('M-10,380 L170,380 Q220,340 270,372 Q400,530 530,372 Q580,340 630,380 L810,380 V610 H-10Z', '#9a9aa8') + path('M270,372 Q400,530 530,372 Q400,470 270,372Z', '#82828f')
put(S4, 'term.22', b + T(220, 320, 'raised rim', 's') + T(400, 440, 'hollow', 's') + T(400, 570, 'a round hollow with a raised rim: a crater', 's') + stars(20, 5), '#14183a')
# term.24 stone with wavy lines
b = path('M240,460 Q250,380 330,360 Q430,340 520,380 Q570,430 560,460Z', '#8f8f98') + ''.join(wl([(300 + k * 70 + 10 * math.sin(j / 3), 340 - j * 4) for j in range(30)], '#e8593b', 4) for k in range(4)) + sun(660, 110, 34) + ray(620, 140, 500, 330, '#f2a516', 5)
put(S4, 'term.24', b + T(400, 540, 'a warm stone gives out heat, as infrared light', 's') + T(150, 200, 'heat rises', 's'), '#d9f0fb')
# term.26 solar panel
b = f'<polygon points="260,360 560,360 600,230 300,230" fill="#2c3f8c" stroke="{INK}" stroke-width="5"/>' + ''.join(thin(260 + 40 * k * .87 + 0, 360 - 0, 300 + 40 * k * .87, 230, '#7ec4ee', 2) for k in range(1, 8)) + ''.join(thin(280 + k * 0, 295, 580, 295, '#7ec4ee', 2) for k in range(1))
b += thin(410, 360, 360, 470, STEEL, 8) + thin(470, 360, 520, 470, STEEL, 8) + path('M420,420 C500,500 600,420 690,500', 'none', 4) + sun(130, 110, 36)
put(S4, 'term.26', b + T(400, 570, 'a flat dark panel tilted to the sky, with a wire', 's') + T(400, 190, 'solar panel', 's'), '#d9f0fb')
# term.27 bulb lit from panel
b = f'<polygon points="90,330 290,330 310,230 110,230" fill="#2c3f8c" stroke="{INK}" stroke-width="5"/>' + thin(200, 330, 200, 400, STEEL, 6) + path('M200,400 H520 V330', 'none', 4) + bulb(520, 280, 1.5) + sun(110, 110, 30)
put(S4, 'term.27', b + T(200, 450, 'solar panel', 's') + T(520, 450, 'bulb lit by the wire', 's') + T(400, 560, 'sunlight becomes electricity, then light again', 's'), '#d9f0fb')
# term.25 gas round planet, heat trapped
b = circ(400, 560, 180, '#d9a066') + f'<path d="M210,500 A200,200 0 0 1 590,500" fill="none" stroke="#bfe3f5" stroke-width="40" opacity=".7"/>' + ''.join(circ(250 + k * 50 + (k % 2) * 12, 420 - abs(k - 3) * 10 + (k % 3) * 12, 8, '#bfe3f5') for k in range(7))
b += ''.join(ray(150 + k * 100, 380, 150 + k * 100, 460, '#e8593b', 5) for k in range(0, 0)) + ray(360, 520, 360, 450, '#e8593b', 5) + ray(440, 520, 440, 450, '#e8593b', 5)
put(S4, 'term.25', b + T(400, 90, 'gas particles hold heat near a planet', 't') + T(400, 200, 'heat arrows are held back by the gas', 's') + stars(15, 8), NIGHT)
# term.28 lunar lander four legs
b = rect(0, 480, 800, 120, '#9a9aa8', 0) + path('M330,330 L470,330 L490,420 L310,420Z', '#e8c34a') + rect(360, 270, 80, 60, '#c9ced8', 8) + ''.join(thin(330 + k * 140, 420, 280 + k * 240, 490, INK, 6) for k in (0, 1)) + ''.join(thin(350 + k * 100, 420, 320 + k * 160, 490, INK, 6) for k in (0, 1)) + ''.join(thin(x - 30, 490, x + 30, 490, INK, 8) for x in (280, 520))
put(S4, 'term.28', b + stars(30, 4) + T(400, 150, 'a lander with four legs', 't') + T(400, 570, 'standing on the Moon', 's'), '#14183a')
# term.29 rover
b = rect(0, 450, 800, 150, '#c9a27a', 0) + ''.join(path(f'M{x},470 l40,-30 l50,30z', '#a9794a') for x in (80, 610)) + rect(300, 350, 200, 60, '#c9ced8', 8) + ''.join(circ(x, 440, 28, '#2c3359') + circ(x, 440, 10, '#8f94a6') for x in (320, 400, 480)) + thin(400, 350, 400, 290, INK, 6) + rect(370, 250, 60, 40, '#5b6275', 6) + circ(400, 270, 10, '#9fd6f3') + f'<polygon points="330,350 470,350 450,320 350,320" fill="#2c3f8c" stroke="{INK}" stroke-width="4"/>'
put(S4, 'term.29', b + T(400, 120, 'a small rover with a camera', 't') + T(400, 560, 'on a rocky plain', 's'), '#d9f0fb')
# term.30 spacecraft panels and dish
b = rect(340, 260, 120, 100, '#e8c34a', 8) + rect(60, 280, 260, 60, '#2c3f8c', 4) + rect(480, 280, 260, 60, '#2c3f8c', 4) + ''.join(thin(60 + k * 65, 280, 60 + k * 65, 340, '#7ec4ee', 2) for k in range(1, 4)) + ''.join(thin(480 + k * 65, 280, 480 + k * 65, 340, '#7ec4ee', 2) for k in range(1, 4)) + path('M360,260 Q400,150 440,260Z', '#c9ced8') + thin(400, 200, 400, 150, INK, 5) + circ(400, 148, 8, RED)
put(S4, 'term.30', b + stars(25, 6) + T(400, 440, 'two solar panels and a dish', 's') + T(400, 80, 'a spacecraft', 't'), NIGHT)
# term.31 mirror pushed by sunlight
b = sun(110, 300, 40) + ''.join(ray(180, 300 + k * 50, 450, 300 + k * 50, '#f2a516', 5) for k in (-2, -1, 0, 1, 2)) + rect(460, 170, 24, 260, '#bfe3f5', 4) + ray(520, 300, 640, 300, RED, 6)
put(S4, 'term.31', b + T(500, 470, 'mirror', 's') + T(580, 330, 'pushed', 's') + T(400, 540, 'sunlight pushes very gently on a mirror', 's'), NIGHT)
# term.32 solar sail
b = f'<polygon points="200,100 600,100 600,500 200,500" fill="#dfe6ee" stroke="{INK}" stroke-width="5"/><polygon points="200,100 600,100 600,500 200,500" fill="none"/>' + thin(200, 100, 600, 500, '#b5bcc9', 2) + thin(600, 100, 200, 500, '#b5bcc9', 2) + rect(385, 285, 30, 30, '#e8c34a', 4)
b += ''.join(ray(40, 150 + k * 100, 190, 150 + k * 100, '#f2a516', 4) for k in range(4))
put(S4, 'term.32', b + T(400, 560, 'a small craft with a huge, thin sail', 's') + T(400, 60, 'pushed by sunlight', 't'), NIGHT)
# term.33 spectrum band
cols = ['#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#4a4ac0', '#8a5bd0']
b = ''.join(f'<rect x="{80+i*93}" y="230" width="94" height="140" fill="{c}"/>' for i, c in enumerate(cols)) + f'<rect x="80" y="230" width="651" height="140" fill="none" stroke="{INK}" stroke-width="5"/>' + T(100, 410, 'red', 's', 'start') + T(710, 410, 'violet', 's', 'end')
put(S4, 'term.33', b + T(400, 140, 'a band of colours: white light spread out', 't') + T(400, 500, 'red, orange, yellow, green, blue, indigo, violet', 's'))
# term.35 aurora
b = rect(0, 450, 800, 150, '#e8f0f5', 0) + ''.join(path(f'M{x},470 l25,-40 l25,40z', '#2c5a3a') for x in (80, 300, 620, 700)) + ''.join(f'<path d="M{80+k*45},430 Q{150+k*45},{250-k%3*40} {80+k*45+30},80" fill="none" stroke="{"#4ad07a" if k%3 else "#e0506a"}" stroke-width="28" opacity=".5" stroke-linecap="round"/>' for k in range(0, 15))
put(S4, 'term.35', stars(35, 2) + b + T(400, 560, 'green and red curtains of light above the snow', 's'), '#0e1236')
# term.36 milky way arch
b = f'<path d="M-20,460 Q400,40 820,460" fill="none" stroke="#c9cfee" stroke-width="90" opacity=".45"/>' + f'<path d="M-20,460 Q400,40 820,460" fill="none" stroke="#f0ecff" stroke-width="30" opacity=".5"/>' + stars(70, 3) + rect(-10, 470, 820, 140, '#16203a', 0) + ''.join(path(f'M{x},480 l20,-50 l20,50z', '#0b1226') for x in (120, 300, 520, 680))
put(S4, 'term.36', b + T(400, 560, 'a pale band of stars over a dark horizon', 's'), '#0e1236')
# term.37 coral with fish
def coral(x, y, s, c):
    b = ''
    def br(x0, y0, ang, ln, depth):
        nonlocal b
        x1, y1 = x0 + math.sin(math.radians(ang)) * ln, y0 - math.cos(math.radians(ang)) * ln
        b += f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{c}" stroke-width="{4 + depth * 5}" stroke-linecap="round"/>'
        if depth > 0:
            br(x1, y1, ang - 28, ln * .72, depth - 1); br(x1, y1, ang + 28, ln * .72, depth - 1)
            if depth > 1: br((x0 + x1) / 2, (y0 + y1) / 2, ang + 45, ln * .5, depth - 2)
    br(x, y, 0, s, 3)
    return b
b = rect(-10, 500, 820, 120, '#e8d29a', 0) + coral(300, 510, 120, '#f08a6a') + coral(480, 510, 100, '#f4a6b8') + coral(640, 520, 70, '#f08a6a')
b += ''.join(f'<path d="M{x},{y} q30,-18 60,0 q-30,18 -60,0z M{x+60},{y} l16,-12 v24z" fill="#f6a623" stroke="{INK}" stroke-width="3"/><circle cx="{x+12}" cy="{y-2}" r="3" fill="{INK}"/>' for x, y in ((100, 250), (560, 200), (150, 400)))
put(S4, 'term.37', b + T(400, 575, 'a branching coral on a reef, with small fish', 's'), '#7ec4ee')
# term.38 small round world far from Sun
b = circ(80, 300, 40, '#ffd84a') + dashed([(130, 300), (600, 300)], '#8d94c4', 3) + circ(640, 300, 24, '#9fb8d8') + T(640, 360, 'a small, far world', 's') + T(80, 370, 'Sun', 's')
put(S4, 'term.38', b + stars(25, 9) + T(400, 100, 'very far from the Sun', 't'), NIGHT)
# term.39 long beam across star map
b = stars(60, 5) + ''.join(wl([(100, 300), (250, 230), (350, 280), (450, 200), (560, 250), (700, 170)], '#4a5090', 2)) + beam(20, 360, 780, 330, 8, 8, '#ffe27a', .85) + ''.join(circ(x, y, 7, '#fff6e0') for x, y in ((100, 300), (250, 230), (350, 280), (450, 200), (560, 250), (700, 170)))
put(S4, 'term.39', b + T(400, 530, 'light takes years to cross the gaps between stars', 's') + T(400, 80, 'a long beam across a star map', 't'), NIGHT)
# term.40 balance small and large ball
b = thin(400, 240, 400, 500, INK, 8) + rect(340, 500, 120, 20, '#5b6275', 6) + thin(160, 200, 640, 280, INK, 8) + circ(400, 240, 10, INK)
b += thin(160, 200, 120, 330, INK, 3) + thin(160, 200, 200, 330, INK, 3) + thin(640, 280, 590, 410, INK, 3) + thin(640, 280, 690, 410, INK, 3)
b += f'<path d="M110,330 H210 Q200,370 160,370 Q120,370 110,330Z" fill="#c9ced8" stroke="{INK}" stroke-width="4"/>' + f'<path d="M580,410 H700 Q690,450 640,450 Q590,450 580,410Z" fill="#c9ced8" stroke="{INK}" stroke-width="4"/>' + circ(160, 310, 20, '#f6c744') + circ(640, 360, 50, '#e8593b')
put(S4, 'term.40', b + T(160, 420, 'small ball', 's') + T(640, 500, 'very large ball', 's') + T(400, 100, 'a small ball and a very large ball', 't') + T(400, 570, 'the big one has much more stuff in it', 's'))
# term.41 atom
b = circ(400, 300, 20, RED) + f'<ellipse cx="400" cy="300" rx="160" ry="60" fill="none" stroke="{INK}" stroke-width="3"/><ellipse cx="400" cy="300" rx="160" ry="60" fill="none" stroke="{INK}" stroke-width="3" transform="rotate(60 400 300)"/><ellipse cx="400" cy="300" rx="160" ry="60" fill="none" stroke="{INK}" stroke-width="3" transform="rotate(120 400 300)"/>' + circ(560, 300, 11, YEL) + circ(320, 162, 11, YEL) + circ(320, 438, 11, YEL)
put(S4, 'term.41', b + T(400, 90, 'a tiny centre, with dots moving round it', 't') + T(400, 540, 'an atom, drawn bigger than life', 's'))
# term.42 clock beside beam crossing a gap
b = clock(160, 300, 90, .2) + T(160, 430, 'a very short time', 's') + rect(300, 250, 440, 100, '#e9eef7', 6) + f'<rect x="420" y="250" width="200" height="100" fill="#14183a"/>' + beam(300, 300, 740, 300, 10, 10, '#ffe27a', .9) + T(520, 390, 'a gap', 's') + T(520, 230, 'a beam crossing a gap', 's')
put(S4, 'term.42', b + T(400, 540, 'light crosses the gap in a tiny fraction of a second', 's'))
# term.43 spoon falling
b = g(f'<ellipse cx="0" cy="0" rx="34" ry="46" fill="#c9ced8" stroke="{INK}" stroke-width="4"/><rect x="-7" y="44" width="14" height="150" fill="#c9ced8" stroke="{INK}" stroke-width="4" rx="6"/>', 400, 200, 1, 15) + ray(400, 300, 400, 470, RED, 8) + rect(250, 500, 300, 30, '#a9794a', 4)
put(S4, 'term.43', b + T(400, 90, 'a spoon falls to the floor', 't') + T(520, 400, 'gravity pulls down', 's', 'start') + T(400, 570, 'floor', 's'))
# term.45 thin red beam in dark room
put(S4, 'term.45', torch(110, 330, 0, .9) + beam(180, 330, 790, 330, 4, 4, '#ff3b2b', .9) + rect(-10, 470, 820, 140, '#2c3359', 0) + T(400, 530, 'a thin red beam crosses a dark room', 's') + T(400, 130, 'a dark room', 't'), NIGHT)
# ---- space expl ----
# expl.0 sun and 8 planets lit on sun side
b = circ(10, 300, 70, '#ffd84a')
xs = [140, 210, 285, 365, 460, 570, 660, 740]
for (nm, c, r), x in zip(PLN, xs): b += ball(x, 300, min(r, 34) * (1.1 if r > 20 else 1.3), True, c, '#3a3f5c')
b += ''.join(thin(90, 300 + k * 36, 105, 300 + k * 50, '#f2a516', 3) for k in range(-3, 4)) if False else ''
put(S4, 'expl.0', b + T(400, 90, 'every planet is lit on the side facing the Sun', 's') + T(400, 520, 'the far side is in darkness', 's') + ''.join(ray(100, 300, 118, 300, '#f2a516', 3, False) for _ in range(1)), NIGHT)
# expl.2 dandelion sun, earth catches one ray
b = circ(250, 300, 60, '#ffd84a') + ''.join(thin(250 + math.cos(a) * 66, 300 + math.sin(a) * 66, 250 + math.cos(a) * 200, 300 + math.sin(a) * 200, '#f2a516', 3) for a in [k * math.pi / 18 for k in range(36)])
b += circ(680, 300, 7, '#4aa3df') + thin(310, 300, 672, 300, '#ffe27a', 5)
put(S4, 'expl.2', b + T(680, 340, 'Earth', 's') + T(400, 90, 'the Sun sends light in every direction', 't') + T(400, 540, 'Earth catches only a tiny part', 's'), NIGHT)
# expl.4 planets with sun symbols sized to sunlight strength
b = circ(40, 400, 50, '#ffd84a')
for (nm, c, r), x, k in zip(PLN, [135, 210, 285, 360, 445, 530, 620, 710], (46, 32, 28, 20, 8, 5, 3, 2)):
    b += circ(x, 400, min(r, 24) * .7 + 4, c) + sun(x, 220, k * .8) if k > 8 else circ(x, 400, min(r, 24) * .7 + 4, c) + circ(x, 220, max(k, 2) * .8, '#ffd84a')
put(S4, 'expl.4', b + T(400, 80, 'sunlight is weaker for far planets', 't') + T(100, 520, 'near: strong', 's') + T(700, 520, 'far: faint', 's') + T(400, 570, 'small sun above each planet = strength there', 's'), NIGHT)
# expl.5 light travel time Sun to each planet
b = circ(40, 300, 36, '#ffd84a') + thin(80, 300, 760, 300, '#ffe27a', 4)
tm = ['3 min', '6 min', '8 min', '13 min', '43 min', '1h 20m', '2h 40m', '4h 10m']
for k, ((nm, c, r), x) in enumerate(zip(PLN, [120, 195, 270, 345, 420, 505, 600, 700])):
    y = 300
    b += circ(x, y, min(r, 22) * .6 + 4, c) + clock(x, 200 if k % 2 == 0 else 410, 26, [.05, .1, .13, .2, .45, .6, .8, .95][k]) + T(x, (150 if k % 2 == 0 else 470), tm[k], 's') + thin(x, 230 if k % 2 == 0 else 384, x, 300 - (min(r, 22) * .6 + 4) if k % 2 == 0 else 300 + min(r, 22) * .6 + 4, GREY, 2)
put(S4, 'expl.5', b + T(400, 70, 'how long sunlight takes to arrive', 't') + T(400, 560, 'Earth: 8 minutes; Neptune: over 4 hours', 's'), NIGHT)
# expl.6 four balls
b = circ(50, 300, 60, '#ffd84a')
for x, r in ((230, 22), (360, 50), (520, 36), (680, 62)): b += ball(x, 300, r, True, '#fff6e0', '#3a3f5c')
b += T(400, 90, 'bright on the side facing the Sun', 't') + T(400, 520, 'dark on the side facing away', 's') + T(400, 560, 'near or far, big or small: the same', 's')
put(S4, 'expl.6', b, NIGHT)
# expl.8 five discs with share bars
b = ''
for x, nm, c, pc in ((110, 'snow', '#fff', 80), (260, 'Venus', '#f0d28a', 77), (410, 'Earth', '#4aa3df', 30), (560, 'Moon', '#cfd3d9', 12), (700, 'coal', '#2a2a30', 4)):
    b += circ(x, 190, 52, c) + rect(x - 30, 440 - pc * 2.2, 60, pc * 2.2, '#f6c744', 3) + T(x, 490, nm, 's') + T(x, 420 - pc * 2.2, f'{pc}', 's')
b += thin(60, 440, 750, 440, INK, 3)
put(S4, 'expl.8', b + T(400, 70, 'share of light sent back out of 100', 't') + T(400, 560, 'snow sends most back; coal sends very little', 's'), '#fff1c9')
# expl.12 earthshine
b = sun(80, 300, 36) + earth(380, 300, 70) + f'<path d="M380,230 A70,70 0 0 1 380,370 Z" fill="#16204a" opacity=".6"/>' + moon(680, 160, 40, '#4a5070') + '<path d="M680,120 A40,40 0 0 1 680,200 A28,40 0 0 0 680,120Z" fill="#fff6e0"/>'
b += ray(120, 300, 305, 300, '#f2a516', 4) + ray(360, 235, 640, 170, '#f2a516', 4) + ray(660, 200, 425, 362, '#8d94c4', 3)
b += g(path('M-24,0 Q0,-18 24,0 Q0,18 -24,0Z', '#fff') + circ(0, 0, 7, INK), 415, 380, 1)
put(S4, 'expl.12', b + T(120, 380, 'sunlight', 's') + T(560, 150, 'Earth lights the dark part', 's') + T(400, 470, 'an eye on the night side sees it', 's') + T(400, 70, 'the glow on the dark Moon: Earth-light', 't'), NIGHT)
# expl.13 shadow cones
b = circ(50, 300, 60, '#ffd84a') + circ(300, 300, 28, '#4aa3df') + f'<polygon points="300,272 760,288 760,312 300,328" fill="#0a0e24" opacity=".8"/>' + moon(480, 300, 9) + circ(560, 300, 62, '#d9a066') + f'<polygon points="560,238 780,270 780,330 560,362" fill="#0a0e24" opacity=".8"/>' if False else circ(50, 300, 60, '#ffd84a') + f'<polygon points="260,278 520,292 520,308 260,322" fill="#0a0e24" opacity=".85"/>' + circ(260, 300, 22, '#4aa3df') + moon(440, 300, 7) + f'<polygon points="550,255 790,285 790,315 550,345" fill="#0a0e24" opacity=".85"/>' + circ(550, 300, 46, '#d9a066') + circ(700, 300, 6, '#cfd3d9')
put(S4, 'expl.13', b + T(260, 360, 'Earth', 's') + T(550, 380, 'Jupiter', 's') + T(440, 270, 'Moon', 's') + T(400, 80, 'every planet trails a long dark shadow', 't') + T(400, 530, 'a moon inside the shadow loses the sunlight', 's'), NIGHT)
# expl.14 Mercury and Venus
b = ball(190, 280, 80, True, '#d9c9b0', '#3d5a8a') + thin(350, 190, 350, 370, INK, 6) if False else ball(200, 270, 80, True, '#e0b98a', '#9fc4e0')
b += circ(580, 270, 80, '#f0d28a') + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="55" ry="16" fill="#fff6e0" opacity=".6"/>' for x, y in ((560, 235), (610, 275), (570, 310)))
put(S4, 'expl.14', b + T(200, 395, 'Mercury', 't') + T(200, 430, 'day side very hot,', 's') + T(200, 458, 'night side frozen', 's') + T(580, 395, 'Venus', 't') + T(580, 430, 'hot all round,', 's') + T(580, 458, 'under thick cloud', 's') + T(400, 70, 'two worlds, two kinds of heat', 't'), NIGHT)
# expl.20 sun from further away
b = ''
for i, (r, lab) in enumerate(((60, 'a disc'), (18, 'a dazzling point'), (6, 'a bright star'), (2.5, 'one of many'))):
    x = 100 + i * 200
    b += rect(x - 90, 180, 180, 220, '#0e1236', 8) + circ(x, 290, r, '#ffd84a') + T(x, 440, lab, 's')
    if i == 3: b += ''.join(circ(x - 75 + (k * 37) % 150, 200 + (k * 53) % 190, 1.8, '#fff6e0') for k in range(30))
    if i == 2: b += ''.join(circ(x - 75 + (k * 37) % 150, 200 + (k * 53) % 190, 1.5, '#fff6e0') for k in range(6))
put(S4, 'expl.20', b + T(400, 90, 'the Sun seen from further and further away', 't') + T(400, 530, 'from far enough it is just one small star', 's'))
# story.3 Earth over the Moon plain
b = stars(40, 1) + earth(400, 200, 110) + path('M-10,600 L-10,430 Q200,400 400,430 T810,420 L810,600Z', '#9a9aa8') + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*.3}" fill="#82828f"/>' for x, y, w in ((150, 500, 60), (450, 520, 80), (650, 480, 50)))
b += f'<path d="M400,90 A110,110 0 0 1 510,200 A110,110 0 0 1 400,310 A110,110 0 0 0 400,90Z" fill="#fff" opacity=".0"/>'
put(S4, 'story.3', b + T(400, 580, 'Earth in the black sky, seen from the Moon', 's'), '#05060f')

# ============ LIVING LIGHT L4 ============
def firefly(x, y, s=1, glow=True, rot=0):
    b = (circ(-34, 6, 38, '#ffe27a') if False else '') + (f'<ellipse cx="-40" cy="6" rx="46" ry="32" fill="#ffe27a" opacity=".35"/>' if glow else '')
    b += el(0, 0, 42, 18, '#4a3a2a') + el(-36, 6, 22, 15, '#ffe27a') + el(40, -2, 18, 14, '#2a2218') + el(-2, -14, 34, 10, '#c9ced8', -25) + thin(48, -10, 70, -34, INK, 3) + thin(48, -8, 76, -22, INK, 3)
    b += ''.join(thin(-8 + k * 14, 14, -14 + k * 14, 34, INK, 3) for k in range(3))
    return g(b, x, y, s, rot)
# term.0
b = path('M0,470 Q250,380 520,450 T800,420 V600 H0Z', '#1f4a2a') + path('M140,480 Q230,300 360,360 Q250,400 160,500Z', '#2f7a3a') + path('M420,500 Q560,360 700,440 Q560,430 440,520Z', '#2f7a3a') + stars(0)
b += firefly(300, 330, 2.0, True, -8)
put(V4, 'term.0', b + T(400, 90, 'a firefly with a glowing lantern', 't') + T(400, 560, 'the lantern is at the end of the body', 's'), '#101a38')
# term.1 glowing molecule inside lantern cell
b = f'<ellipse cx="400" cy="300" rx="320" ry="200" fill="#c9e8b0" stroke="{INK}" stroke-width="5"/>' + circ(400, 300, 12, '#fff') if False else f'<ellipse cx="400" cy="300" rx="320" ry="210" fill="#d6ecb8" stroke="{INK}" stroke-width="5"/>'
b += circ(500, 330, 36, '#9bd36b') if False else ''
b += circ(380, 300, 34, '#ffe27a') + circ(430, 270, 24, '#f6c744') + circ(350, 345, 22, '#f28c28') + circ(425, 335, 18, '#e8593b') + thin(380, 300, 430, 270, INK, 4) + thin(380, 300, 350, 345, INK, 4) + thin(400, 320, 425, 335, INK, 4)
b += ''.join(thin(380 + math.cos(a) * 80, 300 + math.sin(a) * 80, 380 + math.cos(a) * 110, 300 + math.sin(a) * 110, '#f2a516', 4) for a in [k * math.pi / 5 for k in range(10)])
put(V4, 'term.1', b + T(400, 85, 'inside a lantern cell', 't') + T(400, 560, 'a small molecule that can glow, drawn as coloured balls', 's'))
# term.3 enzyme with groove
b = path('M180,380 C120,260 200,150 330,160 C430,168 440,230 520,220 C640,210 700,300 640,400 C590,480 450,500 330,470 C250,450 220,430 180,380Z', '#9bd36b') + path('M330,230 Q380,320 330,390 Q420,360 480,300 Q420,330 330,230Z', CREAM)
b += circ(560, 150, 20, '#f2a516') if False else ''
b += g(path('M-24,-14 L24,-14 L24,14 L-24,14Z', '#f2a516'), 400, 250, 1, 20) + path('M550,120 l60,0 l0,40 l-60,0Z', '#f2a516') if False else ''
b += path('M330,235 Q370,300 335,380 Q395,350 450,300', 'none', 3, INK) if False else ''
b += g(poly([(-30, -16), (30, -16), (30, 16), (-30, 16)], '#f2a516'), 150, 90, 1, 10) + ray(190, 120, 345, 250, INK, 4) + circ(640, 120, 18, '#e8593b') + circ(690, 160, 14, '#4aa3df') + ray(480, 250, 600, 150, INK, 3)
put(V4, 'term.3', b + T(150, 60, 'small molecule', 's') + T(500, 535, 'enzyme with a groove', 's') + T(660, 85, 'two smaller pieces', 's') + T(400, 575, 'the molecule fits the groove, then splits in two', 's'))
# term.4 cell with ATP coins
b = f'<rect x="60" y="150" width="680" height="320" rx="40" fill="#d6ecb8" stroke="{INK}" stroke-width="5"/>' + rect(110, 280, 120, 100, '#c9ced8', 8) + T(170, 340, 'power', 's') + circ(640, 330, 55, '#ffe27a') + T(640, 410, 'lantern', 's')
for k in range(3): b += circ(290 + k * 90, 300 + (k % 2) * 40, 28, '#f6c744') + T(290 + k * 90, 309 + (k % 2) * 40, 'ATP', 's')
b += ray(250, 330, 280, 330, INK, 3, False)
put(V4, 'term.4', b + T(400, 110, 'ATP: tiny energy coins carried round the cell', 's') + T(400, 540, 'from the power station to the lantern', 's'))
# term.5 glow stick and firefly
b = g(rect(-20, -90, 40, 180, '#7ae27a', 18) + rect(-20, -90, 40, 24, '#4aa14a', 10), 200, 320, 1, 40) + ''.join(thin(200 + math.cos(a) * 100, 320 + math.sin(a) * 100, 200 + math.cos(a) * 125, 320 + math.sin(a) * 125, '#b8ffb8', 5) for a in [k * math.pi / 4 for k in range(8)])
b += firefly(580, 330, 1.5, True, -10) + f'<path d="M370,420 Q400,470 440,420 Q480,470 520,420" fill="none" stroke="{INK}" stroke-width="4"/>' if False else firefly(580, 330, 1.5, True, -10)
put(V4, 'term.5', b + T(200, 460, 'glow stick', 's') + T(580, 460, 'firefly', 's') + T(400, 540, 'both: light from a chemical reaction', 't'), '#16204a')
# term.6 highlighter under purple torch
b = rect(100, 340, 600, 150, '#fff', 4) + path('M130,400 H620', 'none', 22, '#d5ff4a') + torch(150, 150, 25, .8) + f'<polygon points="200,170 280,150 520,390 440,410" fill="#a070e0" opacity=".35"/>'
put(V4, 'term.6', b + T(400, 540, 'a highlighter line glows yellow-green under a purple torch', 's') + T(400, 80, 'a glow from ultraviolet-rich light', 's') if False else b + T(400, 540, 'a highlighter line glows yellow-green under a purple torch', 's'), '#20163a')
# term.7 glow in the dark star
b = rect(0, 0, 800, 600, '#101428', 0) + circ(400, 300, 150, '#4aff7a') if False else circ(400, 300, 150, '#1b3a2a')
poly5 = [(400 + math.sin(math.radians(k * 36)) * (r), 300 - math.cos(math.radians(k * 36)) * r) for k, r in zip(range(10), (110, 45) * 5)]
b = f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in poly5)}" fill="#b8ffb0" opacity=".25" transform="translate(400 300) scale(1.5) translate(-400 -300)"/>' + poly(poly5, '#d6ffc0')
put(V4, 'term.7', b + T(400, 540, 'a glow-in-the-dark star on a dark ceiling', 's') + T(400, 90, 'a faint green halo', 's'), '#101428')
# term.8 colour strip with UV
cols = ['#e8593b', '#f28c28', '#f6c744', '#7ab648', '#4aa3df', '#4a4ac0', '#8a5bd0']
b = ''.join(f'<rect x="{60+i*80}" y="230" width="80" height="140" fill="{c}"/>' for i, c in enumerate(cols)) + f'<rect x="620" y="230" width="120" height="140" fill="#e8dcff"/>' + ''.join(thin(626 + k * 16, 366, 640 + k * 16, 234, '#8a5bd0', 3) for k in range(0, 6)) + f'<rect x="60" y="230" width="680" height="140" fill="none" stroke="{INK}" stroke-width="5"/>'
put(V4, 'term.8', b + T(100, 410, 'red', 's', 'start') + T(600, 410, 'violet', 's', 'end') + T(690, 440, 'ultraviolet', 's') + T(400, 150, 'colours of light, and ultraviolet beyond violet', 't') + T(690, 470, '(we cannot see it)', 's'))
# term.9 long red and short blue wave with distance marked
b = wl(sine(60, 190, 680, 40, 340, -math.pi / 2, 3), RED, 6) + thin(60, 120, 400, 120, INK, 3) + thin(60, 108, 60, 132) + thin(400, 108, 400, 132) + T(230, 100, 'peak to peak', 's') + wl(sine(60, 440, 680, 40, 85, -math.pi / 2, 3), BLUE, 6) + thin(60, 380, 145, 380, INK, 3) + thin(60, 368, 60, 392) + thin(145, 368, 145, 392) + T(110, 360, 'peak to peak', 's')
put(V4, 'term.9', b + T(400, 280, 'long, slow wave: red light', 's') + T(400, 540, 'short, quick wave: blue light', 's'))
# term.10 eye side view with retina
b = eye_scene() + ray(80, 300, 205, 300, '#f2a516', 6) + ray(80, 255, 205, 285, '#f2a516', 4) + ray(80, 345, 205, 315, '#f2a516', 4)
b += thin(560, 120, 600, 95, INK, 3) + T(600, 80, 'retina', 's', 'start') + thin(260, 215, 235, 170, INK, 3) + T(235, 150, 'pupil', 's', 'end') + T(150, 440, 'light in', 's')
put(V4, 'term.10', b + T(400, 560, 'light enters through the pupil and reaches the retina', 's') + T(400, 70, 'inside the eye', 't'))
# term.11 rod cell
b = f'<path d="M340,120 H460 V250 Q460,270 440,275 V440 Q440,470 400,470 Q360,470 360,440 V275 Q340,270 340,250Z" fill="#cfd6e6" stroke="{INK}" stroke-width="5"/>' + rect(340, 120, 120, 150, '#a9b9e0', 10) + ''.join(thin(345, 140 + k * 22, 455, 140 + k * 22, INK, 2) for k in range(6)) + circ(400, 430, 26, '#e8c9ff')
b += ray(300, 40, 390, 118, '#f2a516', 6) + ''.join(thin(420 + k * 18, 108, 440 + k * 18, 92, '#ffe27a', 4) for k in range(3))
put(V4, 'term.11', b + T(200, 200, 'rod cell', 't') + T(560, 200, 'light hits its tip', 's', 'start') + T(400, 540, 'a thin rod-shaped cell in the retina', 's'))
# term.12 cones red green blue
b = ''
for x, c, lab in ((200, '#e8593b', 'red'), (400, '#4ad07a', 'green'), (600, '#4aa3df', 'blue')):
    b += path(f'M{x-18},170 L{x+18},170 L{x+50},330 Q{x},350 {x-50},330Z', c) + rect(x - 28, 330, 56, 100, '#dcd4cf', 12) + circ(x, 450, 22, '#e8c9ff') + T(x, 510, lab, 's')
put(V4, 'term.12', b + T(400, 90, 'cone cells: three kinds', 't') + T(400, 560, 'cones sense colour in bright light', 's'))
# term.13 purple molecule bending straight by light
b = f'<path d="M120,360 L220,360 L270,300 L360,300" fill="none" stroke="#8a5bd0" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>' + f'<path d="M120,360 L220,360 L270,300 L360,300" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
b += ray(240, 150, 270, 260, '#f2a516', 5) + ray(420, 330, 470, 330, INK, 5)
b += f'<path d="M520,360 L600,360 L690,360 L760,360" fill="none" stroke="#8a5bd0" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
put(V4, 'term.13', b + T(240, 410, 'bent', 's') + T(640, 410, 'straight', 's') + T(300, 120, 'a tiny packet of light', 's') + T(400, 540, 'a light packet straightens the molecule: the first step of seeing', 's'))
# term.14 dark room four stages
b = ''
shade = [.97, .8, .5, 0]
for i, a in enumerate(shade):
    x, y = 30 + (i % 2) * 380, 90 + (i // 2) * 250
    b += rect(x, y, 360, 220, '#2a2f58', 6) + f'<g opacity="{1-a:.2f}">' + rect(x + 40, y + 100, 150, 70, '#a9794a', 4) + rect(x + 200, y + 40, 60, 130, '#8f6b3a', 3) + rect(x + 280, y + 40, 60, 70, '#9fd6f3', 3) + '</g>' + f'<rect x="{x}" y="{y}" width="360" height="220" rx="6" fill="#05060f" opacity="{a*.92:.2f}"/>' + f'<rect x="{x}" y="{y}" width="360" height="220" rx="6" fill="none" stroke="{INK}" stroke-width="4"/>' + T(x + 180, y + 245, ['1', '2', '3', '4'][i] if False else ['at first: almost black', 'a minute later', 'later still', 'after 20 minutes'][i], 's') if False else ''
for i, a in enumerate((.95, .6, .3, 0)):
    x, y = 30 + (i % 2) * 380, 80 + (i // 2) * 250
    b += rect(x, y, 360, 200, '#3a4070', 6) + f'<g>' + rect(x + 40, y + 90, 150, 70, '#a9794a', 4) + rect(x + 210, y + 30, 50, 130, '#8f6b3a', 3) + rect(x + 280, y + 30, 60, 70, '#9fd6f3', 3) + '</g>'
    b += f'<rect x="{x}" y="{y}" width="360" height="200" rx="6" fill="#05060f" opacity="{a}"/>' + f'<rect x="{x}" y="{y}" width="360" height="200" rx="6" fill="none" stroke="{INK}" stroke-width="4"/>' + T(x + 180, y + 232, ['at first: almost black', 'a few minutes on', 'later still', 'after 20 minutes: table, door, window'][i], 's')
put(V4, 'term.14', b + T(400, 40, 'the same dark room, as the eyes get used to it', 's'))
# term.15 quorum sensing
b = ''
for cx, cy in ((130, 330), (200, 400), (260, 320)): b += el(cx, cy, 34, 15, '#9bd36b', 20)
b += ''.join(circ(150 + k * 26, 230 + (k % 3) * 24, 5, '#bfe3f5') for k in range(5))
for k in range(16): b += el(520 + (k % 4) * 55 + (k // 4) * 10, 300 + (k // 4) * 45, 24, 11, '#9bd36b', 15 * (k % 3))
b += f'<ellipse cx="610" cy="360" rx="160" ry="120" fill="#7ae2c0" opacity=".35"/>' + ''.join(circ(480 + (k * 53) % 260, 250 + (k * 37) % 200, 5, '#bfe3f5') for k in range(36))
put(V4, 'term.15', b + T(200, 480, 'few bacteria: thin cloud,', 's') + T(200, 508, 'no glow', 's') + T(610, 520, 'crowded: thick cloud, all glow', 's') + T(400, 80, 'bacteria tell each other how many there are', 's'))
# term.16 squid with glowing patch and bacteria inside
def squid_body(): return el(0, 0, 90, 55, '#e8a0b0') + ''.join(path(f'M{-60+k*30},45 q0,60 {(-1)**k*10},90', 'none', 9, '#e8a0b0') for k in range(5)) + dot(-30, -10, 8) + dot(30, -10, 8)
b = g(squid_body(), 250, 240, 1.3) + el(250, 320, 50, 18, '#ffe27a') + circ(520, 330, 120, '#14183a') + el(520, 330, 90, 60, '#ffe27a')
b += ''.join(el(480 + (k % 4) * 28, 305 + (k // 4) * 24, 9, 4, '#4ad07a', 20 * k) for k in range(12))
b += ray(300, 330, 410, 330, INK, 3)
put(V4, 'term.16', b + T(250, 130, 'squid', 's') + T(250, 410, 'glowing patch underneath', 's') + T(520, 480, 'tiny glowing bacteria inside', 's') + T(400, 560, 'the squid keeps bacteria that make light', 's'), '#1a3a6a')
# term.17 fish with glowing oval under eye
b = el(380, 300, 150, 80, '#6a7aa8') + path('M520,300 L620,230 L620,370Z', '#6a7aa8') + circ(280, 285, 20, '#fff') + circ(284, 285, 9, INK) + el(280, 330, 36, 16, '#bfffe0') + path('M236,338 Q280,312 322,338 Q280,320 236,338Z', '#14183a') + path('M400,230 L450,190 L470,235Z', '#6a7aa8')
b += ''.join(thin(280 + math.cos(a) * 48, 332 + math.sin(a) * 28, 280 + math.cos(a) * 66, 332 + math.sin(a) * 38, '#bfffe0', 3) for a in [k * math.pi / 5 for k in range(10)])
put(V4, 'term.17', b + T(280, 425, 'glowing oval under the eye', 's') + T(280, 455, 'with a flap of skin', 's') + T(400, 520, 'a fish that can cover or show its light', 's') + T(400, 90, 'a small deep-sea fish', 't'), '#0e1a3a')
# term.18 tree half lit half dark same moment
b = thin(400, 300, 400, 560, '#6b4a3a', 30) + circ(400, 220, 150, '#16301f') + f'<path d="M400,70 A150,150 0 0 1 400,370 Z" fill="#1f4a2a"/>' + circ(400, 220, 150, 'none')
_q = _r.Random(4)
for k in range(30): b += circ(_q.randint(415, 520), _q.randint(100, 330), 5, '#ffe27a')
b += f'<circle cx="400" cy="220" r="150" fill="none" stroke="#0a1020" stroke-width="4"/>' + thin(400, 70, 400, 370, '#ffe27a', 3)
put(V4, 'term.18', b + T(250, 440, 'half dark', 's') + T(560, 440, 'half lit', 's') + T(400, 560, 'the same moment: a tree flashing in time', 's') + T(400, 50, 'fireflies on one tree', 't'), '#0a1020')
# term.20 bulb heat vs light
b = bulb(300, 330, 2.2) + ray(420, 230, 580, 130, RED, 18) + ray(420, 300, 520, 300, '#f6c744', 7) + T(630, 120, 'heat', 't') + T(580, 345, 'light', 't') 
put(V4, 'term.20', b + T(400, 540, 'a bulb gives out mostly heat, a little light', 's') + T(400, 70, 'where the energy goes', 't'))
# ---- living expl ----
# expl.0 four ways of shining
b = ''
panels = ((30, 90, 'candle flame: burning'), (410, 90, 'firefly: living chemistry'), (30, 330, 'highlighter: re-sends light'), (410, 330, 'glow star: slow release'))
for x, y, lab in panels: b += rect(x, y, 360, 200, '#16204a', 8) + T(x + 180, y + 232, lab, 's')
b += rect(195, 210, 30, 60, '#fff3c4', 3) + fire(210, 210, 1.3) + firefly(590, 190, 1.0, True, -8) + path('M70,450 H300', 'none', 24, '#d5ff4a') + torch(110, 380, 25, .5) + poly([(590 + math.sin(math.radians(k * 36)) * r, 430 - math.cos(math.radians(k * 36)) * r) for k, r in zip(range(10), (60, 25) * 5)], '#b8ffb0')
put(V4, 'expl.0', b + T(400, 55, 'four kinds of shining', 't'), '#fff6e0')
# expl.1 lantern as a room with inputs
b = f'<rect x="250" y="170" width="300" height="260" rx="20" fill="#d6ecb8" stroke="{INK}" stroke-width="5"/>' + circ(400, 300, 50, '#ffe27a')
for i, (lab, c, y) in enumerate((('ATP', '#f6c744', 200), ('luciferin', '#f28c28', 270), ('luciferase', '#9bd36b', 340), ('oxygen', '#7ec4ee', 410))):
    b += circ(180, y, 26, c) + ray(212, y, 250, 300 + (i - 1.5) * 30, INK, 3) + T(145, y + 7, lab, 's', 'end')
b += ''.join(thin(400 + math.cos(a) * 70, 300 + math.sin(a) * 70, 400 + math.cos(a) * 96, 300 + math.sin(a) * 96, '#f2a516', 5) for a in [k * math.pi / 5 for k in range(10)]) + ray(560, 300, 680, 300, '#f2a516', 7) + T(660, 270, 'flash', 't')
put(V4, 'expl.1', b + T(400, 130, 'the lantern, drawn as a small room', 't') + T(400, 540, 'four things go in; a flash of light comes out', 's'))
# expl.2 enzyme working and boiled
def enz(x, y, bent):
    return g(path('M-120,60 C-170,-50 -90,-120 0,-110 C70,-100 100,-60 130,-60 C190,-60 210,20 160,80 C120,130 20,140 -50,120 C-90,110 -100,90 -120,60Z', '#9bd36b') + (path('M-10,-80 Q40,10 -10,60 Q70,30 110,-30 Q60,0 -10,-80Z', CREAM) if not bent else path('M0,-80 L30,-30 L-20,0 L20,50 L40,60 L-30,70Z', CREAM)), x, y, .8)
b = enz(210, 280, False) + circ(110, 120, 18, '#f2a516') + ray(130, 135, 180, 190, INK, 3) + circ(300, 120, 14, '#e8593b') + circ(340, 150, 12, '#4aa3df') + T(200, 440, 'works: molecule fits', 's')
b += enz(600, 280, True) + circ(500, 120, 18, '#f2a516') + f'<line x1="520" y1="150" x2="580" y2="195" stroke="{INK}" stroke-width="3"/>' + T(600, 440, 'boiled: groove bent, nothing fits', 's') + wl(sine(560, 400, 80, 6, 20, 0, 3), RED, 3) if False else ''
b += enz(600, 280, True) + circ(500, 120, 18, '#f2a516') + ray(520, 140, 570, 185, INK, 3) + T(600, 460, 'boiled: groove bent, nothing fits', 's') + f'<line x1="570" y1="195" x2="590" y2="165" stroke="{RED}" stroke-width="6"/>'
put(V4, 'expl.2', b + T(400, 60, 'an enzyme working, and one that has been boiled', 't') + T(200, 470, '', 's'))
# expl.3 energy bars
def stack(x, parts, lab):
    b, y = '', 480
    for h, c, nm in parts: y -= h; b += rect(x, y, 140, h, c, 4) + T(x + 70, y + h / 2 + 7, nm, 's')
    return b + T(x + 70, 525, lab, 's')
b = stack(170, ((40, '#f6c744', 'light'), (240, '#e8593b', 'heat')), 'old bulb') + stack(490, ((200, '#f6c744', 'light'), (80, '#e8593b', 'heat')), 'firefly') + thin(110, 480, 700, 480, INK, 4)
put(V4, 'expl.3', b + T(400, 60, 'where the energy goes', 't') + T(400, 570, 'the firefly turns much more into light', 's'))
# expl.4 sea cross-section light fading
b = ''
for i, c in enumerate(['#4aa3df', '#2c80c0', '#2262a0', '#1a4a80', '#10305a', '#0a1c3a']): b += f'<rect x="0" y="{110+i*80}" width="800" height="82" fill="{c}"/>'
b += rect(-10, 40, 820, 70, '#d9f0fb', 0) + sun(100, 75, 22) + ''
b += T(80, 170, 'red fades first', 's', 'start') + T(80, 330, 'blue goes deepest', 's', 'start') + T(80, 500, 'near-dark', 's', 'start')
b += g(el(0, 0, 50, 24, '#4aa3df') + path('M50,0 L84,-20 L84,20Z', '#4aa3df') + circ(-30, -4, 5, '#fff'), 560, 520, 1) + ''.join(ray(560, 515, 560 + dx, 515 + dy, '#7ec4ff', 3, False) for dx, dy in ((-80, -30), (-90, 0), (-80, 30))) if False else g(el(0, 0, 50, 24, '#4aa3df') + path('M50,0 L84,-20 L84,20Z', '#4aa3df') + circ(-30, -4, 5, '#fff'), 560, 520, 1)
b += ''.join(thin(560 - 40 + k * 14, 496, 560 - 60 + k * 14, 480, '#7ec4ff', 3) for k in range(5))
put(V4, 'expl.4', b + T(400, 580, 'deep sea fish glow blue, the colour that reaches deepest', 's') + T(560, 465, 'blue glow', 's'))
# expl.5 retina with rods and cones
b = rect(40, 440, 720, 50, '#e8593b', 6) + rect(40, 150, 720, 30, '#d6e4f5', 4)
for i in range(7):
    x = 90 + i * 100
    if i % 3 == 1: b += path(f'M{x-14},340 L{x+14},340 L{x+22},400 L{x-22},400Z', '#7ab648') + rect(x - 14, 400, 28, 40, '#dcd4cf', 4)
    else: b += rect(x - 12, 260, 24, 180, '#a9b9e0', 8)
b += ray(250, 100, 290, 250, '#f2a516', 5) + T(400, 530, 'tall rods (dim light)   short cones (colour)', 's') + T(200, 90, 'light', 's') + T(400, 60, 'a cross-section of the retina', 't')
put(V4, 'expl.5', b)
# expl.6 firefly - light - eye
b = firefly(150, 300, 1.4, True, 0) + ''.join(wl(sine(260, 300 + k * 30, 260, 12, 40, 0, 3), '#f2a516', 4) for k in (-1, 0, 1)) + g(path('M-60,0 Q0,-50 60,0 Q0,50 -60,0Z', '#fff') + circ(0, 0, 22, '#4a7fb0') + circ(0, 0, 10, INK), 650, 300, 1.2)
put(V4, 'expl.6', b + T(150, 420, 'chemistry makes light', 's') + T(650, 420, 'chemistry sees it', 's') + T(400, 90, 'firefly to eye: a flash in between', 't') + T(400, 550, 'chemistry at both ends, light in the middle', 's'), '#16204a')
# expl.8 squid from below with light organ
b = g(squid_body(), 220, 240, 1.2) + circ(220, 280, 20, '#ffe27a') + circ(570, 300, 150, '#14183a') + circ(570, 300, 120, '#d6ecb8') + el(570, 300, 70, 40, '#ffe27a') + rect(520, 250, 100, 14, '#8f94a6', 6) + path('M510,300 Q570,370 630,300', 'none', 5, '#ffe27a') + T(570, 215, 'lens', 's') + T(570, 395, 'shutter', 's')
b += ray(240, 285, 430, 300, INK, 3, False)
put(V4, 'expl.8', b + T(220, 440, 'squid seen from below', 's') + T(570, 480, 'the light organ, enlarged', 's') + T(400, 560, 'it can shade its glow like a lantern with a shutter', 's'), '#1a3a6a')
# expl.11 graph glow over three days
b = thin(80, 480, 740, 480, INK, 4) + thin(80, 480, 80, 140, INK, 4) + T(74, 130, 'glow', 's', 'start')
pts = [(80 + k * 6, 400 - 120 * math.sin(k / 110 * 2 * math.pi * 3 / 1) ** 2 * 0 - 110 * (0.5 - 0.5 * math.cos(k / 110 * 2 * math.pi * 3))) for k in range(0, 111)]
b += wl(pts, '#2f8f5f', 6) + ''.join(thin(80 + k * 220, 480, 80 + k * 220, 495, INK, 3) + T(190 + k * 220, 525, f'day {k+1}', 's') for k in range(3))
b += circ(230, 160, 18, '#ffd84a') + thin(212, 142, 248, 178, RED, 5) + thin(248, 142, 212, 178, RED, 5) + circ(450, 160, 16, '#cfd3d9') + thin(434, 144, 466, 176, RED, 5) + thin(466, 144, 434, 176, RED, 5)
put(V4, 'expl.11', b + T(400, 70, 'glow rises and falls even in a dark box', 't') + T(400, 575, 'no sun or moon to follow: the cell keeps its own clock', 's'))
# expl.12 sea day and night
b = rect(20, 130, 360, 330, '#9ad1a0', 10) + f'<path d="M20,300 Q120,280 200,300 T380,300 V460 H20Z" fill="#4aa87a"/>' + sun(110, 190, 28) + T(200, 500, 'day: green-tinted bloom', 's')
b += rect(420, 130, 360, 330, '#0a1230', 10) + f'<path d="M420,300 Q520,280 600,300 T780,300 V460 H420Z" fill="#12306a"/>' + ''.join(wl(sine(430 + k * 40, 296 - (k % 2) * 6, 40, 3, 20, 0, 3), '#6ad0ff', 7) for k in range(8)) + circ(700, 190, 24, '#cfd3d9') + T(600, 500, 'night: blue glow at the wave edge', 's')
put(V4, 'expl.12', b + T(400, 80, 'the same sea, day and night', 't'))
# story.4 dark sea with blue glow along rocks
b = rect(0, 0, 800, 600, '#050a1c', 0) + stars(30, 3) + path('M0,330 H800', 'none') + rect(0, 330, 800, 270, '#0b1d3a', 0)
b += path('M-10,380 L120,330 L200,350 L320,320 L330,600 L-10,600Z', '#1b1f2e') + path('M810,380 L690,330 L610,350 L500,320 L490,600 L810,600Z', '#1b1f2e')
b += wl([(-10, 385), (120, 335), (200, 355), (320, 325)], '#6ad0ff', 7) + wl([(810, 385), (690, 335), (610, 355), (500, 325)], '#6ad0ff', 7)
b += ''.join(f'<path d="M{x},{y} q30,-18 60,0 q-30,18 -60,0z" fill="#8f6b3a" stroke="{INK}" stroke-width="3"/>' for x, y in ((350, 440), (410, 500)))
put(V4, 'story.4', b + T(400, 60, 'a dark sea with a dark gap between two glowing lines', 's') + T(400, 570, 'boats glide through the gap', 's'), '#050a1c')
# story.0 fishing village at dusk (no people)
b = rect(-10, 0, 820, 600, '#f0a060', 0) + f'<rect x="-10" y="0" width="820" height="260" fill="#3a3f7a"/>' + rect(-10, 180, 820, 120, '#f28c4a', 0) + circ(600, 300, 60, '#ffd84a') + rect(-10, 300, 820, 80, '#2c6a9a', 0) + rect(-10, 380, 820, 230, '#e8d29a', 0)
for k, x in enumerate((120, 330, 520)): b += boat(x, 440, .8)
b += path('M-10,420 L200,405 L260,420 L420,400 L520,415 L810,395 L810,440 L-10,440Z', '#2a2a30') if False else ''
b += path('M450,300 L520,285 L700,290 L810,300 L810,350 L450,350Z', '#2a2a30')
put(V4, 'story.0', b + T(400, 570, 'boats on the sand, a wall of black rocks at the cove mouth', 's'), '#f0a060')
# roots.0 tree with fireflies and net
b = thin(400, 360, 400, 590, '#6b4a3a', 40) + circ(400, 220, 190, '#16301f')
rq = _r.Random(8); pts = [(rq.randint(250, 550), rq.randint(90, 330)) for _ in range(40)]
for i, (x, y) in enumerate(pts):
    for (x2, y2) in pts[i + 1:i + 40]:
        if (x - x2) ** 2 + (y - y2) ** 2 < 70 ** 2: b += f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="#ffe27a" stroke-width="1.5" opacity=".7"/>'
b += ''.join(circ(x, y, 6, '#ffe27a') for x, y in pts)
put(V4, 'roots.0', b + T(400, 55, 'fireflies flashing together, joined like a net', 't'), '#0a1020')

if __name__ == '__main__':
    dst = sys.argv[1]
    os.makedirs(dst, exist_ok=True)
    for name, svg in out.items():
        with open(os.path.join(dst, name + '.svg'), 'w') as f: f.write(svg)
    print(len(out), 'drawings written to', dst)
