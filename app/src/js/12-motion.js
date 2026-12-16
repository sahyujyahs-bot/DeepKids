/* Moving pictures for journeys and streams (format: app/content/JOURNEYS.md). `anim` is a drawing whose parts move on
   their own (codeAnim, drawn through codePic). The rest are small experiments the child changes with sliders: a thrown
   thing, a pendulum, a wave, a lever, any one number, and things to count. motionSim draws one; moving a slider
   draws it again (motionInput) without drawing the screen again. Nothing moves for a child who asks for less motion. */
const motionCalm = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
// an animated drawing: the items as in `draw`, then moves along paths, spins and pulses on top
function codeAnim(p) {
  const d = codeDraw({ ...p, items: [], fit: true }),
    calm = motionCalm(),
    each = (L, i) => (L || []).find((x) => x.item === i);
  d.s =
    p.items
      .map(([ink, path], i) => {
        const mv = each(p.moves, i),
          sp = each(p.spins, i),
          pu = each(p.pulses, i),
          cls = `${calm || !(sp || pu) ? "" : sp ? "mospin" : "mopulse"}`,
          st = sp ? `--deg:${sp.deg || 360}deg;--dur:${sp.dur || 4}s` : pu ? `--dur:${pu.dur || 1.5}s` : "",
          part = `<path class="${CODE_INK[ink]} ${cls}" style="${st}" d="${path}"/>`;
        if (!mv || calm) return part;
        const [sx, sy] = (mv.path.match(/-?\d+\.?\d*/g) || [0, 0]).map(Number);
        return `<g transform="translate(${-sx} ${-sy})"><g>${part}<animateMotion path="${mv.path}" dur="${mv.dur || 3}s" repeatCount="${mv.loop === false ? 1 : "indefinite"}" fill="freeze"/></g></g>`;
      })
      .join("") + d.s;
  return d;
}
// a thrown thing: where it goes for an angle and a speed, with or without air pushing back (steps of 0.02 s)
function motionFlight(angle, speed, drag) {
  const a = (angle * Math.PI) / 180,
    pts = [[0, 0]];
  let x = 0,
    y = 0,
    vx = speed * Math.cos(a),
    vy = speed * Math.sin(a),
    t = 0,
    top = 0;
  while ((y >= 0 || t < 0.05) && t < 30) {
    const v = Math.hypot(vx, vy);
    vx -= drag * v * vx * 0.02;
    vy -= (9.8 + drag * v * vy) * 0.02;
    x += vx * 0.02;
    y += vy * 0.02;
    t += 0.02;
    top = Math.max(top, y);
    if (y >= 0) pts.push([x, y]);
  }
  return { pts, far: x, top, t };
}
const MOSIM = {
  // sliders as [min, max, start]; drag is the strength of the air (0 for none)
  throw: {
    sliders: (p) => [
      ["angle", "Angle", p.angle, "°"],
      ["speed", "Speed", p.speed, " m/s"],
      ...(p.drag ? [["drag", "Air pushing back", [0, 10, 0], ""]] : []),
    ],
    draw(p, v, el) {
      const far = Math.max(p.speed[1] ** 2 / 9.8, 1),
        k = 105 / far,
        at = (q) => `${(8 + q[0] * k).toFixed(1)} ${(66 - q[1] * k).toFixed(1)}`,
        one = motionFlight(v.angle, v.speed, (v.drag || 0) / 100),
        kept = (MOKEPT.get(el) || []).map((q) => `<path class="cdthread" d="M${q.map(at).join("L")}"/>`).join(""),
        path = `M${one.pts.map(at).join("L")}`;
      MOLAST.set(el, one.pts);
      return {
        svg: `<path class="cdc cdoff" d="M0 66H120V70H0Z"/>${kept}<path class="cdpath" d="${path}"/><circle class="cdgoal" r="2.5" cx="0" cy="0">${motionCalm() ? "" : `<animateMotion path="${path}" dur="${Math.max(1, Math.min(4, one.t)).toFixed(1)}s" repeatCount="indefinite"/>`}</circle>`,
        say: `It flew ${one.far.toFixed(1)} m and reached ${one.top.toFixed(1)} m high, in ${one.t.toFixed(1)} s.`,
      };
    },
    keep: true,
  },
  swing: {
    sliders: (p) => [["length", "String length", p.length, " m"]],
    draw(p, v) {
      const T = 2 * Math.PI * Math.sqrt(v.length / 9.8),
        len = 12 + v.length * 28;
      return {
        svg: `<path class="cdc cdoff" d="M40 4H80V8H40Z"/><g><line class="cdthread" x1="60" y1="8" x2="60" y2="${8 + len}"/><circle class="cdf" cx="60" cy="${8 + len}" r="5"/>${motionCalm() ? "" : `<animateTransform attributeName="transform" type="rotate" values="-22 60 8;22 60 8;-22 60 8" keyTimes="0;.5;1" calcMode="spline" keySplines=".4 0 .6 1;.4 0 .6 1" dur="${T.toFixed(2)}s" repeatCount="indefinite"/>`}</g>`,
        say: `One full swing there and back takes ${T.toFixed(2)} s.`,
      };
    },
  },
  wave: {
    sliders: (p) => [
      ["freq", "Waves across", p.freq, ""],
      ["amp", "Height", p.amp, ""],
    ],
    draw(p, v) {
      const wl = 120 / v.freq,
        h = v.amp * 3.4,
        d = `M${Array.from({ length: 121 + Math.ceil(wl) }, (_, x) => `${x} ${(40 - h * Math.sin((2 * Math.PI * x) / wl)).toFixed(1)}`).join("L")}`;
      return {
        svg: `<path class="cdthread" d="M0 40H120"/><svg x="0" y="0" width="120" height="80" viewBox="0 0 120 80" overflow="hidden"><path class="cdpath" d="${d}">${motionCalm() ? "" : `<animateTransform attributeName="transform" type="translate" from="0 0" to="${-wl.toFixed(1)} 0" dur="${(2 / v.freq).toFixed(2)}s" repeatCount="indefinite"/>`}</path></svg>`,
        say: `${v.freq} waves fit across, each ${wl.toFixed(1)} units long.`,
      };
    },
  },
  lever: {
    sliders: (p) => [
      ["load", "Weight on the left", p.load, " kg"],
      ["pivot", "Where it turns", p.pivot, ""],
    ],
    draw(p, v) {
      const x = 10 + v.pivot * 100,
        push = (v.load * v.pivot) / (1 - v.pivot);
      return {
        svg: `<path class="cdx" d="M${x - 6} 62L${x + 6} 62L${x} 50Z"/><path class="cdc" d="M10 46H110V50H10Z"/><rect class="cdf" x="12" y="${46 - 6 - v.load}" width="${6 + v.load}" height="${6 + v.load}"/><path class="cdarrow" d="M104 18V42M98 36L104 44L110 36"/>`,
        say: `To hold ${v.load} kg up you push with about ${push.toFixed(1)} kg. The nearer the turning point is to the weight, the less you push.`,
      };
    },
  },
  // one drawing that changes shape as the slider moves: each item is [ink, path at the start, path at the end]
  morph: {
    sliders: (p) => [["x", p.label, [p.min, p.max, p.start], p.unit ? " " + p.unit : ""]],
    draw(p, v) {
      const t = (v.x - p.min) / (p.max - p.min),
        says = (p.show || []).find((x) => v.x >= x.at[0] && v.x <= x.at[1]);
      return {
        svg:
          p.items.map(([ink, from, to]) => `<path class="${CODE_INK[ink]}" d="${motionLerp(from, to, t)}"/>`).join("") +
          (p.text || [])
            .map(
              ([x, y, w]) =>
                `<text class="cdlab" style="font-size:${(13 / (300 / ((p.w || 120) + 4))).toFixed(2)}px" x="${x}" y="${y}" text-anchor="middle">${esc(w)}</text>`,
            )
            .join(""),
        say: `${v.x}${p.unit ? " " + p.unit : ""}${says ? ": " + says.say : ""}`,
      };
    },
  },
  slider: {
    sliders: (p) => [["x", p.label, [p.min, p.max, p.start], p.unit ? " " + p.unit : ""]],
    draw(p, v) {
      const w = ((v.x - p.min) / (p.max - p.min)) * 110,
        says = (p.show || []).find((s) => v.x >= s.at[0] && v.x <= s.at[1]);
      return {
        svg: `<rect class="cdc cdoff" x="5" y="30" width="110" height="14" rx="7"/><rect class="cdf" x="5" y="30" width="${w.toFixed(1)}" height="14" rx="7"/>`,
        say: `${v.x}${p.unit ? " " + p.unit : ""}${says ? ": " + says.say : ""}`,
      };
    },
  },
};
// two paths with the same shape of numbers, a fraction t of the way from a to b (or the nearer one when their shapes differ)
const MONUM = /-?\d*\.?\d+/g;
function motionLerp(a, b, t) {
  const nb = b.match(MONUM) || [];
  if (nb.length !== (a.match(MONUM) || []).length) return t < 0.5 ? a : b;
  let i = 0;
  return a.replace(MONUM, (x) => (+x + (+nb[i++] - +x) * t).toFixed(1));
}
const MOKEPT = new WeakMap(),
  MOLAST = new WeakMap();
const motionVals = (el) =>
  Object.fromEntries([...el.querySelectorAll("input[type=range]")].map((r) => [r.name, +(+r.value).toFixed(2)]));
// the picture and the sentence under it, for the sliders as they stand now
function motionPaint(el) {
  const p = JSON.parse(el.dataset.p),
    d = MOSIM[p.k].draw(p, motionVals(el), el);
  el.querySelector("svg").innerHTML = d.svg;
  el.querySelector(".mosay").textContent = d.say;
}
const motionKind = (k) => MOSIM[k] || k === "count" || k === "toss";
function motionSim(p, says) {
  if (p.k === "count") return motionCount(p);
  if (p.k === "toss") return motionToss(p);
  const M = MOSIM[p.k],
    sl = M.sliders(p),
    rows = sl
      .map(
        ([n, lab, [lo, hi, st], u]) =>
          `<label class="morow"><span>${esc(lab)}</span><input type="range" name="${n}" min="${lo}" max="${hi}" step="${Number.isInteger(lo) && Number.isInteger(hi) ? 1 : (hi - lo) / 40}" value="${st}"><b>${st}${u}</b></label>`,
      )
      .join("");
  return `<div class="mosim" data-p="${esc(JSON.stringify(p))}"><svg class="cdsvg" viewBox="-2 -2 ${(p.w || 120) + 4} ${(p.h || 80) + 4}" role="img" aria-label="${esc(says || "")}"></svg>${rows}<p class="mosay" aria-live="polite"></p>${M.keep ? `<button class="btn soft sm" data-act="mokeep">Keep this path to compare</button>` : ""}</div>`;
}
// a chance machine: toss once or many times and watch the share settle. p.sides names the two outcomes, p.odds is their weights
function motionToss(p) {
  return `<div class="mosim mototss" data-p="${esc(JSON.stringify(p))}" data-r=""><p class="sm">${esc(p.pick || "")}</p><div class="row chips mores"></div><div class="row"><button class="btn soft sm" data-act="motoss" data-n="1">Toss once</button><button class="btn soft sm" data-act="motoss" data-n="100">Toss 100</button><button class="btn soft sm" data-act="motoss" data-n="0">Start again</button></div><p class="mosay" aria-live="polite">Nothing tossed yet.</p></div>`;
}
function motionTossShow(el) {
  const p = JSON.parse(el.dataset.p),
    r = [...el.dataset.r],
    n = r.length,
    a = r.filter((x) => x === "0").length;
  let run = 0,
    best = 0;
  r.forEach((x, i) => {
    run = i && x === r[i - 1] ? run + 1 : 1;
    best = Math.max(best, run);
  });
  el.querySelector(".mores").innerHTML = r
    .slice(-60)
    .map((x) => `<span class="chip">${esc(p.sides[+x][0])}</span>`)
    .join("");
  el.querySelector(".mosay").textContent = n
    ? `${n} tosses: ${p.sides[0]} ${a} (${Math.round((a / n) * 100)}%), ${p.sides[1]} ${n - a} (${Math.round(((n - a) / n) * 100)}%). Longest run in a row: ${best}.`
    : "Nothing tossed yet.";
}
// things to count: tap one to cross it off
function motionCount(p) {
  return `<div class="mosim mocount"><p class="sm">${esc(p.pick || "")}</p><div class="row chips">${Array.from({ length: p.total }, () => `<button class="chip" data-act="mocross" aria-pressed="false">${esc(p.items)}</button>`).join("")}</div><p class="mosay" aria-live="polite">Crossed off: 0 of ${p.total}</p></div>`;
}
// after a screen is drawn: paint every slider picture once
function motionStart(root) {
  root.querySelectorAll(".mosim[data-p]:not(.mototss)").forEach(motionPaint);
}
function motionInput(e) {
  const el = e.target.closest?.(".mosim[data-p]");
  if (!el || e.target.type !== "range") return;
  const p = JSON.parse(el.dataset.p),
    u = MOSIM[p.k].sliders(p).find((s) => s[0] === e.target.name)[3];
  e.target.nextElementSibling.textContent = +(+e.target.value).toFixed(2) + u;
  motionPaint(el);
}
Object.assign(ACT, {
  motoss(b) {
    const el = b.closest(".mototss"),
      p = JSON.parse(el.dataset.p),
      n = +b.dataset.n,
      w = (p.odds || [1, 1])[0] / (p.odds || [1, 1]).reduce((x, y) => x + y, 0);
    el.dataset.r = n
      ? (el.dataset.r + Array.from({ length: n }, () => (Math.random() < w ? "0" : "1")).join("")).slice(-400)
      : "";
    sfx("tap");
    motionTossShow(el);
  },
  mokeep(b) {
    const el = b.closest(".mosim"),
      kept = MOKEPT.get(el) || [];
    MOKEPT.set(el, [...kept, MOLAST.get(el)].slice(-4));
    sfx("flip");
    motionPaint(el);
  },
  mocross(b) {
    const el = b.closest(".mocount"),
      on = b.getAttribute("aria-pressed") !== "true";
    b.setAttribute("aria-pressed", on);
    sfx("tap");
    el.querySelector(".mosay").textContent =
      `Crossed off: ${el.querySelectorAll('[aria-pressed="true"]').length} of ${el.querySelectorAll(".chip").length}`;
  },
});
