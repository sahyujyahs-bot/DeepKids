/* 3D scenes about chemistry (list: app/content/3d_sims/MASTER.md, batches 2 and 6): indicator colours, the pH ladder,
   carbon chains, the air, a lemon cell, meeting particles, powder or lump, the energy hill, the fire triangle and the
   starch / cellulose chains. Engine and the way a scene is written: 12-sim-engine.js. Pieces reused from other files:
   atomTap, atomRnd, simRod (12-sims-atoms.js) and mechText (12-sims-mechanics.js). */
// a colour between stops [[value, 0xrrggbb], …] at `v`
const chemRamp = (T, stops, v) => {
  let i = stops.findIndex(([x]) => x >= v);
  i = i < 0 ? stops.length - 1 : Math.max(1, i);
  const [x0, c0] = stops[i - 1],
    [x1, c1] = stops[i];
  return new T.Color(c0).lerp(new T.Color(c1), Math.max(0, Math.min(1, (v - x0) / (x1 - x0))));
};
// a name tag that can change its words: it keeps the same size of letters whatever the length (chemRename)
const chemName = (S, text, at, h = 0.45) => {
  h *= 1.3;
  const tag = life4Name(S, text, at, h);
  tag.userData.h = h;
  tag.userData.nominal = tag.scale.y;
  return tag;
};
const chemRename = (tag, text) => {
  const size = tag.userData.h * Math.max(1, text.length / 12.5),
    k = tag.scale.y / tag.userData.nominal;
  tag.scale.set(size * 8 * k, size * k, 1);
  tag.userData.nominal = size;
  tag.userData.set(text);
};
// a bench top under things, y = 0
const chemBench = (S, w = 12, d = 8) => {
  const top = new S.T.Mesh(new S.T.BoxGeometry(w, 0.3, d), simMat(S.T, 0x7a5a3c, 0.9));
  top.position.y = -0.15;
  top.receiveShadow = true;
  S.scene.add(top);
  return top;
};
// a glass tumbler standing on y = 0: { group, liquid (a cylinder; set .scale.y for the fill 0..1 and .material.color), glass }
const chemGlass = (T, r, h, color, fill = 0.7) => {
  const group = new T.Group(),
    glass = new T.Mesh(
      new T.CylinderGeometry(r, r * 0.9, h, 32, 1, true),
      new T.MeshStandardMaterial({
        color: 0xdfefff,
        transparent: true,
        opacity: 0.22,
        roughness: 0.1,
        side: T.DoubleSide,
        depthWrite: false,
      }),
    ),
    liquid = new T.Mesh(new T.CylinderGeometry(r * 0.93, r * 0.84, h, 32), simMat(T, color, 0.3));
  liquid.geometry.translate(0, h / 2, 0);
  glass.position.y = h / 2;
  liquid.scale.y = fill;
  group.add(liquid, glass);
  return { group, liquid, glass };
};

/* chemistry.acids-and-bases: red cabbage water in six glasses */
const CABBAGE = [
  [1, 0xd7263d],
  [3, 0xe0407a],
  [5, 0xb04fb8],
  [7, 0x6a56d6],
  [8.5, 0x3f78d8],
  [10, 0x2aa6a0],
  [12, 0x7fc23a],
];
const CABBAGE_LIQUIDS = [
  ["Lemon", 2, "Lemon juice is a strong acid. The cabbage water turns red."],
  ["Vinegar", 3, "Vinegar is an acid too. Pink-red."],
  ["Curd", 4.5, "Curd is a weak acid, made by tiny living bacteria. Purple-pink."],
  ["Water", 7, "Plain water is neither. The cabbage water stays violet."],
  ["Soda", 8.5, "Cooking soda in water is a weak base. Blue."],
  ["Soap", 10, "Soap water is a base: blue-green. Strong bases burn, so never touch-test them."],
];
SIMS["cabbage-colour-line"] = {
  title: "Colours of acids and bases",
  run(S) {
    const { T, scene, camera } = S,
      spots = CABBAGE_LIQUIDS.map((_, i) => [(i % 3) * 2.3 - 2.3, 0, i < 3 ? -2.3 : 2.3]),
      glasses = CABBAGE_LIQUIDS.map(() => chemGlass(T, 0.8, 1.7, 0x6a56d6, 0.7)),
      tags = CABBAGE_LIQUIDS.map(() => chemName(S, "Vinegar · pH 3", [0, 0, 0], 0.5));
    let order = [0, 1, 2, 3, 4, 5], // order[slot] = which liquid stands there
      drops = 10,
      numbers = false,
      picked = -1;
    S.ambient.intensity = 1.2;
    chemBench(S, 10, 8);
    glasses.forEach((g, i) => {
      g.glass.userData.i = i;
      scene.add(g.group);
    });
    camera.position.set(0, 7.2, 11);
    S.orbit.target.set(0, 0.5, 0.3);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 14;
    const show = () => {
      order.forEach((li, slot) => {
        const [name, ph] = CABBAGE_LIQUIDS[li],
          g = glasses[li],
          want = chemRamp(T, CABBAGE, ph);
        g.group.position.set(...spots[slot]);
        g.liquid.material.color.set(0x6a56d6).lerp(want, Math.min(1, drops / 4));
        tags[li].position.set(spots[slot][0], slot < 3 ? 2.2 : 0.2, spots[slot][2] + (slot < 3 ? 0 : 1.3));
        chemRename(tags[li], numbers ? `${name} · pH ${ph}` : name);
      });
      const p = picked < 0 ? null : CABBAGE_LIQUIDS[picked];
      S.say(
        drops < 1
          ? "Six glasses of plain cabbage water, no drops yet. Slide to add drops and watch the colours."
          : p
            ? p[2]
            : "Cabbage water goes red in acids, violet in water, blue-green in bases. Tap a glass.",
      );
    };
    S.slider("Drops added to each", [0, 10, 10, 1], "", (v) => ((drops = v), show()));
    S.buttons([
      [
        "Mix up",
        () => {
          const r = atomRnd(Math.floor(Math.random() * 1e6));
          order = order
            .map((v) => [r(), v])
            .sort((a, b) => a[0] - b[0])
            .map((x) => x[1]);
          show();
        },
      ],
      [
        "Line by colour",
        () => {
          order = [0, 1, 2, 3, 4, 5];
          show();
        },
      ],
    ]);
    S.toggle("Show pH numbers", false, (on) => ((numbers = on), show()));
    life4Lift(S);
    atomTap(
      S,
      () => glasses.map((g) => g.glass),
      (hit) => {
        picked = hit ? hit.object.userData.i : -1;
        show();
      },
    );
  },
};

/* chemistry.acids-and-bases: the pH ladder, tenfold at each step */
const PH_ITEMS = [
  [1, "Stomach acid"],
  [2, "Lemon"],
  [4.5, "Curd"],
  [7, "Water"],
  [8.2, "Seawater"],
  [10, "Soap"],
  [13, "Drain cleaner"],
];
SIMS["ph-ladder"] = {
  title: "The ten-times ladder",
  run(S) {
    const { T, scene, camera } = S,
      UI = [
        [0, 0xd7263d],
        [3, 0xf08a24],
        [5, 0xf2d230],
        [7, 0x3fae49],
        [10, 0x2f8fd0],
        [14, 0x6a2fa8],
      ],
      MAXD = 1000,
      glass = chemGlass(T, 1.3, 2.6, 0xf2f2f0, 0.8),
      dots = new T.InstancedMesh(new T.SphereGeometry(0.07, 8, 6), simMat(T, 0xffffff, 0.3), MAXD),
      rnd = atomRnd(7),
      spots = Array.from({ length: MAXD }, () => {
        const a = rnd() * 6.283,
          r = Math.sqrt(rnd()) * 1.12;
        return [Math.cos(a) * r, 0.1 + rnd() * 1.9, Math.sin(a) * r, rnd() * 6.28];
      }),
      rungs = Array.from({ length: 15 }, (_, k) => {
        const m = new T.Mesh(new T.BoxGeometry(0.5, 0.2, 0.3), simMat(T, chemRamp(T, UI, k).getHex(), 0.5));
        m.position.set(-2.6, k * 0.28 - 0.1, 0);
        scene.add(m);
        return m;
      }),
      pointer = new T.Mesh(new T.ConeGeometry(0.16, 0.34, 4), simMat(T, 0xffffff, 0.4)),
      pointTag = chemName(S, "You are here", [-0.9, 1, 0], 0.4),
      dotTag = chemName(S, "Too few to see", [1.6, -0.55, 0.8], 0.42),
      mat = dots.material,
      m4 = new T.Matrix4();
    let ph = 3,
      n = 0,
      slider;
    S.ambient.intensity = 1.3;
    chemBench(S, 10, 6);
    glass.group.position.x = 1.6;
    pointer.rotation.z = Math.PI / 2;
    dots.count = 0;
    dots.position.x = 1.6;
    scene.add(glass.group, dots, pointer);
    chemName(S, "0 · acid", [-2.6, -0.7, 0], 0.4);
    chemName(S, "14 · base", [-2.6, 4.35, 0], 0.4);
    chemName(S, "pH ladder", [-2.6, 5.0, 0], 0.4);
    chemName(S, "A glass of liquid", [1.6, 3.2, 0], 0.4);
    camera.position.set(0, 3.8, 12.5);
    S.orbit.target.set(0, 2.0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 14;
    const fmt = (x) =>
      x >= 1e6
        ? `${+(x / 1e6).toPrecision(2)} million`
        : x >= 1000
          ? Math.round(x).toLocaleString("en-IN")
          : Math.round(x);
    const show = () => {
      const acid = ph < 7,
        steps = Math.abs(7 - ph),
        // one dot at pH 5 (or 9 for a base), ten times as many for every step further away
        want = steps < 2 ? 0 : Math.round(Math.min(MAXD, Math.pow(10, steps - 2))),
        near = PH_ITEMS.reduce((a, b) => (Math.abs(b[0] - ph) < Math.abs(a[0] - ph) ? b : a));
      n = want;
      dots.count = n;
      mat.color.set(acid ? 0xff5a4a : 0x4aa0ff);
      glass.liquid.material.color.set(chemRamp(T, UI, ph));
      pointer.position.set(-2.15, ph * 0.28 - 0.1, 0);
      pointTag.position.y = ph * 0.28 - 0.1;
      chemRename(pointTag, `pH ${ph} · ${ph === 7 ? "neutral" : acid ? "acid" : "base"}`);
      chemRename(
        dotTag,
        steps < 2
          ? "Too few to see"
          : steps > 5
            ? `${acid ? "H⁺" : "OH⁻"}: far more!`
            : `Dots: ${acid ? "H⁺" : "OH⁻"} bits`,
      );
      S.say(
        ph === 7
          ? "pH 7 is neutral, like water: H⁺ and OH⁻ are equal. Slide to climb the ladder: ten times more each step."
          : `pH ${ph} is ${acid ? "an acid" : "a base"}: ${fmt(Math.pow(10, steps))} times the ${acid ? "H⁺" : "OH⁻"} of water, ten times more each step. Like ${near[1]}. Dots are not to scale.`,
      );
    };
    S.frame((dt, t) => {
      for (let i = 0; i < n; i++) {
        const [x, y, z, p] = spots[i],
          w = S.calm ? 0 : 0.04;
        m4.makeTranslation(
          x + Math.sin(t * 1.3 + p) * w,
          y + Math.cos(t * 1.1 + p * 2) * w,
          z + Math.sin(t + p * 3) * w,
        );
        dots.setMatrixAt(i, m4);
      }
      dots.instanceMatrix.needsUpdate = true;
    });
    slider = S.slider("pH", [0, 14, 3, 1], "", (v) => ((ph = v), show()));
    S.buttons([
      ["Water ×10", () => slider.set(ph < 7 ? Math.min(7, ph + 1) : Math.max(7, ph - 1))],
      ["Acid ↔ base", () => slider.set(14 - ph)],
    ]);
    // the ladder rungs light up the one the glass sits on
    S.frame(() => rungs.forEach((m, k) => m.scale.setScalar(Math.abs(k - ph) < 0.5 ? 1.35 : 1)));
    life4Lift(S);
  },
};

/* chemistry.carbon-chemistry: how a longer chain of carbons changes a fuel */
const CHAIN_NAMES = ["", "Methane", "Ethane", "Propane", "Butane", "Pentane", "Hexane", "Heptane", "Octane"];
const chainKind = (n) =>
  n <= 4
    ? ["gas", "A gas at room temperature. Cooking gas (LPG) is mostly propane and butane."]
    : n <= 8
      ? ["runny liquid", "A runny liquid that burns fast. Petrol is a mix of chains this long."]
      : n <= 16
        ? ["liquid", "A thicker liquid. Kerosene and diesel are mixes of chains this long."]
        : n <= 19
          ? ["thick oil", "A thick, greasy oil. It pours slowly."]
          : ["solid wax", "A soft solid. Candle wax is a mix of chains about this long."];
SIMS["chain-length-ladder"] = {
  title: "Longer chains, different fuels",
  run(S) {
    const { T, scene, camera } = S,
      chain = new T.Group(),
      jar = chemGlass(T, 0.9, 2, 0xffffff, 0),
      jarFill = jar.liquid,
      puffs = Array.from({ length: 14 }, () => new T.Mesh(new T.SphereGeometry(0.1, 10, 8), simMat(T, 0xeeeeee, 0.3))),
      carbon = new T.SphereGeometry(0.2, 16, 12),
      hydro = new T.SphereGeometry(0.12, 12, 8),
      cMat = simMat(T, 0x5a6070, 0.4),
      hMat = simMat(T, 0xf4f4f4, 0.4),
      rod = simMat(T, 0xcfd6e4, 0.6),
      name = chemName(S, "Heptane · 7 carbons", [-0.6, 4.1, 0], 0.55),
      kindTag = chemName(S, "Jar: runny liquid", [3.3, 2.7, 0], 0.4);
    chemName(S, "Carbon: grey", [-2.6, 3.0, 0], 0.4);
    chemName(S, "Hydrogen: white", [0.2, 3.0, 0], 0.4);
    let n = 5,
      formula = false;
    S.ambient.intensity = 1.3;
    chemBench(S, 12, 5);
    jar.group.position.set(3.3, 0, 0.4);
    scene.add(chain, jar.group, ...puffs);
    camera.position.set(0, 2.6, 10.6);
    S.orbit.target.set(0.4, 1.3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 14;
    // a zigzag of carbons, each with two hydrogens (and one more at each end): the real shape of a straight chain
    const draw = () => {
      chain.clear();
      const step = 0.52,
        k = Math.min(1.4, 6.4 / (n * step)),
        pts = Array.from(
          { length: n },
          (_, i) => new T.Vector3((i - (n - 1) / 2) * step, (i % 2 ? 0.15 : -0.15) + 1.2, 0),
        );
      pts.forEach((p, i) => {
        const c = new T.Mesh(carbon, cMat);
        c.position.copy(p);
        chain.add(c);
        if (i) chain.add(simRod(T, pts[i - 1], p, 0.05, rod));
        const up = i % 2 ? 1 : -1,
          hs = [
            [0, up * 0.45, 0.4],
            [0, up * 0.45, -0.4],
          ];
        if (i === 0) hs.push([-0.4, -up * 0.15, 0]);
        if (i === n - 1) hs.push([0.4, up * 0.2 - 0.0, 0]);
        if (n === 1) hs.push([0.4, -0.3, 0.3], [-0.4, -0.3, -0.3]);
        for (const h of hs) {
          const m = new T.Mesh(hydro, hMat),
            to = p.clone().add(new T.Vector3(...h));
          m.position.copy(to);
          chain.add(m, simRod(T, p, to, 0.035, rod));
        }
      });
      chain.scale.setScalar(k);
      chain.position.set(-1.1, 1.5 - 1.2 * k, 0);
      const [state, why] = chainKind(n);
      chemRename(name, n < 9 ? `${CHAIN_NAMES[n]} · ${n} carbon${n > 1 ? "s" : ""}` : `${n} carbons`);
      chemRename(kindTag, `Jar: ${state}`);
      jarFill.visible = state !== "gas";
      jarFill.scale.set(
        state === "solid wax" ? 1 : 0.96,
        state === "solid wax" ? 0.85 : 0.7,
        state === "solid wax" ? 1 : 0.96,
      );
      jarFill.material.color.set(state === "solid wax" ? 0xf3ead2 : n <= 8 ? 0xf2e6a0 : n <= 16 ? 0xe0b040 : 0xa8741c);
      puffs.forEach((m) => (m.visible = state === "gas"));
      S.say(
        `${why}${formula ? ` Formula: C${n > 1 ? n : ""}H${2 * n + 2}.` : ""} Real fuels are mixes of many lengths.`,
      );
    };
    S.frame((dt, t) => {
      puffs.forEach((m, i) => {
        const w = S.calm ? 0 : t;
        m.position.set(
          3.3 + Math.sin(w * 0.9 + i * 2.1) * 0.55,
          0.3 + ((w * 0.35 + i * 0.13) % 1.4) + (S.calm ? i * 0.1 : 0),
          0.4 + Math.cos(w * 0.7 + i) * 0.55,
        );
      });
    });
    S.slider("Carbons in the chain", [1, 30, 5, 1], "", (v) => ((n = v), draw()));
    S.toggle("Show the formula", false, (on) => ((formula = on), draw()));
    life4Lift(S);
  },
};

/* chemistry.chemistry-of-earth-and-space: a hundred grains of air */
SIMS["hundred-grains-of-air"] = {
  title: "A box of air, grain by grain",
  run(S) {
    const { T, scene, camera } = S,
      MAX = 2500,
      box = new T.Mesh(
        new T.BoxGeometry(5, 5, 5),
        new T.MeshStandardMaterial({
          color: 0xdfefff,
          transparent: true,
          opacity: 0.12,
          depthWrite: false,
          side: T.DoubleSide,
        }),
      ),
      frame = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(5, 5, 5)),
        new T.LineBasicMaterial({ color: 0x9fb4d8 }),
      ),
      grains = new T.InstancedMesh(new T.SphereGeometry(1, 12, 8), simMat(T, 0xffffff, 0.35), MAX),
      rnd = atomRnd(11),
      // each grain: place, wobble phase, which gas
      spots = Array.from({ length: MAX }, () => [
        (rnd() - 0.5) * 4.6,
        (rnd() - 0.5) * 4.6,
        (rnd() - 0.5) * 4.6,
        rnd() * 6.28,
      ]),
      kinds = new Array(MAX),
      colours = {
        N: new T.Color(0x4a6cff),
        O: new T.Color(0xff4338),
        Ar: new T.Color(0x9fe070),
        C: new T.Color(0xffffff),
      },
      m4 = new T.Matrix4(),
      tagC = chemName(S, "the one CO₂", [0, 0, 0], 0.4),
      tagO = chemName(S, "Red: oxygen", [0, 3.3, 0], 0.4);
    chemName(S, "Blue: nitrogen", [-3.3, 3.3, 0], 0.4);
    chemName(S, "Green: argon", [3.3, 3.3, 0], 0.4);
    chemName(S, "Box of air, not to scale", [0, -3.3, 0], 0.4);
    let n = 100,
      noOxygen = false,
      count = { N: 0, O: 0, Ar: 0, C: 0 };
    S.ambient.intensity = 1.3;
    scene.add(box, frame, grains);
    S.orbit.target.set(0, 0, 0);
    camera.position.set(0, 1.5, 14);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    const fill = () => {
      // shares of air by number of molecules: nitrogen 78.08, oxygen 20.95, argon 0.93, carbon dioxide 0.042 (%)
      const cO2 = n >= 2400 ? 1 : 0,
        cAr = Math.max(1, Math.round(n * 0.0093)),
        cO = Math.round(n * 0.2095),
        cN = n - cO - cAr - cO2;
      count = { N: cN, O: cO, Ar: cAr, C: cO2 };
      let k = 0;
      for (const [key, c] of Object.entries(count)) for (let i = 0; i < c; i++) kinds[k++] = key;
      grains.count = n;
      for (let i = 0; i < n; i++) grains.setColorAt(i, colours[kinds[i]]);
      grains.instanceColor.needsUpdate = true;
      show();
    };
    const radius = () => (n <= 100 ? 0.2 : n <= 1000 ? 0.1 : 0.065);
    const show = () => {
      const left = noOxygen ? n - count.O : n;
      tagO.visible = !noOxygen;
      chemRename(tagC, count.C ? "the one CO₂" : "");
      S.say(
        (noOxygen
          ? `${left} grains left. Without the ${count.O} oxygen grains, a fire would go out and we could not breathe.`
          : `Of ${left} grains, about 4 in 5 are nitrogen and 1 in 5 oxygen. CO₂ is about 1 in 2 500${n < 2400 ? ": add more grains to see it" : ": the white grain"}.`) +
          " Water vapour is not drawn.",
      );
    };
    S.frame((dt, t) => {
      const r = radius(),
        w = S.calm ? 0 : 0.12;
      for (let i = 0; i < n; i++) {
        const [x, y, z, p] = spots[i],
          gone = noOxygen && kinds[i] === "O";
        m4.makeScale(
          gone ? 0.0001 : r * (kinds[i] === "C" ? 1.6 : 1),
          gone ? 0.0001 : r * (kinds[i] === "C" ? 1.6 : 1),
          gone ? 0.0001 : r * (kinds[i] === "C" ? 1.6 : 1),
        );
        m4.setPosition(
          x + Math.sin(t * 2 + p) * w,
          y + Math.cos(t * 1.7 + p * 2) * w,
          z + Math.sin(t * 1.3 + p * 3) * w,
        );
        grains.setMatrixAt(i, m4);
        if (kinds[i] === "C") tagC.position.set(x, y + 0.5, z);
      }
      grains.instanceMatrix.needsUpdate = true;
    });
    S.slider("Grains in the box", [100, 2500, 100, 100], "", (v) => ((n = v), fill()));
    S.toggle("Take out the oxygen", false, (on) => ((noOxygen = on), show()));
    life4Lift(S);
  },
};

/* chemistry.electrochemistry: a lemon cell. Electrons run in the wire, ions run in the lemon */
// [metal that gives electrons, other metal, volts from one lemon (about: it changes with the lemon), colours]
const LEMON_PAIRS = [
  ["Zinc", "Copper", 0.9, 0xb9c0c8, 0xc87533],
  ["Magnesium", "Copper", 1.5, 0xe2e5e8, 0xc87533],
  ["Iron", "Copper", 0.6, 0x7a7d82, 0xc87533],
  ["Copper", "Copper", 0, 0xc87533, 0xc87533],
];
// a path along points [[x, y], …]: a cumulative length for each point, and where a share (0 to 1) of the way along is
const chemPath = (T, pts) => {
  const v = pts.map(([x, y]) => new T.Vector3(x, y, 0)),
    cum = [0];
  for (let i = 1; i < v.length; i++) cum.push(cum[i - 1] + v[i].distanceTo(v[i - 1]));
  return {
    v,
    len: cum[cum.length - 1],
    at(share, out) {
      const d = (((share % 1) + 1) % 1) * cum[cum.length - 1];
      let i = 1;
      while (i < cum.length - 1 && cum[i] < d) i++;
      return out.lerpVectors(v[i - 1], v[i], (d - cum[i - 1]) / (cum[i] - cum[i - 1] || 1));
    },
  };
};
SIMS["lemon-cell"] = {
  title: "A battery made from a lemon",
  run(S) {
    const { T, scene, camera } = S,
      group = new T.Group(),
      wire = simMat(T, 0x4a3a30, 0.7),
      lemonMat = new T.MeshStandardMaterial({
        color: 0xf2d43a,
        roughness: 0.55,
        transparent: true,
        opacity: 0.55,
        depthWrite: false,
      }),
      eMesh = new T.InstancedMesh(new T.SphereGeometry(0.075, 8, 6), new T.MeshBasicMaterial({ color: 0xffe14a }), 200),
      iMesh = new T.InstancedMesh(new T.SphereGeometry(0.11, 10, 8), new T.MeshBasicMaterial({ color: 0x57e08a }), 200),
      aTag = chemName(S, "Magnesium strip", [0, 0, 0], 0.42),
      bTag = chemName(S, "Copper strip", [0, 0, 0], 0.42),
      lemonTag = chemName(S, "Lemon (acid juice)", [0, 0, 0], 0.42),
      wireTag = chemName(S, "Wire", [0, 0, 0], 0.42),
      meterTag = chemName(S, "Meter: volts", [0, 0, 0], 0.42),
      eTag = chemName(S, "Yellow: electrons", [0, 0, 0], 0.42),
      iTag = chemName(S, "Green: ions", [0, 0, 0], 0.42),
      m4 = new T.Matrix4(),
      v3 = new T.Vector3();
    let pair = 0,
      n = 2,
      age = 0,
      eDots = [], // { path, share }
      iDots = [],
      volts = 0;
    S.ambient.intensity = 1.3;
    chemBench(S, 14, 6);
    scene.add(group, eMesh, iMesh);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    const wireOn = (pts) => {
      const p = chemPath(T, pts);
      for (let i = 1; i < p.v.length; i++) group.add(simRod(T, p.v[i - 1], p.v[i], 0.04, wire));
      return p;
    };
    const build = () => {
      group.clear();
      eDots = [];
      iDots = [];
      const [aName, bName, v1, aCol, bCol] = LEMON_PAIRS[pair],
        xs = Array.from({ length: n }, (_, k) => (k - (n - 1) / 2) * 3),
        top = 2.4,
        strips = [],
        addDots = (list, path, per) => {
          const c = Math.max(2, Math.round(path.len * per));
          for (let i = 0; i < c; i++) list.push({ path, share: i / c });
        };
      volts = v1 * n;
      xs.forEach((x, k) => {
        const lemon = new T.Mesh(new T.SphereGeometry(1, 32, 20), lemonMat),
          a = new T.Mesh(new T.BoxGeometry(0.14, 1.9, 0.5), simMat(T, aCol, 0.35)),
          b = new T.Mesh(new T.BoxGeometry(0.14, 1.9, 0.5), simMat(T, bCol, 0.35));
        lemon.scale.set(1.3, 0.95, 0.95);
        lemon.position.set(x, 1, 0);
        a.position.set(x - 0.5, top - 0.95, 0);
        b.position.set(x + 0.5, top - 0.95, 0);
        a.scale.x = 1 - 0.55 * (age / 100) * (v1 > 0 ? 1 : 0);
        group.add(lemon, a, b);
        strips.push(a);
        // ions: through the lemon, from the metal that gives electrons towards the other
        if (v1 > 0)
          addDots(
            iDots,
            chemPath(T, [
              [x - 0.5, 1],
              [x + 0.5, 1],
            ]),
            3,
          );
      });
      // electrons: out of the first giving metal, through the meter, into the last other metal; and between lemons
      const meterY = 3.2;
      addDots(
        eDots,
        wireOn([
          [xs[0] - 0.5, top],
          [xs[0] - 0.5, meterY],
          [-0.5, meterY],
        ]),
        2.5,
      );
      addDots(
        eDots,
        wireOn([
          [0.5, meterY],
          [xs[n - 1] + 0.5, meterY],
          [xs[n - 1] + 0.5, top],
        ]),
        2.5,
      );
      for (let k = 0; k < n - 1; k++)
        addDots(
          eDots,
          wireOn([
            [xs[k + 1] - 0.5, top],
            [xs[k + 1] - 0.5, 2.9],
            [xs[k] + 0.5, 2.9],
            [xs[k] + 0.5, top],
          ]),
          2.5,
        );
      const meter = new T.Mesh(new T.BoxGeometry(1.6, 0.7, 0.4), simMat(T, 0x30343c, 0.5)),
        needle = new T.Mesh(new T.BoxGeometry(1.3, 0.12, 0.45), simMat(T, 0x57e08a, 0.4));
      meter.position.set(0, meterY + 0.35, 0);
      needle.scale.x = Math.min(1, volts / 4.5) + 0.001;
      needle.position.set(-0.65 + 0.65 * needle.scale.x, meterY + 0.35, 0);
      group.add(meter, needle);
      eMesh.count = eDots.length;
      iMesh.count = iDots.length;
      // the view sits a little lower so the action is in the top of the picture, clear of the text
      camera.position.set(0, 3.4, 9.5 + n * 1.5);
      S.orbit.target.set(0, 0.9, 0);
      aTag.position.set(xs[0] - 1.6, 2.0, 0.6);
      bTag.position.set(xs[0] + 1.7, 2.0, 0.6);
      lemonTag.position.set(xs[0], -0.55, 0.9);
      wireTag.position.set(xs[0] - 1.3, 3.0, 0);
      meterTag.position.set(0, 4.5, 0);
      eTag.position.set(-3.0, 5.2, 0);
      iTag.position.set(3.0, 5.2, 0);
      chemRename(aTag, `${aName} strip`);
      chemRename(bTag, `${bName} strip`);
      S.say(
        volts
          ? `About ${+volts.toFixed(1)} volts. ${aName} gives the electrons and is slowly used up. The lemon is only the path.${n > 1 ? " Lemons in a row push harder." : ""}`
          : "Two bits of the same metal give nothing, even in the lemon. The two metals must be different.",
      );
    };
    S.frame((dt) => {
      const speed = S.calm || !volts ? 0 : 0.12 + 0.05 * Math.min(volts, 4.5);
      eDots.forEach((d, i) => {
        d.share += ((speed * dt) / Math.max(0.5, d.path.len)) * 2.2;
        m4.makeTranslation(...d.path.at(d.share, v3).toArray());
        eMesh.setMatrixAt(i, m4);
      });
      iDots.forEach((d, i) => {
        d.share += ((speed * dt) / Math.max(0.5, d.path.len)) * 1.4;
        d.path.at(d.share, v3);
        m4.makeTranslation(v3.x, v3.y + Math.sin(i * 2.3) * 0.3, Math.cos(i * 1.7) * 0.35);
        iMesh.setMatrixAt(i, m4);
      });
      eMesh.instanceMatrix.needsUpdate = iMesh.instanceMatrix.needsUpdate = true;
    });
    S.slider("Lemons in a row", [1, 3, 2, 1], "", (v) => ((n = v), build()));
    S.slider("Time passes", [0, 100, 0, 5], "", (v) => ((age = v), build()));
    S.buttons(LEMON_PAIRS.map(([a, b], i) => [`${a} + ${b}`, () => ((pair = i), build())]));
  },
};

/* chemistry.reaction-speed: particles meet, and some meetings are hard enough to react */
SIMS["meeting-party"] = {
  title: "Particles meeting",
  run(S) {
    const { T, scene, camera } = S,
      SIDE = 2.6, // half the width of the box
      R = 0.17,
      MAX = 120,
      HARD = 2.2, // how fast two must meet (relative speed) to react, in the units of the picture
      rnd = atomRnd(5),
      inst = new T.InstancedMesh(new T.SphereGeometry(R, 14, 10), simMat(T, 0xffffff, 0.35), MAX),
      colour = [new T.Color(0x3d7bff), new T.Color(0xffc21a), new T.Color(0x35d070)],
      box = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(SIDE * 2, SIDE * 2, SIDE * 2)),
        new T.LineBasicMaterial({ color: 0x9fb4d8 }),
      ),
      graphLine = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0x35d070 })),
      graphFrame = new T.LineSegments(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0x9fb4d8 })),
      graphTag = chemName(S, "Green made, over time", [0, 4.5, 0], 0.4),
      m4 = new T.Matrix4(),
      ps = [];
    let each = 30,
      warm = 3,
      meet = 0,
      hit = 0,
      clock = 0,
      sample = 0,
      series = [],
      graph = false;
    S.ambient.intensity = 1.3;
    scene.add(inst, box, graphLine, graphFrame);
    camera.position.set(0, 1.6, 14);
    S.orbit.target.set(0, 0.4, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 19;
    chemName(S, "Blue particles", [-3.4, -3.3, 0], 0.4);
    chemName(S, "Yellow particles", [0, -3.3, 0], 0.4);
    chemName(S, "Green: made", [3.4, -3.3, 0], 0.4);
    chemName(S, "Box (not to scale)", [0, 3.3, 0], 0.4);
    const speedOf = () => 0.4 + warm * 0.22; // the typical speed of a particle
    const fill = () => {
      ps.length = 0;
      for (let i = 0; i < each * 2; i++) {
        const dir = new T.Vector3(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).normalize();
        ps.push({
          p: new T.Vector3((rnd() * 2 - 1) * (SIDE - R), (rnd() * 2 - 1) * (SIDE - R), (rnd() * 2 - 1) * (SIDE - R)),
          v: dir.multiplyScalar(speedOf() * (0.5 + rnd())),
          k: i % 2,
        });
      }
      meet = hit = clock = sample = 0;
      series = [0];
      inst.count = ps.length;
      show();
    };
    const step = (h) => {
      const d = new T.Vector3(),
        rel = new T.Vector3();
      for (const q of ps) {
        q.p.addScaledVector(q.v, h);
        for (const a of ["x", "y", "z"]) {
          if (Math.abs(q.p[a]) > SIDE - R) {
            q.p[a] = Math.sign(q.p[a]) * (SIDE - R);
            q.v[a] *= -1;
          }
        }
      }
      for (let i = 0; i < ps.length; i++)
        for (let j = i + 1; j < ps.length; j++) {
          const a = ps[i],
            b = ps[j];
          d.subVectors(b.p, a.p);
          const dist = d.length();
          if (dist >= 2 * R || dist === 0) continue;
          d.divideScalar(dist);
          rel.subVectors(a.v, b.v);
          const along = rel.dot(d);
          if (along <= 0) continue; // already moving apart
          if (a.k + b.k === 1) {
            meet++;
            if (rel.length() > HARD) {
              hit++;
              a.k = b.k = 2;
            }
          }
          a.v.addScaledVector(d, -along);
          b.v.addScaledVector(d, along);
        }
      clock += h;
      if (clock >= sample) {
        sample += 0.5;
        series.push(ps.filter((q) => q.k === 2).length / ps.length);
        if (series.length > 80) series.shift();
      }
    };
    const show = () => {
      const done = ps.filter((q) => q.k === 2).length / 2;
      S.say(
        done >= each
          ? "All used up. Press Refill to go again."
          : `Blue and yellow make green when they meet hard enough. So far ${meet} meetings, ${hit} hard enough. Warmer means faster. Few dots stand for very many.`,
      );
      graphLine.visible = graphFrame.visible = graphTag.visible = graph;
      const pts = [];
      series.forEach((y, i) => pts.push(-2.6 + (i / 79) * 5.2, 3.8 + y * 0.7 * 1.0, 0));
      graphLine.geometry.setAttribute("position", new T.Float32BufferAttribute(pts, 3));
      graphFrame.geometry.setAttribute(
        "position",
        new T.Float32BufferAttribute([-2.6, 3.8, 0, 2.6, 3.8, 0, -2.6, 3.8, 0, -2.6, 4.55, 0], 3),
      );
    };
    const draw = () => {
      ps.forEach((q, i) => {
        m4.makeTranslation(q.p.x, q.p.y, q.p.z);
        inst.setMatrixAt(i, m4);
        inst.setColorAt(i, colour[q.k]);
      });
      inst.instanceMatrix.needsUpdate = true;
      inst.instanceColor.needsUpdate = true;
    };
    let shown = 0;
    S.frame((dt) => {
      if (!S.calm) {
        step(Math.min(dt, 1 / 30) * 0.7);
        step(Math.min(dt, 1 / 30) * 0.7);
      }
      draw();
      if (++shown % 8 === 0) show();
    });
    S.slider("Warmth", [1, 5, 3, 1], "", (v) => {
      const k = (0.4 + v * 0.22) / speedOf();
      warm = v;
      ps.forEach((q) => q.v.multiplyScalar(k));
      show();
    });
    S.slider("Crowd (each kind)", [10, 60, 30, 10], "", (v) => ((each = v), fill()));
    const rows = [["Refill", fill]];
    if (S.calm)
      rows.push([
        "Next moment",
        () => {
          for (let i = 0; i < 60; i++) step(1 / 60);
          show();
        },
      ]);
    S.buttons(rows);
    S.toggle("Show the graph", false, (on) => ((graph = on), show()));
    life4Lift(S);
  },
};

/* chemistry.reaction-speed: the same chalk, cut small, has more outside for the liquid to touch */
SIMS["powder-or-lump"] = {
  title: "A lump or a powder",
  run(S) {
    const { T, scene, camera } = S,
      U = 0.26, // one little cube
      BIG = 8, // the lump is 8 × 8 × 8 little cubes
      cubes = new T.InstancedMesh(new T.BoxGeometry(U * 0.92, U * 0.92, U * 0.92), simMat(T, 0xffffff, 0.5), BIG ** 3),
      jar = chemGlass(T, 2.6, 3.8, 0xcfe6ff, 0.8),
      fizz = new T.InstancedMesh(new T.SphereGeometry(0.06, 8, 6), new T.MeshBasicMaterial({ color: 0xffffff }), 96),
      rnd = atomRnd(3),
      seeds = Array.from({ length: 96 }, () => [rnd() * 6.28, Math.sqrt(rnd()) * 1.5, rnd()]),
      outer = new T.Color(0xffc21a),
      inner = new T.Color(0x8a8f99),
      m4 = new T.Matrix4();
    let p = 1,
      bubbles = 12;
    S.ambient.intensity = 1.3;
    chemBench(S, 10, 6);
    jar.liquid.material.transparent = true;
    jar.liquid.material.opacity = 0.35;
    jar.liquid.material.depthWrite = false;
    scene.add(jar.group, cubes, fizz);
    chemName(S, "Chalk in vinegar", [0, 4.7, 0], 0.45);
    chemName(S, "Vinegar", [-3, 3.1, 1.5], 0.45);
    chemName(S, "Fizz bubbles", [3, 3.1, 1.5], 0.45);
    chemName(S, "Yellow: outside", [-2, -0.7, 2.6], 0.45);
    chemName(S, "Grey: inside", [2, -0.7, 2.6], 0.45);
    camera.position.set(0, 4, 12.5);
    S.orbit.target.set(0, 1.9, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    const cut = () => {
      const n = BIG / p;
      let k = 0;
      for (let gi = 0; gi < BIG; gi++)
        for (let gj = 0; gj < BIG; gj++)
          for (let gk = 0; gk < BIG; gk++) {
            const edge = [gi % n, gj % n, gk % n].some((c) => c === 0 || c === n - 1),
              shift = [gi, gj, gk].map((g) => (Math.floor(g / n) - (p - 1) / 2) * 0.13);
            m4.makeTranslation((gi - 3.5) * U + shift[0], 1.4 + (gj - 3.5) * U + shift[1], (gk - 3.5) * U + shift[2]);
            cubes.setMatrixAt(k, m4);
            cubes.setColorAt(k, edge ? outer : inner);
            k++;
          }
      cubes.instanceMatrix.needsUpdate = cubes.instanceColor.needsUpdate = true;
      bubbles = 12 * p;
      fizz.count = bubbles;
      S.say(
        p === 1
          ? "One whole lump: only the yellow outside touches the vinegar. Cut it and watch the fizz."
          : `${p ** 3} pieces of the same chalk: ${p} times as much outside, so the fizz is ${p} times as fast. Each cube stands for very many particles.`,
      );
    };
    S.frame((dt, t) => {
      for (let i = 0; i < bubbles; i++) {
        const [a, r, ph] = seeds[i],
          y = 0.5 + (S.calm ? ph : (t * 0.45 + ph) % 1) * 2.5;
        m4.makeTranslation(Math.cos(a) * r, y, Math.sin(a) * r);
        fizz.setMatrixAt(i, m4);
      }
      fizz.instanceMatrix.needsUpdate = true;
    });
    S.slider("Cuts", [0, 3, 0, 1], "", (v) => ((p = 2 ** v), cut()));
    life4Lift(S);
  },
};

/* chemistry.reaction-energy: the energy hill. The height is energy, not a real hill */
SIMS["energy-hill"] = {
  title: "The energy hill",
  run(S) {
    const { T, scene, camera } = S,
      G = 9,
      land = new T.Mesh(new T.BufferGeometry(), simMat(T, 0x5e8f4a, 0.9)),
      marble = new T.Mesh(new T.SphereGeometry(0.24, 20, 14), simMat(T, 0xe03a3a, 0.3)),
      glow = new T.Mesh(
        new T.SphereGeometry(1, 20, 14),
        new T.MeshBasicMaterial({ color: 0xff6a2a, transparent: true, opacity: 0.35, depthWrite: false }),
      ),
      level = new T.Mesh(new T.BoxGeometry(8.6, 0.03, 0.05), new T.MeshBasicMaterial({ color: 0xffffff })),
      sayTag = chemName(S, "takes in heat", [0, 0, 0], 0.4),
      hillTag = chemName(S, "Energy hill (not real)", [0, 0, 0], 0.4),
      marbleTag = chemName(S, "Marble", [0, 0, 0], 0.4),
      levelTag = chemName(S, "Start level", [0, 0, 0], 0.4);
    let end = -1.2,
      cat = false,
      push = 2.5,
      x = -2.7,
      v = 0,
      reacted = false,
      glowT = 0;
    S.ambient.intensity = 1.3;
    scene.add(land, marble, glow, level);
    chemName(S, "Reactants", [-3.2, -1.1, 0], 0.4);
    chemName(S, "Products", [3.2, -1.1, 0], 0.4);
    chemName(S, "Energy ↑", [-3.9, 3.2, 0], 0.4);
    camera.position.set(0, 1.5, 12.5);
    S.orbit.target.set(0, 1.2, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 16;
    const top = () => (cat ? Math.max(1.3, Math.max(end, 0) + 0.5) : Math.max(2.6, Math.max(end, 0) + 0.9)),
      sm = (a) => {
        const u = Math.max(0, Math.min(1, (a + 2.5) / 5));
        return u * u * (3 - 2 * u);
      },
      h = (a) =>
        end * sm(a) +
        (top() - end / 2) * Math.exp(-((a / 1.1) ** 2)) -
        0.35 * Math.exp(-(((a + 3.2) / 0.6) ** 2)) -
        0.35 * Math.exp(-(((a - 3.2) / 0.6) ** 2)) +
        0.25 * Math.max(0, Math.abs(a) - 4.1) ** 2,
      slope = (a) => (h(a + 0.01) - h(a - 0.01)) / 0.02;
    const shape = () => {
      const s = new T.Shape();
      s.moveTo(-4.6, -1.6);
      for (let a = -4.6; a <= 4.601; a += 0.1) s.lineTo(a, h(a));
      s.lineTo(4.6, -1.6);
      land.geometry.dispose();
      land.geometry = new T.ExtrudeGeometry(s, { depth: 1, bevelEnabled: false });
      land.position.z = -0.5;
      level.position.set(0, h(-3.2) + 0.02, 0.6);
      levelTag.position.set(0, h(-3.2) - 0.55, 0.6);
    };
    const place = () => {
      const g = slope(x),
        k = Math.sqrt(1 + g * g);
      marble.position.set(x - (g / k) * 0.24, h(x) + 0.24 / k, 0.2);
    };
    const show = () => {
      shape();
      hillTag.position.set(0, top() + 0.55, 0);
      chemRename(sayTag, end < -0.05 ? "gives out heat" : end > 0.05 ? "takes in heat" : "no change");
      sayTag.position.set(3.2, Math.max(end, 0) + 0.9, 0);
      glow.material.color.set(end < 0 ? 0xff6a2a : 0x4aa8ff);
      S.say(
        (end < 0
          ? "Products sit lower than the start: heat is given out (a hand-warmer)."
          : end > 0
            ? "Products sit higher than the start: heat is taken in (a cold pack)."
            : "Same height before and after.") +
          " Push the marble over the hill; a catalyst lowers it. Made-up numbers.",
      );
    };
    const start = () => {
      x = -2.7;
      v = 0;
      reacted = false;
      glowT = 0;
    };
    S.frame((dt) => {
      if (!S.calm || v !== 0) {
        const n = 6;
        for (let i = 0; i < n; i++) {
          const d = Math.min(dt, 1 / 30) / n;
          v += (-G * slope(x) - (x > 1.2 ? 1.8 : 0.3) * v) * d;
          x += v * d;
        }
      }
      x = Math.max(-4.3, Math.min(4.3, x));
      if (x > 0.9 && Math.abs(v) < 2 && !reacted && x > 2) reacted = true;
      if (reacted && x < 1) reacted = false;
      glowT = reacted ? Math.min(1, glowT + dt * 0.8) : Math.max(0, glowT - dt * 1.5);
      glow.position.set(3.2, h(3.2) + 0.2, 0.2);
      glow.scale.setScalar(0.01 + glowT * 1.1);
      place();
      marbleTag.position.set(marble.position.x, marble.position.y + 0.6, 0.2);
    });
    S.slider("Products' energy", [-2, 1.5, -1.2, 0.1], "", (val) => ((end = val), show(), place()));
    S.slider("Push", [0, 5, 2.5, 0.25], "", (val) => ((push = val), show()));
    S.buttons([
      [
        "Push!",
        () => {
          start();
          x = -2.7;
          v = Math.sqrt(2 * G * push);
        },
      ],
      ["Back to start", start],
    ]);
    S.toggle("Catalyst", false, (on) => ((cat = on), show(), place()));
    life4Lift(S);
  },
};

/* changes.fire: the fire triangle. Fuel, air, heat: take one away and the fire goes out */
SIMS["fire-triangle"] = {
  title: "The fire triangle",
  run(S) {
    const { T, scene, camera } = S,
      logs = Array.from({ length: 3 }, (_, i) => {
        const m = new T.Mesh(new T.CylinderGeometry(0.17, 0.17, 1.8, 10), simMat(T, 0x6b4426, 0.9));
        m.rotation.z = Math.PI / 2;
        m.rotation.y = (i - 1) * 0.9;
        m.position.y = 0.2 + (i === 1 ? 0.3 : 0);
        scene.add(m);
        return m;
      }),
      flame = new T.Group(),
      cones = [
        [0xff7a1a, 0.62, 1.7],
        [0xffc21a, 0.42, 1.25],
        [0xfff4b0, 0.24, 0.8],
      ].map(([c, r, h]) => {
        const m = new T.Mesh(
          new T.ConeGeometry(r, h, 16),
          new T.MeshBasicMaterial({
            color: c,
            transparent: true,
            opacity: r > 0.5 ? 0.85 : 0.75,
            depthWrite: false,
            blending: r > 0.5 ? T.NormalBlending : T.AdditiveBlending,
          }),
        );
        m.renderOrder = r > 0.5 ? 1 : 2;
        m.position.y = h / 2;
        m.userData.h = h;
        flame.add(m);
        return m;
      }),
      smoke = Array.from({ length: 8 }, () => {
        const m = new T.Mesh(
          new T.SphereGeometry(0.22, 10, 8),
          new T.MeshBasicMaterial({ color: 0x9a9a9a, transparent: true, opacity: 0.35, depthWrite: false }),
        );
        scene.add(m);
        return m;
      }),
      // the triangle: Fuel bottom left, Air bottom right, Heat at the top
      corners = [
        [-1.3, 3.0],
        [1.3, 3.0],
        [0, 5.2],
      ],
      names = ["Fuel", "Air", "Heat"],
      balls = corners.map(([cx, cy]) => {
        const m = new T.Mesh(new T.SphereGeometry(0.2, 16, 12), simMat(T, 0x35d070, 0.4));
        m.position.set(cx, cy, 0);
        scene.add(m);
        return m;
      }),
      bars = [
        [0, 1],
        [1, 2],
        [2, 0],
      ].map(([a, b]) => {
        const m = simRod(
          T,
          new T.Vector3(...corners[a], 0),
          new T.Vector3(...corners[b], 0),
          0.07,
          new T.MeshBasicMaterial({ color: 0xffc21a }),
        );
        scene.add(m);
        return m;
      }),
      tags = corners.map(([cx, cy], i) =>
        chemName(S, `No ${names[i].toLowerCase()}!`, [cx * 1.35, cy + (i === 2 ? 0.5 : -0.5), 0], 0.45),
      ),
      smokeTag = chemName(S, "Smoke", [-1.7, 1.5, 0], 0.45),
      level = [80, 80, 80],
      sliders = [];
    S.ambient.intensity = 1.2;
    chemBench(S, 8, 5);
    scene.add(flame);
    chemName(S, "Logs (fuel)", [0, -0.5, 1.3], 0.45);
    chemName(S, "Fire triangle", [0, 3.7, 0], 0.45);
    const flameTag = chemName(S, "Flame", [1.6, 1.4, 0], 0.45);
    camera.position.set(0, 3.4, 11.5);
    S.orbit.target.set(0, 2.6, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 16;
    const inten = () => Math.max(0, (Math.min(...level) - 12) / 68);
    const show = () => {
      const missing = level.findIndex((l) => l < 12),
        gone = missing >= 0;
      balls.forEach((m, i) => m.material.color.set(level[i] < 12 ? 0xe03a3a : 0x35d070));
      bars.forEach((m, i) => (m.visible = !gone || ![i, (i + 1) % 3].includes(missing)));
      tags.forEach((t, i) => chemRename(t, level[i] < 12 ? `No ${names[i].toLowerCase()}!` : names[i]));
      logs.forEach((m) => m.scale.set(1, Math.max(0.05, level[0] / 100), 1));
      S.say(
        gone
          ? `Out! No ${["fuel", "air", "heat"][missing]}. Water cools wood and paper; on burning oil use a lid, never water.`
          : "A fire needs all three: fuel, air with oxygen, and heat (green = there). Take one away and it goes out. Never light fires to try this.",
      );
    };
    S.frame((dt, t) => {
      const i = inten(),
        w = S.calm ? 0 : 1;
      flame.visible = flameTag.visible = i > 0;
      cones.forEach((m, k) => {
        const f = 0.9 + 0.1 * Math.sin(t * (9 + k * 3) + k) * w;
        m.scale.set(
          f * (0.5 + 0.5 * i) * (1 + 0.05 * Math.sin(t * 7 + k) * w),
          (0.25 + 0.75 * i) * f,
          f * (0.5 + 0.5 * i),
        );
        m.position.y = (m.userData.h * m.scale.y) / 2;
      });
      flame.position.y = 0.45;
      flame.scale.setScalar(1.5);
      smoke.forEach((m, k) => {
        const on = i < 0.4 && level[0] > 12 && Math.min(level[1], level[2]) < 30 && i > 0;
        m.visible = smokeTag.visible = on;
        m.position.set(Math.sin(t * 0.8 + k) * 0.3 * w, 1 + ((S.calm ? k / 8 : t * 0.25 + k / 8) % 1) * 2.2, 0);
      });
    });
    ["Fuel", "Air", "Heat"].forEach((nm, k) =>
      sliders.push(S.slider(nm, [0, 100, 80, 5], "", (v) => ((level[k] = v), show()))),
    );
    S.buttons([
      ["Lid on", () => sliders[1].set(0)],
      ["Water on", () => sliders[2].set(0)],
      ["Take fuel", () => sliders[0].set(0)],
      ["Reset", () => sliders.forEach((s) => s.set(80))],
    ]);
    life4Lift(S);
  },
};

/* life-chemistry.molecules-of-life: the same glucose joined one way (starch, a coil) or the other (cellulose, straight) */
SIMS["starch-or-cellulose"] = {
  title: "Same sugar, two chains",
  run(S) {
    const { T, scene, camera } = S,
      group = new T.Group(),
      bead = new T.SphereGeometry(0.25, 16, 12),
      stub = new T.ConeGeometry(0.09, 0.3, 8),
      rod = simMat(T, 0xcfd6e4, 0.6),
      hb = simMat(T, 0x9fd0ff, 0.5),
      rnd = atomRnd(9),
      name = chemName(S, "Cellulose: straight", [0, 2.9, 0], 0.5),
      tieTag = chemName(S, "Blue lines: ties", [2.4, 2.2, 0], 0.45),
      iodineTag = chemName(S, "Iodine", [-2.4, 2.2, 0], 0.45);
    chemName(S, "Bead: one glucose", [-2.4, -2.1, 1], 0.45);
    chemName(S, "Orange: side arm", [2.4, -2.1, 1], 0.45);
    let units = 16,
      starch = true,
      iodine = false;
    S.ambient.intensity = 1.3;
    scene.add(group);
    camera.position.set(2, 6, 10);
    S.orbit.target.set(0, 0.4, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    const add = (pts, ups, tint) => {
      pts.forEach((p, i) => {
        const b = new T.Mesh(bead, simMat(T, tint, 0.4)),
          s = new T.Mesh(stub, simMat(T, 0xff7a5a, 0.5));
        b.position.copy(p);
        // the little arm on each glucose points out of the chain, one way or the other
        s.position.copy(p).addScaledVector(ups[i], 0.38);
        s.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), ups[i]);
        group.add(b, s);
        if (i) group.add(simRod(T, pts[i - 1], p, 0.05, rod));
      });
    };
    const draw = () => {
      group.clear();
      const blue = starch && iodine,
        tint = blue ? 0x2a2f6a : 0xe8c878;
      if (starch) {
        // a coil: six glucose to a turn, the axis lying along x
        const R = 0.75,
          pts = Array.from({ length: units }, (_, k) => {
            const a = (k * Math.PI) / 3;
            return new T.Vector3((k - (units - 1) / 2) * 0.17, Math.cos(a) * R, Math.sin(a) * R);
          }),
          ups = pts.map((p) => new T.Vector3(0, p.y, p.z).normalize());
        add(pts, ups, tint);
        if (iodine)
          for (let k = 0; k < Math.floor(units / 2.2); k++) {
            const i = new T.Mesh(new T.SphereGeometry(0.17, 12, 10), simMat(T, 0x1a1030, 0.3));
            i.position.set((k - (Math.floor(units / 2.2) - 1) / 2) * 0.37, 0, 0);
            group.add(i);
          }
      } else {
        // three straight chains side by side, every second glucose turned over, joined by thin ties (hydrogen bonds)
        const step = 0.5,
          rows = [-1.1, 0, 1.1].map((z) =>
            Array.from(
              { length: units },
              (_, k) => new T.Vector3((k - (units - 1) / 2) * step, 0.1 * (k % 2 ? 1 : -1), z),
            ),
          );
        rows.forEach((pts) =>
          add(
            pts,
            pts.map((_, k) => new T.Vector3(0, k % 2 ? 1 : -1, 0)),
            tint,
          ),
        );
        for (let r = 0; r < 2; r++)
          for (let k = 0; k < units; k += 2) group.add(simRod(T, rows[r][k], rows[r + 1][k], 0.025, hb));
        if (iodine)
          for (let k = 0; k < 8; k++) {
            const i = new T.Mesh(new T.SphereGeometry(0.13, 10, 8), simMat(T, 0xa05a1c, 0.4));
            i.position.set((rnd() - 0.5) * units * step, 0.7 + rnd() * 0.6, (rnd() - 0.5) * 3);
            group.add(i);
          }
      }
      group.scale.setScalar(starch ? 1.5 : Math.min(1.1, 8.6 / (units * 0.5 + 0.5)));
      chemRename(name, starch ? "Starch: a coil" : "Cellulose: straight");
      tieTag.visible = !starch;
      iodineTag.visible = iodine;
      S.say(
        (starch
          ? "Glucose joined one way curls into a coil: starch, a food store. "
          : "Every second glucose is turned over, so chains lie straight and strong side by side: cotton, wood. ") +
          (iodine
            ? starch
              ? "Iodine slips into the coil: blue-black. "
              : "Iodine finds no coil: no blue-black. "
            : "") +
          "Real chains are far longer.",
      );
    };
    S.slider("Glucose joined", [2, 20, 16, 1], "", (v) => ((units = v), draw()));
    S.buttons([
      ["Starch", () => ((starch = true), draw())],
      ["Cellulose", () => ((starch = false), draw())],
    ]);
    S.toggle("Add iodine", false, (on) => ((iodine = on), draw()));
    life4Lift(S);
  },
};
