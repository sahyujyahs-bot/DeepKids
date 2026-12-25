/* 3D scenes about motion and flight (list: app/content/3d_sims/batch04.md and batch07.md): friction, the hanging bag
   cart, collisions, carrom, a spinning top, the spin stool, a wing in the air and a paper plane. Engine and the way a
   scene is written: 12-sim-engine.js. Every scene steps its sums in fixed steps of MECH_STEP (12-sims-mechanics.js).
   The small pieces at the top (a fat arrow, a trail, a rod, the clock) are plain functions, so later scenes can use
   them again. */

// the path something has taken, as a line that grows: motTrail(S, colour) gives { line, add(x, y, z), clear() }
const motTrail = (S, color, max = 700) => {
  const T = S.T,
    pos = new Float32Array(max * 3),
    geo = new T.BufferGeometry();
  geo.setAttribute("position", new T.BufferAttribute(pos, 3));
  const line = new T.Line(geo, new T.LineBasicMaterial({ color, transparent: true, opacity: 0.95 }));
  line.frustumCulled = false;
  S.scene.add(line);
  let n = 0;
  geo.setDrawRange(0, 0);
  return {
    line,
    clear() {
      n = 0;
      geo.setDrawRange(0, 0);
    },
    add(x, y, z) {
      if (n === max) {
        pos.copyWithin(0, 3);
        n--;
      }
      pos.set([x, y, z], n * 3);
      n++;
      geo.setDrawRange(0, n);
      geo.attributes.position.needsUpdate = true;
    },
  };
};
// a thin round rod between two points that can move: motRod(S, radius, material) gives { set(ax, ay, bx, by, z) }
const motRod = (S, r, mat) => {
  const m = new S.T.Mesh(new S.T.CylinderGeometry(r, r, 1, 8), mat);
  S.scene.add(m);
  return {
    set(ax, ay, bx, by, z = 0) {
      m.position.set((ax + bx) / 2, (ay + by) / 2, z);
      m.scale.y = Math.max(0.001, Math.hypot(bx - ax, by - ay));
      m.rotation.z = Math.atan2(by - ay, bx - ax) - Math.PI / 2;
    },
  };
};
// a box at a place, added to a parent
const motBox = (T, parent, [w, h, d], mat, [x, y, z]) => {
  const m = new T.Mesh(new T.BoxGeometry(w, h, d), mat);
  m.position.set(x, y, z);
  parent.add(m);
  return m;
};
// a back wall and a floor, so things are not floating in the dark
const motRoom = (S, sky, ground) => {
  const T = S.T,
    wall = new T.Mesh(new T.PlaneGeometry(80, 40), new T.MeshBasicMaterial({ color: sky })),
    floor = new T.Mesh(new T.BoxGeometry(80, 1, 16), simMat(T, ground, 1));
  wall.position.set(0, 10, -6);
  floor.position.set(0, -0.5, 0);
  S.scene.add(wall, floor);
  return floor;
};
// the clock of a scene: `step` is called once for every MECH_STEP of time that has passed, then `draw` once. A child
// who asked for less motion gets a button that moves time on by a quarter of a second instead.
const motClock = (S, step, draw) => {
  let owed = 0;
  const run = (dt) => {
    owed += dt;
    for (; owed >= MECH_STEP; owed -= MECH_STEP) step(MECH_STEP);
    draw();
  };
  if (S.calm) S.buttons([["Step on ▶", () => run(0.25)]]);
  S.frame((dt) => run(S.calm ? 0 : dt));
};
// a number without a needless ".0": 6, 2.5, -1.3
const motNum = (v, places = 1) => String(+v.toFixed(places));

/* ---------- Newton's laws ---------- */

// floors a ball can roll on: how hard each one rubs (the fraction of the ball's weight that pushes back on it)
const MOT_FLOORS = [
  { name: "Towel", on: "On the towel", rub: 0.25, color: 0x3f7fbf },
  { name: "Doormat", on: "On the doormat", rub: 0.12, color: 0x8a5a2b },
  { name: "Floor", on: "On the bare floor", rub: 0.03, color: 0xb9b2a3 },
  { name: "Ice", on: "On ice", rub: 0.005, color: 0xcfeaf5 },
  { name: "None", on: "With no friction at all", rub: 0, color: 0xe8e4f4 },
];
SIMS["friction-floor"] = {
  title: "Why does a rolling ball stop?",
  run(S) {
    const { T, scene, camera } = S,
      R = 0.25,
      V0 = 2, // the ramp gives the ball the same speed every time, in metres per second
      RAMP = 1; // length of the ramp along the floor, in metres
    let rub = 0.12,
      x,
      v,
      done,
      told,
      started = false,
      nFlags = 0;
    const floor = motRoom(S, 0x23345c, 0x8a5a2b),
      ramp = motBox(T, scene, [1.3, 0.1, 1.6], simMat(T, 0x9a6a3a, 0.8), [-RAMP / 2 - 0.12, 0.22, 0]),
      cv = document.createElement("canvas"),
      g = cv.getContext("2d");
    ramp.rotation.z = -Math.atan(0.45);
    // a ball with two colours, so its rolling can be seen
    cv.width = 64;
    cv.height = 32;
    for (let i = 0; i < 4; i++) {
      g.fillStyle = i % 2 ? "#f4c542" : "#d6402b";
      g.fillRect(i * 16, 0, 16, 32);
    }
    const ball = new T.Mesh(
      new T.SphereGeometry(R, 32, 20),
      new T.MeshStandardMaterial({ map: new T.CanvasTexture(cv), roughness: 0.5 }),
    );
    ball.rotation.x = Math.PI / 2;
    const roller = new T.Group();
    roller.add(ball);
    scene.add(roller);
    // a white line across the floor at every metre, with its number; they hop along with the ball, so the floor has no end
    const marks = [];
    for (let i = 0; i < 9; i++) {
      const line = motBox(T, scene, [0.04, 0.02, 2.6], new T.MeshBasicMaterial({ color: 0xffffff }), [0, 0.01, 0]);
      marks.push({ line, name: mechText(S, [0, 0.3, 1.5], 0.0085, 1) });
    }
    // a flag where each earlier roll stopped, to compare
    const flags = [0, 1, 2].map(() => {
      const pole = motBox(T, scene, [0.05, 1, 0.05], new T.MeshBasicMaterial({ color: 0xffffff }), [0, -9, -1]);
      return { pole, name: mechText(S, [0, -9, -1], 0.0085, 1) };
    });
    const ballName = life4Name(S, "Ball: 0.0 m/s", [0, 0, 0], 0.6),
      floorName = life4Name(S, "With no friction at all", [0, 1.3, -1.2], 0.6);
    life4Name(S, "Ramp", [-2.0, 0.6, 0], 0.6);
    camera.position.set(1, 2.3, 7.8);
    S.orbit.target.set(1, 0.9, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 9;
    S.orbit.maxPolarAngle = Math.PI * 0.52;
    life4Lift(S);
    const kind = () => MOT_FLOORS.find((f) => f.rub === rub),
      where = () => (kind() ? kind().on : `With friction ${rub}`);
    const roll = () => {
      x = -RAMP;
      v = 0;
      done = told = false;
      const f = kind() || MOT_FLOORS.reduce((a, b) => (Math.abs(b.rub - rub) < Math.abs(a.rub - rub) ? b : a));
      floor.material.color.set(f.color);
      S.say(
        rub
          ? `${where()}: the ramp gives the ball the same speed every time. Watch how far it rolls before friction, the floor's rubbing, stops it.`
          : "No friction at all: nothing rubs on the ball. Watch its speed. (No real floor is like this: a model.)",
      );
    };
    const stopped = () => {
      const f = flags[nFlags++ % 3],
        far = motNum(x);
      const high = 1 + (nFlags % 3) * 0.32; // each flag a little higher than the last, so close names can both be read
      f.pole.scale.y = high;
      f.pole.position.set(x, high / 2, -1);
      f.name.sp.position.set(x, high + 0.2, -1);
      f.name.set([`${kind() ? kind().name : rub} ${far} m`]);
      S.say(
        `${where()} the ball rolled ${far} m. Friction, the floor's rubbing, stopped it. Less friction, a longer roll: compare the flags. (Ball drawn big; no air.)`,
      );
    };
    const step = (dt) => {
      if (done) return;
      if (x < 0) {
        v += (V0 * V0 * dt) / (2 * RAMP); // down the ramp: speeding up steadily to V0 at the bottom
        x += v * dt;
        if (x >= 0) v = V0;
        return;
      }
      v -= rub * MECH_G * dt; // on the floor: friction takes the same bit of speed away every moment
      if (v <= 0) {
        v = 0;
        done = true;
        stopped();
        return;
      }
      x += v * dt;
      if (!told && x > 12 && rub < 0.01) {
        told = true;
        S.say(
          rub
            ? "On ice the ball has gone 12 m and hardly slowed: very little friction, so very little change. Keeping on like this is inertia."
            : "12 m, and still the same speed. With no force on it, the ball would roll on for ever: a force is what stops things.",
        );
      }
    };
    const draw = () => {
      roller.position.set(x, R + (x < 0 ? -x * 0.45 : 0), 0);
      roller.rotation.z = -x / R;
      const cx = Math.max(x, 1),
        dx = cx - S.orbit.target.x,
        base = Math.max(0, Math.floor(cx) - 3);
      S.orbit.target.x += dx;
      camera.position.x += dx;
      floor.position.x = cx;
      marks.forEach((m, i) => {
        m.line.position.x = base + i;
        m.name.sp.position.x = base + i;
        m.name.set([`${base + i} m`]);
      });
      ballName.position.set(x, R + (x < 0 ? -x * 0.45 : 0) + 0.65, 0);
      ballName.userData.set(`Ball: ${motNum(v)} m/s`);
      floorName.position.x = cx + 1.8;
      floorName.userData.set(kind() ? kind().on : "A mix of floors");
    };
    const slider = S.slider("Friction of the floor", [0, 0.3, 0.12, 0.005], "", (val) => {
      rub = val;
      if (started) roll();
    });
    S.buttons(MOT_FLOORS.map((f) => [f.name, () => slider.set(f.rub)]));
    S.buttons([["Roll again", roll]]);
    started = true;
    roll();
    motClock(S, step, draw);
  },
};

SIMS["bag-cart"] = {
  title: "The hanging bag cart",
  run(S) {
    const { T, scene, camera } = S,
      K = 3, // drawn units for each metre
      TOP = 4.5, // height of the table top (1.5 m)
      X0 = -2.9, // where the cart starts
      CART = 0.2, // the empty cart, in kilograms
      cfg = { bag: 0.1, load: 0 };
    let x, // how far the cart has gone, in metres
      v,
      t,
      done,
      slow = false,
      numbers = false,
      started = false,
      last = null, // the last run that finished
      before = null; // the run before the one on screen
    motRoom(S, 0x2b3a5e, 0x6b5a4a);
    const wood = simMat(T, 0x9a6a3a, 0.8),
      steel = simMat(T, 0x9aa3ad, 0.4),
      dark = new T.MeshBasicMaterial({ color: 0x1d1d1d });
    motBox(T, scene, [6.4, 0.25, 2.2], wood, [-1.4, TOP - 0.125, 0]);
    for (const lx of [-4.3, 1.5]) motBox(T, scene, [0.25, TOP - 0.25, 1.8], wood, [lx, (TOP - 0.25) / 2, 0]);
    motBox(T, scene, [0.2, 0.5, 1.2], simMat(T, 0xc0392b, 0.8), [X0 + K + 0.75, TOP + 0.25, 0]); // the book that stops the cart
    const pulley = new T.Mesh(new T.CylinderGeometry(0.22, 0.22, 0.12, 24), steel);
    pulley.rotation.x = Math.PI / 2;
    pulley.position.set(2, TOP + 0.3, 0);
    scene.add(pulley);
    motBox(T, scene, [0.5, 0.08, 0.3], steel, [1.8, TOP + 0.05, 0]);
    // the cart: a board on four wheels, with up to four blocks of load on top
    const cart = new T.Group();
    motBox(T, cart, [1.2, 0.16, 0.9], simMat(T, 0x2f7fbf, 0.8), [0, 0.3, 0]);
    for (const [wx, wz] of [
      [-0.4, 0.5],
      [0.4, 0.5],
      [-0.4, -0.5],
      [0.4, -0.5],
    ]) {
      const w = new T.Mesh(new T.CylinderGeometry(0.16, 0.16, 0.1, 16), dark);
      w.rotation.x = Math.PI / 2;
      w.position.set(wx, 0.16, wz);
      cart.add(w);
    }
    const blocks = [0, 1, 2, 3].map((i) =>
      motBox(T, cart, [0.5, 0.3, 0.6], simMat(T, 0xe0a030, 0.8), [i % 2 ? 0.28 : -0.28, 0.54 + (i > 1 ? 0.32 : 0), 0]),
    );
    scene.add(cart);
    const bag = new T.Mesh(new T.SphereGeometry(1, 24, 16), simMat(T, 0x5fb4e8, 0.3)),
      thread1 = motRod(S, 0.02, dark),
      thread2 = motRod(S, 0.02, dark),
      pull = simArrow(S, 0xffd23f, 0.06),
      pullName = life4Name(S, "Pull: 0.00 N", [0, 0, 0], 0.6),
      cartName = life4Name(S, "Cart and load", [0, 0, 0], 0.6),
      bagName = life4Name(S, "Bag of water", [0, 0, 0], 0.6),
      timeName = life4Name(S, "Time: 0.00 s", [X0 - 0.2, TOP + 2.7, 0], 0.7),
      lastName = life4Name(S, "Last time: 0.00 s", [X0 - 0.2, TOP + 2.0, 0], 0.6);
    scene.add(bag);
    life4Name(S, "1 m", [X0 + K / 2 + 0.6, TOP - 0.55, 1.2], 0.6);
    life4Name(S, "Table", [-3.4, TOP - 1.6, 1.2], 0.6);
    life4Name(S, "Pulley", [2, TOP + 0.95, 0], 0.6);
    life4Name(S, "Thread", [1.1, TOP - 1.6, 0], 0.6);
    life4Name(S, "Book", [X0 + K + 0.75, TOP - 0.55, 0], 0.6);
    motBox(T, scene, [K, 0.03, 0.06], new T.MeshBasicMaterial({ color: 0xffffff }), [X0 + K / 2 + 0.6, TOP + 0.02, 1]);
    camera.position.set(-0.8, 4.2, 13.4);
    S.orbit.target.set(-0.8, 3.4, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = Math.PI * 0.6;
    life4Lift(S);
    const mass = () => CART + cfg.load,
      speedUp = () => (cfg.bag * MECH_G) / (mass() + cfg.bag), // the bag's weight has to move the cart and the bag
      grams = (kg) => `${Math.round(kg * 1000)} g`;
    const go = () => {
      x = v = t = 0;
      done = false;
      before = last;
      blocks.forEach((b, i) => (b.visible = cfg.load > i * 0.2 + 0.01));
      bag.scale.setScalar(0.42 * Math.cbrt(cfg.bag / 0.1));
      S.say(
        `A ${grams(cfg.bag)} bag of water pulls a ${grams(mass())} cart by a thread. Time it over 1 m, then change one thing only. (A model: no friction.)`,
      );
    };
    const finished = () => {
      const a = speedUp(),
        alone = Math.sqrt(2 / MECH_G),
        was = last;
      last = { t, bag: cfg.bag, load: cfg.load };
      let why = "";
      if (was && was.bag !== cfg.bag && was.load === cfg.load)
        why = ` ${cfg.bag > was.bag ? "A bigger pull changes the speed faster." : "A smaller pull changes the speed more slowly."}`;
      else if (was && was.load !== cfg.load && was.bag === cfg.bag)
        why = ` ${cfg.load > was.load ? "The same pull on more mass changes the speed more slowly." : "The same pull on less mass changes the speed faster."}`;
      S.say(
        `Crossed 1 m in ${t.toFixed(2)} s${was ? ` (before: ${was.t.toFixed(2)} s)` : ""}.${why} Dropped alone, the bag would fall 1 m in ${alone.toFixed(2)} s.${numbers ? ` Speed grows ${motNum(a)} m/s every second.` : ""}`,
      );
    };
    const step = (dt) => {
      if (done) return;
      v += speedUp() * dt;
      x += v * dt;
      t += dt;
      if (x >= 1) {
        t -= (x - 1) / v; // the moment it crossed the line, inside this step
        x = 1;
        done = true;
        finished();
      }
    };
    const draw = () => {
      const cx = X0 + x * K,
        by = TOP - 0.2 - x * K,
        force = mass() * speedUp(); // the pull of the thread on the cart, in newtons
      cart.position.set(cx, TOP, 0);
      bag.position.set(2.22, by - bag.scale.x, 0);
      thread1.set(cx + 0.6, TOP + 0.5, 2, TOP + 0.52);
      thread2.set(2.22, TOP + 0.3, 2.22, by);
      pull.set(cx + 0.6, TOP + 1.25, 0, done ? 0 : force * 1.1, 0, 0);
      pullName.position.set(cx + 0.9, TOP + 1.65, 0);
      pullName.visible = !done;
      pullName.userData.set(numbers ? `Pull: ${motNum(force, 2)} N` : "Pull");
      cartName.position.set(cx - 0.1, TOP + 0.95, 0);
      cartName.userData.set(cfg.load > 0 ? "Cart and load" : "Cart");
      bagName.position.set(3.6, by - bag.scale.x, 0);
      timeName.userData.set(`Time: ${t.toFixed(2)} s`);
      lastName.visible = !!before;
      if (before) lastName.userData.set(`Last time: ${before.t.toFixed(2)} s`);
    };
    const set = (key) => (val) => {
      cfg[key] = val / 1000;
      if (started) go();
    };
    S.slider("Water in the bag", [50, 400, 100, 50], " g", set("bag"));
    S.slider("Load on the cart", [0, 800, 0, 200], " g", set("load"));
    S.buttons([["Let go again", go]]);
    S.toggle("Slow motion", false, (on) => (slow = on));
    S.toggle("Show the numbers", false, (on) => (numbers = on));
    started = true;
    go();
    motClock(S, (dt) => step(slow ? dt / 4 : dt), draw);
  },
};

/* ---------- Momentum ---------- */

// two things meet head on, on a line: their speeds after the hit. Total momentum (m × v) is kept whatever the
// bounciness; bounciness is the speed of moving apart divided by the speed of coming together (0 sticks, 1 is a
// perfect bounce)
const motHit = (m1, v1, m2, v2, bounce) => {
  const total = m1 * v1 + m2 * v2,
    closing = v1 - v2;
  return [(total - m2 * bounce * closing) / (m1 + m2), (total + m1 * bounce * closing) / (m1 + m2)];
};
// a cart on four wheels that carries one block for each kilogram
const motCart = (S, color) => {
  const T = S.T,
    g = new T.Group(),
    dark = new T.MeshBasicMaterial({ color: 0x1d1d1d });
  motBox(T, g, [1.3, 0.2, 0.9], simMat(T, color, 0.8), [0, 0.32, 0]);
  for (const [wx, wz] of [
    [-0.42, 0.5],
    [0.42, 0.5],
    [-0.42, -0.5],
    [0.42, -0.5],
  ]) {
    const w = new T.Mesh(new T.CylinderGeometry(0.17, 0.17, 0.1, 16), dark);
    w.rotation.x = Math.PI / 2;
    w.position.set(wx, 0.17, wz);
    g.add(w);
  }
  const blocks = [0, 1, 2, 3, 4].map((i) =>
    motBox(T, g, [0.52, 0.3, 0.6], simMat(T, 0xe9e2d0, 0.8), [
      i === 4 ? 0 : i % 2 ? 0.3 : -0.3,
      0.58 + (i > 3 ? 0.64 : i > 1 ? 0.32 : 0),
      0,
    ]),
  );
  S.scene.add(g);
  return { g, load: (kg) => blocks.forEach((b, i) => (b.visible = i < kg)) };
};
SIMS["collision-lab"] = {
  title: "Two carts collide",
  run(S) {
    const { camera } = S,
      HALF = 0.65, // half the length of a cart
      cfg = { mA: 2, vA: 3, mB: 1, vB: 0, bounce: 0 };
    let a, // the blue cart: { x, v }
      b,
      t,
      hitAt,
      over,
      energy = false,
      started = false;
    motRoom(S, 0x23345c, 0x55606e);
    motBox(S.T, S.scene, [30, 0.06, 1.3], simMat(S.T, 0x2b2f3a, 0.8), [0, 0.03, 0]);
    const blue = motCart(S, 0x2f7fbf),
      red = motCart(S, 0xd6402b),
      arrowA = simArrow(S, 0x7cc4ff, 0.08),
      arrowB = simArrow(S, 0xff9a8a, 0.08),
      nameA = life4Name(S, "Blue cart 5 kg, -3.5 m/s", [0, 0, 0.6], 0.6),
      nameB = life4Name(S, "Red cart 5 kg, -3 m/s", [0, 0, 0.6], 0.6),
      pushA = life4Name(S, "Blue momentum: -17.5", [0, 0, 0.6], 0.6),
      pushB = life4Name(S, "Red momentum: -15", [0, 0, 0.6], 0.6);
    life4Name(S, "Track", [-5.4, 0.3, 1.2], 0.6);
    camera.position.set(0, 2.8, 9.4);
    S.orbit.target.set(0, 2, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    life4Lift(S);
    const mom = (m, v) => m * v,
      move = (m, v) => 0.5 * m * v * v,
      plus = (v) => (v < 0 ? `(${motNum(v)})` : motNum(v)),
      before = () => mom(cfg.mA, cfg.vA) + mom(cfg.mB, cfg.vB);
    const go = () => {
      a = { x: -3.6, v: cfg.vA };
      b = { x: 0.4, v: cfg.vB };
      t = 0;
      hitAt = null;
      over = false;
      blue.load(cfg.mA);
      red.load(cfg.mB);
      S.say(
        `Momentum is mass × speed; right is plus, left is minus. Blue: ${cfg.mA} × ${motNum(cfg.vA)} = ${motNum(mom(cfg.mA, cfg.vA))}. Red: ${cfg.mB} × ${plus(cfg.vB)} = ${motNum(mom(cfg.mB, cfg.vB))}. Watch the total.`,
      );
    };
    const result = () => {
      const now = mom(cfg.mA, a.v) + mom(cfg.mB, b.v),
        lost = move(cfg.mA, cfg.vA) + move(cfg.mB, cfg.vB) - move(cfg.mA, a.v) - move(cfg.mB, b.v),
        how =
          cfg.bounce === 0
            ? "The carts stuck together."
            : cfg.bounce === 1
              ? "A perfect bounce (no real bounce is quite perfect)."
              : "The carts bounced apart, but more slowly than they came together.";
      S.say(
        `${how} Total momentum before: ${motNum(before())}, after: ${motNum(now)}. The same: what one cart lost, the other gained.${
          energy
            ? lost > 0.05
              ? ` Movement energy lost: ${motNum(lost)}, turned to heat and sound.`
              : " Movement energy was kept too: a perfect bounce."
            : ""
        }`,
      );
    };
    const step = (dt) => {
      if (over) return;
      t += dt;
      a.x += a.v * dt;
      b.x += b.v * dt;
      if (hitAt === null && b.x - a.x <= 2 * HALF && a.v > b.v) {
        [a.v, b.v] = motHit(cfg.mA, a.v, cfg.mB, b.v, cfg.bounce);
        hitAt = t;
        result();
      }
      if (hitAt !== null ? t > hitAt + 2 || Math.abs(a.x) > 3.5 || Math.abs(b.x) > 3.5 : t > 4 || b.x > 5 || a.x < -5) {
        over = true;
        if (hitAt === null)
          S.say("The carts never met, so nothing changed. Make red slower, or send it left (a minus speed).");
      }
    };
    const draw = () => {
      const pA = mom(cfg.mA, a.v),
        pB = mom(cfg.mB, b.v);
      [
        [blue, a, cfg.mA, arrowA, nameA, pushA, pA, "Blue", -1.2],
        [red, b, cfg.mB, arrowB, nameB, pushB, pB, "Red", 1.2],
      ].forEach(([cart, c, m, arrow, name, push, p, who, side]) => {
        const top = m > 4 ? 2 : m > 2 ? 1.7 : 1.4;
        cart.g.position.x = c.x;
        arrow.set(c.x - p * 0.06, top + 0.1, 0, p * 0.12, 0, 0);
        push.position.set(c.x + side * 1.5, top + 0.75, 0.6);
        push.userData.set(`${who} momentum: ${motNum(p)}`);
        name.position.set(Math.max(-3, Math.min(3, c.x)), cart === red ? -0.3 : top + 1.5, cart === red ? 1.4 : 0.6); // red's name below the track, so the two never overlap
        name.userData.set(`${who} cart ${m} kg, ${motNum(c.v)} m/s`);
      });
    };
    const set = (key) => (v) => {
      cfg[key] = v;
      if (started) go();
    };
    S.slider("Blue cart: mass", [1, 5, 2, 1], " kg", set("mA"));
    S.slider("Blue cart: speed", [0.5, 4, 3, 0.5], " m/s", set("vA"));
    S.slider("Red cart: mass", [1, 5, 1, 1], " kg", set("mB"));
    S.slider("Red cart: speed (minus is leftwards)", [-3, 3, 0, 0.5], " m/s", set("vB"));
    S.slider("Bounciness (0 sticks, 1 bounces fully)", [0, 1, 0, 0.1], "", set("bounce"));
    S.buttons([["Go again", go]]);
    S.toggle("Show the energy too", false, (on) => (energy = on));
    started = true;
    go();
    motClock(S, step, draw);
  },
};

// a flat round disc lying on a board, at height y
const motDisc = (S, r, color, y) => {
  const m = new S.T.Mesh(new S.T.CylinderGeometry(r, r, 0.12, 32), simMat(S.T, color, 0.5));
  m.position.y = y;
  S.scene.add(m);
  return m;
};
SIMS["carrom-corner"] = {
  title: "A glancing hit on the carrom board",
  run(S) {
    const { T, scene, camera } = S,
      B = 2.5, // half the board
      BX = 1.1, // the board sits a little to the right, to leave room for the arrow sum on the left
      RC = 0.3, // the coin
      SPEED = 3.2,
      SLIDE = 1.1, // how fast the powdered board slows a sliding disc
      cfg = { aim: 0.5, mass: 1 };
    let s, // the striker { x, y, vx, vy, m, r }
      c, // the coin
      hit, // what was true at the hit: momentum before, and after for each
      still,
      started = false;
    S.ambient.intensity = 1.5;
    motBox(T, scene, [2 * B + 0.5, 0.2, 2 * B + 0.5], simMat(T, 0x4a2c17, 0.8), [BX, -0.11, 0]);
    motBox(T, scene, [2 * B, 0.05, 2 * B], simMat(T, 0xe3c088, 0.6), [BX, 0.0, 0]);
    for (const [px, pz] of [
      [-1, -1],
      [1, -1],
      [-1, 1],
      [1, 1],
    ]) {
      const pocket = new T.Mesh(new T.CircleGeometry(0.3, 24), new T.MeshBasicMaterial({ color: 0x1a120c }));
      pocket.rotation.x = -Math.PI / 2;
      pocket.position.set(BX + px * (B - 0.3), 0.03, pz * (B - 0.3));
      scene.add(pocket);
    }
    const striker = motDisc(S, 1, 0xf2f2f2, 0.09),
      coin = motDisc(S, RC, 0x1f1f1f, 0.09),
      trailS = motTrail(S, 0xffffff),
      trailC = motTrail(S, 0x202020),
      sum = [0xffffff, 0x5fb4e8, 0xffb000].map((col) => simArrow(S, col, 0.06)),
      angle = life4Name(S, "Angle: 90°", [0, 0.5, 0], 0.6);
    life4Name(S, "Before (white)", [-3, 0.3, 1.8], 0.6);
    life4Name(S, "Carrom board", [-2.4, 0.3, -1.9], 0.6);
    life4Name(S, "Pocket", [BX + B - 1.0, 0.3, -B + 0.8], 0.6);
    const sumNames = ["Striker after", "Coin after"].map((n) => life4Name(S, n, [0, 0, 0], 0.6)),
      nameS = life4Name(S, "Striker", [0, 0, 0], 0.6),
      nameC = life4Name(S, "Coin", [0, 0, 0], 0.6);
    camera.position.set(-0.2, 11.4, 1.3);
    S.orbit.target.set(-0.2, 0, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.45;
    life4Lift(S);
    const flick = () => {
      const r = RC * Math.cbrt(cfg.mass) * 1.15;
      s = { x: cfg.aim * (r + RC), y: -1.9, vx: 0, vy: SPEED, m: cfg.mass, r };
      c = { x: 0, y: 0.2, vx: 0, vy: 0, m: 1, r: RC };
      hit = null;
      still = false;
      striker.scale.set(r, 1, r);
      trailS.clear();
      trailC.clear();
      angle.visible = false;
      sum.forEach((a) => (a.g.visible = false));
      sumNames.forEach((n) => (n.visible = false));
      S.say(
        `The white striker (${cfg.mass > 1 ? `${motNum(cfg.mass)} times as heavy as` : "as heavy as"} the coin) is flicked up the board to hit the black coin ${cfg.aim === 0 ? "in the middle" : "on one side"}. Which way will each go?`,
      );
    };
    const explain = () => {
      const deg = Math.round((Math.acos(hit.cos) * 180) / Math.PI),
        apart = hit.stopped
          ? "The striker hit the coin in the middle, stopped dead, and gave it all its momentum."
          : cfg.mass === 1
            ? `They flew apart at a right angle (${deg}°): equal weights, perfect bounce.`
            : `The striker is heavier, so it ploughs on: ${deg}° between them, less than a right angle.`;
      S.say(`${apart} Blue arrow + orange arrow = white arrow: momentum is kept. (A model; discs drawn big.)`);
    };
    const slide = (d, dt) => {
      const v = Math.hypot(d.vx, d.vy);
      if (!v) return;
      const k = Math.max(0, v - SLIDE * dt) / v; // the board's rubbing takes speed away, never direction
      d.vx *= k;
      d.vy *= k;
      d.x += d.vx * dt;
      d.y += d.vy * dt;
      for (const [p, q] of [
        ["x", "vx"],
        ["y", "vy"],
      ])
        if (Math.abs(d[p]) > B - d.r) {
          d[p] = Math.sign(d[p]) * (B - d.r);
          d[q] *= -0.6; // the cushion takes some of the motion
        }
    };
    const step = (dt) => {
      if (still) return;
      slide(s, dt);
      slide(c, dt);
      const dx = c.x - s.x,
        dy = c.y - s.y,
        gap = Math.hypot(dx, dy),
        nx = dx / gap,
        ny = dy / gap,
        closing = (s.vx - c.vx) * nx + (s.vy - c.vy) * ny;
      if (gap <= s.r + c.r && closing > 0) {
        // a perfect bounce of two smooth discs: they push each other only along the line joining their centres
        const push = (2 * closing) / (1 / s.m + 1 / c.m),
          was = [s.m * s.vx + c.m * c.vx, s.m * s.vy + c.m * c.vy];
        s.vx -= (push / s.m) * nx;
        s.vy -= (push / s.m) * ny;
        c.vx += (push / c.m) * nx;
        c.vy += (push / c.m) * ny;
        if (!hit) {
          const vs = Math.hypot(s.vx, s.vy),
            vc = Math.hypot(c.vx, c.vy);
          hit = {
            was,
            s: [s.m * s.vx, s.m * s.vy],
            c: [c.m * c.vx, c.m * c.vy],
            at: [(s.x + c.x) / 2, (s.y + c.y) / 2],
            stopped: vs < 0.02,
            cos: vs < 0.02 ? 0 : (s.vx * c.vx + s.vy * c.vy) / (vs * vc),
          };
          // the sum of arrows: before (white), and from the same start the striker (blue) then the coin (orange), tip to tail
          const k = 1.9 / Math.hypot(...was),
            [x0, z0] = [-3, 1.2],
            mid = [x0 + (hit.s[0] * k) / 2, z0 - (hit.s[1] * k) / 2],
            end = [x0 + hit.s[0] * k + (hit.c[0] * k) / 2, z0 - hit.s[1] * k - (hit.c[1] * k) / 2],
            side = Math.sign(hit.s[0]) || 1; // names go on the outside of the triangle
          sum[0].set(x0 - side * 0.1, 0.1, z0, was[0] * k, 0, -was[1] * k);
          sum[1].set(x0, 0.1, z0, hit.s[0] * k, 0, -hit.s[1] * k);
          sum[2].set(x0 + hit.s[0] * k, 0.1, z0 - hit.s[1] * k, hit.c[0] * k, 0, -hit.c[1] * k);
          sumNames[0].position.set(mid[0] + side * 0.5, 0.3, mid[1] + 0.2);
          sumNames[1].position.set(end[0] + side * 0.45, 0.3, end[1] - 0.15);
          sumNames[0].visible = !hit.stopped;
          sumNames[1].visible = true;
          if (!hit.stopped) {
            angle.position.set(BX + hit.at[0], 0.5, -hit.at[1] - 0.65);
            angle.userData.set(`Angle: ${Math.round((Math.acos(hit.cos) * 180) / Math.PI)}°`);
          }
          angle.visible = !hit.stopped;
          explain();
        }
      }
      if (hit && !s.vx && !s.vy && !c.vx && !c.vy) still = true;
      if (!hit && !s.vx && !s.vy) still = true;
    };
    let drawn = 0;
    const draw = () => {
      striker.position.set(BX + s.x, 0.09, -s.y);
      coin.position.set(BX + c.x, 0.09, -c.y);
      nameS.position.set(BX + s.x, 0.5, -s.y + 0.6);
      nameC.position.set(BX + c.x, 0.5, -c.y - 0.6);
      if (!still && drawn++ % 2 === 0) {
        trailS.add(BX + s.x, 0.06, -s.y);
        trailC.add(BX + c.x, 0.06, -c.y);
      }
    };
    const set = (key) => (v) => {
      cfg[key] = v;
      if (started) flick();
    };
    S.slider("Aim: middle of the coin, or to one side", [-0.9, 0.9, 0.5, 0.1], "", set("aim"));
    S.slider("Striker's weight (coins)", [1, 3, 1, 0.5], "", set("mass"));
    S.buttons([["Flick again", flick]]);
    started = true;
    flick();
    motClock(S, step, draw);
  },
};

/* ---------- Spinning ---------- */

// A top whose tip stays on one spot (the "heavy symmetric top" of mechanics). Its state: th the lean from upright and
// thd how fast the lean changes; ph where the lean points round the compass and phd how fast that circles
// (precession); w the spin about its own axis; psi how far it has turned about that axis. p holds i3 and i1 (how hard
// the top is to turn about its axis, and to tip about its tip), mgl (weight × height of its middle) and rub (the
// turning force of friction at the tip, which only slows the spin). These are Euler's equations for the top.
const motTopRates = (s, p) => {
  const sin = Math.max(Math.sin(s.th), 0.01),
    cos = Math.cos(s.th),
    k = (p.i3 / p.i1) * s.w;
  return {
    th: s.thd,
    thd: s.phd * s.phd * sin * cos - k * s.phd * sin + (p.mgl / p.i1) * sin,
    ph: s.phd,
    phd: (k * s.thd - 2 * s.phd * s.thd * cos) / sin,
    w: s.w > 0 ? -p.rub / p.i3 : 0,
    psi: s.w - s.phd * cos,
  };
};
// one step of time for the top, by the fourth-order Runge-Kutta rule (four looks at the rates, blended)
const motTopStep = (s, p, dt) => {
  const keys = ["th", "thd", "ph", "phd", "w", "psi"],
    at = (r, h) => Object.fromEntries(keys.map((k) => [k, s[k] + r[k] * h])),
    r1 = motTopRates(s, p),
    r2 = motTopRates(at(r1, dt / 2), p),
    r3 = motTopRates(at(r2, dt / 2), p),
    r4 = motTopRates(at(r3, dt), p);
  for (const k of keys) s[k] += ((r1[k] + 2 * r2[k] + 2 * r3[k] + r4[k]) * dt) / 6;
  s.w = Math.max(0, s.w);
};
// the top of this scene: a 30 g wooden disc of radius 4 cm, 3 cm above the tip, with four coins (20 g in all) that
// slide between the middle (0) and the edge (1)
const motTopBuild = (edge, rub) => {
  const r = 0.004 + 0.034 * edge,
    i3 = 0.5 * 0.03 * 0.04 ** 2 + 0.02 * r * r;
  return { i3, i1: i3 / 2 + 0.05 * 0.03 ** 2, mgl: 0.05 * MECH_G * 0.03, rub };
};
const MOT_TOP_FLOORS = [
  { name: "Steel plate", on: "a smooth steel plate", rub: 0.00007, color: 0xaab4c0 },
  { name: "Floor", on: "the floor", rub: 0.00015, color: 0xb08d63 },
  { name: "Towel", on: "a towel", rub: 0.002, color: 0x3f7fbf },
];
const MOT_TOP_LEAN = 0.14; // the lean it is let go with (8°)
const MOT_TOP_DOWN = Math.atan(1.5 / 2); // the lean at which the rim of the disc touches the floor
SIMS["spinning-top"] = {
  title: "Why a spinning top stays up",
  run(S) {
    const { T, scene, camera } = S,
      cfg = { spin: 20, edge: 1, floor: 1 };
    let s,
      p,
      t,
      fell,
      steps,
      last = null,
      started = false;
    motRoom(S, 0x23345c, 0x4a4f5c);
    const patch = new T.Mesh(new T.CylinderGeometry(4.6, 4.6, 0.08, 48), simMat(T, 0xb08d63, 0.7));
    patch.position.y = 0.04;
    scene.add(patch);
    // the top: its tip is at the middle of the patch, and its axis is the group's y
    const top = new T.Group(),
      wood = simMat(T, 0xc0392b, 0.5),
      tipCone = new T.Mesh(new T.ConeGeometry(0.5, 1.2, 20), simMat(T, 0x8a929c, 0.3)),
      disc = new T.Mesh(new T.CylinderGeometry(2, 2, 0.3, 40), wood),
      stem = new T.Mesh(new T.CylinderGeometry(0.13, 0.13, 2.2, 12), simMat(T, 0xe9e2d0, 0.8)),
      coins = [0, 1, 2, 3].map(() => new T.Mesh(new T.CylinderGeometry(0.3, 0.3, 0.14, 20), simMat(T, 0xf4c542, 0.3)));
    tipCone.rotation.x = Math.PI;
    tipCone.position.y = 0.6;
    disc.position.y = 1.5;
    stem.position.y = 2.3;
    motBox(T, top, [3.9, 0.05, 0.22], simMat(T, 0xffffff, 0.8), [0, 1.66, 0]); // a white stripe, so the spin can be seen
    top.add(tipCone, disc, stem, ...coins);
    top.position.y = 0.08;
    scene.add(top);
    const axis = simArrow(S, 0xffe14d, 0.07),
      axisName = life4Name(S, "Axis (yellow arrow)", [0, 0, 0], 0.6),
      pathName = life4Name(S, "Path of the axis", [0, 0, 0], 0.6),
      spinName = life4Name(S, "Spin: 20 turns a second", [-4.6, 4.1, 0], 0.6),
      timeName = life4Name(S, "Standing: 0.0 s", [-4.6, 3.3, 0], 0.6),
      // names that ride on the top: how far up the axis each sits, and how far to the side (they stay on their side as
      // the top circles)
      onTop = [
        ["Tip", 0.2, 1.3],
        ["Wooden disc", 1.2, 3.4],
        ["Coins", 1.9, -3.4],
        ["White stripe", 2.6, 3.0],
      ].map(([name, up, side]) => ({ tag: life4Name(S, name, [0, 0, 0], 0.55), up, side })),
      floorName = life4Name(S, "Steel plate", [3.6, 0.4, 1.0], 0.6),
      path = motTrail(S, 0xffffff),
      qTilt = new T.Quaternion(),
      qTurn = new T.Quaternion(),
      Y = new T.Vector3(0, 1, 0),
      Z = new T.Vector3(0, 0, 1);
    camera.position.set(0, 6.8, 14.2);
    S.orbit.target.set(0, 2.8, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 20;
    S.orbit.maxPolarAngle = Math.PI * 0.5;
    life4Lift(S);
    const floorNow = () => MOT_TOP_FLOORS[cfg.floor];
    const launch = () => {
      p = motTopBuild(cfg.edge, floorNow().rub);
      s = { th: MOT_TOP_LEAN, thd: 0, ph: 0, phd: 0, w: cfg.spin * 2 * Math.PI, psi: 0 };
      t = steps = 0;
      fell = false;
      path.clear();
      patch.material.color.set(floorNow().color);
      floorName.userData.set(floorNow().name);
      coins.forEach((c, i) => {
        const r = (0.004 + 0.034 * cfg.edge) * 50 - 0.05;
        c.position.set(
          Math.cos((i * Math.PI) / 2) * r,
          1.72 + (cfg.edge < 0.15 ? i * 0.15 : 0),
          Math.sin((i * Math.PI) / 2) * r,
        );
      });
      S.say(
        cfg.spin
          ? `Spinning ${cfg.spin} times a second on ${floorNow().on}. Gravity pulls it over, but fast spin turns that into a slow circle (the white path). Friction at the tip slowly uses up the spin.`
          : "No spin: gravity pulls the leaning top over, and nothing stops the fall.",
      );
    };
    const fallen = () => {
      const was = last;
      last = { t, key: `${cfg.spin}|${cfg.edge}|${cfg.floor}` };
      S.say(
        cfg.spin
          ? `Stood ${motNum(t)} s${was && was.key !== last.key ? ` (last time: ${motNum(was.t)} s)` : ""}. As the spin slowed, gravity won. ${cfg.edge > 0.66 ? "Coins at the edge keep more spin." : "Coins at the edge would keep more spin."} (A model: tip fixed; stripe drawn slow.)`
          : `It fell in ${motNum(t)} s: a top that is not spinning cannot stand on its point. Give it some spin.`,
      );
    };
    const step = (dt) => {
      if (fell) return;
      motTopStep(s, p, dt / 2);
      motTopStep(s, p, dt / 2);
      t += dt;
      if (steps++ % 3 === 0) {
        // where the top of the axis is now: sin(lean) out from the middle, round by ph, and cos(lean) up
        const out = Math.sin(s.th) * 5.1;
        path.add(out * Math.cos(s.ph), 0.08 + Math.cos(s.th) * 5.1, -out * Math.sin(s.ph));
      }
      if (s.th >= MOT_TOP_DOWN) {
        s.th = MOT_TOP_DOWN;
        s.w = 0;
        fell = true;
        fallen();
      }
    };
    const draw = () => {
      qTurn.setFromAxisAngle(Y, s.ph);
      qTilt.setFromAxisAngle(Z, -s.th);
      top.quaternion
        .copy(qTurn)
        .multiply(qTilt)
        .multiply(qTurn.clone().setFromAxisAngle(Y, s.psi / 8));
      const a = Y.clone().applyQuaternion(top.quaternion);
      axis.set(a.x * 3.4, 0.08 + a.y * 3.4, a.z * 3.4, a.x * 1.7, a.y * 1.7, a.z * 1.7);
      axisName.position.set(a.x * 4.3 + 1.6, a.y * 4.3 + 0.2, a.z * 4.3); // beside the arrow
      const out = Math.sin(s.th) * 5.1;
      pathName.position.set(-out * Math.cos(s.ph), 0.7 + Math.cos(s.th) * 5.1, out * Math.sin(s.ph));
      spinName.userData.set(`Spin: ${motNum(s.w / (2 * Math.PI), s.w < 30 ? 1 : 0)} turns a second`);
      timeName.userData.set(`${fell ? "Stood" : "Standing"}: ${motNum(t)} s`);
      onTop.forEach(({ tag, up, side }) => tag.position.set(a.x * up + side, 0.08 + a.y * up, a.z * up));
    };
    const set = (key) => (v) => {
      cfg[key] = v;
      if (started) launch();
    };
    S.slider("Spin (turns each second)", [0, 30, 20, 1], "", set("spin"));
    S.slider("Coins: middle (0) to edge (1)", [0, 1, 1, 0.1], "", set("edge"));
    S.buttons(MOT_TOP_FLOORS.map((f, i) => [f.name, () => set("floor")(i)]));
    S.buttons([["Spin it again", launch]]);
    started = true;
    launch();
    motClock(S, step, draw);
  },
};

SIMS["spin-stool"] = {
  title: "The spin stool: pull in and speed up",
  run(S) {
    const { T, scene, camera } = S,
      BODY = 2.2, // how hard the child and the stool are to turn, in kg m²
      WEIGHT = 3, // each weight, in kilograms
      spread = (r) => BODY + 2 * WEIGHT * r * r; // how hard everything is to turn with the weights r metres out
    let reach = 0.85,
      amount = spread(0.85) * 2 * Math.PI * 0.4, // the amount of spin (angular momentum): it changes only with a push
      turned = 0,
      numbers = false,
      started = false;
    motRoom(S, 0x2b3a5e, 0x6b5a4a);
    const all = new T.Group(),
      who = new T.Group(),
      steel = simMat(T, 0x8a929c, 0.4),
      skin = simMat(T, 0xb9764a, 0.8),
      shirt = simMat(T, 0x2a9d8f, 0.8),
      trousers = simMat(T, 0x33415c, 0.8),
      dark = simMat(T, 0x1a1a1a, 0.8),
      add = (geo, mat, x, y, z, parent = who) => {
        const m = new T.Mesh(geo, mat);
        m.position.set(x, y, z);
        parent.add(m);
        return m;
      };
    // the stool: a foot, a pole and a seat that turns
    add(new T.CylinderGeometry(0.28, 0.3, 0.04, 24), steel, 0, 0.02, 0, all);
    add(new T.CylinderGeometry(0.03, 0.03, 0.5, 10), steel, 0, 0.27, 0, all);
    add(new T.CylinderGeometry(0.2, 0.2, 0.06, 24), simMat(T, 0xc0392b, 0.8), 0, 0.53, 0);
    // the child: body, head, hair, eyes, and legs out in front
    add(new T.CapsuleGeometry(0.14, 0.32, 4, 12), shirt, 0, 0.86, 0);
    add(new T.SphereGeometry(0.12, 20, 14), skin, 0, 1.3, 0.01);
    add(new T.SphereGeometry(0.128, 20, 14), dark, 0, 1.33, -0.02).scale.set(1, 0.9, 1);
    for (const x of [-0.05, 0.05]) add(new T.SphereGeometry(0.015, 8, 6), dark, x, 1.31, 0.125);
    for (const x of [-0.09, 0.09]) {
      add(new T.CapsuleGeometry(0.055, 0.26, 4, 8), trousers, x, 0.6, 0.2).rotation.x = Math.PI / 2;
      add(new T.CapsuleGeometry(0.05, 0.3, 4, 8), trousers, x, 0.4, 0.38);
    }
    // two arms that reach out sideways, each holding a weight (one orange, one blue, so the turning can be followed)
    const arms = [-1, 1].map((side) => {
      const arm = add(new T.CylinderGeometry(0.04, 0.04, 1, 8), skin, 0, 1.06, 0),
        ball = add(new T.SphereGeometry(0.09, 16, 12), simMat(T, side < 0 ? 0xffb000 : 0x5fb4e8, 0.3), 0, 1.06, 0);
      arm.rotation.z = Math.PI / 2;
      return { arm, ball, side };
    });
    all.add(who);
    all.scale.setScalar(2.4);
    scene.add(all);
    const turnName = life4Name(S, "Turns a second: 0.00", [0, 5.3, 0], 0.7),
      hardName = life4Name(S, "Hard to turn: 0.0", [-2.6, 4.5, 0], 0.55),
      keptName = life4Name(S, "Amount of spin: 0.0 (kept)", [2.6, 4.5, 0], 0.55),
      weightNames = arms.map(({ side }) => life4Name(S, side < 0 ? "Orange weight" : "Blue weight", [0, 0, 0], 0.55)),
      ballAt = new T.Vector3();
    life4Name(S, "Stool", [-1.5, 0.8, 0.6], 0.6);
    life4Name(S, "Child", [-1.4, 3.5, 0], 0.6);
    camera.position.set(0, 3.9, 9.6);
    S.orbit.target.set(0, 2.3, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 15;
    S.orbit.maxPolarAngle = Math.PI * 0.52;
    life4Lift(S);
    const turns = () => amount / spread(reach) / (2 * Math.PI); // turns each second
    const explain = (how) => {
      const n = turns().toFixed(2),
        tail = " (No friction here.)";
      S.say(
        how === "push"
          ? `A push from outside adds spin: now ${n} turns a second. Only a push or brake from outside changes the amount of spin.${tail}`
          : !amount
            ? "The stool is still. Moving the weights cannot start a spin. Press Push."
            : how === "in"
              ? `Weights pulled in: ${n} turns a second, faster. Nobody pushed! The amount of spin is the same, and mass near the axis turns faster.${tail}`
              : how === "out"
                ? `Weights out: ${n} turns a second, slower. The amount of spin is the same, but mass far from the axis is harder to turn.${tail}`
                : `Turning ${n} times a second with the weights far out. Pull them in with the slider and watch the speed.${tail}`,
      );
    };
    const draw = () => {
      who.rotation.y = turned;
      for (const { arm, ball, side } of arms) {
        arm.scale.y = reach - 0.12;
        arm.position.x = (side * (reach + 0.12)) / 2;
        ball.position.x = side * reach;
      }
      turnName.userData.set(`Turns a second: ${turns().toFixed(2)}`);
      hardName.visible = keptName.visible = numbers;
      hardName.userData.set(`Hard to turn: ${motNum(spread(reach))}`);
      keptName.userData.set(`Amount of spin: ${motNum(amount)} (kept)`);
      who.updateMatrixWorld();
      arms.forEach(({ ball }, i) => {
        weightNames[i].position.copy(ball.getWorldPosition(ballAt)).add({ x: 0, y: i ? -1.2 : -0.6, z: 0 });
      });
    };
    S.slider("Weights: pulled in, or held out", [0.25, 0.85, 0.85, 0.05], " m", (v) => {
      const how = v < reach ? "in" : "out";
      reach = v;
      if (started) explain(how);
    });
    S.buttons([
      [
        "Push",
        () => {
          amount += 6;
          explain("push");
        },
      ],
      [
        "Stop",
        () => {
          amount = 0;
          explain("stop");
        },
      ],
    ]);
    S.toggle("Show the numbers", false, (on) => (numbers = on));
    started = true;
    explain("");
    motClock(S, (dt) => (turned += (amount / spread(reach)) * dt), draw);
  },
};

/* ---------- Flight ---------- */

/* The flow of air past a wing, from the sums aeroplane designers used for a hundred years (Joukowski's wing, in a
   stream with no stickiness): the flow round a circle, with just enough swirl added that the air leaves the sharp back
   edge smoothly, is bent into the flow round a wing shape by z = ζ + 1/ζ. The dots are moved in the circle's plane
   (ζ = X + iY) and drawn in the wing's plane. The wing's chord runs from -2 to 2. Speeds are in units of the wind. */
// the circle that becomes the wing: thin and flat, or thicker and curved (its middle moved back and up)
const motWingShape = (curved) => {
  const mx = curved ? -0.1 : -0.04,
    my = curved ? 0.12 : 0;
  return { mx, my, a: Math.hypot(1 - mx, my), lean: Math.atan2(my, 1 - mx) };
};
// the swirl that makes the air leave the back edge smoothly, for a wing tilted by `tilt` radians: lift is this swirl
// times the wind speed times the thickness of the air
const motWingSwirl = (w, tilt) => 4 * Math.PI * w.a * Math.sin(tilt + w.lean);
// the air at a place in the circle's plane: how fast a dot there moves in that plane [0, 1], and its true velocity in
// the wing's plane [2, 3] (wind speed 1, arriving `tilt` above the chord line)
const motWingFlow = (w, cos, sin, swirl, X, Y) => {
  const dx = X - w.mx,
    dy = Y - w.my,
    r2 = dx * dx + dy * dy,
    A = (dx * dx - dy * dy) / (r2 * r2),
    B = (-2 * dx * dy) / (r2 * r2),
    g = swirl / (2 * Math.PI * r2),
    wr = cos - w.a * w.a * (cos * A - sin * B) + g * dy,
    wi = -sin - w.a * w.a * (cos * B + sin * A) + g * dx,
    R4 = (X * X + Y * Y) ** 2,
    dr = 1 - (X * X - Y * Y) / R4,
    di = (2 * X * Y) / R4,
    d2 = Math.max(dr * dr + di * di, 0.03); // the bending is endless at the sharp back edge: keep it finite
  return [wr / d2, -wi / d2, (wr * dr + wi * di) / d2, (wr * di - wi * dr) / d2];
};
// from a place in the wing's plane back to the circle's plane (the root of ζ² - zζ + 1 = 0 that lies outside the circle)
const motWingBack = (w, zx, zy) => {
  const p = zx * zx - zy * zy - 4,
    q = 2 * zx * zy,
    r = Math.hypot(p, q);
  let sr = Math.sqrt((r + p) / 2),
    si = Math.sign(q || 1) * Math.sqrt((r - p) / 2);
  if (sr * zx + si * zy < 0) [sr, si] = [-sr, -si];
  let X = (zx + sr) / 2,
    Y = (zy + si) / 2;
  const d = Math.hypot(X - w.mx, Y - w.my);
  if (d < w.a * 1.01) {
    X = w.mx + ((X - w.mx) / d) * w.a * 1.01;
    Y = w.my + ((Y - w.my) / d) * w.a * 1.01;
  }
  return [X, Y];
};
const MOT_WING_ROWS = 19;
const MOT_WING_COLS = 20;
const MOT_WING_STALL = 15; // the tilt, in degrees, beyond which the air stops following the top of the wing (a rough figure)
SIMS["wing-in-air"] = {
  title: "A wing in the air",
  run(S) {
    const { T, scene, camera } = S,
      N = MOT_WING_ROWS * MOT_WING_COLS,
      X = new Float32Array(N),
      Y = new Float32Array(N),
      live = new Uint8Array(N),
      pos = new Float32Array(N * 3).fill(999),
      col = new Float32Array(N * 3),
      cfg = { tilt: 5, speed: 110, curved: false };
    let w,
      cos,
      sin,
      swirl,
      column,
      owed,
      wingMesh = null,
      numbers = false,
      started = false;
    S.ambient.intensity = 1.6;
    const geo = new T.BufferGeometry();
    geo.setAttribute("position", new T.BufferAttribute(pos, 3));
    geo.setAttribute("color", new T.BufferAttribute(col, 3));
    const dots = new T.Points(geo, new T.PointsMaterial({ size: 0.3, vertexColors: true }));
    dots.frustumCulled = false;
    scene.add(dots);
    const wing = new T.Group(),
      lift = simArrow(S, 0x6fe08a, 0.08),
      weight = simArrow(S, 0xff7b6b, 0.08),
      drag = simArrow(S, 0xffd23f, 0.08),
      leaves = simArrow(S, 0xffffff, 0.06),
      wind = simArrow(S, 0xffffff, 0.06),
      liftName = life4Name(S, "Lift: 3300 N", [0, 0, 0.2], 0.6),
      weightName = life4Name(S, "Weight: 3000 N", [0, 0, 0.2], 0.6),
      dragName = life4Name(S, "Drag: 300 N", [0, 0, 0.2], 0.6),
      leavesName = life4Name(S, "Air goes down", [0, 0, 0.2], 0.6),
      low = life4Name(S, "Lower pressure: blue", [-5.0, 1.6, 0.2], 0.6),
      high = life4Name(S, "Higher pressure: orange", [-5.0, -1.6, 0.2], 0.6);
    scene.add(wing);
    wind.set(-5.9, -3.2, 0.2, 1.9, 0, 0);
    dots.material.size = 0.38;
    life4Name(S, "Wind", [-4.4, -2.7, 0.2], 0.6);
    life4Name(S, "Wing", [-1.2, -0.7, 0.2], 0.6);
    life4Name(S, "Air (the dots)", [4.6, 3.6, 0.2], 0.6);
    life4Name(S, "A simple model, slowed down", [-5.2, 3.7, 0.2], 0.6);
    camera.position.set(0, 0, 15.6);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 10;
    S.orbit.maxDistance = 22;
    S.orbit.minAzimuthAngle = -0.7;
    S.orbit.maxAzimuthAngle = 0.7;
    S.orbit.minPolarAngle = Math.PI * 0.3;
    S.orbit.maxPolarAngle = Math.PI * 0.7;
    life4Lift(S);
    const rad = () => (cfg.tilt * Math.PI) / 180,
      // how much of the smooth-flow lift is left: all of it up to the stall, then less and less
      grip = () => 1 - 0.55 * Math.min(1, Math.max(0, cfg.tilt - MOT_WING_STALL) / 8),
      stall = () => Math.min(1, Math.max(0, cfg.tilt - MOT_WING_STALL) / 6),
      // lift as a share of the plane's weight: it grows with the turning of the air and with speed × speed. The
      // weight is chosen so that a flat wing tilted 5° just carries the plane at 110 km/h.
      liftShare = () => ((cfg.speed / 110) ** 2 * Math.sin(rad() + w.lean) * grip()) / Math.sin((5 * Math.PI) / 180),
      dragShare = () => {
        const cl = 2 * Math.PI * Math.sin(rad() + w.lean) * grip();
        return (
          ((cfg.speed / 110) ** 2 * (0.02 + 0.06 * cl * cl + 1.2 * stall() * Math.sin(rad()) ** 2)) /
          (2 * Math.PI * Math.sin((5 * Math.PI) / 180))
        );
      };
    // a place in the picture (wind level, wing tilted) to the wing's own plane and back
    const toWing = (x, y) => [x * cos - y * sin, x * sin + y * cos],
      toPicture = (x, y) => [x * cos + y * sin, -x * sin + y * cos];
    const emit = () => {
      for (let k = 0; k < MOT_WING_ROWS; k++) {
        const i = (column % MOT_WING_COLS) * MOT_WING_ROWS + k;
        [X[i], Y[i]] = motWingBack(w, ...toWing(-6.3, (k - (MOT_WING_ROWS - 1) / 2) * 0.46));
        live[i] = 1;
      }
      column++;
    };
    const step = (dt) => {
      const mess = stall() * 0.035;
      for (let i = 0; i < N; i++) {
        if (!live[i]) continue;
        // midpoint rule: look at the flow here, then at the flow half a step on, and move by that
        const a = motWingFlow(w, cos, sin, swirl, X[i], Y[i]),
          b = motWingFlow(w, cos, sin, swirl, X[i] + (a[0] * dt) / 2, Y[i] + (a[1] * dt) / 2);
        X[i] += b[0] * dt;
        Y[i] += b[1] * dt;
        if (mess) {
          // a stalled wing: the air above and behind the top of the wing tumbles (drawn as jiggling, not worked out)
          const r2 = X[i] * X[i] + Y[i] * Y[i],
            zx = X[i] * (1 + 1 / r2),
            zy = Y[i] * (1 - 1 / r2);
          if (zx > -1.2 && zx < 5 && zy > -0.1 && zy < 0.5 + (zx + 1.2) * 0.5) {
            X[i] += (Math.random() - 0.5) * mess;
            Y[i] += (Math.random() - 0.5) * mess;
          }
        }
        const d = Math.hypot(X[i] - w.mx, Y[i] - w.my);
        if (d < w.a * 1.004) {
          X[i] = w.mx + ((X[i] - w.mx) / d) * w.a * 1.004;
          Y[i] = w.my + ((Y[i] - w.my) / d) * w.a * 1.004;
        }
      }
      owed += dt;
      if (owed >= 0.64) {
        owed -= 0.64;
        emit();
      }
    };
    // set the wing and the flow for the tilt and shape now; dots already in the air stay where they are in the picture
    const setFlow = (keep) => {
      const old = keep
        ? Array.from(X, (x, i) =>
            toPicture(x * (1 + 1 / (x * x + Y[i] * Y[i])), Y[i] * (1 - 1 / (x * x + Y[i] * Y[i]))),
          )
        : null;
      w = motWingShape(cfg.curved);
      cos = Math.cos(rad());
      sin = Math.sin(rad());
      swirl = motWingSwirl(w, rad()) * grip();
      if (old) old.forEach(([px, py], i) => live[i] && ([X[i], Y[i]] = motWingBack(w, ...toWing(px, py))));
      wing.rotation.z = -rad();
    };
    const buildWing = () => {
      const shape = new T.Shape();
      for (let k = 0; k <= 80; k++) {
        const t = (k / 80) * 2 * Math.PI,
          zx = w.mx + w.a * Math.cos(t),
          zy = w.my + w.a * Math.sin(t),
          r2 = zx * zx + zy * zy,
          [x, y] = [zx * (1 + 1 / r2), zy * (1 - 1 / r2)];
        if (k) shape.lineTo(x, y);
        else shape.moveTo(x, y);
      }
      if (wingMesh) {
        wing.remove(wingMesh);
        wingMesh.geometry.dispose();
      }
      wingMesh = new T.Mesh(new T.ExtrudeGeometry(shape, { depth: 3, bevelEnabled: false }), simMat(T, 0xf4a938, 0.4));
      wingMesh.position.z = -3.02;
      wing.add(wingMesh);
    };
    const flying = () => {
      const share = liftShare();
      return share > 1.08
        ? "Lift is now bigger than the weight, so the plane climbs."
        : share < 0.92
          ? "Lift is now smaller than the weight, so the plane sinks."
          : "Lift now matches the weight, so the plane flies level.";
    };
    const explain = (what, was) => {
      const share = liftShare();
      let t;
      if (stall() > 0)
        t = `Tilt ${cfg.tilt}°: too steep. The air cannot follow the top of the wing and breaks into swirls: much less lift, more drag. A stall. ${flying()}`;
      else if (Math.abs(share) < 0.04)
        t =
          "The air is not turned up or down, so the pressure above and below is the same: no lift. Tilt the front of the wing up.";
      else if (share < 0)
        t =
          "The wing's front points down, so it turns the air up and the air pushes the wing down: lift the wrong way.";
      else if (what === "speed")
        t = `At ${cfg.speed} km/h the wing turns ${cfg.speed > was ? "more" : "less"} air each second and throws it down ${cfg.speed > was ? "harder" : "more gently"}. Twice the speed, four times the lift. ${flying()}`;
      else if (what === "curved")
        t = cfg.curved
          ? `A curved wing turns the air down even with no tilt, so it lifts more than a flat one. ${flying()}`
          : `A flat wing lifts too if it is tilted, like a paper plane's wing. ${flying()}`;
      else if (what === "tilt")
        t = `Tilt ${cfg.tilt}°: ${cfg.tilt > was ? "more tilt turns the air further down: more lift." : "less tilt turns the air less: less lift."} Pressure is lower above (blue dots), higher below (orange). ${flying()}`;
      else
        t =
          "The wing turns the air down, so the air pushes the wing up. Pressure is lower above (blue dots) and higher below (orange dots).";
      S.say(t);
    };
    const draw = () => {
      for (let i = 0; i < N; i++) {
        if (!live[i]) continue;
        const r2 = X[i] * X[i] + Y[i] * Y[i],
          [px, py] = toPicture(X[i] * (1 + 1 / r2), Y[i] * (1 - 1 / r2));
        if (px > 6.5) {
          live[i] = 0;
          pos[i * 3 + 1] = 999;
          continue;
        }
        const f = motWingFlow(w, cos, sin, swirl, X[i], Y[i]),
          cp = Math.max(-1, Math.min(1, 1 - f[2] * f[2] - f[3] * f[3])), // Bernoulli: faster air, lower pressure
          k = Math.min(1, Math.abs(cp) * 2.2);
        pos.set([px, py, 0.05], i * 3);
        col.set(cp < 0 ? [1 - 0.75 * k, 1 - 0.4 * k, 1] : [1, 1 - 0.45 * k, 1 - 0.9 * k], i * 3);
      }
      geo.attributes.position.needsUpdate = geo.attributes.color.needsUpdate = true;
      const share = liftShare(),
        up = Math.max(-3.9, Math.min(3.9, share * 1.3)),
        back = Math.min(3.5, dragShare() * 1.3),
        [ex, ey] = toPicture(2, 0), // the back edge of the wing
        out = motWingFlow(w, cos, sin, swirl, ...motWingBack(w, ...toWing(ex + 0.6, ey - 0.1))),
        [ux, uy] = toPicture(out[2], out[3]),
        sp = Math.hypot(ux, uy);
      lift.set(-0.4, 0, 0.2, 0, up, 0);
      liftName.position.set(up < 0 ? -1.1 : up < 3.4 ? -0.4 : 0.5, Math.min(3.7, up + Math.sign(up || 1) * 0.35), 0.2);
      weight.set(0.4, 0, 0.2, 0, -1.3, 0);
      weightName.position.set(0.4, -1.7, 0.2);
      drag.set(ex + 0.2, ey + 0.8, 0.2, back, 0, 0);
      dragName.position.set(ex + 0.7, ey + 1.25, 0.2);
      leaves.set(ex + 0.6, ey - 0.1, 0.2, (ux / sp) * 1.9, (uy / sp) * 1.9, 0);
      leavesName.position.set(ex + 2, ey - 0.6 + Math.min(0, (uy / sp) * 1.9), 0.2);
      leavesName.userData.set(Math.abs(uy / sp) < 0.03 ? "Air goes level" : uy < 0 ? "Air goes down" : "Air goes up");
      low.visible = high.visible = Math.abs(share) > 0.04 && !stall();
      leaves.g.visible = leavesName.visible = !stall(); // in a stall the air behind the wing has no one direction
      low.position.y = share > 0 ? 1.6 : -1.6;
      high.position.y = share > 0 ? -1.6 : 1.6;
      liftName.userData.set(numbers ? `Lift: ${Math.round(share * 300) * 10} N` : "Lift");
      weightName.userData.set(numbers ? "Weight: 3000 N" : "Weight");
      dragName.userData.set(numbers ? `Drag: ${Math.round(dragShare() * 300) * 10} N` : "Drag");
    };
    const change = (key) => (v) => {
      const was = cfg[key];
      cfg[key] = v;
      if (!started) return;
      setFlow(true);
      if (key === "curved") buildWing();
      explain(key, was);
    };
    S.slider("Tilt of the wing", [-5, 25, 5, 1], "°", change("tilt"));
    S.slider("Speed of the air", [40, 180, 110, 10], " km/h", change("speed"));
    S.toggle("Curved wing", false, change("curved"));
    S.toggle("Show the numbers (a small glider)", false, (on) => (numbers = on));
    setFlow(false);
    buildWing();
    column = owed = 0;
    emit();
    for (let i = 0; i < 1300; i++) step(1 / 80); // let the air fill the picture before the child sees it
    started = true;
    explain("");
    motClock(S, (dt) => step(dt * (1.2 + cfg.speed / 60)), draw);
  },
};

/* A paper plane seen from the side, as glider designers work it out: the air's push on the wing depends on the angle
   between the wing and the path (lift across the path, drag along it), and it acts half way along the plane. If the
   balance point is in front of that, the plane steadies itself; the bent-up back edges hold the nose up. Sizes are of an
   A4 paper dart: 28 cm long, 4.5 g of paper and a 1.5 g clip. */
const MOT_PLANE = { len: 0.28, area: 0.017, turn: 0.000038, stall: 0.24 };
// lift and drag numbers of the paper wing at an angle to the air (radians): they grow with the angle up to the stall,
// then the lift falls away and the drag jumps
const motPlaneAir = (angle) => {
  const a = Math.abs(angle),
    st = MOT_PLANE.stall,
    cl =
      a <= st ? 3 * a : (3 * st * (1 - 0.35 * Math.min(1, (a - st) / 0.15)) * Math.max(0, Math.cos(a))) / Math.cos(st),
    cd = 0.04 + 0.35 * cl * cl + (a > st ? 1.2 * (Math.sin(a) ** 2 - Math.sin(st) ** 2) : 0);
  return [Math.sign(angle) * cl, cd];
};
// one step of time for the plane p { x, y, vx, vy, th (nose up), q (how fast the nose turns) }. k is how it was made:
// m its mass, h its balance point as a share of its length from the nose, flap the nose-up push of the bent back edges.
// Gives back the angle to the air and the forces, for the arrows.
const motPlaneStep = (p, k, dt) => {
  const v = Math.hypot(p.vx, p.vy),
    path = Math.atan2(p.vy, p.vx),
    angle = Math.atan2(Math.sin(p.th - path), Math.cos(p.th - path)),
    [cl, cd] = motPlaneAir(angle),
    push = 0.5 * 1.2 * v * v * MOT_PLANE.area, // air of 1.2 kg in each cubic metre
    lift = push * cl,
    drag = push * cd,
    across = cl * Math.cos(angle) + cd * Math.sin(angle),
    turn =
      push * MOT_PLANE.len * (k.flap + across * (k.h - 0.5) - (2.5 * MOT_PLANE.len * p.q) / (2 * Math.max(v, 0.5)));
  p.vx += ((-drag * Math.cos(path) - lift * Math.sin(path)) / k.m) * dt;
  p.vy += ((-drag * Math.sin(path) + lift * Math.cos(path)) / k.m - MECH_G) * dt;
  p.x += p.vx * dt;
  p.y += p.vy * dt;
  p.q += (turn / MOT_PLANE.turn) * dt;
  p.th += p.q * dt;
  return { angle, lift, drag, path };
};
SIMS["paper-plane-lab"] = {
  title: "Paper plane lab",
  run(S) {
    const { T, scene, camera } = S,
      cfg = { clip: 2, flap: 8, throw: 4.5, heavy: false },
      flights = {}; // how each kind of plane flew last time: distance and time
    let p,
      k,
      now, // the angle and forces at this moment
      t,
      landed,
      stalled,
      flipped,
      forces = false,
      started = false,
      steps;
    motRoom(S, 0x2b3a5e, 0x6b5a4a);
    for (let m = 0; m <= 10; m += 2) {
      motBox(T, scene, [0.04, 0.02, 2.4], new T.MeshBasicMaterial({ color: 0xffffff }), [m, 0.01, 0]);
      life4Name(S, `${m} m`, [m, 0.3, 1.5], 0.6);
    }
    // the plane, drawn three times its real size: a flat wing, a keel under it, a clip, and a red mark at the balance point
    const plane = new T.Group(),
      paper = new T.MeshStandardMaterial({ color: 0xffffff, roughness: 0.8, side: T.DoubleSide }),
      sheet = (pts, mat) => {
        const g = new T.BufferGeometry();
        g.setAttribute("position", new T.Float32BufferAttribute(pts, 3));
        g.computeVertexNormals();
        const m = new T.Mesh(g, mat);
        plane.add(m);
        return m;
      };
    sheet([0.42, 0, 0, -0.42, 0, 0.3, -0.42, 0, -0.3], paper);
    sheet(
      [0.42, 0, 0, -0.42, 0, 0, -0.42, -0.13, 0],
      new T.MeshStandardMaterial({ color: 0xbcd7f5, roughness: 0.8, side: T.DoubleSide }),
    );
    const flaps = [-1, 1].map((side) => {
        const f = new T.Group();
        motBox(T, f, [0.12, 0.012, 0.16], simMat(T, 0xffd23f, 0.8), [-0.06, 0, 0]);
        f.position.set(-0.42, 0, side * 0.18);
        plane.add(f);
        return f;
      }),
      clip = motBox(T, plane, [0.09, 0.05, 0.03], simMat(T, 0x9aa3ad, 0.3), [0, -0.035, 0]),
      mark = new T.Mesh(new T.ConeGeometry(0.045, 0.1, 10), new T.MeshBasicMaterial({ color: 0xff3b30 })),
      extra = motBox(T, plane, [0.1, 0.07, 0.05], simMat(T, 0x6b7280, 0.3), [0, -0.06, 0]);
    plane.add(mark);
    scene.add(plane);
    const trails = [motTrail(S, 0xffffff), motTrail(S, 0xffffff)],
      arrows = [0x6fe08a, 0xff7b6b, 0xffd23f].map((c) => simArrow(S, c, 0.04)),
      names = ["Lift", "Weight", "Drag"].map((n) => life4Name(S, n, [0, 0, 0], 0.6)),
      // names that ride beside the plane, one above the other (the plane is too small to name its parts on itself)
      parts = ["Plane: 3× real size", "Clip (grey)", "Bent edges (yellow)", "Balance point (red)"].map((n) =>
        life4Name(S, n, [0, 0, 0], 0.55),
      ),
      ends = [null, null],
      pathNames = ["This flight", "Last flight"].map((n) => life4Name(S, n, [0, 0, 0], 0.55)),
      distName = life4Name(S, "Distance: 10.0 m", [1.6, 6.0, 0], 0.6),
      timeName = life4Name(S, "Time: 0.0 s", [5.1, 6.0, 0], 0.6),
      speedName = life4Name(S, "Speed: 0.0 m/s", [8.6, 6.0, 0], 0.6);
    let cur = 0;
    camera.position.set(5.1, 3.4, 14.6);
    S.orbit.target.set(5.1, 3.0, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = Math.PI * 0.52;
    life4Lift(S);
    const make = () => {
      const at = 0.04 + 0.076 * cfg.clip, // where the clip sits, as a share of the length from the nose
        h = (4.5 * 0.48 + 1.5 * at) / 6; // the balance point of paper and clip together
      k = { m: cfg.heavy ? 0.012 : 0.006, h, flap: 0.004 * cfg.flap };
      clip.position.x = 0.42 - at * 0.84;
      mark.position.set(0.42 - h * 0.84, -0.2, 0);
      extra.position.x = 0.42 - h * 0.84;
      extra.visible = cfg.heavy;
      flaps.forEach((f) => (f.rotation.z = (-cfg.flap * Math.PI) / 180));
    };
    const fly = () => {
      make();
      p = { x: 0.2, y: 2, vx: cfg.throw, vy: 0, th: 0.05, q: 0 }; // thrown level from 2 m up
      now = { angle: 0.05, lift: 0, drag: 0, path: 0 };
      t = steps = 0;
      landed = stalled = flipped = false;
      trails[cur].line.material.opacity = 0.3; // the last flight stays as a faint line, to compare
      cur = 1 - cur;
      trails[cur].clear();
      ends[cur] = null;
      trails[cur].line.material.opacity = 0.95;
      S.say(
        "Your throw gives a short push. Then the plane glides: weight pulls down, lift holds up, drag slows it. The red mark is the balance point; it moves with the clip.",
      );
    };
    const report = (out) => {
      const far = motNum(p.x),
        secs = motNum(t),
        key = `${cfg.clip}|${cfg.flap}|${cfg.throw}|`,
        other = flights[key + !cfg.heavy], // the same plane and throw with the other weight, if it has flown
        tale = flipped
          ? "The balance point was too far back, so the nose tumbled. Slide the clip towards the nose."
          : stalled
            ? "It swooped up, lost speed and stalled: nose too light, back edges bent too much, or throw too hard."
            : -p.vy > 0.45 * p.vx
              ? "It dived: nothing held the nose up. Bend the back edges up more, or slide the clip back."
              : "A steady glide: the plane sinks a little all the time, and that keeps it moving forward.",
        weighty = other
          ? ` The ${cfg.heavy ? "light" : "heavy"} plane went ${motNum(other.x)} m in ${motNum(other.t)} s.`
          : "";
      flights[key + cfg.heavy] = { x: p.x, t };
      S.say(`${out ? `Flew out of the picture after ${secs} s.` : `Flew ${far} m in ${secs} s.`} ${tale}${weighty}`);
    };
    const step = (dt) => {
      if (landed) return;
      now = motPlaneStep(p, k, dt);
      t += dt;
      if (t > 0.15 && Math.abs(now.angle) > MOT_PLANE.stall + 0.03) stalled = true;
      if (Math.abs(p.th) > 1.7) flipped = true;
      if (steps++ % 4 === 0) {
        trails[cur].add(p.x, p.y, 0);
        ends[cur] = [p.x, p.y];
      }
      if (p.y <= 0.06 || p.x > 10.6 || p.x < -0.6 || t > 12) {
        landed = true;
        report(p.y > 0.06);
      }
    };
    const draw = () => {
      plane.position.set(p.x, Math.max(p.y, 0.06) + 0.1, 0);
      plane.rotation.z = p.th;
      distName.userData.set(`Distance: ${motNum(p.x)} m`);
      timeName.userData.set(`Time: ${motNum(t)} s`);
      speedName.userData.set(`Speed: ${motNum(Math.hypot(p.vx, p.vy))} m/s`);
      parts.forEach((tag, i) => tag.position.set(p.x + 1.7, Math.max(p.y, 0.06) + 0.8 + i * 0.55, 0.4));
      [cur, 1 - cur].forEach((c, i) => {
        pathNames[i].visible = !!ends[c];
        if (ends[c]) pathNames[i].position.set(ends[c][0] + 0.3, ends[c][1] - 0.5, 0.2);
      });
      // the three forces, all to one scale (the light plane's weight is 0.8 long)
      const unit = 0.8 / (0.006 * MECH_G),
        y = p.y + 0.1,
        show = forces && !landed,
        list = [
          [-Math.sin(now.path) * now.lift, Math.cos(now.path) * now.lift],
          [0, -k.m * MECH_G],
          [-Math.cos(now.path) * now.drag, -Math.sin(now.path) * now.drag],
        ];
      list.forEach(([fx, fy], i) => {
        arrows[i].set(p.x, y, 0.35, show ? fx * unit : 0, show ? fy * unit : 0, 0);
        names[i].visible = show && Math.hypot(fx, fy) * unit > 0.25;
        names[i].position.set(p.x + fx * unit + (i === 2 ? -0.3 : 0.45), y + fy * unit, 0.35);
      });
    };
    const set = (key) => (v) => {
      cfg[key] = v;
      if (started) fly();
    };
    S.slider("Clip place (0–10)", [0, 10, 2, 1], "", set("clip"));
    S.slider("Back edges bent up", [0, 15, 8, 1], "°", set("flap"));
    S.slider("Throw", [3, 8, 4.5, 0.5], " m/s", set("throw"));
    S.buttons([["Throw again", fly]]);
    S.toggle("Heavy plane (more clips)", false, set("heavy"));
    S.toggle("Show the forces", false, (on) => (forces = on));
    started = true;
    fly();
    motClock(S, step, draw);
  },
};
