/* Moving pictures for the making, mind, games and craft journeys (kinds are written up in
   app/content/wishdocs/making.md). Same rules as 12-motion.js: a MOSIM picture is drawn from its sliders, a MOBTN
   picture from a small state a button or a tap changes (ACT.mogo). Nothing moves for a child who asks for less motion. */
// run something a little later on the button picture of kind k (a picture cannot keep a timer itself)
function simLater(k, ms, f) {
  setTimeout(() => {
    const el = document.querySelector(`.mobtn[data-p*='"k":"${k}"']`),
      next = el && f(JSON.parse(el.dataset.s));
    if (next) {
      el.dataset.s = JSON.stringify(next);
      motionButtonsPaint(el);
    }
  }, ms);
}
// the squares of a board: [x, y] to the name a chess player uses
const SIM_THROUGH = 'style="pointer-events:none"'; // marks on a tappable picture that let the tap through to the square
const simSquare = (x, y) => "abcdefgh"[x] + (y + 1);
const simSecs = (ms) => (ms / 1000).toFixed(3);
const simAvg = (xs) => xs.reduce((a, b) => a + b, 0) / (xs.length || 1);
const simShuffle = (xs) => {
  const a = [...xs];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
};
// words in a picture: 13 px on the screen, or a size (1 to 8, small to big) of the type scale; a tap goes through them
const SIM_FS = [0, "simfs1", "simfs1", "simfs2", "simfs2", "simfs2", "simfs3", "simfs4", "simfs5"];
const simText = (x, y, w, size = 0, tap = false) =>
  `<text class="cdlab${size ? " " + SIM_FS[size] : ""}" ${size ? (tap ? "" : 'style="pointer-events:none"') : `data-fit="1"${tap ? "" : ' style="pointer-events:none"'}`} x="${x}" y="${y}" text-anchor="middle">${esc(w)}</text>`;
// a tappable square of a button picture: it sends data-do to the picture (see-through when it has no class)
const simTap = (what, x, y, w, h, cls = "") =>
  `<rect ${cls ? `class="${cls}"` : 'fill="transparent"'} data-act="mogo" data-do="${what}" x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}"/>`;

// how a night of sleep goes for a typical adult: rounds of about 90 minutes, deep sleep early, dream sleep late
const NIGHT_DEEP = [40, 30, 20, 10, 5, 0];
const NIGHT_DREAM = [8, 12, 20, 25, 30, 35];
function nightStage(t) {
  const c = Math.min(5, Math.floor(t / 90)),
    u = t - c * 90;
  return u < 15 ? "light" : u < 15 + NIGHT_DEEP[c] ? "deep" : u < 90 - NIGHT_DREAM[c] ? "light" : "dream";
}
const NIGHT_LEVEL = { awake: 10, dream: 19, light: 29, deep: 38 };
const NIGHT_SAYS = {
  awake: "Awake. This stretch is cut from the night, so you are not asleep.",
  light: "Light sleep. Breathing is even, the eyes are still, and the brain's waves are medium in size.",
  deep: "Deep sleep. The eyes are still and the heart is slow. The brain's waves are large and slow, and the sleeper is very hard to wake.",
  dream:
    "Dream sleep. The eyes dart about under closed lids and most muscles are switched off. The brain's waves are small and fast, much like waking ones.",
};
const NIGHT_WAVE = { awake: [2.5, 5], light: [5, 12], deep: [9, 30], dream: [2.5, 5.5] };
const simClock = (m) => `${Math.floor(m / 60)} h ${String(m % 60).padStart(2, "0")} min`;

// the colour words for the clashing-colours test, in each script a family may read (red, blue, green, black)
const SIM_INKS = [
  ["Red", "🔴", "var(--gum)"],
  ["Blue", "🔵", "var(--sky)"],
  ["Green", "🟢", "var(--forest)"],
  ["Black", "⚫", "var(--ink)"],
];
const SIM_WORDS = [
  ["English", ["RED", "BLUE", "GREEN", "BLACK"]],
  ["Hindi", ["लाल", "नीला", "हरा", "काला"]],
  ["Tamil", ["சிவப்பு", "நீலம்", "பச்சை", "கருப்பு"]],
  ["Telugu", ["ఎరుపు", "నీలం", "ఆకుపచ్చ", "నలుపు"]],
  ["Kannada", ["ಕೆಂಪು", "ನೀಲಿ", "ಹಸಿರು", "ಕಪ್ಪು"]],
  ["Malayalam", ["ചുവപ്പ്", "നീല", "പച്ച", "കറുപ്പ്"]],
  ["Bengali", ["লাল", "নীল", "সবুজ", "কালো"]],
  ["Marathi", ["लाल", "निळा", "हिरवा", "काळा"]],
  ["Gujarati", ["લાલ", "વાદળી", "લીલો", "કાળો"]],
  ["Punjabi", ["ਲਾਲ", "ਨੀਲਾ", "ਹਰਾ", "ਕਾਲਾ"]],
];
// eight words, two of each colour: the ink matches the word, or (clash) is always another colour
const simWordList = (clash) =>
  simShuffle([0, 1, 2, 3, 0, 1, 2, 3]).map((w) => [w, clash ? (w + 1 + Math.floor(Math.random() * 3)) % 4 : w]);

// a sliding-tile board of 16 places: the blank is 0
const TILES_DONE = [...Array(15).keys()].map((i) => i + 1).concat(0);
function tilesNear(t, i) {
  const b = t.indexOf(0),
    [bx, by, x, y] = [b % 4, (b / 4) | 0, i % 4, (i / 4) | 0];
  return Math.abs(bx - x) + Math.abs(by - y) === 1;
}
function tilesScramble() {
  let t = [...TILES_DONE],
    last = -1;
  for (let k = 0; k < 80 || t.every((v, i) => v === TILES_DONE[i]); k++) {
    const b = t.indexOf(0),
      options = [...Array(16).keys()].filter((i) => tilesNear(t, i) && i !== last);
    last = b;
    const i = options[Math.floor(Math.random() * options.length)];
    [t[b], t[i]] = [t[i], t[b]];
  }
  return t;
}

Object.assign(MOSIM, {
  // one night of sleep as a line stepping through awake, dream, light and deep sleep, with a marker to slide along it
  night: {
    sliders: () => [
      ["t", "Time since falling asleep", [0, 539, 0], " min"],
      ["s", "Minutes cut off the start", [0, 240, 0], ""],
      ["e", "Minutes cut off the end", [0, 240, 0], ""],
    ],
    draw(p, v) {
      const x = (m) => 26 + (m * 90) / 540,
        end = 540 - v.e,
        stage = (m) => (m < v.s || m >= end ? "awake" : nightStage(m)),
        mins = (what, from, to) => {
          let n = 0;
          for (let m = from; m < to; m++) n += nightStage(m) === what;
          return n;
        },
        lost = (what) => mins(what, 0, v.s) + mins(what, end, 540),
        at = (m) => NIGHT_LEVEL[stage(Math.min(m, 539))],
        turns = [...Array(541).keys()].filter((m) => m === 0 || m === 540 || stage(m) !== stage(m - 1)),
        line = `M26 ${at(0)}${turns
          .slice(1)
          .map((m) => `H${x(m).toFixed(1)}V${at(m)}`)
          .join("")}`,
        now = stage(v.t),
        [amp, wl] = NIGHT_WAVE[now],
        wave = `M${Array.from({ length: Math.ceil(68 + wl) + 1 }, (_, i) => `${i} ${(10 - amp * Math.sin((2 * Math.PI * i) / wl)).toFixed(1)}`).join("L")}`,
        calm = motionCalm(),
        open = now === "awake",
        dart = now === "dream" && !calm,
        eye = (cx) =>
          open
            ? `<circle class="cdx" cx="${cx}" cy="64" r="1.6"/>`
            : `<path class="cdthread" d="M${cx - 2.6} 64Q${cx} 66.4 ${cx + 2.6} 64"/>${now === "dream" ? `<circle class="cdf" cx="${cx}" cy="64.6" r="1.1">${dart ? `<animate attributeName="cx" values="${cx - 1.4};${cx + 1.4};${cx - 1.4}" dur=".7s" repeatCount="indefinite"/>` : ""}</circle>` : ""}`;
      return {
        svg:
          Object.entries(NIGHT_LEVEL)
            .map(([name, y]) => `<text class="cdlab" data-fit="1" x="23" y="${y + 2}" text-anchor="end">${name}</text>`)
            .join("") +
          `<path class="cdc cdoff" d="M26 44H116"/>` +
          (v.s ? `<rect class="cdband" x="26" y="6" width="${(x(v.s) - 26).toFixed(1)}" height="38"/>` : "") +
          (v.e
            ? `<rect class="cdband" x="${x(end).toFixed(1)}" y="6" width="${(116 - x(end)).toFixed(1)}" height="38"/>`
            : "") +
          `<path class="cdpath" style="stroke-width:1.6" d="${line}"/>` +
          `<path class="cdthread" d="M${x(v.t).toFixed(1)} 6V44"/><circle class="cdgoal" cx="${x(v.t).toFixed(1)}" cy="${NIGHT_LEVEL[now]}" r="3"/>` +
          `<circle class="cdc" cx="22" cy="65" r="12"/>${eye(17)}${eye(27)}<path class="cdthread" d="M18.5 71Q22 72.6 25.5 71"/>` +
          simText(80, 51, "the brain's waves") +
          `<svg x="46" y="54" width="68" height="20" viewBox="0 0 68 20" overflow="hidden"><path class="cdpath" d="${wave}">${calm ? "" : `<animateTransform attributeName="transform" type="translate" from="0 0" to="${-wl} 0" dur="${(wl / 6).toFixed(2)}s" repeatCount="indefinite"/>`}</path></svg>`,
        say:
          `${simClock(v.t)} into the night. ${NIGHT_SAYS[now]} ` +
          `${v.s || v.e ? `Cut out: ${lost("deep")} min of deep sleep and ${lost("dream")} min of dream sleep (of ${mins("deep", 0, 540)} and ${mins("dream", 0, 540)} in the whole night).` : "Slide the two cuts to see what each end of the night holds."}`,
      };
    },
  },
  // two small soft lights that glow in turn: a short gap looks like both at once, a middle one like one light moving
  phi: {
    sliders: (p) => [["gap", p.label || "Gap in thousandths of a second", p.gap || [10, 300, 200], ""]],
    draw(p, v) {
      const T = 100 + v.gap + 100 + 900,
        glow = (start) => {
          const t = (m) => (m / T).toFixed(4),
            keys = start
              ? `0;${t(start)};${t(start + 30)};${t(start + 70)};${t(start + 100)};1`
              : `0;${t(30)};${t(70)};${t(100)};1`;
          return `<animate attributeName="opacity" values="${start ? "0;0;.9;.9;0;0" : "0;.9;.9;0;0"}" keyTimes="${keys}" dur="${T}ms" repeatCount="indefinite"/>`;
        },
        lamp = (cx, start) =>
          `<circle class="cdc cdoff" cx="${cx}" cy="34" r="3"/><circle fill="url(#phiglow)" cx="${cx}" cy="34" r="9" opacity="${motionCalm() ? 0.9 : 0}">${motionCalm() ? "" : glow(start)}</circle>`,
        says = (p.show || []).find((s) => v.gap >= s.at[0] && v.gap <= s.at[1]);
      return {
        svg:
          `<defs><radialGradient id="phiglow"><stop offset="0" style="stop-color:var(--sun)"/><stop offset="1" style="stop-color:var(--sun);stop-opacity:0"/></radialGradient></defs>` +
          lamp(36, 0) +
          lamp(84, 100 + v.gap) +
          simText(60, 64, "Skip this one if flickering lights make you unwell."),
        say: `${v.gap} thousandths of a second between the glows${says ? ": " + says.say : ""}${motionCalm() ? " (Movement is switched off on your device, so both lights stay lit here.)" : ""}`,
      };
    },
  },
});

Object.assign(MOBTN, {
  // a dot that changes colour after a random wait: tap it as soon as it does, and see the last five times
  reaction: {
    start: () => ({ ph: "idle", tries: [] }),
    keys: () => [["go", "Start"]],
    act(p, st, d) {
      if (d === "go" && (st.ph === "wait" || st.ph === "go")) return st;
      if (d === "go") {
        const id = Math.random();
        simLater("reaction", 2000 + Math.random() * 4000, (s) =>
          s.id === id && s.ph === "wait" ? { ...s, ph: "go", t0: performance.now() } : null,
        );
        return { ph: "wait", id, tries: st.tries };
      }
      if (st.ph === "wait") return { ph: "early", tries: st.tries };
      if (st.ph !== "go") return st;
      const ms = Math.round(performance.now() - st.t0);
      return { ph: "done", tries: [...st.tries, ms].slice(-5) };
    },
    draw(p, st) {
      const top = Math.max(500, ...st.tries),
        bars = st.tries
          .map(
            (ms, i) =>
              `<rect class="cdf" x="${68 + i * 10}" y="${(70 - (ms / top) * 56).toFixed(1)}" width="8" height="${((ms / top) * 56).toFixed(1)}"/>`,
          )
          .join(""),
        avg = simAvg(st.tries),
        mean = st.tries.length
          ? `<path class="cdbad" d="M66 ${(70 - (avg / top) * 56).toFixed(1)}H118" style="stroke-width:1"/>`
          : "",
        label = { idle: "Ready", wait: "Wait…", go: "TAP!", early: "Too early", done: simSecs(st.tries.at(-1)) }[st.ph],
        tail = st.tries.length
          ? ` Last ${st.tries.length}: ${st.tries.map(simSecs).join(", ")} s. Average ${(avg / 1000).toFixed(3)} s.`
          : "";
      return {
        svg: `<circle class="${st.ph === "go" ? "cdgoal" : st.ph === "wait" ? "cdf" : "cdc cdoff"}" data-act="mogo" data-do="tap" cx="34" cy="40" r="28"/>${simText(34, 44, label, 3)}<path class="cdc" d="M66 70H118"/>${bars}${mean}`,
        say:
          {
            idle: "Press Start. After a wait of 2 to 6 seconds the dot changes colour. Tap it the moment it does.",
            wait: "Wait for the colour to change. Tapping now would be too early.",
            go: "Now!",
            early: "Too early: the dot had not changed yet. Press Start to try again.",
            done: `${simSecs(st.tries.at(-1))} seconds, that is ${st.tries.at(-1)} thousandths.`,
          }[st.ph] + tail,
      };
    },
  },
  // colour words one at a time, the ink matching the word or clashing with it: tap the colour of the ink, and see the
  // average time for each kind side by side
  stroop: {
    start() {
      const want = (S.parent?.langs || "").toLowerCase(),
        own = SIM_WORDS.findIndex(([n], i) => i && want.includes(n.toLowerCase()));
      return { lang: Math.max(own, 0), ph: "idle", i: 0, A: [], B: [], slips: [0, 0], note: "" };
    },
    keys: () => [["go", "Start"], ...SIM_INKS.map(([n, e], i) => ["c" + i, e + " " + n]), ["lang", "Change words"]],
    act(p, st, d) {
      const run = st.ph === "a" || st.ph === "b";
      if (d === "lang") return run ? st : { ...st, lang: (st.lang + 1) % SIM_WORDS.length, ph: "idle", A: [], B: [] };
      if (d === "go")
        return run
          ? st
          : st.ph === "mid"
            ? { ...st, ph: "b", i: 0, list: simWordList(true), t0: Date.now(), note: "" }
            : { ...st, ph: "a", i: 0, list: simWordList(false), t0: Date.now(), A: [], B: [], slips: [0, 0], note: "" };
      if (!run) return st;
      const k = +d.slice(1),
        [, ink] = st.list[st.i],
        ms = Date.now() - st.t0,
        which = st.ph === "a" ? 0 : 1,
        times = [st.A, st.B][which].concat(ms),
        slips = st.slips.map((n, j) => n + (j === which && k !== ink)),
        note = k === ink ? "Right." : `That ink was ${SIM_INKS[ink][0].toLowerCase()}.`,
        more = st.i + 1 < st.list.length;
      return {
        ...st,
        [which ? "B" : "A"]: times,
        slips,
        note,
        i: more ? st.i + 1 : 0,
        ph: more ? st.ph : which ? "done" : "mid",
        t0: Date.now(),
      };
    },
    draw(p, st) {
      const [name, words] = SIM_WORDS[st.lang],
        run = st.ph === "a" || st.ph === "b",
        [w, ink] = run ? st.list[st.i] : [0, 3],
        cost = simAvg(st.B) - simAvg(st.A),
        bar = (x, ms, cls, what) => {
          const h = Math.min(50, (ms / 1500) * 50);
          return `<rect class="${cls}" x="${x}" y="${(64 - h).toFixed(1)}" width="24" height="${h.toFixed(1)}"/>${simText(x + 12, 60 - h, (ms / 1000).toFixed(2) + " s")}${simText(x + 12, 76, what)}`;
        };
      return {
        svg: run
          ? `<text class="cdlab simfs4" x="60" y="46" text-anchor="middle" style="fill:${SIM_INKS[ink][2]}">${esc(words[w])}</text>` +
            Array.from(
              { length: 8 },
              (_, i) => `<circle class="${i < st.i ? "cdgoal" : "cdc cdoff"}" cx="${34 + i * 7.5}" cy="70" r="2.4"/>`,
            ).join("")
          : st.ph === "done"
            ? bar(26, simAvg(st.A), "cdf", "ink matches") + bar(70, simAvg(st.B), "cdgoal", "ink clashes")
            : simText(60, 44, st.ph === "mid" ? "List one done" : "Say the ink, not the word"),
        say:
          st.ph === "idle"
            ? `Words in ${name}. Press Start, then tap the colour of the ink, not the word. Eight words with matching ink come first, then eight where the ink clashes. “Change words” picks another script.`
            : run
              ? `List ${st.ph === "a" ? "one: the ink matches" : "two: the ink clashes"}. Word ${st.i + 1} of 8. ${st.note}`
              : st.ph === "mid"
                ? `List one: ${(simAvg(st.A) / 1000).toFixed(2)} s a word, ${st.slips[0]} slips. Press Start for list two, where the ink clashes with the word.`
                : `Words in ${name}. Ink matches: ${(simAvg(st.A) / 1000).toFixed(2)} s a word, ${st.slips[0]} slips. Ink clashes: ${(simAvg(st.B) / 1000).toFixed(2)} s a word, ${st.slips[1]} slips. The clash made each word ${Math.abs(cost / 1000).toFixed(2)} s ${cost < 0 ? "quicker" : "slower"} on average. Press Change words and Start to try another script.`,
      };
    },
  },
  // the 15 puzzle: tap a tile next to the gap to slide it. One board has 14 and 15 swapped, the other can be solved
  tiles: {
    start: () => ({ t: [...TILES_DONE.slice(0, 13), 15, 14, 0], n: 0, how: "swap" }),
    keys: () => [
      ["swap", "14 and 15 swapped"],
      ["fair", "A board you can solve"],
    ],
    act(p, st, d) {
      if (d === "swap") return MOBTN.tiles.start();
      if (d === "fair") return { t: tilesScramble(), n: 0, how: "fair" };
      const i = +d.slice(1);
      if (!tilesNear(st.t, i)) return st;
      const t = [...st.t],
        b = t.indexOf(0);
      [t[b], t[i]] = [t[i], t[b]];
      return { ...st, t, n: st.n + 1 };
    },
    draw(p, st) {
      const solved = st.t.every((v, i) => v === TILES_DONE[i]);
      return {
        svg: st.t
          .map((v, i) => {
            const [x, y] = [26 + (i % 4) * 17, 6 + ((i / 4) | 0) * 17];
            return (
              simTap("t" + i, x, y, 16, 16, v ? (v === TILES_DONE[i] ? "cdgoal" : "cdc") : "cdc cdoff") +
              (v ? simText(x + 8, y + 10.5, v) : "")
            );
          })
          .join(""),
        say: solved
          ? `Solved after ${st.n} slides!`
          : st.how === "swap"
            ? `Slides so far: ${st.n}. Only 14 and 15 are wrong, yet this board can never be solved, however long you try. Gold tiles are in their places.`
            : `Slides so far: ${st.n}. The app made this board with its own slides from the solved one, so slides can always undo it. Gold tiles are in their places.`,
      };
    },
  },
});

// chess positions for the mate boards: pieces as { x, y, c: "w" | "b", t: "K" | "R" | "P" }, y counting up from rank 1
const CHESS_SETUPS = {
  ladder: "Kc1 Ra4 Rb1 kg5",
  backrow: "Kg1 Ra1 kg8 pf7 pg7 ph7",
};
const chessSetup = (how) =>
  CHESS_SETUPS[how].split(" ").map((s) => ({
    c: s[0] === s[0].toUpperCase() ? "w" : "b",
    t: s[0].toUpperCase(),
    x: "abcdefgh".indexOf(s[1]),
    y: +s[2] - 1,
  }));
const CHESS_LINES = [
  [1, 0],
  [-1, 0],
  [0, 1],
  [0, -1],
];
const CHESS_STEPS = [...CHESS_LINES, [1, 1], [1, -1], [-1, 1], [-1, -1]];
const chessIn = (x, y) => x >= 0 && y >= 0 && x < 8 && y < 8;
const chessAt = (ps, x, y) => ps.find((q) => q.x === x && q.y === y);
// the squares each rook can slide to (stopping at a piece, which it may take unless it is the king)
function chessSlides(ps, q) {
  const out = [];
  CHESS_LINES.forEach(([dx, dy]) => {
    for (let x = q.x + dx, y = q.y + dy; chessIn(x, y); x += dx, y += dy) {
      const o = chessAt(ps, x, y);
      if (o) {
        if (o.c !== q.c && o.t !== "K") out.push([x, y]);
        break;
      }
      out.push([x, y]);
    }
  });
  return out;
}
// every square the pieces of one colour attack or guard
function chessAttacked(ps, by) {
  const set = new Set();
  ps.filter((q) => q.c === by).forEach((q) => {
    if (q.t === "K") CHESS_STEPS.forEach(([dx, dy]) => set.add(q.x + dx + "," + (q.y + dy)));
    if (q.t === "P") [-1, 1].forEach((dx) => set.add(q.x + dx + "," + (q.y + (by === "b" ? -1 : 1))));
    if (q.t === "R")
      CHESS_LINES.forEach(([dx, dy]) => {
        for (let x = q.x + dx, y = q.y + dy; chessIn(x, y); x += dx, y += dy) {
          set.add(x + "," + y);
          if (chessAt(ps, x, y)) break;
        }
      });
  });
  return set;
}
const chessInCheck = (ps, c) => {
  const k = ps.find((q) => q.c === c && q.t === "K");
  return chessAttacked(ps, c === "w" ? "b" : "w").has(k.x + "," + k.y);
};
const chessMove = (ps, q, x, y) =>
  ps.filter((o) => !(o.x === x && o.y === y)).map((o) => (o === q ? { ...o, x, y } : o));
// Black's legal moves: [piece, x, y]
function chessBlackMoves(ps) {
  const out = [];
  ps.filter((q) => q.c === "b").forEach((q) => {
    const tos = [];
    if (q.t === "K") CHESS_STEPS.forEach(([dx, dy]) => tos.push([q.x + dx, q.y + dy]));
    if (q.t === "P") {
      tos.push([q.x, q.y - 1]);
      [-1, 1].forEach((dx) => tos.push([q.x + dx, q.y - 1]));
    }
    tos.forEach(([x, y]) => {
      const o = chessIn(x, y) && chessAt(ps, x, y),
        ok = q.t === "P" ? (x === q.x ? !o : o && o.c === "w") : !o || o.c === "w";
      if (chessIn(x, y) && ok && !chessInCheck(chessMove(ps, q, x, y), "b")) out.push([q, x, y]);
    });
  });
  return out;
}
// Black's answer: take a rook if he can; else run down the board; else push a pawn (a window for his king); else any king step
function chessReply(ps) {
  const moves = chessBlackMoves(ps),
    pick = (xs) => xs[Math.floor(Math.random() * xs.length)],
    lowest = (xs) => xs.filter(([, , y]) => y === Math.min(...xs.map(([, , v]) => v))),
    kings = moves.filter(([q]) => q.t === "K"),
    down = kings.filter(([q, , y]) => y < q.y),
    takes = moves.filter(([, x, y]) => chessAt(ps, x, y)),
    pawns = moves.filter(([q]) => q.t === "P");
  return pick(takes.length ? takes : down.length ? lowest(down) : pawns.length ? pawns : lowest(kings));
}

// squares of a knight's tour: where a knight on square i of an n by n board can hop
const tourHops = (n, i) =>
  [
    [1, 2],
    [2, 1],
    [-1, 2],
    [-2, 1],
    [1, -2],
    [2, -1],
    [-1, -2],
    [-2, -1],
  ]
    .map(([dx, dy]) => [(i % n) + dx, ((i / n) | 0) + dy])
    .filter(([x, y]) => x >= 0 && y >= 0 && x < n && y < n)
    .map(([x, y]) => y * n + x);

// the things for the tester: [name, what it is, how the bulb does: 1 glows, 0.4 faint glow, 0 dark]
const TESTER_ITEMS = [
  ["Coin", "A coin is metal.", 1],
  ["Spoon", "A steel spoon is metal.", 1],
  ["Key", "A key is metal.", 1],
  ["Rubber", "Rubber is an insulator.", 0],
  ["Comb", "A plastic comb is an insulator.", 0],
  ["Pencil", "The black middle of a pencil is graphite, not a metal, but it carries the flow too.", 1],
  ["Glass", "Glass is an insulator.", 0],
  ["Leaf", "A leaf blocks the flow.", 0],
  ["Cloth", "Dry cotton cloth is an insulator.", 0],
  ["Stick", "Dry wood is an insulator.", 0],
  ["Steel", "A steel utensil is metal.", 1],
  ["Paper", "Dry paper is an insulator.", 0],
  [
    "Water",
    "Plain water carries only a tiny flow, far too small to light this bulb (and it is not one of the twelve things).",
    0,
  ],
  [
    "Salt water",
    "Salt in water splits into tiny charged pieces that can drift, so it carries much better than plain water (it is not one of the twelve things). Real bulbs and cells differ: with one small cell the glow may be too faint to see.",
    0.4,
  ],
];

Object.assign(MOBTN, {
  // a few chess pieces on a board: tap a rook, then its square; Black's king answers for himself
  ladder: {
    start: (p) => ({ ps: chessSetup(p.setup || "ladder"), sel: null, note: "", hist: [], over: false, prev: null }),
    keys: () => [["back", "Take back"]],
    act(p, st, d) {
      if (d === "back") return st.hist.length ? { ...st.hist.at(-1), hist: st.hist.slice(0, -1) } : st;
      const [x, y] = d.slice(1).split(",").map(Number),
        here = chessAt(st.ps, x, y),
        q = st.sel && chessAt(st.ps, ...st.sel);
      if (st.over) return { ...st, note: "The game is over. Press Take back to try another move, or Start again." };
      if (here && here.c === "w" && here.t === "R") return { ...st, sel: [x, y], note: "" };
      if (!q) return { ...st, note: "Tap one of your rooks first." };
      if (!chessSlides(st.ps, q).some(([a, b]) => a === x && b === y))
        return { ...st, note: "A rook slides along a row or a column, as far as nothing is in the way." };
      const moved = chessMove(st.ps, q, x, y),
        check = chessInCheck(moved, "b"),
        name = `Rook to ${simSquare(x, y)}${check ? "+" : ""}`,
        kept = { ps: st.ps, sel: null, note: "", over: false, prev: st.prev },
        hist = [...st.hist, kept].slice(-12),
        reply = chessReply(moved);
      if (!reply)
        return {
          ps: moved,
          sel: null,
          hist,
          prev: null,
          over: true,
          note: check
            ? `${name}: checkmate! Every square beside the king is guarded or blocked, and nothing can take the rook or step in its way.`
            : `${name}: stalemate. The king is not in check but has no move, so the game is a draw. Take back and try again.`,
        };
      const [r, rx, ry] = reply,
        took = chessAt(moved, rx, ry),
        to = simSquare(rx, ry),
        story =
          r.t === "P"
            ? `That is not check, so Black pushed a pawn to ${to}. His king has a window now.`
            : check
              ? r.y > ry
                ? `Check, but nothing guards the row below him, so the king slipped down to ${to}. Take back and try the other rook.`
                : `Check! The king had to step to ${to}.`
              : `That is not check, so the king is free: he ${r.y > ry ? "ran down to" : "stepped to"} ${to}.`;
      return {
        ps: chessMove(moved, r, rx, ry),
        sel: null,
        hist,
        prev: r.t === "K" ? [r.x, r.y] : null,
        over: false,
        note: `${name}. ${story}${took ? " He took your rook!" : ""}`,
      };
    },
    draw(p, st) {
      const c = 9,
        at = (x, y) => [24 + x * c, 2 + (7 - y) * c],
        mid = (x, y) => at(x, y).map((v) => v + c / 2),
        q = st.sel && chessAt(st.ps, ...st.sel),
        goes = q ? chessSlides(st.ps, q) : [];
      return {
        svg:
          Array.from({ length: 64 }, (_, i) => {
            const [x, y] = [i % 8, (i / 8) | 0];
            return simTap(`q${x},${y}`, ...at(x, y), c, c, (x + y) % 2 ? "cdc" : "cdc cdoff");
          }).join("") +
          "abcdefgh"
            .split("")
            .map((f, i) => simText(mid(i, 0)[0], 80, f))
            .join("") +
          [1, 2, 3, 4, 5, 6, 7, 8].map((r) => simText(18, mid(0, r - 1)[1] + 2, r)).join("") +
          (st.prev
            ? `<circle class="cdthread" cx="${mid(...st.prev)[0]}" cy="${mid(...st.prev)[1]}" r="3.8" ${SIM_THROUGH}/>`
            : "") +
          (q
            ? `<rect class="cdhi" style="fill:none;pointer-events:none" x="${at(q.x, q.y)[0]}" y="${at(q.x, q.y)[1]}" width="${c}" height="${c}"/>`
            : "") +
          goes
            .map(([x, y]) => `<circle class="cdf" cx="${mid(x, y)[0]}" cy="${mid(x, y)[1]}" r="1.8" ${SIM_THROUGH}/>`)
            .join("") +
          st.ps
            .map((o) => {
              const [cx, cy] = mid(o.x, o.y);
              return `<circle class="${o.c === "w" ? "cdgoal" : "cdx"}" cx="${cx}" cy="${cy}" r="3.7" ${SIM_THROUGH}/><text class="cdlab simfs1" x="${cx}" y="${cy + 1.7}" text-anchor="middle" style="pointer-events:none;fill:${o.c === "w" ? "var(--ink)" : "var(--surface)"}">${o.t}</text>`;
            })
            .join(""),
        say: `${st.note || "Gold pieces are White: you. Dark pieces are Black. Tap a rook, then the square it should go to."}`,
      };
    },
  },
  // a knight's tour on a board of 5, 6 or 8 squares across: tap to hop; the glowing squares are the hops, with their onward hops
  tour: {
    start: () => ({ n: 5, path: [] }),
    keys: () => [
      ["n5", "5 × 5"],
      ["n6", "6 × 6"],
      ["n8", "8 × 8"],
      ["undo", "Undo"],
    ],
    act(p, st, d) {
      if (d === "undo") return { ...st, path: st.path.slice(0, -1) };
      if (d[0] === "n") return { n: +d.slice(1), path: [] };
      const [x, y] = d.slice(1).split(",").map(Number),
        i = y * st.n + x,
        last = st.path.at(-1);
      return st.path.includes(i) || (last !== undefined && !tourHops(st.n, last).includes(i))
        ? st
        : { ...st, path: [...st.path, i] };
    },
    draw(p, st) {
      const { n, path } = st,
        c = Math.min(13, 68 / n),
        x0 = 60 - (n * c) / 2,
        cur = path.at(-1),
        next = cur === undefined ? [] : tourHops(n, cur).filter((i) => !path.includes(i)),
        onward = (i) => tourHops(n, i).filter((j) => !path.includes(j) && j !== i).length,
        at = (i) => [x0 + (i % n) * c, 4 + ((i / n) | 0) * c],
        mid = (i) => at(i).map((v) => v + c / 2),
        sq = (i, cls) =>
          `<rect class="${cls}" x="${at(i)[0].toFixed(1)}" y="${at(i)[1].toFixed(1)}" width="${c.toFixed(1)}" height="${c.toFixed(1)}"`;
      return {
        svg:
          Array.from({ length: n * n }, (_, i) => {
            const [x, y] = [i % n, (i / n) | 0],
              cls = i === cur ? "cdgoal" : next.includes(i) ? "cdc cdhi" : (x + y) % 2 ? "cdc" : "cdc cdoff";
            return `${sq(i, cls)} data-act="mogo" data-do="c${x},${y}"/>`;
          }).join("") +
          path.map((i) => `${sq(i, "cdband")} ${SIM_THROUGH}/>`).join("") +
          (path.length > 1
            ? `<path class="cdthread" d="M${path
                .map((i) =>
                  mid(i)
                    .map((v) => v.toFixed(1))
                    .join(" "),
                )
                .join("L")}" ${SIM_THROUGH}/>`
            : "") +
          path.map((i, k) => simText(mid(i)[0], mid(i)[1] + 1.8, k + 1)).join("") +
          next.map((i) => simText(mid(i)[0], mid(i)[1] + 1.8, onward(i))).join(""),
        say: !path.length
          ? "Tap any square to put the knight down. Then tap a square it can hop to, until every square has a number."
          : path.length === n * n
            ? `A whole tour: all ${n * n} squares, each one once!`
            : next.length
              ? `Hop ${path.length} of ${n * n}. The knight can go to the ${next.length} square${next.length > 1 ? "s" : ""} with a red border. The number in ${next.length > 1 ? "each" : "it"} is how many hops would be left from there.`
              : `Stuck after ${path.length} hops: no new square to hop to. Press Undo and try another way.`,
      };
    },
  },
  // a loop with a bulb, a gap and a switch: put a thing in the gap and see whether the bulb glows
  tester: {
    start: () => ({ it: null, sw: 1, seen: [] }),
    keys: () => [...TESTER_ITEMS.map(([n], i) => ["i" + i, n]), ["gap", "Empty gap"], ["sw", "Switch"]],
    act(p, st, d) {
      if (d === "sw") return { ...st, sw: 1 - st.sw };
      if (d === "gap") return { ...st, it: null };
      const i = +d.slice(1);
      return { ...st, it: i, seen: st.seen.includes(i) ? st.seen : [...st.seen, i] };
    },
    draw(p, st) {
      const item = st.it === null ? null : TESTER_ITEMS[st.it],
        glow = st.sw && item ? item[2] : 0,
        main = st.seen.filter((i) => i < 12),
        carried = main.filter((i) => TESTER_ITEMS[i][2] === 1).length,
        loop = "M20 62V16H100V62H20Z",
        dots =
          glow && !motionCalm()
            ? Array.from(
                { length: 4 },
                (_, k) =>
                  `<circle class="cdf" r="1.8"><animateMotion path="${loop}" dur="${glow === 1 ? 3 : 8}s" begin="${-k * (glow === 1 ? 0.75 : 2)}s" repeatCount="indefinite"/></circle>`,
              ).join("")
            : "";
      return {
        svg:
          `<path class="cdarrow cdfine" d="M20 16H52M68 16H100M100 16V34M100 46V62M100 62H74M46 62H20M20 62V43M20 37V16"/>` +
          `<path class="cdx" d="M13 35.5H27V37H13ZM16.5 42H23.5V44.6H16.5Z"/>` +
          (glow
            ? `<circle class="cdgoal" cx="60" cy="16" r="14" style="opacity:${glow === 1 ? 0.55 : 0.25};stroke:none"/>`
            : "") +
          `<circle class="${glow ? "cdgoal" : "cdc"}" cx="60" cy="16" r="8"/><path class="cdarrow cdfine" d="M56 12L64 20M64 12L56 20"/>` +
          `<circle class="cdx" cx="46" cy="62" r="1.8"/><circle class="cdx" cx="74" cy="62" r="1.8"/>` +
          (item ? `<rect class="cdf" x="46" y="58.5" width="28" height="7" rx="2"/>` : "") +
          `<path class="cdarrow cdfine" d="M100 34L${st.sw ? "100 46" : "91 43"}"/><circle class="cdx" cx="100" cy="34" r="1.8"/><circle class="cdx" cx="100" cy="46" r="1.8"/>` +
          `<rect data-act="mogo" data-do="sw" fill="transparent" x="84" y="30" width="30" height="20"/>` +
          dots +
          simText(60, 77, item ? item[0] : "gap") +
          simText(60, 36, "bulb") +
          simText(104, 77, st.sw ? "switch closed" : "switch open"),
        say: `${item ? item[1] + " " : "The gap is empty, so the loop is not whole and the bulb is dark. "}${item && !st.sw ? "The switch is open, so the loop is not whole and the bulb is dark." : item ? `The bulb ${glow === 1 ? "glows" : glow ? "glows faintly" : "stays dark"}.` : ""}${main.length ? ` Tried so far, of the twelve: ${carried} carried the flow and ${main.length - carried} blocked it.` : ""}`,
      };
    },
  },
  // roads between the two ends of a cell: bulbs in series along a road, roads side by side; tap a bulb to take it out
  circuit: {
    start: () => ({ rows: [[1]] }),
    keys: () => [
      ["ser", "Add in series"],
      ["par", "Add a road in parallel"],
      ["less", "Take a road away"],
    ],
    act(p, st, d) {
      const rows = st.rows.map((r) => [...r]);
      if (d === "ser") rows[0].length < 3 && rows[0].push(1);
      else if (d === "par") rows.length < 3 && rows.push([1]);
      else if (d === "less") rows.length > 1 && rows.pop();
      else {
        const [r, i] = d.slice(1).split(",").map(Number);
        rows[r][i] = 1 - rows[r][i];
      }
      return { rows };
    },
    draw(p, st) {
      const R = st.rows.length,
        xs = { 1: [76], 2: [58, 94], 3: [46, 76, 106] }[R],
        flow = st.rows.map((r) => (r.every(Boolean) ? 1 / r.length : 0)),
        total = flow.reduce((a, b) => a + b, 0),
        bulb = (r, i) => {
          const n = st.rows[r].length,
            [cx, cy] = [xs[r], 14 + (54 * (i + 1)) / (n + 1)],
            b = flow[r] ** 2;
          return st.rows[r][i]
            ? (b
                ? `<circle class="cdgoal" cx="${cx}" cy="${cy}" r="9" style="opacity:${(b * 0.5).toFixed(2)};stroke:none" ${SIM_THROUGH}/>`
                : "") +
                `<circle class="${b ? "cdgoal" : "cdc"}" data-act="mogo" data-do="b${r},${i}" style="${b ? `opacity:${(0.15 + 0.85 * b).toFixed(2)}` : ""}" cx="${cx}" cy="${cy}" r="5.5"/>`
            : `<circle class="cdc cdoff" data-act="mogo" data-do="b${r},${i}" style="stroke-dasharray:2 1.5" cx="${cx}" cy="${cy}" r="5.5"/>`;
        },
        road = (r) => `M18 38V14H${xs[r]}V68H18V43`,
        arrows = xs
          .map((x, r) =>
            flow[r] ? `<path class="cdarrow cdfine" d="M${x - 3} 20L${x} 24L${x + 3} 20" ${SIM_THROUGH}/>` : "",
          )
          .join(""),
        dots = (r) =>
          flow[r] && !motionCalm()
            ? Array.from({ length: 5 }, (_, k) => {
                const dur = (103 + 2 * (xs[r] - 18)) / (40 * flow[r]);
                return `<circle class="cdf" r="1.7" ${SIM_THROUGH}><animateMotion path="${road(r)}" dur="${dur.toFixed(1)}s" begin="${(-(k * dur) / 5).toFixed(1)}s" repeatCount="indefinite"/></circle>`;
              }).join("")
            : "",
        says = [
          ...new Set(
            st.rows.map((r, i) =>
              !flow[i]
                ? "a road with a bulb out carries nothing"
                : r.length === 1
                  ? "a lone bulb on its road is as bright as a bulb alone"
                  : `${r.length} bulbs on one road share the push, each getting 1 part in ${r.length}: about ${Math.round(flow[i] ** 2 * 100)}% as bright`,
            ),
          ),
        ];
      return {
        svg:
          `<path class="cdarrow cdfine" d="M18 38V14H${xs.at(-1)}M18 43V68H${xs.at(-1)}${xs.map((x) => `M${x} 14V68`).join("")}"/>` +
          `<path class="cdx" d="M10 37.5H26V39H10ZM14 42H22V44H14Z"/>` +
          st.rows.flatMap((r, ri) => r.map((_, i) => bulb(ri, i))).join("") +
          arrows +
          st.rows.map((_, r) => dots(r)).join("") +
          simText(18, 78, "cell"),
        say: total
          ? `${R} ${R === 1 ? "road" : "roads"}: ${says.join("; ")}. The cell sends ${+total.toFixed(2)} times the flow of one bulb alone. Tap a bulb to take it out; tap the gap to put it back.`
          : "Every road has a bulb out, so no flow goes anywhere and every bulb is dark. Tap a gap to put a bulb back. This is a simple picture: a real bulb changes as it heats.",
      };
    },
  },
});

// kho-kho seen from above: eight sitters in the lane (each faces the side away from her neighbours' side), a chaser on
// one side, a runner. A square is [slot along the lane 0..7, side 0 (up the page) or 1 (down)].
const khoFacing = (j) => j % 2;
function khoReach(c) {
  const out = [];
  (c.dir ? [c.dir] : [-1, 1]).forEach((d) => c.k + d >= 0 && c.k + d < 8 && out.push([c.k + d, c.side]));
  khoSitters(c).forEach((j) => out.push([j, khoFacing(j)]));
  return out;
}
// the sitters whose backs are to the chaser and who are close enough to touch
const khoSitters = (c) =>
  [c.k, c.k + (c.dir || 1), ...(c.dir ? [] : [c.k - 1])].filter((j) => j >= 0 && j < 8 && khoFacing(j) !== c.side);
function khoRunner(c, r) {
  const free = [-1, 0, 1].flatMap((d) => [0, 1].map((side) => [r[0] + d, side])).filter(([k]) => k >= 0 && k < 8),
    open = free.filter(([k, side]) => !(k === c.k && side === c.side)),
    safe = open.filter(([k, side]) => !khoReach(c).some(([a, b]) => a === k && b === side)),
    pool = safe.length ? safe : open;
  return pool[Math.floor(Math.random() * pool.length)];
}
Object.assign(MOBTN, {
  chain: {
    start: () => ({ c: { k: 0, side: 0, dir: 0 }, r: [5, 1], khos: 0, runs: 0, note: "", over: false }),
    keys: () => [
      ["go-1", "Run ←"],
      ["go1", "Run →"],
    ],
    act(p, st, d) {
      if (st.over) return { ...st, note: "She touched the runner. Press Start again to play another." };
      let c = st.c,
        khos = st.khos,
        runs = st.runs,
        note = "";
      if (d.startsWith("go")) {
        const dir = +d.slice(2);
        if (c.dir && c.dir !== dir)
          return {
            ...st,
            note: "No turning back! Once she has set off she can only go on the same way, or give a kho.",
          };
        const k = c.k + dir;
        c = k < 0 || k > 7 ? { k: c.k, side: 1 - c.side, dir: 0 } : { k, side: c.side, dir };
        note = k < 0 || k > 7 ? "She went round the pole to the other side, and may set off back." : "";
        runs++;
      } else if (d[0] === "x") {
        return {
          ...st,
          note: +d.slice(1) === c.side ? "" : "No crossing the lane! Only a kho can change her side.",
        };
      } else {
        const j = +d.slice(1);
        if (khoFacing(j) === c.side)
          return {
            ...st,
            note: "That sitter faces her: a kho is given from behind, to a sitter with her back to the chaser.",
          };
        if (c.dir && (j - c.k) * c.dir < 0)
          return { ...st, note: "She has already passed that sitter: a kho can only go forward." };
        if (!khoSitters(c).includes(j)) return { ...st, note: "Too far away: run up beside that sitter first." };
        c = { k: j, side: khoFacing(j), dir: 0 };
        khos++;
        note = "Kho! The sitter springs up on the side she faces and the old chaser takes her place.";
      }
      const touched = c.k === st.r[0] && c.side === st.r[1],
        r = touched ? st.r : khoRunner(c, st.r);
      return {
        c,
        r,
        khos,
        runs,
        over: touched,
        note: touched ? `${note} Touched! The runner is out, after ${khos} khos.` : note,
      };
    },
    draw(p, st) {
      const X = (k) => 16 + k * 12.6,
        Y = (side) => (side ? 54 : 26),
        { c, r } = st;
      return {
        svg:
          [0, 1].map((side) => simTap("x" + side, 4, side ? 44 : 4, 112, 32, "cdc")).join("") +
          `<path class="cdthread" d="M8 40H112" ${SIM_THROUGH}/><circle class="cdx" cx="6" cy="40" r="2" ${SIM_THROUGH}/><circle class="cdx" cx="114" cy="40" r="2" ${SIM_THROUGH}/>` +
          Array.from({ length: 8 }, (_, j) => {
            const f = khoFacing(j);
            return (
              `<rect class="cdc cdoff" x="${X(j) - 4}" y="36" width="8" height="8" ${SIM_THROUGH}/>` +
              `<path class="cdarrow cdfine" d="M${X(j)} ${f ? 46 : 34}V${f ? 51 : 29}M${X(j) - 1.6} ${f ? 49 : 31}L${X(j)} ${f ? 51 : 29}L${X(j) + 1.6} ${f ? 49 : 31}" ${SIM_THROUGH}/>`
            );
          }).join("") +
          `<circle class="cdf" cx="${X(r[0])}" cy="${Y(r[1])}" r="3.4" ${SIM_THROUGH}/>` +
          `<circle class="cdgoal" cx="${X(c.k)}" cy="${Y(c.side)}" r="4" ${SIM_THROUGH}/>` +
          (c.dir
            ? `<path class="cdarrow cdfine" d="M${X(c.k) + c.dir * 6} ${Y(c.side)}h${c.dir * 6}" ${SIM_THROUGH}/>`
            : "") +
          Array.from(
            { length: 8 },
            (_, j) =>
              `<rect data-act="mogo" data-do="s${j}" fill="transparent" x="${X(j) - 6.3}" y="30" width="12.6" height="20"/>`,
          ).join(""),
        say:
          st.runs || st.khos || st.note
            ? `${st.note} Runs: ${st.runs}. Khos: ${st.khos}.`.trim()
            : "Gold is the chaser, blue the runner, and each arrow is the way a sitter faces. Run along her side, tap a sitter whose back is to her to give a kho, and touch the runner. This is a simple picture of the rules.",
      };
    },
  },
});

// where a fold of the sheet puts things: the crease is the line half way between the corner and the place it lands
const TRISECT_SHEET = [21, 29.7],
  TRISECT_LEVEL = 3;
// the lock stitch in side view: the machine at a point p of one stroke of the needle (0 to 1; the needle is down at 0.5)
const STITCH_STAGES = [
  [0.5, "Needle down: it carries the top thread through the cloth."],
  [
    0.58,
    "Loop: the needle rises a little and the top thread bulges into a loop below the cloth. The point of the hook catches it.",
  ],
  [0.8, "Hook: it carries the loop right round the bobbin that holds the bottom thread."],
  [
    0.94,
    "Lever and feed: the lever pulls the top thread up until the crossing sits inside the cloth, and the feed moves the cloth one stitch along.",
  ],
];
const stitchLerp = (a, b, u) => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u];
const stitchClamp = (u) => Math.max(0, Math.min(1, u));
const stitchHook = (p) => 301 + 360 * (p - 0.58);
function stitchFrame(p) {
  const tip = 31 - 17 * Math.cos(2 * Math.PI * p),
    eye = [60, tip - 4],
    lever = [84, 9 - 5 * Math.cos(2 * Math.PI * (p - 0.95))],
    feed = stitchClamp((p - 0.9) / 0.08) * 7,
    hook = (a) => [60 + 12 * Math.cos((a * Math.PI) / 180), 60 + 12 * Math.sin((a * Math.PI) / 180)],
    old = [53 - feed, 38.5],
    hole = stitchLerp(old, [60, 39], stitchClamp((p - 0.2) / 0.12)),
    cross = [60 - feed, 38.5],
    through = p >= 0.9 ? cross : hole,
    apex =
      p < 0.5
        ? stitchLerp(through, [53, 40], 0.5)
        : p < 0.58
          ? stitchLerp([59, 41], hook(stitchHook(0.58)), (p - 0.5) / 0.08)
          : p < 0.9
            ? hook(stitchHook(p))
            : stitchLerp(hook(stitchHook(0.9)), cross, stitchClamp((p - 0.9) / 0.1)),
    ticks = Array.from({ length: 7 }, (_, j) => (j === 0 && p < 0.88 ? -10 : 60 - 7 * j - feed));
  return {
    tip,
    top: [[104, 4], lever, [68, 16], eye, through, apex, [53 - feed, 40], old],
    bottom: [
      [60, 56],
      [60, 41],
      [53 - feed, 41],
    ],
    lever,
    hook: stitchHook(p),
    ticks,
  };
}
// a thread through points, with its corners rounded so that a loop looks like one
const stitchPts = (pts) => {
  const m = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2],
    t = (q) => q.map((v) => v.toFixed(1)).join(" ");
  return `M${t(pts[0])}L${t(m(pts[0], pts[1]))}${pts
    .slice(1, -1)
    .map((q, i) => `Q${t(q)} ${t(m(q, pts[i + 2]))}`)
    .join("")}L${t(pts.at(-1))}`;
};
const stitchNeedle = (f) => `M58.6 ${f.tip - 30}H61.4L60.7 ${f.tip - 2}L60 ${f.tip}L59.3 ${f.tip - 2}Z`;
const stitchTicks = (f) => f.ticks.map((x) => `M${x.toFixed(1)} 34.5V38.5`).join("");
// the symmetries of the stitching pad on an n by n cloth: each turns a square into its copies
const PAD_N = 8;
const PAD_COPIES = {
  m1: ([x, y]) => [
    [x, y],
    [PAD_N - 1 - x, y],
  ],
  m2: ([x, y]) => [
    [x, y],
    [PAD_N - 1 - x, y],
    [x, PAD_N - 1 - y],
    [PAD_N - 1 - x, PAD_N - 1 - y],
  ],
  m4: ([x, y]) => [...PAD_COPIES.m2([x, y]), ...PAD_COPIES.m2([y, x])],
  h: ([x, y]) => [
    [x, y],
    [PAD_N - 1 - x, PAD_N - 1 - y],
  ],
  q: ([x, y]) => [
    [x, y],
    [PAD_N - 1 - y, x],
    [PAD_N - 1 - x, PAD_N - 1 - y],
    [y, PAD_N - 1 - x],
  ],
};
const PAD_SAYS = {
  m1: "One mirror line down the middle: every stitch has one twin across it.",
  m2: "Two mirror lines: every stitch has three more, one across each line and one across both.",
  m4: "Four mirror lines, the two straight ones and the two corner to corner: up to seven more copies of each stitch, eight in all.",
  h: "A half turn is 180 degrees: turn the cloth half way round and it looks the same, so every stitch has one copy.",
  q: "A quarter turn is 90 degrees, and 360 ÷ 90 = 4, so every stitch has three copies.",
};
const padCell = (c) => c.join(",");
const padPattern = (mode, placed) =>
  new Set(placed.flatMap((c) => PAD_COPIES[mode](c.split(",").map(Number)).map(padCell)));

Object.assign(MOSIM, {
  // the same few steps for a craft or a folded thing: a slider picks the step, each step is a drawing with words
  stages: {
    sliders: (p) => [["n", p.label || "Step", [1, p.stages.length, 1], ""]],
    draw(p, v) {
      const st = p.stages[v.n - 1];
      return {
        svg:
          st.items.map(([ink, d]) => `<path class="${CODE_INK[ink] || ink}" d="${d}"/>`).join("") +
          (st.flow || [])
            .map((f) =>
              motionCalm()
                ? ""
                : Array.from(
                    { length: f.n || 3 },
                    (_, k) =>
                      `<circle class="${f.ink || "cdgoal"}" r="1.6"><animateMotion path="${f.path}" dur="${f.dur || 1.4}s" begin="${(-(k * (f.dur || 1.4)) / (f.n || 3)).toFixed(2)}s" repeatCount="indefinite"/></circle>`,
                  ).join(""),
            )
            .join("") +
          (st.text || []).map(([x, y, w]) => simText(x, y, w)).join(""),
        say: st.say,
      };
    },
  },
  // folding a corner of a sheet so that the corner lands on the lower level crease and the end of the upper crease on the
  // slanted line (Abe's fold): the sheet's corner turns over step by step, and opened again it shows three equal wedges
  trisect: {
    sliders: () => [
      ["a", "The angle you want to trisect", [45, 85, 60], "°"],
      ["step", "Folding step, 0 to 4", [0, 4, 0], ""],
    ],
    draw(p, v) {
      const [W, H] = TRISECT_SHEET,
        a = TRISECT_LEVEL,
        k = 4.4,
        X = (u) => (14 + u * k).toFixed(1),
        Y = (w) => (72 - w * k).toFixed(1),
        pts = (P) => P.map((q) => `${X(q[0])} ${Y(q[1])}`).join("L"),
        th = (v.a * Math.PI) / 180,
        A2 = [a / Math.tan(th / 3), a],
        n = [A2[0] / Math.hypot(...A2), A2[1] / Math.hypot(...A2)],
        mid = [A2[0] / 2, A2[1] / 2],
        side = (q) => (q[0] - mid[0]) * n[0] + (q[1] - mid[1]) * n[1],
        mirror = (q) => [q[0] - 2 * side(q) * n[0], q[1] - 2 * side(q) * n[1]],
        Q2 = mirror([0, 2 * a]),
        M2 = mirror([0, a]),
        t = [0, 0.3, 0.7, 1, 0][v.step],
        c = Math.cos(Math.PI * t),
        move = (q) => [q[0] + side(q) * (c - 1) * n[0], q[1] + side(q) * (c - 1) * n[1]],
        cross = (q, r, u) => [q[0] + (r[0] - q[0]) * u, q[1] + (r[1] - q[1]) * u],
        sheet = [
          [0, 0],
          [W, 0],
          [W, H],
          [0, H],
        ],
        clip = (poly, sign) =>
          poly.flatMap((q, i) => {
            const r = poly[(i + 1) % poly.length],
              [sq, sr] = [side(q) * sign, side(r) * sign];
            return [...(sq >= 0 ? [q] : []), ...(sq >= 0 !== sr >= 0 ? [cross(q, r, sq / (sq - sr))] : [])];
          }),
        // a line split by the crease into [the part that stays, the part that turns over]
        split = (q, r) => {
          const [sq, sr] = [side(q), side(r)];
          if (sq >= 0 && sr >= 0) return [[q, r], null];
          if (sq <= 0 && sr <= 0) return [null, [q, r]];
          const x = cross(q, r, sq / (sq - sr));
          return sq > 0
            ? [
                [q, x],
                [x, r],
              ]
            : [
                [x, r],
                [q, x],
              ];
        },
        far = (angle) => {
          const [cs, sn] = [Math.cos(angle), Math.sin(angle)],
            u = Math.min(W / cs, H / sn);
          return [cs * u, sn * u];
        },
        lines = [
          ["cdthread", [0, a], [W, a]],
          ["cdthread", [0, 2 * a], [W, 2 * a]],
          ["cdpath", [0, 0], far(th)],
        ],
        folded = v.step >= 1 && v.step <= 3,
        flap = clip(sheet, -1),
        rest = clip(sheet, 1),
        crease = sheet
          .map((q, i) => [q, sheet[(i + 1) % 4]])
          .filter(([q, r]) => side(q) * side(r) < 0)
          .map(([q, r]) => cross(q, r, side(q) / (side(q) - side(r)))),
        wedge = (a1, a2, cls) => {
          const pa = far(a1),
            pb = far(a2),
            corner = a1 < Math.PI / 4 && a2 > Math.PI / 4 ? [[W, H]] : [];
          return `<path class="${cls}" style="opacity:.55" d="M${pts([[0, 0], pa, ...corner, pb])}Z"/>`;
        },
        dent = (q, cls) => `<circle class="${cls}" cx="${X(q[0])}" cy="${Y(q[1])}" r="2.2"/>`,
        deg = (q) => (Math.atan2(q[1], q[0]) * 180) / Math.PI,
        body = folded
          ? `<path class="cdc" d="M${pts(rest)}Z"/>` +
            lines
              .map(([cls, q, r]) => split(q, r)[0] && `<path class="${cls}" d="M${pts(split(q, r)[0])}"/>`)
              .join("") +
            `<path class="${c > 0 ? "cdc cdoff" : "cdc cdband"}" d="M${pts(flap.map(move))}Z"/>` +
            lines
              .map(([cls, q, r]) => split(q, r)[1] && `<path class="${cls}" d="M${pts(split(q, r)[1].map(move))}"/>`)
              .join("") +
            `<path class="orifl" d="M${pts(crease)}"/>` +
            dent(move([0, 0]), "cdgoal") +
            dent(move([0, 2 * a]), "cdf") +
            dent(move([0, a]), "cdkeep")
          : `<path class="cdc" d="M${pts(sheet)}Z"/>` +
            (v.step === 4
              ? wedge(0, th / 3, "cdkeep") + wedge(th / 3, (2 * th) / 3, "cdgoal") + wedge((2 * th) / 3, th, "cdf")
              : "") +
            lines.map(([cls, q, r]) => `<path class="${cls}" d="M${pts([q, r])}"/>`).join("") +
            (v.step === 4
              ? `<path class="orifl" d="M${pts(crease)}"/><path class="cdpath" d="M${pts([[0, 0], far(Math.atan2(A2[1], A2[0]))])}M${pts([[0, 0], far(Math.atan2(M2[1], M2[0]))])}"/>${dent(A2, "cdgoal")}${dent(M2, "cdkeep")}`
              : "");
      return {
        svg: `<svg x="0" y="2" width="120" height="74" viewBox="0 2 120 74" overflow="hidden">${body}</svg>`,
        say: [
          `The slanted line makes ${v.a}° with the bottom edge. The two level creases are at 3 cm and 6 cm. Each third should be ${(v.a / 3).toFixed(1)}°.`,
          "Folding: the corner (gold) travels towards the 3 cm crease, and the 6 cm dot (blue) towards the slanted line.",
          "Nearly there: the flap is turned over, and its back shows.",
          `Folded: the corner lies on the 3 cm crease and the 6 cm dot lies on the slanted line, both at once. Press the crease flat and dent the paper at the gold dot and at the green dot, the old 3 cm dot.`,
          `Opened again. Lines from the corner through the two dents make angles of ${deg(A2).toFixed(1)}° and ${deg(M2).toFixed(1)}°, and the last wedge is ${(v.a - deg(M2)).toFixed(1)}°: three equal angles of ${(v.a / 3).toFixed(1)}°. (The 6 cm dot landed at ${deg(Q2).toFixed(1)}°, on the slanted line.)`,
        ][v.step],
      };
    },
  },
});

Object.assign(MOBTN, {
  // the lock stitch of a sewing machine in slow motion, side on: top thread aqua, bottom thread blue
  lockstitch: {
    start: () => ({ play: false, k: 0, sp: 1 }),
    keys: () => [
      ["play", "Play / pause"],
      ["step", "Next stage"],
      ["slow", "Slower"],
      ["fast", "Faster"],
    ],
    act: (p, st, d) =>
      d === "play"
        ? { ...st, play: !st.play }
        : d === "step"
          ? { ...st, play: false, k: st.play ? 0 : (st.k + 1) % 4 }
          : { ...st, sp: Math.max(1, Math.min(3, st.sp + (d === "fast") - (d === "slow"))) },
    draw(p, st) {
      const go = st.play && !motionCalm(),
        dur = [0, 12, 6, 3][st.sp],
        N = 48,
        frames = go
          ? Array.from({ length: N + 1 }, (_, i) => stitchFrame(i / N))
          : [stitchFrame(STITCH_STAGES[st.k][0])],
        f = frames[0],
        loop = (attr, make) =>
          go
            ? `<animate attributeName="${attr}" values="${frames.map(make).join(";")}" dur="${dur}s" repeatCount="indefinite"/>`
            : "";
      return {
        svg:
          `<g transform="translate(60 50) scale(1.35) translate(-60 -38)">` +
          `<path class="cdc cdoff" d="M16 34H104V39H16Z"/>` +
          `<path class="cdarrow cdfine" d="M44 41V43M52 41V43M60 41V43M68 41V43M76 41V43"/>` +
          `<circle class="cdc" cx="60" cy="60" r="12"/><circle class="cdc cdoff" cx="60" cy="60" r="5"/>` +
          `<path class="cdthread cdloop2" style="stroke-width:1.8" d="${stitchPts(f.bottom)}">${loop("d", (x) => stitchPts(x.bottom))}</path>` +
          `<path class="cdthread cdloop1" style="stroke-width:1.2" d="${stitchTicks(f)}">${loop("d", stitchTicks)}</path>` +
          `<path class="cdthread cdloop1" style="stroke-width:1.8" d="${stitchPts(f.top)}">${loop("d", (x) => stitchPts(x.top))}</path>` +
          `<path class="cdx" d="${stitchNeedle(f)}">${loop("d", stitchNeedle)}</path>` +
          `<path class="cdarrow cdfine" d="M96 8L${f.lever.map((v) => v.toFixed(1)).join(" ")}">${loop("d", (x) => `M96 8L${x.lever.map((v) => v.toFixed(1)).join(" ")}`)}</path>` +
          `<g transform="rotate(${f.hook.toFixed(1)} 60 60)"><path class="cdx" d="M72 60L65 56.5L65 63.5Z"/>${go ? `<animateTransform attributeName="transform" type="rotate" from="${stitchHook(0).toFixed(1)} 60 60" to="${(stitchHook(0) + 360).toFixed(1)} 60 60" dur="${dur}s" repeatCount="indefinite"/>` : ""}</g>` +
          `</g>` +
          `<path class="cdthread cdloop1" style="stroke-width:1.8" d="M6 96H18"/><text class="cdlab" data-fit="1" x="21" y="99">top thread</text>` +
          `<path class="cdthread cdloop2" style="stroke-width:1.8" d="M72 96H84"/><text class="cdlab" data-fit="1" x="87" y="99">bottom thread</text>`,
        say: go
          ? `Slow motion: ${dur} seconds for one stitch. The hook turns once for each stroke of the needle, in step with it. This is a simple picture: some machines have a hook that turns twice, or rocks to and fro, but all keep step with the needle.`
          : `Stage ${st.k + 1} of 4. ${STITCH_STAGES[st.k][1]}${st.play ? " (Movement is switched off on your device, so use Next stage.)" : ""}`,
      };
    },
  },
  // a stitching pad on squared cloth: the stitches you tap are copied at once to the matching places
  pad: {
    start: () => ({ mode: "q", placed: [] }),
    keys: () => [
      ["m1", "1 mirror"],
      ["m2", "2 mirrors"],
      ["m4", "4 mirrors"],
      ["h", "Half turn"],
      ["q", "Quarter turn"],
    ],
    act(p, st, d) {
      if (d[0] !== "c") return { ...st, mode: d };
      const cell = d.slice(1),
        copies = (c) => PAD_COPIES[st.mode](c.split(",").map(Number)).map(padCell);
      return st.placed.some((c) => copies(c).includes(cell))
        ? { ...st, placed: st.placed.filter((c) => !copies(c).includes(cell)) }
        : { ...st, placed: [...st.placed, cell] };
    },
    draw(p, st) {
      const c = 8.5,
        x0 = 60 - 4 * c,
        pattern = padPattern(st.mode, st.placed),
        at = (v) => (x0 + v * c).toFixed(1),
        ay = (v) => (4 + v * c).toFixed(1),
        cross = (x, y, cls) =>
          `<path class="${cls}" style="stroke-width:1.8;pointer-events:none" d="M${(+at(x) + 1.5).toFixed(1)} ${(+ay(y) + 1.5).toFixed(1)}l5.5 5.5m0-5.5l-5.5 5.5"/>`,
        mine = new Set(st.placed),
        lines =
          {
            m1: ["V"],
            m2: ["V", "H"],
            m4: ["V", "H", "D"],
          }[st.mode] || [],
        edge = PAD_N * c;
      return {
        svg:
          Array.from({ length: PAD_N * PAD_N }, (_, i) =>
            simTap(`c${i % PAD_N},${(i / PAD_N) | 0}`, +at(i % PAD_N), +ay((i / PAD_N) | 0), c, c, "cdc"),
          ).join("") +
          [...pattern]
            .map((k) => {
              const [x, y] = k.split(",").map(Number);
              return cross(x, y, mine.has(k) ? "cdkolam" : "cdthread cdloop1");
            })
            .join("") +
          lines
            .map(
              (l) =>
                `<path class="orifl" ${SIM_THROUGH} d="${l === "V" ? `M60 2V${(6 + edge).toFixed(1)}` : l === "H" ? `M${at(0)} ${ay(4)}H${at(8)}` : `M${at(0)} ${ay(0)}L${at(8)} ${ay(8)}M${at(8)} ${ay(0)}L${at(0)} ${ay(8)}`}"/>`,
            )
            .join("") +
          (lines.length ? "" : `<circle class="cdx" cx="60" cy="${ay(4)}" r="1.4" ${SIM_THROUGH}/>`),
        say: `You placed ${st.placed.length}, the pattern has ${pattern.size}. ${PAD_SAYS[st.mode]} Orange stitches are yours; blue-green ones are copies. A stitch on a mirror line, or in the middle, has fewer copies.`,
      };
    },
  },
});
