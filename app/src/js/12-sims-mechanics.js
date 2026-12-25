/* 3D scenes about swinging and simple machines (list: app/content/3d_sims/MASTER.md, batches 4 and 7). Engine and the
   way a scene is written: 12-sim-engine.js. The small sums (a pendulum, a see-saw, meshing gears) are plain functions
   at the top, so later scenes can use them again. */
const MECH_STEP = 1 / 240; // one step of the sums, in seconds
const MECH_G = 9.81; // how hard the Earth pulls, in metres per second per second

// the exact time of one swing: 2π√(L÷g), divided by the arithmetic-geometric mean of 1 and cos(widest angle ÷ 2)
const pendulumPeriod = (len, g, deg) => {
  let a = 1,
    b = Math.cos((deg * Math.PI) / 360);
  for (let i = 0; i < 8; i++) [a, b] = [(a + b) / 2, Math.sqrt(a * b)];
  return (2 * Math.PI * Math.sqrt(len / g)) / a;
};
// a pendulum let go at `deg` degrees: angle th, speed w, time t, and the times it came back to where it started
const pendulumNew = (deg) => ({ th: (deg * Math.PI) / 180, w: 0, t: 0, marks: [] });
// swing it on until time `until`, in fixed steps. The weight of the bob is not in these sums at all: only the length,
// the pull of gravity and a little air drag (drag is per second; a heavier bob loses less of its swing)
const pendulumRun = (p, len, g, drag, until) => {
  while (p.t < until) {
    const before = p.w;
    p.w += (-(g / len) * Math.sin(p.th) - drag * p.w) * MECH_STEP;
    p.th += p.w * MECH_STEP;
    p.t += MECH_STEP;
    if (before > 0 && p.w <= 0) p.marks.push(p.t - MECH_STEP * (p.w / (p.w - before)));
  }
};
// a see-saw plank turning about a fulcrum. loads are { m: kg, x: metres along the plank }, an upward push is a negative
// m. Right end down is a positive angle. Weights turn it by m × distance; a near balance settles level.
const beamTurning = (loads, f) => loads.reduce((sum, l) => sum + l.m * (l.x - f), 0);
const beamStep = (b, loads, f, [lowest, highest]) => {
  const sum = beamTurning(loads, f),
    inertia = loads.reduce((s, l) => s + Math.abs(l.m) * (l.x - f) ** 2, 0) + 4,
    spin = Math.abs(sum) < 0.5 ? -8 * b.a - 4 * b.w : (MECH_G * sum * Math.cos(b.a)) / inertia - 2 * b.w;
  b.w += spin * MECH_STEP;
  b.a += b.w * MECH_STEP;
  if (b.a > highest || b.a < lowest) {
    b.a = Math.min(highest, Math.max(lowest, b.a));
    b.w = 0;
  }
};
// which family a lever is in, from where the fulcrum f, the load xl and the effort xe sit along it: 1 fulcrum in the
// middle, 2 load in the middle, 3 effort in the middle
const leverFamily = (f, xl, xe) => ((xl - f) * (xe - f) < 0 ? 1 : Math.abs(xl - f) < Math.abs(xe - f) ? 2 : 3);
// the push (in kg of weight) that just balances a load: load × load arm ÷ effort arm
const leverEffort = (load, loadArm, effortArm) => (load * loadArm) / effortArm;
// a toothed wheel as a flat shape: n teeth of the given size, round a ring, with a hole for the axle
const gearShape = (T, n, size, hole) => {
  const r = (n * size) / 2,
    s = new T.Shape(),
    step = (2 * Math.PI) / n,
    pts = [];
  for (let k = 0; k < n; k++) {
    // each tooth: root, then a narrower top, then root again
    for (const [da, rr] of [
      [-0.28, -size * 0.45],
      [-0.16, size * 0.4],
      [0.16, size * 0.4],
      [0.28, -size * 0.45],
    ])
      pts.push([k * step + da * step, r + rr]);
  }
  pts.forEach(([a, rr], i) =>
    i ? s.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : s.moveTo(Math.cos(a) * rr, Math.sin(a) * rr),
  );
  s.closePath();
  const h = new T.Shape(); // a Shape is a Path; the build has no separate Path
  h.absarc(0, 0, hole, 0, Math.PI * 2, true);
  s.holes.push(h);
  return s;
};
// how far gear B has turned when gear A has turned by `a` radians: the other way round, and by the ratio of the teeth
// (the start puts a tooth of A in a gap of B)
const gearPartner = (a, nA, nB) => Math.PI - Math.PI / nB - (a * nA) / nB;

// a name or a small panel of lines that can change: mechText(S, [x, y, z], units per pixel, rows) gives { sp, set(lines) }
const mechText = (S, at, unit, rows, panel) => {
  const h = rows * 46 + 14,
    { sp, g, done } = simPicture(S, at, [512, h], unit, panel);
  sp.userData.hud = panel;
  S.keepIn(sp);
  let shown = null;
  return {
    sp,
    set(lines) {
      const key = lines.join("|");
      if (key === shown) return;
      shown = key;
      g.clearRect(0, 0, 512, h);
      g.font = panel ? "600 30px sans-serif" : "600 34px sans-serif";
      g.textBaseline = "middle";
      g.lineJoin = "round";
      if (panel && lines.length) {
        g.fillStyle = "rgba(8,14,32,.7)";
        g.beginPath();
        g.roundRect(2, 2, Math.max(...lines.map((t) => g.measureText(t).width)) + 34, lines.length * 46 + 10, 18);
        g.fill();
      }
      const across = Math.max(0, ...lines.map((t) => g.measureText(t).width)) + (panel ? 34 : 16),
        down = lines.length * 46 + (panel ? 10 : 14);
      sp.userData.tw = (Math.min(across, 512) / 512) * sp.scale.x;
      sp.userData.th = (down / h) * sp.scale.y;
      lines.forEach((t, i) => {
        g.textAlign = panel ? "left" : "center";
        const tx = panel ? 18 : 256,
          ty = 30 + i * 46;
        if (!panel) {
          g.lineWidth = 8;
          g.strokeStyle = "rgba(5,8,20,.9)";
          g.strokeText(t, tx, ty);
        }
        g.fillStyle = "#fff";
        g.fillText(t, tx, ty);
      });
      done();
      sp.visible = lines.length > 0;
    },
  };
};

// where a point of a turned group (x, y along its own flat side) is in the scene, for a name that rides on a lever
const mechOn = (group, x, y, z = 0.6) => [
  group.position.x + x * Math.cos(group.rotation.z) - y * Math.sin(group.rotation.z),
  group.position.y + x * Math.sin(group.rotation.z) + y * Math.cos(group.rotation.z),
  z,
];

// the worlds a pendulum can be taken to: how hard each one pulls (m/s²), and how its sky and ground look
const PENDULUM_WORLDS = [
  { name: "Earth", g: 9.81, sky: 0x8cc4ea, ground: 0x6f9a52 },
  { name: "Moon", at: "the Moon", g: 1.62, sky: 0x10131f, ground: 0x8d8d92 },
  { name: "Mars", at: "Mars", g: 3.72, sky: 0xc98d62, ground: 0xa4502f },
  { name: "Equator", at: "the Equator", g: 9.78, sky: 0x8cc4ea, ground: 0xd8c27a },
  { name: "Everest top", at: "the top of Everest", g: 9.77, sky: 0x4a86c8, ground: 0xeef3f8 },
];
const PEN_SCALE = 1.6; // drawn units for each metre of string
const PEN_TOP = 4.2; // height of the beam the pendulum hangs from
SIMS["pendulum-lab"] = {
  title: "Pendulum lab",
  run(S) {
    const { T, scene, camera } = S,
      cfg = { len: 1, coins: 3, deg: 20, world: 0, twin: false, timer: false, numbers: false },
      TWIN = { len: 1, coins: 3, deg: 20, world: 0 },
      per = (c) => pendulumPeriod(c.len, PENDULUM_WORLDS[c.world].g, c.deg),
      drag = (c) => 0.09 / c.coins;
    let prev = { ...cfg },
      p,
      q,
      goal = 0,
      paused = false,
      slow = false,
      scrub = null;
    // the picture: a back wall and the ground (their colours follow the world), a frame, a ruler
    const wall = new T.Mesh(new T.PlaneGeometry(40, 20), new T.MeshBasicMaterial({ color: 0x8cc4ea })),
      ground = new T.Mesh(new T.BoxGeometry(40, 1, 12), new T.MeshStandardMaterial({ color: 0x6f9a52, roughness: 1 })),
      wood = new T.MeshStandardMaterial({ color: 0x9a6a3a, roughness: 0.8 }),
      beam = new T.Mesh(new T.BoxGeometry(10, 0.28, 0.5), wood);
    wall.position.set(0, 4, -4);
    ground.position.set(0, -0.5, 0);
    beam.position.set(0, PEN_TOP + 0.14, 0);
    scene.add(wall, ground, beam);
    for (const x of [-4.8, 4.8]) {
      const post = new T.Mesh(new T.BoxGeometry(0.3, PEN_TOP + 0.3, 0.4), wood);
      post.position.set(x, (PEN_TOP + 0.3) / 2, 0);
      scene.add(post);
    }
    // stars for the Moon's black sky
    const starPts = [];
    for (let i = 0; i < 90; i++) starPts.push((Math.random() - 0.5) * 30, Math.random() * 10 + 1, -3.9);
    const stars = new T.Points(
      new T.BufferGeometry().setAttribute("position", new T.Float32BufferAttribute(starPts, 3)),
      new T.PointsMaterial({ color: 0xffffff, size: 0.06 }),
    );
    scene.add(stars);
    // a pendulum: a group that turns about the pivot, a string and a brass bob
    const brass = new T.MeshStandardMaterial({ color: 0xc89b3c, metalness: 0.5, roughness: 0.35 }),
      ghost = new T.MeshStandardMaterial({ color: 0x3aa7a0, metalness: 0.2, roughness: 0.4 }),
      makePen = (mat) => {
        const group = new T.Group(),
          string = new T.Mesh(new T.CylinderGeometry(0.018, 0.018, 1, 6), new T.MeshBasicMaterial({ color: 0x2a2a2a })),
          bob = new T.Mesh(new T.SphereGeometry(1, 32, 16), mat);
        group.add(string, bob);
        scene.add(group);
        return { group, string, bob };
      },
      main = makePen(brass),
      twin = makePen(ghost);
    const hang = (pen, c, x) => {
      const len = c.len * PEN_SCALE,
        r = 0.17 * Math.cbrt(c.coins);
      pen.group.position.set(x, PEN_TOP, 0);
      pen.string.scale.y = len;
      pen.string.position.y = -len / 2;
      pen.bob.scale.setScalar(r);
      pen.bob.position.y = -len - r * 0.2;
    };
    // the path the bob follows (an arc) and a ruler for the length
    let arc = null;
    const drawArc = (c, x) => {
      const pts = [],
        len = c.len * PEN_SCALE + 0.1;
      for (let i = -20; i <= 20; i++) {
        const a = (i / 20) * ((c.deg * Math.PI) / 180);
        pts.push(new T.Vector3(x + Math.sin(a) * len, PEN_TOP - Math.cos(a) * len, 0));
      }
      arc?.geometry.dispose();
      if (!arc) {
        arc = new T.Line(
          new T.BufferGeometry(),
          new T.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.55 }),
        );
        scene.add(arc);
      }
      arc.geometry = new T.BufferGeometry().setFromPoints(pts);
    };
    const yours = mechText(S, [0, 3.65, 0.6], 0.02, 1),
      friend = mechText(S, [2.4, 3.65, 0.6], 0.02, 1),
      hud = mechText(S, [-4.7, 7.5, 0.6], 0.0205, 3, true);
    const worldTag = mechText(S, [3.6, 6.4, 0.6], 0.02, 2);
    S.label("Beam", [-3.4, 4.95, 0.4], 0.8);
    S.label("Ground", [-4.2, 0.45, 1.6], 0.8);
    S.label("white arc: the swing", [3.4, 0.9, 0.4], 1.2);
    const stringName = S.label("String", [0, 0, 0.4], 0.7),
      bobName = S.label("Bob (brass)", [0, 0, 0.7], 0.8);
    camera.position.set(0, 3.1, 14.4);
    S.orbit.target.set(0, 1.9, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = Math.PI * 0.62;
    S.ambient.intensity = 1.3;
    S.sun.position.set(3, 9, 8);

    const place = () => {
      const x = cfg.twin ? -2.4 : 0;
      hang(main, cfg, x);
      hang(twin, TWIN, 2.4);
      twin.group.visible = friend.sp.visible = cfg.twin;
      drawArc(cfg, x);
      const w = PENDULUM_WORLDS[cfg.world];
      wall.material.color.set(w.sky);
      ground.material.color.set(w.ground);
      stars.visible = cfg.world === 1;
      yours.sp.position.x = x;
      yours.set([`${cfg.len} m · ${cfg.coins} ${cfg.coins === 1 ? "coin" : "coins"}`]);
      friend.set(cfg.twin ? ["Teal twin: 1 m"] : []);
      worldTag.set([w.name, `gravity ${w.g}`]);
    };
    const turn = () => {
      main.group.rotation.z = p.th;
      twin.group.rotation.z = q.th;
      const len = cfg.len * PEN_SCALE,
        [sx, sy] = mechOn(main.group, 0, -len * 0.8),
        [bx, by] = mechOn(main.group, 0, -len - 0.17 * Math.cbrt(cfg.coins) - 0.55);
      stringName.position.set(sx + 0.9, sy, 0.4);
      bobName.position.set(bx, by, 0.7);
    };
    const readout = () => {
      const lines = [];
      if (cfg.timer) {
        const n = p.marks.length;
        lines.push(
          n >= 10
            ? `10 swings: ${p.marks[9].toFixed(1)} s → ${(p.marks[9] / 10).toFixed(2)} s each`
            : `Swings: ${n} of 10 · ${p.t.toFixed(2)} s`,
        );
      }
      if (cfg.numbers) {
        const n = p.marks.length,
          last = n ? p.marks[n - 1] - (p.marks[n - 2] || 0) : 0;
        lines.push(
          `Last swing: ${last ? last.toFixed(2) + " s" : "…"}`,
          `Small-swing rule: ${pendulumPeriod(cfg.len, PENDULUM_WORLDS[cfg.world].g, 0).toFixed(2)} s`,
        );
      }
      hud.set(lines);
    };
    // let go again from the start: the same release every time, so a test is fair
    const release = () => {
      p = pendulumNew(cfg.deg);
      q = pendulumNew(TWIN.deg);
      goal = 0;
      scrub?.set(0);
      place();
      turn();
      readout();
    };
    const s2 = (x) => x.toFixed(1);
    // say what changed and what it did to the time of one swing
    const explain = (what) => {
      const a = per(prev),
        b = per(cfg),
        w = PENDULUM_WORLDS[cfg.world];
      let t = "";
      if (what === "len")
        t = `${cfg.len > prev.len ? "A longer" : "A shorter"} string (${cfg.len} m): one swing now takes ${s2(b)} seconds, before ${s2(a)}. Longer string, slower swing.`;
      else if (what === "coins")
        t = `${cfg.coins} ${cfg.coins === 1 ? "coin" : "coins"} instead of ${prev.coins}: one swing still takes ${s2(b)} seconds. Weight does not change the time. (A heavy bob swings on longer: air slows it less.)`;
      else if (what === "deg")
        t =
          cfg.deg <= 25 && prev.deg <= 25
            ? `Pulled back ${cfg.deg}° instead of ${prev.deg}°: one swing takes ${s2(b)} seconds, hardly different from ${s2(a)}. Small swings all take the same time.`
            : `Pulled back ${cfg.deg}°: one swing takes ${b.toFixed(2)} seconds, before ${a.toFixed(2)}. Wide swings take a little longer, as Huygens found; Galileo thought all swings were equal.`;
      else if (what === "world")
        t =
          w.g < 9
            ? `On ${w.at} gravity pulls less, so one swing takes ${s2(b)} seconds (on Earth ${s2(per({ ...cfg, world: 0 }))}).`
            : w.name === "Earth"
              ? `Back on Earth: one swing takes ${s2(b)} seconds.`
              : `At ${w.at} gravity is a hair different from Earth's: one swing takes ${b.toFixed(3)} seconds, not ${per({ ...cfg, world: 0 }).toFixed(3)}. Only careful clocks see that.`;
      else
        t = `A ${cfg.len} m string: one swing takes about ${s2(b)} seconds. Change one thing at a time and watch the time.`;
      S.say(t);
      prev = { ...cfg };
    };
    let started = false;
    const first = (what, key) => (v) => {
      cfg[key] = v;
      if (started) {
        release();
        explain(what);
      }
    };
    S.slider("Length of the string", [0.25, 2.2, 1, 0.05], " m", first("len", "len"));
    S.slider("Weight of the bob", [1, 10, 3, 1], " coins", first("coins", "coins"));
    S.slider("How far you pull it back", [5, 80, 20, 1], "°", first("deg", "deg"));
    S.buttons([
      ["Let go again", () => release()],
      [
        "⏸ Pause",
        (bt) => {
          paused = !paused;
          bt.textContent = paused ? "▶ Go" : "⏸ Pause";
        },
      ],
    ]);
    S.buttons(
      PENDULUM_WORLDS.map((w, i) => [
        w.name,
        () => {
          cfg.world = i;
          release();
          explain("world");
        },
      ]),
    );
    S.toggle("Show a 1 m twin to compare", false, (on) => {
      cfg.twin = on;
      if (started) {
        release();
        S.say(
          on
            ? "The teal pendulum is a 1 m twin on Earth. Change one thing on yours: if it stays in step, that change did not alter the time."
            : "The twin is gone.",
        );
      }
    });
    S.toggle("Slow motion", false, (on) => (slow = on));
    S.toggle("Timer: count 10 swings", false, (on) => {
      cfg.timer = on;
      if (started) readout();
    });
    S.toggle("Show the numbers", false, (on) => {
      cfg.numbers = on;
      if (started) readout();
    });
    if (S.calm)
      scrub = S.slider("Time since you let go", [0, 20, 0, 0.05], " s", (v) => {
        goal = v;
        if (started) {
          const sameP = pendulumNew(cfg.deg),
            sameQ = pendulumNew(TWIN.deg);
          p = sameP;
          q = sameQ;
          pendulumRun(p, cfg.len, PENDULUM_WORLDS[cfg.world].g, drag(cfg), v);
          pendulumRun(q, TWIN.len, PENDULUM_WORLDS[TWIN.world].g, drag(TWIN), v);
          turn();
          readout();
        }
      });
    started = true;
    release();
    explain("");
    S.frame((dt) => {
      if (S.calm || paused) return;
      goal += dt * (slow ? 0.25 : 1);
      pendulumRun(p, cfg.len, PENDULUM_WORLDS[cfg.world].g, drag(cfg), goal);
      pendulumRun(q, TWIN.len, PENDULUM_WORLDS[TWIN.world].g, drag(TWIN), goal);
      turn();
      readout();
    });
  },
};

const SEESAW_SCALE = 3.2; // drawn units for each metre
const SEESAW_HEIGHT = 0.6; // how high the fulcrum is, in metres
const SEESAW_HALF = 1.5; // half the plank, in metres
// a thin round bar between two points (in metres) of a group, at depth z
const mechLimb = (T, [ax, ay], [bx, by], r, mat, z = 0) => {
  const m = new T.Mesh(new T.CylinderGeometry(r, r, Math.hypot(bx - ax, by - ay), 10), mat);
  m.position.set((ax + bx) / 2, (ay + by) / 2, z);
  m.rotation.z = Math.atan2(by - ay, bx - ax) - Math.PI / 2;
  return m;
};
// a child sitting on a plank, in metres, seat at the origin, facing `face` (1 looks to the right, -1 to the left)
const seesawKid = (T, { skin, shirt, trousers, hair }, face) => {
  const g = new T.Group(),
    [mSkin, mShirt, mTrousers, mHair, mDark, mSteel] = [skin, shirt, trousers, hair, 0x1a1a1a, 0x8a929c].map((c) =>
      simMat(T, c, 0.8),
    ),
    add = (geo, mat, x, y, z = 0) => {
      const m = new T.Mesh(geo, mat);
      m.position.set(x, y, z);
      g.add(m);
      return m;
    };
  add(new T.CapsuleGeometry(0.14, 0.28, 4, 10), mShirt, 0, 0.34);
  add(new T.SphereGeometry(0.125, 20, 14), mSkin, face * 0.02, 0.76);
  add(new T.SphereGeometry(0.135, 20, 14), mHair, -face * 0.03, 0.8).scale.set(1, 0.9, 1);
  for (const z of [-0.055, 0.055]) add(new T.SphereGeometry(0.014, 8, 6), mDark, face * 0.14, 0.775, z);
  for (const z of [-0.07, 0.07]) {
    g.add(mechLimb(T, [0, 0.07], [face * 0.3, 0.28], 0.055, mTrousers, z));
    g.add(mechLimb(T, [face * 0.3, 0.28], [face * 0.5, 0.04], 0.05, mSkin, z));
    add(new T.SphereGeometry(0.06, 10, 8), mDark, face * 0.52, 0.04, z);
    g.add(mechLimb(T, [0, 0.52], [face * 0.42, 0.46], 0.04, mShirt, z * 2));
    add(new T.SphereGeometry(0.045, 10, 8), mSkin, face * 0.42, 0.46, z * 2);
  }
  g.add(mechLimb(T, [face * 0.42, 0], [face * 0.42, 0.44], 0.018, mSteel));
  return g;
};
SIMS["lever-balance"] = {
  title: "Balance the see-saw",
  run(S) {
    const { T, scene, camera } = S,
      SC = SEESAW_SCALE,
      cfg = { f: 0, xR: 1.2, mL: 30, mR: 20, numbers: false, moves: false },
      XL = -1.2, // Asha's seat, metres from the middle of the plank
      limits = () => {
        const reach = (d) => Math.min(0.45, Math.asin(Math.min(1, SEESAW_HEIGHT / Math.max(d, 0.01))));
        return [-reach(cfg.f + SEESAW_HALF), reach(SEESAW_HALF - cfg.f)];
      },
      loads = () => [
        { m: cfg.mL, x: XL },
        { m: cfg.mR, x: cfg.xR },
      ],
      turning = () => beamTurning(loads(), cfg.f),
      beam = { a: 0, w: 0 };
    // the park: sky, grass and two simple trees
    const sky = new T.Mesh(new T.PlaneGeometry(60, 30), new T.MeshBasicMaterial({ color: 0xbfe3f5 })),
      grass = new T.Mesh(new T.BoxGeometry(60, 1, 24), simMat(T, 0x6f9a52, 1));
    sky.position.set(0, 6, -7);
    grass.position.set(0, -0.5, 0);
    scene.add(sky, grass);
    for (const [x, h] of [
      [-8.5, 4.5],
      [8.8, 5.5],
    ]) {
      const trunk = new T.Mesh(new T.CylinderGeometry(0.25, 0.3, h * 0.4, 8), simMat(T, 0x6b4a2b, 0.8)),
        crown = new T.Mesh(new T.SphereGeometry(h * 0.36, 16, 12), simMat(T, 0x3f7d3a, 0.8));
      trunk.position.set(x, h * 0.2, -4);
      crown.position.set(x, h * 0.62, -4);
      scene.add(trunk, crown);
    }
    // the fulcrum: a triangle of steel, and the plank that turns on it (its group sits on the fulcrum)
    const tri = new T.Shape();
    tri.moveTo(-0.35, 0);
    tri.lineTo(0.35, 0);
    tri.lineTo(0, SEESAW_HEIGHT);
    tri.closePath();
    const fulcrum = new T.Mesh(
        new T.ExtrudeGeometry(tri, { depth: 0.5, bevelEnabled: false }),
        simMat(T, 0x6c7480, 0.5),
      ),
      pg = new T.Group(),
      plank = new T.Mesh(new T.BoxGeometry(SEESAW_HALF * 2 * SC, 0.09 * SC, 0.36 * SC), simMat(T, 0xb9803f, 0.8)),
      armMat = [simMat(T, 0xe8821e, 0.8), simMat(T, 0x2f6fd0, 0.8)];
    fulcrum.scale.setScalar(SC);
    fulcrum.position.z = -0.25 * SC;
    pg.add(plank);
    scene.add(fulcrum, pg);
    // tick marks every 25 cm along the plank, so distances can be read off
    for (let i = -6; i <= 6; i++) {
      const tick = new T.Mesh(new T.BoxGeometry(0.03 * SC, 0.02 * SC, 0.37 * SC), simMat(T, 0x5a3a18, 0.8));
      tick.position.set(i * 0.25 * SC, 0.046 * SC, 0);
      plank.add(tick);
    }
    // the two children; they are drawn bigger the heavier they are
    const kids = [
      {
        side: 1,
        skin: 0xb9783f,
        shirt: 0xf2a900,
        trousers: 0xd94f70,
        hair: 0x1c1410,
        name: "Asha",
        role: "Load",
      },
      {
        side: -1,
        skin: 0x8f5a2c,
        shirt: 0x2f6fd0,
        trousers: 0xf0f0f0,
        hair: 0x15100c,
        name: "Ravi",
        role: "Effort",
      },
    ].map((k) => {
      const body = seesawKid(T, k, k.side),
        tag = mechText(S, [0, 0, 0], 0.017, 1);
      pg.add(body, tag.sp);
      return { ...k, body, tag };
    });
    // the two arms of the lever: a bar from the fulcrum to each seat, with its length written under it
    const bars = [0, 1].map((i) => {
      const bar = new T.Mesh(new T.BoxGeometry(1, 0.035 * SC, 0.05 * SC), armMat[i]),
        tag = mechText(S, [0, 0, 0], 0.016, 1);
      pg.add(bar, tag.sp);
      return { bar, tag };
    });
    const hud = mechText(S, [-6.2, 6.6, 4], 0.0185, 4, true),
      fulcrumName = S.label("Fulcrum", [0, -0.8, 1.4], 1),
      plankName = S.label("Plank", [0, 0, 0.6], 0.9);
    camera.position.set(0, 1.8, 15.9);
    S.orbit.target.set(0, 0.55, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 26;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    S.ambient.intensity = 1.2;
    S.sun.position.set(4, 10, 8);

    const dist = (d) => `${(Math.round(d * 100) / 100).toString()} m`,
      layout = () => {
        const { f, xR, mL, mR } = cfg;
        pg.position.set(f * SC, SEESAW_HEIGHT * SC, 0);
        fulcrum.position.x = f * SC;
        fulcrumName.position.x = f * SC;
        plank.position.x = -f * SC;
        const seat = (x) => (x - f) * SC;
        kids.forEach((k, i) => {
          const x = i ? xR : XL,
            m = i ? mR : mL,
            size = Math.cbrt(m / 25) * SC;
          k.body.position.set(seat(x), 0.045 * SC, 0);
          k.body.scale.setScalar(size);
          k.tag.sp.position.set(seat(x), (0.045 + 1.0 * Math.cbrt(m / 25)) * SC + 0.2, 0);
          k.tag.set([`${k.role}: ${k.name} ${m} kg`]);
          const arm = Math.abs(x - f),
            b = bars[i];
          b.bar.scale.x = Math.max(0.001, arm * SC);
          b.bar.position.set(seat((x + f) / 2 + f - f), -0.14 * SC, 0.22 * SC);
          b.bar.position.x = ((x - f) / 2) * SC;
          b.tag.sp.position.set(((x - f) / 2) * SC, -0.42 * SC - 0.05, 0.22 * SC);
          b.tag.set([`${k.role.toLowerCase()} arm (${["orange", "blue"][i]}) ${dist(arm)}`]);
        });
        say();
        readout();
      };
    const pose = () => {
      pg.rotation.z = -beam.a;
      plankName.position.set(...mechOn(pg, -cfg.f * SC + 4.3, -0.7));
    };
    const readout = () => {
      const lines = [],
        { f, xR, mL, mR } = cfg;
      if (cfg.numbers) {
        const a = Math.abs(XL - f),
          b = Math.abs(xR - f);
        if ((XL - f) * (xR - f) > 0) lines.push("Both on one side: no balance");
        else {
          lines.push(
            `Load: ${mL} kg × ${dist(a)} = ${Math.round(mL * a * 10) / 10}`,
            `Effort: ${mR} kg × ${dist(b)} = ${Math.round(mR * b * 10) / 10}`,
          );
        }
      }
      if (cfg.moves) {
        const rise = (x) => Math.round((x - f) * Math.sin(beam.a) * -100) / 100;
        lines.push(
          `Asha's seat: ${rise(XL) >= 0 ? "up" : "down"} ${dist(Math.abs(rise(XL)))}`,
          `Ravi's seat: ${rise(xR) >= 0 ? "up" : "down"} ${dist(Math.abs(rise(xR)))}`,
        );
      }
      hud.set(lines);
    };
    const say = () => {
      const { f, xR, mL } = cfg,
        a = Math.abs(XL - f),
        b = Math.abs(xR - f),
        sum = turning(),
        note = " (Plank drawn weightless.)";
      let t;
      if ((XL - f) * (xR - f) > 0)
        t = `Asha and Ravi sit on the same side of the fulcrum, so that side just goes down. The fulcrum must be between them.`;
      else if (Math.abs(sum) < 0.5)
        t =
          Math.abs(a - b) < 0.05
            ? `Balanced! Both sit ${dist(a)} from the fulcrum and weigh the same.`
            : b > a
              ? `Balanced! Ravi sits further out (${dist(b)} against ${dist(a)}), so his lighter weight is enough: a longer arm needs less push.`
              : `Balanced! Ravi sits closer (${dist(b)} against ${dist(a)}), so he must weigh more than Asha: a shorter arm needs more push.`;
      else if (sum < 0)
        t = `Asha goes down: her weight, ${dist(a)} from the fulcrum, turns the plank more. Slide Ravi further out or the fulcrum nearer Asha. Ravi would need ${Math.round((mL * a) / b)} kg.`;
      else
        t = `Ravi goes down: his weight, ${dist(b)} from the fulcrum, turns the plank more. Slide him closer to the middle or move the fulcrum nearer him.`;
      S.say(t + note);
    };
    const settle = () => {
      const [lo, hi] = limits(),
        s = turning();
      beam.a = Math.abs(s) < 0.5 ? 0 : s > 0 ? hi : lo;
      beam.w = 0;
      pose();
    };
    const change = (key) => (v) => {
      cfg[key] = v;
      if (!layouted) return;
      layout();
      if (S.calm) settle();
    };
    let layouted = false;
    S.slider("Move the fulcrum", [-0.9, 1, 0, 0.01], " m", change("f"));
    S.slider("Where Ravi sits", [0.15, 1.35, 1.2, 0.01], " m", change("xR"));
    S.slider("Ravi's weight", [10, 40, 20, 1], " kg", change("mR"));
    S.buttons(
      [20, 30, 40].map((m) => [
        `Asha ${m} kg`,
        () => {
          cfg.mL = m;
          layout();
          if (S.calm) settle();
        },
      ]),
    );
    S.toggle("Show the numbers", false, (on) => {
      cfg.numbers = on;
      if (layouted) readout();
    });
    S.toggle("Show how far each seat moves", false, (on) => {
      cfg.moves = on;
      if (layouted) readout();
    });
    layouted = true;
    layout();
    S.frame(() => {
      if (S.calm) return;
      for (let i = 0; i < 4; i++) beamStep(beam, loads(), cfg.f, limits());
      pose();
      if (cfg.moves) readout();
    });
    settle();
  },
};

const GEAR_TOOTH = 0.2; // the size of one tooth: both gears must use the same, or they would not fit
const GEAR_TURNS = 6; // how far the handle turns, in whole turns
SIMS["gears-turn"] = {
  title: "Gears: turn one, the other turns back",
  run(S) {
    const { T, scene, camera } = S,
      cfg = { a: 12, b: 24, turns: 0, numbers: false },
      steel = (c) => new T.MeshStandardMaterial({ color: c, metalness: 0.35, roughness: 0.45 }),
      gear = (c) => {
        const mesh = new T.Mesh(new T.BufferGeometry(), steel(c)),
          spoke = new T.Mesh(new T.BoxGeometry(1, 0.14, 0.1), steel(0xf6e7a8)),
          knob = new T.Mesh(new T.SphereGeometry(0.17, 14, 10), steel(0xf6e7a8));
        spoke.position.z = 0.28;
        knob.position.z = 0.3;
        mesh.add(spoke, knob);
        scene.add(mesh);
        return { mesh, spoke, knob };
      },
      A = gear(0xe8821e),
      B = gear(0x2f6fd0),
      nameA = mechText(S, [0, 0, 0.6], 0.018, 1),
      nameB = mechText(S, [0, 0, 0.6], 0.018, 1),
      handleName = S.label("Handle", [0, 0, 0.9], 0.8),
      teethName = S.label("Teeth", [0, 0, 0.6], 0.8),
      radius = (n) => (n * GEAR_TOOTH) / 2;
    const backdrop = new T.Mesh(new T.PlaneGeometry(80, 40), new T.MeshBasicMaterial({ color: 0x1b2540 }));
    backdrop.position.z = -1;
    scene.add(backdrop);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 30;
    S.ambient.intensity = 1.1;
    S.sun.position.set(3, 6, 9);

    const fmt = (x) => `${+x.toFixed(2)}`,
      pose = () => {
        const a = -cfg.turns * 2 * Math.PI;
        A.mesh.rotation.z = a;
        B.mesh.rotation.z = gearPartner(a, cfg.a, cfg.b);
        // the handle is the knob on gear A: its name rides round with it
        const reach = radius(cfg.a) * 0.6;
        handleName.position.set(A.mesh.position.x + Math.cos(a) * reach, Math.sin(a) * reach, 0.9);
        if (cfg.numbers) say();
      },
      say = () => {
        const { a, b } = cfg;
        S.say(
          `Gear A has ${a} teeth, gear B has ${b}. Turn A once and B turns ${fmt(a / b)} times, the other way. ${
            b > a
              ? "The bigger gear turns slower but stronger."
              : b < a
                ? "The smaller gear turns faster but weaker."
                : "Same size, same speed."
          }${cfg.numbers ? ` A turned ${fmt(cfg.turns)} times, B ${fmt((cfg.turns * a) / b)}.` : ""}`,
        );
      },
      // draw both gears for the teeth counts, side by side, their teeth just fitting together
      build = () => {
        const { a, b } = cfg,
          [ra, rb] = [radius(a), radius(b)];
        for (const [g, n] of [
          [A, a],
          [B, b],
        ]) {
          g.mesh.geometry.dispose();
          g.mesh.geometry = new T.ExtrudeGeometry(gearShape(T, n, GEAR_TOOTH, 0.18), {
            depth: 0.5,
            bevelEnabled: false,
          }).translate(0, 0, -0.25);
          g.spoke.scale.x = radius(n) - 0.15;
          g.spoke.position.x = (radius(n) - 0.15) / 2 + 0.05;
          g.knob.position.x = radius(n) - 0.2;
        }
        A.mesh.position.x = -(ra + rb) / 2;
        B.mesh.position.x = (ra + rb) / 2;
        nameA.sp.position.set(A.mesh.position.x, ra + 0.9, 0.6);
        nameB.sp.position.set(B.mesh.position.x, rb + 0.9, 0.6);
        teethName.position.set(B.mesh.position.x + rb * 0.72, -rb * 0.72 - 0.3, 0.6);
        nameA.set([`A: ${a} teeth ↻`]);
        nameB.set([`B: ${b} teeth ↺`]);
        // far enough back to see both whole, with the gears kept in the top of the picture; the child's own turn of the
        // view is kept
        const need = Math.max(11, (Math.max(ra, rb) + 1.6) * 3.2, (ra + rb + Math.max(ra, rb)) * 1.05);
        S.orbit.target.set(0, Math.max(ra, rb) + 1.5 - 0.4 * need, 0);
        if (!built) camera.position.set(1.2, S.orbit.target.y + 1.4, need);
        else if (camera.position.distanceTo(S.orbit.target) < need)
          camera.position.sub(S.orbit.target).setLength(need).add(S.orbit.target);
        pose();
        say();
      };
    let built = false;
    const turnSlider = S.slider("Turn gear A with its handle", [0, GEAR_TURNS, 0.3, 0.01], " turns", (v) => {
      cfg.turns = v;
      if (built) pose();
    });
    S.slider("Teeth on gear A (the one you turn)", [8, 40, 12, 1], "", (v) => {
      cfg.a = v;
      if (built) build();
    });
    S.slider("Teeth on gear B", [8, 38, 24, 1], "", (v) => {
      cfg.b = v;
      if (built) build();
    });
    let spin = false;
    S.buttons([
      [
        "▶ Turn it",
        (bt) => {
          spin = !spin;
          if (spin && cfg.turns >= GEAR_TURNS) turnSlider.set(0);
          bt.textContent = spin ? "⏸ Stop" : "▶ Turn it";
        },
      ],
    ]);
    S.toggle("Show the numbers", false, (on) => {
      cfg.numbers = on;
      if (built) say();
    });
    built = true;
    build();
    S.frame((dt) => {
      if (!spin || S.calm) return;
      turnSlider.set(Math.min(GEAR_TURNS, cfg.turns + dt * 0.4));
    });
  },
};

const LEVER_HEIGHT = 0.9; // how high the fulcrum is, in metres
const LEVER_FAMILIES = [
  "",
  "First family: fulcrum in the middle, like a see-saw or scissors.",
  "Second family: load in the middle, like a wheelbarrow or nutcracker.",
  "Third family: effort in the middle, like tongs (chimta) or a broom.",
];
SIMS["lever-families"] = {
  title: "Three families of levers",
  run(S) {
    const { T, scene, camera } = S,
      SC = SEESAW_SCALE,
      cfg = { f: 0, xl: -1.2, xe: 1.2, load: 30, lift: 0, numbers: false },
      mat = (c, r) => simMat(T, c, r);
    const sky = new T.Mesh(new T.PlaneGeometry(60, 30), new T.MeshBasicMaterial({ color: 0xbfe3f5 })),
      grass = new T.Mesh(new T.BoxGeometry(60, 1, 24), mat(0x6f9a52, 1));
    sky.position.set(0, 6, -7);
    grass.position.set(0, -0.5, 0);
    scene.add(sky, grass);
    const tri = new T.Shape();
    tri.moveTo(-0.22, 0);
    tri.lineTo(0.22, 0);
    tri.lineTo(0, LEVER_HEIGHT);
    tri.closePath();
    const fulcrum = new T.Mesh(new T.ExtrudeGeometry(tri, { depth: 0.5, bevelEnabled: false }), mat(0x6c7480, 0.5)),
      pg = new T.Group(),
      plank = new T.Mesh(new T.BoxGeometry(SEESAW_HALF * 2 * SC, 0.09 * SC, 0.36 * SC), mat(0xb9803f)),
      sack = new T.Mesh(new T.SphereGeometry(0.2 * SC, 20, 14), mat(0xd9b779)),
      knot = new T.Mesh(new T.ConeGeometry(0.06 * SC, 0.12 * SC, 10), mat(0xd9b779)),
      hand = new T.Group(),
      fist = new T.Mesh(new T.SphereGeometry(0.075 * SC, 14, 10), mat(0xb9783f)),
      wrist = new T.Mesh(new T.CylinderGeometry(0.04 * SC, 0.05 * SC, 0.45 * SC, 10), mat(0x2f6fd0)),
      shaft = new T.Mesh(new T.CylinderGeometry(0.03 * SC, 0.03 * SC, 1, 10), mat(0xd9362b)),
      head = new T.Mesh(new T.ConeGeometry(0.075 * SC, 0.14 * SC, 12), mat(0xd9362b)),
      loadTag = mechText(S, [0, 0, 0], 0.016, 1),
      handTag = mechText(S, [0, 0, 0], 0.016, 1),
      armBars = [0, 1].map((i) => {
        const bar = new T.Mesh(new T.BoxGeometry(1, 0.035 * SC, 0.05 * SC), mat(i ? 0x2f6fd0 : 0xe8821e));
        pg.add(bar);
        return bar;
      }),
      armTags = [0, 1].map(() => mechText(S, [0, 0, 0], 0.016, 1)),
      hud = mechText(S, [0, 0, 0], 0.0165, 3, true),
      fulcrumName = S.label("Fulcrum", [0, -0.8, 1.4], 1),
      leverName = S.label("Lever", [0, 0, 0.6], 0.9);
    fulcrum.scale.setScalar(SC);
    fulcrum.position.set(0, 0, -0.25 * SC);
    sack.scale.set(1, 0.8, 0.9);
    knot.position.y = 0.22 * SC;
    sack.add(knot);
    hand.add(fist, wrist, shaft, head);
    pg.add(plank, sack, hand, loadTag.sp, handTag.sp, ...armTags.map((a) => a.sp));
    scene.add(fulcrum, pg);
    camera.position.set(0, 1.9, 15.9);
    S.orbit.target.set(0, 0.55, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 26;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    S.ambient.intensity = 1.2;
    S.sun.position.set(4, 10, 8);

    const dist = (d) => `${+d.toFixed(2)} m`,
      kg = (x) => `${+x.toFixed(1)} kg`,
      layout = () => {
        const { f, xl, xe, load, lift } = cfg,
          dl = Math.abs(xl - f),
          dh = Math.abs(xe - f),
          fam = leverFamily(f, xl, xe),
          need = dh < 0.03 ? Infinity : leverEffort(load, dl, dh),
          down = fam === 1,
          seat = (x) => (x - f) * SC,
          top = 0.045 * SC;
        pg.position.set(f * SC, LEVER_HEIGHT * SC, 0);
        fulcrum.position.x = f * SC;
        fulcrumName.position.x = f * SC;
        plank.position.x = -f * SC;
        // the plank turns so that the load side goes up
        pg.rotation.z = (xl >= f ? 1 : -1) * ((lift * Math.PI) / 180);
        leverName.position.set(...mechOn(pg, ((xl + xe) / 2 - f) * SC, 0.75));
        sack.position.set(seat(xl), top + 0.16 * SC, 0);
        sack.scale.setScalar(Math.cbrt(load / 30));
        sack.scale.y *= 0.8;
        hand.position.set(seat(xe), down ? top + 0.09 * SC : -top - 0.09 * SC, 0);
        const way = down ? -1 : 1; // the way the hand pushes: -1 is down
        wrist.position.y = -way * 0.25 * SC;
        // a red arrow beside the forearm: the longer it is, the harder the push
        const len = Number.isFinite(need) ? Math.min(0.6, 0.12 + need * 0.012) * SC : 0.1 * SC,
          tail = -way * (0.12 * SC + len);
        shaft.scale.y = len;
        shaft.position.set(0.11 * SC, tail + (way * len) / 2, 0.1 * SC);
        head.position.set(0.11 * SC, tail + way * len + way * 0.05 * SC, 0.1 * SC);
        head.rotation.z = down ? Math.PI : 0;
        loadTag.sp.position.set(seat(xl), top + 0.62 * SC, 0);
        handTag.sp.position.set(seat(xe), down ? hand.position.y - way * (0.62 * SC) : top + 1.0 * SC, 0);
        loadTag.set([`Load ${load} kg`]);
        handTag.set([Number.isFinite(need) ? `Push ${kg(need)} (red)` : "No push is enough"]);
        [dl, dh].forEach((d, i) => {
          armBars[i].scale.x = Math.max(0.001, d * SC);
          armBars[i].position.set((((i ? xe : xl) - f) / 2) * SC, -0.12 * SC, 0.22 * SC);
        });
        [dl, dh].forEach((d, i) => {
          armTags[i].sp.position.set((((i ? xe : xl) - f) / 2) * SC, -0.42 * SC - 0.05 - i * 0.7, 0.22 * SC);
          armTags[i].set([`${i ? "effort" : "load"} arm (${i ? "blue" : "orange"}) ${dist(d)}`]);
        });
        const s = Math.sin((lift * Math.PI) / 180);
        hud.set(
          cfg.numbers
            ? [
                `Load ${load} kg × ${dist(dl)} = ${+(load * dl).toFixed(1)}`,
                Number.isFinite(need) ? `Push ${kg(need)} × ${dist(dh)} = ${+(need * dh).toFixed(1)}` : "",
                `Load moves ${dist(dl * s)}, hand ${dist(dh * s)}`,
              ].filter(Boolean)
            : [],
        );
        S.say(
          `${LEVER_FAMILIES[fam]} ${
            !Number.isFinite(need)
              ? "The hand is on the fulcrum, so it cannot turn the lever."
              : need < load - 0.05
                ? `To lift ${load} kg the hand needs only ${kg(need)}, because its arm is longer. The hand moves further than the load.`
                : need > load + 0.05
                  ? `The hand must push harder (${kg(need)}) than the load weighs, because its arm is shorter. But the load moves further and faster.`
                  : `The arms are equal, so the push equals the load: it only changes direction.`
          } Drag "Lift it" to see.`,
        );
      };
    let ready = false;
    const sl = (label, range, unit, key) =>
      S.slider(label, range, unit, (v) => {
        cfg[key] = v;
        if (ready) layout();
      });
    const sFulcrum = sl("Move the fulcrum", [-1.4, 1.3, 0, 0.05], " m", "f"),
      sLoad = sl("Move the load", [-1.4, 1.4, -1.2, 0.05], " m", "xl"),
      sHand = sl("Move the hand", [-1.4, 1.4, 1.2, 0.05], " m", "xe");
    sl("Lift it", [0, 15, 0, 1], "°", "lift");
    S.buttons(
      [
        ["See-saw", [0, -1.2, 1.2]],
        ["Wheelbarrow", [-1.4, 0, 1.3]],
        ["Tongs", [-1.4, 1.3, -0.1]],
      ].map(([name, [f, xl, xe]]) => [
        name,
        () => {
          ready = false;
          sFulcrum.set(f);
          sLoad.set(xl);
          sHand.set(xe);
          ready = true;
          layout();
        },
      ]),
    );
    S.buttons(
      [20, 30, 40].map((m) => [
        `Load ${m} kg`,
        () => {
          cfg.load = m;
          layout();
        },
      ]),
    );
    S.toggle("Show the numbers", false, (on) => {
      cfg.numbers = on;
      if (ready) layout();
    });
    ready = true;
    layout();
  },
};
