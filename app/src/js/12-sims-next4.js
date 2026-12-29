/* 3D scenes, group "next4": inside a cell and the very small (lists: app/content/3d_sims/batch10.md, topics
   what-is-life.inside-a-cell and the-very-small.molecules). Engine and the way a scene is written: 12-sim-engine.js. Reuses
   the shared pieces (12-sims-00-shared.js), life4Name and life4Lift (12-sims-life4.js), lifeFlow, lifeMat and lifeMesh
   (12-sims-life.js) and waveDots (12-sims-waves.js). */

// the view for a scene: looking at `at` from `dist` away, the picture lifted into the top of the frame, name tags sized for it
// (so make every name tag before calling this)
const nx4View = (S, at, dist, [near, far] = [dist * 0.5, dist * 1.4]) => {
  S.camera.position.set(at[0], at[1] + dist * 0.06, at[2] + dist);
  S.orbit.target.set(...at);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
  life4Lift(S);
};
// a ball, put in place
const nx4Ball = (T, r, color, at, extra) => simShape(T, new T.SphereGeometry(r, 22, 16), color, at, extra);
// a see-through thing (a skin)
const nx4Glass = (T, geo, color, opacity, at, scale = [1, 1, 1]) =>
  lifeMesh(T, geo, lifeMat(T, color, opacity, { depthWrite: false, side: T.DoubleSide }), at, scale);
// a line of words that says what the picture shows now, one or two short sentences
const nx4Pick = (list, k) => list[Math.min(list.length - 1, Math.floor(k * list.length))];

// ---------- inside a mitochondrion ----------
SIMS["mito-power"] = {
  title: "A mitochondrion makes energy",
  run(S) {
    const { T, scene } = S,
      room = nx4Glass(T, new T.SphereGeometry(1, 32, 20), 0xf0a050, 0.3, [0, 0, 0], [3.6, 1.9, 1.9]),
      foldMat = lifeMat(T, 0xd9602b, 0.9),
      folds = Array.from({ length: 6 }, (_, i) =>
        lifeMesh(T, new T.BoxGeometry(0.16, 1.7, 2), foldMat, [-2.2 + i * 0.88, i % 2 ? -0.4 : 0.4, 0]),
      ),
      stream = (color, size, from, to, max, speed) =>
        lifeFlow(S, {
          color,
          size,
          max,
          speed,
          pathOf: () => {
            const a = Math.random() * 1.4 - 0.7;
            return [
              [from[0], from[1] + a, a * 0.5],
              [(from[0] + to[0]) / 2, (from[1] + to[1]) / 2 + a * 0.4, a * 0.4],
              [to[0], to[1] + a * 0.6, a * 0.3],
            ];
          },
        }),
      sugar = stream(0xffd23f, 0.55, [-5.6, 0.7], [-1.6, 0.2], 24, 0.1),
      air = stream(0x6ec6ff, 0.55, [-5.6, -0.8], [-0.4, -0.2], 30, 0.12),
      packs = stream(0x4cd964, 0.8, [1.2, 0], [5.6, 0.2], 36, 0.14);
    [
      ["Mitochondrion", [0, 2.7, 0]],
      ["Outer skin", [3.2, -2.0, 0]],
      ["Inner folds", [-0.6, -2.3, 0]],
      ["Food (sugar)", [-4.6, 2.0, 0]],
      ["Oxygen", [-5.0, -2.0, 0]],
      ["Energy packs", [4.6, 1.5, 0]],
    ].forEach(([t, p]) => life4Name(S, t, p));
    scene.add(room, ...folds);
    let food = 0.6,
      oxy = 0.8;
    const draw = () => {
      const made = food * (0.06 + 0.94 * oxy);
      sugar.count(food * 24);
      air.count(oxy * 30);
      packs.count(made * 36);
      S.say(
        nx4Pick(
          [
            "Not much energy comes out. Without oxygen the cell gets only a little from its food.",
            "Food and oxygen go in. A fair number of energy packs come out.",
            "Plenty of food and oxygen: many energy packs come out. The cell spends them to live.",
          ],
          made * 0.99,
        ) + " (Not to scale.)",
      );
    };
    S.slider("Food", [0, 1, 0.6, 0.05], "", (v) => ((food = v), draw()));
    S.slider("Oxygen", [0, 1, 0.8, 0.05], "", (v) => ((oxy = v), draw()));
    nx4View(S, [0, 0, 0], 11.5);
    const place = (t) => [sugar, air, packs].forEach((f) => f.place(t));
    place(0);
    S.frame((dt, t) => S.calm || place(t));
  },
};

// ---------- a bacterium beside one of your cells ----------
SIMS["bacterium-beside"] = {
  title: "A bacterium beside your cell",
  run(S) {
    const { T, scene } = S,
      R = 2.6, // the cell's radius; a bacterium is a tenth as long as the cell is wide
      LEN = (2 * R) / 10,
      bacMat = lifeMat(T, 0x7cc46b),
      whole = new T.Group(),
      cell = nx4Glass(T, new T.SphereGeometry(R, 32, 22), 0xe98aa0, 0.35, [0, 0.4, 0]),
      nucleus = nx4Ball(T, 1.0, 0x8a63c9, [-0.4, 0.5, 0]),
      beans = [
        [1.2, 1.4, 0.4],
        [1.0, -0.6, 0.8],
        [-1.2, -1.2, 0.6],
      ].map((p) =>
        lifeMesh(T, new T.SphereGeometry(0.3, 14, 10), lifeMat(T, 0xf0a050), [p[0], p[1] + 0.4, p[2]], [1.7, 0.8, 0.8]),
      ),
      rod = (len, r) => new T.CapsuleGeometry(r, len - 2 * r, 6, 14).rotateZ(Math.PI / 2),
      row = Array.from({ length: 10 }, (_, i) =>
        lifeMesh(T, rod(LEN, LEN * 0.22), bacMat, [-R + LEN * (i + 0.5), -R - 0.45, 0]),
      ),
      big = new T.Group(),
      bigBody = nx4Glass(T, rod(6, 1.3), 0x7cc46b, 0.5, [0, 0.3, 0]),
      loop = lifeMesh(T, new T.TorusGeometry(0.6, 0.12, 10, 24), lifeMat(T, 0xfff2a8), [-0.6, 0.3, 0], [1.4, 1, 1]),
      tail = simTube(
        T,
        Array.from({ length: 10 }, (_, i) => [3.1 + i * 0.35, 0.3 + Math.sin(i * 1.2) * 0.35, 0]),
        0.09,
        bacMat,
      ),
      name = {
        cell: life4Name(S, "Your cell", [0, R + 1.1, 0]),
        nuc: life4Name(S, "Nucleus", [-0.4, 0.5, 1.4]),
        bac: life4Name(S, "Bacterium", [0, -R - 1.2, 0]),
        room: life4Name(S, "Energy room", [3.3, -0.9, 0]),
        row: life4Name(S, "10 in a row", [R + 1.5, -R - 0.45, 0]),
        skin: life4Name(S, "Skin", [-2.1, 1.9, 0]),
        dna: life4Name(S, "DNA loop", [-0.6, -1.55, 0]),
        none: life4Name(S, "No nucleus", [0.9, 1.9, 0]),
        tail: life4Name(S, "Tail", [4.2, 1.3, 0]),
      };
    whole.add(cell, nucleus, ...beans);
    big.add(bigBody, loop, tail);
    scene.add(whole, big, ...row);
    let count = 4,
      zoom = false;
    const draw = () => {
      whole.visible = !zoom;
      big.visible = zoom;
      row.forEach((b, i) => (b.visible = !zoom && i < count));
      ["cell", "nuc", "bac", "row", "room"].forEach((k) => (name[k].visible = !zoom));
      ["skin", "dna", "none", "tail"].forEach((k) => (name[k].visible = zoom));
      name.bac.visible = !zoom && count > 0;
      name.row.visible = !zoom && count === 10;
      S.say(
        zoom
          ? "Zoomed in about ten times. A bacterium has a loop of DNA lying free. It has no nucleus."
          : count === 10
            ? "Ten bacteria reach across one of your cells. Cells vary a lot in size."
            : `Line up bacteria across the cell. ${count} so far. How many fit?`,
      );
    };
    S.slider("In a row", [0, 10, 4, 1], "", (v) => ((count = v), draw()));
    S.toggle("Zoom in", false, (on) => ((zoom = on), draw()));
    nx4View(S, [0, -0.3, 0], 13);
  },
};

// ---------- two rooms that were bacteria ----------
SIMS["two-rooms-were-bacteria"] = {
  title: "Two rooms that were bacteria",
  run(S) {
    const { T, scene } = S,
      rod = (len, r) => new T.CapsuleGeometry(r, len - 2 * r, 6, 14).rotateZ(Math.PI / 2),
      cell = nx4Glass(T, new T.SphereGeometry(2.8, 32, 22), 0xe98aa0, 0.3, [-1.2, 0.2, 0]),
      nucleus = nx4Ball(T, 0.85, 0x8a63c9, [-2.2, 0.9, 0]),
      bac = new T.Group(),
      body = nx4Glass(T, rod(1.6, 0.42), 0x7cc46b, 0.75, [0, 0, 0]),
      dna = lifeMesh(T, new T.TorusGeometry(0.18, 0.06, 8, 16), lifeMat(T, 0xfff2a8), [0, 0, 0.05]),
      pocket = nx4Glass(T, rod(2.1, 0.68), 0xffd9a0, 0.3, [0, 0, 0]),
      name = {
        cell: life4Name(S, "Big cell", [-1.2, 3.5, 0]),
        skin: life4Name(S, "Cell skin", [-3.4, -2.4, 0]),
        nuc: life4Name(S, "Nucleus", [-2.6, 1.9, 0]),
        bac: life4Name(S, "Bacterium", [0, 0, 0]),
        pocket: life4Name(S, "Pocket skin", [0, 0, 0]),
        dna: life4Name(S, "Its own DNA", [0, 0, 0]),
      };
    bac.add(body, dna);
    scene.add(cell, nucleus, bac, pocket);
    let time = 0.4;
    const draw = () => {
      // 0 to 1: the bacterium comes close; 1 to 2: it is taken in; 2 to 3: it settles and becomes a room of the cell
      const near = simEase(time, 0, 1),
        inside = simEase(time, 1, 2),
        settle = simEase(time, 2, 3),
        x = simMix(simMix(6.2, 2.6, near), simMix(2.6, 0.2, inside), time > 1 ? 1 : 0) - settle * 0.6,
        y = -settle * 1.1;
      bac.position.set(x, y, 0);
      bac.scale.setScalar(1.35 * (1 - settle * 0.25));
      bac.rotation.z = settle * 0.5;
      pocket.position.copy(bac.position);
      pocket.scale.setScalar(1.35 * (1 - settle * 0.25));
      pocket.rotation.z = bac.rotation.z;
      pocket.visible = time > 1.15 && time < 2.9;
      pocket.material.opacity = 0.3 * simSpan(time, 1.15, 1.6);
      name.bac.position.set(x + 0.4, y - 1.8, 0);
      name.bac.userData.set(time > 2.5 ? "Mitochondrion" : "Bacterium");
      name.pocket.position.set(x - 0.8, y + 1.8, 0);
      name.pocket.visible = pocket.visible;
      name.dna.position.set(x + 0.4, y + 1.5, 0);
      name.dna.visible = time > 2;
      name.pocket.visible = time > 1.3 && time < 2;
      S.say(
        nx4Pick(
          [
            "Long ago (nobody saw it!) a big cell met a small bacterium that could use oxygen.",
            "The big cell wrapped the bacterium up but did not digest it. It sat in a pocket.",
            "Today's mitochondria keep their own DNA and a double skin. These clues make most scientists think this is how they began.",
          ],
          time / 3.01,
        ),
      );
    };
    const slide = S.slider("Time", [0, 3, 0.4, 0.05], "", (v) => ((time = v), draw()));
    S.buttons([
      ["Back", () => slide.set(Math.max(0, Math.ceil(time) - 1))],
      ["Next", () => slide.set(Math.min(3, Math.floor(time) + 1))],
    ]);
    nx4View(S, [0.8, 0, 0], 12.5);
  },
};

// ---------- the beetroot test ----------
SIMS["beetroot-heat"] = {
  title: "Why hot water turns beetroot water red",
  run(S) {
    const { T, scene } = S,
      N = 160,
      rnd = simRandom(7),
      dirs = Array.from({ length: N }, (_, i) => {
        const y = 1 - (2 * (i + 0.5)) / N,
          r = Math.sqrt(1 - y * y),
          a = i * 2.39996;
        return [Math.cos(a) * r, y, Math.sin(a) * r];
      }),
      order = Array.from({ length: N }, () => rnd()), // which bits of skin fail first
      skin = waveDots(T, N, 0xf2d37a, 0.13),
      pigment = waveDots(T, 70, 0xc4137a, 0.22),
      home = Array.from({ length: 70 }, () => {
        const d = new T.Vector3(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).normalize();
        return { d, r: 0.3 + rnd() * 1.45, out: 2.7 + rnd() * 1.1, rank: rnd(), phase: rnd() * 6.3 };
      }),
      water = nx4Glass(T, new T.SphereGeometry(4.0, 28, 18), 0xc4137a, 0, [0, 0, 0]),
      inside = nx4Glass(T, new T.SphereGeometry(2.1, 24, 16), 0x7a1050, 0.25, [0, 0, 0]);
    scene.add(skin, pigment, water, inside);
    life4Name(S, "Beetroot cell", [0, 5.0, 0]);
    life4Name(S, "Cell skin", [-2.3, -2.6, 0]);
    life4Name(S, "Purple colour", [1.2, 0.2, 2.2]);
    life4Name(S, "Water", [3.2, -3.0, 0]);
    let heat = 55,
      leak = 0;
    const draw = (t = 0) => {
      leak = simSpan(heat, 40, 65);
      for (let i = 0; i < N; i++) {
        const gone = order[i] < leak * 0.85,
          d = dirs[i];
        skin.userData.put(i, d[0] * 2.2, d[1] * 2.2, d[2] * 2.2, gone ? 0.001 : 1);
      }
      home.forEach((h, i) => {
        const free = simEase(leak, h.rank * 0.8, h.rank * 0.8 + 0.2),
          r = simMix(h.r, h.out, free) + (S.calm ? 0 : Math.sin(t * 1.5 + h.phase) * 0.08 * free);
        pigment.userData.put(i, h.d.x * r, h.d.y * r, h.d.z * r);
      });
      skin.userData.done();
      pigment.userData.done();
      water.material.opacity = 0.2 * leak;
      S.say(
        heat < 42
          ? "Cool water: the cell skin holds the purple in. The water stays clear."
          : heat < 62
            ? "Getting hot: the skin starts to fall apart and a little purple leaks out."
            : "Hot water: the skin has holes. The purple runs out and colours the water.",
      );
    };
    S.slider("Water heat", [20, 80, 55, 1], " °C", (v) => ((heat = v), draw()));
    nx4View(S, [0, 0, 0], 12.5);
    S.frame((dt, t) => S.calm || draw(t));
  },
};

// ---------- a motor protein walking on a track ----------
SIMS["motor-on-track"] = {
  title: "A motor walking on its track",
  run(S) {
    const { T, scene } = S,
      L = 0.8, // one step along the track
      BEADS = 20,
      beads = waveDots(T, BEADS, 0x5aa9e6, 0.3),
      armMat = lifeMat(T, 0xf29e4c),
      foot = [0, 1].map(() => nx4Ball(T, 0.32, 0xf29e4c, [0, 0, 0])),
      body = nx4Ball(T, 0.5, 0xf2c14e, [0, 1.4, 0]),
      leg = [0, 1].map(() => new T.Mesh(new T.CylinderGeometry(0.1, 0.1, 1, 8), armMat)),
      stalk = new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 1, 8), armMat),
      bag = nx4Glass(T, new T.SphereGeometry(1.1, 22, 16), 0xb68cf0, 0.55, [0, 3.0, 0]),
      pack = nx4Ball(T, 0.25, 0x4cd964, [0, 0, 0], { emissive: 0x1d7a2e }),
      tags = {
        track: life4Name(S, "Track", [-5.0, 0.9, 0]),
        motor: life4Name(S, "Motor", [0, 0, 0]),
        back: life4Name(S, "Back foot", [0, 0, 0]),
        front: life4Name(S, "Front foot", [0, 0, 0]),
        cargo: life4Name(S, "Cargo bag", [0, 0, 0]),
        pack: life4Name(S, "Energy pack", [0, 0, 0]),
      },
      x0 = -3.4;
    for (let i = 0; i < BEADS; i++) beads.userData.put(i, -5.6 + i * L, 0, 0);
    beads.userData.done();
    scene.add(
      beads,
      simRod(T, [-6, 0, 0], [6.6, 0, 0], 0.12, lifeMat(T, 0x3f7fb8)),
      ...foot,
      body,
      ...leg,
      stalk,
      bag,
      pack,
    );
    let target = 3.5,
      at = 3.5,
      loaded = true;
    const draw = () => {
      const n = Math.floor(at),
        f = at - n,
        k = simEase(f, 0, 1),
        mover = n % 2, // the foot that is at the back swings to the front
        fx = [0, 1].map((i) => {
          const rear = x0 + n * L,
            front = rear + L;
          return i === mover ? simMix(rear, front + L, k) : front;
        }),
        fy = [0, 1].map((i) => (i === mover ? Math.sin(k * Math.PI) * 0.9 : 0)),
        bx = (fx[0] + fx[1]) / 2;
      foot.forEach((o, i) => o.position.set(fx[i], 0.35 + fy[i], 0));
      body.position.set(bx, 1.5, 0);
      leg.forEach((l, i) => simLay(T, l, body.position, foot[i].position));
      const top = new T.Vector3(bx, loaded ? 3.0 : 1.9, 0);
      stalk.visible = bag.visible = tags.cargo.visible = loaded;
      bag.position.copy(top).add(new T.Vector3(0, 0.55, 0));
      simLay(T, stalk, body.position, top);
      const rear = Math.min(fx[0], fx[1]),
        front = Math.max(fx[0], fx[1]);
      pack.visible = tags.pack.visible = f > 0.02 && f < 0.98;
      pack.position.set(foot[mover].position.x, foot[mover].position.y + 0.45, 0);
      tags.pack.position.set(pack.position.x + 1.9, pack.position.y + 0.5, 0);
      tags.back.position.set(rear - 1.4, -0.8, 0);
      tags.front.position.set(front + 1.4, -0.8, 0);
      tags.motor.position.set(bx - 1.6, 1.7, 0);
      tags.cargo.position.set(bx, 4.7, 0);
      S.say(
        `${n} step${n === 1 ? "" : "s"} so far. The back foot swings to the front and uses one energy pack; real motors take about 100 steps a second.`,
      );
    };
    const slide = S.slider("Steps", [0, 8, 3.5, 0.5], "", (v) => ((target = v), S.calm && (at = v), draw()));
    S.buttons([["Take a step", () => slide.set(Math.min(8, Math.floor(target) + 1))]]);
    S.toggle("Cargo", true, (on) => ((loaded = on), draw()));
    nx4View(S, [0.3, 2.5, 0], 11);
    S.frame((dt) => {
      if (S.calm || at === target) return;
      at += Math.sign(target - at) * Math.min(Math.abs(target - at), dt * 2.2);
      draw();
    });
  },
};

// ---------- building a molecule from clay balls ----------
// how many outer electrons each atom has (what is left after its joins are counted are lone pairs)
const NX4_OUTER = { H: 1, C: 4, N: 5, O: 6 };
// the molecules a child is likely to make: formula (C, N, H, O order) and name
const NX4_NAMES = {
  H2: "Hydrogen gas",
  O2: "Oxygen gas",
  H2O: "Water",
  CO2: "Carbon dioxide",
  CH4: "Methane",
  NH3: "Ammonia",
  CH2O: "Formaldehyde",
  H2O2: "Hydrogen peroxide",
};
SIMS["clay-molecule"] = {
  title: "Build a molecule from clay balls",
  run(S) {
    const { T, scene } = S,
      KINDS = ["H", "O", "N", "C"],
      rnd = simRandom(11),
      group = new T.Group(),
      atoms = [], // { el, p (position), mesh }
      bonds = [], // { a, b, order }
      stickMat = lifeMat(T, 0xd8d2c2),
      stubMat = lifeMat(T, 0xffe08a, 0.9),
      pool = (n, mat) =>
        Array.from({ length: n }, () => {
          const m = new T.Mesh(new T.CylinderGeometry(1, 1, 1, 8), mat);
          m.visible = false;
          group.add(m);
          return m;
        }),
      sticks = pool(24, stickMat),
      stubs = pool(12, stubMat),
      balls = Array.from({ length: 12 }, () => {
        const m = new T.Mesh(new T.SphereGeometry(1, 22, 16), lifeMat(T, 0xffffff));
        m.visible = false;
        group.add(m);
        return m;
      }),
      radius = (el) => atomEl(el).vdw * 0.36,
      title = life4Name(S, "Carbon dioxide", [0, -1.6, 0]),
      formulaTag = life4Name(S, "CH₂O₂", [0, -2.3, 0]),
      openTag = life4Name(S, "Open join", [0, 0, 0]);
    scene.add(group);
    group.position.y = 0.4;
    // the four kinds of atom, each with as many short sticks as it has joins
    KINDS.forEach((k, i) => {
      const e = atomEl(k),
        x = -4.5 + i * 3,
        ball = nx4Ball(T, radius(k) * 0.8, e.color, [x, 3.3, 0]);
      for (let j = 0; j < e.joins; j++) {
        const turn = (j * Math.PI * 2) / e.joins,
          dir =
            e.joins === 1
              ? new T.Vector3(0, 1, 0)
              : new T.Vector3(Math.cos(turn) * 0.8, 0.6, Math.sin(turn) * 0.8).normalize();
        scene.add(
          simRod(
            T,
            ball.position.toArray(),
            ball.position
              .clone()
              .addScaledVector(dir, radius(k) * 0.8 + 0.5)
              .toArray(),
            0.07,
            stubMat,
          ),
        );
      }
      scene.add(ball);
      life4Name(S, e.name, [x, 2.6, 0]);
    });
    let double = false,
      message = "";
    const used = (i) => bonds.reduce((n, b) => n + (b.a === i || b.b === i ? b.order : 0), 0),
      free = (i) => atomEl(atoms[i].el).joins - used(i),
      lonePairs = (i) => Math.max(0, Math.floor((NX4_OUTER[atoms[i].el] - used(i)) / 2)),
      neighbours = (i) => bonds.filter((b) => b.a === i || b.b === i).map((b) => (b.a === i ? b.b : b.a)),
      formula = () => {
        const n = {};
        atoms.forEach((a) => (n[a.el] = (n[a.el] || 0) + 1));
        return ["C", "N", "H", "O"]
          .filter((k) => n[k])
          .map((k) => k + (n[k] > 1 ? [...("" + n[k])].map((c) => "₀₁₂₃₄₅₆₇₈₉"[c]).join("") : ""))
          .join("");
      },
      plain = () => formula().replace(/[₀-₉]/g, (c) => "₀₁₂₃₄₅₆₇₈₉".indexOf(c)),
      // let the atoms settle: joins are springs, and the joins round one atom push apart as far as its electron groups would
      relax = () => {
        for (let it = 0; it < 220; it++) {
          const f = atoms.map(() => new T.Vector3());
          for (const { a, b, order } of bonds) {
            const d = atoms[b].p.clone().sub(atoms[a].p),
              len = d.length() || 1,
              push = (len - (order === 2 ? 1.7 : 1.95)) * 0.4;
            f[a].addScaledVector(d, push / len);
            f[b].addScaledVector(d, -push / len);
          }
          for (let i = 0; i < atoms.length; i++)
            for (let j = i + 1; j < atoms.length; j++) {
              const d = atoms[j].p.clone().sub(atoms[i].p),
                len = d.length() || 0.01;
              if (len < 3.2) {
                f[i].addScaledVector(d, (-(3.2 - len) * 0.08) / len);
                f[j].addScaledVector(d, ((3.2 - len) * 0.08) / len);
              }
            }
          atoms.forEach((a, i) => {
            const nb = neighbours(i),
              groups = Math.min(4, nb.length + lonePairs(i) + free(i)),
              cosTo = [0, 0, -1, -0.5, [-1 / 3, -0.292, -0.25][Math.min(2, lonePairs(i))]][groups];
            for (let x = 0; x < nb.length; x++)
              for (let y = x + 1; y < nb.length; y++) {
                const u = atoms[nb[x]].p.clone().sub(a.p).normalize(),
                  v = atoms[nb[y]].p.clone().sub(a.p).normalize(),
                  err = u.dot(v) - cosTo,
                  apart = atoms[nb[x]].p.clone().sub(atoms[nb[y]].p).normalize();
                f[nb[x]].addScaledVector(apart, err * 0.5);
                f[nb[y]].addScaledVector(apart, -err * 0.5);
              }
          });
          atoms.forEach((a, i) => a.p.addScaledVector(f[i], 0.5));
        }
        const mid = atoms.reduce((m, a) => m.add(a.p), new T.Vector3()).divideScalar(atoms.length || 1);
        atoms.forEach((a) => a.p.sub(mid));
        // turn it so that it lies across the picture, not along the line of sight: the farthest atom to the right, the next flat
        const far = atoms.map((a) => a.p).sort((a, b) => b.lengthSq() - a.lengthSq());
        if (far.length > 1 && far[0].lengthSq() > 0.01) {
          const q = new T.Quaternion().setFromUnitVectors(far[0].clone().normalize(), new T.Vector3(1, 0, 0));
          atoms.forEach((a) => a.p.applyQuaternion(q));
          const side = far.find((p) => Math.hypot(p.y, p.z) > 0.2);
          if (side) {
            const turn = new T.Quaternion().setFromAxisAngle(new T.Vector3(1, 0, 0), -Math.atan2(side.z, side.y));
            atoms.forEach((a) => a.p.applyQuaternion(turn));
          }
        }
      },
      draw = () => {
        const up = new T.Vector3(0, 1, 0);
        balls.forEach((m, i) => {
          m.visible = i < atoms.length;
          if (!m.visible) return;
          m.position.copy(atoms[i].p);
          m.scale.setScalar(radius(atoms[i].el));
          m.material.color.setHex(atomEl(atoms[i].el).color);
        });
        let s = 0;
        for (const { a, b, order } of bonds) {
          const d = atoms[b].p.clone().sub(atoms[a].p),
            side = new T.Vector3()
              .crossVectors(d, new T.Vector3(0, 0, 1))
              .normalize()
              .multiplyScalar(0.12);
          for (let k = 0; k < order; k++) {
            const off = side.clone().multiplyScalar(order === 2 ? (k ? 1 : -1) : 0);
            simLay(T, sticks[s], atoms[a].p.clone().add(off), atoms[b].p.clone().add(off));
            sticks[s].scale.x = sticks[s].scale.z = 0.09;
            sticks[s++].visible = true;
          }
        }
        sticks.slice(s).forEach((m) => (m.visible = false));
        let t = 0;
        openTag.visible = false;
        atoms.forEach((a, i) => {
          const toward = neighbours(i)
              .reduce((v, j) => v.add(atoms[j].p.clone().sub(a.p).normalize()), new T.Vector3())
              .negate(),
            base = toward.lengthSq() < 0.01 ? up.clone() : toward.normalize(),
            side = new T.Vector3().crossVectors(base, Math.abs(base.y) > 0.9 ? new T.Vector3(1, 0, 0) : up).normalize(),
            n = Math.max(0, free(i));
          for (let k = 0; k < n && t < stubs.length; k++) {
            const dir = base
              .clone()
              .multiplyScalar(n === 1 ? 1 : 0.8)
              .addScaledVector(side, n === 1 ? 0 : 0.6)
              .applyAxisAngle(base, (k * Math.PI * 2) / n)
              .normalize();
            const from = a.p.clone().addScaledVector(dir, radius(a.el) * 0.7),
              to = a.p.clone().addScaledVector(dir, radius(a.el) + 0.75);
            simLay(T, stubs[t], from, to);
            stubs[t].scale.x = stubs[t].scale.z = 0.09;
            stubs[t++].visible = true;
            if (!openTag.visible) {
              openTag.visible = true;
              openTag.userData.at = to.clone();
            }
          }
        });
        stubs.slice(t).forEach((m) => (m.visible = false));
        const open = atoms.reduce((n, _, i) => n + Math.max(0, free(i)), 0),
          name = NX4_NAMES[plain()];
        title.userData.set(atoms.length ? name || "A new molecule" : "Pick an atom");
        formulaTag.userData.set(formula() || " ");
        formulaTag.visible = atoms.length > 0;
        S.say(
          message ||
            (!atoms.length
              ? "Pick an atom to start, or a ready-made molecule. Each kind of atom has its own number of joins."
              : open
                ? `${open} join${open > 1 ? "s are" : " is"} still open (short sticks). Add atoms to fill ${open > 1 ? "them" : "it"}.`
                : "Finished! No joins left over. (Sticks are a model: really, electrons do the joining.)"),
        );
      },
      add = (el) => {
        message = "";
        if (atoms.length >= 12) return (message = "The tray is full. Press Clear to start again."), draw();
        const order = double ? 2 : 1,
          host = atoms.findIndex((_, i) => free(i) >= order);
        if (atoms.length && (host < 0 || atomEl(el).joins < order))
          return (
            (message =
              atoms.length && host < 0
                ? "No open joins left on this molecule. It is finished."
                : `${atomEl(el).name} has only one join.`),
            draw()
          );
        const p = atoms.length
          ? atoms[host].p
              .clone()
              .add(new T.Vector3(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).normalize().multiplyScalar(1.9))
          : new T.Vector3();
        atoms.push({ el, p });
        if (host >= 0) bonds.push({ a: host, b: atoms.length - 1, order });
        relax();
        draw();
      },
      clear = () => {
        atoms.length = bonds.length = 0;
        message = "";
        draw();
      },
      preset = (list) => {
        clear();
        list.forEach(([el, dbl]) => ((double = !!dbl), add(el)));
        double = false;
        toggle.setAttribute("aria-pressed", false);
        draw();
      };
    S.buttons(KINDS.map((k) => [`+ ${k}`, () => add(k)]));
    S.buttons([
      ["Water", () => preset([["O"], ["H"], ["H"]])],
      ["CO₂", () => preset([["C"], ["O", 1], ["O", 1]])],
      ["Methane", () => preset([["C"], ["H"], ["H"], ["H"], ["H"]])],
      ["Clear", clear],
    ]);
    const toggle = S.toggle("Double join", false, (on) => ((double = on), (message = "")));
    S.slider("Turn it", [0, 360, 30, 5], "°", (v) => (group.rotation.y = (v * Math.PI) / 180));
    preset([["O"], ["H"], ["H"]]);
    nx4View(S, [0, 1.1, 0], 13.5);
    S.frame(() => {
      group.updateMatrixWorld();
      if (openTag.visible)
        openTag.position
          .copy(openTag.userData.at)
          .applyMatrix4(group.matrixWorld)
          .add(new T.Vector3(1.3, 0.9, 0));
    });
  },
};

// ---------- dots that push each other apart ----------
// the shape for (groups of electrons, lone pairs): its name and a molecule that has it
const NX4_SHAPES = {
  "2,0": ["Straight line", "Carbon dioxide is like this."],
  "3,0": ["Flat triangle", "Formaldehyde is like this."],
  "3,1": ["Bent", "The two atoms and the lone pair make a bend."],
  "4,0": ["Pyramid, 4 faces", "Methane is like this."],
  "4,1": ["Low pyramid", "Ammonia is like this."],
  "4,2": ["Bent", "Water is like this."],
};
SIMS["spread-the-points"] = {
  title: "Dots that spread out",
  run(S) {
    const { T, scene } = S,
      R = 1.7,
      shell = nx4Glass(T, new T.SphereGeometry(R, 24, 16), 0x6f8fd8, 0.12, [0, 0, 0]),
      centre = nx4Ball(T, 0.55, 0x5a6070, [0, 0, 0]),
      dot = Array.from({ length: 4 }, () => nx4Ball(T, 0.3, 0xffd23f, [0, 0, 0])),
      guest = Array.from({ length: 4 }, () => nx4Ball(T, 0.42, 0xffffff, [0, 0, 0])),
      stick = Array.from(
        { length: 4 },
        () => new T.Mesh(new T.CylinderGeometry(0.08, 0.08, 1, 8), lifeMat(T, 0xd8d2c2)),
      ),
      shape = life4Name(S, "Pyramid, 4 faces", [0, -2.4, 0]),
      key = [
        ["Electron pair", 0xffd23f, -3.6, 1],
        ["Lone pair", 0x9be7ff, 0, 1.35],
        ["Atom", 0xffffff, 3.6, 1],
      ];
    scene.add(shell, centre, ...dot, ...guest, ...stick);
    // what the colours mean
    key.forEach(([name, colour, x, size]) => {
      scene.add(nx4Ball(T, 0.3 * size, colour, [x, 3.3, 0]));
      life4Name(S, name, [x, 2.6, 0]);
    });
    life4Name(S, "Centre atom", [-3.2, -0.4, 0]);
    const rnd = simRandom(5),
      start = Array.from({ length: 4 }, () => new T.Vector3(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).normalize()),
      pts = start.map((p) => p.clone());
    let groups = 4,
      lone = 0,
      showAtoms = false,
      showAngle = false,
      settle = 0;
    const isLone = (i) => i < lone,
      // one round of pushing: dots repel (a lone pair pushes a little harder), and stay on the shell
      push = () => {
        for (let i = 0; i < groups; i++) {
          const f = new T.Vector3();
          for (let j = 0; j < groups; j++) {
            if (i === j) continue;
            const d = pts[i].clone().sub(pts[j]),
              len = d.length() + 1e-6,
              w = isLone(i) && isLone(j) ? 1.45 : isLone(i) !== isLone(j) ? 1.2 : 1;
            f.addScaledVector(d, w / len ** 3);
          }
          pts[i].addScaledVector(f, 0.02).normalize();
        }
      },
      angle = () => {
        const bp = pts.slice(lone, groups),
          sum = [];
        for (let i = 0; i < bp.length; i++) for (let j = i + 1; j < bp.length; j++) sum.push(bp[i].angleTo(bp[j]));
        return (sum.reduce((a, b) => a + b, 0) / (sum.length || 1)) * (180 / Math.PI);
      },
      draw = () => {
        const [name, like] = NX4_SHAPES[`${groups},${lone}`];
        for (let i = 0; i < 4; i++) {
          const on = i < groups;
          dot[i].visible = on;
          guest[i].visible = stick[i].visible = on && showAtoms && !isLone(i);
          if (!on) continue;
          dot[i].position.copy(pts[i]).multiplyScalar(R);
          dot[i].material.color.setHex(isLone(i) ? 0x9be7ff : 0xffd23f);
          dot[i].scale.setScalar(isLone(i) ? 1.35 : 1);
          guest[i].position.copy(pts[i]).multiplyScalar(R + 0.6);
          simLay(T, stick[i], new T.Vector3(), guest[i].position);
        }
        shape.userData.set(showAngle && groups - lone > 1 ? `${name} · ${Math.round(angle())}°` : name);
        S.say(`${groups} groups push apart as far as they can: ${name.toLowerCase()}. ${like}`);
      },
      reset = () => {
        pts.forEach((p, i) => p.copy(start[i]));
        for (let it = 0; it < (S.calm ? 600 : 0); it++) push();
        settle = S.calm ? 0 : 600;
        draw();
      };
    const groupsSlide = S.slider(
      "Groups",
      [2, 4, 4, 1],
      "",
      (v) => ((groups = v), (lone = Math.min(lone, groups - 2)), reset()),
    );
    // a lone pair needs room: asking for more than the groups allow adds a group
    S.slider("Lone pairs", [0, 2, 0, 1], "", (v) => {
      lone = v;
      if (v + 2 > groups) groupsSlide.set(v + 2);
      else reset();
    });
    S.toggle("Atoms", false, (on) => ((showAtoms = on), draw()));
    S.toggle("Show angle", false, (on) => ((showAngle = on), draw()));
    nx4View(S, [0, 0.3, 0], 13);
    S.frame(() => {
      if (settle > 0) {
        for (let i = 0; i < 12; i++) push();
        settle -= 12;
        draw();
      }
    });
  },
};

// ---------- ice takes more room ----------
SIMS["ice-more-room"] = {
  title: "Why ice takes more room",
  run(S) {
    const { T, scene } = S,
      A = 0.72, // how far apart neighbours are in the ice pattern
      pointy = (c, k) => [
        c[0] + A * Math.cos(((60 * k + 30) * Math.PI) / 180),
        c[1] + A * Math.sin(((60 * k + 30) * Math.PI) / 180),
      ],
      seen = new Set(),
      lattice = [];
    // the open ice pattern: rings of six, like a honeycomb
    for (let j = 0; j < 3; j++)
      for (let i = 0; i < 4; i++)
        for (let k = 0; k < 6; k++) {
          const c = [i * A * 1.732 + (j % 2) * A * 0.866 - 2.8, j * A * 1.5 - 1.0],
            p = pointy(c, k),
            key = `${p[0].toFixed(2)},${p[1].toFixed(2)}`;
          if (!seen.has(key)) seen.add(key), lattice.push(p);
        }
    const M = lattice.length,
      LAYERS = 2,
      N = M * LAYERS,
      rnd = simRandom(9),
      side = 0.56,
      cols = 9,
      liquid = Array.from({ length: M }, (_, i) => [
        -2.5 + (i % cols) * side + ((Math.floor(i / cols) % 2) * side) / 2 + (rnd() - 0.5) * 0.12,
        -1.4 + Math.floor(i / cols) * side * 0.87 + (rnd() - 0.5) * 0.12,
      ]),
      byUp = (a, b) => a[1] - b[1] || a[0] - b[0],
      icePts = lattice.slice().sort(byUp),
      waterPts = liquid.slice().sort(byUp),
      balls = waveDots(T, N, 0xff4d4d, 0.26),
      links = [],
      box = nx4Glass(T, new T.BoxGeometry(6.8, 5.2, 3.4), 0x9fd3ff, 0.1, [0, 0.8, 0]),
      level = simRod(T, [-3.4, 0, 2], [3.4, 0, 2], 0.05, new T.MeshBasicMaterial({ color: 0x7fe0ff })),
      linkMat = new T.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0 }),
      linkGeo = new T.BufferGeometry(),
      tags = {
        mol: life4Name(S, "Water molecule", [0, 0, 0]),
        hold: life4Name(S, "Holding hands", [0, 0, 0]),
        gap: life4Name(S, "Empty gap", [0, 0, 0]),
        level: life4Name(S, "", [4.6, 0, 0]),
      };
    for (let i = 0; i < M; i++)
      for (let j = i + 1; j < M; j++)
        if (Math.hypot(icePts[i][0] - icePts[j][0], icePts[i][1] - icePts[j][1]) < A * 1.05) links.push([i, j]);
    const linkPos = new Float32Array(links.length * LAYERS * 6);
    linkGeo.setAttribute("position", new T.BufferAttribute(linkPos, 3));
    scene.add(balls, box, level, new T.LineSegments(linkGeo, linkMat));
    let temp = -8;
    const draw = (t = 0) => {
      const ice = 1 - simEase(temp, -2, 1), // 1 when frozen
        warm = simClamp((temp + 20) / 40) * 0.07 * (1 - ice * 0.8),
        at = (i, l) => {
          const a = icePts[i],
            w = waterPts[i],
            wob = S.calm ? 0 : Math.sin(t * 6 + i * 1.7) * warm;
          return [
            simMix(w[0], a[0], ice) + wob,
            simMix(w[1], a[1], ice) + (S.calm ? 0 : Math.cos(t * 5 + i * 2.3) * warm),
            (l - 0.5) * 1.5 + (S.calm ? 0 : Math.sin(t * 4 + i) * warm),
          ];
        };
      let top = -9;
      for (let l = 0; l < LAYERS; l++)
        for (let i = 0; i < M; i++) {
          const p = at(i, l);
          balls.userData.put(l * M + i, p[0], p[1], p[2]);
          top = Math.max(top, p[1]);
        }
      balls.userData.done();
      let w = 0;
      for (let l = 0; l < LAYERS; l++)
        for (const [i, j] of links) {
          const a = at(i, l),
            b = at(j, l);
          linkPos.set([...a, ...b], w);
          w += 6;
        }
      linkGeo.attributes.position.needsUpdate = true;
      linkMat.opacity = ice;
      level.position.y = top + 0.35;
      tags.level.position.set(4.7, level.position.y, 0);
      tags.level.userData.set(ice > 0.5 ? "Top of ice" : "Top of water");
      tags.mol.position.set(-4.4, at(Math.floor(M / 2), 1)[1] + 0.3, 1.6);
      tags.hold.visible = ice > 0.6;
      tags.hold.position.set(0.2, -2.1, 2.4);
      tags.gap.visible = ice > 0.8;
      tags.gap.position.set(-0.93, 0.1, 2);
      S.say(
        ice > 0.8
          ? "Frozen: the molecules hold hands in an open pattern, so ice takes more room and floats. (Drawn bigger than real: about 9% more.)"
          : ice < 0.2
            ? "Liquid: the molecules slide close and wriggle. Cool the water to freezing and watch them lock."
            : "Freezing: the wriggling slows and the molecules lock into the open pattern.",
      );
    };
    S.slider("Temperature", [-20, 20, -8, 1], " °C", (v) => ((temp = v), draw()));
    nx4View(S, [0, 1.3, 0], 13);
    S.frame((dt, t) => S.calm || draw(t));
  },
};

// ---------- a drop of water on a coin, and soap ----------
SIMS["water-dome-soap"] = {
  title: "A water dome and soap",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(21),
      COIN = 3.5,
      SKIN = 56,
      SOAP = 24,
      PEPPER = 12,
      fib = (i, n, shift) => {
        const y = 1 - (i + shift) / n, // 1 at the top of the dome, 0 at its edge
          r = Math.sqrt(1 - y * y),
          a = i * 2.39996;
        return [Math.cos(a) * r, y, Math.sin(a) * r];
      },
      skin = Array.from({ length: SKIN }, (_, i) => fib(i, SKIN, 0.5)),
      spots = Array.from({ length: SOAP }, (_, i) => fib(i, SOAP, 0.25)),
      inner = Array.from({ length: 110 }, () => {
        const p = new T.Vector3(rnd() - 0.5, rnd() * 0.5, rnd() - 0.5).normalize().multiplyScalar(0.25 + rnd() * 0.6);
        return [p.x, Math.abs(p.y) + 0.05, p.z];
      }),
      grains = Array.from({ length: PEPPER }, (_, i) => ({ a: i * 2.39996, near: rnd() * 0.3 })),
      water = waveDots(T, inner.length, 0x4aa3ff, 0.12),
      wskin = waveDots(T, SKIN, 0xd8ecff, 0.14),
      heads = waveDots(T, SOAP, 0xc77dff, 0.2),
      tails = waveDots(T, SOAP, 0xffd23f, 0.1),
      pepper = waveDots(T, PEPPER, 0xb07a3a, 0.1),
      dome = nx4Glass(T, new T.SphereGeometry(1, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), 0x4aa3ff, 0.32, [0, 0, 0]),
      coin = simShape(T, new T.CylinderGeometry(COIN, COIN, 0.25, 40), 0xd9b45a, [0, -0.13, 0], { metalness: 0.4 }),
      pulls = [0.4, 1.2, 2.4].map(() => simArrow(S, 0xffffff, 0.05)),
      tag = {
        water: life4Name(S, "Water molecule", [0, 0, 0]),
        skin: life4Name(S, "Skin", [0, 0, 0]),
        soap: life4Name(S, "Soap", [0, 0, 0]),
        pepper: life4Name(S, "Pepper", [0, 0, 0]),
        pull: life4Name(S, "Pulled inwards", [0, 0, 0]),
        coin: life4Name(S, "Coin", [COIN - 0.2, -0.8, 1.5]),
      };
    scene.add(water, wskin, heads, tails, pepper, dome, coin);
    pulls.forEach((a) => scene.add(a.g));
    let drops = 14,
      soap = 0;
    const draw = () => {
      const burst = drops >= 30,
        hold = 1 - 0.85 * soap,
        R = burst ? COIN : Math.min(COIN - 0.1, (1.3 + drops * 0.07) * (1 + 0.3 * soap)),
        H = burst ? 0.22 : (0.6 + drops * 0.06) * hold,
        at = ([x, y, z], k = 1) => [x * R * k, y * H * k, z * R * k],
        out = ([x, y, z]) => new T.Vector3(x / R, y / H, z / R).normalize(), // straight out from the skin
        up = (p, k) => {
          const n = out(p);
          return [p[0] * R + n.x * k, p[1] * H + n.y * k, p[2] * R + n.z * k];
        };
      dome.scale.set(R, H, R);
      inner.forEach((p, i) => water.userData.put(i, ...at(p)));
      skin.forEach((p, i) => wskin.userData.put(i, ...at(p)));
      const n = Math.round(soap * SOAP);
      spots.forEach((p, i) => {
        heads.userData.put(i, ...(i < n ? at(p) : [0, -99, 0]), 1);
        tails.userData.put(i, ...(i < n ? up(p, 0.35) : [0, -99, 0]), 1);
      });
      // the pepper sits on top of the skin; without its hold, it is pulled out to the edge
      grains.forEach((g, i) => {
        const away = simEase(soap, 0.1, 0.9),
          u = simMix(g.near, 1.25, away) * (Math.PI / 2),
          rim = Math.min(u, Math.PI / 2),
          over = Math.max(0, u - Math.PI / 2) * 2.5,
          ux = Math.cos(g.a) * Math.sin(rim),
          uz = Math.sin(g.a) * Math.sin(rim),
          uy = Math.cos(rim);
        pepper.userData.put(i, ux * R + Math.cos(g.a) * over, uy * H + 0.1, uz * R + Math.sin(g.a) * over);
      });
      [water, wskin, heads, tails, pepper].forEach((d) => d.userData.done());
      pulls.forEach((a, i) => {
        const p = skin[[6, 20, 38][i]],
          n = out(p).multiplyScalar(-0.9 * hold);
        a.g.visible = !burst && hold > 0.2;
        a.set(...up(p, 0.9), n.x, n.y, n.z);
      });
      tag.water.position.set(-R - 1.2, H * 0.35, 0);
      tag.skin.position.set(0, H + 0.9, 0);
      tag.soap.visible = n > 0;
      tag.soap.position.set(R + 1, 2.0, 0);
      tag.pepper.visible = !burst;
      tag.pepper.position.set(R + 1, 0.8, 0);
      tag.pull.visible = pulls[0].g.visible;
      tag.pull.position.set(-R * 0.9, H + 1.7, 0);
      S.say(
        burst
          ? "Too many drops! The skin cannot hold any more and the water runs off the coin."
          : soap > 0.5
            ? "Soap sits in the skin and loosens it. The dome sags and the pepper runs away."
            : soap > 0
              ? "A little soap loosens the skin. The pepper starts to slide out."
              : "Water molecules hold on to each other, so a drop is a dome. We draw a tiny sample: a real drop has a 22-digit number.",
      );
    };
    S.slider("Drops", [1, 30, 14, 1], "", (v) => ((drops = v), draw()));
    S.slider("Soap", [0, 1, 0, 0.05], "", (v) => ((soap = v), draw()));
    nx4View(S, [0, 0.9, 0], 10.5);
  },
};

// ---------- bumps and reactions ----------
SIMS["bump-and-react"] = {
  title: "Bumps that make something new",
  run(S) {
    const { T, scene } = S,
      W = 3.3,
      D = 1.2,
      N = 30,
      RAD = 0.26,
      NEEDED = 4.5, // how hard a bump must be to make something new (the hill)
      rnd = simRandom(31),
      balls = Array.from({ length: N }, (_, i) => ({ kind: i % 2, made: false, x: 0, y: 0, vx: 0, vy: 0 })),
      mesh = new T.InstancedMesh(new T.SphereGeometry(RAD, 14, 10), simMat(T, 0xffffff, 0.5), N),
      colour = [0xff9a3c, 0x4aa3ff, 0x4cd964],
      box = nx4Glass(T, new T.BoxGeometry(2 * W + 0.5, 2 * D + 0.5, 0.7), 0x9fd3ff, 0.1, [0, -0.8, 0]),
      plot = simPicture(S, [0, 2.6, 0], [330, 100], 0.02),
      counts = life4Name(S, "12 bumps, 12 new ones", [0, 1.05, 0]),
      m = new T.Matrix4(),
      c = new T.Color(),
      bumpsSeen = []; // how hard the last bumps were
    let heat = 1.2,
      enzyme = false,
      bumps = 0,
      made = 0;
    mesh.frustumCulled = false;
    scene.add(mesh, box);
    [
      ["Orange molecule", 0xff9a3c, -4.2],
      ["Blue molecule", 0x4aa3ff, 0],
      ["New (green)", 0x4cd964, 4.2],
    ].forEach(([name, colourOf, x]) => {
      scene.add(nx4Ball(T, 0.28, colourOf, [x - 1.2, 4.7, 0]));
      life4Name(S, name, [x + 0.4, 4.7, 0]);
    });
    life4Name(S, "Each dot is one bump", [-2.3, 3.9, 0]);
    const hill = life4Name(S, "Hill: how hard", [1.8, 2.5, 0]);
    const mix = () => {
      bumps = made = 0;
      bumpsSeen.length = 0;
      balls.forEach((b, i) => {
        b.made = false;
        b.x = -W + 0.5 + (i % 11) * ((2 * W - 1) / 10);
        b.y = -D + 0.3 + Math.floor(i / 11) * 0.65;
        const a = rnd() * 6.283,
          sp = 0.8 * (0.3 + rnd() * rnd() * 2.2);
        b.vx = Math.cos(a) * sp;
        b.vy = Math.sin(a) * sp;
      });
    };
    const needed = () => (enzyme ? NEEDED * 0.55 : NEEDED);
    const step = (dt) => {
      for (const b of balls) {
        b.x += b.vx * dt * heat;
        b.y += b.vy * dt * heat;
        if (Math.abs(b.x) > W) (b.x = Math.sign(b.x) * W), (b.vx *= -1);
        if (Math.abs(b.y) > D) (b.y = Math.sign(b.y) * D), (b.vy *= -1);
      }
      for (let i = 0; i < N; i++)
        for (let j = i + 1; j < N; j++) {
          const a = balls[i],
            b = balls[j],
            dx = b.x - a.x,
            dy = b.y - a.y,
            d2 = dx * dx + dy * dy;
          if (d2 > 4 * RAD * RAD || d2 < 1e-6) continue;
          const d = Math.sqrt(d2),
            nx = dx / d,
            ny = dy / d,
            along = (a.vx - b.vx) * nx + (a.vy - b.vy) * ny;
          if (along <= 0) continue; // already moving apart
          if (a.kind !== b.kind && !a.made && !b.made) {
            const hard = along * along * heat * heat; // how hard the bump is: the speed along the line between the two
            bumps++;
            bumpsSeen.push(hard);
            if (bumpsSeen.length > 34) bumpsSeen.shift();
            if (hard > needed()) (a.made = b.made = true), made++;
          }
          a.vx -= along * nx;
          a.vy -= along * ny;
          b.vx += along * nx;
          b.vy += along * ny;
        }
    };
    const draw = () => {
      balls.forEach((b, i) => {
        mesh.setMatrixAt(i, m.makeTranslation(b.x, b.y - 0.8, 0));
        mesh.setColorAt(i, c.setHex(colour[b.made ? 2 : b.kind]));
      });
      mesh.instanceMatrix.needsUpdate = mesh.instanceColor.needsUpdate = true;
      const g = plot.g,
        low = 92,
        peak = low - Math.min(84, needed() * 6.5);
      g.clearRect(0, 0, 330, 100);
      g.fillStyle = "rgba(120,170,255,.35)";
      g.beginPath();
      g.moveTo(180, low);
      g.bezierCurveTo(215, low, 225, peak, 255, peak);
      g.bezierCurveTo(285, peak, 295, low, 328, low);
      g.lineTo(328, 99);
      g.lineTo(180, 99);
      g.fill();
      g.strokeStyle = "#fff";
      g.lineWidth = 2;
      g.stroke();
      g.setLineDash([5, 4]);
      g.beginPath();
      g.moveTo(4, peak);
      g.lineTo(326, peak);
      g.stroke();
      g.setLineDash([]);
      bumpsSeen.forEach((hard, i) => {
        g.fillStyle = hard > needed() ? "#4cd964" : "#ffd23f";
        g.beginPath();
        g.arc(14 + i * 4.6, Math.max(8, low - Math.min(hard, 14) * 6), 3.6, 0, 7);
        g.fill();
      });
      plot.done();
      hill.position.set(1.8, 3.6 - peak * 0.02 + 0.5, 0);
      counts.userData.set(`${bumps} bumps, ${made} new`);
      S.say("Most bumps do nothing. Only a bump above the hill makes something new. (Slowed down and thinned out.)");
    };
    const run = (n) => {
      for (let i = 0; i < n; i++) step(1 / 60);
      draw();
    };
    S.slider("Heat", [0.5, 2.5, 1.2, 0.1], "", (v) => ((heat = v), draw()));
    S.toggle("Enzyme", false, (on) => ((enzyme = on), draw()));
    S.buttons([
      ["Shake", () => run(90)],
      ["Mix again", () => (mix(), draw())],
    ]);
    mix();
    run(120);
    nx4View(S, [0, 2.4, 0], 14);
    S.frame((dt) => {
      if (S.calm) return;
      run(Math.max(1, Math.round(dt * 60)));
    });
  },
};

// ---------- a cage of 60 carbon atoms ----------
SIMS["football-cage"] = {
  title: "A football made of carbon",
  run(S) {
    const { T, scene } = S,
      phi = (1 + Math.sqrt(5)) / 2,
      UNIT = 0.55,
      cyc = ([x, y, z]) => [
        [x, y, z],
        [y, z, x],
        [z, x, y],
      ],
      seen = new Set(),
      atoms = [];
    // the 60 corners: the even shuffles of three sets of numbers, with every sign
    [
      [0, 1, 3 * phi],
      [1, 2 + phi, 2 * phi],
      [phi, 2, 2 * phi + 1],
    ].forEach((base) =>
      cyc(base).forEach(([x, y, z]) => {
        for (const sx of [1, -1])
          for (const sy of [1, -1])
            for (const sz of [1, -1]) {
              const p = new T.Vector3(x * sx, y * sy, z * sz),
                key = p
                  .toArray()
                  .map((v) => v.toFixed(3))
                  .join();
              if (!seen.has(key)) seen.add(key), atoms.push(p.multiplyScalar(UNIT));
            }
      }),
    );
    const cage = new T.Group(),
      dots = waveDots(T, atoms.length, 0x7f8aa3, 0.2),
      stick = lifeMat(T, 0xd8d2c2),
      // a face: the corners nearest its middle, filled in
      faceAt = (dir, n, colour) => {
        const d = new T.Vector3(...dir).normalize(),
          near = atoms
            .map((p) => ({ p, k: p.dot(d) }))
            .sort((a, b) => b.k - a.k)
            .slice(0, n)
            .map((o) => o.p),
          mid = near.reduce((v, p) => v.add(p), new T.Vector3()).divideScalar(n),
          side = new T.Vector3()
            .crossVectors(d, Math.abs(d.y) > 0.9 ? new T.Vector3(1, 0, 0) : new T.Vector3(0, 1, 0))
            .normalize(),
          fwd = new T.Vector3().crossVectors(d, side),
          ring = near.sort(
            (a, b) =>
              Math.atan2(a.clone().sub(mid).dot(fwd), a.clone().sub(mid).dot(side)) -
              Math.atan2(b.clone().sub(mid).dot(fwd), b.clone().sub(mid).dot(side)),
          ),
          pos = [];
        ring.forEach((p, i) =>
          pos.push(
            ...mid.clone().multiplyScalar(1.015).toArray(),
            ...p.clone().multiplyScalar(1.015).toArray(),
            ...ring[(i + 1) % n].clone().multiplyScalar(1.015).toArray(),
          ),
        );
        const geo = new T.BufferGeometry().setAttribute("position", new T.Float32BufferAttribute(pos, 3)),
          mesh = new T.Mesh(geo, lifeMat(T, colour, 0.8, { side: T.DoubleSide, depthWrite: false }));
        cage.add(mesh);
        return { mesh, mid };
      },
      fives = [
        [0, 1, phi],
        [0, 1, -phi],
        [0, -1, phi],
        [0, -1, -phi],
        [1, phi, 0],
        [1, -phi, 0],
        [-1, phi, 0],
        [-1, -phi, 0],
        [phi, 0, 1],
        [phi, 0, -1],
        [-phi, 0, 1],
        [-phi, 0, -1],
      ].map((d) => faceAt(d, 5, 0xff9a3c)),
      sixes = [
        ...[1, -1].flatMap((a) => [1, -1].flatMap((b) => [1, -1].map((c) => [a, b, c]))),
        ...[1, -1].flatMap((a) => [1, -1].map((b) => [0, a / phi, b * phi])),
        ...[1, -1].flatMap((a) => [1, -1].map((b) => [a / phi, b * phi, 0])),
        ...[1, -1].flatMap((a) => [1, -1].map((b) => [a * phi, 0, b / phi])),
      ].map((d) => faceAt(d, 6, 0x2ec4b6)),
      counter = life4Name(S, "Pentagons counted: 12 of 12", [0, -3.1, 0]);
    atoms.forEach((p, i) => dots.userData.put(i, p.x, p.y, p.z));
    dots.userData.done();
    atoms.forEach((a, i) =>
      atoms.slice(i + 1).forEach((b) => {
        if (Math.abs(a.distanceTo(b) - 2 * UNIT) < 0.02) cage.add(simRod(T, a.toArray(), b.toArray(), 0.05, stick));
      }),
    );
    cage.add(dots);
    scene.add(cage);
    [
      ["Pentagon", 0xff9a3c, -3.6],
      ["Hexagon", 0x2ec4b6, 0],
      ["Carbon atom", 0x7f8aa3, 3.6],
    ].forEach(([name, colour, x]) => {
      scene.add(nx4Ball(T, 0.26, colour, [x - 1.5, 3.6, 0]));
      life4Name(S, name, [x + 0.3, 3.6, 0]);
    });
    // count the pentagons from the top down, so that the count grows in a tidy order
    fives.sort((a, b) => b.mid.y - a.mid.y);
    let counted = 12;
    const draw = () => {
      fives.forEach((f, i) => (f.mesh.visible = i < counted));
      counter.userData.set(`Pentagons counted: ${counted} of 12`);
      S.say(
        "60 carbon atoms joined in a cage of 12 pentagons and 20 hexagons, like a football. Scientists found it in 1985.",
      );
    };
    S.slider("Count pentagons", [0, 12, 12, 1], "", (v) => ((counted = v), draw()));
    S.slider("Turn", [0, 360, 25, 5], "°", (v) => (cage.rotation.y = (v * Math.PI) / 180));
    S.toggle("Hexagons", true, (on) => sixes.forEach((f) => (f.mesh.visible = on)));
    nx4View(S, [0, 0.3, 0], 12);
  },
};

// ---------- a sensor that only a chilli molecule fits ----------
SIMS["chilli-sensor"] = {
  title: "The chilli sensor and its key",
  run(S) {
    const { T, scene } = S,
      K = 1.35, // how big the shapes are drawn
      poly = (pts, scale = K) => new T.Shape(pts.map(([x, y]) => new T.Vector2(x * scale, y * scale))),
      // the shapes: the chilli molecule's L fits the pocket; the others do not
      SHAPES = {
        chilli: {
          name: "Chilli molecule",
          colour: 0xe8402c,
          pts: [
            [-0.9, -0.6],
            [0.9, -0.6],
            [0.9, 0],
            [-0.3, 0],
            [-0.3, 0.9],
            [-0.9, 0.9],
          ],
          fits: true,
        },
        menthol: {
          name: "Menthol molecule",
          colour: 0x39d0c0,
          pts: [
            [-0.9, -0.6],
            [0.3, -0.6],
            [0.3, 0],
            [0.9, 0],
            [0.9, 0.6],
            [-0.3, 0.6],
            [-0.3, 0],
            [-0.9, 0],
          ],
          says: "Menthol is the wrong shape for the chilli sensor. It fits a different sensor, one for cold!",
        },
        sugar: {
          name: "Sugar molecule",
          colour: 0xf2c14e,
          pts: Array.from({ length: 6 }, (_, k) => [
            Math.cos((k * Math.PI) / 3) * 0.85,
            Math.sin((k * Math.PI) / 3) * 0.85,
          ]),
          says: "Sugar is the wrong shape too. It fits another sensor on the tongue, the sweet one.",
        },
      },
      hole = new T.Shape(
        SHAPES.chilli.pts.map(([x, y]) => new T.Vector2((x * 1.07 - 0.03) * K, (y * 1.07 - 0.03) * K)).reverse(),
      ),
      plateShape = poly([
        [-2.6, -2],
        [2.6, -2],
        [2.6, 2],
        [-2.6, 2],
      ]),
      plateMat = lifeMat(T, 0x8a63c9, 1, { emissive: 0x000000 }),
      plate = new T.Mesh(
        new T.ExtrudeGeometry(Object.assign(plateShape, { holes: [hole] }), { depth: 0.9, bevelEnabled: false }),
        plateMat,
      ),
      back = simShape(T, new T.BoxGeometry(5.2, 4, 0.3), 0x5a3f92, [0, 0, -0.15]),
      key = new T.Mesh(new T.BufferGeometry(), lifeMat(T, 0xffffff)),
      tags = {
        sensor: life4Name(S, "Sensor protein", [-1.7, -2.7, 0]),
        pocket: life4Name(S, "Pocket", [2.0, -1.1, 1.2]),
        key: life4Name(S, "Menthol molecule", [0, 0, 0]),
        result: life4Name(S, "Hot! Message sent", [3.1, 1.2, 0]),
      };
    scene.add(plate, back, key);
    let which = "chilli",
      go = 0.55,
      now = 0;
    const pick = (k) => {
      which = k;
      const sh = SHAPES[k];
      key.geometry.dispose();
      key.geometry = new T.ExtrudeGeometry(poly(sh.pts), { depth: 0.7, bevelEnabled: false });
      key.material.color.setHex(sh.colour);
    };
    const draw = (t = 0) => {
      const sh = SHAPES[which],
        fits = !!sh.fits,
        reach = fits ? go : Math.min(go, 0.55), // a wrong shape cannot get into the pocket
        wobble = !fits && go > 0.55 && !S.calm ? Math.sin(t * 14) * 0.08 * (go - 0.55) : 0,
        locked = fits && go > 0.97;
      key.position.set(
        simMix(-4, -0.0, reach) + wobble,
        simMix(2.4, 0, reach),
        simMix(3.2, 0.05, simEase(reach, 0.2, 1)),
      );
      key.rotation.z = simMix(-0.5, 0, simEase(reach, 0.2, 0.9));
      plateMat.emissive.setHex(locked ? 0x5a2a0c : 0x000000);
      tags.key.userData.set(sh.name);
      tags.key.position.set(key.position.x - 0.6, key.position.y + 1.7, key.position.z);
      tags.result.visible = locked;
      S.say(
        locked
          ? "It fits! The sensor opens and tells the brain: hot. (Real sensors flex a little, so a fit is not stiff.)"
          : fits
            ? "Slide the chilli molecule towards the pocket. Its shape matches the hole."
            : go > 0.55
              ? sh.says
              : "Slide it in. Does this shape match the pocket?",
      );
    };
    S.slider("Slide in", [0, 1, 0.55, 0.01], "", (v) => ((go = v), draw(now)));
    S.buttons(Object.entries(SHAPES).map(([k, sh]) => [sh.name.split(" ")[0], () => (pick(k), draw())]));
    pick("chilli");
    nx4View(S, [0, 0.7, 0], 12);
    draw();
    S.frame((dt, t) => ((now = t), S.calm || draw(t)));
  },
};

// ---------- salt is not made of molecules ----------
SIMS["salt-not-molecule"] = {
  title: "Salt is not a molecule",
  run(S) {
    const { T, scene } = S,
      N = 4,
      SPACE = 1.1,
      na = atomEl("Na"),
      cl = atomEl("Cl"),
      lattice = new T.Group(),
      sodium = waveDots(T, (N * N * N) / 2, na.color, 0.3),
      chlorine = waveDots(T, (N * N * N) / 2, cl.color, 0.45),
      grain = nx4Glass(T, new T.BoxGeometry(1, 1, 1), 0xffffff, 0.9, [0, 0, 0]),
      water = new T.Group(),
      names = {
        grain: life4Name(S, "Grain of salt", [0, -2.8, 0]),
        sodium: life4Name(S, "Sodium", [-2.6, 2.4, 0]),
        chlorine: life4Name(S, "Chlorine", [2.6, 2.4, 0]),
        pattern: life4Name(S, "A pattern, not molecules", [0, -3.2, 0]),
        water: life4Name(S, "Water molecule", [5.2, -1.5, 0]),
      };
    let a = 0,
      b = 0;
    for (let i = 0; i < N; i++)
      for (let j = 0; j < N; j++)
        for (let k = 0; k < N; k++) {
          const at = [(i - 1.5) * SPACE, (j - 1.5) * SPACE, (k - 1.5) * SPACE];
          if ((i + j + k) % 2) sodium.userData.put(a++, ...at);
          else chlorine.userData.put(b++, ...at);
        }
    sodium.userData.done();
    chlorine.userData.done();
    lattice.add(sodium, chlorine);
    water.add(
      nx4Ball(T, 0.5, atomEl("O").color, [0, 0, 0]),
      nx4Ball(T, 0.3, atomEl("H").color, [-0.75, -0.6, 0]),
      nx4Ball(T, 0.3, atomEl("H").color, [0.75, -0.6, 0]),
      simRod(T, [0, 0, 0], [-0.75, -0.6, 0], 0.07, lifeMat(T, 0xd8d2c2)),
      simRod(T, [0, 0, 0], [0.75, -0.6, 0], 0.07, lifeMat(T, 0xd8d2c2)),
    );
    water.position.set(5.2, -0.4, 0);
    scene.add(lattice, grain, water);
    const key = [
      [na, -4.4],
      [cl, 0.9],
    ].map(([e, x]) => nx4Ball(T, 0.3, e.color, [x, 2.4, 0]));
    scene.add(...key);
    let zoom = 0.2;
    const draw = () => {
      const near = simEase(zoom, 0.25, 0.75); // the pattern comes up as the grain is passed
      grain.scale.setScalar(simMix(1.6, 5.5, simEase(zoom, 0, 0.75)));
      grain.material.opacity = 0.9 * (1 - near);
      grain.visible = near < 1;
      lattice.scale.setScalar(Math.max(0.001, simMix(0.15, 1, near)));
      lattice.visible = near > 0;
      names.grain.visible = zoom < 0.4;
      names.sodium.visible =
        names.chlorine.visible =
        names.pattern.visible =
        key[0].visible =
        key[1].visible =
          zoom > 0.7;
      S.say(
        zoom < 0.4
          ? "A grain of salt looks solid and white. Zoom in to see what it is made of."
          : zoom < 0.7
            ? "Zooming in... the grain turns into a neat pattern."
            : "Salt is a pattern of two kinds of atoms, repeating. No separate molecules. (Atoms have no real colours.)",
      );
    };
    S.slider("Zoom in", [0, 1, 0.2, 0.01], "", (v) => ((zoom = v), draw()));
    S.toggle("Water molecule", false, (on) => ((water.visible = names.water.visible = on), draw()));
    nx4View(S, [1.2, 0, 0], 12);
  },
};
