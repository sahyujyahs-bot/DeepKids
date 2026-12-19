"""Card-front pictures (flat style) for Science L3 card games: life beyond Earth, moons, sun safety, sound, waves,
crystals, dissolving, evaporation, black holes, galaxies, atoms.
python3 app/build/drawings_py/card_h344.py <out dir>   writes <slug>.svg; render with render_svg.js, then card_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, line, poly, text, g, arrow, INK

out = {}
CREAM, RED, BLUE, GREEN, YEL, GREY, ORG, PINK, SKY, STEEL, BROWN, NIGHT, WHITE = '#fff6e0', '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#f4a6b8', '#bfe3f5', '#c9ced8', '#a9794a', '#26305c', '#ffffff'
def P(slug, body, bg=CREAM): out[slug] = wrap(f'<rect width="800" height="600" fill="{bg}"/>' + body)
def rect(x, y, w, h, f, r=8, rot=0): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"' + (f' transform="rotate({rot} {x+w/2} {y+h/2})"' if rot else '') + '/>'
def path(d, f='none', w=None): return f'<path class="o" d="{d}" fill="{f}"' + (f' style="stroke-width:{w}"' if w else '') + '/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def T(x, y, s, c='t'): return text(x, y, s, c)
def stars(n=40): return ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*97)%600}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def sun(x, y, r=60):
    b = ''.join(thin(x + math.cos(a) * (r + 12), y + math.sin(a) * (r + 12), x + math.cos(a) * (r + 40), y + math.sin(a) * (r + 40), ORG, 7) for a in [i * math.pi / 6 for i in range(12)])
    return b + circ(x, y, r, YEL)
def drop(x, y, s=1, f=BLUE): return g(f'<path class="o" d="M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z" fill="{f}"/>', x, y, s)
def ground(y, f='#c9a46a'): return rect(-20, y, 840, 640 - y, f, 0)
def pile(x, y, w, h, f, dots=None):
    b = path(f'M{x-w},{y} Q{x-w*.3},{y-h*1.5} {x},{y-h} Q{x+w*.3},{y-h*1.5} {x+w},{y} Z', f)
    for k in range(14): b += dot(x - w * .6 + (k * 37) % int(w * 1.2), y - 8 - (k * 23) % int(h * .6 + 1), 4, dots or INK)
    return b
def bowl(x, y, f, dots=None):
    b = rect(x - 130, y, 260, 20, STEEL, 10)
    return path(f'M{x-120},{y+10} Q{x},{y-110} {x+120},{y+10} Z', f) + pile(x, y - 5, 90, 70, f, dots) + path(f'M{x-150},{y} L{x+150},{y} Q{x+130},{y+110} {x},{y+115} Q{x-130},{y+110} {x-150},{y} Z', STEEL)
def bottle(x, y, f, cap=RED, lab=None, s=1):
    b = rect(-45, -20, 90, 170, f, 22) + rect(-22, -70, 44, 55, f, 8) + rect(-26, -92, 52, 28, cap, 6)
    if lab: b += rect(-45, 40, 90, 60, WHITE, 6)
    return g(b, x, y, s)
def jar(x, y, f, lid=RED, s=1, lab=None):
    b = rect(-90, -70, 180, 190, f, 30) + rect(-98, -105, 196, 42, lid, 10)
    if lab: b += rect(-70, 0, 140, 70, WHITE, 6)
    return g(b, x, y, s)
def lemon(x, y, s=1): return g(el(0, 0, 80, 56, YEL, -15) + el(-78, -18, 12, 8, YEL, -15) + el(78, 18, 12, 8, YEL, -15) + leaf_(30, -52), x, y, s)
def leaf_(x, y): return el(x, y, 28, 12, GREEN, -35)
def spoon(x, y, rot=0, f=STEEL, s=1): return g(el(0, 0, 38, 26, f) + rect(34, -8, 150, 16, f, 8), x, y, s, rot)
def glass(x, y, fill=None, s=1):
    b = (path('M-80,-120 L80,-120 L65,110 Q0,125 -65,110 Z', fill or SKY) if fill != 'none' else path('M-80,-120 L80,-120 L65,110 Q0,125 -65,110 Z', '#eaf6fb'))
    return g(b, x, y, s)
def cloud(x, y, s=1, f=WHITE): return g(circ(-50, 10, 45, f) + circ(10, -15, 60, f) + circ(65, 15, 42, f) + rect(-80, 10, 180, 45, f, 20), x, y, s)

# ---------- life beyond earth
P('curdpot', ground(470, '#d9c7a3') + rect(190, 190, 420, 250, STEEL, 40) + rect(170, 185, 460, 36, '#b3b9c6', 14) + el(400, 205, 215, 34, WHITE)
  + path('M165,260 Q120,260 125,310 Q130,340 170,330', 'none', 12) + path('M635,260 Q680,260 675,310 Q670,340 630,330', 'none', 12) + spoon(430, 190, -20, '#d8dce6', .8)
  + rect(250, 290, 30, 120, '#f1f3f7', 12))
P('ventmicrobes', rect(-20, 480, 840, 140, '#5a4a3a', 0) + path('M330,490 L360,230 L440,230 L470,490 Z', '#3b3b46')
  + ''.join(circ(380 + (k % 3) * 20, 200 - k * 55, 18 + k * 5, '#f28c28') for k in range(4)) + path('M120,500 Q160,420 210,500 Z', '#8a5a3a') + path('M580,500 Q640,380 700,500 Z', '#8a5a3a')
  + ''.join(el(x, y, 14, 8, '#7ab648', r) for x, y, r in ((300, 450, 20), (500, 440, -30), (270, 520, 0), (530, 510, 25))), '#2d6a9f')
P('lakevida', rect(-20, 330, 840, 290, '#eaf4fb', 0) + el(400, 450, 250, 90, '#7cc4e8') + el(400, 450, 250, 90, 'none') + path('M120,330 L180,230 L240,330 Z', '#fff') + path('M560,330 L640,200 L720,330 Z', '#fff')
  + ''.join(circ(300 + k * 55, 440 + (k % 2) * 25, 9, '#7ab648') for k in range(5)) + sun(110, 110, 38), '#bfe3f5')
P('desert', sun(640, 120, 55) + path('M-20,420 Q150,300 300,400 Q450,280 600,390 Q720,330 830,400 L830,620 L-20,620 Z', '#d9a066') + path('M-20,520 Q200,450 400,520 Q600,460 830,520 L830,620 L-20,620 Z', '#e8bb7e')
  + ''.join(thin(150 + k * 90, 560, 170 + k * 90, 580, BROWN, 4) for k in range(6)) + path('M330,440 L380,430 L360,470 Z', '#a9794a'), '#bfe3f5')

# ---------- moons
bands = lambda cx, cy, r: ''.join(f'<ellipse cx="{cx}" cy="{cy+d}" rx="{r*math.sqrt(1-(d/r)**2)*.98}" ry="{r*.09}" fill="{c}"/>' for d, c in ((-.5 * r, '#e8a86b'), (-.1 * r, '#b5703e'), (.3 * r, '#e8a86b'), (.62 * r, '#c98a55')))
P('jupmoons', stars() + circ(330, 300, 150, '#f0d3a8') + bands(330, 300, 150) + el(330, 300, 150, 150, 'none') + circ(570, 170, 22, '#d9d2c0') + circ(640, 270, 18, '#f6c744') + circ(560, 400, 28, '#b8a78c') + circ(680, 470, 24, '#8a8f99'), NIGHT)
P('dustmoon', stars() + circ(300, 330, 190, '#d7d7de') + circ(230, 280, 34, '#b3b3bd') + circ(350, 420, 26, '#b3b3bd') + circ(380, 250, 20, '#b3b3bd') + circ(610, 150, 13, '#a9794a')
  + thin(560, 175, 590, 160, '#fff6e0', 3) + thin(540, 195, 575, 178, '#fff6e0', 3), NIGHT)
P('meteor', stars(30) + path('M120,80 L600,330 L590,345 L110,100 Z', '#ffd56a') + circ(610, 335, 16, WHITE) + rect(-20, 480, 840, 140, '#1b2142', 0) + path('M-20,480 L90,420 L200,480 Z', '#10152d') + path('M520,480 L650,400 L800,480 Z', '#10152d'), NIGHT)
P('meteorite', rect(-20, 340, 840, 280, '#eef6fb', 0) + path('M-20,340 Q200,300 400,340 Q600,380 830,320 L830,360 L-20,360 Z', '#cfe3ef') + path('M250,420 L330,350 L470,350 L560,420 L500,500 L300,500 Z', '#3d3a40')
  + circ(390, 400, 12, '#5a5660') + circ(470, 440, 9, '#5a5660'), '#bfe3f5')

# ---------- sun safety
P('eclipseglasses', rect(110, 220, 580, 150, '#d9b98a', 28) + rect(150, 250, 220, 90, '#14141f', 36) + rect(430, 250, 220, 90, '#14141f', 36) + rect(70, 270, 70, 40, '#d9b98a', 8) + rect(660, 270, 70, 40, '#d9b98a', 8)
  + sun(400, 120, 28), '#bfe3f5')
P('welderglass', rect(160, 150, 480, 300, '#d9d9e0', 26) + rect(205, 195, 390, 210, '#1d2b1d', 12) + T(400, 320, '14', 't').replace('class="t"', 'class="t" style="fill:#e9f5d9;font-size:60px;stroke:none"'))
def sg(x, y, s=1, f='#1b1b27'): return g(el(-90, 0, 72, 55, f) + el(90, 0, 72, 55, f) + path('M-20,-8 Q0,-30 20,-8', 'none', 8) + thin(-160, -10, -190, -30, INK, 8) + thin(160, -10, 190, -30, INK, 8), x, y, s)
P('sunglasses', sg(400, 320, 1.5) + sun(130, 110, 36), '#bfe3f5')
P('sunglasses3', sg(300, 170, 1, '#2d4a7a') + sg(400, 300, 1, '#1b1b27') + sg(500, 430, 1, '#7a2d3a'), '#bfe3f5')
P('binoculars', rect(250, 140, 110, 280, '#3d4256', 40) + rect(440, 140, 110, 280, '#3d4256', 40) + rect(350, 230, 100, 60, '#575c75', 8) + circ(305, 140, 62, '#2a2d3c') + circ(495, 140, 62, '#2a2d3c') + circ(305, 140, 38, '#8fd0ee') + circ(495, 140, 38, '#8fd0ee')
  + rect(255, 400, 100, 60, '#2a2d3c', 14) + rect(445, 400, 100, 60, '#2a2d3c', 14))
P('xrayfilm', rect(180, 90, 440, 420, '#14141f', 14) + ''.join(path(f'M400,{190+k*50} Q300,{170+k*50} 250,{215+k*50}', 'none', 14).replace('class="o"', 'class="o" stroke="#cfd6e8"') + path(f'M400,{190+k*50} Q500,{170+k*50} 550,{215+k*50}', 'none', 14).replace('class="o"', 'class="o" stroke="#cfd6e8"') for k in range(5))
  + rect(388, 150, 24, 300, '#cfd6e8', 10), '#e7e1d0')
P('scratchglasses', rect(110, 220, 580, 150, '#d9b98a', 28) + rect(150, 250, 220, 90, '#14141f', 36) + rect(430, 250, 220, 90, '#14141f', 36) + thin(180, 260, 340, 330, YEL, 6) + circ(520, 295, 14, YEL) + thin(520, 295, 520, 520, '#ffd56a', 8) + sun(400, 100, 30), '#bfe3f5')
P('camera', rect(130, 220, 540, 270, '#3d4256', 30) + rect(280, 170, 130, 60, '#3d4256', 10) + circ(400, 360, 110, '#2a2d3c') + circ(400, 360, 75, '#8fd0ee') + circ(400, 360, 30, '#3d6fa0') + circ(590, 270, 18, RED) + rect(150, 240, 100, 30, '#575c75', 8) + sun(640, 110, 34), '#e7e1d0')
P('cd', circ(400, 300, 220, '#d9dde8') + path('M400,80 A220,220 0 0 1 620,300 L520,300 A120,120 0 0 0 400,180Z', '#f0c8f0') + path('M400,520 A220,220 0 0 1 180,300 L280,300 A120,120 0 0 0 400,420Z', '#b8e8f0') + circ(400, 300, 62, CREAM) + circ(400, 300, 24, '#8f8f98'))

# ---------- sound
def vstrings(x1, y1, x2, y2, n=4, off=10): return ''.join(thin(x1, y1 + k * off - 15, x2, y2 + k * off * .5 - 8, INK, 2) for k in range(n))
P('veena', g(el(-250, 0, 85, 70, '#c98a55') + rect(-190, -18, 420, 36, '#a9794a', 12) + circ(250, -10, 55, '#c98a55') + circ(-250, 0, 28, '#fff6e0') + rect(150, -26, 70, 8, '#fff6e0', 3)
  + ''.join(thin(-210, k * 8 - 12, 280, k * 5 - 12, INK, 2) for k in range(4)), 400, 330, 1, -20))
P('tabla', el(260, 400, 130, 40, '#5a3a24') + rect(130, 270, 260, 130, '#c98a55', 30) + el(260, 270, 130, 40, '#f4e8d0') + el(260, 270, 55, 18, '#2a2a30')
  + el(530, 410, 110, 36, '#a9794a') + rect(420, 300, 220, 110, '#b3b9c6', 30) + el(530, 300, 110, 36, '#f4e8d0') + el(530, 300, 45, 14, '#2a2a30'))
P('bansuri', rect(80, 270, 640, 60, '#e8bb7e', 28) + ''.join(circ(260 + k * 80, 300, 14, '#5a3a24') for k in range(6)) + circ(150, 300, 10, '#5a3a24') + rect(560, 270, 14, 60, '#c9333b', 4) + rect(100, 270, 14, 60, '#c9333b', 4))
P('bell', rect(220, 70, 360, 30, '#a9794a', 8) + thin(400, 100, 400, 170, INK, 8) + path('M290,420 Q300,200 400,170 Q500,200 510,420 L540,450 L260,450 Z', '#e8bb7e') + rect(262, 440, 276, 22, '#c99a4a', 8) + circ(400, 490, 24, '#a9794a') + thin(400, 462, 400, 480, INK, 5) + ''.join(thin(300 + k * 100, 350, 300 + k * 100, 360, '#c99a4a', 5) for k in range(2)))
P('dhol', path('M180,230 Q400,170 620,230 L620,370 Q400,430 180,370 Z', '#c98a55') + el(180, 300, 38, 80, '#f4e8d0') + el(620, 300, 38, 80, '#f4e8d0') + ''.join(thin(190 + k * 55, 235 + (k % 2) * 4, 215 + k * 55, 365, RED, 6) for k in range(8)) + rect(380, 120, 26, 100, '#d9b98a', 10, 30))
P('cooker', rect(150, 330, 500, 200, STEEL, 24) + path('M170,330 Q400,150 630,330 Z', '#b3b9c6') + rect(110, 400, 60, 28, '#3d4256', 8) + rect(630, 400, 60, 28, '#3d4256', 8) + rect(370, 150, 60, 50, '#575c75', 8) + rect(385, 120, 30, 38, '#8f8f98', 6)
  + path('M390,100 Q360,60 400,30', 'none', 6).replace('class="o"', 'class="o" stroke="#cfd6e8"') + path('M420,100 Q460,60 420,30', 'none', 6).replace('class="o"', 'class="o" stroke="#cfd6e8"'))
P('tumbler', glass(330, 330, 'none', 1.1).replace('#eaf6fb', STEEL) + spoon(560, 180, 30, '#d8dce6', .9) + ''.join(thin(500 + k * 25, 120 - k * 6, 520 + k * 25, 90 - k * 6, GREY, 4) for k in range(3)))
P('ghatam', el(400, 300, 190, 190, '#c25a3a') + rect(300, 100, 200, 70, '#c25a3a', 20) + el(400, 100, 100, 26, '#7a3a24') + path('M260,300 Q400,260 540,300', 'none', 5) + path('M270,350 Q400,320 530,350', 'none', 5) + circ(370, 230, 14, '#e8a07a') + circ(450, 380, 14, '#e8a07a'))
P('shehnai', g(rect(-250, -20, 360, 40, '#a9794a', 12) + path('M110,-20 L260,-70 L260,70 L110,20 Z', '#d9a066') + ''.join(circ(-130 + k * 50, 0, 8, '#2a2a30') for k in range(5)) + rect(-290, -12, 50, 24, RED, 6), 400, 310, 1, -12))
P('damru', path('M250,170 L550,170 Q430,300 550,430 L250,430 Q370,300 250,170 Z', '#c98a55') + el(400, 170, 150, 32, '#f4e8d0') + el(400, 430, 150, 32, '#f4e8d0') + path('M400,300 Q250,300 220,460', 'none', 5) + circ(220, 470, 20, RED) + path('M400,300 Q550,300 580,460', 'none', 5) + circ(580, 470, 20, RED))
P('manjira', circ(250, 300, 100, '#e8c050') + circ(250, 300, 36, '#c99a2a') + circ(550, 300, 100, '#e8c050') + circ(550, 300, 36, '#c99a2a') + path('M250,200 Q400,40 550,200', 'none', 6).replace('class="o"', 'class="o" stroke="#c9333b"'))
P('elephant', circ(520, 230, 120, '#a8a8b8') + el(330, 330, 230, 150, '#a8a8b8') + path('M580,280 Q650,320 600,450 Q570,480 555,430 Q580,350 540,310 Z', '#a8a8b8') + el(420, 190, 85, 100, '#b8b8c8', 0).replace('<ellipse', '<ellipse') + rect(140, 410, 70, 120, '#a8a8b8', 22) + rect(260, 420, 70, 110, '#a8a8b8', 22) + rect(400, 430, 70, 100, '#a8a8b8', 22) + rect(500, 420, 70, 110, '#a8a8b8', 22)
  + dot(570, 205, 8) + path('M600,300 L650,340 L610,350 Z', '#fff6e0') + path('M110,280 Q60,330 90,380', 'none', 8))
P('storm', cloud(400, 190, 2.1, '#6a7490') + path('M420,300 L330,430 L400,430 L350,540 L500,390 L420,390 Z', YEL) + ''.join(thin(190 + k * 70, 380 + (k % 2) * 40, 175 + k * 70, 430 + (k % 2) * 40, BLUE, 6) for k in range(9)), '#9fb1cc')
P('batmoth', g(el(0, 0, 50, 40, '#4a3a5a') + path('M-40,-10 Q-130,-80 -200,-20 Q-150,-5 -140,30 Q-100,10 -60,30Z', '#4a3a5a') + path('M40,-10 Q130,-80 200,-20 Q150,-5 140,30 Q100,10 60,30Z', '#4a3a5a') + path('M-25,-35 L-30,-75 L-5,-45Z', '#4a3a5a') + path('M25,-35 L30,-75 L5,-45Z', '#4a3a5a') + dot(-14, -5, 6, '#fff6e0') + dot(14, -5, 6, '#fff6e0'), 280, 250, 1)
  + g(el(0, 0, 10, 22, '#d9b98a') + el(-26, -8, 26, 14, '#e8d8b8', -20) + el(26, -8, 26, 14, '#e8d8b8', 20), 600, 380, 1.3) + stars(20), NIGHT)
P('mouse', el(400, 360, 190, 120, '#bba58a') + circ(560, 320, 85, '#bba58a') + circ(520, 240, 45, '#bba58a') + circ(520, 240, 24, PINK) + dot(600, 310, 8) + circ(660, 345, 12, PINK) + path('M215,370 Q120,420 100,300 Q90,230 150,220', 'none', 8) + el(330, 480, 40, 22, PINK) + el(470, 480, 40, 22, PINK))

# ---------- waves
P('cricketball', circ(400, 300, 190, '#c9333b') + path('M270,150 Q330,300 270,450', 'none', 7).replace('class="o"', 'class="o" stroke="#fff6e0"') + path('M530,150 Q470,300 530,450', 'none', 7).replace('class="o"', 'class="o" stroke="#fff6e0"') + ''.join(thin(285 + (k % 2) * 6, 180 + k * 40, 330, 190 + k * 40, '#fff6e0', 4) for k in range(7)))
P('river', rect(-20, 0, 840, 600, '#8ac56a', 0) + path('M-20,150 Q250,50 400,250 Q550,450 830,380 L830,520 Q520,590 330,380 Q200,200 -20,290 Z', '#4aa3df') + path('M100,200 Q150,180 200,205', 'none', 4).replace('class="o"', 'class="o" stroke="#fff"') + path('M560,430 Q620,410 680,440', 'none', 4).replace('class="o"', 'class="o" stroke="#fff"'))
P('kite', g(poly([(0, -150), (110, 0), (0, 200), (-110, 0)], RED) + poly([(0, -150), (110, 0), (0, 0), (-110, 0)], YEL) + thin(0, -150, 0, 200, INK, 4) + thin(-110, 0, 110, 0, INK, 4), 460, 210, 1, 18)
  + path('M395,410 Q330,470 380,520 Q440,560 300,590', 'none', 4) + ''.join(poly([(250 + k * 50, 560), (270 + k * 50, 540), (270 + k * 50, 580)], c) for k, c in ((0, BLUE), (1, GREEN))), '#bfe3f5')
P('train', rect(80, 330, 210, 140, '#3d6fa0', 12) + rect(300, 330, 190, 140, '#e8593b', 12) + rect(500, 330, 190, 140, '#e8593b', 12) + ''.join(rect(x, 355, 50, 50, '#bfe3f5', 6) for x in (315, 385, 515, 585)) + rect(100, 360, 70, 50, '#bfe3f5', 6) + rect(210, 280, 60, 50, '#575c75', 6)
  + ''.join(circ(x, 485, 22, '#2a2d3c') for x in (130, 240, 350, 450, 560, 650)) + rect(40, 505, 720, 14, '#575c75', 0) + ground(525, '#c9a46a'), '#bfe3f5')
P('earthquake', ground(380, '#a9794a') + path('M-20,380 L260,380 L290,420 L260,460 L300,500 L-20,500 Z', '#8a5a3a') + path('M820,380 L320,360 L350,420 L320,470 L360,500 L820,500 Z', '#a9794a') + g(rect(-70, -120, 140, 120, '#e8bb7e', 4) + poly([(-90, -120), (0, -190), (90, -120)], RED) + rect(-20, -60, 40, 60, '#a9794a', 3), 480, 360, 1, 9)
  + ''.join(thin(130 + k * 60, 330, 150 + k * 60, 320, GREY, 5) for k in range(2)) + path('M110,300 Q150,280 190,300 Q230,320 270,300', 'none', 5), '#bfe3f5')
P('tapbucket', rect(130, 90, 360, 60, STEEL, 20) + rect(440, 140, 50, 80, STEEL, 8) + rect(480, 60, 34, 70, '#3d6fa0', 8) + rect(455, 215, 100, 20, STEEL, 6) + rect(460, 235, 30, 150, BLUE, 6).replace('class="o"', 'class="o" stroke-width="0"') + path('M360,400 L700,400 L670,560 L390,560 Z', '#c9333b') + el(530, 400, 170, 24, '#4aa3df') + rect(460, 235, 14, 150, '#8ac8ee', 4))
P('ricesack', path('M250,80 L550,80 L580,360 Q400,400 220,360 Z', '#d9b98a') + path('M250,80 Q400,130 550,80 L520,40 Q400,90 280,40 Z', '#c9a46a') + path('M350,360 L450,360 L470,460 L330,460 Z', WHITE) + ''.join(el(380 + (k * 17) % 60, 470 + k * 9, 9, 4, WHITE, 20 * k) for k in range(10)) + pile(400, 560, 160, 60, '#fffdf2', '#c9c2a8') + rect(290, 160, 220, 90, '#e8d8b8', 8))

# ---------- crystals
P('icecube', path('M230,230 L420,180 L610,230 L610,420 L420,470 L230,420 Z', '#d7f0fa') + path('M230,230 L420,280 L610,230', 'none', 4) + path('M420,280 L420,470', 'none', 4) + thin(300, 300, 340, 340, WHITE, 8) + thin(480, 340, 540, 330, WHITE, 8))
P('bangle', circ(400, 300, 210, '#d96aa0') + circ(400, 300, 150, CREAM) + path('M250,300 A150,150 0 0 1 400,150', 'none', 6).replace('class="o"', 'class="o" stroke="#fff"') + thin(210, 180, 250, 240, WHITE, 9))
P('boiledsweet', circ(400, 300, 165, '#f0a030') + circ(400, 300, 165, 'none') + thin(280, 210, 330, 180, '#fff6e0', 14) + path('M120,300 L240,250 L240,350 Z', '#fff6e0') + path('M680,300 L560,250 L560,350 Z', '#fff6e0'))
P('sandgrain', pile(400, 500, 300, 170, '#e8cc8a') + path('M310,260 L400,200 L480,250 L460,340 L350,350 Z', '#e8cc8a') + path('M400,200 L400,300 L350,350 M400,300 L480,250 M400,300 L460,340', 'none', 4))
P('steelspoon', spoon(200, 250, 20, STEEL, 1.9))
P('rubberband', ('<path d="M200,200 Q400,100 600,200 Q720,300 600,400 Q400,500 200,400 Q80,300 200,200 Z" fill="none" stroke="#1f2440" stroke-width="42" stroke-linejoin="round"/>'
  '<path d="M200,200 Q400,100 600,200 Q720,300 600,400 Q400,500 200,400 Q80,300 200,200 Z" fill="none" stroke="#e8593b" stroke-width="30" stroke-linejoin="round"/>'))
P('marble', circ(400, 300, 190, '#4aa3df') + path('M400,110 Q330,300 400,490', 'none', 8).replace('class="o"', 'class="o" stroke="#f6c744"') + path('M400,110 Q470,300 400,490', 'none', 8).replace('class="o"', 'class="o" stroke="#e8593b"') + el(320, 210, 40, 22, WHITE, -40))
P('honeygrainy', jar(400, 330, '#e8a020', '#c9333b', 1.4) + ''.join(dot(300 + (k * 53) % 200, 280 + (k * 37) % 200, 7, '#fff1c9') for k in range(24)) + rect(300, 330, 200, 90, WHITE, 6).replace('fill="#ffffff"', 'fill="#fff6e0"'))
P('tooth', path('M250,180 Q300,110 400,150 Q500,110 550,180 Q590,260 540,330 Q530,480 490,520 Q460,540 440,440 Q420,370 400,370 Q380,370 360,440 Q340,540 310,520 Q270,480 260,330 Q210,260 250,180 Z', WHITE) + path('M300,200 Q340,170 380,190', 'none', 5).replace('class="o"', 'class="o" stroke="#bfe3f5"'))
P('window', rect(150, 80, 500, 440, '#8a5a3a', 12) + rect(185, 115, 210, 180, '#bfe3f5', 4) + rect(405, 115, 210, 180, '#bfe3f5', 4) + rect(185, 305, 210, 180, '#bfe3f5', 4) + rect(405, 305, 210, 180, '#bfe3f5', 4) + thin(215, 240, 270, 160, WHITE, 8) + thin(435, 240, 490, 160, WHITE, 8))

# ---------- dissolving
P('coffee', jar(400, 330, '#5a3a24', '#2a2a30', 1.5, True) + T(400, 415, 'COFFEE', 't').replace('class="t"', 'class="t" style="font-size:30px"'))
P('lemonjuice', lemon(300, 330, 1.4) + path('M520,220 Q640,330 540,430 Q430,380 520,220Z', '#f6e27a') + ''.join(dot(540 + k * 18, 330 + k * 12, 6, YEL) for k in range(2)) + drop(620, 180, 1.4, '#f6e27a'))
P('rosewater', bottle(300, 270, '#f4a6b8', '#e8593b', True, 1.5) + circ(600, 290, 55, '#e8593b') + circ(600, 290, 30, '#c9333b') + circ(560, 330, 38, '#e8593b') + circ(640, 340, 38, '#e8593b') + el(600, 440, 60, 26, GREEN, -30))
P('honeydip', jar(400, 340, '#e8a020', '#c9333b', 1.5) + ''.join(thin(200 + k * 10, 80, 200 + k * 10, 80, INK, 1) for k in range(1)) + path('M300,110 Q400,50 500,110 Q480,230 400,230 Q320,230 300,110Z', '#e8a020').replace('M300,110', 'M330,90') if False else jar(400, 340, '#e8a020', '#c9333b', 1.5) + rect(380, 20, 40, 160, '#d9b98a', 14) + el(400, 190, 62, 46, '#e8a020') + path('M350,215 Q400,330 450,215', 'none', 3).replace('class="o"', 'class="o" stroke="#e8a020"'))
P('ors', rect(240, 90, 320, 430, WHITE, 10) + rect(240, 90, 320, 90, '#4aa3df', 10) + rect(240, 440, 320, 80, '#4aa3df', 10) + drop(400, 320, 3, '#4aa3df') + T(400, 150, 'ORS', 't').replace('class="t"', 'class="t" style="fill:#fff;stroke:#1f2440;font-size:54px"') + path('M240,90 L560,90 M240,520 L560,520', 'none', 4))
P('glucose', rect(220, 150, 360, 340, '#f6c744', 24) + rect(205, 105, 390, 60, '#c9333b', 12) + circ(400, 320, 100, WHITE) + T(400, 335, 'D', 't').replace('class="t"', 'class="t" style="font-size:70px"') + pile(400, 560, 160, 40, WHITE, '#c9c2a8'))
P('vinegar', bottle(400, 250, '#e8d8a0', '#c9333b', True, 1.7) + ''.join(drop(600 + k * 10, 300 + k * 90, .7, '#e8d8a0') for k in range(2)))
P('foodcolour', bottle(260, 250, '#e8593b', '#fff', False, 1.3) + bottle(450, 250, '#4aa3df', '#fff', False, 1.3) + bottle(630, 250, '#f6c744', '#fff', False, 1.3) + ''.join(drop(x, 530, 1.2, c) for x, c in ((260, '#e8593b'), (450, '#4aa3df'), (630, '#f6c744'))))
P('sandpile', ground(470, '#c9a46a') + pile(400, 480, 330, 300, '#e8cc8a', '#a9794a'))
P('rava', bowl(400, 330, '#e8d8a8', '#c9a46a'))
P('atta', bowl(400, 330, '#f4e8d0', '#d9c8a0'))
P('ricebowl', bowl(400, 330, '#fffdf2', '#c9c2a8') + ''.join(el(300 + (k * 41) % 200, 270 + (k * 17) % 50, 10, 4, WHITE, 25 * k) for k in range(8)))
P('coconutoil', bottle(300, 270, '#fff2c8', '#4aa3df', True, 1.4) + circ(580, 300, 110, '#6b4a3a') + path('M500,260 Q580,160 660,260', 'none', 5).replace('class="o"', 'class="o" stroke="#8a5a3a"') + circ(580, 300, 70, WHITE))
P('ghee', jar(400, 330, '#f2c84a', '#8a5a3a', 1.5) + spoon(640, 120, 30, '#d8dce6', .8))
P('chalk', ''.join(rect(180, 190 + k * 100, 440, 50, WHITE, 8, k * 4 - 4) for k in range(3)) + pile(400, 560, 150, 40, WHITE, '#c9c2a8'))
P('turmeric', bowl(400, 330, '#f0b020', '#c98a10') + circ(640, 480, 30, '#e8a020') + circ(160, 480, 26, '#e8a020'))
P('plasticbead', circ(300, 300, 100, '#e8593b') + circ(300, 300, 28, CREAM) + circ(520, 300, 100, '#4aa3df') + circ(520, 300, 28, CREAM) + circ(410, 450, 70, '#f6c744') + circ(410, 450, 20, CREAM))
P('coffeegrounds', path('M200,220 L600,220 L520,420 L280,420 Z', '#d9d9e0') + rect(280, 420, 240, 40, STEEL, 8) + pile(400, 235, 190, 50, '#3a2a1c', '#6b4a3a') + rect(300, 470, 200, 80, '#8a5a3a', 14) + drop(400, 440, .8, '#5a3a24'))
P('mud', ground(440, '#7a5a3a') + pile(400, 480, 300, 100, '#6b4a30', '#4a3220') + ''.join(el(150 + k * 130, 540, 50, 14, '#8a6a4a') for k in range(5)), '#bfe3f5')

# ---------- evaporation
P('idlisteamer', rect(190, 300, 420, 210, STEEL, 24) + path('M170,300 Q400,60 630,300 Z', '#b3b9c6') + rect(370, 100, 60, 40, '#575c75', 8) + ''.join(drop(250 + k * 100, 370, .7, '#8fd0ee') for k in range(4)) + rect(120, 380, 70, 26, '#3d4256', 8) + rect(610, 380, 70, 26, '#3d4256', 8) + circ(300, 440, 6, '#fff') + circ(460, 460, 8, '#fff'))
P('puddle', ground(380, '#8f8f98') + el(400, 470, 280, 70, '#8ac8ee') + path('M240,470 Q300,450 360,470', 'none', 4).replace('class="o"', 'class="o" stroke="#fff"') + sun(640, 120, 50) + ''.join(thin(300 + k * 90, 400 - k * 15, 300 + k * 90, 340 - k * 15, '#8ac8ee', 5) for k in range(4)), '#bfe3f5')
P('mistmirror', rect(160, 60, 480, 480, '#8a5a3a', 30) + rect(190, 90, 420, 420, '#cfe3ea', 18) + ''.join(el(250 + (k * 71) % 300, 140 + (k * 53) % 300, 70, 55, '#e8f2f5') for k in range(8)) + ''.join(drop(250 + k * 60, 200 + (k % 3) * 70, .6, '#8fd0ee') for k in range(5)) + path('M300,330 Q400,290 500,330', 'none', 6).replace('class="o"', 'class="o" stroke="#fff"'))
P('coldbottle', bottle(400, 230, '#8fd0ee', '#4aa3df', True, 1.7) + ''.join(drop(310 + (k * 47) % 170, 300 + (k * 61) % 280, .55, '#fff') for k in range(9)))
P('acpipe', rect(120, 100, 560, 160, WHITE, 24) + ''.join(thin(160, 130 + k * 22, 640, 130 + k * 22, '#8f8f98', 4) for k in range(3)) + rect(660, 180, 20, 60, STEEL, 4) + path('M660,230 Q660,330 580,330', 'none', 14).replace('class="o"', 'class="o" stroke="#8f8f98"') + drop(570, 400, 1, '#4aa3df') + drop(570, 500, .8, '#4aa3df') + ground(560, '#c9a46a'), '#bfe3f5')
P('saltpan', ground(300, '#eaf4fb') + ''.join(path(f'M{40+k*130},{330+(k%2)*30} L{150+k*130},{330+(k%2)*30} L{150+k*130+30},{430} L{10+k*130},{430} Z', WHITE) for k in range(6)) + pile(400, 540, 200, 90, WHITE, '#bfe3f5') + sun(680, 100, 50), '#bfe3f5')
P('umbrella', path('M100,300 Q400,-60 700,300 Q640,260 580,300 Q520,260 460,300 Q400,260 340,300 Q280,260 220,300 Q160,260 100,300Z', '#4aa3df') + thin(400, 70, 400, 90, INK, 8) + path('M400,300 L400,500 Q400,550 350,540', 'none', 12) + ''.join(drop(180 + k * 110, 400 + (k % 2) * 40, .6) for k in range(6)))

# ---------- black holes, galaxies
P('blackhole', stars() + el(400, 300, 300, 90, '#f28c28') + el(400, 300, 230, 60, '#f6c744') + circ(400, 300, 100, '#050510') + el(400, 300, 300, 90, 'none').replace('fill="none"', 'fill="none"') + path('M100,300 Q250,330 400,330 Q550,330 700,300', 'none', 10).replace('class="o"', 'class="o" stroke="#f6c744"') + circ(400, 300, 100, '#050510'), NIGHT)
P('lightbeam', rect(80, 260, 130, 80, '#575c75', 12) + circ(220, 300, 30, YEL) + poly([(250, 270), (720, 220), (720, 380), (250, 330)], '#fff2a8') + thin(260, 300, 700, 300, '#f6c744', 6), '#26305c')
P('bullet', path('M200,230 L480,230 Q640,230 690,300 Q640,370 480,370 L200,370 Z', '#c99a2a') + rect(150, 230, 90, 140, '#a9794a', 8) + path('M480,230 Q640,230 690,300 Q640,370 480,370 Z', '#e8bb7e') + thin(90, 270, 140, 270, GREY, 7) + thin(60, 330, 140, 330, GREY, 7))
P('rocket', g(path('M0,-200 Q80,-100 60,100 L-60,100 Q-80,-100 0,-200Z', WHITE) + circ(0, -40, 32, '#8fd0ee') + poly([(-60, 40), (-130, 140), (-60, 110)], RED) + poly([(60, 40), (130, 140), (60, 110)], RED) + poly([(-40, 100), (40, 100), (0, 190)], '#f28c28') + poly([(-20, 100), (20, 100), (0, 150)], YEL), 400, 300, 1.4, 35) + stars(30) + circ(120, 480, 60, '#c9333b'), NIGHT)
P('room', rect(110, 90, 580, 400, '#f4e0b0', 0) + rect(110, 400, 580, 90, '#c98a55', 0) + rect(480, 130, 160, 180, '#bfe3f5', 6) + thin(560, 130, 560, 310, INK, 4) + rect(150, 300, 260, 110, '#4aa3df', 14) + rect(150, 270, 90, 50, WHITE, 14) + rect(150, 300, 20, 170, '#8a5a3a', 4) + rect(390, 330, 20, 140, '#8a5a3a', 4) + rect(520, 380, 100, 20, '#a9794a', 4))
P('house', ground(470, '#8ac56a') + rect(200, 250, 400, 230, '#f4d6b8', 6) + poly([(170, 260), (400, 120), (630, 260)], '#c9333b') + rect(350, 350, 100, 130, '#8a5a3a', 6) + rect(235, 300, 80, 70, '#bfe3f5', 4) + rect(485, 300, 80, 70, '#bfe3f5', 4), '#bfe3f5')
P('street', rect(-20, 400, 840, 220, '#5a5f70', 0) + ''.join(rect(30 + k * 40, 490, 20, 10, '#fff6e0', 0) for k in range(0, 18, 2)) + ''.join(rect(40 + k * 260, 230, 200, 170, c, 6) + poly([(20 + k * 260, 240), (140 + k * 260, 150), (260 + k * 260, 240)], '#c9333b') + rect(110 + k * 260, 310, 60, 90, '#8a5a3a', 4) for k, c in ((0, '#f4d6b8'), (1, '#bfe3f5'), (2, '#e8c050'))) + ground(560, '#5a5f70'), '#bfe3f5')
P('city', ''.join(rect(40 + k * 100, 500 - h, 90, h, c, 4) + ''.join(rect(55 + k * 100 + (j % 2) * 40, 520 - h + (j // 2) * 50, 24, 28, YEL, 3) for j in range(int(h / 50) * 2 - 2)) for k, h, c in ((0, 220, '#8f8f98'), (1, 340, '#4aa3df'), (2, 260, '#e8593b'), (3, 400, '#575c75'), (4, 300, '#7ab648'), (5, 240, '#a9794a'), (6, 330, '#8f8f98')) ) + ground(500, '#5a5f70'), '#bfe3f5')
P('solarsystem', stars(30) + ''.join(el(400, 300, r, r * .55, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="6 8" style="stroke-width:2"') for r in (110, 170, 240, 320)) + sun(400, 300, 50) + circ(500, 330, 12, '#8f8f98') + circ(250, 330, 18, '#e8a86b') + circ(600, 270, 22, '#4aa3df') + circ(200, 240, 34, '#d9a066') + circ(700, 360, 16, '#bfe3f5'), NIGHT)
sp = lambda cx, cy, s: ''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{s*(1-k*.08)}" ry="{s*.28*(1-k*.08)}" fill="{c}" transform="rotate({k*34} {cx} {cy})" opacity=".85"/>' for k, c in enumerate(('#6a5acd', '#8f7be0', '#b8a8f0', '#d8d0ff', '#fff6e0')))
P('orionarm', stars(30) + sp(400, 300, 330) + circ(400, 300, 40, '#fff2a8') + circ(540, 420, 12, RED) + path('M540,420 L640,500', 'none', 3).replace('class="o"', 'class="o" stroke="#f6c744"'), NIGHT)
P('milkyway', stars(30) + sp(400, 300, 340) + circ(400, 300, 50, '#fff2a8'), NIGHT)
P('localgroup', stars(40) + sp(300, 300, 200) + sp(600, 200, 90) + sp(580, 450, 60) + sp(150, 150, 40) + sp(110, 470, 40) + sp(690, 340, 30), NIGHT)

# ---------- atoms and scale
P('everest', path('M-20,520 L260,230 L330,300 L440,110 L620,360 L700,300 L830,520 Z', '#8f8f98') + path('M440,110 L390,200 L430,190 L470,230 L520,190 L540,215 L620,360 L440,110Z', WHITE) + path('M330,300 L370,250 L350,300Z', WHITE) + cloud(180, 120, .6, '#e8f2f8'), '#bfe3f5')
P('pitch', ground(250, '#7ab648') + rect(120, 270, 560, 90, '#e8cc8a', 0) + ''.join(rect(x, 262, 8, 70, '#fff6e0', 2) for x in (120, 134, 148)) + ''.join(rect(x, 262, 8, 70, '#fff6e0', 2) for x in (652, 666, 680)).replace('class="o"', 'class="o"') + thin(180, 295, 620, 295, '#fff6e0', 4), '#bfe3f5')
P('bat', g(rect(-260, -40, 330, 80, '#e8bb7e', 22) + rect(70, -16, 190, 32, '#8a5a3a', 12) + rect(150, -20, 20, 40, RED, 4) + thin(-200, -30, -200, 30, '#c99a4a', 3), 400, 300, 1, -25))
P('coin', circ(400, 300, 200, '#d8dce6') + circ(400, 300, 160, 'none') + T(400, 330, '1', 't').replace('class="t"', 'class="t" style="font-size:140px"') + thin(250, 190, 300, 150, WHITE, 9))
P('mustardseed', circ(280, 330, 90, '#6b4a3a') + circ(260, 300, 20, '#8a6a4a') + circ(520, 280, 90, '#5a3a24') + circ(500, 250, 20, '#8a6a4a') + circ(430, 460, 80, '#6b4a3a') + el(580, 480, 40, 18, GREEN, -30) + el(620, 480, 40, 18, GREEN, 30) + thin(600, 500, 600, 560, GREEN, 8))
P('saltgrain', path('M250,250 L430,200 L580,260 L580,430 L400,480 L250,420 Z', WHITE) + path('M250,250 L400,300 L580,260 M400,300 L400,480', 'none', 4) + thin(300, 300, 340, 330, '#bfe3f5', 7), '#d9e4ef')
P('hair', ('<path d="M-20,420 Q200,150 400,320 Q600,500 830,180" fill="none" stroke="#1f2440" stroke-width="26" stroke-linecap="round"/>'
  '<path d="M-20,420 Q200,150 400,320 Q600,500 830,180" fill="none" stroke="#3a3040" stroke-width="16" stroke-linecap="round"/>'))
P('redcell', path('M400,100 C560,100 700,200 700,300 C700,400 560,500 400,500 C240,500 100,400 100,300 C100,200 240,100 400,100Z', '#d9333b') + el(400, 300, 120, 80, '#a8202a') + el(400, 300, 100, 60, '#e8606a'))
P('bacterium', g(rect(-250, -90, 500, 180, '#7ab648', 90) + ''.join(thin(-200 + k * 80, -90, -200 + k * 80, -130, INK, 4) for k in range(0)) + ''.join(el(-150 + k * 100, (k % 2) * 30 - 15, 18, 12, '#5a9a3a') for k in range(4)) + ''.join(path(f'M{x},{y} q-40,-60 -90,-70', 'none', 4) for x, y in ((-250, -20), (-240, 30), (250, -20), (240, 30), (-120, 90), (140, 90))), 400, 300, 1, -15))
P('virus', circ(400, 300, 130, '#e8593b') + ''.join(f'<g transform="rotate({k*30} 400 300)"><rect class="o" x="394" y="150" width="12" height="-0" fill="none"/><line class="o" x1="400" y1="170" x2="400" y2="115" style="stroke-width:7"/><circle class="o" cx="400" cy="105" r="16" fill="#f6c744"/></g>' for k in range(12)) + circ(400, 300, 50, '#8a1f2a'))
P('watermolecule', circ(400, 330, 110, '#e8593b') + circ(240, 190, 65, WHITE) + circ(560, 190, 65, WHITE) + T(400, 360, 'O', 't').replace('class="t"', 'class="t" style="font-size:70px;fill:#fff"') + T(240, 215, 'H', 't') + T(560, 215, 'H', 't'))
P('hatom', el(400, 300, 260, 260, 'none').replace('fill="none"', 'fill="none" stroke-dasharray="8 8" style="stroke-width:3"') + circ(400, 300, 38, '#e8593b') + circ(400, 300, 38, 'none') + circ(660, 300, 26, '#4aa3df') + T(400, 315, '+', 't').replace('class="t"', 'class="t" style="fill:#fff;font-size:44px"'), '#fff6e0')
P('carbonnucleus', ''.join(circ(400 + math.cos(k * 2.4) * (12 + k * 11), 300 + math.sin(k * 2.4) * (12 + k * 11), 70, '#e8593b' if k % 2 else '#8f8f98') for k in range(12)))
P('proton', circ(400, 300, 190, '#e8593b') + T(400, 355, '+', 't').replace('class="t"', 'class="t" style="fill:#fff;font-size:160px;stroke:none"'))

if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for k, v in out.items(): open(os.path.join(d, k + '.svg'), 'w').write(v)
    print(len(out), 'drawings')
