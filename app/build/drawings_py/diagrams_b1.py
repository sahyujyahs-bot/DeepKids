"""Code-drawn term cards, batch 1 (flat style): python3 app/build/drawings_py/diagrams_b1.py <out dir>
writes <unit id>__<key>.svg; render with render_svg.js, then add with add_drawing.py (see add_b1.sh in the same folder)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

SKY, NIGHT, SUN, WAT = '#bfe3f5', '#1e1436', '#f6c744', '#8fd3f4'
o = {}


def roofs(y, f='#4a3f5c'):
    b = ''
    for k, (x, w, h) in enumerate(((0, 170, 90), (150, 150, 130), (290, 190, 80), (470, 160, 120), (610, 190, 100))):
        b += f'<rect class="o" x="{x}" y="{y - h}" width="{w}" height="{h + 600 - y}" fill="{f}"/>'
        b += ''.join(f'<rect x="{x + 20 + j * 42}" y="{y - h + 24}" width="18" height="22" fill="#f6c744" opacity=".85"/>' for j in range((w - 30) // 42))
    return b


def stars(pts):
    return ''.join(f'<path d="M{x},{y - 9} L{x + 3},{y - 3} L{x + 9},{y} L{x + 3},{y + 3} L{x},{y + 9} L{x - 3},{y + 3} L{x - 9},{y} L{x - 3},{y - 3} Z" fill="#fff6e0"/>' for x, y in pts)


def bulbs(y):
    cols = ('#e8593b', '#f6c744', '#4aa3df', '#7ab648')
    return f'<path class="o n" d="M0,{y} Q200,{y + 70} 400,{y} T800,{y}" />' + ''.join(
        circ(40 + k * 80, y + 28 * math.sin(k * math.pi / 5) + 8, 12, cols[k % 4]) for k in range(10))


# sci.community.festivals-around-me.L1
o['sci.community.festivals-around-me.L1__term.4'] = wrap(
    f'<rect width="800" height="600" fill="{NIGHT}"/>' + stars([(90, 90), (700, 70), (620, 220), (160, 240), (330, 60)])
    + '<circle cx="400" cy="230" r="150" fill="#fff6e0" opacity=".18"/>'
    + circ(400, 230, 105, '#fffdf2') + dot(360, 200, 16, '#e9e3cf') + dot(440, 260, 22, '#e9e3cf') + dot(405, 160, 10, '#e9e3cf') + dot(370, 280, 11, '#e9e3cf')
    + roofs(520) + text(400, 575, 'Full Moon: the whole face is lit', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1e1436"'))
o['sci.community.festivals-around-me.L1__term.5'] = wrap(
    f'<rect width="800" height="600" fill="{NIGHT}"/>' + stars([(90, 90), (700, 70), (620, 200), (160, 220), (330, 60), (500, 120), (240, 140)])
    + '<circle cx="400" cy="210" r="100" fill="none" stroke="#6b5f8c" stroke-width="3" stroke-dasharray="8 8"/>'
    + text(400, 340, 'New Moon: no Moon to see', 's').replace('class="s"', 'class="s" style="fill:#fff6e0;stroke:#1e1436"')
    + bulbs(430) + roofs(560, '#2c2342'))

# sci.states.expanding-when-hot.L3
RED = '#e8593b'
o['sci.states.expanding-when-hot.L3__term.12'] = wrap(
    '<rect x="330" y="60" width="140" height="480" rx="70" fill="#f1f6fa" class="o"/>'
    + '<rect x="372" y="90" width="56" height="380" rx="28" fill="#fff" class="o"/>'
    + circ(400, 480, 44, RED) + f'<rect x="384" y="250" width="32" height="240" fill="{RED}"/>'
    + ''.join(f'<line class="o" x1="428" y1="{110 + k * 38}" x2="{448 if k % 2 == 0 else 440}" y2="{110 + k * 38}" style="stroke-width:3"/>' for k in range(10))
    + ''.join(text(500, 118 + k * 76, str(100 - k * 20), 's', 'start') for k in range(5))
    + arrow(180, 300, 340, 255) + text(180, 340, 'liquid stops here', 's')
    + text(400, 580, 'A thermometer: the liquid rises as it gets hot', 's'))
W = 'stroke="#b87333"'
o['sci.states.expanding-when-hot.L3__term.22'] = wrap(
    '<rect class="o" x="90" y="250" width="90" height="110" rx="10" fill="#e8c36a"/>' + text(135, 312, 'cell', 's')
    + line([(135, 250), (135, 130), (330, 130)], 8, W) + line([(470, 130), (665, 130), (665, 250)], 8, W)
    + circ(400, 130, 70, '#fff6c8') + '<path class="o n" d="M370,150 Q385,100 400,130 Q415,100 430,150"/>'
    + line([(665, 250), (665, 470), (440, 470)], 8, W) + line([(135, 360), (135, 470), (290, 470)], 8, W)
    + circ(290, 470, 9, '#8f8f98') + circ(440, 470, 9, '#8f8f98')
    + '<path class="o n" d="M290,470 L350,415" style="stroke-width:9;stroke:#8f8f98"/>'
    + text(400, 540, 'A gap in the loop: the light stays off', 't') + text(400, 390, 'gap', 's'))
o['sci.states.expanding-when-hot.L3__term.30'] = wrap(
    f'<rect width="800" height="600" fill="{SKY}"/>'
    + f'<rect y="300" width="800" height="300" fill="{WAT}"/>'
    + '<rect class="o" x="0" y="250" width="270" height="350" fill="#b8a98d"/><rect class="o" x="0" y="230" width="270" height="30" fill="#8f8574"/>'
    + '<rect class="o" x="400" y="120" width="40" height="440" fill="#fff6e0"/>'
    + ''.join(f'<line class="o" x1="400" y1="{160 + k * 40}" x2="{425 if k % 2 == 0 else 415}" y2="{160 + k * 40}" style="stroke-width:3"/>' for k in range(10))
    + '<path class="o n" d="M270,300 L560,300" style="stroke-dasharray:10 8;stroke:#1f6fa8"/>'
    + text(600, 295, 'sea surface', 's') + text(560, 380, 'reads 240 cm', 's', 'middle')
    + text(400, 70, 'Sea level: the height of the sea, read on a marked post', 's'))

# sci.energy.using-the-sun.L3
o['sci.energy.using-the-sun.L3__term.5'] = wrap(
    f'<rect width="800" height="600" fill="{SKY}"/>' + circ(690, 110, 62, SUN)
    + ''.join(line([(690 + 80 * math.cos(a), 110 + 80 * math.sin(a)), (690 + 108 * math.cos(a), 110 + 108 * math.sin(a))], 6) for a in [k * math.pi / 6 for k in range(12)])
    + line([(80, 220), (720, 220)], 5)
    + '<path class="o" d="M200,220 L200,420 Q260,440 320,420 Q380,440 440,420 L440,220 Z" fill="#fffdf5"/>'
    + ''.join(f'<path d="M{245 + k * 80},{200} q-14,-34 0,-68 t0,-68" fill="none" stroke="#6b8ea8" stroke-width="6" stroke-linecap="round" stroke-dasharray="3 10"/>' for k in range(3))
    + text(320, 490, 'Wet cloth in the sun', 's') + text(400, 570, 'Water rises into the air as vapour', 't'))
o['sci.energy.using-the-sun.L3__term.10'] = wrap(
    f'<rect width="800" height="600" fill="{SKY}"/>' + circ(110, 110, 56, SUN)
    + ''.join(line([(110 + 74 * math.cos(a), 110 + 74 * math.sin(a)), (110 + 100 * math.cos(a), 110 + 100 * math.sin(a))], 6) for a in [k * math.pi / 6 for k in range(12)])
    + '<rect y="470" width="800" height="130" fill="#c9a36a"/>'
    + '<rect class="o" x="330" y="360" width="320" height="130" fill="#d8b98a"/>'
    + '<polygon class="o" points="330,360 650,360 620,320 360,320" fill="#cfe9f7" opacity=".85"/>'
    + '<polygon class="o" points="330,360 360,320 310,200 270,230" fill="#c9ced8"/>'.replace('330,360 360,320 310,200 270,230', '640,330 650,360 720,230 690,215')
    + '<ellipse class="o" cx="490" cy="440" rx="70" ry="22" fill="#2a2f45"/><rect class="o" x="450" y="410" width="80" height="26" fill="#6b6b78"/>'
    + arrow(170, 170, 330, 300).replace('<line', '<line style="stroke:#e8a317;stroke-width:5"')
    + text(400, 270, 'A solar box cooker: foil flap, clear cover, dark pot', 's') + text(400, 560, 'The foil bounces sunlight into the box', 's'))

# sci.energy.renewable-and-not.L3
o['sci.energy.renewable-and-not.L3__term.27'] = wrap(
    f'<rect width="800" height="600" fill="{SKY}"/>'
    + f'<rect x="0" y="260" width="360" height="340" fill="{WAT}"/>'
    + ''.join(f'<path d="M{20 + k * 90},{300 + (k % 2) * 30} q30,-14 60,0" fill="none" stroke="#fff" stroke-width="4"/>' for k in range(4))
    + '<path class="o" d="M360,170 Q440,170 440,260 L440,600 L360,600 Z" fill="#c9ced8"/>'.replace('M360,170 Q440,170 440,260 L440,600 L360,600 Z', 'M340,170 L440,170 Q470,380 520,600 L340,600 Z')
    + '<rect class="o" x="560" y="500" width="240" height="100" fill="#9bd16a"/>'
    + f'<path d="M440,520 Q500,540 560,540 L800,540 L800,600 L520,600 Z" fill="{WAT}"/>'
    + text(160, 230, 'lake behind the wall', 's') + text(660, 470, 'river goes on', 's')
    + text(400, 70, 'A dam: a high wall holds water in a lake', 's'))
o['sci.energy.renewable-and-not.L3__term.16'] = wrap(
    f'<rect width="800" height="600" fill="{SKY}"/>' + circ(120, 110, 70, SUN)
    + ''.join(arrow(120 + 80 * math.cos(a), 110 + 80 * math.sin(a), 120 + 330 * math.cos(a), 110 + 330 * math.sin(a)) for a in (0.1, 0.5, 0.9, 1.2))
    + '<rect y="480" width="800" height="120" fill="#7ab648"/>'
    + '<polygon class="o" points="420,420 560,340 700,420" fill="#c0541e"/><rect class="o" x="440" y="420" width="240" height="90" fill="#e8c898"/>'
    + ''.join(f'<path d="M{40 + k * 40},{540} v-30 m0,10 l-10,-14 m10,14 l10,-14" stroke="#2f6e2a" stroke-width="5" fill="none" stroke-linecap="round"/>' for k in range(9))
    + text(400, 580, 'Sunlight falls on roofs and fields', 't'))

# sci.day-night-seasons.sun-appears-to-move.L2
o['sci.day-night-seasons.sun-appears-to-move.L2__term.12'] = wrap(
    '<defs><linearGradient id="dw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6e7fc4"/><stop offset=".55" stop-color="#f7b58a"/><stop offset="1" stop-color="#ffe0a0"/></linearGradient></defs>'
    + '<rect width="800" height="600" fill="url(#dw)"/>' + circ(400, 330, 70, '#ffd25a')
    + f'<rect y="340" width="800" height="260" fill="{WAT}"/>' + '<rect y="340" width="800" height="260" fill="#4aa3df" opacity=".45"/>'
    + '<path d="M370,350 H430 M350,375 H450 M375,400 H425" stroke="#ffe39a" stroke-width="8" stroke-linecap="round"/>'
    + '<rect x="0" y="337" width="800" height="6" fill="#1f2440"/>'
    + arrow(690, 250, 690, 332) + text(690, 230, 'horizon', 's')
    + text(400, 70, 'The horizon: where sea and sky seem to meet', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(o), 'drawn')
