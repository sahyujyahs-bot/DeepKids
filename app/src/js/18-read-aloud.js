/* Reading aloud */
function splitSent(t) {
  const out = [];
  let cur = "",
    q = null;
  for (let i = 0; i < t.length; i++) {
    const c = t[i],
      p = t[i - 1] || " ",
      n = t[i + 1] || " ";
    let closed = false;
    if (!q && (c === "“" || (c === "'" && /[\s:(—-]/.test(p)))) {
      q = c === "“" ? "”" : "'";
    } else if (q && (c === q || (q === "'" && c === "’")) && (q === "”" || /[\s.,!?;:)—-]/.test(n))) {
      q = null;
      closed = true;
    }
    cur += c;
    const end =
      (!q && !closed && /[.!?]/.test(c)) || (closed && /[.!?]/.test(p)) || (!q && c === ")" && /[.!?]/.test(p));
    if (end && /\s/.test(n) && /[A-Z('‘“0-9]/.test(t[i + 2] || "")) {
      out.push(cur.trim());
      cur = "";
    }
  }
  if (cur.trim()) out.push(cur.trim());
  return out;
}
function fmtPts(text, plain) {
  if (!text) return "";
  let t = String(text)
    .replace(/\bDays (\d+)\s*(–|-|to|and)\s*(\d+)/g, "Parts $1$2$3")
    .replace(/\bDay (\d+)\b/g, "Part $1")
    .replace(
      /\bDo (Experiment|Activity) [ea]\d+(?:,? [^.]*?)?\.\s*/g,
      (m, k) => `Use the ${k.toLowerCase()} card below. `,
    )
    .replace(/\bDo Worksheet ws\d+(?: \((core|stretch|challenge)\))?\.?/g, "Open the worksheet below.")
    .replace(/\b(?:in |from )?Voice v\d+\b/g, "on the card below")
    .replace(/\bthe ['‘]why['’] of [ea]\d+\b/gi, "'Why it happens' on the card below")
    .replace(/\b(Experiment|Activity) [ea]\d+\b/g, (m, k) => "the " + k.toLowerCase());
  const S = splitSent(t),
    items = [];
  S.forEach((x) => {
    if (/^\(.*\)\.?$/.test(x) && items.length) {
      items[items.length - 1].ans =
        (items[items.length - 1].ans ? items[items.length - 1].ans + " " : "") + x.replace(/^\(|\)\.?$/g, "");
      return;
    }
    const m = x.match(/^(.*?['’”?])\s*\(([^()]+)\)\.?$/);
    if (m && /^(Ask|['‘“])/.test(x)) {
      items.push({ t: m[1], ans: m[2] });
      return;
    }
    items.push({ t: x });
  });
  const ic = (x) =>
    plain
      ? "p-pl"
      : /^Ask:|\bask:\s*['‘“]|^['‘“]|[?]['’”]?$/i.test(x)
        ? "p-ask"
        : /^(Say|Tell|Explain)\b/.test(x)
          ? "p-say"
          : /^(Read|Open|Turn to|Look at)\b/.test(x)
            ? "p-read"
            : /^(If|Note|Be honest|Safety)/.test(x)
              ? "p-note"
              : "p-do";
  return `<ul class="pts">${items.map((x) => `<li class="${ic(x.t)}"><span>${esc(x.t)}</span>${x.ans ? `<span class="ans"><b>Listen for:</b> ${esc(x.ans)}</span>` : ""}</li>`).join("")}</ul>`;
}
let voxQ = [],
  voxDone = [],
  voxOn = false,
  voxPaused = false,
  voxCur = "";
const voxRate = () => S.voiceRate || 0.8,
  voxPitch = () => S.voicePitch || 1.05;
// the pitch or speed the family set with a slider
function voxTune(what, value) {
  S[what === "pitch" ? "voicePitch" : "voiceRate"] = value;
  save();
}
// the sentences of a text, one by one: the phone's voice does better with short pieces
const voxSentences = (text) =>
  (
    String(text)
      .replace(/\s+/g, " ")
      .replace(/(^| )- /g, "$1")
      .replace(/ ?([·•]) ?/g, ". ")
      .match(/[^.!?।:;]+[.!?।:;]*/g) || []
  )
    .map((x) => x.trim())
    .filter((x) => x.length > 1);
// the name IAm is said as two clear words, "Eye Am", not run together as "yam"; "I am IAm" gets a beat between them
const voxSay = (t) =>
  String(t)
    .replace(/\bI am IAm\b/g, "I am, Eye Am")
    .replace(/\bIAm\b/g, "Eye Am");
// one piece to say: the voice is the one chosen in the phone's own settings; the speed and pitch are the family's
function voxUtter(t) {
  const u = new SpeechSynthesisUtterance(voxSay(t));
  u.lang = "en-IN";
  u.rate = voxRate();
  u.pitch = voxPitch();
  return u;
}
/* The word being said is marked on the screen. The page itself is not changed (a mark inside it would be lost at the next redraw):
   the browser paints the word's place, ::highlight(reading) in styles.css. An old browser without this only reads. */
const VOXWORD = /[\p{L}\p{M}\p{N}]+(?:['’][\p{L}\p{M}]+)*/gu,
  VOXSKIP =
<<<<<<< origin/claude/peaceful-newton-t24buk
    "details:not([open]),.spent,.secbar,.kind,button,.ptrack,svg,.tasks-inline,summary,.xs.muted,#voxbar,.readbtn",
=======
    ".fxlook:not([open]),.spent,.secbar,.kind,button,.ptrack,svg,.tasks-inline,summary,.xs.muted,#voxbar,.readbtn",
>>>>>>> HEAD
  VOXBLOCK = "h1,h2,h3,h4,p,li,div,section,figure,figcaption,td,th,span";
let voxTick = null,
  voxPace = 0; // milliseconds a letter at normal speed, learnt from the sentences already said
// every word on screen in these parts of the page, in order, with its place
function voxLive(roots) {
  const spots = [];
  let all = "",
    was = null;
  for (const root of roots) {
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) {
      const n = w.currentNode,
        block = n.parentElement.closest(VOXBLOCK);
      if (n.parentElement.closest(VOXSKIP + ",.fxeb,.fxkp,.fxloop,.fxnum,[hidden],style,script")) continue;
      if (block !== was) all += " ";
      was = block;
      spots.push({ n, at: all.length });
      all += n.data;
    }
  }
  let i = 0;
  return [...all.matchAll(VOXWORD)].map((m) => {
    const end = m.index + m[0].length,
      g = new Range();
    while (spots[i + 1]?.at <= m.index) i++;
    g.setStart(spots[i].n, m.index - spots[i].at);
    let j = i;
    while (spots[j + 1]?.at < end) j++;
    g.setEnd(spots[j].n, Math.min(end - spots[j].at, spots[j].n.length));
    return { k: m[0].toLowerCase(), g };
  });
}
// where each word of each sentence stands on the screen; a word that isn't there has no place, and the mark stays on the one before
function voxPlaces(pieces, roots) {
  const live = window.CSS?.highlights ? voxLive(roots) : [],
    is = (w, l) => l && (l.k === w.k || (w.eye && l.k === "iam"));
  let at = 0;
  return pieces.map((t) => {
    const words = [...voxSay(t).matchAll(VOXWORD)].map((m) => ({
        k: m[0].toLowerCase(),
        eye: m[0] === "Eye",
        i: m.index,
      })),
      want = Math.min(4, words.length);
    let best = 0,
      from = at;
    for (let s = at; s < live.length && best < want; s++) {
      let n = 0;
      while (n < want && is(words[n], live[s + n])) n++;
      // the start of the sentence, further on only when all of it is there
      if (n > best && (n === want || s < at + 40)) [best, from] = [n, s];
    }
    if (best || !words.length) at = from;
    for (const w of words) {
      const k = live.slice(at, at + 8).findIndex((l) => is(w, l));
      if (k < 0) continue;
      w.g = live[at + k].g;
      at += k + 1;
    }
    return { t, words };
  });
}
function voxMark(g) {
  if (!window.CSS?.highlights) return;
  if (!g) return void CSS.highlights.delete("reading");
  const was = [...(CSS.highlights.get("reading") || [])][0],
    seen = (r) => r.height > 0 && r.top > 90 && r.bottom < innerHeight - 90,
    r = g.getBoundingClientRect();
  CSS.highlights.set("reading", new Highlight(g));
  // the page follows the voice, unless the family has scrolled away to look at something else
  if (!r.height || seen(r) || (was && !seen(was.getBoundingClientRect()))) return;
  let box = g.startContainer.parentElement;
  while (box && !(box.scrollHeight > box.clientHeight + 4 && /auto|scroll/.test(getComputedStyle(box).overflowY)))
    box = box.parentElement;
  (box || document.scrollingElement).scrollBy({
    top: r.top - innerHeight * 0.3,
    behavior: motionOff() ? "auto" : "smooth",
  });
}
// says one sentence and moves the mark with it: by the phone's own word signals, or by the time a word takes if its voice gives none
function voxFollow(u, { words }) {
  const size = u.text.length,
    at = (c) => voxMark(words.filter((w) => w.g && w.i <= c).pop()?.g || words.find((w) => w.g)?.g);
  let signals = false,
    t0 = 0;
  clearInterval(voxTick);
  u.onstart = () => {
    t0 = Date.now();
    at(0);
    voxTick = setInterval(() => {
      if (signals || voxPaused) return clearInterval(voxTick);
      at(Math.min(size, ((Date.now() - t0) * voxRate()) / (voxPace || 65)));
    }, 80);
  };
  u.onboundary = (e) => {
    if (!voxOn || voxPaused || e.name === "sentence") return;
    signals = true;
    at(e.charIndex);
  };
  return () => {
    clearInterval(voxTick);
    if (t0 && size > 20) voxPace = ((Date.now() - t0) * voxRate()) / size;
  };
}
// roots: the parts of the page the text was taken from
function speak(text, ...roots) {
  if (!("speechSynthesis" in window)) {
    toast("Read-aloud isn't available on this phone's browser.");
    return;
  }
  speechSynthesis.cancel();
  voxQ = voxPlaces(voxSentences(text), roots);
  voxDone = [];
  voxOn = !!voxQ.length;
  voxPaused = false;
  voxNext();
  voxBar();
}
function voxNext() {
  if (!voxOn || voxPaused) return;
  const t = voxQ.shift();
  if (!t) {
    voxOn = false;
    voxMark();
    voxBar();
    return;
  }
  voxCur = t;
  voxDone.push(t);
  const u = voxUtter(t.t),
    said = voxFollow(u, t);
  u.onend = () => {
    if (voxCur !== t) return;
    said();
    setTimeout(voxNext, S.voiceGap ?? 450);
  };
  u.onerror = () => {
    if (voxCur === t && !voxPaused) setTimeout(voxNext, 50);
  };
  speechSynthesis.speak(u);
  voxBar();
}
function voxCtl(c) {
  if (c === "stop") {
    voxOn = false;
    voxQ = [];
    voxPaused = false;
    voxCur = "";
    clearInterval(voxTick);
    voxMark();
    speechSynthesis.cancel();
    voxBar();
    return;
  }
  if (c === "pause") {
    if (!voxPaused) {
      voxPaused = true;
      if (voxDone.length) voxQ.unshift(voxDone.pop());
      voxCur = "";
      speechSynthesis.cancel();
    } else {
      voxPaused = false;
      voxNext();
    }
    voxBar();
    return;
  }
  if (c === "back") {
    const cur = voxDone.pop(),
      prev = voxDone.pop();
    if (cur) voxQ.unshift(cur);
    if (prev) voxQ.unshift(prev);
    voxCur = "";
    speechSynthesis.cancel();
    voxPaused = false;
    voxNext();
    return;
  }
  if (c === "skip") {
    voxCur = "";
    speechSynthesis.cancel();
    voxPaused = false;
    voxNext();
    return;
  }
  if (c === "slower" || c === "faster") {
    S.voiceRate = Math.round(Math.min(1.3, Math.max(0.5, voxRate() + (c === "faster" ? 0.1 : -0.1))) * 10) / 10;
    save();
    if (voxOn && !voxPaused) {
      if (voxDone.length) voxQ.unshift(voxDone.pop());
      voxCur = "";
      speechSynthesis.cancel();
      voxNext();
    }
    voxBar();
  }
}
function voxBar() {
  let b = document.getElementById("voxbar");
  if (!voxOn && !voxPaused) {
    if (b) b.remove();
    return;
  }
  if (!b) {
    b = document.createElement("div");
    b.id = "voxbar";
  }
  const host = document.querySelector("#fxDlg[open]") || (sheet.open ? sheet : document.body);
  if (b.parentNode !== host) host.appendChild(b);
  b.innerHTML = `<span class="vt">${voxPaused ? "Paused" : "Reading"} · ${voxRate().toFixed(1)}×</span><button data-vox="back" aria-label="Repeat the last sentence">⏮</button><button data-vox="pause" aria-label="${voxPaused ? "Resume" : "Pause"}">${voxPaused ? "▶" : "⏸"}</button><button data-vox="skip" aria-label="Next sentence">⏭</button><button data-vox="slower" aria-label="Slower">🐢</button><button data-vox="faster" aria-label="Faster">🐇</button><button data-vox="stop" aria-label="Stop reading">✕</button>`;
}
function readable(el) {
  if (!el) return "";
  const c = el.cloneNode(true);
  c.querySelectorAll(VOXSKIP).forEach((x) => x.remove());
  // labels side by side, and a line under another, are words of their own; a table is read with a beat between its boxes
  c.querySelectorAll("div,span").forEach((x) => x.append(" "));
  c.querySelectorAll("p,li,table,ul,ol").forEach((x) => x.prepend(" "));
  c.querySelectorAll("td,th").forEach((x) => x.append(", "));
  c.querySelectorAll("h1,h2,h3,p,li,.ask,.src b,.src span,.eyebrow,.idea,.kv span,.kv b").forEach((x) =>
    x.append(" ¶ "),
  );
  return (c.textContent || "")
    .replace(/\s*¶\s*/g, ". ")
    .replace(/([.!?:;])\s*\.\s/g, "$1 ")
    .replace(/\.\s*\./g, ".")
    .replace(/\p{Extended_Pictographic}|\uFE0F/gu, "")
    .replace(/\s+/g, " ")
    .trim();
}
// what is read: the lesson player's step, else the window that is open, else the page on screen (a page is drawn in #main)
function readNow() {
  const st = document.querySelector("#sheetBody .stage, #main .stage");
  if (st) return speak(readable(st), st);
  const title = document.getElementById("sheetTitle"),
    body = document.getElementById("sheetBody"),
    main = document.getElementById("main");
  if (sheet.open) return speak(title.textContent + ". " + readable(body), title, body);
  speak(readable(main), main);
}
function autoRead() {
  if (S.autoRead && ui.sheet?.mode === "player")
    setTimeout(() => {
      const st = document.querySelector("#sheetBody .stage, #main .stage");
      if (st) speak(readable(st), st);
    }, 250);
}
