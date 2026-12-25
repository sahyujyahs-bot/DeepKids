/* 3D scenes about habitats, kinds of life and plant needs (group habitats2). Engine and the way a scene is written: 12-sim-engine.js.
   Reuses ecoCreature (12-sims-ecology.js), lifeMat and lifeMesh (12-sims-life.js), life4Name and life4Lift (12-sims-life4.js),
   mechText (12-sims-mechanics.js). */

// set how see-through every mesh in a group is (a creature or a tree made of simple shapes)
const hb2Fade = (obj, a) =>
  obj.traverse((m) => {
    if (!m.isMesh) return;
    m.material.transparent = a < 1;
    m.material.opacity = a;
  });
// the small readout in the top-left corner; `dist` is about how far the camera stands from the middle of the scene, so
// the words come out the same size on screen in every scene (the scenes of 12-sims-living2.js still use it)
const hb2Panel = (S, dist, rows) => mechText(S, [0, 0, 0], 0.0014 * dist, rows, true);

/* ---------- Forest layers ---------- */
const HB2_LAYERS = [
  {
    name: "Forest floor",
    from: 0,
    to: 0.8,
    light: "very little",
    say: "The floor is dark and damp. Fallen leaves rot into soil here. Frogs, snakes, worms and fungi live here.",
  },
  {
    name: "Bushes",
    from: 0.8,
    to: 2.1,
    light: "a little",
    say: "Bushes and young trees grow in the shade. Grasshoppers and other insects feed on their leaves.",
  },
  {
    name: "Middle layer",
    from: 2.1,
    to: 4.3,
    light: "some",
    say: "Smaller trees and climbers grow here. Caterpillars chew leaves, and small birds rest and nest.",
  },
  {
    name: "Canopy",
    from: 4.3,
    to: 6.8,
    light: "a lot",
    say: "The tree tops catch most of the sunlight. Hornbills and monkeys eat fruit here.",
  },
];
// a simple monkey (langur): body, head, face and a long tail
const hb2Monkey = (T) => {
  const g = new T.Group(),
    fur = lifeMat(T, 0x8d8f94),
    face = lifeMat(T, 0x25252a),
    ball = (r, m, at, sc) => g.add(lifeMesh(T, new T.SphereGeometry(r, 14, 10), m, at, sc));
  ball(0.3, fur, [0, 0.45, 0], [1.3, 0.9, 0.8]);
  ball(0.2, face, [0.42, 0.72, 0]);
  ball(0.17, fur, [0.4, 0.78, 0], [1, 0.8, 1]);
  const tail = new T.Mesh(new T.TorusGeometry(0.38, 0.05, 8, 20, Math.PI * 1.2), fur);
  tail.position.set(-0.4, 0.62, 0);
  tail.rotation.z = Math.PI * 0.2;
  g.add(tail);
  return g;
};
SIMS["forest-layers"] = {
  title: "Homes at every level of a forest",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(7),
      groups = [[], [], [], []],
      leaf = [0x2f7d32, 0x3f9a3a, 0x4caf50],
      trunkMat = lifeMat(T, 0x6b4a2b),
      add = (o, at, layer, sc = 1) => {
        o.position.set(...at);
        o.scale.setScalar(sc);
        scene.add(o);
        groups[layer].push(o);
        return o;
      },
      tree = (x, h, r, layer, tone) => {
        const g = new T.Group();
        g.add(lifeMesh(T, new T.CylinderGeometry(0.12 * r, 0.2 * r, h, 8), trunkMat, [0, h / 2, 0]));
        for (const [dx, dy, s] of [
          [0, 0.15, 1],
          [-0.7 * r, -0.2, 0.75],
          [0.7 * r, -0.15, 0.8],
        ])
          g.add(
            lifeMesh(
              T,
              new T.SphereGeometry(r * 0.95, 14, 10),
              lifeMat(T, leaf[tone]),
              [dx, h + dy, 0],
              [s, s * 0.7, s],
            ),
          );
        return add(g, [x, 0, rnd() * 0.4 - 0.3], layer);
      };
    S.ambient.intensity = 1.3;
    S.sun.position.set(2, 9, 6);
    scene.add(lifeMesh(T, new T.BoxGeometry(7.6, 0.3, 2.6), lifeMat(T, 0x5a3b22), [0, -0.15, 0]));
    // the back wall of the cut-open forest
    scene.add(lifeMesh(T, new T.PlaneGeometry(7.6, 7), lifeMat(T, 0x1c3b2a, 0.5), [0, 3.5, -1.0]));
    // tall trees: trunk and crown (canopy), medium trees (middle), bushes
    for (const [x, h] of [
      [-2.5, 5.2],
      [0.1, 5.6],
      [2.5, 5.0],
    ])
      tree(x, h, 1.05, 3, 0)
        .children.slice(1)
        .forEach((c) => hb2Fade(c, 1));
    for (const [x, h] of [
      [-1.2, 2.8],
      [1.3, 3.1],
    ])
      tree(x, h, 0.6, 2, 1);
    for (const x of [-3, -1.7, -0.3, 1, 2, 3.1]) {
      const b = new T.Group();
      b.add(
        lifeMesh(T, new T.SphereGeometry(0.42, 12, 8), lifeMat(T, leaf[(x * 7) & 1 ? 1 : 2]), [0, 0.5, 0], [1.3, 1, 1]),
      );
      add(b, [x + 0.3, 0.9 - 0.4 + rnd() * 0.5, 0.4 + rnd() * 0.3], 1);
    }
    // fallen leaves on the floor
    const litter = new T.Group();
    for (let i = 0; i < 28; i++)
      litter.add(
        lifeMesh(T, new T.BoxGeometry(0.34, 0.03, 0.2), lifeMat(T, 0x8a5a2b + ((i * 3) % 4) * 0x0a0805), [
          rnd() * 7 - 3.5,
          0.03 + (i % 3) * 0.015,
          rnd() * 1.6 - 0.2,
        ]),
      );
    add(litter, [0, 0, 0], 0);
    // who lives where (drawn simply and much bigger than the trees would allow)
    add(ecoCreature(T, "frog"), [-2.9, 0, 0.8], 0, 0.55);
    add(ecoCreature(T, "snake"), [-0.4, 0, 0.9], 0, 0.7);
    add(ecoCreature(T, "fungi"), [1.5, 0, 0.7], 0, 0.55);
    add(ecoCreature(T, "grasshopper"), [-1.65, 1.1, 0.95], 1, 0.6);
    add(ecoCreature(T, "grasshopper"), [2, 1.15, 0.9], 1, 0.5);
    add(ecoCreature(T, "caterpillar"), [-1.2, 3.3, 0.55], 2, 0.6);
    add(ecoCreature(T, "bird"), [1.3, 3.65, 0.5], 2, 0.6);
    add(ecoCreature(T, "bird"), [-2.3, 5.6, 0.9], 3, 0.9);
    add(hb2Monkey(T), [2.0, 4.6, 0.6], 3, 0.8);
    const band = lifeMesh(T, new T.BoxGeometry(7.7, 1, 2.7), lifeMat(T, 0xfff2a8, 0.18), [0, 0, 0]);
    band.material.depthWrite = false;
    scene.add(band);
    // a name on every kind of living being and on the trees; the layer names stand in a column on the left
    for (const [name, at] of [
      ["Frog", [-2.9, 0.85, 0.9]],
      ["Snake", [-0.4, 0.85, 0.9]],
      ["Fungi", [1.5, 0.85, 0.9]],
      ["Fallen leaves", [-1.0, 0.2, 1.5]],
      ["Grasshopper", [-1.65, 1.8, 1]],
      ["Bush", [2.2, 1.75, 1]],
      ["Caterpillar", [-1.2, 3.95, 0.7]],
      ["Small tree", [1.3, 2.45, 0.9]],
      ["Bird", [1.3, 4.3, 0.7]],
      ["Tall tree", [0.1, 3.4, 0.8]],
      ["Bird", [-2.3, 6.4, 1]],
      ["Monkey", [2.0, 5.55, 0.8]],
    ])
      life4Name(S, name, at, 0.5);
    HB2_LAYERS.forEach((L) => life4Name(S, L.name, [-5.2, (L.from + L.to) / 2, 1], 0.55));
    const sunName = life4Name(S, "Sun: very little", [5.0, 0, 1], 0.5);
    S.orbit.target.set(0, 3.4, 0);
    camera.position.set(0, 3.6, 13.5);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    const show = (lv) => {
      const L = HB2_LAYERS[lv - 1];
      groups.forEach((gr, i) => gr.forEach((o) => hb2Fade(o, i === lv - 1 ? 1 : 0.3)));
      band.scale.y = L.to - L.from;
      band.position.y = (L.from + L.to) / 2;
      sunName.position.y = (L.from + L.to) / 2;
      sunName.userData.set(`Sun: ${L.light}`);
      S.say(`${L.say} (Not to scale.)`);
    };
    S.slider("Level (1 = floor)", [1, 4, 4, 1], "", show);
  },
};

/* ---------- Front eyes, side eyes ---------- */
const HB2_EYE = 80; // half of what one eye sees, in degrees (drawn simply: real eyes differ)
// how many eyes see a direction `deg` (0 = straight ahead, counting anticlockwise from above) when the eyes face `a` degrees out
const hb2Seen = (deg, a) => [a, -a].filter((c) => Math.abs(((((deg - c) % 360) + 540) % 360) - 180) <= HB2_EYE).length;
SIMS["front-or-side-eyes"] = {
  title: "Front eyes or side eyes",
  run(S) {
    const { T, scene, camera } = S,
      g = new T.Group(),
      flat = (geo, color, op) => {
        const m = new T.Mesh(
          geo,
          new T.MeshBasicMaterial({
            color,
            transparent: true,
            opacity: op,
            blending: T.AdditiveBlending,
            depthWrite: false,
            side: T.DoubleSide,
          }),
        );
        m.rotation.x = -Math.PI / 2;
        m.position.y = 0.03;
        scene.add(m);
        return m;
      },
      fields = [0x3da5ff, 0xff9a3d].map((c) => flat(new T.CircleGeometry(3, 64), c, 0.55)),
      eyeBalls = [0, 1].map(() => lifeMesh(T, new T.SphereGeometry(0.11, 10, 8), lifeMat(T, 0x111111), [0, 0.3, 0])),
      danger = lifeMesh(T, new T.ConeGeometry(0.22, 0.5, 12), lifeMat(T, 0xe23a3a), [0, 0.3, 0]),
      blind = life4Name(S, "Blind spot", [0, 0.2, 0], 0.5),
      both = life4Name(S, "Both eyes", [0, 0.2, 0], 0.5),
      alarm = life4Name(S, "Danger!", [0, 0.6, 0], 0.5),
      leftSees = life4Name(S, "Left eye: blue", [0, 0.2, 0], 0.5),
      rightSees = life4Name(S, "Right eye: orange", [0, 0.2, 0], 0.5);
    life4Name(S, "Head", [0.1, 0.7, 0.1], 0.5);
    scene.add(lifeMesh(T, new T.CircleGeometry(3.25, 64), lifeMat(T, 0x2f4a38), [0, 0, 0]));
    scene.children[scene.children.length - 1].rotation.x = -Math.PI / 2;
    // the head, seen from above, looking along +x
    g.add(
      lifeMesh(T, new T.SphereGeometry(0.42, 20, 14), lifeMat(T, 0xb48a5a), [0, 0.3, 0], [1.1, 0.8, 0.9]),
      lifeMesh(T, new T.ConeGeometry(0.2, 0.55, 12), lifeMat(T, 0xc99d6c), [0.6, 0.28, 0]),
      lifeMesh(T, new T.SphereGeometry(0.07, 8, 6), lifeMat(T, 0x222222), [0.9, 0.28, 0]),
      lifeMesh(T, new T.SphereGeometry(0.14, 10, 8), lifeMat(T, 0xa27a4c), [-0.2, 0.62, 0.3], [1, 1.6, 0.6]),
      lifeMesh(T, new T.SphereGeometry(0.14, 10, 8), lifeMat(T, 0xa27a4c), [-0.2, 0.62, -0.3], [1, 1.6, 0.6]),
      ...eyeBalls,
    );
    g.scale.setScalar(1.25);
    scene.add(g, danger);
    const rad = (d) => (d * Math.PI) / 180,
      // a spot at `deg` and `r` from the head (x ahead, up the screen is -z)
      at = (deg, r, y) => [Math.cos(rad(deg)) * r, y, -Math.sin(rad(deg)) * r];
    let a = 20,
      d = 150;
    const redraw = () => {
      [a, -a].forEach((c, i) => {
        fields[i].geometry.dispose();
        fields[i].geometry = new T.CircleGeometry(3, 64, rad(c - HB2_EYE), rad(2 * HB2_EYE));
        eyeBalls[i].position.set(...at(c * 0.9 + (i ? -10 : 10), 0.4, 0.38));
      });
      danger.position.set(...at(d, 2.6, 0.3));
      alarm.position.set(...at(d, 2.6, 0.95));
      let total = 0,
        twice = 0;
      for (let k = 0; k < 360; k++) {
        const n = hb2Seen(k, a);
        total += n > 0;
        twice += n > 1;
      }
      const sees = hb2Seen(d, a),
        behind = hb2Seen(180, a) === 0,
        ahead = hb2Seen(0, a) === 0;
      leftSees.position.set(...at(a + 55, 1.6, 0.2));
      rightSees.position.set(...at(-a - 55, 1.6, 0.2));
      blind.visible = behind || ahead;
      blind.position.set(...at(behind ? 180 : 0, 2.4, 0.2));
      both.visible = twice > 30;
      both.position.set(...at(0, 2.4, 0.2));
      const eyes = twice > 60 ? "front" : total >= 300 ? "side" : "mid";
      S.say(
        `${
          {
            front: "Front eyes: both see the same place, so a hunter can judge how far prey is. Small view around.",
            side: "Side eyes: a very wide view, so prey spots danger early, but judging distance is harder.",
            mid: "In between. Turn the eyes forward or sideways.",
          }[eyes]
        } Sees ${total}° around. Danger: ${["not seen", "seen by one eye", "seen by both eyes"][sees]}. (Drawn simply.)`,
      );
    };
    const sl1 = S.slider("Eyes turn out", [0, 90, a, 1], "°", (v) => ((a = v), redraw()));
    S.slider("Danger goes round", [0, 360, d, 1], "°", (v) => ((d = v), redraw()));
    S.buttons([
      ["Hunter's eyes", () => sl1.set(15)],
      ["Prey's eyes", () => sl1.set(80)],
    ]);
    camera.up.set(0, 0, -1);
    S.orbit.target.set(0, 0, 0);
    camera.position.set(0, 12.6, 3.5);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    life4Lift(S);
  },
};

/* ---------- Two balconies: how many kinds, and how evenly ---------- */
const HB2_KINDS = [
  { name: "Tulsi", color: 0x3f9a3a, geo: (T) => new T.SphereGeometry(0.15, 12, 8), y: 0.4 },
  { name: "Marigold", color: 0xf59a0c, geo: (T) => new T.CylinderGeometry(0.17, 0.17, 0.05, 14), y: 0.38 },
  { name: "Chilli", color: 0xd1302a, geo: (T) => new T.ConeGeometry(0.11, 0.34, 10), y: 0.45 },
  { name: "Mint", color: 0x9ad77a, geo: (T) => new T.BoxGeometry(0.22, 0.22, 0.22), y: 0.4 },
  { name: "Jasmine", color: 0xf5f5e8, geo: (T) => new T.TorusGeometry(0.1, 0.05, 8, 14), y: 0.4 },
  { name: "Aloe", color: 0x4f9f9a, geo: (T) => new T.CylinderGeometry(0.04, 0.1, 0.42, 8), y: 0.46 },
];
const HB2_POTS = 36; // the same number of plants on both balconies
// how many plants of each kind: `kinds` kinds, spread from one kind crowding out the rest (even 0) to all alike (even 1)
const hb2Mix = (kinds, even) => {
  const w = Array.from({ length: kinds }, (_, i) =>
      kinds === 1 ? 1 : (1 - even) * (i ? 0.18 / (kinds - 1) : 0.82) + even / kinds,
    ),
    spare = HB2_POTS - kinds,
    n = w.map((x) => 1 + Math.floor(x * spare)),
    left = HB2_POTS - n.reduce((a, b) => a + b, 0);
  w.map((x, i) => [x * spare - Math.floor(x * spare), i])
    .sort((p, q) => q[0] - p[0])
    .slice(0, left)
    .forEach(([, i]) => n[i]++);
  return n;
};
// evenness 0 to 1 (Pielou): 1 when every kind has the same number of plants
const hb2Even = (n) =>
  n.length < 2 ? 1 : -n.reduce((h, c) => h + (c / HB2_POTS) * Math.log(c / HB2_POTS), 0) / Math.log(n.length);
SIMS["two-balconies"] = {
  title: "Two balconies: kinds and balance",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(11),
      order = Array.from({ length: HB2_POTS }, (_, i) => i).sort(() => rnd() - 0.5),
      pot = new T.InstancedMesh(
        new T.CylinderGeometry(0.15, 0.1, 0.26, 12),
        new T.MeshStandardMaterial({ color: 0xb5603a, roughness: 0.8 }),
        HB2_POTS * 2,
      ),
      m4 = new T.Matrix4(),
      sides = [-1, 1].map((sx) => ({
        sx,
        kinds: 6,
        even: 0,
        meshes: HB2_KINDS.map((k) => {
          const m = new T.InstancedMesh(
            k.geo(T),
            new T.MeshStandardMaterial({ color: k.color, roughness: 0.6 }),
            HB2_POTS,
          );
          scene.add(m);
          return m;
        }),
      })),
      cell = (sx, i) => [sx * 1.3 + ((i % 6) - 2.5) * 0.3, ((i / 6) | 0) * 0.3 - 0.75];
    let numbers = false;
    sides.forEach(({ sx }, s) => {
      for (let i = 0; i < HB2_POTS; i++) {
        const [x, z] = cell(sx, i);
        pot.setMatrixAt(s * HB2_POTS + i, m4.makeTranslation(x, 0.13, z));
      }
      scene.add(lifeMesh(T, new T.BoxGeometry(2, 0.06, 2), lifeMat(T, 0x7a5b3a), [sx * 1.3, -0.03, 0]));
    });
    scene.add(pot);
    // a row of the six kinds, so each shape has a name
    HB2_KINDS.forEach((k, i) => {
      const x = (i - 2.5) * 0.8;
      scene.add(lifeMesh(T, k.geo(T), lifeMat(T, k.color), [x, 0.1, 2.1]));
      life4Name(S, k.name, i % 2 ? [x, 0.1, 2.75] : [x, 0.5, 2.1], 0.6);
    });
    life4Name(S, "Plant kinds", [0, 0.1, 3.5], 0.6);
    life4Name(S, "Clay pot", [-2.8, 0.5, 0.5], 0.6);
    const sideName = [-1, 1].map((sx) =>
      life4Name(S, `${sx < 0 ? "Left" : "Right"} balcony`, [sx * 1.3, 1.2, -0.5], 0.6),
    );
    const draw = () => {
      const info = sides.map((sd) => {
        const n = hb2Mix(sd.kinds, sd.even);
        let at = 0;
        sd.meshes.forEach((mesh, k) => {
          mesh.count = n[k] || 0;
          for (let j = 0; j < mesh.count; j++) {
            const [x, z] = cell(sd.sx, order[at++]);
            mesh.setMatrixAt(j, m4.makeTranslation(x, HB2_KINDS[k].y, z));
          }
          mesh.instanceMatrix.needsUpdate = true;
        });
        return { kinds: sd.kinds, even: hb2Even(n) };
      });
      pot.instanceMatrix.needsUpdate = true;
      const word = (e) => (e > 0.9 ? "all about the same" : e > 0.6 ? "fairly balanced" : "one kind crowds the rest");
      const side = (i) =>
        `${["Left", "Right"][i]}: ${info[i].kinds} kinds, ${word(info[i].even)}${numbers ? ` (balance ${info[i].even.toFixed(2)})` : ""}`;
      sideName.forEach((tag, i) => tag.userData.set(`${["Left", "Right"][i]} balcony`));
      S.say(`${side(0)}. ${side(1)}. Count the kinds and how even they are. (A model.)`);
    };
    const pick = (sd, key) => (v) => ((sd[key] = v), draw());
    S.slider("Left: kinds", [2, 6, 6, 1], "", pick(sides[0], "kinds"));
    S.slider("Left: balance", [0, 1, 0, 0.05], "", pick(sides[0], "even"));
    S.slider("Right: kinds", [2, 6, 3, 1], "", pick(sides[1], "kinds"));
    S.slider("Right: balance", [0, 1, 1, 0.05], "", pick(sides[1], "even"));
    S.toggle("Show numbers", false, (on) => ((numbers = on), draw()));
    camera.position.set(0, 6.0, 6.6);
    S.orbit.target.set(0, 0, 0.9);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 14;
    life4Lift(S);
  },
};

/* ---------- Crowded cups ---------- */
const HB2_CUPS = [4, 16, 64]; // seeds sown in each cup (the Crowded Cup Test)
const HB2_CROWD = 0.08; // how hard each neighbour presses on a seedling (made up, so the picture is clear)
SIMS["crowded-cups"] = {
  title: "Crowded cups",
  run(S) {
    const { T, scene, camera } = S,
      m4 = new T.Matrix4(),
      q = new T.Quaternion(),
      pos = new T.Vector3(),
      scl = new T.Vector3(),
      cups = HB2_CUPS.map((n, c) => {
        const x = (c - 1) * 2.2,
          stems = new T.InstancedMesh(
            new T.CylinderGeometry(1, 1, 1, 6),
            new T.MeshStandardMaterial({ color: 0x8fc46a, roughness: 0.8 }),
            n,
          ),
          leaves = new T.InstancedMesh(
            new T.SphereGeometry(1, 8, 6),
            new T.MeshStandardMaterial({ color: 0x3f9a3a, roughness: 0.7 }),
            n * 2,
          );
        const soil = lifeMesh(T, new T.CircleGeometry(0.88, 24), lifeMat(T, 0x5a3b22), [x, 0.7, 0]);
        soil.rotation.x = -Math.PI / 2;
        scene.add(
          lifeMesh(
            T,
            new T.CylinderGeometry(0.9, 0.7, 0.8, 24, 1, true),
            lifeMat(T, 0xf1ead8, 1, { side: T.DoubleSide }),
            [x, 0.4, 0],
          ),
          soil,
          stems,
          leaves,
        );
        life4Name(S, `${n}-seed cup`, [x, -0.2, 1.1], 0.55);
        return { n, x, stems, leaves };
      }),
      seedlings = life4Name(S, "Seedlings", [0, 2.6, 0.6], 0.6);
    life4Name(S, "Soil", [-2.2, 0.85, 1.2], 0.6);
    let numbers = false,
      day = 11;
    const draw = () => {
      const s = 1 - Math.exp(-day / 5),
        rel = [];
      cups.forEach(({ n, x, stems, leaves }) => {
        const crowd = 1 / (1 + HB2_CROWD * (n - 1) * s),
          cr = 1 - crowd,
          h = 0.05 + 1.1 * s * (1 + 0.45 * cr),
          rad = 0.035 * (1 - 0.5 * cr),
          ls = 0.01 + 0.22 * s * Math.sqrt(crowd);
        rel.push(crowd);
        for (let i = 0; i < n; i++) {
          // seeds spread over the soil like the seeds in a sunflower
          const r = n === 4 ? 0.4 : 0.66 * Math.sqrt((i + 0.5) / n),
            a = i * 2.39996 + (n === 4 ? 0.8 : 0),
            px = x + Math.cos(a) * r,
            pz = Math.sin(a) * r;
          stems.setMatrixAt(i, m4.compose(pos.set(px, 0.7 + h / 2, pz), q, scl.set(rad, h, rad)));
          for (const k of [0, 1])
            leaves.setMatrixAt(
              i * 2 + k,
              m4.compose(pos.set(px + (k ? 1 : -1) * ls * 0.9, 0.7 + h, pz), q, scl.set(ls, ls * 0.35, ls * 0.7)),
            );
        }
        stems.instanceMatrix.needsUpdate = true;
        leaves.instanceMatrix.needsUpdate = true;
      });
      seedlings.position.y = 0.7 + 1.1 * s * 1.45 + 0.6;
      S.say(
        `Same soil, water and light. More neighbours mean less for each seedling: smaller, and thin from stretching for light. Plants of one kind crowd most.${
          numbers ? ` Weight of each, against a lone one: ${rel.map((r) => `${Math.round(r * 100)}%`).join(", ")}.` : ""
        }`,
      );
    };
    const sl = S.slider("Days", [0, 14, day, 1], "", (v) => ((day = v), draw()));
    S.buttons([["2 days later", () => sl.set(Math.min(14, day + 2))]]);
    S.toggle("Show numbers", false, (on) => ((numbers = on), draw()));
    camera.position.set(0, 3.2, 7.0);
    S.orbit.target.set(0, 1.0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 13;
    life4Lift(S);
  },
};

/* ---------- Why small pieces rot faster ---------- */
const HB2_BLOCK = 1.2; // the size of the big piece of leaf litter
const HB2_RATE = 0.04; // how far the rotting goes in from every face each day (made up, the same for every piece)
const HB2_ROT_DAYS = HB2_BLOCK / HB2_RATE;
SIMS["cut-it-up"] = {
  title: "Why small pieces rot faster",
  run(S) {
    const { T, scene, camera } = S,
      m4 = new T.Matrix4(),
      q = new T.Quaternion(),
      pos = new T.Vector3(),
      scl = new T.Vector3(),
      leafMat = new T.MeshStandardMaterial({ color: 0x6aa84f, roughness: 0.9 }),
      fuzzMat = new T.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: 0.3, depthWrite: false }),
      mk = (n) => [
        new T.InstancedMesh(new T.BoxGeometry(1, 1, 1), leafMat, n),
        new T.InstancedMesh(new T.BoxGeometry(1, 1, 1), fuzzMat, n),
      ],
      big = mk(1),
      small = mk(64),
      pieces = life4Name(S, "27 small pieces", [1.8, 2.5, 0.5], 0.6);
    scene.add(lifeMesh(T, new T.BoxGeometry(6, 0.2, 3), lifeMat(T, 0x5a3b22), [0, -0.1, 0]), ...big, ...small);
    life4Name(S, "Big leaf piece", [-1.8, 1.9, 0.5], 0.6);
    life4Name(S, "White fuzz", [0, 0.8, 0.9], 0.6);
    life4Name(S, "Soil", [-3.4, 0.2, 1.2], 0.6);
    let cut = 3,
      day = 3,
      numbers = false,
      playing = false,
      slider;
    const place = ([core, fuzz], n, cx, edge, gap) => {
      // n pieces along each edge, each `edge` wide now, standing apart by `gap`
      core.count = fuzz.count = n ** 3;
      let i = 0;
      for (let a = 0; a < n; a++)
        for (let b = 0; b < n; b++)
          for (let c = 0; c < n; c++, i++) {
            const e = Math.max(edge.now, 0.0001);
            pos.set(cx + (a - (n - 1) / 2) * gap, e / 2 + b * gap, (c - (n - 1) / 2) * gap);
            core.setMatrixAt(i, m4.compose(pos, q, scl.set(e, e, e)));
            fuzz.setMatrixAt(i, m4.compose(pos, q, scl.set(e * 1.12, e * 1.12, e * 1.12)));
          }
      core.instanceMatrix.needsUpdate = fuzz.instanceMatrix.needsUpdate = true;
    };
    const draw = () => {
      const e0 = HB2_BLOCK / cut,
        now = (e) => Math.max(0, e - HB2_RATE * day),
        left = (e) => (now(e) / e) ** 3 * 100;
      place(big, 1, -1.8, { now: now(HB2_BLOCK) }, 0);
      place(small, cut, 1.8, { now: now(e0) }, e0 * 1.3);
      // the leaf goes from green to brown as it rots; white fuzz is the fungus
      leafMat.color.set(0x6aa84f).lerp(new T.Color(0x5b3d22), Math.min(1, day / 12));
      fuzzMat.opacity = 0.12 + 0.3 * Math.min(1, day / 10);
      pieces.userData.set(`${cut ** 3} small pieces`);
      S.say(
        `Same amount of leaf in both. White fuzz is a fungus eating from the outside in. Small pieces have more outside, so they rot sooner. (Days are made up.)${
          numbers
            ? ` Big piece: ${Math.round(left(HB2_BLOCK))}% left. Small pieces: ${Math.round(left(e0))}% left.`
            : ""
        }`,
      );
    };
    slider = S.slider("Days", [0, HB2_ROT_DAYS, day, 1], "", (v) => ((day = v), draw()));
    S.slider("Cut into", [2, 4, cut, 1], " per side", (v) => ((cut = v), draw()));
    const play = S.buttons([
      [
        "Let it rot",
        (b) => {
          if (S.calm) return slider.set(Math.min(HB2_ROT_DAYS, day + 3));
          playing = !playing;
          b.textContent = playing ? "Pause" : "Let it rot";
        },
      ],
    ])[0];
    S.frame((dt) => {
      if (!playing) return;
      if (day >= HB2_ROT_DAYS) {
        playing = false;
        play.textContent = "Let it rot";
        return;
      }
      slider.set(Math.min(HB2_ROT_DAYS, day + dt * 3));
    });
    S.toggle("Show numbers", false, (on) => ((numbers = on), draw()));
    camera.position.set(0, 3.2, 8.0);
    S.orbit.target.set(0, 0.9, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 12;
    life4Lift(S);
  },
};

/* ---------- The shortest plank (Liebig's barrel) ---------- */
const HB2_NEEDS = [
  { name: "Light", color: 0xf2c94c, start: 90 },
  { name: "Water", color: 0x4a90d9, start: 30 },
  { name: "Warmth", color: 0xe5732f, start: 75 },
  { name: "Air", color: 0xa9c6d8, start: 95 },
  { name: "Minerals", color: 0x9a6b4a, start: 60 },
];
SIMS["short-plank-barrel"] = {
  title: "The shortest plank",
  run(S) {
    const { T, scene, camera } = S,
      level = HB2_NEEDS.map((n) => n.start),
      water = lifeMesh(T, new T.CylinderGeometry(0.97, 0.97, 1, 24), lifeMat(T, 0x4aa8e8, 0.6), [-1.0, 0, 0]),
      planks = HB2_NEEDS.map((n, i) => {
        const a = (i / 5) * Math.PI * 2,
          m = lifeMesh(T, new T.BoxGeometry(1.24, 1, 0.09), lifeMat(T, n.color), [
            -1.0 + Math.cos(a) * 1.05,
            0.5,
            Math.sin(a) * 1.05,
          ]);
        m.rotation.y = -a + Math.PI / 2;
        scene.add(m);
        const tag = life4Name(S, n.name, [-1.0 + Math.cos(a) * 1.5, 1, Math.sin(a) * 1.5], 0.55);
        return { m, tag, a };
      }),
      stem = lifeMesh(T, new T.CylinderGeometry(0.05, 0.07, 1, 8), lifeMat(T, 0x4c9a3a), [2.0, 0.5, 0]),
      leafGeo = new T.SphereGeometry(1, 10, 8),
      leaves = Array.from({ length: 8 }, (_, i) => lifeMesh(T, leafGeo, lifeMat(T, 0x3f9a3a), [2.0, 0, 0])),
      mark = lifeMesh(T, new T.ConeGeometry(0.13, 0.3, 10), lifeMat(T, 0xe23a3a), [0, 0, 0]),
      bloom = lifeMesh(T, new T.SphereGeometry(0.16, 10, 8), lifeMat(T, 0xf2c94c), [2.0, 0, 0]);
    let numbers = false;
    scene.add(
      lifeMesh(T, new T.BoxGeometry(6.4, 0.2, 2.8), lifeMat(T, 0x5a3b22), [0.2, -0.1, 0]),
      lifeMesh(T, new T.CylinderGeometry(1.05, 1.05, 0.05, 24), lifeMat(T, 0x7a5b3a), [-1.0, 0.03, 0]),
      water,
      stem,
      bloom,
      mark,
      ...leaves,
    );
    const waterName = life4Name(S, "Water level", [-3.0, 1, 0.3], 0.55),
      plantName = life4Name(S, "Plant", [2.0, 1, 0], 0.55),
      arrowName = life4Name(S, "Shortest", [0, 0, 0], 0.55);
    const draw = () => {
      const low = Math.min(...level),
        short = HB2_NEEDS.filter((n, i) => level[i] - low < 5).map((n) => n.name),
        g = low / 100,
        h = (v) => 0.15 + (v / 100) * 2.1;
      planks.forEach(({ m, tag, a }, i) => {
        m.scale.y = h(level[i]);
        m.position.y = m.scale.y / 2;
        tag.position.y = m.scale.y + 0.2;
      });
      // a red arrow points at the shortest plank (the first one, if several tie)
      const worst = planks[level.indexOf(low)];
      mark.visible = low < 95;
      mark.rotation.x = Math.PI;
      mark.position.set(worst.m.position.x, worst.m.scale.y + 0.55, worst.m.position.z);
      arrowName.visible = mark.visible;
      arrowName.position.set(worst.m.position.x - 1.2, worst.m.scale.y + 0.8, worst.m.position.z);
      water.scale.y = Math.max(0.02, h(low) - 0.05);
      water.position.y = water.scale.y / 2;
      // the plant on the right grows as high as the water stands
      const top = 0.15 + 2.0 * g;
      stem.scale.y = top;
      stem.position.y = top / 2;
      leaves.forEach((lf, i) => {
        const side = i % 2 ? 1 : -1,
          at = 0.25 + (i >> 1) * 0.28,
          on = top > at + 0.1,
          sz = on ? 0.1 + 0.2 * g : 0.001;
        lf.position.set(2.0 + side * (0.12 + sz * 0.7), at + 0.05 * (i >> 1), 0);
        lf.scale.set(sz, sz * 0.35, sz * 0.7);
      });
      bloom.position.set(2.0, top + 0.1, 0);
      plantName.position.set(2.9, top * 0.6 + 0.2, 0);
      waterName.position.y = Math.max(0.3, water.scale.y + 0.1);
      bloom.scale.setScalar(g > 0.85 ? 1 : 0.001);
      S.say(
        low >= 95
          ? "No plank is short, so the plant grows well. (A model: real plants can swap a little of one need for another.)"
          : `The water only rises to the shortest plank (${short.join(" and ")}), so the plant grows only that much. Raise ${short[0]} and see.${numbers ? ` Growth: ${Math.round(g * 100)}%.` : ""}`,
      );
    };
    HB2_NEEDS.forEach((n, i) =>
      S.slider(n.name, [0, 100, n.start, 5], "", (v) => {
        level[i] = v;
        draw();
      }),
    );
    S.toggle("Show numbers", false, (on) => ((numbers = on), draw()));
    camera.position.set(0.4, 4.2, 7.6);
    S.orbit.target.set(0.4, 1.1, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 14;
    life4Lift(S);
  },
};

/* ---------- A mango turns yellow ---------- */
const hb2Smooth = (x) => (x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x));
SIMS["mango-ripens"] = {
  title: "A mango turns yellow",
  run(S) {
    const { T, scene, camera } = S,
      mango = new T.Group(),
      skinMat = lifeMat(T, 0x4f9a3a, 1, { side: T.DoubleSide }),
      fleshMat = lifeMat(T, 0xe9ecb5),
      ell = [1.15, 0.9, 0.8],
      whole = lifeMesh(T, new T.SphereGeometry(0.9, 40, 28), skinMat, [0, 0, 0], ell),
      half = lifeMesh(T, new T.SphereGeometry(0.9, 40, 28, 0, Math.PI), skinMat, [0, 0, 0], ell),
      flesh = lifeMesh(T, new T.CircleGeometry(0.9, 40), fleshMat, [0, 0, 0], [ell[0] * 0.95, ell[1] * 0.95, 1]),
      rim = lifeMesh(T, new T.RingGeometry(0.855, 0.9, 40), skinMat, [0, 0, 0.002], [ell[0], ell[1], 1]),
      stone = lifeMesh(T, new T.CircleGeometry(0.9, 24), lifeMat(T, 0xf6ecc6), [0, 0, 0.004], [0.55, 0.3, 1]),
      bar = (x, color, name) => {
        const m = lifeMesh(T, new T.BoxGeometry(0.4, 1, 0.4), lifeMat(T, color), [x, 0, 0]);
        scene.add(m);
        m.userData.name = life4Name(S, name, [x, 0, 0], 0.55);
        return m;
      },
      green = bar(2.2, 0x3f9a3a, "Green pigment"),
      yellow = bar(3.8, 0xf0a21c, "Yellow pigment"),
      skinName = life4Name(S, "Skin", [-1.9, -0.75, 0.9], 0.55),
      fleshName = life4Name(S, "Flesh", [-1.5, 0.45, 0.9], 0.55),
      stoneName = life4Name(S, "Stone", [-0.5, -0.15, 0.9], 0.55),
      wholeName = life4Name(S, "Mango", [-0.8, -1.0, 0.9], 0.55);
    half.rotation.y = Math.PI;
    mango.add(
      whole,
      half,
      flesh,
      rim,
      stone,
      lifeMesh(T, new T.CylinderGeometry(0.04, 0.05, 0.28, 8), lifeMat(T, 0x5b4a2a), [0.15, 0.9, 0]),
      lifeMesh(T, new T.SphereGeometry(0.4, 12, 8), lifeMat(T, 0x2f7d32), [0.55, 1.05, 0], [1, 0.12, 0.45]),
    );
    mango.rotation.z = -0.25;
    mango.position.set(-0.8, 0, 0);
    scene.add(mango, lifeMesh(T, new T.BoxGeometry(6.4, 0.1, 1.4), lifeMat(T, 0x5a3b22), [0.4, -1.1, 0]));
    life4Name(S, "Stalk", [-1.2, 1.6, 0.9], 0.55);
    life4Name(S, "Leaf", [0.5, 1.75, 0.9], 0.55);
    life4Name(S, "Pigments in the skin", [3.0, 1.9, 0], 0.55);
    let day = 2,
      cut = false;
    const draw = () => {
      const t = day / 10,
        chl = Math.max(0.03, 1 - hb2Smooth(t * 1.1)),
        car = 0.3 + 0.7 * hb2Smooth(t);
      skinMat.color.set(0xf0a21c).lerp(new T.Color(0x4f9a3a), Math.pow(chl, 1.2));
      fleshMat.color.set(0xf9b52a).lerp(new T.Color(0xe6eab0), Math.min(1, chl * 1.1));
      whole.visible = !cut;
      [half, flesh, rim, stone].forEach((m) => (m.visible = cut));
      green.scale.y = 1.8 * chl;
      green.position.y = -1.05 + 0.9 * chl;
      yellow.scale.y = 1.8 * car;
      yellow.position.y = -1.05 + 0.9 * car;
      green.userData.name.position.y = -1.05 + 1.8 * chl + 0.4;
      yellow.userData.name.position.y = -1.05 + 1.8 * car + 0.4;
      [skinName, fleshName, stoneName].forEach((t) => (t.visible = cut));
      wholeName.visible = !cut;
      S.say(
        chl > 0.7
          ? "A green mango: green chlorophyll hides the yellow-orange pigments already inside. Slide the days on. (Bars are drawn, not measured.)"
          : chl > 0.25
            ? "The green is breaking down, so yellow-orange shows through. Ripening fruit gives off ethylene gas, which tells fruits beside it to ripen."
            : "Ripe: little green is left, so the yellow-orange carotenoids show. Starch has turned to sugar and the flesh is soft.",
      );
    };
    S.slider("Days ripening", [0, 10, day, 1], "", (v) => ((day = v), draw()));
    S.toggle("Cut it open", false, (on) => ((cut = on), draw()));
    camera.position.set(1.0, 1.0, 9.6);
    S.orbit.target.set(1.0, 0.5, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 13;
    life4Lift(S);
  },
};

/* ---------- Why mud sinks, and phitkari ---------- */
// bits of dirt: how many, how big they are drawn, how fast they sink (height units a minute: made up, so the picture is
// clear; clay really stays up for a day or more), and the band they settle in at the bottom of the jar
const HB2_DIRT = [
  { name: "Sand", n: 90, size: 0.13, v: 0.6, band: [0.05, 0.25], color: 0xc9a46a },
  { name: "Silt", n: 260, size: 0.08, v: 0.045, band: [0.25, 0.55], color: 0x9b7a52 },
  { name: "Clay", n: 520, size: 0.05, v: 0.0015, band: [0.55, 0.95], color: 0x7a5a3c },
];
const HB2_CLUMP = 4; // minutes after the phitkari goes in before the clay starts to clump
const HB2_FLOC = 0.16; // how fast a clump of clay sinks (height units a minute)
SIMS["mud-and-phitkari"] = {
  title: "Why mud sinks, and phitkari",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(5),
      H = 3,
      jarX = -0.7,
      grains = HB2_DIRT.map((d) => {
        const bits = Array.from({ length: d.n }, () => {
          const a = rnd() * Math.PI * 2,
            r = Math.sqrt(rnd()) * 0.92;
          return {
            x: Math.cos(a) * r,
            z: Math.sin(a) * r,
            y0: 0.3 + rnd() * (H - 0.4),
            rest: d.band[0] + rnd() * (d.band[1] - d.band[0]),
          };
        });
        const pts = new T.Points(
          new T.BufferGeometry().setAttribute("position", new T.Float32BufferAttribute(new Float32Array(d.n * 3), 3)),
          new T.PointsMaterial({ color: d.color, size: d.size }),
        );
        pts.frustumCulled = false;
        scene.add(pts);
        return { d, bits, pts };
      }),
      water = lifeMesh(T, new T.CylinderGeometry(1, 1, H, 32), lifeMat(T, 0x8a6a45, 0.2), [jarX, H / 2, 0]),
      alum = lifeMesh(T, new T.BoxGeometry(0.3, 0.3, 0.3), lifeMat(T, 0xf4f4f0), [jarX + 1.4, H + 0.45, 0]),
      alumName = life4Name(S, "Phitkari", [jarX + 1.4, H + 1, 0], 0.55),
      look = life4Name(S, "Water: cloudy", [jarX, H + 0.5, 0], 0.55);
    water.material.depthWrite = false;
    scene.add(
      water,
      alum,
      lifeMesh(T, new T.CylinderGeometry(1.05, 1.05, 0.08, 32), lifeMat(T, 0xcfd8e0), [jarX, -0.04, 0]),
      lifeMesh(
        T,
        new T.CylinderGeometry(1.05, 1.05, H, 32, 1, true),
        lifeMat(T, 0xdff0ff, 0.12, { side: T.DoubleSide }),
        [jarX, H / 2, 0],
      ),
      lifeMesh(T, new T.BoxGeometry(6.2, 0.2, 2.4), lifeMat(T, 0x5a3b22), [0.2, -0.2, 0]),
    );
    life4Name(S, "Jar of muddy water", [jarX, -0.55, 1.2], 0.55);
    [
      [1.3, 0.15],
      [2.7, 0.6],
      [1.3, 1.05],
    ].forEach(([x, y], i) => life4Name(S, `${HB2_DIRT[i].name} bits`, [x, y, 0.8], 0.55));
    let min = 8,
      phit = false,
      numbers = false;
    const draw = () => {
      const settled = [],
        cloud = [];
      grains.forEach(({ d, bits, pts }, k) => {
        const p = pts.geometry.attributes.position;
        let on = 0;
        // a clump of clay: it sinks fast once the phitkari has had a few minutes to work
        const fall = (b) => b.y0 - d.v * min - (k === 2 && phit ? HB2_FLOC * Math.max(0, min - HB2_CLUMP) : 0),
          clump = k === 2 && phit ? hb2Smooth((min - HB2_CLUMP) / 6) : 0;
        bits.forEach((b, i) => {
          const y = Math.max(b.rest, fall(b));
          on += y <= b.rest + 0.001;
          p.setXYZ(i, jarX + b.x, y, b.z);
        });
        p.needsUpdate = true;
        pts.material.size = d.size * (1 + 2.2 * clump);
        pts.material.color.set(d.color).lerp(new T.Color(0xd9c7a8), clump * 0.7);
        settled.push(Math.round((on / d.n) * 100));
        cloud.push(1 - on / d.n);
      });
      const haze = cloud[0] * 0.1 + cloud[1] * 0.3 + cloud[2] * 0.6;
      water.material.opacity = 0.04 + haze * 0.5;
      look.userData.set(haze > 0.5 ? "Water: muddy" : haze > 0.15 ? "Water: cloudy" : "Water: clear");
      alum.visible = alumName.visible = phit;
      S.say(
        `${
          haze < 0.15
            ? "The water is clear. But clear is not safe: germs are too small to see, so boil or purify it."
            : phit
              ? "Phitkari cancels the push between clay bits and makes sticky lumps that sink. (Times are made up.)"
              : "Big sand sinks fast, fine silt slowly, tiny clay hardly at all: its bits push each other apart. Try phitkari."
        }${numbers ? ` ${min} min: settled sand ${settled[0]}%, silt ${settled[1]}%, clay ${settled[2]}%.` : ""}`,
      );
    };
    const sl = S.slider("Minutes", [0, 60, min, 1], "", (v) => ((min = v), draw()));
    S.toggle("Add phitkari", false, (on) => ((phit = on), draw()));
    S.buttons([["Shake the jar", () => sl.set(0)]]);
    S.toggle("Show numbers", false, (on) => ((numbers = on), draw()));
    camera.position.set(0, 2.8, 9.0);
    S.orbit.target.set(0.4, 2.0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 15;
    life4Lift(S);
  },
};

/* ---------- Compost pot: greens, browns, air ---------- */
const HB2_BITS = 150; // pieces of waste in the pot
// air in the heap from how much of it is dry browns and how often it is stirred
const hb2Air = (browns, stirs) => Math.min(1, 0.25 + 0.55 * browns + 0.035 * stirs);
SIMS["compost-pot"] = {
  title: "Compost pot: greens, browns and air",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(21),
      m4 = new T.Matrix4(),
      q = new T.Quaternion(),
      eu = new T.Euler(),
      pos = new T.Vector3(),
      scl = new T.Vector3(),
      bits = Array.from({ length: HB2_BITS }, () => {
        const a = rnd() * Math.PI * 2,
          r = Math.sqrt(rnd()) * 0.8;
        return {
          x: Math.cos(a) * r,
          y: 0.12 + rnd() * 1.15,
          z: Math.sin(a) * r,
          u: rnd(),
          rx: rnd() * 3,
          ry: rnd() * 3,
          rz: rnd() * 3,
        };
      }),
      greens = new T.InstancedMesh(new T.BoxGeometry(0.19, 0.05, 0.1), lifeMat(T, 0xffffff), HB2_BITS),
      browns = new T.InstancedMesh(new T.BoxGeometry(0.24, 0.02, 0.16), lifeMat(T, 0xb98a4e), HB2_BITS),
      airMesh = new T.InstancedMesh(new T.SphereGeometry(0.07, 8, 6), lifeMat(T, 0xcfeaff, 0.55), HB2_BITS),
      microbes = new T.Points(
        new T.BufferGeometry().setAttribute(
          "position",
          new T.Float32BufferAttribute(new Float32Array(HB2_BITS * 3), 3),
        ),
        new T.PointsMaterial({ color: 0xffe14a, size: 0.07 }),
      ),
      slime = lifeMesh(T, new T.CylinderGeometry(0.84, 0.74, 0.5, 24), lifeMat(T, 0x1f2a14, 0.6), [0, 0.3, 0]),
      glass = lifeMesh(T, new T.BoxGeometry(0.2, 1, 0.2), lifeMat(T, 0xe23a3a), [2.2, 0.1, 0]),
      smell = life4Name(S, "Smells like the first rain", [0.6, 2.45, 0.6], 0.55),
      slimeName = life4Name(S, "Sour slime", [-2.5, -0.2, 0.6], 0.55);
    // the pot, with the front cut away so the inside shows
    scene.add(
      lifeMesh(
        T,
        new T.CylinderGeometry(0.95, 0.75, 1.5, 28, 1, true, Math.PI * 0.42, Math.PI * 1.16),
        lifeMat(T, 0xb5603a, 1, { side: T.DoubleSide }),
        [0, 0.75, 0],
      ),
      lifeMesh(T, new T.CylinderGeometry(0.76, 0.76, 0.06, 28), lifeMat(T, 0x9a4f2e), [0, 0.03, 0]),
      lifeMesh(T, new T.BoxGeometry(5.4, 0.2, 2.6), lifeMat(T, 0x5a3b22), [0.2, -0.1, 0]),
      lifeMesh(T, new T.BoxGeometry(0.28, 1.4, 0.28), lifeMat(T, 0xe9eef2, 0.35), [2.2, 0.7, 0]),
      greens,
      browns,
      airMesh,
      microbes,
      slime,
      glass,
    );
    [
      ["Green scraps", 1.85],
      ["Dry browns", 1.35],
      ["Air bubbles", 0.85],
      ["Microbes", 0.35],
    ].forEach(([name, y]) => life4Name(S, name, [-2.5, y, 0.6], 0.55));
    life4Name(S, "Pot", [0, 1.8, 0.6], 0.55);
    life4Name(S, "Thermometer", [2.3, 1.75, 0], 0.55);
    const tones = [0xe8a23a, 0x8cc04a, 0xd9c24a, 0xc9552b].map((c) => new T.Color(c));
    bits.forEach((b, i) => greens.setColorAt(i, tones[i % 4]));
    greens.instanceColor.needsUpdate = true;
    const none = m4.clone().makeScale(0, 0, 0);
    let share = 0.6,
      stirs = 2;
    const draw = () => {
      const air = hb2Air(share, stirs),
        good = air >= 0.5,
        food = Math.max(0, 1 - Math.abs(share - 0.65) / 0.65),
        dry = 0.4 + 0.6 * Math.min(1, (1 - share) / 0.2),
        work = (good ? food * (0.5 + 0.5 * air) : food * 0.2) * dry;
      bits.forEach((b, i) => {
        q.setFromEuler(eu.set(b.rx, b.ry, b.rz));
        m4.compose(pos.set(b.x, b.y, b.z), q, scl.set(1, 1, 1));
        const brown = b.u < share;
        greens.setMatrixAt(i, brown ? none : m4);
        browns.setMatrixAt(i, brown ? m4 : none);
        // air gaps: more of them with more air
        airMesh.setMatrixAt(
          i,
          b.u * 0.9 + 0.05 < air * 0.8
            ? m4.compose(pos.set(-b.x * 0.9, b.y * 0.95 + 0.05, -b.z * 0.9), q, scl.set(1, 1, 1))
            : none,
        );
        const dots = microbes.geometry.attributes.position;
        dots.setXYZ(i, b.z * 0.9, b.y * 0.8 + 0.1, b.x * 0.9);
        microbes.geometry.setDrawRange(0, Math.round(work * HB2_BITS));
        dots.needsUpdate = true;
      });
      [greens, browns, airMesh].forEach((m) => (m.instanceMatrix.needsUpdate = true));
      microbes.material.color.set(good ? 0xffe14a : 0xb36bd6);
      slime.visible = slimeName.visible = !good;
      glass.scale.y = 0.1 + 0.9 * (good ? work : work * 0.5);
      glass.position.y = 0.05 + glass.scale.y / 2;
      smell.userData.set(good ? "Smells like the first rain" : "Smells sour and bad");
      S.say(
        !good
          ? "Too many wet greens, too little air. Microbes that live without air take over and make a sour smell. Add dry browns or stir."
          : share > 0.85
            ? "Lots of air, but too dry: microbes need a little wetness too. Add some greens."
            : `Dry browns make air gaps, stirring adds more. Microbes that use air work ${work > 0.6 ? "fast" : work > 0.3 ? "at medium speed" : "slowly"}. A small pot stays only a little warm.`,
      );
    };
    S.slider("Browns (dry)", [10, 90, share * 100, 5], "%", (v) => ((share = v / 100), draw()));
    S.slider("Stirs a week", [0, 7, stirs, 1], "", (v) => ((stirs = v), draw()));
    camera.position.set(0.4, 2.4, 7.2);
    S.orbit.target.set(0.4, 1.0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 12;
    life4Lift(S);
  },
};

/* ---------- Smog under a lid ---------- */
const HB2_SMOKE = { pool: 450, rate: 22, rise: 0.7, top: 4.6, lid: 1.6, edge: 3.4 }; // units are drawn sizes, made up
SIMS["smog-lid"] = {
  title: "Smog under a lid",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(31),
      N = HB2_SMOKE.pool,
      live = new Uint8Array(N),
      pts = new T.Points(
        new T.BufferGeometry().setAttribute(
          "position",
          new T.Float32BufferAttribute(new Float32Array(N * 3).fill(-50), 3),
        ),
        new T.PointsMaterial({ color: 0x8c8f94, size: 0.2, transparent: true, opacity: 0.55, depthWrite: false }),
      ),
      p = pts.geometry.attributes.position.array, // the numbers the picture is drawn from
      lid = lifeMesh(T, new T.BoxGeometry(7, 0.05, 2.6), lifeMat(T, 0xf0a23a, 0.45), [0, HB2_SMOKE.lid, 0]),
      cold = lifeMesh(T, new T.BoxGeometry(7, HB2_SMOKE.lid, 2.6), lifeMat(T, 0x7fb8e8, 0.13), [
        0,
        HB2_SMOKE.lid / 2,
        0,
      ]),
      lidName = life4Name(S, "Warm air lid", [2.7, HB2_SMOKE.lid + 0.45, 1.3], 0.55),
      coldName = life4Name(S, "Cold air", [2.7, 1.05, 1.3], 0.55),
      air = life4Name(S, "Air: fairly clear", [0, 3.9, 0], 0.6),
      sources = [
        [-1.8, 1.45],
        [0, 1.25],
      ];
    pts.frustumCulled = false;
    scene.add(pts, lid, cold, lifeMesh(T, new T.BoxGeometry(7, 0.2, 2.6), lifeMat(T, 0x3f5a3a), [0, -0.1, 0]));
    // a few buildings, two chimneys and a road
    [
      [-2.6, 0.9, 0.7, 0x9aa5b1],
      [-1.8, 1.2, 0.5, 0xb59a85],
      [-0.9, 0.7, 0.7, 0x8d9aa8],
      [0, 1.0, 0.5, 0xa8927c],
      [0.9, 0.8, 0.7, 0x9aa5b1],
    ].forEach(([x, h, w, c]) => scene.add(lifeMesh(T, new T.BoxGeometry(w, h, 0.8), lifeMat(T, c), [x, h / 2, -0.2])));
    sources.forEach(([x, y]) =>
      scene.add(lifeMesh(T, new T.CylinderGeometry(0.07, 0.09, 0.5, 8), lifeMat(T, 0x5b4a3a), [x, y - 0.1, -0.2])),
    );
    scene.add(lifeMesh(T, new T.BoxGeometry(2.4, 0.02, 0.6), lifeMat(T, 0x2f3238), [2.1, 0.01, 0.4]));
    life4Name(S, "Chimney", [-1.8, 2.05, 0.3], 0.55);
    life4Name(S, "Chimney", [0, 1.85, 0.3], 0.55);
    life4Name(S, "Buildings", [-3.2, 0.5, 0.5], 0.55);
    life4Name(S, "Road with cars", [2.1, 0.3, 1.5], 0.55);
    life4Name(S, "Smoke (grey dots)", [-1.0, 3.1, 0], 0.55);
    let on = true,
      wind = 1,
      acc = 0,
      first = true;
    const spawn = () => {
      const i = live.indexOf(0);
      if (i < 0) return;
      const k = (rnd() * 3) | 0,
        [x, y] = k < 2 ? sources[k] : [1.2 + rnd() * 1.8, 0.15];
      live[i] = 1;
      p.set([x + (rnd() - 0.5) * 0.1, y + 0.2, -0.2 + (rnd() - 0.5) * (k < 2 ? 0.1 : 0.8)], i * 3);
    };
    const step = (dt) => {
      acc += HB2_SMOKE.rate * dt;
      for (; acc >= 1; acc--) spawn();
      let n = 0;
      for (let i = 0; i < N; i++) {
        if (!live[i]) continue;
        let [x, y, z] = [p[i * 3], p[i * 3 + 1], p[i * 3 + 2]];
        x += (wind * 0.15 + (rnd() - 0.5) * 0.5) * dt;
        z += (rnd() - 0.5) * 0.3 * dt;
        y += (HB2_SMOKE.rise + (rnd() - 0.5) * 0.5) * dt;
        // under the lid the smoke cannot go higher: it spreads out in the cold air
        if (on && y > HB2_SMOKE.lid) (y = HB2_SMOKE.lid - rnd() * 0.45), (x += (rnd() - 0.5) * 0.3);
        if (y > HB2_SMOKE.top || Math.abs(x) > HB2_SMOKE.edge) (live[i] = 0), (y = -50);
        else n++;
        p.set([x, y, Math.max(-1.2, Math.min(1.2, z))], i * 3);
      }
      return n;
    };
    let count = 0;
    const run = (sec) => {
      for (let t = 0; t < sec; t += 0.1) count = step(0.1);
      pts.geometry.attributes.position.needsUpdate = true;
      show();
    };
    const show = () => {
      lid.visible = cold.visible = lidName.visible = coldName.visible = on;
      air.userData.set(count > 320 ? "Air: smoggy" : count > 200 ? "Air: hazy" : "Air: fairly clear");
      const windy = wind >= 5;
      S.say(
        on
          ? windy
            ? "Wind pushes the smoke sideways, out of the city. Even under a lid, a good wind clears the air."
            : "On still winter nights warm air can sit like a lid on cold air (an inversion). Smoke cannot rise, so it builds up: north India's winter smog."
          : windy
            ? "Wind and rising air carry the smoke away: spread thin, not destroyed. (Not to scale.)"
            : "Warm smoke rises and spreads out high up, so the air stays fairly clear. It is spread thin, not destroyed.",
      );
    };
    const after = () => (S.calm ? run(20) : show());
    S.toggle("Warm air lid", on, (v) => {
      on = v;
      first ? 0 : after();
    });
    S.slider("Wind", [0, 10, wind, 1], "", (v) => {
      wind = v;
      first ? 0 : after();
    });
    S.buttons([
      [
        S.calm ? "Let time pass" : "Clear the air",
        () => {
          if (S.calm) return run(20);
          live.fill(0);
          p.fill(-50);
        },
      ],
    ]);
    first = false;
    run(40);
    S.frame((dt) => {
      if (S.calm) return;
      count = step(Math.min(dt, 0.1));
      pts.geometry.attributes.position.needsUpdate = true;
      show();
    });
    camera.position.set(0, 3.8, 9.6);
    S.orbit.target.set(0, 2.0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 15;
    life4Lift(S);
  },
};
