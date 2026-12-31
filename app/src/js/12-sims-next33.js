/* 3D scenes about the immune system, digestion and how a baby grows (list: app/content/3d_sims/batch01.md). Engine and
   the way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, life4Name (12-sims-life4.js),
   n18View, n18Dots and n18Disc (12-sims-next18.js), n30Box, n30Ball, n30Slab and n30Retag (12-sims-next30.js),
   n24Chips (12-sims-next24.js), n13Numbers (12-sims-next13.js). Everything here that is not a scene starts with n33.
   The scenes are drawn flat, facing the child, in a space 10 wide and 5 tall. */

// a name tag of the size used in these scenes
const n33Tag = (S, text, at) => life4Name(S, text, at, 0.6);
// shows a name tag only when `on`, at a place when one is given
const n33Show = (tag, on, x, y) => {
  tag.visible = !!on;
  if (on && x !== undefined) tag.position.set(x, y, tag.position.z);
};
// an antibody, drawn as a Y: gives put(x, y, turn, size), which sets the fork at x, y with the two tips pointing along
// `turn` (an angle, 0 is to the right), and hide()
const n33Y = (S, color) => {
  const { T } = S,
    g = new T.Group(),
    mat = simMat(T, color, 0.5);
  g.add(
    simRod(T, [0, -0.8, 0], [0, 0, 0], 0.07, mat),
    simRod(T, [0, 0, 0], [-0.45, 0.5, 0], 0.07, mat),
    simRod(T, [0, 0, 0], [0.45, 0.5, 0], 0.07, mat),
  );
  S.scene.add(g);
  return {
    put(x, y, turn, size = 1) {
      g.visible = true;
      g.position.set(x, y, 0.3);
      g.rotation.z = turn - Math.PI / 2;
      g.scale.setScalar(size);
    },
    hide: () => (g.visible = false),
  };
};
// a round germ or grain with small knobs all round the outside: gives the group
const n33Germ = (S, color, r, knobs, knobColor) => {
  const { T } = S,
    g = new T.Group();
  g.add(simShape(T, new T.SphereGeometry(r, 24, 16), color, [0, 0, 0]));
  for (let k = 0; k < knobs; k++) {
    const a = (k / knobs) * Math.PI * 2;
    g.add(simShape(T, new T.SphereGeometry(r * 0.2, 12, 8), knobColor, [Math.cos(a) * r, Math.sin(a) * r, 0]));
  }
  S.scene.add(g);
  return g;
};
// where the cells of a small ball of `n` cells sit, for n18Dots made with balls of size 1: a ball of radius R at cx, cy.
// The cells get smaller as they get more (the ball does not grow); a `hollow` ball has its cells round the outside
const n33Cluster = (n, cx, cy, R, hollow) => {
  if (n === 1) return [[cx, cy, 0, R]];
  const cell = hollow ? R * 0.2 : (R * 0.85) / Math.cbrt(n),
    out = [];
  for (let i = 0; i < n; i++) {
    const y = 1 - (2 * (i + 0.5)) / n,
      flat = Math.sqrt(1 - y * y),
      turn = i * 2.39996;
    out.push([cx + Math.cos(turn) * flat * (R - cell), cy + y * (R - cell), Math.sin(turn) * flat * (R - cell), cell]);
  }
  return out;
};

/* ---------- the immune system ---------- */
SIMS["cut-in-the-skin"] = {
  title: "A cut in the skin wall",
  run(S) {
    const rnd = n13Numbers(41, 40),
      homes = Array.from({ length: 12 }, (_, i) => [(rnd[i] - 0.5) * 3.4, 0.5 - rnd[i + 12] * 1.5]),
      tiles = [],
      glow = n18Disc(S, 0xe53935, 0),
      tube = n30Box(S, [10, 0.5, 0.6], 0xc62828, [0, -2.15, 0]),
      scab = n30Box(S, [1.3, 0.24, 0.95], 0x6d4c41, [0, 1.42, 0.1]),
      friends = n18Dots(S, 0x66bb6a, 0.09, 16),
      germs = n18Dots(S, 0x7e57c2, 0.14, 24),
      whites = n18Dots(S, 0xfafafa, 0.27, 10),
      calls = n18Dots(S, 0xffd54a, 0.06, 18),
      cutTag = n33Tag(S, "Scab", [1.2, 0.8, 0.6]),
      whiteTag = n33Tag(S, "White cells", [0, 0, 0.6]),
      callTag = n33Tag(S, "Call for help", [-3.5, -1.35, 0.6]),
      redTag = n33Tag(S, "Red, warm, sore", [3.3, 0.35, 0.6]),
      pusTag = n33Tag(S, "Pus", [-1.3, 0.85, 0.6]),
      leftTag = n33Tag(S, "Germs inside: 00", [-3.6, 0.55, 0.6]);
    let t = 4,
      count = 6,
      cut = true;
    n30Box(S, [10, 3.2, 0.3], 0xf6c9b8, [0, -0.45, -0.6]);
    for (let r = 0; r < 2; r++)
      for (let i = 0; i < 17; i++)
        tiles.push(
          n30Box(S, [0.6, 0.24, 0.9], r ? 0xd9a27e : 0xe6b894, [-5 + i * 0.625 + r * 0.31, 1.33 - r * 0.26, 0]),
        );
    glow.position.set(0, 0.2, -0.3);
    glow.scale.setScalar(2.4);
    friends.put(Array.from({ length: 16 }, (_, i) => [-4.7 + i * 0.63, 1.54, 0.2]).filter(([x]) => Math.abs(x) > 0.7));
    n33Tag(S, "Skin wall", [-3.7, 2.05, 0.6]);
    n33Tag(S, "Friendly microbes", [3.2, 2.05, 0.6]);
    n33Tag(S, "Germs", [0, 2.05, 0.6]);
    n33Tag(S, "Blood tube", [3.6, -2.15, 0.6]);
    n33Tag(S, "Not real size", [3.7, -1.45, 0.6]);
    n18View(S);
    const draw = () => {
      const g = cut ? count : 0,
        eaten = Math.floor(g * simEase(t, 4.5, 8.5)),
        red = cut ? simEase(t, 1.5, 4) * (1 - simEase(t, 8.8, 10)) : 0,
        healed = cut && t > 8.8,
        calling = cut && t > 0.8 && t < 5,
        pts = Array.from({ length: 6 }, (_, i) => [-1.6 + i * 0.64, 1.7 + (i % 2) * 0.17, 0.2]),
        cells = [];
      let inside = 0;
      tiles.forEach((tile) => (tile.visible = !cut || Math.abs(tile.position.x) > 0.62));
      for (let i = eaten; i < g; i++) {
        const from = (i / g) * 2,
          k = simEase(t, from, from + 1);
        if (t < from) continue;
        inside++;
        pts.push([homes[i][0] * k, simMix(1.3, homes[i][1], k), 0.2]);
      }
      germs.put(pts);
      // the white cells leave the blood tube one after another and crawl to a germ; at the end they pile up as pus
      for (let j = 0; j < (cut ? Math.min(10, 2 + Math.ceil(g / 2)) : 0); j++) {
        const from = 3 + j * 0.25,
          k = simEase(t, from, from + 1.5),
          pile = simEase(t, 8.8, 9.6),
          [hx, hy] = homes[j % 12];
        if (t < from) continue;
        cells.push([
          simMix(simMix(-2 + j * 0.45, hx + 0.2, k), ((j % 4) - 1.5) * 0.3, pile),
          simMix(simMix(-2.1, hy, k), 0.95 - Math.floor(j / 4) * 0.28, pile),
          0.3,
          1 - 0.45 * pile,
        ]);
      }
      whites.put(cells);
      calls.put(
        calling
          ? Array.from({ length: 18 }, (_, k) => {
              const a = Math.PI * (1 + (k + 0.5) / 18),
                r = ((t * 0.35 + (k % 3) / 3) % 1) * 2.8;
              return [Math.cos(a) * r, 1 + Math.sin(a) * r, 0.25];
            })
          : [],
      );
      tube.scale.y = 1 + red * 0.6;
      glow.material.opacity = red * 0.5;
      scab.visible = healed;
      n33Show(cutTag, cut);
      n30Retag(cutTag, healed ? "Scab" : "Cut");
      n33Show(
        whiteTag,
        cells.length && !healed,
        cells.length && Math.max(-1.4, cells[0][0]),
        cells.length && cells[0][1] - 0.5,
      );
      n33Show(callTag, calling);
      n33Show(redTag, red > 0.3);
      n33Show(pusTag, healed);
      n33Show(leftTag, cut);
      n30Retag(leftTag, `Germs inside: ${inside}`);
      S.say(
        !cut
          ? "No cut: the dead cells of the skin are packed like roof tiles. Germs stay outside, next to the friendly microbes."
          : t < 1.5
            ? "A cut is a hole in the wall, and germs slip in. Wash a cut with clean water and cover it."
            : t < 3
              ? "The hurt cells call for help. The yellow signal spreads to the blood tube."
              : t < 4.5
                ? "The blood tube widens, so the spot goes red, warm and swollen. White cells squeeze out and crawl to the germs."
                : healed
                  ? "The fight is over. Dead white cells and dead germs make pale pus, and a scab covers the cut."
                  : `The white cells wrap round the germs and eat them. ${inside} germs are left.`,
      );
    };
    S.slider("Time", [0, 10, 4, 0.25], "", (v) => ((t = v), draw()));
    S.slider("Germs in", [2, 12, 6, 1], "", (v) => ((count = v), draw()));
    S.toggle("Cut", true, (on) => ((cut = on), draw()));
  },
};

// which two germs each antibody ties together in a clump of six: neighbours first, then across
const N33_PAIRS = [
  [0, 1],
  [2, 3],
  [4, 5],
  [1, 2],
  [3, 4],
  [5, 0],
  [0, 2],
  [3, 5],
  [1, 3],
  [4, 0],
  [2, 4],
  [5, 1],
];
SIMS["antibody-three-jobs"] = {
  title: "An antibody's three jobs",
  run(S) {
    const ys = Array.from({ length: 12 }, () => n33Y(S, 0x4fc3f7)),
      virus = n33Germ(S, 0xab47bc, 0.85, 6, 0xffca28),
      germs = Array.from({ length: 6 }, () => n33Germ(S, 0x8e6bbf, 0.5, 0)),
      cell = n30Box(S, [2.6, 4.4, 1], 0xf4b6a0, [4.2, 0, -0.2]),
      door = n30Box(S, [0.25, 0.8, 1.05], 0x8d4a3a, [2.9, 0, -0.2]),
      white = n30Ball(S, 1.1, 0xf5f5f5, [3.6, 0, 0], { transparent: true, opacity: 0.85 }),
      yTag = n33Tag(S, "Antibody", [0, 0, 0.8]),
      aTag = n33Tag(S, "Virus", [0, 0, 0.8]),
      bTag = n33Tag(S, "White cell", [0, 0, 0.8]),
      dTag = n33Tag(S, "Stems: flags", [0, 0, 0.8]),
      outTag = n33Tag(S, "Easy to swallow", [0, 0, 0.8]);
    let n = 4,
      mode = 0;
    n18View(S);
    const draw = () => {
      ys.forEach((y) => y.hide());
      virus.visible = cell.visible = door.visible = mode === 0;
      white.visible = mode > 0;
      germs.forEach((g, i) => (g.visible = mode === 1 || (mode === 2 && !i)));
      germs[0].scale.setScalar(mode === 2 ? 1.6 : 1);
      n33Show(yTag, n);
      if (mode === 0) {
        // the virus turns a free key to the door of the cell; with all six keys covered the virus cannot get in
        const blocked = n >= 6,
          rot = blocked ? 0 : (-n * Math.PI) / 3,
          vx = blocked ? -0.7 : 1.75;
        virus.position.set(vx, 0, 0);
        virus.rotation.z = rot;
        for (let k = 0; k < n; k++) {
          const a = (k * Math.PI) / 3 + rot;
          if (k < 6) ys[k].put(vx + Math.cos(a) * 1.5, Math.sin(a) * 1.5, a + Math.PI, 0.8);
          else ys[k].put(-4.7 + ((k - 6) % 3) * 0.5, k < 9 ? 1.75 : 1.1, Math.PI / 2, 0.5);
        }
        n33Show(yTag, n, blocked ? -4 : vx - 2.6, blocked ? 0.3 : n > 3 ? 1.9 : -1.9);
        n33Show(aTag, true, vx, -2.45);
        n30Retag(aTag, "Virus: yellow keys");
        n33Show(bTag, true, 3.9, 1.9);
        n30Retag(bTag, "Body cell");
        n33Show(dTag, true, 4, -0.8);
        n30Retag(dTag, "Door");
        n33Show(outTag, true, blocked ? 2 : -2.6, blocked ? 1.9 : 0.4);
        n30Retag(outTag, blocked ? "Blocked" : "Virus gets in");
        S.say(
          blocked
            ? "Antibodies cover every key of the virus. No key fits the door now, so the virus cannot get into the cell."
            : `${n} of 6 keys are covered. The virus still has a free key that fits the door of a body cell.`,
        );
      } else if (mode === 1) {
        const R = simMix(1.7, 0.95, simEase(n, 0, 9)),
          at = (i) => [-1.4 + Math.cos((i * Math.PI) / 3) * R, Math.sin((i * Math.PI) / 3) * R];
        germs.forEach((g, i) => g.position.set(...at(i), 0));
        white.position.x = 3.6;
        for (let j = 0; j < n; j++) {
          const [ax, ay] = at(N33_PAIRS[j][0]),
            [bx, by] = at(N33_PAIRS[j][1]),
            [mx, my] = [(ax + bx) / 2, (ay + by) / 2],
            d = Math.hypot(bx - ax, by - ay),
            size = simClamp((d / 2 - 0.4) / 0.45, 0.5, 2.4),
            // the stem points away from the middle of the clump
            turn = Math.atan2(by - ay, bx - ax) + Math.PI / 2,
            flip = Math.cos(turn) * (mx + 1.4) + Math.sin(turn) * my > 0 ? Math.PI : 0;
          ys[j].put(
            mx - Math.cos(turn + flip) * 0.5 * size,
            my - Math.sin(turn + flip) * 0.5 * size,
            turn + flip,
            size,
          );
        }
        n33Show(yTag, n, -4.1, 0.2);
        n33Show(aTag, true, -1.4, 0);
        n30Retag(aTag, "Germs");
        n33Show(bTag, true, 3.6, 1.5);
        n30Retag(bTag, "White cell");
        n33Show(dTag, false);
        n33Show(outTag, true, 3.4, -1.6);
        n30Retag(outTag, n >= 6 ? "Easy to swallow" : "Still apart");
        S.say(
          n < 6
            ? "Each antibody has two sticky tips, so one antibody can hold two germs. Add more to tie them together."
            : "The germs are tied into one lump. A lump cannot spread, and one white cell can swallow the whole of it.",
        );
      } else {
        const wx = simMix(3.7, 1.55, simEase(n, 0, 10));
        germs[0].position.set(-1.6, 0, 0);
        white.position.x = wx;
        for (let k = 0; k < n; k++) {
          const a = (k * Math.PI) / 6;
          ys[k].put(-1.6 + Math.cos(a) * 1.35, Math.sin(a) * 1.35, a + Math.PI, 0.7);
        }
        n33Show(yTag, n, n > 4 ? -3.9 : 0.5, n > 4 ? 1.2 : 1.9);
        n33Show(aTag, true, -1.6, 0);
        n30Retag(aTag, "Germ");
        n33Show(bTag, true, wx, 1.5);
        n30Retag(bTag, "White cell");
        n33Show(dTag, n, -1.6, -2.4);
        n30Retag(dTag, "Stems: flags");
        n33Show(outTag, true, 3.3, -1.7);
        n30Retag(outTag, n >= 8 ? "Caught fast" : n ? "Found sooner" : "Hard to find");
        S.say(
          n
            ? "The stems stick out like flags. The white cell has grips that fit a stem, so a flagged germ is caught and eaten faster."
            : "A bare germ is hard for the white cell to catch. Add antibodies and watch.",
        );
      }
    };
    n24Chips(S, ["Block", "Clump", "Flag"], 0, (i) => ((mode = i), draw()));
    S.slider("Antibodies", [0, 12, 4, 1], "", (v) => ((n = v), draw()));
  },
};

SIMS["allergy-false-alarm"] = {
  title: "Allergy: a full alarm for a harmless thing",
  run(S) {
    const rnd = n13Numbers(57, 120),
      [CX, CY, R] = [-1, -0.25, 1.05],
      ys = Array.from({ length: 10 }, () => n33Y(S, 0xef5350)),
      grains = Array.from({ length: 5 }, () => n33Germ(S, 0xfdd835, 0.3, 8, 0xf9a825)),
      bags = n18Dots(S, 0xff9800, 0.085, 30),
      tube = n30Box(S, [0.7, 5, 0.6], 0xc62828, [4.5, 0, 0]),
      yTag = n33Tag(S, "Antibodies", [-3.8, -0.25, 0.8]),
      pollenTag = n33Tag(S, "Pollen", [0, 0, 0.8]),
      histTag = n33Tag(S, "Histamine", [2.9, 0.1, 0.8]),
      itchTag = n33Tag(S, "Itch, sneeze, swell", [2.6, -2.3, 0.8]);
    let pollen = 2,
      met = true;
    n30Ball(S, R, 0xce93d8, [CX, CY, 0], { transparent: true, opacity: 0.55 });
    n33Tag(S, "Mast cell", [CX, CY, 1.4]);
    n33Tag(S, "Blood tube", [3.7, 2, 0.8]);
    n18View(S);
    const draw = () => {
      const linked = met ? pollen : 0;
      ys.forEach((y, k) => {
        const a = ((k + 0.5) * Math.PI) / 5;
        if (met) y.put(CX + Math.cos(a) * (R + 0.52), CY + Math.sin(a) * (R + 0.52), a, 0.65);
        else y.hide();
      });
      grains.forEach((grain, i) => {
        const a = ((2 * i + 1) * Math.PI) / 5;
        grain.visible = i < pollen;
        if (met) grain.position.set(CX + Math.cos(a) * (R + 1.12), CY + Math.sin(a) * (R + 1.12), 0.3);
        else grain.position.set(1.6 + (i % 2) * 0.9, 1.6 - i * 0.8, 0.3);
      });
      // each linked pair of antibodies makes the cell let out six bags of histamine
      bags.put(
        Array.from({ length: 30 }, (_, i) => {
          const a = rnd[i] * 6.283,
            r = Math.sqrt(rnd[i + 30]) * 0.95;
          return i < linked * 6
            ? [1.9 + rnd[i + 60] * 2, (rnd[i + 90] - 0.5) * 3.6, 0.3]
            : [CX + Math.cos(a) * r * 0.9, CY + Math.sin(a) * r * 0.9, 0.3];
        }),
      );
      tube.scale.x = 1 + linked * 0.16;
      n33Show(yTag, met);
      n33Show(pollenTag, pollen, grains[0].position.x + (met ? 0.95 : -1.2), grains[0].position.y + (met ? 0.4 : 0));
      n33Show(histTag, linked);
      n33Show(itchTag, linked);
      S.say(
        !met
          ? "First meeting with pollen: nothing seems to happen. Quietly, the body makes antibodies that fit this harmless thing."
          : !pollen
            ? "The antibodies now sit on the mast cell, tips out. The cell is full of histamine, and ready."
            : "A pollen grain links two antibodies, and the mast cell lets out histamine. The blood tube goes wide and leaky: itching, sneezing, swelling.",
      );
    };
    S.slider("Pollen", [0, 5, 2, 1], "", (v) => ((pollen = v), draw()));
    S.toggle("Met before", true, (on) => ((met = on), draw()));
  },
};

SIMS["flu-changes-coat"] = {
  title: "The flu virus changes, memory fits less",
  run(S) {
    const key = n30Slab(S, 0xffca28, 0.5),
      tip = n30Slab(S, 0x4fc3f7, 0.5),
      stem = n30Box(S, [1.5, 0.26, 0.4], 0x4fc3f7, [0, 0, 0]),
      days = Array.from({ length: 10 }, (_, i) => n30Box(S, [0.5, 0.36, 0.3], 0x90a4ae, [-2.7 + i * 0.6, -2.0, 0])),
      fitTag = n33Tag(S, "Fit: 100%", [3.4, -0.75, 0.8]),
      dayTag = n33Tag(S, "Antibodies ready: day 00", [0, -1.4, 0.8]);
    let c = 0.4,
      m = 1;
    n30Ball(S, 1.3, 0x9575cd, [-2.9, 0, -0.2]);
    n33Tag(S, "Flu virus", [-2.9, 1.75, 0.8]);
    n33Tag(S, "Outside shape", [-1.2, -0.85, 0.8]);
    n33Tag(S, "Memory antibody", [1.9, 0.95, 0.8]);
    n18View(S);
    const draw = () => {
      const point = 0.7 * (1 - c),
        notch = 0.7 * (1 - m),
        x = -0.77 + Math.max(0, point - notch),
        fit = 1 - Math.abs(c - m),
        ready = Math.round(simMix(9, 3, fit));
      key.set([
        [-1.75, -0.35],
        [-0.8, -0.35],
        [-0.8 + point, 0],
        [-0.8, 0.35],
        [-1.75, 0.35],
      ]);
      tip.set([
        [x, -0.6],
        [x + 1, -0.6],
        [x + 1, 0.6],
        [x, 0.6],
        [x, 0.35],
        [x + notch, 0],
        [x, -0.35],
      ]);
      stem.position.x = x + 1.7;
      days.forEach((box, i) => box.material.color.set(i < ready ? 0xffb74d : 0x546e7a));
      n30Retag(fitTag, `Fit: ${Math.round(fit * 100)}%`);
      n30Retag(dayTag, `Antibodies ready: day ${ready}`);
      S.say(
        fit > 0.85
          ? m < 0.95
            ? "A new vaccine showed the body the new shape, using harmless parts. Memory fits again, and antibodies are ready in about 3 days."
            : "The memory antibody fits this flu virus well. Antibodies are ready in about 3 days, before you feel ill."
          : fit > 0.45
            ? "The flu virus has changed their outside shape a little. Old memory fits less well, so the answer is slower."
            : "This flu virus has changed a lot, and old memory hardly fits. That is why doctors update the flu vaccine.",
      );
    };
    S.slider("Virus change", [0, 100, 60, 5], "%", (v) => ((c = 1 - v / 100), draw()));
    S.buttons([
      ["New vaccine", () => ((m = c), draw())],
      ["Old memory", () => ((m = 1), draw())],
    ]);
  },
};

SIMS["sticky-moving-carpet"] = {
  title: "The sticky moving carpet in your windpipe",
  run(S) {
    const N = 14,
      rnd = n13Numbers(73, 60),
      // each bit of dust or germ: where it lands, how high it flies, and its place in the order of being caught
      bits = Array.from({ length: N }, (_, i) => ({
        x: -3.4 + rnd[i] * 7,
        y: 0.4 + rnd[i + 14] * 1.3,
        rank: (i * 5) % N,
        from: i * 0.2,
      })),
      dust = n18Dots(S, 0xb0bec5, 0.11, 8),
      germs = n18Dots(S, 0x7e57c2, 0.13, 6),
      hairs = Array.from({ length: 34 }, () => n30Box(S, [0.05, 0.55, 0.05], 0xffe0b2, [0, 0, 0.3])),
      mucus = n30Box(S, [10, 1, 1], 0xc5e1a5, [0, -1, 0.2], { transparent: true, opacity: 0.6 }),
      airIn = simArrow(S, 0x90caf9, 0.06),
      sweep = simArrow(S, 0x9ccc65, 0.06),
      dustTag = n33Tag(S, "Dust", [0, 0, 0.8]),
      germTag = n33Tag(S, "Germ", [0, 0, 0.8]),
      lungTag = n33Tag(S, "Reached lungs: 00", [3.3, 2, 0.8]),
      throatTag = n33Tag(S, "Swallowed: 00", [-3.5, 0.8, 0.8]);
    let t = 3,
      sticky = 0.8,
      wave = 0;
    n30Box(S, [10, 0.5, 1.2], 0xf2a6a0, [0, -1.95, 0]);
    airIn.set(-4.7, 1.55, 0.3, 1.5, 0, 0);
    sweep.set(-1.6, -0.45, 0.3, -1.5, 0, 0);
    n33Tag(S, "Air in", [-3.9, 2, 0.8]);
    n33Tag(S, "To the throat", [-2.3, -0.02, 0.8]);
    n33Tag(S, "Mucus: sticky", [2.3, -1.05, 0.8]);
    n33Tag(S, "Tiny hairs sweep", [-0.5, -2.45, 0.8]);
    n18View(S);
    // the hairs lean one after another, like a wave in a field of wheat
    const sway = () =>
      hairs.forEach((hair, i) => {
        const lean = 0.45 * Math.sin(t * 1.3 + wave + i * 0.5) - 0.15;
        hair.rotation.z = lean;
        hair.position.set(-4.8 + i * 0.29 - Math.sin(lean) * 0.275, -1.7 + Math.cos(lean) * 0.275, 0.3);
      });
    const draw = () => {
      const top = -1.55 + 0.75 * sticky,
        shown = [[], []],
        first = [null, null];
      let lungs = 0,
        gone = 0;
      mucus.scale.y = 0.05 + 0.75 * sticky;
      mucus.position.y = -1.57 + mucus.scale.y / 2;
      sway();
      bits.forEach((bit, i) => {
        const kind = i % 7 < 4 ? 0 : 1,
          caught = bit.rank < Math.round(sticky * N),
          fly = simSpan(t, bit.from, bit.from + 1.2);
        if (t < bit.from) return;
        let x = simMix(-5.2, bit.x, fly),
          y = bit.y;
        if (caught) {
          // sinks into the mucus, then rides with it to the throat
          y = simMix(bit.y, top - 0.15, simEase(fly, 0.5, 1));
          x -= Math.max(0, t - bit.from - 1.2) * 0.9;
          if (x < -4.9) {
            gone++;
            return;
          }
        } else {
          x += Math.max(0, t - bit.from - 1.2) * 4;
          if (x > 5) {
            lungs++;
            return;
          }
        }
        shown[kind].push([x, y, 0.4]);
        first[kind] ||= [x, y];
      });
      dust.put(shown[0]);
      germs.put(shown[1]);
      n33Show(dustTag, first[0], first[0]?.[0], first[0]?.[1] + 0.42);
      n33Show(germTag, first[1], first[1]?.[0], first[1]?.[1] - 0.42);
      n30Retag(lungTag, `Reached lungs: ${lungs}`);
      n30Retag(throatTag, `Swallowed: ${gone}`);
      S.say(
        sticky < 0.3
          ? "With little mucus, most dust and germs fly straight on towards the lungs."
          : t < 4
            ? "Sticky mucus lines the windpipe. Dust and germs from the air land in it and stick."
            : "Tiny hairs sweep the mucus up to the throat. You swallow it, and stomach acid kills many of the germs.",
      );
    };
    S.slider("Time", [0, 10, 3, 0.25], "", (v) => ((t = v), draw()));
    S.slider("Mucus", [0, 100, 80, 5], "%", (v) => ((sticky = v / 100), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      wave += dt * 2;
      sway();
    });
  },
};

// antibodies in a baby's blood, out of 12: the ones lent by the mother fade over the first months (a round model)
const n33Lent = (months) => Math.round(12 * Math.exp(-months / 2.6));
SIMS["borrowed-memory"] = {
  title: "A baby borrows memory",
  run(S) {
    const lent = Array.from({ length: 12 }, () => n33Y(S, 0xffa726)),
      own = Array.from({ length: 12 }, () => n33Y(S, 0x4fc3f7)),
      milk = Array.from({ length: 4 }, () => n33Y(S, 0x81c784)),
      now = n30Box(S, [0.12, 0.7, 0.3], 0xffffff, [0, -2, 0.3]),
      jabs = [0, 1.5, 2.5, 3.5, 9].map((m) => n30Ball(S, 0.13, 0x4fc3f7, [-4.2 + m * 0.7, -2, 0.2])),
      lentTag = n33Tag(S, "From mother: 12", [-2.7, 2, 0.8]),
      ownTag = n33Tag(S, "Baby's own: 12", [2.7, 2, 0.8]),
      milkTag = n33Tag(S, "From milk", [0, 1, 0.8]),
      jabTag = n33Tag(S, "Blue dots: vaccines", [2.2, -1.4, 0.8]);
    let months = 3,
      jabbed = true,
      fed = true;
    n30Box(S, [8.6, 0.1, 0.2], 0x90a4ae, [0, -2, 0]);
    n33Tag(S, "Birth", [-4.2, -2.5, 0.8]);
    n33Tag(S, "1 year", [4.2, -2.5, 0.8]);
    n18View(S);
    const draw = () => {
      const a = n33Lent(months),
        b = jabbed ? Math.round(12 * simEase(months, 0.5, 11)) : Math.round(4 * simEase(months, 3, 12));
      lent.forEach((y, i) =>
        i < a ? y.put(-4 + (i % 4) * 0.85, 1.25 - Math.floor(i / 4) * 0.85, 1.57, 0.5) : y.hide(),
      );
      own.forEach((y, i) =>
        i < b ? y.put(1.4 + (i % 4) * 0.85, 1.25 - Math.floor(i / 4) * 0.85, 1.57, 0.5) : y.hide(),
      );
      milk.forEach((y, i) => (fed ? y.put(-0.75 + i * 0.5, 0.3, 1.57, 0.5) : y.hide()));
      now.position.x = -4.2 + months * 0.7;
      jabs.forEach((jab) => (jab.visible = jabbed));
      n30Retag(lentTag, `From mother: ${a}`);
      n30Retag(ownTag, `Baby's own: ${b}`);
      n33Show(milkTag, fed);
      n33Show(jabTag, jabbed);
      S.say(
        months < 2
          ? "A newborn has had no time to build memory. Antibodies lent by the mother, before birth and in her milk, protect the baby."
          : a > 2
            ? "The borrowed antibodies slowly fade. The baby is starting to make their own, and vaccines teach the body safely."
            : jabbed
              ? "The borrowed antibodies are almost gone. Now the baby is protected by their own memory."
              : "The borrowed antibodies are almost gone. Without vaccines, memory comes only from catching each illness.",
      );
    };
    S.slider("Baby's age", [0, 12, 3, 0.5], " months", (v) => ((months = v), draw()));
    S.toggle("Vaccines", true, (on) => ((jabbed = on), draw()));
    S.toggle("Mother's milk", true, (on) => ((fed = on), draw()));
  },
};

SIMS["fever-knob"] = {
  title: "Fever: the brain turns the knob up",
  run(S) {
    const rnd = n13Numbers(29, 80),
      [LOW, STEP] = [-1.9, 0.84], // where 36 °C is on the thermometer, and the height of one degree
      column = n30Box(S, [0.5, 1, 0.3], 0xe53935, [-4, 0, 0]),
      knob = simArrow(S, 0xffffff, 0.07),
      mark = n30Box(S, [0.9, 0.06, 0.4], 0xffd54a, [-4, 0, 0.1]),
      markTag = n33Tag(S, "Fever goes to 39.0", [-1.6, 0, 0.8]),
      germs = n18Dots(S, 0x7e57c2, 0.13, 40),
      bodyTag = n33Tag(S, "Body: 37.0 °C", [0, 0, 0.8]),
      knobTag = n33Tag(S, "Brain's knob: 37", [0, 0, 0.8]),
      feelTag = n33Tag(S, "Feels cold: shivers", [1.9, 2, 0.8]),
      germTag = n33Tag(S, "Germs: 00", [2, -2.2, 0.8]);
    let t = 5,
      up = 2;
    n30Box(S, [0.7, 3.9, 0.2], 0x263238, [-4, 0.05, -0.2]);
    [37, 38, 39, 40].forEach((deg) => n33Tag(S, `${deg}`, [-4.75, LOW + (deg - 36) * STEP, 0.8]));
    n18View(S);
    const draw = () => {
      // the fight lasts longer and the germs grow to more when the body stays cooler (a model: real bodies differ)
      const end = 22 - up * 2,
        set = 37 + up * (simEase(t, 2, 3) - simEase(t, end, end + 1)),
        body = 37 + up * (simEase(t, 3, 7) - simEase(t, end + 1, end + 5)),
        count = Math.round((40 - up * 8) * Math.sin(Math.PI * simClamp(t / end)) ** 1.5),
        top = LOW + (body - 36) * STEP,
        at = LOW + (set - 36) * STEP;
      column.scale.y = top - LOW;
      column.position.y = (top + LOW) / 2;
      knob.set(-2.6, at, 0.3, -0.9, 0, 0);
      mark.position.y = LOW + (1 + up) * STEP;
      n33Show(markTag, set < 36.7 + up, -1.6, mark.position.y);
      n30Retag(markTag, `Fever goes to ${37 + up}`);
      germs.put(Array.from({ length: count }, (_, i) => [-0.4 + rnd[i] * 4.9, -1.6 + rnd[i + 40] * 3.1, 0.2]));
      bodyTag.position.set(-2.3, top - 0.45, 0.8);
      n30Retag(bodyTag, `Body: ${body.toFixed(1)} °C`);
      knobTag.position.set(-1.1, at + 0.2, 0.8);
      n30Retag(knobTag, `Brain's knob: ${set.toFixed(1)}`);
      n30Retag(
        feelTag,
        set - body > 0.3 ? "Feels cold: shivers" : body - set > 0.3 ? "Feels hot: sweats" : "Feels steady",
      );
      n30Retag(germTag, `Germs: ${count}`);
      S.say(
        !up
          ? "No fever this time. In this model the germs grow to more and the fight lasts longer. Real bodies differ."
          : set - body > 0.3
            ? "White cells have met germs and told the brain. The brain turns the knob up, so 37 degrees now feels too cold: you shiver."
            : body - set > 0.3
              ? "The fight is over and the brain turns the knob back down. Now you feel too hot, and sweat until you cool."
              : body > 37.3
                ? `A fever of ${body.toFixed(1)} degrees. Many germs grow more slowly when it is hotter.${up >= 3 ? " A very high fever, or any fever in a small baby, needs a doctor." : ""}`
                : "The body keeps itself at about 37 degrees. A part of the brain sets the heat, like the knob on an iron.",
      );
    };
    S.slider("Hours", [0, 24, 5, 0.5], " h", (v) => ((t = v), draw()));
    S.slider("Knob up by", [0, 3, 2, 0.5], " °C", (v) => ((up = v), draw()));
  },
};

/* ---------- digestion ---------- */
// the height of the lining of the small intestine at x: `folds` (0 to 1) raises the big folds, `villi` (0 to 1) the
// tiny fingers that stand on them
const n33Lining = (x, folds, villi) =>
  -1.25 + folds * 0.9 * (0.5 + 0.5 * Math.sin(x * 2.4)) + villi * 0.95 * (0.5 + 0.5 * Math.sin(x * 14)) ** 0.7;
SIMS["folds-and-villi"] = {
  title: "Folds and villi: a lining that soaks up more",
  run(S) {
    const rnd = n13Numbers(83, 120),
      sugar = Array.from({ length: 60 }, (_, i) => [-4.8 + rnd[i] * 9.6, -1.15 + rnd[i + 60] * 3.2]),
      lining = n30Slab(S, 0xf48fb1, 1),
      dots = n18Dots(S, 0xfff176, 0.08, 60),
      foldTag = n33Tag(S, "Villi: tiny fingers", [0.65, 1.05, 0.8]),
      countTag = n33Tag(S, "Soaked up: 00 of 60", [3, 1.45, 0.8]);
    n30Box(S, [10, 0.45, 1], 0xc62828, [0, -2.15, 0]);
    n33Tag(S, "Food in the tube", [0, 2, 0.8]);
    n33Tag(S, "Yellow: sugar", [-3.5, 1.45, 0.8]);
    n33Tag(S, "Lining", [-4, -1.6, 0.8]);
    n33Tag(S, "Blood", [3.9, -2.15, 0.8]);
    n18View(S);
    S.slider("Folding", [0, 2, 0.6, 0.05], "", (v) => {
      const folds = simClamp(v),
        villi = simClamp(v - 1),
        pts = [];
      let long = 0,
        soaked = 0;
      for (let x = -5; x <= 5.001; x += 0.04) {
        pts.push([x, n33Lining(x, folds, villi)]);
        if (pts.length > 1) long += Math.hypot(0.04, pts.at(-1)[1] - pts.at(-2)[1]);
      }
      lining.set([...pts, [5, -1.9], [-5, -1.9]]);
      // a bit of sugar that is close to the lining is soaked up, and is drawn in the blood below
      dots.put(
        sugar.map(([x, y]) => {
          const near = y < n33Lining(x, folds, villi) + 0.3;
          soaked += near;
          return [x, near ? -2.15 : y, 0.6];
        }),
      );
      n33Show(foldTag, folds > 0.4, 0.65, n33Lining(0.65, folds, villi) + 0.45);
      n30Retag(foldTag, villi > 0.3 ? "Villi: tiny fingers" : "Fold");
      n30Retag(countTag, `Soaked up: ${soaked} of 60`);
      S.say(
        v < 0.15
          ? "A smooth lining: only the sugar right next to the wall is soaked up into the blood."
          : v < 1.5
            ? `The lining is now ${(long / 10).toFixed(1)} times as long as a flat one, so more sugar touches it and passes into the blood.`
            : `Folds with villi: ${(long / 10).toFixed(1)} times the flat lining here. The real one is about 30 square metres, as much as the floors of three small bedrooms.`,
      );
    });
  },
};

SIMS["bile-breaks-fat"] = {
  title: "Bile breaks fat into tiny drops",
  run(S) {
    const rnd = n13Numbers(91, 120),
      drops = n18Dots(S, 0xffd54a, 1, 32),
      lipase = n18Dots(S, 0x26a69a, 0.1, 40),
      bile = n18Dots(S, 0x9ccc65, 0.05, 60),
      dropTag = n33Tag(S, "Fat drop", [0, 0, 1.6]),
      lipTag = n33Tag(S, "Lipase: cuts fat", [0, 0, 1.6]),
      bileTag = n33Tag(S, "Green dots: bile", [3.2, 2, 1.6]),
      outTag = n33Tag(S, "Fat surface: 1.0 times", [-3.2, -2.5, 1.6]);
    n18View(S);
    S.slider("Bile", [0, 100, 40, 20], "%", (v) => {
      const n = 2 ** Math.round(v / 20),
        r = 1.3 / Math.cbrt(n),
        cols = n <= 2 ? n : n <= 4 ? 2 : n <= 8 ? 4 : 8,
        rows = n / cols,
        at = (i) => [
          ((i % cols) - (cols - 1) / 2) * (2 * r + 0.16),
          -0.2 - (Math.floor(i / cols) - (rows - 1) / 2) * (2 * r + 0.13),
        ],
        total = Math.round(10 * Math.cbrt(n)),
        round = Math.ceil(total / n);
      drops.put(Array.from({ length: n }, (_, i) => [...at(i), 0, r]));
      // the enzyme sits only on the outside of a drop: more drops, more outside, more enzyme at work
      lipase.put(
        Array.from({ length: total }, (_, j) => {
          const [x, y] = at(j % n),
            a = (Math.floor(j / n) / round) * 6.283 + (j % n) * 0.9;
          return [x + Math.cos(a) * (r + 0.07), y + Math.sin(a) * (r + 0.07), 0.2];
        }),
      );
      bile.put(
        Array.from({ length: Math.round(v * 0.6) }, (_, i) => [-4.8 + rnd[i] * 9.6, -2 + rnd[i + 60] * 3.9, 0.5]),
      );
      dropTag.position.set(at(0)[0], at(0)[1], 1.6);
      lipTag.position.set(at(n - 1)[0] + (n > 1 ? 0 : 2.9), at(n - 1)[1] - r - 0.3, 1.6);
      n33Show(bileTag, v);
      n30Retag(outTag, `Fat surface: ${Math.cbrt(n).toFixed(1)} times`);
      S.say(
        n === 1
          ? "One big drop of fat. Lipase, the enzyme who cuts fat, can reach only the outside of the drop."
          : `Bile works like dish soap: the same fat is now ${n} small drops. Bile cuts nothing, but more lipase can reach the fat.`,
      );
    });
  },
};

// the intestines of four animals, in metres, rounded (sci.body.digestion L5; they differ from animal to animal): the
// small intestine, the large intestine, the caecum (a side pouch where microbes work) and the rooms of the stomach
const N33_GUTS = [
  ["Cat", 1.15, 0.25, 0, 1],
  ["Rabbit", 1.9, 1.5, 0.4, 1],
  ["Person", 6.4, 1.6, 0, 1],
  ["Cow", 41, 10, 0, 4],
];
SIMS["gut-ladder"] = {
  title: "The gut ladder: cat, rabbit, person, cow",
  run(S) {
    const X0 = -2.1,
      rows = N33_GUTS.map(([name, , , , rooms], i) => {
        const y = 1.1 - i;
        for (let k = 0; k < rooms; k++)
          n30Ball(S, k ? 0.13 : rooms > 1 ? 0.3 : 0.19, 0xffcc80, [
            -2.6 + (k ? -0.3 + k * 0.2 : 0),
            y + (k ? 0.36 : 0),
            0,
          ]);
        return {
          y,
          small: n30Box(S, [1, 0.3, 0.4], 0xf48fb1, [0, y, 0]),
          large: n30Box(S, [1, 0.44, 0.5], 0x8d6e63, [0, y, 0]),
          pouch: n30Box(S, [0.24, 1, 0.4], 0x66bb6a, [0, y, 0]),
          tag: n33Tag(S, `${name}: 00.0 m`, [-4.1, y, 0.8]),
        };
      }),
      ruler = n33Tag(S, "This wide: 00 m", [1.4, 1.65, 0.8]),
      onTag = n33Tag(S, "Goes on", [4.4, 0, 0.8]),
      smallTag = n33Tag(S, "Small intestine", [0, 0, 0.8]),
      largeTag = n33Tag(S, "Large intestine", [0, 0, 0.8]),
      pouchTag = n33Tag(S, "Side pouch", [0, 0, 0.8]);
    let across = 9,
      share = false;
    n30Box(S, [7, 0.05, 0.1], 0xffffff, [X0 + 3.5, 2.15, 0]);
    n33Tag(S, "4 rooms", [-2.75, -2.45, 0.8]);
    n33Tag(S, "Stomach", [-2.7, 1.55, 0.8]);
    n18View(S);
    const draw = () => {
      const u = 7 / across,
        shown = across > 20 ? 3 : 2; // the row whose parts are named: the person, or the cow from far away
      rows.forEach((row, i) => {
        const [name, small, large, pouch] = N33_GUTS[i],
          a = Math.min(7, small * u),
          b = simClamp(large * u, 0, 7 - a);
        row.small.scale.x = a;
        row.small.position.x = X0 + a / 2;
        row.large.visible = b > 0.01;
        row.large.scale.x = b || 1;
        row.large.position.x = X0 + a + b / 2;
        row.pouch.visible = pouch > 0 && a < 6.9;
        row.pouch.scale.y = pouch * u;
        row.pouch.position.set(X0 + a + 0.12, row.y + 0.2 + (pouch * u) / 2, 0);
        n30Retag(
          row.tag,
          share
            ? `${name}: ${Math.round((large / (small + large)) * 100)}%`
            : `${name}: ${+(small + large).toFixed(1)} m`,
        );
        if (i === shown) {
          n33Show(smallTag, a > 1.2, X0 + a / 2, row.y + 0.45);
          n33Show(largeTag, b > 0.5, Math.min(3.6, X0 + a + b / 2), row.y - 0.5);
        }
        if (i === 1) n33Show(pouchTag, row.pouch.visible && pouch * u > 0.12, X0 + a + 1.3, row.y + 0.45);
      });
      // the first bar that is too long for the picture says so
      const cut = rows.find((row, i) => (N33_GUTS[i][1] + N33_GUTS[i][2]) * u > 7.01);
      n33Show(onTag, cut, 4.5, cut?.y - 0.42);
      n30Retag(ruler, share ? "% = large intestine" : `This wide: ${across} m`);
      S.say(
        share
          ? "Plants are hard to digest, so plant-eaters give microbes room: the rabbit's large intestine and side pouch, the cow's first stomach room."
          : across < 5
            ? "Close up: a cat's whole intestine is about 1.4 metres. Meat is easy to digest with an animal's own enzymes."
            : across > 40
              ? "A cow's intestine is about 51 metres, and her stomach has four rooms. The first, the rumen, holds grass, water and microbes."
              : "The same food tube in four animals, drawn straight. The lengths are rounded, and differ from animal to animal.",
      );
    };
    S.slider("Metres across", [2, 56, 9, 1], " m", (v) => ((across = v), draw()));
    S.toggle("Large part %", false, (on) => ((share = on), draw()));
  },
};

// the order in which the joins of a chain of twelve beads are cut
const N33_CUTS = [5, 2, 8, 0, 3, 6, 9, 1, 4, 7, 10];
SIMS["stomach-acid-switch"] = {
  title: "Each station suits its own enzymes",
  run(S) {
    const starch = n18Dots(S, 0xffd54a, 0.15, 12),
      protein = n18Dots(S, 0xf06292, 0.15, 12),
      amylase = n30Ball(S, 0.24, 0x42a5f5, [-4.4, 1.5, 0]),
      pepsin = n30Ball(S, 0.24, 0xef5350, [-4.4, 0.1, 0]),
      stomach = n30Box(S, [3.5, 0.6, 0.6], 0xef6c00, [-0.75, -1.95, 0]),
      food = n30Ball(S, 0.27, 0xa1887f, [0, -1.95, 0.5]),
      foodTag = n33Tag(S, "Food", [0, -1.4, 0.8]),
      amyTag = n33Tag(S, "Amylase: cutting", [3.2, 1.5, 0.8]),
      pepTag = n33Tag(S, "Pepsin: not here", [3.2, 0.1, 0.8]),
      acidTag = n33Tag(S, "pH 7: neutral", [0, -0.75, 0.8]);
    let p = 15,
      acid = true;
    n30Box(S, [2.5, 0.6, 0.6], 0x81c784, [-3.75, -1.95, 0]);
    n30Box(S, [4, 0.6, 0.6], 0x81c784, [3, -1.95, 0]);
    n33Tag(S, "Starch chain", [-1.6, 2.05, 0.8]);
    n33Tag(S, "Protein chain", [-1.6, 0.8, 0.8]);
    n33Tag(S, "Mouth", [-3.75, -2.5, 0.8]);
    n33Tag(S, "Stomach", [-0.75, -2.5, 0.8]);
    n33Tag(S, "Small intestine", [3, -2.5, 0.8]);
    n18View(S);
    // a chain of twelve beads at height y, with `cuts` of its joins cut open
    const chain = (y, cuts) => {
      let x = -3.7;
      return Array.from({ length: 12 }, (_, i) => {
        if (i) x += N33_CUTS.indexOf(i - 1) < cuts ? 0.42 : 0.3;
        return [x, y, 0];
      });
    };
    const draw = () => {
      const zone = p < 27 ? 0 : p < 60 ? 1 : 2,
        sour = zone === 1 && acid,
        // the starch cutter works on for a while inside the lump, until the acid soaks in
        cutStarch = 0.3 * simSpan(p, 0, 27) + (acid ? 0.1 * simSpan(p, 27, 35) : 0.25 * simSpan(p, 27, 60)),
        cutProtein = zone && acid ? 0.45 * simSpan(p, 30, 60) : 0,
        last = simSpan(p, 62, 95),
        doing = ["waiting", "cutting", "stopped"];
      starch.put(chain(1.5, Math.round(simMix(cutStarch, 1, last) * 11)));
      protein.put(chain(0.1, Math.round(simMix(cutProtein, 1, last) * 11)));
      stomach.material.color.set(acid ? 0xef6c00 : 0x81c784);
      amylase.material.color.set(zone === 0 || (zone === 1 && (!sour || p < 35)) ? 0x42a5f5 : 0x78909c);
      pepsin.material.color.set(sour ? 0xef5350 : 0x78909c);
      food.position.x = -4.6 + p * 0.092;
      foodTag.position.x = food.position.x;
      n30Retag(amyTag, zone > 1 ? "Pancreas: cutting" : `Amylase: ${doing[zone === 0 || !sour || p < 35 ? 1 : 2]}`);
      n30Retag(pepTag, zone > 1 ? "Pancreas: cutting" : `Pepsin: ${zone === 0 ? "not here" : doing[sour ? 1 : 0]}`);
      n30Retag(acidTag, sour ? "pH 2: strong acid" : zone > 1 && acid ? "Acid cancelled" : "pH 7: neutral");
      S.say(
        zone === 0
          ? "The mouth is close to neutral. Amylase, an enzyme in spit, cuts the starch chain here."
          : zone === 1
            ? sour
              ? "Strong acid. Amylase stops once the acid soaks into the lump. Pepsin, who works only in acid, starts on the protein."
              : "With no acid, pepsin cannot work on the protein. Acid also kills many germs."
            : "The pancreas adds a base that cancels the acid, so pepsin stops. Enzymes from the pancreas do most of the cutting, here.",
      );
    };
    S.slider("Along the tube", [0, 100, 15, 1], "", (v) => ((p = v), draw()));
    S.toggle("Stomach acid", true, (on) => ((acid = on), draw()));
  },
};

/* ---------- how a baby grows ---------- */
SIMS["cell-colour-map"] = {
  title: "A fading signal tells cells where they are",
  run(S) {
    const cells = Array.from({ length: 80 }, (_, i) =>
        n30Box(S, [0.42, 0.42, 0.3], 0xffffff, [-4.75 + (i % 20) * 0.5, 0.2 - Math.floor(i / 20) * 0.5, 0]),
      ),
      signal = n18Dots(S, 0x69f0ae, 0.07, 140),
      source = n30Ball(S, 0.22, 0x00e676, [0, -1.85, 0.3]),
      sourceTag = n33Tag(S, "Signal source", [0, -2.4, 0.8]),
      signalTag = n33Tag(S, "Signal", [0, 1.9, 0.8]),
      jobTags = [1, 2, 3].map((job) => n33Tag(S, `Job ${job}`, [0, -0.55, 0.8])),
      colours = [0xe57373, 0xfff176, 0x64b5f6];
    let from = -4.75,
      reach = 1.8;
    n18View(S);
    const draw = () => {
      const dots = [],
        runs = [[], [], []];
      for (let col = 0; col < 20; col++) {
        const x = -4.75 + col * 0.5,
          amount = Math.exp(-Math.abs(x - from) / reach),
          job = amount > 0.55 ? 0 : amount > 0.2 ? 1 : 2;
        for (let row = 0; row < 4; row++) cells[row * 20 + col].material.color.set(colours[job]);
        for (let k = 0; k < Math.round(amount * 7); k++) dots.push([x, 0.65 + k * 0.22, 0.2]);
        runs[job].push(x);
      }
      signal.put(dots);
      source.position.x = from;
      sourceTag.position.x = from;
      signalTag.position.x = from + (from > 0 ? -1.5 : 1.5);
      // a job is named in the middle of its cells, on the side of the source where it has more room
      jobTags.forEach((tag, job) => {
        const side = runs[job].filter((x) => x >= from === from < 0);
        n33Show(tag, side.length > 1, (side[0] + side.at(-1)) / 2, -0.55);
      });
      S.say(
        "Cells near the source get lots of signal: job 1. Far cells get little: job 3. So each cell can tell where they are (Lewis Wolpert's idea, 1969).",
      );
    };
    S.slider("Source place", [-4.75, 4.75, -4.75, 0.5], "", (v) => ((from = v), draw()));
    S.slider("Signal reach", [0.6, 4, 1.8, 0.1], "", (v) => ((reach = v), draw()));
  },
};

SIMS["first-week-embryo"] = {
  title: "The first week: one cell to a ball of cells",
  run(S) {
    const [CY, R] = [0.75, 1.05],
      cells = n18Dots(S, 0xffe0b2, 1, 64),
      sperm = n18Dots(S, 0xb3e5fc, 0.08, 6),
      coat = n30Ball(S, 1.22, 0x90caf9, [0, CY, 0], { transparent: true, opacity: 0.25, depthWrite: false }),
      marker = n30Ball(S, 0.15, 0xffffff, [0, 0, 0.5]),
      hereTag = n33Tag(S, "Embryo is here", [0, 0, 0.8]),
      countTag = n33Tag(S, "100 to 200 cells", [3.2, 1.4, 0.8]),
      sizeTag = n33Tag(S, "Still the same size", [3.3, 0.7, 0.8]),
      spermTag = n33Tag(S, "Sperm cells", [-3, 0.2, 0.8]),
      coatTag = n33Tag(S, "Out of the coat", [-3, 1.5, 0.8]);
    n30Box(S, [7.8, 0.7, 0.5], 0xf8bbd0, [-1.1, -1.75, 0]);
    n30Box(S, [2.2, 1.7, 0.6], 0xe57399, [3.9, -1.5, 0]);
    n33Tag(S, "Egg tube", [-2.6, -2.4, 0.8]);
    n33Tag(S, "Womb lining", [3.8, -0.4, 0.8]);
    n33Tag(S, "Seen much bigger", [-3, 2.05, 0.8]);
    n18View(S);
    S.slider("Day", [0, 10, 2, 0.5], "", (day) => {
      const n = day < 1 ? 1 : day < 4.5 ? 2 ** Math.round(day - 0.01) : 60,
        stuck = simEase(day, 7.5, 8.5);
      cells.put(n33Cluster(n, 0, CY, R, n === 60));
      // one sperm cell joins on day 0; the others stay outside the coat
      sperm.put(
        day < 1
          ? Array.from({ length: 6 }, (_, i) => {
              const a = 2.4 + i * 0.5,
                r = i ? 1.4 + (i % 2) * 0.25 : 1.3;
              return [Math.cos(a) * r, CY + Math.sin(a) * r, 0.2];
            }).slice(day < 0.5 ? 0 : 1)
          : [],
      );
      coat.visible = day < 6;
      coat.material.color.set(day < 0.5 ? 0x90caf9 : 0xffcc80);
      marker.position.set(simMix(-4.6 + Math.min(day, 5) * 1.4, 3.3, stuck), simMix(-1.75, -1.45, stuck), 0.5);
      hereTag.position.set(Math.min(marker.position.x, 2.2), -1.15, 0.8);
      n30Retag(countTag, n === 60 ? "100 to 200 cells" : n > 1 ? `${n} cells` : "1 cell");
      n33Show(sizeTag, day >= 1 && day < 6);
      n33Show(spermTag, day < 1);
      n33Show(coatTag, true);
      n30Retag(coatTag, day < 0.5 ? "Egg's coat" : day < 6 ? "Coat: shut" : "Out of the coat");
      S.say(
        day < 0.5
          ? "Many sperm cells arrive, helped along by the woman's body. One joins the egg cell: 23 chromosomes and 23 make 46."
          : day < 1
            ? "At once the egg cell shuts the coat, so no second sperm cell can enter."
            : day < 4.5
              ? `Day ${Math.round(day - 0.01)}: ${n} cells. The embryo stays the same size, because the cells get smaller each time.`
              : day < 6
                ? "Tiny hairs in the egg tube have carried the embryo to the womb. By about day 5 the embryo is a hollow ball of 100 to 200 cells."
                : day < 8
                  ? "The ball slips out of the old coat, next to the soft lining of the womb."
                  : "The embryo sticks to the lining and grows into it. In most pregnancies this is 8 to 10 days after the egg cell was let out.",
      );
    });
  },
};

SIMS["two-kinds-of-twins"] = {
  title: "Two kinds of twins",
  run(S) {
    const first = n18Dots(S, 0xba68c8, 1, 40),
      second = n18Dots(S, 0xffb74d, 1, 20),
      topTag = n33Tag(S, "Splits in two", [0, 2, 0.8]),
      leftTag = n33Tag(S, "Egg cell 1", [-2.2, 1.9, 0.8]),
      rightTag = n33Tag(S, "Egg cell 2", [2.2, 1.9, 0.8]),
      geneTag = n33Tag(S, "Different genes", [0, -1.7, 0.8]);
    let day = 2,
      two = false;
    n18View(S);
    const draw = () => {
      const n = Math.min(16, 2 ** Math.floor(day)),
        apart = two ? 1 : simEase(day, 3.5, 4.5),
        split = two || day >= 3.5,
        each = two ? n : day < 5 ? 4 : day < 6 ? 8 : 16;
      first.put(
        split
          ? [...n33Cluster(each, -2.2 * apart, 0.2, 0.95), ...(two ? [] : n33Cluster(each, 2.2 * apart, 0.2, 0.95))]
          : n33Cluster(n, 0, 0.2, 1.15),
      );
      second.put(two ? n33Cluster(n, 2.2, 0.2, 0.95) : []);
      n33Show(topTag, !two && apart < 1);
      n30Retag(topTag, day < 1 ? "1 egg cell" : day < 3.5 ? "A ball of cells" : "Splits in two");
      n33Show(leftTag, apart === 1);
      n33Show(rightTag, apart === 1);
      n30Retag(leftTag, two && day < 1 ? "Egg cell 1" : "Twin 1");
      n30Retag(rightTag, two && day < 1 ? "Egg cell 2" : "Twin 2");
      n33Show(geneTag, split);
      n30Retag(geneTag, two ? "Different genes" : "The same genes");
      S.say(
        two
          ? "Two egg cells, each joined by a different sperm cell, grow side by side. These twins are as alike as any sister and brother."
          : split
            ? "Very early, the ball splits in two, and each half builds a whole baby. These twins have the same genes: identical twins."
            : "One egg cell, joined by one sperm cell, divides into a ball of cells. These early cells have not yet settled on their jobs.",
      );
    };
    n24Chips(S, ["One ball splits", "Two egg cells"], 0, (i) => ((two = !!i), draw()));
    S.slider("Days", [0, 6, 2, 0.5], "", (v) => ((day = v), draw()));
  },
};

// centimetres grown in each year of life, from birth to 18, for one child as an example (sci.body.how-babies-grow L4:
// about 25 in the first year, 12 in the second, 5 to 6 a year in middle childhood, 8 to 10 in the spurt)
const N33_GAINS = [25, 12, 8, 7, 6.5, 6, 6, 5.5, 5.5, 5.5, 6, 7, 9, 7, 4, 2, 1, 0.5];
SIMS["growing-fast-slow"] = {
  title: "Growing: fast, slower, then a spurt",
  run(S) {
    const bars = N33_GAINS.map((gain, i) =>
        n30Box(S, [0.3, gain * 0.085, 0.3], 0xffb74d, [-1.9 + i * 0.37, -1.9 + gain * 0.0425, 0]),
      ),
      post = n30Box(S, [0.5, 1, 0.5], 0x4db6ac, [-4.1, 0, 0]),
      tallTag = n33Tag(S, "Height: 000 cm", [-3.9, 0, 0.8]),
      yearTag = n33Tag(S, "This year: 00 cm", [0, 0, 0.8]),
      spurtTag = n33Tag(S, "Growth spurt", [2.9, -0.5, 0.8]);
    n30Box(S, [6.9, 0.05, 0.4], 0x90a4ae, [1.25, -1.93, 0]);
    ["0", "5", "10", "15 years"].forEach((age, i) => n33Tag(S, age, [-1.9 + i * 1.85, -2.3, 0.8]));
    n33Tag(S, "One child, as an example", [1.3, 2, 0.8]);
    n18View(S);
    S.slider("Age", [0, 18, 1, 0.5], " y", (age) => {
      const year = Math.min(17, Math.floor(age)),
        cm = 50 + N33_GAINS.slice(0, year).reduce((a, b) => a + b, 0) + (age - year) * N33_GAINS[year],
        tall = cm * 0.02;
      bars.forEach((bar, i) => bar.material.color.set(i === year ? 0xff7043 : i < age ? 0xffb74d : 0x455a64));
      post.scale.y = tall;
      post.position.y = -1.9 + tall / 2;
      tallTag.position.y = -1.9 + tall + 0.3;
      n30Retag(tallTag, `Height: ${Math.round(cm)} cm`);
      yearTag.position.set(simClamp(-1.9 + year * 0.37, -0.6, 3.4), -1.9 + N33_GAINS[year] * 0.085 + 0.35, 0.8);
      n30Retag(yearTag, `This year: ${N33_GAINS[year]} cm`);
      n33Show(spurtTag, year < 9 || year > 14);
      S.say(
        year < 1
          ? "A baby grows about 25 centimetres in the first year, from about 50 to about 75."
          : year < 3
            ? "Still fast: about 12 centimetres in the second year."
            : year < 11
              ? "Middle childhood: steady growing, about 5 to 6 centimetres a year."
              : year < 14
                ? "The growth spurt: 8 to 10 centimetres in one year. Girls usually have the spurt earlier than boys."
                : "Growing slows and ends in the late teens, when the growth plates near the ends of the long bones close.",
      );
    });
  },
};
