/* 3D scenes about bonds, carbon, acids, cells, threads, the atom and its nucleus, mixtures, air, flame, and the water, wind
   and sea of the monsoon (lists: app/content/3d_sims/batch*.md). Engine and the way a scene is written: 12-sim-engine.js.
   Pieces reused: simMat, simShape, simRod, simTube, simArrow, simRandom and the sums (12-sims-00-shared.js), m2Many and
   m2Choose (12-sims-matter2.js), elfPanel (12-sims-earthlife.js), lifeMat and lifeMesh (12-sims-life.js), chemRamp and
   chemGlass (12-sims-chem.js), moleculeBuild and MOLECULES (12-sims-atoms.js). The small helpers `m3*` are shared by the
   scenes in this file. Sizes in the pictures are drawn for the screen, and each scene says so. */

// where the child stands and looks, and how near and far the view can go
const m3View = (S, from, at, near, far) => {
  S.camera.position.set(...from);
  S.orbit.target.set(...at);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
};
const m3Ball = (T, r, color, at, extra) => simShape(T, new T.SphereGeometry(r, 20, 14), color, at, extra);
const m3Box = (T, size, color, at, extra) => simShape(T, new T.BoxGeometry(...size), color, at, extra);

/* chemistry.bonds: push the top rows of a salt crystal and of a metal */
SIMS["slide-a-row"] = {
  title: "Slide a row: salt cracks, metal bends",
  run(S) {
    const { T, scene } = S,
      NX = 7,
      NY = 4,
      NZ = 2,
      many = m2Many(T, new T.SphereGeometry(1, 18, 12), simMat(T, 0xffffff, 0.45), NX * NY * NZ),
      sea = m2Many(T, new T.SphereGeometry(0.13, 8, 6), new T.MeshBasicMaterial({ color: 0xffe14a }), 36),
      rnd = simRandom(11),
      seaSpots = Array.from({ length: 36 }, () => [rnd() * 6.3, rnd() * 6.3, rnd() * 6.3]),
      push = simArrow(S, 0xffffff, 0.1),
      panel = elfPanel(S, 2, 12),
      nameA = S.label("", [-2.4, -2.7, 0.6], 0.95),
      nameB = S.label("", [2.4, -2.7, 0.6], 0.95);
    let salt = true,
      slid = 0.35,
      time = 0;
    scene.add(many.mesh, sea.mesh);
    S.label("push", [-4.4, 1.75, 0], 0.75);
    m3View(S, [0, 0.8, 12], [0, 0, 0], 6, 22);
    // how much the charges that face each other across the slip are alike: 0 opposite (they pull), 1 the same (they push)
    const alike = () => (1 - Math.cos(Math.PI * slid)) / 2,
      draw = () => {
        const lift = salt ? Math.max(0, alike() - 0.5) * 2.4 : 0;
        let i = 0;
        for (let ix = 0; ix < NX; ix++)
          for (let iy = 0; iy < NY; iy++)
            for (let iz = 0; iz < NZ; iz++) {
              const top = iy >= NY / 2,
                plus = (ix + iy + iz) % 2 === 0,
                tilt = top && lift ? (ix - 3) * lift * 0.09 : 0;
              many.put(
                i++,
                [ix - 3 + (top ? slid : 0), iy - 1.5 + (top ? lift + tilt : 0), iz - 0.5],
                salt ? (plus ? 0.33 : 0.47) : 0.44,
                [0, 0, 0],
                salt ? (plus ? 0xab5cf2 : 0x2fd24a) : 0xd98a4a,
              );
            }
        many.done();
        sea.mesh.visible = !salt;
        seaSpots.forEach(([a, b, c], k) => {
          const x = -3.3 + ((k % 9) / 8) * (6.6 + slid) + Math.sin(a + time * 1.3) * 0.25,
            y = -2 + Math.floor(k / 9) + 0.5 + Math.sin(b + time * 1.7) * 0.12;
          sea.put(k, [x, y, 0.95 + Math.sin(c + time) * 0.1]);
        });
        sea.done();
        push.set(-4.6, 1, 0, 0.6 + slid * 1.2, 0, 0);
        nameA.userData.set(salt ? "purple: sodium +" : "metal atoms (+)");
        nameB.userData.set(salt ? "green: chlorine −" : "yellow: electrons −");
        const a = alike();
        panel.set(
          salt
            ? a < 0.25
              ? ["Across the slip: + faces −", "They pull together"]
              : a < 0.6
                ? ["Half way: pulls and pushes", "nearly cancel"]
                : ["Now + faces + and − faces −", "They push apart: CRACK"]
            : ["Across the slip: atoms (+)", "and the same electron glue"],
        );
        S.say(
          salt
            ? a < 0.6
              ? "Salt is held together because every plus ion sits next to minus ions. Push the top rows along and watch which charges come to face each other."
              : "One step along, plus faces plus and minus faces minus. Like charges push apart, so the crystal splits. That is why a grain of salt shatters and never bends. This is a model: real ions are not hard balls."
            : "In a metal the outer electrons belong to no one atom. They drift between all the atoms and hold them like glue. Slide the rows as far as you like: the glue is still there. So metal bends and can be beaten into sheets. A model: real metal bends at small faults that move.",
        );
      };
    m2Choose(S, ["Salt", "Metal"], 0, (i) => {
      salt = i === 0;
      draw();
    });
    S.slider("Push the top rows", [0, 1, slid, 0.05], " step", (v) => {
      slid = v;
      draw();
    });
    S.frame((dt) => {
      if (S.calm || salt) return;
      time += dt;
      draw();
    });
  },
};

/* chemistry.carbon-chemistry: lactic acid and its mirror twin. The four different groups on the middle carbon */
const M3_GROUPS = [
  ["H", 0xffffff, 0.3, [0, 1, 0]],
  ["OH", 0xff4338, 0.42, [0, -0.333, 0.943]],
  ["CH₃", 0x7d8596, 0.5, [-0.816, -0.333, -0.471]],
  ["COOH", 0xf2a03d, 0.56, [0.816, -0.333, -0.471]],
];
// the molecule as balls and sticks; flip gives the mirror twin, faint a see-through one
const m3Handed = (T, flip, faint) => {
  const g = new T.Group(),
    look = faint ? { transparent: true, opacity: 0.3, depthWrite: false } : {},
    stick = simMat(T, 0xcfd6e4, 0.6, look);
  g.add(m3Ball(T, 0.45, 0x3d4350, [0, 0, 0], look));
  g.userData.ends = M3_GROUPS.map(([, color, r, [x, y, z]]) => {
    const p = [x * 1.5 * (flip ? -1 : 1), y * 1.5, z * 1.5],
      ball = m3Ball(T, r, color, p, look);
    g.add(ball, simRod(T, [0, 0, 0], p, 0.08, stick));
    return ball;
  });
  return g;
};
SIMS["mirror-twins"] = {
  title: "Mirror twins: left-hand and right-hand molecules",
  run(S) {
    const { T, scene } = S,
      LEFT = -2.2,
      left = m3Handed(T, false),
      panel = elfPanel(S, 2, 12),
      tags = M3_GROUPS.map(([name]) => [S.label(name, [0, 0, 0], 0.6), S.label(name, [0, 0, 0], 0.6)]),
      mirror = lifeMesh(
        T,
        new T.PlaneGeometry(4.6, 4.6),
        lifeMat(T, 0x9fd8ff, 0.18, { side: T.DoubleSide, depthWrite: false }),
        [0, 0, 0],
      ),
      a = new T.Vector3(),
      b = new T.Vector3();
    let twin = null,
      ghost = null,
      copy = false,
      turn = 100,
      tip = 20;
    left.position.x = LEFT;
    mirror.rotation.y = Math.PI / 2;
    scene.add(left, mirror);
    S.label("mirror", [0, 2.7, 0], 0.7);
    S.label("turn this one", [2.2, -2.7, 0], 0.75);
    m3View(S, [2, 1.4, 10.5], [0, -0.3, 0], 5, 20);
    const draw = () => {
      let same = 0;
      for (const g of [twin, ghost]) g.rotation.set((tip * Math.PI) / 180, (turn * Math.PI) / 180, 0);
      scene.updateMatrixWorld(true);
      M3_GROUPS.forEach((_, k) => {
        left.userData.ends[k].getWorldPosition(a);
        ghost.userData.ends[k].getWorldPosition(b);
        if (a.distanceTo(b) < 0.5) same++;
        tags[k][0].position.copy(a).setY(a.y + 0.62);
        twin.userData.ends[k].getWorldPosition(b);
        tags[k][1].position.copy(b).setY(b.y + 0.62);
      });
      panel.set([`Groups that land in place: ${same} of 4`, copy ? "an exact copy" : "a mirror twin"]);
      S.say(
        copy
          ? same === 4
            ? "All four groups land in place. An exact copy can always be turned to fit."
            : "This one is an exact copy, not a mirror twin. Turn it until its faint shadow on the left fits all four groups."
          : same >= 2
            ? "Two groups fit, and the other two have swapped places. However you turn a mirror twin, it never fits, just as a left hand never fits a right-hand glove. Living beings mostly build and use only one of the two hands."
            : "This is lactic acid, the acid in curd: a carbon holding four different groups. Its mirror twin has the same atoms and the same joins. Turn the twin: its faint shadow lies over the first molecule. Can you make all four groups fit?",
      );
    };
    m2Choose(S, ["Mirror twin", "Exact copy"], 0, (i) => {
      copy = i === 1;
      scene.remove(twin, ghost);
      twin = m3Handed(T, !copy);
      ghost = m3Handed(T, !copy, true);
      twin.position.x = -LEFT;
      ghost.position.x = LEFT;
      scene.add(twin, ghost);
      draw();
    });
    S.slider("Turn", [0, 360, turn, 5], "°", (v) => {
      turn = v;
      draw();
    });
    S.slider("Tip", [0, 360, tip, 5], "°", (v) => {
      tip = v;
      draw();
    });
  },
};

/* chemistry.acids-and-bases: drops of acid into plain water and into water with a buffer */
const M3_BUFFER = { each: 0.01, drop: 0.001, ka: 10 ** -7.2 }; // moles per litre of each half of the pair and of acid in a drop
// the pH after `drops` of strong acid, found by balancing the plus and minus charges: H⁺ + Na⁺ = OH⁻ + A⁻ + Cl⁻
const m3BufferPh = (drops, buffered) => {
  const pair = buffered ? M3_BUFFER.each : 0;
  let lo = 0,
    hi = 14;
  for (let i = 0; i < 40; i++) {
    const ph = (lo + hi) / 2,
      h = 10 ** -ph,
      net = h + pair - 1e-14 / h - (2 * pair * M3_BUFFER.ka) / (M3_BUFFER.ka + h) - drops * M3_BUFFER.drop;
    if (net > 0) lo = ph;
    else hi = ph;
  }
  return (lo + hi) / 2;
};
const M3_INDICATOR = [
  [2.5, 0xe53935],
  [4.5, 0xf6893a],
  [6, 0xf2d13c],
  [7, 0x55b04a],
  [8.5, 0x2f8fd0],
];
SIMS["buffer-sponge"] = {
  title: "The buffer: a sponge for acid",
  run(S) {
    const { T, scene } = S,
      FULL = M3_BUFFER.each / M3_BUFFER.drop, // drops the buffer can take
      glasses = [-1.9, 1.9].map((x) => {
        const g = chemGlass(T, 1.25, 2.8, 0x55b04a, 0.75);
        g.group.position.x = x;
        scene.add(g.group, simShape(T, new T.CylinderGeometry(0.09, 0.05, 0.9, 10), 0xdddddd, [x, 4.3, 0]));
        return g;
      }),
      drips = [-1.9, 1.9].map((x) => m3Ball(T, 0.11, 0xe53935, [x, 3.5, 0])),
      tags = [-1.9, 1.9].map((x) => S.label("", [x, 3.15, 1.3], 0.6)),
      catchers = m2Many(T, new T.SphereGeometry(0.17, 14, 10), simMat(T, 0xffffff, 0.4), FULL),
      panel = elfPanel(S, 2, 11.5);
    let drops = 4,
      time = 0;
    chemBench(S, 9, 5);
    scene.add(...drips, catchers.mesh);
    S.label("plain water", [-1.9, -0.5, 1.4], 0.75);
    S.label("water + buffer", [1.9, -0.5, 1.4], 0.75);
    m3View(S, [0, 3.2, 11], [0, 1.7, 0], 6, 20);
    const draw = () => {
      const ph = [m3BufferPh(drops, false), m3BufferPh(drops, true)],
        used = Math.min(FULL, drops);
      glasses.forEach((g, i) => g.liquid.material.color.copy(chemRamp(T, M3_INDICATOR, ph[i])));
      tags.forEach((t, i) => t.userData.set(`pH ${ph[i].toFixed(1)}`));
      for (let k = 0; k < FULL; k++)
        catchers.put(
          k,
          [1.9 + ((k % 5) - 2) * 0.42, 0.55 + Math.floor(k / 5) * 0.45, 1.3],
          1,
          [0, 0, 0],
          k < used ? 0xf6893a : 0x7fd0ff,
        );
      catchers.done();
      panel.set([`Drops of acid in each glass: ${drops}`, `Buffer left: ${FULL - used} of ${FULL}`]);
      S.say(
        drops === 0
          ? "Two glasses, both coloured by an indicator that is green near pH 7. The right one also holds a buffer: a pair of chemicals (the pale blue balls) that can catch acid. Add drops of acid to both."
          : drops < FULL
            ? "One drop turns the plain water strongly acid. In the other glass each drop is caught by the buffer (a ball turns orange), so the pH hardly moves. Your blood holds its pH this way, with a buffer made from carbon dioxide."
            : "The buffer is used up, every ball is orange, and now the pH drops fast. A buffer holds the pH steady, but only up to its limit. The balls are a model: a real glass holds countless buffer pairs.",
      );
    };
    S.slider("Drops of acid", [0, 16, drops, 1], "", (v) => {
      drops = v;
      draw();
    });
    S.frame((dt) => {
      if (S.calm) return;
      time = (time + dt) % 1.2;
      drips.forEach((d) => (d.position.y = 3.75 - time * time * 1.1));
    });
  },
};

/* chemistry.chemistry-of-earth-and-space: smoke, rain and two lakes, one on limestone and one on granite */
SIMS["two-lakes"] = {
  title: "Acid rain and two lakes",
  run(S) {
    const { T, scene } = S,
      LAKES = [
        { x: -0.6, bed: 0xefe6c4, name: "limestone bed" },
        { x: 3.4, bed: 0x8f8590, name: "granite bed" },
      ],
      rnd = simRandom(5),
      rain = m2Many(T, new T.SphereGeometry(1, 6, 5), new T.MeshBasicMaterial({ color: 0xbfe2ff }), 70),
      rainAt = Array.from({ length: 70 }, () => [-2.4 + rnd() * 7.6, rnd(), -1 + rnd() * 2.6]),
      puffs = Array.from({ length: 8 }, (_, i) =>
        m3Ball(T, 0.32 + i * 0.05, 0x77705f, [-4.4 + i * 0.62, 2.9 + i * 0.28 - i * i * 0.012, 0], {
          transparent: true,
          opacity: 0.8,
        }),
      ),
      cloud = [-1.5, -0.4, 0.8, 2, 3.2, 4.2].map((x, i) =>
        m3Ball(T, 0.85 + (i % 2) * 0.25, 0xffffff, [x, 5 + (i % 2) * 0.25, 0]),
      ),
      water = LAKES.map((l) => simShape(T, new T.CylinderGeometry(1.45, 1.45, 0.1, 36), 0x3f9ad6, [l.x, 0.06, 0.6])),
      fishes = LAKES.map((l) =>
        Array.from({ length: 5 }, (_, k) => {
          const f = m3Ball(T, 0.16, 0xff9a3d, [l.x, 0.16, 0.6]);
          f.scale.set(1.7, 0.6, 0.7);
          f.userData = { a: k * 1.26, r: 0.45 + (k % 3) * 0.3 };
          return f;
        }),
      ),
      rainTag = S.label("", [1.4, 3.3, 1.6], 0.9),
      lakeTags = LAKES.map((l) => S.label("", [l.x + (l.x < 0 ? -0.5 : 0.5), 1.1, 2.3], 0.75));
    let smoke = 6,
      numbers = false,
      time = 0;
    scene.add(
      m3Box(T, [12, 0.4, 6], 0x6aa85a, [0.5, -0.2, 0.3]),
      m3Box(T, [1.8, 1.2, 1.4], 0xb5653f, [-4.6, 0.6, 0]),
      simShape(T, new T.CylinderGeometry(0.22, 0.3, 2.6, 14), 0x8a4a34, [-4.4, 1.3, 0]),
      ...LAKES.map((l) => simShape(T, new T.CylinderGeometry(1.75, 1.75, 0.08, 36), l.bed, [l.x, 0.03, 0.6])),
      ...water,
      ...fishes.flat(),
      ...puffs,
      ...cloud,
      rain.mesh,
    );
    LAKES.forEach((l) => S.label(l.name, [l.x + (l.x < 0 ? -0.3 : 0.5), -0.8, 2.6], 0.75));
    S.label("chimney", [-4.6, 2.9, 0], 0.7);
    m3View(S, [0.6, 5.2, 13.5], [0.6, 2.2, 0], 7, 26);
    const rainPh = () => 5.6 - smoke * 0.14,
      lakePh = (i) => (i ? 6.6 - smoke * 0.21 : 8 - smoke * 0.03),
      draw = () => {
        puffs.forEach((p, i) => (p.visible = i < Math.round((smoke / 10) * 8)));
        cloud.forEach((c) => c.material.color.set(0xffffff).lerp(new T.Color(0x8d8873), smoke / 12));
        rain.mesh.material.color.set(0xbfe2ff).lerp(new T.Color(0xe6d36a), smoke / 10);
        rainAt.forEach(([x, y, z], i) => rain.put(i, [x, 0.3 + ((y + time * 0.9) % 1) * 4, z], [0.035, 0.16, 0.035]));
        rain.done();
        rainTag.userData.set(
          numbers ? `rain: pH about ${rainPh().toFixed(1)}` : smoke < 1.5 ? "rain: a little acid" : "acid rain",
        );
        LAKES.forEach((l, i) => {
          const ph = lakePh(i),
            alive = Math.round(simClamp((ph - 4.8) / 1.2) * 5);
          fishes[i].forEach((f, k) => {
            const a = f.userData.a + time * 0.5;
            f.visible = k < alive;
            f.position.set(l.x + Math.cos(a) * f.userData.r, 0.16, 0.6 + Math.sin(a) * f.userData.r);
            f.rotation.y = -a - Math.PI / 2;
          });
          water[i].material.color.set(0x3f9ad6).lerp(new T.Color(0x9fe6ee), simClamp((6.6 - ph) / 2));
          lakeTags[i].userData.set(
            numbers
              ? `pH about ${ph.toFixed(1)}`
              : alive === 5
                ? "fishes do well"
                : alive
                  ? "fewer fishes"
                  : "no fishes left",
          );
        });
        S.say(
          smoke < 1.5
            ? "Even clean rain is a little acid, because carbon dioxide from the air dissolves in each drop. Both lakes are fine. Now send up smoke from burning coal."
            : `Gases in the smoke dissolve in the cloud drops and make far stronger acids. ${
                lakePh(1) < 4.95
                  ? "Granite cannot cancel acid, so that lake has turned too acid for its fishes. Such a lake can look beautifully clear. "
                  : "Granite cannot cancel acid, so that lake is turning acid. "
              }Limestone dissolves a little and cancels the acid, so its lake hardly changes. The same rain slowly eats marble buildings.`,
        );
      };
    S.slider("Smoke", [0, 10, smoke, 0.5], "", (v) => {
      smoke = v;
      draw();
    });
    S.toggle("Show pH numbers", false, (on) => {
      numbers = on;
      draw();
    });
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
  },
};

/* chemistry.electrochemistry: a lithium-ion cell being charged and used */
SIMS["lithium-ion-cell"] = {
  title: "Inside a phone battery",
  run(S) {
    const { T, scene } = S,
      N = 16,
      WIRE = [
        [-2.6, 2.1, 0],
        [-2.6, 3.5, 0],
        [2.6, 3.5, 0],
        [2.6, 2.1, 0],
      ],
      // each ion has a place between the graphite layers (left) and a place between the oxide layers (right)
      ions = Array.from({ length: N }, (_, i) => {
        const y = -1.2 + (i % 4) * 0.8,
          x = 1.5 + Math.floor(i / 4) * 0.72,
          ball = m3Ball(T, 0.2, 0xc77dff, [x, y, 0.3]);
        return { ball, from: [x, y], to: [-x, y], k: 0 };
      }),
      electrons = m2Many(T, new T.SphereGeometry(0.11, 10, 8), new T.MeshBasicMaterial({ color: 0xffe14a }), 10),
      flow = simArrow(S, 0xffe14a, 0.08),
      swim = simArrow(S, 0xc77dff, 0.08),
      panel = elfPanel(S, 3, 12.5),
      order = ions.map((_, i) => (i * 7) % N); // which ion goes across first
    let charge = 0.7,
      way = -1,
      going = 0,
      time = 0,
      meter = null;
    for (let i = 0; i < 5; i++)
      scene.add(
        m3Box(T, [3, 0.12, 1.6], 0x8a909c, [-2.6, -1.6 + i * 0.8, 0]),
        m3Box(T, [3, 0.12, 1.6], 0x4f7fc4, [2.6, -1.6 + i * 0.8, 0]),
      );
    scene.add(
      lifeMesh(T, new T.BoxGeometry(8.6, 4, 1.9), lifeMat(T, 0xbfe9ff, 0.08, { depthWrite: false }), [0, 0, 0]),
      lifeMesh(T, new T.BoxGeometry(0.1, 3.9, 1.8), lifeMat(T, 0xffffff, 0.45), [0, 0, 0]),
      simTube(T, WIRE, 0.06, simMat(T, 0xc9803a, 0.4), 40),
      m3Box(T, [1, 0.55, 0.2], 0x222831, [0, 3.5, 0]),
      ...ions.map((i) => i.ball),
      electrons.mesh,
    );
    S.label("graphite layers", [-2.5, -2.6, 1], 0.85);
    S.label("metal oxide", [2.6, -2.6, 1], 0.85);
    S.label("phone", [0, 2.85, 0], 0.7);
    S.label("purple: lithium ions", [0, -3.6, 1], 0.95);
    m3View(S, [0, 2, 13.5], [0, 1.2, 0], 7, 24);
    const draw = () => {
      const inGraphite = Math.round(charge * N);
      ions.forEach((ion, i) => {
        const goal = order[i] < inGraphite ? 1 : 0;
        ion.k = S.calm ? goal : simClamp(ion.k + Math.sign(goal - ion.k) * 0.03);
        const e = simEase(ion.k, 0, 1);
        ion.ball.position.set(simMix(ion.from[0], ion.to[0], e), simMix(ion.from[1], ion.to[1], e), 0.3);
      });
      // the electrons go round by the wire, the same way as the ions go through the liquid
      for (let k = 0; k < 10; k++) {
        const u = (((k / 10 - time * 0.25 * way) % 1) + 1) % 1,
          at = u < 0.2 ? [-2.6, 2.1 + u * 7] : u < 0.8 ? [-2.6 + (u - 0.2) * 8.67, 3.5] : [2.6, 3.5 - (u - 0.8) * 7];
        electrons.put(k, [at[0], at[1], 0.12]);
      }
      electrons.done();
      flow.set(way * 1.9, 4.15, 0, -way * 1.3, 0, 0);
      swim.set(way * 0.65, -2.9, 0.9, -way * 1.3, 0, 0);
      panel.set([
        `Charge: ${Math.round(charge * 100)}%`,
        `Lithium in the graphite: ${inGraphite} of ${N}`,
        way > 0 ? "Charging: yellow electrons go left" : "In use: yellow electrons go right",
      ]);
      S.say(
        way > 0
          ? "Charging: the charger pushes electrons along the wire to the graphite, and lithium ions swim through the liquid to join them. Recharging runs the battery's reaction backwards. A model: a real cell has far more layers, rolled thin."
          : "In use: lithium ions leave the graphite and swim back to the oxide layers. Their electrons cannot cross the middle wall, so they go round by the wire, through the phone, and that is the current. A swollen battery is dangerous: stop using it and tell a grown-up.",
      );
    };
    meter = S.slider("Charge", [0, 1, charge, 0.05], "", (v) => {
      if (v !== charge) way = v > charge ? 1 : -1;
      charge = v;
      draw();
    });
    // a tap runs the cell by itself (a child who asked for less motion steps it instead)
    const run = (dir) => {
      if (S.calm) return meter.set(simClamp(charge + dir * 0.2));
      going = dir;
    };
    S.buttons([
      ["Use the phone", () => run(-1)],
      ["Plug in", () => run(1)],
    ]);
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      if (going) {
        const next = simClamp(charge + going * dt * 0.12);
        if (next === charge) going = 0;
        else meter.set(Math.round(next * 200) / 200);
      }
      draw();
    });
  },
};

/* chemistry.polymers: short cotton fibres twisted into a thread, on a takli */
SIMS["wisp-and-thread"] = {
  title: "From a wisp of cotton to a thread",
  run(S) {
    const { T, scene } = S,
      N = 34,
      rnd = simRandom(3),
      fibres = Array.from({ length: N }, (_, i) => ({
        x: -3.2 + (i / (N - 1)) * 6.4,
        a: rnd() * 6.3,
        r: 0.15 + rnd() * 0.6,
        mesh: new T.Mesh(new T.BufferGeometry(), simMat(T, i % 3 ? 0xf6f1e4 : 0xdccfae, 0.9)),
      })),
      takli = new T.Group(),
      pulls = [simArrow(S, 0xff8a5c, 0.1), simArrow(S, 0xff8a5c, 0.1)],
      panel = elfPanel(S, 3, 12),
      takliTag = S.label("takli", [4.6, 1.2, 0], 0.7);
    let twist = 3.5,
      long = 2.5,
      pull = 3;
    takli.add(
      simRod(T, [-0.2, 0, 0], [1.5, 0, 0], 0.05, simMat(T, 0x8a5a2b)),
      simRod(T, [0.7, 0, 0], [0.82, 0, 0], 0.75, simMat(T, 0xc9a25a)),
      m3Ball(T, 0.1, 0x7a2e1d, [0.84, 0.55, 0]),
    );
    scene.add(takli, ...fibres.map((f) => f.mesh));
    m3View(S, [0.4, 1.2, 13], [0.4, 0.4, 0], 5, 24);
    const draw = () => {
      const grip = 10 * (twist / 6) * (long / 4),
        slips = pull > grip + 0.01,
        gap = slips ? Math.min(2.4, 1 + (pull - grip) * 0.3) : 0,
        squeeze = 1 - 0.6 * (twist / 6);
      fibres.forEach((f) => {
        const cx = f.x + (f.x < 0 ? -gap / 2 : gap / 2),
          pts = [];
        for (let k = 0; k <= 8; k++) {
          const x = f.x + (k / 8 - 0.5) * long * 0.8,
            a = f.a + twist * x * 0.9;
          pts.push([cx + x - f.x, Math.cos(a) * f.r * squeeze, Math.sin(a) * f.r * squeeze]);
        }
        simReshape(f.mesh, simPipe(T, pts, 0.05, 24));
      });
      takli.position.x = 3.6 + long * 0.4 + gap / 2;
      takli.rotation.x = twist * 2;
      takliTag.position.x = takli.position.x + 0.4;
      pulls[0].set(-3.8 - long * 0.4 - gap / 2, 0, 0, -0.3 - pull * 0.14, 0, 0);
      pulls[1].set(takli.position.x + 1.7, 0, 0, 0.3 + pull * 0.14, 0, 0);
      panel.set([
        `Pull: ${pull}`,
        `Grip from twist: ${grip.toFixed(1)}`,
        slips ? "The fibres SLIP apart" : "The thread HOLDS",
      ]);
      S.say(
        twist === 0
          ? "A loose wisp of cotton. Each fibre is only a few centimetres long, and nothing holds one to the next, so the lightest pull slides them apart."
          : slips
            ? "The pull is stronger than the grip, so the fibres slide past each other. More twist, or longer fibres that overlap more, would hold. (The numbers only compare pull with grip.)"
            : "Twist wraps the short fibres round each other and squeezes them, so they rub and grip. Now they share the pull and make one long thread. Hand spinners in India have spun cotton like this, on the takli and the charkha, for over four thousand years.",
      );
    };
    S.slider("Twist", [0, 6, twist, 0.25], " turns", (v) => {
      twist = v;
      draw();
    });
    S.slider("Fibre length", [1, 4, long, 0.25], " cm", (v) => {
      long = v;
      draw();
    });
    S.slider("Pull", [0, 10, pull, 0.5], "", (v) => {
      pull = v;
      draw();
    });
  },
};

/* the-very-small.molecules: ethanol and dimethyl ether, the same nine atoms joined two ways */
// dimethyl ether from its measured bond lengths (C–O 1.41 Å, C–H 1.09 Å) and its angle at the oxygen (112°)
const m3Ether = () => {
  const atoms = [
      ["O", 0, 0.45, 0],
      ["C", -1.167, -0.34, 0],
      ["C", 1.167, -0.34, 0],
    ],
    bonds = [
      [0, 1],
      [0, 2],
    ];
  for (const c of [1, 2]) {
    const [, x, y] = atoms[c],
      far = Math.hypot(x, y - 0.45),
      ux = -x / far, // the way to the oxygen
      uy = (0.45 - y) / far;
    // three hydrogens spread round the far side of the carbon, each 109.5° from the oxygen
    for (let k = 0; k < 3; k++) {
      const a = Math.PI + (k * 2 * Math.PI) / 3,
        out = 1.09 * 0.943,
        back = -1.09 * 0.333;
      atoms.push([
        "H",
        x + back * ux - out * Math.cos(a) * uy,
        y + back * uy + out * Math.cos(a) * ux,
        out * Math.sin(a),
      ]);
      bonds.push([c, atoms.length - 1]);
    }
  }
  return { atoms, bonds };
};
const M3_ISOMERS = [
  { name: "ethanol", boils: 78, x: -2.7 },
  { name: "dimethyl ether", boils: -25, x: 2.7 },
];
SIMS["same-atoms-two-ways"] = {
  title: "Same atoms, two molecules",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(9),
      jars = M3_ISOMERS.map((m, i) => {
        const built = moleculeBuild(T, i ? m3Ether() : MOLECULES.find((mol) => mol.name === "Ethanol")),
          liquid = simShape(T, new T.CylinderGeometry(0.95, 0.95, 0.9, 28), 0x6fb7e8, [m.x, -2.75, 0]),
          gas = m2Many(T, new T.SphereGeometry(0.08, 8, 6), simMat(T, 0xbfe6ff), 14);
        built.size(0.3);
        built.group.position.set(m.x, 1.5, 0);
        built.group.scale.setScalar(0.85);
        built.group.rotation.y = 0.5;
        scene.add(
          built.group,
          liquid,
          gas.mesh,
          lifeMesh(
            T,
            new T.CylinderGeometry(1, 1, 2.2, 28, 1, true),
            lifeMat(T, 0xdfefff, 0.2, { side: T.DoubleSide, depthWrite: false }),
            [m.x, -2.1, 0],
          ),
        );
        S.label(m.name, [m.x, -0.4, 0], 0.9);
        return {
          liquid,
          gas,
          tag: S.label("", [m.x, -3.7, 0], 0.85),
          spots: Array.from({ length: 14 }, () => [rnd(), rnd(), rnd()]),
        };
      }),
      panel = elfPanel(S, 2, 13);
    let temp = 25,
      time = 0;
    m3View(S, [0, 0.6, 13.5], [0, 0.2, 0], 6, 24);
    const draw = () => {
      const isGas = M3_ISOMERS.map((m) => temp > m.boils);
      jars.forEach((j, i) => {
        j.liquid.visible = !isGas[i];
        j.gas.mesh.visible = isGas[i];
        j.spots.forEach(([a, b, c], k) => {
          const turn = a * 6.3 + time * (0.6 + c),
            r = 0.15 + b * 0.7;
          j.gas.put(k, [
            M3_ISOMERS[i].x + Math.cos(turn) * r,
            -3.05 + ((c + time * 0.25 * (0.5 + a)) % 1) * 1.9,
            Math.sin(turn) * r,
          ]);
        });
        j.gas.done();
        j.tag.userData.set(isGas[i] ? "a gas" : "a liquid");
      });
      panel.set(["Both are C₂H₆O", `Jars at ${temp} °C`]);
      S.say(
        (isGas[0]
          ? "Above 78 °C both are gases, yet they are still two different substances. "
          : isGas[1]
            ? "The same nine atoms, joined two ways. In ethanol the red oxygen sits at the end and holds a hydrogen, which lets the molecules cling to each other: a liquid. In dimethyl ether the oxygen sits in the middle and cannot cling: a gas. "
            : "Below about −25 °C even dimethyl ether is a liquid. But the two still boil at very different warmths, because they are joined differently. ") +
          "Grey is carbon, white is hydrogen. A model.",
      );
    };
    S.slider("Warmth", [-40, 100, temp, 5], " °C", (v) => {
      temp = v;
      draw();
    });
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
  },
};

/* the-very-small.nucleus: alpha, beta and gamma rays meet paper, aluminium and lead */
const M3_RAYS = [
  { name: "alpha", what: "2 protons, 2 neutrons", y: 1.5, color: 0xff5a4d, r: 0.17, n: 5, speed: 0.12, stopsAt: 1 },
  { name: "beta", what: "a fast electron", y: 0, color: 0x5aa9ff, r: 0.09, n: 8, speed: 0.3, stopsAt: 2 },
  { name: "gamma", what: "high-energy light", y: -1.5, color: 0xffe14a, r: 0.06, n: 40, speed: 0.5, stopsAt: 9 },
];
const M3_BARRIERS = [
  { name: "nothing in the way", thick: 0 },
  { name: "a sheet of paper", thick: 0.04, color: 0xfafafa },
  { name: "aluminium, a few mm", thick: 0.22, color: 0xb9c0c9 },
  { name: "thick lead", thick: 1.1, color: 0x5b6477 },
];
SIMS["three-rays-stopper"] = {
  title: "Alpha, beta, gamma: what stops each ray",
  run(S) {
    const { T, scene } = S,
      rays = M3_RAYS.map((ray) => ({
        ...ray,
        dots: m2Many(T, new T.SphereGeometry(1, 12, 8), new T.MeshBasicMaterial({ color: ray.color }), ray.n),
        lamp: m3Ball(T, 0.3, 0x333a48, [4.55, ray.y, 0.3]),
        tag: S.label("", [-2.4, ray.y + 0.65, 0], 1),
      })),
      wall = m3Box(T, [1, 4.6, 1.6], 0xffffff, [0, 0, 0]),
      wallTag = S.label("", [0, 2.95, 0], 0.9),
      panel = elfPanel(S, 3, 13);
    let barrier = 1,
      names = false,
      time = 0;
    scene.add(
      m3Box(T, [1, 4.6, 1.6], 0x39414f, [-4.9, 0, 0]),
      m3Box(T, [0.4, 4.6, 1.6], 0x202633, [4.9, 0, 0]),
      wall,
      ...rays.flatMap((r) => [r.dots.mesh, r.lamp]),
    );
    S.label("source", [-4.9, -2.75, 0], 0.7);
    S.label("counter", [4.6, -2.75, 0], 0.7);
    m3View(S, [0, 0.8, 13.5], [0, 0.2, 0], 6, 24);
    const draw = () => {
      const b = M3_BARRIERS[barrier];
      wall.visible = barrier > 0;
      wall.scale.x = b.thick || 1;
      if (barrier) wall.material.color.set(b.color);
      wallTag.userData.set(b.name);
      rays.forEach((ray) => {
        const stopped = barrier >= ray.stopsAt,
          weak = ray.stopsAt === 9 && barrier === 3;
        for (let k = 0; k < ray.n; k++) {
          const x = -4.3 + ((k / ray.n + time * ray.speed) % 1) * 8.6,
            past = x > -b.thick / 2,
            wave = ray.stopsAt === 9 ? Math.sin(x * 7 - time * 9) * 0.16 : 0;
          ray.dots.put(k, [x, ray.y + wave, 0], stopped && past ? 0 : ray.r * (weak && past ? (k % 4 ? 0 : 0.8) : 1));
        }
        ray.dots.done();
        ray.lamp.material.color.set(stopped ? 0x333a48 : weak ? 0x4f7a3a : 0x7dff5a);
        ray.tag.userData.set(names ? ray.what : ray.name);
      });
      panel.set(
        rays.map(
          (ray) =>
            `${ray.name}: ${barrier >= ray.stopsAt ? "stopped" : ray.stopsAt === 9 && barrier === 3 ? "a little gets through" : "gets through"}`,
        ),
      );
      S.say(
        [
          "An unstable nucleus can throw out three kinds of ray. With nothing in the way, all three reach the counter. (In real air, alpha particles stop after a few centimetres.)",
          "A sheet of paper stops alpha particles. They are big and strongly charged, so they hit something at once. The dead outer layer of your skin stops them too.",
          "A few millimetres of aluminium stop beta particles as well. Gamma rays go straight on.",
          "Thick lead stops most gamma rays, but never quite all: each extra layer only stops a share of what is left.",
        ][barrier] +
          (names
            ? " Alpha and beta are particles of matter. Gamma is not: it is light, of far higher energy than the light we see."
            : " Drawn slow and huge: this is a model."),
      );
    };
    S.slider("Barrier", [0, 3, barrier, 1], "", (v) => {
      barrier = v;
      draw();
    });
    S.toggle("What each ray is", false, (on) => {
      names = on;
      draw();
    });
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
  },
};

/* the-very-small.atoms: alpha particles shot at gold atoms (Geiger and Marsden, 1909) */
const M3_FOIL = { push: 0.015, gap: 1.6, atom: 0.7 }; // how hard the centre pushes, the space between atoms, the size of an atom
// the path of one particle shot from the left at height y0: { pts: [[x, y], …], turned (degrees) }. Outside an atom the
// electrons cancel the push of the centre. `spread` is the old idea: the plus charge spread all through the atom
const m3Shot = (y0, spread) => {
  const { push, gap, atom } = M3_FOIL,
    pts = [[-5, y0]];
  let x = -5,
    y = y0,
    vx = 1,
    vy = 0;
  for (let i = 0; i < 6000 && Math.hypot(x, y) < 5.4; i++) {
    const dy = y - simClamp(Math.round(y / gap), -2, 2) * gap, // from the nearest centre
      r = Math.hypot(x, dy),
      f = r < atom ? (spread ? (push * r) / atom ** 3 : push / (r * r)) / r : 0,
      dt = simClamp(r * 0.05, 0.0004, 0.03);
    vx += f * x * dt;
    vy += f * dy * dt;
    x += vx * dt;
    y += vy * dt;
    const [px, py] = pts[pts.length - 1];
    if (Math.hypot(x - px, y - py) > 0.09) pts.push([x, y]);
  }
  return { pts, turned: Math.abs((Math.atan2(vy, vx) * 180) / Math.PI), out: Math.atan2(y, x) };
};
SIMS["gold-foil"] = {
  title: "The hidden centre of the atom",
  run(S) {
    const { T, scene } = S,
      PATH = 130,
      atoms = [-2, -1, 0, 1, 2].map((n) =>
        lifeMesh(T, new T.SphereGeometry(M3_FOIL.atom, 28, 18), lifeMat(T, 0xffd76a, 0.22, { depthWrite: false }), [
          0,
          n * M3_FOIL.gap,
          0,
        ]),
      ),
      centres = [-2, -1, 0, 1, 2].map((n) => m3Ball(T, 0.06, 0xffb020, [0, n * M3_FOIL.gap, 0])),
      path = m2Many(T, new T.SphereGeometry(0.055, 8, 6), new T.MeshBasicMaterial({ color: 0xff6a5a }), PATH),
      flashes = m2Many(T, new T.SphereGeometry(0.09, 8, 6), new T.MeshBasicMaterial({ color: 0x9dff7a }), 200),
      gun = m3Box(T, [0.7, 0.3, 0.3], 0x8892a6, [-5.3, 0, 0]),
      panel = elfPanel(S, 2, 15),
      rnd = simRandom(21);
    let aim = 0.02,
      spread = false,
      counts = null;
    scene.add(
      ...atoms,
      ...centres,
      path.mesh,
      flashes.mesh,
      gun,
      lifeMesh(T, new T.TorusGeometry(5.5, 0.05, 8, 80), lifeMat(T, 0x7f8aa3, 0.7), [0, 0, 0]),
    );
    S.label("gold atoms", [1.9, 3.6, 0], 0.9);
    S.label("glowing screen", [3.2, -5.2, 0], 0.9);
    m3View(S, [0, 0, 15.5], [0, 0, 0], 6, 28);
    const draw = () => {
      const shot = m3Shot(aim, spread);
      for (let k = 0; k < PATH; k++) {
        const p = shot.pts[Math.round((k / (PATH - 1)) * (shot.pts.length - 1))];
        path.put(k, [p[0], p[1], 0]);
      }
      path.done();
      gun.position.y = aim;
      centres.forEach((c) => (c.visible = !spread));
      atoms.forEach((a) => (a.material.opacity = spread ? 0.45 : 0.22));
      for (let k = 0; k < 200; k++)
        flashes.put(
          k,
          counts ? [Math.cos(counts.out[k]) * 5.5, Math.sin(counts.out[k]) * 5.5, 0] : [0, 0, 0],
          counts ? 1 : 0,
        );
      flashes.done();
      panel.set(
        counts
          ? [`Of 200 shots: ${counts.bent} turned a lot,`, `${counts.back} of those came back`]
          : [
              `This shot turns ${Math.round(shot.turned)}°`,
              spread ? "old idea: charge spread out" : "new idea: a tiny centre",
            ],
      );
      S.say(
        spread
          ? "The old idea: the atom's plus charge is spread all through it, like a soft pudding. Then every shot would pass almost straight. But in the real test a few bounced back, so this idea had to go."
          : "Alpha particles are shot at gold atoms. Most pass almost straight: an atom is nearly all empty. Aim at the middle and the shot bounces back off something tiny, heavy and charged, the nucleus. Hans Geiger and Ernest Marsden counted the flashes in 1909. The centre is drawn far too big: really about 1 shot in 8,000 came back.",
      );
    };
    S.slider("Aim", [-0.6, 0.6, aim, 0.005], "", (v) => {
      aim = v;
      counts = null;
      draw();
    });
    S.toggle("Old idea: spread-out charge", false, (on) => {
      spread = on;
      counts = null;
      draw();
    });
    S.buttons([
      [
        "Fire 200",
        () => {
          counts = { bent: 0, back: 0, out: [] };
          for (let k = 0; k < 200; k++) {
            const shot = m3Shot((rnd() - 0.5) * 8, spread);
            if (shot.turned > 10) counts.bent++;
            if (shot.turned > 90) counts.back++;
            counts.out.push(shot.out);
          }
          draw();
        },
      ],
    ]);
  },
};

/* states.dissolving: a torch beam through a solution, a colloid and a suspension */
SIMS["torch-beam"] = {
  title: "The torch beam test",
  run(S) {
    const { T, scene } = S,
      N = 130,
      rnd = simRandom(17),
      bits = m2Many(T, new T.SphereGeometry(1, 8, 6), simMat(T, 0xffffff, 0.8), N),
      spots = Array.from({ length: N }, () => {
        const a = rnd() * 6.3,
          r = Math.sqrt(rnd()) * 1.3;
        return [Math.cos(a) * r, 0.15 + rnd() * 2.5, Math.sin(a) * r, rnd() * 6.3];
      }),
      glow = (x, len, r) => {
        const m = new T.Mesh(
          new T.CylinderGeometry(r, r, len, 16),
          new T.MeshBasicMaterial({ color: 0xfff3a6, transparent: true, depthWrite: false }),
        );
        m.rotation.z = Math.PI / 2;
        m.position.set(x, 1.5, 0);
        scene.add(m);
        return m;
      },
      before = glow(-2.45, 2, 0.26),
      inside = glow(0, 2.9, 0.28),
      after = glow(3.05, 3.2, 0.28),
      spot = new T.Mesh(
        new T.CircleGeometry(0.42, 24),
        new T.MeshBasicMaterial({ color: 0xfff3a6, transparent: true }),
      ),
      kindTag = S.label("", [0, 3.9, 0], 1.5),
      waitTag = S.label("", [0, -0.75, 1.6], 0.8);
    let size = 1,
      wait = 0,
      time = 0;
    spot.rotation.y = -Math.PI / 2;
    spot.position.set(4.62, 1.5, 0);
    chemBench(S, 11.5, 5);
    scene.add(
      bits.mesh,
      spot,
      m3Box(T, [0.25, 3.6, 3.4], 0x39414f, [4.8, 1.8, 0]),
      simRod(T, [-5.2, 1.5, 0], [-3.9, 1.5, 0], 0.26, simMat(T, 0xd24f3d)),
      simRod(T, [-3.9, 1.5, 0], [-3.45, 1.5, 0], 0.36, simMat(T, 0xb9c0c9, 0.3)),
      lifeMesh(
        T,
        new T.CylinderGeometry(1.42, 1.42, 2.8, 36),
        lifeMat(T, 0x8fc8f2, 0.16, { depthWrite: false }),
        [0, 1.4, 0],
      ),
      lifeMesh(
        T,
        new T.CylinderGeometry(1.5, 1.5, 3.1, 36, 1, true),
        lifeMat(T, 0xdfefff, 0.2, { side: T.DoubleSide, depthWrite: false }),
        [0, 1.55, 0],
      ),
    );
    S.label("torch", [-4.5, 0.75, 0], 0.7);
    S.label("wall", [4.8, 3.95, 0], 0.7);
    m3View(S, [0, 3.4, 13.5], [0, 1.5, 0], 6, 24);
    const draw = () => {
      const kind = size < 0.67 ? 0 : size < 1.33 ? 1 : 2,
        sunk = simClamp((wait / 60) * simClamp((size - 1.15) / 0.5)), // only bits big enough sink
        cloudy = 1 - sunk,
        scatter = simSpan(size, 0.5, 0.95) * cloudy,
        through = 1 - simSpan(size, 0.8, 1.9) * 0.95 * cloudy,
        r = 0.018 + size * size * 0.022;
      spots.forEach(([x, y, z, p], k) => {
        const jig = S.calm ? 0 : (0.07 / (1 + size * 2)) * Math.sin(p + time * (5 - size * 2)),
          low = 0.1 + (k % 7) * 0.035;
        bits.put(
          k,
          [x + jig, Math.max(low, y - sunk * 3.2) + (y - sunk * 3.2 > low ? jig : 0), z],
          r,
          [0, 0, 0],
          size < 1.2 ? 0xffffff : 0xa8794a,
        );
      });
      bits.done();
      before.material.opacity = 0.1;
      inside.material.opacity = 0.04 + scatter * 0.7;
      after.material.opacity = 0.1 * through;
      spot.material.opacity = 0.08 + through * 0.92;
      kindTag.userData.set(["solution: salt water", "colloid: milky water", "suspension: muddy water"][kind]);
      waitTag.userData.set(`waited ${wait} min`);
      S.say(
        [
          "Salt has dissolved. Its bits are single ions, far too small to bounce light aside, so the beam crosses unseen and lights the wall. (The dots are drawn so you can see them. Real ones are far too small.) They never settle.",
          "A little milk in water. The bits are tiny drops of fat: too small to see or to sink, but big enough to bounce light sideways, so the beam glows as a path. Dust in a sunbeam does the same.",
          sunk > 0.6
            ? "The mud bits were heavy enough to sink, and the water above has cleared. Dissolved salt and milk drops do not settle like this. Very fine mud can act like a colloid: the three kinds shade into each other."
            : "Muddy water. The bits are big enough to see and to block the light, so little reaches the wall. Now wait, and watch what they do.",
        ][kind],
      );
    };
    S.slider("Size of the bits", [0, 2, size, 0.05], "", (v) => {
      size = v;
      draw();
    });
    S.slider("Wait", [0, 60, wait, 5], " min", (v) => {
      wait = v;
      draw();
    });
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
  },
};

/* air.air-around-us: a full glass turned over with a card on its mouth */
SIMS["card-on-glass"] = {
  title: "The card on the upturned glass",
  run(S) {
    const { T, scene } = S,
      glass = new T.Group(),
      water = simShape(T, new T.CylinderGeometry(0.93, 0.93, 2.3, 32), 0x4aa3e8, [0, 1.15, 0], {
        transparent: true,
        opacity: 0.8,
      }),
      hole = m3Ball(T, 0.13, 0x10131c, [0, -1.2, 0]),
      card = m3Box(T, [2.5, 0.07, 2.2], 0xffd27a, [0, 0, 0]),
      puddle = simShape(T, new T.CylinderGeometry(1.7, 1.7, 0.04, 32), 0x4aa3e8, [0, -3.03, 0]),
      airPush = simArrow(S, 0xffffff, 0.11),
      weight = simArrow(S, 0x8fd0ff, 0.09),
      inPush = simArrow(S, 0xffffff, 0.09),
      around = Array.from({ length: 8 }, () => simArrow(S, 0xd5dbe8, 0.05)),
      panel = elfPanel(S, 2, 13),
      pushTag = S.label("air pushes", [0, 0, 0], 0.8);
    let tip = 180,
      holed = false,
      sizes = false,
      fall = 0;
    water.geometry.translate(0, -1.15, 0); // it drains towards the mouth
    glass.add(
      water,
      hole,
      lifeMesh(
        T,
        new T.CylinderGeometry(1, 1, 2.4, 32, 1, true),
        lifeMat(T, 0xdfefff, 0.25, { side: T.DoubleSide, depthWrite: false }),
        [0, 0, 0],
      ),
      lifeMesh(T, new T.CylinderGeometry(1, 1, 0.08, 32), lifeMat(T, 0xdfefff, 0.4), [0, -1.2, 0]),
    );
    scene.add(glass, card, puddle, m3Box(T, [8, 0.3, 4], 0x7a5a3c, [0, -3.2, 0]));
    around.forEach((a, k) => {
      const t = (k / 8) * 6.283 + 0.39;
      a.set(Math.cos(t) * 3.3, Math.sin(t) * 3.3 + 0.2, 0, -Math.cos(t) * 0.9, -Math.sin(t) * 0.9, 0);
    });
    S.label("air pushes from every side", [0, -3.95, 0], 1.3);
    m3View(S, [0, 0.4, 13], [0, -0.2, 0], 6, 24);
    const draw = () => {
      const a = (tip * Math.PI) / 180,
        out = [-Math.sin(a), Math.cos(a)], // the way the mouth faces
        mouth = [out[0] * 1.24, out[1] * 1.24],
        open = holed && tip > 95; // air gets in above the water, and the mouth faces down
      if (S.calm || !open) fall = open ? 1 : 0;
      glass.rotation.z = a;
      hole.visible = holed;
      water.scale.y = Math.max(0.02, 1 - fall);
      card.position.set(mouth[0], simMix(mouth[1], -3, fall), 0);
      card.rotation.z = a * (1 - fall);
      puddle.visible = fall > 0.5;
      airPush.set(mouth[0] + out[0] * 1.5, mouth[1] + out[1] * 1.5, 0, -out[0] * 1.35, -out[1] * 1.35, 0);
      airPush.g.visible = !open;
      pushTag.visible = !open;
      pushTag.position.set(mouth[0] + out[0] * 1.9, mouth[1] + out[1] * 1.9, 0);
      weight.set(0, 0.1, 1.05, 0, -0.7, 0);
      weight.g.visible = fall < 0.5;
      inPush.set(-out[0] * 2.5, -out[1] * 2.5, 0, out[0] * 1.2, out[1] * 1.2, 0);
      inPush.g.visible = holed;
      panel.set(
        sizes
          ? ["Air on the card: like about 40 kg", "The water weighs: about 1/4 kg"]
          : open
            ? ["Air pushes down AND up", "so the water's weight wins"]
            : ["Air's push on the card: huge", "Water's weight (blue): small"],
      );
      S.say(
        open
          ? "The hole lets air in above the water. Now air pushes down on the water as hard as it pushes up on the card. The pushes cancel, the water's own weight wins, and out it falls."
          : tip < 60
            ? "A glass full to the brim, with a card on top. Air presses on everything, from every side, all the time. Now tip the glass over."
            : holed
              ? "The hole lets air reach the far end of the water. Tip the glass right over and see what that does."
              : "Tipped over, and the card stays! The air pushes on the card far harder than the water presses on it, and no air can get in behind the water to push back. Nothing sucks: it is all push. Try it over a sink.",
      );
    };
    S.slider("Tip the glass", [0, 180, tip, 5], "°", (v) => {
      tip = v;
      draw();
    });
    S.toggle("Hole in the glass's base", false, (on) => {
      holed = on;
      draw();
    });
    S.toggle("Show the sizes", false, (on) => {
      sizes = on;
      draw();
    });
    S.frame((dt) => {
      if (S.calm || !holed || tip <= 95 || fall >= 1) return;
      fall = Math.min(1, fall + dt * 1.6);
      draw();
    });
  },
};

/* changes.fire: a candle flame cut open, blown out and lit again through its smoke, and the same flame with no gravity */
// a see-through glowing shape, lit from inside
const m3Glow = (T, geo, look) =>
  new T.Mesh(geo, new T.MeshBasicMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, ...look }));
// a drop shape, pointed at the top: wide r, tall h
const m3Drop = (T, r, h, look) => {
  const pts = [];
  for (let k = 0; k <= 24; k++) pts.push(new T.Vector2(r * Math.sin(Math.PI * (k / 24) ** 0.62) ** 0.9, (k / 24) * h));
  return m3Glow(T, new T.LatheGeometry(pts, 28), look);
};
SIMS["candle-flame"] = {
  title: "A candle flame, cut open",
  run(S) {
    const { T, scene } = S,
      cutAt = new T.Plane(new T.Vector3(0, 0, -1), 1),
      look = (color, opacity) => ({ color, opacity, clippingPlanes: [cutAt] }),
      tall = new T.Group(),
      round = new T.Group(),
      veil = m3Drop(T, 0.62, 2.5, look(0x4d8dff, 0.35)),
      bright = m3Drop(T, 0.5, 2.25, look(0xffd34d, 0.9)),
      dark = m3Drop(T, 0.27, 1.05, look(0x6b4a2e, 0.95)),
      core = m3Glow(T, new T.SphereGeometry(0.3, 20, 14), look(0x6b4a2e, 0.9)),
      rnd = simRandom(4),
      smoke = m2Many(T, new T.SphereGeometry(1, 10, 8), lifeMat(T, 0xe9edf2, 0.7), 16),
      puffs = Array.from({ length: 16 }, () => [rnd() * 6.3, rnd()]),
      match = new T.Group(),
      names = [
        S.label("yellow: glowing soot", [2.2, 2.2, 0], 1),
        S.label("blue edge: hottest", [-2.2, 1.5, 0], 1),
        S.label("dark: wax gas", [2, 1, 0], 0.9),
      ],
      smokeTag = S.label("white smoke: wax gas", [2.2, 2.2, 0], 1);
    let cut = 0.6,
      gravity = true,
      lit = true,
      jump = 0, // 1 to 0 while the flame runs down the smoke
      relit = false,
      time = 0;
    S.gl.localClippingEnabled = true;
    bright.position.y = 0.2;
    dark.position.y = 0.08;
    bright.renderOrder = 1;
    dark.renderOrder = 2;
    tall.add(veil, bright, dark);
    core.renderOrder = 2;
    round.add(m3Glow(T, new T.SphereGeometry(0.6, 24, 16), look(0x4d8dff, 0.55)), core);
    round.children.forEach((m) => (m.position.y = 0.3));
    tall.position.y = round.position.y = 0.25;
    match.add(simRod(T, [0, 0, 0], [1.3, -0.5, 0], 0.045, simMat(T, 0xd9b98a)), m3Ball(T, 0.2, 0xffb020, [0, 0.05, 0]));
    scene.add(
      tall,
      round,
      match,
      smoke.mesh,
      simShape(T, new T.CylinderGeometry(0.75, 0.75, 2.6, 32), 0xf3ead8, [0, -1.3, 0]),
      simShape(T, new T.CylinderGeometry(0.5, 0.5, 0.03, 28), 0xffe9a8, [0, 0.01, 0], { roughness: 0.15 }),
      simRod(T, [0, 0, 0], [0, 0.5, 0], 0.035, simMat(T, 0x2b2420)),
    );
    S.label("melted wax", [2, -0.2, 0], 0.85);
    S.label("wick", [-1.1, 0.45, 0], 0.7);
    m3View(S, [0, 1.3, 8.6], [0, 0.7, 0], 4, 18);
    const draw = () => {
      const flame = lit && jump === 0;
      cutAt.constant = simMix(0.7, -0.03, cut);
      dark.visible = core.visible = cutAt.constant < 0.3; // the middle shows only once the cut reaches it
      tall.visible = flame && gravity;
      round.visible = flame && !gravity;
      if (!S.calm) tall.scale.set(1 + Math.sin(time * 9) * 0.04, 1 + Math.sin(time * 6.3) * 0.05, 1);
      names.forEach((n, k) => (n.visible = flame && (gravity || k > 0)));
      names[2].visible = flame && dark.visible;
      smokeTag.visible = !flame;
      match.visible = jump > 0;
      // the smoke: a rising trail on Earth, a round puff where nothing is up or down
      puffs.forEach(([a, b], k) => {
        const u = (k + (S.calm ? 0 : (time * 0.6) % 1)) / 16,
          at = gravity
            ? [Math.sin(a + u * 5) * 0.12 * (1 + u * 2), 0.5 + u * 2.6, 0]
            : [Math.cos(a) * (0.3 + b * 0.7), 0.5 + Math.sin(a) * (0.3 + b * 0.7), (b - 0.5) * 0.8];
        smoke.put(k, at, flame || (jump > 0 && u > jump) ? 0 : 0.07 + u * 0.06);
      });
      smoke.done();
      match.position.set(gravity ? 0.1 : 0.9, gravity ? 0.5 + 2.6 * Math.max(jump, 0.05) : 0.6, 0.1);
      S.say(
        !lit || jump > 0
          ? "Blown out. The white smoke is wax gas that the hot wick is still giving off. Now bring a flame near the smoke."
          : relit
            ? "The flame ran down the smoke to the wick! So the smoke is fuel: a flame burns wax gas, not solid wax. Only watch a real candle with a grown-up."
            : gravity
              ? "Heat melts the wax, the wick soaks it up, and the heat turns it to gas (the dark middle). The gas burns where it meets air: blue at the edge, yellow above where tiny bits of soot glow. A model: a real flame has hundreds of steps."
              : "With no gravity nothing is 'up', so the hot gas does not rise and fresh air only drifts in slowly. The flame is a small, dim, blue ball. On Earth, heavier cool air pushes the hot gas up, and that draws in fresh air.",
      );
    };
    S.slider("Cut the flame open", [0, 1, cut, 0.05], "", (v) => {
      cut = v;
      draw();
    });
    S.toggle("No gravity (in a spacecraft)", false, (on) => {
      gravity = !on;
      draw();
    });
    S.buttons([
      [
        "Blow it out",
        () => {
          lit = relit = false;
          jump = 0;
          draw();
        },
      ],
      [
        "Bring a flame",
        () => {
          if (lit) return;
          lit = relit = true;
          jump = S.calm ? 0 : 1;
          draw();
        },
      ],
    ]);
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      jump = Math.max(0, jump - dt * 1.3);
      draw();
    });
  },
};

/* water.water-cycle: how long a drop waits in each store of water */
const M3_STORES = [
  { name: "air", wait: "9 days", days: 9 },
  { name: "river", wait: "weeks", days: 30 },
  { name: "deep sea", wait: "3,000 years", days: 3000 * 365 },
  { name: "deep ground", wait: "1,000s of years", days: 6000 * 365 },
  { name: "Antarctic ice", wait: "the slowest", days: 40000 * 365 },
];
const M3_TIMES = [
  ["1 day", 1],
  ["9 days", 9],
  ["1 month", 30],
  ["3 months", 91],
  ["1 year", 365],
  ["10 years", 3650],
  ["100 years", 36500],
  ["1,000 years", 365000],
  ["3,000 years", 1095000],
  ["10,000 years", 3650000],
  ["100,000 years", 36500000],
];
SIMS["drop-waiting-time"] = {
  title: "How long does a drop stay?",
  run(S) {
    const { T, scene } = S,
      H = 3.4,
      tanks = M3_STORES.map((store, i) => {
        const x = -4 + i * 2,
          column = (color) => {
            const m = simShape(T, new T.BoxGeometry(1.2, 1, 1.2), color, [x, 0, 0]);
            m.geometry.translate(0, 0.5, 0);
            return m;
          },
          old = column(0x1f5fbf),
          fresh = column(0x9fdcff);
        scene.add(
          old,
          fresh,
          lifeMesh(T, new T.BoxGeometry(1.34, H + 0.1, 1.34), lifeMat(T, 0xdfefff, 0.16, { depthWrite: false }), [
            x,
            H / 2,
            0,
          ]),
        );
        S.label(store.name, [x, -0.5 - (i % 2) * 0.65, 0.8], 0.95);
        S.label(store.wait, [x, H + 0.55 + (i % 2) * 0.75, 0], 0.9);
        return { old, fresh };
      }),
      panel = elfPanel(S, 2, 14);
    let step = 4,
      flow = 1,
      sum = false;
    scene.add(m3Box(T, [10.6, 0.2, 2.4], 0x55606f, [0, -0.1, 0]));
    m3View(S, [0, 3.2, 14], [0, 1.9, 0], 7, 26);
    const draw = () => {
      const [label, days] = M3_TIMES[step],
        // the share of the water that has been in its store since the start, if each store were well stirred
        kept = M3_STORES.map((store) => Math.exp((-days * flow) / store.days)),
        list = (names) => names.join(", ");
      tanks.forEach((t, i) => {
        t.old.scale.y = Math.max(0.001, kept[i] * H);
        t.fresh.scale.y = Math.max(0.001, (1 - kept[i]) * H);
        t.fresh.position.y = kept[i] * H;
      });
      const changed = M3_STORES.filter((_, i) => kept[i] < 0.5).map((s) => s.name),
        same = M3_STORES.filter((_, i) => kept[i] >= 0.5).map((s) => s.name);
      panel.set([
        `Time passed: ${label}`,
        flow === 1 ? "Flow: as on Earth now" : `Flow × ${flow}: every wait ÷ ${flow}`,
      ]);
      S.say(
        sum
          ? "Waiting time = water stored ÷ water flowing through each year. The air holds about 13 thousand cubic km of water, and about 500 thousand fall as rain and snow each year: 13 ÷ 500 of a year is about 9 days. The sea holds a hundred thousand times more, so a drop waits far longer."
          : `Dark blue is water that has been in its store since the start. Pale blue has come in since. ${
              changed.length
                ? `Mostly new water after ${label}: ${list(changed)}. `
                : `After ${label}, every store still holds mostly the same water. `
            }${same.length ? `Still mostly the same water: ${list(same)}. ` : ""}The tanks are drawn the same size, but the sea really holds almost all the water.`,
      );
    };
    S.slider("Time passes", [0, M3_TIMES.length - 1, step, 1], "", (v) => {
      step = v;
      draw();
    });
    S.slider("Flow", [0.5, 2, flow, 0.5], " ×", (v) => {
      flow = v;
      draw();
    });
    S.toggle("Show the sum", false, (on) => {
      sum = on;
      draw();
    });
  },
};

/* weather.wind-and-air: a straight throw over turning ground leaves a curved mark */
SIMS["turning-winds"] = {
  title: "Why far-travelling winds turn",
  run(S) {
    const { T, scene } = S,
      R = 3.8,
      TRAIL = 60,
      ground = new T.Group(),
      straight = m2Many(T, new T.SphereGeometry(0.06, 8, 6), new T.MeshBasicMaterial({ color: 0xd5dbe8 }), 30),
      trail = m2Many(T, new T.SphereGeometry(0.09, 8, 6), new T.MeshBasicMaterial({ color: 0xff8a3d }), TRAIL),
      ball = m3Ball(T, 0.22, 0xffffff, [0, 0.35, 0]),
      rider = new T.PerspectiveCamera(45, 1, 0.1, 100),
      panel = elfPanel(S, 2, 13);
    let spin = 0.3, // turns of the ground while the ball flies; + is anticlockwise seen from above
      at = 0.75,
      flying = false;
    ground.add(
      simShape(T, new T.CylinderGeometry(4, 4, 0.2, 48), 0x2f7fc4, [0, -0.1, 0]),
      ...[
        [1.9, 0.9, 1.3, 0.8],
        [-2.2, 1.6, 1, 1.4],
        [-0.6, -2.5, 1.5, 0.7],
        [2.3, -1.9, 0.8, 0.8],
      ].map(([x, z, w, d]) => {
        const land = m3Ball(T, 1, 0x5fa863, [x, 0, z]);
        land.scale.set(w, 0.06, d);
        return land;
      }),
      ...[1.3, 2.6].map((r) => {
        const ring = lifeMesh(T, new T.TorusGeometry(r, 0.02, 6, 48), lifeMat(T, 0xffffff, 0.5), [0, 0.03, 0]);
        ring.rotation.x = Math.PI / 2;
        return ring;
      }),
      simShape(T, new T.CylinderGeometry(0.1, 0.1, 0.5, 12), 0xffffff, [0, 0.25, 0]),
      trail.mesh,
      rider,
    );
    rider.position.set(0, 11, 0);
    rider.up.set(0, 0, -1);
    rider.lookAt(0, 0, 0);
    scene.add(ground, straight.mesh, ball);
    for (let k = 0; k < 30; k++) straight.put(k, [(k / 29) * R, 0.35, 0]);
    straight.done();
    S.inset(rider, "Riding on the ground", [0.6, 0.03, 0.38]);
    S.label("pole", [0, 0.95, 0], 0.7);
    m3View(S, [0, 10.5, 8.5], [0, -1.2, 0.6], 7, 26);
    const draw = () => {
      ground.rotation.y = spin * at * 6.283;
      ball.position.x = at * R;
      // the mark on the ground: where the ball was above the ground at each earlier moment
      for (let k = 0; k < TRAIL; k++) {
        const u = (k / (TRAIL - 1)) * at,
          turn = spin * u * 6.283;
        trail.put(k, [u * R * Math.cos(turn), 0.12, u * R * Math.sin(turn)]);
      }
      trail.done();
      panel.set(
        spin === 0
          ? ["Ground: still", "The mark is straight"]
          : [`Turning like the ${spin > 0 ? "north" : "south"} half`, `The mark bends ${spin > 0 ? "RIGHT" : "LEFT"}`],
      );
      S.say(
        spin === 0
          ? "With the ground still, the ball's straight flight leaves a straight mark."
          : `The ball flies straight (pale dots), but the ground turns under it, so its mark on the ground is a curve (orange). Nothing pushes the ball sideways. Far-travelling winds bend the same way: to the ${
              spin > 0
                ? "right in the north half. So June's wind from across the equator reaches Kerala from the south-west"
                : "left in the south half"
            }. The disc is a model of half the Earth, seen from above its pole.`,
      );
    };
    S.slider("Ground spin", [-0.5, 0.5, spin, 0.05], " turn", (v) => {
      spin = v;
      draw();
    });
    const clock = S.slider("Time", [0, 1, at, 0.05], "", (v) => {
      at = v;
      draw();
    });
    S.buttons([
      [
        "Throw",
        () => {
          flying = !S.calm;
          clock.set(S.calm ? 1 : 0);
        },
      ],
    ]);
    S.frame((dt) => {
      if (!flying) return;
      const next = Math.min(1, at + dt * 0.3);
      flying = next < 1;
      clock.set(Math.round(next * 100) / 100);
    });
  },
};

/* weather.monsoon-and-oceans: the Pacific along the equator, with weak, usual and strong trade winds */
SIMS["pacific-see-saw"] = {
  title: "The Pacific see-saw: El Niño and La Niña",
  run(S) {
    const { T, scene } = S,
      warm = new T.Mesh(new T.BufferGeometry(), simMat(T, 0xff9a52, 0.6)),
      pool = m3Ball(T, 1, 0xe5432e, [0, -0.2, 0.86]),
      cloud = new T.Group(),
      rain = m2Many(T, new T.SphereGeometry(1, 6, 5), new T.MeshBasicMaterial({ color: 0xbfe2ff }), 24),
      rnd = simRandom(8),
      drops = Array.from({ length: 24 }, () => [(rnd() - 0.5) * 2.4, rnd(), (rnd() - 0.5) * 0.8]),
      fishes = Array.from({ length: 6 }, (_, k) => {
        const f = m3Ball(T, 0.13, 0xcfd6e4, [3.3 + (k % 3) * 0.55, -0.35 - Math.floor(k / 3) * 0.4, 0.9]);
        f.scale.set(1.8, 0.7, 0.5);
        return f;
      }),
      wind = simArrow(S, 0xffffff, 0.1),
      rise = simArrow(S, 0x9fdcff, 0.1),
      panel = elfPanel(S, 2, 14),
      riseTag = S.label("cold water rises", [3.6, -3.55, 0.9], 0.9);
    let trade = 1,
      story = false,
      time = 0;
    [-0.9, 0, 0.9, 0.2].forEach((x, k) =>
      cloud.add(m3Ball(T, k === 3 ? 0.75 : 0.6, 0xf3f5f9, [x, k === 3 ? 0.4 : 0, 0])),
    );
    scene.add(
      warm,
      pool,
      cloud,
      rain.mesh,
      ...fishes,
      m3Box(T, [10, 3, 1.6], 0x1f4f9c, [0, -1.5, 0]),
      m3Box(T, [1.4, 3.8, 1.8], 0x8a6b45, [-5.7, -1.2, 0]),
      m3Box(T, [1.4, 4.4, 1.8], 0x8a6b45, [5.7, -0.9, 0]),
    );
    S.label("Indonesia", [-5.2, 1.2, 0], 0.8);
    S.label("Peru", [5.5, 1.75, 0], 0.8);
    S.label("trade winds", [3.3, 0.9, 0], 0.85);
    S.label("west", [-4.2, -3.55, 0.9], 0.7);
    m3View(S, [0, 1.2, 15], [0, 0.2, 0], 7, 28);
    const draw = () => {
      const west = 1 + 0.5 * trade, // how deep the warm layer is at each end
        east = 1 - 0.4 * trade,
        poolX = trade <= 1 ? simMix(1.6, -3.2, trade) : simMix(-3.2, -4, trade - 1),
        slab = new T.Shape();
      slab.moveTo(-5, 0.03);
      slab.lineTo(5, 0.03);
      slab.lineTo(5, -east);
      slab.lineTo(-5, -west);
      simReshape(warm, new T.ExtrudeGeometry(slab, { depth: 1.66, bevelEnabled: false }).translate(0, 0, -0.83));
      pool.position.x = poolX;
      pool.scale.set(1.5, 0.28, 0.1);
      cloud.position.set(poolX, 3.3, 0);
      drops.forEach(([x, y, z], k) =>
        rain.put(k, [poolX + x, 0.2 + ((y + time * 0.8) % 1) * 2.7, z], [0.035, 0.15, 0.035]),
      );
      rain.done();
      wind.set(3.6, 1.5, 0, -(0.8 + trade * 2.6), 0, 0);
      rise.set(4.5, -2.8, 0.9, 0, 0.3 + trade * 1.1, 0);
      rise.g.visible = riseTag.visible = trade >= 0.6;
      fishes.forEach((f, k) => (f.visible = k < Math.round(trade * 3.4)));
      panel.set(
        trade < 0.6
          ? ["El Niño: weak winds", "India: rain often weaker"]
          : trade > 1.4
            ? ["La Niña: strong winds", "India: often good rain"]
            : ["A usual year", "India: rain about normal"],
      );
      S.say(
        story
          ? "Fishers of Peru named El Niño: in some years, around Christmas, the sea turned warm and their fishes vanished. In the 1920s Gilbert Walker, searching in India for the cause of failed monsoons, found that air pressure rocks like a see-saw across this ocean. The two turned out to be one thing."
          : trade < 0.6
            ? "El Niño: the winds have gone weak and the warm water (orange) sloshes back east. The rain goes with it, and off Peru the cold water stops rising. Far away, India's monsoon is often weaker in such years, but not always: in 1997, a very strong El Niño, India's rain was normal."
            : trade > 1.4
              ? "La Niña: stronger winds pile even more warm water in the west and pull up more cold water in the east. In these years India often gets good monsoon rain."
              : "The Pacific Ocean along the equator. Steady trade winds blow the sun-warmed top water west, where it piles up deep and warm (red) and rain falls. Off Peru, cold water full of food rises, and fishes thrive. Drawn far too deep and short: the warm layer is thin.",
      );
    };
    S.slider("Trade winds", [0.2, 1.8, trade, 0.1], "", (v) => {
      trade = v;
      draw();
    });
    S.toggle("Who found it?", false, (on) => {
      story = on;
      draw();
    });
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
  },
};
