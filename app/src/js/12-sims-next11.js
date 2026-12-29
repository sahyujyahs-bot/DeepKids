/* 3D scenes "next11": falling (top speed, other worlds, Galileo's ramp, dents in dough, cube animals), the Sun and the
   Moon looking the same size, and plants (chloroplast, pond, starch, doors, a carbon atom's trip). Lists:
   app/content/3d_sims/batch05.md and batch08.md. Engine: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js; name tags
   and view lift: life4Name, life4Lift (12-sims-life4.js); dots: bodyDots (12-sims-body.js). */

// a slider that also runs by itself (not for a child who asked for less motion): apply(value) draws the picture. At the
// end it waits `pause` seconds and starts again; once the child touches it, it stays where it is until the button
// `again` (if given) is pressed. Gives the slider and a way to draw again at the current time
const n11Clock = (S, label, range, unit, speed, apply, pause = 1, again = "") => {
  const [lo, hi, start] = range;
  let t = start,
    wait = 0,
    auto = false,
    halted = false;
  const slider = S.slider(label, range, unit, (v) => {
    t = v;
    if (!auto) (wait = 0), (halted = true);
    apply(v);
  });
  if (again)
    S.buttons([
      [
        again,
        () => {
          halted = S.calm;
          slider.set(lo);
        },
      ],
    ]);
  S.frame((dt) => {
    if (S.calm || halted) return;
    if (t >= hi) {
      wait += dt;
      if (wait < pause) return;
      t = lo;
      wait = 0;
    } else t = Math.min(hi, t + dt * speed);
    auto = true;
    slider.set(t);
    auto = false;
  });
  return { slider, redraw: () => apply(t) };
};
// a plain colour as a 3D material that does not need light
const n11Flat = (T, color, opacity = 1) =>
  new T.MeshBasicMaterial({ color, transparent: opacity < 1, opacity, depthWrite: opacity >= 1 });
// buttons that are chosen one at a time; marks the chosen one
const n11Choose = (S, names, first, pick) => {
  const chips = S.buttons(
    names.map((name, i) => [
      name,
      () => {
        elfChosen(chips, i);
        pick(i);
      },
    ]),
  );
  elfChosen(chips, first);
  pick(first);
};

/* ---------- Top speed of a falling thing ---------- */
SIMS["top-speed-fall"] = {
  title: "How fast can a falling thing go?",
  run(S) {
    const { T, scene, camera } = S,
      G = 4, // how hard the Earth pulls in this model
      K = 0.2, // how hard the air pushes back on a thing of spread 1
      diver = new T.Group(),
      body = simShape(T, new T.CapsuleGeometry(0.3, 0.7, 6, 12), 0xe8663d, [0, 0, 0]),
      disc = simShape(T, new T.CylinderGeometry(1, 1, 0.08, 28), 0xf2c94c, [0, 0.95, 0], {
        transparent: true,
        opacity: 0.9,
      }),
      strings = [-1, 1].map(() => new T.Mesh(new T.CylinderGeometry(0.015, 0.015, 1, 5), n11Flat(T, 0xffffff))),
      down = simArrow(S, 0xff6b6b, 0.06),
      up = simArrow(S, 0x6bd6ff, 0.06),
      puffs = new T.InstancedMesh(new T.SphereGeometry(0.5, 10, 8), n11Flat(T, 0xcfe0ff, 0.3), 14),
      m4 = new T.Matrix4(),
      gaugeBack = simShape(T, new T.BoxGeometry(0.28, 4.4, 0.1), 0x2a3a66, [3.7, 0, 0]),
      gaugeFill = simShape(T, new T.BoxGeometry(0.2, 1, 0.12), 0xffd166, [3.7, 0, 0.02]),
      top = simShape(T, new T.BoxGeometry(0.6, 0.06, 0.14), 0xffffff, [3.7, 0, 0.05]),
      names = {
        pull: life4Name(S, "Pull down", [0, 0, 0]),
        push: life4Name(S, "Air push", [0, 0, 0]),
        speed: life4Name(S, "Speed", [3.3, -2.6, 0]),
        best: life4Name(S, "Top speed", [3.0, 0, 0]),
        spread: life4Name(S, "Spread-out part", [0, 0, 0]),
      },
      clock = { redraw: () => {} };
    let weight = 2,
      spread = 1;
    diver.add(body, disc, ...strings);
    scene.add(diver, puffs, gaugeBack, gaugeFill, top);
    camera.position.set(0, 0.6, 10.5);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    const draw = (time) => {
      const vt = Math.sqrt((weight * G) / (K * spread)),
        tau = vt / G,
        v = vt * Math.tanh(time / tau),
        far = ((vt * vt) / G) * Math.log(Math.cosh(time / tau)),
        r = 0.45 + 0.4 * spread,
        pull = 0.3 * weight,
        push = pull * (v / vt) ** 2,
        size = 0.8 + 0.12 * weight;
      body.scale.setScalar(size);
      disc.scale.set(r, 1, r);
      disc.position.y = 0.95 * size + 0.1;
      strings.forEach((s, i) => {
        const a = new T.Vector3((i ? 1 : -1) * r * 0.9, disc.position.y, 0),
          b = new T.Vector3((i ? 1 : -1) * 0.12, 0.35 * size, 0);
        simLay(T, s, a, b);
      });
      diver.position.set(-0.6, 0.2, 0);
      down.set(1.9, 0.2, 0, 0, -pull, 0);
      up.set(-3.0, 0.2, 0, 0, push, 0);
      names.pull.position.set(1.9, 0.2 - pull - 0.5, 0);
      names.push.position.set(-3.0, -0.4, 0);
      names.push.visible = push > 0.15;
      names.spread.position.set(-0.6, disc.position.y + 0.65, 0);
      names.spread.visible = spread > 1.4;
      for (let i = 0; i < 14; i++) {
        const y = -9 + ((i * 1.3 + far * 0.7) % 18),
          x = i % 2 ? -4 - (i % 3) * 0.4 : 2.3 + (i % 3) * 0.3;
        m4.makeScale(1.4, 0.45, 0.4).setPosition(x, y, -2);
        puffs.setMatrixAt(i, m4);
      }
      puffs.instanceMatrix.needsUpdate = true;
      const fill = (v / 10) * 4.4;
      gaugeFill.scale.y = Math.max(0.01, fill);
      gaugeFill.position.y = -2.2 + fill / 2;
      top.position.y = -2.2 + (vt / 10) * 4.4;
      names.best.position.y = top.position.y + 0.55;
      names.speed.userData.set(`Speed ${v.toFixed(1)}`);
      names.best.userData.set(`Top ${vt.toFixed(1)}`);
      S.say(
        v < vt * 0.97
          ? "Speeding up: the red pull down is bigger than the blue air push. Wait for the arrows to match."
          : "Top speed! The arrows are equal, so the speed stops growing. Change the sliders and drop again.",
      );
    };
    S.slider("Weight", [1, 4, weight, 0.1], "", (v) => ((weight = v), clock.redraw()));
    S.slider("Spread out", [1, 4, spread, 0.1], "", (v) => ((spread = v), clock.redraw()));
    Object.assign(clock, n11Clock(S, "Time since let go", [0, 8, 3, 0.05], " s", 1, draw, 1.5, "Drop again"));
  },
};

/* ---------- The same drop on four worlds ---------- */
// how hard each world pulls, in metres per second per second, and the colour of its ground
const N11_WORLDS = [
  ["Moon", 1.62, 0x9a9a9a],
  ["Earth", 9.81, 0x5a9a4a],
  ["Mars", 3.72, 0xc2623a],
  ["Jupiter", 24.8, 0xd9b48a],
];
SIMS["fall-worlds"] = {
  title: "The same drop on four worlds",
  run(S) {
    const { T, scene, camera } = S,
      FLOOR = -2.2,
      PER = 0.75, // scene units for each metre of height,
      ball = new T.SphereGeometry(0.3, 18, 12),
      balls = N11_WORLDS.map(() => simShape(T, ball, 0xff8a3d, [0, 0, 0])),
      results = N11_WORLDS.map((w, i) => life4Name(S, "", [-3.9 + i * 2.6, FLOOR + 0.9, 0], 0.6));
    let height = 3;
    N11_WORLDS.forEach(([name, , color], i) => {
      const x = -3.9 + i * 2.6;
      scene.add(
        simShape(T, new T.BoxGeometry(2.0, 0.3, 1.2), color, [x, FLOOR - 0.15, 0]),
        simRod(T, [x - 0.8, FLOOR, 0], [x - 0.8, FLOOR + 0.3 + PER * 4, 0], 0.02, n11Flat(T, 0x7f8fb8)),
        balls[i],
      );
      life4Name(S, name, [x, FLOOR - 0.75, 0], 0.62);
    });
    life4Name(S, "No real ground", [3.9, FLOOR - 1.35, 0], 0.5);
    camera.position.set(0, 0.2, 11);
    S.orbit.target.set(0, -0.6, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    // the clock runs at half speed, so the quick falls can be seen
    const draw = (clock) => {
      const real = clock / 2;
      let landed = 0;
      N11_WORLDS.forEach(([, g], i) => {
        const fall = Math.sqrt((2 * height) / g),
          y = FLOOR + 0.3 + PER * Math.max(0, height - 0.5 * g * Math.min(real, fall) ** 2);
        balls[i].position.set(-3.9 + i * 2.6, y, 0);
        const done = real >= fall;
        landed += done;
        results[i].userData.set(done ? `${fall.toFixed(1)} s` : "");
      });
      S.say(
        landed === 4
          ? "Jupiter pulls hardest, so its ball lands first. The Moon pulls least. Jupiter has no ground, only deep clouds."
          : "Same ball, same height, at half speed. Which world wins?",
      );
    };
    const clock = { redraw: () => {} };
    S.slider("Drop height", [1, 4, height, 0.5], " m", (v) => ((height = v), clock.redraw()));
    Object.assign(clock, n11Clock(S, "Clock (half speed)", [0, 5.2, 2.2, 0.05], " s", 1, draw, 2, "Drop again"));
  },
};

/* ---------- Galileo's ramp ---------- */
SIMS["galileo-ramp"] = {
  title: "Galileo's ramp: a slowed-down fall",
  run(S) {
    const { T, scene, camera } = S,
      LEN = 11,
      TOP = new T.Vector3(-5.2, 2.3, 0),
      K = 2.5, // how fast a ball speeds up on a ramp of slope 1 (a model number)
      group = new T.Group(),
      ramp = simShape(T, new T.BoxGeometry(LEN, 0.2, 1.1), 0xb98a5a, [LEN / 2, -0.1, 0]),
      ball = simShape(T, new T.SphereGeometry(0.32, 20, 14), 0xff8a3d, [0, 0.32, 0]),
      stripe = simShape(T, new T.BoxGeometry(0.1, 0.1, 0.7), 0xffffff, [0, 0.32, 0]),
      flags = [1, 2, 3, 4].map((n) => life4Name(S, String(n), [0, 0, 0], 0.75)),
      posts = [1, 2, 3, 4].map(() => simShape(T, new T.BoxGeometry(0.07, 0.55, 0.07), 0xffffff, [0, 0.3, 0])),
      gaps = [1, 3, 5, 7].map((n) => life4Name(S, String(n), [0, 0, 0], 0.55)),
      gapBars = [0x6bd6ff, 0xffd166, 0x6bd6ff, 0xffd166].map((c) =>
        simShape(T, new T.BoxGeometry(1, 0.12, 0.5), c, [0, -0.28, 0]),
      ),
      beat = life4Name(S, "Beat 0", [0, 0, 0], 0.55);
    life4Name(S, "Flags: beats", [3.4, 2.6, 0], 0.55);
    let slope = 20,
      showGaps = false,
      sine = Math.sin((20 * Math.PI) / 180),
      cos = Math.cos((20 * Math.PI) / 180);
    ball.add(stripe);
    group.add(ramp, ball, ...posts, ...gapBars);
    scene.add(group, simShape(T, new T.BoxGeometry(12, 0.2, 1.4), 0x4a4f66, [0.4, -3.2, 0]));
    camera.position.set(0, 0.4, 12.5);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    const dist = (t) => Math.min(LEN - 0.4, 0.5 * K * sine * t * t);
    const draw = (t) => {
      sine = Math.sin((slope * Math.PI) / 180);
      cos = Math.cos((slope * Math.PI) / 180);
      group.position.copy(TOP);
      group.rotation.z = -(slope * Math.PI) / 180;
      const along = (s, lift) => new T.Vector3(TOP.x + s * cos + lift * sine, TOP.y - s * sine + lift * cos, 0);
      ball.position.x = 0.3 + dist(t);
      ball.position.y = 0.32;
      ball.rotation.z = -dist(t) / 0.32;
      const at = along(ball.position.x, 1.3);
      beat.position.set(at.x, at.y, 0);
      beat.userData.set(`Beat ${Math.min(4, Math.floor(t))}`);
      let prev = 0.3;
      [1, 2, 3, 4].forEach((n, i) => {
        const s = dist(n) + 0.3,
          q = along(s, 0.95);
        posts[i].position.set(s, 0.3, 0);
        flags[i].position.set(q.x, q.y, 0);
        gapBars[i].visible = gaps[i].visible = showGaps;
        gapBars[i].scale.x = Math.max(0.01, s - prev);
        gapBars[i].position.x = (s + prev) / 2;
        const g = along((s + prev) / 2, -0.75);
        gaps[i].position.set(g.x, g.y, 0);
        prev = s;
      });
      S.say(
        showGaps
          ? "The gaps grow like 1, 3, 5, 7: the ball speeds up evenly. A ramp is a slowed-down copy of a fall."
          : "The ball rolls and the flags mark 1, 2, 3 and 4 beats. See how the gaps grow? It keeps speeding up.",
      );
    };
    const clock = { redraw: () => {} };
    S.slider("Slope", [10, 30, slope, 1], "°", (v) => ((slope = v), clock.redraw()));
    S.toggle("Gap sizes", false, (on) => ((showGaps = on), clock.redraw()));
    Object.assign(clock, n11Clock(S, "Time", [0, 5, 2.4, 0.02], " beats", 0.8, draw, 1.5, "Roll again"));
  },
};

/* ---------- Dents in dough ---------- */
SIMS["dough-dents"] = {
  title: "Dents in dough",
  run(S) {
    const { T, scene, camera } = S,
      dough = new T.Mesh(new T.BoxGeometry(6, 1.6, 1.4, 60, 1, 14), simMat(T, 0xecd2a0, 0.95)),
      home = dough.geometry.attributes.position.array.slice(),
      ball = simShape(T, new T.SphereGeometry(1, 24, 16), 0x4a6fd8, [0, 4, 0]),
      speedTag = life4Name(S, "", [0, 0, 0], 0.6),
      dentTags = [life4Name(S, "", [-1.5, -1.3, 0], 0.6), life4Name(S, "", [1.5, -1.3, 0], 0.6)],
      dents = [
        { x: -1.5, depth: 0 },
        { x: 1.5, depth: 0 },
      ],
      TOP = 0.8; // the dough's top surface
    let height = 1.5, // metres
      heavy = 2,
      side = 0,
      state = "ready", // ready, falling or landed
      y = 0, // the ball's height above the dough
      v = 0;
    scene.add(dough, ball);
    life4Name(S, "Dough", [-2.5, 0.2, 0], 0.6);
    camera.position.set(0, 3.4, 9.5);
    S.orbit.target.set(0, 0.7, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 14;
    life4Lift(S);
    const radius = () => 0.3 + 0.1 * heavy,
      speed = () => Math.sqrt(2 * 9.81 * height);
    // the dough's top is pushed down round each dent (a smooth round pit)
    const shape = () => {
      const p = dough.geometry.attributes.position;
      for (let i = 0; i < p.count; i++) {
        let dy = 0;
        if (home[i * 3 + 1] > 0.5)
          for (const d of dents) {
            const r = Math.hypot(home[i * 3] - d.x, home[i * 3 + 2]) / 0.75;
            dy -= d.depth * Math.exp(-r * r);
          }
        p.setY(i, home[i * 3 + 1] + dy);
      }
      p.needsUpdate = true;
      dough.geometry.computeVertexNormals();
      dents.forEach((d, i) => dentTags[i].userData.set(d.depth ? `Dent ${(d.depth * 4).toFixed(1)}` : ""));
    };
    const place = () => {
      ball.scale.setScalar(radius());
      ball.position.set(dents[side].x, TOP + radius() + y, 0);
      speedTag.position.set(dents[side].x + 1.3, TOP + radius() + y, 0);
    };
    // the ball waits above the dough at the chosen height (on the other side if the last dent is to be kept)
    const arm = () => {
      if (state === "landed") side = 1 - side;
      state = "ready";
      y = height * 1.6;
      place();
      speedTag.userData.set(`${speed().toFixed(1)} m/s`);
      S.say("Press Drop. The ball hits at the speed shown. Change the height, drop again and compare the dents.");
    };
    const land = () => {
      const d = dents[side];
      d.depth = 0.22 * heavy * height;
      state = "landed";
      y = -d.depth * 0.7;
      shape();
      place();
      speedTag.userData.set("");
      S.say(
        `Speed ${speed().toFixed(1)} m/s made a dent of ${(d.depth * 4).toFixed(1)}. Twice the speed makes about four times the dent (a pattern, not exact).`,
      );
    };
    const drop = () => {
      if (state !== "ready") arm();
      v = 0;
      speedTag.userData.set("");
      if (S.calm) land();
      else state = "falling";
    };
    S.slider("Height", [0.5, 2, height, 0.1], " m", (val) => ((height = val), state !== "falling" && arm()));
    S.slider("Heavy ball", [1, 3, heavy, 0.1], "×", (val) => ((heavy = val), state !== "falling" && arm()));
    S.buttons([
      ["Drop", drop],
      [
        "Smooth dough",
        () => {
          dents.forEach((d) => (d.depth = 0));
          state = "ready";
          shape();
          arm();
        },
      ],
    ]);
    arm();
    drop();
    S.frame((dt) => {
      if (state !== "falling") return;
      v += 9.81 * 1.6 * dt;
      y -= v * dt;
      if (y <= 0) return land();
      place();
    });
  },
};

/* ---------- Cube animals ---------- */
SIMS["cube-animals"] = {
  title: "Cube animals: why a mouse survives a fall",
  run(S) {
    const { T, scene, camera } = S,
      UNIT = 0.3,
      cubes = new T.InstancedMesh(
        new T.BoxGeometry(UNIT * 0.92, UNIT * 0.92, UNIT * 0.92),
        simMat(T, 0xffffff, 0.6),
        512,
      ),
      m4 = new T.Matrix4(),
      colour = new T.Color(),
      bars = [0xff8a3d, 0x6bd6ff, 0x7ee081].map((c, i) =>
        simShape(T, new T.BoxGeometry(0.55, 1, 0.3), c, [1.6 + i * 1.1, 0, 0]),
      ),
      nums = [0, 1, 2].map((i) => life4Name(S, "", [1.6 + i * 1.1, 0, 0], 0.5));
    let n = 4,
      cut = false,
      chips = [];
    scene.add(cubes, ...bars, simShape(T, new T.BoxGeometry(8, 0.1, 1.2), 0x4a4f66, [0, -0.05, 0]));
    life4Name(S, "Cubes: a model", [-2.3, 3.6, 0], 0.55);
    camera.position.set(0, 1.9, 9.5);
    S.orbit.target.set(0, 1.4, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 15;
    life4Lift(S);
    ["Weight", "Skin", "Air grip"].forEach((name, i) => life4Name(S, name, [1.6 + i * 1.1, -0.45, 0], 0.5));
    const draw = () => {
      let k = 0;
      const half = (n - 1) / 2;
      for (let x = 0; x < n; x++)
        for (let y = 0; y < n; y++)
          for (let z = 0; z < n; z++) {
            const skin = x === 0 || y === 0 || z === 0 || x === n - 1 || y === n - 1 || z === n - 1,
              hidden = cut && z > half + 0.1;
            m4.makeScale(hidden ? 0.001 : 1, hidden ? 0.001 : 1, hidden ? 0.001 : 1).setPosition(
              (x - half) * UNIT - 2.6,
              (y + 0.5) * UNIT,
              (z - half) * UNIT,
            );
            cubes.setMatrixAt(k, m4);
            cubes.setColorAt(k++, colour.set(skin ? 0xff8a3d : 0x2f7f9a));
          }
      cubes.count = k;
      cubes.instanceMatrix.needsUpdate = true;
      cubes.instanceColor.needsUpdate = true;
      const heights = [(n ** 3 / 512) * 3.4, ((6 * n * n) / 384) * 3.4, (6 / n / 6) * 3.4],
        words = [n ** 3, 6 * n * n, (6 / n).toFixed(1)];
      bars.forEach((bar, i) => {
        bar.scale.y = Math.max(0.03, heights[i]);
        bar.position.y = Math.max(0.03, heights[i]) / 2;
        nums[i].position.y = Math.max(0.03, heights[i]) + 0.4;
        nums[i].userData.set(String(words[i]));
      });
      S.say(
        n < 3
          ? "Small animal: lots of skin for each bit of weight, so the air slows the fall. A mouse lands softly."
          : "Bigger animal: weight grows much faster than skin, so air grips less. A fall hurts a horse more.",
      );
    };
    const size = S.slider("Size (cubes across)", [1, 8, n, 1], "", (v) => {
      n = v;
      draw();
      if (chips.length) elfChosen(chips, [2, 4, 8].indexOf(n));
    });
    chips = S.buttons([2, 4, 8].map((c, i) => [["Mouse", "Cat", "Horse"][i], () => size.set(c)]));
    elfChosen(chips, 1);
    S.toggle("Cut open", false, (on) => ((cut = on), draw()));
  },
};

/* ---------- Near lamp, far lamp ---------- */
SIMS["near-far-lamp"] = {
  title: "Why the Sun and Moon look the same size",
  run(S) {
    const { T, scene, camera } = S,
      EYE = new T.Vector3(-6, 0, 0),
      NEAR = { r: 0.3, d: 3 }, // the small lamp: its size and how far it is from the eye
      BIG = { r: 1.2 },
      angle = Math.atan2(0.5, 3),
      small = simAt(new T.Mesh(new T.SphereGeometry(NEAR.r, 24, 16), n11Flat(T, 0xf5f5e0)), 0, 0, 0),
      big = new T.Mesh(new T.SphereGeometry(BIG.r, 28, 20), n11Flat(T, 0xffa23d)),
      edges = [0, 1, 2, 3].map(() => new T.Mesh(new T.CylinderGeometry(0.025, 0.025, 1, 6), n11Flat(T, 0xffffff, 0.6))),
      eye = simShape(T, new T.SphereGeometry(0.25, 16, 12), 0xffffff, [EYE.x, 0, 0]),
      cam = new T.PerspectiveCamera(44, 1, 0.1, 100),
      bigName = life4Name(S, "Big, far", [0, 0, 0], 0.6);
    let dist = 9;
    // the eye looks along the middle between the two lamps
    cam.position.copy(EYE);
    cam.lookAt(EYE.x + 10, 0, 0);
    small.position.set(EYE.x + NEAR.d, 0, -NEAR.d * Math.tan(angle));
    scene.add(small, big, eye, ...edges);
    life4Name(S, "Eye", [EYE.x, 0, 0.8], 0.6);
    life4Name(S, "Small, near", [small.position.x, 0, small.position.z - 0.9], 0.6);
    S.inset(cam, "What the eye sees", [0.7, 0.58, 0.26]);
    camera.position.set(2, 15, 2.4);
    S.orbit.target.set(2, 0, 1.4);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    // two lines from the eye to the sides of a lamp
    const sides = (k, lamp, r) => {
      const dir = new T.Vector3().subVectors(lamp.position, EYE).normalize(),
        side = new T.Vector3(-dir.z, 0, dir.x).multiplyScalar(r);
      [1, -1].forEach((sg, j) => {
        simLay(T, edges[k * 2 + j], EYE, lamp.position.clone().addScaledVector(side, sg));
      });
    };
    const draw = () => {
      big.position.set(EYE.x + dist, 0, dist * Math.tan(angle));
      bigName.position.set(big.position.x, 0, big.position.z + BIG.r + 0.7);
      sides(0, small, NEAR.r);
      sides(1, big, BIG.r);
      const same = Math.abs(BIG.r / dist - NEAR.r / NEAR.d) < 0.008;
      S.say(
        same
          ? "Same size to the eye! The Sun is about 400 times wider than the Moon, and about 400 times farther (never look at it)."
          : "The big lamp is far away, so it can look smaller. Slide it until they look the same.",
      );
    };
    S.slider("Move big lamp", [5, 16, dist, 0.1], "", (v) => ((dist = v), draw()));
  },
};

/* ---------- Inside a leaf cell: from the cell to one chloroplast ---------- */
SIMS["chloroplast-zoom"] = {
  title: "From a leaf cell to one chloroplast",
  run(S) {
    const { T, scene, camera } = S,
      ball = new T.SphereGeometry(1, 20, 14),
      cell = new T.Group(),
      single = new T.Group(),
      fades = [], // [material, its full opacity, which group]
      glass = (group, color, opacity) => {
        const m = new T.MeshStandardMaterial({ color, roughness: 0.5, transparent: true, opacity, depthWrite: false });
        fades.push([m, opacity, group]);
        return m;
      },
      solid = (group, color) => {
        const m = simMat(T, color, 0.55, { transparent: true });
        fades.push([m, 1, group]);
        return m;
      },
      spots = [
        [1.6, -0.5],
        [-1.7, 0.9],
        [-2.1, -0.9],
        [0.4, 1.2],
        [2.1, 0.9],
        [-0.3, -1.3],
        [-0.6, 1.3],
        [1.0, -1.3],
      ],
      tagCell = [
        life4Name(S, "Cell wall", [0, 0, 0]),
        life4Name(S, "Chloroplast", [0, 0, 0]),
        life4Name(S, "Water bag", [0, 0, 0]),
        life4Name(S, "Nucleus", [0, 0, 0]),
      ],
      tagOne = [
        life4Name(S, "Outer skin", [-3.4, 1.6, 0]),
        life4Name(S, "Disc stack", [0.2, 1.7, 0]),
        life4Name(S, "Green fluid", [3.0, -1.7, 0]),
      ],
      HOME = [1.6, -0.5]; // the chloroplast we zoom into
    let zoom = 0;
    // the whole cell, flat like a leaf cell seen from the side
    cell.add(
      lifeMesh(T, new T.BoxGeometry(6.6, 4.2, 0.7), glass(cell, 0xb9d98a, 0.35), [0, 0, 0]),
      lifeMesh(T, ball, glass(cell, 0x7fc8f0, 0.45), [-0.3, 0.1, 0], [1.6, 1.0, 0.25]),
      lifeMesh(T, ball, solid(cell, 0x7a5aa8), [1.5, 1.0, 0.05], [0.4, 0.4, 0.3]),
    );
    spots.forEach(([x, y]) => cell.add(lifeMesh(T, ball, solid(cell, 0x3f9f3f), [x, y, 0.1], [0.45, 0.26, 0.22])));
    // one chloroplast: a green bag holding stacks of flat discs in a green fluid
    single.add(lifeMesh(T, ball, glass(single, 0x6fbf4f, 0.35), [0, 0, 0], [3.9, 2.1, 1.4]));
    for (const [x, y] of [
      [-1.7, 0.2],
      [-0.55, -0.35],
      [0.7, 0.35],
      [1.8, -0.2],
    ]) {
      for (let k = 0; k < 6; k++)
        single.add(
          lifeMesh(T, new T.CylinderGeometry(0.42, 0.42, 0.1, 18), solid(single, 0x1f7a2f), [x, y + k * 0.15 - 0.4, 0]),
        );
      single.add(simRod(T, [x, y - 0.1, 0], [x + 1.1, y - 0.1, 0], 0.03, solid(single, 0x2e9e3e)));
    }
    scene.add(cell, single);
    life4Name(S, "Not real size", [-3.0, -2.55, 0], 0.5);
    camera.position.set(0, 0.2, 10.5);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    const draw = () => {
      const k = simEase(zoom, 0.25, 0.75),
        grow = 1 + 4.5 * simEase(zoom, 0, 0.7);
      cell.scale.setScalar(grow);
      const slide = 1 - (grow - 1) / 4.5, // the chloroplast we zoom into moves to the middle as the cell grows
        px = HOME[0] * (slide - grow),
        py = HOME[1] * (slide - grow);
      cell.position.set(px, py, 0);
      single.scale.setScalar(0.25 + 0.75 * k);
      single.position.set(0, 0, 0);
      for (const [m, full, group] of fades) {
        m.opacity = full * (group === cell ? 1 - k : k);
        group.visible = (group === cell ? 1 - k : k) > 0.02;
      }
      const showCell = k < 0.3,
        at = (x, y) => [x * grow + px, y * grow + py, 0.8];
      tagCell.forEach((tag) => (tag.visible = showCell));
      tagCell[0].position.set(...at(-3.3, 0.6));
      tagCell[1].position.set(...at(HOME[0], HOME[1] - 0.45));
      tagCell[2].position.set(...at(-0.3, 0.1));
      tagCell[3].position.set(...at(1.5, 1.5));
      tagOne.forEach((tag) => (tag.visible = k > 0.7));
      S.say(
        zoom < 0.5
          ? "A leaf cell holds many green chloroplasts. Slide to zoom into one."
          : "Inside a chloroplast, flat green discs catch light. Sugar is made in the fluid around them. Drawn simply.",
      );
    };
    const slider = S.slider("Zoom in", [0, 1, 0, 0.01], "", (v) => ((zoom = v), draw()));
    S.buttons([
      ["Whole cell", () => slider.set(0)],
      ["One chloroplast", () => slider.set(1)],
    ]);
  },
};

/* ---------- The pond's day ---------- */
// oxygen in the water (0 to 10, made-up units) through a day that has settled into a pattern: plants and algae make it
// in daylight; all the living things in the pond use it all the time; a hot pond holds less
const n11PondDay = (plants, cloud, hot) => {
  const cap = hot ? 7 : 9.5,
    use = (hot ? 1.25 : 1) * (0.7 + 0.3 * plants) * 0.3,
    out = [];
  let o2 = 6;
  for (let day = 0; day < 8; day++)
    for (let i = 0; i < 480; i++) {
      const t = i * 0.05,
        light = Math.max(0, Math.sin((Math.PI * (t - 6)) / 12)) * (1 - 0.75 * cloud);
      o2 = simClamp(o2 + (1.5 * plants * light - (use * o2) / 6) * 0.05, 0.3, cap);
      if (day === 7) out.push(o2);
    }
  return out;
};
const N11_GASP = 3; // below this the fish come up to gulp air
SIMS["pond-day"] = {
  title: "The pond's day",
  run(S) {
    const { T, scene, camera } = S,
      water = simShape(T, new T.BoxGeometry(8, 2.6, 1.2), 0x2f7fc0, [0, -0.9, 0], {
        transparent: true,
        opacity: 0.45,
        depthWrite: false,
      }),
      graph = simSheet(T, 5.0, 1.9, 500, true),
      sun = new T.Mesh(new T.SphereGeometry(0.5, 20, 14), n11Flat(T, 0xffd23d)),
      cloudy = new T.Mesh(new T.SphereGeometry(1, 14, 10), n11Flat(T, 0xe9eef7, 0.9)),
      bubbles = bodyDots(S, 30, 0xffffff, 0.24),
      stalks = [],
      fish = [0, 1].map(() => {
        const g = new T.Group();
        g.add(
          lifeMesh(T, new T.SphereGeometry(1, 16, 12), lifeMat(T, 0xff8a3d), [0, 0, 0], [0.5, 0.26, 0.2]),
          lifeMesh(T, new T.ConeGeometry(0.2, 0.4, 10), lifeMat(T, 0xff8a3d), [-0.58, 0, 0]),
        );
        g.children[1].rotation.z = Math.PI / 2;
        scene.add(g);
        return g;
      }),
      names = {
        sun: life4Name(S, "Sun", [-4.5, 2.05, 0], 0.6),
        fish: life4Name(S, "Fish", [0, 0, 0], 0.6),
        bubble: life4Name(S, "Oxygen bubbles", [0, 0, 0], 0.55),
        water: life4Name(S, "Oxygen in water", [1.5, 3.95, 0], 0.55),
        low: life4Name(S, "Fish gasp", [4.1, 0, 0], 0.5),
        cloud: life4Name(S, "Cloud", [0, 0, 0], 0.55),
      },
      rnd = simRandom(5);
    let plants = 4,
      cloud = 0,
      hot = false,
      hour = 5,
      curve = n11PondDay(plants, cloud, hot);
    graph.mesh.position.set(1.5, 2.6, 0);
    sun.position.set(-4.5, 2.85, 0);
    scene.add(water, graph.mesh, sun, cloudy);
    for (let i = 0; i < 6; i++) {
      const x = -3.2 + i * 1.28,
        h = 0.9 + rnd() * 0.7,
        stalk = simShape(T, new T.CylinderGeometry(0.04, 0.05, h, 6), 0x3f9f3f, [x, -2.2 + h / 2, 0.2]);
      stalk.add(
        lifeMesh(T, new T.SphereGeometry(1, 12, 8), lifeMat(T, 0x4fb04f), [0.25, h * 0.25, 0], [0.3, 0.12, 0.12]),
      );
      stalk.add(
        lifeMesh(T, new T.SphereGeometry(1, 12, 8), lifeMat(T, 0x4fb04f), [-0.25, h * 0.05, 0], [0.3, 0.12, 0.12]),
      );
      stalk.userData.x = x;
      stalks.push(stalk);
      scene.add(stalk);
    }
    life4Name(S, "Plants", [-3.2, -2.75, 0], 0.55);
    scene.add(simShape(T, new T.BoxGeometry(8, 0.3, 1.2), 0x6b5a3c, [0, -2.35, 0]));
    camera.position.set(0, 0.5, 13);
    S.orbit.target.set(0, 0.5, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 17;
    life4Lift(S);
    const level = (h) => curve[Math.min(curve.length - 1, Math.floor((((h % 24) + 24) % 24) / 0.05))];
    const drawGraph = (h, o2) => {
      const { g, W, H } = graph,
        xo = (t) => 14 + (t / 24) * (W - 28),
        yo = (v) => H - 14 - (v / 10) * (H - 28);
      g.clearRect(0, 0, W, H);
      g.fillStyle = "rgba(8,14,32,0.75)";
      g.fillRect(0, 0, W, H);
      g.fillStyle = "rgba(255,210,61,0.18)";
      g.fillRect(xo(6), 0, xo(18) - xo(6), H);
      g.strokeStyle = "rgba(255,138,138,0.9)";
      g.setLineDash([8, 6]);
      g.lineWidth = 3;
      g.beginPath();
      g.moveTo(0, yo(N11_GASP));
      g.lineTo(W, yo(N11_GASP));
      g.stroke();
      g.setLineDash([]);
      g.strokeStyle = "#7fe3ff";
      g.lineWidth = 5;
      g.beginPath();
      for (let t = 0; t <= 24; t += 0.25) g[t ? "lineTo" : "moveTo"](xo(t), yo(level(t)));
      g.stroke();
      g.fillStyle = "#fff";
      g.beginPath();
      g.arc(xo(h), yo(o2), 10, 0, 7);
      g.fill();
      graph.done();
    };
    const draw = (h) => {
      hour = h;
      const o2 = level(h),
        day = Math.max(0, Math.sin((Math.PI * (h - 6)) / 12)),
        light = day * (1 - 0.75 * cloud),
        gasp = o2 < N11_GASP;
      sun.material.color.set(day > 0.02 ? 0xffd23d : 0xdfe6f5);
      sun.scale.setScalar(day > 0.02 ? 0.6 + 0.5 * day : 0.8);
      names.sun.userData.set(day > 0.02 ? "Sun" : "Moon");
      cloudy.visible = names.cloud.visible = cloud > 0.05;
      cloudy.scale.set(0.5 + cloud * 0.8, 0.25 + cloud * 0.2, 0.3);
      cloudy.position.set(-3.0, 3.2, 0.3);
      names.cloud.position.set(-2.9, 2.5, 0);
      water.material.opacity = 0.25 + 0.3 * (0.3 + 0.7 * Math.max(day, 0.15));
      fish.forEach((f, i) => {
        const sway = S.calm ? 0 : Math.sin(h * 9 + i * 2) * 0.7,
          x = (i ? 1.8 : -1.2) + sway,
          y = gasp ? -0.1 - i * 0.12 : -1.1 - i * 0.5;
        f.position.set(x, y, 0.1);
        f.rotation.y = Math.cos(h * 9 + i * 2) > 0 ? 0 : Math.PI;
        f.scale.y = gasp ? 1 + 0.25 * Math.sin(h * 120 + i) : 1;
      });
      names.fish.position.set(fish[0].position.x, fish[0].position.y + 0.55, 0);
      bubbles.mat.opacity = 1;
      const n = Math.round(30 * simClamp(light * 1.6, 0, 1));
      for (let i = 0; i < 30; i++) {
        const st = stalks[i % 6],
          k = (i * 0.37 + h * 0.8) % 1;
        bubbles.put(i, new T.Vector3(st.userData.x + Math.sin(i) * 0.2, -1.6 + k * 2.0, 0.4));
      }
      bubbles.show(n);
      names.bubble.visible = n > 3;
      names.bubble.position.set(2.8, -0.2, 0);
      names.low.position.set(5.0, 2.28, 0);
      drawGraph(h, o2);
      S.say(
        gasp
          ? "Just before dawn the oxygen is lowest, because nothing is making it and everyone is using it. The fish come up to gulp."
          : light > 0.1
            ? "In sunlight the plants make more oxygen than the pond uses, so the line climbs. Bubbles rise."
            : "At night the plants stop making oxygen but all the living things still use it, so the line slides down.",
      );
    };
    const clock = { redraw: () => {} };
    S.slider("Clouds", [0, 1, cloud, 0.05], "", (v) => {
      cloud = v;
      curve = n11PondDay(plants, cloud, hot);
      clock.redraw();
    });
    S.slider("Plants", [1, 6, plants, 1], "", (v) => {
      plants = v;
      curve = n11PondDay(plants, cloud, hot);
      clock.redraw();
    });
    S.toggle("Hot day", false, (on) => {
      hot = on;
      curve = n11PondDay(plants, cloud, hot);
      clock.redraw();
    });
    Object.assign(clock, n11Clock(S, "Time of day", [0, 24, hour, 0.1], " h", 1.6, draw, 1, "Play the day"));
  },
};

/* ---------- Starch by day and night ---------- */
// how much starch a leaf holds (0 to 1) at an hour of the day: it fills while the Sun shines and is spent in the night
const n11Starch = (h) =>
  h < 6 ? 1 - (h + 6) / 12 + 0.04 : h < 18 ? 0.04 + (0.96 * (h - 6)) / 12 : 1 - (0.96 * (h - 18)) / 12;
SIMS["starch-day-night"] = {
  title: "Starch in a leaf, day and night",
  run(S) {
    const { T, scene, camera } = S,
      leaf = simSheet(T, 6.4, 4.2, 520, true),
      sun = new T.Mesh(new T.SphereGeometry(0.45, 20, 14), n11Flat(T, 0xffd23d)),
      names = {
        leaf: life4Name(S, "Leaf", [-2.8, -1.8, 0], 0.6),
        foil: life4Name(S, "Foil", [0.7, 2.3, 0], 0.6),
        white: life4Name(S, "White patch", [-1.6, 2.3, 0], 0.55),
        dark: life4Name(S, "Dark = starch", [2.4, -1.9, 0], 0.55),
        sun: life4Name(S, "Sun", [-4.5, 1.0, 0], 0.6),
        time: life4Name(S, "", [-4.5, 2.8, 0], 0.6),
      };
    let iodine = false,
      foil = false,
      patch = false;
    scene.add(leaf.mesh, sun);
    sun.position.set(-4.5, 1.9, 0);
    camera.position.set(0, 0.3, 11);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    // the leaf: a pointed oval with a middle vein, painted dot by dot from the starch in it
    const paint = (h) => {
      const { g, W, H } = leaf,
        starch = n11Starch(h),
        outline = () => {
          g.beginPath();
          g.moveTo(20, H / 2);
          g.bezierCurveTo(W * 0.25, 10, W * 0.7, 10, W - 14, H / 2);
          g.bezierCurveTo(W * 0.7, H - 10, W * 0.25, H - 10, 20, H / 2);
        },
        inPatch = (x, y) => patch && Math.hypot((x - W * 0.3) / 80, (y - H * 0.45) / 60) < 1,
        inFoil = (x) => foil && x > W * 0.52 && x < W * 0.64;
      g.clearRect(0, 0, W, H);
      g.save();
      outline();
      g.clip();
      for (let x = 0; x < W; x += 6)
        for (let y = 0; y < H; y += 6) {
          const white = inPatch(x, y),
            covered = inFoil(x),
            makes = !white && !covered;
          // the iodine turns a place with starch dark blue and leaves the rest brown
          const have = makes ? starch : 0.02;
          g.fillStyle = iodine
            ? `rgb(${Math.round(200 - 185 * have)},${Math.round(130 - 110 * have)},${Math.round(40 + 20 * have)})`
            : white
              ? "#e8ecd0"
              : covered
                ? "#b8c0c8"
                : `rgb(${40 + ((x * 7 + y * 3) % 18)},${150 + ((x * 3 + y * 5) % 22)},60)`;
          g.fillRect(x, y, 6, 6);
        }
      g.restore();
      g.strokeStyle = iodine ? "rgba(90,50,10,.7)" : "rgba(210,255,190,.8)";
      g.lineWidth = 4;
      g.beginPath();
      g.moveTo(24, H / 2);
      g.lineTo(W - 30, H / 2);
      g.stroke();
      outline();
      g.lineWidth = 5;
      g.stroke();
      leaf.done();
    };
    const draw = (h) => {
      const starch = n11Starch(h),
        day = h >= 6 && h < 18;
      paint(h);
      sun.material.color.set(day ? 0xffd23d : 0xdfe6f5);
      names.sun.userData.set(day ? "Sun" : "Moon");
      names.time.userData.set(`${String(Math.floor(h) % 24).padStart(2, "0")}:00`);
      names.foil.visible = foil;
      names.white.visible = patch;
      names.dark.visible = iodine && starch > 0.4;
      S.say(
        !iodine
          ? "In sunlight the leaf makes sugar and stores some as starch; at night it spends it. Switch on the iodine to see the starch."
          : starch > 0.5
            ? "Dark blue-black shows starch. Foil and white patches stay brown. Real tests boil the leaf and soak out the green first; here we skip that."
            : "Almost no starch is left: the leaf spent it in the night. The iodine stays brown.",
      );
    };
    const clock = { redraw: () => {} };
    S.toggle("Iodine", false, (on) => ((iodine = on), clock.redraw()));
    S.toggle("Foil strip", false, (on) => ((foil = on), clock.redraw()));
    S.toggle("White patch", false, (on) => ((patch = on), clock.redraw()));
    Object.assign(clock, n11Clock(S, "Time of day", [0, 24, 17, 0.1], " h", 1.4, draw, 1, "Play the day"));
    const set = (h) => clock.slider.set(h);
    S.buttons([
      ["Dawn", () => set(6)],
      ["Dusk", () => set(18)],
    ]);
  },
};

/* ---------- Doors that open at night ---------- */
// three kinds of leaf: how wide the doors (stomata) are open at an hour, how much sugar the leaf is making, how much
// water it loses. heat is 0 to 1. All simplified: real plants vary a lot
const N11_DOORS = [
  {
    name: "Rice",
    says: "Rice opens its doors in the day. In the hottest hours it shuts them to save water, so less carbon dioxide gets in.",
    open: (h, heat, day) => day * (1 - 0.85 * heat * Math.exp(-(((h - 13) / 2.5) ** 2))),
    sugar: (h, heat, day, open) => day * open,
  },
  {
    name: "Sugarcane",
    says: "Sugarcane has a pump that grabs carbon dioxide, so narrow doors are enough. It keeps making sugar in the heat.",
    open: (h, heat, day) => day * (0.7 - 0.3 * heat * Math.exp(-(((h - 13) / 2.5) ** 2))),
    sugar: (h, heat, day, open) => day * Math.min(1, open * 1.7),
  },
  {
    name: "Pineapple",
    says: "Pineapple opens its doors at night, when it is cool, and stores the carbon dioxide. By day the doors stay shut and it makes sugar.",
    open: (h, heat, day) => 0.9 * (1 - simEase(day, 0, 0.5)),
    sugar: (h, heat, day) => day * (h < 6 ? (h + 6) / 12 : h >= 18 ? (h - 18) / 12 : 1 - (h - 6) / 12),
  },
];
SIMS["doors-at-night"] = {
  title: "Leaf doors: day and night",
  run(S) {
    const { T, scene, camera } = S,
      slab = simShape(T, new T.BoxGeometry(7, 1.4, 1.0), 0x3f9f3f, [0, -0.7, 0], { transparent: true, opacity: 0.8 }),
      guards = [-1, 1].map(() =>
        lifeMesh(T, new T.SphereGeometry(1, 16, 12), lifeMat(T, 0xb7e36f), [0, -0.05, 0.1], [0.3, 0.58, 0.45]),
      ),
      co2 = bodyDots(S, 16, 0xffffff, 0.38),
      vapour = bodyDots(S, 16, 0x4fc3ff, 0.38),
      barSugar = simShape(T, new T.BoxGeometry(0.5, 1, 0.3), 0x7ee081, [3.9, 0, 0]),
      barWater = simShape(T, new T.BoxGeometry(0.5, 1, 0.3), 0x6bd6ff, [4.8, 0, 0]),
      sun = new T.Mesh(new T.SphereGeometry(0.45, 20, 14), n11Flat(T, 0xffd23d)),
      names = {
        door: life4Name(S, "Door", [0, 0, 0], 0.6),
        co2: life4Name(S, "CO2 in", [-1.9, 1.3, 0], 0.6),
        water: life4Name(S, "Water out", [2.0, 1.3, 0], 0.6),
        time: life4Name(S, "", [-4.5, 2.8, 0], 0.6),
        sun: life4Name(S, "Sun", [-4.5, 1.3, 0], 0.6),
      };
    let kind = 0,
      heat = 0.3;
    scene.add(slab, sun, barSugar, barWater, ...guards);
    sun.position.set(-4.5, 2.0, 0);
    for (let i = 0; i < 9; i++)
      slab.add(
        lifeMesh(T, new T.SphereGeometry(0.28, 10, 8), lifeMat(T, 0x2e8a2e), [
          (i - 4) * 0.7 + (i % 2) * 0.1,
          -0.15,
          0.1,
        ]),
      );
    life4Name(S, "Sugar", [3.9, -1.9, 0], 0.55);
    life4Name(S, "Water lost", [4.6, -2.5, 0], 0.5);
    camera.position.set(0, 0.5, 11);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    const draw = (h) => {
      const k = N11_DOORS[kind],
        day = Math.max(0, Math.sin((Math.PI * (h - 6)) / 12)),
        open = simClamp(k.open(h, heat, day), 0, 1),
        sugar = simClamp(k.sugar(h, heat, day, open), 0, 1),
        lost = simClamp(open * (0.45 + 1.2 * heat * day), 0, 1);
      guards[0].position.x = -0.3 - 0.35 * open;
      guards[1].position.x = 0.3 + 0.35 * open;
      names.door.position.set(1.2 + 0.35 * open, -0.5, 0.8);
      const n = Math.round(16 * simClamp(open * 1.3, 0, 1));
      for (let i = 0; i < 16; i++) {
        const k1 = (i / 16 + h * 0.9) % 1,
          x = Math.sin(i * 3) * 0.3 * open;
        co2.put(i, new T.Vector3(x - 0.15, 1.6 - k1 * 2.6, 0.6));
        vapour.put(i, new T.Vector3(x + 0.2, -0.8 + k1 * 2.6, 0.6));
      }
      co2.show(n);
      vapour.show(n);
      barSugar.scale.y = Math.max(0.03, sugar * 2.4);
      barSugar.position.y = Math.max(0.03, sugar * 2.4) / 2 - 1.5;
      barWater.scale.y = Math.max(0.03, lost * 2.4);
      barWater.position.y = Math.max(0.03, lost * 2.4) / 2 - 1.5;
      sun.material.color.set(day > 0.02 ? 0xffd23d : 0xdfe6f5);
      names.sun.userData.set(day > 0.02 ? "Sun" : "Moon");
      names.time.userData.set(`${String(Math.floor(h) % 24).padStart(2, "0")}:00`);
      names.co2.visible = names.water.visible = n > 2;
      S.say(k.says);
    };
    const clock = { redraw: () => {} };
    n11Choose(
      S,
      N11_DOORS.map((d) => d.name),
      0,
      (i) => ((kind = i), clock.redraw()),
    );
    S.slider("Heat", [0, 1, heat, 0.05], "", (v) => ((heat = v), clock.redraw()));
    Object.assign(clock, n11Clock(S, "Time of day", [0, 24, 13, 0.1], " h", 1.5, draw, 1, "Play the day"));
  },
};

/* ---------- A carbon atom's trip ---------- */
// what each stop is: its name, a short plain story (the carbon is "it" only as an atom, never a living being), and how to draw it
const N11_STOPS = {
  air: [
    "Air",
    "A carbon atom floats in the air, inside a bit of carbon dioxide gas. This is a story: real atoms are not marked.",
    "cloud",
  ],
  leaf: ["Leaf sugar", "A leaf takes the carbon in and, with sunlight, builds it into sugar.", "leaf"],
  mango: ["Mango", "The sugar becomes part of a ripe mango. The tree grew from air and water.", "mango"],
  person: ["A person", "Someone eats the mango. The carbon becomes part of their body.", "person"],
  breath: ["A breath", "They breathe out. The carbon leaves as carbon dioxide, back to the air.", "breath"],
  fire: ["Fire", "The mango wood is burnt in a cooking fire. The carbon joins the burning.", "fire"],
  smoke: ["Smoke", "The carbon rises in the smoke as carbon dioxide, back to the air.", "smoke"],
  soil: ["Soil", "The tree dies and sinks into the soil. The carbon waits there, buried.", "soil"],
  coal: ["Coal", "After millions of years the buried plants turn to coal: old sunlight, stored.", "coal"],
  power: ["Power plant", "Coal is burnt for electricity. The carbon goes up the chimney as carbon dioxide.", "power"],
  again: ["Air again", "Back in the air, ready for another leaf. Atoms are reused, not owned.", "cloud"],
};
const N11_BRANCHES = [
  ["Eaten", ["air", "leaf", "mango", "person", "breath", "again"]],
  ["Burnt", ["air", "leaf", "mango", "fire", "smoke", "again"]],
  ["Buried", ["air", "leaf", "mango", "soil", "coal", "power", "again"]],
];
// a small drawing of a stop, built from simple shapes and centred on the origin
const n11Icon = (T, kind) => {
  const g = new T.Group(),
    ball = new T.SphereGeometry(1, 14, 10),
    add = (geo, color, at, scale = [1, 1, 1]) => g.add(lifeMesh(T, geo, lifeMat(T, color), at, scale)),
    puffs = (color) =>
      [
        [-0.35, 0, 0.32],
        [0.3, 0.1, 0.38],
        [0, 0.3, 0.3],
      ].forEach(([x, y, r]) => add(ball, color, [x, y, 0], [r, r, r]));
  if (kind === "cloud") puffs(0xdfe8f5);
  if (kind === "breath") puffs(0xbfe3ff);
  if (kind === "smoke") puffs(0x8a8f99);
  if (kind === "leaf") add(ball, 0x4fb04f, [0, 0, 0], [0.55, 0.28, 0.08]);
  if (kind === "mango") {
    add(ball, 0xffa11a, [0, 0, 0], [0.4, 0.5, 0.36]);
    add(ball, 0x3f9f3f, [0.05, 0.5, 0], [0.2, 0.08, 0.05]);
  }
  if (kind === "person") {
    add(ball, 0xc58a5a, [0, 0.45, 0], [0.2, 0.2, 0.2]);
    add(new T.CapsuleGeometry(0.2, 0.4, 4, 10), 0x4a78c8, [0, -0.1, 0]);
  }
  if (kind === "fire") {
    add(new T.ConeGeometry(0.35, 0.8, 12), 0xff7a1a, [0, 0.1, 0]);
    add(new T.ConeGeometry(0.2, 0.5, 12), 0xffd23d, [0, 0, 0.1]);
  }
  if (kind === "soil") {
    add(new T.BoxGeometry(1.0, 0.3, 0.5), 0x7a5a3c, [0, 0.15, 0]);
    add(new T.BoxGeometry(1.0, 0.3, 0.5), 0x5b422a, [0, -0.15, 0]);
  }
  if (kind === "coal") puffs(0x2a2d36);
  if (kind === "power") {
    add(new T.BoxGeometry(0.8, 0.5, 0.5), 0x8a93a6, [-0.2, -0.2, 0]);
    add(new T.CylinderGeometry(0.1, 0.14, 0.9, 10), 0x6a7386, [0.3, 0.05, 0]);
  }
  return g;
};
SIMS["carbon-trip"] = {
  title: "A carbon atom's trip",
  run(S) {
    const { T, scene, camera } = S,
      ICONS = Object.fromEntries(Object.keys(N11_STOPS).map((k) => [k, n11Icon(T, N11_STOPS[k][2])])),
      names = Array.from({ length: 7 }, () => life4Name(S, "", [0, 0, 0], 0.6)),
      atom = simShape(T, new T.SphereGeometry(0.34, 20, 14), 0x1a1a24, [0, 0, 0.7]),
      halo = new T.Mesh(
        new T.SphereGeometry(0.42, 20, 14),
        new T.MeshBasicMaterial({ color: 0xffffff, side: T.BackSide }),
      ),
      atomName = life4Name(S, "Carbon atom", [0, 0, 0], 0.55),
      loop = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0x7f8fb8 }));
    let branch = 0,
      pts = [];
    atom.add(halo);
    scene.add(atom, loop, ...Object.values(ICONS));
    camera.position.set(0, 0.3, 12.5);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    // the stops stand round an oval, clockwise from the left
    const lay = () => {
      const stops = N11_BRANCHES[branch][1],
        n = stops.length;
      pts = stops.map((_, i) => {
        const a = Math.PI - (i * 2 * Math.PI) / n;
        return new T.Vector3(4.2 * Math.cos(a), 0.3 + 1.9 * Math.sin(a), 0);
      });
      Object.entries(ICONS).forEach(([k, icon]) => {
        const i = stops.indexOf(k);
        icon.visible = i >= 0;
        if (i >= 0) icon.position.copy(pts[i]);
      });
      names.forEach((tag, i) => {
        tag.visible = i < n;
        if (i < n) {
          tag.userData.set(N11_STOPS[stops[i]][0]);
          tag.position.set(pts[i].x, pts[i].y + (pts[i].y > 0.5 ? 0.9 : -0.95), 0.6);
        }
      });
      simReshape(loop, new T.BufferGeometry().setFromPoints(pts));
    };
    const draw = (v) => {
      const stops = N11_BRANCHES[branch][1],
        n = stops.length,
        u = (v / 100) * (n - 1),
        i = Math.min(Math.floor(u), n - 2),
        k = u - i,
        a = pts[i],
        b = pts[i + 1];
      atom.position.set(simMix(a.x, b.x, simEase(k, 0.1, 0.9)), simMix(a.y, b.y, simEase(k, 0.1, 0.9)), 0.7);
      const home = new T.Vector3(0, 0.3, 0).sub(atom.position).normalize().multiplyScalar(1.1);
      atomName.position.set(atom.position.x + home.x, atom.position.y + home.y, 0.9);
      S.say(N11_STOPS[stops[k > 0.5 ? i + 1 : i]][1]);
    };
    const clock = { redraw: () => {} };
    n11Choose(
      S,
      N11_BRANCHES.map((b) => b[0]),
      0,
      (i) => {
        branch = i;
        lay();
        clock.redraw();
      },
    );
    Object.assign(clock, n11Clock(S, "How far along", [0, 100, 28, 0.2], "%", 6, draw, 2, "Start again"));
  },
};
