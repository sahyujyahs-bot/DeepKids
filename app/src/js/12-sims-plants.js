/* 3D scenes about plants and seeds (list: app/content/3d_sims/MASTER.md, batch 8). Engine and the way a scene is written: 12-sim-engine.js.
   Shared here: plantFlower (a flower built from a few settings, in named parts). */

const PLANT_GREEN = 0x4c9a3a;
const PLANT_ROOT = 0xe7d3a8;

const plantNoPick = (obj, on) => obj.traverse((m) => m.isMesh && (m.userData.nopick = on));

// A flower from a few settings. Its middle is at the origin and it opens upward (y). Parts, each its own group so a viewer
// can name them: sepals, petals, stamens (filaments, anthers, pollen), stigma, style, ovary (with ovules inside).
// Returns { group, sepals, petals, stamens, stigma, style, ovary, ovules, mats, open(k), cut(on), top (height of the stigma) }.
// open(k): 0 a bud, 1 wide open. cut(on): the front half of the flower is taken away, so the inside shows.
function plantFlower(T, { petalColor = 0xd8274b, petals = 5, stamens = 8, styleH = 1.35 } = {}) {
  const mats = {
      sepal: lifeMat(T, PLANT_GREEN),
      petal: lifeMat(T, petalColor, 1, { side: T.DoubleSide }),
      filament: lifeMat(T, 0xf6e6a8),
      anther: lifeMat(T, 0xf2b705),
      pollen: lifeMat(T, 0xffe45c),
      stigma: lifeMat(T, 0xe0589a),
      style: lifeMat(T, 0xb7d98a, 0.5),
      ovary: lifeMat(T, 0x8cc063, 0.55, { side: T.DoubleSide }),
      ovule: lifeMat(T, 0xf3ecd2),
    },
    group = new T.Group(),
    [sepals, petalG, stamenG, stigma, style, ovary, ovules] = Array.from({ length: 7 }, () => new T.Group()),
    sphere = new T.SphereGeometry(1, 20, 12),
    front = [], // things in the front half of the flower: gone when it is cut
    flexes = []; // the leaning pieces, set by open()
  const around = (n, off, make, list) =>
    Array.from({ length: n }, (_, i) => {
      const a = off + (i * 2 * Math.PI) / n,
        piv = new T.Group();
      piv.rotation.y = a;
      make(piv);
      list.add(piv);
      if (-Math.sin(a) > 0.05) front.push(piv); // z = -sin(a) is the front
      return piv;
    });
  // sepals: small green leaves under the petals
  around(
    5,
    0.3,
    (piv) => {
      const lean = new T.Group();
      lean.position.set(0.1, 0, 0);
      lean.add(lifeMesh(T, sphere, mats.sepal, [0, 0.25, 0], [0.025, 0.28, 0.15]));
      piv.add(lean);
      flexes.push([lean, 1.5, 0.7]);
    },
    sepals,
  );
  // petals: coloured, leaning out more as the flower opens
  around(
    petals,
    0.1,
    (piv) => {
      const lean = new T.Group();
      lean.position.set(0.1, 0.1, 0);
      lean.add(lifeMesh(T, sphere, mats.petal, [0, 0.5, 0], [0.025, 0.5, 0.36]));
      piv.add(lean);
      flexes.push([lean, 0.3, 0.9]);
    },
    petalG,
  );
  // stamens: a thin stalk (filament) with a pollen bag (anther) on top, dusted with pollen
  around(
    stamens,
    0.2,
    (piv) => {
      const h = 0.55 + 0.16 * Math.sin(piv.rotation.y * 3);
      piv.add(lifeMesh(T, new T.CylinderGeometry(0.02, 0.02, h, 8), mats.filament, [0.15, 0.25 + h / 2, 0]));
      piv.add(lifeMesh(T, sphere, mats.anther, [0.15, 0.25 + h, 0], [0.085, 0.06, 0.06]));
      for (const k of [-1, 0, 1])
        piv.add(lifeMesh(T, sphere, mats.pollen, [0.15 + k * 0.05, 0.25 + h + 0.065, k * 0.03], [0.026, 0.026, 0.026]));
    },
    stamenG,
  );
  // carpel: the stigma on top (sticky), the style (a tube), the ovary (a hollow bag) with ovules inside
  stigma.add(lifeMesh(T, sphere, mats.stigma, [0, styleH + 0.08, 0], [0.11, 0.09, 0.11]));
  style.add(lifeMesh(T, new T.CylinderGeometry(0.035, 0.05, styleH - 0.3, 10), mats.style, [0, (styleH + 0.3) / 2, 0]));
  ovary.position.set(0, 0.2, 0);
  const whole = lifeMesh(T, sphere, mats.ovary, [0, 0, 0], [0.27, 0.27, 0.27]),
    half = lifeMesh(T, new T.SphereGeometry(0.27, 24, 16, Math.PI, Math.PI), mats.ovary, [0, 0, 0]);
  whole.userData.rank = half.userData.rank = 1;
  ovary.add(whole, half);
  half.visible = false;
  const ovuleList = [];
  for (const x of [-0.075, 0.075])
    for (const y of [-0.11, 0, 0.11]) {
      const o = lifeMesh(T, sphere, mats.ovule, [x, y, 0], [0.05, 0.05, 0.05]);
      ovuleList.push(o);
      ovules.add(o);
    }
  ovary.add(ovules);
  group.add(sepals, petalG, stamenG, style, stigma, ovary);
  const api = {
    group,
    sepals,
    petals: petalG,
    stamens: stamenG,
    stigma,
    style,
    ovary,
    ovules,
    ovuleList,
    ovaryWhole: whole,
    mats,
    top: styleH + 0.08,
    open(k) {
      for (const [lean, shut, wide] of flexes) lean.rotation.z = -(shut + (wide - shut) * k);
    },
    cut(on) {
      for (const piv of front) {
        piv.visible = !on;
        plantNoPick(piv, on);
      }
      whole.visible = !on;
      half.visible = on;
      plantNoPick(whole, on);
    },
  };
  api.open(1);
  return api;
}

// name tags made for a near view get bigger when the view has to be further back, so they stay readable
const plantBigTags = (S, k) =>
  S.scene.children
    .filter((o) => o.userData.set)
    .forEach((tag) => {
      tag.scale.multiplyScalar(k);
      tag.userData.tw *= k;
    });

// ---------------------------------------------------------------------------------------------------------------------
SIMS["whole-plant"] = {
  title: "Meet a whole plant",
  run(S) {
    const { T, scene, camera } = S,
      rnd = (i) => (((Math.sin(i * 12.9898) * 43758.5453) % 1) + 1) % 1,
      stemMat = lifeMat(T, 0x5fa64a),
      leafMat = lifeMat(T, PLANT_GREEN, 1, { side: T.DoubleSide }),
      rootMat = lifeMat(T, PLANT_ROOT),
      fruitMat = lifeMat(T, 0xd9372b, 0.55),
      seedMat = lifeMat(T, 0xf3e6b0),
      soilMat = lifeMat(T, 0x6b4426, 0.3, { side: T.DoubleSide }),
      sphere = new T.SphereGeometry(1, 20, 12),
      plant = new T.Group(),
      soil = lifeMesh(T, new T.BoxGeometry(4.8, 2.7, 1.8), soilMat, [0, -1.35, 0]),
      stem = lifeMesh(T, new T.CylinderGeometry(0.07, 0.11, 3.5, 12), stemMat, [0, 1.75, 0]),
      leaves = new T.Group(),
      roots = new T.Group(),
      fruit = new T.Group(),
      fruitSeeds = new T.Group(),
      flower = plantFlower(T, { petalColor: 0xf5c518, petals: 5, stamens: 6, styleH: 1.1 });
    soil.userData.nopick = true;
    soilMat.depthWrite = false;
    S.sun.position.set(3, 8, 7);
    S.ambient.intensity = 1.3;
    // leaves: a thin stalk and a flat blade, alternately on the left and the right, higher ones smaller
    [0.8, 1.35, 1.95, 2.55, 3.1].forEach((y, i) => {
      const side = i % 2 ? 1 : -1,
        len = 1.15 - i * 0.1,
        g = new T.Group();
      g.add(
        simTube(
          T,
          [
            [0, y, 0],
            [side * len * 0.4, y + 0.12, 0.05],
            [side * len * 0.75, y + 0.18, 0.05],
          ],
          0.025,
          stemMat,
          8,
        ),
      );
      g.add(lifeMesh(T, sphere, leafMat, [side * len, y + 0.2, 0.05], [len * 0.3, 0.03, len * 0.2]));
      g.rotation.y = side * 0.35 * (i % 3);
      leaves.add(g);
    });
    leaves.add(lifeMesh(T, sphere, leafMat, [0, 3.62, 0], [0.12, 0.3, 0.05]));
    // roots: a thick main root going down, side roots all round, and finer ones from those
    const rootPipe = (pts, r) => roots.add(simTube(T, pts, r, rootMat, 16));
    rootPipe(
      [
        [0, 0, 0],
        [0.04, -0.7, 0],
        [-0.03, -1.4, 0],
        [0.04, -2.2, 0],
      ],
      0.07,
    );
    for (let i = 0; i < 9; i++) {
      const y = -0.25 - i * 0.2,
        a = i * 2.4,
        dx = Math.cos(a),
        dz = Math.sin(a),
        len = 1.15 - i * 0.07;
      rootPipe(
        [
          [0, y, 0],
          [dx * len * 0.5, y - 0.1, dz * len * 0.5],
          [dx * len, y - 0.45, dz * len],
        ],
        0.03,
      );
      rootPipe(
        [
          [dx * len * 0.5, y - 0.1, dz * len * 0.5],
          [dx * len * 0.7 + 0.15 * dz, y - 0.4, dz * len * 0.7 - 0.15 * dx],
          [dx * len * 0.8 + 0.3 * dz, y - 0.75, dz * len * 0.8 - 0.3 * dx],
        ],
        0.015,
      );
    }
    // flower and fruit hang on thin side stalks
    const flowerStalk = simTube(
      T,
      [
        [0, 2.45, 0],
        [-0.3, 2.75, 0.05],
        [-0.6, 2.95, 0.05],
      ],
      0.03,
      stemMat,
      8,
    );
    flower.group.scale.setScalar(0.32);
    flower.group.position.set(-0.6, 2.93, 0.05);
    flower.group.rotation.z = 0.1;
    const fruitStalk = simTube(
      T,
      [
        [0, 2.0, 0],
        [0.45, 2.15, 0],
        [0.75, 2.0, 0],
      ],
      0.03,
      stemMat,
      8,
    );
    fruit.add(lifeMesh(T, sphere, fruitMat, [0.8, 1.65, 0], [0.34, 0.31, 0.34]));
    for (let i = 0; i < 7; i++)
      fruitSeeds.add(
        lifeMesh(
          T,
          sphere,
          seedMat,
          [0.8 + (rnd(i) - 0.5) * 0.3, 1.65 + (rnd(i + 9) - 0.5) * 0.25, (rnd(i + 3) - 0.5) * 0.25],
          [0.045, 0.06, 0.03],
        ),
      );
    fruit.add(fruitSeeds);
    plant.add(stem, leaves, roots, flowerStalk, flower.group, fruitStalk, fruit);
    scene.add(plant, soil);
    // the slice through the stem, drawn big beside it: a ring of bundles, each with a water tube and a sugar tube
    const slice = new T.Group(),
      waterMat = lifeMat(T, 0x2e86e8),
      sugarMat = lifeMat(T, 0xf08a1c),
      water = new T.Group(),
      sugar = new T.Group();
    slice.position.set(2.35, 2.5, 0.3);
    slice.add(lifeMesh(T, new T.CylinderGeometry(0.8, 0.8, 0.12, 40), lifeMat(T, 0xcfe8b0), [0, 0, 0]));
    slice.children[0].rotation.x = Math.PI / 2;
    slice.children[0].userData.nopick = true;
    for (let i = 0; i < 8; i++) {
      const a = (i / 8) * 2 * Math.PI,
        [c, s] = [Math.cos(a), Math.sin(a)],
        w = lifeMesh(T, new T.CylinderGeometry(0.11, 0.11, 0.2, 16), waterMat, [c * 0.4, s * 0.4, 0]),
        f = lifeMesh(T, new T.CylinderGeometry(0.065, 0.065, 0.2, 16), sugarMat, [c * 0.58, s * 0.58, 0]);
      w.rotation.x = f.rotation.x = Math.PI / 2;
      water.add(w);
      sugar.add(f);
    }
    slice.add(water, sugar);
    scene.add(slice);
    const flowW = lifeFlow(S, {
        color: 0x3aa0ff,
        size: 0.17,
        max: 36,
        speed: 0.12,
        pathOf: (i) => {
          const a = i * 2.4;
          return [
            [Math.cos(a) * 0.9, -1.6, Math.sin(a) * 0.9],
            [0.03, -0.3, 0.03],
            [0.03, 1.7, 0.03],
            [0.03, 3.3, 0.03],
            [0.25, 3.2, 0.08],
          ];
        },
      }),
      flowS = lifeFlow(S, {
        color: 0xff9a2e,
        size: 0.17,
        max: 36,
        speed: 0.1,
        pathOf: (i) =>
          i % 2
            ? [
                [0.4, 3.0, 0.05],
                [-0.04, 2.5, -0.03],
                [-0.04, 0.5, -0.03],
                [0.05, -0.8, 0.04],
                [0.04, -2.0, 0],
              ]
            : [
                [0.4, 3.0, 0.05],
                [-0.04, 2.5, -0.03],
                [-0.04, 2.0, -0.03],
                [0.5, 2.1, 0],
                [0.8, 1.7, 0],
              ],
      });
    flowW.count(0);
    flowS.count(0);
    scene.add(flowW.obj, flowS.obj);
    S.frame((dt, t) => {
      flowW.place(t);
      flowS.place(t);
    });
    // names and jobs
    const parts = [
      {
        id: "roots",
        name: "Roots",
        job: "Hold the plant in the soil and soak up water. They are hidden, but about as much of a plant is under the ground as above it.",
        objs: [roots],
        at: [1.7, -1.2, 0.8],
      },
      {
        id: "stem",
        name: "Stem",
        job: "Holds the leaves up to the light. Inside it, little pipes carry water up from the roots and sugar to wherever it is needed.",
        objs: [stem],
        at: [-0.95, 1.2, 0.6],
      },
      {
        id: "leaf",
        name: "Leaves",
        job: "Catch sunlight and use it to make the plant's food, a sugar. Flat and thin, so they can catch a lot of light.",
        objs: [leaves],
        at: [-1.6, 2.2, 0.6],
      },
      {
        id: "flower",
        name: "Flower",
        job: "Makes seeds. A visitor or the wind has to bring pollen from another flower first.",
        objs: [flower.group],
        at: [-1.5, 3.5, 0.5],
      },
      {
        id: "fruit",
        name: "Fruit",
        job: "Grows from the flower and holds the seeds. This one is a tomato.",
        objs: [fruit],
        at: [1.9, 0.95, 0.6],
        rank: 1,
      },
      {
        id: "seed",
        name: "Seeds",
        job: "Each seed has a baby plant and a food store inside a coat. Plant one in soil and a new plant can grow.",
        objs: [fruitSeeds],
        at: [0.4, 1.3, 0.6],
      },
      {
        id: "water",
        name: "Water tubes",
        job: "Water goes up from the roots through these tubes (xylem) all the way to the leaves.",
        objs: [water],
        at: [3.9, 3.0, 0.3],
      },
      {
        id: "sugar",
        name: "Sugar tubes",
        job: "The sugar made in the leaves goes round through these tubes (phloem), to the roots, the flower and the fruit: wherever it is needed.",
        objs: [sugar],
        at: [3.9, 2.0, 0.3],
      },
    ];
    let sliceOn = true;
    const soilName = S.label("Soil", [-2.1, -0.4, 0.95], 0.6),
      sliceName = S.label("Slice of stem", [2.35, 3.9, 0.3], 0.45),
      waterDots = S.label("blue dots: water", [4.0, 1.4, 0.3], 0.4),
      sugarDots = S.label("orange dots: sugar", [4.0, 0.9, 0.3], 0.4),
      base = ["roots", "stem", "leaf", "flower", "fruit", "seed"],
      viewer = labelledViewer(S, parts, () =>
        sliceOn
          ? "Beside the plant is a slice of the stem, drawn big. Blue dots: water going up. Orange dots: sugar going round. Tap a part."
          : "A tomato plant. Tap a part, or pick one below, to see its job. Drag to turn it.",
      );
    S.orbit.target.set(0, -0.4, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    camera.position.set(0, 0.1, 11.5);
    plantBigTags(S, 1.3);
    const showSlice = (on) => {
      sliceOn = on;
      slice.visible = flowW.obj.visible = flowS.obj.visible = on;
      sliceName.visible = waterDots.visible = sugarDots.visible = on;
      flowW.count(on ? 36 : 0);
      flowS.count(on ? 36 : 0);
      viewer.only(on ? [...base, "water", "sugar"] : base);
    };
    S.toggle("Slice the stem", true, showSlice);
    S.toggle("Show the soil", true, (on) => (soil.visible = soilName.visible = on));
    S.slider(
      "Turn the plant",
      [-180, 180, 20, 5],
      "°",
      (v) => (plant.rotation.y = slice.rotation.y = (v * Math.PI) / 180),
    );
    S.slider("Soil: solid to see-through", [0, 100, 70, 5], "%", (v) => (soilMat.opacity = 0.9 - v * 0.0085));
  },
};

// ---------------------------------------------------------------------------------------------------------------------
SIMS["flower-parts"] = {
  title: "Take a flower apart",
  run(S) {
    const { T, scene, camera } = S,
      F = 2, // the flower is drawn twice as big, so the names are small beside it
      flower = plantFlower(T, { petalColor: 0xd8274b, petals: 5, stamens: 8 });
    flower.group.scale.setScalar(F);
    scene.add(flower.group);
    S.sun.position.set(2, 6, 7);
    S.ambient.intensity = 1.4;
    S.orbit.target.set(0, 0.25 * F, 0);
    S.orbit.minDistance = 2.5 * F;
    S.orbit.maxDistance = 8 * F;
    camera.position.set(0, 0.5 * F, 4.4 * F);
    let kind = "both";
    const all = {
        both: ["sepal", "petal", "stamen", "stigma", "style", "ovary", "ovule"],
        stamens: ["sepal", "petal", "stamen"],
        carpel: ["sepal", "petal", "stigma", "style", "ovary", "ovule"],
      },
      idle = () =>
        ({
          both: "A hibiscus flower with both parts: stamens make pollen, the carpel makes seeds. Tap a part, or pick one below.",
          stamens:
            "Stamens only, like many pumpkin flowers: they make pollen but cannot make a pumpkin. Papaya has whole trees with only this kind.",
          carpel:
            "A carpel only, like a few pumpkin flowers. Only a flower with an ovary can become a pumpkin, after pollen reaches its stigma. (Really the ovary sits under the petals.)",
        })[kind],
      viewer = labelledViewer(
        S,
        [
          {
            id: "sepal",
            name: "Sepals",
            job: "Small green leaves that wrap and guard the bud, then stay under the open petals.",
            objs: [flower.sepals],
            at: [-2, -0.3, 0.8],
          },
          {
            id: "petal",
            name: "Petals",
            job: "Coloured, and often scented, so visitors can find the flower. Many flowers also make nectar, a sweet drink for visitors.",
            objs: [flower.petals],
            at: [2.3, 1.3, 0.8],
          },
          {
            id: "stamen",
            name: "Stamens",
            job: "Make pollen. Each is a thin stalk (the filament) with a small pollen bag (the anther) on top. The yellow dust is pollen.",
            objs: [flower.stamens],
            at: [-1.5, 2, 0.8],
          },
          {
            id: "stigma",
            name: "Stigma",
            job: "The sticky tip of the carpel. It catches pollen.",
            objs: [flower.stigma],
            at: [1.3, 3.5, 0.4],
          },
          {
            id: "style",
            name: "Style",
            job: "A thin tube from the stigma down to the ovary. A pollen grain that lands on the stigma grows a tube down it.",
            objs: [flower.style],
            at: [-1.4, 2.9, 0.4],
          },
          {
            id: "ovary",
            name: "Ovary",
            job: "The hollow bag at the bottom of the carpel that holds the ovules. After the flower is pollinated, it grows into the fruit.",
            objs: [flower.ovary],
            at: [1.9, 0.1, 0.8],
            rank: 1,
          },
          {
            id: "ovule",
            name: "Ovules",
            job: "Tiny beginnings of seeds inside the ovary. Each one can become a seed, if a pollen grain reaches it.",
            objs: [flower.ovules],
            at: [-1.6, 0.3, 0.8],
          },
        ],
        idle,
      ),
      kinds = lifeButtons(S, [
        ["Both parts", () => pick("both")],
        ["Stamens only", () => pick("stamens")],
        ["Carpel only", () => pick("carpel")],
      ]),
      pick = (k) => {
        kind = k;
        flower.mats.petal.color.set(k === "both" ? 0xd8274b : 0xf5b82e);
        viewer.only(all[k]);
        const names = ["both", "stamens", "carpel"];
        kinds.forEach((b, i) => b.setAttribute("aria-pressed", names[i] === k));
        kinds.forEach(
          (b, i) => (b.textContent = (names[i] === k ? "● " : "") + ["Both parts", "Stamens only", "Carpel only"][i]),
        );
      };
    pick("both");
    S.toggle("Cut the flower open", true, flower.cut);
    S.slider("Bud to open flower", [30, 100, 100, 5], "%", (v) => flower.open((v - 30) / 70));
  },
};

// ---------------------------------------------------------------------------------------------------------------------
SIMS["pollination-journey"] = {
  title: "A bee, a pollen grain and a seed",
  run(S) {
    const { T, scene, camera } = S,
      sphere = new T.SphereGeometry(1, 16, 10),
      [A, B] = [plantFlower(T, { petalColor: 0xd8274b }), plantFlower(T, { petalColor: 0xd8274b })],
      stemMat = lifeMat(T, 0x5fa64a),
      FLOOR = 0.8,
      posA = [-1.9, FLOOR, 0],
      posB = [1.9, FLOOR, 0],
      bee = new T.Group(),
      wings = [],
      grains = [],
      bodyMat = lifeMat(T, 0xf2b01e),
      darkMat = lifeMat(T, 0x3a2412),
      wingMat = lifeMat(T, 0xdff2ff, 0.55, { side: T.DoubleSide }),
      pollenMat = lifeMat(T, 0xffe45c);
    scene.add(A.group, B.group);
    A.group.position.set(...posA);
    B.group.position.set(...posB);
    B.cut(true);
    for (const x of [-1.9, 1.9])
      scene.add(
        simTube(
          T,
          [
            [x, 0, 0],
            [x + 0.05, 0.4, 0],
            [x, FLOOR, 0],
          ],
          0.06,
          stemMat,
          8,
        ),
      );
    scene.add(lifeMesh(T, new T.CylinderGeometry(3.3, 3.3, 0.1, 40), lifeMat(T, 0x4b7a3a), [0, -0.05, 0]));
    // the bee: hairy yellow body with dark stripes, wings, and a dusting of pollen on her
    bee.add(
      lifeMesh(T, sphere, bodyMat, [0, 0, 0], [0.26, 0.17, 0.17]),
      lifeMesh(T, sphere, darkMat, [0.27, 0.02, 0], [0.1, 0.1, 0.1]),
    );
    for (const x of [-0.08, 0.1]) bee.add(lifeMesh(T, sphere, darkMat, [x, 0, 0], [0.04, 0.175, 0.175]));
    for (const z of [-1, 1]) {
      const w = lifeMesh(T, sphere, wingMat, [0, 0.14, z * 0.2], [0.17, 0.015, 0.1]);
      bee.add(w);
      wings.push([w, z]);
    }
    for (let i = 0; i < 14; i++) {
      const a = i * 2.4,
        d = lifeMesh(
          T,
          sphere,
          pollenMat,
          [Math.cos(a * 1.3) * 0.2, -0.05 + Math.sin(a) * 0.12, Math.sin(a * 1.3) * 0.16],
          [0.045, 0.045, 0.045],
        );
      bee.add(d);
      grains.push(d);
    }
    bee.scale.setScalar(1.4);
    scene.add(bee);
    // grains on the sticky stigma of B
    const stigmaB = [posB[0], posB[1] + B.top, posB[2]],
      onStigma = [0, 1, 2, 3, 4].map((i) => {
        const g = lifeMesh(
          T,
          sphere,
          pollenMat,
          [stigmaB[0] + (i - 2) * 0.05, stigmaB[1] + 0.1 - Math.abs(i - 2) * 0.02, stigmaB[2] + (i % 2) * 0.05],
          [0.032, 0.032, 0.032],
        );
        scene.add(g);
        return g;
      });
    // the pollen tube: from the stigma down the style, then curving to one ovule
    const ovule = B.ovuleList[5],
      ovuleAt = [posB[0] + 0.075, posB[1] + 0.2 + 0.11, 0],
      pathPts = [
        stigmaB,
        [posB[0] + 0.012, posB[1] + 1.0, 0],
        [posB[0] - 0.012, posB[1] + 0.62, 0],
        [posB[0] + 0.01, posB[1] + 0.46, 0],
        [posB[0] + 0.05, posB[1] + 0.4, 0],
        ovuleAt,
      ],
      SEG = 60,
      tubeMat = new T.MeshStandardMaterial({ color: 0xfff08a, emissive: 0xffd23c, emissiveIntensity: 0.6 }),
      tube = simTube(T, pathPts, 0.03, tubeMat, SEG),
      tubeIdx = tube.geometry.index.count;
    scene.add(tube);
    // where the bee is, over time (time 0 to 100): arrive, collect, fly across, touch the stigma, leave
    const keys = [
        [0, -3.3, 3.0, 1.0],
        [8, posA[0] + 0.1, posA[1] + 1.35, 0.3],
        [24, posA[0] - 0.05, posA[1] + 1.25, 0.1],
        [38, stigmaB[0] - 0.05, stigmaB[1] + 0.3, 0.3],
        [46, stigmaB[0], stigmaB[1] + 0.28, 0.12],
        [54, 4.6, 3.8, 1.4],
        [100, 4.6, 3.8, 1.4],
      ],
      ease = (u) => u * u * (3 - 2 * u),
      beeAt = (tm) => {
        let i = 0;
        while (i < keys.length - 2 && tm > keys[i + 1][0]) i++;
        const [t0, ...p0] = keys[i],
          [t1, ...p1] = keys[i + 1],
          u = ease(Math.max(0, Math.min(1, (tm - t0) / (t1 - t0))));
        return p0.map((v, k) => v + (p1[k] - v) * u);
      },
      lbl = {
        anther: S.label("Anther: pollen", [posA[0] - 0.3, posA[1] + 1.7, 0.2], 0.5),
        stigma: S.label("Stigma", [posB[0] + 0.75, stigmaB[1] + 0.3, 0.2], 0.5),
        tube: S.label("Pollen tube", [posB[0] + 0.95, posB[1] + 0.85, 0.2], 0.5),
        ovule: S.label("Ovule", [posB[0] + 1.0, posB[1] + 0.3, 0.2], 0.5),
        ovary: S.label("Ovary", [posB[0] - 1.05, posB[1] + 0.1, 0.2], 0.5),
        bee: S.label("Bee", [0, 0, 0.4], 0.6),
        pollen: S.label("yellow dots: pollen", [0, 0, 0.4], 0.5),
        flowerA: S.label("Flower 1", [posA[0], -0.4, 0.3], 0.6),
        flowerB: S.label("Flower 2 (cut)", [posB[0], -0.4, 0.3], 0.55),
        petals: S.label("Petals", [posA[0] - 1.05, posA[1] + 0.75, 0.2], 0.5),
      };
    let names = true,
      playing = false,
      time = 0;
    const words = (tm) =>
      tm < 8
        ? "A bee flies to a flower, looking for food for herself and her young: nectar and pollen. (The bee is drawn much too big.)"
        : tm < 24
          ? "She grabs the anthers and pollen sticks to her hairy body. She is only collecting food; she does not know she carries pollen."
          : tm < 38
            ? "She flies to another flower of the same kind. Many plants make seeds only with pollen from another plant of their kind."
            : tm < 46
              ? "Some pollen rubs off on the sticky stigma. This is pollination: pollen carried from an anther to a stigma."
              : tm < 54
                ? "The bee goes on collecting food. The flower's work is only just starting."
                : tm < 84
                  ? "The pollen grain grows a thin tube down the style, following chemical signals from an ovule. (Real tubes are much longer than the grain.)"
                  : tm < 96
                    ? "A male cell goes down the tube and joins the egg cell in the ovule. The petals wither, and the ovary starts to swell."
                    : "The ovule is now a seed and the ovary has become a fruit. One seed needs one pollen grain, so other ovules stay empty unless more arrive.";
    const setTime = (tm) => {
      time = tm;
      const [x, y, z] = beeAt(tm),
        wiggle = S.calm ? 0 : Math.sin(tm * 1.7) * 0.03;
      bee.position.set(x, y + wiggle, z);
      const collected = tm < 8 ? 0 : Math.round(14 * Math.min(1, (tm - 8) / 16)),
        dropped = tm < 38 ? 0 : Math.min(6, Math.round((6 * (tm - 38)) / 8));
      grains.forEach((d, i) => (d.visible = i < collected - dropped));
      onStigma.forEach((g, i) => (g.visible = i < Math.round(5 * Math.max(0, Math.min(1, (tm - 38) / 8)) + 0.01)));
      const grow = Math.max(0, Math.min(1, (tm - 54) / 30));
      tube.visible = tm >= 54 && tm < 84;
      tube.geometry.setDrawRange(0, Math.min(tubeIdx, Math.floor(grow * SEG) * 8 * 6));
      const fade = Math.max(0, Math.min(1, (tm - 84) / 6)),
        swell = Math.max(0, Math.min(1, (tm - 86) / 14));
      for (const g of [B.petals, B.stamens]) g.scale.setScalar(Math.max(0.001, 1 - fade));
      B.stigma.scale.setScalar(1 - fade * 0.5);
      B.ovary.scale.setScalar(1 + swell * 0.7);
      B.mats.ovary.color.setHex(swell > 0 ? (swell > 0.5 ? 0xe6a73a : 0xb9c25a) : 0x8cc063);
      ovule.scale.setScalar(0.05 * (1 + swell * 1.5));
      ovule.material = swell > 0.3 ? seedMat : B.mats.ovule;
      lbl.bee.position.set(x, y + 0.5, z + 0.4);
      lbl.pollen.position.set(x, y - 0.5, z + 0.4);
      lbl.bee.visible = names;
      lbl.pollen.visible = names && collected - dropped > 0 && tm < 50;
      for (const k of ["flowerA", "flowerB", "petals"]) lbl[k].visible = names;
      lbl.petals.visible = names && tm < 84;
      lbl.anther.visible = names && tm < 40;
      lbl.stigma.visible = names && tm < 84;
      lbl.tube.visible = names && tm >= 54 && tm < 84;
      lbl.ovule.visible = names && tm < 98;
      lbl.ovule.userData.set(swell > 0.3 ? "A seed" : "Ovule");
      lbl.ovary.visible = names;
      lbl.ovary.userData.set(swell > 0.3 ? "Fruit growing" : "Ovary");
      S.say(words(tm));
    };
    const seedMat = lifeMat(T, 0x7a4b24);
    S.orbit.target.set(0, 0.7, 0);
    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 14;
    camera.position.set(0, 1.4, 8.6);
    S.sun.position.set(2, 8, 7);
    S.ambient.intensity = 1.4;
    const slider = S.slider("Time, from the first visit to the fruit", [0, 100, 0, 1], "", setTime),
      [play] = S.buttons([
        [
          "Play",
          () => {
            if (time >= 100) slider.set(0);
            playing = !playing;
            play.textContent = playing ? "Pause" : "Play";
          },
        ],
      ]);
    S.toggle("Show names", true, (on) => {
      names = on;
      setTime(time);
    });
    S.frame((dt, t) => {
      if (S.calm) return;
      for (const [w, z] of wings) w.rotation.x = z * (0.35 + Math.sin(t * 70) * 0.35);
      if (playing) {
        if (time >= 100) {
          playing = false;
          play.textContent = "Play";
        } else slider.set(Math.min(100, time + dt * 7));
      }
    });
  },
};

// ---------------------------------------------------------------------------------------------------------------------
SIMS["seed-wakes-up"] = {
  title: "A bean seed wakes up",
  run(S) {
    const { T, scene, camera } = S,
      sphere = new T.SphereGeometry(1, 20, 12),
      SOIL_TOP = 1.2,
      soilMat = lifeMat(T, 0x4a2c17, 0.55, { side: T.DoubleSide }),
      soil = lifeMesh(T, new T.BoxGeometry(4.2, 2.8, 1.3), soilMat, [0, -0.2, 0]),
      flood = lifeMesh(T, new T.BoxGeometry(4.2, 2.8, 1.3), lifeMat(T, 0x2e86e8, 0.3), [0, -0.2, 0]),
      seed = new T.Group(),
      coatMat = lifeMat(T, 0x9a3b34),
      rootMat = lifeMat(T, PLANT_ROOT),
      shootMat = lifeMat(T, 0x9fcf70),
      leafMat = lifeMat(T, PLANT_GREEN, 1, { side: T.DoubleSide }),
      coat = lifeMesh(T, sphere, coatMat, [0, 0, 0], [0.34, 0.21, 0.19]),
      halves = [-1, 1].map((s) => {
        const pivot = new T.Group();
        pivot.add(lifeMesh(T, sphere, leafMat, [s * 0.27, 0, 0], [0.27, 0.05, 0.17]));
        return pivot;
      }),
      first = lifeMesh(T, sphere, leafMat, [0, 0.14, 0], [0.08, 0.14, 0.04]),
      root = simTube(
        T,
        [
          [0, -0.2, 0],
          [0, -0.3, 0],
        ],
        0.05,
        rootMat,
        20,
      ),
      shoot = simTube(
        T,
        [
          [0, 0, 0],
          [0, 0.1, 0],
        ],
        0.045,
        shootMat,
        20,
      ),
      rootlets = [0, 1, 2, 3].map(() =>
        simTube(
          T,
          [
            [0, 0, 0],
            [0.1, -0.1, 0],
          ],
          0.022,
          rootMat,
          10,
        ),
      ),
      rootlet = (r, side, f) => {
        // a side root: starts partway down the main root and heads out and down
        const [mx, my] = rootPoint(f);
        simReshape(
          r,
          simPipe(
            T,
            [
              [mx, my, 0],
              [mx + side * 0.25 * r.userData.len, my - 0.06, 0],
              [mx + side * 0.5 * r.userData.len, my - 0.3 * r.userData.len, 0],
            ],
            0.022,
            10,
          ),
        );
      };
    scene.add(soil, flood);
    soilMat.depthWrite = false;
    soil.userData.nopick = true;
    seed.add(coat, first, ...halves);
    scene.add(seed, root, shoot, ...rootlets);
    // grains in the soil, drops of water between them, bubbles of air
    const dots = (n, color, size, seedNo) => {
      const pos = new Float32Array(n * 3);
      for (let i = 0; i < n; i++) {
        const r = (k) => Math.abs(Math.sin((i + 1) * (k + seedNo) * 91.7)) % 1;
        pos.set([(r(1) - 0.5) * 3.9, -1.55 + r(2) * 2.7, (r(3) - 0.5) * 1.1], i * 3);
      }
      const g = new T.BufferGeometry();
      g.setAttribute("position", new T.BufferAttribute(pos, 3));
      const p = new T.Points(g, new T.PointsMaterial({ color, size }));
      scene.add(p);
      return p;
    };
    dots(160, 0x2a170a, 0.07, 1);
    const drops = dots(36, 0x4fb0ff, 0.12, 2),
      bubbles = dots(30, 0xf2f2f2, 0.1, 3);
    // a thermometer on the right, filled red when warm and blue when cold
    const liquidMat = lifeMat(T, 0xe03a2a),
      liquid = lifeMesh(T, new T.CylinderGeometry(0.07, 0.07, 1, 12), liquidMat, [3.1, -1.2, 0]);
    scene.add(
      lifeMesh(T, new T.CylinderGeometry(0.12, 0.12, 2, 12), lifeMat(T, 0xdde8f5, 0.35), [3.1, -0.2, 0]),
      liquid,
    );
    soil.visible = true;
    const nm = {
      soil: S.label("Soil", [-2.3, SOIL_TOP + 0.2, 0.6], 0.5),
      seed: S.label("Seed", [0.75, 0.25, 0.7], 0.5),
      root: S.label("Root", [0.75, -0.9, 0.7], 0.5),
      shoot: S.label("Shoot", [-0.8, 0.9, 0.7], 0.5),
      leaves: S.label("Seed leaves", [1.15, 1.5, 0.7], 0.5),
      temp: S.label("Warm", [3.1, 0.95, 0.4], 0.5),
      water: S.label("blue dots: water", [-1.9, 0.1, 0.7], 0.5),
      air: S.label("white dots: air", [-1.9, -0.8, 0.7], 0.5),
    };
    let on = { water: true, warmth: true, air: true },
      names = true,
      day = 4;
    // the main root's path, as a function of how far down it has grown (0 to 1): a little wobble so it is not a straight line
    const rootLen = (p) => 1.3 * Math.min(1, p / 0.55),
      rootPoint = (f) => [0.1 * Math.sin(f * 5) * f, -0.2 - f * 1.3];
    rootlets.forEach((r, i) => (r.userData.len = 0.6 + i * 0.1));
    const smooth = (u) => (u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u)),
      says = (swell, p) => {
        const missing = ["water", "warmth", "air"].filter((k) => !on[k]);
        if (missing.length) {
          const why = {
            water: "A dry seed is alive but resting, waiting for water.",
            warmth: "Too cold: the seed drinks but stays asleep. It can wait a long time.",
            air: "No air: the seed under water cannot breathe, so it does not sprout.",
          };
          return `Missing: ${missing.join(", ")}. ${why[missing[0]]} Turn it back on and slide the days.`;
        }
        return p < 0.02
          ? swell < 1
            ? "The seed drinks water through its coat and swells. Nothing shows yet, but it is already breathing and using its food store."
            : "The seed is full of water and swollen. The baby plant inside is waking up."
          : p < 0.35
            ? "The coat splits and the root comes out first, growing down towards water. No light or soil needed yet: the seed's own food store does the work."
            : p < 0.8
              ? "The shoot comes out as an arch, pulling the seed leaves up through the soil. The root grows down and makes side roots."
              : "The shoot straightens and the seed leaves open in the light and turn green. (A chana keeps its seed leaves under the soil.)";
      },
      update = () => {
        const swell = on.water ? Math.min(1, day / (on.warmth ? 1.2 : 6)) : 0,
          p = on.water && on.warmth && on.air ? Math.max(0, Math.min(1, (day - 1.5) / 4.5)) : 0,
          q = smooth((p - 0.35) / 0.65),
          h = 1.9 * q,
          straight = smooth((p - 0.7) / 0.3);
        // the surroundings show what is there
        soilMat.color.setHex(on.water ? 0x4a2c17 : 0xb08a5a);
        drops.visible = on.water && on.air;
        bubbles.visible = on.air;
        flood.visible = on.water && !on.air;
        liquid.scale.y = on.warmth ? 1.5 : 0.35;
        liquid.position.y = -1.2 + liquid.scale.y / 2;
        liquidMat.color.setHex(on.warmth ? 0xe03a2a : 0x3a7be0);
        // the seed
        seed.position.set(0, h, 0);
        const k = 1 + 0.35 * swell;
        coat.scale.set(0.34 * k, 0.21 * k, 0.19 * k);
        coat.visible = p < 0.8;
        const open = smooth((p - 0.75) / 0.2);
        halves.forEach((pv, i) => {
          pv.visible = p >= 0.8;
          pv.rotation.z = (i ? 1 : -1) * (0.05 + 0.75 * open);
        });
        halves.forEach((pv) => {
          pv.children[0].material.color.setHex(open > 0 ? 0x4c9a3a : 0x9a3b34);
        });
        first.visible = p > 0.85;
        const grown = Math.max(0.01, smooth((p - 0.85) / 0.15));
        first.scale.set(0.08 * grown, 0.14 * grown, 0.04 * grown);
        // root and rootlets
        root.visible = p > 0.03;
        if (root.visible) {
          const L = rootLen(p);
          simReshape(
            root,
            simPipe(
              T,
              [0, 0.25, 0.5, 0.75, 1].map((f) => [...rootPoint(f * (L / 1.3)), 0]),
              0.05,
              20,
            ),
          );
        }
        rootlets.forEach((r, i) => {
          const t = smooth((p - 0.5 - i * 0.07) / 0.3);
          r.visible = t > 0.05;
          if (r.visible) {
            r.userData.len = (0.6 + i * 0.1) * t;
            rootlet(r, i % 2 ? 1 : -1, 0.25 + i * 0.2);
          }
        });
        // the shoot: an arch first, straightening as it comes up
        shoot.visible = h > 0.06;
        if (shoot.visible) {
          const bow = 0.32 * (1 - straight),
            pts = [0, 0.25, 0.5, 0.75, 1].map((s) => [bow * Math.sin(s * Math.PI), -0.05 + (h + 0.05) * s, 0]);
          simReshape(shoot, simPipe(T, pts, 0.045, 20));
          shootMat.color.setHex(straight > 0.5 ? 0x6bb04a : 0x9fcf70);
        }
        // names
        const showNm = (l, yes) => (l.visible = names && yes);
        showNm(nm.soil, true);
        showNm(nm.seed, p < 0.8);
        nm.seed.position.set(0.75, h + 0.1, 0.7);
        showNm(nm.root, p > 0.1);
        nm.root.position.set(0.75, -0.2 - rootLen(p) * 0.7, 0.7);
        showNm(nm.shoot, h > 0.4 && p < 0.8);
        nm.shoot.position.set(-0.85, h * 0.5 + 0.1, 0.7);
        showNm(nm.leaves, p >= 0.8);
        nm.leaves.position.set(1.15, h + 0.3, 0.7);
        showNm(nm.water, drops.visible);
        showNm(nm.air, bubbles.visible);
        showNm(nm.temp, true);
        nm.temp.userData.set(on.warmth ? "Warm" : "Cold");
        nm.soil.userData.set(flood.visible ? "Soil under water" : "Soil");
        S.say(says(swell, p));
      };
    S.orbit.target.set(0, -0.5, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 12;
    camera.position.set(0, 0.1, 8.5);
    S.sun.position.set(2, 8, 7);
    S.ambient.intensity = 1.5;
    S.slider("Days since planting", [0, 8, 4, 0.1], " days", (v) => {
      day = v;
      update();
    });
    for (const [key, label] of [
      ["water", "Water"],
      ["warmth", "Warmth"],
      ["air", "Air"],
    ])
      S.toggle(label, true, (v) => {
        on[key] = v;
        update();
      });
    S.toggle("Show names", true, (v) => {
      names = v;
      update();
    });
  },
};
