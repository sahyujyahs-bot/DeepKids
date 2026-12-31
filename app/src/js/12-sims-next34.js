/* 3D scenes about acids and bases, how fast reactions go, and polymers (lists: app/content/3d_sims/batch02.md; map:
   app/content/sims/map-next34.json). Engine and the way a scene is written: 12-sim-engine.js. Pieces reused from other files:
   life4Name and life4Lift (12-sims-life4.js), chemName, chemRename, chemRamp, chemGlass, CABBAGE (12-sims-chem.js). */

// where the camera stands and looks, then the view lifted so the picture sits in the top two thirds (make every name tag first)
const n34Stage = (S, cam, target, min, max) => {
  S.camera.position.set(...cam);
  S.orbit.target.set(...target);
  S.orbit.minDistance = min;
  S.orbit.maxDistance = max;
  life4Lift(S);
};
// a pool of small balls drawn at once: put(i, x, y, z, size) then show(n)
const n34Balls = (S, color, r, count, rough = 0.4) => {
  const { T } = S,
    mesh = new T.InstancedMesh(new T.SphereGeometry(r, 10, 8), simMat(T, color, rough), count),
    m = new T.Matrix4();
  mesh.frustumCulled = false;
  mesh.count = 0;
  S.scene.add(mesh);
  return {
    mesh,
    put: (i, x, y, z, s = 1) => mesh.setMatrixAt(i, m.makeScale(s, s, s).setPosition(x, y, z)),
    show(n) {
      mesh.count = n;
      mesh.instanceMatrix.needsUpdate = true;
    },
  };
};
// a tumbler of clear water with room to see balls inside it
const n34Tumbler = (T, r, h, x, z = 0) => {
  const g = new T.Group(),
    glass = new T.Mesh(
      new T.CylinderGeometry(r, r * 0.92, h, 32, 1, true),
      new T.MeshStandardMaterial({
        color: 0xdfefff,
        transparent: true,
        opacity: 0.25,
        roughness: 0.1,
        side: T.DoubleSide,
        depthWrite: false,
      }),
    ),
    water = new T.Mesh(
      new T.CylinderGeometry(r * 0.95, r * 0.87, h * 0.8, 32),
      new T.MeshStandardMaterial({
        color: 0x9fd0ff,
        transparent: true,
        opacity: 0.3,
        roughness: 0.3,
        depthWrite: false,
      }),
    );
  glass.position.y = h / 2;
  water.position.y = h * 0.4;
  g.add(water, glass);
  g.position.set(x, 0, z);
  return g;
};
// a little wobble for a ball that is never still: the same for the same i and t
const n34Wob = (i, t, a) => [
  Math.sin(t * 1.9 + i * 12.9) * a,
  Math.sin(t * 2.3 + i * 7.3) * a,
  Math.sin(t * 1.7 + i * 3.1) * a,
];
// a row of 14 coloured tiles for pH 0 to 14 with "Acid, Neutral, Base" above it and a pointer below; colourOf(ph) gives a colour.
// Gives { at(ph) moves the pointer, tag the pointer's name tag }
const n34Strip = (S, y, colourOf, below = 1.35) => {
  const { T, scene } = S,
    W = 0.62,
    mark = new T.Mesh(new T.ConeGeometry(0.26, 0.55, 16), simMat(T, 0xffffff, 0.4)),
    tag = chemName(S, "You are here", [0, y - below, 0.4], 0.5);
  for (let p = 0; p < 14; p++)
    scene.add(simShape(T, new T.BoxGeometry(W * 0.96, 0.5, 0.3), colourOf(p + 0.5), [(p - 6.5) * W, y, 0]));
  mark.position.y = y - 0.62;
  scene.add(mark);
  life4Name(S, "Acid", [-3, y + 0.75, 0.4], 0.5);
  life4Name(S, "Neutral", [0, y + 0.75, 0.4], 0.5);
  life4Name(S, "Base", [3, y + 0.75, 0.4], 0.5);
  return {
    tag,
    at(ph, words) {
      mark.position.x = (simClamp(ph, 0, 14) - 7) * W;
      tag.position.x = mark.position.x;
      chemRename(tag, words);
    },
  };
};

/* chemistry.acids-and-bases */

// the acid left after `scoops` of antacid: pH for a strong or a weak acid (a mild base powder never goes past about 10)
const n34Ph = (strong, b) => {
  const f = b / 8;
  if (strong) return f < 1 ? Math.min(4.2, 1.3 - Math.log10(Math.max(1 - f, 0.0006))) : 7 + 3 * simClamp((f - 1) * 3);
  if (f <= 0) return 3;
  if (f < 1) return Math.min(8.2, Math.max(3, 4.75 + Math.log10(f / (1 - f))));
  return 8.3 + 1.7 * simClamp((f - 1) * 3);
};
const n34Words = (ph) =>
  ph < 3
    ? "Still very acid: red."
    : ph < 5.5
      ? "Less acid now: pink to purple."
      : ph < 7.6
        ? "Cancelled: purple, neither."
        : "Too much powder: it turns blue.";
SIMS["antacid-showdown"] = {
  title: "Antacid showdown: cancelling an acid",
  run(S) {
    const { T, scene } = S,
      glass = chemGlass(T, 1.5, 3.2, 0xd7263d, 0.8),
      dish = simShape(T, new T.CylinderGeometry(1.2, 1.0, 0.3, 24), 0xb9b4a8, [4.2, 0.15, 0]),
      pile = n34Balls(S, 0xf6f3ea, 0.17, 44, 0.9),
      strip = n34Strip(S, 5.7, (p) => chemRamp(T, CABBAGE, p)),
      name = chemName(S, "Stomach acid", [0, -0.7, 1.2], 0.55),
      dishTag = life4Name(S, "Powder: look only", [4.2, 1.4, 0], 0.5);
    let scoops = 7,
      weakAcid = false,
      weakPowder = false,
      numbers = false;
    chemBench(S, 12, 6);
    glass.group.position.set(-0.4, 0, 0);
    scene.add(glass.group, dish);
    const draw = () => {
      const b = scoops * (weakPowder ? 0.5 : 1),
        ph = n34Ph(!weakAcid, b);
      glass.liquid.material.color.copy(chemRamp(T, CABBAGE, ph));
      for (let i = 0; i < 44; i++)
        pile.put(
          i,
          4.2 + ((i % 4) - 1.5) * 0.3,
          0.38 + Math.floor(i / 16) * 0.28,
          (Math.floor(i / 4) % 4) * 0.3 - 0.45,
        );
      pile.show(Math.round(scoops * 2.2));
      strip.at(ph, numbers ? `pH ${ph.toFixed(1)}` : "You are here");
      chemRename(name, weakAcid ? "Weak acid" : "Stomach acid");
      dishTag.userData.set(weakPowder ? "Weaker powder" : "Powder: look only");
      S.say(
        `${scoops} scoops in. ${n34Words(ph)} ${
          weakAcid
            ? "A weak acid needs just as much powder, but its colour moves sooner."
            : "A strong acid hardly changes until nearly all of it is cancelled."
        }`,
      );
    };
    n34Stage(S, [0, 5.2, 14.5], [0, 2.6, 0], 7, 22);
    S.slider("Scoops of powder", [0, 20, 7, 0.5], "", (v) => ((scoops = v), draw()));
    S.toggle("Weak acid", false, (on) => ((weakAcid = on), draw()));
    S.toggle("Weaker powder", false, (on) => ((weakPowder = on), draw()));
    S.toggle("Show pH", false, (on) => ((numbers = on), draw()));
  },
};

SIMS["strong-not-big"] = {
  title: "Strong is not the same as a lot",
  run(S) {
    const { T, scene } = S,
      R = simRandom(34),
      spots = Array.from({ length: 20 }, () => [(R() - 0.5) * 2.5, 0.35 + R() * 2.1, (R() - 0.5) * 2.5]).map((p) => {
        const r = Math.hypot(p[0], p[2]);
        return r > 1.15 ? [(p[0] * 1.15) / r, p[1], (p[2] * 1.15) / r] : p;
      }),
      sides = [-3.4, 3.4].map((x) => ({
        x,
        whole: n34Balls(S, 0x8d96a8, 0.21, 20),
        red: n34Balls(S, 0xe5383b, 0.14, 20, 0.3),
        blue: n34Balls(S, 0x4a90e2, 0.17, 20),
        n: 0,
        k: 0,
        tag: chemName(S, "", [x, 4.5, 0], 0.5),
        ions: chemName(S, "", [x, -0.6, 1.7], 0.45),
        need: chemName(S, "", [x, -1.5, 1.7], 0.45),
      }));
    let rightStrong = false,
      time = 0;
    sides.forEach((s) => scene.add(n34Tumbler(T, 1.7, 3.4, s.x)));
    [
      ["Whole acid", 0x8d96a8, -3.6],
      ["Acid ion", 0xe5383b, 0],
      ["Partner ion", 0x4a90e2, 3.6],
    ].forEach(([text, c, x]) => {
      scene.add(simShape(T, new T.SphereGeometry(0.22, 12, 10), c, [x, 6.2, 0]));
      life4Name(S, text, [x, 6.9, 0], 0.5);
    });
    chemBench(S, 12, 6);
    n34Stage(S, [0, 5, 14.5], [0, 2.6, 0], 7, 22);
    const place = (s, t) => {
      for (let i = 0; i < 20; i++) {
        const [x, y, z] = spots[i],
          [a, b, c] = n34Wob(i, t, 0.07),
          p = [s.x + x + a, y + b, z + c];
        if (i < s.k) {
          s.red.put(i, p[0] - 0.2, p[1], p[2]);
          s.blue.put(i, p[0] + 0.2, p[1], p[2]);
        } else s.whole.put(i - s.k, ...p);
      }
      s.whole.mesh.instanceMatrix.needsUpdate =
        s.red.mesh.instanceMatrix.needsUpdate =
        s.blue.mesh.instanceMatrix.needsUpdate =
          true;
    };
    const draw = () => {
      sides.forEach((s, i) => {
        const strong = i === 0 || rightStrong;
        s.k = strong ? s.n : Math.round(s.n * 0.15);
        s.whole.show(s.n - s.k);
        s.red.show(s.k);
        s.blue.show(s.k);
        place(s, time);
        chemRename(s.tag, strong ? "Strong acid" : "Weak acid");
        chemRename(s.ions, `Acid ions: ${s.k}`);
        chemRename(s.need, `Powder needed: ${s.n}`);
      });
      S.say(
        `Left: ${sides[0].k} ions from ${sides[0].n} acid. Right: ${sides[1].k} from ${sides[1].n}. Strong means most split; a red ion is really a proton riding on water.`,
      );
    };
    S.slider("Left: amount", [2, 20, 5, 1], "", (v) => ((sides[0].n = v), draw()));
    S.slider("Right: amount", [2, 20, 16, 1], "", (v) => ((sides[1].n = v), draw()));
    S.toggle("Right is strong", false, (on) => ((rightStrong = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      sides.forEach((s) => place(s, time));
    });
  },
};

SIMS["stomach-wall"] = {
  title: "Why the stomach does not burn",
  run(S) {
    const { T, scene } = S,
      R = simRandom(77),
      cells = Array.from({ length: 7 }, (_, i) =>
        simShape(T, new T.BoxGeometry(0.94, 1.2, 3), 0xf29cae, [i - 3, -0.6, 0]),
      ),
      grit = Array.from({ length: 7 }, () => 0.6 + R() * 0.8),
      mucus = simShape(T, new T.BoxGeometry(7.4, 1, 3), 0xe8d96b, [0, 0.5, 0], { transparent: true, opacity: 0.7 }),
      acid = n34Balls(S, 0xe5383b, 0.17, 70, 0.3),
      spots = Array.from({ length: 70 }, () => [(R() - 0.5) * 6.6, R() * 3.2, (R() - 0.5) * 2.4]),
      makers = [-2, 0, 2].map((x) => simShape(T, new T.SphereGeometry(0.4, 16, 12), 0x7b3fa0, [x, -0.55, 1.55])),
      sore = chemName(S, "Sore spot", [0, -1.8, 1.7], 0.5);
    let level = 60,
      amount = 55,
      time = 0;
    scene.add(mucus, ...cells, ...makers);
    life4Name(S, "Inside the stomach", [-4.6, 3.6, 0], 0.55);
    life4Name(S, "Acid", [5.4, 2.6, 0], 0.5);
    life4Name(S, "Mucus coat", [-5.2, 0.9, 1.6], 0.5);
    life4Name(S, "Stomach wall", [-5.2, -0.6, 1.9], 0.5);
    life4Name(S, "Acid-maker", [5.1, -0.6, 1.7], 0.5);
    n34Stage(S, [0, 4, 13.5], [0, 1.6, 0], 6, 20);
    const stop = (t) => t * simSpan(t, 0.15, 0.5),
      put = () => {
        const t = 1.5 * (level / 100),
          n = Math.round(10 + amount * 0.6);
        mucus.scale.y = Math.max(t, 0.001);
        mucus.position.y = t / 2;
        mucus.visible = t > 0.02;
        for (let i = 0; i < 70; i++) {
          const [x, y, z] = spots[i],
            [a, b, c] = n34Wob(i, time, 0.08);
          acid.put(i, x + a, stop(t) + 0.2 + y * 0.85 + b, z + c);
        }
        acid.show(n);
        const hurt = 1 - simSpan(t, 0.1, 0.5);
        const dmg = grit.map((g) => simClamp(hurt * (0.7 + amount / 80) * g)),
          worst = dmg.indexOf(Math.max(...dmg));
        cells.forEach((c, i) => c.material.color.set(0xf29cae).lerp(new T.Color(0x6e1420), dmg[i]));
        sore.visible = dmg[worst] > 0.35;
        sore.position.x = worst - 3;
        S.say(
          t >= 0.5
            ? "A thick mucus coat keeps the acid off the wall. The stomach makes acid on purpose, to break up food and stop germs."
            : "With little mucus the acid reaches the wall and makes it sore. The picture is a slice, much bigger than real.",
        );
      };
    S.slider("Mucus coat", [0, 100, 60, 5], "", (v) => ((level = v), put()));
    S.slider("Acid made", [0, 100, 55, 5], "", (v) => ((amount = v), put()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      put();
    });
  },
};

// how well a crop does in soil of a given pH: 1 at its best, falling to nothing far away
const N34_CROPS = [
  ["Tea", 5, 2.2],
  ["Rice", 6.3, 3],
  ["Cotton", 7.2, 3],
];
SIMS["soil-ph-fields"] = {
  title: "Soil pH and the crops of India",
  run(S) {
    const { T, scene } = S,
      leaf = N34_CROPS.map(() => simMat(T, 0x2f9e44, 0.8)),
      plots = N34_CROPS.map((_, i) => {
        const g = new T.Group();
        g.position.set((i - 1) * 3.7, 0.4, 0);
        scene.add(simShape(T, new T.BoxGeometry(3.3, 0.5, 2.6), 0x7a5230, [(i - 1) * 3.7, 0.0, 0]));
        const bits = [];
        if (i === 0)
          for (let j = 0; j < 3; j++) {
            const ball = new T.Mesh(new T.SphereGeometry(0.62 - j * 0.08, 14, 10), leaf[i]);
            ball.position.set((j - 1) * 0.62, 0.55 + (j === 1) * 0.35, 0);
            bits.push(ball);
          }
        else if (i === 1)
          for (let j = 0; j < 8; j++) {
            const blade = new T.Mesh(new T.CylinderGeometry(0.03, 0.07, 1.7, 5), leaf[i]);
            blade.position.set((j - 3.5) * 0.28, 0.85, ((j * 5) % 3) * 0.3 - 0.3);
            blade.rotation.z = ((j % 3) - 1) * 0.18;
            bits.push(blade);
          }
        else
          for (let j = 0; j < 3; j++) {
            const stem = new T.Mesh(new T.CylinderGeometry(0.05, 0.07, 1.4, 6), leaf[i]),
              puff = simShape(T, new T.SphereGeometry(0.3, 12, 10), 0xffffff, [(j - 1) * 0.7, 1.5, 0]);
            stem.position.set((j - 1) * 0.7, 0.7, 0);
            bits.push(stem, puff);
          }
        g.add(...bits);
        scene.add(g);
        return g;
      }),
      tags = N34_CROPS.map(([name], i) => [
        life4Name(S, name, [(i - 1) * 3.7, 3.4, 0], 0.55),
        chemName(S, "", [(i - 1) * 3.7, -0.9, 1.7], 0.5),
      ]),
      strip = n34Strip(S, 5.4, (p) =>
        new T.Color(0xe07a5f)
          .lerp(new T.Color(0xf2f2f2), simSpan(p, 1, 7))
          .lerp(new T.Color(0x5fa8d3), simSpan(p, 7, 13)),
      );
    chemBench(S, 12, 5);
    n34Stage(S, [0, 4.8, 14], [0, 2.4, 0], 7, 22);
    let ph = 5;
    const drawn = (v) => {
      ph = v;
      const hs = N34_CROPS.map(([, best, wide]) => simClamp(1 - Math.abs(v - best) / wide)),
        word = (h) => (h > 0.7 ? "Happy" : h > 0.4 ? "Getting by" : "Struggling");
      hs.forEach((h, i) => {
        plots[i].scale.set(0.6 + 0.4 * h, 0.4 + 0.6 * h, 0.6 + 0.4 * h);
        leaf[i].color.set(0xb59a3a).lerp(new T.Color(0x2f9e44), simClamp(h * 1.3));
        chemRename(tags[i][1], word(h));
      });
      strip.at(v, `Soil pH ${v.toFixed(1)}`);
      S.say(
        `${v < 4.4 ? "Very acid soil: even tea struggles." : v < 5.7 ? "Acid soil: tea is happy here." : v < 7.2 ? "Soil near neutral: rice does well." : v < 8.4 ? "Soil leaning base: cotton does well." : "Very base soil: few crops are happy."} Farmers add lime to raise a soil's pH.`,
      );
    };
    const slide = S.slider("Soil pH", [3.5, 9.5, 5, 0.1], "", drawn);
    S.buttons([["Add lime", () => slide.set(Math.min(9.5, +(ph + 0.5).toFixed(1)))]]);
  },
};

// the liquids in the picture and the pH each one is near
const N34_LIQUIDS = [
  [2, "Lemon juice"],
  [3, "Vinegar"],
  [4.5, "Curd"],
  [7, "Plain water"],
  [8.5, "Soda water"],
  [10, "Soap water"],
  [12, "Lime water"],
];
// turmeric stays yellow in acid and plain water, and turns red-brown only in a base
const N34_HALDI = [
  [1, 0xf2c500],
  [7.4, 0xf2c500],
  [8.6, 0xe0952a],
  [10, 0xb3401f],
  [13, 0x8c2a1a],
];
SIMS["haldi-and-cabbage"] = {
  title: "Haldi or cabbage: two colour tests",
  run(S) {
    const { T, scene } = S,
      glasses = [-2.7, 2.7].map((x) => n34Tumbler(T, 1.5, 3, x)),
      dry = simShape(T, new T.BoxGeometry(0.5, 1.1, 0.06), 0xf2c500, [-2.7, 3.3, 0]),
      wet = simShape(T, new T.BoxGeometry(0.5, 1.6, 0.06), 0xf2c500, [-2.7, 1.7, 0]),
      ph = n34Strip(S, 6.3, (p) => chemRamp(T, CABBAGE, p), 1.25);
    let level = 11,
      numbers = false;
    scene.add(...glasses, dry, wet);
    life4Name(S, "Turmeric paper", [-2.7, 4.3, 0], 0.5);
    life4Name(S, "Cabbage water", [2.7, 4.3, 0], 0.5);
    life4Name(S, "Picture only", [0, 1.5, 0], 0.45);
    chemBench(S, 10, 5);
    n34Stage(S, [0, 4.8, 12.5], [0, 3.5, 0], 7, 20);
    const draw = () => {
      const liquid = N34_LIQUIDS.reduce((a, c) => (Math.abs(c[0] - level) < Math.abs(a[0] - level) ? c : a)),
        water = glasses[1].children[0].material;
      wet.material.color.copy(chemRamp(T, N34_HALDI, level));
      water.color.copy(chemRamp(T, CABBAGE, level));
      water.opacity = 0.8;
      ph.at(level, `Like ${liquid[1].toLowerCase()}${numbers ? `: pH ${level}` : ""}`);
      S.say(
        level < 7.5
          ? "The turmeric paper stays yellow in acid and in plain water. The cabbage water shows the acid in red or pink."
          : "Now turmeric turns red-brown: it shows only bases. Kumkum is made from turmeric and lime. The cabbage water turns blue or green.",
      );
    };
    S.slider("Acid to base", [1, 13, 11, 0.5], "", (v) => ((level = v), draw()));
    S.toggle("Show pH", false, (on) => ((numbers = on), draw()));
  },
};

/* chemistry.reaction-speed */

// how fast hydrogen peroxide splits into water and oxygen bubbles: slowly alone, much faster with a helper (a potato's
// enzyme) until it is too hot for the enzyme (it stops working past about 50 degrees)
const n34Rate = (warm, helper) => {
  const alone = 0.3 * 2 ** ((warm - 20) / 10);
  return helper ? alone * (1 + 11 * (1 - simSpan(warm, 42, 58))) : alone;
};
SIMS["helper-peroxide"] = {
  title: "The helper that is not used up",
  run(S) {
    const { T, scene } = S,
      R = simRandom(5),
      N = 44,
      bubbles = n34Balls(S, 0xf4fbff, 0.12, N, 0.2),
      drift = Array.from({ length: N }, () => [R() * 6.28, 0.2 + R() * 0.75, R()]),
      molecules = n34Balls(S, 0x3a5fcd, 0.22, 16),
      spots = Array.from({ length: 16 }, (_, i) => [
        Math.cos(i * 2.4) * 1.3 * (0.4 + (i % 4) / 5),
        0.4 + R() * 2.2,
        Math.sin(i * 2.4) * 1.3 * (0.4 + (i % 4) / 5),
      ]),
      potato = simShape(T, new T.SphereGeometry(0.8, 18, 14), 0xd9b77a, [0, 0.62, 0]),
      pocket = simShape(T, new T.SphereGeometry(0.2, 12, 10), 0x6b5632, [0.4, 0.8, 0.35]),
      docked = simShape(T, new T.SphereGeometry(0.17, 12, 10), 0x3a5fcd, [0.46, 0.86, 0.4]),
      warmTag = chemName(S, "", [0, 4.9, 0], 0.55),
      helpTag = chemName(S, "", [0, -0.8, 1.8], 0.5);
    let warm = 30,
      helper = true,
      time = 0,
      rate = 0;
    potato.scale.set(1.2, 0.8, 1);
    scene.add(n34Tumbler(T, 2.1, 3.8, 0), potato, pocket, docked);
    life4Name(S, "Peroxide", [-3.7, 2.4, 0], 0.5);
    life4Name(S, "Oxygen bubbles", [3.7, 3.2, 0], 0.5);
    chemBench(S, 10, 5);
    n34Stage(S, [0, 5, 14.5], [0, 2.4, 0], 7, 22);
    const move = () => {
      const shown = Math.round(N * simClamp(rate / 14, 0, 1));
      for (let i = 0; i < N; i++) {
        const [a, w, ph] = drift[i],
          y = 0.5 + ((ph + time * (0.2 + rate / 30)) % 1) * 2.9;
        bubbles.put(i, Math.cos(a) * w * 1.6, y, Math.sin(a) * w * 1.6, 0.6 + w * 0.7);
      }
      bubbles.show(shown);
      spots.forEach(([x, y, z], i) => {
        const [a, b, c] = n34Wob(i, time, 0.08);
        molecules.put(i, x + a, y + b, z + c);
      });
      molecules.show(16);
      const busy = helper && warm < 52,
        pulse = busy ? 0.75 + 0.25 * Math.sin(time * 4) : 0;
      docked.visible = busy;
      docked.scale.setScalar(pulse + 0.01);
    };
    const draw = () => {
      rate = n34Rate(warm, helper);
      const hot = helper && warm >= 52;
      potato.visible = pocket.visible = helper;
      potato.material.color.set(hot ? 0x6f5a3a : 0xd9b77a);
      helpTag.visible = helper;
      chemRename(helpTag, hot ? "Helper: too hot" : "Potato helper");
      chemRename(warmTag, `Warmth: ${warm}°C`);
      S.say(
        !helper
          ? "On its own the peroxide splits slowly: just a few bubbles of oxygen. Add the helper."
          : hot
            ? "Too hot: the potato's helper has stopped working, so the bubbles slow down."
            : "The helper holds a peroxide, splits it and lets go, then does it again. It is not used up. (A simple picture: real helpers flex.)",
      );
      move();
    };
    S.slider("Warmth", [10, 80, 30, 2], "°C", (v) => ((warm = v), draw()));
    S.toggle("Helper in", true, (on) => ((helper = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      move();
    });
  },
};

// changes, from fastest to slowest: [name, log10 of seconds, what to say]
const N34_CHANGES = [
  ["A bond breaks", -13, "A single bond in a molecule breaks"],
  ["A spark flashes", -3, "A spark flashes"],
  ["Match burns", 0.5, "A match head burns"],
  ["Dal in cooker", 3.1, "Dal cooks in a pressure cooker"],
  ["Curd sets", 4.4, "Warm milk turns to curd"],
  ["Banana ripens", 5.5, "A green banana ripens"],
  ["Nail rusts", 7.2, "A nail rusts away"],
  ["Leaf into soil", 7.8, "A fallen leaf turns into soil"],
  ["Iron pillar", 10.7, "The Iron Pillar of Delhi has stood for over 1,500 years and has barely rusted"],
];
const N34_MARKS = [
  ["1 femtosecond", -15],
  ["1 millisecond", -3],
  ["1 second", 0],
  ["1 minute", 1.78],
  ["1 hour", 3.56],
  ["1 day", 4.94],
  ["1 year", 7.5],
  ["100 years", 9.5],
];
const N34_TIME = (lg) => {
  const s = 10 ** lg;
  return s < 1e-9
    ? "a tiny fraction of a second"
    : s < 0.1
      ? "far less than a blink"
      : s < 60
        ? "seconds"
        : s < 3600
          ? "minutes"
          : s < 86400
            ? "hours"
            : s < 3.2e7
              ? "days to months"
              : "years, then centuries";
};
SIMS["change-ribbon"] = {
  title: "The change ribbon: quick to slow",
  run(S) {
    const { T, scene } = S,
      SPAN = 8,
      LEN = 10.8,
      xOf = (lg, left) => ((lg - left) / SPAN - 0.5) * LEN,
      items = N34_CHANGES.map(([name], i) => {
        const y = 1.3 + (i % 3) * 1.2,
          rod = simShape(T, new T.CylinderGeometry(0.03, 0.03, y - 0.3, 6), 0xffffff, [0, (y - 0.3) / 2 + 0.3, 0]),
          dot = simShape(T, new T.SphereGeometry(0.2, 14, 10), 0xffd166, [0, 0.3, 0]);
        scene.add(rod, dot);
        return { rod, dot, tag: life4Name(S, name, [0, y + 0.45, 0], 0.58) };
      }),
      marks = N34_MARKS.map(([name]) => life4Name(S, name, [0, -1.1, 0], 0.5)),
      ticks = Array.from({ length: SPAN + 2 }, () =>
        simShape(T, new T.BoxGeometry(0.05, 0.6, 0.2), 0xffffff, [0, 0, 0]),
      );
    let left = 0;
    scene.add(...ticks);
    for (let i = 0; i < 24; i++)
      scene.add(
        simShape(
          T,
          new T.BoxGeometry(LEN / 24, 0.22, 0.5),
          chemRamp(
            T,
            [
              [0, 0xffd166],
              [1, 0x7b5ea7],
            ],
            i / 23,
          ),
          [(i / 23 - 0.5) * (LEN - LEN / 24), 0, 0],
        ),
      );
    life4Name(S, "Ticks: 10 times more", [0, -2, 0], 0.45);
    n34Stage(S, [0, 3, 12], [0, 1.7, 0], 7, 20);
    const draw = () => {
      N34_CHANGES.forEach(([, lg], i) => {
        const x = xOf(lg, left),
          on = lg >= left && lg <= left + SPAN,
          it = items[i];
        it.dot.position.x = it.rod.position.x = it.tag.position.x = x;
        it.dot.visible = it.rod.visible = it.tag.visible = on;
      });
      N34_MARKS.forEach(([, lg], i) => {
        marks[i].position.x = xOf(lg, left);
        marks[i].visible = lg >= left && lg <= left + SPAN;
      });
      ticks.forEach((t, k) => {
        const lg = Math.ceil(left) + k;
        t.position.set(xOf(lg, left), -0.4, 0);
        t.visible = lg <= left + SPAN;
      });
      const mid = left + SPAN / 2,
        near = N34_CHANGES.reduce((a, c) => (Math.abs(c[1] - mid) < Math.abs(a[1] - mid) ? c : a));
      S.say(
        `${near[2]}: ${N34_TIME(near[1])}. Each tick to the right is ten times longer, so the ribbon squeezes a huge range in.`,
      );
    };
    const slide = S.slider("Slide in time", [-15, 3, 0, 0.1], "", (v) => ((left = v), draw()));
    S.buttons([
      ["Flash", () => slide.set(-13.5)],
      ["Kitchen", () => slide.set(0)],
      ["Years", () => slide.set(3)],
    ]);
  },
};

SIMS["film-a-reaction"] = {
  title: "Filming a bond break",
  run(S) {
    const { T, scene } = S,
      BREAK = 140,
      mol = (s, ya) => {
        const k = Math.max(s, 0.6),
          a = simShape(T, new T.SphereGeometry(0.62 * k, 20, 14), 0x7b5ea7, [0, ya, 0]),
          b = simShape(T, new T.SphereGeometry(0.4 * k, 18, 12), 0xffb703, [0, ya, 0]),
          bond = new T.Mesh(new T.CylinderGeometry(0.1 * k, 0.1 * k, 1, 10), simMat(T, 0xe9e9e9, 0.5));
        scene.add(a, b, bond);
        return { a, b, bond, s };
      },
      main = mol(1, 1.9),
      frames = Array.from({ length: 7 }, (_, i) => {
        const f = mol(0.22, -1.0);
        scene.add(simShape(T, new T.BoxGeometry(1.4, 1.2, 0.1), 0x1c2540, [(i - 3) * 1.5, -1.0, -0.25]));
        return f;
      }),
      clock = chemName(S, "", [0, 4.1, 0], 0.6),
      bondTag = life4Name(S, "Bond", [0, 0.9, 0.5], 0.5),
      film = life4Name(S, "Flash pictures", [0, -2.0, 0.5], 0.5);
    let t = 130,
      playing = false,
      showFilm = true;
    const gap = (ms) =>
        ms < BREAK ? 1.5 + 0.2 * Math.sin(ms / 7) : 1.5 + 0.2 * Math.sin(BREAK / 7) + (ms - BREAK) * 0.02,
      lay = (m, ms, cx) => {
        const d = gap(ms) * m.s,
          ax = cx - d * 0.4,
          bx = cx + d * 0.6;
        m.a.position.x = ax;
        m.b.position.x = bx;
        m.bond.visible = ms < BREAK + 60;
        m.bond.position.set((ax + bx) / 2, m.a.position.y, 0);
        m.bond.rotation.z = Math.PI / 2;
        m.bond.scale.y = Math.max(0.01, d);
        m.bond.scale.x = m.bond.scale.z = Math.max(0.15, 1 - Math.max(0, ms - BREAK) / 60);
      };
    // the film strip: seven flash pictures, 60 femtoseconds apart
    const draw = () => {
      lay(main, t, 0);
      frames.forEach((f, i) => {
        lay(f, i * 60, (i - 3) * 1.5);
        f.a.visible = f.b.visible = showFilm;
        f.bond.visible = showFilm && i * 60 < BREAK + 60;
      });
      bondTag.visible = t < BREAK + 60;
      bondTag.position.x = main.bond.position.x;
      film.visible = showFilm;
      chemRename(clock, `Time: ${Math.round(t)} fs`);
      S.say(
        t < BREAK
          ? "The bond holds and the atoms jiggle. A femtosecond (fs) is a millionth of a billionth of a second."
          : "The bond has broken and the atoms fly apart. Laser flashes this short can film it; this is a picture of a model.",
      );
    };
    n34Stage(S, [0, 2.6, 11], [0, 1.2, 0], 6, 18);
    life4Name(S, "Big atom", [-3.4, 3.0, 0], 0.5);
    life4Name(S, "Small atom", [3.6, 3.0, 0], 0.5);
    const slide = S.slider("Time", [0, 400, 130, 10], " fs", (v) => ((t = v), draw()));
    S.buttons([
      [
        "Play slowly",
        () => {
          if (S.calm) slide.set(t >= 400 ? 0 : t + 50);
          else (playing = true), t >= 400 && slide.set(0);
        },
      ],
    ]);
    S.toggle("Flash pictures", true, (on) => ((showFilm = on), draw()));
    S.frame((dt) => {
      if (!playing || S.calm) return;
      slide.set(Math.min(400, t + dt * 40));
      playing = t < 400;
    });
  },
};

// how long each food takes to change: [name, colour, degrees it was timed at, hours at those degrees]
const N34_FOODS = [
  ["Curd sets", 0xf2e9d0, 35, 6],
  ["Batter rises", 0xe0b56a, 30, 8],
  ["Apple browns", 0xd2793b, 25, 0.5],
  ["Rice spoils", 0x9ccf7b, 35, 12],
];
const n34Hours = (h) =>
  h < 1
    ? `${Math.max(1, Math.round(h * 60))} min`
    : h < 48
      ? `${+h.toFixed(h < 10 ? 1 : 0)} h`
      : `${Math.round(h / 24)} days`;
SIMS["kitchen-speed"] = {
  title: "The kitchen clock: warm and cool",
  run(S) {
    const { T, scene } = S,
      X0 = -3.2,
      lenOf = (h) => ((Math.log10(h) + 1.2) / 3.4) * 8,
      bars = N34_FOODS.map(([, c], i) => {
        const bar = simShape(T, new T.BoxGeometry(1, 0.45, 0.5), c, [0, 4.4 - i * 1.25, 0]);
        scene.add(bar);
        return { bar, tag: chemName(S, "", [0, 4.95 - i * 1.25, 0.4], 0.45) };
      }),
      mercury = simShape(T, new T.CylinderGeometry(0.16, 0.16, 1, 12), 0xe5383b, [-5.6, 0.5, 0]),
      warmTag = chemName(S, "", [-4.8, 5.8, 0], 0.5);
    scene.add(
      mercury,
      simShape(T, new T.CylinderGeometry(0.28, 0.28, 4.4, 12), 0xdfefff, [-5.6, 2.7, -0.1], {
        transparent: true,
        opacity: 0.3,
      }),
    );
    [
      ["6 minutes", 0.1],
      ["1 hour", 1],
      ["10 hours", 10],
      ["100 hours", 100],
    ].forEach(([name, h]) => {
      scene.add(simShape(T, new T.BoxGeometry(0.04, 4.6, 0.04), 0x5d6b8c, [X0 + lenOf(h), 2.5, -0.3]));
      life4Name(S, name, [X0 + lenOf(h), 0, 0], 0.5);
    });
    n34Stage(S, [0, 4, 12.5], [0, 2.6, 0], 7, 20);
    const draw = (warm) => {
      const hours = N34_FOODS.map(([, , ref, h]) => h * 2 ** ((ref - warm) / 10));
      mercury.scale.y = 0.4 + (warm / 45) * 4;
      mercury.position.y = 0.5 + mercury.scale.y / 2;
      chemRename(warmTag, `Kitchen: ${warm}°C`);
      hours.forEach((h, i) => {
        const len = lenOf(h);
        bars[i].bar.scale.x = len;
        bars[i].bar.position.x = X0 + len / 2;
        bars[i].tag.position.x = X0 + len / 2;
        chemRename(bars[i].tag, `${N34_FOODS[i][0]}: ${n34Hours(h)}`);
      });
      S.say(
        `At ${warm}°C curd takes about ${n34Hours(hours[0])} and cut apple browns in ${n34Hours(hours[2])}. A rough rule: 10° warmer is about twice as fast.`,
      );
    };
    const slide = S.slider("Kitchen warmth", [2, 45, 28, 1], "°C", draw);
    S.buttons([
      ["Fridge", () => slide.set(4)],
      ["Winter", () => slide.set(15)],
      ["Summer", () => slide.set(38)],
    ]);
  },
};

/* chemistry.polymers */

// the three things to grow a chain from: [name, what the units are, colours of the units in turn, water drop at each join?, words]
const N34_GROWN = [
  [
    "Plastic bag",
    [0x4cc9f0],
    false,
    "Factories join thousands of the same unit, with nothing left over. The chains come out in different lengths.",
  ],
  ["Nylon", [0xf72585, 0x4cc9f0], true, "Two kinds of unit take turns, and a drop of water lets go at each join."],
  [
    "Cotton",
    [0xffd166],
    true,
    "A cotton plant joins the same unit one by one, each in its exact place. A drop of water lets go at each join.",
  ],
];
SIMS["grow-a-chain"] = {
  title: "Grow a chain, unit by unit",
  run(S) {
    const N = 40,
      R = simRandom(9),
      loose = Array.from({ length: N }, () => [(R() - 0.5) * 8.4, R() * 1.1, (R() - 0.5) * 2.2]),
      pools = [0, 1].map(() => ({ chain: n34Balls(S, 0xffffff, 0.17, N), free: n34Balls(S, 0xffffff, 0.17, N) })),
      drops = n34Balls(S, 0x7fdcff, 0.09, N, 0.2),
      chainTag = chemName(S, "", [0, 5.0, 0], 0.55),
      wayTag = chemName(S, "", [0, 5.8, 0], 0.5),
      dropTag = life4Name(S, "Water drop", [4.4, 4.2, 0], 0.45),
      at = (i) => [-4.3 + i * 0.22, 3.0 + 0.5 * Math.sin(i * 0.6), 0.35 * Math.cos(i * 0.45)];
    let which = 0,
      joined = 12,
      time = 0;
    life4Name(S, "Loose units", [-3.6, 0.7, 1.4], 0.5);
    n34Stage(S, [0, 4.2, 10.5], [0, 3.1, 0], 6, 18);
    const draw = () => {
      const [, colours, water, words] = N34_GROWN[which];
      pools.forEach((p, k) => {
        const c = colours[Math.min(k, colours.length - 1)];
        p.chain.mesh.material.color.set(c);
        p.free.mesh.material.color.set(c);
      });
      const used = [0, 0],
        free = [0, 0];
      for (let i = 0; i < N; i++) {
        const k = colours.length > 1 ? i % 2 : 0,
          [x, y, z] = i < joined ? at(i) : [loose[i][0], loose[i][1] + 0.8, loose[i][2]],
          [a, b, c] = i < joined ? [0, 0, 0] : n34Wob(i, time, 0.12);
        i < joined ? pools[k].chain.put(used[k]++, x, y, z) : pools[k].free.put(free[k]++, x + a, y + b, z + c);
      }
      pools.forEach((p, k) => (p.chain.show(used[k]), p.free.show(free[k])));
      for (let j = 0; j < joined - 1 && water; j++) {
        const [x, , z] = at(j + 0.5);
        drops.put(j, x, 3.9 + ((j * 7) % 3) * 0.2 + Math.sin(time + j) * 0.05, z);
      }
      drops.show(water ? Math.max(0, joined - 1) : 0);
      dropTag.visible = water && joined > 1;
      chemRename(chainTag, `${N34_GROWN[which][0]}: ${joined}`);
      chemRename(wayTag, water ? "Water drop at each join" : "Nothing left over");
      S.say(`${words} A real chain has thousands of units.`);
    };
    S.slider("Units joined", [1, N, 12, 1], "", (v) => ((joined = v), draw()));
    S.buttons(N34_GROWN.map(([name], i) => [name, () => ((which = i), draw())]));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
  },
};

SIMS["bends-or-snaps"] = {
  title: "Bends when warm, or stays hard",
  run(S) {
    const { T, scene } = S,
      LEN = 3.6,
      bar = (y, ties, glow) => {
        const g = new T.Group(),
          body = simShape(T, new T.BoxGeometry(LEN, 0.9, 1.1), 0xcfe8ff, [LEN / 2, 0, 0], {
            transparent: true,
            opacity: 0.35,
          });
        g.add(body);
        for (let c = 0; c < 4; c++) {
          const pts = Array.from({ length: 24 }, (_, i) => [
            i * (LEN / 23),
            (c - 1.5) * 0.19 + 0.05 * Math.sin(i * 0.9 + c),
            0.25 * Math.sin(i * 0.5 + c * 2),
          ]);
          g.add(simTube(T, pts, 0.035, simMat(T, 0x4cc9f0, 0.5)));
        }
        for (let t = 0; t < ties; t++)
          g.add(
            simShape(T, new T.SphereGeometry(0.075, 8, 6), 0xffd166, [
              0.3 + (t * 3.2) / Math.max(1, ties - 1) + (t % 2) * 0.05,
              ((t % 3) - 1) * 0.28,
              0.02,
            ]),
          );
        g.position.set(-3.4, y, 0);
        scene.add(g);
        return { g, body, glow };
      },
      bars = [bar(3.9, 3, 1), bar(1.7, 16, 0)],
      arrows = [0, 1].map(() => simArrow(S, 0xffffff, 0.06)),
      cold = new T.Color(0xcfe8ff),
      hot = new T.Color(0xff9f5a),
      char = new T.Color(0x2e2a28);
    let warm = 55,
      push = true;
    scene.add(
      simShape(T, new T.BoxGeometry(0.5, 1.6, 1.4), 0x8d96a8, [-3.7, 3.9, 0]),
      simShape(T, new T.BoxGeometry(0.5, 1.6, 1.4), 0x8d96a8, [-3.7, 1.7, 0]),
    );
    [
      ["Few ties", [-1.6, 5.0, 0]],
      ["Water bottle", [3.4, 4.6, 0]],
      ["Ties everywhere", [-1.6, 0.6, 0]],
      ["Cooker handle", [3.4, 1.4, 0]],
    ].forEach(([text, at]) => life4Name(S, text, at, 0.5));
    life4Name(S, "Blue: a chain", [3.4, 3.4, 0], 0.45);
    life4Name(S, "Gold: a tie", [3.4, 2.7, 0], 0.45);
    n34Stage(S, [0, 4, 11], [0, 3.0, 0], 6, 18);
    const draw = () => {
      const w = warm / 100,
        soft = simSpan(w, 0.3, 0.7),
        scorch = simSpan(w, 0.82, 0.95);
      const angles = [push ? 0.03 + 0.5 * soft : 0.02 + 0.1 * soft, push ? 0.03 : 0.0];
      bars.forEach(({ g, body }, i) => {
        g.rotation.z = -angles[i];
        body.material.color
          .copy(cold)
          .lerp(hot, simSpan(w, 0.2, 0.8))
          .lerp(char, i ? scorch : 0);
        body.material.opacity = 0.35 + (i ? 0.4 * scorch : 0);
        const tip = [-3.4 + Math.cos(angles[i]) * LEN, g.position.y - Math.sin(angles[i]) * LEN];
        arrows[i].g.visible = push;
        arrows[i].set(tip[0], tip[1] + 1.5, 0, 0, -1.1, 0);
      });
      S.say(
        w > 0.82
          ? "Very hot: the tied plastic does not melt, it scorches. The few-ties plastic runs soft. (A picture: heating is for grown-ups.)"
          : w > 0.3
            ? `Warm: the plastic with few ties softens ${push ? "and bends under the push" : ""}. The one with ties everywhere stays stiff.`
            : "Cool: both are hard. Warm them up and push down to see which can be reshaped.",
      );
    };
    S.slider("Warmth", [0, 100, 55, 5], "", (v) => ((warm = v), draw()));
    S.toggle("Push down", true, (on) => ((push = on), draw()));
  },
};

SIMS["plastic-journey"] = {
  title: "Where thrown-away plastic goes",
  run(S) {
    const { T, scene } = S,
      TOTAL = 36,
      bins = [
        ["In use", [-4.8, 0], 0x4cc9f0],
        ["Thrown away", [-1.6, 0], 0x4cc9f0],
        ["Kabadiwala", [1.6, -2.4], 0x4cc9f0],
        ["Recycled", [4.8, -2.4], 0x2ec4b6],
        ["Landfill", [1.6, 2.3], 0x8d8d8d],
        ["Litter", [4.8, 2.3], 0xe76f51],
      ].map(([name, [x, z], colour]) => {
        scene.add(simShape(T, new T.BoxGeometry(2.2, 0.15, 2.2), 0x39466b, [x, 0.07, z]));
        return {
          x,
          z,
          balls: n34Balls(S, colour, 0.13, TOTAL, 0.5),
          tag: chemName(S, name, [x, 0.5, z + 1.5], 0.42),
          name,
        };
      }),
      uses = ["Pipes", "Medicine packs", "Tiffin boxes"].map((text, i) =>
        life4Name(S, text, [-4.8, 1.6 + i * 0.9, 0], 0.45),
      );
    [
      [0, 1],
      [1, 2],
      [2, 3],
      [1, 4],
      [4, 5],
    ].forEach(([a, b]) => {
      const [x0, z0, x1, z1] = [bins[a].x, bins[a].z, bins[b].x, bins[b].z],
        d = Math.hypot(x1 - x0, z1 - z0),
        [ux, uz] = [(x1 - x0) / d, (z1 - z0) / d];
      simArrow(S, 0xe0e6f5, 0.05).set(x0 + ux * 1.3, 0.3, z0 + uz * 1.3, ux * (d - 2.6), 0, uz * (d - 2.6));
    });
    let share = 60,
      useful = true;
    n34Stage(S, [0, 8.5, 8.5], [0, 0.6, 0], 6, 18);
    const fill = (bin, n) => {
      for (let i = 0; i < n; i++)
        bin.balls.put(
          i,
          bin.x + ((i % 6) - 2.5) * 0.3,
          0.3 + Math.floor(i / 36) * 0.3,
          bin.z + ((Math.floor(i / 6) % 6) - 2.5) * 0.3,
        );
      bin.balls.show(n);
    };
    const draw = () => {
      const got = Math.round((TOTAL * share) / 100),
        recycled = Math.round(got * 0.85),
        loose = TOTAL - got,
        litter = Math.round(loose * 0.35),
        counts = [TOTAL, TOTAL, got, recycled, loose - litter + (got - recycled), litter];
      bins.forEach((b, i) => {
        fill(b, counts[i]);
        chemRename(b.tag, i > 1 ? `${b.name}: ${counts[i]}` : b.name);
      });
      uses.forEach((u) => (u.visible = useful));
      S.say(
        `${share} in 100 thrown-away pieces are collected. Kabadiwalas and waste pickers do much of India's recycling; plastic nobody collects piles up. A picture, not real numbers.`,
      );
    };
    S.slider("Collected", [0, 100, 60, 5], "%", (v) => ((share = v), draw()));
    S.toggle("Why we use it", true, (on) => ((useful = on), draw()));
  },
};

// the six plastic numbers on the bottom of things: [number, short name, thing, floats in water?, recyclers make it into, how easy]
const N34_PLASTICS = [
  [1, "PET", "Water bottle", false, "fibre for clothes", "recyclers take it well"],
  [2, "HDPE", "Shampoo can", true, "pipes and buckets", "recyclers take it well"],
  [3, "PVC", "Water pipe", false, "more pipes", "few recyclers can take it"],
  [4, "LDPE", "Carry bag", true, "bags and sheets", "thin bags are hard to collect"],
  [5, "PP", "Tiffin box", true, "crates, brush handles", "recyclers take it well"],
  [6, "PS", "Foam cup", true, "little: hard to recycle", "few recyclers can take it"],
];
SIMS["sort-the-plastics"] = {
  title: "Plastic numbers: sink or float",
  run(S) {
    const { T, scene } = S,
      mat = simMat(T, 0xe9eef7, 0.4),
      shapes = [
        new T.CylinderGeometry(0.34, 0.34, 1.3, 16),
        new T.BoxGeometry(0.8, 1.2, 0.5),
        new T.CylinderGeometry(0.28, 0.28, 1.6, 16),
        new T.BoxGeometry(1.2, 0.05, 1.0),
        new T.BoxGeometry(1.1, 0.55, 0.75),
        new T.CylinderGeometry(0.45, 0.3, 0.7, 16),
      ],
      item = new T.Mesh(shapes[0], mat),
      big = 1.5,
      codeTag = chemName(S, "", [0, 4.5, 0], 0.6),
      wetTag = chemName(S, "", [0, 0.5, 1.6], 0.55),
      madeTag = chemName(S, "", [0, 3.7, 0], 0.5);
    let which = 0,
      time = 0;
    scene.add(
      item,
      simShape(T, new T.BoxGeometry(5, 0.15, 2.6), 0x39466b, [0, -0.05, 0]),
      simShape(T, new T.BoxGeometry(5, 1.9, 2.6), 0x7fb8e8, [0, 0.95, 0], { transparent: true, opacity: 0.3 }),
    );
    life4Name(S, "Water tub", [3.6, 1.2, 0], 0.5);
    n34Stage(S, [0, 4, 9.5], [0, 2.9, 0], 6, 16);
    const place = () => {
      const [, , , floats] = N34_PLASTICS[which],
        h = item.geometry.parameters.height ?? 0.5,
        bob = floats && !S.calm ? Math.sin(time * 2) * 0.05 : 0;
      item.scale.setScalar(big);
      item.rotation.z = which === 2 ? Math.PI / 2 : which === 3 && floats ? 0.1 : 0;
      const half = (which === 2 ? item.geometry.parameters.radiusTop : h / 2) * big;
      item.position.set(0, (floats ? 1.9 - half * 0.3 : 0.05 + half) + bob, 0);
    };
    const draw = () => {
      const [n, code, name, floats, made, easy] = N34_PLASTICS[which];
      simReshape(item, shapes[which]);
      place();
      chemRename(codeTag, `Number ${n}: ${code}, ${name}`);
      chemRename(wetTag, floats ? "It floats" : "It sinks");
      chemRename(madeTag, `Becomes: ${made}`);
      S.say(
        `${name}: it ${floats ? "floats" : "sinks"}. Kabadiwalas sort by number, feel, sound and a float test; ${easy}.`,
      );
    };
    S.slider("Plastic number", [1, 6, 1, 1], "", (v) => ((which = v - 1), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      place();
    });
  },
};

// chains of plastic, plant, animal and tree: [name, who makes it, units, how the units go, coiled?, picture]
const N34_FAMILY = [
  ["Cotton", "A cotton plant", "The same unit again and again", [0xffd166], false],
  [
    "Silk",
    "A silkworm",
    "Many kinds of unit, in a set order",
    [0xf72585, 0x4cc9f0, 0xffd166, 0x80ed99, 0xb5179e],
    false,
  ],
  ["Wool", "A sheep", "Many kinds of unit, coiled up", [0xf72585, 0x4cc9f0, 0xffd166, 0x80ed99, 0xb5179e], true],
  ["Rubber", "A rubber tree", "The same unit, in a loose coil", [0xffffff], true],
  ["Plastic bag", "A factory", "The same unit again and again", [0x4cc9f0], false],
  ["Nylon", "A factory", "Two kinds of unit take turns", [0xf72585, 0x4cc9f0], false],
];
const N34_FAMILY_SAY = [
  "Cotton is a chain of one unit that the plant joins again and again.",
  "Silk is a protein chain with many kinds of unit in a set order. The silkworm spins it into a cocoon.",
  "Wool is a protein chain too, coiled up. A sheep grows it, and spinners twist it into thread.",
  "Rubber from the milky sap of a tree is a long loose coil of one unit. Many farms in Kerala tap it.",
  "Polythene is a chain of one unit, made in a factory from oil or gas. The chains differ in length.",
  "Nylon has two kinds of unit taking turns. It is made in a factory.",
];
SIMS["chain-family"] = {
  title: "Chains made by plants, animals and factories",
  run(S) {
    const { T, scene } = S,
      N = 30,
      beads = new T.InstancedMesh(new T.SphereGeometry(0.2, 12, 8), simMat(T, 0xffffff, 0.4), N),
      icon = new T.Group(),
      nameTag = chemName(S, "", [0, 5.4, 0], 0.6),
      makerTag = chemName(S, "", [0, 4.5, 0], 0.5),
      patternTag = chemName(S, "", [0, -0.2, 0], 0.5),
      m = new T.Matrix4(),
      pickColour = new T.Color();
    let which = 1,
      time = 0;
    beads.frustumCulled = false;
    scene.add(beads, icon);
    life4Name(S, "One chain, zoomed in", [0, 0.5, 0], 0.45);
    n34Stage(S, [0, 3.8, 12], [0, 2.9, 0], 7, 18);
    // the thing itself, small, above its chain
    const pic = [
      () => [
        [new T.SphereGeometry(0.55, 14, 10), 0xffffff, [0, 0.4, 0]],
        [new T.SphereGeometry(0.4, 14, 10), 0xf4f4f4, [0.5, 0.2, 0.2]],
        [new T.SphereGeometry(0.4, 14, 10), 0xf4f4f4, [-0.5, 0.2, -0.2]],
      ],
      () => [[new T.SphereGeometry(0.55, 16, 12), 0xf3ead2, [0, 0.4, 0], [1, 1.4, 1]]],
      () => [
        [new T.SphereGeometry(0.7, 14, 10), 0xd8d4cc, [0, 0.4, 0]],
        [new T.SphereGeometry(0.5, 14, 10), 0xe9e5de, [0.5, 0.7, 0.2]],
      ],
      () => [
        [new T.CylinderGeometry(0.45, 0.35, 0.6, 16), 0x7a4b2a, [0, 0.1, 0]],
        [new T.SphereGeometry(0.32, 14, 10), 0xfaf6ee, [0, 0.55, 0]],
      ],
      () => [[new T.BoxGeometry(1.3, 1.3, 0.05), 0x9be1ff, [0, 0.5, 0]]],
      () => [
        [new T.CylinderGeometry(0.5, 0.5, 0.8, 18), 0xf72585, [0, 0.4, 0]],
        [new T.CylinderGeometry(0.2, 0.2, 0.9, 12), 0xe9eef7, [0, 0.4, 0]],
      ],
    ];
    const draw = () => {
      const [name, maker, pattern, colours, coiled] = N34_FAMILY[which];
      icon.clear();
      pic[which]().forEach(([geo, c, [x, y, z], sc = [1, 1, 1]]) => {
        const mesh = simShape(T, geo, c, [x, y, z]);
        mesh.scale.set(...sc);
        icon.add(mesh);
      });
      icon.position.y = 2.8;
      for (let i = 0; i < N; i++) {
        const a = i * 0.55,
          p = coiled
            ? [Math.cos(a) * 1.0 - 0.0 + (i - N / 2) * 0.14, 1.5 + Math.sin(a) * 0.5, Math.sin(a) * 0.7]
            : [-3.2 + i * 0.22, 1.5 + 0.4 * Math.sin(i * 0.9), 0.2 * Math.cos(i * 0.7)];
        beads.setMatrixAt(i, m.makeTranslation(...p));
        const k = name === "Nylon" ? i % 2 : colours.length > 2 ? (i * 7 + (i % 3)) % colours.length : 0;
        beads.setColorAt(i, pickColour.set(colours[k]));
      }
      beads.instanceMatrix.needsUpdate = beads.instanceColor.needsUpdate = true;
      chemRename(nameTag, name);
      chemRename(makerTag, `Made by: ${maker}`);
      chemRename(patternTag, pattern);
      S.say(N34_FAMILY_SAY[which]);
    };
    S.slider("Pick one", [0, 5, 1, 1], "", (v) => ((which = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      icon.rotation.y = time * 0.6;
    });
  },
};
