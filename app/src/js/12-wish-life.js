/* Moving pictures for the life journeys (genetics, deep time, microbes, body, gardening, farming). Each is one of the
   kinds in app/content/wishdocs/life.md: sliders that draw again (MOSIM) or buttons and taps that change a small state
   (MOBTN), both from 12-motion.js. Animations are SMIL, left out for a child who asks for less movement. */
const slN = (x) => +x.toFixed(1);
const slLab = (x, y, t, a = "middle") =>
  `<text class="cdlab" data-fit="1" x="${slN(x)}" y="${slN(y)}" text-anchor="${a}">${esc(t)}</text>`;
const slDot = (x, y, r, cls) => `<circle class="${cls}" cx="${slN(x)}" cy="${slN(y)}" r="${r}"/>`;
const slRect = (x, y, w, h, cls, more = "") =>
  `<rect class="${cls}" x="${slN(x)}" y="${slN(y)}" width="${slN(w)}" height="${slN(h)}" ${more}/>`;
// an animateMotion for a thing drawn at 0 0 (the path is absolute); nothing for a child who wants less movement
const slMove = (path, dur, begin = 0) =>
  motionCalm()
    ? ""
    : `<animateMotion path="${path}" dur="${slN(dur)}s" begin="${slN(begin)}s" repeatCount="indefinite"/>`;
// something that drifts in from (dx, dy) to where it is drawn
const slIn = (dx, dy, begin = 0) =>
  motionCalm()
    ? ""
    : `<animateTransform attributeName="transform" type="translate" from="${dx} ${dy}" to="0 0" dur="0.5s" begin="${slN(begin)}s" fill="both"/>`;
const slAnim = (attr, from, to, dur, begin = 0, loop = false) =>
  motionCalm()
    ? ""
    : `<animate attributeName="${attr}" from="${from}" to="${to}" dur="${slN(dur)}s" begin="${slN(begin)}s" ${loop ? 'repeatCount="indefinite"' : 'fill="freeze"'}/>`;
// a steady pseudo-random number from a whole number, so a picture drawn again looks the same
const slSeed = (n) => {
  const x = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};
const slShuffle = (a) => {
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
};
const slPlural = (n, one, many = one + "s") => `${n} ${n === 1 ? one : many}`;
const slLimit = (n, lo, hi) => Math.max(lo, Math.min(hi, n));

// DNA copying: a ladder of letters opens from one end and each half takes its partner letters
const SLPAIR = { A: "T", T: "A", G: "C", C: "G" };
const slChip = (x, cy, ch, cls, move = "") =>
  `<g>${move}${slRect(x - 3.8, cy - 3.6, 7.6, 7.2, cls, 'rx="1.4"')}${ch ? slLab(x, cy + 1.9, ch) : ""}</g>`;
// the links between a pair of letters: two small links for A with T, three for G with C
const slRung = (x, y1, y2, ch) =>
  `<path class="cdthread" d="${("AT".includes(ch) ? [-1.1, 1.1] : [-2, 0, 2]).map((o) => `M${slN(x + o)} ${y1}V${y2}`).join("")}"/>`;
Object.assign(MOBTN, {
  dnacopy: {
    start: () => ({ k: 0, k0: 0, w: 0, bad: 0 }),
    keys: () => [
      ["copy", "Copy one rung"],
      ["all", "Copy all"],
      ["wrong", "Wrong letter"],
    ],
    act(p, st, d) {
      const n = p.seq.length;
      if (st.k >= n) return st;
      if (d === "wrong") return { ...st, k0: st.k, w: st.w + 1, bad: 1 };
      return { k: d === "all" ? n : st.k + 1, k0: st.k, w: st.w, bad: 0 };
    },
    draw(p, st) {
      const seq = p.seq,
        n = seq.length,
        X = (i) => 9 + i * 9.2,
        xe = X(n - 1) + 5,
        m = st.k + st.bad,
        xf = 4.4 + 9.2 * m,
        rail = (y, to) => `M2 ${y}H${to}`,
        railFork = (yFrom, yTo) =>
          m === 0 ? rail(yTo, xe) : m === n ? rail(yFrom, xe) : `${rail(yFrom, xf)}L${slN(xf + 6)} ${yTo}H${slN(xe)}`;
      let s = `<path class="cdarrow cdfine" d="${railFork(3, 26)}${railFork(73, 50)}"/>`;
      if (m) s += `<path class="cdarrow cdfine" d="${rail(27, Math.min(xf, xe))}${rail(49, Math.min(xf, xe))}"/>`;
      const wrong = [..."ATGC"].filter((c) => c !== SLPAIR[seq[st.k]])[st.w % 3];
      for (let i = 0; i < n; i++) {
        const c = seq[i],
          q = SLPAIR[c],
          x = X(i),
          fresh = i >= st.k0 && i < st.k,
          late = (i - st.k0) * 0.18;
        if (i < st.k) {
          s += slChip(x, 9, c, "cdc", fresh ? slIn(0, 23, late) : "");
          s += slChip(x, 21, q, "cdgoal", fresh ? slIn(-8, 8, late + 0.35) : "") + slRung(x, 12.8, 17.2, c);
          s += slChip(x, 55, c, "cdgoal", fresh ? slIn(-8, -8, late + 0.35) : "") + slRung(x, 58.8, 63.2, c);
          s += slChip(x, 67, q, "cdc", fresh ? slIn(0, -23, late) : "");
        } else if (i === st.k && st.bad) {
          s += slChip(x, 9, c, "cdc") + slChip(x, 21, "", "cdc cdoff") + slChip(x, 55, "", "cdc cdoff");
          s += slChip(x, 67, q, "cdc");
          s += `<g>${motionCalm() ? "" : '<animateTransform attributeName="transform" type="translate" values="-16 -10;0 0;0 0;-16 -10" keyTimes="0;.35;.6;1" dur="2s" repeatCount="indefinite"/>'}${slRect(x - 3.8, 17.4, 7.6, 7.2, "cdc")}${slRect(x - 3.8, 17.4, 7.6, 7.2, "cdbad", 'rx="1.4" style="stroke-width:1"')}${slLab(x, 23, wrong)}</g>`;
        } else {
          s += slChip(x, 32, c, "cdc") + slChip(x, 44, q, "cdc") + slRung(x, 35.8, 40.2, c);
        }
      }
      if (m < n) s += slDot(xf, 38, 3.3, "slred1");
      const done = st.k === n;
      return {
        svg: s,
        say: st.bad
          ? `A free letter ${wrong} tries to join the ${seq[st.k]}. It does not fit: ${seq[st.k]} only goes with ${SLPAIR[seq[st.k]]}. It drifts away, and the right letter can come.`
          : done
            ? `Two ladders with the same letters in the same order. Each has one old strand and one new strand. All ${n} rungs were copied.`
            : st.k
              ? `${st.k} of ${n} rungs copied. The red dot, the copying enzyme, has opened the ladder this far. Each half collects its partner letters: A with T, G with C.`
              : `A ladder of ${n} rungs: A goes with T by two small links, G goes with C by three. The red dot is the copying enzyme. Press Copy.`,
      };
    },
  },
});

// reading RNA three letters at a time: the code table (first, second and third letter, each U C A G) in one line
const SLCODE = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG";
const SLAMINO = {
  F: ["Phe", "phenylalanine"],
  L: ["Leu", "leucine"],
  S: ["Ser", "serine"],
  Y: ["Tyr", "tyrosine"],
  C: ["Cys", "cysteine"],
  W: ["Trp", "tryptophan"],
  P: ["Pro", "proline"],
  H: ["His", "histidine"],
  Q: ["Gln", "glutamine"],
  R: ["Arg", "arginine"],
  I: ["Ile", "isoleucine"],
  M: ["Met", "methionine"],
  T: ["Thr", "threonine"],
  N: ["Asn", "asparagine"],
  K: ["Lys", "lysine"],
  V: ["Val", "valine"],
  A: ["Ala", "alanine"],
  D: ["Asp", "aspartic acid"],
  E: ["Glu", "glutamic acid"],
  G: ["Gly", "glycine"],
};
const slCodonAt = (rna, i) => [...rna.slice(i * 3, i * 3 + 3)].reduce((a, ch) => a * 4 + "UCAG".indexOf(ch), 0);
// the amino acids a strip of RNA makes, up to and including a STOP ("*")
function slChain(rna) {
  const out = [];
  for (let i = 0; i < rna.length / 3; i++) {
    out.push(SLCODE[slCodonAt(rna, i)]);
    if (out.at(-1) === "*") break;
  }
  return out;
}
const slBeadNames = (chain) => chain.map((a) => (a === "*" ? "STOP" : SLAMINO[a][0])).join("–");
Object.assign(MOBTN, {
  codon: {
    start: (p) => ({ s: p.rna, r: 0 }),
    keys: () => [
      ["read", "Read"],
      ["all", "Read all"],
      ["rewind", "Rewind"],
    ],
    act(p, st, d) {
      const n = st.s.length / 3,
        ended = (r) => r > 0 && SLCODE[slCodonAt(st.s, r - 1)] === "*";
      if (d === "rewind") return { ...st, r: 0 };
      if (d[0] === "e") {
        const i = +d.slice(1);
        return { s: st.s.slice(0, i) + "UCAG"[("UCAG".indexOf(st.s[i]) + 1) % 4] + st.s.slice(i + 1), r: 0 };
      }
      let r = st.r;
      do r++;
      while (d === "all" && r < n && !ended(r));
      return ended(st.r) || st.r >= n ? st : { ...st, r };
    },
    draw(p, st) {
      const n = st.s.length / 3,
        chain = slChain(st.s.slice(0, st.r * 3)),
        cur = st.r - 1,
        now = st.r ? slCodonAt(st.s, cur) : -1,
        done = st.r > 0 && (SLCODE[now] === "*" || st.r === n),
        mid = (i) => 6 + 9 * (3 * i + 1.5),
        shade = (a) =>
          ["cdf", "cdgoal", "slgrn", "slblu", "slbrn", "slred0"][[..."ACDEFGHIKLMNPQRSTVWY"].indexOf(a) % 6];
      let s = "";
      [...st.s].forEach((c, i) => {
        s += `<g data-act="mogo" data-do="e${i}">${slRect(6 + 9 * i, 2, 8.4, 11, "cdc")}${slLab(10.2 + 9 * i, 9.6, c)}</g>`;
      });
      s += slRect(
        5 + 27 * Math.max(cur, 0),
        0.6,
        26.4,
        14,
        "cdhi",
        `fill="none" style="stroke-width:1" ${st.r ? "" : 'opacity=".35"'}`,
      );
      chain.forEach((a, i) => {
        const x = mid(i);
        if (i) s += `<path class="cdthread" d="M${slN(mid(i - 1) + 4.2)} 29H${slN(x - 4.2)}"/>`;
        s +=
          (a === "*"
            ? slRect(x - 4.2, 24.8, 8.4, 8.4, "slred1")
            : slDot(x, 29, 4.2, shade(a)) + `<circle class="cdthread" cx="${slN(x)}" cy="29" r="4.2"/>`) +
          slLab(x, 41, a === "*" ? "STOP" : SLAMINO[a][0]);
      });
      for (let i = 0; i < 64; i++) {
        const row = i >> 4,
          col = i & 15,
          x = 6 + col * 6.4 + (col >> 2) * 1.2,
          cls = i === now ? "cdgoal" : SLCODE[i] === "*" ? "cdx" : "cdc cdoff";
        s += slRect(x, 48 + row * 5.2, 6, 4.6, cls);
      }
      s += slLab(60, 77, "the code table: each box is one word");
      const first = st.r ? `${st.s.slice(cur * 3, cur * 3 + 3)}` : "",
        ref = slChain(p.rna).join(""),
        now2 = chain.join("");
      return {
        svg: s,
        say: !st.r
          ? `${n} words of three letters. Tap a letter to change it, then press Read to move the ribosome along one word.`
          : done
            ? `Word ${st.r} is ${first}: ${SLCODE[now] === "*" ? "STOP, the chain is finished" : SLAMINO[SLCODE[now]][0]}. The chain is ${slBeadNames(chain)}. ${now2 === ref ? "That is the same chain as the first strip." : `The first strip made ${slBeadNames(slChain(p.rna))}: this one is different.`}`
            : `Word ${st.r} is ${first}, which means ${SLAMINO[SLCODE[now]][1]} (${SLAMINO[SLCODE[now]][0]}). The chain so far: ${slBeadNames(chain)}.`,
      };
    },
  },
});

// a pea cross: each parent has two copies (T tall, t short); every seed gets one copy from each parent at random
const slPlant = (x, base, h) =>
  `<path class="slstem" d="M${slN(x)} ${slN(base)}V${slN(base - h)}"/>${slDot(x - 2.2, base - h * 0.45, 1.6, "slgrn")}${slDot(x + 2.2, base - h * 0.65, 1.6, "slgrn")}${slDot(x, base - h, 2, "slgrn")}`;
const slShort = (g) => g === "tt";
Object.assign(MOBTN, {
  cross: {
    start: () => ({ a: "Tt", b: "Tt", t: 0, s: 0, last: [] }),
    keys: () => [
      ["aTT", "Left: TT"],
      ["aTt", "Left: Tt"],
      ["att", "Left: tt"],
      ["bTT", "Right: TT"],
      ["bTt", "Right: Tt"],
      ["btt", "Right: tt"],
      ["grow", "Grow 10"],
      ["grow100", "Grow 100"],
    ],
    act(p, st, d) {
      if (d[0] === "a" || d[0] === "b") return { a: st.a, b: st.b, t: 0, s: 0, last: [], [d[0]]: d.slice(1) };
      const pick = (g) => g[Math.floor(Math.random() * 2)],
        made = Array.from({ length: d === "grow" ? 10 : 100 }, () => (pick(st.a) + pick(st.b) === "tt" ? 0 : 1));
      return {
        ...st,
        t: st.t + made.filter(Boolean).length,
        s: st.s + made.filter((x) => !x).length,
        last: [...st.last, ...made].slice(-20),
      };
    },
    draw(p, st) {
      const n = st.t + st.s,
        short = (g) => (g.match(/t/g) || []).length / 2,
        es = short(st.a) * short(st.b),
        want =
          es === 0
            ? "every plant grows tall"
            : es === 0.25
              ? "3 tall for every 1 short"
              : es === 0.5
                ? "1 tall for every 1 short"
                : "every plant grows short",
        side = (x, g) =>
          slPlant(x, 22, slShort(g) ? 8 : 16) + slLab(x, 31, g) + slLab(x, 38, slShort(g) ? "short" : "tall"),
        seeds = st.last.map((tall, i) => slPlant(9 + (i % 10) * 11.2, i < 10 ? 52 : 66, tall ? 10 : 5)).join("");
      return {
        svg:
          side(18, st.a) +
          side(102, st.b) +
          slLab(60, 22, "crossed with") +
          slLab(60, 38, n ? `${n} plants` : "no plants yet") +
          seeds +
          `<path class="cdc cdoff" d="M5 72H115V78H5Z"/>` +
          (n ? slRect(5, 72, (st.t / n) * 110, 6, "slgrn") : "") +
          `<path class="cdarrow" d="M${slN(5 + (1 - es) * 110)} 70V80"/>`,
        say: n
          ? `${st.t} tall and ${st.s} short out of ${n}${st.s ? ": about " + slN(st.t / st.s) + " tall for each short" : ": no short plant yet"}. These parents should give ${want} in the long run (the black line). Green is the tall share.`
          : `A tall plant can be TT or Tt, a short one only tt. These parents should give ${want} in the long run (the black line on the bar). Grow some seeds.`,
      };
    },
  },
});

// natural selection: a bird takes half the beetles, the kind that stands out more often; the rest each leave two young
const SLGROUND = ["violet", "yellow"],
  SLPICKY = [1, 2, 4, 8];
const slPick = (pool, weigh) => {
  let r = Math.random() * pool.reduce((a, i) => a + weigh(i), 0);
  return pool.find((i) => (r -= weigh(i)) < 0) ?? pool.at(-1);
};
const slCount = (c, kind, gone = []) => c.filter((x, i) => x === kind && !gone.includes(i)).length;
Object.assign(MOBTN, {
  select: {
    start: () => ({ c: Array.from({ length: 40 }, (_, i) => i % 2), gone: null, gen: 0, bg: 0, lvl: 1, hist: [20] }),
    keys: () => [
      ["bird", "Bird comes"],
      ["next", "Next generation"],
      ["more", "Pickier bird"],
      ["less", "Less picky"],
      ["g0", "Violet ground"],
      ["g1", "Yellow ground"],
    ],
    act(p, st, d) {
      if (d === "more" || d === "less") return { ...st, lvl: slLimit(st.lvl + (d === "more" ? 1 : -1), 0, 3) };
      if (d === "g0" || d === "g1") return { ...st, bg: +d[1] };
      if (d === "bird" && !st.gone) {
        const gone = [];
        while (gone.length < st.c.length / 2)
          gone.push(
            slPick(
              st.c.map((_, i) => i).filter((i) => !gone.includes(i)),
              (i) => (st.c[i] === st.bg ? 1 : SLPICKY[st.lvl]),
            ),
          );
        return { ...st, gone };
      }
      if (d === "next" && st.gone) {
        const kept = st.c.filter((_, i) => !st.gone.includes(i)),
          c = slShuffle(kept.flatMap((x) => [x, x]));
        return { ...st, c, gone: null, gen: st.gen + 1, hist: [...st.hist, slCount(c, 0)].slice(-12) };
      }
      return st;
    },
    draw(p, st) {
      const n = st.c.length,
        spot = (i) => [
          10 + (i % 8) * 13.6 + (slSeed(st.gen * 100 + i) - 0.5) * 7,
          8 + Math.floor(i / 8) * 7.2 + (slSeed(st.gen * 100 + i + 50) - 0.5) * 3,
        ];
      let s = slRect(3, 1, 114, 40, st.bg ? "slsun" : "slvio");
      st.c.forEach((kind, i) => {
        const [x, y] = spot(i);
        if (st.gone?.includes(i))
          s += `<path class="cdarrow cdfine" d="M${slN(x - 1.6)} ${slN(y - 1.6)}l3.2 3.2m0 -3.2l-3.2 3.2"/>`;
        else s += kind ? slRect(x - 1.8, y - 1.8, 3.6, 3.6, "sld1") : slDot(x, y, 2, "sld0");
      });
      s += `<path class="cdthread" d="M5 60H115"/>`;
      st.hist.forEach((v, i) => {
        const x = 5 + i * 9.4,
          h0 = (v / n) * 24;
        s += slRect(x, 48, 8, 24 - h0, "slsun") + slRect(x, 72 - h0, 8, h0, "slvio");
      });
      s += slLab(60, 79, st.hist.length > 1 ? "share of each kind, generation by generation" : "share of each kind");
      const v = slCount(st.c, 0, st.gone || []),
        y = slCount(st.c, 1, st.gone || []),
        ev = slCount(st.c, 0) - v,
        ey = slCount(st.c, 1) - y,
        ground = SLGROUND[st.bg],
        shown = SLGROUND[1 - st.bg],
        w = SLPICKY[st.lvl];
      return {
        svg: s,
        say: st.gone
          ? `The bird took ${ev} violet and ${ey} yellow. ${v + y} beetles are left. Press Next generation: each one leaves two young like itself.`
          : `Generation ${st.gen + 1}: ${slCount(st.c, 0)} violet (circles) and ${slCount(st.c, 1)} yellow (squares) on ${ground} ground, so ${shown} ones stand out. The bird takes a ${shown} one ${w === 1 ? "as often as a hidden one" : `${w} times as often as a hidden one`}. Press Bird comes.${!slCount(st.c, 0) || !slCount(st.c, 1) ? ` Only ${slCount(st.c, 0) ? "violet" : "yellow"} beetles are left.` : ""}`,
      };
    },
  },
});

// side-view skeletons that fade into one another as the slider moves through time; every stage gives its body outline,
// its bones, and where the ear bone, the nostril and the hip and hind leg are
Object.assign(MOSIM, {
  skeletons: {
    sliders: (p) => [["x", p.label, [p.min, p.max, p.start], " " + p.unit]],
    draw(p, v) {
      const L = p.stages,
        i = slLimit(
          L.findIndex((g, k) => k === L.length - 1 || v.x >= L[k + 1].at),
          0,
          L.length - 2,
        ),
        f = slLimit((L[i].at - v.x) / (L[i].at - L[i + 1].at), 0, 1),
        near = f < 0.5 ? L[i] : L[i + 1],
        one = (g, o) =>
          o <= 0
            ? ""
            : `<g opacity="${slN(o)}"><path class="cdc cdoff" d="${g.body}"/><path class="cdthread" d="${g.bones}"/><path class="cdpath" style="stroke-width:1.8" d="${g.legs}"/>${slDot(g.ear[0], g.ear[1], 1.8, "cdgoal")}${slDot(g.nose[0], g.nose[1], 1.5, "slred1")}</g>`;
      return {
        svg:
          one(L[i], 1 - f) +
          one(L[i + 1], f) +
          slDot(8, 74, 1.5, "cdgoal") +
          slLab(11, 76.2, "ear bone", "start") +
          slDot(44, 74, 1.5, "slred1") +
          slLab(47, 76.2, "nostril", "start") +
          `<path class="cdpath" style="stroke-width:1.8" d="M78 74H84"/>` +
          slLab(87, 76.2, "hip and leg", "start"),
        say:
          Math.abs(v.x - near.at) <= 0.5
            ? `${v.x === 0 ? "Today" : v.x + " million years ago"}: ${near.name}${near.at ? ", about " + near.at + " million years ago" : ""}. ${near.say}`
            : `${v.x} million years ago, between ${L[i].name} (about ${L[i].at} million years ago) and ${L[i + 1].name} (${L[i + 1].at ? "about " + L[i + 1].at + " million years ago" : "today"}). Many other kinds lived in between: the fade only helps your eye follow the ear bone, the nostril and the hind leg.`,
      };
    },
  },
});

// soap and oil: soap has a round head that mixes with water and a long tail that mixes with oil
const slMolecule = (x, y, toward, move = "") => {
  const dx = Math.cos(toward),
    dy = Math.sin(toward);
  return `<g>${move}<path class="cdarrow cdfine" d="M${slN(x)} ${slN(y)}L${slN(x + dx * 5.8)} ${slN(y + dy * 5.8)}"/>${slDot(x, y, 1.9, "slblu")}</g>`;
};
Object.assign(MOBTN, {
  soap: {
    start: () => ({ c: 0, out: 0 }),
    keys: () => [
      ["rub", "Rub"],
      ["rinse", "Rinse"],
    ],
    act(p, st, d) {
      if (st.out) return st;
      return d === "rub" ? { ...st, c: Math.min(4, st.c + 1) } : { ...st, out: 1 };
    },
    draw(p, st) {
      let s = slRect(0, 62, 120, 16, "cdc cdoff") + `<path class="cdthread" d="M0 62H120"/>`;
      [0, 1, 2, 3].forEach((j) => {
        const x = 18 + j * 28,
          coated = j < st.c;
        if (!coated) {
          s += `<path class="cdx" d="M${x - 7} 62A7 7 0 0 1 ${x + 7} 62Z"/>`;
          return;
        }
        const cy = 49,
          fresh = j === st.c - 1 && !st.out,
          ball =
            `<circle class="cdx" cx="${x}" cy="${cy}" r="6.5"/>` +
            [0, 1, 2, 3, 4, 5, 6, 7]
              .map((m) => {
                const a = (m * Math.PI) / 4,
                  hx = x + 11 * Math.cos(a),
                  hy = cy + 11 * Math.sin(a),
                  far = slSeed(j * 10 + m);
                return slMolecule(hx, hy, a + Math.PI, fresh ? slIn(-14 + far * 28, -30, m * 0.08) : "");
              })
              .join("");
        s += st.out
          ? `<g>${motionCalm() ? "" : `<animateTransform attributeName="transform" type="translate" from="0 0" to="150 -8" dur="2.2s" begin="${slN(j * 0.25)}s" fill="freeze"/>`}${ball}</g>`
          : ball;
      });
      if (!st.out)
        s += [14, 58, 100, 36]
          .slice(0, 4 - st.c)
          .map((x, k) =>
            slMolecule(
              x,
              10 + k * 3,
              1.2 + k,
              motionCalm()
                ? ""
                : `<animateTransform attributeName="transform" type="translate" values="0 0;4 3;0 0" dur="${3 + k}s" repeatCount="indefinite"/>`,
            ),
          )
          .join("");
      else
        s += [14, 28, 42]
          .map(
            (y) =>
              `<path class="cdpath" style="stroke-dasharray:5 5" d="M0 ${y}q10 -4 20 0t20 0t20 0t20 0t20 0t20 0">${slAnim("stroke-dashoffset", 0, -20, 1.2, 0, true)}</path>`,
          )
          .join("");
      const left = 4 - st.c;
      return {
        svg: s,
        say: st.out
          ? `The water carried away ${slPlural(st.c, "patch", "patches")} of oil, held in soap. ${left ? `${slPlural(left, "patch", "patches")} stayed on the skin, because the soap never reached ${left === 1 ? "it" : "them"}.` : "Nothing was left on the skin."}`
          : st.c
            ? `Soap now surrounds ${slPlural(st.c, "patch", "patches")} of oil, tails in and heads out, lifting ${st.c === 1 ? "it" : "them"} off the skin. Each press of Rub is about 5 seconds here, so 20 seconds reaches all four.`
            : "Four patches of oily dirt on skin. Soap has a round head that mixes with water and a long tail that mixes with oil. Press Rub.",
      };
    },
  },
});

// the heart and its two loops: one slider for the beats a minute (the heart beats and the blood runs faster), one to
// step through the journey. The blood in the picture is sped up; the beat is at the real rate.
const SLHEART = [
  "dark red blood, back from the body, fills the upper room on the right side of the heart (drawn on the left, as if the heart faced you). The valve below opens and lets it through.",
  "the lower right room squeezes. The valve behind it shuts so nothing flows back, and the one in front opens: blood is pushed towards the lungs.",
  "in the lungs the blood lets go of carbon dioxide and takes up oxygen. It turns bright red.",
  "bright red blood comes back and fills the upper left room, then passes through the valve below.",
  "the lower left room, with the thickest wall, squeezes and pushes the blood out through the big artery to the whole body.",
  "all over the body the blood gives oxygen away and turns dark red again. Then it goes back to step 1.",
];
Object.assign(MOSIM, {
  heartloop: {
    sliders: (p) => [
      ["bpm", "Beats a minute", p.bpm || [40, 180, 75], ""],
      ["step", "Step", [1, 6, 1], ""],
    ],
    draw(p, v) {
      const dark = "M60 70H14V31H45V50H30V12H54",
        bright = "M54 12H75V50H106V70H60",
        half = 480 / v.bpm,
        run = (path, cls) =>
          [0, 1, 2, 3, 4]
            .map((j) => `<circle class="${cls}" cx="0" cy="0" r="2">${slMove(path, half, (-j * half) / 5)}</circle>`)
            .join(""),
        valve = (closed, flaps, isOpen) =>
          `<path class="cdarrow" style="stroke-width:1.6" d="${isOpen ? flaps : closed}"/>`,
        room = (x, y, w, h, cls) => slRect(x, y, w, h, cls, 'rx="4"') + slRect(x, y, w, h, "cdarrow cdfine", 'rx="4"'),
        glow = [
          [33, 21, 24, 20],
          [33, 39, 24, 22],
          [30, 2, 48, 20],
          [63, 21, 24, 20],
          [63, 39, 26, 24],
          [4, 63, 112, 14],
        ][v.step - 1],
        beat = slN(60 / v.bpm);
      return {
        svg:
          slRect(...glow, "cdband", 'rx="5"') +
          `<ellipse class="cdc cdoff" cx="54" cy="12" rx="22" ry="8"/>` +
          [dark, bright].map((d) => `<path class="slpipe" d="${d}"/>`).join("") +
          `<path class="slbl0" style="stroke-width:1" d="${dark}"/><path class="slbl1" style="stroke-width:1" d="${bright}"/>` +
          run(dark, "slred0") +
          run(bright, "slred1") +
          `<g transform="translate(60 41)"><g>${motionCalm() ? "" : `<animateTransform attributeName="transform" type="scale" values="1;1.06;1" keyTimes="0;.18;1" dur="${beat}s" repeatCount="indefinite"/>`}<g transform="translate(-60 -41)">` +
          room(36, 24, 18, 14, "slred0") +
          room(36, 42, 18, 16, "slred0") +
          room(66, 24, 18, 14, "slred1") +
          room(66, 42, 20, 18, "slred1") +
          valve("M38 40H52", "M38 40L41 46M52 40L49 46", v.step === 1) +
          valve("M36 45V55", "M36 45L31 47M36 55L31 53", v.step === 2) +
          valve("M68 40H82", "M68 40L71 46M82 40L79 46", v.step === 4) +
          valve("M86 45V55", "M86 45L91 47M86 55L91 53", v.step === 5) +
          `</g></g></g>` +
          slLab(16, 12, "lungs") +
          slLab(60, 79, "the body"),
        say: `Step ${v.step}: ${SLHEART[v.step - 1]} At ${v.bpm} beats a minute the heart beats every ${slN(60 / v.bpm)} s. The blood in the picture runs much faster than real blood.`,
      };
    },
  },
});

// breathing: a bottle with a rubber sheet and two balloons (pull the sheet, the balloons fill), the ribs and the diaphragm
// of a chest, and a ring to breathe along with
Object.assign(MOSIM, {
  lung: {
    sliders: (p) => [
      ["pull", "Pull the diaphragm down", p.pull || [0, 10, 0], ""],
      ["inn", "Breathe in (seconds)", p.inn, ""],
      ["out", "Breathe out (seconds)", p.out, ""],
    ],
    draw(p, v) {
      const T = v.inn + v.out,
        r = 3.5 + v.pull * 0.35,
        sag = 60 + v.pull * 1.3,
        W = 11 + v.pull * 0.8,
        drop = 10 - v.pull * 0.7,
        air = (x) =>
          [0, 1, 2]
            .map(
              (j) =>
                `<circle class="slblu" cx="0" cy="0" r="1.2">${slMove(`M26 0V26L${x} 36`, 1.6, -j * 0.53)}</circle>`,
            )
            .join(""),
        ribs = [0, 1, 2, 3]
          .map((i) => {
            const y = 10 + i * 8;
            return [1, -1]
              .map((d) => `M68 ${y}Q${slN(68 + d * W * 0.6)} ${y - 3} ${slN(68 + d * W)} ${slN(y + drop)}`)
              .join("");
          })
          .join("");
      return {
        svg:
          slRect(8, 16, 36, 44, "cdc") +
          `<path class="cdarrow cdfine" d="M26 4V26L19 32M26 26L33 32"/>` +
          [19, 33]
            .map((x) => `<ellipse class="cdgoal" cx="${x}" cy="39" rx="${slN(r)}" ry="${slN(r * 1.25)}"/>`)
            .join("") +
          `<path class="cdarrow" style="stroke-width:1.6" d="M8 60Q26 ${slN(sag)} 44 60M26 ${slN(60 + (sag - 60) / 2)}V${slN(sag + 5)}"/>` +
          (v.pull ? air(19) + air(33) : "") +
          [58, 78]
            .map((x) => `<ellipse class="cdc cdoff" cx="${x}" cy="28" rx="${slN(7 + v.pull * 0.3)}" ry="14"/>`)
            .join("") +
          `<path class="cdthread" d="M68 6V44"/><path class="cdarrow cdfine" d="${ribs}"/>` +
          `<path class="cdarrow" style="stroke-width:1.6" d="M50 56Q68 ${slN(44 + v.pull * 0.9)} 86 56"/>` +
          `<circle class="cdc cdoff" cx="103" cy="40" r="11"/><circle class="slblu" cx="103" cy="40" r="4">${motionCalm() ? "" : `<animate attributeName="r" values="4;11;4" keyTimes="0;${slN(v.inn / T)};1" dur="${T}s" repeatCount="indefinite"/>`}</circle>` +
          slLab(26, 72, "bottle model") +
          slLab(68, 72, "your chest") +
          slLab(103, 60, "breathe along"),
        say: `${v.pull ? `Diaphragm pulled down ${v.pull} of 10: the space inside gets bigger, air flows in through the windpipe and the lungs fill, and the ribs swing up and out like the handles of a bucket.` : "The diaphragm is relaxed and the lungs are small. Pull it down."} Ring: in for ${v.inn} s, out for ${v.out} s, about ${slN(60 / T)} breaths a minute. Stop if you feel dizzy.`,
      };
    },
  },
});

// a medicine trial: a coin sorts everyone into the medicine group or the look-alike group, and each person gets better
// or not by chance; half of people get better anyway, and the medicine raises that chance by how much it truly helps
const SLTRIAL = { odds: [0.5, 0.6, 0.75], help: ["nothing", "a little", "a lot"] };
function slTrialRun(n, eff) {
  const group = [[], []];
  for (let i = 0; i < 2 * n; i++) {
    const g = Math.random() < 0.5 ? 0 : 1;
    group[g].push(Math.random() < SLTRIAL.odds[g ? 0 : eff]);
  }
  return group;
}
const slBetter = (g) => g.filter(Boolean).length;
const slPercent = (g) => (g.length ? (100 * slBetter(g)) / g.length : 0);
Object.assign(MOBTN, {
  trial: {
    start: () => ({ n: 10, eff: 1, last: null, runs: [] }),
    keys: () => [
      ["n10", "10 a group"],
      ["n100", "100 a group"],
      ["n1000", "1,000 a group"],
      ["e0", "No help"],
      ["e1", "Helps a little"],
      ["e2", "Helps a lot"],
      ["run", "Run once"],
      ["run20", "Run 20 times"],
    ],
    act(p, st, d) {
      if (d[0] === "n") return { ...st, n: +d.slice(1), last: null, runs: [] };
      if (d[0] === "e") return { ...st, eff: +d[1], last: null, runs: [] };
      const made = Array.from({ length: d === "run" ? 1 : 20 }, () => slTrialRun(st.n, st.eff));
      return {
        ...st,
        last: made.at(-1).map((g) => (st.n > 100 ? g.length && [slBetter(g), g.length] : g)),
        runs: [...st.runs, ...made.map(([m, l]) => +(slPercent(m) - slPercent(l)).toFixed(1))].slice(-80),
      };
    },
    draw(p, st) {
      const per = (g) => (st.n > 100 ? (g[1] ? (100 * g[0]) / g[1] : 0) : slPercent(g)),
        size = (g) => (st.n > 100 ? g[1] : g.length),
        got = (g) => (st.n > 100 ? g[0] : slBetter(g)),
        panel = (g, x0) => {
          let s = "";
          if (st.n > 100) s += slRect(x0, 20, 52, 8, "cdc cdoff") + slRect(x0, 20, (52 * per(g)) / 100, 8, "slgrn");
          else {
            const cell = size(g) <= 20 ? 6 : 3.2,
              cols = Math.floor(52 / cell);
            g.forEach((ok, i) => {
              s += slDot(
                x0 + cell / 2 + (i % cols) * cell,
                14 + cell / 2 + Math.floor(i / cols) * cell,
                cell * 0.36,
                ok ? "slgrn" : "cdc cdoff",
              );
            });
          }
          return s + slLab(x0 + 26, 46, `${got(g).toLocaleString("en-IN")} of ${size(g).toLocaleString("en-IN")}`);
        };
      let s = "";
      if (st.last)
        s += slLab(30, 8, "medicine") + slLab(90, 8, "look-alike") + panel(st.last[0], 4) + panel(st.last[1], 64);
      else s += slLab(60, 30, "a coin sorts the people into two groups");
      s += `<path class="cdthread" d="M5 62H115"/><path class="cdarrow cdfine" d="M60 54V70"/>`;
      st.runs.forEach((gap, i) => {
        s += slDot(
          slLimit(60 + gap * 1.1, 4, 116),
          58 + slSeed(i + 7) * 8,
          1.5,
          i === st.runs.length - 1 ? "cdgoal" : "cdf",
        );
      });
      s += slLab(5, 77, "← look-alike ahead", "start") + slLab(115, 77, "medicine ahead →", "end");
      const gap = st.runs.at(-1),
        worse = st.runs.filter((x) => x <= 0).length;
      return {
        svg: s,
        say: st.last
          ? `${st.n.toLocaleString("en-IN")} a group, and the medicine truly helps ${SLTRIAL.help[st.eff]}. Last run: medicine ${slN(per(st.last[0]))}% better, look-alike ${slN(per(st.last[1]))}% better, a gap of ${slN(Math.abs(gap))} points ${gap > 0 ? "for the medicine" : gap < 0 ? "for the look-alike" : "(none)"}. In ${slPlural(st.runs.length, "run")} the gap went from ${slN(Math.min(...st.runs))} to ${slN(Math.max(...st.runs))}, and the look-alike group did as well or better ${slPlural(worse, "time")}.`
          : `Pick how many people are in each group and how much the medicine truly helps (${SLTRIAL.help[st.eff]} now, for ${st.n.toLocaleString("en-IN")} a group). Half of people get better anyway. Then run the trial.`,
      };
    },
  },
});

// a plant that is bitten: a glow (the signal) runs along the veins and the stem to each other leaf, about a millimetre a
// second, and each leaf it reaches switches its defences on. The picture is played faster and counts the plant's seconds.
const SLLEAF = [
    { y: 62, d: -1, stalk: 8, blade: 20 },
    { y: 52, d: 1, stalk: 10, blade: 22 },
    { y: 40, d: -1, stalk: 12, blade: 22 },
    { y: 30, d: 1, stalk: 8, blade: 20 },
    { y: 20, d: -1, stalk: 7, blade: 18 },
  ],
  SLMM = 1.6, // millimetres in one unit of the drawing: the plant is about 10 cm tall
  SLSPEED = 10; // how many times faster than real time the picture plays
const slLeafAt = (L) => {
  const px = 60 + L.d * L.stalk,
    py = L.y - 4;
  return { px, py, tx: px + L.d * L.blade, ty: py - 3 };
};
Object.assign(MOBTN, {
  sense: {
    start: () => ({ bite: -1 }),
    keys: () => [["again", "Play again"]],
    act: (p, st, d) => (d[0] === "b" ? { bite: +d.slice(1) } : st),
    draw(p, st) {
      const calm = motionCalm(),
        at = (j) => slLeafAt(SLLEAF[j]),
        blade = (j, cls, more = "") => {
          const g = at(j),
            mx = (g.px + g.tx) / 2,
            my = (g.py + g.ty) / 2;
          return `<path class="${cls}" ${more} d="M${g.px} ${g.py}Q${mx} ${my - 4.5} ${g.tx} ${g.ty}Q${mx} ${my + 4.5} ${g.px} ${g.py}Z"/>`;
        },
        // seconds for the signal from the bitten leaf to leaf j: along its blade, its stalk, up or down the stem, and out
        secs = (j) => {
          const a = SLLEAF[st.bite],
            b = SLLEAF[j];
          return Math.round((a.blade / 2 + a.stalk + Math.abs(a.y - b.y) + b.stalk) * SLMM);
        },
        route = (j) => {
          const a = at(st.bite),
            b = at(j);
          return `M${slN((a.px + a.tx) / 2)} ${slN((a.py + a.ty) / 2)}L${a.px} ${a.py}L60 ${SLLEAF[st.bite].y}L60 ${SLLEAF[j].y}L${b.px} ${b.py}`;
        },
        order = SLLEAF.map((_, j) => j).filter((j) => j !== st.bite);
      let s = slRect(0, 74, 120, 6, "slsoil") + `<path class="slstem" style="stroke-width:2.2" d="M60 74V16"/>`;
      SLLEAF.forEach((L, j) => {
        s += `<path class="slstem" d="M60 ${L.y}L${at(j).px} ${at(j).py}"/>`;
      });
      SLLEAF.forEach((_, j) => {
        s += blade(
          j,
          "slgrn",
          `style="opacity:.55" stroke="transparent" stroke-width="7" data-act="mogo" data-do="b${j}"`,
        );
      });
      if (st.bite < 0)
        return {
          svg: s,
          say: "A young plant, about 10 cm tall, with five leaves (leaf 1 is the lowest). Tap a leaf to bite it.",
        };
      const g = at(st.bite),
        total = Math.max(...order.map(secs)),
        stamp = (t) => `${slN(t / SLSPEED)}s`;
      s +=
        blade(st.bite, "slvio") +
        `<path class="cdx" d="M${slN((g.px + g.tx) / 2 - 2)} ${slN((g.py + g.ty) / 2 - 3)}l3.5 3l-3.5 3z"/>`;
      order.forEach((j) => {
        const t = secs(j),
          b = at(j);
        s += calm
          ? blade(j, "slvio")
          : `<path class="slglow" pathLength="100" stroke-dasharray="100" d="${route(j)}"><animate attributeName="stroke-dashoffset" from="100" to="0" dur="${stamp(t)}" fill="freeze"/></path>` +
            `<g visibility="hidden"><set attributeName="visibility" to="visible" begin="${stamp(t)}" fill="freeze"/>${blade(j, "slvio")}</g>` +
            `<circle class="slred1" cx="0" cy="0" r="1.8"><animateMotion path="${route(j)}" dur="${stamp(t)}" fill="freeze"/></circle>`;
        s += `<g visibility="hidden"><set attributeName="visibility" to="visible" begin="${calm ? "0s" : stamp(t)}" fill="freeze"/>${slLab(b.px + SLLEAF[j].d * (SLLEAF[j].blade / 2), b.py - 8, t + " s")}</g>`;
      });
      if (calm) s += slLab(116, 8, total + " s", "end");
      else
        for (let t = 0; t <= total; t += 5) {
          const last = t + 5 > total;
          s += `<g visibility="hidden"><set attributeName="visibility" to="visible" begin="${stamp(t)}" ${last ? 'fill="freeze"' : `end="${stamp(t + 5)}"`}/>${slLab(116, 8, (last ? total : t) + " s", "end")}</g>`;
        }
      return {
        svg: s,
        say: `Leaf ${st.bite + 1} was bitten. The signal travels about a millimetre a second along the veins and stem: ${[
          ...order,
        ]
          .sort((a, b) => secs(a) - secs(b))
          .map((j) => `leaf ${j + 1} at ${secs(j)} s`)
          .join(
            ", ",
          )}. Each leaf it reaches turns violet: its defences are on. The picture plays ${SLSPEED} times faster and the counter, top right, shows the plant's seconds.`,
      };
    },
  },
});

// roots in the soil: bacteria in the root lumps (nodules) take nitrogen from the air in the soil and make it usable;
// the plant sends them sugar. A slider for how many plants.
Object.assign(MOSIM, {
  roots: {
    sliders: (p) => [["plants", "Plants", p.plants || [1, 5, 2], ""]],
    draw(p, v) {
      const n = v.plants,
        xs = Array.from({ length: n }, (_, i) => (120 / n) * (i + 0.5));
      let s = slRect(0, 30, 120, 50, "slsoil") + `<path class="cdthread" d="M0 30H120"/>`;
      s += [0, 1, 2, 3, 4, 5, 6, 7]
        .map((i) => slDot(8 + i * 15 + (i % 3) * 3, 36 + slSeed(i) * 4, 1, "slblu"))
        .join("");
      xs.forEach((x, i) => {
        const w = Math.min(14, 120 / n / 2 - 2),
          nod = [
            [x - w * 0.8, 52],
            [x + w * 0.7, 56],
            [x - w * 0.2, 64],
          ];
        s += `<path class="slstem" d="M${slN(x)} 12V30"/>${slDot(x - 3, 20, 2.2, "slgrn")}${slDot(x + 3, 15, 2.2, "slgrn")}`;
        s += `<path class="slstem" style="stroke:var(--soil)" d="M${slN(x)} 30V46M${slN(x)} 36Q${slN(x - w * 0.5)} 44 ${slN(x - w * 0.8)} 52M${slN(x)} 38Q${slN(x + w * 0.4)} 48 ${slN(x + w * 0.7)} 56M${slN(x)} 46V64"/>`;
        nod.forEach(([nx, ny], k) => {
          const dur = 1.1 + 0.2 * ((i + k) % 3);
          s += `<circle class="slbrn" cx="${slN(nx)}" cy="${ny}" r="3.4">${motionCalm() ? "" : `<animate attributeName="r" values="3.2;4.2;3.2" dur="${slN(dur)}s" repeatCount="indefinite"/>`}</circle>`;
          const gate = `M${slN(nx)} 36L${slN(nx)} ${ny - 3}`;
          s += `<circle class="slblu" cx="0" cy="0" r="1.1">${slMove(gate, 2.2, -k * 0.7 - i * 0.3)}</circle>`;
          s += `<circle class="slvio" cx="0" cy="0" r="1.1">${slMove(`M${slN(nx)} ${ny - 3}L${slN(x)} ${ny - 6}L${slN(x)} 22`, 2.6, -k * 0.9 - i * 0.4)}</circle>`;
          s += `<circle class="slsun" cx="0" cy="0" r="1">${slMove(`M${slN(x)} 24L${slN(x)} ${ny - 7}L${slN(nx)} ${ny - 3}`, 3, -k * 1.1 - i * 0.5)}</circle>`;
        });
      });
      s += slLab(60, 77, "root lumps with bacteria");
      return {
        svg: s,
        say: `${slPlural(n, "plant")} with ${slPlural(3 * n, "root lump")} in all. Blue dots: nitrogen from the air in the soil goes into a lump. Violet dots: nitrogen in a form the plant can use comes out and goes up the plant. Yellow dots: sugar goes down from the plant to feed the bacteria. More plants with lumps means more usable nitrogen made.`,
      };
    },
  },
});

// a slope with bunds (small earth walls) that make tanks: rain runs down, 25 parts in 100 of what flows over a stretch of
// ground soak in, a tank holds what it can, and the rest goes on over its stone weir. A bund with no weir breaks when it
// is asked to hold too much, and then all that water runs on at once.
const SLSITES = [36, 66, 96],
  SLTANK = 14, // how much water one tank holds
  SLSTRIP = [32, 30, 30, 20]; // the width of the ground above the first bund, between bunds, and below the last
const slGround = (x) => 14 + (x - 4) * 0.5357;
function slTankRun(bunds, storm) {
  let flow = 0,
    soaked = 0,
    total = 0;
  const kept = [],
    broke = [],
    over = [];
  SLSTRIP.forEach((w, i) => {
    const rain = w * (storm ? 0.7 : 0.2);
    total += rain;
    const here = (flow + rain) * 0.75;
    soaked += (flow + rain) * 0.25;
    flow = here;
    if (i < 3) {
      const b = bunds[i],
        hold = b ? Math.min(flow, SLTANK) : 0,
        extra = b ? flow - hold : 0;
      kept.push(hold);
      broke.push(b === 1 && extra > 0 ? 1 : 0);
      over.push(b === 2 ? extra : 0);
      flow = broke[i] ? flow : b ? extra : flow;
      if (broke[i]) kept[i] = 0;
    }
  });
  return { kept, broke, over, soaked, total, ran: flow };
}
Object.assign(MOBTN, {
  tank: {
    start: () => ({ bunds: [0, 0, 0], rain: 0 }),
    keys: () => [
      ["light", "Light rain"],
      ["storm", "Big storm"],
    ],
    act(p, st, d) {
      if (d[0] === "t") return { bunds: st.bunds.map((b, i) => (i === +d[1] ? (b + 1) % 3 : b)), rain: 0 };
      return { ...st, rain: d === "light" ? 1 : 2 };
    },
    draw(p, st) {
      const r = st.rain ? slTankRun(st.bunds, st.rain === 2) : null,
        g = slGround;
      let s = `<path class="slsoil" d="M4 14L116 74V80H4Z"/><path class="cdarrow cdfine" d="M4 14L116 74"/>`;
      SLSITES.forEach((x, i) => {
        const b = st.bunds[i],
          yc = g(x) - 10,
          hit = `<rect fill="transparent" x="${x - 9}" y="${slN(yc - 4)}" width="18" height="${slN(g(x) - yc + 12)}" data-act="mogo" data-do="t${i}"/>`;
        if (!b) {
          s += `<circle class="cdc cdoff" cx="${x}" cy="${slN(g(x) - 3)}" r="3.4"/><path class="cdarrow cdfine" d="M${x - 1.6} ${slN(g(x) - 3)}h3.2M${x} ${slN(g(x) - 4.6)}v3.2"/>${hit}`;
          return;
        }
        if (r?.kept[i] > 0 || (r && !r.broke[i])) {
          const d = (r.kept[i] / SLTANK) * 7,
            pts = (q) => `${slN(x - q / 0.5357)},${slN(g(x) - q)} ${x},${slN(g(x) - q)} ${x},${slN(g(x))}`;
          s += `<polygon class="slwater" points="${pts(d)}">${motionCalm() ? "" : `<animate attributeName="points" from="${pts(0.01)}" to="${pts(d)}" dur="1.2s" begin="${slN(i * 1.2)}s" fill="both"/>`}</polygon>`;
        }
        if (r?.broke[i])
          s += `<path class="cdc" style="fill:var(--soil)" d="M${x - 5} ${slN(g(x - 5))}L${x - 1} ${slN(g(x) - 2)}L${x + 1} ${slN(g(x) - 1)}L${x + 5} ${slN(g(x + 5))}Z"/><path class="cdbad" style="stroke-width:1.2" d="M${x - 3} ${slN(yc + 3)}l2 -3l2 3l2 -3l2 3"/>`;
        else
          s += `<path class="cdc" style="fill:var(--soil)" d="M${x - 6} ${slN(g(x - 6))}L${x - 3} ${slN(yc)}${b === 2 ? `L${x - 1.5} ${slN(yc + 2.5)}L${x + 1.5} ${slN(yc + 2.5)}` : ""}L${x + 3} ${slN(yc)}L${x + 6} ${slN(g(x + 6))}Z"/>`;
        s += hit;
      });
      if (r) {
        s += [0, 1, 2, 3, 4, 5]
          .map((k) => {
            const x = 10 + k * 19;
            return `<path class="cdpath" style="stroke-width:1" d="M${x} 2l-2 5">${motionCalm() ? "" : `<animateTransform attributeName="transform" type="translate" from="0 0" to="-3 ${slN(g(x) - 6)}" dur="${r ? 1.4 : 0}s" begin="${slN(-k * 0.23)}s" repeatCount="indefinite"/>`}</path>`;
          })
          .join("");
        const lanes = [
          [4, 36, 1],
          [36, 66, r.kept[0] ? r.over[0] : 1],
          [66, 96, r.kept[1] ? r.over[1] : 1],
          [96, 116, r.kept[2] ? r.over[2] : 1],
        ];
        if (!motionCalm())
          lanes.forEach(([a, b, f], k) => {
            if (f <= 0.5) return;
            const p0 = `M${a} ${slN(g(a) - 2)}L${b} ${slN(g(b) - 2)}`;
            s += [0, 1, 2]
              .map((j) => `<circle class="slblu" cx="0" cy="0" r="1.3">${slMove(p0, 2.2, -j * 0.73)}</circle>`)
              .join("");
          });
        const ran = Math.round(r.total) - Math.round(r.kept.reduce((a, b) => a + b, 0)) - Math.round(r.soaked);
        s +=
          slLab(4, 56, `caught ${Math.round(r.kept.reduce((a, b) => a + b, 0))}`, "start") +
          slLab(4, 65, `soaked in ${Math.round(r.soaked)}`, "start") +
          slLab(4, 74, `ran off ${ran}`, "start");
      }
      const count = st.bunds.filter(Boolean).length,
        nobund = st.bunds.some((b) => b === 1);
      return {
        svg: s,
        say: r
          ? `${st.rain === 2 ? "A big storm" : "Light rain"} dropped ${Math.round(r.total)} parts of water on the slope. Tanks caught ${Math.round(r.kept.reduce((a, b) => a + b, 0))}, the ground soaked in ${Math.round(r.soaked)}, and ${Math.round(r.total) - Math.round(r.kept.reduce((a, b) => a + b, 0)) - Math.round(r.soaked)} ran off the bottom.${r.broke.some(Boolean) ? ` ${slPlural(r.broke.filter(Boolean).length, "bund")} with no stone weir broke: all the water behind ${r.broke.filter(Boolean).length > 1 ? "them" : "it"} rushed on.` : ""}${r.over.some((x) => x > 0) ? " Water that a tank could not hold spilled over its stone weir to the next." : ""}`
          : count
            ? `${slPlural(count, "bund")} on the slope. Tap a bund to change it: plain, with a stone weir (a low notch where extra water spills), or none. Then press a rain button.${nobund ? " A plain bund is cheaper, but it cannot let extra water go." : ""}`
            : "A slope with no bunds. Tap a plus to build a bund and make a tank above it, tap again to add a stone weir. Then press a rain button.",
      };
    },
  },
});
