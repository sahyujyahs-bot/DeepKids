# the cucumber page of healthy food L1, moved from a room to the train: python3 rw_story_repaint_rd1.py <out folder>, then add_drawing.py with its credit
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rw_story_repaint_rc3.py")).read().split("\n# 1 Ponni")[0])
U = "sci.food.healthy-food.L1/"; Z = 694 / 1560
at = lambda pts: [(x * Z, y * Z) for x, y in pts]  # the points were read off a sheet 1560 wide
im = rd(U + "story.3"); train = rd(U + "story.0"); h, w = im.shape[:2]
girl = at([(0, 1125), (0, 745), (60, 590), (70, 470), (180, 280), (190, 180), (260, 40), (330, 0), (590, 0), (690, 110), (700, 200), (650, 260), (610, 400), (500, 440), (560, 560), (700, 500), (800, 505), (890, 570), (880, 660), (820, 690), (740, 740), (690, 740), (590, 805), (490, 720), (430, 830), (525, 1125)])
boy = at([(645, 865), (700, 842), (830, 885), (825, 835), (870, 850), (915, 930), (1020, 1040), (1150, 970), (1040, 890), (1025, 750), (1095, 640), (1110, 560), (1200, 525), (1400, 570), (1495, 690), (1470, 830), (1350, 960), (1410, 1125), (895, 1125), (840, 980), (690, 930)])
things = [at(p) for p in ([(505, 920), (545, 878), (610, 890), (655, 960), (733, 988), (715, 1014), (560, 1015), (515, 980)], [(715, 750), (738, 750), (738, 802), (715, 802)], [(760, 752), (797, 752), (797, 830), (760, 830)], [(808, 698), (836, 698), (836, 758), (808, 758)])]
sure = np.maximum.reduce([mask(im, p, 0) for p in (girl, boy, *things)]); near = cv2.dilate(sure, np.ones((15, 15), np.uint8))
gc = np.where(near < .5, cv2.GC_BGD, np.where(sure > .5, cv2.GC_PR_FGD, cv2.GC_PR_BGD)).astype(np.uint8)
gc[cv2.erode(sure, np.ones((21, 21), np.uint8)) > .5] = cv2.GC_FGD
cv2.grabCut(im.astype(np.uint8), gc, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
fg = np.isin(gc, (1, 3)).astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(fg); fg = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 25]).astype(np.uint8)
keep = np.maximum.reduce([mask(im, p, 0) for p in (at([(430, 220), (640, 220), (640, 400), (460, 400)]), at([(1080, 690), (1160, 690), (1160, 790), (1080, 790)]), at([(660, 540), (850, 540), (850, 735), (660, 735)]), *things)])
H_, S_, V_ = hsv(im); fg[(gray(im) > 178) & (S_ < 75) & (keep < .5) & (np.arange(h)[:, None] < 440) & (np.arange(w) < 470)] = 0   # the old wall between hair and arms
fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(np.float32)
cut("figs", im, cv2.GaussianBlur(fg, (0, 0), .6))
hair = np.clip((130 - gray(im)) / 60, 0, 1) * (cv2.dilate(fg, np.ones((31, 31), np.uint8)) > 0) * (np.arange(h)[:, None] < 340); hair[:, 455:490] *= (np.arange(h)[:, None] > 235)[:, 0][:, None]
cut("wisps", im, hair.astype(np.float32))
cv2.imwrite(O + "view.png", train[20:141, 69:244])   # what is outside, from the first page
edge = mask(im, [(x, 502 + 3 * math.sin(x * .31) + 2 * math.sin(x * .83)) for x in range(0, 680, 4)] + [(679 + 2 * math.sin(y * .4), y) for y in range(502, -1, -4)] + [(0, 0)], .8)
cut("rim", im, 1 - edge)
G, D, S = '#9a9280', '#5d574b', '#4f7488'
wall = f'<rect width="{w}" height="{h}" fill="#b9ae96"/>' + J(P(f'M{x},0 L{x},300', 'none', 1.4, '#857b67') for x in (30, 92)) + J(f'<circle cx="{x}" cy="{y}" r="2" fill="#6d6454"/>' for x in (37, 99) for y in (40, 120, 200))
shade = J(f'<path d="M{random.uniform(0, 690):.0f},{random.uniform(0, 260):.0f} l{random.uniform(-4, 4):.0f},{random.uniform(20, 60):.0f}" stroke="#8c816b" stroke-width="{random.uniform(1, 5):.1f}" opacity=".25"/>' for _ in range(70))
win = P('M318,-10 L672,-10 L672,236 L318,236Z', G, 2, D) + '<image href="view.png" x="336" y="-16" width="320" height="236" preserveAspectRatio="none"/>' + P('M336,-10 L336,220 L656,220 L656,-10', 'none', 2.6, K) + P('M310,222 L680,222 L680,242 L310,242Z', '#aaa390', 2, K)
bars = J(P(f'M336,{y} L656,{y}', 'none', 6, '#3c3a36') + P(f'M336,{y - 1} L656,{y - 1}', 'none', 2, '#9b998f') for y in (28, 74, 120, 166))
seat = P('M-10,292 C160,282 520,282 700,292 L700,425 L-10,425Z', S, 2.2, K) + J(P(f'M{x},290 L{x},424', 'none', 1.6, '#2e4a59') for x in (118, 352, 586)) + P('M-10,304 C160,294 520,294 700,304', 'none', 3, '#8fb0bf', 'opacity=".7"') + P('M-10,420 C200,412 500,412 700,420 L700,530 L-10,530Z', '#5d8699', 2.2, K) + P('M-10,431 C200,423 500,423 700,431', 'none', 3, '#a4c3cf', 'opacity=".7"')
seat += J(f'<path d="M{random.uniform(0, 690):.0f},{random.uniform(300, 490):.0f} q{random.uniform(10, 40):.0f},{random.uniform(-4, 4):.0f} {random.uniform(40, 90):.0f},0" stroke="{random.choice(["#2f5163", "#8fb0bf"])}" stroke-width="{random.uniform(2, 8):.1f}" opacity=".2" fill="none"/>' for _ in range(60))
over = paint(wall, shade, win, bars, seat) + '<ellipse cx="275" cy="452" rx="58" ry="7" fill="#20323c" opacity=".45" filter="url(#b)"/>' + img("wisps", im) + img("figs", im) + img("rim", im)
page("cucumber", im, over)
subprocess.run(['node', '-e', f'''const{{chromium}}=require('/opt/node-tools/node_modules/playwright');(async()=>{{const b=await chromium.launch(),p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{O}cucumber.html');await p.waitForTimeout(300);await p.screenshot({{path:'{O}cucumber.png'}});await b.close()}})()'''])
