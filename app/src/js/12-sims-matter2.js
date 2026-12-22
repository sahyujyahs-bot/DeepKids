/* 3D scenes about materials, kitchen and metal chemistry, odd states of matter and making things (lists:
   app/content/3d_sims/batch02.md, batch03.md, batch06.md, batch07.md and batch09.md). Engine and the way a scene is
   written: 12-sim-engine.js. Colours and text panels come from mechMat and mechText (12-sims-mechanics.js), arrows from
   simArrow (12-sims-motion.js), meshes from lifeMesh (12-sims-life.js), the same "random" numbers every start from
   atomRnd, and the diamond from latticeDiamond and latticeBuild (12-sims-atoms.js). The small helpers `m2*` are shared
   by the scenes in this file. Sizes in the pictures are drawn for the screen, and each scene says so. */

// many small things drawn in one go: m2Many(T, geometry, material, how many) gives { mesh, put(i, [x, y, z], size or
// [sx, sy, sz], [turn x, y, z], colour), done() }; call done() after a round of put()
const m2Many = (T, geo, mat, n) => {
  const mesh = new T.InstancedMesh(geo, mat, n),
    o = new T.Object3D(),
    c = new T.Color();
  mesh.frustumCulled = false;
  return {
    mesh,
    put(i, [x, y, z], size = 1, [rx, ry, rz] = [0, 0, 0], color) {
      o.position.set(x, y, z);
      if (typeof size === "number") o.scale.setScalar(size);
      else o.scale.set(...size);
      o.rotation.set(rx, ry, rz);
      o.updateMatrix();
      mesh.setMatrixAt(i, o.matrix);
      if (color !== undefined) mesh.setColorAt(i, c.set(color));
    },
    done() {
      mesh.instanceMatrix.needsUpdate = true;
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
    },
  };
};
// a row of buttons of which one is chosen: m2Choose(S, names, start, fn(i)) marks the chosen one and gives pick(i)
const m2Choose = (S, names, start, fn) => {
  const pick = (i) => {
      elfChosen(buttons, i);
      fn(i);
    },
    buttons = S.buttons(names.map((n, i) => [n, () => pick(i)]));
  pick(start);
  return pick;
};
const m2Mix = (a, b, t) => a + (b - a) * t;
const m2Clamp = (v, lo = 0, hi = 1) => Math.max(lo, Math.min(hi, v));

/* changes.kitchen-science: one cell at the cut face of an apple. Cutting mixes what the cell kept apart. */
const M2_APPLE = [
  {
    name: "Plain",
    rate: 1,
    says: "The enzyme joins oxygen from the air to the phenols. The changed phenols link into brown chains.",
  },
  {
    name: "Lemon",
    rate: 0.06,
    says: "Sour lemon juice slows the enzyme, and the vitamin C in the juice turns changed phenols back. The slice stays pale for much longer.",
  },
  {
    name: "Boiled",
    rate: 0,
    says: "Two minutes in boiling water spoil the enzyme's shape (grey here). With no working enzyme, no brown is made.",
  },
  { name: "Fridge", rate: 0.4, says: "Cold slows every enzyme, so the brown comes slowly." },
  {
    name: "In water",
    rate: 0.05,
    says: "Under water very little oxygen reaches the cut, so little brown is made. Cooks drop cut brinjal into water for this.",
  },
];
SIMS["cut-apple-brown"] = {
  title: "Why a cut apple turns brown",
  run(S) {
    const { T, scene, camera } = S,
      rnd = atomRnd(7),
      inCell = () => [(rnd() - 0.5) * 6.2, -0.7 + (rnd() - 0.5) * 2.6, (rnd() - 0.5) * 0.8],
      ball = new T.SphereGeometry(1, 14, 10),
      dots = [],
      // kind: 0 phenol, 1 enzyme, 2 oxygen, 3 lemon juice (26 + 6 + 10 + 9 = 51 dots)
      add = (kind, home) => dots.push({ kind, home, mixed: inCell(), phase: rnd() * 6.3 }),
      many = m2Many(T, ball, new T.MeshStandardMaterial({ roughness: 0.5 }), 51),
      wallMat = simMat(T, 0x7fae4f, 0.8),
      lid = lifeMesh(T, new T.BoxGeometry(7.2, 0.22, 1.4), wallMat, [0, 1.0, 0]),
      sac = lifeMesh(T, ball, lifeMat(T, 0xfff0b0, 0.35), [-1.7, -0.7, 0], [1.45, 1.25, 0.6]),
      pods = [0.9, 2.4].map((x) =>
        lifeMesh(T, ball, lifeMat(T, 0x6fbf5a, 0.4), [x, x < 1 ? -1.3 : -0.2, 0], [0.62, 0.5, 0.5]),
      ),
      water = lifeMesh(T, new T.BoxGeometry(8.4, 1.5, 1.6), lifeMat(T, 0x4aa3e8, 0.35), [0, 1.9, 0]),
      flesh = new T.MeshStandardMaterial({ color: 0xfff3cf, roughness: 0.8 }),
      slice = new T.Group(),
      names = {
        phenol: S.label("phenols", [-1.7, 0.75, 0.6], 0.5),
        enzyme: S.label("enzyme", [1.7, 0.6, 0.6], 0.5),
        oxygen: S.label("oxygen in the air", [1.2, 2.95, 0], 0.75),
        brown: S.label("brown chains", [0, -2.75, 0.6], 0.5),
      };
    for (let i = 0; i < 26; i++) {
      const a = rnd() * 6.3,
        r = Math.sqrt(rnd());
      add(0, [-1.7 + Math.cos(a) * r * 1.15, -0.7 + Math.sin(a) * r * 0.95, 0]);
    }
    for (let i = 0; i < 6; i++) add(1, [(i < 3 ? 0.9 : 2.4) + (i % 3) * 0.3 - 0.3, i < 3 ? -1.3 : -0.2, 0]);
    for (let i = 0; i < 10; i++) add(2, [-3.2 + i * 0.7, 1.7 + (i % 3) * 0.45, 0]);
    for (let i = 0; i < 9; i++) add(3, [0, 0, 0]);
    // the cell: a pale room with a green wall; the top wall is the one the knife breaks
    scene.add(
      lifeMesh(T, new T.BoxGeometry(7, 3.4, 0.1), lifeMat(T, 0xf3f7dc), [0, -0.7, -0.75]),
      lifeMesh(T, new T.BoxGeometry(7.2, 0.22, 1.4), wallMat, [0, -2.4, 0]),
      lifeMesh(T, new T.BoxGeometry(0.22, 3.6, 1.4), wallMat, [-3.6, -0.7, 0]),
      lifeMesh(T, new T.BoxGeometry(0.22, 3.6, 1.4), wallMat, [3.6, -0.7, 0]),
      lid,
      sac,
      ...pods,
      water,
      many.mesh,
      slice,
    );
    // the slice of apple the cell belongs to, with its cut face towards us
    const face = new T.Mesh(new T.CylinderGeometry(0.85, 0.85, 0.2, 32, 1, false, 0, Math.PI), flesh),
      skin = new T.Mesh(new T.CylinderGeometry(0.93, 0.93, 0.18, 32, 1, false, 0, Math.PI), simMat(T, 0xc0392b, 0.8));
    face.rotation.set(Math.PI / 2, -Math.PI / 2, 0);
    skin.rotation.copy(face.rotation);
    skin.position.z = -0.03;
    slice.add(face, skin);
    slice.position.set(-3.1, 3.3, 0);
    S.label("apple slice", [-3.1, 4.15, 0], 0.5);
    S.label("one cell, drawn huge", [1.4, 3.75, 0], 0.8);
    camera.position.set(0, 0.6, 11.5);
    S.orbit.target.set(0, 0.6, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    let cut = true,
      mix = 1,
      how = M2_APPLE[0],
      minutes = 20,
      time = 0;
    const brownShare = () => (cut ? 1 - Math.exp((-how.rate * minutes) / 15) : 0),
      place = () => {
        const share = brownShare(),
          nBrown = Math.round(share * 26);
        let k = 0;
        dots.forEach((d, i) => {
          const wob = S.calm ? 0 : 0.07,
            p = d.home.map((h, j) => m2Mix(h, d.mixed[j], mix) + wob * Math.sin(time * 2 + d.phase + j * 2));
          let size = 0.13,
            color = 0xf2c94c;
          if (d.kind === 0 && k < nBrown && mix > 0.95) {
            // a changed phenol takes its place in a brown chain along the floor of the cell
            p[0] = -3.1 + (k % 13) * 0.5 + (k > 12 ? 0.25 : 0);
            p[1] = -2.05 + (k > 12 ? 0.3 : 0);
            p[2] = 0.3;
            size = 0.2;
            color = 0x7a4a21;
            k++;
          }
          if (d.kind === 1) (size = how.rate ? 0.3 : 0.2), (color = how.rate ? 0x8e44ad : 0x8a8a8a);
          if (d.kind === 2) {
            size = 0.12;
            color = 0x3d7bd9;
            // under water, or in a whole cell, most of the oxygen stays outside
            const stays = !cut || i % 2 || (how === M2_APPLE[4] && i % 5);
            if (stays) d.home.forEach((h, j) => (p[j] = h + wob * Math.sin(time * 2 + d.phase + j * 2)));
            if (how === M2_APPLE[4] && stays) p[1] += 1.15;
          }
          if (d.kind === 3) size = how === M2_APPLE[1] && mix > 0.5 ? 0.11 : 1e-4;
          if (d.kind === 3) color = 0xb7e04a;
          many.put(i, p, size, [0, 0, 0], color);
        });
        many.done();
        flesh.color.set(0xfff3cf).lerp(new T.Color(0x8a5a2b), share);
        lid.visible = !cut;
        sac.visible = pods[0].visible = pods[1].visible = mix < 0.5;
        water.visible = how === M2_APPLE[4];
        names.phenol.visible = names.enzyme.visible = mix < 0.5;
        names.brown.visible = nBrown > 2 && mix > 0.95;
        names.oxygen.userData.set(water.visible ? "water keeps oxygen out" : "oxygen in the air");
      },
      say = () =>
        S.say(
          !cut
            ? "A whole cell keeps things apart: phenols (yellow) in a sac, the enzyme (purple) in small pods, oxygen (blue) outside. Nothing turns brown. Cut the cell."
            : `The knife broke the cell, so everything mixes. ${how.says} ${brownShare() > 0.6 ? "The slice is brown now." : ""} The enzyme is drawn as a ball: a real one is a folded chain that bends. Times here are a model.`,
        ),
      redo = () => (place(), say());
    S.frame((dt, t) => {
      const want = cut ? 1 : 0;
      if (mix === want && S.calm) return;
      mix = S.calm ? want : m2Clamp(mix + Math.sign(want - mix) * dt * 1.5);
      time = t;
      place();
    });
    S.slider("Minutes since the cut", [0, 60, 20, 1], " min", (v) => ((minutes = v), redo()));
    S.toggle("Cut the cell", true, (on) => {
      cut = on;
      if (S.calm) mix = on ? 1 : 0;
      redo();
    });
    m2Choose(
      S,
      M2_APPLE.map((a) => a.name),
      0,
      (i) => ((how = M2_APPLE[i]), redo()),
    );
  },
};

/* chemistry.computers-and-chemistry: the lesson's chain of ten counters, folded on a grid. A point for each pair of
   dark counters that touch sides and are not neighbours in the chain. */
const M2_CHAIN = "DDLLDLLDLD"; // the lesson's chain: counters 1, 2, 5, 8 and 10 are dark (oily)
// where the beads sit for a list of bends (-1 right, 0 straight, 1 left), and the score; null score if two beads share a square
const m2Fold = (bends) => {
  const at = [
      [0, 0],
      [1, 0],
    ],
    DIR = [
      [1, 0],
      [0, 1],
      [-1, 0],
      [0, -1],
    ];
  let h = 0,
    score = 0,
    clash = false;
  bends.forEach((b, i) => {
    h = (h + b + 4) % 4;
    at.push([at[i + 1][0] + DIR[h][0], at[i + 1][1] + DIR[h][1]]);
  });
  const pairs = [];
  for (let i = 0; i < at.length; i++)
    for (let j = i + 1; j < at.length; j++) {
      const far = Math.abs(at[i][0] - at[j][0]) + Math.abs(at[i][1] - at[j][1]);
      if (!far) clash = true;
      if (far === 1 && j > i + 1 && M2_CHAIN[i] === "D" && M2_CHAIN[j] === "D") pairs.push([i, j]), score++;
    }
  return { at, pairs, score: clash ? null : score };
};
// every way to set the eight bends: how many folds there are (a fold and its mirror picture count once), and the best
const m2FoldAll = () => {
  let folds = 0,
    best = { score: -1 };
  for (let n = 0; n < 3 ** 8; n++) {
    const bends = [...n.toString(3).padStart(8, "0")].map((c) => c - 1),
      f = m2Fold(bends);
    if (f.score === null) continue;
    folds++;
    if (f.score > best.score) best = { score: f.score, bends };
  }
  return { folds: (folds + 1) / 2, best }; // the straight chain is its own mirror picture
};
SIMS["fold-the-chain"] = {
  title: "Fold the chain",
  run(S) {
    const { T, scene, camera } = S,
      all = m2FoldAll(),
      chain = new T.Group(),
      beads = [...M2_CHAIN].map((c, i) => {
        const m = lifeMesh(
          T,
          new T.SphereGeometry(0.36, 24, 16),
          simMat(T, c === "D" ? 0x8a4b1f : 0x8fd3f4, 0.5),
          [0, 0, 0],
        );
        m.userData.tag = S.label(String(i + 1), [0, 0, 0], 0.42);
        chain.add(m);
        return m;
      }),
      linkMat = simMat(T, 0xd8dee9, 0.8),
      links = beads.slice(1).map(() => lifeMesh(T, new T.CylinderGeometry(0.09, 0.09, 1, 8), linkMat, [0, 0, 0])),
      touchMat = new T.MeshBasicMaterial({ color: 0xffd23f }),
      touches = [0, 1, 2, 3].map(() => lifeMesh(T, new T.BoxGeometry(0.5, 0.12, 0.12), touchMat, [0, 0, 0.3])),
      ring = lifeMesh(
        T,
        new T.TorusGeometry(0.5, 0.05, 8, 32),
        new T.MeshBasicMaterial({ color: 0xffffff }),
        [0, 0, 0],
      ),
      panel = mechText(S, [0, 0, 0], 0.012, 5, true),
      grid = new T.Group();
    for (let i = -5; i <= 5; i++)
      grid.add(
        lifeMesh(T, new T.BoxGeometry(10, 0.02, 0.02), lifeMat(T, 0x8aa0d0, 0.35), [0, i, -0.4]),
        lifeMesh(T, new T.BoxGeometry(0.02, 10, 0.02), lifeMat(T, 0x8aa0d0, 0.35), [i, 0, -0.4]),
      );
    chain.add(...links, ...touches, ring);
    scene.add(chain, grid);
    camera.position.set(0, 0, 13);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 22;
    let bends = [1, 0, 0, 1, 1, 0, -1, 0],
      joint = 4,
      tried = false,
      count = false;
    const draw = () => {
      const f = m2Fold(bends),
        cx = Math.round(f.at.reduce((s, p) => s + p[0], 0) / 10),
        cy = Math.round(f.at.reduce((s, p) => s + p[1], 0) / 10),
        spot = (i) => [f.at[i][0] - cx, f.at[i][1] - cy];
      beads.forEach((b, i) => {
        const [x, y] = spot(i);
        b.position.set(x, y, 0);
        b.userData.tag.position.set(x, y, 0.6);
      });
      links.forEach((l, i) => {
        const [ax, ay] = spot(i),
          [bx, by] = spot(i + 1);
        l.position.set((ax + bx) / 2, (ay + by) / 2, 0);
        l.rotation.z = ax === bx ? 0 : Math.PI / 2;
      });
      touches.forEach((m, k) => {
        const p = f.score !== null && f.pairs[k];
        m.visible = !!p;
        if (!p) return;
        const [ax, ay] = spot(p[0]),
          [bx, by] = spot(p[1]);
        m.position.set((ax + bx) / 2, (ay + by) / 2, 0.3);
        m.rotation.z = ax === bx ? Math.PI / 2 : 0;
      });
      ring.position.set(...spot(joint), 0);
      panel.set([
        f.score === null ? "Two beads on one square!" : `Score: ${f.score}`,
        ...(tried ? [`Best of all: ${all.best.score}`] : []),
        ...(count
          ? [
              `10 beads: ${all.folds.toLocaleString("en-IN")} folds`,
              "20 beads: over 4 crore",
              "100 beads: a 42-digit count",
            ]
          : []),
      ]);
      S.say(
        f.score === null
          ? "Two beads cannot sit on one square. Change a bend."
          : tried
            ? `The computer tried every one of the ${all.folds.toLocaleString("en-IN")} folds and kept the best: ${all.best.score} points. Only trying them all proves it is the best. A real protein chain has hundreds of beads, so nobody can try all its folds.`
            : "A model of a protein chain. Dark beads are oily and hide from water by touching. Each yellow bar is a point: two dark beads side by side that are not chain neighbours. Bend the joint in the white ring. Real proteins fold in 3D, not on a grid.",
      );
    };
    S.slider("Joint (bead)", [2, 9, 4, 1], "", (v) => ((joint = v - 1), draw()));
    S.buttons(
      [
        ["↺ Left", 1],
        ["Straight", 0],
        ["↻ Right", -1],
      ].map(([name, b]) => [name, () => ((bends[joint - 1] = b), (tried = false), draw())]),
    );
    S.buttons([["Computer: try all", () => ((bends = all.best.bends.slice()), (tried = true), draw())]]);
    S.toggle("How many folds?", false, (on) => ((count = on), draw()));
  },
};

/* chemistry.metals-and-colours: one metal, two colours. White light goes through a crystal with a few chromium atoms
   in it; how tightly the six oxygen neighbours hold the chromium decides which colours are taken away. */
// the colour of one wavelength of light (nanometres), as red, green, blue from 0 to 1: the usual rough recipe
const m2Rainbow = (w) => {
  const rgb =
      w < 440
        ? [(440 - w) / 60, 0, 1]
        : w < 490
          ? [0, (w - 440) / 50, 1]
          : w < 510
            ? [0, 1, (510 - w) / 20]
            : w < 580
              ? [(w - 510) / 70, 1, 0]
              : w < 645
                ? [1, (645 - w) / 65, 0]
                : [1, 0, 0],
    dim = w < 420 ? 0.3 + (0.7 * (w - 380)) / 40 : w > 700 ? 0.3 + (0.7 * (780 - w)) / 80 : 1;
  return rgb.map((v) => v * dim);
};
// the share of light of wavelength w that gets through the crystal: chromium takes away two bands of colour. grip 1 is
// ruby (bands in violet and in green, near 410 and 545 nm), grip 0 is emerald (near 430 and 625 nm). The widths and
// strength are chosen so that the light left over is red for ruby and green for emerald
const m2CrystalLets = (w, grip, strength) => {
  const band = (mid, wide) => Math.exp(-(((w - mid) / wide) ** 2));
  return Math.exp(
    -strength * (band(m2Mix(430, 410, grip), m2Mix(45, 50, grip)) + band(m2Mix(625, 545, grip), m2Mix(65, 60, grip))),
  );
};
SIMS["ruby-or-emerald"] = {
  title: "One metal, two colours: ruby and emerald",
  run(S) {
    const { T, scene, camera } = S,
      beamIn = lifeMesh(
        T,
        new T.CylinderGeometry(0.16, 0.16, 3.6, 16),
        new T.MeshBasicMaterial({ color: 0xffffff }),
        [-3, 0, 0],
      ),
      outMat = new T.MeshBasicMaterial({ color: 0xffffff }),
      beamOut = lifeMesh(T, new T.CylinderGeometry(0.16, 0.16, 3.4, 16), outMat, [2.9, 0, 0]),
      gemMat = new T.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: 0.8, roughness: 0.15 }),
      gem = lifeMesh(T, new T.CylinderGeometry(1.15, 1.15, 2.4, 6), gemMat, [0, 0, 0]),
      spot = lifeMesh(T, new T.CircleGeometry(0.55, 32), outMat, [4.58, 0, 0]),
      strip = document.createElement("canvas"),
      stripMap = new T.CanvasTexture(strip),
      metal = lifeMesh(T, new T.SphereGeometry(0.3, 24, 16), simMat(T, 0x9aa7b5, 0.3), [0, 0, 0]),
      cage = new T.Group(),
      oxygens = [
        [1, 0, 0],
        [-1, 0, 0],
        [0, 1, 0],
        [0, -1, 0],
        [0, 0, 1],
        [0, 0, -1],
      ].map((d) => ({
        d,
        ball: lifeMesh(T, new T.SphereGeometry(0.22, 20, 14), simMat(T, 0xe74c3c, 0.4), [0, 0, 0]),
        rod: lifeMesh(T, new T.CylinderGeometry(0.05, 0.05, 1, 8), simMat(T, 0xd8dee9, 0.8), [0, 0, 0]),
      })),
      gemName = S.label("ruby", [0, -1.65, 0], 0.6),
      metalName = S.label("chromium atom", [0, 4.5, 0], 0.65);
    strip.width = 256;
    strip.height = 16;
    beamIn.rotation.z = beamOut.rotation.z = gem.rotation.z = Math.PI / 2;
    spot.rotation.y = -Math.PI / 2;
    oxygens.forEach((o) => {
      cage.add(o.ball, o.rod);
      o.rod.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), new T.Vector3(...o.d));
    });
    cage.add(metal);
    cage.position.set(0, 3, 0);
    cage.rotation.set(0.35, 0.5, 0);
    scene.add(
      beamIn,
      beamOut,
      gem,
      cage,
      lifeMesh(T, new T.BoxGeometry(0.1, 2, 2), simMat(T, 0xf4f4f4, 0.8), [4.65, 0, 0]),
      lifeMesh(T, new T.PlaneGeometry(8.4, 0.8), new T.MeshBasicMaterial({ map: stripMap }), [0, -2.9, 0]),
    );
    S.label("white light", [-3.2, 0.7, 0], 0.5);
    S.label("oxygen neighbours", [0, 1.7, 0], 0.75);
    S.label("colours that get through", [0, -3.8, 0], 0.85);
    camera.position.set(0, 0.6, 13);
    S.orbit.target.set(0, 0.6, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 22;
    let grip = 1,
      chromium = true;
    const draw = () => {
      const g = strip.getContext("2d"),
        sum = [0, 0, 0],
        white = [0, 0, 0],
        strength = chromium ? 8 : 0;
      for (let px = 0; px < 256; px++) {
        const w = 400 + (px / 255) * 300,
          lets = m2CrystalLets(w, grip, strength),
          rgb = m2Rainbow(w);
        rgb.forEach((v, k) => ((sum[k] += v * lets), (white[k] += v)));
        g.fillStyle = `rgb(${rgb.map((v) => Math.round(255 * v * lets)).join(",")})`;
        g.fillRect(px, 0, 1, 16);
      }
      stripMap.needsUpdate = true;
      const out = sum.map((v, k) => v / white[k]),
        top = Math.max(...out);
      outMat.color.setRGB(...out.map((v) => v / top));
      gemMat.color.copy(outMat.color);
      gemMat.opacity = chromium ? 0.85 : 0.3;
      const far = m2Mix(1.15, 0.72, grip);
      oxygens.forEach((o) => {
        o.ball.position.set(...o.d.map((v) => v * far));
        o.rod.position.set(...o.d.map((v) => (v * far) / 2));
        o.rod.scale.y = far;
      });
      metal.visible = chromium;
      metalName.userData.set(chromium ? "chromium atom" : "no chromium");
      gemName.userData.set(!chromium ? "clear crystal" : grip > 0.8 ? "ruby" : grip < 0.2 ? "emerald" : "in between");
      S.say(
        !chromium
          ? "With no chromium the crystal takes no colour away, so all the white light gets through. Pure ruby crystal (corundum) and pure emerald crystal (beryl) are both colourless."
          : grip > 0.8
            ? "Ruby. The oxygen neighbours hold the chromium tightly. The chromium takes away green and violet light (the dark gaps below). What is left looks red."
            : grip < 0.2
              ? "Emerald. The same chromium, held more loosely. Now yellow, red and violet light are taken away, and what is left looks green. The metal alone does not decide the colour."
              : "Colour is light taken away. Loosen or tighten the neighbours, and the chromium takes away different colours.",
      );
    };
    const slider = S.slider("Neighbours' grip", [0, 1, 1, 0.05], "", (v) => ((grip = v), draw()));
    S.buttons([
      ["Ruby", () => slider.set(1)],
      ["Emerald", () => slider.set(0)],
    ]);
    S.toggle("Take the chromium out", false, (on) => ((chromium = !on), draw()));
    S.toggle("What is simplified?", false, (on) =>
      on
        ? S.say(
            "This is a model. Ruby and emerald are two different crystals, and here only the grip changes. Atoms have no colour of their own: the balls are coloured to tell them apart. Only about one atom in a hundred, or fewer, is chromium.",
          )
        : draw(),
    );
  },
};

/* materials.properties: the same carbon atoms, joined two ways. Sheets of graphite slide; a diamond is locked. */
// three sheets of graphite: carbon atoms 1.42 Å apart in six-sided rings, sheets 3.35 Å apart, every other sheet shifted
const m2Graphite = () => {
  const A = 1.42,
    atoms = [],
    links = [];
  for (let layer = 0; layer < 3; layer++)
    for (let i = -4; i <= 4; i++)
      for (let j = -4; j <= 4; j++)
        for (const b of [0, A]) {
          const x = Math.sqrt(3) * A * (i + j / 2),
            z = 1.5 * A * j + b + (layer % 2 ? A : 0) - 0.7;
          if (Math.abs(x) < 3.8 && Math.abs(z) < 3.4)
            atoms.push({ color: atomEl("C").color, r: 0.36, R: 0.77, p: [x, (layer - 1) * 3.35, z], layer });
        }
  atoms.forEach((a, i) => {
    for (let j = i + 1; j < atoms.length; j++) {
      const b = atoms[j];
      if (a.layer === b.layer && Math.hypot(a.p[0] - b.p[0], a.p[2] - b.p[2]) < 1.5) links.push([i, j, 0]);
    }
  });
  return { atoms, links };
};
SIMS["diamond-and-graphite"] = {
  title: "Same atoms: diamond and pencil lead",
  run(S) {
    const { T, scene, camera } = S,
      dia = latticeDiamond(2),
      gra = m2Graphite(),
      diamond = latticeBuild(T, dia.atoms, dia.links),
      graphite = latticeBuild(T, gra.atoms, gra.links),
      arrows = [simArrow(S, 0xffd23f, 0.09), simArrow(S, 0xffd23f, 0.09)],
      moved = S.label("this sheet slides", [2.6, 2.75, 0], 0.7),
      locked = S.label("locked", [-2.6, 2.75, 0], 0.55);
    diamond.group.scale.setScalar(0.42);
    graphite.group.scale.setScalar(0.42);
    diamond.group.position.set(-2.6, 0.3, 0);
    graphite.group.position.set(2.6, 0.3, 0);
    diamond.draw(
      () => true,
      () => [0, 0, 0],
      false,
    );
    scene.add(diamond.group, graphite.group);
    S.label("diamond", [-2.6, -2.2, 0], 0.6);
    S.label("pencil lead (graphite)", [2.6, -2.2, 0], 0.85);
    camera.position.set(0, 5.5, 10.5);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 22;
    S.slider("Push sideways", [0, 1, 0.35, 0.05], "", (push) => {
      // the top sheet slides by up to two of its own repeats (2.46 Å each), staying whole
      graphite.draw(
        () => true,
        (a) => [a.layer === 2 ? push * 4.92 : 0, 0, 0],
        false,
      );
      arrows[0].set(-4.9, 1.75, 0, 0.4 + push * 1.2, 0, 0);
      arrows[1].set(0.2, 1.75, 0, 0.4 + push * 1.2, 0, 0);
      moved.visible = locked.visible = push > 0;
      S.say(
        push
          ? "The same push on both. In graphite the atoms lie in flat sheets with only a weak hold between sheets, so the top sheet slides like a card in a pack. That is how a pencil leaves a mark. In a diamond every atom is joined strongly to four neighbours in all directions, so nothing can slide."
          : "Both are made of carbon atoms and nothing else. Only the way the atoms are joined differs. Push them sideways. The balls and sticks are a model: a stick stands for a strong join, and the atoms are drawn small so you can see inside.",
      );
    });
  },
};

/* materials.sorting-materials: a steel katori floats and a steel spoon sinks. Squash the katori and see why. */
const M2_KATORI = { grams: 60, room: 150, steel: 7.6 }; // a small katori: its weight, the cm³ it holds, the cm³ of steel in it
// the room (cm³) inside a round bowl of radius r up to a depth d from its bottom
const m2BowlRoom = (r, d) => (Math.PI * d * d * (3 * r - d)) / 3;
SIMS["katori-or-ball"] = {
  title: "Why a steel katori floats",
  run(S) {
    const { T, scene, camera } = S,
      CM = 0.36, // scene units for each centimetre
      tank = new T.Group(),
      steel = new T.MeshStandardMaterial({ color: 0xc9d1d9, metalness: 0.7, roughness: 0.3, side: T.DoubleSide }),
      bowl = new T.Mesh(new T.BufferGeometry(), steel),
      spoon = new T.Group(),
      down = simArrow(S, 0xe74c3c, 0.08),
      up = simArrow(S, 0x3d9be9, 0.08),
      panel = mechText(S, [0, 0, 0], 0.012, 3, true),
      bowlName = S.label("steel katori", [0, 0, 0], 0.5),
      WATER = 8, // depth of the water, cm
      X = -3.5;
    tank.scale.setScalar(CM);
    tank.position.y = -1.6;
    tank.add(
      lifeMesh(T, new T.BoxGeometry(20, WATER, 9), lifeMat(T, 0x4aa3e8, 0.35), [0, WATER / 2, 0]),
      lifeMesh(T, new T.BoxGeometry(20.6, 0.4, 9.6), simMat(T, 0x8d99a6, 0.8), [0, -0.2, 0]),
      lifeMesh(T, new T.BoxGeometry(20.3, 11, 9.3), lifeMat(T, 0xdde8f0, 0.12, { depthWrite: false }), [0, 5.5, 0]),
      bowl,
      spoon,
    );
    spoon.add(
      lifeMesh(T, new T.SphereGeometry(1, 20, 12), steel, [0, 0, 0], [1.9, 0.35, 1.3]),
      lifeMesh(T, new T.BoxGeometry(7, 0.3, 0.8), steel, [4.6, 0.1, 0]),
    );
    spoon.position.set(1.5, 0.4, 1);
    spoon.rotation.y = 0.3;
    scene.add(tank);
    S.label("steel spoon: sinks", [2.4, -0.7, 0.6], 0.75);
    camera.position.set(0, 2.2, 11);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    S.orbit.maxPolarAngle = 1.55;
    let squash = 0,
      numbers = false;
    const draw = () => {
      // the bowl closes up and shrinks as it is squashed: the steel stays the same, the room it takes gets smaller
      const { grams, room, steel: least } = M2_KATORI,
        open = (Math.PI / 2) * (1 + squash),
        u = 1 - Math.cos(open),
        takes = least + (room - least) * (1 - squash) ** 2,
        r = Math.cbrt((3 * takes) / (Math.PI * u * u * (3 - u))),
        pts = [];
      for (let k = 0; k <= 24; k++)
        pts.push(new T.Vector2(Math.max(r * Math.sin((open * k) / 24), 0.001), -r * Math.cos((open * k) / 24)));
      bowl.geometry.dispose();
      bowl.geometry = new T.LatheGeometry(pts, 40);
      const floats = takes > grams;
      let deep = r * u;
      if (floats) {
        // how deep it sits: deep enough to push aside its own weight of water (1 cm³ of water weighs 1 g)
        let lo = 0;
        for (let k = 0; k < 30; k++) {
          const mid = (lo + deep) / 2;
          if (m2BowlRoom(r, mid) < grams) lo = mid;
          else deep = mid;
        }
      }
      const bottom = floats ? WATER - deep : 0;
      bowl.position.set(X, bottom + r, 0);
      const y = Math.max(tank.position.y + (bottom + r) * CM, tank.position.y + 0.75),
        x = X * CM;
      down.set(x - 0.25, y + 0.65, 1.9, 0, -1.3, 0);
      up.set(x + 0.25, y - 0.65, 1.9, 0, 1.3 * Math.min(1, takes / grams), 0);
      bowlName.position.set(x, tank.position.y + (bottom + r * u) * CM + 0.55, 0);
      bowlName.userData.set(squash < 0.05 ? "steel katori" : floats ? "squashed katori" : "squashed: sinks");
      panel.set(
        numbers
          ? [
              `Steel: ${grams} g`,
              `Room it takes: ${Math.round(takes)} cm³`,
              `Most water pushed aside: ${Math.round(takes)} g`,
            ]
          : [],
      );
      S.say(
        floats
          ? `${squash < 0.05 ? "The katori is thin steel around a lot of air, so it is light for its size." : "Same steel, same weight, but now the katori takes up less room, so it sits deeper."} Water pushes up (blue arrow) as hard as the weight of the water pushed aside. Here that matches the katori's weight (red arrow), so the katori floats. Try a real katori and spoon: this is a model.`
          : "Same steel, same weight. But the squashed katori takes up so little room that the water pushed aside weighs less than the steel. The push up (blue) is smaller than the weight (red), so down it goes, like the solid spoon.",
      );
    };
    S.slider("Squash the katori", [0, 1, 0, 0.05], "", (v) => ((squash = v), draw()));
    S.toggle("Numbers", false, (on) => ((numbers = on), draw()));
  },
};

/* materials.testing-materials: four strips, each holding a bottle. Fill the bottles, then empty them: which strips
   spring back? The numbers are a model, chosen to show the four ways a strip can behave. */
const M2_STRIPS = [
  // give: stretch for each cup of water; yields: the load after which it stays long; keeps: how much it then keeps; snaps: the load that breaks it
  { name: "rubber", color: 0xd35400, give: 0.3, yields: 99, keeps: 0, snaps: 99 },
  { name: "cloth", color: 0x5dade2, give: 0.05, yields: 99, keeps: 0, snaps: 99 },
  { name: "plastic", color: 0xf7dc6f, give: 0.06, yields: 2, keeps: 0.28, snaps: 99 },
  { name: "paper", color: 0xf5f5f0, give: 0.012, yields: 99, keeps: 0, snaps: 6 },
];
SIMS["stretch-and-let-go"] = {
  title: "Stretch and let go",
  run(S) {
    const { T, scene, camera } = S,
      TOP = 3.3,
      LONG = 2,
      FLOOR = -3,
      bottleMat = lifeMat(T, 0xdde8f0, 0.35),
      waterMat = lifeMat(T, 0x3a8fe0, 0.85),
      strips = M2_STRIPS.map((m, i) => {
        const x = (i - 1.5) * 2.1,
          mat = simMat(T, m.color, 0.8),
          part = () => lifeMesh(T, new T.BoxGeometry(0.55, 1, 0.06), mat, [x, 0, 0]),
          bottle = new T.Group();
        bottle.add(
          lifeMesh(T, new T.CylinderGeometry(0.36, 0.36, 0.9, 20), bottleMat, [0, -0.45, 0]),
          lifeMesh(T, new T.CylinderGeometry(0.12, 0.12, 0.2, 12), simMat(T, 0x2e86c1, 0.8), [0, 0.08, 0]),
        );
        const water = lifeMesh(T, new T.CylinderGeometry(0.31, 0.31, 1, 20), waterMat, [0, 0, 0]);
        bottle.add(water);
        bottle.position.x = x;
        S.label(m.name, [x, TOP + 0.6, 0], 0.55);
        const s = { ...m, x, upper: part(), lower: part(), bottle, water };
        scene.add(s.upper, s.lower, bottle);
        return s;
      }),
      note = S.label("", [0, FLOOR + 0.35, 0.8], 0.8);
    scene.add(
      lifeMesh(T, new T.BoxGeometry(9, 0.25, 0.5), simMat(T, 0x6e4b2a, 0.8), [0, TOP + 0.12, 0]),
      lifeMesh(T, new T.BoxGeometry(9.6, 0.2, 2.4), simMat(T, 0x8d99a6, 0.8), [0, FLOOR - 0.1, 0]),
      // the line where every strip ended before any water went in
      lifeMesh(T, new T.BoxGeometry(9, 0.03, 0.03), new T.MeshBasicMaterial({ color: 0xffffff }), [
        0,
        TOP - LONG,
        -0.1,
      ]),
    );
    S.label("start length", [-3.3, TOP - LONG - 0.3, 0.3], 0.6);
    camera.position.set(0, 0.6, 13);
    S.orbit.target.set(0, 0.4, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 22;
    let load = 0,
      most = 0;
    const draw = () => {
      const stayed = [],
        broke = [];
      for (const s of strips) {
        const snapped = most >= s.snaps,
          kept = s.keeps * Math.max(0, most - s.yields),
          long = LONG + kept + (snapped ? 0 : s.give * load);
        if (kept > 0.05) stayed.push(s.name);
        if (snapped) broke.push(s.name);
        // a strip that kept its stretch is thinner in the middle; a snapped one hangs in two pieces
        s.upper.scale.set(1 - Math.min(0.45, kept * 0.3), snapped ? LONG * 0.45 : long, 1);
        s.upper.position.y = TOP - s.upper.scale.y / 2;
        s.lower.visible = snapped;
        s.lower.scale.y = LONG * 0.5;
        s.lower.position.y = FLOOR + 0.9 + LONG * 0.25;
        s.bottle.position.y = snapped ? FLOOR + 0.9 : TOP - long;
        s.water.visible = load > 0;
        s.water.scale.y = Math.max(0.01, (0.85 * load) / 7);
        s.water.position.y = -0.9 + s.water.scale.y / 2;
      }
      note.userData.set(load ? "" : most ? "bottles empty" : "");
      S.say(
        (load
          ? `${load} cup${load > 1 ? "s" : ""} of water in every bottle. Rubber stretches a lot, cloth a little, paper hardly at all.${broke.length ? " The paper tore without warning." : ""}${stayed.length ? " The plastic has been pulled past its limit." : ""} Now empty the bottles.`
          : most
            ? `The load is off. Rubber and cloth sprang back to the white line: they are elastic.${stayed.length ? " The plastic stayed long and thin: it does not spring back." : ""}${broke.length ? " The paper tore." : ""}`
            : "Four strips, cut the same size, each holding an empty bottle. Pour water into the bottles.") +
          " The numbers are a model. Test real strips and see how they differ.",
      );
    };
    const slider = S.slider("Water in each bottle", [0, 7, 3, 1], " cups", (v) => {
      load = v;
      most = Math.max(most, v);
      draw();
    });
    S.buttons([
      ["Empty the bottles", () => slider.set(0)],
      ["New strips", () => ((most = 0), slider.set(0))],
    ]);
  },
};

/* materials.using-materials: why bronze is harder than copper. Rows of copper atoms slide over each other; a few
   bigger tin atoms get in the way. One effect, drawn simply. */
const M2_TIN_SPOTS = [
  [3, 3],
  [4, 8],
  [3, 10],
  [4, 5],
  [2, 6],
  [5, 11],
  [3, 7],
  [4, 1],
];
SIMS["alloy-layers"] = {
  title: "Why bronze is harder than copper",
  run(S) {
    const { T, scene, camera } = S,
      ROWS = 7,
      COLS = 13,
      GAP = 0.62,
      many = m2Many(T, new T.SphereGeometry(1, 20, 14), new T.MeshStandardMaterial({ roughness: 0.45 }), ROWS * COLS),
      push = simArrow(S, 0xffd23f, 0.1),
      name = S.label("", [0, 3.3, 0], 0.8),
      slipName = S.label("", [0, -2.75, 0], 0.7);
    scene.add(
      many.mesh,
      lifeMesh(T, new T.BoxGeometry(9.4, 0.5, 1.4), simMat(T, 0x566573, 0.8), [0, -2.05, 0]),
      lifeMesh(T, new T.BoxGeometry(0.4, 2.1, 1.4), simMat(T, 0x566573, 0.8), [-4.5, -1.0, 0]),
      lifeMesh(T, new T.BoxGeometry(0.4, 2.1, 1.4), simMat(T, 0x566573, 0.8), [4.5, -1.0, 0]),
    );
    S.label("held still", [3.2, -2.05, 0.8], 0.5);
    camera.position.set(0, 0.5, 12.5);
    S.orbit.target.set(0, 0.5, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 22;
    let force = 0.6,
      tin = 0;
    const draw = () => {
      // the rows above the middle slide as one block once the push is bigger than what holds them
      const holds = 0.12 + 0.11 * tin,
        slid = Math.max(0, force - holds) * 4, // in atom widths
        lift = 0.09 * Math.sin(Math.PI * slid) ** 2; // sliding rows ride up over the atoms below, then drop into the next dips
      for (let r = 0; r < ROWS; r++)
        for (let c = 0; c < COLS; c++) {
          const isTin = M2_TIN_SPOTS.slice(0, tin).some(([tr, tc]) => tr === r && tc === c),
            moves = r > 3;
          many.put(
            r * COLS + c,
            [
              (c - 6 + (r % 2) * 0.5) * GAP + (moves ? slid * GAP : 0) - 0.4,
              (r - 3) * GAP * 0.87 + (moves ? lift : 0),
              0,
            ],
            isTin ? 0.37 : 0.3,
            [0, 0, 0],
            isTin ? 0xdfe6e9 : c === 6 ? 0xf5b041 : 0xc8703a,
          );
        }
      many.done();
      push.set(-5.6, 1.55, 0, 0.3 + force * 1.3, 0, 0);
      name.userData.set(tin ? "bronze: copper with tin" : "pure copper");
      slipName.userData.set(slid > 0.05 ? `top rows slid ${slid.toFixed(1)} atoms` : "nothing slides");
      S.say(
        (tin === 0
          ? slid > 0.05
            ? "Pure copper. Every atom is the same size, so the rows slide over each other like layers of oranges. That is why pure copper bends easily. The pale column shows how far the top has slid."
            : "Pure copper, with only a gentle push. Push harder."
          : slid > 0.05
            ? "The tin atoms (pale, bigger) are in the way, like marbles pushed in among oranges. It takes a much bigger push to slide the rows now."
            : "The tin atoms (pale, bigger) are in the way, so this push cannot slide the rows. Copper with tin is bronze, the bell metal called kansa: harder than pure copper.") +
          " This shows one effect only. In real metal the rows slip a bit at a time, and atoms have no colour.",
      );
    };
    S.slider("Push", [0, 1, 0.6, 0.02], "", (v) => ((force = v), draw()));
    S.slider("Tin atoms mixed in", [0, 8, 0, 1], "", (v) => ((tin = v), draw()));
  },
};

/* materials.what-is-it-made-of: four things, each looked at three ways: whole and cut open, magnified to fibres or
   grains, and magnified very much more to atoms. Paper, cotton and wood turn out to be built of the same chain. */
// atoms of a short piece of two cellulose chains, drawn flat: rings of five carbons and an oxygen, joined through an oxygen
const m2Cellulose = () => {
  const balls = [],
    rods = [],
    C = 0x3a3f4a,
    O = 0xe74c3c,
    H = 0xf4f6f7;
  for (const y0 of [1.05, -1.05])
    for (let k = 0; k < 3; k++) {
      const x0 = (k - 1) * 2.3,
        flip = k % 2 ? -1 : 1,
        ring = [0, 1, 2, 3, 4, 5].map((i) => [
          x0 + 0.62 * Math.cos((i * Math.PI) / 3),
          y0 + flip * 0.62 * Math.sin((i * Math.PI) / 3),
        ]);
      ring.forEach((p, i) => {
        balls.push([p, i === 1 ? O : C, i === 1 ? 0.19 : 0.21]);
        rods.push([p, ring[(i + 1) % 6]]);
      });
      // an oxygen joins this ring to the next one, and oxygen-hydrogen arms stick out
      if (k < 2) {
        const link = [x0 + 1.15, y0];
        balls.push([link, O, 0.19]);
        rods.push([ring[0], link], [link, [x0 + 2.3 - 0.62, y0]]);
      }
      for (const i of [2, 4]) {
        const out = [ring[i][0], ring[i][1] + Math.sign(ring[i][1] - y0) * 0.5],
          tip = [out[0] - 0.28, out[1] + Math.sign(ring[i][1] - y0) * 0.22];
        balls.push([out, O, 0.19], [tip, H, 0.12]);
        rods.push([ring[i], out], [out, tip]);
      }
    }
  return { balls, rods };
};
// rows of iron atoms with a few small carbon atoms in the gaps: steel
const m2Steel = () => {
  const balls = [];
  for (let r = 0; r < 4; r++)
    for (let c = 0; c < 6; c++) balls.push([[(c - 2.5) * 0.9, (r - 1.5) * 0.9], 0xa9b4be, 0.43]);
  for (const [x, y] of [
    [-0.9, 0.45],
    [1.35, -0.9],
    [0.45, 0.9],
  ])
    balls.push([[x, y], 0x3a3f4a, 0.14]);
  return { balls, rods: [] };
};
const M2_THINGS = [
  {
    name: "Paper cup",
    says: [
      "A paper cup, cut open. It is two materials: paper outside, and a thin plastic film inside that keeps the paper dry.",
      "Magnified: the paper is a mat of plant fibres lying every way. The plastic film has no fibres at all. It is one smooth skin.",
    ],
    atoms: "paper",
  },
  {
    name: "Shirt",
    says: [
      "A cotton shirt. It looks like one smooth thing.",
      "Magnified: threads go over and under each other. Each thread is cotton fibres twisted together. The fibres grew as hairs on cotton seeds.",
    ],
    atoms: "cotton",
  },
  {
    name: "Spoon",
    says: [
      "A steel spoon: hard, shiny and smooth, with no parts to see.",
      "Magnified: steel is packed grains. Each grain is a tiny crystal that grew as the hot metal cooled.",
    ],
  },
  {
    name: "Stick",
    says: [
      "A wooden stick. Look at the lines on the cut end.",
      "Magnified: wood is bundles of long hollow cells, all lying one way. A tree made them to carry water. That is why wood splits along its length.",
    ],
    atoms: "wood",
  },
];
SIMS["cut-open-zoom"] = {
  title: "Cut it open and zoom in",
  run(S) {
    const { T, scene, camera } = S,
      rnd = atomRnd(11),
      paper = new T.MeshStandardMaterial({ color: 0xf1e3c4, roughness: 0.9, side: T.DoubleSide }),
      film = new T.MeshStandardMaterial({ color: 0xbfe6ff, roughness: 0.1, side: T.DoubleSide }),
      steel = new T.MeshStandardMaterial({ color: 0xc9d1d9, metalness: 0.7, roughness: 0.3 }),
      wood = simMat(T, 0xa9713c, 0.8),
      cloth = simMat(T, 0xf4f1ea, 0.8),
      lens = lifeMesh(T, new T.TorusGeometry(3.2, 0.1, 10, 64), simMat(T, 0x2c3e50, 0.4), [0, 0, 0]),
      tags = [0, 1, 2].map(() => S.label("", [0, 0, 0], 0.6)),
      group = (...kids) => {
        const g = new T.Group();
        if (kids.length) g.add(...kids);
        scene.add(g);
        return g;
      },
      // a flat picture of atoms: balls and the sticks that join them
      atomsView = ({ balls, rods }) => {
        const b = m2Many(
            T,
            new T.SphereGeometry(1, 16, 12),
            new T.MeshStandardMaterial({ roughness: 0.5 }),
            balls.length,
          ),
          r = m2Many(T, new T.CylinderGeometry(0.05, 0.05, 1, 6), simMat(T, 0xd8dee9, 0.8), Math.max(rods.length, 1));
        balls.forEach(([p, color, size], i) => b.put(i, [p[0], p[1], 0], size, [0, 0, 0], color));
        rods.forEach(([p, q], i) =>
          r.put(
            i,
            [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 0],
            [1, Math.hypot(q[0] - p[0], q[1] - p[1]), 1],
            [0, 0, Math.atan2(q[1] - p[1], q[0] - p[0]) - Math.PI / 2],
          ),
        );
        r.mesh.count = rods.length;
        b.done();
        r.done();
        return group(b.mesh, r.mesh);
      },
      fibres = (n, color, spread, turn) => {
        const m = m2Many(T, new T.CylinderGeometry(0.035, 0.035, 1, 6), simMat(T, color, 0.8), n);
        for (let i = 0; i < n; i++) {
          const a = rnd() * 6.3,
            d = Math.sqrt(rnd()) * spread;
          m.put(i, [Math.cos(a) * d, Math.sin(a) * d, (rnd() - 0.5) * 0.3], [1, 1.2 + rnd() * 1.4, 1], [0, 0, turn()]);
        }
        m.done();
        return m.mesh;
      },
      thread = (along, k) => {
        // one thread of the weave, going over and under the threads that cross it
        const pts = [];
        for (let i = -8; i <= 8; i++) {
          const u = i * 0.32,
            z = 0.2 * Math.cos((i * Math.PI) / 2 + (k % 2 ? Math.PI : 0)) * (along ? 1 : -1);
          pts.push(along ? new T.Vector3(u, (k - 3) * 0.64, z) : new T.Vector3((k - 3) * 0.64, u, z));
        }
        return new T.Mesh(
          new T.TubeGeometry(new T.CatmullRomCurve3(pts), 40, 0.17, 8),
          along ? cloth : simMat(T, 0xd9d2c3, 0.8),
        );
      },
      grains = () => {
        // the grains of a metal: each spot of the picture belongs to the nearest of a few seeds
        const cv = document.createElement("canvas"),
          g = cv.getContext("2d"),
          seeds = Array.from({ length: 26 }, () => [rnd() * 128, rnd() * 128, 150 + Math.floor(rnd() * 80)]);
        cv.width = cv.height = 128;
        for (let x = 0; x < 128; x++)
          for (let y = 0; y < 128; y++) {
            const near = seeds.map(([sx, sy]) => (sx - x) ** 2 + (sy - y) ** 2),
              first = Math.min(...near),
              edge = near.filter((d) => Math.sqrt(d) - Math.sqrt(first) < 1.6).length > 1,
              v = edge ? 70 : seeds[near.indexOf(first)][2];
            g.fillStyle = `rgb(${v},${v + 6},${v + 14})`;
            g.fillRect(x, y, 1, 1);
          }
        return lifeMesh(
          T,
          new T.CircleGeometry(3, 48),
          new T.MeshBasicMaterial({ map: new T.CanvasTexture(cv) }),
          [0, 0, 0],
        );
      },
      shirt = () => {
        const s = new T.Shape();
        [
          [-1.1, -2],
          [1.1, -2],
          [1.1, 0.6],
          [2.2, 0],
          [2.7, 0.9],
          [1.2, 2],
          [0.5, 2],
          [0, 1.6],
          [-0.5, 2],
          [-1.2, 2],
          [-2.7, 0.9],
          [-2.2, 0],
          [-1.1, 0.6],
        ].forEach(([x, y], i) => (i ? s.lineTo(x, y) : s.moveTo(x, y)));
        return new T.Mesh(new T.ExtrudeGeometry(s, { depth: 0.12, bevelEnabled: false }), cloth);
      },
      cup = () => {
        const wall = (r1, r2, mat) => new T.Mesh(new T.CylinderGeometry(r1, r2, 3.2, 40, 1, true, 1.0, 4.9), mat),
          base = lifeMesh(T, new T.CircleGeometry(1.2, 32), paper, [0, -1.6, 0]);
        base.rotation.x = -Math.PI / 2;
        return group(wall(1.8, 1.25, paper), wall(1.72, 1.17, film), base);
      },
      stick = () => {
        const g = group(lifeMesh(T, new T.CylinderGeometry(0.5, 0.5, 5, 24), wood, [0, 0, 0]));
        for (const r of [0.15, 0.3, 0.42]) {
          const ring = lifeMesh(T, new T.TorusGeometry(r, 0.02, 6, 24), simMat(T, 0x6e4b2a, 0.8), [0, 2.51, 0]);
          ring.rotation.x = Math.PI / 2;
          g.add(ring);
        }
        g.rotation.set(0.5, 0, 1.15);
        return g;
      },
      cells = () => {
        const g = group();
        for (let i = 0; i < 9; i++)
          g.add(
            lifeMesh(
              T,
              new T.CapsuleGeometry(0.27, 4.2 + (i % 3) * 0.5, 4, 12),
              simMat(T, i % 2 ? 0xb9814a : 0xa9713c, 0.8),
              [((i * 1.7) % 1.5) - 0.75, (i - 4) * 0.56, 0],
            ),
          );
        g.children.forEach((m) => (m.rotation.z = Math.PI / 2));
        return g;
      },
      spoon = group(
        lifeMesh(T, new T.SphereGeometry(1, 24, 16), steel, [-1.9, 0, 0], [1.25, 0.9, 0.3]),
        lifeMesh(T, new T.BoxGeometry(3.6, 0.36, 0.14), steel, [0.8, 0, 0]),
      ),
      chain = atomsView(m2Cellulose()),
      iron = atomsView(m2Steel()),
      // what is shown for each thing at each zoom step, and the names that float on it
      views = [
        [
          cup(),
          group(
            fibres(150, 0xe8d7b0, 2.7, () => rnd() * 3.14),
            lifeMesh(T, new T.CircleGeometry(3, 32, -Math.PI / 2, Math.PI), lifeMat(T, 0xbfe6ff, 0.8), [0, 0, 0.3]),
          ),
          chain,
        ],
        [group(shirt()), group(...[0, 1, 2, 3, 4, 5, 6].flatMap((k) => [thread(true, k), thread(false, k)])), chain],
        [spoon, group(grains()), iron],
        [stick(), cells(), chain],
      ],
      names = [
        [
          [
            ["paper", [-2.2, 2.2, 0]],
            ["plastic film", [1.6, -2.3, 0]],
          ],
          [
            ["paper fibres", [-1.3, 2.2, 0.5]],
            ["plastic film", [1.7, -2.2, 0.5]],
          ],
        ],
        [[["cotton cloth", [0, 2.5, 0]]], [["thread", [0, 2.6, 0.5]]]],
        [[["steel", [0, 1.3, 0]]], [["one grain", [0, 2.5, 0.5]]]],
        [[["wood", [0, 2.6, 0]]], [["long wood cells", [0, 2.8, 0.5]]]],
      ],
      atomNames = {
        chain: [
          ["carbon", [-2.3, 2.25, 0.5]],
          ["oxygen", [1.2, 2.4, 0.5]],
          ["hydrogen", [0, -2.4, 0.5]],
        ],
        iron: [
          ["iron atoms", [0, 2.3, 0.5]],
          ["carbon atom", [1.6, -2.3, 0.5]],
        ],
      };
    scene.add(lens);
    camera.position.set(0, 0.4, 10.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 20;
    let thing = 0,
      step = 1;
    const draw = () => {
      const t = M2_THINGS[thing],
        list = step < 3 ? names[thing][step - 1] : atomNames[t.atoms ? "chain" : "iron"];
      for (const v of views.flat()) v.visible = false;
      views[thing][step - 1].visible = true;
      lens.visible = step > 1;
      tags.forEach((tag, i) => {
        tag.visible = !!list[i];
        if (!list[i]) return;
        tag.userData.set(list[i][0]);
        tag.position.set(...list[i][1]);
      });
      S.say(
        step < 3
          ? t.says[step - 1] + (step === 2 ? " (Drawn bigger than a real magnifying glass would show.)" : "")
          : t.atoms
            ? `Magnified very much more, the ${t.atoms} is long chains of atoms: carbon (dark), oxygen (red) and hydrogen (white). Paper, cotton and wood are all built of this same chain, called cellulose, which plants make. Each step zooms in a lot more than it looks. Atoms have no colour: the colours only tell them apart.`
            : "Magnified very much more, steel is iron atoms packed in neat rows, with a few small carbon atoms tucked in between. Each step zooms in a lot more than it looks. Atoms have no colour: the colours only tell them apart.",
      );
    };
    S.slider("Zoom step", [1, 3, 1, 1], "", (v) => ((step = v), draw()));
    m2Choose(
      S,
      M2_THINGS.map((t) => t.name),
      0,
      (i) => ((thing = i), draw()),
    );
  },
};

/* states.melting-and-solidifying: salt on ice. At the surface of wet ice, water particles leave the ice and join it
   all the time. Salt in the water gets in the way of joining, so more leave than join; leaving takes heat. */
// the temperature (°C) at which ice and the salty or sugary water around it are in balance, for the grams of salt or
// sugar in every 100 g of that mix (salt and water together; measured values, rounded; salt cannot take it below about −21 °C)
const M2_FREEZES = {
  salt: [0, -3, -6.6, -10.9, -16.5, -20.7],
  sugar: [0, -0.3, -0.6, -1, -1.5, -1.8],
};
const m2FreezesAt = (kind, grams) => {
  const list = M2_FREEZES[kind],
    at = grams <= 20 ? grams / 5 : 4 + (grams - 20) / 3, // the list is for 0, 5, 10, 15, 20 and 23 grams
    i = Math.min(Math.floor(at), 4);
  return m2Mix(list[i], list[i + 1], at - i);
};
SIMS["salt-on-ice"] = {
  title: "Salt on ice: melting and getting colder",
  run(S) {
    const { T, scene, camera } = S,
      rnd = atomRnd(5),
      ICE = 42,
      WET = 34,
      BITS = 28,
      many = m2Many(
        T,
        new T.SphereGeometry(1, 16, 12),
        new T.MeshStandardMaterial({ roughness: 0.4 }),
        ICE + WET + BITS,
      ),
      wet = Array.from({ length: WET }, () => ({
        u: rnd(),
        y: (rnd() - 0.5) * 3.6,
        z: (rnd() - 0.5) * 0.8,
        ph: rnd() * 6.3,
      })),
      bits = Array.from({ length: BITS }, () => ({
        u: rnd() * 0.75,
        y: (rnd() - 0.5) * 3.5,
        z: (rnd() - 0.5) * 0.8,
        ph: rnd() * 6.3,
      })),
      leave = simArrow(S, 0xffd23f, 0.09),
      join = simArrow(S, 0xffffff, 0.09),
      mercury = lifeMesh(
        T,
        new T.BoxGeometry(0.22, 1, 0.1),
        new T.MeshBasicMaterial({ color: 0xe74c3c }),
        [-5.1, 0, 0],
      ),
      reading = S.label("0 °C", [-5.1, 2.75, 0], 0.7),
      names = {
        leave: S.label("leaving the ice", [0.3, 2.75, 0], 0.7),
        join: S.label("joining the ice", [0.3, -2.75, 0], 0.7),
        bit: S.label("", [3, 2.2, 0.6], 0.6),
      },
      LOW = -25, // the bottom of the thermometer, °C
      tempY = (c) => -2 + ((c - LOW) / 30) * 4;
    scene.add(
      many.mesh,
      mercury,
      lifeMesh(T, new T.BoxGeometry(8.6, 4.4, 0.1), lifeMat(T, 0x1f3a5f, 0.6), [0.3, 0, -0.6]),
      lifeMesh(T, new T.BoxGeometry(0.4, 4.3, 0.05), lifeMat(T, 0xf4f6f7, 0.9), [-5.1, 0, -0.1]),
      lifeMesh(T, new T.SphereGeometry(0.3, 16, 12), new T.MeshBasicMaterial({ color: 0xe74c3c }), [-5.1, -2.25, 0]),
    );
    for (const c of [0, -10, -20]) {
      scene.add(lifeMesh(T, new T.BoxGeometry(0.3, 0.04, 0.06), simMat(T, 0x2c3e50, 0.8), [-4.85, tempY(c), 0.05]));
      S.label(String(c).replace("-", "−"), [-4.4, tempY(c), 0], 0.45);
    }
    S.label("ice", [-2.9, 2.75, 0], 0.6);
    S.label("water", [3.4, -2.75, 0], 0.6);
    camera.position.set(-0.4, 0, 12.5);
    S.orbit.target.set(-0.4, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 22;
    let kind = "salt",
      grams = 0,
      temp = 0,
      time = 0;
    const draw = () => {
      const goal = m2FreezesAt(kind, grams),
        // how many columns of ice are left: the colder balance is reached by melting more ice
        edge = -3.7 + 0.62 * (5 - (5 * -goal) / 26),
        wob = S.calm ? 0 : 0.09,
        nBits = kind === "salt" ? Math.round((grams / 23) * BITS) : Math.round((grams / 23) * 3);
      for (let i = 0; i < ICE; i++) {
        const col = Math.floor(i / 7),
          row = i % 7,
          x = -3.7 + col * 0.62,
          shake = S.calm ? 0 : 0.03 * (1 + temp / 40);
        many.put(
          i,
          [
            x + shake * Math.sin(time * 9 + i),
            (row - 3 + (col % 2) * 0.5) * 0.58 + shake * Math.cos(time * 8 + i * 2),
            0,
          ],
          x < edge ? 0.27 : 1e-4,
          [0, 0, 0],
          0xdff3ff,
        );
      }
      wet.forEach((w, i) =>
        many.put(
          ICE + i,
          [
            m2Mix(edge + 0.35, 4.3, w.u) + wob * Math.sin(time * 2.3 + w.ph),
            w.y + wob * Math.cos(time * 2 + w.ph * 2),
            w.z,
          ],
          0.25,
          [0, 0, 0],
          0x4aa3e8,
        ),
      );
      bits.forEach((b, i) => {
        const salt = kind === "salt";
        many.put(
          ICE + WET + i,
          [
            m2Mix(edge + 0.3, 4.3, b.u) + wob * Math.sin(time * 2 + b.ph),
            b.y + wob * Math.cos(time * 2.6 + b.ph),
            b.z + 0.3,
          ],
          i >= nBits ? 1e-4 : salt ? (i % 2 ? 0.2 : 0.13) : 0.42,
          [0, 0, 0],
          salt ? (i % 2 ? 0x58d68d : 0xaf7ac5) : 0xf5b041,
        );
      });
      many.done();
      // leaving slows as it gets colder; joining depends on how much of the water at the ice is really water
      const leaves = 1.7 * (1 + temp / 40),
        joins = 1.7 * (1 + goal / 40);
      leave.set(edge - 0.5, 2.1, 0.5, leaves, 0, 0);
      join.set(edge - 0.5 + joins, -2.1, 0.5, -joins, 0, 0);
      mercury.scale.y = tempY(temp) + 2.25;
      mercury.position.y = -2.25 + mercury.scale.y / 2;
      reading.userData.set(`${temp > -0.5 ? "0" : "−" + Math.round(-temp)} °C`);
      names.bit.userData.set(nBits ? (kind === "salt" ? "salt bits" : "sugar molecule") : "");
      const settling = Math.abs(temp - goal) > 0.4;
      S.say(
        (grams === 0
          ? "Wet ice at 0 °C. Water particles leave the ice (yellow arrow) and join it (white arrow) all the time, equally fast, so the ice neither grows nor shrinks. Add salt."
          : settling
            ? temp > goal
              ? "The dissolved bits get in the way, so fewer water particles join the ice. Just as many leave. More leaving than joining means melting, and melting takes heat, so everything gets colder."
              : "Less in the way now: more particles join the ice than leave."
            : kind === "salt"
              ? `Balance again: leaving has slowed in the cold until it matches joining, at about ${reading.userData.text}. That is how a kulfi seller's pot of ice and salt gets cold enough to freeze sweet milk.${grams >= 23 ? " Salt cannot take it lower than about −21 °C." : ""}`
              : "Sugar does the same, but only a little. A sugar molecule is much bigger, so the same weight of sugar holds about ten times fewer bits to get in the way.") +
          " A simple picture, with the particles drawn huge. A real bowl warms from the room, so you will measure less cold.",
      );
    };
    S.frame((dt, t) => {
      const goal = m2FreezesAt(kind, grams);
      if (S.calm && temp === goal) return;
      temp = S.calm || Math.abs(goal - temp) < 0.05 ? goal : temp + (goal - temp) * Math.min(1, dt * 0.9);
      time = t;
      draw();
    });
    S.slider("Grams in 100 g of mix", [0, 23, 10, 1], " g", (v) => ((grams = v), draw()));
    m2Choose(S, ["Salt", "Sugar"], 0, (i) => ((kind = i ? "sugar" : "salt"), draw()));
  },
};

/* states.strange-states: one spot of a liquid crystal screen. A twisted layer of rod-shaped molecules turns the light
   so that it fits through the second filter; a voltage untwists the layer and the spot goes dark. */
SIMS["liquid-crystal-pixel"] = {
  title: "One spot of a liquid crystal screen",
  run(S) {
    const { T, scene, camera } = S,
      LAYERS = 9,
      rods = m2Many(T, new T.CapsuleGeometry(0.11, 0.55, 4, 10), simMat(T, 0x5dade2, 0.4), LAYERS * 4),
      waves = m2Many(T, new T.BoxGeometry(0.09, 1.5, 0.09), new T.MeshBasicMaterial({ color: 0xffd23f }), LAYERS + 5),
      stripes = (turned) => {
        const cv = document.createElement("canvas"),
          g = cv.getContext("2d");
        cv.width = cv.height = 128;
        g.fillStyle = "rgba(120,140,170,.35)";
        g.fillRect(0, 0, 128, 128);
        g.fillStyle = "rgba(20,30,50,.9)";
        for (let i = 4; i < 128; i += 16)
          g.fillRect(turned ? 0 : i, turned ? i : 0, turned ? 128 : 6, turned ? 6 : 128);
        const m = lifeMesh(
          T,
          new T.PlaneGeometry(2.6, 2.6),
          new T.MeshBasicMaterial({ map: new T.CanvasTexture(cv), transparent: true, side: T.DoubleSide }),
          [turned ? 3 : -3, 0, 0],
        );
        m.rotation.y = Math.PI / 2;
        return m;
      },
      spotMat = new T.MeshBasicMaterial({ color: 0xffffff }),
      spot = lifeMesh(T, new T.CircleGeometry(1.1, 40), spotMat, [4.55, 0, 0]),
      spotName = S.label("bright spot", [4.6, -1.75, 0], 0.6);
    spot.rotation.y = -Math.PI / 2;
    scene.add(
      rods.mesh,
      waves.mesh,
      stripes(false),
      stripes(true),
      spot,
      lifeMesh(T, new T.BoxGeometry(0.15, 2.8, 2.8), simMat(T, 0x1b2631, 0.8), [4.65, 0, 0]),
      lifeMesh(T, new T.BoxGeometry(0.3, 2.6, 2.6), new T.MeshBasicMaterial({ color: 0xfdfefe }), [-4.9, 0, 0]),
    );
    S.label("lamp", [-4.9, 1.8, 0], 0.55);
    S.label("filter 1", [-3, -1.8, 0], 0.55);
    S.label("filter 2", [3, 1.8, 0], 0.55);
    S.label("rod-shaped molecules", [0, -1.8, 0], 0.8);
    camera.position.set(-4, 3.4, 12.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 22;
    let steps = 0;
    const draw = () => {
      // nothing happens below a threshold; above it the rods swing round to face along the light and the twist is lost
      const v = m2Clamp((steps - 2) / 6),
        swing = v * v * (3 - 2 * v),
        turns = (Math.PI / 2) * (1 - swing), // how far the light's wave is turned by the time it reaches filter 2
        bright = Math.sin(turns) ** 2;
      for (let k = 0; k < LAYERS; k++) {
        const x = -2 + k * 0.5,
          twist = ((Math.PI / 2) * k) / (LAYERS - 1),
          // rods touching the two glass plates are held by the glass; the ones in the middle swing most
          stands = ((swing * Math.PI) / 2.2) * Math.sqrt(Math.sin((Math.PI * k) / (LAYERS - 1)));
        for (let j = 0; j < 4; j++)
          rods.put(k * 4 + j, [x, j < 2 ? 0.78 : -0.78, j % 2 ? 0.78 : -0.78], 1, [twist, 0, -stands]);
        waves.put(k + 3, [x, 0, 0], 1, [(turns * k) / (LAYERS - 1), 0, 0]);
      }
      // before filter 1 the light waves every way (three bars); after it, one way; after filter 2, only what fits
      [0, 1, 2].forEach((i) => waves.put(i, [-3.9, 0, 0], 1, [(i * Math.PI) / 3, 0, 0]));
      waves.put(LAYERS + 3, [-2.5, 0, 0], 1, [0, 0, 0]);
      waves.put(LAYERS + 4, [3.8, 0, 0], [1, Math.max(Math.sin(turns), 0.001), 1], [Math.PI / 2, 0, 0]);
      rods.done();
      waves.done();
      spotMat.color.setScalar(0.06 + 0.94 * bright);
      spotName.userData.set(bright > 0.6 ? "bright spot" : bright < 0.2 ? "dark spot" : "grey spot");
      S.say(
        (swing < 0.05
          ? "No voltage. The rods twist a quarter turn from one glass to the other, and the light's wave (yellow bars) turns with them. So it fits through filter 2, which is set crosswise to filter 1. The spot is bright."
          : swing > 0.9
            ? "The voltage has swung the rods round to face along the light. The twist is gone, so the light's wave is not turned, and filter 2 blocks it. The spot is dark. The black digits on a calculator are spots like this."
            : "The rods are starting to swing round. Less of the light is turned, so less gets through filter 2.") +
          " The rods are drawn huge: the real layer is thinner than a hair. They flow like a liquid but point one way like a crystal.",
      );
    };
    S.slider("Voltage (steps)", [0, 10, 0, 1], "", (v) => ((steps = v), draw()));
    S.toggle("A Bengaluru discovery", false, (on) =>
      on
        ? S.say(
            "Every liquid crystal known before 1977 was made of rod-shaped molecules like these. That year Sivaramakrishna Chandrasekhar, B. K. Sadashiva and K. A. Suresh, at the Raman Research Institute in Bengaluru, showed that flat disc-shaped molecules can make liquid crystals too. They pile up in columns.",
          )
        : draw(),
    );
  },
};

/* making-things.biomimicry: a water drop on a leaf. On a smooth leaf it spreads and slides over the dust; on the tiny
   waxy bumps of a lotus leaf it sits on the tips, stays round, rolls and carries the dust away. */
SIMS["lotus-leaf-drop"] = {
  title: "Water on a lotus leaf",
  run(S) {
    const { T, scene, camera } = S,
      rnd = atomRnd(3),
      leaf = new T.Group(),
      bumps = m2Many(T, new T.SphereGeometry(1, 10, 8), simMat(T, 0x7fc66a, 0.8), 34 * 9),
      dust = Array.from({ length: 14 }, (_, i) => ({ x: -2.7 + i * 0.42, z: (rnd() - 0.5) * 0.7, a: rnd() * 6.3 })),
      specks = m2Many(T, new T.BoxGeometry(0.18, 0.14, 0.18), simMat(T, 0x3e2723, 0.8), dust.length),
      drop = new T.Mesh(
        new T.BufferGeometry(),
        new T.MeshStandardMaterial({ color: 0x8fd0ff, transparent: true, opacity: 0.6, roughness: 0.05 }),
      ),
      trail = lifeMesh(T, new T.BoxGeometry(1, 0.02, 1.3), lifeMat(T, 0x8fd0ff, 0.45), [0, 0.02, 0]),
      leafName = S.label("", [0, -2.2, 0], 0.8),
      dustName = S.label("dust", [1.6, 1.2, 0], 0.5),
      VOLUME = (4 / 3) * Math.PI * 0.62 ** 3;
    leaf.add(
      lifeMesh(T, new T.BoxGeometry(9, 0.4, 3.2), simMat(T, 0x4c9a4a, 0.8), [0, -0.2, 0]),
      bumps.mesh,
      specks.mesh,
      drop,
      trail,
    );
    leaf.rotation.z = -0.14;
    scene.add(leaf);
    camera.position.set(0, 3, 10.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 20;
    let rough = 1,
      along = 0.45;
    const draw = () => {
      // the rougher the leaf, the less the water touches it and the rounder the drop sits (a model of the contact angle)
      const tall = 0.12 * rough,
        angle = ((65 + 95 * rough) * Math.PI) / 180,
        r = Math.cbrt((3 * VOLUME) / (Math.PI * (2 + Math.cos(angle)) * (1 - Math.cos(angle)) ** 2)),
        x = -3.5 + 7 * along,
        carries = m2Clamp((rough - 0.45) / 0.35);
      for (let i = 0; i < 34; i++)
        for (let j = 0; j < 9; j++)
          bumps.put(
            i * 9 + j,
            [(i - 16.5) * 0.265, 0, (j - 4) * 0.36 + (i % 2) * 0.18],
            [0.1, Math.max(tall, 0.001), 0.1],
          );
      bumps.done();
      drop.geometry.dispose();
      drop.geometry = new T.SphereGeometry(r, 36, 18, 0, Math.PI * 2, 0, angle);
      drop.position.set(x, tall - r * Math.cos(angle), 0);
      let taken = 0;
      dust.forEach((d, i) => {
        const picked = d.x < x && i / dust.length < carries;
        if (picked) taken++;
        // dust the drop has picked up rides inside it, low down
        specks.put(
          i,
          picked
            ? [x + Math.cos(d.a) * r * 0.45, tall + 0.12 + (i % 3) * 0.1, Math.sin(d.a) * r * 0.45]
            : [d.x, tall + 0.05, d.z],
          1,
          [0, d.a, 0],
        );
      });
      specks.done();
      trail.visible = carries < 1 && along > 0.02;
      trail.material.opacity = 0.45 * (1 - carries);
      trail.scale.x = Math.max(0.01, x + 3.5);
      trail.position.x = (x - 3.5) / 2;
      trail.position.y = tall + 0.02;
      dustName.visible = taken < dust.length;
      leafName.userData.set(
        rough > 0.8 ? "lotus leaf: tiny waxy bumps" : rough < 0.2 ? "a smooth leaf" : "a leaf with low bumps",
      );
      S.say(
        (rough > 0.8
          ? `The drop rests only on the tips of the bumps, with air underneath, so it stays round and rolls. Dust grips the water better than the waxy tips, so the drop carries it away${taken ? `: ${taken} specks so far` : ""}. Rain washes a lotus's leaves clean.`
          : rough < 0.2
            ? "On a smooth leaf the water touches the whole surface under it. The drop spreads flat, slides, leaves a wet trail, and the dust stays where it was."
            : "With low bumps the drop is rounder and takes some of the dust, but not all.") +
          " The bumps are drawn huge: real ones are far too small to see, and the drop's shape here is a simple model.",
      );
    };
    S.slider("Bumps on the leaf", [0, 1, 1, 0.05], "", (v) => ((rough = v), draw()));
    S.slider("Roll the drop", [0, 1, 0.45, 0.01], "", (v) => ((along = v), draw()));
  },
};

/* making-things.design-and-build: the lesson's Tube Stand Test. A paper tube 30 cm tall and 6.7 cm wide on a table that
   tilts. It stands while a string hung from its balance point lands inside its base. */
SIMS["tube-lean"] = {
  title: "How far can a tube lean?",
  run(S) {
    const { T, scene, camera } = S,
      CM = 0.16, // scene units for each centimetre
      table = new T.Group(),
      stand = new T.Group(),
      card = lifeMesh(T, new T.BoxGeometry(15, 0.4, 15), simMat(T, 0xe67e22, 0.8), [0, 0.2, 0]),
      katori = lifeMesh(
        T,
        new T.SphereGeometry(5, 24, 12, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2),
        new T.MeshStandardMaterial({ color: 0xc9d1d9, metalness: 0.7, roughness: 0.3, side: T.DoubleSide }),
        [0, 35, 0],
      ),
      point = lifeMesh(T, new T.SphereGeometry(1.1, 16, 12), new T.MeshBasicMaterial({ color: 0xe74c3c }), [0, 15, 5]),
      string = lifeMesh(
        T,
        new T.CylinderGeometry(0.15, 0.15, 1, 6),
        new T.MeshBasicMaterial({ color: 0xffffff }),
        [0, 0, 5],
      ),
      bob = lifeMesh(T, new T.SphereGeometry(0.8, 12, 10), new T.MeshBasicMaterial({ color: 0xffffff }), [0, 0, 5]),
      footMat = new T.MeshBasicMaterial({ color: 0x2ecc71 }),
      foot = lifeMesh(T, new T.BoxGeometry(1, 0.3, 1.5), footMat, [0, 0.1, 8.5]),
      pointName = S.label("balance point", [0, 0, 0], 0.7),
      footName = S.label("base", [0, 0, 0], 0.5);
    stand.add(
      lifeMesh(T, new T.CylinderGeometry(3.35, 3.35, 30, 28, 1, true), simMat(T, 0xfdf2d0, 0.8), [0, 15, 0]),
      card,
      katori,
    );
    stand.children[0].material.side = T.DoubleSide;
    table.add(
      lifeMesh(T, new T.BoxGeometry(46, 1.2, 20), simMat(T, 0x8d6e4b, 0.8), [0, -0.6, 0]),
      stand,
      point,
      string,
      bob,
      foot,
    );
    table.scale.setScalar(CM);
    table.position.set(-0.8, -2.6, 0);
    scene.add(table, lifeMesh(T, new T.BoxGeometry(11, 0.2, 4), simMat(T, 0x566573, 0.8), [0, -3.6, 0]));
    camera.position.set(0, 1.2, 12.5);
    S.orbit.target.set(0, 0.4, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 22;
    let tilt = 8,
      wide = false,
      loaded = false,
      fallen = false;
    const draw = () => {
      const half = wide ? 7.5 : 3.35,
        high = loaded ? 30 : 15, // the balance point: halfway up the tube, lifted to about the top by a steel katori
        rad = (tilt * Math.PI) / 180,
        lands = high * Math.tan(rad), // where the string meets the table, measured from the middle of the base
        tips = Math.round((Math.atan(half / high) * 180) / Math.PI);
      if (lands > half) fallen = true;
      table.rotation.z = -rad;
      card.visible = wide;
      katori.visible = loaded;
      // a fallen stand lies on the table, turned over the downhill edge of its base
      stand.rotation.z = fallen ? -Math.PI / 2 : 0;
      stand.position.set(fallen ? half : 0, fallen ? half : 0, 0);
      point.visible = string.visible = bob.visible = foot.visible = !fallen;
      point.position.y = high;
      string.position.set(lands / 2, high / 2, 5);
      string.scale.y = Math.hypot(lands, high);
      string.rotation.z = Math.atan2(lands, high);
      bob.position.set(lands, 0.8, 5);
      foot.scale.x = half * 2;
      footMat.color.set(lands > half * 0.8 ? 0xf39c12 : 0x2ecc71);
      table.updateMatrixWorld();
      pointName.visible = footName.visible = !fallen;
      pointName.position.copy(table.localToWorld(new T.Vector3(-13, high + 2, 5)));
      footName.position.copy(table.localToWorld(new T.Vector3(-half - 4, -3.5, 9)));
      S.say(
        (fallen
          ? `Over it goes. The string from the balance point landed outside the base. This stand tips at about ${tips}°. Stand it up and change the base or the load.`
          : `The string hangs straight down from the balance point (red). While it lands inside the base (green strip), the stand stands. ${lands > half * 0.8 ? "It is almost at the edge now. " : ""}This stand should tip at about ${tips}°.`) +
          (wide && !fallen
            ? " The paper did not change: only what the tube stands on. Standing is something the tube, its base and the table do together."
            : "") +
          " A model: test it with a real paper tube.",
      );
    };
    const slider = S.slider("Tilt the table", [0, 35, 8, 0.5], "°", (v) => ((tilt = v), draw()));
    S.buttons([["Stand it up", () => ((fallen = false), slider.set(Math.min(tilt, 4)))]]);
    S.toggle("Wide card base", false, (on) => ((wide = on), (fallen = false), draw()));
    S.toggle("Steel katori on top", false, (on) => ((loaded = on), (fallen = false), draw()));
  },
};

/* making-things.paper: from pulp to sheet, the way a Kagzi papermaker makes one. Beat the fibres apart in water, lift
   them out on a screen (the mould), let the water drain, press and dry. No glue: the fibres hold each other. */
const M2_PULPS = [
  {
    name: "Cotton rags",
    color: 0xf7f3e8,
    long: 1,
    says: "Old cotton cloth, the way the Kagzi papermakers of Sanganer near Jaipur make paper by hand. Cotton fibres are long, so the sheet is strong.",
  },
  {
    name: "Grasses",
    color: 0xdcd9a6,
    long: 0.75,
    says: "Bamboo, straw or the crushed cane left after sugar is made. Many mills in India use these in place of trees.",
  },
  {
    name: "Wood",
    color: 0xd9b98a,
    long: 0.55,
    says: "Wood chips, cooked and beaten until the fibres come apart. Most paper today is made this way, and it costs trees, water and energy.",
  },
];
const M2_PULP_STEPS = ["1 beat", "2 dip and lift", "3 drain", "4 press and dry", "a sheet of paper"];
SIMS["pulp-to-sheet"] = {
  title: "From pulp to a sheet of paper",
  run(S) {
    const { T, scene, camera } = S,
      rnd = atomRnd(9),
      N = 260,
      fibreMat = new T.MeshStandardMaterial({ roughness: 0.9 }),
      many = m2Many(T, new T.CylinderGeometry(0.022, 0.022, 0.8, 5), fibreMat, N),
      lumps = Array.from({ length: 6 }, () => [(rnd() - 0.5) * 4.4, -2.3 + rnd() * 1.1, (rnd() - 0.5) * 2]),
      fibres = Array.from({ length: N }, (_, i) => {
        const lump = lumps[i % 6];
        return {
          lump: lump.map((v) => v + (rnd() - 0.5) * 0.45),
          loose: [(rnd() - 0.5) * 5, -2.5 + rnd() * 1.6, (rnd() - 0.5) * 2.5],
          mat: [(rnd() - 0.5) * 3.6, rnd(), (rnd() - 0.5) * 2.1],
          turn: [rnd() * 3.14, rnd() * 3.14, rnd() * 3.14],
          flat: rnd() * 3.14,
          caught: i % 5 < 3,
        };
      }),
      mould = new T.Group(),
      mesh = document.createElement("canvas"),
      drips = m2Many(T, new T.SphereGeometry(0.06, 8, 6), lifeMat(T, 0x6ab7f5), 10),
      press = lifeMesh(T, new T.BoxGeometry(4.3, 0.3, 2.8), simMat(T, 0x6e4b2a, 0.8), [0, 0, 0]),
      stepName = S.label("", [0, 3.3, 0], 0.8),
      mouldName = S.label("mould (a screen)", [3.3, 0, 0], 0.7),
      wallMat = simMat(T, 0x7b5b3a, 0.8),
      g = mesh.getContext("2d");
    mesh.width = mesh.height = 128;
    g.strokeStyle = "rgba(230,230,230,.9)";
    for (let i = 0; i <= 128; i += 8) g.strokeRect(i, -1, 8, 130), g.strokeRect(-1, i, 130, 8);
    const net = lifeMesh(
      T,
      new T.PlaneGeometry(4, 2.5),
      new T.MeshBasicMaterial({ map: new T.CanvasTexture(mesh), transparent: true, side: T.DoubleSide }),
      [0, 0, 0],
    );
    net.rotation.x = -Math.PI / 2;
    mould.add(
      net,
      lifeMesh(T, new T.BoxGeometry(4.3, 0.14, 0.14), wallMat, [0, 0, 1.3]),
      lifeMesh(T, new T.BoxGeometry(4.3, 0.14, 0.14), wallMat, [0, 0, -1.3]),
      lifeMesh(T, new T.BoxGeometry(0.14, 0.14, 2.7), wallMat, [2.1, 0, 0]),
      lifeMesh(T, new T.BoxGeometry(0.14, 0.14, 2.7), wallMat, [-2.1, 0, 0]),
    );
    scene.add(
      many.mesh,
      mould,
      drips.mesh,
      press,
      lifeMesh(T, new T.BoxGeometry(5.6, 1.9, 3.1), lifeMat(T, 0x4aa3e8, 0.3, { depthWrite: false }), [0, -1.85, 0]),
      lifeMesh(T, new T.BoxGeometry(6, 0.2, 3.5), wallMat, [0, -2.9, 0]),
      lifeMesh(T, new T.BoxGeometry(6, 2.3, 0.2), wallMat, [0, -1.75, -1.75]),
      lifeMesh(T, new T.BoxGeometry(0.2, 2.3, 3.5), wallMat, [-3, -1.75, 0]),
      lifeMesh(T, new T.BoxGeometry(0.2, 2.3, 3.5), wallMat, [3, -1.75, 0]),
    );
    S.label("tub of water", [0, -3.4, 1.8], 0.6);
    camera.position.set(0, 3.4, 11.5);
    S.orbit.target.set(0, -0.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 22;
    let step = 1.6,
      pulp = M2_PULPS[0];
    const ease = (t) => m2Clamp(t) ** 2 * (3 - 2 * m2Clamp(t)),
      draw = () => {
        const lift = ease(step - 1), // 0 the mould is under the water, 1 it is lifted clear
          y = -2.6 + 3.9 * lift,
          thick = step < 2 ? 0.34 : step < 3 ? m2Mix(0.34, 0.14, step - 2) : m2Mix(0.14, 0.04, ease((step - 3) * 2)),
          dry = ease(step - 3);
        mould.position.y = y;
        mouldName.position.y = y + 0.5;
        fibres.forEach((f, i) => {
          const freed = ease(step),
            on = f.caught ? ease((step - 1) * 2.2) : 0, // caught fibres settle on the screen as it comes up
            p = [0, 1, 2].map((k) =>
              m2Mix(m2Mix(f.lump[k], f.loose[k], freed), k === 1 ? y + 0.03 + f.mat[1] * thick : f.mat[k], on),
            );
          many.put(
            i,
            p,
            [1, pulp.long, 1],
            [m2Mix(f.turn[0], Math.PI / 2, on), m2Mix(f.turn[1], 0, on), m2Mix(f.turn[2], f.flat, on)],
          );
        });
        many.done();
        fibreMat.color.set(pulp.color).multiplyScalar(m2Mix(0.72, 1, dry));
        for (let i = 0; i < 10; i++) {
          const fall = (step * 3 + i / 10) % 1;
          drips.put(
            i,
            [((i * 37) % 10) * 0.36 - 1.6, y - 0.1 - fall * 1.4, ((i * 13) % 5) * 0.4 - 0.8],
            step > 1.5 && step < 3 ? 1 : 1e-4,
          );
        }
        drips.done();
        press.visible = step > 3 && step < 3.8;
        press.position.y = y + 0.25 + 1.2 * Math.abs(step - 3.4) * 2.5;
        stepName.userData.set(M2_PULP_STEPS[Math.min(4, Math.floor(step))]);
        S.say(
          (step < 1
            ? `Beat. ${pulp.says} Soaked and beaten in water, the lumps come apart into single fibres.`
            : step < 2
              ? "Dip and lift. The papermaker dips the mould into the tub and lifts it level. The screen lets water through and holds fibres back, lying every way."
              : step < 3
                ? "Drain. Water runs out through the screen. The fibres sink onto each other in a wet mat."
                : step < 4
                  ? "Press and dry. Pressing squeezes out more water and pushes the fibres close. As they dry they hold on to each other."
                  : "A sheet of paper: a thin mat of plant fibres. No glue was used. The fibres hold each other where they touch.") +
            " The fibres are drawn much bigger than real ones.",
        );
      };
    S.slider("Step", [0, 4, 1.6, 0.05], "", (v) => ((step = v), draw()));
    m2Choose(
      S,
      M2_PULPS.map((p) => p.name),
      0,
      (i) => ((pulp = M2_PULPS[i]), draw()),
    );
  },
};

/* energy.vehicles-and-fuels: the same people going the same way by bus, by car and by scooter, and the fuel each way
   burns. The lesson's numbers: a city bus goes about 4 km on a litre, a car about 15, a scooter about 45. */
const M2_RIDES = [
  { name: "bus", kmPerLitre: 4, seats: 50, color: 0xe74c3c, size: [2.3, 0.55, 0.5], perRow: 1 },
  { name: "cars", kmPerLitre: 15, seats: 4, color: 0x3498db, size: [0.36, 0.2, 0.2], perRow: 13 },
  { name: "scooters", kmPerLitre: 45, seats: 2, color: 0x27ae60, size: [0.22, 0.14, 0.08], perRow: 17 },
];
const M2_TRIP = 10; // kilometres
SIMS["fill-the-bus"] = {
  title: "Fill the bus",
  run(S) {
    const { T, scene, camera } = S,
      PEOPLE = 50,
      box = new T.BoxGeometry(1, 1, 1),
      lanes = M2_RIDES.map((r, i) => ({
        ...r,
        z: [-2.3, -1.1, 1.3][i],
        many: m2Many(T, box, simMat(T, r.color, 0.5), PEOPLE),
        heads: m2Many(T, new T.SphereGeometry(0.06, 8, 6), simMat(T, 0xfde3a7, 0.8), PEOPLE),
        cans: m2Many(T, new T.CylinderGeometry(0.11, 0.11, 1, 10), simMat(T, 0xf1c40f, 0.4), 34),
      })),
      panel = mechText(S, [0, 0, 0], 0.012, 4, true);
    lanes.forEach((l, i) => {
      scene.add(l.many.mesh, l.heads.mesh, l.cans.mesh);
      S.label(l.name, [-4.2, 0.5, [-2.3, -0.6, 1.7][i]], 0.45);
    });
    scene.add(lifeMesh(T, new T.BoxGeometry(11.5, 0.1, 6.4), simMat(T, 0x4a4f57, 0.8), [0.4, -0.05, 0]));
    S.label("fuel for the trip", [3.9, 0.9, -3], 0.7);
    camera.position.set(0, 8.5, 8.5);
    S.orbit.target.set(0.3, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 22;
    S.orbit.maxPolarAngle = 1.5;
    let people = 30,
      share = true,
      numbers = false;
    const draw = () => {
      const litres = lanes.map((l) => {
        const seats = l.name === "bus" || share ? l.seats : 1,
          n = Math.ceil(people / seats),
          used = (n * M2_TRIP) / l.kmPerLitre,
          [w, h, d] = l.size;
        for (let i = 0; i < PEOPLE; i++) {
          const x = -3.6 + (i % l.perRow) * (w + 0.07) + w / 2,
            z = l.z + Math.floor(i / l.perRow) * (d + 0.12);
          l.many.put(i, [x, h / 2, z], i < n ? l.size : 1e-4);
          // each rider is a dot on the roof of the vehicle that carries them
          const v = Math.floor(i / seats),
            k = i % seats,
            vx = -3.6 + (v % l.perRow) * (w + 0.07) + w / 2,
            vz = l.z + Math.floor(v / l.perRow) * (d + 0.12),
            cols = Math.ceil(seats / 2);
          l.heads.put(
            i,
            [vx + ((Math.floor(k / 2) + 0.5) / cols - 0.5) * w * 0.9, h + 0.04, vz + (k % 2 ? 0.25 : -0.25) * d],
            i < people ? 1 : 1e-4,
          );
        }
        // one can for each litre; the last can is as tall as the part of a litre that is left
        for (let c = 0; c < 34; c++) {
          const part = m2Clamp(used - c);
          l.cans.put(
            c,
            [2.3 + (c % 12) * 0.27, 0.2 * part, l.z + Math.floor(c / 12) * 0.3],
            part ? [1, 0.4 * part, 1] : 1e-4,
          );
        }
        l.many.done();
        l.heads.done();
        l.cans.done();
        return used;
      });
      const best = lanes[litres.indexOf(Math.min(...litres))].name,
        show = (v) => +v.toFixed(1);
      panel.set(
        numbers
          ? [
              `${people} people, ${M2_TRIP} km`,
              ...lanes.map(
                (l, i) => `${l.name}: ${show(litres[i])} L, ${Math.round((litres[i] * 1000) / people)} mL each`,
              ),
            ]
          : [],
      );
      S.say(
        `${people} ${people > 1 ? "people go" : "person goes"} ${M2_TRIP} km. Each yellow can is one litre of fuel. ${
          best === "bus"
            ? "The bus burns the most fuel of any one vehicle, but one bus carries everybody, so it uses the least here."
            : `With so few riders the big bus is mostly empty seats, and the ${best} use the least. Sharing saves fuel only when the seats are filled.`
        } ${share ? "" : "With one person in each car and scooter, the road fills up and so do the cans. "}The numbers are rough ones for a city bus, a car and a scooter: real ones differ, and a full bus burns a little more than an empty one.`,
      );
    };
    S.slider("People travelling", [1, 50, 30, 1], "", (v) => ((people = v), draw()));
    S.toggle("Share cars and scooters", true, (on) => ((share = on), draw()));
    S.toggle("Numbers", false, (on) => ((numbers = on), draw()));
  },
};
