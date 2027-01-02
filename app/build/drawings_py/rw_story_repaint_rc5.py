# more edits to painted pictures, kept in their own look: python3 rw_story_repaint_rc5.py <out folder>, then add_drawing.py with each credit
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rw_story_repaint_rc3.py")).read().split("\n# 1 Ponni")[0])
half = lambda pts: [(x / 2, y / 2) for x, y in pts]  # the points were read off at twice the size
ease = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1)
def collar(im, pts, lo='#45454a', hi='#c9c3ba'):  # a house crow's grey neck: only on black feathers, soft at the edge
    return tint(im, mask(im, half(pts), 4) * (1 - ease(gray(im), 90, 120)) * .95, lo, hi, 8, 62)

# 1 The crow at the window is a house crow
page("crow0", collar(rd("sci.animals.animals-around-us.L3/story.0"), [(388, 312), (415, 322), (436, 352), (446, 372), (472, 400), (460, 430), (442, 468), (420, 450), (392, 404), (368, 388), (338, 364), (352, 345), (372, 325)]), '')

# 2 Two house crows feed a koel chick, bigger and shinier than the two crow chicks beside
im = rd("sci.animals.animals-around-us.L3/story.5")
im = collar(im, [(362, 184), (385, 200), (392, 235), (405, 262), (415, 275), (400, 305), (375, 318), (352, 290), (350, 245), (335, 225), (318, 205), (340, 192)])
im = collar(im, [(712, 180), (690, 200), (685, 235), (672, 262), (665, 285), (690, 318), (715, 328), (735, 290), (722, 250), (735, 228), (765, 205), (740, 190)])
def chick(x, y, s, f):  # a scruffy young crow, mouth open, seen from the chest up
    fl = J(P(f'M{18 * math.cos(a):.1f},{-20 + 17 * math.sin(a):.1f} l{6 * math.cos(a + .4):.1f},{6 * math.sin(a + .4):.1f}', 'none', 1.3, '#4b4a4d') for a in [math.pi * (1 + k / 9) for k in range(10)])
    b = P('M-20,34 C-28,4 -18,-10 -6,-14 L12,-12 C24,0 26,16 22,34Z', '#55524f', 1, '#1d1b1e') + fl + f'<ellipse cx="0" cy="-20" rx="18" ry="17" fill="#2f2d31" stroke="#17161a"/>' + P('M-14,-8 C-6,0 6,0 14,-6 C16,4 10,10 0,10 C-10,10 -16,4 -14,-8Z', '#8b867f', .6, '#55524f')
    b += J(P(f'M{x1},{y1} l{random.uniform(-2, 2):.1f},7', 'none', 1.2, c) for x1, y1, c in ((-14, 14, '#8b867f'), (-6, 18, '#35333a'), (4, 15, '#8b867f'), (12, 20, '#35333a'), (-10, 24, '#35333a'), (8, 26, '#8b867f')))
    b += P('M8,-24 L30,-44 C26,-32 24,-26 20,-22Z', '#3b3430', 1) + P('M8,-16 L34,-20 C26,-10 18,-8 8,-10Z', '#3b3430', 1) + P('M8,-23 L27,-40 L18,-21 L31,-19 L9,-12Z', '#ee8f8f', .7, '#a5484a') + '<circle cx="1" cy="-25" r="3" fill="#15131a" stroke="#8d9aa8" stroke-width=".7"/><circle cx="2" cy="-26" r=".9" fill="#fff"/>'
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{b}</g>'
d5 = lambda pts: 'M' + ' L'.join(f'{x / 2},{y / 2}' for x, y in pts) + 'Z'
front = d5([(240, 474), (300, 484), (352, 510), (400, 540), (470, 560), (560, 575), (612, 556), (632, 522), (690, 500), (760, 478), (900, 480), (900, 760), (100, 760), (100, 490)])
koel = d5([(340, 530), (352, 505), (392, 450), (440, 425), (476, 424), (474, 380), (486, 345), (530, 330), (580, 400), (590, 430), (618, 470), (620, 540), (560, 580)])
sheen = J(P(d, 'none', 2.2, c, 'opacity=".75"') for d, c in (('M245,188 Q239,200 241,212', '#7f97c4'), ('M206,232 Q222,220 240,222', '#7f97c4'), ('M196,248 Q216,234 236,240', '#6f8ab8'), ('M290,222 Q302,238 302,258', '#7f97c4'), ('M262,222 Q270,234 268,250', '#5f7aa8')))
page("crow5", im, paint(chick(152, 246, .82, 1), chick(338, 248, .82, -1)) + f'<clipPath id="k"><path d="{koel}"/></clipPath><clipPath id="f"><path d="{front}"/></clipPath>' + img("crow5_0", im, s='clip-path="url(#k)"') + img("crow5_0", im, s='clip-path="url(#f)"') + f'<g filter="url(#b)">{sheen}</g>')

# 3 The finger touches the hibiscus's own pollen, on the tube in the middle
im = src = rd("sci.animals.insects.L4/term.7"); h, s, v = hsv(im)
hand = mask(im, half([(0, 560), (90, 380), (200, 400), (340, 290), (440, 285), (450, 370), (420, 440), (270, 600), (260, 782), (0, 782)]), 0) > .5
red = ((h < 9) | (h > 172)) & (s > 150) & (v > 120) & ~hand; pale = (gray(im) > 205) & (s < 60)
petal = [(630, 250), (640, 200), (668, 168), (705, 156), (745, 168), (790, 172), (836, 196), (872, 212), (892, 232), (892, 262), (876, 292), (820, 306), (770, 330), (725, 370), (660, 440), (622, 530), (560, 515), (590, 400)]
strip = mask(im, half([(570, 505), (600, 440), (690, 270), (698, 200), (720, 120), (770, 84), (744, 92), (776, 30), (820, 8), (890, 24), (910, 80), (890, 108), (868, 120), (866, 180), (800, 262), (740, 270), (640, 470), (612, 520)]), 1.2)
inp = mask(im, half(petal), .8)
a = smooth(im, np.minimum(strip, 1), pale, 12); r = smooth(im, strip, red, 7); im = mix(mix(im, a, strip * (1 - inp)), r, strip * inp)
im = smooth(im, mask(im, half([(735, 70), (775, 70), (775, 112), (735, 112)]), 1), pale, 12)
lump = mask(im, half([(352, 292), (372, 262), (400, 240), (480, 236), (515, 250), (520, 330), (500, 390), (470, 440), (405, 448), (412, 425), (432, 392), (440, 350), (436, 315), (415, 296), (390, 290)]), 1)
im = mix(im, smooth(im, lump, red, 7), lump)
def stamen(t, side, n):  # from a point on the tube, out to a yellow anther
    x = 297 + (236 - 297) * t - 14 * math.sin(math.pi * t) * .4; y = 252 + (118 - 252) * t; u = side * n
    return P(f'M{x:.1f},{y:.1f} q{u * .5:.1f},{-2} {u:.1f},{-5 - n * .2:.1f}', 'none', .9, '#c8442f') + f'<circle cx="{x + u:.1f}" cy="{y - 6 - n * .2:.1f}" r="3" fill="#f3c21f" stroke="#a8720f" stroke-width=".7"/>'
tube = P('M290,257 C282,216 260,170 233,116 L239,113 C268,160 291,206 304,257 Q297,261 290,257Z', '#d32a2c', 1.2, '#6d1216') + P('M295,246 C286,208 264,164 240,122', 'none', 1.4, '#f07a6c')
st = J(stamen(t, sd, n) for t, sd, n in [(.42 + .045 * k, 1 if k % 2 else -1, (13, 18, 15, 20)[k % 4]) for k in range(13)] + [(.5 + .07 * k, 1, 11) for k in range(6)] + [(.5 + .07 * k, -1, 10) for k in range(6)] + [(.4 + .05 * k, -1, (52, 47, 43, 38, 33, 29)[k]) for k in range(6)])
tips = J(P(f'M236,116 L{x},{y}', 'none', 1.6, '#b3202a') + f'<circle cx="{x}" cy="{y}" r="4.4" fill="#a8141f" stroke="#5d0d14" stroke-width=".9"/>' for x, y in ((208, 98), (216, 86), (230, 80), (243, 86), (252, 98)))
finger = d5([(0, 560), (100, 440), (200, 410), (300, 320), (345, 296), (395, 290), (425, 302), (440, 335), (438, 370), (420, 405), (360, 460), (200, 640), (0, 780)])
dust = J(f'<circle cx="{x}" cy="{y}" r="{z}" fill="#f6cc2a" stroke="#b9860f" stroke-width=".4"/>' for x, y, z in [(random.gauss(214, 3.2), random.gauss(166, 9), random.uniform(1, 2.1)) for k in range(34)])
edge = P('M351,78 C358,80 364,83 372,84 C390,86 404,92 418,98 C430,102 444,106 446,118', 'none', 1.5, '#7d1a1c')
page("hib", im, paint(edge, st, tube, tips) + f'<clipPath id="g"><path d="{finger}"/></clipPath>' + img("hib_src", src, s='clip-path="url(#g)"') + paint(dust)); cv2.imwrite(O + "hib_src.png", src)

# 4 The fish of the living tree swims in the water; nobody hangs on a line
im = rd("sci.classification.sorting-living-things.L4/roots.0"); h, s, v = hsv(im)
m = mask(im, half([(72, 200), (110, 150), (140, 120), (140, 30), (168, 30), (170, 120), (190, 170), (204, 240), (186, 262), (184, 322), (100, 322), (104, 260), (76, 240)]), 1.2)
bough = mask(im, half([(72, 36), (100, 50), (170, 112), (240, 150), (240, 180), (190, 150), (130, 108), (72, 50)]), 1)
green = (h > 24) & (h < 75) & (s > 50) & (gray(im) > 60)
im = mix(im, smooth(im, m, green, 9) + tex(im, 5, 2), m * (1 - bough))
im = smooth(im, mask(im, half([(155, 360), (184, 360), (184, 412), (155, 412)]), 1), gray(im) > 222, 8)
for p in ([(742, 326), (758, 326), (760, 392), (742, 392)],): im = telea(im, mask(im, half(p), .8), 4)
fish = P('M-34,0 C-22,-14 10,-16 32,-3 C36,0 36,3 32,5 C12,15 -18,13 -34,0Z', '#9fb0b8', 1.1, '#39474e') + P('M-32,0 L-50,-12 C-46,-3 -46,4 -49,12Z', '#c08a72', 1, '#39474e') + P('M-8,-12 C-4,-22 8,-20 12,-12Z', '#c08a72', 1, '#39474e') + P('M2,10 L-6,18 L-10,10Z M16,8 L12,15 L8,10Z', '#c08a72', .8, '#39474e') + P('M20,-8 Q15,1 20,9', 'none', .9, '#39474e') + J(P(f'M{x},{y} q3,2.5 0,5', 'none', .6, '#6f828b') for x in range(-24, 16, 6) for y in (-7, -1, 4)) + '<circle cx="26" cy="-3" r="2" fill="#12181b" stroke="#e8ecee" stroke-width=".7"/>'
wave = J(P(d, 'none', 1.3, '#f2f8f8', 'opacity=".8"') for d in ('M204,364 q12,-4 24,0 t24,0', 'M206,389 q10,-3 20,0 t20,0'))
leaves = ''
for k in range(150):  # leaves brushed in where the fish was
    x, y = random.uniform(36, 102), random.uniform(18, 158)
    if abs(y - (18 + (x - 36) * .68)) < 12 or im[int(y), int(x)].mean() > 200 or (y > 142 and x < 60): continue
    leaves += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{random.uniform(4, 8):.1f}" ry="{random.uniform(3, 5):.1f}" transform="rotate({random.uniform(-60, 60):.0f} {x:.0f} {y:.0f})" fill="{random.choice(("#5d7448", "#7f9655", "#a3ad62", "#4f6b4c", "#8ea26a", "#b9b970"))}" opacity="{random.uniform(.25, .6):.2f}"/>'
page("tree", im, paint(leaves, f'<g transform="translate(232 377) scale(.68)" opacity=".94">{fish}</g>', wave))

open(O + "shot.js", "w").write("""const { chromium } = require('playwright');const fs=require('fs');(async()=>{const d=process.argv[2],b=await chromium.launch();for(const f of fs.readdirSync(d).filter(x=>x.endsWith('.html'))){const p=await b.newPage({viewport:{width:900,height:800},deviceScaleFactor:2});await p.goto('file://'+d+f);await p.waitForTimeout(200);await (await p.$('svg')).screenshot({path:d+f.replace('.html','_done.png')});await p.close()}await b.close()})()""")
subprocess.run(["node", O + "shot.js", O], check=True)
