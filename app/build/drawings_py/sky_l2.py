"""Code-drawn term cards for sci.sky.sun-moon-stars.L2: python3 app/build/drawings_py/sky_l2.py <out dir>
writes <unit id>__<key>.svg; render with render_svg.js, add with add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

U = 'sci.sky.sun-moon-stars.L2'
SKY, NIGHT, SUN, SEA, CREAM = '#bfe3f5', '#1e1436', '#f6c744', '#5fb4e6', '#fffdf2'
LIGHT = ' style="fill:#fff6e0;stroke:#1e1436"'
o = {}


def put(k, body): o[f'{U}__term.{k}'] = wrap(body)
def lab(x, y, s, dark=False, c='s'): return text(x, y, s, c).replace(f'class="{c}"', f'class="{c}"' + (LIGHT if dark else ''))
def bg(f): return f'<rect width="800" height="600" fill="{f}"/>'
def rays(x, y, r, n=12): return ''.join(line([(x + (r + 14) * math.cos(a), y + (r + 14) * math.sin(a)), (x + (r + 44) * math.cos(a), y + (r + 44) * math.sin(a))], 6) for a in [k * 2 * math.pi / n for k in range(n)])
def stars(pts, r=7): return ''.join(f'<path d="M{x},{y - r} L{x + r / 3},{y - r / 3} L{x + r},{y} L{x + r / 3},{y + r / 3} L{x},{y + r} L{x - r / 3},{y + r / 3} L{x - r},{y} L{x - r / 3},{y - r / 3} Z" fill="#fff6e0"/>' for x, y in pts)
def crescent(x, y, r, f='#fde68a'):
    return f'<path class="o" d="M{x},{y - r} A{r},{r} 0 1 0 {x},{y + r} A{r * .7},{r} 0 1 1 {x},{y - r} Z" fill="{f}"/>'
def house(x, y, w=200, h=120):
    return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" fill="#e8c898"/><polygon class="o" points="{x - 14},{y} {x + w + 14},{y} {x + w / 2},{y - 80}" fill="#c0541e"/><rect class="o" x="{x + w / 2 - 22}" y="{y + h - 70}" width="44" height="70" fill="#8a5a2a"/>'
def ground(y, f='#7ab648'): return f'<rect y="{y}" width="800" height="{600 - y}" fill="{f}"/><line class="o" x1="0" y1="{y}" x2="800" y2="{y}"/>'
def sea(y=360): return f'<rect y="{y}" width="800" height="{600 - y}" fill="{SEA}"/><line class="o" x1="0" y1="{y}" x2="800" y2="{y}"/>'
def sunhalf(y, r=80, f=SUN):
    return f'<clipPath id="c{int(y)}"><rect width="800" height="{y}"/></clipPath><g clip-path="url(#c{int(y)})">{circ(400, y + 10, r, f)}{rays(400, y + 10, r)}</g>'

put(3, bg('#7fc4ec') + '<circle cx="520" cy="230" r="75" fill="#fff" opacity=".35"/>' + circ(520, 230, 58, '#f4f0e4') + dot(500, 215, 10, '#dcd6c4') + dot(540, 250, 13, '#dcd6c4') + dot(530, 205, 6, '#dcd6c4')
    + lab(400, 520, 'The Moon, seen in the day sky', False, 't'))
put(4, bg(NIGHT) + stars([(70, 70), (180, 160), (300, 90), (420, 200), (520, 70), (640, 150), (730, 60), (110, 290), (250, 330), (390, 400), (560, 320), (690, 380), (100, 470), (330, 500), (610, 480)], 9)
    + lab(400, 580, 'Stars: tiny dots in the night sky', True))
put(5, bg('#2c2f6b') + '<rect y="300" width="800" height="300" fill="#f09a63" opacity=".55"/>' + '<rect class="o" x="150" y="420" width="260" height="180" fill="#3a2f4a"/><polygon class="o" points="130,420 430,420 280,330" fill="#4a3f5c"/>'
    + circ(560, 250, 18, '#fffdf2') + '<circle cx="560" cy="250" r="32" fill="#fff6e0" opacity=".25"/>' + arrow(560, 130, 560, 205) + lab(560, 110, 'Venus: a planet', True) + lab(400, 580, 'A bright dot that does not twinkle', True))
put(7, bg('#f7c59a') + sea(380) + sunhalf(380, 80) + '<rect y="377" width="800" height="6" fill="#1f2440"/>' + arrow(640, 200, 640, 372) + lab(640, 180, 'horizon') + lab(400, 560, 'The line where the sea meets the sky'))
put(8, bg('#f7c59a') + ground(400) + circ(640, 300, 60, SUN) + rays(640, 300, 60) + arrow(260, 200, 470, 200) + lab(260, 175, 'EAST') + lab(400, 560, 'The Sun comes up in the east', False, 't'))
put(9, bg('#f2a07a') + ground(400, '#4f8f3a') + circ(160, 300, 60, '#ff9d3a') + rays(160, 300, 60) + arrow(540, 200, 330, 200) + lab(540, 175, 'WEST') + lab(400, 560, 'The Sun goes down in the west', False, 't'))
put(10, '<defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8a0c0"/><stop offset="1" stop-color="#ffd9a0"/></linearGradient></defs>' + bg('url(#g1)') + ground(400, '#6fa84a') + sunhalf(400, 90, '#ffd25a') + lab(400, 520, 'Sunrise: the Sun comes up', False, 't'))
put(11, bg('#f58b4a') + sea(380) + '<rect width="800" height="380" fill="#f9b45c" opacity=".7"/>' + sunhalf(380, 80, '#ff6a2a') + '<path d="M370,400 H430 M350,425 H450 M375,450 H425" stroke="#ffb066" stroke-width="8" stroke-linecap="round"/>' + lab(400, 560, 'Sunset: the Sun goes down', False, 't'))
put(12, bg(SKY) + circ(400, 90, 56, SUN) + rays(400, 90, 56) + ground(480, '#c9b17a') + '<rect class="o" x="380" y="250" width="40" height="230" fill="#8f8f98"/><ellipse cx="400" cy="482" rx="34" ry="8" fill="#6b5a38" opacity=".5"/>'
    + lab(400, 570, 'Noon, Sun overhead: no shadow'))
put(13, bg('#e6d8b8') + '<rect class="o" x="120" y="300" width="560" height="200" rx="100" fill="#c9c4b8"/>'
    + '<polygon class="o" points="400,400 330,230 400,260" fill="#8f8f98"/>'.replace('400,400 330,230 400,260', '400,400 400,250 330,400')
    + '<polygon points="400,400 270,300 262,312" fill="#1f2440" opacity=".35"/>'
    + ''.join(f'<line class="o" x1="400" y1="400" x2="{400 + 235 * math.cos(a)}" y2="{400 - 105 * math.sin(a)}" style="stroke-width:2.5"/>' for a in (0.2, 0.7, 1.2, 1.9, 2.4, 2.9))
    + '<polygon class="o" points="400,400 400,230 370,400" fill="#6b6b78"/>' + '<polygon points="400,400 560,330 570,350" fill="#1f2440" opacity=".35"/>' + lab(400, 560, 'A sundial: the shadow of the pointer shows the hour', False, 't'))
put(15, bg(NIGHT) + stars([(90, 90), (700, 70), (620, 220), (160, 250), (330, 60), (480, 140)], 8) + '<circle cx="400" cy="270" r="100" fill="none" stroke="#6b5f8c" stroke-width="3" stroke-dasharray="8 8"/>' + lab(400, 460, 'New Moon: the Moon is there but we cannot see it', True))
put(16, bg(NIGHT) + stars([(90, 90), (700, 70), (640, 250), (150, 230), (330, 60)], 8) + '<circle cx="400" cy="230" r="150" fill="#fff6e0" opacity=".16"/>' + circ(400, 230, 105, CREAM) + dot(360, 200, 16, '#e9e3cf') + dot(440, 260, 22, '#e9e3cf') + dot(405, 160, 10, '#e9e3cf')
    + house(300, 440, 200, 100).replace('#e8c898', '#7a6a8c') + lab(400, 585, 'Full Moon: a whole round face', True))
put(17, bg('#243066') + '<rect y="380" width="800" height="220" fill="#f0905a" opacity=".5"/>' + crescent(420, 220, 90) + stars([(120, 100), (680, 120), (250, 200)], 7) + ground(520, '#2c3a2a') + lab(400, 575, 'Crescent: a thin curved slice of Moon', True))
put(18, bg('#2a2f6b') + '<rect y="380" width="800" height="220" fill="#f0905a" opacity=".45"/>' + circ(400, 330, 130, '#ffd68a') + dot(360, 300, 20, '#f0bd6a') + dot(440, 350, 26, '#f0bd6a') + ground(430, '#2c3a2a')
    + ''.join(f'<path d="M{40 + k * 110},{470} v-26 m0,8 l-9,-12 m9,12 l9,-12" stroke="#4a7a3a" stroke-width="5" fill="none" stroke-linecap="round"/>' for k in range(8)) + lab(400, 570, 'Moonrise: a big Moon comes up over a field', True))
put(19, bg(NIGHT) + stars([(90, 90), (240, 190), (600, 120), (700, 300), (160, 400), (500, 420)], 7) + '<path d="M60,420 L740,130" stroke="#d9d6ee" stroke-width="3" stroke-dasharray="14 10" opacity=".6"/>' + circ(540, 200, 9, '#fffdf2') + arrow(500, 330, 530, 215) + lab(470, 360, 'a satellite moving across', True) + lab(400, 570, 'It moves steadily and does not twinkle', True))
put(20, bg(NIGHT) + ''.join(line([(400 + 60 * math.cos(a), 280 + 60 * math.sin(a)), (400 + 110 * math.cos(a), 280 + 110 * math.sin(a))], 5, 'stroke="#fde68a"') for a in [k * math.pi / 4 for k in range(8)])
    + '<path d="M400,200 L412,268 L480,280 L412,292 L400,360 L388,292 L320,280 L388,268 Z" fill="#fffdf2"/>' + lab(400, 520, 'Twinkle: a star seems to flicker', True))
put(21, bg('#f3e9d2') + '<rect class="o" x="200" y="90" width="400" height="430" fill="#fff"/><rect class="o" x="200" y="90" width="400" height="80" fill="#e8593b"/>' + circ(400, 70, 10, '#8f8f98') + text(400, 145, 'MONTH', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#e8593b"')
    + ''.join(f'<rect x="{225 + (k % 7) * 52}" y="{190 + (k // 7) * 56}" width="46" height="46" fill="#f3f6fa" stroke="#1f2440" stroke-width="2"/>' for k in range(28))
    + circ(225 + 3 * 52 + 23, 190 + 2 * 56 + 23, 19, '#fde68a') + lab(520, 570, 'A calendar: the Moon shows on one day'))
put(22, bg('#f3e9d2') + ''.join(f'<rect class="o" x="{40 + (k % 10) * 72}" y="{170 + (k // 10) * 100}" width="64" height="64" fill="#fff" style="stroke-width:3"/>' for k in range(30))
    + ''.join(circ(72 + k * 72, 202, 22, NIGHT) for k in range(0))
    + ''.join(circ(72 + (k % 10) * 72, 202 + (k // 10) * 100, 20, '#2a2f6b') + circ(72 + (k % 10) * 72 + 8, 202 + (k // 10) * 100, 18, '#fff') for k in (0, 1, 2) )
    + ''.join(circ(72 + (k % 10) * 72, 202 + (k // 10) * 100, 20, '#fde68a') for k in (14, 15))
    + lab(400, 100, 'A month: about 30 days, one full cycle of the Moon', False, 't'))
put(26, bg(NIGHT) + stars([(120, 90), (680, 110), (230, 220), (580, 250)], 7) + '<path d="M400,120 L412,170 L460,180 L412,192 L400,240 L388,192 L340,180 L388,170 Z" fill="#fffdf2"/>' + lab(400, 100, 'Pole Star', True)
    + '<rect y="400" width="800" height="200" fill="#1f4f7a"/>' + '<path class="o" d="M290,470 L520,470 L480,520 L330,520 Z" fill="#c0541e"/><line class="o" x1="400" y1="470" x2="400" y2="380"/><polygon class="o" points="400,385 470,420 400,450" fill="#fff6e0"/>'
    + arrow(400, 340, 400, 260) + lab(480, 320, 'north', True))
def beach(wx, tide):
    return (f'<clipPath id="t{wx}"><rect x="{wx}" y="0" width="400" height="600"/></clipPath><g clip-path="url(#t{wx})">'
            f'<rect x="{wx}" y="0" width="400" height="600" fill="{SKY}"/><rect x="{wx}" y="{tide}" width="400" height="{600 - tide}" fill="{SEA}"/>'
            f'<path d="M{wx},330 L{wx + 400},560 L{wx + 400},600 L{wx},600 Z" fill="#e8d6a0" class="o"/></g>')
put(27, beach(0, 380) + beach(400, 530) + '<line class="o" x1="400" y1="0" x2="400" y2="600" style="stroke-width:6"/>'
    + lab(200, 70, 'High tide: the sea comes far up', False, 't') + lab(600, 70, 'Low tide: it pulls back', False, 't'))
put(31, bg('#1e2a5c') + stars([(100, 80), (700, 90), (620, 200), (180, 180)], 7) + '<rect class="o" x="260" y="260" width="280" height="260" fill="#f4f0e4"/><path class="o" d="M260,260 Q400,70 540,260 Z" fill="#fff"/>'
    + '<path d="M385,150 L415,150 L430,262 L370,262 Z" fill="#1e2a5c" stroke="#1f2440" stroke-width="3"/>' + '<rect class="o" x="360" y="400" width="80" height="120" fill="#8f8f98"/>' + ground(520, '#2c3a2a') + lab(400, 575, 'An observatory: a slot in the dome opens to the sky', True))
put(32, bg('#0f0b24') + '<path d="M-20,520 Q300,300 820,60" stroke="#d6cdf0" stroke-width="130" fill="none" opacity=".18" stroke-linecap="round"/><path d="M-20,520 Q300,300 820,60" stroke="#efe9ff" stroke-width="50" fill="none" opacity=".25" stroke-linecap="round"/>'
    + stars([(100, 100), (200, 260), (300, 160), (360, 330), (440, 250), (500, 400), (560, 150), (640, 260), (730, 380), (120, 440), (400, 470), (700, 100), (250, 380), (470, 110), (600, 330)], 6) + lab(400, 575, 'The Milky Way: a pale band of countless stars', True))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in o.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
    print(len(o), 'drawn')
