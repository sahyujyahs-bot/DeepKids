/* "Draw it out": a whiteboard that draws an idea one step at a time while the phone reads it aloud (the voice is the one
   in 18-read-aloud.js). A board is a list of steps { say, draw: [op…], clear? }. A step with clear starts a fresh board;
   without it the step adds to what is already there. An op is { t, c? } on a 400 x 260 board:
     words  { x, y, text, size, anchor }     handwritten, typed out letter by letter
     line   { x1, y1, x2, y2 }               drawn as a stroke
     arrow  { x1, y1, x2, y2 }               a line with a head
     circle { x, y, r }
   c is a colour name (ink, peri, tang, aqua, sun). The steps come from an explanation by plain code (wbRateSteps), no AI. */
let WB = null; // the board that is open: { steps, title, i, tok, timers, playing, over }
const WB_W = 400;
const WB_PER_LINE = 34;
// text broken into lines of about n letters, as centred words ops from the line at y
function wbLines(text, y, size, c, n = WB_PER_LINE) {
  const lines = [];
  let cur = "";
  String(text)
    .split(/\s+/)
    .forEach((w) => {
      if (cur && (cur + " " + w).length > n) {
        lines.push(cur);
        cur = w;
      } else cur = cur ? cur + " " + w : w;
    });
  if (cur) lines.push(cur);
  return lines.map((text, i) => ({ t: "words", x: WB_W / 2, y: y + i * size * 1.4, text, size, c, anchor: "middle" }));
}
// an explanation that works out a rate ("200 centimetres in 4 seconds" is 50 centimetres per second): the idea, the two
// measurements on a line, the sum, the answer, and the question the explanation ends on
function wbRateSteps(x) {
  const m = `${x.description || ""} ${(x.examples || []).join(" ")}`.match(
    /(\d+(?:\.\d+)?) ([a-z]+) in (\d+(?:\.\d+)?) ([a-z]+)/i,
  );
  if (!m || !x.definition || !/ per /.test(x.description || "") || !/\bdivid/i.test(x.description || "")) return [];
  const [, d, du, t, tu] = m,
    per = tu.replace(/s$/, ""),
    rate = +(d / t).toFixed(2),
    sentences = (x.description || "").match(/[^.?!]+[.?!]/g) || [],
    ask = sentences.length ? sentences[sentences.length - 1].trim() : "",
    steps = [
      {
        say: x.definition,
        clear: true,
        draw: [...wbLines(x.concept, 34, 17, "peri", 32), ...wbLines(x.definition, 112, 14, "ink")],
      },
      {
        say: `Take ${d} ${du}, covered in ${t} ${tu}.`,
        clear: true,
        draw: [
          { t: "words", x: 190, y: 82, text: `in ${t} ${tu}`, size: 16, c: "sun", anchor: "middle" },
          { t: "arrow", x1: 50, y1: 120, x2: 320, y2: 120, c: "peri" },
          { t: "line", x1: 50, y1: 110, x2: 50, y2: 130, c: "peri" },
          { t: "line", x1: 320, y1: 110, x2: 320, y2: 130, c: "peri" },
          { t: "words", x: 50, y: 152, text: "0", size: 15, c: "ink", anchor: "middle" },
          { t: "words", x: 320, y: 152, text: `${d} ${du}`, size: 15, c: "ink", anchor: "middle" },
        ],
      },
      {
        say: "Divide the distance by the time.",
        draw: [{ t: "words", x: 200, y: 196, text: `${d} ÷ ${t}`, size: 20, c: "ink", anchor: "middle" }],
      },
      {
        say: `That gives ${rate} ${du} in each ${per}.`,
        draw: [
          { t: "words", x: 200, y: 226, text: `= ${rate} ${du} per ${per}`, size: 18, c: "tang", anchor: "middle" },
          { t: "line", x1: 70, y1: 236, x2: 330, y2: 236, c: "tang" },
        ],
      },
    ];
  if (ask.endsWith("?"))
    steps.push({
      say: ask,
      clear: true,
      draw: [
        ...wbLines(ask, 60, 17, "tang"),
        { t: "words", x: 200, y: 200, text: "?", size: 70, c: "peri", anchor: "middle" },
      ],
    });
  return steps;
}
const wbHas = (x) => wbRateSteps(x).length > 0;
// how long an op takes to draw, in ms
const wbMs = (o) => (o.t === "words" ? Math.max(400, o.text.length * 50) : 700);
// the board as SVG for steps base..i; the ops of step i are drawn live (animate), the earlier ones are simply there.
// Returns the markup, the words that must be typed (id, text, start ms) and the total time of step i
function wbSvg(base, i, animate) {
  const typed = [];
  let html = "",
    t = 0,
    n = 0;
  for (let j = base; j <= i; j++)
    WB.steps[j].draw.forEach((o) => {
      const live = animate && j === i,
        ms = live ? wbMs(o) : 0,
        cls = `wbc-${o.c || "ink"}`;
      if (o.t === "words") {
        const id = `wbw${n++}`;
        if (live) typed.push({ id, text: o.text, at: t, ms });
        html += `<text id="${id}" class="${cls}" x="${o.x}" y="${o.y}" font-size="${o.size}" text-anchor="${o.anchor || "start"}">${live ? "" : esc(o.text)}</text>`;
      } else {
        const style = live ? ` style="--ms:${ms}ms;--d:${t}ms"` : "",
          k = `class="wbink ${live ? "wblive " : ""}${cls}" pathLength="1"${style}`;
        if (o.t === "circle") html += `<circle ${k} cx="${o.x}" cy="${o.y}" r="${o.r}"/>`;
        else {
          let dd = `M${o.x1} ${o.y1} L${o.x2} ${o.y2}`;
          if (o.t === "arrow") {
            const a = Math.atan2(o.y2 - o.y1, o.x2 - o.x1);
            dd += [0.5, -0.5]
              .map(
                (s) =>
                  ` M${(o.x2 - 12 * Math.cos(a + s)).toFixed(1)} ${(o.y2 - 12 * Math.sin(a + s)).toFixed(1)} L${o.x2} ${o.y2}`,
              )
              .join("");
          }
          html += `<path ${k} d="${dd}"/>`;
        }
      }
      t += ms;
    });
  return { html, typed, total: t };
}
// stop whatever the board is doing: the typing, the timers and the voice
function wbStop() {
  if (!WB) return;
  WB.tok++;
  WB.timers.forEach(clearTimeout);
  WB.timers = [];
  if ("speechSynthesis" in window) speechSynthesis.cancel();
  document.querySelector("#wbDlg .wbiam")?.classList.remove("iamtalk");
}
const wbWait = (ms) => new Promise((go) => WB.timers.push(setTimeout(go, ms)));
// say one step aloud with the phone's voice; resolves when it has been said. With no voice on this phone (or one that
// never reports the end) it resolves after about as long as reading it takes
function wbSpeak(text) {
  const guess = (text.length * 90) / voxRate() + 1200;
  if (!("speechSynthesis" in window)) return wbWait(guess);
  voxCtl("stop");
  return new Promise((go) => {
    const u = new SpeechSynthesisUtterance(text),
      v = _vv || (_vv = pickVoice());
    u.lang = v?.lang || "en-IN";
    if (v) u.voice = v;
    u.rate = voxRate();
    u.pitch = 1.05;
    u.onend = u.onerror = () => go();
    WB.timers.push(setTimeout(go, guess * 2));
    document.querySelector("#wbDlg .wbiam")?.classList.add("iamtalk");
    speechSynthesis.speak(u);
  });
}
// show step i: the board, what is being said, the buttons. animate draws it live; without, it is all there at once
function wbShow(i, animate) {
  const d = document.getElementById("wbDlg"),
    base = WB.steps
      .slice(0, i + 1)
      .map((s) => !!s.clear)
      .lastIndexOf(true),
    quiet = matchMedia("(prefers-reduced-motion: reduce)").matches,
    r = wbSvg(Math.max(0, base), i, animate && !quiet);
  WB.i = i;
  d.querySelector(".wbboard svg").innerHTML = r.html;
  r.typed.forEach((w) => {
    const el = d.querySelector("#" + w.id);
    // typed from its left end, so the words grow rightwards instead of shifting about
    el.textContent = w.text;
    el.setAttribute("x", el.getBBox().x);
    el.setAttribute("text-anchor", "start");
    el.textContent = "";
    for (let k = 1; k <= w.text.length; k++)
      WB.timers.push(setTimeout(() => (el.textContent = w.text.slice(0, k)), w.at + (w.ms * k) / w.text.length));
  });
  d.querySelector(".wbsay").textContent = WB.steps[i].say;
  d.querySelector(".wbbar").innerHTML =
    `<button class="fxb" data-wb="back" ${i ? "" : "disabled"}>◀ Back</button><button class="fxb on" data-wb="play">${WB.playing ? "⏸ Pause" : WB.over ? "↻ Again" : "▶ Play"}</button><button class="fxb" data-wb="next" ${i + 1 < WB.steps.length ? "" : "disabled"}>Next ▶</button><span class="fxsm">Step ${i + 1} of ${WB.steps.length}</span>`;
  return r.total;
}
// play from step i: draw it while it is said, wait a moment, go on to the next, until the last one
async function wbPlay(i) {
  wbStop();
  WB.playing = true;
  WB.over = false;
  const tok = WB.tok,
    total = wbShow(i, true);
  await Promise.all([wbSpeak(WB.steps[i].say), wbWait(total)]);
  if (tok !== WB.tok) return;
  await wbWait(600);
  if (tok !== WB.tok) return;
  if (i + 1 < WB.steps.length) return wbPlay(i + 1);
  WB.playing = false;
  WB.over = true;
  document.querySelector("#wbDlg .wbiam")?.classList.remove("iamtalk");
  wbShow(i, false);
}
function wbPause() {
  wbStop();
  WB.playing = false;
  wbShow(WB.i, false);
}
function wbClose() {
  wbStop();
  WB = null;
  document.getElementById("wbDlg")?.close();
}
function wbClick(e) {
  const b = e.target.closest("[data-wb]");
  if (!b || !WB) return;
  const a = b.dataset.wb;
  if (a === "close") return wbClose();
  if (a === "back") return wbPlay(WB.i - 1);
  if (a === "next") return wbPlay(WB.i + 1);
  if (a === "play") return WB.playing ? wbPause() : wbPlay(WB.over ? 0 : WB.i);
}
// the screen the board is drawn on, made on first use; it sits on top of the unit
function wbDialog() {
  let d = document.getElementById("wbDlg");
  if (d) return d;
  d = document.createElement("dialog");
  d.id = "wbDlg";
  d.className = "fxdlg wbdlg";
  document.body.appendChild(d);
  d.addEventListener("click", wbClick);
  d.addEventListener("cancel", (e) => {
    e.preventDefault();
    wbClose();
  });
  return d;
}
// open the board for an explanation of a unit and start drawing
function wbOpen(x) {
  const steps = wbRateSteps(x);
  if (!steps.length) return;
  WB = { steps, i: 0, tok: 0, timers: [], playing: false, over: false };
  const d = wbDialog();
  d.innerHTML = `<div class="wbpage"><div class="wbtop"><b>✏️ Draw it out</b><button class="fxround" data-wb="close" aria-label="Close">${icon("close")}</button></div>
    <div class="wbboard"><svg viewBox="0 0 ${WB_W} 260" role="img" aria-label="${esc(x.concept)}"></svg></div>
    <div class="wbtalk"><span class="wbiam">${iamFace("big")}</span><p class="wbsay" aria-live="polite"></p></div><div class="wbbar"></div></div>`;
  if (!d.open) d.showModal();
  wbPlay(0);
}
