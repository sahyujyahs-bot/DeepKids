"""Code-drawn diagrams for sci.light.what-is-light.L4: python3 app/build/drawings_py/light_l4.py <out dir>"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, curve, swatch, INK
from photosyn_l4 import path, lf, beam, sun, GREEN, SUN, out as P
VIO, BLU, GRN, YEL, ORA, RED = '#7a3fc4', '#2f6fb5', '#3cb24a', '#f2d23c', '#f28c28', '#d7372b'
BAND = [VIO, BLU, GRN, YEL, ORA, RED]
def sine(x0, y0, ln, amp, wl, col=INK, w=4):
    pts = ' '.join(f'{x0 + i},{y0 - amp * math.sin(2 * math.pi * i / wl):.1f}' for i in range(0, int(ln) + 1, 2))
    return f'<polyline class="o n" points="{pts}" style="stroke-width:{w};stroke:{col}"/>'
def rays(x1, y1, x2, y2, n=3, gap=34, col=None, head=True):
    a = math.atan2(y2 - y1, x2 - x1); nx, ny = -math.sin(a) * gap, math.cos(a) * gap; b = ''
    for k in range(n):
        o = k - (n - 1) / 2; s = f'<line class="o" x1="{x1 + nx * o}" y1="{y1 + ny * o}" x2="{x2 + nx * o}" y2="{y2 + ny * o}"' + (f' style="stroke:{col}"' if col else '') + (' marker-end="url(#a)"' if head else '') + '/>'; b += s
    return b
def torch(x, y, rot=0, s=1): return g('<rect class="o" x="-50" y="-16" width="70" height="32" rx="6" fill="#5a6a8a"/><path class="o" d="M20,-16 L52,-30 L52,30 L20,16 Z" fill="#c8d2e8"/>', x, y, s, rot)
def tumbler(x, y, s=1, steam=False): return g('<path class="o" d="M-34,-50 L34,-50 L26,50 L-26,50 Z" fill="#b9c3d0"/>' + (''.join(f'<path d="M{k},-60 q8,-14 0,-28 q-8,-14 0,-28" fill="none" stroke="{INK}" stroke-width="3" opacity=".6"/>' for k in (-14, 0, 14)) if steam else ''), x, y, s)
def spectrum(x, y, w, h):
    seg = w / 6; return ''.join(f'<rect x="{x + i * seg}" y="{y}" width="{seg + 1}" height="{h}" fill="{c}"/>' for i, c in enumerate(BAND)) + f'<rect class="o n" x="{x}" y="{y}" width="{w}" height="{h}"/>'
def heat(x, y, n=3): return ''.join(f'<path d="M{x + k * 18},{y} q8,-12 0,-24 q-8,-12 0,-24" fill="none" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>' for k in range(n))
out = {}
out_term22 = P['term.0']
# term.1 diya
out['term.1'] = wrap(path('M280,380 Q400,470 520,380 Z', '#b5651d') + path('M400,370 q-34,-50 0,-110 q34,60 0,110 Z', ORA) + path('M400,370 q-16,-26 0,-60 q16,34 0,60 Z', YEL)
    + arrow(360, 280, 240, 190) + text(215, 170, 'Light', 't') + arrow(440, 290, 560, 200) + heat(590, 200, 3) + text(620, 250, 'Heat', 't') + text(400, 60, 'A lamp gives light and heat', 't'))
# term.2 torch cone
out['term.2'] = wrap('<rect class="o" x="700" y="110" width="40" height="380" fill="#e8dcc8"/>' + f'<polygon points="140,300 700,170 700,430" fill="{SUN}" opacity=".5"/>' + el(700, 300, 18, 130, SUN, 0, 'opacity=".8"') + torch(100, 300, 0, 1.2)
    + text(420, 110, 'The beam grows wider as it goes', 't') + text(420, 520, 'Same light, spread over more wall', 's'))
# term.3 near and far page
page = lambda x, f, glow: (f'<circle cx="{x}" cy="300" r="95" fill="{SUN}" opacity=".35"/>' if glow else '') + f'<rect class="o" x="{x - 40}" y="230" width="80" height="140" fill="{f}"/>' + ''.join(f'<line x1="{x - 28}" y1="{255 + i * 22}" x2="{x + 28}" y2="{255 + i * 22}" stroke="{INK}" stroke-width="2.5" opacity=".6"/>' for i in range(5))
out['term.3'] = wrap(circ(90, 300, 34, SUN) + ''.join(f'<line class="o" x1="{90 + 44 * math.cos(a)}" y1="{300 + 44 * math.sin(a)}" x2="{90 + 62 * math.cos(a)}" y2="{300 + 62 * math.sin(a)}"/>' for a in [k * math.pi / 4 for k in range(8)])
    + page(270, '#fffdf2', True) + page(620, '#b9b4a2', False) + text(270, 440, 'Near the lamp: bright', 's') + text(620, 440, 'Far away: dim', 's') + text(400, 60, 'Light gets weaker with distance', 't'))
# term.4 black umbrella
out['term.4'] = wrap(rays(120, 80, 300, 240, 3, 40) + sun(90, 70, 26)[:0] + path('M180,330 Q400,90 620,330 Q560,300 510,330 Q460,296 400,330 Q340,296 290,330 Q240,300 180,330 Z', '#25252f') + '<line class="o" x1="400" y1="330" x2="400" y2="470"/><path class="o n" d="M400,470 q0,30 -30,26"/>'
    + heat(330, 150, 1) + heat(400, 130, 1) + heat(470, 150, 1) + text(130, 230, 'Sunlight in', 's') + text(580, 160, 'Black takes it in', 's') + text(580, 190, 'and warms up', 's') + text(400, 560, 'A black umbrella gets hot', 't'))
# term.5 white wall bounce
out['term.5'] = wrap('<rect class="o" x="560" y="80" width="120" height="440" fill="#fffdf5"/>' + ''.join(f'<line x1="570" y1="{110 + i * 50}" x2="670" y2="{110 + i * 50}" stroke="#d8d0be" stroke-width="3"/>' for i in range(8)) + rays(100, 200, 540, 300, 3, 40) + ''.join(f'<line class="o" x1="560" y1="{300 + o}" x2="260" y2="{440 + o * 1.6}" marker-end="url(#a)" style="stroke:{ORA}"/>' for o in (-40, 0, 40)) + text(300, 150, 'Sunbeams arrive', 's') + text(300, 520, 'and bounce back', 's') + text(620, 560, 'White wall', 's'))
# term.7 rainbow band
out['term.7'] = wrap(spectrum(100, 220, 600, 160) + text(130, 190, 'Violet', 't', 'start') + text(670, 190, 'Red', 't', 'end') + text(400, 450, 'Light we can see: a band of colours', 't') + text(400, 80, 'Rainbow: VIBGYOR', 't'))
# term.8 remote and TV
out['term.8'] = wrap('<rect class="o" x="60" y="230" width="80" height="220" rx="16" fill="#3a3f55"/>' + ''.join(circ(100, 262 + i * 44, 12, c) for i, c in enumerate((RED, '#ccc', '#ccc', '#ccc'))) + ''.join(f'<path d="M150,{300 + k * 30} L460,{200 + k * 70}" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round" opacity=".8"/>' for k in (-1, 0, 1))
    + '<rect class="o" x="460" y="150" width="280" height="190" rx="14" fill="#2a2f45"/><rect x="480" y="170" width="240" height="150" fill="#6aa8d8"/><rect class="o" x="560" y="340" width="80" height="22" fill="#2a2f45"/>' + text(100, 500, 'Remote', 's') + text(600, 410, 'TV', 's') + text(400, 80, 'Infrared light we cannot see', 't'))
# term.10 radio tower
tower = '<polygon class="o" points="120,500 160,500 140,160" fill="none"/>' + ''.join(f'<line class="o" x1="{130 + i * 2}" y1="{240 + i * 50}" x2="{150 - i * 2}" y2="{240 + i * 50}"/>' for i in range(5)) + circ(140, 150, 10, RED)
out['term.10'] = wrap(tower + ''.join(f'<path class="o n" d="M{140 + 70 * k},{150 - 40 * k} Q{200 + 100 * k},150 {140 + 70 * k},{150 + 40 * k}" style="stroke-width:3"/>' for k in range(1, 6))[:0]
    + ''.join(f'<path class="o n" d="M{140 + r},{150 - r * .6} A{r},{r * .6} 0 0 1 {140 + r},{150 + r * .6}" style="stroke-width:4"/>' for r in (60, 120, 190, 270)) + '<rect class="o" x="560" y="470" width="150" height="30" fill="#c0763a"/><rect class="o" x="585" y="410" width="100" height="60" rx="8" fill="#e8593b"/>' + circ(610, 440, 14, '#fff') + line([(660, 410), (690, 360)], 4)
    + text(400, 80, 'Radio waves: long and wide', 't') + text(635, 540, 'Radio', 's'))
# term.11 router
out['term.11'] = wrap('<rect class="o" x="60" y="300" width="130" height="50" rx="8" fill="#2a2f45"/>' + line([(90, 300), (80, 240)], 6) + line([(160, 300), (170, 240)], 6) + ''.join(f'<path class="o n" d="M{190 + r},{320 - r * .55} A{r},{r * .55} 0 0 1 {190 + r},{320 + r * .55}" style="stroke-width:4;stroke:{BLU}"/>' for r in (30, 60, 90))
    + '<rect class="o" x="420" y="180" width="60" height="110" rx="10" fill="#3a3f55"/><rect x="428" y="195" width="44" height="76" fill="#6aa8d8"/>' + '<path class="o" d="M560,400 L740,400 L760,440 L540,440 Z" fill="#9aa3b8"/><rect class="o" x="575" y="290" width="150" height="110" rx="6" fill="#3a3f55"/><rect x="585" y="300" width="130" height="90" fill="#6aa8d8"/>'
    + text(125, 400, 'Wi-Fi router', 's') + text(450, 330, 'Phone', 's') + text(650, 490, 'Laptop', 's') + text(400, 80, 'Wi-Fi: short radio waves', 't'))
# term.14 wavelength
out['term.14'] = wrap(sine(80, 300, 640, 90, 160) + dot(240, 210, 10, RED) + dot(400, 210, 10, RED) + arrow(250, 160, 392, 160).replace('marker-end="url(#a)"', 'marker-end="url(#a)" marker-start="url(#a)"')[:0]
    + f'<line class="o" x1="240" y1="170" x2="400" y2="170" marker-end="url(#a)"/><line class="o" x1="400" y1="170" x2="240" y2="170" marker-end="url(#a)"/>' + text(320, 140, 'Wavelength', 't') + text(240, 340, 'top', 's') + text(400, 340, 'next top', 's'))
# term.15 / expl.7 spectrum ribbon
names = ['Radio', 'Microwave', 'Infrared', 'Visible', 'Ultraviolet', 'X-ray', 'Gamma']; cols = ['#8fb4d8', '#a9c98a', '#e8a37a', 'url(#rb)', '#a98ad6', '#6b7a99', '#3a3f55']
rb = '<defs><linearGradient id="rb">' + ''.join(f'<stop offset="{i * 20}%" stop-color="{c}"/>' for i, c in enumerate(BAND)) + '</linearGradient></defs>'
rib = lambda y, h, waves: rb + ''.join(f'<rect class="o" x="{40 + i * 103}" y="{y}" width="103" height="{h}" fill="{c}"/>' + f'<text class="s" style="font-size:17px" x="{91 + i * 103}" y="{y + h + 34}" text-anchor="middle">{n}</text>' for i, (n, c) in enumerate(zip(names, cols))) + (''.join(sine(48 + i * 103, y - 60, 88, 26, wl, INK, 3) for i, wl in enumerate((88, 44, 29, 18, 11, 7, 4))) if waves else '')
out['term.15'] = wrap(rib(240, 90, False) + text(400, 80, 'The whole light family', 't') + text(120, 180, 'long waves', 's') + text(680, 180, 'short waves', 's') + arrow(190, 200, 610, 200).replace('x1="190"', 'x1="190"') + text(400, 560, 'We can see only a tiny rainbow part', 's'))
out['expl.7'] = wrap(rib(300, 100, True) + text(400, 60, 'Long waves to short waves', 't') + text(400, 560, 'Radio waves are metres long; gamma rays are smaller than an atom', 's'))
# term.16 prism
out['term.16'] = wrap(f'<line class="o" x1="60" y1="330" x2="330" y2="280" style="stroke:#fff;stroke-width:10"/><line x1="60" y1="330" x2="330" y2="280" stroke="{INK}" stroke-width="3"/>' + poly([(300, 150), (440, 400), (200, 420)], '#cfe9f7').replace('fill="#cfe9f7"', 'fill="#cfe9f7" opacity=".9"')
    + ''.join(f'<line x1="390" y1="300" x2="760" y2="{250 + i * 36}" stroke="{c}" stroke-width="12" stroke-linecap="round"/>' for i, c in enumerate(BAND)) + text(150, 380, 'White light', 's') + text(400, 70, 'A prism splits white light into colours', 't'))
# term.17 thermometer
out['term.17'] = wrap('<rect class="o" x="360" y="80" width="80" height="360" rx="40" fill="#fff"/>' + circ(400, 470, 55, '#fff') + '<rect x="388" y="150" width="24" height="320" fill="#d7372b"/>' + circ(400, 470, 42, '#d7372b') + ''.join(f'<line class="o" x1="450" y1="{130 + i * 36}" x2="{480 if i % 5 else 495}" y2="{130 + i * 36}" style="stroke-width:3"/>' for i in range(9)) + arrow(250, 400, 250, 180) + text(190, 450, 'Warmer: the line rises', 's'))
# term.18 ice cubes
plate = lambda x, lab, col: el(x, 380, 110, 26, col) + '<rect class="o" x="%d" y="320" width="64" height="64" rx="10" fill="#cfeefb" opacity=".95"/>' % (x - 32) + text(x, 470, lab, 't')
out['term.18'] = wrap(plate(160, 'Control', '#fffdf5') + plate(400, 'Test 1', '#fffdf5') + plate(640, 'Test 2', '#fffdf5') + text(400, 80, 'Same ice, three plates: which melts first?', 't') + sun(400, 200, 22)[:0])
# term.19 / term.20 / expl.13 solar sail
sail = ('<rect class="o" x="360" y="230" width="260" height="240" fill="#d8e3f0" transform="skewY(-8)"/>' + '<rect class="o" x="220" y="300" width="80" height="50" rx="8" fill="#b0b8c8"/>' + line([(300, 320), (360, 300)], 4) + line([(300, 335), (360, 350)], 4)
    + rays(60, 180, 350, 280, 3, 50, SUN) + text(400, 80, 'A solar sail: sunlight pushes it', 't') + text(130, 140, 'Sunlight', 's'))
out['term.19'] = wrap(sail + text(500, 530, 'Tiny pushes from light add up', 's'))
out['term.20'] = wrap(sail + text(250, 400, 'Spacecraft', 's') + text(500, 530, 'Big shiny sail', 's'))
out['expl.13'] = wrap(sail + arrow(560, 520, 740, 520) + text(650, 560, 'Slowly speeds up', 's'))
# term.21 / expl.12 comet
comet = lambda x, y, ang, s=1: g(poly([(0, -16), (260, -60), (260, 60), (0, 16)], '#cfe9f7').replace('fill="#cfe9f7"', 'fill="#cfe9f7" opacity=".6"') + circ(0, 0, 18, '#fff'), x, y, s, ang)
out['term.21'] = wrap(sun(110, 300, 40) + comet(420, 300, 0) + text(110, 390, 'Sun', 's') + text(420, 380, 'Bright head', 's') + text(620, 260, 'Tail points away', 's') + text(620, 290, 'from the Sun', 's'))
out['expl.12'] = wrap('<ellipse class="o n" cx="400" cy="300" rx="300" ry="190" style="stroke-dasharray:10 8"/>' + sun(400, 300, 30) + ''.join(comet(400 + 300 * math.cos(a), 300 + 190 * math.sin(a), math.degrees(math.atan2(190 * math.sin(a), 300 * math.cos(a))), .45) for a in (0, 1.57, 3.14, 4.71)) + text(400, 60, 'A comet\'s tail always points away from the Sun', 't'))
# expl.1 distance squares
grid = lambda x, n, f: ''.join(f'<rect class="o" x="{x + i * 50}" y="{330 + j * 50 - n * 25 + 25}" width="50" height="50" fill="{f}"/>' for i in range(n) for j in range(n))
out['expl.1'] = wrap(torch(60, 300, 0, .8)[:0] + grid(60, 1, '#ffd23f') + grid(260, 2, '#ffe580') + grid(500, 3, '#fff1b3') + text(85, 470, '1 torch-length', 's') + text(310, 470, '2 torch-lengths', 's') + text(575, 470, '3 torch-lengths', 's')
    + text(85, 520, '1 square lit', 's') + text(310, 520, '4 squares', 's') + text(575, 520, '9 squares', 's') + text(400, 80, 'Same light spread over more squares: dimmer', 't'))
# expl.3 mirror, black cloth, window
def panel(x, kind):
    b = ''
    if kind == 'mirror': b += f'<rect class="o" x="{x - 70}" y="330" width="140" height="20" fill="#cfe3f0"/>' + f'<line class="o" x1="{x - 90}" y1="170" x2="{x - 10}" y2="330" marker-end="url(#a)"/><line class="o" x1="{x + 10}" y1="330" x2="{x + 90}" y2="170" marker-end="url(#a)"/>' + text(x, 400, 'Mirror', 't') + text(x, 440, 'bounces it back', 's')
    if kind == 'cloth': b += f'<rect class="o" x="{x - 70}" y="330" width="140" height="20" fill="#25252f"/>' + f'<line class="o" x1="{x - 90}" y1="170" x2="{x - 10}" y2="330" marker-end="url(#a)"/>' + heat(x + 10, 300, 3) + text(x, 400, 'Black cloth', 't') + text(x, 440, 'soaks it up as heat', 's')
    if kind == 'glass': b += f'<rect class="o" x="{x - 70}" y="330" width="140" height="20" fill="#bfe8fb" opacity=".8"/>' + f'<line class="o" x1="{x - 60}" y1="170" x2="{x}" y2="330"/><line class="o" x1="{x}" y1="330" x2="{x + 60}" y2="490" marker-end="url(#a)"/>' + text(x, 520, 'Window: lets it through', 's') + text(x, 400, 'Window', 't')[:0]
    return b
out['expl.3'] = wrap(panel(140, 'mirror') + panel(400, 'cloth') + panel(660, 'glass') + text(400, 70, 'Light meets three surfaces', 't'))
# expl.4 black and white tanks
tank = lambda x, f: f'<rect class="o" x="{x - 70}" y="280" width="140" height="170" rx="28" fill="{f}"/><rect class="o" x="{x - 100}" y="450" width="200" height="22" fill="#b8864b"/>'
out['expl.4'] = wrap(sun(400, 90, 34) + tank(200, '#25252f') + tank(600, '#fffdf5') + rays(150, 150, 190, 260, 2, 40) + heat(150, 260, 1)[:0] + heat(180, 270, 3) + rays(560, 150, 600, 260, 2, 40)[:0]
    + ''.join(f'<line class="o" x1="{540 + i * 60}" y1="170" x2="{580 + i * 60}" y2="272" marker-end="url(#a)"/><line class="o" x1="{580 + i * 60}" y1="272" x2="{660 + i * 60}" y2="170" marker-end="url(#a)" style="stroke:{ORA}"/>' for i in range(2))[:0]
    + f'<line class="o" x1="560" y1="170" x2="590" y2="278" marker-end="url(#a)"/><line class="o" x1="595" y1="278" x2="680" y2="180" marker-end="url(#a)" style="stroke:{ORA}"/>' + text(200, 520, 'Black tank: hot water', 's') + text(600, 520, 'White tank: stays cooler', 's') + text(400, 580, 'Black soaks up sunlight; white bounces it back', 's'))
# expl.6 earth energy
out['expl.6'] = wrap(circ(480, 300, 130, '#4a90d6') + ''.join(circ(480 + dx, 300 + dy, r, '#5fae4a') for dx, dy, r in ((-40, -30, 40), (30, 40, 34), (60, -50, 26))) + '<circle cx="480" cy="300" r="165" fill="none" stroke="#8fd3f4" stroke-width="10" stroke-dasharray="10 10"/>'
    + ''.join(f'<line class="o" x1="60" y1="{190 + i * 55}" x2="330" y2="{230 + i * 40}" marker-end="url(#a)" style="stroke:{SUN};stroke-width:6"/>' for i in range(3))
    + ''.join(f'<path d="M{620 + i * 6},{240 + i * 55} q20,-14 40,0 t40,0 t40,0" fill="none" stroke="{RED}" stroke-width="5"/>' for i in range(3)) + text(190, 150, 'Sunlight comes in', 's') + text(690, 200, 'Heat leaves slowly', 's') + text(480, 520, 'Gases around Earth hold some heat in', 's') + text(400, 60, 'Earth\'s energy in and out', 't'))
# expl.11 windows of vision
bar = lambda x0, x1, y, c, lab: f'<rect class="o" x="{x0}" y="{y}" width="{x1 - x0}" height="16" rx="8" fill="{c}"/>' + text(x1 + 14, y + 16, lab, 's', 'start')
out['expl.11'] = wrap(rb + ''.join(f'<rect class="o" x="{40 + i * 103}" y="160" width="103" height="90" fill="{c}"/>' for i, c in enumerate(cols)) + ''.join(f'<text class="s" style="font-size:17px" x="{91 + i * 103}" y="285" text-anchor="middle">{n}</text>' for i, n in enumerate(names))
    + bar(349, 452, 350, '#5a5a66', 'Humans: visible light') + bar(349, 555, 405, VIO, 'Bees: also ultraviolet') + bar(246, 452, 460, RED, 'Some snakes: also infrared') + text(400, 70, 'Each animal sees its own window of light', 't'))
out['term.22'] = out_term22
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(out), 'drawn')
