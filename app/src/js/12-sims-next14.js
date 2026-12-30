/* 3D scenes, group "next14": swings and pendulums, spinning, and changing motion (lists: app/content/3d_sims/batch04.md and
   batch07.md). Engine and the way a scene is written: 12-sim-engine.js. Reuses the shared pieces (12-sims-00-shared.js), the
   room, rods and numbers of 12-sims-motion.js, and the name tags and view lift of 12-sims-life4.js. */

const N14_G = 49; // gravity in drawing units a second squared (1 unit is 20 cm, so a 5 unit pendulum beats like a 1 m one)
// the clock of a scene: `step` is called once for every MECH_STEP of time, then `draw` once. A child who asked for less
// motion gets a button that moves time on by `jump` seconds instead. `speed()` says how fast time runs
const n14Clock = (S, step, draw, jump = 0.25, speed = () => 1) => {
  let owed = 0;
  const run = (dt) => {
    owed += dt;
    for (; owed >= MECH_STEP; owed -= MECH_STEP) step(MECH_STEP);
    draw();
  };
  if (S.calm) S.buttons([["Step on ▶", () => run(jump)]]);
  S.frame((dt) => run(S.calm ? 0 : dt * speed()));
  draw();
};
// the sky, the floor and a view from `from` onto `at`
const n14Stage = (S, sky, ground, from, at) => {
  motRoom(S, sky, ground);
  c2Look(S, from, at, 5, 26);
};
// a ball
const n14Ball = (T, r, color, rough = 0.4) => new T.Mesh(new T.SphereGeometry(r, 24, 16), simMat(T, color, rough));
// a flat disc (a coin, a wheel) lying with its face up
const n14Disc = (T, r, h, color, rough = 0.5) =>
  new T.Mesh(new T.CylinderGeometry(r, r, h, 36), simMat(T, color, rough));
// a straight bar of height h standing on y = base, shown by its top and a given colour
const n14Bar = (T, parent, w, color, [x, base, z]) => {
  const m = new T.Mesh(new T.BoxGeometry(w, 1, w), simMat(T, color, 0.5));
  parent.add(m);
  return (h) => ((m.scale.y = Math.max(h, 0.001)), m.position.set(x, base + Math.max(h, 0.001) / 2, z));
};
// a number of seconds as "2 h 5 min"
const n14Span = (min) => {
  const m = Math.round(min);
  return m >= 60 ? `${Math.floor(m / 60)} h ${m % 60} min` : `${m} min`;
};

// ---------- swings and pendulums: the peg test ----------
SIMS["peg-test"] = {
  title: "Peg test: the swing climbs back",
  run(S) {
    const { T, scene } = S,
      TOP = 7.4, // the hook
      L = 5, // the string
      PEG_MAX = 1.6,
      string = motRod(S, 0.035, simMat(T, 0xf0e2b0, 0.9)),
      held = motRod(S, 0.035, simMat(T, 0xf0e2b0, 0.9)),
      bob = n14Ball(T, 0.45, 0xd9482b),
      peg = simAt(new T.Mesh(new T.CylinderGeometry(0.13, 0.13, 0.9, 14), simMat(T, 0xffd24a, 0.4)), 0, 0, 0),
      mark = new T.Mesh(new T.BoxGeometry(9, 0.06, 0.06), new T.MeshBasicMaterial({ color: 0xffd24a })),
      heightBar = n14Bar(T, scene, 0.9, 0x3f7fe0, [5.2, 0.3, 0]),
      moveBar = n14Bar(T, scene, 0.9, 0x2ea86b, [7.4, 0.3, 0]),
      tags = {
        bob: life4Name(S, "Bob", [0, 0, 0.6]),
        peg: life4Name(S, "Peg", [0, 0, 0.6]),
        line: life4Name(S, "Start height", [-3.6, 0, 0.3]),
        h: life4Name(S, "Height", [5.2, 5.6, 0]),
        m: life4Name(S, "Moving", [7.4, 6.5, 0]),
      };
    let th = 0,
      w = 0,
      start = 0.87,
      d = 0,
      total = 1;
    n14Stage(S, 0x9fd0ee, 0x7a9a5a, [1.6, 5.4, 15.6], [1.6, 3.9, 0]);
    peg.rotation.x = Math.PI / 2;
    scene.add(
      mark,
      peg,
      bob,
      simShape(T, new T.BoxGeometry(2.4, 0.3, 1.2), 0x8a5a2b, [0, TOP + 0.15, 0]),
      simShape(T, new T.BoxGeometry(0.3, TOP, 0.5), 0x8a5a2b, [-1.3, TOP / 2, 0]),
    );
    const reset = () => {
      th = -start;
      w = 0;
      total = N14_G * L * (1 - Math.cos(start));
      mark.position.set(0.6, TOP - L + L * (1 - Math.cos(start)), 0);
      tags.line.position.set(-3.9, mark.position.y + 0.55, 0.3);
      peg.position.set(0, TOP - d, 0);
      peg.visible = tags.peg.visible = d > 0.05;
      tags.peg.position.set(0.9, TOP - d + 0.1, 0.3);
    };
    const step = (dt) => {
      const old = th;
      w += (-(N14_G / (th > 0 ? L - d : L)) * Math.sin(th) - 0.03 * w) * dt;
      th += w * dt;
      if (old < 0 && th >= 0) w *= L / (L - d);
      else if (old >= 0 && th < 0) w *= (L - d) / L;
    };
    const draw = () => {
      const on = th > 0,
        len = on ? L - d : L,
        px = 0,
        py = on ? TOP - d : TOP,
        bx = px + len * Math.sin(th),
        by = py - len * Math.cos(th),
        ke = 0.5 * (len * w) ** 2,
        pe = N14_G * len * (1 - Math.cos(th));
      bob.position.set(bx, by, 0);
      string.set(px, py, bx, by);
      if (on) held.set(0, TOP, 0, TOP - d);
      else held.set(0, TOP, 0, TOP - 0.001);
      tags.bob.position.set(bx + 1.2, by - 0.1, 0.6);
      heightBar((4.5 * pe) / total);
      moveBar((4.5 * ke) / total);
    };
    const tell = () =>
      S.say(
        d > 0.05
          ? "The peg shortens the string, yet the bob still climbs to the gold line. Air steals a tiny bit."
          : "Height turns into moving and back, so the bob climbs to the gold line. Air steals a tiny bit.",
      );
    S.slider("Start angle", [20, 70, 50, 1], "°", (v) => {
      start = (v * Math.PI) / 180;
      reset();
    });
    S.slider("Peg lower down", [0, 100, 0, 1], "%", (v) => {
      d = (v / 100) * PEG_MAX;
      reset();
      tell();
    });
    S.buttons([["Let go again", reset]]);
    n14Clock(S, step, draw);
    life4Lift(S);
  },
};

// ---------- swings and pendulums: the pendulum wave ----------
SIMS["pendulum-wave"] = {
  title: "Pendulum wave: fifteen swingers",
  run(S) {
    const { T, scene } = S,
      COUNT = 15,
      BASE = 20, // swings the longest pendulum makes in one round of the show
      ROUND = 30, // seconds from line-up to line-up
      TOP = 8.4,
      LONGEST = 6.2,
      thread = simMat(T, 0xf0e2b0, 0.9),
      pend = Array.from({ length: COUNT }, (_, i) => ({
        x: (i - (COUNT - 1) / 2) * 0.78,
        bob: n14Ball(T, 0.34, new T.Color().setHSL((i / COUNT) * 0.85, 0.8, 0.55).getHex(), 0.35),
        rod: new T.Mesh(new T.CylinderGeometry(0.025, 0.025, 1, 6), thread),
      }));
    let t = 5,
      stepOf = 1,
      speed = S.calm ? 0 : 1;
    life4Name(S, "Longest", [-5.6, TOP + 1, 0]);
    life4Name(S, "Shortest", [5.6, TOP + 1, 0]);
    life4Name(S, "Bar", [0, TOP + 1, 0]);
    n14Stage(S, 0x16213a, 0x2b3a55, [-8.5, 8.5, 14.5], [0, 5.2, 0]);
    scene.add(simShape(T, new T.BoxGeometry(12, 0.3, 0.5), 0x8a5a2b, [0, TOP + 0.15, 0]));
    for (const p of pend) scene.add(p.bob, p.rod);
    const draw = () => {
      pend.forEach((p, i) => {
        const w = (2 * Math.PI * (BASE + i * stepOf)) / ROUND,
          len = LONGEST * (BASE / (BASE + i * stepOf)) ** 2,
          a = 0.5 * Math.cos(w * t),
          b = new T.Vector3(p.x, TOP - len * Math.cos(a), len * Math.sin(a));
        p.bob.position.copy(b);
        simLay(T, p.rod, new T.Vector3(p.x, TOP, 0), b);
      });
    };
    const tell = () =>
      S.say(
        stepOf > 1.3
          ? "Bigger length steps make more ripples. Each pendulum beats a little faster than its neighbour."
          : stepOf < 0.8
            ? "Smaller length steps make a long, slow wave. Each pendulum is only a little shorter than the next."
            : "Each pendulum is a little shorter, so it beats a little faster. They drift out of step, then line up again.",
      );
    S.slider("Speed", [0, 2, speed, 0.1], "×", (v) => (speed = v));
    S.slider("Length step", [0.5, 2, 1, 0.1], "×", (v) => {
      stepOf = v;
      tell();
      draw();
    });
    S.buttons([["Line them up", () => ((t = 0), draw())]]);
    n14Clock(
      S,
      (dt) => (t += dt),
      draw,
      1,
      () => speed,
    );
    life4Lift(S);
  },
};

// ---------- swings and pendulums: two clocks on one beam ----------
SIMS["clocks-in-step"] = {
  title: "Two clocks fall into step",
  run(S) {
    const { T, scene } = S,
      LEN = 4.4, // the pendulums as drawn
      HOLD = new T.Vector3(),
      beam = new T.Group(),
      pivots = [-1.6, 1.6],
      rod = [0, 1].map(() => new T.Mesh(new T.CylinderGeometry(0.05, 0.05, 1, 8), simMat(T, 0x444b5a, 0.5))),
      bob = [n14Ball(T, 0.62, 0xd9482b), n14Ball(T, 0.62, 0x3f7fe0)],
      tags = {
        beam: life4Name(S, "Beam", [0, 0, 0.8]),
        c1: life4Name(S, "Clock 1", [0, 0, 0.8]),
        c2: life4Name(S, "Clock 2", [0, 0, 0.8]),
        roll: life4Name(S, "Rollers", [-5.6, 5.6, 0.8]),
      };
    // the sums: two pendulums (length 1 m and 1.02 m) hang from a beam that is held by a spring and can slide
    const ML = [1, 1.02],
      th = [0.3, 0.0],
      w = [0, 0],
      st = { x: 0, v: 0, k: 40, together: 0 };
    let said = "";
    n14Stage(S, 0x16213a, 0x2b3a55, [0, 6.5, 16], [0, 4.6, 0]);
    beam.add(simShape(T, new T.BoxGeometry(8.4, 0.35, 0.9), 0x8a5a2b, [0, 0, 0]));
    for (const [i, x] of pivots.entries()) {
      beam.add(simShape(T, new T.BoxGeometry(0.9, 0.6, 1.1), i ? 0x2c5aa8 : 0xa83a24, [x, 0.45, 0]));
      scene.add(rod[i], bob[i]);
    }
    scene.add(beam);
    for (const x of [-3.8, 3.8]) {
      scene.add(
        simShape(T, new T.BoxGeometry(0.7, 5.4, 1.2), 0x6b7385, [x * 1.12, 2.7, 0]),
        simAt(simShape(T, new T.CylinderGeometry(0.28, 0.28, 1, 16), 0xb9bfcc, [0, 0, 0]), x * 1.12, 5.7, 0),
      );
    }
    for (const r of scene.children.filter((o) => o.geometry?.parameters?.radiusTop === 0.28))
      r.rotation.x = Math.PI / 2;
    const step = (dt) => {
      let sum = 0,
        sumW = 0;
      for (let i = 0; i < 2; i++) {
        sum += ML[i] * (9.81 / ML[i]) * th[i];
        sumW += ML[i] * 0.01 * w[i];
      }
      const a = (-st.k * st.x - 0.5 * st.v + sum + sumW) / 3;
      for (let i = 0; i < 2; i++) {
        const om = Math.sqrt(9.81 / ML[i]);
        // the clock's own push keeps each swing going at about the same size
        w[i] += (-om * om * th[i] - a / ML[i] - 0.01 * w[i] + 0.15 * (1 - (th[i] / 0.2) ** 2) * w[i]) * dt;
      }
      th[0] += w[0] * dt;
      th[1] += w[1] * dt;
      st.v += a * dt;
      st.x += st.v * dt;
      const ph = [0, 1].map((i) => Math.atan2(-w[i] / Math.sqrt(9.81 / ML[i]), th[i]));
      st.together += (Math.cos(ph[0] - ph[1]) - st.together) * Math.min(1, dt / 3);
    };
    const draw = () => {
      const sway = simClamp(st.x * LEN * 0.8, -1.3, 1.3);
      beam.position.set(sway, 7.2, 0);
      for (let i = 0; i < 2; i++) {
        const px = pivots[i] + sway,
          b = HOLD.set(px + LEN * Math.sin(th[i]), 7.2 - LEN * Math.cos(th[i]), 0.3);
        bob[i].position.copy(b);
        simLay(T, rod[i], new T.Vector3(px, 7.0, 0.3), b);
      }
      tags.beam.position.set(sway, 8.5, 0.8);
      tags.c1.position.set(pivots[0] + sway - 1.0, 6.2, 0.8);
      tags.c2.position.set(pivots[1] + sway + 1.0, 6.2, 0.8);
      const text =
        st.k > 700
          ? "The beam is stiff, so the clocks cannot feel each other. Each keeps its own beat."
          : st.together < -0.9
            ? "Mirror twins: one swings left as the other swings right. Nobody told them to!"
            : st.together > 0.9
              ? "They swing together, left and right at the same time."
              : "Out of step. The loose beam rocks and carries each clock's push to the other.";
      if (text !== said) S.say((said = text));
    };
    S.slider("Loose beam", [0, 100, 60, 1], "%", (v) => {
      st.k = 2000 * 0.005 ** (v / 100);
      st.together = 0;
    });
    S.buttons([
      [
        "Start out of step",
        () => {
          th[0] = 0.3;
          th[1] = 0;
          w[0] = w[1] = st.x = st.v = st.together = 0;
        },
      ],
    ]);
    n14Clock(S, step, draw, 10, () => 2);
    life4Lift(S);
  },
};

// ---------- swings and pendulums: inside a pendulum clock ----------
const N14_TEETH = 15;
SIMS["pendulum-clock"] = {
  title: "Inside a pendulum clock",
  run(S) {
    const { T, scene } = S,
      PIVOT = new T.Vector3(0, 8.4, 0.25),
      brass = simMat(T, 0xd9b45a, 0.35, { metalness: 0.5 }),
      steel = simMat(T, 0x9aa3b5, 0.35, { metalness: 0.5 }),
      wheel = new T.Group(),
      anchor = new T.Group(),
      dialHand = new T.Group(),
      rod = new T.Mesh(new T.CylinderGeometry(0.06, 0.06, 1, 8), steel),
      lens = n14Disc(T, 0.7, 0.25, 0xd9b45a, 0.35),
      chain = motRod(S, 0.03, steel),
      weight = simShape(T, new T.BoxGeometry(0.8, 1.2, 0.5), 0x6b7385, [3.1, 3.5, 0.1]),
      tags = {
        pend: life4Name(S, "Pendulum", [0, 0, 0.8]),
        anchor: life4Name(S, "Anchor", [1.8, 8.9, 0.8]),
        wheel: life4Name(S, "Toothed wheel", [-2.3, 5.3, 0.8]),
        weight: life4Name(S, "Weight", [3.1, 2.4, 0.8]),
        dial: life4Name(S, "Dial", [-3.5, 9.3, 0.8]),
      };
    let rodLen = 0.9936,
      weightOn = true,
      amp = 0.3,
      phase = 0.6,
      ticks = 0,
      said = "";
    n14Stage(S, 0x16213a, 0x2b3a55, [0, 6.5, 18], [0, 5.7, 0]);
    scene.add(simShape(T, new T.BoxGeometry(9.6, 11, 0.3), 0x5a3d22, [0, 5.6, -0.4]), wheel, anchor, rod, lens, weight);
    // the toothed wheel: a disc with saw teeth
    wheel.position.set(0, 6.5, 0);
    wheel.add(simAt(n14Disc(T, 1.05, 0.18, 0xd9b45a, 0.35), 0, 0, 0));
    wheel.children[0].rotation.x = Math.PI / 2;
    for (let i = 0; i < N14_TEETH; i++) {
      const a = (i / N14_TEETH) * Math.PI * 2,
        tooth = new T.Mesh(new T.BoxGeometry(0.34, 0.2, 0.18), brass);
      tooth.position.set(Math.cos(a) * 1.18, Math.sin(a) * 1.18, 0);
      tooth.rotation.z = a + 0.7;
      wheel.add(tooth);
    }
    // the anchor: two arms with a small block (pallet) at each tip, rocking on the same pivot as the pendulum
    anchor.position.copy(PIVOT);
    for (const s of [-1, 1]) {
      const arm = simRod(T, [0, 0, 0], [s * 0.9, -0.95, 0], 0.07, steel),
        pallet = simShape(T, new T.BoxGeometry(0.3, 0.2, 0.2), 0xd9482b, [s * 0.9, -1.0, 0]);
      anchor.add(arm, pallet);
    }
    anchor.add(simShape(T, new T.SphereGeometry(0.16, 12, 8), 0xd9b45a, [0, 0, 0]));
    // the dial and its seconds hand
    const dial = n14Disc(T, 1.4, 0.15, 0xf4efe0, 0.8);
    dial.rotation.x = Math.PI / 2;
    dial.position.set(-3.5, 7.8, 0);
    dialHand.position.set(-3.5, 7.8, 0.12);
    dialHand.add(simShape(T, new T.BoxGeometry(0.07, 1.2, 0.05), 0xd9482b, [0, 0.55, 0]));
    scene.add(dial, dialHand);
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2;
      scene.add(
        simShape(T, new T.BoxGeometry(0.06, 0.2, 0.04), 0x222222, [
          -3.5 + Math.sin(a) * 1.2,
          7.8 + Math.cos(a) * 1.2,
          0.1,
        ]),
      );
    }
    // the pulley the weight hangs from
    const pulley = n14Disc(T, 0.4, 0.2, 0x9aa3b5, 0.4);
    pulley.rotation.x = Math.PI / 2;
    pulley.position.set(2.6, 6.5, 0.1);
    scene.add(pulley);
    const pitch = (Math.PI * 2) / N14_TEETH,
      draw = () => {
        const len = rodLen * 5,
          th = amp * Math.cos(phase),
          bx = PIVOT.x + len * Math.sin(th),
          by = PIVOT.y - len * Math.cos(th),
          q = ticks,
          f = simSpan(q - Math.floor(q), 0.8, 1);
        simLay(T, rod, PIVOT.clone().setZ(0.45), new T.Vector3(bx, by, 0.45));
        lens.position.set(bx, by, 0.45);
        lens.rotation.x = Math.PI / 2;
        anchor.rotation.z = th * 0.5;
        wheel.rotation.z = -(pitch / 2) * (Math.floor(q) + f * f * (3 - 2 * f));
        dialHand.rotation.z = -ticks * ((Math.PI * 2) / 60);
        const drop = (ticks * 0.025) % 3,
          wy = 4.2 - drop;
        weight.position.y = wy;
        chain.set(3.0, 6.5, 3.0, wy + 0.6, 0.1);
        pulley.rotation.y = wheel.rotation.z;
        tags.pend.position.set(bx, by - 1.1, 0.8);
        tags.weight.position.set(3.4, wy + 1.1, 0.8);
        const tick = Math.PI * Math.sqrt(rodLen / 9.81),
          off = Math.abs(1 - 1 / tick) * 1440,
          text = weightOn
            ? `Rod ${rodLen.toFixed(2)} m: each tick takes ${tick.toFixed(2)} s. ${
                Math.abs(tick - 1) < 0.003
                  ? "This clock keeps good time."
                  : `The clock ${tick > 1 ? "loses" : "gains"} about ${n14Span(off)} a day.`
              }`
            : "No weight, no push: the swings die away, the wheel stops and so does the clock.";
        if (text !== said) S.say((said = text));
      },
      step = (dt) => {
        const om = Math.sqrt(N14_G / (rodLen * 5));
        amp += ((weightOn ? 0.3 - amp : -amp * 0.4) * dt) / 1.2;
        phase += om * dt;
        if (amp > 0.05) ticks += (om * dt) / Math.PI;
      };
    S.slider("Rod length", [0.7, 1.3, rodLen, 0.01], " m", (v) => (rodLen = v));
    S.toggle("Weight on", true, (on) => (weightOn = on));
    n14Clock(S, step, draw);
    life4Lift(S);
  },
};

// ---------- swings and pendulums: sand patterns ----------
SIMS["sand-patterns"] = {
  title: "Sand patterns from two swings",
  run(S) {
    const { T, scene } = S,
      LOWER = 1.9, // the single string, as drawn
      REACH = 2.2, // how far the funnel swings
      beamEnds = [new T.Vector3(-2.4, 0, 0), new T.Vector3(2.4, 0, 0)],
      cord = simMat(T, 0xf0e2b0, 0.9),
      arms = [0, 1].map(() => new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 6), cord)),
      line = new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 6), cord),
      beam = simShape(T, new T.BoxGeometry(6.2, 0.3, 0.5), 0x8a5a2b, [0, 0, 0]),
      funnel = new T.Mesh(new T.ConeGeometry(0.4, 0.8, 18), simMat(T, 0xd9482b, 0.5)),
      table = simSheet(T, 8, 8, 512),
      tags = {
        beam: life4Name(S, "Beam", [3.6, 0, 0.5]),
        top: life4Name(S, "Top strings", [-3.4, 0, 0.5]),
        funnel: life4Name(S, "Funnel", [0, 0, 0.5]),
        sand: life4Name(S, "Sand trail", [0, 0.1, 0]),
      };
    let extra = 1.25, // the top strings, as a share of the long one
      push = Math.PI / 2,
      t = 0,
      drawn = 0,
      last = null;
    n14Stage(S, 0x16213a, 0x2b3a55, [0, 10.5, 9.5], [0, 2.9, 0]);
    funnel.rotation.x = Math.PI;
    table.mesh.rotation.x = -Math.PI / 2;
    table.mesh.position.y = 0.02;
    scene.add(table.mesh, beam, funnel, line, ...arms);
    const spot = (u) => {
      const k = Math.exp(-u / 45);
      return [REACH * k * Math.cos(Math.PI * u), REACH * k * Math.cos(Math.PI * u * Math.sqrt(1 / (1 + extra)) - push)];
    };
    const clear = () => {
      const g = table.g;
      g.fillStyle = "#3a2a1c";
      g.fillRect(0, 0, table.W, table.H);
      t = drawn = 0;
      last = null;
      table.done();
    };
    const mark = ([x, z]) => {
      const g = table.g,
        px = (x / 8 + 0.5) * table.W,
        py = (z / 8 + 0.5) * table.H;
      g.strokeStyle = "#f6e6b4";
      g.lineWidth = 3;
      g.lineCap = "round";
      g.beginPath();
      g.moveTo(...(last || [px, py]));
      g.lineTo(px, py);
      g.stroke();
      last = [px, py];
    };
    const upTo = (time) => {
      for (; drawn < time; drawn += 1 / 60) mark(spot(drawn));
      table.done();
    };
    const draw = () => {
      upTo(t);
      const [x, z] = spot(t),
        ds = LOWER * extra * 0.45, // the top strings are drawn shorter than they are, to keep the Y in view
        yb = 0.9 + LOWER + ds,
        ang = Math.asin(simClamp(z / (LOWER + ds), -0.99, 0.99)),
        junction = new T.Vector3(0, yb - ds * Math.cos(ang), ds * Math.sin(ang)),
        tip = new T.Vector3(x, yb - (LOWER + ds) * Math.cos(ang) - 0.1, z);
      funnel.position.copy(tip).setY(tip.y + 0.3);
      beam.position.set(0, yb + 0.15, 0);
      beamEnds[0].set(-2.4, yb, 0);
      beamEnds[1].set(2.4, yb, 0);
      arms.forEach((a, i) => simLay(T, a, beamEnds[i], junction));
      simLay(T, line, junction, tip.clone().setY(tip.y + 0.7));
      tags.beam.position.set(3.6, yb + 0.6, 0.5);
      tags.top.position.set(-3.4, yb - ds / 2, 0.5);
      tags.funnel.position.set(x + 1.3, tip.y + 0.9, z);
      tags.sand.position.set(-2.6, 0.1, -3);
    };
    const tell = () =>
      S.say(
        extra < 0.05
          ? "With no top strings both swings match, so the sand draws a line or a circle. Add top strings."
          : "Across the beam the funnel swings slower. Two swings at once draw loops. Top strings are drawn shorter than real.",
      );
    S.slider("Top strings", [0, 3.2, extra, 0.05], "×", (v) => {
      extra = v;
      clear();
      upTo(24);
      t = 24;
      tell();
    });
    S.slider("Sideways push", [0, 90, 90, 1], "°", (v) => {
      push = (v * Math.PI) / 180;
      clear();
      upTo(24);
      t = 24;
    });
    S.buttons([["Clear sand", () => (clear(), draw())]]);
    n14Clock(
      S,
      (dt) => (t += dt),
      draw,
      4,
      () => 2,
    );
    life4Lift(S);
  },
};

// a big flat floor to stand things on, for scenes seen from above
const n14Floor = (S, color, from, at) => {
  const floor = new S.T.Mesh(new S.T.PlaneGeometry(60, 60), simMat(S.T, color, 1));
  floor.rotation.x = -Math.PI / 2;
  S.scene.add(floor);
  c2Look(S, from, at, 5, 26);
};

// ---------- spinning: the whirler ----------
SIMS["whirler"] = {
  title: "The whirler: why a circle needs a pull",
  run(S) {
    const { T, scene } = S,
      HEIGHT = 1.8, // hand and sock are this high above the floor
      PER_M = 2.6, // drawn units in one metre of string
      hand = new T.Vector3(0, HEIGHT, 0),
      sock = n14Ball(T, 0.48, 0xd9482b, 0.9),
      string = new T.Mesh(new T.CylinderGeometry(0.05, 0.05, 1, 6), simMat(T, 0xf8f2dc, 0.9)),
      ring = new T.Mesh(
        new T.RingGeometry(1, 1.04, 64),
        new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.35, side: T.DoubleSide }),
      ),
      pull = simArrow(S, 0xffb347, 0.07),
      goes = simArrow(S, 0x3fb3e6, 0.07),
      meter = n14Bar(T, scene, 0.7, 0xffb347, [5.8, 0, -1.5]),
      path = new T.Mesh(new T.CylinderGeometry(0.04, 0.04, 1, 6), new T.MeshBasicMaterial({ color: 0x3fb3e6 })),
      from = new T.Vector3(),
      pos = new T.Vector3(),
      vel = new T.Vector3(),
      tags = {
        hand: life4Name(S, "Hand", [1.2, HEIGHT, 0]),
        sock: life4Name(S, "Sock", [0, 0, 0]),
        string: life4Name(S, "String pull", [0, 0, 0]),
        goes: life4Name(S, "Goes this way", [0, 0, 0]),
        ring: life4Name(S, "Circle path", [0, 0.1, 0]),
        meter: life4Name(S, "Pull meter", [5.8, 5.8, -1.5]),
        straight: life4Name(S, "Straight path", [0, 0, 0]),
      };
    let f = 0.9, // turns a second
      len = 1, // metres
      mass = 0.2, // kilograms
      a = 0.4,
      freed = false,
      said = "";
    n14Floor(S, 0x6d8f5a, [0, 14, 8.5], [0, 0.3, 0]);
    scene.add(
      sock,
      string,
      ring,
      path,
      simShape(T, new T.CylinderGeometry(0.1, 0.1, HEIGHT, 10), 0xffc89a, [0, HEIGHT / 2, 0]),
      simShape(T, new T.SphereGeometry(0.26, 14, 10), 0xffc89a, [0, HEIGHT + 0.1, 0]),
    );
    ring.rotation.x = -Math.PI / 2;
    ring.position.y = 0.03;
    const put = () => {
      pos.set(len * PER_M * Math.cos(a), HEIGHT, len * PER_M * Math.sin(a));
      vel.set(-Math.sin(a), 0, Math.cos(a)).multiplyScalar(2 * Math.PI * f * len * PER_M);
      freed = false;
    };
    const step = (dt) => {
      if (freed) {
        if (pos.y > 0.32) {
          vel.y -= N14_G * dt;
          pos.addScaledVector(vel, dt);
          pos.y = Math.max(pos.y, 0.32);
          if (pos.y === 0.32) vel.set(0, 0, 0);
        }
      } else a += 2 * Math.PI * f * dt;
    };
    const draw = () => {
      const r = len * PER_M,
        force = mass * (2 * Math.PI * f) ** 2 * len;
      if (!freed) pos.set(r * Math.cos(a), HEIGHT, r * Math.sin(a));
      sock.position.copy(pos);
      ring.scale.setScalar(r);
      string.visible = !freed;
      if (!freed) simLay(T, string, hand, pos);
      const into = hand.clone().sub(pos).setY(0).normalize(),
        along = freed ? vel.clone().setY(0).normalize() : new T.Vector3(-Math.sin(a), 0, Math.cos(a));
      pull.g.visible = !freed;
      if (!freed) pull.set(pos.x + into.x * 0.4, HEIGHT + 0.3, pos.z + into.z * 0.4, into.x * 1.6, 0, into.z * 1.6);
      goes.set(pos.x + along.x * 0.5, HEIGHT + 0.3, pos.z + along.z * 0.5, along.x * 1.8, 0, along.z * 1.8);
      meter(freed ? 0 : (force / 80) * 5);
      tags.sock.position.set(pos.x - into.x * 1.6, pos.y + 0.5, pos.z - into.z * 1.6);
      tags.string.position
        .copy(pos)
        .lerp(hand, 0.5)
        .add(new T.Vector3(-into.z * 1.6, 1, into.x * 1.6));
      tags.string.visible = !freed;
      tags.goes.position.set(pos.x + along.x * 3.4, HEIGHT + 0.5, pos.z + along.z * 3.4);
      tags.ring.position.set(0, 0.1, r + 0.9);
      tags.straight.visible = path.visible = freed;
      if (freed) {
        simLay(T, path, from.clone().setY(0.1), pos.clone().setY(0.1));
        tags.straight.position
          .copy(from)
          .lerp(pos, 0.5)
          .setY(0.9)
          .add(new T.Vector3(0, 0, 0.8));
      }
      const text = freed
        ? "Let go: no string, no pull. The sock flies off straight, the way it was going. Nothing pushed it outward."
        : `The string pulls with ${Math.round(force)} N, all the time, towards the hand. Twice as fast needs 4 times the pull.`;
      if (text !== said) S.say((said = text));
    };
    S.slider("Turns a second", [0.4, 1.6, f, 0.05], "", (v) => ((f = v), freed || put()));
    S.slider("String length", [0.5, 1.5, len, 0.05], " m", (v) => ((len = v), freed || put()));
    S.slider("Sock weight", [0.1, 0.5, mass, 0.05], " kg", (v) => (mass = v));
    S.buttons([
      ["Let go!", () => (put(), from.copy(pos), (freed = true))],
      ["Back to hand", put],
    ]);
    put();
    n14Clock(S, step, draw);
    life4Lift(S);
  },
};

// ---------- spinning: coins on a turntable ----------
SIMS["turntable-coins"] = {
  title: "Coins on a turntable",
  run(S) {
    const { T, scene } = S,
      EDGE = 3.4, // the turntable's radius as drawn: 1 unit is 10 cm
      TOP = 0.7,
      SURFACES = [
        ["Rubber", 0.8],
        ["Dry wood", 0.45],
        ["Wet wood", 0.15],
      ],
      table = new T.Group(),
      coinMat = [simMat(T, 0xe3c15a, 0.35, { metalness: 0.5 }), simMat(T, 0xc97b4a, 0.35, { metalness: 0.5 })],
      coins = [
        { r: 1.3, a: 0.6, heavy: false, name: "Light" },
        { r: 1.3, a: 3.75, heavy: true, name: "Heavy" },
        { r: 2.6, a: 2.2, heavy: false, name: "Light" },
        { r: 2.6, a: 5.35, heavy: true, name: "Heavy" },
      ].map((c) => {
        const g = new T.Group(),
          n = c.heavy ? 4 : 1,
          grip = new T.Mesh(new T.BoxGeometry(0.34, 1, 0.34), new T.MeshBasicMaterial({ color: 0x3fd07a }));
        for (let i = 0; i < n; i++)
          g.add(
            simAt(new T.Mesh(new T.CylinderGeometry(0.62, 0.62, 0.12, 28), coinMat[+c.heavy]), 0, 0.06 + i * 0.12, 0),
          );
        scene.add(g, grip);
        return {
          ...c,
          g,
          grip,
          tag: life4Name(S, c.name, [0, 0, 0]),
          pos: new T.Vector3(),
          vel: new T.Vector3(),
          off: false,
        };
      }),
      gripTag = life4Name(S, "Grip bar", [0, 0, 0]),
      surfTag = life4Name(S, "Turntable", [0, 0, 0]);
    let rpm = 35,
      mu = SURFACES[1][1],
      spin = 0,
      said = "";
    n14Floor(S, 0x3a4660, [0, 11, 8.6], [0, 0.2, 0.9]);
    table.add(
      simAt(new T.Mesh(new T.CylinderGeometry(EDGE, EDGE, 0.3, 48), simMat(T, 0x8a5a2b, 0.8)), 0, TOP - 0.15, 0),
    );
    for (let i = 0; i < 8; i++)
      table.add(
        simAt(
          new T.Mesh(new T.BoxGeometry(EDGE * 2 - 0.3, 0.02, 0.07), simMat(T, 0xc9a06a, 0.9)),
          0,
          TOP + 0.01,
          0,
        ).rotateY((i * Math.PI) / 8),
      );
    scene.add(table, simShape(T, new T.CylinderGeometry(0.5, 0.8, TOP - 0.3, 14), 0x555d6e, [0, (TOP - 0.3) / 2, 0]));
    const reset = () => {
      for (const c of coins) {
        c.off = false;
        c.g.rotation.set(0, 0, 0);
      }
    };
    const need = (c, om) => (om * om * c.r * 0.1) / (mu * 9.81); // how much of the grip is used (1 means it lets go)
    const step = (dt) => {
      const om = (rpm * Math.PI * 2) / 60;
      spin += om * dt;
      for (const c of coins) {
        if (!c.off && need(c, om) >= 1) {
          c.off = true;
          const x = c.r * Math.cos(c.a + spin),
            z = c.r * Math.sin(c.a + spin);
          c.pos.set(x, TOP, z);
          c.vel.set(-Math.sin(c.a + spin), 0, Math.cos(c.a + spin)).multiplyScalar(om * c.r);
        }
        if (c.off) {
          c.pos.addScaledVector(c.vel, dt);
          if (Math.hypot(c.pos.x, c.pos.z) > EDGE) {
            c.vel.y -= N14_G * dt;
            c.pos.y = Math.max(0.05, c.pos.y + c.vel.y * dt);
            if (c.pos.y <= 0.05) c.vel.multiplyScalar(0.9);
          }
        }
      }
    };
    const draw = () => {
      const om = (rpm * Math.PI * 2) / 60;
      table.rotation.y = -spin;
      for (const c of coins) {
        if (!c.off) c.pos.set(c.r * Math.cos(c.a + spin), TOP, c.r * Math.sin(c.a + spin));
        c.g.position.copy(c.pos);
        const k = c.off ? 1 : need(c, om);
        c.grip.scale.y = Math.max(0.02, Math.min(k, 1.05)) * 1.4;
        c.grip.position.set(c.pos.x + 1.0, c.pos.y + 0.02 + c.grip.scale.y / 2, c.pos.z);
        c.grip.material.color.set(c.off ? 0xe5484d : k > 0.8 ? 0xffb347 : 0x3fd07a);
        c.tag.position.set(c.pos.x - 0.2, c.pos.y + 0.9, c.pos.z + 1);
        c.tag.visible = true;
      }
      gripTag.position.set(coins[2].pos.x + 1.2, coins[2].pos.y + 2.8, coins[2].pos.z);
      surfTag.position.set(0, 0.2, EDGE + 1.1);
      const slid = coins.filter((c) => c.off);
      const text =
        slid.length === 0
          ? rpm < 1
            ? "Everything is still. Turn the speed up and watch each grip bar fill."
            : "Each bar shows how much grip a coin uses. The outer coins use more. Red means it lets go."
          : slid.length === coins.length
            ? "All four have slid off."
            : slid.every((c) => c.r > 2)
              ? "The outer coins go first, the light and the heavy together. Friction grows with weight."
              : "Even the inner coins let go. Slow the table or use a grippier surface.";
      if (text !== said) S.say((said = text));
    };
    S.slider("Speed", [0, 70, rpm, 1], " turns/min", (v) => (rpm = v));
    S.buttons(SURFACES.map(([label, m]) => [label, () => (mu = m)]));
    S.buttons([["Put coins back", reset]]);
    n14Clock(S, step, draw, 1);
    life4Lift(S);
  },
};

// ---------- spinning: the bucket that does not spill ----------
SIMS["bucket-loop"] = {
  title: "Whirl a bucket of water",
  run(S) {
    const { T, scene } = S,
      PER_M = 2.4, // drawn units in one metre
      HAND = new T.Vector3(0, 4.6, 0),
      DROPS = 40,
      rope = new T.Mesh(new T.CylinderGeometry(0.05, 0.05, 1, 8), simMat(T, 0xf0e2b0, 0.9)),
      bucket = new T.Group(),
      water = new T.InstancedMesh(
        new T.SphereGeometry(0.17, 8, 6),
        new T.MeshBasicMaterial({ color: 0x1f8fff }),
        DROPS,
      ),
      drops = Array.from({ length: DROPS }, (_, i) => ({
        depth: ((i * 7) % 10) / 10,
        side: (((i * 3) % 7) - 3) / 3.4,
        free: false,
        p: new T.Vector3(),
        v: new T.Vector3(),
      })),
      m4 = new T.Matrix4(),
      tags = {
        hand: life4Name(S, "Hand", [-1.2, HAND.y + 0.3, 0.3]),
        rope: life4Name(S, "Rope", [0, 0, 0.3]),
        bucket: life4Name(S, "Bucket", [0, 0, 0.3]),
        water: life4Name(S, "Water", [0, 0, 0.3]),
      };
    let f = 0.9, // turns a second
      len = 1, // rope in metres
      a = -Math.PI / 2, // where the bucket is on its circle: 90° is the top
      said = "";
    n14Stage(S, 0xbfe0f5, 0x7a9a5a, [0, 4.8, 12.8], [0, 4.7, 0]);
    // the bucket: a cup with its open side towards the hand
    bucket.add(
      simAt(
        new T.Mesh(
          new T.CylinderGeometry(0.55, 0.42, 0.95, 20, 1, true),
          simMat(T, 0xb0b8c8, 0.4, {
            metalness: 0.5,
            side: T.DoubleSide,
            transparent: true,
            opacity: 0.4,
            depthWrite: false,
          }),
        ),
        0,
        0,
        0,
      ),
      simAt(
        new T.Mesh(new T.CylinderGeometry(0.42, 0.42, 0.06, 20), simMat(T, 0x8a93a6, 0.4, { metalness: 0.5 })),
        0,
        -0.47,
        0,
      ),
    );
    // the cup stands along the rope: its axis (y) points away from the hand, so its bottom is on the outside
    bucket.userData.axis = new T.Vector3(0, 1, 0);
    water.frustumCulled = false;
    scene.add(
      rope,
      bucket,
      water,
      simShape(T, new T.CylinderGeometry(0.1, 0.1, HAND.y, 10), 0xffc89a, [0, HAND.y / 2, 0]),
      simShape(T, new T.SphereGeometry(0.3, 14, 10), 0xffc89a, [0, HAND.y + 0.1, 0]),
    );
    // the speed below which water falls out at the top: the pull the bucket bottom gives must at least match gravity
    const needed = () => Math.sqrt(9.81 / len) / (2 * Math.PI);
    const fill = () => {
      for (const d of drops) d.free = false;
    };
    const centre = (r) => new T.Vector3(r * Math.cos(a), HAND.y + r * Math.sin(a), 0);
    const step = (dt) => {
      const r = len * PER_M,
        om = 2 * Math.PI * f,
        g = 9.81 * PER_M;
      a += om * dt;
      for (const d of drops) {
        if (d.free) {
          d.v.y -= g * dt;
          d.p.addScaledVector(d.v, dt);
          if (d.p.y < 0.1) {
            d.p.y = 0.1;
            d.v.set(0, 0, 0);
          }
        } else if (om * om * len < 9.81 * Math.sin(a)) {
          // the bottom no longer holds it in: it leaves along the way it was going
          d.free = true;
          d.v.set(-Math.sin(a), Math.cos(a), 0).multiplyScalar(om * r);
        }
      }
    };
    const draw = () => {
      const r = len * PER_M,
        c = centre(r),
        out = new T.Vector3(Math.cos(a), Math.sin(a), 0),
        tang = new T.Vector3(-Math.sin(a), Math.cos(a), 0);
      bucket.position.copy(c);
      // the bucket's up (y) points along the rope, away from the hand: its bottom is outermost
      bucket.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), out);
      simLay(T, rope, HAND, c.clone().addScaledVector(out, -0.45));
      drops.forEach((d, i) => {
        if (!d.free)
          d.p
            .copy(c)
            .addScaledVector(out, 0.32 - d.depth * 0.3)
            .addScaledVector(tang, d.side * 0.3);
        m4.makeTranslation(d.p.x, d.p.y, d.p.z);
        water.setMatrixAt(i, m4);
      });
      water.instanceMatrix.needsUpdate = true;
      tags.rope.position.copy(HAND).lerp(c, 0.5).addScaledVector(tang, 0.9).setZ(0.3);
      tags.bucket.position.copy(c).addScaledVector(out, 1.4).addScaledVector(tang, 0.9).setZ(0.3);
      const inside = drops.filter((d) => !d.free).length;
      tags.water.position.copy(c).addScaledVector(out, 0.2).addScaledVector(tang, -1.5).setZ(0.3);
      tags.water.visible = inside > 0;
      const text =
        f < needed()
          ? inside < DROPS
            ? `Too slow: at the top the water leaves the bucket. It must whirl faster than ${needed().toFixed(2)} turns a second.`
            : `Too slow! The bucket is below ${needed().toFixed(2)} turns a second, so water will fall at the top.`
          : `Fast enough: the bucket's bottom keeps pushing the water, even upside down. The least is ${needed().toFixed(2)} turns a second.`;
      if (text !== said) S.say((said = text));
    };
    S.slider("Turns a second", [0.2, 1.2, f, 0.05], "", (v) => (f = v));
    S.slider("Rope length", [0.6, 1.4, len, 0.05], " m", (v) => ((len = v), fill()));
    S.buttons([["Fill up", fill]]);
    n14Clock(S, step, draw);
    life4Lift(S);
  },
};

// ---------- changing motion: a bounce in slow motion ----------
const N14_BALLS = [
  ["Rubber", 0xe0442f, 0.8, 0.4, true],
  ["Wood", 0xc9a06a, 0.5, 0.08, true],
  ["Clay", 0x9a6b4a, 0, 0.4, false],
]; // name, colour, how much of its speed it keeps, how far it squashes, whether it springs back
SIMS["bounce-slow"] = {
  title: "A bounce in slow motion",
  run(S) {
    const { T, scene } = S,
      PER_M = 2.6, // drawn units in one metre
      DROP = 1.6, // the drop in metres
      SQUASH_TIME = 0.16, // seconds the squash lasts as drawn (really a few thousandths of a second)
      RADIUS = 0.5,
      ball = new T.Mesh(new T.SphereGeometry(RADIUS, 32, 20), simMat(T, 0xe0442f, 0.45)),
      lines = [0, 1, 2, 3].map(
        () => new T.Mesh(new T.BoxGeometry(2.6, 0.05, 0.05), new T.MeshBasicMaterial({ color: 0xffd24a })),
      ),
      lineTags = ["Drop", "Bounce 1", "Bounce 2", "Bounce 3"].map((n) => life4Name(S, n, [0, 0, 0.3])),
      heat = n14Bar(T, scene, 0.8, 0xff7a3c, [4.4, 0.1, 0]),
      tags = {
        ball: life4Name(S, "Ball", [0, 0, 0.5]),
        floor: life4Name(S, "Floor", [-3.8, 0.25, 0.5]),
        heat: life4Name(S, "Heat and sound", [4.4, 5.2, 0]),
        squash: life4Name(S, "Squash!", [-1.9, 0.7, 0.5]),
      };
    let kind = N14_BALLS[0],
      phases = [],
      end = 1,
      t = 0,
      speed = 0.3,
      said = "";
    n14Stage(S, 0x16213a, 0x2b3a55, [0.4, 3.2, 9.6], [0.4, 2.3, 0]);
    scene.add(ball, ...lines);
    // the whole run, worked out from the start: a fall, then a squash, a rise and a fall again, and so on
    const build = () => {
      const [, , keep, squashBy, springs] = kind,
        g = 9.81;
      phases = [];
      let at = 0,
        up = 0,
        down = Math.sqrt(2 * g * DROP);
      phases.push({ a: 0, b: Math.sqrt((2 * DROP) / g), type: "fall" });
      at = phases[0].b;
      for (let n = 0; n < 40; n++) {
        const press = squashBy * Math.min(1, down / Math.sqrt(2 * g * DROP)) ** 0.5;
        phases.push({ a: at, b: at + SQUASH_TIME, type: "squash", depth: press, stays: !springs });
        at += SQUASH_TIME;
        up = down * keep;
        if (up < 0.5) break;
        const dur = (2 * up) / g;
        phases.push({ a: at, b: at + dur, type: "rise", up, height: (up * up) / (2 * g) });
        at += dur;
        down = up;
      }
      end = at + 1.2;
    };
    // how the ball is at a moment: height of its bottom in metres, how flat it is (0 to 1), the height of the latest top
    // it has reached, and which part of the run it is in
    const stateAt = (time) => {
      let low = 0,
        y = 0,
        peak = DROP;
      for (const ph of phases) {
        if (time < ph.a) break;
        const u = simClamp((time - ph.a) / (ph.b - ph.a)),
          dt = time - ph.a;
        if (ph.type === "fall") y = DROP - 0.5 * 9.81 * dt * dt;
        else if (ph.type === "squash") {
          y = 0;
          low = ph.stays ? ph.depth * Math.sin((Math.PI / 2) * u) : ph.depth * Math.sin(Math.PI * u);
          if (ph.stays && time >= ph.b) peak = 0;
        } else {
          y = ph.up * dt - 0.5 * 9.81 * dt * dt;
          low = 0;
          if (dt >= ph.up / 9.81) peak = ph.height;
        }
      }
      return { y: Math.max(0, y), low, peak, phase: phases.find((ph) => time >= ph.a && time < ph.b) };
    };
    const draw = () => {
      const s = stateAt(t),
        bottom = s.y * PER_M;
      ball.scale.set(1 + s.low * 0.5, 1 - s.low, 1 + s.low * 0.5);
      ball.position.set(0, bottom + RADIUS * (1 - s.low), 0);
      tags.ball.position.set(1.5, ball.position.y + 0.3, 0.5);
      tags.squash.visible = s.phase?.type === "squash";
      lines.forEach((l, i) => {
        const rise = phases[i * 2],
          h = i === 0 ? DROP : rise?.height;
        l.visible = lineTags[i].visible = i === 0 || (!!rise && rise.type === "rise" && t >= rise.a + rise.up / 9.81);
        l.position.set(0, (h || 0) * PER_M + 0.02, -0.2);
        lineTags[i].position.set(-2.5, (h || 0) * PER_M + 0.45, 0.3);
      });
      heat(4.2 * (1 - s.peak / DROP) || 0.001);
      const text =
        s.phase?.type === "squash"
          ? "Squash, then spring back! Really this takes only a few thousandths of a second."
          : !kind[4]
            ? "Clay stays squashed. It does not spring back, so it does not bounce."
            : "Each bounce is lower: the movement that is missing has gone into sound and heat.";
      if (text !== said) S.say((said = text));
    };
    const choose = (k) => {
      kind = k;
      ball.material.color.set(k[1]);
      build();
      t = 0.4;
      draw();
    };
    S.buttons(N14_BALLS.map((k) => [k[0], () => choose(k)]));
    if (S.calm) {
      choose(kind);
      S.slider("Moment", [0, 2.5, 0.6, 0.01], " s", (v) => ((t = v), draw()));
    } else {
      S.slider("Slow motion", [0.05, 1, speed, 0.05], "×", (v) => (speed = v));
      choose(kind);
      S.frame((dt) => {
        t += dt * speed;
        if (t > end) t = 0;
        draw();
      });
    }
    life4Lift(S);
  },
};

// ---------- changing motion: make mountains ----------
const N14_LAYERS = [0x6b8fb8, 0xd9482b, 0xa8b2c0, 0x8aa65b, 0xc97b4a, 0xe0b25a]; // from the bottom up
SIMS["make-mountains"] = {
  title: "Make mountains from clay",
  run(S) {
    const { T, scene } = S,
      WIDTH = 10,
      THICK = 0.55,
      DEEP = 2.6,
      SEG = 90,
      layers = N14_LAYERS.map((color, i) => {
        const geo = new T.BoxGeometry(WIDTH, THICK, DEEP, SEG, 1, 1),
          mesh = new T.Mesh(geo, simMat(T, color, 0.85));
        scene.add(mesh);
        return { mesh, home: Float32Array.from(geo.attributes.position.array), base: 0.4 + i * THICK + THICK / 2 };
      }),
      left = simShape(T, new T.BoxGeometry(1.6, 4.4, DEEP + 0.4), 0x59627a, [0, 2.4, 0]),
      push = simArrow(S, 0xffb347, 0.1),
      tags = {
        india: life4Name(S, "India plate", [0, 2.9, 1.9]),
        asia: life4Name(S, "Asia plate", [WIDTH / 2 + 0.8, 2.9, 1.9]),
        rock: life4Name(S, "Rock layers", [0, 1.4, DEEP / 2 + 0.2]),
        peak: life4Name(S, "Mountain", [0, 0, 0.5]),
        dip: life4Name(S, "Valley", [0, 0, 0.5]),
        arrow: life4Name(S, "Push", [0, 5.9, 0.5]),
      };
    let years = 30;
    n14Stage(S, 0xbfe0f5, 0x7a9a5a, [0, 4.4, 15], [0.8, 2.6, 0]);
    scene.add(
      left,
      simShape(T, new T.BoxGeometry(1.6, 4.4, DEEP + 0.4), 0x59627a, [WIDTH / 2 + 0.8, 2.4, 0]),
      simShape(T, new T.BoxGeometry(WIDTH + 3.2, 0.4, DEEP + 0.4), 0x3d4358, [0, 0.2, 0]),
    );
    // how much a layer is lifted or sunk at u (0 at the India plate, 1 at the Asia plate) after the clay has been squeezed
    // by `squeeze` of its width: the layers keep their length, so the more squeezed, the bigger the folds
    const fold = (squeeze, u) =>
      ((WIDTH * (1 - squeeze)) / 2 / Math.PI) *
      Math.sqrt(1 / (1 - squeeze) - 1) *
      1.8 *
      Math.sin(Math.PI * u) ** 0.7 *
      Math.sin(4 * Math.PI * u + 0.5);
    const draw = () => {
      const squeeze = (years / 50) * 0.45,
        edge = -WIDTH / 2 + squeeze * WIDTH;
      let hi = [0, -9],
        lo = [0, 9];
      for (const { mesh, home, base } of layers) {
        const pos = mesh.geometry.attributes.position;
        for (let i = 0; i < pos.count; i++) {
          const x0 = home[i * 3],
            u = (x0 + WIDTH / 2) / WIDTH,
            y = 0.4 + (home[i * 3 + 1] + base - 0.4) * (1 + 0.5 * squeeze);
          pos.setXYZ(i, edge + u * (WIDTH / 2 - edge), y + fold(squeeze, u), home[i * 3 + 2]);
        }
        pos.needsUpdate = true;
        mesh.geometry.computeVertexNormals();
      }
      for (let k = 0; k <= 60; k++) {
        const u = k / 60,
          y = 0.4 + 6 * THICK * (1 + 0.5 * squeeze) + fold(squeeze, u);
        if (y > hi[1]) hi = [edge + u * (WIDTH / 2 - edge), y];
        if (y < lo[1]) lo = [edge + u * (WIDTH / 2 - edge), y];
      }
      left.position.x = edge - 0.8;
      push.set(edge - 1.8, 5.2, 0, 2, 0, 0);
      tags.india.position.x = edge - 0.8;
      tags.arrow.position.x = edge - 0.8;
      tags.peak.position.set(hi[0], hi[1] + 0.7, 0.5);
      tags.dip.position.set(lo[0], lo[1] + 0.7, 0.5);
      tags.peak.visible = tags.dip.visible = squeeze > 0.04;
      S.say(
        years < 3
          ? "The clay layers lie flat. Push the India plate towards Asia."
          : "The layers fold, thicken and the top rises. Real mountains need millions of years; the Himalayas still rise a few millimetres a year.",
      );
    };
    S.slider("Pushing for", [0, 50, years, 1], " million yrs", (v) => {
      years = v;
      draw();
    });
    life4Lift(S);
  },
};

// ---------- changing motion: what happens inside a bend ----------
// the shapes of a cut across the bar: [name, the outline as [across, up] pairs, how much it bends under a full press, what is said]
const N14_SHAPES = [
  [
    "Foam bar",
    [
      [-0.9, -0.6],
      [0.9, -0.6],
      [0.9, 0.6],
      [-0.9, 0.6],
    ],
    0.14,
    "Press the middle: the top is squashed, the bottom stretched, the middle least.",
  ],
  [
    "Flat sheet",
    [
      [-1.4, -0.07],
      [1.4, -0.07],
      [1.4, 0.07],
      [-1.4, 0.07],
    ],
    0.26,
    "A thin flat sheet bends easily and flops.",
  ],
  [
    "Folded",
    [
      [-1.4, -0.5],
      [0, 0.5],
      [1.4, -0.5],
      [1.4, -0.36],
      [0, 0.64],
      [-1.4, -0.36],
    ],
    0.06,
    "Folded, more of the sheet sits far from the middle, so it bends much less.",
  ],
  [
    "Rolled tube",
    Array.from({ length: 24 }, (_, i) => [
      Math.cos((i / 24) * Math.PI * 2) * 0.7,
      Math.sin((i / 24) * Math.PI * 2) * 0.7,
    ]),
    0.03,
    "Rolled into a tube, it hardly bends: a very stiff shape.",
  ],
];
// the outline made of `count` dots spread evenly round it
const n14Resample = (poly, count) => {
  const edges = poly.map((p, i) => [p, poly[(i + 1) % poly.length]]),
    lens = edges.map(([a, b]) => Math.hypot(b[0] - a[0], b[1] - a[1])),
    total = lens.reduce((x, y) => x + y, 0);
  return Array.from({ length: count }, (_, k) => {
    let d = (k / count) * total,
      i = 0;
    while (d > lens[i]) d -= lens[i++];
    const [a, b] = edges[i];
    return [simMix(a[0], b[0], d / lens[i]), simMix(a[1], b[1], d / lens[i])];
  });
};
SIMS["inside-a-bend"] = {
  title: "Inside a bend: squash and stretch",
  run(S) {
    const { T, scene } = S,
      LONG = 8,
      UP = 3, // how high the bar's ends are above the floor
      PARTS = 48,
      DOTS = 40,
      geo = new T.BufferGeometry(),
      press = simArrow(S, 0xffb347, 0.12),
      squashed = new T.Color(0x2f6fe0),
      stretched = new T.Color(0xff8a2b),
      plain = new T.Color(0xd5d9e0),
      tint = new T.Color();
    life4Name(S, "Squashed", [-2.8, UP + 1.5, 0.5]);
    life4Name(S, "Stretched", [2.2, UP - 2.4, 0.5]);
    life4Name(S, "Press", [0, UP + 3.4, 0.5]);
    life4Name(S, "Support", [-3.8, UP - 2.1, 0.5]);
    let shape = N14_SHAPES[0],
      outline = n14Resample(shape[1], DOTS),
      load = 0.7;
    const index = [];
    for (let i = 0; i < PARTS; i++)
      for (let j = 0; j < DOTS; j++) {
        const a = i * DOTS + j,
          b = i * DOTS + ((j + 1) % DOTS);
        index.push(a, b, a + DOTS, b, b + DOTS, a + DOTS);
      }
    geo.setIndex(index);
    geo.setAttribute("position", new T.BufferAttribute(new Float32Array((PARTS + 1) * DOTS * 3), 3));
    geo.setAttribute("color", new T.BufferAttribute(new Float32Array((PARTS + 1) * DOTS * 3), 3));
    n14Stage(S, 0x16213a, 0x2b3a55, [0, 4.2, 12.5], [0, 2.3, 0]);
    scene.add(
      new T.Mesh(geo, new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, side: T.DoubleSide })),
      simShape(T, new T.BoxGeometry(1, 1.6, 2.2), 0x6b7385, [-3.8, UP - 0.9, 0]),
      simShape(T, new T.BoxGeometry(1, 1.6, 2.2), 0x6b7385, [3.8, UP - 0.9, 0]),
    );
    const redraw = () => {
      const pos = geo.attributes.position,
        col = geo.attributes.color,
        mid = outline.reduce((s, p) => s + p[1], 0) / DOTS, // the middle line of the shape: no change there
        reach = Math.max(...outline.map((p) => Math.abs(p[1] - mid))),
        bend = shape[2] * load,
        radius = 1 / Math.max(bend, 1e-4),
        end = LONG / 2 / radius,
        drop = radius * (1 - Math.cos(end));
      for (let i = 0; i <= PARTS; i++) {
        const s = (i / PARTS - 0.5) * LONG,
          turn = s / radius;
        for (let j = 0; j < DOTS; j++) {
          const [across, up] = outline[j],
            from = radius - (up - mid);
          pos.setXYZ(i * DOTS + j, from * Math.sin(turn), UP + radius - from * Math.cos(turn) - drop, across * 0.9);
          // blue where it is squashed, orange where it is stretched; strongest at the farthest point from the middle line
          const t = simClamp(((up - mid) * load) / reach, -1, 1);
          tint.copy(plain).lerp(t > 0 ? squashed : stretched, Math.abs(t) ** 0.8);
          col.setXYZ(i * DOTS + j, tint.r, tint.g, tint.b);
        }
      }
      pos.needsUpdate = col.needsUpdate = true;
      geo.computeVertexNormals();
      geo.computeBoundingSphere();
      press.set(0, UP + 2.4, 0, 0, -1.4 * load - 0.2, 0);
      S.say(`${shape[3]} Blue squashed, orange stretched: colours are a model.`);
    };
    S.slider("Press", [0, 100, load * 100, 1], "%", (v) => {
      load = v / 100;
      redraw();
    });
    S.buttons(
      N14_SHAPES.slice(0, 2).map((sh) => [
        sh[0],
        () => {
          shape = sh;
          outline = n14Resample(sh[1], DOTS);
          redraw();
        },
      ]),
    );
    S.buttons(
      N14_SHAPES.slice(2).map((sh) => [
        sh[0],
        () => {
          shape = sh;
          outline = n14Resample(sh[1], DOTS);
          redraw();
        },
      ]),
    );
    life4Lift(S);
  },
};

// ---------- spinning: the marble in the kadai ----------
SIMS["kadai-marble"] = {
  title: "The marble in the kadai",
  run(S) {
    const { T, scene } = S,
      BOWL = 4.6, // radius of the kadai as drawn (25 cm: 1 unit is about 5.4 cm)
      BOWL_M = 0.25,
      CENTRE = new T.Vector3(0, 4.6, 0),
      MARBLE = 0.34,
      marble = n14Ball(T, MARBLE, 0x3fb3e6, 0.15),
      weight = simArrow(S, 0xe5484d, 0.07),
      push = simArrow(S, 0xffb347, 0.07),
      ring = new T.LineLoop(
        new T.BufferGeometry().setFromPoints(
          Array.from(
            { length: 64 },
            (_, i) => new T.Vector3(Math.cos((i / 64) * 6.2832), 0, Math.sin((i / 64) * 6.2832)),
          ),
        ),
        new T.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.5 }),
      ),
      tags = {
        marble: life4Name(S, "Marble", [0, 0, 0]),
        kadai: life4Name(S, "Kadai", [-BOWL - 0.3, CENTRE.y + 0.5, 0.5]),
        weight: life4Name(S, "Weight", [0, 0, 0]),
        push: life4Name(S, "Bowl pushes", [0, 0, 0]),
        ring: life4Name(S, "Marble's path", [0, 0, 0]),
      };
    let f = 1.5,
      a = 0,
      said = "";
    n14Stage(S, 0xbfe0f5, 0x7a9a5a, [0, 9.5, 14.5], [0, 3.5, 0]);
    scene.add(
      marble,
      ring,
      simAt(
        new T.Mesh(
          new T.SphereGeometry(BOWL, 48, 24, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2),
          simMat(T, 0x6a7388, 0.35, {
            metalness: 0.5,
            side: T.DoubleSide,
            transparent: true,
            opacity: 0.6,
            depthWrite: false,
          }),
        ),
        0,
        CENTRE.y,
        0,
      ),
      simAt(
        new T.Mesh(new T.TorusGeometry(BOWL, 0.1, 8, 64), simMat(T, 0xb0b8c8, 0.3, { metalness: 0.6 })),
        0,
        CENTRE.y,
        0,
      ).rotateX(Math.PI / 2),
    );
    const lean = () => {
      const om = 2 * Math.PI * f;
      return Math.acos(simClamp(9.81 / (BOWL_M * om * om), 0, 1)); // the angle up from the bottom of the bowl
    };
    const draw = () => {
      const up = lean(),
        r = BOWL - MARBLE,
        out = new T.Vector3(Math.sin(up) * Math.cos(a), -Math.cos(up), Math.sin(up) * Math.sin(a)),
        at = CENTRE.clone().addScaledVector(out, r);
      marble.position.copy(at);
      ring.position.set(0, at.y, 0);
      ring.scale.setScalar(Math.max(0.01, r * Math.sin(up)));
      ring.visible = up > 0.02;
      push.set(at.x, at.y, at.z, -out.x * 2.2, -out.y * 2.2, -out.z * 2.2);
      weight.set(at.x, at.y, at.z, 0, -1.6, 0);
      tags.marble.position.set(at.x + 1.3, at.y + 0.9, at.z);
      tags.weight.position.set(at.x, at.y - 2.1, at.z + 0.3);
      tags.push.position.set(at.x - out.x * 2.6, at.y - out.y * 2.6 + 0.6, at.z - out.z * 2.6);
      tags.ring.position.set(0, at.y + 0.2, BOWL * 0.4);
      tags.ring.visible = ring.visible;
      const rise = Math.round(BOWL_M * (1 - Math.cos(up)) * 100),
        text =
          up < 0.02
            ? "Too slow to climb: the marble just sits at the bottom, where the bowl pushes straight up."
            : `The bowl's push and the weight add up to a push inwards. The marble rides ${rise} cm up the side.`;
      if (text !== said) S.say((said = text));
    };
    S.slider("Marble's speed", [0.5, 2.2, f, 0.05], " turns/s", (v) => {
      f = v;
      draw();
    });
    n14Clock(S, (dt) => (a += 2 * Math.PI * f * dt), draw);
    life4Lift(S);
  },
};

// ---------- swings and pendulums: height and hit ----------
SIMS["height-and-hit"] = {
  title: "Height and hit: how far does the box slide?",
  run(S) {
    const { T, scene } = S,
      TOP = 6.6,
      LEN = 5, // 1 m, as drawn (1 unit is 20 cm)
      RADIUS = 0.42,
      BOX_MASS = 0.5,
      bob = n14Ball(T, RADIUS, 0xd9482b),
      string = motRod(S, 0.035, simMat(T, 0xf0e2b0, 0.9)),
      box = simShape(T, new T.BoxGeometry(1.2, 0.9, 1.2), 0x8a5a2b, [0, 0.45, 0]),
      mark = new T.Mesh(new T.BoxGeometry(1.6, 0.05, 0.05), new T.MeshBasicMaterial({ color: 0xffd24a })),
      tags = {
        bob: life4Name(S, "Bob", [0, 0, 0.6]),
        box: life4Name(S, "Box", [0, 2.1, 0.6]),
        height: life4Name(S, "Release height", [-4.4, 0, 0.3]),
        slide: life4Name(S, "Slid 0 cm", [0, 0.4, 1.1]),
      };
    let height = 0.4, // metres
      mass = 0.3, // kilograms
      th = 0,
      w = 0,
      hit = false,
      boxX = 0,
      boxV = 0,
      start = 0,
      rest = 0;
    n14Stage(S, 0xbfe0f5, 0x7a9a5a, [0.6, 4.4, 14.6], [0.4, 3.4, 0]);
    scene.add(
      bob,
      box,
      mark,
      simShape(T, new T.BoxGeometry(2.4, 0.3, 1.2), 0x8a5a2b, [0, TOP + 0.15, 0]),
      simShape(T, new T.BoxGeometry(0.3, TOP, 0.5), 0x8a5a2b, [-1.3, TOP / 2, 0]),
    );
    for (let i = 0; i <= 12; i++)
      scene.add(
        simShape(T, new T.BoxGeometry(0.04, i % 5 ? 0.25 : 0.5, 0.04), 0x222222, [RADIUS + 0.6 + i * 0.5, 0.15, 1]),
      );
    const release = () => {
      start = Math.acos(1 - height / 1);
      th = -start;
      w = 0;
      hit = false;
      boxX = 0;
      boxV = 0;
      rest = 0;
      mark.position.set(-1.3, TOP - LEN + LEN * (1 - Math.cos(start)), 0.3);
      tags.height.position.set(-3.7, mark.position.y + 0.5, 0.3);
    };
    const step = (dt) => {
      const old = th;
      w += -(N14_G / LEN) * Math.sin(th) * dt;
      th += w * dt;
      if (!hit && old < 0 && th >= 0) {
        // the bob meets the box at the bottom of its swing: a bump that is not quite bouncy
        hit = true;
        const speed = LEN * w * 0.2, // metres a second
          e = 0.3;
        boxV = (((1 + e) * mass) / (mass + BOX_MASS)) * speed;
        w = (((mass - e * BOX_MASS) / (mass + BOX_MASS)) * speed) / 0.2 / LEN;
      }
      if (boxV > 0) {
        boxV = Math.max(0, boxV - 0.5 * 9.81 * dt);
        boxX += boxV * dt;
      } else if (hit) rest += dt;
    };
    const draw = () => {
      const bx = LEN * Math.sin(th),
        by = TOP - LEN * Math.cos(th);
      bob.position.set(bx, by, 0);
      string.set(0, TOP, bx, by);
      box.position.x = RADIUS + 0.6 + boxX / 0.2;
      tags.bob.position.set(bx + 1.2, by + 0.2, 0.6);
      tags.box.position.x = box.position.x;
      tags.slide.userData.set(`Slid ${Math.round(boxX * 100)} cm`);
      tags.slide.position.x = box.position.x + 0.2;
      if (rest > 2 && !S.calm) release();
    };
    S.slider("Release height", [10, 90, height * 100, 5], " cm", (v) => {
      height = v / 100;
      release();
      S.say(
        `Twice the height, about twice the slide: the bob arrives with more movement to give. A heavier bob slides it further too.`,
      );
    });
    S.slider("Bob weight", [0.1, 0.5, mass, 0.05], " kg", (v) => {
      mass = v;
      release();
    });
    S.buttons([["Swing again", release]]);
    n14Clock(S, step, draw);
    life4Lift(S);
  },
};

// ---------- changing motion: the clay drop test ----------
SIMS["clay-drop"] = {
  title: "The clay drop test",
  run(S) {
    const { T, scene } = S,
      PER_M = 3.4, // drawn units in one metre
      CLAY = 0.62, // the ball's radius
      XS = [-4.2, -1.4, 1.4, 4.2],
      clay = simMat(T, 0xb5704a, 0.9),
      volume = (4 / 3) * Math.PI * CLAY ** 3,
      ball = new T.Mesh(new T.SphereGeometry(CLAY, 24, 16), clay),
      slots = XS.map((x) => ({
        x,
        h: 0,
        patty: new T.Mesh(new T.CylinderGeometry(1, 1, 1, 32), clay),
        tag: life4Name(S, "0 cm", [x, 0.2, 1.8]),
      })),
      tags = {
        ball: life4Name(S, "Clay ball", [0, 0, 0.5]),
        patty: life4Name(S, "Squashed clay", [0, 0, 0.5]),
      };
    let height = 0.8, // metres
      slot = 3,
      y = 0, // the ball's height now, metres
      speed = 0,
      falling = false,
      said = "";
    n14Stage(S, 0xbfe0f5, 0x7a9a5a, [0, 8.5, 12], [0, 2.3, 0]);
    scene.add(ball);
    // a clay ball of the same weight squashed to a patty: the thinner it is, the wider
    const squash = (s, h) => {
      const thin = (CLAY * 2) / (1 + 3.5 * Math.sqrt(h)),
        wide = Math.sqrt(volume / (Math.PI * thin));
      s.patty.scale.set(wide, thin, wide);
      s.patty.position.set(s.x, thin / 2, 0);
      s.h = h;
      s.patty.visible = true;
      s.tag.userData.set(`${Math.round(h * 100)} cm`);
      s.tag.visible = true;
      scene.add(s.patty);
    };
    [0.15, 0.5, 1.1].forEach((h, i) => squash(slots[i], h));
    slots[3].tag.visible = false;
    slots[3].patty.visible = false;
    const draw = () => {
      ball.visible = true;
      ball.position.set(XS[slot], y * PER_M + CLAY, 0);
      tags.ball.position.set(XS[slot] + 1.4, y * PER_M + CLAY + 0.5, 0.5);
      tags.patty.position.set(slots[0].x + 0.4, 1.4, 1.2);
      tags.patty.visible = !slots[0].patty.visible ? false : true;
      const text = falling
        ? "Falling..."
        : "A higher drop means more movement to soak up, so the clay squashes thinner and wider.";
      if (text !== said) S.say((said = text));
    };
    const land = () => {
      falling = false;
      squash(slots[slot], height);
      slot = (slot + 1) % 4;
      y = height;
    };
    const step = (dt) => {
      if (!falling) return;
      speed += 9.81 * dt;
      y -= speed * dt;
      if (y <= 0) land();
    };
    S.slider("Drop height", [10, 120, height * 100, 5], " cm", (v) => {
      height = v / 100;
      if (!falling) y = height;
      draw();
    });
    S.buttons([
      [
        "Drop it!",
        () => {
          if (falling) return;
          if (S.calm) return land(), draw();
          y = height;
          speed = 0;
          falling = true;
        },
      ],
    ]);
    y = height;
    n14Clock(S, step, draw);
    life4Lift(S);
  },
};
