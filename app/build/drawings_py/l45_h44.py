"""Code-drawn diagrams for Science L4 units: static charge, energy around us, heat moves, heat, stored energy, transfers, pollution.
python3 app/build/drawings_py/l45_h44.py <out dir>   writes <unit id>__<slot key>.svg; render with render_svg.js,
then add with app/build/add_drawing.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import wrap, el, circ, dot, poly, text, g, arrow, curve, INK

out = {}
RED, BLUE, GREEN, YEL, GREY, ORG, SKY, STEEL, BROWN = '#e8593b', '#4aa3df', '#7ab648', '#f6c744', '#8f8f98', '#f28c28', '#bfe3f5', '#c9ced8', '#a9794a'
ST, EA, HM, HE, SV, SE, TR, PO = ('sci.electricity.static-and-charge.L4', 'sci.energy.energy-around-us.L4', 'sci.energy.heat-moves.L4',
    'sci.energy.heat.L4', 'sci.energy.sources-and-saving.L4', 'sci.energy.stored-energy.L4', 'sci.energy.transfers.L4', 'sci.environment.pollution.L4')
def put(uid, key, body): out[f'{uid}__{key}'] = wrap(body)
def rect(x, y, w, h, f, r=8, extra=''): return f'<rect class="o" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def path(d, f='none', extra=''): return f'<path class="o" d="{d}" fill="{f}" {extra}/>'
def thin(x1, y1, x2, y2, col=INK, w=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def dashed(pts, col=INK, w=3): return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 7" stroke-linecap="round"/>'
def T(x, y, s, c='s', a='middle'): return text(x, y, s, c, a)
def title(s): return T(400, 52, s, 't')
def pm(x, y, sign, r=14):
    b = circ(x, y, r, RED if sign == '+' else BLUE) + thin(x - r * .5, y, x + r * .5, y, '#fff', 3.5)
    return b + (thin(x, y - r * .5, x, y + r * .5, '#fff', 3.5) if sign == '+' else '')
def wavy(x, y, n=3, col=RED, h=34):
    return ''.join(f'<path d="M{x+k*22},{y} q10,{-h/4} 0,{-h/2} t0,{-h/2}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>' for k in range(n))
def balloon(x, y, f=RED, r=60): return el(x, y, r, r * 1.2, f) + path(f'M{x-8},{y+r*1.2} L{x+8},{y+r*1.2} L{x},{y+r*1.2+12}Z', f) + thin(x, y + r * 1.2 + 12, x, y + r * 1.2 + 70, INK, 3)
def clockface(x, y, r, frac):
    a = math.radians(frac * 360); x1, y1 = x + r * math.sin(a), y - r * math.cos(a)
    return circ(x, y, r, '#fff') + f'<path d="M{x},{y} L{x},{y-r} A{r},{r} 0 {1 if frac>.5 else 0} 1 {x1:.0f},{y1:.0f}Z" fill="{YEL}" stroke="{INK}" stroke-width="3"/>' + thin(x, y, x1, y1, INK, 4)
def tumbler(x, y, w=110, h=150, fill=SKY, level=.7):
    lv = h * level
    return path(f'M{x-w/2},{y} L{x-w/2+10},{y+h} L{x+w/2-10},{y+h} L{x+w/2},{y}', 'none') + f'<path d="M{x-w/2+3},{y+h-lv} L{x-w/2+10},{y+h-2} L{x+w/2-10},{y+h-2} L{x+w/2-3},{y+h-lv}Z" fill="{fill}" stroke="none"/>' + path(f'M{x-w/2},{y} L{x-w/2+10},{y+h} L{x+w/2-10},{y+h} L{x+w/2},{y}', 'none')

def fat(x1, y1, x2, y2, w, f):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; nx, ny = -uy, ux; hd = min(w * 1.3, L * .6); hw = w * .9
    bx, by = x2 - ux * hd, y2 - uy * hd
    pts = [(x1 + nx * w / 2, y1 + ny * w / 2), (bx + nx * w / 2, by + ny * w / 2), (bx + nx * hw, by + ny * hw), (x2, y2), (bx - nx * hw, by - ny * hw), (bx - nx * w / 2, by - ny * w / 2), (x1 - nx * w / 2, y1 - ny * w / 2)]
    return poly([(round(a), round(b)) for a, b in pts], f)
def lamp(x, y, s=1, f=YEL): return g(circ(0, 0, 40, f) + path('M-14,24 L-8,6 L0,18 L8,6 L14,24', 'none') + rect(-20, 36, 40, 30, GREY, 5) + thin(-20, 50, 20, 50, INK, 3), x, y, s)
def box(x, y, w, h, f, label, r=12): return rect(x, y, w, h, f, r) + T(x + w / 2, y + h / 2 + 7, label, 's')

# ---------- static and charge ----------
put(ST, 'term.0', title('An atom') + f'<circle cx="400" cy="320" r="150" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 7"/>'
    + circ(400, 320, 44, RED) + thin(380, 320, 420, 320, '#fff', 6) + thin(400, 300, 400, 340, '#fff', 6)
    + pm(400, 170, '-', 20) + pm(270, 395, '-', 20) + pm(530, 395, '-', 20) + curve('M550,245 Q620,200 690,200') + pm(520, 215, '-', 20)
    + T(400, 400, 'plus centre', 's') + T(690, 240, 'one leaves', 's') + T(40, 130, 'minus dots', 's', 'start') + thin(150, 145, 375, 168, INK, 2))
def pair(x, y, a, b, push):
    t = pm(x - 70, y, a, 34) + pm(x + 70, y, b, 34)
    return t + (arrow(x - 28, y, x - 8, y) + arrow(x + 28, y, x + 8, y) if not push else arrow(x - 115, y, x - 190, y) + arrow(x + 115, y, x + 190, y))
put(ST, 'term.1', title('Opposites pull, the same push') + pair(400, 190, '+', '-', False) + T(400, 280, 'pull together', 's') + thin(120, 320, 680, 320, GREY, 2) + pair(400, 440, '-', '-', True) + T(400, 530, 'push apart', 's'))
put(ST, 'term.2', title('A neutral spoon') + path('M90,400 L430,320 L430,360 L90,440Z', STEEL) + el(540, 330, 110, 70, STEEL, -12)
    + ''.join(pm(x, y, s, 11) for x, y, s in ((140, 410, '+'), (200, 400, '-'), (260, 395, '+'), (320, 375, '-'), (380, 360, '+'), (490, 305, '-'), (540, 340, '+'), (590, 310, '-'), (520, 365, '-'), (570, 360, '+')))
    + T(400, 510, 'as many plus as minus', 's') + T(400, 550, 'no charge overall', 's'))
put(ST, 'term.7', title('A charged balloon and paper') + balloon(200, 230, BLUE, 80) + ''.join(pm(200 + dx, 215 + dy, '-', 13) for dx, dy in ((-30, -30), (20, -50), (35, 5), (-40, 25), (0, -5), (10, 45)))
    + rect(400, 300, 230, 34, '#fff', 4) + pm(420, 317, '+', 10) + pm(450, 317, '+', 10) + pm(580, 317, '-', 10) + pm(610, 317, '-', 10)
    + T(440, 375, 'near: plus', 's') + T(600, 275, 'far: minus', 's') + T(400, 480, 'paper is neutral overall', 's') + T(400, 520, 'its charges only shift', 's'))
put(ST, 'term.9', title('Charge that stays put') + path('M120,360 L560,290 L560,330 L120,410Z', '#e8f0ff') + path('M120,360 Q60,335 50,390 Q65,440 120,410Z', '#e8f0ff')
    + ''.join(pm(170 + i * 70, 368 - i * 11, '-', 12) for i in range(6)) + T(400, 500, 'minus marks sit still on plastic', 's') + T(400, 540, 'they cannot flow away', 's'))
put(ST, 'term.13', title('Volts: a push on charge') + rect(130, 350, 110, 150, '#e8c24a') + rect(165, 330, 40, 20, STEEL, 3) + T(185, 435, '1.5 V', 't') + T(185, 540, 'small cell', 's')
    + rect(480, 110, 130, 390, STEEL) + T(545, 320, '3,000 V', 't') + T(545, 540, 'tall bar', 's'))
put(ST, 'expl.0', title('Same number, moved') + el(160, 330, 80, 100, RED) + el(640, 330, 80, 100, BLUE)
    + ''.join(pm(160 + dx, 330 + dy, '+', 12) for dx, dy in ((-30, -30), (20, -40), (30, 10), (-20, 30))) + ''.join(pm(640 + dx, 330 + dy, '-', 12) for dx, dy in ((-30, -30), (20, -40), (30, 10), (-20, 30)))
    + ''.join(arrow(250, 270 + k * 35, 550, 270 + k * 35) for k in range(4)) + T(160, 470, 'hair', 's') + T(640, 470, 'balloon', 's') + T(400, 520, 'minus dots go hair to balloon', 's') + T(400, 560, 'four leave, four arrive', 's'))

# ---------- energy around us and transfers ----------
def torch(x, y):
    b = rect(x, y, 330, 90, '#4a8fd6', 20) + rect(x + 20, y + 22, 90, 46, '#e8c24a', 6) + rect(x + 110, y + 34, 12, 22, GREY, 2)
    b += thin(x + 122, y + 45, x + 235, y + 45, INK, 5) + path(f'M{x+330},{y-10} L{x+385},{y-40} L{x+385},{y+130} L{x+330},{y+100}Z', STEEL)
    return b + circ(x + 345, y + 45, 28, '#fff3a8')
def torch_labels(y0):
    return (fat(520, y0 + 45, 640, y0 + 45, 36, '#fff3a8') + T(570, y0 - 10, 'light', 's') + T(180, y0 + 150, 'cell: stored', 's') + T(310, y0 - 20, 'wire: electrical', 's')
        + T(500, y0 + 150, 'warm glass: heat', 's') + thin(180, y0 + 130, 180, y0 + 70, INK, 2) + thin(310, y0 - 5, 310, y0 + 40, INK, 2) + thin(500, y0 + 130, 500, y0 + 90, INK, 2) + wavy(490, y0 - 20, 2, RED, 30))
torch_pic = title('Energy moves along a torch') + torch(120, 230) + torch_labels(230)
for u, k in ((EA, 'expl.0'), (EA, 'term.1')): put(u, k, torch_pic)
put(TR, 'term.9', title('A bulb gives out light') + lamp(250, 310, 2.2) + fat(380, 310, 700, 310, 90, '#ffe36e') + T(540, 420, 'light', 't'))
put(EA, 'term.10', title('Useful: the light') + lamp(250, 310, 2.2) + fat(380, 310, 700, 310, 90, '#ffe36e') + T(540, 420, 'useful light', 't'))
put(EA, 'term.11', title('Not wanted: warmth') + lamp(250, 330, 2.2) + ''.join(f'<path d="M{x},{y+60} q-14,-22 0,-44 t0,-44" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round" opacity=".7"/>' for x, y in ((120, 330), (200, 200), (300, 190), (390, 330), (420, 250), (170, 450)))
    + T(400, 560, 'thin, faint warmth spreads into the air', 's'))
def led_vs_fil(head):
    return (title(head) + T(200, 105, 'LED bulb', 't') + T(600, 105, 'filament bulb', 't') + lamp(200, 200, 1.1) + lamp(600, 200, 1.1) + thin(400, 90, 400, 560, GREY, 2)
        + fat(130, 290, 130, 420, 80, '#ffe36e') + fat(270, 290, 270, 350, 22, '#f08a7a') + T(130, 470, 'light', 's') + T(270, 390, 'heat', 's')
        + fat(530, 290, 530, 330, 22, '#ffe36e') + fat(670, 290, 670, 440, 70, '#f08a7a') + T(530, 370, 'light', 's') + T(670, 490, 'heat', 's'))
put(EA, 'term.12', led_vs_fil('Same bulb job, different split'))
put(EA, 'expl.6', led_vs_fil('Where the energy goes'))
put(EA, 'term.6', title('An LED bulb: 9 joules each second') + lamp(260, 300, 2.2) + clockface(580, 280, 80, .15) + T(580, 400, '1 second', 's') + T(400, 540, '9 joules every second', 't'))
put(TR, 'term.2', title('A bulb changes the energy') + lamp(400, 300, 2.2) + fat(100, 120, 330, 230, 40, '#9fd0f2') + T(140, 100, 'electrical', 's') + fat(470, 230, 700, 130, 50, '#ffe36e') + T(640, 100, 'light', 's'))
def marble(x, y, r=22): return circ(x, y, r, '#2f8fd8') + circ(x - 7, y - 7, 5, '#fff')
def streaks(x, y, n=3, L=90): return ''.join(thin(x - L - k * 10, y - 18 + k * 18, x - 30 - k * 10, y - 18 + k * 18, GREY, 4) for k in range(n))
put(TR, 'term.4', title('A moving marble has movement energy') + rect(40, 360, 720, 30, BROWN, 4) + marble(540, 335) + streaks(520, 335, 3, 150) + fat(580, 335, 700, 335, 24, GREEN) + T(400, 480, 'speed lines show movement', 's'))
put(TR, 'term.5', title('A marble held still: stored energy') + poly([(60, 470), (420, 470), (60, 260)], '#e6c88a') + marble(88, 250) + rect(520, 360, 110, 120, '#e8c24a') + rect(555, 340, 40, 20, STEEL, 3) + T(575, 430, 'cell', 's') + T(240, 520, 'marble at the top of a ramp', 's') + T(575, 520, 'stored too', 's'))
put(TR, 'term.6', title('A chain of energy') + ''.join(box(20 + k * 195, 250, 140, 100, c, l) for k, (c, l) in enumerate(((YEL, 'cell'), (STEEL, 'wire'), ('#ffe9a0', 'bulb'), ('#fff3c8', 'lit room'))))
    + ''.join(arrow(165 + k * 195, 300, 212 + k * 195, 300) for k in range(3)) + T(400, 450, 'stored, electrical, light', 's'))
put(TR, 'expl.0', title('Strikes a coin: movement moves on') + circ(150, 190, 44, ORG) + T(150, 270, 'striker, stopped', 's') + circ(440, 190, 36, GREEN) + streaks(400, 190, 3, 90) + fat(480, 190, 620, 190, 26, GREEN) + T(520, 270, 'coin slides away', 's')
    + thin(60, 330, 740, 330, GREY, 2) + circ(400, 450, 36, GREEN) + rect(300, 486, 200, 12, BROWN, 3) + wavy(350, 535, 4, RED, 30) + T(400, 580, 'coin at rest: floor and coin warm a little', 's'))
put(TR, 'term.8', title('A sliding cup warms the table') + rect(40, 400, 720, 30, BROWN, 4) + path('M280,300 L500,300 L470,400 L310,400Z', '#fff') + streaks(280, 350, 3, 120) + wavy(330, 470, 5, RED, 30) + T(400, 540, 'warmth under the cup', 's'))
put(TR, 'term.10', title('A mixer grinder: warmth and sound') + rect(260, 400, 200, 120, '#4a8fd6', 14) + path('M280,400 L440,400 L460,200 L260,200Z', SKY) + rect(250, 190, 220, 20, STEEL, 6)
    + wavy(530, 500, 3, RED, 34) + T(600, 515, 'warmth', 's', 'start') + ''.join(f'<path d="M{510+k*28},{300} q22,-18 0,-60" fill="none" stroke="{INK}" stroke-width="4"/>' for k in range(3)) + T(520, 330, 'sound', 's', 'start'))

# ---------- stored energy and sources ----------
def ah(x1, y1, x2, y2, col=INK, w=5, hs=15):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - hs * math.cos(a), y2 - hs * math.sin(a)
    return thin(x1, y1, round(bx), round(by), col, w) + f'<polygon points="{x2},{y2} {bx+hs*.6*math.sin(a):.0f},{by-hs*.6*math.cos(a):.0f} {bx-hs*.6*math.sin(a):.0f},{by+hs*.6*math.cos(a):.0f}" fill="{col}"/>'
def thermo(x, y, h=150, level=.6, col=RED):
    return rect(x - 9, y, 18, h, '#fff', 9) + f'<rect x="{x-4}" y="{y+h*(1-level)}" width="8" height="{h*level}" fill="{col}"/>' + circ(x, y + h + 6, 17, col)
def drop_pair(head, left, right):
    return (title(head) + rect(40, 520, 720, 40, BROWN, 4) + thin(400, 90, 400, 520, GREY, 2)
        + rect(120, 380, 170, 24, '#c9a06a', 4) + rect(135, 404, 18, 116, '#c9a06a', 3) + rect(257, 404, 18, 116, '#c9a06a', 3)
        + circ(205, 300, 30, ORG) + dashed([(205, 334), (205, 376)]) + T(205, 140, left, 's') + T(205, 595, 'short drop', 's')
        + circ(595, 300, 30, ORG) + dashed([(595, 334), (595, 516)]) + T(595, 140, right, 's') + T(595, 595, 'long drop', 's'))
put(SE, 'roots.0', drop_pair('Same ball, same place', 'stool under it', 'stool removed'))
put(SE, 'expl.8', drop_pair('Stored energy depends on the drop', 'above a table', 'above the floor'))
put(SE, 'term.2', title('A cricket ball in flight') + circ(460, 300, 44, RED) + path('M425,285 Q460,310 495,285') + path('M425,315 Q460,290 495,315') + streaks(420, 300, 4, 200) + fat(520, 300, 680, 300, 26, GREEN) + T(400, 460, 'it carries movement energy', 's'))
put(SE, 'term.9', title('A pump squeezes air') + rect(300, 140, 160, 260, '#e8f0ff', 8) + rect(320, 80, 120, 14, GREY, 4) + rect(372, 94, 16, 230, STEEL, 2) + rect(320, 300, 120, 100, SKY, 8)
    + ''.join(dot(335 + (k * 37) % 95, 320 + (k * 29) % 70, 5, BLUE) for k in range(14)) + fat(540, 160, 540, 290, 40, '#9fd0f2') + T(540, 340, 'air squeezed', 's') + T(540, 375, 'pushes back', 's'))
put(SE, 'term.10', title('A phone filling its battery') + rect(260, 80, 170, 320, '#2a2f45', 26) + rect(275, 110, 140, 260, '#e8f4ff', 8) + rect(305, 200, 80, 120, '#fff', 4) + rect(305, 260, 80, 60, GREEN, 0) + rect(335, 188, 20, 12, GREY, 2)
    + thin(345, 400, 345, 470, INK, 8) + rect(300, 470, 90, 60, '#fff', 10) + thin(390, 500, 520, 500, INK, 8) + rect(520, 440, 160, 120, STEEL, 10) + circ(600, 500, 20, '#fff') + T(345, 575, 'charger', 's') + T(600, 590, 'wall', 's'))
def lakes(head, high, low):
    return (title(head) + poly([(0, 600), (0, 140), (260, 250), (800, 470), (800, 600)], '#8cc063') + path('M30,185 Q140,150 240,235 Q170,260 60,245Z', '#6fb8ea') + path('M560,470 Q650,420 770,480 L770,520 Q640,540 560,500Z', '#6fb8ea')
        + thin(230, 245, 560, 485, GREY, 18) + rect(370, 335, 90, 60, '#e8c24a', 6) + T(415, 372, 'turbine', 's') + T(150, 120, high, 's') + T(660, 575, low, 's'))
put(SE, 'term.11', lakes('Falling water makes power', 'high lake', 'low lake'))
put(SV, 'term.34', lakes('Two lakes, a pipe and a turbine', 'upper lake', 'lower lake'))
put(SV, 'term.48', title('A wide lake behind a dam wall') + path('M0,200 L560,200 L560,480 L0,480Z', '#6fb8ea') + poly([(560, 170), (640, 170), (700, 480), (540, 480)], STEEL) + rect(0, 480, 800, 120, '#8cc063') + path('M700,480 L800,500 L800,520 L700,520Z', '#6fb8ea') + T(280, 340, 'lake', 't') + T(620, 540, 'dam wall', 's'))
put(SV, 'term.23', title('A curved dam wall between hills') + poly([(0, 110), (230, 230), (210, 560), (0, 560)], '#8cc063') + poly([(800, 110), (570, 230), (590, 560), (800, 560)], '#8cc063')
    + path('M230,250 Q400,150 570,250 L570,70 L230,70Z', '#6fb8ea') + path('M230,250 Q400,150 570,250 L570,290 Q400,190 230,290Z', STEEL) + T(400, 110, 'lake behind', 's') + T(400, 480, 'valley below', 's'))
put(SE, 'term.12', title('Useful and lost') + rect(80, 260, 640, 80, '#fff', 8) + rect(80, 260, 500, 80, GREEN, 8) + rect(580, 260, 140, 80, '#f08a7a', 8) + T(330, 310, 'useful', 't') + wavy(620, 235, 4, RED, 36) + T(650, 380, 'lost heat', 's') + T(400, 460, 'the whole bar is the energy we started with', 's'))
put(SE, 'expl.1', title('Higher means more stored') + rect(380, 100, 24, 440, '#fff3c8', 3) + ''.join(thin(380, 540 - k * 200, 420, 540 - k * 200, INK, 4) + T(450, 548 - k * 200, f'{k} m', 's', 'start') for k in (0, 1, 2))
    + ''.join(circ(300, 540 - k * 200 - 24, 24, RED) + thin(300, 540 - k * 200 - 48, 308, 540 - k * 200 - 62) + T(190, 540 - k * 200 - 16, f'{k} J', 't') for k in (1, 2)) + T(620, 300, 'about one apple', 's') + T(620, 330, 'lifted each time', 's'))
def pull_rows(rows):
    b = title('The more stretched, the harder it pulls back') + rect(50, 110, 20, 450, BROWN, 3)
    for k, (y, L) in enumerate(rows):
        b += thin(70, y, 70 + L, y, RED, 12) + circ(70 + L, y, 14, GREY) + ah(70 + L - 20, y - 30, 70 + L - 20 - 40 * (k + 1), y - 30, GREEN, 8) + T(70 + L, y + 45, f'step {k + 1}', 's')
    return b
put(SE, 'expl.2', pull_rows(((170, 140), (330, 270), (490, 400))))
def arc_path(x0, x1, y, h): return f'M{x0},{y} Q{(x0+x1)/2},{y-2*h} {x1},{y}'
put(SE, 'expl.7', title('Each bounce is lower') + rect(40, 500, 720, 30, BROWN, 4) + ''.join(path(arc_path(x0, x1, 500, h), 'none', 'stroke-dasharray="8 7"') for x0, x1, h in ((60, 280, 330), (280, 470, 220), (470, 620, 130)))
    + circ(170, 175, 22, ORG) + circ(375, 280, 22, ORG) + circ(545, 370, 22, ORG) + ''.join(wavy(x, 580, 2, RED, 26) for x in (270, 460, 610)) + T(400, 100, 'height shrinks, warmth and sound grow', 's'))

# ---------- heat moves and heat ----------
def pot(x, y, w=200, h=120, f=STEEL): return path(f'M{x-w/2},{y} L{x-w/2+14},{y+h} L{x+w/2-14},{y+h} L{x+w/2},{y}Z', f)
def flame(x, y, s=1): return g(path('M0,0 C30,-30 20,-60 0,-90 C-10,-60 -40,-40 -25,-5 C-15,10 15,10 0,0Z', ORG) + path('M0,-5 C14,-20 8,-35 0,-50 C-8,-35 -18,-22 -10,-8Z', YEL), x, y, s)
put(HM, 'term.0', title('Heat climbs the handle') + pot(250, 340, 280, 130) + flame(250, 570, 1.0) + path('M300,310 L620,110 L640,140 L320,350Z', '#9aa0ab')
    + ''.join(ah(360 + k * 70, 300 - k * 44, 400 + k * 70, 275 - k * 44, RED, 5, 13) for k in range(3)) + T(580, 250, 'slow climb', 's') + T(250, 290, 'hot pot', 's'))
def convect(head, w=280):
    x0 = 400 - w / 2
    return (title(head) + path(f'M{x0},150 L{x0+14},400 L{x0+w-14},400 L{x0+w},150', '#d8ecfb') + flame(400, 505, 1.1) + thin(x0 - 20, 410, x0 + w + 20, 410, GREY, 12)
        + ah(400, 380, 400, 205, RED, 7, 20) + ah(400, 190, x0 + w - 50, 190, RED, 7, 20) + ah(x0 + w - 40, 205, x0 + w - 40, 370, BLUE, 7, 20) + ah(x0 + w - 50, 385, 420, 385, BLUE, 7, 20)
        + ah(400, 190, x0 + 50, 190, RED, 7, 20) + ah(x0 + 40, 205, x0 + 40, 370, BLUE, 7, 20) + ah(x0 + 50, 385, 380, 385, BLUE, 7, 20))
for k in ('term.1', 'term.6', 'expl.2'): put(HM, k, convect('Hot water rises, cool water sinks'))
def stars(n): return ''.join(f'<circle cx="{(k*173)%780+10}" cy="{(k*97)%230+70}" r="{1.5+(k%3)}" fill="#fff6e0"/>' for k in range(n))
def breeze(head, day):
    b = f'<rect width="800" height="600" fill="{"#cfe9fa" if day else "#2a2f45"}"/>' + title(head) + rect(-10, 430, 420, 190, BLUE, 0) + rect(400, 430, 420, 190, '#e6c88a', 0)
    b += circ(680, 110, 44, '#ffd84a') if day else circ(680, 110, 40, '#f1f1e6') + stars(18)
    lo, hi = (ah(100, 410, 700, 410, GREEN), ah(700, 230, 100, 230, GREEN)) if day else (ah(700, 410, 100, 410, GREEN), ah(100, 230, 700, 230, GREEN))
    up, dn = (ah(600, 380, 600, 270, RED, 7, 20), ah(200, 270, 200, 380, BLUE, 7, 20)) if day else (ah(200, 380, 200, 270, RED, 7, 20), ah(600, 270, 600, 380, BLUE, 7, 20))
    return b + up + dn + lo + hi + T(200, 565, 'sea', 't') + T(600, 565, 'land', 't')
put(HM, 'term.8', breeze('Afternoon: wind blows from the sea', True))
put(HM, 'term.13', breeze('Night: wind blows from the land', False))
def surface(x, f, bounce):
    b = rect(x - 110, 420, 220, 40, f, 6)
    for k in range(3):
        ax = x - 70 + k * 70
        b += ah(ax - 60, 120, ax - 10, 400, ORG, 6, 18) + (ah(ax - 10, 400, ax + 70, 220, ORG, 6, 18) if bounce else '')
    return b
put(HM, 'term.10', title('A black bag takes the Sun in') + circ(100, 110, 44, '#ffd84a') + surface(400, '#2f2f3a', False) + T(400, 500, 'arrows go in', 's'))
put(HM, 'term.11', title('A white roof sends it back') + circ(100, 110, 44, '#ffd84a') + surface(400, '#fff', True) + T(400, 500, 'arrows bounce off', 's'))
put(HM, 'expl.6', title('Black takes in, white bounces off') + surface(210, '#2f2f3a', False) + surface(590, '#fff', True) + T(210, 500, 'black: most goes in', 's') + T(590, 500, 'white: most bounces', 's'))
def dotbox(x, y, n, label):
    return rect(x, y, 260, 260, '#fff', 10) + ''.join(dot(x + 25 + (k * 47) % 210, y + 25 + (k * 71 + k // 5 * 33) % 210, 9, BLUE) for k in range(n)) + T(x + 130, y + 305, label, 's')
put(HM, 'term.5', title('Equal boxes, different crowds') + dotbox(100, 130, 30, 'many dots') + dotbox(440, 130, 8, 'few dots'))
put(HM, 'term.14', title('Some heat escapes the pot') + pot(400, 280, 300, 130) + flame(400, 550, 1.3) + ah(300, 470, 180, 420, RED, 6, 16) + ah(500, 470, 620, 420, RED, 6, 16) + T(170, 390, 'escapes', 's') + T(630, 390, 'escapes', 's'))
put(HM, 'expl.5', title('Sunlight crosses empty space') + '<rect x="0" y="130" width="800" height="330" fill="#1f2440"/>' + stars(26) + circ(110, 295, 85, '#ffd84a') + circ(720, 295, 52, BLUE) + path('M690,270 Q720,255 740,275 Q725,300 700,305Z', GREEN)
    + ''.join(f'<path d="M190,{y} q50,-36 100,0 t100,0 t100,0 t100,0" fill="none" stroke="#ffe36e" stroke-width="5"/>' for y in (260, 295, 330)) + clockface(400, 520, 50, .13) + T(470, 530, '8 minutes', 's', 'start') + T(110, 440, 'Sun', 's') + T(720, 440, 'Earth', 's'))
put(HE, 'expl.8', title('Rails grow in the heat') + circ(680, 110, 40, '#ffd84a') + ''.join(rect(x, 330, 30, 120, BROWN, 3) for x in (90, 250, 410, 570, 690)) + rect(40, 300, 335, 36, STEEL, 4) + rect(395, 300, 365, 36, STEEL, 4) + T(385, 270, 'small gap', 's') + thin(385, 280, 385, 320, INK, 2) + thermo(120, 120, 110, .7) + T(180, 190, '40 deg C', 's', 'start') + T(400, 520, 'hot steel grows a little longer', 's'))
put(HE, 'term.12', title('Warm air: big. Fridge air: small') + rect(40, 110, 330, 400, '#ffe9c8', 12) + rect(430, 110, 330, 400, '#d8ecfb', 12) + balloon(205, 290, RED, 80) + balloon(595, 330, RED, 45) + T(205, 140, 'warm', 't') + T(595, 140, 'fridge', 't'))

# ---------- pollution ----------
def mix(t): return '#%02x%02x%02x' % (round(232 + (255 - 232) * t), round(89 + (225 - 89) * t), round(59 + (225 - 59) * t))
def glass(x, y, t, w=110, h=150): return tumbler(x, y, w, h, mix(t), .75)
def spoon_over(x, y): return path(f'M{x},{y} L{x+90},{y-60} L{x+98},{y-48} L{x+8},{y+12}Z', STEEL) + el(x - 6, y + 22, 18, 12, STEEL, -35) + drop(x - 8, y + 68, .8, RED)
def drop(x, y, s=1, f=RED): return g(path('M0,-24 C14,-4 18,6 18,12 A18,18 0 0 1 -18,12 C-18,6 -14,-4 0,-24Z', f), x, y, s)
put(PO, 'term.0', title('A spoonful spreads out') + spoon_over(230, 200) + glass(400, 300, .75, 180, 230) + f'<path d="M330,330 Q360,360 400,335 Q430,320 460,345 L450,365 Q400,380 340,365Z" fill="{RED}" opacity=".6"/>' + T(400, 580, 'red spreads out into pale pink', 's'))
put(PO, 'term.1', title('Strong and weak') + glass(220, 200, 0, 170, 230) + glass(580, 200, .8, 170, 230) + T(220, 140, 'strong', 't') + T(580, 140, 'weak', 't') + T(400, 520, 'same red, different amount in the water', 's'))
put(PO, 'term.2', title('One drop in a bathtub') + path('M140,330 L660,330 L620,480 L180,480Z', SKY) + rect(120, 310, 560, 24, '#fff', 8) + drop(300, 230, 1.2) + circ(580, 175, 100, '#fff') + ''.join(dot(520 + (k * 37) % 120, 120 + (k * 53) % 110, 5, '#cfe3ef') for k in range(40)) + dot(590, 175, 8, RED)
    + thin(500, 240, 330, 350, INK, 2) + T(330, 130, 'one red in a million', 's') + T(400, 560, 'a drop is lost in the bath', 's'))
put(PO, 'expl.2', title('Each spoonful, a bit paler') + ''.join(glass(110 + k * 190, 260, t, 120, 180) for k, t in enumerate((0, .45, .75, .92))) + ''.join(ah(170 + k * 190, 200, 225 + k * 190, 200, INK, 5, 14) for k in range(3)) + T(400, 540, 'one spoonful goes from each into the next', 's'))
def lerp(t): return '#%02x%02x%02x' % tuple(round(a + (b - a) * t) for a, b in zip((0x9a, 0x7a, 0x55), (0xd8, 0xec, 0xfb)))
def tanks(head, labels):
    b = title(head)
    for k, lab in enumerate(labels):
        x = 30 + k * 190
        b += rect(x, 200, 160, 230, lerp(k / 3), 6) + T(x + 80, 480, lab, 's') + (ah(x + 165, 260, x + 205, 260, INK, 5, 14) if k < 3 else '')
    b += ''.join(thin(46 + k * 22, 200, 46 + k * 22, 270, INK, 4) for k in range(7)) + rect(222, 400, 156, 30, '#6b4a2a', 0)
    b += ''.join(circ(430 + (k * 41) % 100, 250 + (k * 67) % 150, 8, '#fff') for k in range(9)) + ''.join(dot(430 + (k * 31) % 110, 220 + (k * 53) % 150, 5, GREEN) for k in range(6))
    return b + rect(676, 140, 14, 130, '#4aa3df', 0) + rect(660, 130, 120, 14, '#4aa3df', 0)
put(PO, 'term.11', tanks('A treatment plant, step by step', ('screen', 'settle', 'microbes', 'chlorine')))
put(PO, 'expl.10', tanks('From dirty water to clean', ('screen', 'settle', 'microbes', 'chlorine')))

# ---------- heat ----------
def vessel(x, y, w, h, n, label):
    return (path(f'M{x},{y} L{x+10},{y+h} L{x+w-10},{y+h} L{x+w},{y}', SKY) + ''.join(dot(x + 25 + (k * 43) % (w - 50), y + 25 + (k * 67) % (h - 50), 5, BLUE) for k in range(n)) + thermo(x + w + 30, y + h - 150, 150, .5) + T(x + w + 30, y + h + 50, '40', 's') + T(x + w / 2, y + h + 50, label, 's'))
put(HE, 'expl.0', title('Same temperature, different amounts') + vessel(70, 360, 120, 90, 6, 'katori') + vessel(380, 190, 280, 260, 60, 'bucket') + T(400, 570, 'both read 40: the bucket holds far more heat', 's'))

if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for k, v in out.items(): open(os.path.join(sys.argv[1], k + '.svg'), 'w').write(v)
