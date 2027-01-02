# edits to three pictures, kept in their own look: python3 rw_story_repaint_rc4.py <out folder>, then add_drawing.py with each credit
# It starts from the pictures as they were before the edit: the "before" folder is made on the first run.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rw_story_repaint_rc3.py")).read().split("\n# 1 Ponni")[0])  # the tools only

# 1 The walled-up nest with a narrow slit, and the male great hornbill passing a fruit in
im = rd("sci.seeds-and-life-cycles.seed-dispersal.L4/story.0")
yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]].astype(np.float32)
mud = np.where((xx < 246)[..., None], cv2.remap(im, xx - 33, yy + 6, cv2.INTER_LINEAR), cv2.remap(im, 524 - xx + 12, yy + 8, cv2.INTER_LINEAR))
im = mix(im, mud, mask(im, [(248, 146), (258, 160), (268, 185), (271, 205), (264, 217), (246, 220), (226, 218), (221, 205), (226, 180), (238, 158)], 3))
slit = P('M246,150 C250,164 251,196 247,222 C242,200 241,168 246,150Z', '#0f0907', 1.4, '#4a2c17')
BK, CR, YE = '#1b181f', '#f4ead0', '#f2b01e'
bird = (P('M366,278 C372,306 380,332 386,356 L412,350 C408,322 402,296 394,272Z', CR, 1) + P('M376,316 L405,309 L409,329 L381,337Z', BK, .8)
  + P('M330,188 C356,178 390,202 398,244 C402,272 396,292 380,298 C352,292 326,264 321,232 C318,210 320,196 330,188Z', BK, 1) + P('M334,262 C344,280 362,294 380,298 C384,288 374,276 356,268Z', CR, .8)
  + P('M350,194 C386,202 408,248 404,312 C386,304 356,274 344,234 C340,214 342,202 350,194Z', '#26222c', 1, '#0c0a10') + P('M350,238 C364,234 386,238 402,250 L404,264 C388,252 368,248 354,252Z', CR, .7)
  + P('M378,294 C388,302 396,308 404,312 L404,296 C396,294 388,288 382,282Z', CR, .7) + P('M360,206 C378,220 390,234 396,246 M362,256 C376,266 388,280 398,298 M356,258 C368,272 380,284 392,300', 'none', .8, '#5b5563')
  + P('M316,146 C338,136 358,160 360,198 C352,212 338,216 328,212 C318,196 312,180 311,166Z', CR, 1) + P('M322,176 C328,190 334,200 342,208 M334,166 C342,180 348,192 350,204', 'none', .9, '#d2b56a')
  + P('M302,150 C312,140 328,144 331,158 C330,172 314,178 302,174Z', BK, 1)
  + P('M308,172 C290,183 272,190 256,191 C272,182 288,172 306,163Z', '#e0951a', 1, '#6b3a0c') + P('M310,147 C286,147 264,163 250,186 C270,178 292,171 310,167Z', YE, 1, '#6b3a0c')
  + P('M326,142 C322,124 290,122 272,142 C288,138 304,142 314,149Z', '#f7c63c', 1, '#6b3a0c') + P('M282,138 C294,130 308,130 318,138', 'none', 1.4, '#fbe08a') + P('M264,172 C280,160 294,155 306,154', 'none', 1.5, '#fbdc80')
  + f'<circle cx="317" cy="157" r="3.6" fill="#c42a1c" stroke="#fff" stroke-width=".9"/><circle cx="317" cy="157" r="1.5" fill="#150a08"/>'
  + P('M334,250 L318,252 M336,258 L320,264', 'none', 5, '#3e3a40') + P('M320,252 l-12,-5 M320,252 l-13,2 M320,252 l-9,8 M322,264 l-12,-2 M322,264 l-11,6', 'none', 2.6, '#55505a'))
fruit = '<circle cx="250" cy="188" r="6" fill="#b5402c" stroke="#4a1710" stroke-width="1"/><circle cx="248" cy="186" r="1.6" fill="#f0a08c"/>'
page("sd0", im, paint(slit) + paint(bird, fruit))

# 2 The fox smells, the mouse feels with whiskers: the bat is gone
im = src = rd("sci.animals.vertebrate-groups.L4/expl.11")
ok = gray(im) > 222
im = smooth(im, mask(im, [(334, 106), (380, 92), (428, 86), (452, 112), (490, 112), (540, 84), (556, 70), (620, 70), (674, 76), (672, 98), (624, 156), (562, 200), (560, 224), (505, 232), (462, 212), (462, 262), (425, 262), (380, 232), (398, 200), (428, 174), (384, 166), (376, 142)], 2), ok, 14)
im = telea(im, mask(im, [(306, 240), (340, 216), (430, 172), (440, 184), (345, 236), (312, 248)], 1), 4)
cx, cy, R, k = 540, 128, 104, 3; fx, fy = 536, 396  # the mouse's face, drawn large in a round window
T = f'translate({cx} {cy}) scale({k}) translate({-fx} {-fy})'
wh = J(P(d, 'none', .5, '#2b1a12') for d in ('M530,406 C523,402 517,398 513,391', 'M530,407 C522,405 515,403 510,400', 'M530,409 C523,410 516,411 511,410', 'M531,411 C525,415 519,418 514,419', 'M534,407 C532,399 529,391 524,385', 'M535,411 C533,418 530,424 526,428'))
page("vg11", im, f'<path d="M{cx-54},{cy+89} L517,378 M{cx+62},{cy+84} L574,378" stroke="#5a4030" stroke-width="1.6" stroke-dasharray="6 5"/><clipPath id="w"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{R}" fill="#f6ead2"/><g clip-path="url(#w)"><g transform="{T}">{img("vg11_src", src)}{wh}</g></g><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#5a4030" stroke-width="3.5"/>'
  '<g font-family="Poppins, Arial, sans-serif" font-weight="600" font-size="23" fill="#33211a" stroke="#f8efdc" stroke-width="6" paint-order="stroke" stroke-linejoin="round"><text x="330" y="66" text-anchor="middle">whiskers feel</text><text x="330" y="94" text-anchor="middle">things close by</text></g><path d="M404,76 L472,112" stroke="#33211a" stroke-width="2"/>')
cv2.imwrite(O + "vg11_src.png", src)

# 3 The gill cover: the photo without its banner, and an arrow
im = rd("sci.animals.animal-bodies.L3/term.8")[:580]
ln = 'M300,112 L470,236'; hd = 'M500,258 L458,250 L480,220Z'
page("ab8", im, f'<path d="{ln}" stroke="#fff" stroke-width="17" stroke-linecap="round"/><path d="{hd}" fill="#fff" stroke="#fff" stroke-width="9" stroke-linejoin="round"/><path d="{ln}" stroke="#1f2440" stroke-width="8"/><path d="{hd}" fill="#1f2440"/><rect x="110" y="44" width="220" height="66" rx="12" fill="#fffdf5" stroke="#1f2440" stroke-width="4"/><text x="220" y="89" text-anchor="middle" font-family="Poppins, Arial, sans-serif" font-weight="600" font-size="34" fill="#1f2440">gill cover</text>')

open(O + "shot.js", "w").write("""const { chromium } = require('playwright');const fs=require('fs');(async()=>{const d=process.argv[2],b=await chromium.launch();for(const f of fs.readdirSync(d).filter(x=>x.endsWith('.html'))){const p=await b.newPage({viewport:{width:900,height:800},deviceScaleFactor:2});await p.goto('file://'+d+f);await p.waitForTimeout(200);await (await p.$('svg')).screenshot({path:d+f.replace('.html','_done.png')});await p.close()}await b.close()})()""")
subprocess.run(["node", O + "shot.js", O], check=True)
