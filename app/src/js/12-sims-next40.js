/* 3D scenes, group "next40": balanced forces, the direction and size of forces, and springs (lists:
   app/content/3d_sims/batch04.md). Engine and the way a scene is written: 12-sim-engine.js. Reuses the shared pieces
   (12-sims-00-shared.js), the room and the clock of 12-sims-motion.js, the view helper c2Look (12-sims-chem2.js) and the name
   tags of 12-sims-life4.js. Every name here starts with n40. */

// the points of a coil of wire hanging from (x, top, z) to (x, bottom, z), thinning to a thread at both ends
const n40Helix = (x, top, bottom, turns, radius, z = 0) => {
  const n = turns * 14;
  return Array.from({ length: n + 1 }, (_, i) => {
    const u = i / n,
      a = u * turns * Math.PI * 2,
      r = radius * Math.min(1, u * 10, (1 - u) * 10);
    return [x + Math.cos(a) * r, top + (bottom - top) * u, z + Math.sin(a) * r];
  });
};
// a wire through points that can be drawn again: mesh.userData.shape(points)
const n40Wire = (S, color, r, map) => {
  const m = new S.T.Mesh(new S.T.BufferGeometry(), simMat(S.T, color, 0.4, { metalness: 0.5, map }));
  S.scene.add(m);
  m.userData.shape = (pts) => simReshape(m, simPipe(S.T, pts, r, pts.length));
  return m;
};
// a column of coins, hanging from the point [x, y, z] (its top): column.userData.show(how many) shows that many
const n40Coins = (S, [x, y, z], most) => {
  const column = new S.T.Group(),
    coins = Array.from({ length: most }, (_, i) => {
      const c = new S.T.Mesh(
        new S.T.CylinderGeometry(0.4, 0.4, 0.1, 18),
        simMat(S.T, 0xe6b422, 0.3, { metalness: 0.6 }),
      );
      c.position.y = -0.1 - i * 0.105;
      column.add(c);
      return c;
    });
  column.position.set(x, y, z);
  column.userData.show = (n) => coins.forEach((c, i) => (c.visible = i < n));
  S.scene.add(column);
  return column;
};

/* ---------- Balanced forces: marble on a bowl, a flat and a hill ---------- */

// the three surfaces: how high each is, and how steep, a distance x from its middle
const N40_SURFACES = [
  { name: "Bowl", end: "Rolls back", x: -3.5, high: (x) => 0.4 * x * x, slope: (x) => 0.8 * x, color: 0x5b8bd6 },
  { name: "Flat", end: "Stays put", x: 0, high: () => 0.45, slope: () => 0, color: 0xc9a45a },
  { name: "Hill", end: "Rolls away", x: 3.5, high: (x) => 0.9 - 0.4 * x * x, slope: (x) => -0.8 * x, color: 0x6aae5a },
];
SIMS["marble-balances"] = {
  title: "Balanced: bowl, flat or hill?",
  run(S) {
    const { T, scene } = S,
      EDGE = 1.35,
      marbleMat = simMat(T, 0xffc83d, 0.25, { metalness: 0.2 }),
      balls = N40_SURFACES.map((s) => {
        const shape = new T.Shape();
        shape.moveTo(-1.5, -0.4);
        for (let i = 0; i <= 15; i++) shape.lineTo(-1.5 + 0.2 * i, s.high(-1.5 + 0.2 * i));
        shape.lineTo(1.5, -0.4);
        const geo = new T.ExtrudeGeometry(shape, { depth: 1.4, bevelEnabled: false });
        geo.translate(0, 0.4, -0.7);
        scene.add(simShape(T, geo, s.color, [s.x, 0, 0]));
        life4Name(S, s.name, [s.x, 2.3, 0]);
        life4Name(S, s.end, [s.x, -0.75, 1]);
        const mesh = new T.Mesh(new T.SphereGeometry(0.22, 20, 14), marbleMat);
        scene.add(mesh);
        return { s, mesh, x: 0, v: 0 };
      }),
      marbleName = life4Name(S, "Marble", [0, 1.5, 0]);
    let nudge = 0.5;
    motRoom(S, 0x23324f, 0x5a4a3a);
    c2Look(S, [0, 2.8, 10.5], [0, 0.9, 0], 6, 15);
    life4Lift(S);
    const push = () => balls.forEach((b) => ((b.x = nudge * 0.9), (b.v = 0))),
      step = (dt) =>
        balls.forEach((b) => {
          const m = b.s.slope(b.x);
          b.v += ((-9 * m) / (1 + m * m)) * dt;
          b.v *= 1 - 1.3 * dt;
          b.x = simClamp(b.x + b.v * dt, -EDGE, EDGE);
          if (Math.abs(b.x) === EDGE) b.v = 0;
        }),
      draw = () => {
        balls.forEach((b) => b.mesh.position.set(b.s.x + b.x, 0.4 + b.s.high(b.x) + 0.22, 0));
        marbleName.position.set(balls[1].mesh.position.x, 1.5, 0);
      };
    S.slider("Size of nudge", [0, 1, 0.5, 0.05], "", (v) => {
      nudge = v;
      push();
      S.say(
        v < 0.03
          ? "No nudge: all three marbles sit balanced, even on top of the hill. Now try a nudge."
          : "Bowl: the marble rolls back, stable. Hill: it rolls away, unstable. Flat: it stays where it is.",
      );
    });
    S.buttons([["Nudge again", push]]);
    motClock(S, step, draw);
  },
};

/* ---------- Balanced forces: three legs or four ---------- */

// the plane a table rests on: heights h at three floor points [x, z]
const n40Plane = ([[x1, z1], [x2, z2], [x3, z3]], [h1, h2, h3]) => {
  const det = (x2 - x1) * (z3 - z1) - (x3 - x1) * (z2 - z1),
    b = ((h2 - h1) * (z3 - z1) - (h3 - h1) * (z2 - z1)) / det,
    c = ((x2 - x1) * (h3 - h1) - (x3 - x1) * (h2 - h1)) / det;
  return { a: h1 - b * x1 - c * z1, b, c };
};
// is the point (0, 0) inside the triangle of three points?
const n40Inside = ([[x1, z1], [x2, z2], [x3, z3]]) => {
  const d = (z2 - z3) * (x1 - x3) + (x3 - x2) * (z1 - z3),
    l1 = ((z2 - z3) * -x3 + (x3 - x2) * -z3) / d,
    l2 = ((z3 - z1) * -x3 + (x1 - x3) * -z3) / d;
  return Math.min(l1, l2, 1 - l1 - l2) > -1e-9;
};
SIMS["three-or-four-legs"] = {
  title: "Three legs or four: does the table rock?",
  run(S) {
    const { T, scene } = S,
      LEG = 1.5,
      wood = simMat(T, 0xa8713a, 0.8),
      air = simMat(T, 0xe0483a, 0.8),
      top = new T.Mesh(new T.CylinderGeometry(1.7, 1.7, 0.14, 32), wood),
      stone = new T.Mesh(new T.CylinderGeometry(0.45, 0.6, 1, 14), simMat(T, 0x8d8d95, 0.95)),
      legs = Array.from({ length: 4 }, () => new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 1, 10), wood)),
      up = new T.Vector3(0, 1, 0),
      now = { a: 0, b: 0, c: 0 },
      want = { a: 0, b: 0, c: 0 },
      tagTop = life4Name(S, "Table top", [0, 2.9, 0]),
      tagStone = life4Name(S, "Stone", [0, 0, 0]),
      tagGap = life4Name(S, "Gap", [0, 0, 0]);
    let four = true,
      rise = 0.3,
      side = 0,
      feet = [];
    scene.add(top, stone, ...legs);
    motRoom(S, 0x23324f, 0x6d5a45);
    c2Look(S, [0, 3.1, 7.4], [0, 1, 0], 5, 14);
    life4Lift(S);
    // where the table rests: three legs that hold the middle of it up, with no other leg pushed into the floor
    const settle = () => {
      const n = four ? 4 : 3,
        low = (i) => (i === 0 ? rise : 0);
      feet = Array.from({ length: n }, (_, i) => {
        const t = Math.PI * (four ? 0.25 : 0.5) + (i * 2 * Math.PI) / n;
        return [1.25 * Math.cos(t), 1.25 * Math.sin(t)];
      });
      const fits = [];
      for (let i = 0; i < n; i++)
        for (let j = i + 1; j < n; j++)
          for (let k = j + 1; k < n; k++) {
            const at = [i, j, k],
              p = n40Plane(
                at.map((l) => feet[l]),
                at.map(low),
              );
            if (
              n40Inside(at.map((l) => feet[l])) &&
              feet.every(([x, z], l) => p.a + p.b * x + p.c * z >= low(l) - 1e-9)
            )
              fits.push(p);
          }
      Object.assign(want, fits[side % fits.length]);
      if (S.calm) Object.assign(now, want);
    };
    const draw = (dt) => {
      const k = Math.min(1, dt * 9);
      for (const key of ["a", "b", "c"]) now[key] += (want[key] - now[key]) * k;
      const norm = new T.Vector3(-now.b, 1, -now.c).normalize(),
        floorAt = (i) => (i === 0 ? rise : 0);
      top.position.set(0, now.a + LEG + 0.07, 0);
      top.quaternion.setFromUnitVectors(up, norm);
      let gapMost = 0,
        gapLeg = 0;
      legs.forEach((leg, i) => {
        leg.visible = i < feet.length;
        if (!leg.visible) return;
        const [x, z] = feet[i],
          base = now.a + now.b * x + now.c * z;
        leg.scale.y = LEG;
        leg.material = base - floorAt(i) > 0.03 ? air : wood;
        leg.position.set(x, base + LEG / 2, z);
        if (base - floorAt(i) > gapMost) (gapMost = base - floorAt(i)), (gapLeg = i);
      });
      stone.visible = tagStone.visible = rise > 0.02;
      stone.scale.y = Math.max(rise, 0.01);
      stone.position.set(feet[0][0], rise / 2, feet[0][1]);
      tagStone.position.set(feet[0][0] + 1.2, rise / 2 + 0.2, feet[0][1] + 0.6);
      tagGap.visible = gapMost > 0.03;
      if (tagGap.visible) tagGap.position.set(feet[gapLeg][0] + 0.7, gapMost / 2 + 0.1, feet[gapLeg][1]);
      tagTop.position.set(0, now.a + LEG + 1.2, 0);
    };
    const say = () =>
      S.say(
        rise < 0.02
          ? "The floor is flat, so every leg touches it. Raise the stone under one leg."
          : four
            ? "Four legs: one corner is held up, so the table rocks between two resting places. Press Rock it."
            : "Three legs: the table always rests on all three. It tilts, but never rocks, because three points make one flat plane.",
      );
    S.slider("Stone height", [0, 4.5, 3, 0.1], " cm", (v) => {
      rise = v * 0.1;
      settle();
      say();
    });
    S.toggle("Four legs", true, (on) => {
      four = on;
      settle();
      say();
    });
    S.buttons([
      [
        "Rock it",
        () => {
          side++;
          settle();
        },
      ],
    ]);
    S.frame((dt) => draw(S.calm ? 1 : dt));
  },
};

/* ---------- Balanced forces: two supports share a load ---------- */

SIMS["load-sharing-bands"] = {
  title: "Two bands share a load",
  run(S) {
    const { T, scene } = S,
      TOP = 4.8,
      REST = 1.2,
      GIVE = 0.1, // how far a band stretches for each newton, in drawn units
      EDGE = 2.8,
      band = [0xe8833a, 0x3aa86b].map((c) => new T.Mesh(new T.CylinderGeometry(1, 1, 1, 10), simMat(T, c, 0.6))),
      ruler = new T.Mesh(new T.BoxGeometry(7, 0.16, 0.7), simMat(T, 0xf0d060, 0.6)),
      bag = new T.Mesh(new T.BoxGeometry(1, 1, 1), simMat(T, 0xc2562f, 0.9)),
      thread = new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 1, 6), simMat(T, 0xdddddd, 0.6)),
      pull = [simArrow(S, 0xff8a3d, 0.08), simArrow(S, 0xff8a3d, 0.08)],
      weightArrow = simArrow(S, 0xffffff, 0.08),
      tagPull = [life4Name(S, "", [0, 0, 0]), life4Name(S, "", [0, 0, 0])],
      tagWeight = life4Name(S, "", [0, 0, 0]),
      tagBag = life4Name(S, "Bag", [0, 0, 0]);
    let spot = 10,
      weight = 6;
    scene.add(...band, ruler, bag, thread, simShape(T, new T.BoxGeometry(8.4, 0.3, 0.9), 0x6b4a2a, [0, TOP + 0.15, 0]));
    life4Name(S, "Fixed bar", [0, TOP + 0.8, 0]);
    life4Name(S, "Left band", [-EDGE, TOP - 0.55, 0.3]);
    life4Name(S, "Right band", [EDGE, TOP - 0.55, 0.3]);
    const tagRuler = life4Name(S, "Ruler", [0, 0, 0]);
    motRoom(S, 0x23324f, 0x5a4a3a);
    c2Look(S, [0, 3, 11.6], [0, 2.6, 0], 7, 16);
    life4Lift(S);
    const draw = () => {
      const t = spot / 40,
        share = [weight * (1 - t), weight * t],
        end = share.map((f) => TOP - REST - f * GIVE),
        slope = (end[1] - end[0]) / (2 * EDGE),
        xb = -EDGE + 2 * EDGE * t,
        yb = end[0] + slope * (xb + EDGE),
        size = 0.5 + weight * 0.05;
      band.forEach((m, i) => {
        const x = (i ? 1 : -1) * EDGE;
        simLay(T, m, new T.Vector3(x, TOP, 0), new T.Vector3(x, end[i], 0));
        m.scale.x = m.scale.z = 0.1 / Math.sqrt((TOP - end[i]) / REST);
        pull[i].set(x * 1.4, end[i], 0, 0, share[i] * 0.17, 0);
        tagPull[i].userData.set(`Pull ${+share[i].toFixed(1)} N`);
        tagPull[i].position.set(x * 1.4, end[i] - 0.55, 0);
      });
      ruler.position.set(0, (end[0] + end[1]) / 2 - 0.08, 0);
      ruler.rotation.z = Math.atan(slope);
      thread.scale.y = 0.5;
      thread.position.set(xb, yb - 0.33, 0);
      bag.scale.set(size, size, size);
      bag.position.set(xb, yb - 0.58 - size / 2, 0);
      tagBag.position.set(xb, yb - 0.58 - size / 2, 0.6);
      weightArrow.set(xb, yb - 0.58 - size, 0, 0, -weight * 0.1, 0);
      tagWeight.userData.set(`Weight ${weight} N`);
      tagWeight.position.set(xb, yb - 0.58 - size - weight * 0.1 - 0.4, 0);
      tagRuler.position.set(0, (end[0] + end[1]) / 2 + 0.6, 0.4);
      S.say(
        t < 0.4
          ? "The bag hangs nearer the left band, so the left band takes more of the weight and stretches more."
          : t > 0.6
            ? "The bag hangs nearer the right band, so the right band takes more of the weight and stretches more."
            : "The bag hangs in the middle, so the two bands share the weight equally. Slide it and see.",
      );
    };
    S.slider("Bag spot", [0, 40, 10, 1], " cm", (v) => ((spot = v), draw()));
    S.slider("Bag weight", [2, 10, 6, 1], " N", (v) => ((weight = v), draw()));
  },
};

/* ---------- Direction and size of forces: tip to tail ---------- */

SIMS["tip-to-tail-arrows"] = {
  title: "Tip to tail: two pulls together",
  run(S) {
    const { T, scene } = S,
      U = 0.75, // drawn length of one newton
      ox = -3.2,
      oy = -1.2,
      arrow = {
        a: simArrow(S, 0xff9a3d, 0.07),
        b: simArrow(S, 0x4da3ff, 0.07),
        sum: simArrow(S, 0xffffff, 0.09),
        east: simArrow(S, 0x5fd68a, 0.07),
        north: simArrow(S, 0xc58bff, 0.07),
      },
      name = {
        a: life4Name(S, "Pull A", [0, 0, 0]),
        b: life4Name(S, "Pull B", [0, 0, 0]),
        sum: life4Name(S, "Together", [0, 0, 0]),
        east: life4Name(S, "East part", [0, 0, 0]),
        north: life4Name(S, "North part", [0, 0, 0]),
      },
      grid = [];
    let a = 3,
      b = 3,
      angle = 70,
      split = false,
      numbers = false;
    for (let i = -2; i <= 9; i++) grid.push(ox + i * U, oy - U, -0.02, ox + i * U, oy + 6 * U, -0.02);
    for (let j = -1; j <= 5; j++) grid.push(ox - 2 * U, oy + j * U, -0.02, ox + 9 * U, oy + j * U, -0.02);
    scene.add(
      new T.LineSegments(
        new T.BufferGeometry().setAttribute("position", new T.Float32BufferAttribute(grid, 3)),
        new T.LineBasicMaterial({ color: 0x4a5a80 }),
      ),
      simAt(new T.Mesh(new T.PlaneGeometry(10.5, 6.2), new T.MeshBasicMaterial({ color: 0x141c34 })), 0.4, 0.9, -0.1),
      simShape(T, new T.SphereGeometry(0.1, 12, 8), 0xffffff, [ox, oy, 0.05]),
    );
    life4Name(S, "East", [ox + 8.3 * U, oy - 0.4, 0]);
    life4Name(S, "North", [ox - 1.2 * U, oy + 4.6 * U, 0]);
    life4Name(S, "Start", [ox - 0.9, oy - 0.45, 0]);
    c2Look(S, [0, 0.4, 11.5], [0, 0.4, 0], 7, 16);
    life4Lift(S);
    const word = (key, text, value) => name[key].userData.set(numbers ? `${text} ${+value.toFixed(1)} N` : text),
      put = (key, x, y, dx, dy, show, tx, ty) => {
        arrow[key].set(x, y, 0.05, dx, dy, 0);
        name[key].visible = show && Math.hypot(dx, dy) > 0.2;
        arrow[key].g.visible = arrow[key].g.visible && show;
        name[key].position.set(tx, ty, 0);
      },
      draw = () => {
        const phi = (angle * Math.PI) / 180,
          ax = a * U,
          bx = b * U * Math.cos(phi),
          by = b * U * Math.sin(phi),
          sx = ax + bx,
          sy = by,
          len = Math.hypot(sx, sy) || 1,
          size = len / U;
        put("a", ox, oy, ax, 0, !split, ox + ax / 2, oy - 0.5);
        put(
          "b",
          ox + ax,
          oy,
          bx,
          by,
          !split,
          ox + ax + bx / 2 + Math.sin(phi) * 0.7,
          oy + by / 2 - Math.cos(phi) * 0.7,
        );
        put("sum", ox, oy, sx, sy, true, ox + sx / 2 - (sy / len) * 0.8, oy + sy / 2 + (sx / len) * 0.8);
        put("east", ox, oy, sx, 0, split, ox + sx / 2, oy - 0.5);
        put("north", ox + sx, oy, 0, sy, split, ox + sx + 0.9, oy + sy / 2);
        word("a", "Pull A", a);
        word("b", "Pull B", b);
        word("sum", "Together", size);
        word("east", "East part", sx / U);
        word("north", "North part", sy / U);
        S.say(
          split
            ? "One slanting pull split in two: a part going east plus a part going north. Together they make the same pull."
            : angle < 25
              ? "Both pulls go nearly the same way, so together they are nearly as big as the two added up."
              : angle > 155
                ? "The pulls go nearly opposite ways, so they cancel and together is small."
                : "Put B's tail on A's tip. Together is the arrow from the start to B's tip. Arrows are a way of picturing pulls.",
        );
      };
    S.slider("Pull A", [0.5, 4, 3, 0.5], " N", (v) => ((a = v), draw()));
    S.slider("Pull B", [0.5, 4, 3, 0.5], " N", (v) => ((b = v), draw()));
    S.slider("Angle between", [0, 180, 70, 5], "°", (v) => ((angle = v), draw()));
    S.toggle("Split together", false, (on) => ((split = on), draw()));
    S.toggle("Show numbers", false, (on) => ((numbers = on), draw()));
  },
};

/* ---------- Direction and size of forces: cross the river ---------- */

SIMS["cross-the-river"] = {
  title: "Cross the river: where the boat points and where it goes",
  run(S) {
    const { T, scene } = S,
      WIDTH = 3,
      X0 = -1.8,
      K = 0.5, // how long an arrow is for each metre a second
      GO = 0.28, // how far the boat goes in a second for each metre a second
      boat = new T.Group(),
      hull = new T.Mesh(new T.BoxGeometry(0.46, 0.2, 1), simMat(T, 0xc6894a, 0.8)),
      bow = new T.Mesh(new T.ConeGeometry(0.23, 0.45, 4), simMat(T, 0xc6894a, 0.8)),
      push = simArrow(S, 0xff9a3d, 0.07),
      flow = simArrow(S, 0x4da3ff, 0.07),
      real = simArrow(S, 0xffffff, 0.09),
      water = Array.from({ length: 3 }, () => simArrow(S, 0xcfe8ff, 0.05)),
      tagPush = life4Name(S, "Boat's push", [0, 0, 0]),
      tagFlow = life4Name(S, "Current", [0, 0, 0]),
      tagReal = life4Name(S, "Real way", [0, 0, 0]),
      tagLand = life4Name(S, "Lands here", [0, 0, 0]),
      tagOpposite = life4Name(S, "Opposite", [X0, 0.4, -WIDTH / 2 - 1.3]),
      flag = simShape(T, new T.CylinderGeometry(0.05, 0.05, 0.9, 8), 0xff5a3a, [0, 0.45, -WIDTH / 2]);
    let angle = 0,
      speed = 3,
      current = 1.5,
      time = 0;
    hull.position.y = 0.12;
    bow.rotation.x = -Math.PI / 2;
    bow.position.set(0, 0.12, -0.7);
    boat.add(hull, bow);
    scene.add(
      boat,
      flag,
      simAt(new T.Mesh(new T.PlaneGeometry(16, WIDTH), simMat(T, 0x3a86c8, 0.3)), 0, 0.01, 0).rotateX(-Math.PI / 2),
      simAt(new T.Mesh(new T.PlaneGeometry(16, 2.4), simMat(T, 0x6a9a4a, 1)), 0, 0.01, WIDTH / 2 + 1.2).rotateX(
        -Math.PI / 2,
      ),
      simAt(new T.Mesh(new T.PlaneGeometry(16, 2.4), simMat(T, 0x6a9a4a, 1)), 0, 0.01, -WIDTH / 2 - 1.2).rotateX(
        -Math.PI / 2,
      ),
    );
    simAt(flag, 0, 0.45, 0);
    life4Name(S, "Starts here", [X0, 0.4, WIDTH / 2 + 0.7]);
    scene.add(simShape(T, new T.CylinderGeometry(0.06, 0.06, 0.7, 8), 0xffffff, [X0, 0.35, -WIDTH / 2]));
    c2Look(S, [0, 10, 4.2], [0, 0, 0], 7, 16);
    life4Lift(S);
    const velocity = () => {
        const s = (angle * Math.PI) / 180;
        return {
          bx: -speed * Math.sin(s),
          bz: -speed * Math.cos(s),
          vx: -speed * Math.sin(s) + current,
          vz: -speed * Math.cos(s),
        };
      },
      endAt = () => {
        const v = velocity();
        return X0 + (v.vx / -v.vz) * WIDTH;
      },
      step = (dt) => (time += dt),
      draw = () => {
        const v = velocity(),
          total = WIDTH / (-v.vz * GO),
          t = Math.min(time, total),
          x = X0 + v.vx * GO * t,
          z = WIDTH / 2 + v.vz * GO * t,
          land = endAt();
        boat.position.set(x, 0, z);
        boat.rotation.y = (angle * Math.PI) / 180;
        push.set(x, 0.5, z, v.bx * K, 0, v.bz * K);
        flow.set(x + v.bx * K, 0.5, z + v.bz * K, current * K, 0, 0);
        real.set(x, 0.6, z, v.vx * K, 0, v.vz * K);
        tagPush.position.set(x + (v.bx * K) / 2 - 1.3, 0.6, z + (v.bz * K) / 2);
        tagFlow.position.set(x + v.bx * K + (current * K) / 2, 0.6, z + v.bz * K - 0.5);
        tagReal.position.set(x + (v.vx * K) / 2 + 1.3, 0.6, z + (v.vz * K) / 2 + 0.4);
        tagPush.visible = speed * K > 0.4;
        tagFlow.visible = current * K > 0.3;
        water.forEach((w, i) => w.set(5.2, 0.1, (i - 1) * 0.9, current * K, 0, 0));
        flag.position.x = land;
        tagLand.position.set(land, 0.4, -WIDTH / 2 - 1.3);
        tagOpposite.visible = Math.abs(land - X0) > 1.8;
        S.say(
          Math.abs(land - X0) < 0.12
            ? "You land straight across! The boat points upstream, so the current pushes it back to the line."
            : land > X0
              ? "The current carries the boat downstream, so it lands to the right of where it points. Point more upstream."
              : "Pointing too far upstream: the boat lands to the left of the straight line. These arrows are speeds, not forces.",
        );
        if (time >= total + 1.2 && !S.calm) time = 0;
      };
    S.slider("Point the boat", [-20, 45, 0, 1], "°", (v) => ((angle = v), (time = 0)));
    S.slider("Boat speed", [2, 4, 3, 0.5], " m/s", (v) => ((speed = v), (time = 0)));
    S.slider("Current", [0, 2, 1.5, 0.5], " m/s", (v) => ((current = v), (time = 0)));
    S.buttons([["Go again", () => (time = 0)]]);
    motClock(S, step, draw);
  },
};

/* ---------- Direction and size of forces: walk the arrows ---------- */

// the stops of the walk, as [across, down the page] on the ground: the walk goes through them and back home
const N40_STOPS = [
  { name: "Home", at: [-3.6, 1.6] },
  { name: "Tree", at: [-2.2, -1.9] },
  { name: "Stepwell", at: [0.6, -0.4] },
  { name: "Temple", at: [3.4, -2.0] },
  { name: "Market", at: [3.2, 1.8] },
];
// what each stop looks like: pieces of [shape, colour, [x, y, z], turn]
const n40Places = (T) => [
  [
    [new T.BoxGeometry(1, 0.6, 0.8), 0xf1e3c4, [0, 0.3, 0]],
    [new T.ConeGeometry(0.85, 0.5, 4), 0xa8452d, [0, 0.85, 0], Math.PI / 4],
  ],
  [
    [new T.CylinderGeometry(0.1, 0.12, 0.6, 8), 0x6b4a2a, [0, 0.3, 0]],
    [new T.SphereGeometry(0.5, 12, 10), 0x3f8f4a, [0, 0.9, 0]],
  ],
  [
    [new T.BoxGeometry(1.5, 0.2, 1.5), 0xd8c08a, [0, 0.1, 0]],
    [new T.BoxGeometry(1.1, 0.02, 1.1), 0xa98a52, [0, 0.21, 0]],
    [new T.BoxGeometry(0.7, 0.02, 0.7), 0x2f6fb0, [0, 0.23, 0]],
  ],
  [
    [new T.BoxGeometry(1.1, 0.25, 1.1), 0xe0c9a0, [0, 0.12, 0]],
    [new T.ConeGeometry(0.7, 1, 4), 0xe9893a, [0, 0.75, 0], Math.PI / 4],
  ],
  [
    [new T.BoxGeometry(1.2, 0.5, 0.8), 0x7a5230, [0, 0.25, 0]],
    [new T.BoxGeometry(0.62, 0.08, 1), 0xd9402f, [-0.31, 0.62, 0.1]],
    [new T.BoxGeometry(0.62, 0.08, 1), 0xf4f1e8, [0.31, 0.62, 0.1]],
  ],
];
SIMS["walk-the-arrows"] = {
  title: "Walk the arrows: how far, and how far from the start",
  run(S) {
    const { T, scene } = S,
      METRES = 10, // metres in one drawn unit
      stops = N40_STOPS.map((s) => new T.Vector3(s.at[0], 0, s.at[1])),
      legs = stops.map((p, i) => [p, stops[(i + 1) % stops.length]]),
      lengths = legs.map(([a, b]) => a.distanceTo(b)),
      rods = legs.map(() => {
        const r = new T.Mesh(new T.CylinderGeometry(1, 1, 1, 8), simMat(T, 0xff9a3d, 0.5));
        scene.add(r);
        return r;
      }),
      walker = new T.Group(),
      line = simArrow(S, 0xffffff, 0.09),
      tagWalked = life4Name(S, "", [-2.8, 0.3, -3.7]),
      tagStraight = life4Name(S, "", [2, 0.3, -3.7]);
    let along = 3.4;
    motRoom(S, 0x23324f, 0x6a9a4a);
    n40Places(T).forEach((parts, i) => {
      const g = new T.Group();
      parts.forEach(([geo, color, at, turn = 0]) => g.add(simShape(T, geo, color, at).rotateY(turn)));
      g.position.set(stops[i].x, 0, stops[i].z);
      scene.add(g);
      life4Name(S, N40_STOPS[i].name, [stops[i].x, 0.3, stops[i].z + 1.05]);
    });
    walker.add(
      simShape(T, new T.CapsuleGeometry(0.13, 0.3, 4, 8), 0x2f7fe0, [0, 0.35, 0]),
      simShape(T, new T.SphereGeometry(0.12, 10, 8), 0xf0c8a0, [0, 0.72, 0]),
    );
    scene.add(walker);
    const tagYou = life4Name(S, "You", [0, 1.2, 0]);
    c2Look(S, [0, 11, 5.5], [0, 0, 0.2], 7, 16);
    life4Lift(S);
    const slide = S.slider("Legs walked", [0, 5, 3.4, 0.05], "", (v) => {
      along = v;
      let walked = 0,
        at = stops[0].clone();
      legs.forEach(([a, b], i) => {
        const part = simClamp(along - i),
          end = a.clone().lerp(b, part);
        rods[i].visible = part > 0;
        simLay(T, rods[i], a.clone().setY(0.08), end.setY(0.08));
        rods[i].scale.x = rods[i].scale.z = 0.06;
        walked += lengths[i] * part;
        if (part > 0) at = end;
      });
      walker.position.set(at.x, 0, at.z);
      tagYou.position.set(at.x - 0.9, 1.3, at.z - 0.5);
      const dx = at.x - stops[0].x,
        dz = at.z - stops[0].z,
        straight = Math.hypot(dx, dz);
      line.set(stops[0].x, 0.3, stops[0].z, dx, 0, dz);
      tagWalked.userData.set(`Walked ${Math.round(walked * METRES)} m`);
      tagStraight.userData.set(`Straight ${Math.round(straight * METRES)} m`);
      S.say(
        v < 0.05
          ? "You are at Home. Slide to walk to the tree, the stepwell, the temple, the market and back."
          : straight < 0.2
            ? "Back home! You walked far, but the straight arrow has shrunk to nothing: you ended where you began."
            : "The orange line is how far you walked. The white arrow goes straight from where you started to where you are.",
      );
    });
    S.buttons([["Back home", () => slide.set(5)]]);
  },
};

/* ---------- Stretching and springs: in a row, or side by side ---------- */

SIMS["springs-row-or-side"] = {
  title: "Springs in a row, or side by side",
  run(S) {
    const { T, scene } = S,
      TOP = 5.6,
      LEN = 1, // length of a spring with nothing hanging on it
      PER = 0.16, // how much one coin stretches one spring
      CM = 12.5, // centimetres in one drawn unit
      coil = Array.from({ length: 4 }, () => n40Wire(S, 0xb8c2d6, 0.045)),
      rowCoins = n40Coins(S, [-2.6, 0, 0], 8),
      sideCoins = n40Coins(S, [2.6, 0, 0], 8),
      ring = simShape(T, new T.SphereGeometry(0.14, 12, 8), 0xdddddd, [-2.6, 0, 0]),
      plate = simShape(T, new T.BoxGeometry(1.9, 0.1, 0.5), 0x8a5a2b, [2.6, 0, 0]),
      lines = [-2.6, 2.6].map((x) => simShape(T, new T.BoxGeometry(1.8, 0.02, 0.02), 0xffffff, [x, 0, 0.3])),
      tagStretch = [life4Name(S, "", [-4.9, 0, 0]), life4Name(S, "", [4.9, 0, 0])],
      tagStart = [life4Name(S, "Start line", [-0.6, 0, 0.3]), life4Name(S, "Start line", [0.4, 0, 0.3])];
    scene.add(ring, plate, simShape(T, new T.BoxGeometry(9, 0.3, 0.9), 0x6b4a2a, [0, TOP + 0.15, 0]), ...lines);
    life4Name(S, "In a row", [-2.6, TOP + 0.95, 0]);
    life4Name(S, "Side by side", [2.6, TOP + 0.95, 0]);
    life4Name(S, "Spring", [-3.9, TOP - 0.5, 0]);
    life4Name(S, "Coins", [-1.4, 0.5, 0]);
    motRoom(S, 0x23324f, 0x5a4a3a);
    c2Look(S, [0, 3.7, 12.6], [0, 3.5, 0], 8, 17);
    life4Lift(S);
    const draw = (n) => {
      const row = PER * n,
        side = (PER * n) / 2,
        joint = TOP - LEN - row,
        rowEnd = joint - LEN - row,
        sideEnd = TOP - LEN - side;
      coil[0].userData.shape(n40Helix(-2.6, TOP, joint, 8, 0.3));
      coil[1].userData.shape(n40Helix(-2.6, joint, rowEnd, 8, 0.3));
      coil[2].userData.shape(n40Helix(2.0, TOP, sideEnd, 8, 0.3));
      coil[3].userData.shape(n40Helix(3.2, TOP, sideEnd, 8, 0.3));
      ring.position.y = joint;
      plate.position.y = sideEnd - 0.05;
      rowCoins.position.y = rowEnd - 0.1;
      sideCoins.position.y = sideEnd - 0.1;
      rowCoins.userData.show(n);
      sideCoins.userData.show(n);
      lines[0].position.y = TOP - 2 * LEN;
      lines[1].position.y = TOP - LEN;
      tagStart[0].position.y = TOP - 2 * LEN - 0.3;
      tagStart[1].position.y = TOP - LEN - 0.3;
      tagStretch[0].userData.set(`Stretch ${Math.round(2 * row * CM)} cm`);
      tagStretch[1].userData.set(`Stretch ${Math.round(side * CM)} cm`);
      tagStretch[0].position.y = TOP - LEN - row - 0.6;
      tagStretch[1].position.y = TOP - LEN / 2 - side / 2;
      S.say(
        n
          ? "Each coin stretches one spring 2 cm. In a row, every coin pulls on both springs. Side by side, the springs share the coins."
          : "No coins yet. Add coins and compare how far the two ways stretch.",
      );
    };
    S.slider("Coins", [0, 8, 3, 1], "", draw);
  },
};

/* ---------- Stretching and springs: shake the spring ---------- */

SIMS["shake-the-spring"] = {
  title: "Shake the spring at its own beat",
  run(S) {
    const { T, scene } = S,
      STIFF = 36,
      ZETA = 0.09, // a little rubbing, so the swing does not grow for ever
      HAND = 5.3,
      REST = 3.1, // where the bottom of the spring hangs when it is still
      reach = 0.16, // how far the hand moves each way
      spring = n40Wire(S, 0xb8c2d6, 0.05),
      coins = n40Coins(S, [0, REST, 0], 4),
      hand = simShape(T, new T.BoxGeometry(1.2, 0.3, 0.6), 0xd9a066, [0, HAND, 0]),
      cap = simShape(T, new T.SphereGeometry(0.14, 12, 8), 0xdddddd, [0, REST, 0]),
      tagBeat = life4Name(S, "", [2.1, REST - 0.8, 0]);
    let load = 2,
      rate = 1.5,
      clock = 0,
      x = 0,
      v = 0;
    scene.add(hand, cap);
    life4Name(S, "Hand", [-1.7, HAND, 0]);
    life4Name(S, "Spring", [1.5, (HAND + REST) / 2, 0]);
    life4Name(S, "Coins", [-1.5, REST - 0.7, 0]);
    motRoom(S, 0x23324f, 0x5a4a3a);
    c2Look(S, [0, 3.7, 7.6], [0, 3.9, 0], 5, 12);
    life4Lift(S);
    const own = () => Math.sqrt(STIFF / load) / (2 * Math.PI),
      step = (dt) => {
        clock += dt;
        const w = Math.sqrt(STIFF / load),
          pull = reach * Math.sin(2 * Math.PI * rate * clock);
        v += (-w * w * (x - pull) - 2 * ZETA * w * v) * dt;
        x += v * dt;
      },
      draw = () => {
        const pull = reach * Math.sin(2 * Math.PI * rate * clock),
          end = REST + x;
        hand.position.y = HAND + pull;
        cap.position.y = end;
        coins.position.y = end;
        coins.userData.show(load);
        spring.userData.shape(n40Helix(0, HAND + pull - 0.15, end, 9, 0.38));
        tagBeat.userData.set(`Own beat ${+own().toFixed(1)} a sec`);
        const r = rate / own();
        S.say(
          Math.abs(r - 1) < 0.12
            ? "The hand shakes at the spring's own beat. Each shake adds to the last, so the coins swing wide!"
            : r < 1
              ? "The hand shakes slower than the spring's own beat. The coins just follow it a little."
              : "The hand shakes faster than the spring's own beat. The coins hardly move.",
        );
      };
    for (let i = 0; i < 2400; i++) step(1 / 240);
    S.slider("Shaking", [0.3, 2, 1.5, 0.05], " a sec", (val) => (rate = val));
    S.slider("Coins hung", [1, 4, 2, 1], "", (val) => (load = val));
    motClock(S, step, draw);
  },
};

/* ---------- Stretching and springs: atoms on springs ---------- */

SIMS["atoms-on-springs"] = {
  title: "A solid zoomed in: atoms on springs",
  run(S) {
    const { T, scene } = S,
      COLS = 6,
      ROWS = 4,
      GAP = 0.9,
      atoms = Array.from({ length: COLS * ROWS }, (_, n) => {
        const m = new T.Mesh(new T.SphereGeometry(0.27, 16, 12), simMat(T, 0x7fb8ff, 0.35));
        scene.add(m);
        return { m, i: n % COLS, j: Math.floor(n / COLS) };
      }),
      pairs = [],
      bond = simMat(T, 0xdde6f5, 0.6),
      held = simShape(T, new T.BoxGeometry(0.25, 3.8, 0.9), 0x6b4a2a, [-2.85, 0, 0]),
      grip = simShape(T, new T.BoxGeometry(0.25, 3.8, 0.9), 0xd9a066, [3.5, 0, 0]),
      pullArrow = simArrow(S, 0xff9a3d, 0.09),
      tagPull = life4Name(S, "Pull", [0, 0, 0]);
    let pull = 0.4,
      heat = 0.3;
    atoms.forEach((a, n) => {
      if (a.i < COLS - 1) pairs.push([n, n + 1]);
      if (a.j < ROWS - 1) pairs.push([n, n + COLS]);
    });
    const rods = pairs.map(() => {
      const r = new T.Mesh(new T.CylinderGeometry(1, 1, 1, 6), bond);
      scene.add(r);
      return r;
    });
    scene.add(held, grip);
    const tagAtom = life4Name(S, "Atom", [0, 0, 0]),
      tagBond = life4Name(S, "Bond", [0, 0, 0]);
    life4Name(S, "Held still", [-2.85, 2.5, 0]);
    life4Name(S, "Zoomed far in", [0, -3, 0]);
    c2Look(S, [0, 0.6, 12.5], [0, 0.4, 0], 7, 16);
    life4Lift(S);
    const where = (a, t) => {
        const x0 = (a.i - (COLS - 1) / 2) * GAP,
          y0 = (a.j - (ROWS - 1) / 2) * GAP,
          wob = (0.03 + 0.12 * heat) * (S.calm ? 0.6 : 1),
          ph = a.i * 1.7 + a.j * 2.9;
        return new T.Vector3(
          -2.25 + (x0 + 2.25) * (1 + 0.3 * pull) + wob * Math.sin(t * 7 + ph),
          y0 * (1 - 0.14 * pull) + wob * Math.cos(t * 6 + ph * 1.3),
          wob * Math.sin(t * 5 + ph * 0.7),
        );
      },
      draw = (t) => {
        const at = atoms.map((a) => where(a, t));
        atoms.forEach((a, n) => a.m.position.copy(at[n]));
        pairs.forEach(([p, q], n) => {
          simLay(T, rods[n], at[p], at[q]);
          rods[n].scale.x = rods[n].scale.z = 0.05;
        });
        grip.position.x = -2.25 + 4.5 * (1 + 0.3 * pull) + 0.6;
        pullArrow.set(grip.position.x + 0.3, 0, 0.6, pull * 1.2, 0, 0);
        tagPull.position.set(grip.position.x + 0.3 + pull * 0.8, 0.6, 0.6);
        tagPull.visible = pull > 0.05;
        tagAtom.position.set(at[20].x, at[20].y + 0.6, 0.6);
        tagBond.position.set((at[2].x + at[3].x) / 2, at[2].y - 0.6, 0.4);
      };
    S.slider("Pull", [0, 100, 40, 1], " %", (v) => (pull = v / 100));
    S.slider("Warmth", [0, 100, 30, 1], " %", (v) => (heat = v / 100));
    S.frame((dt, t) => draw(S.calm ? 0 : t));
    S.say(
      "Every bond stretches a little, so the whole solid gets longer. Let go and it springs back. Springs are a picture of bonds.",
    );
  },
};

/* ---------- Stretching and springs: a coil spring is one long wire ---------- */

SIMS["coil-spring-wire"] = {
  title: "A coil spring is one long wire",
  run(S) {
    const { T } = S,
      TURNS = 4,
      WIRE = 10.8, // length of the wire
      stripes = simSkin(T, 256, 4, (g) => {
        for (let i = 0; i < 24; i++) {
          g.fillStyle = i % 2 ? "#f3f3f3" : "#d9402f";
          g.fillRect(i * (256 / 24), 0, 256 / 24 + 1, 4);
        }
      }),
      wire = n40Wire(S, 0xffffff, 0.14, stripes),
      tag = life4Name(S, "Coil spring", [0, 1.4, 0]);
    let pull = 0.5,
      open = 0;
    c2Look(S, [0, 3, 10.6], [0, 0.2, 0], 8, 16);
    life4Lift(S);
    const draw = () => {
      const pitch = 0.3 + 1.3 * pull,
        turn = WIRE / TURNS,
        radius = Math.sqrt(Math.max(turn * turn - pitch * pitch, 0.01)) / (2 * Math.PI),
        coilLen = TURNS * pitch,
        n = TURNS * 24;
      wire.userData.shape(
        Array.from({ length: n + 1 }, (_, i) => {
          const u = i / n,
            a = u * TURNS * Math.PI * 2,
            ends = Math.min(1, u * 14, (1 - u) * 14),
            coil = [-coilLen / 2 + u * coilLen, Math.cos(a) * radius * ends, Math.sin(a) * radius * ends],
            straight = [-WIRE / 2 + u * WIRE, 0, 0];
          return coil.map((c, k) => simMix(c, straight[k], simEase(open, 0, 1)));
        }),
      );
      tag.userData.set(open > 0.9 ? "Straight wire" : "Coil spring");
      S.say(
        open > 0.5
          ? "Unwound, the same wire is much longer than the coil. The stripes stay the same size."
          : "A spring is one long wire wound into a coil. Pulling opens the coils and mostly twists the wire.",
      );
    };
    S.slider("Pull the spring", [0, 100, 50, 1], " %", (v) => ((pull = v / 100), draw()));
    S.slider("Unwind it", [0, 100, 0, 1], " %", (v) => ((open = v / 100), draw()));
  },
};
