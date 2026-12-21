"""Code-drawn diagrams for Science L5 units on light, magnets, mind, motion and more (flat style).
python3 app/build/drawings_py/l45_h238.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l45_h4 import (el, circ, dot, line, poly, g, arrow, INK, rect, path, thin, dashed, T, title, ground,
                    sc, pol, arc, sine, wl, sun, stars, wrap, tube, CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, BROWN)

out = {}
VIO = '#7a3fb5'
def put(uid, key, body, bgc=CREAM): out[f'{uid}__{key}'] = wrap(f'<rect width="800" height="600" fill="{bgc}"/>' + body)
def sarrow(x1, y1, x2, y2, w=2.5):
    return f'<line class="o" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="stroke-width:{w}" marker-end="url(#a)"/>'
def sarc(cx, cy, r, d0, d1, w=2.5):
    (x0, y0), (x1, y1) = pol(cx, cy, r, d0), pol(cx, cy, r, d1)
    return f'<path class="o n" d="M{x0:.0f},{y0:.0f} A{r},{r} 0 0 {1 if d1 > d0 else 0} {x1:.0f},{y1:.0f}" style="stroke-width:{w}" marker-end="url(#a)"/>'
def lam(nm):
    """Colour of a visible wavelength in nanometres."""
    r, gr, b = ((-(nm - 440) / 60, 0, 1) if nm < 440 else (0, (nm - 440) / 50, 1) if nm < 490 else (0, 1, -(nm - 510) / 20)
                if nm < 510 else ((nm - 510) / 70, 1, 0) if nm < 580 else (1, -(nm - 645) / 65, 0) if nm < 645 else (1, 0, 0))
    return '#%02x%02x%02x' % tuple(round(255 * max(0, min(1, c))) for c in (r, gr, b))
def lx(nm, x0=100, w=600): return x0 + (nm - 400) / 300 * w
def band(x, y, w, h):
    stops = ''.join(f'<stop offset="{(n - 400) / 300:.2f}" stop-color="{lam(n)}"/>' for n in range(400, 701, 20))
    return f'<defs><linearGradient id="rb{x}{y}">{stops}</linearGradient></defs><rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#rb{x}{y})"/>'
def strip(y, lines, label, h=60):
    b = rect(100, y, 600, h, '#15182e', 4)
    for nm, c, wd in lines: b += f'<line x1="{lx(nm):.0f}" y1="{y + 3}" x2="{lx(nm):.0f}" y2="{y + h - 3}" stroke="{c}" stroke-width="{wd}"/>'
    return b + T(100, y - 8, label, 's', 'start')
def dish(x, y, w, f=SKY):
    b = line([(x, y + w * .22), (x, y + w * .5)], 8) + rect(x - w * .15, y + w * .5, w * .3, 8, GREY, 2)
    return b + path(f'M{x - w / 2},{y} Q{x},{y + w * .5} {x + w / 2},{y} Z', f)
def star(x, y, r, f, rays=True):
    b = ''.join(thin(x + math.cos(k * math.pi / 4) * (r + 6), y + math.sin(k * math.pi / 4) * (r + 6), x + math.cos(k * math.pi / 4) * (r + 20), y + math.sin(k * math.pi / 4) * (r + 20), f, 4) for k in range(8)) if rays else ''
    return b + circ(x, y, r, f)

L = 'sci.light.'
U = L + 'invisible-light.L5'
put(U, 'expl.7', title('Sharp radio pictures need huge dishes')
    + circ(130, 260, 60, '#fff') + circ(130, 260, 20, '#6b4a3a') + circ(130, 260, 8, INK) + T(130, 360, 'Eye: pupil 4 mm', 's')
    + dish(420, 200, 330) + T(420, 420, '900 m dish for the same', 's') + T(420, 448, 'sharpness with 21 cm waves', 's')
    + dish(680, 300, 70, '#fff') + T(680, 420, '45 m dish', 's') + T(400, 560, 'Not to scale', 's'))
put(U, 'expl.20', title('Two ways to measure: 67 and 73')
    + ''.join(rect(100, 110 + k * 80, 520, 50, '#f6e2a0') + ''.join(thin(100 + i * 26, 110 + k * 80, 100 + i * 26, 110 + k * 80 + (30 if i % 5 == 0 else 18), INK, 3) for i in range(1, 20)) for k in (0, 1))
    + T(690, 150, '67', 't') + T(690, 230, '73', 't')
    + ''.join(el(120 + k * 90, 360 + (k % 2) * 20, 28, 12, '#c8a2e8', 20 * k - 40) for k in range(8))
    + arrow(150, 470, 60, 470) + arrow(650, 470, 740, 470) + T(400, 300, '?', 't') + T(400, 560, 'Galaxies spreading apart', 's'))
put(U, 'expl.18', title('One cloud, five kinds of light')
    + ''.join(rect(25 + k * 154, 170, 140, 200, c) + el(95 + k * 154, 270, 48 - k * 3 + (k % 2) * 8, 62 - (k % 3) * 8, c2, k * 15) + dot(95 + k * 154, 270, 11 + (k == 4) * 6, '#fff')
              + T(95 + k * 154, 410, nm, 's')
              for k, (nm, c, c2) in enumerate([('Radio', '#3b2060', '#a06ad6'), ('Infrared', '#4a1018', '#ff7a5a'), ('Visible', '#101c3a', '#f2d97a'), ('Ultraviolet', '#1c1050', '#8f7aff'), ('X-ray', '#0c1a1a', '#6fe0d0')]))
    + T(400, 520, 'Same cloud, each light shows something new', 's'))
put(U, 'expl.13', title('A tiny repeating bump: a pulsar')
    + rect(40, 160, 330, 260, '#fff', 4) + wl([(50 + i, 340 - (70 if i % 90 in range(36, 46) else 0) - 4 * math.sin(i / 3)) for i in range(0, 310, 3)], INK, 3)
    + f'<ellipse cx="{50 + 36 + 5}" cy="290" rx="38" ry="64" fill="none" stroke="{RED}" stroke-width="5"/><ellipse cx="{50 + 126 + 5}" cy="290" rx="38" ry="64" fill="none" stroke="{RED}" stroke-width="5"/>'
    + T(205, 460, 'Paper chart: bump every second or so', 's')
    + f'<polygon points="600,300 780,230 780,370" fill="{YEL}" opacity=".6"/><polygon points="600,300 420,230 420,370" fill="{YEL}" opacity=".6"/>'
    + circ(600, 300, 34, '#c8d6f5') + T(600, 460, 'Spinning neutron star', 's') + T(600, 488, 'beam sweeps past Earth', 's'))
def spiral(cx, cy, rot, f):
    pts = [(cx + (24 + 7.5 * t) * math.cos(t * .5 + rot), cy + (24 + 7.5 * t) * math.sin(t * .5 + rot) * .8) for t in range(0, 22)]
    return wl(pts, f, 12)
put(U, 'expl.10', title('The Milky Way glows in radio colour')
    + el(250, 300, 190, 150, '#1c1650') + ''.join(spiral(250, 300, r, '#ff9ad0') for r in (0, math.pi)) + circ(250, 300, 22, '#ffd95a') + T(250, 500, 'From above: arms of hydrogen', 's')
    + circ(600, 250, 28, '#fff') + dot(600, 250, 10, RED) + wl(sine(640, 250, 140, 28, 40), BLUE, 5)
    + T(600, 330, 'One hydrogen atom', 's') + thin(640, 360, 780, 360, INK, 3) + thin(640, 350, 640, 370) + thin(780, 350, 780, 370)
    + T(710, 395, '21 cm wave', 's'))
put(U, 'expl.9', title('A dish gathers radio waves')
    + path('M150,300 Q330,520 510,300 Z', SKY) + thin(330, 410, 330, 480, INK, 8) + rect(295, 480, 70, 14, GREY, 3)
    + ''.join(dashed([(x, 110), (x, 410 - (x - 330) ** 2 / 294), (330, 336)], BLUE, 4) for x in (200, 260, 400, 460))
    + thin(165, 300, 330, 336, INK, 4) + thin(495, 300, 330, 336, INK, 4) + circ(330, 336, 13, RED)
    + T(330, 85, 'Radio waves arrive', 's') + T(330, 545, 'Aerial at the focus', 's')
    + rect(560, 150, 220, 130, '#fff', 8) + wl([(575, 215), (765, 215)], '#b87333', 14) + T(670, 185, 'Wire close-up', 's')
    + ''.join(circ(590 + k * 28, 215, 6, BLUE) for k in range(7)) + arrow(600, 255, 740, 255)
    + T(670, 320, 'electrons move', 's') + T(670, 346, 'to and fro', 's'))

U = L + 'lasers.L5'
def downs(x0, n, ytip, ydir):
    return ''.join(thin(x0 + k * 90, ytip - ydir * 60, x0 + k * 90, ytip - ydir * 6, GREEN, 6)
                   + f'<polygon points="{x0 + k * 90 - 10},{ytip - ydir * 16} {x0 + k * 90 + 10},{ytip - ydir * 16} {x0 + k * 90},{ytip}" fill="{GREEN}"/>' for k in range(n))
put(U, 'expl.6', title('A ruby laser')
    + rect(200, 255, 330, 90, '#f4a6b8') + rect(200, 255, 22, 90, '#ffe9ef', 3) + rect(508, 255, 22, 90, '#ffe9ef', 3)
    + ''.join(f'<ellipse cx="{240 + k * 36}" cy="300" rx="12" ry="72" fill="none" stroke="#7fc4d8" stroke-width="8"/>' for k in range(8))
    + downs(250, 3, 235, 1) + downs(250, 3, 365, -1)
    + thin(530, 300, 760, 300, RED, 8) + T(400, 130, 'Green light from the flash lamp', 's') + T(400, 490, 'Spiral glass lamp around the pink rod', 's') + T(650, 270, 'Red beam', 's'))
put(U, 'expl.7', title('Waves that fit between two mirrors')
    + rect(120, 110, 560, 130, '#e9f5fb', 8) + rect(100, 110, 20, 130, STEEL, 3) + rect(680, 110, 20, 130, STEEL, 3)
    + wl([(130 + i, 175 + 45 * math.sin(i / 540 * 3 * math.pi)) for i in range(0, 541, 4)], RED, 5)
    + wl([(130 + i, 175 - 45 * math.sin(i / 540 * 3 * math.pi)) for i in range(0, 541, 4)], RED, 5)
    + T(400, 270, 'Light standing in a laser tube', 's')
    + rect(120, 340, 40, 160, '#c9a46a') + circ(150, 420, 8, YEL)
    + wl([(160 + i, 420 + 50 * math.sin(i / 480 * 3 * math.pi)) for i in range(0, 481, 4)], '#b8651b', 7)
    + wl([(160 + i, 420 - 50 * math.sin(i / 480 * 3 * math.pi)) for i in range(0, 481, 4)], '#b8651b', 7)
    + rect(640, 360, 20, 120, GREY, 3) + T(400, 560, 'A rope on a door handle: three loops, same idea', 's'))
put(U, 'expl.13', title('What each light does to the eye')
    + el(520, 300, 150, 130, '#fff') + path('M370,300 Q360,300 372,250 Q350,300 372,350 Q360,300 370,300Z', '#cfe8f5')
    + path('M370,235 Q330,300 370,365', '#bfe3f5') + el(420, 300, 20, 55, '#e6f0f8') + path('M610,205 Q680,300 610,395', '#e8593b', 8) + T(690, 300, 'retina', 's', 'start')
    + thin(60, 235, 360, 235, VIO, 7) + T(120, 215, 'Ultraviolet: front surface', 's', 'start')
    + thin(60, 300, 610, 300, GREEN, 7) + T(120, 330, 'Green: reaches retina', 's', 'start')
    + thin(60, 365, 470, 365, '#b0302b', 7) + T(120, 400, 'Infrared: stops inside', 's', 'start'))

U = L + 'light-fingerprints.L5'
def prism(x, y, s=1): return poly([(x, y - 70 * s), (x - 65 * s, y + 45 * s), (x + 65 * s, y + 45 * s)], '#d8eef8')
put(U, 'expl.0', title('A prism fans white light into colours')
    + thin(40, 240, 250, 290, '#fff', 12) + thin(40, 240, 250, 290, INK, 3) + prism(300, 270)
    + ''.join(thin(335, 270 + (nm - 550) * 0.0, 520, 190 + (nm - 400) / 300 * 160, lam(nm), 9) for nm in range(400, 701, 30))
    + rect(520, 170, 40, 200, '#e4dccb') + band(520, 190, 40, 160)
    + T(690, 200, 'violet', 's', 'start') + T(690, 358, 'red', 's', 'start')
    + thin(590, 190, 590, 350, INK, 4) + ''.join(thin(590, 190 + k * 32, 606, 190 + k * 32, INK, 3) for k in range(6))
    + T(616, 198, '400', 's', 'start') + T(616, 350, '700', 's', 'start') + T(400, 545, 'Wavelength in nanometres (nm)', 's'))
put(U, 'expl.3', title('Each element has its own bright lines')
    + strip(110, [(656, RED, 5), (486, '#4fd8e6', 4), (434, '#6a7bff', 4), (410, '#9a50ff', 4)], 'Hydrogen')
    + strip(250, [(589, '#ffd400', 6), (590, '#ffbf00', 3)], 'Sodium')
    + strip(390, [(546, '#7fff3a', 5), (577, '#ffe000', 4), (436, '#6a7bff', 4), (405, '#9a50ff', 4)], 'Mercury')
    + ''.join(T(lx(n), 520, str(n), 's') for n in (400, 500, 600, 700)) + T(400, 565, 'Wavelength in nanometres', 's'))
sol = ''.join(f'<line x1="{lx(n):.0f}" y1="190" x2="{lx(n):.0f}" y2="330" stroke="#1f2440" stroke-width="{w}"/>' for n, w in
              ((410, 2), (434, 2), (453, 1), (486, 4), (517, 3), (527, 2), (550, 1), (589, 5), (627, 2), (656, 4), (687, 3), (397, 5)))
put(U, 'expl.7', title('Dark lines cross the Sun\'s colours')
    + band(100, 190, 600, 140) + sol
    + ''.join(thin(lx(n), 335, lx(n), 365, INK, 3) + T(lx(n), 395, c, 't') for n, c in ((397, 'H'), (486, 'F'), (589, 'D'), (656, 'C')))
    + T(400, 480, 'Gaps where cooler gas in the Sun', 's') + T(400, 510, 'swallowed those colours', 's'))
def starspec(x, c, name, temp, depth):
    return star(x, 200, 42, c) + T(x, 300, name, 's') + band(x - 90, 330, 180, 70) + ''.join(thin(x - 90 + 180 * (n - 400) / 300, 330, x - 90 + 180 * (n - 400) / 300, 400, INK, depth) for n in (410, 434, 486, 656)) + T(x, 430, temp, 's')
put(U, 'expl.12', title('Star colour, heat and hydrogen lines')
    + starspec(160, '#cfe3ff', 'Blue-white', 'hot', 1) + starspec(400, '#ffffff', 'White', 'warm', 6) + starspec(640, '#ff9a4a', 'Orange', 'cool', 1)
    + thin(70, 500, 730, 500, INK, 6) + f'<polygon points="70,500 88,490 88,510" fill="{INK}"/>' + T(100, 545, 'hotter', 's', 'start') + T(700, 545, 'cooler', 's', 'end') + T(400, 545, 'temperature', 's'))
def shifted(y, dx, label): return strip(y, [(n + dx, '#f2f2f2', 3) for n in (434, 486, 589, 656)], label, 50)
put(U, 'expl.14', title('Moving stars shift their lines')
    + ''.join(circ(400 + 14 * k, 190, 32 * k, 'none').replace('class="o"', 'class="o" style="stroke:#4aa3df;stroke-width:3"') for k in range(1, 5))
    + star(400, 190, 18, ORG, False) + arrow(380, 190, 330, 190) + T(160, 290, 'waves bunched: towards us', 's') + T(620, 290, 'stretched', 's')
    + shifted(350, -22, 'Moving towards us: lines slide to blue') + shifted(465, 22, 'Moving away: lines slide to red'))


def card(x, y, w, h, f='#fff'): return rect(x, y, w, h, f, 6) + circ(x + w / 2, y + 8, 6, RED)
put(U, 'expl.18', title('Names for new lines: right and wrong')
    + card(60, 160, 200, 120, '#e8f7e2') + T(160, 215, 'helium', 't') + line([(125, 245), (150, 262), (200, 232)], 7, 'stroke="#3b8f2c"')
    + card(300, 160, 200, 120) + thin(320, 205, 480, 205, RED, 6) + T(400, 215, 'nebulium', 't')
    + card(540, 160, 200, 120) + thin(560, 205, 720, 205, RED, 6) + T(640, 215, 'coronium', 't')
    + arrow(400, 290, 400, 360) + arrow(640, 290, 640, 360)
    + card(300, 385, 200, 90, '#e8f7e2') + T(400, 440, 'oxygen', 't') + card(540, 385, 200, 90, '#e8f7e2') + T(640, 440, 'iron', 't')
    + T(400, 545, 'New element? Often a known one in odd conditions', 's'))
put(U, 'expl.1', title('A disc splits white light by colour')
    + path('M80,330 L720,330 L720,400 L80,400 Z', '#c9ced8')
    + ''.join(thin(90 + k * 13, 330, 90 + k * 13, 318, INK, 3) for k in range(48))
    + thin(290, 110, 400, 320, '#f8f8f8', 12) + thin(290, 110, 400, 320, INK, 2)
    + thin(400, 320, 520, 90, BLUE, 7) + thin(400, 320, 600, 110, GREEN, 7) + thin(400, 320, 710, 150, RED, 7)
    + T(520, 75, 'blue', 's') + T(620, 95, 'green', 's') + T(730, 135, 'red', 's')
    + T(240, 100, 'white light', 's') + T(400, 460, 'Fine ridges on the surface', 's'))

U = L + 'living-light.L5'
def bluepanel(x, y, w, h):
    return (f'<defs><linearGradient id="bp{x}{y}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fc4ee"/><stop offset="1" stop-color="#1c4a7a"/></linearGradient></defs>'
            f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="url(#bp{x}{y})"/>')
def belly(cx, cy, s, f, lights):
    b = el(0, 0, 100, 34, f) + path('M90,0 L135,-30 L135,30 Z', f) + path('M-20,-30 Q10,-58 40,-30 Z', f)
    if lights: b += ''.join(circ(-60 + k * 24, 18, 6, '#fff7a8') for k in range(7))
    return g(b, cx, cy, s)
put(U, 'expl.9', title('Hiding by glowing against dim light above')
    + bluepanel(40, 100, 340, 330) + belly(210, 300, 1.2, '#10253d', False) + T(210, 480, 'Dark outline: easy to see', 's')
    + bluepanel(420, 100, 340, 330) + belly(590, 300, 1.2, '#2f6a9c', True) + T(590, 480, 'Belly lights on: hard to see', 's')
    + T(210, 140, 'dim light from above', 's') + T(590, 140, 'dim light from above', 's'))
put(U, 'expl.10', title('A squid grows its own lamp of bacteria')
    + g(el(0, 0, 130, 60, '#f4a6b8') + path('M130,0 L200,-30 L200,30 Z', '#f4a6b8') + circ(-80, -15, 12, '#fff') + dot(-82, -15, 6)
        + ''.join(line([(-110 + k * 22, 55), (-110 + k * 22 - 4, 100)], 6) for k in range(5))
        + el(10, 52, 42, 22, '#cfe9a8'), 230, 220, 1)
    + thin(240, 285, 520, 330, INK, 3) + circ(590, 370, 130, '#fff')
    + ''.join(el(520 + (k * 37) % 140, 320 + (k * 53) % 100, 15, 7, '#cfe83a', (k * 37) % 180) for k in range(14))
    + el(700, 195, 15, 7, '#7f8896', 20) + T(700, 160, 'dark one,', 's') + T(700, 235, 'outside', 's')
    + T(590, 530, 'Pouch packed with glowing bacteria', 's') + T(230, 400, 'Squid, side view', 's'))
put(U, 'expl.12', title('A jellyfish\'s glow, step by step')
    + path('M130,330 Q130,120 330,120 Q530,120 530,330 Z', '#cfe9f5') + el(330, 330, 200, 22, '#bfe0ee')
    + f'<ellipse cx="330" cy="330" rx="200" ry="22" fill="none" stroke="#7fe08a" stroke-width="10"/>'
    + T(330, 430, 'Glowing ring on the bell rim', 's')
    + circ(150, 510, 34, BLUE) + T(150, 575, 'protein 1', 's') + wl([(190, 510), (230, 490), (260, 530), (300, 505)], '#8ec8ff', 6)
    + circ(350, 510, 34, '#7fe08a') + T(350, 575, 'protein 2', 's') + T(570, 520, 'blue spark', 's', 'start') + T(570, 548, 'then green glow', 's', 'start'))
put(U, 'expl.18', title('A fish with its own red torch')
    + rect(40, 90, 720, 40, '#cfe8a8', 8) + T(400, 121, 'sunlit surface', 's')
    + rect(40, 130, 720, 420, '#17406e', 8)
    + dashed([(120, 140), (160, 260), (140, 380), (180, 500)], '#cfe8a8', 5)
    + path('M290,350 Q340,300 430,325 L520,295 L510,350 L520,405 L430,375 Q340,400 290,350 Z', '#25343d') + circ(318, 335, 9, '#fff') + dot(316, 335, 4)
    + thin(300, 372, 290, 440, '#25343d', 4) + circ(290, 446, 7, '#fff7a8')
    + thin(325, 345, 640, 330, '#ff2a2a', 6) + el(660, 330, 24, 12, '#ff7a6a') + ''.join(thin(655 + k * 8, 342, 650 + k * 8, 356, '#ff7a6a', 3) for k in range(3))
    + T(660, 380, 'shrimp, lit', 's') + T(660, 405, 'by red light', 's') + T(400, 585, 'Many deep animals cannot see red', 's'))

U = L + 'refraction.L5'
def lens(x, y, h, w=34, f='#cfe9f5', thin_mid=False):
    d = f'M{x},{y - h} Q{x + w},{y} {x},{y + h} Q{x - w},{y} {x},{y - h} Z' if not thin_mid else f'M{x - 20},{y - h} Q{x + 6},{y} {x - 20},{y + h} L{x + 20},{y + h} Q{x - 6},{y} {x + 20},{y - h} Z'
    return path(d, f)
put(U, 'expl.3', title('A lens makes the ant fill more of your view')
    + g(el(0, 0, 40, 18, '#6b3a2b') + circ(-48, 0, 15, '#6b3a2b') + circ(46, 0, 12, '#6b3a2b'), 640, 160, .8)
    + circ(70, 160, 30, '#fff') + dot(70, 160, 10)
    + thin(100, 160, 640, 150, GREY, 3) + thin(100, 160, 640, 170, GREY, 3) + T(380, 210, 'Far (25 cm): a small angle', 's')
    + g(el(0, 0, 40, 18, '#6b3a2b') + circ(-48, 0, 15, '#6b3a2b') + circ(46, 0, 12, '#6b3a2b'), 400, 440, .8)
    + circ(70, 440, 30, '#fff') + dot(70, 440, 10) + lens(220, 440, 55)
    + thin(100, 440, 400, 365, GREY, 3) + thin(100, 440, 400, 515, GREY, 3) + T(400, 560, 'Close (5 cm) through a lens: a wide angle', 's'))
put(U, 'expl.6', title('Short-sighted eye: a thin-centred lens helps')
    + rect(60, 90, 240, 70, '#fff', 8) + T(180, 138, '-2.00', 't')
    + el(210, 330, 120, 95, '#fff') + path('M95,330 Q80,300 95,270 Q110,300 95,330Z', '#cfe9f5') + path('M290,260 Q330,330 290,400', '#e8593b', 7)
    + ''.join(thin(40, 290 + k * 40, 100, 290 + k * 40, YEL, 5) + thin(100, 290 + k * 40, 255, 330, YEL, 5) for k in (0, 1))
    + T(210, 450, 'Focus falls short', 's')
    + el(580, 330, 120, 95, '#fff') + path('M465,330 Q450,300 465,270 Q480,300 465,330Z', '#cfe9f5') + path('M660,260 Q700,330 660,400', '#e8593b', 7)
    + lens(420, 330, 70, 30, '#cfe9f5', True)
    + ''.join(thin(380, 290 + k * 40, 405, 290 + k * 40, YEL, 5) + thin(405, 290 + k * 40, 672, 330, YEL, 5) for k in (0, 1))
    + T(580, 450, 'Focus on the retina', 's') + T(580, 500, 'Thin-centred lens', 's'))
put(U, 'expl.11', title('From a hair down to a virus')
    + rect(70, 200, 70, 180, '#6b4a3a', 20) + T(105, 420, 'hair', 's') + T(105, 446, '70 µm wide', 's')
    + circ(250, 290, 34, '#e8593b') + el(250, 290, 14, 8, '#b02a1a') + T(250, 420, 'red blood cell', 's') + T(250, 446, '7 µm', 's')
    + el(400, 290, 28, 10, '#9bd36b') + T(400, 420, 'bacterium', 's') + T(400, 446, '1 µm', 's')
    + dashed([(515, 150), (515, 380)], RED, 4) + T(515, 130, '200 nanometres', 's')
    + circ(640, 290, 9, '#c8a2e8') + ''.join(thin(640 + math.cos(k * math.pi / 4) * 9, 290 + math.sin(k * math.pi / 4) * 9, 640 + math.cos(k * math.pi / 4) * 17, 290 + math.sin(k * math.pi / 4) * 17, '#7a3fb5', 3) for k in range(8))
    + T(640, 420, 'virus', 's') + T(640, 446, '100 nm', 's') + T(400, 520, 'Not to scale', 's'))
def hexpack(cx, cy, R, r):
    b, dy = '', r * math.sqrt(3)
    for row in range(-12, 13):
        for col in range(-12, 13):
            x, y = cx + col * 2 * r + (r if row % 2 else 0), cy + row * dy
            if math.hypot(x - cx, y - cy) <= R - r: b += circ(round(x), round(y), r - 1, '#cfe9f5')
    return b
put(U, 'expl.12', title('One lens, many pupils')
    + circ(110, 220, 22, '#cfe9f5') + T(110, 290, 'your pupil, 7 mm', 's')
    + circ(480, 310, 220, '#fff') + hexpack(480, 310, 220, 22) + T(480, 580, 'lens, 70 mm: area of 100 pupils', 's'))
put(U, 'expl.13', title('Lens colours vs mirror')
    + lens(300, 210, 100, 30) + ''.join(thin(60, y, 300, y, '#ddd', 5) for y in (140, 280))
    + ''.join(thin(300, y, 420, 210, BLUE, 5) + thin(300, y, 530, 210, RED, 5) for y in (140, 280))
    + dot(420, 210, 8, BLUE) + dot(530, 210, 8, RED) + T(420, 292, 'blue focus', 's') + T(560, 262, 'red focus', 's')
    + T(160, 100, 'white light', 's') + T(160, 345, 'Lens: colours bend differently', 's', 'start')
    + path('M690,380 Q590,470 690,560', 'none', 8) + ''.join(thin(80, y, 662, y, '#ddd', 5) + thin(662, y, 600, 470, '#d89f2a', 5) for y in (410, 530)) + thin(80, 470, 640, 470, '#ddd', 5)
    + dot(600, 470, 8, '#d89f2a') + T(420, 590, 'Mirror: every colour to one point', 's'))
put(U, 'expl.14', title('Fastest path bends where speed changes')
    + rect(20, 90, 370, 210, '#f3dca4', 6) + rect(20, 300, 370, 260, '#8ec8ee', 6) + T(110, 330, 'water: slower', 's') + T(250, 125, 'sand: faster', 's')
    + dashed([(60, 140), (340, 460)], GREY, 4) + line([(60, 140), (262, 300), (340, 460)], 7, 'stroke="#e8593b"')
    + rect(40, 125, 40, 30, BROWN, 3) + circ(340, 460, 15, '#fff') + circ(340, 460, 7, RED)
    + rect(410, 90, 370, 210, '#e9f5fb', 6) + rect(410, 300, 370, 260, '#8ec8ee', 6) + T(520, 125, 'air', 's') + T(520, 540, 'water', 's')
    + line([(460, 130), (595, 300), (690, 480)], 7, 'stroke="#f2a516"') + dashed([(595, 300), (595, 220)], INK, 3) + dashed([(595, 300), (595, 400)], INK, 3))
put(U, 'expl.17', title('A bacterium that finds the light')
    + circ(400, 300, 140, '#9bd36b') + circ(400, 300, 122, '#cfe8a8') + ''.join(thin(60, y, 400 - math.sqrt(140 ** 2 - (y - 300) ** 2), y, YEL, 5) + thin(400 - math.sqrt(140 ** 2 - (y - 300) ** 2), y, 538, 300, YEL, 5) for y in (230, 300, 370))
    + circ(538, 300, 14, '#fff6a0') + T(540, 360, 'bright spot', 's', 'start') + arrow(330, 500, 230, 500) + T(420, 515, 'swims towards the light', 's', 'start') + T(160, 200, 'light rays', 's'))
def ship(x, y, op=1):
    return f'<g opacity="{op}">' + g(poly([(-40, 0), (40, 0), (28, 22), (-28, 22)], '#6b3a2b') + thin(0, 0, 0, -40, INK, 4) + poly([(2, -38), (2, -8), (24, -8)], '#fff'), x, y) + '</g>'
def eye(x, y, r=12): return circ(x, y, r, '#fff') + dot(x, y, r * .45)
def ray(d, col=YEL): return path(d, 'none', 3, col, 'marker-end="url(#a)"')
put(U, 'expl.15', title('A ship that is really below the horizon')
    + rect(0, 80, 800, 520, '#cfe9f5', 0) + path('M0,430 Q400,330 800,520 L800,600 L0,600 Z', '#4aa3df')
    + ship(660, 470) + ray('M650,430 Q500,230 92,383') + dashed([(60, 392), (800, 380)], GREY, 3) + eye(60, 392) + T(60, 450, 'watcher on shore', 's', 'start')
    + ship(250, 290, .5) + T(250, 245, 'image floats in the sky', 's') + T(580, 560, 'ship hidden by the curve of the sea', 's') + T(560, 355, 'straight line of sight', 's'))
put(U, 'expl.16', title('Mirage: the sky looks like water')
    + rect(0, 80, 800, 300, '#bfe3f5', 0) + rect(0, 380, 800, 40, '#f8c9a0', 0) + rect(0, 420, 800, 180, '#e3c27a', 0)
    + ray('M600,80 C500,250 450,400 380,415 C300,425 200,370 144,339') + eye(112, 322) + T(112, 295, 'eye', 's')
    + el(430, 440, 120, 12, '#8ec8ee') + T(430, 500, 'shimmering patch', 's') + T(620, 150, 'sky light', 's')
    + T(640, 405, 'hot air near ground', 's') + T(400, 565, 'The eye sees sky light coming from the ground', 's'))
U = L + 'shadows.L5'
def row(x): return g(rect(0, -8, 120, 16, STEEL, 2), x, 440, 1, -20) + thin(x + 60, 420, x + 60, 470, INK, 6)
put(U, 'expl.14', title('Panel rows spaced so no shadow falls behind')
    + ground(470, '#c9b17a') + sun(60, 190, 34) + row(130) + row(320)
    + dashed([(100, 150), (243, 399), (307, 470)], YEL, 4) + thin(150, 470, 307, 470, INK, 10)
    + arc(130, 440, 50, 90, 70, False) + T(100, 418, 'tilt', 's')
    + T(400, 530, 'December noon: the Sun is at its lowest', 's') + T(400, 565, 'It ends just before the back row', 's'))
def analemma(cx, cy, k=8, kd=5.5):
    pts = {}
    for n in range(0, 366, 3):
        b = 2 * math.pi * (n - 81) / 365
        e = 9.87 * math.sin(2 * b) - 7.53 * math.cos(b) - 1.5 * math.sin(b)
        pts[n] = (cx + e * k, cy - 23.45 * math.sin(b) * kd)
    return pts
ana = analemma(230, 300)
eot = [-10, -14, -8, 0, 3, 0, -5, -3, 5, 14, 16, 5]
put(U, 'expl.9', title('The Sun\'s noon spot traces a figure of eight')
    + wl(list(ana.values()) + [ana[0]], '#e8a317', 4) + ''.join(dot(x, y, 4, RED) for x, y in list(ana.values())[::6])
    + ''.join(circ(*ana[n], 8, '#fff') + T(ana[n][0] + (24 if ana[n][0] > 230 else -24), ana[n][1] + 7, m, 's', 'start' if ana[n][0] > 230 else 'end')
              for n, m in ((0, 'Jan'), (90, 'Apr'), (171, 'Jun'), (273, 'Oct'), (333, 'Dec')))
    + rect(480, 150, 290, 300, '#fff', 6) + thin(500, 300, 750, 300, GREY, 3) + wl([(510 + i * 20, 300 - e * 7) for i, e in enumerate(eot)], RED, 5)
    + T(625, 135, 'Sun time minus clock time', 's') + T(625, 485, 'January to December', 's') + T(505, 185, 'ahead', 's', 'start') + T(505, 435, 'behind', 's', 'start'))
def bowl(x):
    t = (x - 220) / 360
    return 330 + 280 * t - 280 * t * t
def shadow_poly():
    px, py, m = 215, 300, math.tan(math.radians(12))
    xs = [x for x in range(221, 580) if bowl(x) <= py + m * (x - px)]
    xi = xs[0] if xs else 580
    return [(px, py)] + [(x, bowl(x)) for x in range(220, xi + 1, 6)] + [(xi, py + m * (xi - px))]
put(U, 'expl.12', title('A low Sun throws long shadows on the Moon')
    + path('M0,330 L215,330 L215,300 L225,330 Q400,470 580,330 L800,330 L800,600 L0,600 Z', '#b9bcc6')
    + poly(shadow_poly(), '#4a4e63')
    + ''.join(arrow(30 + k * 70, 70 + k * 45, 190 + k * 70, 70 + k * 45 + 160 * math.tan(math.radians(12))) for k in range(3)) + sun(40, 60, 22)
    + g(rect(-30, -22, 60, 22, '#e8e8f0', 4) + circ(-18, 4, 9, GREY) + circ(18, 4, 9, GREY) + thin(0, -22, 0, -50, INK, 4) + thin(0, -50, 14, -50, YEL, 5), 690, 326)
    + T(400, 520, 'Crater rim shadow stretches far across the floor', 's') + T(690, 255, 'rover', 's'))

U = L + 'what-is-light.L5'
def ringed(r, col='#d8c89a'): return f'<circle cx="610" cy="380" r="{r}" fill="none" stroke="{col}" stroke-width="3"/>'
put(U, 'expl.4', title('A bright dot in the middle of a shadow')
    + circ(50, 170, 20, YEL) + thin(75, 170, 190, 170, YEL, 5) + rect(190, 110, 14, 120, '#6b6f80', 3) + rect(380, 100, 14, 140, '#e4dccb', 3)
    + path('M205,112 Q300,150 385,170', 'none', 4, YEL) + path('M205,228 Q300,190 385,170', 'none', 4, YEL) + T(197, 260, 'round disc', 's') + T(387, 270, 'screen', 's')
    + circ(610, 380, 170, '#f2e6c8') + ringed(100) + ringed(112) + ringed(122) + circ(610, 380, 88, '#3a3d4e') + circ(610, 380, 8, '#fff6a0')
    + T(610, 585, 'Front view of the screen', 's'))
put(U, 'expl.7', title('Light crosses empty space; sound cannot')
    + rect(150, 120, 500, 100, '#15182e', 6) + stars(14) + circ(80, 170, 50, YEL) + circ(710, 170, 45, BLUE)
    + wl(sine(160, 170, 480, 22, 50), YEL, 5) + T(400, 255, 'Space: no air at all', 's')
    + path('M280,500 L280,380 Q280,340 400,340 Q520,340 520,380 L520,500 Z', '#e9f5fb') + rect(260, 500, 280, 20, STEEL, 4)
    + path('M370,470 Q370,415 400,415 Q430,415 430,470 Z', '#d8a53a') + circ(400, 478, 7, INK) + thin(400, 415, 400, 380, INK, 3)
    + T(400, 570, 'Air pumped out of the jar: the bell cannot be heard', 's'))
def marks(x, y, h, op): return f'<rect x="{x}" y="{y}" width="14" height="{h}" fill="#f2a516" opacity="{op:.2f}"/>'
def slits(x, label, detector):
    b = ''.join(rect(x + 130, y0, 14, y1 - y0, '#6b6f80', 3) for y0, y1 in ((120, 235), (255, 325), (345, 460)))
    b += circ(x + 20, 290, 18, YEL) + thin(x + 40, 290, x + 128, 245, YEL, 3) + thin(x + 40, 290, x + 128, 335, YEL, 3)
    b += rect(x + 300, 110, 14, 360, '#e4dccb', 3) + T(x + 170, 80, label, 's')
    for y in (245, 335):
        b += thin(x + 144, y, x + 298, y, YEL, 3) if detector else thin(x + 144, y, x + 298, y - 100, YEL, 3) + thin(x + 144, y, x + 298, y + 100, YEL, 3)
    return b + (circ(x + 165, 245, 11, RED) if detector else '') + T(x + 170, 520, 'a detector watches the slits' if detector else 'nothing watches', 's')
put(U, 'expl.14', title('Watching changes the pattern')
    + slits(20, 'Watched', True) + ''.join(marks(320, y - 14, 28, 1) for y in (245, 335))
    + slits(420, 'Not watched', False)
    + ''.join(marks(720, 150 + k * 42, 22, .3 + .7 * math.cos((k - 3.5) * .45) ** 2) for k in range(8)))
put(U, 'expl.16', title('Bigger and bigger, same stripes')
    + ''.join(arrow(150 + k * 250, 280, 150 + k * 250, 350) for k in range(3))
    + dot(150, 190, 6, BLUE) + T(150, 100, 'electron', 's')
    + circ(400, 190, 40, '#f4c8c0') + dot(400, 190, 8, RED) + T(400, 100, 'atom', 's')
    + circ(650, 190, 46, '#d8b4f0') + ''.join(thin(650 + 46 * math.cos(a), 190 + 46 * math.sin(a), 650 - 46 * math.cos(a), 190 - 46 * math.sin(a), VIO, 2) for a in (0, 1, 2)) + T(650, 100, 'football molecule', 's')
    + ''.join(marks(40 + col * 250 + k * 20, 380, 120, .3 + .7 * math.cos((k - 4) * .5) ** 2) for col in range(3) for k in range(9))
    + T(400, 560, 'The same striped pattern appears each time', 's'))
put(U, 'expl.15', title('What is in the dark gap?')
    + ''.join(el(110 + k * 193, 190, 85, 62, '#fff') for k in range(4))
    + circ(110, 195, 22, RED) + wl(sine(235, 190, 130, 22, 45), BLUE, 5)
    + wl(sine(432, 205, 136, 16, 50), BLUE, 5) + circ(452, 185, 14, RED)
    + line([(689, 245), (689, 205)], 5) + line([(689, 215), (655, 175)], 4) + line([(689, 215), (723, 175)], 4) + line([(689, 205), (689, 150)], 4) + line([(655, 175), (640, 150)], 3) + line([(723, 175), (738, 150)], 3)
    + circ(80, 420, 30, YEL) + T(80, 480, 'lamp', 's') + circ(720, 420, 30, '#c9ced8') + dot(720, 420, 10, RED) + T(720, 480, 'detector', 's')
    + dashed([(130, 420), (670, 420)], GREY, 4) + T(400, 480, 'the gap: nobody looks inside', 's'))
put(U, 'expl.11', title('A torch pours light; the dark room gets a few')
    + rect(30, 240, 110, 70, STEEL, 8) + ''.join(dot(160 + (k * 47) % 190, 250 + (k * 29) % 60 + (k // 6) * 4, 4, '#f2a516') for k in range(60))
    + ''.join(dot(160 + (k * 23) % 200, 200 + (k * 31) % 150, 4, '#f2a516') for k in range(60)) + T(190, 440, 'torch: a dense spray', 's')
    + rect(430, 160, 340, 270, '#15182e', 10) + ''.join(dot(450 + k * 40, 200 + (k * 61) % 160, 5, '#ffe28a') for k in range(5))
    + eye(740, 300, 18) + T(600, 470, 'dark room: a few separate bits', 's'))

M = 'sci.magnets.'
def bar(cx, cy, w=140, h=44, s=1):
    return g(rect(-w / 2, -h / 2, w / 2, h, RED, 4) + rect(0, -h / 2, w / 2, h, BLUE, 4) + T(-w / 4, 8, 'N', 's') + T(w / 4, 8, 'S', 's'), cx, cy, s)
def bez(p0, p1, p2, p3, n=22):
    pts = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        pts.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0], u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return pts
def loops(cx, cy, hw, sizes=((35, 1), (70, 1.3), (105, 1.6))):
    return [bez((cx - hw - 4, cy), (cx - hw - hs * sp, cy + sg * hs * 1.4), (cx + hw + hs * sp, cy + sg * hs * 1.4), (cx + hw + 4, cy)) for hs, sp in sizes for sg in (-1, 1)]
def dashes(pts, col=INK, w=3):
    return ''.join(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{a[0] + (b[0] - a[0]) * .6:.0f}" y2="{a[1] + (b[1] - a[1]) * .6:.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' for a, b in zip(pts, pts[1:]))
def tufts(cx, cy, hw):
    return ''.join(dashes([(cx + sgn * (hw + 6 + i * 4), cy + math.tan(math.radians(a)) * i * 4) for i in range(8)]) for sgn in (-1, 1) for a in (-60, -30, 0, 30, 60))
def ring(x, y, r, col=RED): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="4" stroke-dasharray="8 6"/>'
def shade(cx, cy, hw, n):
    return (f'<defs><radialGradient id="sh{n}"><stop offset="0" stop-color="{INK}" stop-opacity=".75"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></radialGradient></defs>'
            + ''.join(f'<circle cx="{cx + s * hw}" cy="{cy}" r="120" fill="url(#sh{n})"/>' for s in (-1, 1)))
U = M + 'poles.L5'
put(U, 'expl.11', title('Filings gather thickest at the poles')
    + ''.join(dashes(p) for p in loops(400, 320, 70, ((50, 1), (100, 1.2), (150, 1.4)))) + tufts(400, 320, 70) + bar(400, 320, 140, 44)
    + ring(305, 320, 56) + ring(495, 320, 56) + circ(400, 162, 18, '#fff') + thin(400, 162, 394, 150, RED, 4) + thin(400, 162, 406, 174, BLUE, 4)
    + T(160, 215, 'strong: thick tufts', 's') + T(640, 215, 'strong', 's') + T(400, 520, 'weaker along the sides, with a compass on a chain', 's'))
panel = lambda body, x, label: sc(body, x, 300, .75) + T(x, 480, label, 's')
small = ((25, 1), (50, 1.15), (75, 1.3))
put(U, 'expl.12', title('One magnet, three ways to draw its field')
    + panel(''.join(dashes(p) for p in loops(0, 0, 70, small)) + tufts(0, 0, 70) + bar(0, 0, 140, 44, 1.1), 135, 'filings')
    + panel(''.join(wl(p, INK, 4) for p in loops(0, 0, 70, small[:2])) + bar(0, 0, 140, 44, 1.1), 400, 'a few neat lines')
    + panel(shade(0, 0, 70, 1) + bar(0, 0, 140, 44, 1.1), 665, 'smooth shading'))
put(U, 'expl.8', title('Stronger magnets lift more')
    + ''.join(rect(95 + k * 190, 520 - h, 70, h, c, 4) for k, (h, c) in enumerate(((25, '#c9b17a'), (65, '#e8a98a'), (120, '#f2c14e'), (230, '#8ec8ee'))))
    + el(130, 150, 55, 42, '#4a4a55') + rect(275, 120, 90, 60, '#2a2a30', 4) + g(path('M-45,40 L-45,-10 Q-45,-50 0,-50 Q45,-50 45,-10 L45,40 L25,40 L25,-8 Q25,-28 0,-28 Q-25,-28 -25,-8 L-25,40 Z', '#9aa0aa'), 510, 135)
    + circ(700, 150, 48, '#e4e8ee') + circ(700, 150, 22, '#c0c6d0')
    + T(130, 245, 'lodestone', 's') + T(320, 245, 'ferrite', 's') + T(510, 245, 'alnico', 's') + T(700, 245, 'neodymium', 's') + T(400, 570, 'Bar: how much each can lift', 's'))
put(U, 'expl.4', title('Pull falls fast, then slowly')
    + rect(40, 250, 430, 24, '#f6e2a0', 3) + ''.join(thin(60 + k * 40, 250, 60 + k * 40, 268 if k % 5 else 274, INK, 3) for k in range(11))
    + rect(60, 220, 24, 30, STEEL, 3) + T(72, 205, 'clip', 's') + bar(370, 200, 100, 40) + arrow(300, 140, 220, 140) + T(260, 120, 'slide in', 's') + T(72, 310, '0', 's')
    + thin(540, 460, 540, 110, INK, 5) + thin(540, 460, 760, 460, INK, 5) + wl([(545 + i, 450 - 320 * math.exp(-i / 45)) for i in range(0, 211, 5)], RED, 6)
    + T(650, 505, 'distance', 's') + '<text class="s" transform="translate(500 290) rotate(-90)" text-anchor="middle">pull</text>')
def tick(x, y): return line([(x - 14, y), (x - 4, y + 12), (x + 16, y - 14)], 7, 'stroke="#3b8f2c"')
put(U, 'expl.2', title('A fair test: keep everything else the same')
    + ''.join(rect(110, 100 + k * 85, 580, 66, '#fff', 8) + tick(150, 135 + k * 85) + T(190, 142 + k * 85, t, 't', 'start')
              for k, t in enumerate(('same clips', 'same pole of the magnet', 'same surface', 'other magnets far away', 'three tries each'))))
U = M + 'electromagnets.L5'
put(U, 'expl.8', title('A circle needs a push towards the centre')
    + ring(200, 320, 130, INK) + circ(330, 320, 22, RED) + arrow(330, 300, 330, 220) + arrow(310, 320, 240, 320)
    + T(250, 355, 'push in', 's') + T(330, 195, 'moving', 's') + dot(200, 320, 6)
    + circ(600, 320, 150, 'none') + ''.join(g(rect(-14, -14, 28, 28, RED, 3), 600 + 150 * math.cos(k * math.pi / 8), 320 + 150 * math.sin(k * math.pi / 8), 1, k * 22.5) for k in range(16))
    + T(600, 530, 'Top view: a ring of magnets', 's') + T(600, 558, 'bends the beam', 's'))
U = M + 'compass-and-earth.L5'
def cell(x, y, body, label): return rect(x, y, 360, 210, '#fff', 10) + sc(body, x, y, 1) + T(x + 180, y + 237, label, 's')
spoon = el(180, 130, 140, 50, '#e4e8ee') + g(el(0, 0, 40, 26, '#4a4a55') + rect(40, -6, 80, 12, '#4a4a55', 3), 180, 120, 1, -35) + dot(180, 130, 4)
fishbowl = el(180, 140, 120, 60, '#8ec8ee') + g(path('M-50,0 Q-10,-30 40,-10 L70,-30 L60,0 L70,30 L40,10 Q-10,30 -50,0 Z', '#7b7f8c') + dot(-30, -4, 4, '#fff'), 180, 125, 1, -20)
leafneedle = el(180, 140, 120, 60, '#8ec8ee') + el(180, 135, 70, 24, GREEN) + thin(110, 135, 250, 135, STEEL, 6) + thin(215, 135, 250, 135, RED, 6)
modern = circ(180, 120, 80, '#fff') + g(poly([(0, -70), (10, 0), (-10, 0)], RED) + poly([(0, 70), (10, 0), (-10, 0)], BLUE), 180, 120) + T(180, 53, 'N', 's')
put(U, 'expl.23', title('Four compasses, old to new')
    + cell(30, 70, spoon, 'Lodestone spoon on a plate') + cell(410, 70, fishbowl, 'Iron fish in a bowl') + cell(30, 320, leafneedle, 'Needle on a floating leaf') + cell(410, 320, modern, 'Modern compass'))
U = M + 'magnets-and-materials.L5'
put(U, 'expl.13', title('Inside a meteorite: a metal pattern')
    + el(260, 300, 190, 150, '#4a4a55') + el(260, 300, 160, 120, '#c9ced8')
    + ''.join(thin(130 + k * 36 + a, 200 + (k % 3) * 6, 250 + k * 36 + a - 100, 400, '#7b7f8c', 4) for k in range(5) for a in (0,))
    + ''.join(thin(120 + k * 36, 400 - (k % 3) * 8, 220 + k * 36, 200, '#7b7f8c', 4) for k in range(5))
    + circ(600, 300, 140, '#fff') + ''.join(circ(550 + col * 50 + (25 if row % 2 else 0), 230 + row * 43, 20, RED if row % 2 else BLUE) for row in range(4) for col in range(2))
    + thin(400, 270, 480, 290, GREY, 3) + T(260, 500, 'Cut and polished', 's') + T(600, 500, 'Zoom: two kinds of atoms,', 's') + T(600, 528, 'alternate layers', 's'))

U = 'sci.nothing-and-forever.infinity.L5'
rows = ('31415926', '71828182', '41421356', '50000000', '62831853', '16180339', '27182818', '99999999')
newd = ''.join(str((int(r[i]) + 1) % 10) for i, r in enumerate(rows))
put(U, 'expl.9', title('A number missing from any list')
    + ''.join(thin(270 + i * 50, 125 + i * 45 + 20, 270 + i * 50, 500, '#d8c89a', 3) for i in range(8))
    + ''.join(T(230, 135 + r * 45, '0.', 's', 'end') + ''.join(T(270 + c * 50, 135 + r * 45, d, 't') for c, d in enumerate(row)) for r, row in enumerate(rows))
    + ''.join(ring(270 + i * 50, 125 + i * 45, 20, RED) for i in range(8))
    + T(230, 540, '0.', 's', 'end') + ''.join(T(270 + i * 50, 540, d, 't') for i, d in enumerate(newd))
    + T(400, 585, 'Change every circled digit: the new number is not on the list', 's'))
def cellbox(x, label, body): return rect(x - 70, 150, 140, 220, '#fff', 8) + sc(body, x, 260, 1) + T(x, 410, label, 's')
raya = dot(-40, 0, 8) + sarrow(-40, 0, 55, 0)
linea = thin(-50, 0, 50, 0, INK, 4) + f'<polygon points="-58,0 -42,-9 -42,9" fill="{INK}"/><polygon points="58,0 42,-9 42,9" fill="{INK}"/>'
sheet = poly([(-45, -20), (35, -20), (50, 25), (-30, 25)], '#cfe9f5') + sarrow(-10, 0, -10, -60) + sarrow(-10, 0, -10, 60) + sarrow(-10, 0, -62, 0) + sarrow(-10, 0, 70, 0)
cube = rect(-30, -30, 60, 60, '#cfe9f5', 2) + sarrow(0, 0, 0, -65) + sarrow(0, 0, 0, 65) + sarrow(0, 0, -65, 0) + sarrow(0, 0, 65, 0) + sarrow(0, 0, 50, -50) + sarrow(0, 0, -50, 50)
loop = ring(0, 0, 50, INK) + ''.join(thin(50 * math.cos(k * math.pi / 3.5), 50 * math.sin(k * math.pi / 3.5), 62 * math.cos(k * math.pi / 3.5), 62 * math.sin(k * math.pi / 3.5), INK, 3) for k in range(7)) + sarrow(-8, -50, 8, -50)
put(U, 'expl.11', title('Ways something can go on forever')
    + cellbox(80, 'ray', raya) + cellbox(240, 'line', linea) + cellbox(400, 'plane', sheet) + cellbox(560, 'space', cube) + cellbox(720, 'loop of days', loop))

U = 'sci.motion.spinning.L5'
top = path('M-50,-10 L50,-10 L0,110 Z', '#e8593b') + rect(-8, -50, 16, 42, '#6b4a3a', 3) + el(0, -10, 50, 12, '#f2a516')
fuzzy = f'<defs><radialGradient id="fz"><stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient></defs><circle cx="580" cy="290" r="80" fill="url(#fz)"/>'
put(U, 'expl.21', title('A spinning top and an electron')
    + sc(top, 190, 250, 1.4) + path('M110,170 Q190,120 270,170', 'none', 3, INK, 'marker-end="url(#a)"') + T(190, 450, 'spinning top: clear spin', 's')
    + fuzzy + dot(580, 290, 8, INK) + path('M500,200 Q580,150 660,200', 'none', 5, GREY, 'stroke-dasharray="8 7"') + T(580, 150, '?', 't') + T(580, 450, 'electron: no picture of a spin', 's'))
pl = [('Mercury', 12, '59 days', '#b8a89a'), ('Venus', 22, '243 days', '#e8c97a'), ('Earth', 22, '24 hours', '#4aa3df'), ('Mars', 16, '25 hours', '#d9674a'),
      ('Jupiter', 40, '10 hours', '#e0b080'), ('Saturn', 30, '11 hours', '#e8d28a'), ('Uranus', 28, '17 hours', '#8fe0e0'), ('Neptune', 28, '16 hours', '#4a6fe0')]
def planet(k, name, r, day, col):
    x = 40 + k * 100
    b = circ(x, 280, r, col)
    if name == 'Saturn': b += el(x, 280, 46, 10, 'none', -15)
    if name == 'Uranus': b += thin(x, 280 - r - 22, x, 280 + r + 22, INK, 3) + sarc(x, 280, r + 16, 30, 150)
    else: b += sarc(x, 280, r + 14, 60, -60) if name == 'Venus' else sarc(x, 280, r + 14, -60, 60)
    return b + T(x, 405, name, 's') + T(x, 435, day, 's')
put(U, 'expl.14', title('Planets spin at different speeds')
    + ''.join(planet(k, *p) for k, p in enumerate(pl)) + T(400, 510, 'Venus spins the other way; Uranus lies on its side', 's') + T(400, 545, 'Sizes not to scale', 's'))
U = 'sci.motion.swings-and-pendulums.L5'
put(U, 'expl.18', title('Each timekeeper is checked by the next')
    + g(thin(0, 0, 0, 70, INK, 4) + circ(0, 80, 14, YEL) + thin(-30, 0, 30, 0, INK, 6), 400, 105) + T(400, 215, 'pendulum', 's')
    + circ(630, 300, 36, BLUE) + el(630, 300, 36, 12, 'none') + T(690, 372, 'spinning Earth', 's')
    + g(poly([(-26, -10), (0, -34), (26, -10), (26, 22), (0, 40), (-26, 22)], '#e4e8ee'), 400, 470) + T(400, 560, 'quartz crystal', 's')
    + circ(170, 300, 9, RED) + el(170, 300, 36, 14, 'none') + el(170, 300, 36, 14, 'none', 60) + T(170, 380, 'atom', 's')
    + arrow(470, 150, 570, 250) + arrow(600, 360, 470, 440) + arrow(330, 440, 220, 360) + arrow(190, 245, 330, 150))
U = 'sci.motion.speed.L5'
put(U, 'expl.19', title('Distance, time and speed go round')
    + T(400, 130, 'distance', 't') + T(620, 400, 'time', 't') + T(180, 400, 'speed', 't')
    + arrow(470, 150, 590, 360) + arrow(540, 400, 270, 400) + arrow(150, 360, 330, 150)
    + thin(330, 280, 470, 280, YEL, 6) + circ(400, 330, 8, RED) + el(400, 330, 26, 10, 'none') + el(400, 330, 26, 10, 'none', 60)
    + T(400, 520, 'speed = distance / time', 's'))
def speedbar(y, label, kmh, v):
    return T(40, y + 8, label, 's', 'start') + rect(250, y - 18, max(8, 330 * math.log10(v / 100) / math.log10(700000 / 100)), 36, '#f2a516', 6) + T(260 + max(8, 330 * math.log10(v / 100) / math.log10(700000 / 100)), y + 8, kmh, 's', 'start')
put(U, 'expl.13', title('A ladder of speeds (each bar is much longer)')
    + speedbar(480, 'fast train', '300 km/h', 300) + speedbar(390, 'jet airliner', '900 km/h', 900)
    + speedbar(300, 'rocket in orbit', '28 000 km/h', 28000) + speedbar(210, 'Parker Solar Probe', '690 000 km/h', 690000) + T(400, 565, 'Log scale: each step is many times faster', 's'))

U = 'sci.motion.momentum.L5'
put(U, 'expl.9', title('A bounce keeps only part of the height')
    + rect(180, 100, 14, 400, '#f6e2a0', 3) + ''.join(thin(180, 500 - k * 40, 200 + (12 if k in (6, 10) else 0), 500 - k * 40, INK, 3) for k in range(11))
    + T(165, 108, '100 cm', 's', 'end') + T(165, 268, '60 cm', 's', 'end') + T(165, 508, '0', 's', 'end')
    + rect(180, 500, 560, 16, '#c9b17a', 2) + circ(300, 100, 20, RED) + dashed([(300, 125), (300, 478)], INK, 3)
    + path('M300,480 Q380,180 470,260 Q500,285 520,480', 'none', 3, GREY, 'stroke-dasharray="8 7"') + circ(445, 260, 20, RED) + dashed([(195, 260), (420, 260)], GREY, 3)
    + T(430, 95, 'dropped from 100 cm', 's', 'start') + T(560, 255, 'bounces to 60 cm', 's', 'start'))
put(U, 'expl.15', title('The Moon drifts away as Earth slows')
    + el(250, 300, 135, 105, '#bfe3f5') + circ(250, 300, 100, BLUE) + el(250, 300, 100, 30, 'none') + sarc(250, 300, 125, 330, 30, 3)
    + ring(610, 300, 30, GREY) + circ(660, 300, 30, '#c9ced8')
    + dashed([(350, 300), (565, 300)], GREY, 3) + sarrow(640, 360, 700, 360, 3)
    + T(250, 460, 'Earth: two tidal bulges', 's') + T(250, 490, 'its spin slows', 's') + T(640, 460, 'Moon now', 's') + T(620, 240, 'earlier', 's')
    + T(660, 520, '3.8 cm a year further out', 's'))
put(U, 'expl.20', title('A stretching balloon stretches the light wave')
    + circ(200, 300, 60, '#f4a6b8') + ''.join(dot(200 + 30 * math.cos(k), 300 + 30 * math.sin(k) * (1 if k % 2 else -1), 5, INK) for k in range(1, 8))
    + wl(sine(150, 300, 100, 14, 25), BLUE, 4) + T(200, 400, 'small balloon', 's')
    + circ(580, 300, 130, '#f4a6b8') + ''.join(dot(580 + 65 * math.cos(k), 300 + 65 * math.sin(k) * (1 if k % 2 else -1), 5, INK) for k in range(1, 8))
    + wl(sine(490, 300, 180, 14, 50), BLUE, 4) + T(580, 480, 'big balloon: longer wave', 's'))

U = 'sci.planet-earth.landforms.L5'
put(U, 'expl.10', title('A river carries mountains to the plain')
    + poly([(0, 380), (90, 190), (160, 270), (250, 140), (370, 380)], '#9aa0aa') + poly([(250, 140), (225, 180), (250, 170), (275, 185)], '#fff') + poly([(90, 190), (72, 222), (92, 212), (112, 226)], '#fff')
    + poly([(300, 380), (420, 400), (800, 400), (800, 440), (0, 440), (0, 380)], '#a9794a')
    + ''.join(rect(440, 440 + i * 30, 360, 30, c, 0) for i, c in enumerate(('#c9a46a', '#a98450', '#d8b87e', '#9a7440')))
    + path('M255,200 Q260,300 330,350 Q380,385 450,392 L790,392', 'none', 14, '#8a5a2a')
    + T(150, 100, 'mountains', 's') + T(400, 300, 'fast, steep: carries silt', 's', 'start') + T(620, 365, 'slow on flat plain', 's') + T(620, 580, 'silt drops in layers', 's') + T(200, 480, 'rock worn down', 's'))
U = 'sci.mind.brain-and-nerves.L5'
gates = ''.join(rect(130 + k * 100, 405, 22, 30, GREEN if k < 3 else RED, 3) for k in range(6))
put(U, 'expl.4', title('A nerve signal travels gate by gate')
    + rect(60, 100, 680, 210, '#fff', 8) + wl([(80, 270), (300, 270), (320, 250), (340, 150), (360, 250), (380, 270), (720, 270)], RED, 5) + T(400, 130, 'voltage along the nerve', 's')
    + rect(60, 410, 680, 20, '#f6e2a0', 8) + gates
    + ''.join(dot(141 + k * 100 + o, 372 + 10 * (j % 2), 5, BLUE) for k in range(3) for j, o in enumerate((-10, 8)))
    + ''.join(sarrow(141 + k * 100, 345, 141 + k * 100, 395) for k in range(3))
    + T(250, 480, 'open gates: charged dots rush in', 's') + T(580, 480, 'still closed', 's') + T(400, 540, 'One spike moves along the nerve', 's'))
def wiring(x, n, thick, seed):
    r, b = seed, rect(x, 170, 200, 200, '#fff', 6)
    pts = []
    for _ in range(n + 2):
        r = (r * 1103515245 + 12345) % 2147483648; px = x + 15 + r % 170
        r = (r * 1103515245 + 12345) % 2147483648; pts.append((px, 185 + r % 170))
    for i in range(n):
        j = (i * 7 + 3) % len(pts)
        b += thin(pts[i][0], pts[i][1], pts[j][0], pts[j][1], INK, 3 if i < thick else 1.5)
    return b + ''.join(dot(px, py, 4, RED) for px, py in pts)
put(U, 'expl.14', title('Wiring in a growing brain')
    + wiring(60, 6, 0, 7) + wiring(300, 34, 0, 11) + wiring(540, 12, 4, 5)
    + T(160, 410, 'at birth: sparse', 's') + T(400, 410, 'about age 3: dense', 's') + T(640, 410, 'adult: strong paths', 's'))
U = 'sci.mind.thinking-without-brains.L5'
put(U, 'expl.7', title('A slime mould finds the short way')
    + tube('M100,300 L700,300', 44, '#d8d8e0') + tube('M100,300 L100,130 L700,130 L700,300', 44, '#d8d8e0') + tube('M300,300 L300,440', 44, '#d8d8e0') + tube('M520,300 L520,210', 44, '#d8d8e0')
    + dashed([(300, 310), (300, 430)], '#f2d16b', 5) + dashed([(520, 290), (520, 215)], '#f2d16b', 5)
    + tube('M100,300 L700,300', 20, '#f2c200') + el(100, 300, 26, 17, '#f4e9b8') + el(700, 300, 26, 17, '#f4e9b8')
    + T(580, 365, 'thick yellow: the shortest route', 's') + T(400, 100, 'long way round: given up', 's') + T(300, 485, 'dead end', 's') + T(520, 185, 'dead end', 's') + T(400, 560, 'Oat flakes at both ends', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
