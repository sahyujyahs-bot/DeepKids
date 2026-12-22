/* Draws the Instagram posts in posts.js: slides at 1080 x 1350 and reels at 1080 x 1920 (no sound: add music in Instagram).
     node app/content/social/build.js <out folder> [post id ...]     add --stills to draw a few frames of a reel, not the film */
const fs = require("fs"),
  path = require("path"),
  { spawn } = require("child_process"),
  { chromium } = require("playwright"),
  { simPage } = require("./sim_page.js");
const APP = path.join(__dirname, "../.."),
  args = process.argv.slice(2),
  stills = args.includes("--stills"),
  [OUT, ...only] = args.filter((a) => a !== "--stills");
const posts = require("./posts.js").filter((p) => !only.length || only.includes(p.id));

const font = (family, weight, file) =>
  `@font-face{font-family:${family};font-weight:${weight};src:url(data:font/woff2;base64,${fs.readFileSync(path.join(__dirname, "../video/v3-nobody-knows/fonts", file)).toString("base64")})}`;
const FONTS =
  font("Rozha One", 400, "rozha-one-latin-400-normal.woff2") +
  font("Mukta", 400, "mukta-latin-400-normal.woff2") +
  font("Mukta", 600, "mukta-latin-600-normal.woff2") +
  font("Mukta", 700, "mukta-latin-700-normal.woff2");
// Tara, the notebook star (fxStar in app/src/js/11-units.js)
const TARA = `<svg class="tara" viewBox="0 0 100 100"><path fill="#e8a317" stroke="#1f2440" stroke-width="4" stroke-linejoin="round" d="M50 9 61 34 89 37 68 56 74 84 50 69 26 84 32 56 11 37 39 34Z"/><path fill="none" stroke="#1f2440" stroke-width="4" stroke-linecap="round" d="M41 46v5M59 46v5M43 58q7 6 14 0"/><path fill="#d7372b" d="M50 36l3 4-3 4-3-4Z"/></svg>`;
const ARROW = `<svg class="arrow" viewBox="0 0 60 30"><path fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" d="M3 15h52M42 3l13 12-13 12"/></svg>`;
const CSS = `${FONTS}
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;overflow:hidden;font:400 47px/1.42 Mukta;color:#1f2440;background:#fcfcf8}
.s{position:relative;width:1080px;height:1350px;display:flex;flex-direction:column;background:#fcfcf8}
.s.plain{background:linear-gradient(90deg,transparent 88px,#d7372b 88px,#d7372b 92px,transparent 92px),repeating-linear-gradient(#fcfcf8 0 73px,#dce0ea 73px 75px)}
.s.red{background:#d7372b;color:#fff}
.s.night{background:#1e1436;color:#fff}
h1{font:400 98px/1.08 "Rozha One";text-wrap:balance}
.pic h1{font-size:78px}
.pic h1.long{font-size:66px}
p{text-wrap:pretty}
.text{flex:1;display:flex;flex-direction:column;justify-content:center;gap:44px;padding:90px 80px 30px 140px}
.red .text,.night .text{padding-left:80px}
.red p{font-size:52px}
/* the notebook lines stop where the words are */
.plain h1,.plain p{background:#fcfcf8;box-shadow:100px 0 #fcfcf8,0 44px #fcfcf8,100px 44px #fcfcf8}
.pic .text{flex:none;gap:18px;padding:44px 72px 10px}
.pic p{font-size:42px;line-height:1.36}
.photo{flex:1;min-height:0;background-size:cover;background-position:center}
.foot{display:flex;align-items:center;justify-content:space-between;height:104px;flex:none;padding:0 72px 14px;font:400 38px/1 "Rozha One"}
.plain .foot{padding-left:140px;background:linear-gradient(90deg,transparent 88px,#d7372b 88px,#d7372b 92px,#fcfcf8 92px)}
.foot small{font:400 26px/1 Mukta;opacity:.75}
.arrow{width:62px}
.tara{width:210px;height:210px;margin-left:-14px}
.sky{position:absolute;inset:0}.sky~*{position:relative}
.box{position:relative;height:700px;margin:40px 40px 0;background:#fff;border-radius:20px;flex:none}
.balls{flex:1;min-height:0;display:block;width:1080px}
.facts{display:grid;grid-template-columns:auto 1fr;gap:12px 40px;align-items:center;padding:70px 72px 0;flex:1;align-content:center}
.facts b{font:400 118px/1 "Rozha One";text-align:right;color:#d7372b}
.facts span{font-size:46px;line-height:1.2}
.taps{display:flex;gap:44px;flex:1;align-items:center;justify-content:center;background:#1e1436;color:#fff}
.tap{width:400px;height:400px;border-radius:50%;display:grid;place-content:center;text-align:center;font:400 130px/1 "Rozha One";border:8px solid #fff}
.tap span{font:600 38px/1.2 Mukta}
.tap.go{background:#e8a317;border-color:#e8a317;color:#1f2440}`;

const units = {};
function picture(ref, at) {
  const [id, key] = ref.split(":"),
    u = (units[id] ||= JSON.parse(fs.readFileSync(path.join(APP, "units", id + ".json"), "utf8"))),
    im = u.img[key],
    file = path.join(APP, "content", im.src),
    type = path.extname(file).slice(1).replace("jpg", "jpeg"),
    [x0, y0, x1, y1] = at || [0.055, 0.055, 0.945, 0.9], // our paintings have a ragged paper edge: keep the inside
    src = `data:image/${type};base64,${fs.readFileSync(file).toString("base64")}`,
    credit = /AI-made|OpenArt/.test(im.credit) ? "AI-made picture" : `Picture: ${im.credit}`;
  return { src, box: [x0, y0, x1, y1], ar: im.ar, credit };
}
// a few still stars, the same every time
const sky = `<svg class="sky" viewBox="0 0 1080 1350">${[...Array(46)].map((_, i) => `<circle cx="${(i * 397) % 1080}" cy="${i % 3 ? (i * 613) % 270 : 1130 + ((i * 97) % 90)}" r="${1.5 + (i % 3)}" fill="#fff" opacity="${0.25 + (i % 4) * 0.13}"/>`).join("")}</svg>`;

// The Munker illusion: nine balls of one colour behind stripes. A ball with red stripes in front of it looks pink, with
// green stripes green, with blue stripes lilac. Without the stripes in front, all nine look (and are) the same.
function balls(stripes) {
  const inks = ["#e8202f", "#12b84a", "#2438e6"],
    H = 980,
    W = 6,
    lines = (k) =>
      [...Array(Math.ceil(H / W / 3))]
        .map((_, i) => `<path fill="${inks[k]}" d="M0 ${(i * 3 + k) * W}h1080v${W}H0z"/>`)
        .join(""),
    at = [0, 1, 2, 2, 0, 1, 1, 2, 0].map((k, i) => ({ k, x: 200 + (i % 3) * 340, y: 170 + Math.floor(i / 3) * 312 })),
    round = ({ x, y }) => `<circle cx="${x}" cy="${y}" r="132"`;
  return `<svg class="balls" viewBox="0 0 1080 ${H}" preserveAspectRatio="xMidYMin slice" shape-rendering="crispEdges"><defs>${inks
    .map(
      (_, k) =>
        `<clipPath id="c${k}">${at
          .filter((b) => b.k === k)
          .map((b) => round(b) + "/>")
          .join("")}</clipPath>`,
    )
    .join(
      "",
    )}</defs>${inks.map((_, k) => lines(k)).join("")}${at.map((b) => round(b) + ' fill="#f5cf9e"/>').join("")}${stripes ? inks.map((_, k) => `<g clip-path="url(#c${k})">${lines(k)}</g>`).join("") : ""}</svg>`;
}

function slideHtml(s) {
  const say = `<div class="text">${s.end ? TARA : ""}${s.t ? `<h1${s.t.length > 62 ? ' class="long"' : ""}>${s.t}</h1>` : ""}${s.p ? `<p>${s.p}</p>` : ""}</div>`,
    pic = s.pic && picture(s.pic, s.at),
    foot = `<div class="foot"><span>DeepKids</span>${pic ? `<small>${s.credit || pic.credit}</small>` : ""}${s.end ? `<small style="font-size:34px">@deepkids.club</small>` : ARROW}</div>`;
  let top = "",
    kind = pic ? "pic" : "";
  if (pic) top = `<div class="photo" data-pic='${JSON.stringify(pic)}'></div>`;
  if (s.kind === "balls") {
    kind = "pic";
    top = balls(s.stripes);
  }
  if (s.kind === "count") {
    kind = "pic";
    top = `<div class="taps"><div class="tap">1<span>she waits</span></div><div class="tap go">2<span>she shuts</span></div></div>`;
  }
  if (s.kind === "facts")
    return `<div class="s"><div class="facts">${[
      [1, "story to read aloud"],
      [22, "ideas, each explained in full"],
      [6, "things to try, build and test"],
      [1, "game to print and play"],
      [2, "3D scenes to play with"],
      [13, "big and still-open questions"],
      [3, "worksheets, from core to challenge"],
    ]
      .map(([n, t]) => `<b>${n}</b><span>${t}</span>`)
      .join("")}</div>${foot}</div>`;
  const look = s.look || (kind ? "" : "plain");
  return `<div class="s ${look} ${kind}">${look === "night" && !pic ? sky : ""}${top}${say}${foot}</div>`;
}

async function drawSlides(b, post, dir) {
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const [i, s] of post.slides.entries()) {
    await p.setContent(`<!doctype html><meta charset="utf-8"><style>${CSS}</style>${slideHtml(s)}`);
    const over = await p.evaluate(async () => {
      for (const e of document.querySelectorAll("[data-pic]")) {
        // cut the wanted part of the picture out, then let it fill its place
        const d = JSON.parse(e.dataset.pic),
          im = new Image();
        im.src = d.src;
        await im.decode();
        const [x0, y0, x1, y1] = d.box,
          c = document.createElement("canvas"),
          W = (x1 - x0) * im.width,
          H = (y1 - y0) * im.height;
        c.width = W * 2;
        c.height = H * 2;
        const g = c.getContext("2d");
        g.imageSmoothingQuality = "high";
        g.drawImage(im, x0 * im.width, y0 * im.height, W, H, 0, 0, W * 2, H * 2);
        e.style.backgroundImage = `url(${c.toDataURL("image/jpeg", 0.95)})`;
        const i2 = new Image();
        i2.src = c.toDataURL("image/jpeg", 0.95);
        await i2.decode();
      }
      await document.fonts.ready;
      const f = document.querySelector(".foot").getBoundingClientRect(),
        ph = document.querySelector(".photo");
      return (
        f.bottom > 1351 ||
        (ph && ph.offsetHeight < 480) ||
        [...document.querySelectorAll(".text,.facts")].some((t) => t.scrollHeight > t.clientHeight + 14) // big letters reach a little outside their line
      );
    });
    if (over) console.log(`TOO FULL ${post.id} slide ${i + 1}`);
    await p.screenshot({ path: path.join(dir, `${i + 1}.jpg`), type: "jpeg", quality: 92 });
  }
  await p.close();
}

/* The reels: what is said, from which second, and what the scene's sliders do at second t. */
const between = (t, a, b, from, to) => {
  const k = Math.max(0, Math.min(1, (t - a) / (b - a)));
  return from + (to - from) * k * k * (3 - 2 * k);
};
const REELS = {
  "black-hole-swap": {
    secs: 25,
    lines: [
      [0, "What if the Sun turned into a black hole tonight?"],
      [4, "Would the Earth be sucked in? Guess first."],
      [8, "Let’s squeeze the Sun until no light can get out."],
      [13, "Now the Sun is a black hole, 6 km wide."],
      [16.5, "And the Earth goes round just as before. The pull is the same."],
      [
        22,
        "Children squeeze the Sun themselves in DeepKids.",
        "The real Sun is too light ever to become a black hole.",
      ],
    ],
    note: "Sizes are not to scale",
    set: (t) => ({ 0: between(t, 8, 12.8, 0, 100) }),
    press: { 16.5: "Show the pull on Earth" },
  },
  "sunflower-packing": {
    secs: 25,
    lines: [
      [0, "How does a sunflower fit in so many seeds?"],
      [4, "Turn a little, add a seed. Turn again, add a seed."],
      [8, "Turn 90 degrees each time, and most of the space is wasted."],
      [12, "Watch what happens as we change the turn."],
      [17, "At 137.5 degrees, there are no gaps."],
      [22, "Children turn the seeds themselves in DeepKids.", "Each new seed grows where there is most room."],
    ],
    figure: (t) => `${(t < 4 ? 137.5 : t < 12 ? 90 : between(t, 12, 17, 90, 137.5)).toFixed(1)}°`,
    set: (t) => ({
      0: t < 4 ? 137.5 : t < 12 ? 90 : between(t, 12, 17, 90, 137.5),
      1: t < 4 ? 420 : t < 9 ? between(t, 4, 9, 30, 420) : 420,
    }),
  },
};
const REEL_CSS = `${FONTS}*{box-sizing:border-box;margin:0}
body{width:540px;height:960px;overflow:hidden;background:#1e1436;color:#fff;font:400 20px/1.4 Mukta}
#say{position:absolute;left:32px;right:56px;top:120px;height:150px;display:flex;align-items:flex-end;font:400 40px/1.1 "Rozha One";text-wrap:balance}
#h{position:absolute;left:0;top:285px;width:540px;height:470px}.sim3d{position:relative;width:540px;height:470px}
.simcv{width:100%;height:100%;display:block;mask-image:linear-gradient(#000 90%,transparent)}.simctl,.simsay,.fxsim>.row{display:none}
#low{position:absolute;left:32px;right:90px;top:765px;font-size:20px}
#fig{font:400 40px/1.2 "Rozha One";color:#e8a317}
#mark{position:absolute;left:32px;top:78px;font:400 22px/1 "Rozha One"}`;

async function drawReel(b, post, dir) {
  const r = REELS[post.reel],
    FPS = 30,
    p = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
  p.on("pageerror", (e) => console.log(post.id, e.message));
  await p.setContent(
    simPage(
      `<div id="mark">DeepKids</div><div id="say"></div><div class="fxsim" id="h" data-sim="${post.reel}"></div><div id="low"><div id="fig"></div><div id="note"></div></div>`,
      REEL_CSS,
    ),
  );
  await p.evaluate(async () => {
    await document.fonts.load('40px "Rozha One"');
    await document.fonts.load("20px Mukta");
    simMount(h);
  });
  const film =
      !stills &&
      spawn(
        "ffmpeg",
        `-y -loglevel error -f image2pipe -c:v mjpeg -r ${FPS} -i - -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -movflags +faststart`
          .split(" ")
          .concat(path.join(dir, "reel.mp4")),
        { stdio: ["pipe", "inherit", "inherit"] },
      ),
    pressed = new Set(),
    marks = r.lines.map(([at], i) => Math.round(((r.lines[i + 1]?.[0] ?? r.secs) - 0.3) * FPS));
  for (let n = 0; n < r.secs * FPS; n++) {
    const t = n / FPS,
      line = r.lines.filter(([at]) => at <= t).pop(),
      press = Object.entries(r.press || {}).find(([at]) => +at <= t && !pressed.has(at));
    if (press) pressed.add(press[0]);
    await p.evaluate(
      ([ms, set, press, line, note, fig]) => {
        const sl = document.querySelectorAll(".simctl input[type=range]");
        for (const [i, v] of Object.entries(set))
          if (sl[i].value !== String(v)) {
            sl[i].value = v;
            sl[i].dispatchEvent(new Event("input"));
          }
        if (press) [...document.querySelectorAll(".simctl button")].find((x) => x.textContent === press).click();
        const put = (id, x) => {
          const e = document.getElementById(id);
          if (e.textContent !== x) e.textContent = x;
        };
        put("say", line[1]);
        put("note", line[2] || note || "");
        put("fig", fig || "");
        step(ms);
      },
      [1000 / FPS, r.set(t), press?.[1], line, r.note, r.figure?.(t)],
    );
    const shot = !film && marks.indexOf(n);
    if (film) {
      const jpg = await p.screenshot({ type: "jpeg", quality: 95 });
      if (!film.stdin.write(jpg)) await new Promise((ok) => film.stdin.once("drain", ok));
      if (n === 60) fs.writeFileSync(path.join(dir, "cover.jpg"), jpg);
    } else if (shot >= 0) await p.screenshot({ path: path.join(dir, `still${shot + 1}.jpg`), type: "jpeg" });
  }
  if (film) {
    film.stdin.end();
    await new Promise((ok) => film.on("close", ok));
  }
  await p.close();
}

(async () => {
  const b = await chromium.launch({
    args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"],
  });
  await Promise.all(
    posts.map(async (post) => {
      const dir = path.join(OUT, post.id);
      fs.mkdirSync(dir, { recursive: true });
      fs.writeFileSync(path.join(dir, "caption.txt"), post.caption + "\n");
      await (post.reel ? drawReel : drawSlides)(b, post, dir);
    }),
  );
  await b.close();
})();
