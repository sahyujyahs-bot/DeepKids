/* 3D scenes about food, the body's balance and keeping well (list: app/content/3d_sims/batch01.md, 02, 04, 05).
   Engine and the way a scene is written: 12-sim-engine.js. Reused: lifeMat, lifeMesh, lifeMito, lifeFlow, labelledViewer
   (12-sims-life.js), bodyDots, bodyTube, bodyRandom (12-sims-body.js), mechText (12-sims-mechanics.js), heatColor,
   heatFlame (12-sims-heat.js). The helpers `food2*` below are shared by the scenes in this file. */

// many small things drawn as one (specks, cells, teeth of a comb): put(i, x, y, z, size, colour), then done()
function food2Bits(S, n, geo, mat) {
  const { T } = S,
    mesh = new T.InstancedMesh(geo, mat || lifeMat(T, 0xffffff), n),
    m4 = new T.Matrix4(),
    q = new T.Quaternion(),
    c = new T.Color(),
    v = new T.Vector3(),
    s = new T.Vector3();
  mesh.frustumCulled = false;
  for (let i = 0; i < n; i++) mesh.setColorAt(i, c.set(0xffffff));
  S.scene.add(mesh);
  return {
    mesh,
    put(i, x, y, z, size, color) {
      m4.compose(v.set(x, y, z), q, s.setScalar(size));
      mesh.setMatrixAt(i, m4);
      if (color !== undefined) mesh.setColorAt(i, c.set(color));
    },
    done() {
      mesh.instanceMatrix.needsUpdate = true;
      mesh.instanceColor.needsUpdate = true;
    },
  };
}
// a flat board with a picture drawn in code (a graph, a strip of waves): gives the drawing context g and its size in dots
function food2Board(S, pos, [w, h], px) {
  const { T } = S,
    cv = document.createElement("canvas"),
    tex = new T.CanvasTexture(cv);
  cv.width = px;
  cv.height = Math.round((px * h) / w);
  const mesh = lifeMesh(T, new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ map: tex, transparent: true }), pos);
  S.scene.add(mesh);
  return { g: cv.getContext("2d"), W: cv.width, H: cv.height, mesh, done: () => (tex.needsUpdate = true) };
}
// a straight rod from a to b
function food2Rod(T, a, b, r, mat) {
  const A = new T.Vector3(...a),
    B = new T.Vector3(...b),
    m = new T.Mesh(new T.CylinderGeometry(r, r, A.distanceTo(B), 12), mat);
  m.position.copy(A).add(B).multiplyScalar(0.5);
  m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), B.sub(A).normalize());
  return m;
}
const food2Clamp = (x, lo = 0, hi = 1) => Math.max(lo, Math.min(hi, x));
// how far along a part of a journey: 0 before a, 1 after b
const food2Span = (p, a, b) => food2Clamp((p - a) / (b - a));
const food2Mix = (a, b, k) => a + (b - a) * k;
// the camera looks straight at the middle of the picture from the front
function food2View(S, [x, y, dist], [near, far]) {
  S.camera.position.set(x, y + 0.6, dist);
  S.orbit.target.set(x, y, 0);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
}

const BURN_FOODS = [
  // name, kilocalories in half a gram (fat gives about 9 kcal a gram, starch about 4), what is inside
  ["Groundnut", 3, "A groundnut is about half fat."],
  ["Dry coconut", 3.3, "Dry coconut is about two thirds fat."],
  ["Murmura", 2, "Murmura (puffed rice) is mostly starch, with almost no fat."],
];
SIMS["burn-a-groundnut"] = {
  title: "Burn a groundnut: how much heat is in food?",
  run(S) {
    const { T, scene } = S,
      glass = lifeMat(T, 0xcfe6f5, 0.25, { depthWrite: false, side: T.DoubleSide }),
      steel = lifeMat(T, 0x9aa3ad, 1, { metalness: 0.5, roughness: 0.4 }),
      water = lifeMesh(T, new T.CylinderGeometry(0.86, 0.86, 1.1, 32), lifeMat(T, 0x3f7fe0, 0.8), [0, 0.35, 0]),
      nut = lifeMesh(T, new T.SphereGeometry(0.2, 16, 12), lifeMat(T, 0xc98f52), [0, -1.95, 0], [1.3, 0.8, 0.9]),
      red = lifeMesh(
        T,
        new T.CylinderGeometry(0.045, 0.045, 1, 10),
        new T.MeshBasicMaterial({ color: 0xe8362e }),
        [0.45, 0, 0],
      ),
      flame = heatFlame(T, 0, -1.85),
      caughtDots = bodyDots(S, 40, 0xffa23d, 0.22),
      lostDots = bodyDots(S, 40, 0xff6a3d, 0.22),
      info = mechText(S, [0, 0, 0], 0.011, 3, true),
      p = new T.Vector3();
    food2View(S, [0, 0.1, 8.6], [5, 14]);
    scene.add(
      lifeMesh(T, new T.CylinderGeometry(0.92, 0.92, 1.7, 32, 1, true), glass, [0, 0.6, 0]),
      lifeMesh(T, new T.CylinderGeometry(0.92, 0.92, 0.04, 32), glass, [0, -0.25, 0]),
      water,
      lifeMesh(T, new T.CylinderGeometry(0.07, 0.07, 2.9, 10), glass, [0.45, 1.2, 0]),
      red,
      food2Rod(T, [-1.3, -2.6, 0], [-1.3, -0.25, 0], 0.05, steel),
      food2Rod(T, [1.3, -2.6, 0], [1.3, -0.25, 0], 0.05, steel),
      food2Rod(T, [-1.4, -0.28, 0], [1.4, -0.28, 0], 0.04, steel),
      food2Rod(T, [0, -2.6, 0], [0, -2.05, 0], 0.02, steel),
      lifeMesh(T, new T.BoxGeometry(3.4, 0.12, 1.6), lifeMat(T, 0x5a4636), [0, -2.66, 0]),
      nut,
      flame,
    );
    S.label("50 mL of water", [-2.3, 0.4, 0], 0.6);
    const foodName = S.label("Groundnut", [-2, -1.95, 0], 0.6);
    let food = 0,
      burnt = 50,
      caught = 30,
      playing = false;
    const draw = () => {
      const [name, kcal, inside] = BURN_FOODS[food],
        given = (kcal * burnt) / 100,
        toWater = (given * caught) / 100,
        temp = 28 + toWater * 20, // one kilocalorie warms 50 mL of water by 20 degrees
        left = 1 - burnt / 100;
      heatColor(water.material.color, temp, 10, 110);
      red.scale.y = 0.5 + (temp / 100) * 2.2;
      red.position.y = -0.1 + red.scale.y / 2;
      nut.scale.set(1.3 * (0.35 + 0.65 * left), 0.8 * (0.35 + 0.65 * left), 0.9 * (0.35 + 0.65 * left));
      nut.material.color.setHex(0xc98f52).lerp(new T.Color(0x1c1612), burnt / 100);
      foodName.userData.set(name);
      info.set([
        `Water: ${Math.round(temp)} °C`,
        `Into the water: ${toWater.toFixed(1)} kcal`,
        `Lost to the air: ${(given - toWater).toFixed(1)} kcal`,
      ]);
      S.say(
        `Half a gram of ${name.toLowerCase()} holds about ${kcal} kilocalories. ${inside} Fat holds more than twice the heat of the same weight of starch. The water catches only part of the heat: the rest is lost to the air.`,
      );
    };
    const burnSlider = S.slider("Burnt so far", [0, 100, 50, 1], "%", (v) => {
      burnt = v;
      draw();
    });
    S.slider("Heat the water catches", [10, 100, 30, 5], "%", (v) => {
      caught = v;
      draw();
    });
    S.buttons(
      BURN_FOODS.map(([name], i) => [
        name,
        () => {
          food = i;
          draw();
        },
      ]).concat([
        [
          "▶ Burn",
          () => {
            if (S.calm) return burnSlider.set(burnt >= 100 ? 0 : Math.min(100, burnt + 25));
            burnSlider.set(0);
            playing = true;
          },
        ],
      ]),
    );
    S.frame((dt, t) => {
      if (playing) {
        burnSlider.set(Math.min(100, burnt + dt * 14));
        playing = burnt < 100;
      }
      const alight = burnt > 0 && burnt < 100,
        move = S.calm ? 0 : t * 0.5;
      flame.userData.size(alight ? 1 - burnt / 160 : 0, S.calm ? 0 : t);
      // warm specks: some rise into the tumbler, the rest slip round its sides into the air
      for (let i = 0; i < 40; i++) {
        const u = (i / 40 + move) % 1,
          side = i % 2 ? 1 : -1;
        caughtDots.put(i, p.set(Math.sin(i * 2.4) * 0.5, -1.5 + u * 1.2, Math.cos(i * 1.7) * 0.4));
        lostDots.put(i, p.set(side * (0.5 + u * 1.9), -1.5 + u * 3.6, Math.cos(i * 1.7) * 0.5));
      }
      caughtDots.show(alight ? Math.round((40 * caught) / 100) : 0);
      lostDots.show(alight ? Math.round((40 * (100 - caught)) / 100) : 0);
    });
  },
};

SIMS["splitting-milk"] = {
  title: "Splitting milk into curds and whey",
  run(S) {
    const { T, scene } = S,
      rnd = bodyRandom(7),
      N = 150, // protein specks
      F = 36, // fat drops
      G = 40, // milk sugar specks
      bits = food2Bits(S, N + F + G, new T.SphereGeometry(1, 10, 8)),
      liquid = lifeMesh(
        T,
        new T.CylinderGeometry(1.72, 1.72, 2.6, 36),
        lifeMat(T, 0xf7f4ea, 0.5, { depthWrite: false }),
        [0, -0.9, 0],
      ),
      cloth = lifeMesh(
        T,
        new T.SphereGeometry(1.5, 28, 14, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2),
        lifeMat(T, 0xe9dcc0, 0.55, { side: T.DoubleSide, depthWrite: false }),
        [0, 2.6, 0],
        [1, 0.6, 1],
      ),
      inPot = () => {
        const a = rnd() * 7,
          r = Math.sqrt(rnd()) * 1.55;
        return [Math.cos(a) * r, -2.05 + rnd() * 2.3, Math.sin(a) * r];
      },
      clumps = [
        [-0.8, -0.6, 0.3],
        [0.7, -0.2, -0.5],
        [0.1, -1.3, 0.6],
        [-0.3, -1.6, -0.7],
        [0.9, -1.4, 0.2],
      ],
      near = ([x, y, z], spread) => [
        x + (rnd() - 0.5) * spread,
        y + (rnd() - 0.5) * spread,
        z + (rnd() - 0.5) * spread,
      ],
      // where each speck is in plain milk, in a clump, and pressed together in the cloth
      spots = Array.from({ length: N + F }, (_, i) => ({
        free: inPot(),
        clump: near(clumps[i % 5], 0.75),
        slab: near([0, 2.05, 0], 1).map((v, k) => (k === 1 ? 2.0 + (v - 2.05) * 0.4 : v * 1.4)),
      })),
      sugar = Array.from({ length: G }, inPot);
    food2View(S, [0, 0.1, 7.4], [5, 14]);
    scene.add(
      liquid,
      cloth,
      lifeMesh(
        T,
        new T.CylinderGeometry(1.8, 1.8, 3.1, 36, 1, true),
        lifeMat(T, 0xcfe6f5, 0.22, { depthWrite: false, side: T.DoubleSide }),
        [0, -0.7, 0],
      ),
      lifeMesh(T, new T.CylinderGeometry(1.8, 1.8, 0.08, 36), lifeMat(T, 0x9aa3ad), [0, -2.28, 0]),
    );
    let lemon = 1,
      heat = 80,
      strain = false;
    const milk = new T.Color(0xf7f4ea),
      whey = new T.Color(0xd4dc7c);
    const clumped = () => {
      const need = 3.2 - (2.4 * (heat - 20)) / 70; // hot milk splits with far less lemon than cold milk
      return food2Clamp((lemon - need / 2) / (need / 2));
    };
    const draw = (t) => {
      const c = clumped(),
        up = strain ? c : 0;
      for (let i = 0; i < N + F; i++) {
        const s = spots[i],
          wob = t ? 0.05 * (1 - c * 0.7) : 0,
          at = [0, 1, 2].map(
            (k) => food2Mix(food2Mix(s.free[k], s.clump[k], c), s.slab[k], up) + wob * Math.sin(t * 2 + i * (k + 1.3)),
          );
        bits.put(i, at[0], at[1], at[2], i < N ? 0.07 : 0.11, i < N ? 0xe8608a : 0xffd34d);
      }
      sugar.forEach(([x, y, z], i) =>
        bits.put(N + F + i, x + (t ? 0.05 * Math.sin(t * 2.3 + i) : 0), y, z, 0.045, 0x58c46a),
      );
      bits.done();
      liquid.material.color.copy(milk).lerp(whey, c);
      liquid.material.opacity = 0.5 - 0.3 * c;
      cloth.visible = strain;
      S.say(
        (c < 0.05
          ? "Milk: pink specks of protein and yellow drops of fat float apart in water, with green specks of milk sugar. Add lemon juice, or heat the milk."
          : c < 0.95
            ? "The sour lemon juice lets the pink protein specks stick to each other. They gather into soft lumps and catch the yellow fat drops."
            : strain
              ? "The cloth holds the curds: protein and fat, pressed into paneer. The whey is not just water: milk sugar (green), minerals and a little protein are still there."
              : "The milk has split: lumps of curds (protein holding the fat) sit in pale, watery whey. Now strain through a cloth.") +
          " (Real specks are far too small to see.)",
      );
    };
    S.slider("Lemon juice", [0, 4, 1, 0.25], " spoons", (v) => (lemon = v));
    S.slider("Milk is heated to", [20, 90, 80, 5], " °C", (v) => (heat = v));
    S.toggle("Strain through a cloth", false, (on) => (strain = on));
    S.frame((dt, t) => draw(S.calm ? 0 : t));
  },
};

const JOURNEY_STOPS = [
  [0, "A bite of chapati"],
  [25, "Broken up in the gut"],
  [48, "Into the blood"],
  [70, "Carried to a cell"],
  [100, "Used in the cell"],
];
SIMS["chapati-to-cell"] = {
  title: "From a bite of food to one of your cells",
  run(S) {
    const { T, scene } = S,
      rnd = bodyRandom(5),
      N = 12,
      beads = food2Bits(S, N + 6 + 5, new T.SphereGeometry(1, 14, 10)),
      sparks = bodyDots(S, 24, 0xffe45c, 0.3),
      mito = lifeMito(T, [2.9, -0.5, 0.2], [0, 0, 1.1], 1.7),
      v = new T.Vector3(),
      AMINO = [0xe8608a, 0x58c46a, 0x4fa3d9, 0xb07be0],
      scatter = Array.from({ length: N }, () => [(rnd() - 0.5) * 1.1, (rnd() - 0.5) * 1.6, (rnd() - 0.5) * 0.8]),
      order = [5, 2, 9, 0, 7, 11, 3, 8, 1, 10, 4, 6]; // the new order the cell joins amino acids in
    food2View(S, [0, 0, 9.4], [5, 15]);
    scene.add(
      lifeMesh(
        T,
        new T.CylinderGeometry(0.95, 0.95, 4.6, 28, 1, true),
        lifeMat(T, 0xf2a0a8, 0.3, { side: T.DoubleSide, depthWrite: false }),
        [-3, 0, 0],
      ),
      bodyTube(
        T,
        [
          [-2.1, -0.9, 0],
          [-0.6, -1.3, 0],
          [0.8, -1.1, 0],
          [1.8, -0.6, 0],
        ],
        0.36,
        lifeMat(T, 0xd8343a, 0.32, { depthWrite: false }),
      ),
      lifeMesh(T, new T.SphereGeometry(1.5, 32, 20), lifeMat(T, 0x8fc4f0, 0.22, { depthWrite: false }), [3, -0.2, 0]),
      mito,
      lifeMesh(T, new T.SphereGeometry(0.22, 16, 12), lifeMat(T, 0x6f6bd6), [2.05, 0.4, 0.4]),
    );
    S.label("Gut", [-3, 2.65, 0], 0.6);
    S.label("Blood", [-0.2, -2.0, 0], 0.6);
    S.label("One cell", [3, 1.65, 0], 0.6);
    const partName = S.label("Mitochondrion", [2.9, -1.5, 0], 0.5);
    let p = 30,
      dal = false;
    const draw = (t) => {
      const cut = food2Span(p, 8, 25),
        cross = food2Span(p, 30, 48),
        ride = food2Span(p, 48, 72),
        enter = food2Span(p, 76, 100);
      let made = 0;
      for (let i = 0; i < N; i++) {
        const late = i * 0.02, // the beads do not all go at once
          k = (a) => food2Clamp(a * 1.3 - late),
          chain = [-3 + 0.22 * Math.sin(i * 1.9), 1.9 - i * 0.2, 0],
          loose = [-3 + scatter[i][0], 0.2 + scatter[i][1], scatter[i][2]],
          gate = [-2.1, -0.9 + scatter[i][1] * 0.15, scatter[i][2] * 0.3],
          door = [1.8, -0.6 + scatter[i][1] * 0.15, scatter[i][2] * 0.3],
          // inside the cell: sugar goes to a mitochondrion, amino acids go to the builder and join in a new order
          goal = dal ? [2.2 + order[i] * 0.15, 0.35 + 0.2 * Math.sin(order[i] * 1.2), 0.4] : [2.9, -0.5, 0.2],
          wob = t ? 0.04 * Math.sin(t * 2 + i * 2.1) : 0;
        v.set(...chain).lerp(new T.Vector3(...loose), k(cut));
        v.lerp(new T.Vector3(...gate), k(cross));
        if (ride > 0)
          v.set(
            food2Mix(-2.1, 1.8, k(ride)),
            gate[1] - 0.45 * Math.sin(k(ride) * Math.PI) + 0.3 * k(ride),
            gate[2],
          ).lerp(new T.Vector3(...door), k(ride) > 0.98 ? 1 : 0);
        v.lerp(new T.Vector3(...goal), k(enter));
        const used = !dal && k(enter) > 0.97;
        if (used) made++;
        beads.put(i, v.x + wob, v.y + wob, v.z, used ? 0 : 0.16, dal ? AMINO[i % 4] : 0xf2c14e);
      }
      // fibre stays in the gut, where gut microbes eat it
      for (let i = 0; i < 6; i++) beads.put(N + i, -3.3 + 0.2 * Math.sin(i * 2), -1.2 - i * 0.14, 0.3, 0.09, 0x4d9a4a);
      for (let i = 0; i < 5; i++)
        beads.put(N + 6 + i, -3 + 0.55 * Math.cos(i * 1.4), -1.5 + 0.45 * Math.sin(i * 1.4), 0.5, 0.07, 0xb9a6e8);
      beads.done();
      for (let i = 0; i < 24; i++)
        sparks.put(
          i,
          v.set(
            2.9 + Math.cos(i * 2.4) * (0.5 + ((i * 0.13 + (t || 0) * 0.3) % 1) * 0.8),
            -0.5 + Math.sin(i * 2.4) * (0.5 + ((i * 0.13 + (t || 0) * 0.3) % 1) * 0.8),
            0.3,
          ),
        );
      sparks.show(made * 2);
      partName.userData.set(dal ? "Builder" : "Mitochondrion");
      partName.position.set(dal ? 3 : 2.9, dal ? 1.2 : -1.5, 0);
      const food = dal ? "dal" : "chapati",
        block = dal ? "amino acids" : "sugar blocks";
      S.say(
        p < 8
          ? `A bite of ${food}. ${dal ? "Protein is a long chain of building blocks called amino acids, of about 20 kinds (four colours here)." : "Starch is a long chain of sugar blocks."} (A simple path: real digestion has many more steps.)`
          : p < 30
            ? `In the gut the chain is cut into single ${block}. The green fibre cannot be cut by you: the purple gut microbes eat the fibre.`
            : p < 48
              ? `The single ${block} are small enough to pass through the gut wall into the blood.`
              : p < 76
                ? `The blood carries the ${block} past your cells. You have about 30 trillion cells, and every one needs food.`
                : dal
                  ? "Inside the cell a builder joins the amino acids again, in a new order. The dal's protein has become your own protein."
                  : "Inside the cell, mitochondria take the sugar apart with oxygen. Energy is set free (yellow sparks). Carbon dioxide and water are left over.",
      );
    };
    const slider = S.slider("Follow the food", [0, 100, 30, 1], "", (x) => (p = x));
    S.buttons(JOURNEY_STOPS.map(([at, name]) => [name, () => slider.set(at)]));
    S.toggle("Dal (protein) instead", false, (on) => (dal = on));
    S.frame((dt, t) => draw(S.calm ? 0 : t));
  },
};

const POT_CELL = 1.5; // one square of the heat grid, in centimetres
const POT_ROOM = 30; // the kitchen air, °C
// how warm each square of a slice of food is after some hours: heat moves between touching squares, and leaves only at
// the edges (a simple model: real food also loses steam, and thin dal stirs itself)
function potCool(cols, rows, hours, lid, stir) {
  let g = Array.from({ length: rows }, () => new Float32Array(cols).fill(90));
  const R = 0.187, // share of the difference that moves in one step of 5 minutes (rice is about as slow as water)
    edge = 0.12,
    steps = Math.round(hours * 12);
  for (let s = 1; s <= steps; s++) {
    const n = g.map((r) => r.slice());
    for (let y = 0; y < rows; y++)
      for (let x = 0; x < cols; x++) {
        let d = 0;
        for (const [dx, dy] of [
          [1, 0],
          [-1, 0],
          [0, 1],
          [0, -1],
        ]) {
          const row = g[y + dy];
          if (row && row[x + dx] !== undefined) d += R * (row[x + dx] - g[y][x]);
          else d += edge * (dy === -1 && lid ? 0.3 : 1) * (POT_ROOM - g[y][x]); // row 0 is the top
        }
        n[y][x] = g[y][x] + d;
      }
    g = n;
    if (stir && s % 4 === 0) {
      const mean = g.reduce((a, r) => a + r.reduce((b, v) => b + v, 0), 0) / (cols * rows);
      g.forEach((r) => r.fill(mean));
    }
  }
  return g;
}
SIMS["big-hot-pot"] = {
  title: "Why a big pot of food stays hot in the middle",
  run(S) {
    const { T, scene } = S,
      U = POT_CELL / 10, // one square in the picture (1 unit is 10 cm)
      POT_COLS = 20,
      TRAY = [28, 3],
      BASE = -2.2,
      cells = food2Bits(S, POT_COLS * 20 + TRAY[0] * TRAY[1], new T.BoxGeometry(1, 1, 5), new T.MeshBasicMaterial()),
      steel = lifeMat(T, 0x9aa3ad, 1, { metalness: 0.5, roughness: 0.4 }),
      wallL = lifeMesh(T, new T.BoxGeometry(0.08, 1, 0.9), steel, [-4.05, 0, 0]),
      wallR = lifeMesh(T, new T.BoxGeometry(0.08, 1, 0.9), steel, [-0.95, 0, 0]),
      lidPot = lifeMesh(T, new T.BoxGeometry(3.3, 0.08, 0.9), steel, [-2.5, 0, 0]),
      lidTray = lifeMesh(T, new T.BoxGeometry(4.4, 0.08, 0.9), steel, [2.3, BASE + 0.6, 0]),
      potText = mechText(S, [-2.5, 0, 0], 0.011, 2),
      trayText = mechText(S, [2.3, BASE + 1.5, 0], 0.011, 2),
      col = new T.Color();
    food2View(S, [0.2, -0.9, 10.4], [6, 16]);
    scene.add(
      wallL,
      wallR,
      lidPot,
      lidTray,
      lifeMesh(T, new T.BoxGeometry(3.18, 0.08, 0.9), steel, [-2.5, BASE - 0.04, 0]),
      lifeMesh(T, new T.BoxGeometry(4.4, 0.08, 0.9), steel, [2.3, BASE - 0.04, 0]),
      lifeMesh(T, new T.BoxGeometry(0.08, 0.6, 0.9), steel, [0.16, BASE + 0.3, 0]),
      lifeMesh(T, new T.BoxGeometry(0.08, 0.6, 0.9), steel, [4.44, BASE + 0.3, 0]),
    );
    let hours = 2,
      depth = 24,
      lid = true,
      stir = false;
    const draw = () => {
      const rows = Math.round(depth / POT_CELL),
        pot = potCool(POT_COLS, rows, hours, lid, stir),
        tray = potCool(TRAY[0], TRAY[1], hours, lid, stir),
        top = BASE + rows * U;
      let i = 0;
      const paint = (grid, left) =>
        grid.forEach((r, y) =>
          r.forEach((temp, x) =>
            cells.put(
              i++,
              left + (x + 0.5) * U,
              BASE + (grid.length - y - 0.5) * U,
              0,
              U,
              heatColor(col, temp, 25, 92).getHex(),
            ),
          ),
        );
      paint(pot, -4);
      paint(tray, 0.2);
      for (; i < POT_COLS * 20 + TRAY[0] * TRAY[1]; i++) cells.put(i, 0, 0, 0, 0);
      cells.done();
      for (const w of [wallL, wallR]) {
        w.scale.y = rows * U + 0.1;
        w.position.y = BASE + (rows * U) / 2;
      }
      lidPot.position.y = top + 0.07;
      lidPot.visible = lidTray.visible = lid;
      const mid = (g) => Math.round(g[Math.floor(g.length / 2)][Math.floor(g[0].length / 2)]),
        a = mid(pot),
        b = mid(tray),
        zone = (t) => (t > 60 ? "too hot for microbes" : t > 45 ? "warm: microbes can grow" : "microbes grow fast"),
        clock = hours === 0 ? "Just cooked" : `After ${hours} hour${hours === 1 ? "" : "s"}`;
      potText.sp.position.y = top + 0.75;
      potText.set([`Deep pot, ${depth} cm`, `middle ${a} °C`]);
      trayText.set(["Shallow tray, 4.5 cm", `middle ${b} °C`]);
      S.say(
        `${clock}: the middle of the deep pot is ${a} °C (${zone(a)}) and the middle of the tray is ${b} °C${b <= POT_ROOM + 3 ? ", cool enough for the fridge" : ""}. Heat leaves only at the surface, so the middle of a deep pot stays warm for hours, and spores that lived through cooking can wake up between about 5 and 60 °C. (Red is hot, blue is cool. A simple model.)`,
      );
    };
    S.slider("Hours since cooking", [0, 10, 2, 0.5], " h", (v) => {
      hours = v;
      draw();
    });
    S.slider("Depth of the pot", [6, 30, 24, 1.5], " cm", (v) => {
      depth = v;
      draw();
    });
    S.toggle("Lid on", true, (on) => {
      lid = on;
      draw();
    });
    S.toggle("Stir every 20 minutes", false, (on) => {
      stir = on;
      draw();
    });
  },
};

SIMS["salt-pulls-water"] = {
  title: "Salt outside, water leaves the cell",
  run(S) {
    const { T, scene } = S,
      rnd = bodyRandom(3),
      W = 90, // water specks that start inside
      O = 110, // water specks outside
      water = bodyDots(S, W + O, 0x6fc3ff, 0.2),
      salt = food2Bits(S, 60, new T.BoxGeometry(1, 1, 1)),
      inside = food2Bits(S, 14, new T.SphereGeometry(1, 10, 8)),
      wall = lifeMesh(
        T,
        new T.BoxGeometry(3.5, 3.5, 2.2),
        lifeMat(T, 0x7fbf5a, 0.16, { depthWrite: false }),
        [0, 0, 0],
      ),
      wallEdges = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(3.5, 3.5, 2.2)),
        new T.LineBasicMaterial({ color: 0x9fd97a }),
      ),
      bag = lifeMesh(
        T,
        new T.SphereGeometry(1, 36, 24),
        lifeMat(T, 0xf2c14e, 0.3, { depthWrite: false, roughness: 0.4 }),
        [0, 0, 0],
      ),
      seeds = Array.from({ length: W + O + 60 + 14 }, () => [rnd() * 2 - 1, rnd() * 2 - 1, rnd() * 2 - 1]),
      p = new T.Vector3();
    food2View(S, [0, 0, 7.6], [5, 14]);
    scene.add(wall, wallEdges, bag);
    const wallName = S.label("Cell wall", [0, 2.05, 0], 0.55),
      skinName = S.label("Thin skin", [0, -2.1, 0], 0.55);
    let saltOut = 6,
      microbe = false;
    const draw = (t) => {
      // the cell holds a fixed amount of dissolved stuff (worth 3 on the slider). Water moves until both sides are as
      // strong as each other, so the water left inside is 3 / salt; a cucumber cell's wall stops the swelling
      const vol = food2Clamp(3 / Math.max(saltOut, 0.1), 0.3, microbe ? 1.15 : 1.3),
        k = Math.cbrt(vol),
        [rx, ry, rz] = microbe ? [1.9 * k, 0.9 * k, 0.9 * k] : [1.45 * k, 1.45 * k, 0.95 * k],
        stay = Math.round(W * food2Clamp(vol / 1.3)),
        jig = (i, s) => (t ? 0.07 * Math.sin(t * 3 + i * s) : 0);
      bag.scale.set(rx, ry, rz);
      wall.visible = wallEdges.visible = wallName.visible = !microbe;
      skinName.position.y = -ry - 0.45;
      skinName.userData.set(microbe ? "A microbe's skin" : "Thin skin");
      for (let i = 0; i < W + O; i++) {
        const [a, b, c] = seeds[i],
          len = Math.hypot(a, b, c) || 1;
        if (i < stay) {
          const r = Math.cbrt(Math.abs(a * b * c)) * 0.5 + 0.45;
          p.set((a / len) * rx * 0.85 * r, (b / len) * ry * 0.85 * r, (c / len) * rz * 0.85 * r);
        } else {
          // outside: in a shell round the cell
          const r = 1.25 + (Math.abs(a * 7.3) % 1) * 0.9;
          p.set((a / len) * (rx + 0.2) * r, (b / len) * (ry + 0.2) * r, (c / len) * 1.1);
          p.x = food2Clamp(p.x, -3.7, 3.7);
          p.y = food2Clamp(p.y, -2.6, 2.6);
        }
        p.x += jig(i, 1.7);
        p.y += jig(i, 2.3);
        water.put(i, p);
      }
      water.show(W + O);
      for (let i = 0; i < 60; i++) {
        const [a, b, c] = seeds[W + O + i],
          len = Math.hypot(a, b) || 1,
          r = Math.max(rx, ry) + 0.75 + Math.abs(c) * 1.3;
        salt.put(
          i,
          food2Clamp((a / len) * r * 1.25, -3.7, 3.7) + jig(i, 1.1),
          food2Clamp((b / len) * r, -2.6, 2.6) + jig(i, 1.9),
          c * 0.9,
          i < saltOut * 6 ? 0.11 : 0,
          0xffffff,
        );
      }
      salt.done();
      for (let i = 0; i < 14; i++) {
        const [a, b, c] = seeds[W + O + 60 + i];
        inside.put(i, a * rx * 0.55, b * ry * 0.55, c * rz * 0.5, 0.09, 0xb07be0);
      }
      inside.done();
      const who = microbe ? "The microbe" : "The cucumber cell";
      S.say(
        (vol > 1.05
          ? `Little salt outside: more water specks (blue) go in than come out. ${who} swells${microbe ? "." : " and presses on the stiff wall, so the cucumber is crisp."}`
          : vol > 0.9
            ? `Inside and outside are equally strong. Water specks (blue) cross the skin both ways at the same rate, so ${who.toLowerCase()} keeps the same size.`
            : `Salty outside (white grains): more water specks leave than enter, and ${who.toLowerCase()} shrinks. ${microbe ? "She cannot grow without water, so pickle keeps. But some spores and poisons survive salt." : "The inside pulls away from the wall and the slice goes limp."}`) +
          ` Nothing pulls the water: each speck jiggles at random, and the salt cannot cross the skin.`,
      );
    };
    S.slider("Salt outside", [0.5, 10, 6, 0.5], "", (v) => (saltOut = v));
    S.buttons([
      ["Cucumber cell", () => (microbe = false)],
      ["Microbe", () => (microbe = true)],
    ]);
    S.frame((dt, t) => draw(S.calm ? 0 : t));
  },
};

SIMS["two-pipes-one-throat"] = {
  title: "Two pipes in one throat",
  run(S) {
    const { T, scene } = S,
      skin = lifeMat(T, 0xc68e63),
      inside = lifeMat(T, 0x8a3b4a),
      Z = 0.32,
      V = (list) => list.map(([x, y]) => new T.Vector3(x, y, Z)),
      mouthWay = V([
        [-1.5, 0.75],
        [-0.6, 0.85],
        [0.25, 0.7],
        [0.5, 0.1],
        [0.45, -0.55],
      ]),
      foodWay = V([
        [0.45, -0.55],
        [0.75, -1.2],
        [0.8, -2.2],
        [0.8, -3.3],
      ]),
      wrongWay = V([
        [0.45, -0.55],
        [0.1, -0.95],
        [0.05, -1.35],
      ]),
      noseWay = [
        [-1.75, 1.75, Z],
        [-0.5, 1.6, Z],
        [0.4, 1.2, Z],
        [0.5, 0.1, Z],
        [0.3, -0.6, Z],
        [0.05, -1.3, Z],
        [0, -2.2, Z],
        [0, -3.3, Z],
      ],
      air = lifeFlow(S, { color: 0x8fd0ff, size: 0.2, pathOf: () => noseWay, max: 20, speed: 0.25 }),
      flap = new T.Group(),
      bite = lifeMesh(
        T,
        new T.SphereGeometry(1, 20, 14),
        new T.MeshBasicMaterial({ color: 0xe8b45a, depthTest: false, transparent: true }),
        [0, 0, Z],
      ),
      at = new T.Vector3();
    food2View(S, [0, -0.1, 10.4], [5, 15]);
    bite.renderOrder = 6;
    flap.add(lifeMesh(T, new T.BoxGeometry(0.12, 0.62, 0.3), lifeMat(T, 0xf2d06b), [0, 0.31, 0]));
    flap.position.set(-0.2, -0.72, Z);
    scene.add(
      lifeMesh(T, new T.SphereGeometry(2.1, 40, 28), skin, [0, 1.3, -0.2], [1, 1.08, 0.12]),
      lifeMesh(T, new T.BoxGeometry(1.9, 3.2, 0.25), skin, [0.35, -1.9, -0.2]),
      lifeMesh(T, new T.ConeGeometry(0.35, 0.7, 16), skin, [-2.1, 1.45, -0.2], [1, 1, 0.3]),
      lifeMesh(T, new T.SphereGeometry(0.13, 14, 10), lifeMat(T, 0x1c1612), [-1.35, 2.35, 0.1]),
      // the mouth, the space behind the nose and the throat, cut open
      lifeMesh(T, new T.SphereGeometry(1, 28, 18), inside, [-0.65, 0.75, 0], [1.05, 0.42, 0.1]),
      lifeMesh(T, new T.SphereGeometry(1, 28, 18), inside, [-0.6, 1.65, 0], [1.2, 0.2, 0.1]),
      lifeMesh(T, new T.SphereGeometry(1, 28, 18), inside, [0.45, 0.5, 0], [0.32, 1.3, 0.1]),
      lifeMesh(T, new T.SphereGeometry(1, 24, 16), lifeMat(T, 0xe9828f), [-0.8, 0.5, 0.1], [0.8, 0.22, 0.1]),
      bodyTube(
        T,
        [
          [0.5, -0.6, 0],
          [0.78, -1.3, 0],
          [0.8, -3.4, 0],
        ],
        0.24,
        lifeMat(T, 0xe9828f, 0.75),
      ),
      bodyTube(
        T,
        [
          [0.05, -0.85, 0],
          [0, -2, 0],
          [0, -3.4, 0],
        ],
        0.3,
        lifeMat(T, 0x7fb6e8, 0.75),
      ),
      flap,
      bite,
    );
    S.label("Food pipe", [2.3, -2.6, Z], 0.6);
    S.label("Windpipe", [-1.6, -2.6, Z], 0.6);
    S.label("Flap", [-1.1, -0.75, Z], 0.55);
    S.label("Nose", [-2.9, 1.9, Z], 0.5);
    let p = 20,
      laugh = false,
      grape = false;
    const draw = (t) => {
      const shut = laugh ? 0 : food2Span(p, 30, 42) * (1 - food2Span(p, 80, 92)),
        wrong = laugh && p > 45,
        u = food2Span(p, 0, 45),
        down = food2Span(p, 45, 100);
      flap.rotation.z = (-Math.PI / 2) * shut;
      bodyAlong(at, mouthWay, u);
      if (p > 45) bodyAlong(at, wrong ? wrongWay : foodWay, wrong ? Math.min(1, down * 2.5) : down);
      bite.position.copy(at);
      bite.scale.setScalar(grape ? 0.27 : 0.17);
      bite.material.color.setHex(grape ? 0x7fae3c : 0xe8b45a);
      air.count(shut > 0.5 || (wrong && grape) ? 0 : 20);
      air.place(t);
      S.say(
        wrong
          ? `The flap was open, because you cannot laugh and swallow together. The ${grape ? "whole grape" : "bite"} went down the windpipe, the wrong way. ${grape ? "A whole grape is about as wide as a small child's windpipe and can block the air. Call a grown-up at once." : "A cough blows the bite back out. If the coughing does not stop, call a grown-up."}`
          : shut > 0.5
            ? "Swallow! The flap folds down over the windpipe, so the food slides past into the food pipe. For this moment you cannot breathe (the blue air dots stop)."
            : p < 30
              ? `Air (blue dots) goes down the windpipe at the front to the lungs. Food must go down the food pipe behind. They share one throat.${grape ? " This grape was not chewed or cut." : ""}`
              : "The food is going down the food pipe to the stomach. The flap is up again, and you can breathe.",
      );
    };
    S.slider("Swallow", [0, 100, 20, 1], "", (v) => (p = v));
    S.toggle("Laughing while eating", false, (on) => (laugh = on));
    S.toggle("A whole grape, not chewed", false, (on) => (grape = on));
    S.frame((dt, t) => draw(t));
  },
};

SIMS["cell-break-build"] = {
  title: "Inside a cell: breaking food down, building you up",
  run(S) {
    const { T, scene } = S,
      MITO = [-1.1, -0.2, 0.3],
      BUILD = [1.7, 0.1, 0.3],
      rnd = bodyRandom(9),
      wobble = (p, k) => p.map((v) => v + (rnd() - 0.5) * k),
      flow = (color, a, b, max, size = 0.2) =>
        lifeFlow(S, { color, size, max, speed: 0.22, pathOf: () => [wobble(a, 0.5), wobble(b, 0.3)] }),
      sugarIn = flow(0xf2c14e, [-4.4, 1.3, 0.3], MITO, 20, 0.3),
      oxygenIn = flow(0x8fd0ff, [-0.6, 3.1, 0.3], MITO, 20),
      wasteOut = flow(0xb8bcc6, MITO, [-3.6, -2.9, 0.3], 20),
      heatOut = flow(0xff6a3d, MITO, [2.6, 2.9, 0.3], 14),
      atp = flow(0xfff27a, MITO, BUILD, 40, 0.24),
      chain = food2Bits(S, 14, new T.SphereGeometry(1, 14, 10)),
      info = mechText(S, [0, 0, 0], 0.011, 2, true);
    food2View(S, [0, 0, 9.2], [5, 14]);
    scene.add(
      lifeMesh(
        T,
        new T.SphereGeometry(3.3, 40, 28),
        lifeMat(T, 0x8fc4f0, 0.18, { depthWrite: false }),
        [0, 0, 0],
        [1, 0.72, 0.4],
      ),
      lifeMito(T, MITO, [0, 0, 1.2], 3.2),
      lifeMesh(T, new T.SphereGeometry(0.3, 16, 12), lifeMat(T, 0x6f6bd6), BUILD),
    );
    S.label("Sugar", [-3.9, 2.0, 0], 0.55);
    S.label("Oxygen", [0.5, 3.1, 0], 0.55);
    S.label("Heat", [3.4, 2.7, 0], 0.55);
    const wasteName = S.label("Carbon dioxide + water", [-2.6, -3.1, 0], 0.55);
    S.label("Builder", [1.7, -0.65, 0], 0.55);
    S.label("ATP", [0.4, 0.55, 0], 0.55);
    let sugar = 6,
      oxygen = true;
    const draw = () => {
      const perSugar = oxygen ? 30 : 2, // with oxygen about 30 ATP are loaded for each sugar; without, only 2
        rate = (sugar * perSugar) / 300;
      sugarIn.count(sugar * 2);
      oxygenIn.count(oxygen ? sugar * 2 : 0);
      wasteOut.count(sugar * 2);
      heatOut.count(sugar * 1.4);
      atp.count(Math.ceil(rate * 40));
      wasteName.userData.set(oxygen ? "Carbon dioxide + water" : "Half-used pieces");
      for (let i = 0; i < 14; i++)
        chain.put(
          i,
          BUILD[0] + 0.3 + i * 0.16,
          BUILD[1] + 0.35 + 0.22 * Math.sin(i * 1.1),
          0.3,
          i < Math.round(rate * 14) ? 0.11 : 0,
          [0xe8608a, 0x58c46a, 0x4fa3d9, 0xb07be0][i % 4],
        );
      chain.done();
      info.set([
        `ATP from one sugar: ${oxygen ? "about 30" : "only 2"}`,
        `New protein: ${Math.round(rate * 14)} links`,
      ]);
      S.say(
        sugar === 0
          ? "No sugar is coming in, so no ATP is loaded and the builder stops. (A real cell would turn to its stores.)"
          : oxygen
            ? "The mitochondrion takes sugar apart with oxygen, in more than twenty small steps hidden here. Nothing burns: there is no flame. Some energy loads ATP, which carries it to the builder, and the rest leaves as heat that keeps you warm."
            : "Without oxygen the sugar is only partly taken apart (fermentation), so each sugar loads very little ATP and building slows. Yeast in idli batter do this and give off carbon dioxide, which makes the batter rise.",
      );
    };
    S.slider("Sugar coming in", [0, 10, 6, 1], "", (v) => {
      sugar = v;
      draw();
    });
    S.toggle("Oxygen", true, (on) => {
      oxygen = on;
      draw();
    });
    S.frame((dt, t) => [sugarIn, oxygenIn, wasteOut, heatOut, atp].forEach((f) => f.place(t)));
  },
};

const KIDNEY_BITS = [
  // name, colour, how big (the filter's holes are compared with this), size drawn, how many, how many of them the tube takes back
  ["water", 0x6fc3ff, 1, 0.07, 30, 29],
  ["salt", 0xffffff, 2, 0.08, 10, 9],
  ["sugar", 0xf2c14e, 3, 0.1, 8, 8],
  ["urea", 0x58c46a, 2, 0.09, 8, 0],
  ["protein", 0xb07be0, 7, 0.17, 5, 0],
  ["blood cells", 0xe8362e, 9, 0.24, 5, 0],
];
SIMS["kidney-filter"] = {
  title: "The kidney: filter first, then take back",
  run(S) {
    const { T, scene } = S,
      V = (list) => list.map(([x, y]) => new T.Vector3(x, y, 0)),
      IN = [
        [-4.3, 2.5],
        [-3.2, 1.9],
        [-2.4, 1.2],
      ],
      BALL = [
        [-2.4, 1.2],
        [-2.0, 0.7],
        [-2.5, 0.5],
        [-2.2, 1.0],
        [-1.8, 1.5],
      ],
      OUT = [
        [-1.8, 1.5],
        [-0.6, 1.3],
        [0.9, 1.4],
        [2.4, 1.2],
        [3.6, 0.4],
        [4.2, -0.9],
      ],
      TUBE = [
        [-2.2, 0.3],
        [-1.4, -0.1],
        [-0.4, 0.15],
        [0.8, 0.3],
        [2.0, 0.1],
        [2.8, -0.8],
        [2.2, -1.9],
        [0.6, -2.3],
        [-1.0, -2.5],
      ],
      stay = V([...IN, ...BALL, ...OUT]),
      leave = V([...IN, ...BALL.slice(0, 3), ...TUBE]),
      back = V([...IN, ...BALL.slice(0, 3), ...TUBE.slice(0, 4), [0.9, 1.4], ...OUT.slice(3)]),
      total = KIDNEY_BITS.reduce((n, b) => n + b[4], 0),
      bits = food2Bits(S, total, new T.SphereGeometry(1, 12, 8), new T.MeshBasicMaterial({ depthTest: false })),
      info = mechText(S, [-2.9, -1.75, 0], 0.011, 3),
      vessel = lifeMat(T, 0xd8343a, 0.3, { depthWrite: false }),
      tube3 = (pts, r, mat) =>
        bodyTube(
          T,
          pts.map(([x, y]) => [x, y, 0]),
          r,
          mat,
        ),
      at = new T.Vector3();
    food2View(S, [0, 0, 9.4], [5, 15]);
    bits.mesh.renderOrder = 4;
    scene.add(
      tube3(IN, 0.3, vessel),
      tube3(OUT, 0.3, vessel),
      lifeMesh(T, new T.SphereGeometry(0.62, 24, 16), vessel, [-2.2, 1.0, 0]),
      lifeMesh(
        T,
        new T.SphereGeometry(0.95, 28, 14, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2),
        lifeMat(T, 0xf2d98a, 0.4, { side: T.DoubleSide, depthWrite: false }),
        [-2.2, 1.0, 0],
        [1, 1, 0.8],
      ),
      tube3(TUBE, 0.3, lifeMat(T, 0xf2d98a, 0.32, { depthWrite: false })),
    );
    S.label("Blood in", [-3.3, 2.95, 0], 0.5);
    S.label("Filter", [-3.5, 0.7, 0], 0.55);
    S.label("Clean blood out", [3.0, 2.0, 0], 0.5);
    S.label("Tube", [0.6, -0.45, 0], 0.55);
    let hole = 4,
      takeBack = 100;
    const draw = (t) => {
      let i = 0;
      const lost = [];
      for (const [name, color, size, drawn, count, kept] of KIDNEY_BITS) {
        const through = size < hole,
          taken = Math.round((kept * takeBack) / 100);
        if (through && taken < count) lost.push(name === "water" && taken >= 29 ? "a little water" : name);
        for (let k = 0; k < count; k++, i++) {
          const path = !through ? stay : k < taken ? back : leave,
            u = (((i * 0.618) % 1) + t * 0.05) % 1;
          bodyAlong(at, path, u);
          bits.put(
            i,
            at.x + 0.12 * Math.sin(i * 2.7),
            at.y + 0.12 * Math.cos(i * 1.9),
            0.1 * Math.sin(i),
            drawn,
            color,
          );
        }
      }
      bits.done();
      info.set(
        ["Leaving in the urine:", lost.slice(0, 3).join(", ") || "nothing", lost.slice(3).join(", ")].filter(Boolean),
      );
      S.say(
        (hole > 7
          ? `The holes are now so big that ${hole > 9 ? "protein and blood cells" : "protein"} slip through and are lost in the urine. A doctor's urine test looks for this sign of a hurt filter.`
          : hole <= 2
            ? "The holes are so small that only water gets through. The waste (green urea) stays in the blood."
            : takeBack < 50
              ? "The tube has stopped taking back, so water, salt and sugar (yellow) pour away with the waste. The body would dry out within hours."
              : "Step one: the filter lets small things through and keeps big ones (blood cells, protein) in the blood. Step two: the tube takes back sugar, most salt and about 99 of every 100 parts of water. Urea (green) flows out.") +
          " (One of about a million such units in each kidney, drawn very simply and not to scale.)",
      );
    };
    S.slider("Size of the filter's holes", [2, 10, 4, 1], "", (v) => (hole = v));
    S.slider("The tube takes back", [0, 100, 100, 10], "%", (v) => (takeBack = v));
    S.frame((dt, t) => draw(S.calm ? 0 : t));
  },
};

SIMS["gland-map"] = {
  title: "The glands that send messages in the blood",
  run(S) {
    const { T, scene } = S,
      body = lifeMat(T, 0xc68e63, 0.16, { depthWrite: false }),
      ghost = (geo, pos, scale) => {
        const m = lifeMesh(T, geo, body, pos, scale);
        m.userData.nopick = true;
        return m;
      },
      ball = (color, pos, scale) => lifeMesh(T, new T.SphereGeometry(1, 20, 14), lifeMat(T, color), pos, scale),
      // each gland at about its real size for a child drawn 6.5 units tall (1 cm is about 0.05); the slider makes them bigger
      glands = [
        ["pineal", "Pineal gland", 0xb07be0, [[0, 2.72, -0.3, 0.02, 0.02, 0.02]], [1.5, 3.1, 0]],
        ["hypo", "Hypothalamus", 0x4fa3d9, [[0, 2.55, 0, 0.045, 0.035, 0.04]], [-1.7, 2.75, 0]],
        ["pit", "Pituitary", 0xe8608a, [[0, 2.36, 0.12, 0.025, 0.025, 0.025]], [1.5, 2.2, 0]],
        [
          "thyroid",
          "Thyroid",
          0xf2a03d,
          [
            [-0.1, 1.42, 0.28, 0.05, 0.09, 0.04],
            [0.1, 1.42, 0.28, 0.05, 0.09, 0.04],
          ],
          [-1.5, 1.45, 0],
        ],
        [
          "adrenal",
          "Adrenal glands",
          0xffd34d,
          [
            [-0.55, 0.12, -0.25, 0.09, 0.05, 0.05],
            [0.55, 0.12, -0.25, 0.09, 0.05, 0.05],
          ],
          [1.9, 0.45, 0],
        ],
        ["pancreas", "Pancreas", 0x58c46a, [[0.12, -0.3, 0.1, 0.3, 0.07, 0.06]], [-1.8, -0.35, 0]],
        [
          "ovary",
          "Ovaries",
          0xe58fc0,
          [
            [-0.42, -1.3, 0, 0.05, 0.035, 0.035],
            [0.42, -1.3, 0, 0.05, 0.035, 0.035],
          ],
          [1.7, -1.25, 0],
        ],
        [
          "testis",
          "Testes",
          0x7fd0c8,
          [
            [-0.13, -2.05, 0.3, 0.04, 0.05, 0.04],
            [0.13, -2.05, 0.3, 0.04, 0.05, 0.04],
          ],
          [-1.5, -2.15, 0],
        ],
      ],
      JOB = {
        pineal:
          "The size of a grain of rice, deep in the brain. Makes melatonin when it gets dark, which tells the body that night has come.",
        hypo: "A part of the brain the size of an almond, where nerves and hormones meet. Sends releasing hormones down to the pituitary.",
        pit: "The size of a pea, hanging under the hypothalamus. Makes growth hormone, and hormones that tell other glands to work.",
        thyroid:
          "In the front of the neck. Makes thyroid hormone, which sets how fast cells use energy and is needed to grow.",
        adrenal:
          "One on top of each kidney. They make adrenaline in an alarm: the heart beats faster and the liver lets out sugar.",
        pancreas:
          "Behind the stomach. Parts of the pancreas make insulin, which lets cells take sugar in from the blood.",
        ovary: "Some bodies have ovaries. They make oestrogen, which brings the body's changes as a child grows up.",
        testis: "Some bodies have testes. They make testosterone, which brings the body's changes as a child grows up.",
      },
      parts = glands.map(([id, name, color, lobes, at]) => ({
        id,
        name,
        job: JOB[id],
        at,
        objs: lobes.map(([x, y, z, ...size]) => ball(color, [x, y, z], size)),
        lobes,
      }));
    food2View(S, [0, 0.1, 9.6], [3, 15]);
    S.orbit.target.set(0, 0.3, 0);
    scene.add(
      ghost(new T.SphereGeometry(0.78, 28, 20), [0, 2.6, 0], [0.9, 1.05, 1]),
      ghost(new T.CylinderGeometry(0.28, 0.32, 0.5, 16), [0, 1.6, 0]),
      ghost(new T.CapsuleGeometry(1, 1.6, 8, 24), [0, -0.3, 0], [1, 1, 0.55]),
      ghost(new T.CapsuleGeometry(0.42, 1.2, 6, 16), [-0.5, -2.7, 0]),
      ghost(new T.CapsuleGeometry(0.42, 1.2, 6, 16), [0.5, -2.7, 0]),
      // the kidneys, faint, so the adrenal glands have something to sit on
      ghost(new T.SphereGeometry(1, 16, 12), [-0.58, -0.22, -0.25], [0.2, 0.3, 0.14]),
      ghost(new T.SphereGeometry(1, 16, 12), [0.58, -0.22, -0.25], [0.2, 0.3, 0.14]),
      ...parts.flatMap((p) => p.objs),
    );
    let big = 3;
    const viewer = labelledViewer(S, parts, () =>
      big <= 1
        ? "The glands at about their real size: some are as small as a grain of rice or a pea. Each makes a hormone, a message carried in the blood. Tap a gland, or pick a name."
        : `The glands, drawn ${big} times too big so that you can find them. Each makes a hormone, a message carried in the blood. Ovaries and testes are both drawn: a body has one pair or the other.`,
    );
    S.slider("Glands drawn bigger", [1, 5, 3, 1], "×", (v) => {
      big = v;
      for (const p of parts) p.objs.forEach((o, i) => o.scale.set(...p.lobes[i].slice(3).map((s) => s * v)));
      viewer.refresh();
    });
  },
};

SIMS["body-thermostat"] = {
  title: "Hot day, cold day: the loop that keeps you warm inside",
  run(S) {
    const { T, scene } = S,
      rnd = bodyRandom(13),
      skin = lifeMat(T, 0xc68e63),
      shirt = lifeMat(T, 0x2f9c95),
      child = new T.Group(),
      limb = (len, r, mat, pos, tilt = 0) => {
        const m = lifeMesh(T, new T.CapsuleGeometry(r, len, 6, 14), mat, pos);
        m.rotation.z = tilt;
        return m;
      },
      // places on the bare skin (face, arms, legs) for drops of sweat and for goosebumps
      spots = Array.from({ length: 44 }, (_, i) => {
        const part = i % 4;
        return part === 0
          ? [(rnd() - 0.5) * 0.8, 2.25 + rnd() * 0.5, 0.52]
          : part === 1
            ? [(i % 8 < 4 ? -1 : 1) * (1.0 + rnd() * 0.25), 0.1 + rnd() * 1.1, 0.2]
            : [(i % 8 < 4 ? -1 : 1) * (0.3 + rnd() * 0.15), -2.6 + rnd() * 1.1, 0.25];
      }),
      drops = food2Bits(S, 44, new T.SphereGeometry(1, 8, 6), lifeMat(T, 0x8fd0ff, 1, { roughness: 0.2 })),
      bumps = food2Bits(S, 44, new T.ConeGeometry(0.5, 2, 6), lifeMat(T, 0x8a5a3c)),
      vapour = bodyDots(S, 44, 0xbfe6ff, 0.16),
      mist = bodyDots(S, 60, 0x6f9fd0, 0.13), // water already in the air
      info = mechText(S, [0, 0, 0], 0.011, 3, true),
      shiver = S.label("shivering", [1.9, 1.6, 0], 0.6),
      p = new T.Vector3(),
      warm = new T.Color(0xc68e63),
      flushed = new T.Color(0xdc6f55),
      pale = new T.Color(0xb49c8c);
    food2View(S, [-1.5, 0.1, 8.4], [5, 14]);
    child.add(
      lifeMesh(T, new T.SphereGeometry(0.62, 28, 20), skin, [0, 2.45, 0]),
      lifeMesh(
        T,
        new T.SphereGeometry(0.66, 28, 20, 0, Math.PI * 2, 0, Math.PI / 2.2),
        lifeMat(T, 0x1c1612),
        [0, 2.5, -0.05],
      ),
      lifeMesh(T, new T.SphereGeometry(0.07, 10, 8), lifeMat(T, 0x1c1612), [-0.22, 2.5, 0.57]),
      lifeMesh(T, new T.SphereGeometry(0.07, 10, 8), lifeMat(T, 0x1c1612), [0.22, 2.5, 0.57]),
      lifeMesh(T, new T.CapsuleGeometry(0.7, 1.2, 8, 20), shirt, [0, 0.8, 0], [1, 1, 0.6]),
      lifeMesh(T, new T.CapsuleGeometry(0.72, 0.5, 8, 20), lifeMat(T, 0x34407a), [0, -0.75, 0], [1, 1, 0.6]),
      limb(1.3, 0.17, skin, [-1.1, 0.7, 0], -0.2),
      limb(1.3, 0.17, skin, [1.1, 0.7, 0], 0.2),
      limb(1.5, 0.22, skin, [-0.36, -2.1, 0]),
      limb(1.5, 0.22, skin, [0.36, -2.1, 0]),
    );
    for (let i = 0; i < 60; i++) mist.put(i, p.set(-6 + rnd() * 9, -3 + rnd() * 6.4, -0.6 - rnd()));
    drops.mesh.removeFromParent();
    bumps.mesh.removeFromParent();
    child.add(drops.mesh, bumps.mesh);
    scene.add(child);
    let air = 40,
      damp = 30;
    const draw = (t) => {
      const hot = food2Clamp((air - 27) / 12),
        cold = food2Clamp((22 - air) / 14),
        dries = 1 - (damp / 100) * 0.92, // sweat dries slowly in damp air
        stuck = hot > 0.6 && damp > 70;
      skin.color.copy(warm).lerp(hot ? flushed : pale, (hot || cold) * 0.8);
      spots.forEach(([x, y, z], i) => {
        // a drop that cannot dry grows and slides down
        const slide = hot && t ? ((t * 0.25 * (1 - dries) + i * 0.37) % 1) * 0.5 * (1 - dries) : 0;
        drops.put(i, x, y - slide, z, i < hot * 44 ? 0.035 + 0.045 * (1 - dries) : 0);
        bumps.put(i, x, y, z - 0.02, i % 4 && i < cold * 44 ? 0.04 : 0);
        vapour.put(i, p.set(x * 1.15 + 0.1 * Math.sin(i), y + 0.25 + ((t * 0.3 + i * 0.21) % 1) * 0.9, z + 0.1));
      });
      drops.done();
      bumps.done();
      vapour.show(Math.round(hot * dries * 44));
      mist.show(Math.round(damp * 0.6));
      shiver.visible = cold > 0.35;
      child.position.x = cold > 0.35 && t ? 0.035 * Math.sin(t * 38) : 0;
      info.set(
        hot
          ? [
              "Notice: skin and blood feel hot",
              "Decide: the brain's hypothalamus",
              "Act: sweat, more blood to the skin",
            ]
          : cold
            ? ["Notice: skin feels cold", "Decide: the brain's hypothalamus", "Act: shiver, less blood to the skin"]
            : ["Notice: just right", "Decide: nothing to undo", "Act: rest"],
      );
      S.say(
        stuck
          ? "Hot and sticky, like a monsoon afternoon. The air is already full of water, so the sweat cannot dry. Sweat drips off and cools very little, and the body starts to heat up above 37 °C. Rest in the shade and drink water."
          : hot
            ? "Hot air. The skin goes redder as more blood flows near the surface, and sweat comes out. Sweat cools you only when it dries (the pale dots going up). Inside, the body stays at about 37 °C."
            : cold
              ? "Cold air. Blood stays deeper, so the skin is paler. Tiny muscles lift the hairs (goosebumps) and big muscles shiver to make heat. Inside it is still about 37 °C, but fingers and toes are cooler."
              : "Comfortable. The loop of notice, decide and act has little to undo. Nobody chooses this: it runs by itself, all day and all night.",
      );
    };
    S.slider("Air around you", [5, 45, 40, 1], " °C", (v) => (air = v));
    S.slider("Water in the air", [0, 100, 30, 5], "%", (v) => (damp = v));
    S.frame((dt, t) => draw(S.calm ? 0 : t));
  },
};

const TEETH_LOWER = [
  // place from the front, name, age the milk tooth falls (0: there is no milk tooth here), age the adult tooth comes in, width
  [1, "front tooth", 6.5, 6.5, 0.3],
  [2, "front tooth", 7.5, 7.5, 0.32],
  [3, "canine", 10, 10, 0.36],
  [4, "premolar", 10.5, 11, 0.38],
  [5, "premolar", 11.5, 11.5, 0.4],
  [6, "first molar", 0, 6, 0.56],
  [7, "second molar", 0, 12, 0.54],
];
SIMS["milk-to-adult-teeth"] = {
  title: "Two sets of teeth",
  run(S) {
    const { T, scene } = S,
      jaw = new T.Group(),
      gum = lifeMat(T, 0xe98d93, 0.35, { depthWrite: false }),
      milkMat = lifeMat(T, 0xffffff, 1, { roughness: 0.3 }),
      adultMat = lifeMat(T, 0xf0e2b8, 1, { roughness: 0.35 }),
      info = mechText(S, [0, 0, 0], 0.011, 3, true),
      tooth = (mat, w, h) => {
        const g = new T.Group(),
          root = lifeMesh(T, new T.ConeGeometry(w * 0.42, 1, 12), mat, [0, -0.5, 0]);
        root.rotation.x = Math.PI;
        const stem = new T.Group();
        stem.add(root);
        g.add(lifeMesh(T, new T.SphereGeometry(1, 18, 12), mat, [0, h / 2, 0], [w / 2, h / 2, w / 2.4]), stem);
        g.userData.root = stem;
        return g;
      },
      teeth = [];
    food2View(S, [0, -0.3, 8.6], [5, 14]);
    S.camera.position.set(0, 2.2, 6.7);
    // where a tooth stands on the curve of the jaw: the front teeth face the child, the molars are at the back
    let along = 0;
    for (const [n, name, falls, comes, w] of TEETH_LOWER) {
      const a = ((along + w / 2) / 3.1) * (Math.PI / 2);
      along += w + 0.04;
      for (const side of [-1, 1]) {
        const at = [side * 2.5 * Math.sin(a), 0, 2.1 * Math.cos(a) - 0.6],
          adult = tooth(adultMat, w, 0.62),
          milk = falls ? tooth(milkMat, w * 0.82, 0.45) : null;
        for (const t of [adult, milk]) {
          if (!t) continue;
          t.rotation.y = side * a;
          jaw.add(t);
        }
        teeth.push({ n, name, falls, comes, at, adult, milk, side });
      }
    }
    const arc = new T.CatmullRomCurve3(
      Array.from({ length: 13 }, (_, i) => {
        const a = ((i - 6) / 6) * (Math.PI / 2) * 1.04;
        return new T.Vector3(2.5 * Math.sin(a), -0.75, 2.1 * Math.cos(a) - 0.6);
      }),
    );
    const gumMesh = new T.Mesh(new T.TubeGeometry(arc, 60, 0.55, 14), gum);
    gumMesh.scale.y = 1.5;
    gumMesh.position.y = 0.4;
    jaw.add(gumMesh);
    scene.add(jaw);
    let age = 7.5,
      seeIn = true;
    const draw = (t) => {
      let milkCount = 0,
        adultCount = 0,
        loose = "";
      for (const { name, falls, comes, at, adult, milk, n } of teeth) {
        const up = food2Span(age, comes - 1.5, comes + 0.6), // the adult tooth rises from deep in the jaw
          formed = food2Span(age, comes - 6, comes - 1.5); // the crown is made first, then the root
        adult.position.set(at[0], -1.25 + 1.25 * up, at[2]);
        adult.scale.setScalar(0.45 + 0.55 * formed);
        adult.userData.root.scale.y = 0.15 + 0.85 * food2Span(age, comes - 2, comes + 2);
        adult.visible = age > comes - 7;
        if (age >= comes) adultCount++;
        if (!milk) continue;
        const gone = age >= falls,
          rootLeft = 1 - food2Span(age, falls - 2.5, falls),
          wobbly = !gone && age > falls - 0.6;
        milk.visible = !gone;
        milk.position.set(at[0], 0.12 * food2Span(age, falls - 1, falls), at[2]);
        milk.userData.root.scale.y = 0.08 + 0.72 * rootLeft;
        milk.rotation.z = wobbly ? (t ? 0.16 * Math.sin(t * 6 + n) : 0.14) : 0;
        if (!gone) milkCount++;
        if (wobbly) loose = name;
      }
      gum.opacity = seeIn ? 0.35 : 1;
      gum.transparent = seeIn;
      gum.depthWrite = !seeIn;
      jaw.scale.setScalar(0.86 + 0.14 * food2Span(age, 3, 14)); // the jaw grows, making room for bigger teeth
      info.set([`Age about ${age}`, `Milk teeth showing: ${milkCount}`, `Adult teeth showing: ${adultCount}`]);
      S.say(
        (age < 5.5
          ? "A lower jaw with its 10 white milk teeth (the upper jaw has 10 more). Look inside: the yellower adult teeth are already being made in the jaw underneath."
          : age < 12.5
            ? `${loose ? `A ${loose} is wobbling. ` : ""}An adult tooth grows up under each milk tooth. The body takes the milk tooth's root away bit by bit, so the tooth goes loose and falls. The first adult molars come in at the back at about 6, and no tooth falls out for them.`
            : "All the milk teeth have gone. This jaw now has 14 adult teeth, 28 with the upper jaw. Up to four wisdom teeth may come much later. Adult teeth are never replaced.") +
          " The ages are usual ones: every child is a year or two early or late.",
      );
    };
    S.slider("Age", [3, 14, 7.5, 0.5], " years", (v) => (age = v));
    S.toggle("See inside the jaw", true, (on) => (seeIn = on));
    S.frame((dt, t) => draw(S.calm ? 0 : t));
  },
};

const SLEEP_CYCLE = 95; // minutes in one round of the stages (about 90 in a grown-up; it is not the same for everyone)
const SLEEP_DEEP = [0.45, 0.38, 0.22, 0.1, 0, 0]; // the share of each round spent in deep sleep: most early in the night
const SLEEP_REM = [0.06, 0.14, 0.2, 0.26, 0.3, 0.32]; // the share spent in REM sleep: most towards morning
const SLEEP_STAGES = ["Awake", "REM", "Light", "Deep"];
// the stage of sleep so many minutes after falling asleep: 0 awake, 1 REM (dreaming) sleep, 2 light sleep, 3 deep sleep
function sleepStage(min) {
  const c = Math.floor(min / SLEEP_CYCLE),
    x = (min % SLEEP_CYCLE) / SLEEP_CYCLE;
  if (min <= 0 || c >= 6) return 0;
  if (x > 1 - SLEEP_REM[c]) return 1;
  return x > 0.18 && x < 0.18 + SLEEP_DEEP[c] ? 3 : 2;
}
SIMS["one-night-of-sleep"] = {
  title: "One night of sleep, round and round",
  run(S) {
    const { T, scene } = S,
      board = food2Board(S, [0, 1.25, 0], [8.4, 3.6], 640),
      { g, W, H } = board,
      blanket = lifeMesh(T, new T.CapsuleGeometry(0.62, 2.6, 8, 20), lifeMat(T, 0x4f6fd0), [0.5, -2.05, 0.1]),
      eyes = [-0.14, 0.14].map((y) =>
        lifeMesh(T, new T.SphereGeometry(0.07, 10, 8), lifeMat(T, 0x1c1612), [-2.05 + y, -1.62, 0.5], [1.5, 0.4, 0.6]),
      ),
      COLORS = ["#ffd34d", "#e8608a", "#6fc3ff", "#7b83e8"];
    food2View(S, [0, 0.1, 9.4], [5, 14]);
    blanket.rotation.z = Math.PI / 2;
    scene.add(
      blanket,
      ...eyes,
      lifeMesh(T, new T.BoxGeometry(6.2, 0.4, 2), lifeMat(T, 0x8a5a3c), [0, -2.85, 0]),
      lifeMesh(T, new T.BoxGeometry(1.5, 0.3, 1.6), lifeMat(T, 0xf2efe6), [-2.1, -2.5, 0]),
      lifeMesh(T, new T.SphereGeometry(0.52, 24, 16), lifeMat(T, 0xc68e63), [-2.05, -1.95, 0.1]),
      lifeMesh(
        T,
        new T.SphereGeometry(0.56, 24, 16, 0, Math.PI * 2, 0, Math.PI / 2),
        lifeMat(T, 0x1c1612),
        [-2.15, -1.92, 0],
      ),
    );
    let hours = 0.8,
      play = false;
    const X0 = 96,
      rowY = (s) => 40 + s * 46,
      xOf = (h) => X0 + (h / 10) * (W - X0 - 34);
    const draw = (t) => {
      const st = sleepStage(hours * 60);
      g.clearRect(0, 0, W, H);
      g.fillStyle = "rgba(8,14,32,.72)";
      g.fillRect(0, 0, W, H);
      g.font = "600 21px sans-serif";
      g.textBaseline = "middle";
      SLEEP_STAGES.forEach((name, s) => {
        g.fillStyle = COLORS[s];
        g.textAlign = "left";
        g.fillText(name, 8, rowY(s));
      });
      // the night as steps: each short piece of five minutes is drawn at the height of its stage
      for (let m = 0; m < 600; m += 5) {
        const s = sleepStage(m + 2.5);
        g.fillStyle = COLORS[s];
        g.fillRect(xOf(m / 60), rowY(s) - 5, (W - X0 - 34) / 120 + 1, 10);
      }
      g.fillStyle = "#fff";
      g.fillRect(xOf(hours) - 2, 14, 4, 190);
      g.textAlign = "center";
      for (let h = 0; h <= 10; h += 2) g.fillText(`${h} h`, xOf(h), 218);
      // brain waves now: big and slow in deep sleep, small and quick when awake or in REM sleep
      const [size, quick] = [
        [5, 0.5],
        [6, 0.42],
        [11, 0.22],
        [22, 0.07],
      ][st];
      g.strokeStyle = COLORS[st];
      g.lineWidth = 3;
      g.beginPath();
      for (let x = X0; x < W - 12; x += 2)
        g.lineTo(x, 252 + size * Math.sin(x * quick + t * 3) * (0.7 + 0.3 * Math.sin(x * quick * 0.37)));
      g.stroke();
      g.fillStyle = "#fff";
      g.textAlign = "left";
      g.fillText("Brain", 8, 244);
      g.fillText("waves", 8, 264);
      board.done();
      // the chest rises and falls: slowest in deep sleep. In REM sleep the eyes dart under the lids
      const breath = [0.9, 1, 0.75, 0.55][st];
      blanket.scale.x = 1 + (t ? 0.045 * Math.sin(t * 2.2 * breath) : 0);
      eyes.forEach((e, i) => {
        e.position.x = -2.05 + (i ? 0.16 : -0.16) + (st === 1 && t ? 0.05 * Math.sin(t * 11) * Math.sin(t * 2.3) : 0);
        e.scale.y = st === 0 ? 1 : 0.4;
      });
      S.say(
        [
          hours > 0
            ? "Morning: awake after about six rounds. The last dream may still be there for a minute."
            : "Still awake. Slide the hours to follow the night.",
          "REM sleep: the eyes dart under the lids and the brain is as busy as in the day. Most vivid dreams come now. The big muscles cannot move.",
          "Light sleep: small, quick brain waves. A quiet voice can wake the sleeper.",
          "Deep sleep: big, slow brain waves, slow breath and slow heartbeat. It is hard to wake up now. Most deep sleep comes early in the night.",
        ][st] +
          " One round takes about 90 minutes in a grown-up. Every night and every sleeper is a little different from this drawing.",
      );
    };
    const slider = S.slider("Hours since falling asleep", [0, 10, 0.8, 0.05], " h", (v) => (hours = v));
    S.buttons([
      [
        "▶ Play the night",
        (bt) => {
          if (S.calm) return slider.set(hours >= 10 ? 0 : Math.min(10, hours + 0.5));
          play = !play;
          bt.textContent = play ? "⏸ Pause" : "▶ Play the night";
        },
      ],
    ]);
    S.frame((dt, t) => {
      if (play) slider.set(hours >= 10 ? 0 : Math.min(10, hours + dt * 0.4));
      draw(S.calm ? 0 : t);
    });
  },
};

SIMS["arm-muscle-pair"] = {
  title: "Two muscles that take turns: bend and straighten",
  run(S) {
    const { T, scene } = S,
      bone = lifeMat(T, 0xf2ead8),
      ELBOW = [0, -0.9],
      FORE = 2.3,
      upper = food2Rod(T, [0, 2.3, 0], [0, -0.9, 0], 0.15, bone),
      fore = new T.Group(),
      muscles = [0, 1].map(() =>
        lifeMesh(T, new T.SphereGeometry(1, 28, 18), lifeMat(T, 0xd8343a, 1, { roughness: 0.5 }), [0, 0, 0]),
      ),
      // the tough cord (tendon) that ties each muscle to the bone it pulls
      cords = [0, 1].map(() =>
        lifeMesh(T, new T.CylinderGeometry(0.045, 0.045, 1, 8), lifeMat(T, 0xfaf6ea), [0, 0, 0]),
      ),
      names = [S.label("Biceps", [2.3, 1.2, 0], 0.6), S.label("Triceps", [-2.4, 1.2, 0], 0.6)],
      strong = new T.Color(0xd8343a),
      soft = new T.Color(0xeeb0a8);
    food2View(S, [0.4, -0.1, 9.4], [5, 14]);
    fore.add(
      food2Rod(T, [0, 0.4, 0], [0, -FORE, 0], 0.13, bone),
      lifeMesh(T, new T.SphereGeometry(0.34, 20, 14), lifeMat(T, 0xc68e63), [0, -FORE - 0.3, 0], [0.8, 1.2, 0.6]),
    );
    fore.position.set(ELBOW[0], ELBOW[1], 0);
    scene.add(
      upper,
      fore,
      ...muscles,
      ...cords,
      lifeMesh(T, new T.SphereGeometry(0.4, 20, 14), bone, [0, 2.4, 0]),
      lifeMesh(T, new T.SphereGeometry(0.2, 16, 12), bone, [0, -0.9, 0]),
    );
    S.label("Shoulder", [0, 3.15, 0], 0.5);
    S.label("Elbow", [-1.3, -1.25, 0], 0.5);
    let bend = 40,
      bending = true,
      going = 0;
    const draw = () => {
      const a = (bend * Math.PI) / 180,
        dir = [Math.sin(a), -Math.cos(a)],
        // the biceps runs from the shoulder to the forearm bone just past the elbow; the triceps to the tip of the elbow behind it
        ends = [
          [0.34, 2.1, ELBOW[0] + dir[0] * 0.75, ELBOW[1] + dir[1] * 0.75],
          [-0.34, 2.1, ELBOW[0] - dir[0] * 0.4, ELBOW[1] - dir[1] * 0.4],
        ];
      fore.rotation.z = a;
      ends.forEach(([x1, y1, x2, y2], i) => {
        const m = muscles[i],
          // a bent elbow: the biceps is bunched up short and the triceps is stretched long (and the other way round)
          share = i ? 0.58 + (0.32 * bend) / 140 : 0.9 - (0.3 * bend) / 140,
          len = Math.hypot(x2 - x1, y2 - y1),
          belly = len * share,
          fat = 0.62 / Math.sqrt(belly), // the same amount of muscle: shorter means fatter
          ux = (x2 - x1) / len,
          uy = (y2 - y1) / len,
          turn = Math.atan2(uy, ux) - Math.PI / 2,
          works = bending === !i;
        m.position.set(x1 + (ux * belly) / 2, y1 + (uy * belly) / 2, 0);
        m.rotation.z = turn;
        m.scale.set(fat, belly / 2, fat * 0.9);
        m.material.color.copy(works ? strong : soft);
        cords[i].position.set(x1 + ux * (belly + len) * 0.5, y1 + uy * (belly + len) * 0.5, 0);
        cords[i].rotation.z = turn;
        cords[i].scale.y = Math.max(0.01, len - belly * 0.9);
        names[i].userData.set(`${i ? "Triceps" : "Biceps"}: ${works ? "pulling" : "relaxed"}`);
      });
      S.say(
        (bending
          ? "The biceps at the front is pulling (dark red). It gets shorter and fatter and pulls the forearm up, as when you lift a school bag. The triceps behind relaxes and is stretched long."
          : "The triceps at the back is pulling (dark red). It gets shorter and pulls the tip of the elbow, so the arm straightens, as when you push a door. The biceps relaxes and is stretched long.") +
          " A muscle can only pull, never push. That is why muscles work in pairs.",
      );
    };
    const slider = S.slider("Bend the elbow", [0, 140, 40, 1], "°", (v) => {
      if (v !== bend) bending = v > bend;
      bend = v;
      draw();
    });
    S.buttons([
      ["Lift a bag (bend)", () => (S.calm ? slider.set(140) : (going = 1))],
      ["Push a door (straighten)", () => (S.calm ? slider.set(0) : (going = -1))],
    ]);
    S.frame((dt) => {
      if (!going) return;
      slider.set(food2Clamp(bend + going * dt * 90, 0, 140));
      if (bend <= 0 || bend >= 140) going = 0;
    });
  },
};

SIMS["soap-lifts-oil"] = {
  title: "How soap lifts oily dirt off your skin",
  run(S) {
    const { T, scene } = S,
      rnd = bodyRandom(17),
      N = 40,
      FULL = 26, // soap molecules needed to cover the drop of oil
      up = new T.Vector3(0, 1, 0),
      oil = lifeMesh(T, new T.SphereGeometry(1, 32, 22), lifeMat(T, 0xf2c14e, 0.85, { roughness: 0.3 }), [0, 0, 0]),
      headMat = lifeMat(T, 0x4fa3d9),
      tailMat = lifeMat(T, 0xf7e7a0),
      soap = Array.from({ length: N }, (_, i) => {
        const g = new T.Group(),
          a = i * 2.39996, // spread evenly round a ball
          y = 1 - (2 * (i % FULL) + 1) / FULL;
        g.add(
          lifeMesh(T, new T.SphereGeometry(0.11, 12, 8), headMat, [0, 0.12, 0]),
          food2Rod(T, [0, 0.05, 0], [0, -0.42, 0], 0.035, tailMat),
        );
        g.userData = {
          round: new T.Vector3(Math.cos(a) * Math.sqrt(1 - y * y), y, Math.sin(a) * Math.sqrt(1 - y * y)),
          free: new T.Vector3((rnd() - 0.5) * 7.4, -0.6 + rnd() * 3.2, (rnd() - 0.5) * 2),
          turn: new T.Vector3(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).normalize(),
        };
        scene.add(g);
        return g;
      }),
      germs = [0.5, 1.9, 3.4, 4.6].map((a) => {
        const m = lifeMesh(T, new T.CapsuleGeometry(0.07, 0.2, 4, 8), lifeMat(T, 0x4d9a4a), [0, 0, 0]);
        m.userData.dir = new T.Vector3(Math.cos(a) * 0.75, 0.25, Math.sin(a) * 0.6).normalize();
        m.rotation.z = a;
        return m;
      }),
      d = new T.Vector3();
    food2View(S, [0, 0, 8.8], [5, 14]);
    scene.add(
      oil,
      ...germs,
      lifeMesh(T, new T.BoxGeometry(8.4, 0.6, 3), lifeMat(T, 0xc68e63), [0, -2.5, 0]),
      lifeMesh(T, new T.BoxGeometry(8.4, 4.6, 3), lifeMat(T, 0x6fc3ff, 0.1, { depthWrite: false }), [0, 0.1, 0]),
    );
    S.label("Skin", [-3.2, -2.5, 1.5], 0.55);
    S.label("Water", [-3.1, 2.1, 1.5], 0.55);
    const oilName = S.label("Oily dirt with germs", [0, -1.1, 1.5], 0.55);
    let count = 10,
      rub = 0;
    const draw = (t) => {
      const cover = food2Clamp(count / FULL),
        lift = cover >= 1 ? rub / 100 : 0,
        // on the skin the drop lies flat; lifted, it is pulled into a ball
        size = [food2Mix(1.7, 0.95, lift), food2Mix(0.55, 0.95, lift), food2Mix(1.2, 0.95, lift)],
        at = [lift * 1.6, food2Mix(-1.9, 0.5, lift) + (t && lift ? 0.08 * Math.sin(t * 1.5) : 0), 0];
      oil.position.set(...at);
      oil.scale.set(...size);
      oilName.position.set(at[0], at[1] + size[1] + 0.75, 1.5);
      oilName.userData.set(lift > 0.5 ? "A ball of oil wrapped in soap" : "Oily dirt with germs");
      germs.forEach((m) =>
        m.position.set(
          at[0] + m.userData.dir.x * size[0],
          at[1] + m.userData.dir.y * size[1],
          m.userData.dir.z * size[2],
        ),
      );
      soap.forEach((g, i) => {
        const { round, free, turn } = g.userData;
        g.visible = i < count;
        if (i < Math.min(count, FULL)) {
          // tail in the oil, head in the water. While the drop sits on the skin, soap can only reach its top
          d.copy(round);
          d.y = food2Mix(Math.abs(d.y) * 0.8 + 0.2, d.y, lift);
          d.normalize();
          g.position.set(at[0] + d.x * size[0], at[1] + d.y * size[1], d.z * size[2]);
          g.quaternion.setFromUnitVectors(up, d);
        } else {
          g.position.copy(free);
          if (t) g.position.y += 0.1 * Math.sin(t + i);
          g.quaternion.setFromUnitVectors(up, turn);
        }
      });
      S.say(
        (count === 0
          ? "Plain water runs over the oily dirt and leaves it on the skin, germs and all. Oil and water do not mix. Add soap."
          : lift > 0.5
            ? "Soap now wraps the oil all round, with every head facing the water. The water carries the little ball away, and the germs go with it. Such a ball is called a micelle."
            : cover >= 1
              ? "The top of the oil is covered with soap. Now rub and rinse, so that soap can get underneath."
              : "A soap molecule has two ends. The pale tail sticks into oil. The blue head stays in water. Add more soap to cover the oil.") +
          " Real molecules are far too small to see: millions would cover one speck of dirt.",
      );
    };
    S.slider("Soap", [0, 40, 10, 1], "", (v) => (count = v));
    S.slider("Rub and rinse", [0, 100, 0, 1], "%", (v) => (rub = v));
    S.frame((dt, t) => draw(S.calm ? 0 : t));
  },
};
