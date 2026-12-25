/* 3D scenes about living places and plants: food webs, energy pyramids, rats and snakes, seeds on the wind, water in a
   stem, plants that sense, a touch-me-not and a plant's life cycle (batch 3, ecology; batch 8, plants and seeds).
   Engine and the way a scene is written: 12-sim-engine.js. Shared here: ecoCreature (a small animal, plant or fungus made
   of simple shapes), ecoArrow (a thick arrow). */

// a small living thing made of simple shapes, standing on y = 0, facing +x and about one unit big
// kinds: grass, grasshopper, rat, frog, crow, bird, snake, kite, vulture, fungi, caterpillar, tree
function ecoCreature(T, kind) {
  const g = new T.Group(),
    ball = () => new T.SphereGeometry(1, 14, 10),
    add = (geo, color, at, sc, rot) => {
      const m = lifeMesh(T, geo, lifeMat(T, color, 1, { side: T.DoubleSide }), at, sc);
      if (rot) m.rotation.set(...rot);
      g.add(m);
      return m;
    },
    eyes = (x, y, z, r) => [z, -z].forEach((s) => add(ball(), 0x111111, [x, y, s], [r, r, r]));
  if (kind === "grass") {
    for (let i = 0; i < 10; i++) {
      const a = i * 2.4,
        r = 0.04 + 0.13 * (((i * 7) % 5) / 5),
        h = 0.5 + 0.07 * ((i * 5) % 6);
      add(
        new T.ConeGeometry(0.05, h, 6),
        i % 2 ? 0x5cae45 : 0x3f8f3a,
        [Math.cos(a) * r, h / 2, Math.sin(a) * r],
        [1, 1, 1],
        [Math.sin(a) * 0.25, 0, -Math.cos(a) * 0.25],
      );
    }
  } else if (kind === "grasshopper") {
    add(ball(), 0x7cc043, [0, 0.2, 0], [0.34, 0.09, 0.09]);
    add(ball(), 0x7cc043, [0.34, 0.24, 0], [0.1, 0.1, 0.09]);
    eyes(0.4, 0.28, 0.06, 0.025);
    add(new T.BoxGeometry(0.4, 0.04, 0.03), 0x5a9a2e, [-0.15, 0.28, 0.1], [1, 1, 1], [0, 0, -0.9]);
    add(new T.BoxGeometry(0.4, 0.04, 0.03), 0x5a9a2e, [-0.15, 0.28, -0.1], [1, 1, 1], [0, 0, -0.9]);
    add(new T.BoxGeometry(0.34, 0.012, 0.012), 0x2f5a1a, [0.5, 0.36, 0.03], [1, 1, 1], [0, 0, 0.5]);
  } else if (kind === "rat") {
    add(ball(), 0x8b6a4a, [0, 0.2, 0], [0.34, 0.2, 0.2]);
    add(ball(), 0x8b6a4a, [0.36, 0.2, 0], [0.16, 0.12, 0.12]);
    add(ball(), 0xd8a08a, [0.5, 0.2, 0], [0.04, 0.04, 0.04]);
    add(ball(), 0xd8a08a, [0.3, 0.33, 0.1], [0.07, 0.07, 0.03]);
    add(ball(), 0xd8a08a, [0.3, 0.33, -0.1], [0.07, 0.07, 0.03]);
    eyes(0.45, 0.25, 0.07, 0.025);
    g.add(
      simTube(
        T,
        [
          [-0.3, 0.18, 0],
          [-0.6, 0.12, 0.1],
          [-0.85, 0.05, -0.05],
        ],
        0.02,
        lifeMat(T, 0xd8a08a),
        8,
      ),
    );
  } else if (kind === "frog") {
    add(ball(), 0x4fae55, [0, 0.18, 0], [0.3, 0.17, 0.24]);
    add(ball(), 0x4fae55, [0.22, 0.3, 0.09], [0.07, 0.07, 0.07]);
    add(ball(), 0x4fae55, [0.22, 0.3, -0.09], [0.07, 0.07, 0.07]);
    eyes(0.27, 0.34, 0.09, 0.03);
    add(ball(), 0x3e8f44, [-0.2, 0.1, 0.26], [0.22, 0.08, 0.08]);
    add(ball(), 0x3e8f44, [-0.2, 0.1, -0.26], [0.22, 0.08, 0.08]);
    add(ball(), 0xdff0c0, [0.08, 0.1, 0], [0.2, 0.08, 0.2]);
  } else if (kind === "crow" || kind === "bird") {
    const c = kind === "crow" ? 0x2a2d35 : 0x8a6f4e,
      s = kind === "crow" ? 1 : 0.75;
    add(ball(), c, [0, 0.5 * s, 0], [0.34 * s, 0.2 * s, 0.18 * s], [0, 0, 0.3]);
    add(ball(), c, [0.34 * s, 0.68 * s, 0], [0.13 * s, 0.13 * s, 0.13 * s]);
    add(new T.ConeGeometry(0.05 * s, 0.2 * s, 8), 0x555a66, [0.54 * s, 0.67 * s, 0], [1, 1, 1], [0, 0, -Math.PI / 2]);
    eyes(0.42 * s, 0.72 * s, 0.07 * s, 0.025);
    add(new T.BoxGeometry(0.4 * s, 0.03, 0.14 * s), c, [-0.42 * s, 0.4 * s, 0], [1, 1, 1], [0, 0, 0.3]);
    [0.07, -0.07].forEach((z) => add(new T.CylinderGeometry(0.012, 0.012, 0.3 * s, 6), 0x444444, [0, 0.15 * s, z * s]));
  } else if (kind === "snake") {
    const pts = [];
    for (let i = 0; i <= 14; i++) pts.push([0.55 - i * 0.085, 0.06, Math.sin(i * 0.9) * 0.16]);
    g.add(simTube(T, pts, 0.055, lifeMat(T, 0xa7b04a), 28));
    add(ball(), 0xa7b04a, [0.6, 0.07, 0], [0.1, 0.06, 0.07]);
    eyes(0.66, 0.1, 0.045, 0.02);
  } else if (kind === "kite") {
    add(ball(), 0xa0522d, [0, 0.55, 0], [0.34, 0.14, 0.14]);
    add(ball(), 0xf4efe6, [0.34, 0.6, 0], [0.12, 0.11, 0.11]);
    add(new T.ConeGeometry(0.04, 0.12, 8), 0xe0b030, [0.48, 0.58, 0], [1, 1, 1], [0, 0, -Math.PI / 2]);
    add(ball(), 0x8c4524, [0, 0.58, 0.42], [0.2, 0.025, 0.46], [0.2, 0, 0]);
    add(ball(), 0x8c4524, [0, 0.58, -0.42], [0.2, 0.025, 0.46], [-0.2, 0, 0]);
    add(new T.BoxGeometry(0.35, 0.02, 0.2), 0x8c4524, [-0.45, 0.52, 0]);
  } else if (kind === "vulture") {
    add(ball(), 0x4a3b2c, [0, 0.42, 0], [0.32, 0.26, 0.22], [0, 0, 0.5]);
    add(new T.CylinderGeometry(0.05, 0.07, 0.35, 8), 0xe8d8c8, [0.28, 0.72, 0], [1, 1, 1], [0, 0, -0.5]);
    add(ball(), 0xd9a0a0, [0.4, 0.88, 0], [0.1, 0.1, 0.09]);
    add(new T.ConeGeometry(0.04, 0.14, 8), 0x888070, [0.52, 0.86, 0], [1, 1, 1], [0, 0, -Math.PI / 2 - 0.4]);
    eyes(0.45, 0.9, 0.07, 0.02);
    add(ball(), 0x362a1e, [-0.05, 0.42, 0.2], [0.36, 0.2, 0.05], [0, 0, 0.5]);
    add(ball(), 0x362a1e, [-0.05, 0.42, -0.2], [0.36, 0.2, 0.05], [0, 0, 0.5]);
  } else if (kind === "fungi") {
    [
      [0, 0, 0.5],
      [0.32, 0.18, 0.33],
      [-0.28, -0.2, 0.28],
    ].forEach(([x, z, h]) => {
      add(new T.CylinderGeometry(0.05 * (h / 0.4), 0.07 * (h / 0.4), h, 8), 0xf1e7d0, [x, h / 2, z]);
      add(new T.SphereGeometry(0.2 * (h / 0.4), 14, 8, 0, Math.PI * 2, 0, Math.PI / 2), 0xc0583a, [x, h, z]);
    });
  } else if (kind === "caterpillar") {
    for (let i = 0; i < 6; i++)
      add(ball(), i === 5 ? 0x4c8a2a : 0x8cc84a, [0.4 - i * 0.16, 0.1 + 0.02 * (i % 2), 0], [0.1, 0.1, 0.1]);
  } else if (kind === "tree") {
    add(new T.CylinderGeometry(0.1, 0.16, 0.8, 8), 0x6b4a2b, [0, 0.4, 0]);
    [
      [0, 1.1, 0, 0.5],
      [0.3, 0.9, 0.1, 0.35],
      [-0.28, 0.95, -0.1, 0.35],
    ].forEach(([x, y, z, r]) => add(ball(), 0x3f8f3a, [x, y, z], [r, r, r]));
  }
  return g;
}

// a thick arrow from point a to point b, so it shows from far; arrow.userData.aim(a, b, trimStart, trimEnd) points it
function ecoArrow(T, color, r = 0.05) {
  const g = new T.Group(),
    mat = lifeMat(T, color, 1, { emissive: color, emissiveIntensity: 0.35 }),
    shaft = new T.Mesh(new T.CylinderGeometry(r, r, 1, 8), mat),
    head = new T.Mesh(new T.ConeGeometry(r * 3, r * 7, 12), mat),
    up = new T.Vector3(0, 1, 0);
  g.add(shaft, head);
  g.userData.aim = (a, b, trimA, trimB) => {
    const d = b.clone().sub(a).normalize(),
      s = a.clone().addScaledVector(d, trimA),
      e = b.clone().addScaledVector(d, -trimB),
      hl = r * 7,
      len = Math.max(s.distanceTo(e) - hl, 0.01);
    shaft.quaternion.setFromUnitVectors(up, d);
    head.quaternion.copy(shaft.quaternion);
    shaft.scale.y = len;
    shaft.position.copy(s).addScaledVector(d, len / 2);
    head.position.copy(s).addScaledVector(d, len + hl / 2);
  };
  return g;
}

// the Indian grassland web: who eats whom (food: the ones they get energy from; dead: the ones they eat after they have died)
const ECO_WEB = {
  grass: { name: "Grass", many: "Grass", kind: "grass", at: [-4.5, 0.2], food: [] },
  grasshopper: { name: "Grasshopper", many: "Grasshoppers", kind: "grasshopper", at: [-2.4, -2.3], food: ["grass"] },
  rat: { name: "Field rat", many: "Field rats", kind: "rat", at: [-2.9, 2.7], food: ["grass"] },
  crow: { name: "Crow", many: "Crows", kind: "crow", at: [0.6, 0.1], food: ["grass", "grasshopper"] },
  frog: { name: "Frog", many: "Frogs", kind: "frog", at: [1.5, -2.6], food: ["grasshopper"] },
  snake: { name: "Rat snake", many: "Rat snakes", kind: "snake", at: [2.8, 1.3], food: ["frog", "rat"] },
  kite: { name: "Kite", many: "Kites", kind: "kite", at: [4.6, -1], food: ["rat", "snake", "frog"] },
  vulture: {
    name: "Vulture",
    many: "Vultures",
    kind: "vulture",
    at: [4.6, 3.1],
    food: [],
    dead: ["rat", "frog", "snake", "kite", "crow"],
  },
  fungi: {
    name: "Fungi, worms",
    many: "Fungi and worms",
    kind: "fungi",
    at: [0.5, 3.7],
    food: [],
    dead: ["grass", "grasshopper", "rat", "frog", "crow", "snake", "kite", "vulture"],
  },
};
// how many of each might there be, if some are taken away? 1 is "as now". A rough guess for a children's picture, not a forecast.
function ecoWebSolve(removed, time = 1) {
  const names = Object.keys(ECO_WEB),
    avg = (l) => l.reduce((a, b) => a + b, 0) / l.length;
  let m = Object.fromEntries(names.map((n) => [n, removed.has(n) ? 0 : 1]));
  for (let k = 0; k < 10; k++) {
    const next = {};
    for (const n of names) {
      if (removed.has(n)) {
        next[n] = 0;
        continue;
      }
      const sp = ECO_WEB[n],
        foods = n === "vulture" ? sp.dead : sp.food,
        eaters = names.filter((e) => ECO_WEB[e].food.includes(n)),
        got = foods.map((f) => m[f]),
        food =
          n === "grass"
            ? removed.has("fungi")
              ? 0.6
              : 1
            : n === "fungi"
              ? 1
              : avg(got) * 0.5 + Math.max(...got) * 0.5,
        hunt = eaters.length ? avg(eaters.map((e) => m[e])) : 1;
      let v = food * (hunt < 1 ? 1 + (1 - hunt) * 0.7 : 1 / Math.pow(hunt, 0.7));
      if (food < 0.08) v = 0;
      next[n] = Math.min(1.6, 0.5 * m[n] + 0.5 * v);
    }
    m = next;
  }
  // effects take time to grow: at first little has changed
  return Object.fromEntries(names.map((n) => [n, removed.has(n) ? 0 : 1 + (m[n] - 1) * time]));
}

SIMS["food-web"] = {
  title: "Build and break a food web",
  run(S) {
    const { T, scene, camera } = S,
      names = Object.keys(ECO_WEB),
      removed = new Set(),
      at = (n) => new T.Vector3(ECO_WEB[n].at[0], 0.45, ECO_WEB[n].at[1]),
      nodes = {},
      edges = [],
      field = new T.Mesh(new T.CylinderGeometry(7, 7, 0.1, 48), lifeMat(T, 0x2f5a35));
    S.ambient.intensity = 1.3;
    field.position.y = -0.06;
    field.scale.z = 0.7;
    scene.add(field);
    S.orbit.target.set(0, 0, 0.6);
    camera.position.set(0, 13.3, 10.3);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 22;
    life4Name(S, "yellow arrow: eaten by", [-3.6, 0.1, -5.3], 0.5);
    life4Name(S, "white dots: energy", [3.8, 0.1, -5.3], 0.5);
    const leftName = life4Name(S, "purple arrow: leftovers", [0.1, 0.1, -5.3], 0.5);
    for (const n of names) {
      const sp = ECO_WEB[n],
        g = new T.Group(),
        body = ecoCreature(T, sp.kind),
        ring = new T.Mesh(
          new T.RingGeometry(0.9, 1.05, 32),
          new T.MeshBasicMaterial({ color: 0xffffff, side: T.DoubleSide, transparent: true, opacity: 0.9 }),
        );
      body.scale.setScalar(1.5);
      ring.rotation.x = -Math.PI / 2;
      ring.position.y = 0.03;
      g.add(body, ring);
      g.position.set(sp.at[0], 0, sp.at[1]);
      scene.add(g);
      nodes[n] = { g, body, ring, label: life4Name(S, sp.name, [sp.at[0], 1.2, sp.at[1]], 0.62) };
    }
    // one arrow for each "eats" link, and (switched on separately) one from each who dies to who uses the leftovers
    for (const n of names) {
      for (const f of ECO_WEB[n].food) edges.push({ a: f, b: n, dead: false, color: 0xffd23f });
      for (const f of ECO_WEB[n].dead || []) edges.push({ a: f, b: n, dead: true, color: 0xc58bff });
    }
    for (const e of edges) {
      e.arrow = ecoArrow(T, e.color, e.dead ? 0.03 : 0.055);
      e.arrow.userData.aim(at(e.a), at(e.b), 0.85, 0.95);
      scene.add(e.arrow);
    }
    const dotGeo = new T.BufferGeometry(),
      dotPos = new Float32Array(edges.length * 3),
      dots = new T.Points(dotGeo, new T.PointsMaterial({ color: 0xffffff, size: 0.28, depthTest: false }));
    dotGeo.setAttribute("position", new T.BufferAttribute(dotPos, 3));
    dots.frustumCulled = false;
    dots.renderOrder = 4;
    scene.add(dots);
    life4Lift(S);
    let leftovers = false,
      time = 1,
      m = {};
    const word = (n) => ECO_WEB[n].many,
      list = (l) => (l.length > 1 ? `${l.slice(0, -1).map(word).join(", ")} and ${word(l[l.length - 1])}` : word(l[0])),
      refresh = () => {
        m = ecoWebSolve(removed, time);
        const gone = [],
          starved = [],
          less = [],
          more = [];
        for (const n of names) {
          const v = m[n],
            nd = nodes[n],
            state = removed.has(n) ? "gone" : v < 0.05 ? "starved" : v < 0.8 ? "less" : v > 1.15 ? "more" : "same";
          nd.body.visible = state !== "gone" && state !== "starved";
          nd.body.scale.setScalar(1.5 * (state === "less" ? 0.7 : state === "more" ? 1.3 : 1));
          nd.ring.material.color.setHex(
            { gone: 0xe5484d, starved: 0xe5484d, less: 0xf5a524, more: 0x46c46b, same: 0xffffff }[state],
          );
          nd.ring.visible = state !== "same";
          nd.label.userData.set(
            ECO_WEB[n].name +
              { gone: ": taken away", starved: ": no food left", less: ": less food", more: ": more", same: "" }[state],
          );
          if (state === "gone") gone.push(n);
          else if (state === "starved") starved.push(n);
          else if (state === "less") less.push(n);
          else if (state === "more") more.push(n);
        }
        for (const e of edges)
          e.arrow.visible =
            (!e.dead || leftovers) && m[e.a] > 0.05 && m[e.b] > 0.05 && !removed.has(e.a) && !removed.has(e.b);
        leftName.visible = leftovers;
        if (!removed.size)
          return S.say(
            "Each arrow points to the eater: energy goes that way. Take someone away and see who is affected.",
          );
        const parts = [`Without ${list(gone)}:`];
        if (starved.length) parts.push(`${list(starved)} find no food left.`);
        if (less.length) parts.push(`${list(less)} get less food, so fewer.`);
        if (more.length) parts.push(`${list(more)} may become more: fewer eat them.`);
        if (!starved.length && !less.length && !more.length) parts.push("not much changes.");
        parts.push("Simplified: real webs change less.");
        S.say(parts.join(" "));
      },
      rows = [
        ["grass", "grasshopper", "rat"],
        ["crow", "frog", "snake"],
        ["kite", "vulture", "fungi"],
      ],
      short = { grasshopper: "Hopper", rat: "Field rat", snake: "Snake", fungi: "Fungi" },
      buttonName = (n) => short[n] || ECO_WEB[n].name;
    const btn = {};
    for (const row of rows)
      lifeButtons(
        S,
        row.map((n) => [
          buttonName(n),
          (b) => {
            removed.has(n) ? removed.delete(n) : removed.add(n);
            b.textContent = (removed.has(n) ? "✕ " : "") + buttonName(n);
            refresh();
          },
        ]),
      ).forEach((b, i) => (btn[row[i]] = b));
    S.buttons([
      [
        "Put everyone back",
        () => {
          removed.clear();
          names.forEach((n) => (btn[n].textContent = buttonName(n)));
          refresh();
        },
      ],
    ]);
    S.slider("Time passes", [0, 1, 1, 0.05], "", (v) => ((time = v), refresh()));
    S.toggle("Show leftovers (purple)", false, (on) => {
      leftovers = on;
      refresh();
      if (on)
        S.say(
          "Purple arrows: fungi, worms and vultures use leftovers from the dead, and give goodness back to the soil.",
        );
    });
    S.frame((dt, t) => {
      let i = 0;
      for (const e of edges) {
        const k = S.calm ? 0.5 : (t * 0.3 + i * 0.137) % 1;
        if (e.arrow.visible) {
          const a = at(e.a),
            b = at(e.b),
            p = a.clone().lerp(b, 0.15 + 0.7 * k);
          dotPos.set([p.x, p.y, p.z], i * 3);
        } else dotPos.set([0, -50, 0], i * 3);
        i++;
      }
      dotGeo.attributes.position.needsUpdate = true;
    });
    refresh();
  },
};

// the energy pyramid: four levels, three ways to count them (numbers, mass, energy). Numbers and mass are examples for a
// drawing, not measurements. Levels: name, picture, how many, how heavy.
const ECO_PYRAMIDS = {
  grass: {
    title: "Grassland",
    levels: [
      { name: "Grass", kind: "grass", num: 100000, mass: 2000 },
      { name: "Grasshoppers", kind: "grasshopper", num: 5000, mass: 20 },
      { name: "Frogs", kind: "frog", num: 100, mass: 2 },
      { name: "Snakes", kind: "snake", num: 2, mass: 1 },
    ],
  },
  tree: {
    title: "A big mango tree",
    levels: [
      { name: "One big tree", kind: "tree", num: 1, mass: 20000 },
      { name: "Insects", kind: "caterpillar", num: 20000, mass: 20 },
      { name: "Small birds", kind: "bird", num: 50, mass: 2 },
      { name: "Hawk", kind: "kite", num: 1, mass: 0.2 },
    ],
  },
};
const ecoNum = (v) => (v >= 1000 ? Math.round(v).toLocaleString("en-IN") : `${+v.toPrecision(2)}`);

SIMS["energy-pyramid"] = {
  title: "One hundred grains: the energy pyramid",
  run(S) {
    const { T, scene, camera } = S,
      PX = -1.4, // where the pyramid stands
      GX = 2.9, // where the grains are shown
      slabs = [],
      icons = {},
      grain = new T.SphereGeometry(0.06, 8, 6),
      grainMat = lifeMat(T, 0xf2c14e, 1, { emissive: 0xf2c14e, emissiveIntensity: 0.4 }),
      dummy = new T.Object3D(),
      heatN = 40,
      heatPos = new Float32Array(4 * heatN * 3),
      heatGeo = new T.BufferGeometry(),
      heat = new T.Points(heatGeo, new T.PointsMaterial({ color: 0xff7a2f, size: 0.2, depthTest: false })),
      tints = [0x4c9a3a, 0x7cc043, 0x4fae55, 0xa7b04a];
    let chain = "grass",
      measure = "energy",
      share = 0.1;
    S.ambient.intensity = 1.3;
    S.orbit.target.set(-0.35, 2.1, 0);
    camera.position.set(-0.35, 4, 10.6);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    heatGeo.setAttribute("position", new T.BufferAttribute(heatPos, 3));
    heat.frustumCulled = false;
    heat.renderOrder = 5;
    scene.add(heat);
    const ground = new T.Mesh(new T.BoxGeometry(11, 0.1, 5), lifeMat(T, 0x2f4a3a));
    ground.position.set(-0.35, -0.5, 0);
    scene.add(ground);
    for (let i = 0; i < 4; i++) {
      const slab = new T.Mesh(new T.BoxGeometry(1, 0.9, 0.6), lifeMat(T, tints[i], 0.9)),
        grid = new T.InstancedMesh(grain, grainMat, 100);
      slab.position.set(PX, i * 0.95, 0);
      grid.frustumCulled = false;
      scene.add(slab, grid);
      slabs.push({ slab, grid, label: life4Name(S, "", [PX, i * 0.95, 0.9], 0.85) });
    }
    for (const [key, c] of Object.entries(ECO_PYRAMIDS)) {
      icons[key] = c.levels.map((l, i) => {
        const o = ecoCreature(T, l.kind);
        o.scale.setScalar(1.2);
        o.rotation.y = -0.5;
        o.position.set(-4.5, i * 0.95 - 0.45, 0.4);
        o.visible = key === chain;
        scene.add(o);
        return o;
      });
    }
    const values = () => {
        const lv = ECO_PYRAMIDS[chain].levels;
        return lv.map((l, i) =>
          measure === "numbers" ? l.num : measure === "mass" ? l.mass : 100 * Math.pow(share, i),
        );
      },
      refresh = () => {
        const lv = ECO_PYRAMIDS[chain].levels,
          v = values(),
          top = Math.max(...v);
        lv.forEach((l, i) => {
          const w = 0.5 + 3.4 * Math.pow(v[i] / top, 0.25),
            s = slabs[i],
            e = 100 * Math.pow(share, i),
            n = Math.ceil(e - 1e-9);
          s.slab.scale.set(w, 1, w * 0.6);
          s.label.userData.set(
            `${l.name} ${measure === "numbers" ? ecoNum(l.num) : measure === "mass" ? `${ecoNum(l.mass)} kg` : ecoNum(e)}`,
          );
          icons.grass[i].visible = chain === "grass";
          icons.tree[i].visible = chain === "tree";
          s.grid.visible = measure === "energy";
          s.grid.count = n;
          for (let k = 0; k < n; k++) {
            const f = k === n - 1 ? e - (n - 1) : 1;
            dummy.position.set(GX + ((k % 20) - 9.5) * 0.14, i * 0.95 - 0.3 + Math.floor(k / 20) * 0.14, 0);
            dummy.scale.setScalar(Math.max(f, 0.25));
            dummy.updateMatrix();
            s.grid.setMatrixAt(k, dummy.matrix);
          }
          s.grid.instanceMatrix.needsUpdate = true;
        });
        heat.visible = heatName.visible = measure === "energy";
        const e = [0, 1, 2, 3].map((i) => ecoNum(100 * Math.pow(share, i)));
        if (measure === "energy")
          S.say(
            `The bottom level holds 100 grains of energy; the next gets only ${e[1]}, then ${e[2]}, then ${e[3]}. The rest is lost as heat, waste or uneaten bodies. Widths squashed.`,
          );
        else if (measure === "mass")
          S.say(
            "Mass is how heavy (example numbers): it points up here, but in the open sea it can be upside-down, as tiny algae regrow fast. Energy never is.",
          );
        else
          S.say(
            chain === "tree"
              ? "Numbers: one tree feeds thousands of insects, so this one is fat in the middle. Example numbers, not measured."
              : "Numbers: many grass plants, few snakes. Example numbers, not measured. Widths squashed.",
          );
      },
      mark = (list, on) =>
        list.forEach((b, i) => (b.textContent = (i === on ? "✓ " : "") + b.textContent.replace("✓ ", ""))),
      chainBtns = lifeButtons(S, [
        ["Grassland", () => ((chain = "grass"), mark(chainBtns, 0), refresh())],
        ["Mango tree", () => ((chain = "tree"), mark(chainBtns, 1), refresh())],
      ]),
      measureBtns = lifeButtons(S, [
        ["Numbers", () => ((measure = "numbers"), mark(measureBtns, 0), refresh())],
        ["Mass", () => ((measure = "mass"), mark(measureBtns, 1), refresh())],
        ["Energy", () => ((measure = "energy"), mark(measureBtns, 2), refresh())],
      ]);
    mark(chainBtns, 0);
    mark(measureBtns, 2);
    life4Name(S, "grains of energy", [GX, 3.7, 0], 0.7);
    life4Name(S, "who is who", [-4.4, 3.4, 0.4], 0.55);
    const heatName = life4Name(S, "heat lost (orange)", [PX + 0.3, 4.15, 0.5], 0.55);
    life4Lift(S);
    S.slider("Passed on", [5, 30, 10, 1], "%", (v) => ((share = v / 100), refresh()));
    S.frame((dt, t) => {
      const e = [0, 1, 2, 3].map((i) => 100 * Math.pow(share, i));
      for (let i = 0; i < 4; i++) {
        // the heat rising from a level: more dots for more energy, up to a few
        const lost = Math.min(heatN, Math.round(heatN * Math.min(1, Math.sqrt(e[i] / 100) * 1.2)));
        for (let k = 0; k < heatN; k++) {
          const u = (k / heatN + (S.calm ? 0 : t * 0.25)) % 1,
            at = (i * heatN + k) * 3,
            w = slabs[i].slab.scale.x / 2;
          if (k < lost)
            heatPos.set([PX + (((k * 0.37) % 1) - 0.5) * (w * 2 + 0.6), i * 0.95 + 0.45 + u * 0.6, 0.5], at);
          else heatPos.set([0, -50, 0], at);
        }
      }
      heatGeo.attributes.position.needsUpdate = true;
    });
    refresh();
  },
};

// rats and snakes: more rats feed more snakes, a little later; then fewer rats, then fewer snakes. A simple rule with a delay built in.
const ECO_RS = { rats0: 300, snakes0: 8, ratsMax: 2000, snakesMax: 100, K: 2000, eff: 0.0267, die: 0.12, months: 60 };

SIMS["rats-and-snakes"] = {
  title: "Rats and snakes",
  run(S) {
    const { T, scene, camera } = S,
      R = ECO_RS,
      board = simSheet(T, 9, 4.5, 1024),
      field = new T.Mesh(new T.PlaneGeometry(9, 4), new T.MeshStandardMaterial({ color: 0xb59a4a, roughness: 1 })),
      rats = new T.InstancedMesh(new T.SphereGeometry(1, 8, 6), lifeMat(T, 0x7a5a3a), 200),
      snakes = new T.InstancedMesh(new T.BoxGeometry(0.7, 0.07, 0.07), lifeMat(T, 0x6f8f2a), 100),
      dummy = new T.Object3D(),
      walk = (n) =>
        Array.from({ length: n }, (_, i) => ({
          x: (Math.sin(i * 12.9) * 0.5 + 0.5) * 8.4 - 4.2,
          z: (Math.sin(i * 7.7 + 1) * 0.5 + 0.5) * 3.6 - 1.8,
          a: i * 2.3,
        })),
      ratWalk = walk(200),
      snakeWalk = walk(100),
      hist = [];
    let st,
      pars = { breed: 0.8, hunt: 0.018 },
      peaks;
    const reset = () => {
        st = { t: 0, r: R.rats0, s: R.snakes0, next: 0 };
        hist.length = 0;
        peaks = { r: { v: 0, t: 0, done: false }, s: { v: 0, t: 0, done: false } };
        hist.push([0, st.r, st.s]);
      },
      step = (dt) => {
        const { breed, hunt } = pars,
          dr = breed * st.r * (1 - st.r / R.K) - hunt * st.r * st.s,
          ds = R.eff * hunt * st.r * st.s - R.die * st.s;
        st.r = Math.max(st.r + dr * dt, 0.5);
        st.s = Math.max(st.s + ds * dt, 0.05);
        st.t += dt;
        if (st.t >= st.next) {
          hist.push([st.t, st.r, st.s]);
          st.next += 0.25;
          for (const [k, v] of [
            ["r", st.r],
            ["s", st.s],
          ]) {
            const p = peaks[k];
            if (p.done) continue;
            if (v > p.v) Object.assign(p, { v, t: st.t });
            else if (v < p.v * 0.85 && p.v > (k === "r" ? 400 : 12)) p.done = true;
          }
        }
      },
      kick = { rats: 0, snakes: 0 };
    // calm: no waiting for the waves: the whole run is drawn at once, with a kick at month 30 if the child pressed a button
    const buildAll = () => {
        reset();
        let done = false;
        while (st.t < R.months) {
          if (!done && st.t >= 30) {
            st.r += kick.rats;
            st.s *= kick.snakes ? 0.5 : 1;
            done = true;
          }
          step(0.02);
        }
      },
      draw = () => {
        const g = board.g,
          W = board.W,
          H = board.H,
          x0 = 40,
          x1 = W - 30,
          y0 = 90,
          y1 = H - 110,
          t1 = Math.max(R.months, st.t),
          t0 = t1 - R.months,
          X = (t) => x0 + ((t - t0) / R.months) * (x1 - x0),
          line = (i, max, color) => {
            g.strokeStyle = color;
            g.lineWidth = 8;
            g.beginPath();
            hist.forEach((h, k) => {
              const x = X(h[0]),
                y = y1 - Math.min(h[i] / max, 1) * (y1 - y0);
              k ? g.lineTo(x, y) : g.moveTo(x, y);
            });
            g.stroke();
          };
        g.fillStyle = "#101a33";
        g.fillRect(0, 0, W, H);
        g.strokeStyle = "#5c6b94";
        g.lineWidth = 3;
        g.strokeRect(x0, y0, x1 - x0, y1 - y0);
        g.font = "700 46px sans-serif";
        g.fillStyle = "#cfd8f5";
        g.textAlign = "center";
        g.fillText("Months", (x0 + x1) / 2, H - 14);
        for (let m = Math.ceil(t0 / 10) * 10; m <= t1; m += 10) g.fillText(String(m), X(m), y1 + 46);
        line(1, R.ratsMax, "#e8b06a");
        line(2, R.snakesMax, "#7fd35b");
        g.textAlign = "left";
        g.fillStyle = "#e8b06a";
        g.fillText("Rats (to 2000)", x0 + 6, y0 - 22);
        g.fillStyle = "#7fd35b";
        g.fillText("Snakes (to 100)", x0 + 480, y0 - 22);
        board.done();
      },
      say = () => {
        const pr = peaks.r,
          ps = peaks.s;
        S.say(
          (pr.done && ps.done && ps.t > pr.t
            ? `Rats peaked near month ${Math.round(pr.t)}, snakes near month ${Math.round(ps.t)}: ${Math.round(ps.t - pr.t)} months later. `
            : "Rats rise first; more food, so snakes rise a little later. ") +
            "Real fields are messier: weather and other hunters matter too.",
        );
      },
      place = () => {
        const nr = Math.min(200, Math.round(st.r / 10)),
          ns = Math.min(100, Math.round(st.s));
        rats.count = nr;
        snakes.count = ns;
        for (const [mesh, list, n, sc] of [
          [rats, ratWalk, nr, [0.2, 0.12, 0.12]],
          [snakes, snakeWalk, ns, [1, 1, 1]],
        ])
          for (let i = 0; i < n; i++) {
            const w = list[i];
            dummy.position.set(w.x, mesh === rats ? 0.1 : 0.05, w.z);
            dummy.rotation.set(0, -w.a, 0);
            dummy.scale.set(...sc);
            dummy.updateMatrix();
            mesh.setMatrixAt(i, dummy.matrix);
          }
        rats.instanceMatrix.needsUpdate = snakes.instanceMatrix.needsUpdate = true;
      },
      wander = (list, n, dt, speed) => {
        for (let i = 0; i < n; i++) {
          const w = list[i];
          w.a += Math.sin(i * 3.1 + w.x * 2) * dt * 2;
          w.x += Math.cos(w.a) * speed * dt;
          w.z += Math.sin(w.a) * speed * dt;
          if (Math.abs(w.x) > 4.2) (w.a = Math.PI - w.a), (w.x = Math.sign(w.x) * 4.2);
          if (Math.abs(w.z) > 1.8) (w.a = -w.a), (w.z = Math.sign(w.z) * 1.8);
        }
      };
    rats.frustumCulled = snakes.frustumCulled = false;
    field.rotation.x = -Math.PI / 2;
    field.position.set(0, 0, 1.6);
    board.mesh.position.set(0, 3.2, -2.1);
    scene.add(field, board.mesh, rats, snakes);
    S.ambient.intensity = 1.5;
    S.orbit.target.set(0, 2.6, 0.7);
    camera.position.set(0, 5.6, 12.6);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    S.orbit.minAzimuthAngle = -0.9;
    S.orbit.maxAzimuthAngle = 0.9;
    S.orbit.maxPolarAngle = 1.45;
    life4Name(S, "field of grain", [4, 0.3, 3.5], 0.4);
    life4Name(S, "brown = 10 rats", [-3.6, 0.3, 3.5], 0.4);
    life4Name(S, "green = snake", [0.2, 0.3, 3.5], 0.4);
    life4Lift(S);
    reset();
    const redo = () => {
      if (S.calm) buildAll();
      draw();
      place();
      say();
    };
    S.slider(
      "Rats breed (1 slow, 10 fast)",
      [1, 10, 8, 1],
      "",
      (v) => ((pars.breed = 0.2 + v * 0.075), S.calm && redo()),
    );
    S.slider(
      "Snakes hunt (1 poor, 10 skilled)",
      [1, 10, 5, 1],
      "",
      (v) => ((pars.hunt = 0.004 + v * 0.0028), S.calm && redo()),
    );
    S.buttons([
      [
        "More rats come",
        () => {
          kick.rats = 300;
          if (S.calm) return redo();
          st.r += 300;
          peaks.r = { v: 0, t: st.t, done: false };
        },
      ],
      [
        "Half the snakes go",
        () => {
          kick.snakes = 1;
          if (S.calm) return redo();
          st.s *= 0.5;
          peaks.s = { v: 0, t: st.t, done: false };
        },
      ],
    ]);
    S.frame((dt) => {
      if (S.calm) return;
      const k = Math.min(dt, 0.05) * 1.5;
      for (let i = 0; i < Math.ceil(k / 0.02); i++) step(k / Math.ceil(k / 0.02));
      if (hist.length > 400) hist.splice(0, hist.length - 400);
      wander(ratWalk, 200, dt, 0.5);
      wander(snakeWalk, 100, dt, 0.25);
      draw();
      place();
      if (Math.round(st.t * 4) % 8 === 0) say();
    });
    redo();
  },
};

// seeds that fly: how fast each falls (m/s) decides how long the wind has to carry it
const ECO_SEEDS = [
  { name: "Mango stone", kind: "ball", fall: 9, spin: 0, color: "#c9885a" },
  { name: "Drumstick", kind: "drum", fall: 2, spin: 5, color: "#e8d9a0" },
  { name: "Sal", kind: "sal", fall: 1.2, spin: 12, color: "#e0a458" },
  { name: "Madar", kind: "madar", fall: 0.6, spin: 0, color: "#ffffff" },
];
// one seed, drawn about twice its real size so it can be seen; it spins around the y axis
function ecoSeed(T, kind) {
  const g = new T.Group(),
    add = (geo, color, at, rot, op = 1) => {
      const m = lifeMesh(T, geo, lifeMat(T, color, op, { side: T.DoubleSide }), at);
      if (rot) m.rotation.set(...rot);
      g.add(m);
    };
  if (kind === "ball") add(new T.SphereGeometry(0.55, 14, 10), 0x6b4423, [0, 0, 0]);
  else if (kind === "drum") {
    add(new T.SphereGeometry(0.3, 12, 8), 0x8a6b3a, [0, 0, 0]);
    for (let i = 0; i < 3; i++) {
      const a = (i * 2 * Math.PI) / 3;
      add(new T.BoxGeometry(0.75, 0.5, 0.03), 0xe8d9a0, [Math.cos(a) * 0.4, 0, Math.sin(a) * 0.4], [0, -a, 0]);
    }
  } else if (kind === "sal") {
    add(new T.SphereGeometry(0.25, 12, 8), 0x8a6b3a, [0, -0.1, 0]);
    for (let i = 0; i < 5; i++)
      add(new T.BoxGeometry(1.3, 0.025, 0.2), 0xe0a458, [0, 0.15, 0], [0, (i * 2 * Math.PI) / 5, 0.18]);
  } else {
    add(new T.SphereGeometry(0.2, 10, 8), 0x3b2a1a, [0, -0.5, 0]);
    add(new T.ConeGeometry(0.9, 1.2, 18, 1, true), 0xffffff, [0, 0.1, 0], [Math.PI, 0, 0], 0.6);
  }
  return g;
}

SIMS["wind-seeds"] = {
  title: "Seeds on the wind",
  run(S) {
    const { T, scene, camera } = S,
      SPEEDUP = 2,
      seeds = ECO_SEEDS.map((d, i) => {
        const body = ecoSeed(T, d.kind),
          trail = new T.Line(
            new T.BufferGeometry().setAttribute("position", new T.BufferAttribute(new Float32Array(900 * 3), 3)),
            new T.LineBasicMaterial({ color: new T.Color(d.color) }),
          );
        body.scale.setScalar(2.2);
        trail.frustumCulled = false;
        scene.add(body, trail);
        return {
          ...d,
          body,
          trail,
          label: S.label(d.name, [0, 0, 0], 2.6),
          x: 0,
          y: 0,
          vx: 0,
          vy: 0,
          n: 0,
          t: 0,
          off: i * 1.6,
        };
      }),
      tree = new T.Group(),
      trunk = new T.Mesh(new T.CylinderGeometry(0.3, 0.5, 1, 10), lifeMat(T, 0x6b4a2b)),
      crown = new T.Mesh(new T.SphereGeometry(1, 14, 10), lifeMat(T, 0x3f8f3a)),
      ground = new T.Mesh(new T.BoxGeometry(60, 1, 6), lifeMat(T, 0x4d7a3a)),
      windArrow = ecoArrow(T, 0x9fd8ff, 0.18);
    let height = 4,
      wind = 2,
      time = 0,
      showNumbers = false;
    tree.add(trunk, crown);
    ground.position.set(14, -0.5, 0);
    scene.add(tree, ground, windArrow);
    S.ambient.intensity = 1.4;
    S.orbit.target.set(14.5, 2.5, 0); // set low so the action sits in the top of the picture
    camera.position.set(14.5, 3.2, 38.5);
    S.orbit.minDistance = 16;
    S.orbit.maxDistance = 50;
    S.orbit.minAzimuthAngle = -0.5;
    S.orbit.maxAzimuthAngle = 0.5;
    S.orbit.maxPolarAngle = 1.6;
    for (const m of [10, 20, 30]) {
      const tick = new T.Mesh(new T.BoxGeometry(0.15, 1.2, 0.15), lifeMat(T, 0xffffff));
      tick.position.set(m, 0.2, 3.1);
      scene.add(tick);
      S.label(`${m} m`, [m, -2.2, 3.1], 2.4);
    }
    S.label("ground", [-4.5, -2.2, 3.1], 2.4);
    S.label("lines: seed paths", [24, 9, 0], 2.4);
    const treeName = S.label("tree", [0.5, 5, 0], 2.6),
      windLabel = S.label("", [8, 13.8, 0], 2.6),
      drop = () => {
        time = 0;
        trunk.scale.set(1, height, 1);
        trunk.position.set(-1.6, height / 2, 0);
        crown.scale.set(3.2, 2.2, 3.2);
        crown.position.set(1.2, height + 0.4, 0);
        for (const s of seeds) Object.assign(s, { x: s.off, y: height, vx: 0, vy: 0, n: 0, t: 0, landed: false });
        windArrow.userData.aim(new T.Vector3(1, 12, 0), new T.Vector3(1 + 2.4 * wind + 0.4, 12, 0), 0, 0);
        treeName.position.y = height + 3.6;
        windLabel.userData.set(`Wind ${+wind.toFixed(1)} m/s →`);
        S.say("All four seeds are let go together. Which stays in the air longest and is carried farthest?");
      },
      move = (s, dt) => {
        const tauV = Math.max(0.12, s.fall / 9.8),
          gust = wind * (1 + 0.3 * Math.sin(time * 0.9));
        s.vy += ((-s.fall - s.vy) / tauV) * dt;
        s.vx += ((gust - s.vx) / (tauV * 1.3)) * dt;
        s.x += s.vx * dt;
        s.y += s.vy * dt;
        s.t += dt;
        if (s.y <= 0.4) {
          s.y = 0.4;
          s.landed = true;
        }
        if (s.n < 899) {
          const p = s.trail.geometry.attributes.position;
          p.setXYZ(s.n++, s.x, s.y, 0);
          p.needsUpdate = true;
          s.trail.geometry.setDrawRange(0, s.n);
        }
      },
      show = () => {
        for (const [i, s] of seeds.entries()) {
          s.body.position.set(s.x, s.y, 0);
          s.body.rotation.y = s.landed ? s.body.rotation.y : time * s.spin;
          s.body.rotation.z = s.kind === "madar" && !s.landed ? Math.sin(time * 3) * 0.25 : 0;
          s.label.position.set(s.x + 2.8, s.y + 2 + i * 1.7, 0);
        }
        if (seeds.every((s) => s.landed)) {
          const order = [...seeds].sort((a, b) => b.x - a.x);
          S.say(
            "Landed: " +
              order
                .map((s) => `${s.name} ${Math.round(s.x - s.off)} m${showNumbers ? ` in ${Math.round(s.t)} s` : ""}`)
                .join(", ") +
              ". Slow fallers stay up longer, so the wind carries them farther. Seeds drawn much bigger.",
          );
        }
      };
    S.slider("Tree height", [2, 6, 4, 0.5], " m", (v) => ((height = v), drop(), S.calm && finish()));
    S.slider("Wind", [0, 3, 2, 0.25], " m/s", (v) => ((wind = v), drop(), S.calm && finish()));
    S.buttons([["Drop again", () => (drop(), S.calm && finish())]]);
    S.toggle("Show fall times", false, (on) => ((showNumbers = on), show()));
    function finish() {
      while (!seeds.every((s) => s.landed) && time < 300) {
        time += 0.05;
        for (const s of seeds) if (!s.landed) move(s, 0.05);
      }
      show();
    }
    S.frame((dt) => {
      if (S.calm) return;
      const k = Math.min(dt, 0.05) * SPEEDUP,
        n = Math.ceil(k / 0.03);
      for (let i = 0; i < n; i++) {
        time += k / n;
        for (const s of seeds) if (!s.landed) move(s, k / n);
      }
      show();
    });
    S.calm ? finish() : show();
  },
};

SIMS["sun-shade-fan"] = {
  title: "Sun, shade and fan: why water climbs",
  run(S) {
    const { T, scene, camera } = S,
      H = 3.6, // stem length
      sides = [-2.2, 2.2],
      branches = [],
      sphere = new T.SphereGeometry(1, 12, 8),
      stemMat = lifeMat(T, 0x7bbf5a, 0.4, { depthWrite: false }),
      dyeMat = lifeMat(T, 0xe03a4a, 0.95),
      glassMat = lifeMat(T, 0xcfe8ff, 0.18, { depthWrite: false }),
      beadN = 14,
      beadGeo = new T.BufferGeometry(),
      beadPos = new Float32Array(2 * beadN * 3),
      beads = new T.Points(beadGeo, new T.PointsMaterial({ color: 0xffffff, size: 0.2, depthTest: false })),
      vapN = 40,
      vapGeo = new T.BufferGeometry(),
      vapPos = new Float32Array(vapN * 3),
      vapour = new T.Points(
        vapGeo,
        new T.PointsMaterial({ color: 0xe8f4ff, size: 0.2, transparent: true, opacity: 0.8 }),
      ),
      windN = 36,
      windGeo = new T.BufferGeometry(),
      windPos = new Float32Array(windN * 3),
      windDots = new T.Points(
        windGeo,
        new T.PointsMaterial({ color: 0x9fd8ff, size: 0.14, transparent: true, opacity: 0.8 }),
      ),
      sunBall = new T.Mesh(new T.SphereGeometry(0.6, 20, 12), new T.MeshBasicMaterial({ color: 0xffc83d })),
      fan = new T.Group(),
      mistN = 30,
      mistGeo = new T.BufferGeometry(),
      mistPos = new Float32Array(mistN * 3),
      mist = new T.Points(
        mistGeo,
        new T.PointsMaterial({ color: 0x9fc4e8, size: 0.35, transparent: true, opacity: 0.45 }),
      );
    let sun = 0.5,
      breeze = 0.2,
      damp = 0.3,
      chain = false,
      spin = 0;
    S.ambient.intensity = 1.4;
    S.orbit.target.set(1.4, 3.5, 0);
    camera.position.set(1.4, 4.3, 17);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    for (const [i, x] of sides.entries()) {
      const g = new T.Group(),
        leafy = i === 0,
        glass = new T.Mesh(new T.CylinderGeometry(0.9, 0.8, 1.6, 20, 1, true), glassMat),
        water = new T.Mesh(
          new T.CylinderGeometry(0.85, 0.78, 1.5, 20),
          lifeMat(T, 0xd84a4a, 0.6, { emissive: 0x801818, emissiveIntensity: 0.7 }),
        ),
        stem = new T.Mesh(new T.CylinderGeometry(0.09, 0.11, H, 10), stemMat),
        dye = new T.Mesh(new T.CylinderGeometry(0.06, 0.07, 1, 8), dyeMat),
        leaves = [];
      glass.position.y = 0.8;
      water.position.y = 0.75;
      stem.position.y = H / 2 + 0.2;
      dye.visible = false;
      g.add(glass, water, stem, dye);
      // eight leaves up the stem on the leafy branch; the bare one has only little stubs where they were
      for (let k = 0; k < 8; k++) {
        const y = 1.2 + (k * (H - 1.3)) / 7,
          side = k % 2 ? 1 : -1,
          leaf = new T.Mesh(sphere, lifeMat(T, 0x3f9a3a, 1, { emissive: 0xd84a4a, emissiveIntensity: 0 }));
        if (leafy) {
          leaf.scale.set(0.55, 0.05, 0.25);
          leaf.position.set(side * 0.5, y, 0);
          leaf.rotation.z = side * 0.35;
          g.add(leaf);
          leaves.push({ mesh: leaf, y: (y - 0.2) / H });
        } else {
          const stub = new T.Mesh(sphere, lifeMat(T, 0x7bbf5a));
          stub.scale.set(0.12, 0.03, 0.03);
          stub.position.set(side * 0.1, y, 0);
          g.add(stub);
        }
      }
      g.position.x = x;
      scene.add(g);
      branches.push({ g, water, dye, leaves, front: 0, level: 1, leafy, rate: 0 });
      life4Name(S, leafy ? "leafy branch" : "bare branch", [x, -0.7, 0.5], 0.7);
    }
    life4Name(S, "red water", [-0.1, 0.6, 1.2], 0.55);
    life4Name(S, "water vapour", [-2, 5.4, 0.3], 0.5);
    const dyeName = life4Name(S, "red dye climbing", [-3.7, 2, 0.5], 0.5),
      windName = life4Name(S, "fan wind", [2.6, 4.7, 0.5], 0.5),
      mistName = life4Name(S, "damp air", [-4.7, 3.6, -1], 0.5),
      chainName = life4Name(S, "water chain", [0, 1.6, 0.9], 0.5);
    // the Sun and the fan
    sunBall.position.set(-1.5, 6.2, -1);
    fan.position.set(5.4, 3, 0);
    fan.add(lifeMesh(T, sphere, lifeMat(T, 0x555a66), [0, 0, 0], [0.2, 0.2, 0.2]));
    for (let i = 0; i < 3; i++) {
      const blade = lifeMesh(T, sphere, lifeMat(T, 0xb8c0d0), [0, 0.6, 0], [0.06, 0.55, 0.25]);
      const arm = new T.Group();
      arm.add(blade);
      arm.rotation.x = (i * 2 * Math.PI) / 3;
      fan.add(arm);
    }
    fan.add(lifeMesh(T, new T.CylinderGeometry(0.06, 0.06, 2.6, 8), lifeMat(T, 0x555a66), [0.1, -1.4, 0]));
    scene.add(sunBall, fan);
    life4Name(S, "Sun", [-1.5, 7.1, -1], 0.8);
    life4Name(S, "fan", [5.4, 4.6, 0], 0.8);
    for (const [geo, arr] of [
      [beadGeo, beadPos],
      [vapGeo, vapPos],
      [windGeo, windPos],
      [mistGeo, mistPos],
    ]) {
      geo.setAttribute("position", new T.BufferAttribute(arr, 3));
    }
    for (const o of [beads, vapour, windDots, mist]) {
      o.frustumCulled = false;
      o.renderOrder = 5;
      scene.add(o);
    }
    for (let k = 0; k < mistN; k++)
      mistPos.set([-4 + ((k * 0.618) % 1) * 11, 0.8 + ((k * 0.37) % 1) * 5.5, -1.5 - ((k * 0.13) % 1) * 2], k * 3);
    mistGeo.attributes.position.needsUpdate = true;
    life4Lift(S);
    const base = () => (0.1 + 0.6 * sun + 0.5 * breeze) * (1 - 0.8 * damp),
      advance = (dt) => {
        const r = base();
        branches.forEach((b) => {
          b.rate = b.leafy ? r : r * 0.1;
          b.front = Math.min(1, b.front + b.rate * 0.25 * dt);
          b.level = Math.max(0.2, b.level - b.rate * 0.012 * dt);
        });
      },
      sync = () => {
        for (const b of branches) {
          b.dye.visible = b.front > 0.01;
          b.dye.scale.y = Math.max(b.front * H, 0.01);
          b.dye.position.y = 0.2 + (b.front * H) / 2;
          b.water.scale.y = b.level;
          b.water.position.y = 0.05 + (1.5 * b.level) / 2;
          for (const lf of b.leaves) lf.mesh.material.emissiveIntensity = b.front >= lf.y ? 0.45 : 0;
        }
        const leafy = branches[0];
        dyeName.visible = leafy.front > 0.05;
        dyeName.position.y = 0.2 + leafy.front * H + 0.5;
        windName.visible = breeze > 0.05;
        mistName.visible = damp > 0.1;
        chainName.visible = chain;
        sunBall.scale.setScalar(0.5 + sun * 1.1);
        mist.material.opacity = 0.15 + 0.6 * damp;
        stemMat.opacity = chain ? 0.12 : 0.4;
        beads.visible = chain;
        const r = base();
        S.say(
          (r < 0.14
            ? "Dim, still, damp air: little vapour leaves, so red water climbs slowly."
            : r > 0.55
              ? "Bright, windy or dry air: much vapour leaves, so red water climbs fast."
              : "Leaves let water out as vapour, pulling red water up behind it.") +
            (chain ? " Water pieces hold hands in a chain, passing the pull down." : "") +
            " The leafy branch drinks far more than the bare one. Sped up.",
        );
      },
      reset = () => {
        branches.forEach((b) => Object.assign(b, { front: 0, level: 1 }));
        if (S.calm) advance(40);
        sync();
        if (S.calm) particles(0);
      };
    const particles = (t) => {
      const r = base();
      branches.forEach((b, bi) => {
        for (let k = 0; k < beadN; k++) {
          const u = (k / beadN + t * b.rate * 0.35) % 1;
          beadPos.set([sides[bi] + Math.sin(k) * 0.02, 0.3 + u * H, 0.12], (bi * beadN + k) * 3);
        }
      });
      beadGeo.attributes.position.needsUpdate = true;
      for (let k = 0; k < vapN; k++) {
        const u = (k / vapN + t * 0.3) % 1,
          leafy = k < vapN * 0.9,
          shown = leafy ? k < Math.round(vapN * 0.9 * Math.min(1, r / 0.8)) : k < vapN * 0.9 + Math.min(4, r * 6);
        vapPos.set(
          shown
            ? [
                (leafy ? -2.2 : 2.2) + Math.sin(k * 7) * 0.9 + u * 0.4,
                (leafy ? 1.3 : 2.4) + ((k * 0.37) % 1) * 2.4 + u * 1.1,
                0.3,
              ]
            : [0, -50, 0],
          k * 3,
        );
      }
      vapGeo.attributes.position.needsUpdate = true;
      for (let k = 0; k < windN; k++) {
        const u = (k / windN + t * (0.15 + breeze * 0.5)) % 1;
        windPos.set(k < breeze * windN ? [4.6 - u * 9.5, 1.2 + ((k * 0.37) % 1) * 3.2, 0.5] : [0, -50, 0], k * 3);
      }
      windGeo.attributes.position.needsUpdate = true;
    };
    S.frame((dt, t) => {
      if (S.calm) return;
      advance(dt);
      sync();
      spin += dt * (breeze * 14);
      fan.rotation.x = spin;
      particles(t);
    });
    S.slider("Sunlight", [0, 1, 0.5, 0.05], "", (v) => ((sun = v), reset()));
    S.slider("Wind from the fan", [0, 1, 0.2, 0.05], "", (v) => ((breeze = v), reset()));
    S.slider("Damp air", [0, 1, 0.3, 0.05], "", (v) => ((damp = v), reset()));
    S.buttons([["Start the dye again", reset]]);
    S.toggle("Look inside the stems", false, (on) => ((chain = on), sync()));
    particles(0);
  },
};

// how well each colour of light turns a shoot: the tip's light sensors use blue light most, and red hardly at all
const ECO_LIGHTS = [
  ["White light", 0xfff2c0, 1],
  ["Blue light", 0x4a7bff, 1],
  ["Red light", 0xff4a4a, 0.1],
];

SIMS["shoot-to-light"] = {
  title: "Why a shoot turns to the window",
  run(S) {
    const { T, scene, camera } = S,
      N = 28,
      SEG = 0.12,
      ZONE = [4, 22], // the part of the shoot that can bend: below the tip
      kappa = new Array(N).fill(0),
      base = [0, 0.95, 0],
      stemMat = lifeMat(T, 0xa8d46f),
      stem = new T.Mesh(new T.BufferGeometry(), stemMat),
      tip = new T.Group(),
      cap = new T.Mesh(new T.ConeGeometry(0.28, 0.45, 10), lifeMat(T, 0x8a5a3a)),
      lamp = new T.Mesh(new T.SphereGeometry(0.45, 20, 12), new T.MeshBasicMaterial({ color: 0xfff2c0 })),
      rays = [0, 1, 2].map(() => ecoArrow(T, 0xfff2c0, 0.04)),
      dotN = 70,
      dotGeo = new T.BufferGeometry(),
      dotPos = new Float32Array(dotN * 3),
      dots = new T.Points(dotGeo, new T.PointsMaterial({ color: 0xff8a3d, size: 0.26, depthTest: false }));
    let alpha = 55,
      light = 0,
      covered = false,
      showDots = true,
      said = "",
      shape = null;
    S.ambient.intensity = 1.3;
    S.orbit.target.set(0, 3.3, 0);
    camera.position.set(0, 4.3, 13.6);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    S.orbit.minAzimuthAngle = -0.8;
    S.orbit.maxAzimuthAngle = 0.8;
    const cup = new T.Mesh(
        new T.CylinderGeometry(0.75, 0.6, 0.95, 20, 1, true),
        lifeMat(T, 0xe8eef8, 0.35, { side: T.DoubleSide, depthWrite: false }),
      ),
      soil = new T.Mesh(new T.CylinderGeometry(0.72, 0.72, 0.1, 20), lifeMat(T, 0x6b4426));
    cup.position.y = 0.48;
    soil.position.y = 0.92;
    tip.add(lifeMesh(T, new T.SphereGeometry(1, 12, 8), lifeMat(T, 0xd9e86a), [0, 0.05, 0], [0.13, 0.17, 0.13]));
    cap.position.y = 0.3;
    tip.add(cap);
    dotGeo.setAttribute("position", new T.BufferAttribute(dotPos, 3));
    dots.frustumCulled = false;
    dots.renderOrder = 5;
    scene.add(cup, soil, stem, tip, lamp, dots, ...rays);
    life4Name(S, "cup", [-1.5, 0.4, 0.9], 0.55);
    life4Name(S, "soil", [1.5, 1.05, 0], 0.55);
    const lampName = life4Name(S, "light", [0, 0, 0], 0.8),
      tipName = life4Name(S, "growing tip", [0, 0, 0], 0.7),
      shootName = life4Name(S, "shoot", [0, 0, 0], 0.7),
      capName = life4Name(S, "cover", [0, 0, 0], 0.5),
      growName = life4Name(S, "growth signal", [0, 0, 0], 0.5),
      theta = (i) => kappa.slice(0, i).reduce((a, b) => a + b, 0),
      points = () => {
        const p = [[...base]];
        let a = 0;
        for (let i = 0; i < N; i++) {
          a += kappa[i];
          const q = p[i];
          p.push([q[0] + Math.sin(a) * SEG, q[1] + Math.cos(a) * SEG, 0]);
        }
        return p;
      },
      sensing = () => (covered ? 0 : ECO_LIGHTS[light][2] * Math.sin((alpha * Math.PI) / 180 - theta(N))),
      step = (dt) => {
        const s = sensing();
        for (let i = ZONE[0]; i < ZONE[1]; i++) kappa[i] += (0.6 * s * dt) / (ZONE[1] - ZONE[0]);
      },
      pose = (t) => {
        const p = points(),
          a = theta(N),
          rad = (alpha * Math.PI) / 180,
          lampAt = [4.6 * Math.sin(rad), 1.4 + 4.6 * Math.cos(rad), 0],
          raw = Math.sin(rad - a),
          strength = Math.min(1, Math.abs(covered ? 0 : ECO_LIGHTS[light][2] * raw) * 1.4),
          share = 0.5 + 0.42 * strength,
          shady = raw >= 0 ? -1 : 1;
        const sig = kappa.reduce((x, k, i) => x + k * (i + 1), 0);
        if (sig !== shape) {
          shape = sig;
          stem.geometry.dispose();
          stem.geometry = new T.TubeGeometry(new T.CatmullRomCurve3(p.map((q) => new T.Vector3(...q))), 40, 0.085, 8);
        }
        tip.position.set(...p[N]);
        tip.rotation.z = -a;
        cap.visible = covered;
        tipName.position.set(p[N][0] + 1.3 * (a > 0 ? -1 : 1), p[N][1] + 0.5, 0);
        shootName.position.set(p[12][0] + 1 * (a > 0 ? 1 : -1), p[12][1], 0);
        capName.visible = covered;
        capName.position.set(p[N][0] + 1.1 * (a > 0 ? 1 : -1), p[N][1] + 0.2, 0);
        lamp.position.set(...lampAt);
        lamp.material.color.setHex(ECO_LIGHTS[light][1]);
        lampName.position.set(lampAt[0], lampAt[1] + 0.9, 0);
        rays.forEach((r, i) => {
          r.userData.aim(
            new T.Vector3(lampAt[0] + (i - 1) * 0.5, lampAt[1] + (i - 1) * 0.3, 0),
            new T.Vector3(p[N][0] * 0.6 + (i - 1) * 0.2, p[N][1] - 0.2 + (i - 1) * 0.5, 0),
            0.6,
            0.6,
          );
          r.children.forEach(
            (c) => (c.material.color.setHex(ECO_LIGHTS[light][1]), c.material.emissive.setHex(ECO_LIGHTS[light][1])),
          );
        });
        dots.visible = showDots;
        for (let k = 0; k < dotN; k++) {
          const s = 0.12 + 0.72 * ((k * 0.618) % 1),
            f = s * N,
            i = Math.min(Math.floor(f), N - 1),
            q = p[i],
            r = p[i + 1],
            u = f - i,
            th = theta(i + 1),
            side = k / dotN < share ? shady : -shady,
            off = 0.14 + 0.03 * Math.sin(t * 2 + k);
          dotPos.set(
            [
              q[0] + (r[0] - q[0]) * u + Math.cos(th) * off * side,
              q[1] + (r[1] - q[1]) * u - Math.sin(th) * off * side,
              0.05 + 0.05 * Math.sin(k),
            ],
            k * 3,
          );
        }
        dotGeo.attributes.position.needsUpdate = true;
        growName.visible = showDots;
        growName.position.set(dotPos[63] + 1.7 * shady, dotPos[64], 0.1);
        const key = covered ? "cover" : ECO_LIGHTS[light][2] < 0.5 ? "red" : strength > 0.12 ? "bend" : "done",
          line = {
            cover: "The tip is covered, so no bend: the tip senses the light, the bending happens lower down.",
            red: "Red light hardly turns the shoot: the tip's sensors use blue light most.",
            bend: "Orange dots (growth signal) gather on the shady side. It grows faster, so the shoot bends to the light.",
            done: "The tip faces the light, so both sides grow the same: no more bending.",
          }[key];
        if (key !== said) {
          said = key;
          S.say(`${line} Sped up about a thousand times.`);
        }
      },
      settle = () => {
        for (let i = 0; i < 900; i++) step(0.02);
        pose(0);
      },
      mark = (list, on) =>
        list.forEach((b, i) => (b.textContent = (i === on ? "✓ " : "") + b.textContent.replace("✓ ", ""))),
      lightBtns = lifeButtons(
        S,
        ECO_LIGHTS.map(([name], i) => [name, () => ((light = i), mark(lightBtns, i), S.calm && settle(), pose(0))]),
      );
    mark(lightBtns, 0);
    S.slider("Light angle", [-80, 80, 55, 5], "°", (v) => ((alpha = v), S.calm && settle(), pose(0)));
    S.toggle("Cover the tip", false, (on) => ((covered = on), S.calm && settle(), pose(0)));
    S.buttons([
      [
        "Turn the cup around",
        () => {
          for (let i = 0; i < N; i++) kappa[i] = -kappa[i];
          S.calm && settle();
          pose(0);
        },
      ],
    ]);
    S.toggle("Show growth-signal dots", true, (on) => ((showDots = on), pose(0)));
    S.frame((dt, t) => {
      if (!S.calm) step(dt);
      pose(t);
    });
    life4Lift(S);
    S.calm ? settle() : pose(0);
  },
};

const TOUCH_OUTSIDE = 6; // how many of the touch-me-not's name tags belong to the outside view
const ECO_FOLD = 1.35; // how far a leaflet folds up at most (radians)
const ECO_DROOP = 0.9; // how far the whole leaf drops at most
// where a fold is, a moment after a touch: opens fast, stays folded, then slowly opens again (0 to 1)
const ecoFold = (tl, now, hold) => {
  const u = now - tl.arrive;
  const f = u < 0 ? 0 : u < 0.35 ? u / 0.35 : u < hold ? 1 : u < hold + 6 ? 1 - (u - hold) / 6 : 0;
  return Math.max(f * tl.amt, now < tl.floorUntil ? tl.floor : 0);
};

SIMS["touch-me-not"] = {
  title: "Touch-me-not folds",
  run(S) {
    const { T, scene, camera } = S,
      PIN = [0.7, 0.25, -0.25, -0.7], // the four branches of the leaf: their angles
      PAIRS = 9,
      LEN_PET = 2.5, // the stalk, drawn length
      SPEED = 2.4, // how fast the signal travels in the drawing
      leaf = new T.Group(),
      hand = new T.Group(),
      leafMat = lifeMat(T, 0x3f9a3a, 1, { side: T.DoubleSide }),
      stalkMat = lifeMat(T, 0x7a9a4a),
      leaflets = [],
      newTl = () => ({ arrive: -100, amt: 0, floor: 0, floorUntil: 0 }),
      droop = newTl(),
      joint = new T.Group(),
      cellsUp = [],
      cellsDown = [],
      hinge = new T.Group(),
      signal = new T.Mesh(new T.SphereGeometry(0.2, 12, 8), new T.MeshBasicMaterial({ color: 0xffe14d })),
      dropN = 16,
      dropGeo = new T.BufferGeometry(),
      dropPos = new Float32Array(dropN * 3),
      drops = new T.Points(dropGeo, new T.PointsMaterial({ color: 0x8fd8ff, size: 0.14, depthTest: false }));
    let now = 0,
      strength = 0.7,
      habit = 1,
      slow = false,
      inside = false,
      demoDone = false;
    const hold = S.calm ? 1e9 : 3.5;
    S.ambient.intensity = 1.35;
    S.orbit.target.set(0.3, -0.5, 0); // both views are lifted so the plant sits above the text panel
    camera.position.set(0.3, 1.1, 13.5);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    S.orbit.minAzimuthAngle = -0.8;
    S.orbit.maxAzimuthAngle = 0.8;
    // the plant: a stem, a stalk that bends at its base joint, and four branches with leaflets in pairs
    const stem = lifeMesh(T, new T.CylinderGeometry(0.13, 0.17, 2.4, 10), lifeMat(T, 0x6a8a3a), [-2.6, -1.0, 0]),
      pot = lifeMesh(T, new T.CylinderGeometry(0.9, 0.7, 0.8, 16), lifeMat(T, 0xb5683a), [-2.6, -2.4, 0]);
    leaf.position.set(-2.6, 0.2, 0);
    leaf.add(
      simTube(
        T,
        [
          [0, 0, 0],
          [0.5, 0.9, 0],
          [1.3, 1.5, 0],
          [1.9, 1.6, 0],
        ],
        0.07,
        stalkMat,
        16,
      ),
    );
    hand.position.set(1.9, 1.6, 0);
    leaf.add(hand);
    PIN.forEach((phi, p) => {
      const pin = new T.Group();
      pin.rotation.z = phi;
      pin.add(
        simTube(
          T,
          [
            [0, 0, 0],
            [1.0, 0, 0],
            [1.75, 0, 0],
          ],
          0.03,
          stalkMat,
          6,
        ),
      );
      for (let k = 0; k < PAIRS; k++) {
        const ls = 0.15 + k * 0.17,
          size = 0.44 - k * 0.018;
        for (const side of [1, -1]) {
          const fold = new T.Group(),
            blade = lifeMesh(
              T,
              new T.SphereGeometry(1, 10, 6),
              leafMat,
              [0, (side * size) / 2, 0],
              [0.065, size / 2, 0.015],
            );
          fold.position.set(ls, 0, 0);
          fold.add(blade);
          pin.add(fold);
          leaflets.push({ fold, side, p, ls, tl: newTl() });
        }
      }
      hand.add(pin);
    });
    // a fingertip above the tip of the leaf: bigger for a harder touch
    const finger = lifeMesh(T, new T.SphereGeometry(1, 14, 10), lifeMat(T, 0xe0a070), [0.8, 3.5, 0.1]);
    scene.add(leaf, stem, pot, finger);
    // the close-up of one joint: cells on the top and the bottom; when the bottom cells let their water go, the joint bends down
    joint.position.set(0.3, 2, 0);
    joint.scale.setScalar(1.35);
    joint.add(lifeMesh(T, new T.CylinderGeometry(0.17, 0.17, 1.9, 12), stalkMat, [-1.4, 0, 0], [1, 1, 1]));
    joint.children[0].rotation.z = Math.PI / 2;
    hinge.position.set(0.5, 0, 0);
    const right = lifeMesh(T, new T.CylinderGeometry(0.17, 0.17, 2, 12), stalkMat, [1, 0, 0]);
    right.rotation.z = Math.PI / 2;
    hinge.add(right);
    for (let i = 0; i < 4; i++) {
      const x = -0.3 + i * 0.27;
      const up = lifeMesh(T, new T.SphereGeometry(0.17, 10, 8), lifeMat(T, 0x5bbf4a), [x, 0.2, 0.0]),
        down = lifeMesh(T, new T.SphereGeometry(0.17, 10, 8), lifeMat(T, 0x58b7e0), [x, -0.2, 0.0]);
      joint.add(up, down);
      cellsUp.push(up);
      cellsDown.push(down);
    }
    joint.add(hinge, signal);
    dropGeo.setAttribute("position", new T.BufferAttribute(dropPos, 3));
    drops.frustumCulled = false;
    drops.renderOrder = 5;
    joint.add(drops);
    scene.add(joint);
    const names = [
        life4Name(S, "touch-me-not (lajvanti)", [-2.3, 4.7, 0], 0.85),
        life4Name(S, "fingertip", [2.4, 3.3, 0.1], 0.65),
        life4Name(S, "leaflets", [1.8, 0.6, 0], 0.65),
        life4Name(S, "stalk", [-2.9, 1.6, 0.2], 0.65),
        life4Name(S, "stem", [-3.7, -0.9, 0], 0.65),
        life4Name(S, "pot", [-1.4, -2.1, 0], 0.65),
        life4Name(S, "joint", [1, 3.1, 0], 0.85),
        life4Name(S, "top cells: full", [0.4, 3.0, 0], 0.65),
        life4Name(S, "bottom: water leaves", [0.4, 0.6, 0], 0.65),
        life4Name(S, "signal", [-1.3, 2.7, 0], 0.75),
        life4Name(S, "blue drops: water", [3, 1.5, 0], 0.55),
      ],
      pose = () => {
        const f = ecoFold(droop, now, hold);
        for (const l of leaflets) l.fold.rotation.x = l.side * ecoFold(l.tl, now, hold) * ECO_FOLD;
        leaf.rotation.z = -f * ECO_DROOP;
        // the close-up follows the leaf's base joint
        hinge.rotation.z = -f * 0.8;
        cellsDown.forEach((c) => (c.scale.set(1, 1 - 0.55 * f, 1), (c.position.y = -0.2 + 0.07 * f)));
        const u = now - droop.start;
        signal.visible = inside && u >= 0 && u < droop.arrive - droop.start + 0.3;
        signal.position.set(
          -2.3 + 1.9 * Math.min(1, Math.max(0, u / Math.max(droop.arrive - droop.start, 0.01))),
          0,
          0,
        );
        for (let k = 0; k < dropN; k++) {
          const w = (k / dropN + now * 0.5) % 1;
          dropPos.set(f > 0.05 && f < 0.98 ? [-0.3 + (k % 4) * 0.27, -0.35 - w * 0.8, 0] : [0, -50, 0], k * 3);
        }
        dropGeo.attributes.position.needsUpdate = true;
        joint.visible = inside;
        leaf.visible = stem.visible = pot.visible = finger.visible = !inside;
        names.forEach((n, i) => (n.visible = inside ? i >= TOUCH_OUTSIDE : i < TOUCH_OUTSIDE));
      },
      touchAt = (where) => {
        if (strength < 0.15)
          return S.say("Too gentle: nothing happens. A touch must be strong enough to start the signal.");
        const amt = Math.min(1, Math.max(0.4, (strength - 0.15) / 0.5)) * habit,
          ls0 = where === "tip" ? 0.15 + (PAIRS - 1) * 0.17 : 0;
        const arm = (tl, arrive) => {
          Object.assign(tl, { floor: ecoFold(tl, now, hold), floorUntil: arrive + 0.35, arrive, amt });
          if (S.calm) tl.arrive = now - 1;
        };
        for (const l of leaflets) {
          const dist = where === "tip" ? (l.p === 0 ? Math.abs(l.ls - ls0) : ls0 + l.ls) : LEN_PET + l.ls;
          arm(l.tl, now + dist / SPEED);
        }
        const dd = where === "tip" ? ls0 + LEN_PET : 0;
        arm(droop, now + dd / SPEED);
        droop.start = now;
        habit *= 0.55;
        const gentle = habit < 0.35;
        S.say(
          (where === "tip"
            ? "A touch at the tip starts a tiny electric signal down the stalk; leaflets fold one after another."
            : "A touch near the stem starts the signal there: the whole leaf drops first, then leaflets fold.") +
            (gentle
              ? " After many touches she folds less, getting used to it."
              : " Water leaves joint cells, so they bend.") +
            " No one has shown that plants feel pain.",
        );
        if (S.calm) pose();
      },
      reopen = () => {
        for (const tl of [droop, ...leaflets.map((l) => l.tl)]) Object.assign(tl, newTl());
        habit = 1;
        demoDone = false;
        S.say("The leaf is open again. Touch it: where the signal starts decides what folds first.");
        pose();
      };
    droop.start = -100;
    S.slider(
      "How hard to touch",
      [0, 1, 0.7, 0.05],
      "",
      (v) => ((strength = v), finger.scale.set(0.12 + 0.4 * v, 0.2 + 0.7 * v, 0.12 + 0.4 * v)),
    );
    S.buttons([
      ["Touch a tip", () => touchAt("tip")],
      ["Touch near the stem", () => touchAt("base")],
    ]);
    S.buttons([["Let her open again", reopen]]);
    S.toggle("Slow motion", false, (on) => (slow = on));
    S.toggle("Look inside a joint", false, (on) => {
      inside = on;
      S.orbit.target.set(...(on ? [1, 1, 0] : [0.3, -0.5, 0]));
      camera.position.set(...(on ? [1, 1.4, 8.4] : [0.3, 1.1, 13.5]));
      pose();
    });
    S.frame((dt) => {
      if (S.calm) return;
      const d = dt * (slow ? 0.2 : 1);
      now += d;
      habit = Math.min(1, habit + d * 0.04);
      if (!demoDone && now > 1.2) {
        demoDone = true; // the first moment: one touch, to show what happens
        touchAt("tip");
      }
      pose();
    });
    S.say("Touch the leaf. A touch starts a tiny signal, and the leaflets fold. Try touching again and again.");
    pose();
  },
};

// the seven stages of a flowering plant's life, with the days at which a moong plant reaches each (a teaching frame: real days vary)
const ECO_STAGES = [
  {
    name: "Germination",
    from: 0,
    say: "The moong seed drinks water and swells. A root grows down first, then a shoot pushes up.",
  },
  {
    name: "Growth",
    from: 5,
    say: "The plant makes roots, a stem and new leaves. The leaves make food from light, air and water.",
  },
  { name: "Flowering", from: 32, say: "Yellow flowers open near the top. Flowers are the parts that make seeds." },
  {
    name: "Pollination",
    from: 38,
    say: "Pollen is carried to the female part of a flower. Bees visit and carry it; moong flowers can also do it by themselves.",
  },
  {
    name: "Fertilisation",
    from: 44,
    say: "Inside a flower, a tiny male cell from the pollen joins an egg cell. It is too small to see here. The petals drop.",
  },
  {
    name: "Fruit, seeds",
    from: 47,
    say: "A pod grows where each flower was, with seeds inside. A ripe pod turns dark.",
  },
  {
    name: "Dispersal",
    from: 62,
    say: "The dry pods split and the seeds fall. A seed that finds soil and water can start a new plant.",
  },
];

SIMS["seed-to-seed"] = {
  title: "A moong plant: seed to seed",
  run(S) {
    const { T, scene, camera } = S,
      ball = new T.SphereGeometry(1, 12, 8),
      stemUnit = new T.CylinderGeometry(1, 1, 1, 8).translate(0, 0.5, 0),
      rootUnit = new T.CylinderGeometry(1, 1, 1, 6).translate(0, -0.5, 0),
      green = lifeMat(T, 0x4f9a3a, 1, { side: T.DoubleSide }),
      stem = new T.Mesh(stemUnit, lifeMat(T, 0x6aa84a)),
      root = new T.Mesh(rootUnit, lifeMat(T, PLANT_ROOT)),
      side = [0, 1, 2, 3].map((i) => {
        const r = new T.Mesh(rootUnit, lifeMat(T, PLANT_ROOT));
        r.position.set(0, -0.9 - i * 0.28, 0);
        r.rotation.z = (i % 2 ? -1 : 1) * 1.15;
        r.rotation.y = i * 0.7;
        return r;
      }),
      seed = lifeMesh(T, ball, lifeMat(T, 0x8fb04a), [0, -0.55, 0], [0.26, 0.17, 0.17]),
      cotyl = [1, -1].map((s) => lifeMesh(T, ball, lifeMat(T, 0x7cb342, 1), [s * 0.14, 0.2, 0], [0.16, 0.04, 0.09])),
      leaves = [0, 1, 2, 3, 4, 5].map((i) => {
        const g = new T.Group(),
          dir = i % 2 ? 1 : -1;
        g.add(
          simTube(
            T,
            [
              [0, 0, 0],
              [dir * 0.2, 0.08, 0],
              [dir * 0.38, 0.1, 0],
            ],
            0.015,
            lifeMat(T, 0x6aa84a),
            6,
          ),
        );
        for (const [x, y, z, sx, sy] of [
          [0.55, 0.12, 0, 0.2, 0.15],
          [0.42, 0.1, 0.2, 0.15, 0.12],
          [0.42, 0.1, -0.2, 0.15, 0.12],
        ])
          g.add(lifeMesh(T, ball, green, [dir * x, y, z], [sx, 0.02, sy]));
        g.userData = { dir, born: 8 + i * 4 };
        scene.add(g);
        return g;
      }),
      flowers = [0, 1, 2, 3, 4].map(() => lifeMesh(T, ball, lifeMat(T, 0xf2d33b), [0, 0, 0], [0.1, 0.07, 0.07])),
      pods = [0, 1, 2, 3, 4].map((i) => {
        const pod = new T.Mesh(rootUnit, lifeMat(T, 0x6aa84f));
        pod.userData.dir = i % 2 ? 1 : -1;
        return pod;
      }),
      seeds = Array.from({ length: 10 }, (_, i) =>
        lifeMesh(T, ball, lifeMat(T, 0x7fae3a), [0, 0, 0], [0.06, 0.05, 0.05]),
      ),
      bee = new T.Group(),
      soil = new T.Mesh(new T.BoxGeometry(4.4, 2.4, 1.8), lifeMat(T, 0x9a6a3a, 0.5, { depthWrite: false })),
      title = life4Name(S, "", [-0.6, 4.8, 0], 0.8),
      stageNames = ECO_STAGES.map((s, i) => life4Name(S, `${i + 1} ${s.name}`, [-3, 3.9 - i * 0.62, 0], 0.5)),
      part = Object.fromEntries(
        ["soil", "root", "stem", "moong seed", "leaf", "flower", "pod", "seeds", "bee"].map((n) => [
          n,
          life4Name(S, n, [0, 0, 0], 0.45),
        ]),
      );
    let day = 22,
      play = false;
    soil.position.set(0, -1.2, 0);
    bee.add(lifeMesh(T, ball, lifeMat(T, 0xf2c230), [0, 0, 0], [0.09, 0.06, 0.06]));
    bee.add(lifeMesh(T, ball, lifeMat(T, 0x222222), [-0.03, 0, 0], [0.03, 0.065, 0.065]));
    bee.add(lifeMesh(T, ball, lifeMat(T, 0xffffff, 0.6), [0, 0.07, 0.05], [0.06, 0.01, 0.05]));
    stem.scale.set(0.07, 0, 0.07);
    stem.position.set(0, -0.5, 0);
    root.position.set(0, -0.55, 0);
    scene.add(soil, stem, root, seed, bee, ...side, ...cotyl, ...flowers, ...pods, ...seeds);
    S.ambient.intensity = 1.35;
    S.orbit.target.set(-1, 2, 0);
    camera.position.set(-1, 2.8, 13.2);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    S.orbit.minAzimuthAngle = -0.8;
    S.orbit.maxAzimuthAngle = 0.8;
    life4Lift(S);
    const stageOf = (d) => ECO_STAGES.reduce((a, s, i) => (d >= s.from ? i : a), 0),
      topOf = (d) => (d < 2 ? 0 : d < 5 ? (d - 2) * 0.4 : 1.2 + 2.6 * simSpan(d, 5, 32)),
      flowerAt = (i, top) => [(i % 2 ? 1 : -1) * 0.14, -0.5 + top - 0.1 - i * 0.14, 0.02 * i],
      setDay = (d) => {
        day = d;
        const top = topOf(d),
          dry = simSpan(d, 56, 66);
        stem.scale.set(0.07, top, 0.07);
        stem.visible = top > 0.01;
        stem.material.color.setHex(new T.Color(0x6aa84a).lerp(new T.Color(0xa08a4a), dry).getHex());
        root.scale.set(0.055, 0.05 + 1.6 * simSpan(d, 0.5, 22), 0.055);
        root.visible = d >= 0.5;
        side.forEach((r, i) => {
          r.scale.set(0.035, 0.9 * simSpan(d, 7 + i * 2, 24 + i * 2), 0.035);
          r.visible = r.scale.y > 0.02;
        });
        seed.scale.set(0.26 + 0.07 * simSpan(d, 0, 1) - 0.12 * simSpan(d, 8, 22), 0.17, 0.17);
        seed.visible = d < 24;
        cotyl.forEach((c, i) => {
          c.visible = d >= 5 && d < 26;
          c.scale.set(0.16 * (1 - simSpan(d, 16, 26)), 0.04, 0.09);
          c.position.set((i ? -1 : 1) * 0.14, -0.5 + Math.min(top, 0.9) + 0.05, 0);
        });
        leaves.forEach((g, i) => {
          const k = simSpan(d, g.userData.born, g.userData.born + 5) * (1 - 0.5 * simSpan(d, 64, 70)),
            y = -0.5 + 0.9 + i * 0.4;
          g.visible = k > 0.01 && y < -0.5 + top + 0.2;
          g.position.set(0, y, 0);
          g.scale.setScalar(Math.max(k * 1.7, 0.01));
          g.rotation.y = i * 1.4;
        });
        green.color.setHex(dry > 0 ? new T.Color(0x4f9a3a).lerp(new T.Color(0xb8a03a), dry).getHex() : 0x4f9a3a);
        flowers.forEach((f, i) => {
          const k = simSpan(d, 32 + i * 0.8, 36 + i * 0.8) * (1 - simSpan(d, 44, 48));
          f.visible = k > 0.02;
          f.position.set(...flowerAt(i, top));
          f.scale.set(0.16 * k, 0.1 * k, 0.1 * k);
        });
        pods.forEach((p, i) => {
          const len = 0.95 * simSpan(d, 46 + i * 0.5, 62),
            at = flowerAt(i, top),
            split = simSpan(d, 64, 68);
          p.visible = len > 0.03 && d < 70.5;
          p.position.set(...at);
          p.rotation.z = p.userData.dir * (0.25 + 0.5 * split);
          p.scale.set(0.07 + 0.03 * split, len, 0.07 - 0.03 * split);
          p.material.color.setHex(new T.Color(0x6aa84f).lerp(new T.Color(0x3c2c20), simSpan(d, 54, 62)).getHex());
        });
        seeds.forEach((s, i) => {
          const fall = simSpan(d, 64 + (i % 5) * 0.4, 70),
            at = flowerAt(i % 5, top),
            x = at[0] + (i % 2 ? 1 : -1) * (0.3 + (i % 5) * 0.28) * fall,
            y = at[1] - 0.3 + (0.12 - (at[1] - 0.3)) * fall;
          s.visible = d >= 64;
          s.position.set(x, y, 0.1 * ((i % 3) - 1));
        });
        bee.visible = d >= 38 && d <= 44;
        const first = (list, test) => list.find((_, i) => test(i));
        part.soil.position.set(2.9, -1.2, 0.9);
        part.root.visible = d >= 3;
        part.root.position.set(0.7, -1.3, 0.2);
        part.stem.visible = top > 0.6;
        part.stem.position.set(-0.55, -0.5 + top / 2, 0.2);
        part["moong seed"].visible = seed.visible && d < 12;
        part["moong seed"].position.set(0.95, -0.55, 0.2);
        const leaf = first(leaves, (i) => leaves[i].visible),
          flower = first(flowers, (i) => flowers[i].visible),
          pod = first(pods, (i) => pods[i].visible),
          drop = seeds[9];
        part.leaf.visible = !!leaf;
        if (leaf) part.leaf.position.set(leaf.position.x + 1.15, leaf.position.y + 0.3, 0.2);
        part.flower.visible = !!flower;
        if (flower) part.flower.position.set(flower.position.x + 0.8, flower.position.y + 0.25, 0.2);
        part.pod.visible = !!pod;
        if (pod) part.pod.position.set(pod.position.x + 0.8, pod.position.y - 0.5, 0.2);
        part.seeds.visible = drop.visible;
        part.seeds.position.set(drop.position.x, drop.position.y - 0.4, 0.3);
        part.bee.visible = bee.visible;
        part.bee.position.set(bee.position.x + 0.5, bee.position.y + 0.35, 0.3);
        const st = stageOf(d);
        title.userData.set(`Day ${Math.round(d)}: stage ${st + 1} of 7`);
        title.position.x = -0.6;
        stageNames.forEach((l, i) => l.userData.set(`${i === st ? "▶ " : ""}${i + 1} ${ECO_STAGES[i].name}`));
        S.say(`${ECO_STAGES[st].say} Seven stages are a way to learn; real plants are messier.`);
      },
      slider = S.slider("Day", [0, 70, 22, 1], "", setDay),
      go = S.buttons([
        [
          S.calm ? "Next week" : "Play",
          (b) => {
            if (S.calm) return slider.set(day >= 70 ? 0 : Math.min(70, day + 7));
            play = !play;
            if (play && day >= 70) slider.set(0);
            b.textContent = play ? "Pause" : "Play";
          },
        ],
        ["Start at day 0", () => ((play = false), (go[0].textContent = S.calm ? "Next week" : "Play"), slider.set(0))],
      ]);
    S.frame((dt, t) => {
      if (S.calm) return;
      if (play) {
        slider.set(Math.min(70, day + dt * 4));
        if (day >= 70) {
          play = false;
          go[0].textContent = "Play";
        }
      }
      const top = topOf(day);
      bee.position.set(0.5 * Math.cos(t * 2), -0.5 + top - 0.1 + 0.1 * Math.sin(t * 3), 0.4 * Math.sin(t * 2));
      part.bee.position.set(bee.position.x + 0.5, bee.position.y + 0.35, 0.3);
    });
    bee.position.set(0.3, -0.5 + topOf(day), 0.2);
  },
};
