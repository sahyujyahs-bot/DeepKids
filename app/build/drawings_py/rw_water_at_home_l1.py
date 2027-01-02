"""Pictures of the lesson Water at home (L1): python3 rw_water_at_home_l1.py <out>"""
import base64, os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insects_l3 import INK, wrap, circ, dot, line, poly, el, g, arrow, curve
from l45_h4 import rect, path, dashed
from l5_two_strands import big
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SKY, SOIL, W, STEEL, CLAY, SKIN, TABLE, DARK = '#d6ecf7', '#c9a877', '#8fd0f0', '#cfd6de', '#c9683a', '#b5794c', '#f3c469', '#4b5068'
def save(k, *b): open(f'{OUT}/{k}.svg', 'w').write(wrap(''.join(b)))
def bg(f): return f'<rect width="800" height="600" fill="{f}"/>'
def area(x, y, w, h, f): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>'
def table(y=400): return bg('#efe4cf') + area(0, y, 800, 600 - y, TABLE) + line([(0, y), (800, y)])
def drop(x, y, s=1, f='#4aa3df'): return path(f'M{x},{y-18*s} Q{x+15*s},{y+4*s} {x},{y+14*s} Q{x-15*s},{y+4*s} {x},{y-18*s} Z', f, 3)
def tumbler(x, y, s=1, lvl=.8, f=STEEL):  # (x, y): middle of the base
    b = f'<path class="o" d="M-38,-110 L38,-110 L28,0 L-28,0 Z" fill="{f}"/>'
    if lvl: b += el(0, -110, 38, 9, W)
    else: b += el(0, -110, 38, 9, '#9aa4b0')
    return g(b, x, y, s)
def glass(x, y, s=1):
    return g('<path class="o" d="M-50,-150 L50,-150 L38,0 L-38,0 Z" fill="#fff"/><path d="M-46,-118 L46,-118 L36,-3 L-36,-3 Z" fill="#bfe5f7"/><path class="o n" d="M-50,-150 L50,-150 L38,0 L-38,0 Z"/>', x, y, s)
def bucket(x, y, s=1, f='#4f9bd9', lvl=0, lid=False, clear=False):
    b = '<path class="o n" d="M-70,-120 Q0,-215 70,-120"/>' + f'<path class="o" d="M-72,-120 L72,-120 L54,0 L-54,0 Z" fill="{"#eef5fa" if clear else f}"/>'
    if clear and lvl:
        t = -120 * lvl; w = 54 + 18 * lvl
        b += f'<path d="M{-w+2},{t} L{w-2},{t} L53,-2 L-53,-2 Z" fill="{W}"/>'
    if lid: b += f'<rect class="o" x="-80" y="-134" width="160" height="20" rx="8" fill="#2f6fae"/>' + '<rect class="o" x="-16" y="-146" width="32" height="12" rx="5" fill="#2f6fae"/>'
    else: b += el(0, -120, 72, 13, W if lvl and not clear else '#dbe7f0' if clear else '#2f6fae')
    return g(b, x, y, s)
def bottle(x, y, s=1, lvl=1, holes=False, cap=True):
    b = '<path class="o" d="M-16,-190 L16,-190 L16,-172 Q40,-160 40,-135 L40,-8 Q40,0 32,0 L-32,0 Q-40,0 -40,-8 L-40,-135 Q-40,-160 -16,-172 Z" fill="#f2fafe"/>'
    if lvl: b += f'<path d="M-38,{-140*lvl} L38,{-140*lvl} L38,-8 Q38,-3 32,-3 L-32,-3 Q-38,-3 -38,-8 Z" fill="{W}"/>'
    if cap: b += '<rect class="o" x="-19" y="-210" width="38" height="22" rx="4" fill="#2f6fae"/>'
    if holes: b += ''.join(dot(k, -22, 4) for k in (-18, 0, 18))
    return g(b, x, y, s)
def tap(x, y, s=1, run=0, drip=False):  # (x, y): the mouth of the tap, water falls from there
    b = '<path class="o" d="M110,-92 L20,-92 Q-16,-92 -16,-52 L-16,0 L16,0 L16,-50 Q16,-60 26,-60 L110,-60 Z" fill="#b9c3ce"/><rect class="o" x="40" y="-116" width="16" height="26" fill="#b9c3ce"/><rect class="o" x="18" y="-132" width="60" height="18" rx="8" fill="#d8402f"/>'
    if run: b = f'<rect x="-9" y="0" width="18" height="{run}" fill="{W}"/>' + b
    if drip: b += drop(0, 30, 1)
    return g(b, x, y, s)
def paper(x, y, w, h, b=''): return rect(x, y, w, h, '#fffdf7', 6) + b
def pencil(x, y, rot=-30, s=1): return g('<rect class="o" x="0" y="-11" width="130" height="22" fill="#f6c744"/><rect class="o" x="-18" y="-11" width="20" height="22" fill="#e99aa8"/><polygon class="o" points="130,-11 162,0 130,11" fill="#f3dcae"/><polygon points="151,-4 162,0 151,4" fill="#1f2440"/>', x, y, s, rot)
def crayons(x, y): return ''.join(g(f'<rect class="o" x="0" y="-10" width="90" height="20" rx="3" fill="{c}"/><polygon class="o" points="90,-9 112,0 90,9" fill="{c}"/>', x, y + 32 * i) for i, c in enumerate(('#e8593b', '#4aa3df', '#7ab648')))
def soap(x, y): return rect(x - 45, y - 46, 90, 46, '#8fd6c0', 16) + line([(x - 22, y - 30), (x + 10, y - 30)], 3)
def plant(x, y, s=1):
    lv = ''.join(f'<path class="o" d="M0,{-100-h} Q{k*50},{-140-h} {k*62},{-98-h} Q{k*30},{-82-h} 0,{-100-h} Z" fill="#5fae4a"/>' for h in (0, 46, 92) for k in (-1, 1))
    return g('<path class="o n" d="M0,-80 L0,-225"/>' + lv + '<path class="o" d="M-52,-72 L52,-72 L38,0 L-38,0 Z" fill="#c9683a"/><rect class="o" x="-60" y="-90" width="120" height="22" rx="4" fill="#d67a4a"/>', x, y, s)
def matka(x, y, s=1, lid=True):
    return g(f'<path class="o" d="M-45,-190 Q-120,-150 -115,-85 Q-105,0 0,0 Q105,0 115,-85 Q120,-150 45,-190 Z" fill="{CLAY}"/><rect class="o" x="-58" y="-212" width="116" height="26" rx="10" fill="#b95a2e"/>' + ('<path class="o" d="M-66,-212 Q0,-256 66,-212 Z" fill="#cfd6de"/>' + '<circle class="o" cx="0" cy="-240" r="9" fill="#cfd6de"/>' if lid else el(0, -208, 48, 9, W)), x, y, s)
def kudam(x, y, s=1, f='#ec5a94'): return g(f'<path class="o" d="M-26,-82 Q-62,-70 -60,-38 Q-56,0 0,0 Q56,0 60,-38 Q62,-70 26,-82 Z" fill="{f}"/><rect class="o" x="-36" y="-98" width="72" height="18" rx="8" fill="{f}"/>', x, y, s)
def hand(x, y, s=1, rot=0, tip=None, sleeve='#f29c38'):  # fingers point down, (x, y): the finger tips
    b = f'<rect class="o" x="-38" y="-230" width="76" height="60" rx="8" fill="{sleeve}"/><path class="o" d="M-30,-172 L30,-172 L40,-110 L40,-60 L-40,-60 L-40,-110 Z" fill="{SKIN}"/>'
    for i, l in enumerate((-8, 0, -2, -14)):
        fx = -40 + 20 * i; b += f'<rect class="o" x="{fx}" y="-75" width="20" height="{75+l}" rx="10" fill="{SKIN}"/>'
        if tip: b += f'<rect class="o" x="{fx}" y="{l-22}" width="20" height="22" rx="10" fill="{tip}"/>'
    b += f'<rect x="-37" y="-100" width="74" height="34" fill="{SKIN}"/><rect class="o" x="32" y="-122" width="20" height="62" rx="10" fill="{SKIN}" transform="rotate(-16 42 -122)"/>'
    return g(b, x, y, s, rot)
def point(x, y, s=1, rot=0):  # one finger pointing down at (x, y)
    return g(f'<rect class="o" x="-36" y="-200" width="72" height="56" rx="8" fill="#f29c38"/><rect class="o" x="-10" y="-80" width="20" height="80" rx="10" fill="{SKIN}"/><path class="o" d="M-28,-146 L28,-146 Q40,-110 34,-66 Q10,-50 -12,-62 Q-38,-90 -28,-146 Z" fill="{SKIN}"/><path class="o n" d="M12,-62 L12,-90 M24,-62 L24,-88"/>', x, y, s, rot)
def soapy(x, y, s=1):  # two hands held flat under the water, seen from the side
    b = f'<rect class="o" x="-250" y="-34" width="70" height="68" rx="8" fill="#f29c38"/><path class="o" d="M-182,-24 L-90,-26 Q-40,-34 10,-22 Q36,-16 34,-2 Q30,8 0,8 L-90,26 L-182,26 Z" fill="{SKIN}"/><path class="o n" d="M-60,10 Q-20,-2 30,0"/>'
    return g(b + ''.join(f'<circle class="o" cx="{a}" cy="{c}" r="{r}" fill="#fff" style="stroke-width:2.5"/>' for a, c, r in ((-60, -34, 15), (-34, -42, 11), (-10, -32, 14), (-84, -30, 9), (14, -28, 8), (-24, 10, 10))), x, y, s)
def cloud(x, y, s=1, rain=True):
    b = '<path class="o" d="M-70,20 Q-105,15 -95,-14 Q-85,-40 -55,-32 Q-40,-70 0,-60 Q35,-72 50,-36 Q92,-42 95,-8 Q98,20 65,20 Z" fill="#e4eaf0"/>'
    if rain: b += ''.join(f'<line x1="{k}" y1="34" x2="{k-10}" y2="62" stroke="#3f8fd0" stroke-width="5" stroke-linecap="round"/>' for k in (-55, -20, 15, 50))
    return g(b, x, y, s)
def mozzie(x, y, s=1):
    legs = ''.join(f'<path class="o n" d="M{a},6 Q{a+b*.6},{-16} {a+b},52" style="stroke-width:3"/>' for a, b in ((-12, -44), (-4, -20), (2, 6), (6, 22), (12, 42), (14, 62)))
    return g(legs + el(-52, 8, 46, 9, '#6b5a4a', -12) + ''.join(f'<line x1="{k}" y1="{-2-(k+52)*-.02}" x2="{k}" y2="18" stroke="#fff" stroke-width="4"/>' for k in (-70, -54, -38)) + el(2, 0, 19, 15, '#4b4038') + el(-44, -18, 52, 11, '#dfe9f2', 12) + circ(28, 6, 10, '#4b4038') + '<path class="o n" d="M35,12 L62,34" style="stroke-width:3"/><path class="o n" d="M34,0 L54,-8" style="stroke-width:2"/>', x, y, s)
def wriggler(x, y, s=1, rot=0): return g('<path d="M0,0 Q14,18 0,36 Q-12,52 2,70" fill="none" stroke="#5b4a3a" stroke-width="9" stroke-linecap="round"/><circle cx="2" cy="74" r="9" fill="#5b4a3a"/>', x, y, s, rot)
def house(x, y, has): return rect(x - 40, y - 62, 80, 62, '#f1d4a0', 3) + poly([(x - 52, y - 62), (x, y - 104), (x + 52, y - 62)], '#c9683a') + (drop(x, y - 26, 1.3, '#2f86d0') if has else '')
def ladle(x, y, s=1, rot=0): return g(f'<rect class="o" x="-5" y="0" width="10" height="190" rx="5" fill="{STEEL}"/><path class="o" d="M-34,186 L34,186 Q30,222 0,222 Q-30,222 -34,186 Z" fill="{STEEL}"/>', x, y, s, rot)
def bowl(x, y, s=1, f=W): return g(f'<path class="o" d="M-130,-70 Q-110,0 -40,0 L40,0 Q110,0 130,-70 Z" fill="{STEEL}"/>' + el(0, -70, 130, 22, f), x, y, s)
def saucer(x, y): return el(x, y, 70, 18, '#eef1f5') + path(f'M{x-28},{y-4} Q{x},{y-34} {x+28},{y-4} Z', '#f0b428', 3)
def old(key, x, y, w, h):  # a picture the lesson had before, to add names to
    p = f'app/content/media/img/sci.water.water-at-home.L1/{key}.webp'
    d = subprocess.run(['git', 'show', f'{BASE}:{p}'], capture_output=True, check=True).stdout
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:image/webp;base64,{base64.b64encode(d).decode()}"/>'
BASE = subprocess.run(['git', 'log', '-1', '--format=%H', '--', 'app/content/media/img/sci.water.water-at-home.L1/expl.1.webp'], capture_output=True, text=True).stdout.strip()

# the cards
def journey():
    b = bg(SKY) + area(0, 330, 800, 270, SOIL) + area(0, 300, 800, 34, '#8fc46a') + path('M-10,302 Q70,130 150,240 Q190,290 230,302 Z', '#6fae54')
    b += cloud(105, 95, .95) + path('M100,222 Q140,262 190,286 L300,300 L300,330 L180,330 Q110,290 88,232 Z', W, 3)
    b += rect(345, 226, 120, 76, '#f1d4a0') + rect(360, 246, 40, 26, W) + rect(410, 246, 40, 26, W)
    b += line([(300, 316), (345, 290)], 8) + rect(505, 360, 70, 56, DARK) + circ(540, 388, 16, '#9fb3c8')
    b += path('M440,302 L440,388 L505,388', 'none', 16, '#7d8794') + path('M575,388 L665,388 L665,262', 'none', 16, '#7d8794')
    b += rect(535, 296, 120, 20, '#70757f', 2) + rect(620, 110, 160, 192, '#e9a37c') + ''.join(rect(a, c, 36, 32, '#e7f4fb', 2) for a in (640, 724) for c in (126, 176)) + tap(694, 258, .42, 18) + tumbler(694, 300, .25)
    for n, t, tx, ty in ((1, 'rain', 245, 70), (2, 'river', 245, 285), (3, 'cleaning works', 405, 214), (4, 'pump', 540, 448), (5, 'pipe under', 700, 440), (6, 'tap', 700, 92)):
        b += big(tx, ty, f'{n} {t}', 27)
    return b + big(700, 472, 'the road', 27) + arrow(590, 345, 640, 345) + big(400, 540, 'The water goes from 1 to 6. Not to scale.', 27)
save('expl.0', journey())
def works():
    b = bg('#fff6e0') + ''.join(rect(40 + 250 * i, 170, 220, 230, '#eef1f5') for i in range(3))
    b += area(46, 210, 208, 184, '#c9b48c') + area(46, 350, 208, 44, '#8a6236') + area(296, 200, 208, 90, '#bcd6d6') + area(296, 290, 208, 104, '#e3c27a') + ''.join(dot(306 + 22 * (i % 10), 304 + 20 * (i // 10), 3, '#a88440') for i in range(45)) + area(546, 210, 208, 184, W)
    b += ''.join(arrow(80 + 48 * i, 250, 80 + 48 * i, 320) for i in range(4)) + ''.join(arrow(340 + 60 * i, 225, 340 + 60 * i, 350) for i in range(3)) + ''.join(drop(610 + 40 * i, 140 + 22 * (i % 2), 1, '#7ab648') for i in range(3))
    return b + arrow(262, 145, 288, 165) + arrow(512, 145, 538, 165) + big(150, 90, '1 mud sinks', 30) + big(400, 90, '2 sand', 30) + big(650, 90, '3 chlorine', 30) + big(150, 450, 'The mud lies at', 26) + big(150, 482, 'the bottom.', 26) + big(400, 450, 'Sand holds back', 26) + big(400, 482, 'the small bits.', 26) + big(650, 450, 'A few drops kill', 26) + big(650, 482, 'most germs.', 26)
save('expl.0.0', works())
def crop(key, x, y, w, h, top): return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 {top} {w} {h}">' + old(key, 0, 0, 600, 600) + '</svg>'
save('expl.1', bg('#efe6d2'), crop('expl.1', 100, 0, 600, 247, 25), crop('expl.1', 100, 296, 600, 247, 280), big(206, 276, 'tap', 28), big(394, 276, 'tanker', 28), big(588, 276, 'well', 28), big(300, 574, 'handpump', 28), big(505, 574, 'rain from a roof', 28))
save('expl.1.0', bg('#fff6e0'), big(400, 62, '2019: 1 in every 6 village homes had a tap', 30), ''.join(house(90 + 124 * i, 220, i == 0) for i in range(6)), big(400, 340, '2026: about 4 in every 5', 30), ''.join(house(150 + 125 * i, 495, i < 4) for i in range(5)), drop(300, 556, 1.1, '#2f86d0'), big(330, 566, '= has a tap', 27, a='start'))
def roof():
    b = bg(SKY) + area(0, 520, 800, 80, SOIL) + line([(0, 520), (800, 520)]) + rect(240, 170, 380, 350, '#f1d4a0', 2)
    b += ''.join(line([(240, y), (620, y)]) for y in (286, 402)) + rect(360, 74, 150, 96, '#3a3f55') + area(366, 104, 138, 60, W)
    b += path('M200,500 L200,60 L400,60 L400,84', 'none', 14, '#7d8794') + rect(160, 470, 76, 50, DARK) + path('M470,170 L470,500', 'none', 14, '#7d8794')
    b += ''.join(line([(470, y), (530, y)], 10) + tap(540, y + 34, .42, 30) for y in (210, 326, 442))
    return b + arrow(170, 400, 170, 260) + arrow(445, 200, 445, 270) + arrow(445, 330, 445, 390) + big(85, 320, 'The pump', 26) + big(85, 350, 'pushes', 26) + big(85, 380, 'water up.', 26) + big(85, 500, 'pump', 28) + big(600, 120, 'tank', 30) + big(712, 300, 'Water runs', 26) + big(712, 330, 'down to', 26) + big(712, 360, 'every tap.', 26)
save('expl.2', roof())
save('expl.3', bg('#f2e0c2'), area(0, 410, 800, 190, '#d8c7a6'), old('expl.3', 90, -10, 600, 600), big(195, 200, 'clay matka', 28), big(300, 535, 'steel pot', 28), big(500, 575, 'kudams', 28), big(600, 232, 'drum', 28))
def clay():
    b = bg('#fff6e0') + matka(185, 460, 1.15) + rect(150, 300, 50, 60, 'none', 2) + dashed([(200, 300), (360, 90)]) + dashed([(200, 360), (360, 510)])
    b += area(360, 90, 130, 420, W) + area(490, 90, 130, 420, CLAY) + area(620, 90, 150, 420, '#eef7fb')
    for y in (150, 240, 330, 420): b += path(f'M490,{y} Q520,{y-14} 550,{y} Q585,{y+14} 620,{y}', 'none', 9, W) + drop(634, y + 2, .8) + path(f'M652,{y} q14,-14 28,0 t28,0', 'none', 4, '#d9622b') + arrow(708, y, 748, y)
    return b + rect(360, 90, 410, 420, 'none', 4) + big(425, 70, 'water', 27) + big(555, 70, 'clay wall', 27) + big(695, 70, 'air', 27) + big(555, 550, 'Water creeps out, dries into the', 25) + big(555, 580, 'air, and takes warmth with it.', 25) + big(185, 540, 'matka', 28)
save('expl.4', clay())
def germs(x, y, r):
    b = circ(x, y, r, '#eaf6fb')
    for a, c, rot, f in ((-60, -50, 20, '#7ab648'), (10, -75, 70, '#7ab648'), (60, -25, -30, '#7ab648'), (-30, 10, 100, '#7ab648'), (35, 50, 10, '#7ab648'), (-55, 60, -40, '#7ab648')): b += f'<rect class="o" x="{x+a-20}" y="{y+c-9}" width="40" height="18" rx="9" fill="{f}" transform="rotate({rot} {x+a} {y+c})" style="stroke-width:3"/>'
    return b + ''.join(circ(x + a, y + c, 9, '#e8746a') for a, c in ((-10, -25), (75, 25), (-85, 5), (0, 90)))
save('expl.5', table(430), glass(150, 480, 1.5), glass(370, 480, 1.5), dashed([(385, 380), (520, 200)]), dashed([(385, 400), (540, 400)]), germs(630, 270, 130), big(150, 530, 'looks clear', 28), big(370, 530, 'looks clear', 28), big(630, 90, 'germs, drawn', 27), big(630, 122, 'much bigger', 27), big(630, 480, 'This water has germs', 27), big(630, 512, 'in it.', 27))
def boil():
    b = table(440) + rect(210, 400, 380, 70, '#5a6072') + path('M300,400 Q320,370 340,400 M380,400 Q400,366 420,400 M460,400 Q480,370 500,400', 'none', 7, '#3f7fd0')
    b += rect(260, 210, 280, 170, STEEL) + area(266, 240, 268, 134, W) + ''.join(circ(290 + 42 * i, 350 - 32 * (i * 3 % 4), 10 + i % 3 * 3, '#eaf7fd') for i in range(6)) + rect(210, 240, 50, 22, INK) + rect(540, 240, 50, 22, INK)
    return b + ''.join(path(f'M{x},190 q20,-24 0,-48 t0,-48', 'none', 6, '#a8b4c0') for x in (320, 400, 480)) + big(660, 130, 'steam:', 27) + big(660, 162, 'very hot', 27) + big(120, 320, 'big bubbles', 27) + big(120, 352, 'for 1 minute', 27) + big(400, 540, 'A grown-up does the boiling.', 30)
save('expl.5.0', boil())
save('expl.6', table(430), matka(330, 500, 1.35), line([(560, 120), (700, 120)], 8), path('M620,120 L620,150 Q620,165 632,160', 'none', 5), ladle(620, 152, 1.15), big(330, 130, 'lid', 30), big(330, 558, 'drinking pot', 30), big(690, 300, 'long', 28), big(690, 332, 'ladle', 28))
def dip():
    b = table(450) + f'<path class="o" d="M230,220 Q190,540 260,540 L540,540 Q610,540 570,220 Z" fill="#dfe7ee"/>' + f'<path d="M226,290 Q206,536 262,536 L538,536 Q594,536 574,290 Z" fill="{W}"/>' + tumbler(400, 410, 1.1, 1)
    b += g(f'<rect class="o" x="-38" y="-250" width="76" height="70" rx="8" fill="#f29c38"/><path class="o" d="M-30,-182 L30,-182 L44,-90 L40,-40 L-40,-40 L-44,-90 Z" fill="{SKIN}"/>' + ''.join(f'<rect class="o" x="{-44+22*i}" y="-50" width="22" height="88" rx="11" fill="{SKIN}"/>' for i in range(4)), 400, 290)
    return b + ''.join(f'<rect x="{x}" y="{y}" width="16" height="8" rx="4" fill="#5f9a35"/>' for x, y in ((330, 320), (300, 360), (470, 335), (500, 380), (340, 440), (450, 450), (290, 470), (520, 480))) + big(110, 330, 'germs from', 26) + big(110, 362, 'the fingers', 26) + line([(180, 340), (300, 362)], 3) + big(660, 280, 'fingers in', 26) + big(660, 312, 'the water', 26) + line([(590, 290), (448, 316)], 3) + big(400, 582, 'Germs are really too small to see.', 26)
save('expl.6.0', dip())
save('expl.7', table(470), rect(90, 200, 240, 310, '#eaf3fb', 10), area(95, 270, 230, 234, W), ''.join(wriggler(x, 276, .9, r) for x, r in ((140, 15), (200, -8), (260, 12), (300, -5))), mozzie(190, 175, 1.3), rect(470, 200, 240, 310, '#4f9bd9', 10), rect(455, 180, 270, 34, '#2f6fae', 8), big(210, 90, 'open drum', 30), big(590, 130, 'tight lid', 30), big(210, 420, 'wrigglers', 28), big(590, 360, 'no way in', 28, '#fff'), big(210, 560, 'Mosquitoes can lay eggs.', 27), big(590, 560, 'No eggs, no wrigglers.', 27))
save('expl.7.0', bg('#fff6e0'), ''.join(area(40 + 250 * i, 290, 220, 150, W) for i in range(3)), ''.join(el(120 + 14 * i, 296 if i % 2 else 290, 5, 11, '#4b4038') for i in range(6)), wriggler(400, 294, 1.5, 8), mozzie(655, 210, 1.1), arrow(235, 90, 300, 90), arrow(500, 90, 565, 90), big(150, 100, '1 eggs', 30), big(400, 100, '2 wriggler', 30), big(650, 100, '3 wings', 30), big(150, 480, 'on or near', 26), big(150, 512, 'still water', 26), big(400, 480, 'lives in', 26), big(400, 512, 'the water', 26), big(650, 480, 'flies away', 26), big(400, 568, 'All drawn much bigger than they are.', 25))
def drain():
    b = bg('#efe6d2') + area(0, 300, 800, 300, SOIL) + line([(0, 300), (800, 300)]) + tap(150, 150, .8, 170) + rect(95, 292, 110, 16, '#7d8794', 3) + area(141, 300, 18, 110, W)
    b += rect(390, 200, 130, 60, '#eef1f5') + path('M455,260 L455,410', 'none', 20, '#9a8058') + rect(620, 130, 90, 90, '#eef1f5') + path('M610,220 L720,220 Q715,290 670,296 Q620,290 610,220 Z', '#eef1f5') + path('M665,296 L665,410', 'none', 20, '#9a8058')
    return b + rect(60, 405, 700, 70, '#9a8058', 30) + ''.join(arrow(x, 440, x + 60, 440) for x in (260, 500)) + big(290, 240, 'clean', 27) + big(290, 270, 'water', 27) + line([(250, 245), (168, 250)], 3) + big(455, 180, 'kitchen sink', 27) + big(665, 110, 'toilet', 27) + big(400, 525, 'drain: now all of it is dirty', 30)
save('expl.8.0', drain())
def ways():
    b = bg('#fff6e0') + ''.join(rect(x, y, 370, 225, c, 14) for x, y, c in ((20, 15, '#e3f1f8'), (410, 15, '#fbe6cf'), (20, 305, '#fbe6cf'), (410, 305, '#e3f1f8')))
    b += tap(255, 120, .62) + soapy(240, 195, .8) + bucket(600, 215, .9)
    b += g('<rect class="o" x="-36" y="-78" width="72" height="78" rx="6" fill="#d8402f"/><path class="o n" d="M36,-62 Q74,-40 36,-16" style="stroke-width:8"/>', 480, 190) + tap(180, 430, .8, 0, True) + circ(330, 450, 26, '#3a3f4a') + circ(330, 450, 12, '#fbe6cf') + bowl(520, 440, .6, '#f4f2ec') + plant(680, 515, .75) + path('M596,396 Q640,392 652,440', 'none', 7, '#f4f2ec')
    return b + big(205, 274, '1 close the tap while you soap', 24) + big(595, 274, '2 use a mug', 26) + big(330, 505, 'washer', 24) + big(205, 565, '3 mend a dripping tap', 25) + big(595, 565, '4 rinse water for a plant', 25)
save('expl.9', ways())
save('expl.10', table(440), g(f'<path class="o" d="M-130,-70 Q-110,0 -40,0 L40,0 Q110,0 130,-70 Z" fill="{STEEL}"/><path d="M-110,-50 L122,-68 Q100,-6 40,-3 L-30,-3 Q-90,-6 -110,-50 Z" fill="#f4f2ec"/>', 300, 230, 1, 28), path('M414,232 Q560,240 566,330', 'none', 16, '#f4f2ec'), path('M414,222 Q572,228 576,330', 'none', 3), plant(590, 510, 1.2), big(230, 90, 'cloudy rice water', 30), big(590, 565, 'tulsi plant', 30))
save('expl.11', bg('#fff6e0'), ''.join(bucket(70 + 100 * i, 340, .62, lvl=1) for i in range(7)), g('<path class="o" d="M-30,-90 L30,-90 L36,0 L-36,0 Z" fill="#eaf6fb"/><path class="o n" d="M33,-76 Q66,-50 35,-20"/><path d="M-32,-62 L32,-62 L34,-3 L-34,-3 Z" fill="#8fd0f0"/>', 400, 500, .75), big(400, 90, 'What planners count for one person,', 29), big(400, 126, 'for one day: about 7 buckets', 29), big(400, 400, '135 litres', 30), big(400, 560, 'What a grown-up drinks: 2 to 3 litres', 29))
def kid3(x, y, s=1): return g(f'<path class="o" d="M-30,-70 L30,-70 L38,0 L-38,0 Z" fill="#4aa3df"/><rect class="o" x="-34" y="-4" width="26" height="46" rx="8" fill="#6b5a9a"/><rect class="o" x="8" y="-4" width="26" height="46" rx="8" fill="#6b5a9a"/><path class="o n" d="M-32,-58 L-54,-16 M32,-58 L54,-16" style="stroke-width:12;stroke:{SKIN}"/><circle class="o" cx="0" cy="-104" r="38" fill="{SKIN}"/><path class="o" d="M-38,-108 Q-34,-148 0,-146 Q34,-148 38,-108 Q0,-130 -38,-108 Z" fill="#2a2440"/><circle cx="-13" cy="-100" r="5" fill="#1f2440"/><circle cx="13" cy="-100" r="5" fill="#1f2440"/><path class="o n" d="M-12,-84 Q0,-74 12,-84" style="stroke-width:3"/>', x, y, s)
save('expl.12.0', bg('#fff6e0'), ''.join(bottle(50 + 50 * (i % 5), 190 + 135 * (i // 5), .58) for i in range(15)), big(150, 520, '15 bottles,', 27), big(150, 552, '1 litre in each', 27), big(310, 320, '=', 50), kudam(410, 410, 1.3), big(410, 520, '1 full kudam:', 27), big(410, 552, 'about 15 kg', 27), big(500, 262, 'nearly the same', 25), kid3(670, 380, 1.3), big(670, 520, 'a child who is', 27), big(670, 552, '3 years old', 27))
save('expl.12', table(470), rect(190, 410, 420, 90, '#5a6072'), rect(325, 428, 150, 54, '#dff0d8', 4), big(400, 468, '15 kg', 38), rect(170, 386, 460, 24, STEEL), kudam(400, 386, 2.7), big(400, 80, 'a full kudam', 32), big(400, 560, 'It holds 15 litres of water.', 30))
save('expl.14', bg('#e9d9b8'), old('expl.12', 0, 0, 600, 600), big(700, 110, 'eris', 30), big(700, 146, 'in a chain', 27), big(700, 190, 'Water runs', 24), big(700, 218, 'from one to', 24), big(700, 246, 'the next.', 24), big(700, 400, 'stepwell', 30), big(700, 440, 'Stairs go', 24), big(700, 468, 'down to the', 24), big(700, 496, 'water.', 24))
save('hook', bg('#e6edf3'), tap(470, 215, 1.45, 204), soapy(440, 330, 1.35), rect(260, 500, 420, 60, '#fff', 20), el(470, 512, 60, 12, '#4b5068'), ''.join(drop(x, y, .8) for x, y in ((430, 470), (520, 480))), big(590, 400, 'clean water', 28), big(590, 434, 'falling past', 28), big(200, 540, 'drain', 30), line([(245, 532), (405, 514)], 3))
save('intro', bg(SKY), area(0, 440, 800, 160, '#8fc46a'), path('M-10,442 Q90,230 200,442 Z', '#6fae54'), cloud(100, 120, 1), path('M90,370 Q150,420 230,440 L290,520 L120,520 Q110,430 90,370 Z', W, 3), rect(330, 340, 130, 100, '#f1d4a0'), rect(350, 365, 40, 30, W), rect(400, 365, 40, 30, W), tap(570, 340, .9, 0), tumbler(715, 440, 1), arrow(295, 470, 335, 455), arrow(470, 390, 530, 390), arrow(600, 400, 660, 400), big(255, 110, 'rain', 30), big(200, 560, 'river', 30), big(395, 320, 'cleaning works', 27), big(590, 200, 'tap', 30), big(715, 490, 'tumbler', 30))

# things for the activities
def things(k, *a):
    n = len(a); top = (n + 1) // 2 if n > 4 else n; b = bg('#fff6e0')
    for i, (f, t) in enumerate(a):
        r, c = (0, i) if i < top else (1, i - top); m = top if r == 0 else n - top
        x = 800 / m * (c + .5); y = (225 if r == 0 else 490) if n > 4 else 340
        b += f(x, y) + big(x, y + 44, t, 25)
    save(k, b)
sheet = lambda x, y: paper(x - 60, y - 150, 120, 150)
pen = lambda x, y: pencil(x - 60, y - 30, -35)
things('flow.e1', (lambda x, y: bucket(x, y, .8), '2 buckets'), (lambda x, y: tumbler(x, y), 'tumbler'), (lambda x, y: g('<rect class="o" x="-36" y="-78" width="72" height="78" rx="6" fill="#cfd6de"/><path class="o n" d="M36,-62 Q74,-40 36,-16" style="stroke-width:8"/>', x, y), 'steel mug'), (lambda x, y: bottle(x, y, .8, 0), '1 litre bottle'), (soap, 'soap'), (lambda x, y: circ(x, y - 60, 52, '#fff') + line([(x, y - 60), (x, y - 96)]) + line([(x, y - 60), (x + 24, y - 50)]), 'clock'), (lambda x, y: rect(x - 50, y - 110, 100, 110, '#f5a9c0') + line([(x - 50, y - 24), (x + 50, y - 24)], 3), 'towel, cloth'), (lambda x, y: sheet(x - 10, y) + pencil(x - 40, y - 40, -40, .7), 'paper, pencil'))
def fan(x, y, s=1): return g('<rect class="o" x="-7" y="-90" width="14" height="80" fill="#fff"/><rect class="o" x="-50" y="-14" width="100" height="14" rx="7" fill="#fff"/><circle class="o" cx="0" cy="-130" r="62" fill="#eaf4fa"/>' + ''.join(f'<ellipse class="o" cx="0" cy="-156" rx="14" ry="26" fill="#8fd0f0" transform="rotate({a} 0 -130)"/>' for a in (0, 120, 240)) + '<circle class="o" cx="0" cy="-130" r="10" fill="#7d8794"/>', x, y, s)
things('flow.e2', (lambda x, y: tumbler(x - 45, y) + tumbler(x + 45, y), '2 tumblers'), (lambda x, y: rect(x - 60, y - 90, 120, 90, '#fbe3e9'), 'thin cotton cloth'), (fan, 'fan'), (lambda x, y: circ(x, y - 60, 52, '#fff') + line([(x, y - 60), (x, y - 96)]) + line([(x, y - 60), (x + 24, y - 50)]), 'clock'))
things('flow.a1', (sheet, 'sheet of paper'), (lambda x, y: crayons(x - 55, y - 90), 'crayons'), (pen, 'pencil'))
things('flow.a2', (lambda x, y: bowl(x - 65, y, .48) + bowl(x + 65, y, .48), '2 bowls of water'), (lambda x, y: el(x, y - 34, 90, 26, '#eef1f5') + el(x, y - 48, 90, 26, '#eef1f5') + el(x, y - 48, 58, 15, '#fff'), '2 plates'), (lambda x, y: saucer(x, y - 20), 'turmeric, saucer'), (lambda x, y: ladle(x, y - 165, .75), 'long ladle'), (lambda x, y: tumbler(x, y), 'tumbler'), (lambda x, y: rect(x - 55, y - 90, 110, 90, '#a9cdea'), 'old cloth'))
things('flow.a3', (sheet, 'paper'), (pen, 'pencil'))
things('flow.a4', (lambda x, y: bottle(x - 45, y, .85, 0) + bottle(x + 45, y, .85, 0), '2 bottles'), (lambda x, y: bucket(x, y), 'bucket'), (lambda x, y: path(f'M{x-26},{y-130} Q{x},{y-180} {x+26},{y-130}', 'none', 8) + rect(x - 60, y - 135, 120, 135, '#e8874a', 22) + rect(x - 40, y - 62, 80, 44, '#f2a66e'), 'school bag'), (lambda x, y: sheet(x - 10, y) + pencil(x - 40, y - 40, -40, .7), 'paper, pencil'))
def string(x, y): return circ(x - 34, y - 50, 40, '#d9b26a') + path(f'M{x-66},{y-70} q32,20 64,0 M{x-72},{y-46} q38,22 76,0 M{x-62},{y-26} q28,14 56,0', 'none', 3) + circ(x + 42, y - 32, 30, '#f6d96a') + circ(x + 42, y - 32, 13, '#fff6e0')
things('flow.ch1', (lambda x, y: bottle(x, y, .8, 0), '1 litre bottle'), (lambda x, y: line([(x - 30, y - 30), (x + 50, y - 90)], 5) + circ(x - 36, y - 26, 16, '#d8402f'), 'pin'), (string, 'string, tape'), (lambda x, y: bucket(x, y, .8), 'bucket'), (lambda x, y: g('<rect class="o" x="-36" y="-78" width="72" height="78" rx="6" fill="#d8402f"/><path class="o n" d="M36,-62 Q74,-40 36,-16" style="stroke-width:8"/>', x, y), 'mug'), (soap, 'soap'), (lambda x, y: saucer(x, y - 20), 'turmeric'), (lambda x, y: tumbler(x, y), 'tumbler'), (lambda x, y: rect(x - 45, y - 100, 90, 100, '#f5a9c0') + line([(x - 45, y - 24), (x + 45, y - 24)], 3), 'towel'))

# the steps
def grid(x, y, w, h, rows, cols): return paper(x, y, w, h) + ''.join(line([(x, y + h / rows * i), (x + w, y + h / rows * i)], 3) for i in range(1, rows)) + ''.join(line([(x + c, y), (x + c, y + h)], 3) for c in cols)
save('setup.e1.0', bg('#e6edf3'), area(0, 440, 800, 160, '#d8c9ae'), line([(0, 440), (800, 440)]), tap(230, 190, 1.2), bucket(230, 520, 1.3), soap(390, 520), rect(400, 250, 100, 120, '#f5a9c0'), line([(380, 250), (520, 250)], 7), paper(560, 200, 200, 260), big(660, 260, 'My guess:', 28), line([(585, 330), (665, 330)], 3), big(660, 380, 'tumblers', 28), big(230, 570, 'empty bucket', 28))
save('setup.e1.4', table(0), paper(90, 70, 620, 420), tap(240, 170, .7), g('<rect class="o" x="-36" y="-78" width="72" height="78" rx="6" fill="#d8402f"/><path class="o n" d="M36,-62 Q74,-40 36,-16" style="stroke-width:8"/>', 540, 175, .9), g('<path class="o n" d="M-70,-120 Q0,-215 70,-120"/><path class="o" d="M-72,-120 L72,-120 L54,0 L-54,0 Z" fill="#fff"/>', 240, 400, 1.1), g('<path class="o n" d="M-70,-120 Q0,-215 70,-120"/><path class="o" d="M-72,-120 L72,-120 L54,0 L-54,0 Z" fill="#fff"/>', 540, 400, 1.1), big(240, 450, 'running tap', 28), big(540, 450, 'one mug', 28), crayons(330, 510))
save('setup.e2.2', table(380), tumbler(280, 500, 1.35), tumbler(520, 500, 1.35), point(280, 325, 1.15), point(520, 325, 1.15), path('M620,520 Q650,470 700,490 Q770,480 760,530 Q700,560 620,520 Z', '#fbe3e9'), big(280, 550, 'first one', 28), big(520, 550, 'second one', 28))
save('setup.e2.3', table(0), paper(130, 70, 540, 430), g('<path class="o n" d="M-38,-110 L38,-110 L28,0 L-28,0 Z"/>', 290, 400, 1.8), g('<path class="o n" d="M-38,-110 L38,-110 L28,0 L-28,0 Z"/>', 510, 400, 1.8), big(400, 130, 'Which water was cooler?', 30), big(290, 450, 'bare', 28), big(510, 450, 'wet cloth', 28), pencil(560, 560, -20))
def boxes(t): return ''.join(rect(70 + 138 * i, 230, 108, 120, '#fff', 4) + (arrow(180 + 138 * i, 290, 203 + 138 * i, 290) if i < 4 else '') + (big(124 + 138 * i, 305, '?', 46) if t and 0 < i < 4 else '') for i in range(5)) + cloud(124, 290, .45) + tumbler(676, 332, .7)
save('setup.a1.1', table(0), paper(40, 120, 720, 340), boxes(False), pencil(300, 540, -12), crayons(560, 490))
save('setup.a1.2', table(0), paper(40, 190, 720, 300, ''), boxes(True), point(124, 232, 1.0))
save('setup.a2.1', table(330), bowl(210, 500, 1.15), bowl(590, 500, 1.15), hand(210, 320, 1.05, tip='#f0b428'), ladle(590, 90, 1.25), big(210, 550, 'first bowl', 28), big(590, 550, 'second bowl', 28))
save('setup.a2.2', table(330), ''.join(bowl(x, 480, 1.15) + el(x, 398, 165, 30, '#eef1f5') + el(x, 394, 110, 18, '#fff') for x in (210, 590)), big(400, 200, 'How does our own pot stay clean?', 30), big(210, 535, 'first bowl', 28), big(590, 535, 'second bowl', 28))
save('setup.a3.1', table(0), paper(150, 50, 500, 480), big(400, 110, 'Four things we can do', 30), ''.join(big(195, 200 + 85 * i, str(i + 1), 34) + line([(230, 205 + 85 * i), (610, 205 + 85 * i)], 3) for i in range(4)), pencil(590, 560, -35))
save('setup.a4.3', table(0), paper(110, 50, 580, 490), bottle(220, 190, .6), g(path('M-26,-130 Q0,-180 26,-130', 'none', 8) + rect(-60, -135, 120, 135, '#e8874a', 22), 220, 345, .8), bucket(220, 500, .75), ''.join(line([(330, y), (650, y)], 3) for y in (170, 325, 480)), big(490, 110, 'How heavy did it feel?', 27), pencil(600, 580, -30))
save('setup.p1.2', bg('#efe6d2'), area(0, 380, 800, 220, '#d8c9ae'), line([(0, 380), (800, 380)]), bucket(220, 520, 1.2, lvl=1), g('<rect class="o" x="-7" y="-360" width="14" height="340" rx="6" fill="#c89a5a"/><path class="o" d="M-70,10 Q-60,-30 0,-30 Q60,-30 70,10 Z" fill="#eef1f5"/><path class="o n" d="M-40,8 L-32,-22 M-14,8 L-10,-24 M14,8 L10,-24 M40,8 L32,-22"/>', 520, 510, 1.1, 12), el(600, 540, 150, 20, '#bcdcea'), big(220, 575, 'rinse water', 28), big(660, 300, 'mop', 30))
save('setup.p1.3', table(0), grid(170, 50, 460, 430, 6, (170,)), big(255, 97, 'Day', 30), big(485, 97, 'Tumblers', 30), ''.join(big(255, 169 + 72 * i, str(i + 1), 30) for i in range(5)), big(400, 545, 'My guess for all five days: ____', 30), pencil(650, 470, -50, .8))
save('setup.p1.4', table(420), ''.join(tumbler(90 + 90 * i, 500, .9) for i in range(4)), arrow(430, 440, 530, 440), bottle(640, 510, 1.5, 1), big(225, 560, '4 tumblers', 30), big(640, 560, '1 litre', 30))
save('setup.ch1.0', table(450), bottle(300, 540, 2, 0, True, False), line([(430, 480), (353, 494)], 6), circ(445, 477, 17, '#d8402f'), g(f'<rect class="o" x="120" y="-36" width="90" height="72" rx="8" fill="#4f7fd0"/><path class="o" d="M0,-24 Q60,-46 124,-28 L124,28 Q70,40 14,26 Q-6,20 0,-24 Z" fill="{SKIN}"/><path class="o n" d="M6,-2 L60,0"/>', 452, 478), big(300, 100, 'cap off', 28), big(130, 492, '3 tiny', 28), big(130, 524, 'holes', 28), line([(178, 494), (262, 496)], 3), big(560, 370, 'a grown-up', 28), big(560, 402, 'holds the pin', 28))
save('setup.ch1.2', table(330), bottle(130, 520, 1.1, 0, True), string(300, 510), line([(400, 500), (560, 440)], 12), soap(600, 530), bucket(725, 530, .6), big(400, 210, '?', 130), big(130, 565, 'bottle', 27), big(310, 565, 'string, tape', 27), big(480, 565, 'stick', 27), big(600, 565, 'soap', 27), big(725, 565, 'bucket', 27))
save('setup.ch1.3', table(0), paper(110, 90, 580, 370), big(260, 150, 'Test 1', 32), big(540, 150, 'Test 2', 32), line([(400, 90), (400, 460)], 3), rect(190, 200, 140, 120, '#fff'), rect(470, 200, 140, 120, '#fff'), big(260, 380, 'tumblers', 28), big(260, 412, 'of water used', 26), big(540, 380, 'tumblers', 28), big(540, 412, 'of water used', 26), tumbler(200, 580, .85, .8), pencil(400, 540, -12))
save('setup.g1.3', table(0), ''.join(rect(90 + 220 * i, 25, 180, 82, c, 8) + big(180 + 220 * i, 75, t, 30) + ''.join(rect(105 + 220 * i, 116 + 78 * j, 150, 70, '#fffdf7', 6) + big(180 + 220 * i, 162 + 78 * j, str(j + 1), 30) for j in range(6)) for i, (c, t) in enumerate((('#9cc8ee', 'tap'), ('#a8d48a', 'well'), ('#f6bd7c', 'tanker')))), g(point(0, 0, 1.0), 690, 300, 1, 75))

# the story, things to spot and word cards
def crow(x, y, s=1): return g('<path class="o" d="M-90,-40 L-150,-66 L-142,-34 L-90,-14 Z" fill="#2a2d40"/><ellipse class="o" cx="-40" cy="-30" rx="74" ry="38" fill="#3a3f55" transform="rotate(8 -40 -30)"/><path class="o" d="M-96,-44 Q-40,-66 10,-28 Q-40,0 -96,-26 Z" fill="#23263a"/><circle class="o" cx="38" cy="-20" r="28" fill="#6e7488"/><path class="o" d="M58,-16 L92,18 L46,6 Z" fill="#23263a"/><circle cx="46" cy="-24" r="5" fill="#fff"/><path class="o n" d="M-44,6 L-44,44 M-20,6 L-20,44 M-58,46 L-32,46 M-34,46 L-6,46"/>', x, y, s)
def balcony():
    b = bg(SKY) + rect(-10, 250, 530, 90, '#e3cfa8', 2) + rect(-10, 340, 490, 270, '#c98f6a', 2) + el(330, 285, 150, 22, W) + crow(215, 245, 1.25) + path('M470,290 Q520,286 528,330 L528,360', 'none', 9, W)
    return b + ''.join(drop(x, y, .9) for x, y in ((540, 372), (585, 395))) + rect(480, 540, 290, 26, '#b08a58', 2) + plant(600, 540, .72)
save('story.3', balcony())
def tanks(): return bg(SKY) + area(0, 520, 800, 80, '#c9c2b6') + rect(220, 190, 360, 330, '#e9a37c', 2) + ''.join(rect(250 + 82 * i, 225 + 98 * j, 54, 60, '#e7f4fb', 2) for i in range(4) for j in range(3)) + rect(320, 90, 130, 100, '#3a3f55', 14) + rect(355, 74, 60, 18, '#3a3f55') + path('M450,160 L600,160 L600,510', 'none', 13, '#7d8794') + big(385, 50, 'tank', 30) + big(700, 330, 'pipe coming', 27) + big(700, 362, 'down', 27)
save('spot.0', tanks())
def tanker(x, y, s=1): return g('<rect class="o" x="-150" y="-30" width="330" height="18" fill="#4b5068"/><rect class="o" x="-60" y="-120" width="240" height="92" rx="46" fill="#4f9bd9"/><path class="o" d="M-150,-30 L-150,-80 L-130,-118 L-74,-118 L-74,-30 Z" fill="#f6c744"/><path class="o" d="M-138,-80 L-122,-108 L-92,-108 L-92,-80 Z" fill="#e7f4fb"/>' + ''.join(f'<circle class="o" cx="{k}" cy="-4" r="24" fill="#33384a"/><circle cx="{k}" cy="-4" r="9" fill="#cfd6de"/>' for k in (-112, 70, 130)) + '<path class="o n" d="M180,-60 Q220,-60 222,-20" style="stroke-width:14;stroke:#33384a"/>', x, y, s)
save('spot.1', bg('#e6edf3'), ''.join(rect(20 + 200 * i, 80, 170, 230, c, 2) + rect(50 + 200 * i, 120, 44, 50, '#fff', 2) + rect(115 + 200 * i, 120, 44, 50, '#fff', 2) for i, c in enumerate(('#f1d4a0', '#e9a37c', '#cfe3c0', '#f5cfd8'))), area(0, 310, 800, 290, '#b9b4aa'), tanker(250, 410, 1.25), ''.join(kudam(590 + 62 * i, 440, .5, c) for i, c in enumerate(('#ec5a94', '#7ab648', '#f29c38'))), ''.join(kudam(150 + 80 * i, 560, .62, c) for i, c in enumerate(('#f6c744', '#ec5a94', '#7ab648', '#4f9bd9', '#f29c38'))), bucket(600, 560, .6, '#d8402f'), bucket(710, 560, .6, '#7ab648'))
save('term.0', bg(SKY), area(0, 330, 800, 270, SOIL), line([(0, 330), (800, 330)]), path('M20,330 L190,330 Q180,420 100,420 Q30,410 20,330 Z', W), rect(240, 240, 150, 90, '#f1d4a0'), rect(255, 262, 54, 32, W), rect(322, 262, 54, 32, W), line([(180, 360), (290, 360), (290, 330)], 12), line([(350, 330), (350, 440), (440, 440)], 12), rect(440, 412, 76, 58, DARK), line([(516, 440), (680, 440), (680, 240)], 12), tap(640, 270, .7, 40), big(100, 300, 'lake', 29), big(315, 220, 'cleaning works', 27), big(478, 510, 'pump', 29), big(640, 490, 'pipe', 29), big(620, 165, 'tap', 29))
def well(k): save(k, bg(SKY), area(0, 430, 800, 170, '#c8b27c'), rect(215, 90, 24, 290, '#a8764a', 3), rect(561, 90, 24, 290, '#a8764a', 3), rect(200, 70, 400, 26, '#a8764a', 4), path('M210,370 L210,520 Q400,580 590,520 L590,370 Z', '#a9a49c'), path('M210,430 Q400,490 590,430 M210,478 Q400,538 590,478 M300,400 L300,450 M400,416 L400,466 M500,400 L500,450 M350,458 L350,508 M450,458 L450,508', 'none', 3), el(400, 370, 190, 46, '#3f5a70'), circ(400, 128, 28, '#7d8794'), line([(374, 130), (374, 330)], 5), line([(426, 130), (610, 420)], 5), g('<path class="o n" d="M-30,-58 Q0,-100 30,-58"/><path class="o" d="M-32,-58 L32,-58 L24,0 L-24,0 Z" fill="#cfd6de"/>', 374, 372, .9), big(140, 200, 'rope', 29), line([(175, 195), (368, 215)], 3), big(130, 320, 'bucket', 29), line([(180, 318), (344, 342)], 3))
well('term.1'); well('term.7')
save('term.18', bg('#fff6e0'), mozzie(400, 300, 4), big(400, 560, 'drawn much bigger', 29), big(200, 130, 'wing', 29), line([(215, 145), (250, 200)], 3))
save('term.24', table(470), rect(250, 400, 300, 70, '#5a6072'), rect(345, 415, 110, 40, '#dff0d8', 4), big(400, 446, '1 kg', 30), rect(230, 380, 340, 22, STEEL), bottle(400, 380, 1.3), big(570, 250, '1 litre', 30), big(570, 284, 'of water', 30))
save('term.27', bg(SKY), area(0, 440, 800, 160, '#8fc46a'), path('M0,160 L220,300 L220,600 L0,600 Z', '#7fb35f'), path('M800,160 L580,300 L580,600 L800,600 Z', '#7fb35f'), path('M110,232 L690,232 L580,320 L220,320 Z', W), path('M190,300 L610,300 L560,520 L240,520 Z', '#b3ada3'), ''.join(line([(198 + 9 * i, 340 + 44 * i), (602 - 9 * i, 340 + 44 * i)], 3) for i in range(4)), big(400, 285, 'lake', 30), big(400, 420, 'wall', 32))
def eris():
    b = bg('#a9d184')
    for i, (x, y) in enumerate(((210, 120), (400, 290), (590, 460))): b += path(f'M{x-150},{y-50} Q{x},{y-95} {x+150},{y-50} Q{x+140},{y+50} {x},{y+52} Q{x-140},{y+50} {x-150},{y-50} Z', W, 3) + path(f'M{x-154},{y-44} Q{x-140},{y+58} {x},{y+60} Q{x+140},{y+58} {x+154},{y-44}', 'none', 18, '#9a6b3c')
    return b + path('M300,160 L325,232', 'none', 14, W) + path('M490,330 L515,402', 'none', 14, W) + arrow(345, 178, 365, 220) + arrow(535, 348, 555, 390) + big(620, 130, 'wall of earth', 29) + line([(530, 130), (366, 110)], 3) + big(210, 125, 'eri', 32) + big(400, 295, 'eri', 32) + big(590, 465, 'eri', 32)
save('term.28', eris())
save('term.39', table(430), bucket(270, 520, 1.5, lvl=1), g('<rect class="o" x="-36" y="-78" width="72" height="78" rx="6" fill="#cfd6de"/><ellipse class="o" cx="0" cy="-78" rx="36" ry="8" fill="#9aa4b0"/><path class="o n" d="M36,-62 Q74,-40 36,-16" style="stroke-width:8"/>', 560, 520, 1.7), big(560, 340, 'mug', 32))
save('term.5', bg(SKY), area(0, 480, 800, 120, SOIL), rect(470, 200, 220, 280, '#f1d4a0', 2), rect(510, 90, 140, 110, '#3a3f55'), area(516, 130, 128, 64, W), rect(150, 400, 110, 80, DARK), circ(205, 440, 22, '#9fb3c8'), path('M260,440 L400,440 L400,70 L560,70 L560,92', 'none', 14, '#7d8794'), arrow(365, 380, 365, 200), big(205, 380, 'pump', 30), big(730, 150, 'tank', 30), big(250, 270, 'water goes up', 29))
def cloth(x, y, s=1): return g('<path class="o" d="M-70,-196 Q-62,-236 0,-238 Q62,-236 70,-196 Q88,-176 84,-150 L62,-168 L44,-140 L20,-166 L-6,-138 L-28,-166 L-52,-142 L-66,-168 L-86,-150 Q-88,-176 -70,-196 Z" fill="#fffdf7"/><path class="o n" d="M-68,-196 Q0,-176 68,-196" style="stroke:#d8402f;stroke-width:7"/>', x, y, s)
save('term.13', bg('#f6e6c8'), area(0, 500, 800, 100, '#d9b98a'), line([(0, 500), (800, 500)]), ''.join(line([(400 + k, 430), (400 + 1.35 * k, 556)], 18) + line([(400 + k, 430), (400 + 1.35 * k, 556)], 11, 'stroke="#a8764a"') for k in (-95, 95)), rect(282, 420, 236, 26, '#a8764a', 6), matka(400, 424, 1.5, False), cloth(400, 424, 1.5), big(660, 130, 'cloth lid', 32), line([(590, 122), (502, 128)], 3), big(140, 300, 'clay pot', 32), line([(208, 292), (262, 296)], 3), big(670, 490, 'stand', 32), line([(612, 481), (532, 480)], 3))
def stepwell():
    n, x0, y0, a, d = 9, 130, 150, 48, 36; P = [(-10, y0), (x0, y0)]
    for k in range(n): P += [(x0 + k * a, y0 + (k + 1) * d), (x0 + (k + 1) * a, y0 + (k + 1) * d)]
    end, low = P[-1]; b = bg(SKY) + area(0, y0, 800, 450, '#e5cf9f')
    for r, y in enumerate((170, 270, 370)):  # the far wall: three floors of arches
        for x in range(192, 680, 74):
            if y + 88 > y0 + d * (x - x0) / a: continue
            b += path(f'M{x},{y+78} L{x},{y+28} Q{x+25},{y-6} {x+50},{y+28} L{x+50},{y+78} Z', '#b08a5a', 3)
        b += line([(x0 + a * (y + 88 - y0) / d, y + 88), (710, y + 88)], 3)
    b += area(end - a, low + 10, 720 - end + a, 200, W) + line([(end - a, low + 12), (710, low + 12)], 3, 'stroke="#3f8fd0"')
    b += poly([*P[:-1], (end - a, 610), (-10, 610)], '#c8a468') + rect(710, y0, 110, 470, '#c8a468', 0)
    for k, (c, f) in enumerate(((3, '#ec5a94'),)):
        x, y = x0 + c * a + a * .5, y0 + (c + 1) * d
        b += line([(x - 8, y), (x - 6, y - 32)], 9) + line([(x + 10, y), (x + 8, y - 32)], 9) + poly([(x - 16, y - 86), (x + 16, y - 86), (x + 24, y - 24), (x - 24, y - 24)], f) + line([(x + 14, y - 78), (x + 26, y - 116), (x + 14, y - 134)], 8) + circ(x, y - 106, 18, SKIN) + path(f'M{x-18},{y-106} A18,18 0 0 1 {x+18},{y-106} Q{x},{y-118} {x-18},{y-106} Z', '#2b2140', 3) + kudam(x, y - 122, .5, '#f6c744')
    return b + big(200, 430, 'stairs', 34) + big(200, 468, 'going down', 34) + big(630, low + 62, 'water', 32)
save('term.29', stepwell())
def works():
    pipe = lambda *p: line(p, 24) + line(p, 16, 'stroke="#8b97a6"'); T = lambda x, f: rect(x, 200, 180, 220, '#eef3f6', 4) + area(x + 4, 226, 172, 190, f)
    rnd = random.Random(4); R = lambda n, x, y, w, h, r, f: ''.join(dot(round(x + w * (k % c + rnd.uniform(.2, .8)) / c), round(y + h * (k // c + rnd.uniform(.2, .8)) / (n // c)), r, f) for c in [round((n * w / h) ** .5)] for k in range(n // c * c))
    b = bg(SKY) + area(0, 420, 800, 180, '#b9d59a') + line([(0, 420), (800, 420)]) + pipe((0, 250), (62, 250)) + pipe((230, 260), (322, 260)) + pipe((490, 395), (582, 395)) + pipe((750, 395), (810, 395))
    b += T(50, '#b9a276') + area(54, 372, 172, 44, '#6f4f31') + R(26, 64, 236, 150, 120, 4, '#6f4f31') + T(310, '#cfd9c4') + area(314, 290, 172, 76, '#ecca7e') + R(60, 320, 296, 160, 64, 2.5, '#a8803c') + area(314, 366, 172, 50, '#a79c8c') + R(22, 324, 374, 152, 34, 8, '#7d7468') + T(570, '#9fdcf7')
    b += arrow(4, 212, 36, 212) + arrow(242, 222, 294, 222) + arrow(502, 355, 554, 355) + arrow(756, 355, 786, 355)
    return b + big(140, 130, 'river water', 29) + big(400, 130, 'sand filter', 29) + big(660, 130, 'clean water', 29) + big(140, 470, 'mud sinks', 29) + big(400, 470, 'sand catches', 29) + big(400, 504, 'the small bits', 29) + big(660, 470, 'germs', 29) + big(660, 504, 'are killed', 29)
save('term.2', works())
save('setup.a4.1', bg('#efe4cf'), area(0, 500, 800, 100, '#dfcfae'), line([(0, 500), (800, 500)]), ''.join(line([(x, 400), (x, 540)], 42) + line([(x, 400), (x, 540)], 34, 'stroke="#6c5a92"') + el(x, 556, 34, 14, '#2b2140') for x in (365, 435)), rect(290, 180, 220, 230, '#f29c38', 40), el(324, 118, 14, 20, SKIN), el(476, 118, 14, 20, SKIN), circ(400, 110, 74, '#2b2140'), circ(400, 36, 24, '#2b2140'), ''.join(line([(400 + k * 125, 230), (400 + k * 142, 350)], 36) + line([(400 + k * 125, 230), (400 + k * 142, 350)], 28, f'stroke="{SKIN}"') for k in (-1, 1)),
    path('M360,186 Q400,150 440,186', 'none', 10), rect(292, 186, 216, 270, '#e0503c', 34), rect(318, 226, 164, 200, '#fff6e0', 16), bottle(361, 418, .84), bottle(439, 418, .84), big(686, 302, 'two full', 29), big(686, 338, 'bottles inside', 29), line([(580, 318), (474, 330)], 3))
def rinse():
    arm = lambda p: line(p, 32) + line(p, 24, f'stroke="{SKIN}"')
    b = bg('#f6ead2') + area(0, 400, 800, 200, '#d8c6a4') + line([(0, 400), (800, 400)]) + path('M450,550 L470,200 Q560,160 650,200 L670,550 Z', '#e8743b') + path('M478,196 L560,178 L652,330 L655,400 Z', '#f6c744') + rect(540, 150, 40, 40, SKIN, 6) + circ(600, 74, 24, '#2b2140') + circ(560, 105, 58, SKIN) + path('M502,102 A58,58 0 0 1 618,102 Q590,66 560,66 Q530,66 502,102 Z', '#2b2140') + dot(541, 112, 5) + dot(579, 112, 5) + path('M546,132 Q560,142 574,132', 'none', 4)
    b += arm([(478, 220), (440, 290), (470, 322)]) + arm([(642, 220), (682, 290), (650, 322)]) + path('M462,306 Q490,296 510,312 Q535,328 560,312 Q585,296 610,312 Q632,326 658,306 L660,338 Q632,356 610,342 Q585,328 560,344 Q535,358 510,342 Q490,330 462,340 Z', '#3f8fd0') + line([(512, 314), (530, 342)], 3) + line([(560, 313), (580, 334)], 3) + line([(606, 312), (624, 342)], 3) + circ(468, 324, 18, SKIN) + circ(652, 324, 18, SKIN)
    b += path('M546,346 Q552,380 548,420 L574,420 Q570,380 576,344 Z', W, 3) + ''.join(drop(x, y, .7) for x, y in ((520, 370), (604, 372), (530, 396), (594, 398))) + bucket(560, 560, 1.25, '#7ab648', 1) + bucket(210, 560, 1.45, '#4f9bd9', 1)
    return b + path('M130,386 Q150,330 190,362 Q214,318 244,360 Q278,340 292,386 Z', '#ec5a94') + ''.join(f'<circle class="o" cx="{x}" cy="{y}" r="{r}" fill="#fff" style="stroke-width:2.5"/>' for x, y, r in ((132, 384, 15), (160, 392, 18), (196, 394, 15), (230, 392, 19), (266, 392, 15), (290, 384, 13)))
save('spot.3', rinse())
