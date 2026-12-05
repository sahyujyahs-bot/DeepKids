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
  voxCur = "",
  _vv = null;
const VOX_FEM =
    /female|woman|veena|heera|neerja|kajal|aditi|swara|lekha|priya|isha|kalpana|raveena|samantha|zira|susan|karen|moira|tessa|fiona|victoria|jenny|aria|google/i,
  VOX_MALE = /\bmale\b|rishi|ravi|prabhat|hemant|madhur|kumar|daniel|alex|fred|david|mark|guy|ryan|tom|aaron|arthur/i,
  VOX_INDIAN = /^(hi|bn|ta|te|mr|gu|kn|ml|pa|ur)\b/i;
const voxGender = (v) =>
  VOX_MALE.test(v.name) ? "male" : VOX_FEM.test(v.name) && !/google/i.test(v.name) ? "female" : "";
// the voices this phone has that read English or an Indian language: Indian English first
function voxVoices() {
  if (!("speechSynthesis" in window)) return [];
  const rank = (v) => (/en[-_]IN/i.test(v.lang) ? 0 : VOX_INDIAN.test(v.lang) ? 1 : 2);
  return speechSynthesis
    .getVoices()
    .filter((v) => /^en/i.test(v.lang) || VOX_INDIAN.test(v.lang))
    .sort((x, y) => rank(x) - rank(y) || x.name.localeCompare(y.name));
}
function pickVoice() {
  const V = voxVoices();
  if (!V.length) return null;
  const chosen = S.voiceName && V.find((v) => v.voiceURI === S.voiceName);
  if (chosen) return chosen;
  const en = V.filter((v) => /en[-_]IN/i.test(v.lang));
  return (
    en.find((v) => VOX_FEM.test(v.name) && !VOX_MALE.test(v.name)) ||
    en.find((v) => !VOX_MALE.test(v.name)) ||
    en[0] ||
    V.find((v) => /^en/i.test(v.lang) && /female|samantha|zira|susan|karen|moira|tessa/i.test(v.name)) ||
    V.find((v) => /^en/i.test(v.lang)) ||
    null
  );
}
const voxRate = () => S.voiceRate || 0.8;
// one sentence, spoken in the family's chosen voice, speed and pitch
function voxUtter(text) {
  const u = new SpeechSynthesisUtterance(text),
    v = _vv || (_vv = pickVoice());
  u.lang = v?.lang || "en-IN";
  if (v)
    try {
      u.voice = v;
    } catch (e) {}
  u.rate = voxRate();
  u.pitch = S.voicePitch ?? 1.05;
  return u;
}
function speak(text) {
  if (!("speechSynthesis" in window)) {
    toast("Read-aloud isn't available on this phone's browser.");
    return;
  }
  speechSynthesis.cancel();
  const parts =
    String(text)
      .replace(/\s+/g, " ")
      .replace(/ ?([·•]) ?/g, ". ")
      .match(/[^.!?।:;]+[.!?।:;]*/g) || [];
  voxQ = parts.map((x) => x.trim()).filter((x) => x.length > 1);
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
    voxBar();
    return;
  }
  voxCur = t;
  voxDone.push(t);
  const u = voxUtter(t);
  u.onend = () => {
    if (voxCur === t) setTimeout(voxNext, S.voiceGap ?? 450);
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
  c.querySelectorAll(
    ".spent,.secbar,.kind,button,.ptrack,svg,.tasks-inline,summary,.xs.muted,#voxbar,.readbtn",
  ).forEach((x) => x.remove());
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
function readNow() {
  if (sheet.open) {
    const st = document.querySelector("#sheetBody .stage");
    if (st) return speak(readable(st));
    return speak(
      document.getElementById("sheetTitle").textContent + ". " + readable(document.getElementById("sheetBody")),
    );
  }
  speak(readable(document.getElementById("main")));
}
function autoRead() {
  if (S.autoRead && sheet.open && ui.sheet?.mode === "player")
    setTimeout(() => {
      const st = document.querySelector("#sheetBody .stage");
      if (st) speak(readable(st));
    }, 250);
}
// Settings: which voice, how fast, how high. Only the voices this phone has; more can be added in its text-to-speech settings
function voiceCard() {
  const V = voxVoices(),
    cur = pickVoice(),
    label = (v) =>
      `${v.name.replace(/^(Microsoft|Google) /, "")}${voxGender(v) ? " · " + voxGender(v) : ""} · ${v.lang}`,
    grpOpt = (t, f) => {
      const L = V.filter(f);
      return L.length
        ? `<optgroup label="${t}">${L.map((v) => `<option value="${esc(v.voiceURI)}" ${cur === v ? "selected" : ""}>${esc(label(v))}</option>`).join("")}</optgroup>`
        : "";
    },
    pick = (id, k, opts, now) =>
      `<select class="inp" id="${id}" data-vset="${k}">${opts.map(([n, t]) => `<option value="${n}" ${n === now ? "selected" : ""}>${t}</option>`).join("")}</select>`,
    near = (v, a) => a.map((x) => x[0]).reduce((p, c) => (Math.abs(c - v) < Math.abs(p - v) ? c : p)),
    speeds = [
      [0.6, "Very slow"],
      [0.7, "Slow"],
      [0.8, "Gentle (default)"],
      [0.9, "Normal"],
      [1, "Quick"],
      [1.2, "Fast"],
    ],
    pitches = [
      [0.8, "Deeper"],
      [0.9, "A little deeper"],
      [1.05, "Normal (default)"],
      [1.2, "A little higher"],
      [1.4, "Higher"],
    ],
    nIn = V.filter((v) => /en[-_]IN/i.test(v.lang) || VOX_INDIAN.test(v.lang)).length;
  if (!V.length) return `<p class="sm">This phone's browser has no reading voices to choose from.</p>`;
  return `<label class="xs muted" for="voxVoice">Voice</label>
  <select class="inp" id="voxVoice" data-vset="voiceName">${grpOpt("Indian English", (v) => /en[-_]IN/i.test(v.lang))}${grpOpt("Hindi and other Indian languages", (v) => VOX_INDIAN.test(v.lang))}${grpOpt("Other English", (v) => !/en[-_]IN/i.test(v.lang) && !VOX_INDIAN.test(v.lang))}</select>
  <label class="xs muted" for="voxSpeed">Speed</label>${pick("voxSpeed", "voiceRate", speeds, near(voxRate(), speeds))}
  <label class="xs muted" for="voxPitch">Pitch</label>${pick("voxPitch", "voicePitch", pitches, near(S.voicePitch ?? 1.05, pitches))}
  <button class="btn soft sm self-start" data-act="voxtry">🔊 Hear it</button>
  <p class="xs muted">${nIn ? "" : "This phone has no Indian voices yet. "}The voices come from your phone, so they change from phone to phone. For more, add a voice in your phone's Settings, under text-to-speech (on Android: Google text-to-speech, English (India) or Hindi).</p>`;
}
// a change in one of the voice lists above
function voiceSet(el) {
  const k = el.dataset.vset;
  S[k] = k === "voiceName" ? el.value : Number(el.value);
  save();
  _vv = null;
  voxTry();
}
function voxTry() {
  voxCtl("stop");
  speechSynthesis.speak(voxUtter("Hello! This is how I will read to you. The monsoon rain came down on the tin roof."));
}
Object.assign(ACT, {
  voxtry(b, e, a, k) {
    voxTry();
  },
});
