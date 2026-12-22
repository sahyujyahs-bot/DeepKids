/* 3D scenes about the body, food, health and medicine (list: app/content/3d_sims/batch*.md: body.body-parts, body.growing-old,
   body.gut-and-bladder-health, food.*, health.*, genetics.reading-genomes, frontiers.medicine-of-tomorrow). Engine and the
   way a scene is written: 12-sim-engine.js. Helpers from 12-sims-life.js (lifeMat, lifeMesh), 12-sims-body.js (bodyDots,
   bodyTube), 12-sims-00-shared.js (simRandom) and 12-sims-mechanics.js (mechText) are used. */

// a flat board whose picture is drawn in code (a graph, a page of letters): body3Board(S, width, height, [x, y, z]) gives
// { mesh, g (the 2D drawing context), W, H (its size in pixels), done() (call after drawing) }
function body3Board(S, w, h, [x, y, z]) {
  const { T } = S,
    cv = document.createElement("canvas"),
    g = cv.getContext("2d");
  cv.width = 512;
  cv.height = Math.round((512 * h) / w);
  const map = new T.CanvasTexture(cv),
    mesh = new T.Mesh(
      new T.PlaneGeometry(w, h),
      new T.MeshBasicMaterial({ map, transparent: true, side: T.DoubleSide }),
    );
  mesh.position.set(x, y, z);
  S.scene.add(mesh);
  return { mesh, g, W: cv.width, H: cv.height, done: () => (map.needsUpdate = true) };
}
// a slider of time that can also run by itself: "▶ Play" moves it along at `speed` a second and stops at the end. A child
// who asked for less motion gets the slider alone. Gives { set, run(on) }.
function body3Clock(S, label, range, unit, speed, fn) {
  let v = range[2],
    play = false,
    bt = null;
  const sl = S.slider(label, range, unit, (x) => {
      v = x;
      fn(x);
    }),
    run = (on) => {
      play = on && !S.calm;
      if (bt) bt.textContent = play ? "⏸ Pause" : "▶ Play";
      if (play && v >= range[1]) sl.set(range[0]);
    };
  if (!S.calm) {
    [bt] = S.buttons([["▶ Play", () => run(!play)]]);
    S.frame((dt) => {
      if (!play) return;
      if (v + dt * speed >= range[1]) {
        sl.set(range[1]);
        run(false);
      } else sl.set(v + dt * speed);
    });
  }
  return { set: sl.set, run };
}

SIMS["skin-renews"] = {
  title: "Skin that renews itself",
  run(S) {
    const { T, scene, camera } = S,
      TRIP = 40, // days a cell takes from the bottom of the outer skin to flaking off, in this picture
      COLS = 10,
      ROWS = 7,
      cells = new T.InstancedMesh(new T.SphereGeometry(0.27, 12, 8), lifeMat(T, 0xffffff), COLS * ROWS * 2),
      m = new T.Matrix4(),
      at = new T.Vector3(),
      size = new T.Vector3(),
      q = new T.Quaternion(),
      col = new T.Color(),
      YOUNG = new T.Color(0xf07f86),
      DEAD = new T.Color(0xe8dcc0),
      MINE = new T.Color(0xff9a1f),
      dark = lifeMat(T, 0x2a1c14),
      gland = lifeMat(T, 0x7fb6e8),
      coil = [];
    camera.position.set(1.2, 1, 9.6);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 15;
    scene.add(lifeMesh(T, new T.BoxGeometry(6.4, 1.9, 1.5), lifeMat(T, 0xd9737d), [0, -1.45, 0]), cells);
    // a hair: the root is alive, deep in the skin; the hair you see is dead
    scene.add(
      lifeMesh(T, new T.CylinderGeometry(0.06, 0.08, 4.5, 8), dark, [2.6, 0.55, 0.85]),
      lifeMesh(T, new T.SphereGeometry(0.17, 12, 8), dark, [2.6, -1.75, 0.85]),
    );
    // a sweat gland: a coiled tube deep down, with a thin pipe up to a pore
    for (let a = 0; a < 4 * Math.PI; a += 0.5)
      coil.push([1.3 + 0.24 * Math.cos(a), -2.1 + 0.05 * a, 0.95 + 0.12 * Math.sin(a)]);
    coil.push([1.3, -1.2, 0.85], [1.3, 0.4, 0.85], [1.3, 1.85, 0.85]);
    scene.add(bodyTube(T, coil, 0.05, gland));
    S.label("Dead cells", [-3.3, 1.55, 0.9], 0.6);
    S.label("Living cells", [-3.3, 0.5, 0.9], 0.6);
    S.label("New cells", [-3.3, -0.3, 0.9], 0.6);
    S.label("Hair", [2.6, 3.05, 0.85], 0.6);
    S.label("Pore", [1.75, 2.45, 0.85], 0.6);
    S.label("Sweat gland", [1.3, -2.65, 0.95], 0.6);
    const mine = S.label("This cell", [0, 0, 0], 0.55);
    const place = (day) => {
      let i = 0;
      for (let c = 0; c < COLS; c++)
        for (let d = 0; d < 2; d++)
          for (let r = 0; r < ROWS; r++) {
            // u: how far along the trip this cell is (0 just born, 1 flaked off and gone)
            const u = (day / TRIP + r / ROWS + ((c * 7 + d * 3) % 5) / 5 / ROWS) % 1,
              flake = Math.max(0, (u - 0.92) / 0.08),
              follow = c === 6 && d === 1 && r === 0,
              shrink = 1 - flake * 0.6;
            at.set(
              -2.7 + c * 0.6 + flake * 0.5 * (c % 2 ? 1 : -1),
              -0.3 + u * 2.1 + flake * 0.9,
              (d - 0.5) * 0.6 + flake * 0.4,
            );
            size.set((1 + 0.25 * u) * shrink, (1 - 0.6 * u) * shrink, shrink);
            cells.setMatrixAt(i, m.compose(at, q, size));
            cells.setColorAt(i, follow ? MINE : col.copy(YOUNG).lerp(DEAD, Math.min(1, u / 0.6)));
            if (follow) mine.position.set(at.x, at.y + 0.42, 1);
            i++;
          }
      cells.instanceMatrix.needsUpdate = true;
      cells.instanceColor.needsUpdate = true;
      const u = (day / TRIP) % 1;
      S.say(
        (u < 0.12
          ? "Follow the orange cell. A new cell is born at the bottom of the outer skin, when a cell there splits in two."
          : u < 0.55
            ? "Newer cells below push the orange cell upwards. The cell grows flatter and fills with a tough material called keratin."
            : u < 0.92
              ? "Now the cell has died, flat and tough. Layers of dead cells make the wall that keeps water in and germs out."
              : "The cell flakes off, as thousands do every minute. A new one is already on the way up.") +
          " (Cells are drawn far too big. In life the trip takes a month or two.)",
      );
    };
    body3Clock(S, "Days", [0, 80, 14, 0.5], "", 5, place);
  },
};

SIMS["reading-moves-away"] = {
  title: "Why the page moves away",
  run(S) {
    const { T, scene, camera } = S,
      EYE = 2.6, // where the middle of the eye is, along the line of sight
      LENS = 1.6,
      BACK = 3.9,
      white = lifeMat(T, 0xffffff, 0.22, { depthWrite: false }),
      lens = lifeMesh(T, new T.SphereGeometry(0.5, 24, 16), lifeMat(T, 0x9fd8ff, 0.75), [LENS, 0, 0]),
      glass = lifeMesh(T, new T.SphereGeometry(0.62, 24, 16), lifeMat(T, 0xcfeaff, 0.6), [0.55, 0, 0], [0.16, 1, 1]),
      page = new T.Group(),
      blurSpot = lifeMesh(T, new T.SphereGeometry(1, 16, 12), lifeMat(T, 0xffe27a), [BACK - 0.02, 0, 0]),
      rays = new T.LineSegments(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffe27a })),
      pos = new Float32Array(36),
      seen = body3Board(S, 2.7, 1.1, [3.2, 2.6, 0]);
    let age = 60,
      cm = 25,
      specs = false,
      numbers = false;
    camera.position.set(0.5, 1.2, 10.4);
    S.orbit.target.set(0.5, 0.5, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    S.orbit.minAzimuthAngle = -1;
    S.orbit.maxAzimuthAngle = 1;
    rays.geometry.setAttribute("position", new T.BufferAttribute(pos, 3));
    rays.frustumCulled = false;
    // the eye, cut open: a clear ball, the light-catching layer at the back, the coloured ring round the lens
    const retina = new T.Mesh(
        new T.SphereGeometry(1.28, 32, 20, Math.PI / 2 + 0.5, Math.PI - 1),
        lifeMat(T, 0xe2703a, 1, { side: T.DoubleSide }),
      ),
      iris = lifeMesh(T, new T.TorusGeometry(0.62, 0.1, 10, 28), lifeMat(T, 0x5b3a1e), [LENS - 0.12, 0, 0]);
    retina.position.set(EYE, 0, 0);
    iris.rotation.y = Math.PI / 2;
    page.add(
      lifeMesh(T, new T.BoxGeometry(0.06, 1.5, 1.1), lifeMat(T, 0xfdfaf0), [0, 0, 0]),
      lifeMesh(T, new T.SphereGeometry(0.08, 10, 8), lifeMat(T, 0xff5a4a), [0.06, 0, 0]),
    );
    scene.add(
      lifeMesh(T, new T.SphereGeometry(1.3, 32, 20), white, [EYE, 0, 0]),
      retina,
      iris,
      lens,
      glass,
      page,
      blurSpot,
    );
    scene.add(rays);
    S.label("Lens", [LENS - 0.5, -1.75, 0], 0.6);
    S.label("Back of the eye", [EYE + 1, -1.75, 0], 0.6);
    S.label("What the eye sees", [3.2, 3.45, 0], 0.6);
    const pageName = S.label("Page", [0, 1.1, 0], 0.6),
      near = S.label("", [-1.8, -1.75, 0], 0.85);
    const draw = () => {
      // how strongly the eye must bend light for this distance (in dioptres), and the range this lens can manage
      const need = 100 / cm,
        most = Math.max(2, 16 - 0.28 * age),
        lo = specs ? 2.5 : 0,
        got = Math.max(lo, Math.min(lo + most, need)),
        miss = need - got, // above 0: the light would meet behind the eye; below 0: in front of the back
        shift = 1.1 * Math.tanh(miss / 4),
        px = LENS - 1.3 - ((cm - 5) / 55) * 4.6,
        f = BACK + shift,
        blur = Math.abs(shift) * 0.42,
        { g, W, H } = seen;
      page.position.x = px;
      pageName.position.x = px;
      lens.scale.set(0.32 + ((got - lo) / 14) * 0.5, 1, 1);
      glass.visible = specs;
      blurSpot.scale.set(0.03, 0.05 + blur, 0.05 + blur);
      [0.42, 0, -0.42].forEach((y, i) => {
        // each ray: page to lens, then on through the point where the light meets (as far as the back of the eye if it meets early)
        const end = miss < 0 ? BACK : f,
          yEnd = miss < 0 ? (-y * (BACK - f)) / (f - LENS) : 0;
        pos.set([px + 0.06, 0, 0, LENS, y, 0, LENS, y, 0, end, yEnd, 0], i * 12);
      });
      rays.geometry.attributes.position.needsUpdate = true;
      // the words as this eye sees them: drawn many times a little apart when the light does not meet at the back
      g.clearRect(0, 0, W, H);
      g.fillStyle = "#fdfaf0";
      g.fillRect(0, 0, W, H);
      g.fillStyle = "#1c2430";
      g.font = "700 96px sans-serif";
      g.textAlign = "center";
      g.textBaseline = "middle";
      const spread = blur * 60,
        n = spread > 1 ? 16 : 1;
      g.globalAlpha = n > 1 ? 0.14 : 1;
      for (let k = 0; k < n; k++)
        g.fillText("क ख A B", W / 2 + Math.cos(k * 0.9) * spread, H / 2 + 6 + Math.sin(k * 0.9) * spread);
      g.globalAlpha = 1;
      seen.done();
      near.visible = numbers;
      near.userData.set(`Sharp from ${Math.round(100 / (lo + most))} cm`);
      S.say(
        (Math.abs(miss) < 0.05
          ? "Sharp. The lens has made itself fat enough to bend the light from the page to one point on the back of the eye."
          : miss > 0
            ? `Blurry. For a page this close the lens must get fatter. ${age > 40 ? "An older lens is stiffer and cannot, so" : "Even a young lens has a limit:"} the light would meet behind the eye. Move the page away${specs ? "" : ", or try reading glasses"}.`
            : "Blurry. Reading glasses bend light for close pages. For a far page they bend it too much, and it meets too early.") +
          " (The eye is drawn far too big. Ages here are typical: many elders see well, and people differ.)",
      );
    };
    S.slider("Age", [6, 80, age, 1], " years", (v) => {
      age = v;
      draw();
    });
    S.slider("Page distance", [5, 60, cm, 1], " cm", (v) => {
      cm = v;
      draw();
    });
    S.toggle("Reading glasses", specs, (on) => {
      specs = on;
      draw();
    });
    S.toggle("Show numbers", numbers, (on) => {
      numbers = on;
      draw();
    });
  },
};

SIMS["bladder-balloon"] = {
  title: "The bladder: a bag that stretches",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(11),
      kidneyMat = lifeMat(T, 0x8f3b3b),
      pipeMat = lifeMat(T, 0xe9b0a0),
      wall = lifeMesh(T, new T.SphereGeometry(1, 32, 20), lifeMat(T, 0xf2a0a8, 0.4, { depthWrite: false }), [0, 0, 0]),
      urine = lifeMesh(T, new T.SphereGeometry(1, 24, 16), lifeMat(T, 0xffe27a), [0, 0, 0]),
      ring = lifeMesh(T, new T.TorusGeometry(0.2, 0.09, 10, 24), lifeMat(T, 0xc0392b), [0, -2.45, 0]),
      nerve = new T.ArrowHelper(new T.Vector3(0, 1, 0), new T.Vector3(0, 0, 0.3), 2.6, 0xffe27a, 0.4, 0.28),
      pipes = [-1, 1].map((s) =>
        bodyTube(
          T,
          [
            [s * 1.25, 1.75, 0],
            [s * 1, 0.6, -0.1],
            [s * 0.65, -0.6, -0.25],
            [s * 0.3, -1.6, -0.35],
          ],
          0.07,
          pipeMat,
        ),
      ),
      drops = bodyDots(S, 24, 0xffe27a, 0.2),
      phase = Array.from({ length: 24 }, rnd),
      PALE = new T.Color(0xfff3a6),
      DEEP = new T.Color(0xd99a00);
    let drink = 3,
      hours = 2,
      shown = 0, // how full the bladder is drawn (0 to 1)
      going = false,
      clock = 0;
    camera.position.set(0, 0.4, 10);
    S.orbit.target.set(0, -0.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    ring.rotation.x = Math.PI / 2;
    for (const s of [-1, 1])
      scene.add(lifeMesh(T, new T.SphereGeometry(1, 24, 16), kidneyMat, [s * 1.6, 2.1, 0], [0.55, 0.85, 0.42]));
    // the end of the food tube runs behind, to its own way out: a separate path
    scene.add(
      bodyTube(
        T,
        [
          [-3, 0.6, -1.2],
          [-1.6, -0.5, -1.3],
          [-0.4, -1.5, -1.4],
          [0, -2.5, -1.4],
          [0, -3.2, -1.3],
        ],
        0.3,
        lifeMat(T, 0xa9744f, 0.55),
      ),
      lifeMesh(T, new T.CylinderGeometry(0.09, 0.09, 0.7, 10), pipeMat, [0, -2.85, 0]),
      wall,
      urine,
      ring,
      nerve,
      ...pipes,
    );
    S.label("Kidney", [-1.6, 3.3, 0], 0.6);
    S.label("Kidney", [1.6, 3.3, 0], 0.6);
    S.label("Food tube", [-3.2, 1.2, -1.2], 0.6);
    S.label("Ring muscle", [1.7, -2.5, 0], 0.6);
    const state = S.label("", [2.4, -1.2, 0], 0.65),
      brain = S.label("To the brain", [0, 1.4, 0.3], 0.55);
    const full = () => Math.min(1, hours * (0.08 + 0.05 * drink));
    const draw = () => {
      const r = 1.1 * Math.cbrt(0.1 + 0.9 * shown),
        signal = shown > 0.4 && !going;
      wall.scale.setScalar(r);
      wall.position.y = urine.position.y = -2.4 + r;
      urine.scale.setScalar(r * 0.88);
      urine.material.color.copy(DEEP).lerp(PALE, (drink - 1) / 4);
      drops.mat.color.copy(urine.material.color);
      ring.scale.setScalar(going ? 1.7 : 1);
      nerve.visible = brain.visible = signal;
      nerve.position.y = -2.4 + 2 * r;
      nerve.setLength(shown > 0.8 ? 2.6 : 1.8, 0.4, 0.28);
      brain.position.y = nerve.position.y + (shown > 0.8 ? 3 : 2.2);
      state.userData.set(going ? "Emptying" : shown > 0.8 ? "Very full" : shown > 0.4 ? "Filling up" : "Nearly empty");
      S.say(
        (going
          ? "The ring muscle lets go, the bladder wall squeezes, and the urine leaves. Stool leaves by a different path: the food tube behind."
          : shown > 0.8
            ? "Very full. The stretched wall sends a strong signal to the brain. Holding on for long is not good for the bladder: go when you need to."
            : shown > 0.4
              ? "The bladder has stretched like a balloon. Sensors in its wall tell the brain: find a toilet soon."
              : "The two kidneys clean the blood. Urine trickles down two thin tubes, drop by drop, into the bladder, and waits there.") +
          (drink <= 2 ? " Little water makes little, dark yellow urine: time to drink." : "") +
          " (Hours are rough, and bodies differ.)",
      );
    };
    const hoursSlider = S.slider("Hours since the toilet", [0, 5, hours, 0.1], " h", (v) => {
      hours = v;
      going = false;
      shown = full();
      draw();
    });
    S.slider("Water drunk today: little to lots", [1, 5, drink, 1], "", (v) => {
      drink = v;
      shown = full();
      draw();
    });
    S.buttons([
      [
        "Go to the toilet",
        () => {
          going = true;
          if (S.calm) hoursSlider.set(0);
          else draw();
        },
      ],
    ]);
    S.frame((dt) => {
      if (!S.calm) clock += dt;
      const speed = 0.05 + 0.03 * drink,
        n = 4 + drink * 4,
        p = new T.Vector3();
      for (let i = 0; i < n; i++) drops.put(i, pipes[i % 2].userData.curve.getPoint((phase[i] + clock * speed) % 1, p));
      drops.show(n);
      if (!going) return;
      shown -= dt * 0.7;
      if (shown <= 0) hoursSlider.set(0);
      else draw();
    });
  },
};

SIMS["newborn-stomach"] = {
  title: "A newborn's tiny stomach",
  run(S) {
    const { T, scene, camera } = S,
      SCALE = 0.205, // a ball that holds v millilitres is drawn with radius SCALE × the cube root of v: one scale for everything here
      FLOOR = -1.3,
      radius = (ml) => SCALE * Math.cbrt(ml),
      pink = lifeMat(T, 0xf08a8a, 0.38, { depthWrite: false }),
      milk = lifeMat(T, 0xfffdf2),
      steel = lifeMat(T, 0xc9d1d9, 1, { metalness: 0.6, roughness: 0.3 }),
      ball = new T.SphereGeometry(1, 28, 18),
      SHAPE = [1.2, 0.95, 0.85],
      // a stomach: a bag with the food pipe coming in at the top and the way out at the side
      stomach = () => {
        const g = new T.Group(),
          fill = lifeMesh(T, ball, milk, [0, 0, 0], SHAPE),
          out = lifeMesh(T, new T.CylinderGeometry(0.17, 0.17, 0.6, 12), pink, [-1.25, -0.25, 0]);
        out.rotation.z = Math.PI / 2;
        g.add(
          lifeMesh(T, ball, pink, [0, 0, 0], SHAPE),
          lifeMesh(T, new T.CylinderGeometry(0.2, 0.2, 0.7, 12), pink, [0.45, 1.05, 0]),
          out,
          fill,
        );
        g.userData.fill = fill;
        scene.add(g);
        return g;
      },
      baby = stomach(),
      adult = stomach(),
      things = [
        ["Marble", 5, [1, 1, 1], 0x4a90e2, -3.7],
        ["Ber", 25, [0.9, 1.1, 0.9], 0x9a7b2f, -2.75],
        ["Hen's egg", 60, [0.86, 1.22, 0.86], 0xf3e3c8, -1.4],
      ];
    let day = 3,
      spoons = 2,
      grown = false;
    camera.position.set(-0.3, 0.6, 9.6);
    S.orbit.target.set(-0.3, -0.1, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    scene.add(lifeMesh(T, new T.BoxGeometry(10.5, 0.12, 4), lifeMat(T, 0x33405e), [0, FLOOR - 0.06, 0]));
    for (const [name, ml, [sx, sy, sz], colour, x] of things) {
      const r = radius(ml);
      scene.add(lifeMesh(T, ball, lifeMat(T, colour), [x, FLOOR + r * sy, 1], [r * sx, r * sy, r * sz]));
      S.label(name, [x, FLOOR + 2 * r * sy + 0.35, 1], 0.55);
    }
    // a teaspoon at the same scale: the bowl holds about 5 millilitres
    scene.add(
      lifeMesh(T, ball, steel, [0, FLOOR + 0.12, 1.5], [0.75, 0.12, 0.5]),
      lifeMesh(T, ball, milk, [0, FLOOR + 0.2, 1.5], [0.62, 0.08, 0.4]),
      lifeMesh(T, new T.BoxGeometry(3, 0.06, 0.16), steel, [2.15, FLOOR + 0.16, 1.5]),
    );
    S.label("Teaspoon", [2.6, FLOOR - 0.5, 1.5], 0.55);
    const count = S.label("", [1.9, 2, 0], 0.8),
      grownName = S.label("Grown-up", [1.9, 0, -1.6], 0.65);
    const draw = () => {
      const ml = day <= 3 ? 5 + (day - 1) * 10 : 25 + (day - 3) * 5, // widely quoted estimates: 5 ml on day 1, 25 on day 3, 60 on day 10
        most = Math.round(ml / 5),
        r = radius(ml),
        R = radius(1000),
        k = Math.cbrt(Math.min(spoons, most) / most) * 0.93;
      spoons = Math.min(spoons, most);
      baby.scale.setScalar(r);
      baby.position.set(1.9, FLOOR + SHAPE[1] * r, 0);
      baby.userData.fill.scale.set(SHAPE[0] * k, SHAPE[1] * k, SHAPE[2] * k);
      baby.userData.fill.position.y = -SHAPE[1] * (0.96 - k);
      baby.userData.fill.visible = spoons > 0;
      adult.visible = grown;
      adult.userData.fill.visible = false;
      adult.scale.setScalar(R);
      adult.position.set(1.9, FLOOR + SHAPE[1] * R, -1.6);
      grownName.visible = grown;
      grownName.position.y = FLOOR + 2 * SHAPE[1] * R + 0.25;
      count.position.y = FLOOR + 2 * SHAPE[1] * r + 0.85;
      count.userData.set(`${spoons} of ${most} spoon${most > 1 ? "s" : ""}`);
      S.say(
        `Day ${day} of life: the stomach holds about ${most} teaspoon${most > 1 ? "s" : ""} of milk${day === 1 ? ", and is about as big as a marble" : day === 3 ? ", and is about as big as a ber fruit" : day === 10 ? ", and is about as big as a hen's egg" : ""}. ` +
          (spoons >= most
            ? "Full already! A stomach this small empties fast, so a new baby drinks a little, very often: 8 to 12 feeds in a day and night."
            : "Add milk and watch.") +
          (grown ? " Behind is a grown-up's stomach after a full meal: about a litre, which is 200 teaspoons." : "") +
          " (All drawn at one scale. Sizes are estimates, and babies differ.)",
      );
    };
    S.slider("Day of life", [1, 10, day, 1], "", (v) => {
      day = v;
      draw();
    });
    S.buttons([
      ["Add a spoon", () => (spoons++, draw())],
      ["Empty", () => ((spoons = 0), draw())],
    ]);
    S.toggle("A grown-up's stomach", grown, (on) => {
      grown = on;
      draw();
    });
  },
};

SIMS["spit-cuts-starch"] = {
  title: "Spit and the starch chain",
  run(S) {
    const { T, scene, camera } = S,
      N = 24,
      BREAKS = [11, 4, 18, 7, 22, 13, 2, 16, 9, 20], // the links break in this order (link k joins unit k - 1 to unit k)
      rnd = simRandom(3),
      // the chain at the start: three rows that snake left, right, left
      home = Array.from({ length: N }, (_, i) => {
        const row = Math.floor(i / 8),
          c = row % 2 ? 7 - (i % 8) : i % 8;
        return new T.Vector3(-2.8 + c * 0.8, 1.5 - row * 1.3, 0);
      }),
      turn = Array.from({ length: N }, () => [rnd() - 0.5, rnd() - 0.5]),
      now = home.map((p) => p.clone()),
      beads = new T.InstancedMesh(new T.SphereGeometry(0.3, 16, 12), lifeMat(T, 0xf2c14e), N),
      links = new T.InstancedMesh(new T.CylinderGeometry(0.09, 0.09, 1, 8), lifeMat(T, 0xb8862b), N - 1),
      enzymeMat = lifeMat(T, 0x9b6bd6),
      enzymes = [0, 1, 2].map(() => {
        const g = new T.Group();
        g.add(
          lifeMesh(T, new T.SphereGeometry(0.42, 16, 12), enzymeMat, [0, 0.42, 0], [1.1, 0.8, 0.9]),
          lifeMesh(T, new T.SphereGeometry(0.2, 12, 8), enzymeMat, [-0.28, 0.1, 0]),
          lifeMesh(T, new T.SphereGeometry(0.2, 12, 8), enzymeMat, [0.28, 0.1, 0]),
        );
        scene.add(g);
        return g;
      }),
      m = new T.Matrix4(),
      q = new T.Quaternion(),
      mid = new T.Vector3(),
      dir = new T.Vector3(),
      UP = new T.Vector3(0, 1, 0),
      ONE = new T.Vector3(1, 1, 1);
    let secs = 6,
      spit = true,
      clock = 0;
    camera.position.set(0, 0.6, 10.6);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    scene.add(beads, links);
    const enzymeName = S.label("Enzyme", [0, 0, 0], 0.6),
      count = S.label("", [0, -3.45, 0], 0.7);
    S.label("Starch chain", [0, 3.05, 0], 0.7);
    const draw = () => {
      const done = spit ? Math.min(BREAKS.length, Math.floor(secs / 3.5)) : 0,
        broken = new Set(BREAKS.slice(0, done)),
        apart = done / BREAKS.length;
      // the pieces drift apart a little, each turned its own way
      for (let i = 1, first = 0; i <= N; i++) {
        if (i < N && !broken.has(i)) continue; // a piece ends before unit i when link i is broken, or at the chain's end
        mid.set(0, 0, 0);
        for (let k = first; k < i; k++) mid.add(home[k]);
        mid.divideScalar(i - first);
        const [ta, tz] = turn[first],
          a = ta * 1.4 * apart;
        for (let k = first; k < i; k++) {
          const dx = home[k].x - mid.x,
            dy = home[k].y - mid.y;
          now[k].set(
            mid.x * (1 + 0.42 * apart) + dx * Math.cos(a) - dy * Math.sin(a),
            (mid.y - 0.2) * (1 + 0.35 * apart) + 0.2 + dx * Math.sin(a) + dy * Math.cos(a),
            tz * 1.2 * apart,
          );
        }
        first = i;
      }
      now.forEach((p, i) => {
        beads.setMatrixAt(i, m.compose(p, q.identity(), ONE));
        if (!i) return;
        dir.subVectors(p, now[i - 1]);
        const len = dir.length();
        mid.addVectors(p, now[i - 1]).multiplyScalar(0.5);
        q.setFromUnitVectors(UP, dir.normalize());
        links.setMatrixAt(i - 1, m.compose(mid, q, dir.set(broken.has(i) ? 0 : 1, len, broken.has(i) ? 0 : 1)));
      });
      beads.instanceMatrix.needsUpdate = links.instanceMatrix.needsUpdate = true;
      // each enzyme sits on the link that will break next
      enzymes.forEach((e, k) => {
        const link = BREAKS[done + k];
        e.visible = spit;
        if (link) e.position.addVectors(now[link], now[link - 1]).multiplyScalar(0.5);
        else e.position.set(-3.6 + k * 3.6, -2.75, 0.6);
        e.position.y += 0.12 + 0.06 * Math.sin(clock * 3 + k);
        e.position.z += 0.3;
      });
      enzymeName.visible = spit;
      enzymeName.position.copy(enzymes[0].position).y += 1.15;
      count.userData.set(done ? `${done + 1} pieces` : "1 long chain");
      S.say(
        (!spit
          ? "Plain water wets the starch but breaks nothing. The long chains stay tangled, so the paste stays thick."
          : !done
            ? "Spit carries enzymes. An enzyme is a molecule whose shape fits the starch chain. The enzyme holds one link and the link breaks."
            : done < BREAKS.length
              ? "The enzyme lets go, unchanged, and moves to another link. Piece by piece the long chain gets shorter."
              : "Short pieces now, most of them two units long: a sugar called maltose. Short pieces slide past each other, so the paste turns runny, and a chewed chapati tastes a little sweet.") +
          " (A real starch chain has hundreds or thousands of units.)",
      );
    };
    body3Clock(S, "Seconds in the mouth", [0, 40, secs, 0.5], " s", 4, (v) => {
      secs = v;
      draw();
    });
    S.toggle("Spit (off: plain water)", spit, (on) => {
      spit = on;
      draw();
    });
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      draw();
    });
  },
};

SIMS["winnowing-wind"] = {
  title: "Winnowing: wind sorts grain from husk",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(5),
      PULL = 6, // how hard the Earth pulls, in the picture's units
      DROP = 4.6,
      TOP = 2.4,
      X0 = -3.4,
      FLOOR = TOP - DROP,
      // k: how strongly the air drags on a piece for its weight. A husk is light and wide, so the air moves it easily.
      kinds = [
        { n: 60, k: 0.6, colour: 0xe0a52c, size: [0.11, 0.07, 0.07] },
        { n: 110, k: 6, colour: 0xf3e6c0, size: [0.13, 0.02, 0.09] },
      ].map((kind) => {
        const mesh = new T.InstancedMesh(new T.SphereGeometry(1, 8, 6), lifeMat(T, kind.colour), kind.n),
          bits = Array.from({ length: kind.n }, () => {
            const k = kind.k * (0.75 + 0.5 * rnd());
            let lo = 0,
              hi = 30;
            // how long this piece takes to reach the ground (found by halving the gap)
            for (let i = 0; i < 40; i++) {
              const t = (lo + hi) / 2;
              if ((PULL / k) * (t - (1 - Math.exp(-k * t)) / k) < DROP) lo = t;
              else hi = t;
            }
            return { k, land: lo, x: X0 + (rnd() - 0.5) * 0.7, z: (rnd() - 0.5) * 0.9, phase: rnd(), spin: rnd() * 6 };
          });
        scene.add(mesh);
        return { ...kind, mesh, bits };
      }),
      heaps = [
        lifeMesh(T, new T.ConeGeometry(0.8, 0.5, 20), lifeMat(T, 0xe0a52c), [0, FLOOR + 0.25, 0]),
        lifeMesh(T, new T.ConeGeometry(1.1, 0.28, 20), lifeMat(T, 0xf3e6c0), [0, FLOOR + 0.14, 0]),
      ],
      arrows = [1.4, 0.3, -0.8].map(
        (y) => new T.ArrowHelper(new T.Vector3(1, 0, 0), new T.Vector3(-4.9, y, -0.9), 1, 0x8fd3ff, 0.35, 0.25),
      ),
      tray = lifeMesh(T, new T.BoxGeometry(1.6, 0.08, 1.2), lifeMat(T, 0xb98a4e), [X0 - 0.55, TOP + 0.3, 0]),
      m = new T.Matrix4(),
      at = new T.Vector3(),
      q = new T.Quaternion(),
      e = new T.Euler(),
      size = new T.Vector3();
    let wind = 4,
      clock = 0;
    camera.position.set(0.4, 1, 10.4);
    S.orbit.target.set(0.4, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    tray.rotation.z = -0.4;
    scene.add(lifeMesh(T, new T.BoxGeometry(11, 0.12, 3.4), lifeMat(T, 0x6b5a3c), [0.4, FLOOR - 0.06, 0]), tray);
    scene.add(...heaps, ...arrows);
    S.label("Soop", [X0 - 0.6, TOP + 1, 0], 0.6);
    const names = [S.label("Grain", [0, 0, 0], 0.65), S.label("Husk", [0, 0, 0], 0.65)],
      windName = S.label("Wind", [-4.3, 1.95, -0.9], 0.6);
    const move = () => {
      const push = wind * 0.25;
      for (const { mesh, bits, size: s } of kinds) {
        bits.forEach((b, i) => {
          const t = Math.min(b.land, (clock + b.phase * (b.land + 1)) % (b.land + 1)),
            far = t - (1 - Math.exp(-b.k * t)) / b.k;
          at.set(b.x + push * far, TOP - (PULL / b.k) * far, b.z);
          size.set(...s);
          mesh.setMatrixAt(i, m.compose(at, q.setFromEuler(e.set(b.spin + t * b.k, b.spin, t * 2)), size));
        });
        mesh.instanceMatrix.needsUpdate = true;
      }
    };
    const draw = () => {
      const push = wind * 0.25;
      heaps.forEach((h, i) => {
        h.position.x = X0 + (push * DROP * kinds[i].k) / PULL;
        h.visible = names[i].visible = h.position.x < 5.4;
        names[i].position.set(h.position.x, FLOOR + (i ? 0.85 : 1.1), 0.6);
      });
      names[0].userData.set(wind < 0.5 ? "Mixed heap" : "Grain");
      if (wind < 0.5) names[1].visible = false;
      else if (wind < 1.5) names[1].position.y += 0.6;
      arrows.forEach((a) => ((a.visible = wind > 0), a.setLength(0.4 + push * 0.9, 0.35, 0.25)));
      windName.visible = wind > 0;
      move();
      S.say(
        wind < 0.5
          ? "No wind. Grain and husk fall straight down together into one mixed heap. Nothing is sorted."
          : (heaps[1].visible
              ? "The same wind blows on both. The husk is light and wide, so the air carries the husk sideways. The grain is heavy for its size and drops almost straight down."
              : "A strong wind carries the husk right out of the picture. The grain lands a little further along, still in one heap.") +
              " Farmers toss the grain from a tray called a soop (muram in Tamil) and let the breeze do the sorting.",
      );
    };
    S.slider("Wind: still to strong", [0, 10, wind, 0.5], "", (v) => {
      wind = v;
      draw();
    });
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      move();
    });
  },
};

SIMS["dose-by-dose"] = {
  title: "Dose by dose: why a medicine has times",
  run(S) {
    const { T, scene, camera } = S,
      HALF = 4, // hours for half of this pretend medicine to leave the blood
      LOW = 0.5,
      HIGH = 2,
      TOP = 3.6,
      SPAN = 48,
      board = body3Board(S, 6.6, 4, [1.3, 0.5, 0]),
      tea = lifeMesh(T, new T.CylinderGeometry(0.66, 0.6, 1.6, 24), lifeMat(T, 0xffffff), [-3.75, -0.75, 0.3]),
      CLEAR = new T.Color(0xdff0ff),
      STRONG = new T.Color(0x6b320c);
    let gap = 6,
      now = 14,
      missed = false;
    camera.position.set(0, 0.6, 10.2);
    S.orbit.target.set(0, 0.4, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    S.orbit.minAzimuthAngle = -1;
    S.orbit.maxAzimuthAngle = 1;
    scene.add(
      tea,
      lifeMesh(
        T,
        new T.CylinderGeometry(0.75, 0.68, 1.9, 24, 1, true),
        lifeMat(T, 0xcfe8ff, 0.3, { side: T.DoubleSide, depthWrite: false }),
        [-3.75, -0.65, 0.3],
      ),
    );
    S.label("In the blood", [-3.75, 0.85, 0.3], 0.6);
    const verdict = S.label("", [-3.75, -2.1, 0.3], 0.65);
    // how much medicine is in the blood at hour t: every dose adds 1, and each dose halves every HALF hours
    const level = (t) => {
      let sum = 0;
      for (let n = 0; n * gap <= t; n++) if (!(missed && n === 2)) sum += 0.5 ** ((t - n * gap) / HALF);
      return sum;
    };
    const draw = () => {
      const { g, W, H } = board,
        L = 16,
        B = H - 44,
        x = (t) => L + (t / SPAN) * (W - L - 14),
        y = (v) => B - (Math.min(v, TOP) / TOP) * (B - 12),
        lvl = level(now);
      g.clearRect(0, 0, W, H);
      g.fillStyle = "rgba(8,14,32,.85)";
      g.fillRect(0, 0, W, H);
      [
        [HIGH, TOP, "rgba(229,83,75,.4)", "Too much"],
        [LOW, HIGH, "rgba(76,175,80,.4)", "Helps"],
        [0, LOW, "rgba(150,160,180,.3)", "Too little"],
      ].forEach(([a, b, colour, name]) => {
        g.fillStyle = colour;
        g.fillRect(L, y(b), W - L - 14, y(a) - y(b));
        g.fillStyle = "#fff";
        g.font = "600 24px sans-serif";
        g.textAlign = "right";
        g.textBaseline = "top";
        g.fillText(name, W - 20, y(b) + 4);
      });
      g.textAlign = "center";
      g.textBaseline = "top";
      for (let t = 0; t <= SPAN; t += 12) g.fillText(t === SPAN ? "48 h" : t, Math.min(x(t), W - 44), B + 8);
      g.strokeStyle = "#fff";
      g.lineWidth = 4;
      g.lineJoin = "round";
      g.beginPath();
      for (let t = 0; t <= SPAN; t += 0.1) g.lineTo(x(t), y(level(t)));
      g.stroke();
      g.strokeStyle = g.fillStyle = "#ffd54a";
      g.beginPath();
      g.moveTo(x(now), 12);
      g.lineTo(x(now), B);
      g.stroke();
      g.beginPath();
      g.arc(x(now), y(lvl), 9, 0, 7);
      g.fill();
      board.done();
      tea.material.color.copy(CLEAR).lerp(STRONG, Math.min(1, lvl / 2.4));
      verdict.userData.set(lvl > HIGH ? "Too much" : lvl < LOW ? "Too little" : "Helps");
      // the second day, when the level has settled into its pattern
      let least = 9,
        most = 0;
      for (let t = 24; t <= SPAN; t += 0.1) (least = Math.min(least, level(t))), (most = Math.max(most, level(t)));
      S.say(
        `A dose every ${gap} hours. ` +
          (most > HIGH
            ? "Each new dose lands before the last has left, so the medicine piles up, past the safe level."
            : least < LOW
              ? "Between doses the level sinks too low to help, for hours at a time."
              : "The level goes up and down but stays in the band that helps, day and night.") +
          (missed ? " One missed dose leaves a gap where the level is too low." : "") +
          " The body clears medicine all the time: the liver changes it and the kidneys take it out. Here half is gone every 4 hours. Real medicines differ, so the label gives the amount and the times. (Pretend medicine. The glass is a model of the blood.)",
      );
    };
    body3Clock(S, "Hours", [0, SPAN, now, 0.25], " h", 4, (v) => {
      now = v;
      draw();
    });
    S.slider("Hours between doses", [2, 12, gap, 1], " h", (v) => {
      gap = v;
      draw();
    });
    S.toggle("Miss the third dose", missed, (on) => {
      missed = on;
      draw();
    });
  },
};

SIMS["sugar-and-insulin"] = {
  title: "Sugar, insulin and the cell's doors",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(9),
      MEAL = 36, // glucose balls that one meal brings; 5 are in the blood before the meal
      DOORS = 6,
      inBlood = Array.from(
        { length: MEAL + 5 + 12 },
        () => new T.Vector3((rnd() - 0.5) * 8.6, 1.3 + rnd() * 1.2, (rnd() - 0.5) * 0.8),
      ),
      inCell = Array.from(
        { length: MEAL },
        () => new T.Vector3((rnd() - 0.5) * 6.8, -2.5 + rnd() * 1.9, (rnd() - 0.5) * 1.1),
      ),
      glucose = new T.InstancedMesh(new T.SphereGeometry(0.15, 12, 8), lifeMat(T, 0xfff6d0), MEAL + 5),
      insulin = new T.InstancedMesh(new T.ConeGeometry(0.13, 0.34, 10), lifeMat(T, 0x4aa3ff), 12),
      doorX = (i) => -3 + i * 1.2,
      doors = Array.from({ length: DOORS }, (_, i) => {
        const hinge = new T.Group();
        hinge.position.set(doorX(i) - 0.3, -0.2, 0);
        hinge.add(lifeMesh(T, new T.BoxGeometry(0.6, 0.12, 0.9), lifeMat(T, 0x7a4a2a), [0.3, 0, 0]));
        // beside each door, the cup where one insulin lands
        scene.add(
          hinge,
          lifeMesh(T, new T.CylinderGeometry(0.16, 0.1, 0.2, 10), lifeMat(T, 0x2c5f9e), [doorX(i) + 0.55, -0.1, 0]),
        );
        return hinge;
      }),
      panel = mechText(S, [0, 0, 0], 0.017, 2, true),
      m = new T.Matrix4(),
      at = new T.Vector3(),
      q = new T.Quaternion(),
      FLIP = new T.Quaternion().setFromAxisAngle(new T.Vector3(1, 0, 0), Math.PI),
      size = new T.Vector3();
    let hours = 0.6,
      answer = 100,
      moving = false,
      clock = 0;
    camera.position.set(0, 0.3, 10.6);
    S.orbit.target.set(0, -0.1, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    scene.add(
      lifeMesh(T, new T.BoxGeometry(9.4, 1.7, 1.2), lifeMat(T, 0xe0483f, 0.4, { depthWrite: false }), [0, 1.9, 0]),
      lifeMesh(T, new T.BoxGeometry(7.6, 2.6, 1.6), lifeMat(T, 0xf0b08a, 0.5, { depthWrite: false }), [0, -1.55, 0]),
      glucose,
      insulin,
    );
    S.label("Blood", [-3.9, 0.75, 0.6], 0.6);
    S.label("Muscle cell", [0, -3.15, 0.8], 0.6);
    S.label("Door", [doorX(5) - 0.1, 0.3, 0.5], 0.55);
    const draw = () => {
      // the meal's glucose comes into the blood during the first hour; insulin follows the rise; open doors let glucose in
      let G = 5,
        I = 0,
        open = 0,
        came = 0;
      for (let t = 0; t < hours; t += 0.01) {
        const inflow = t < 1 ? MEAL * (Math.PI / 2) * Math.sin(Math.PI * t) : 0;
        I = Math.min(12, Math.max(0, (G - 5) * 0.5));
        open = Math.min(1, (I * (answer / 100) ** 2) / 3 + (moving ? 0.25 : 0));
        G += (inflow - 3 * open * Math.max(0, G - 5)) * 0.01;
        came += inflow * 0.01;
      }
      const blood = Math.round(G),
        cell = Math.max(0, Math.min(MEAL, Math.round(came + 5 - G))),
        sent = Math.round(I),
        nOpen = Math.round(DOORS * open),
        docked = Math.min(sent, Math.round(DOORS * Math.min(1, (I * (answer / 100) ** 2) / 3))),
        wob = (i, k) => 0.06 * Math.sin(clock * 1.7 + i * 2.1 + k);
      for (let i = 0; i < MEAL + 5; i++) {
        const p = i < blood ? inBlood[i] : inCell[i - blood];
        at.set(p.x + wob(i, 0), p.y + wob(i, 2), p.z);
        glucose.setMatrixAt(i, m.compose(at, q.identity(), size.setScalar(i < blood + cell ? 1 : 0)));
      }
      for (let i = 0; i < 12; i++) {
        if (i < docked) at.set(doorX(i) + 0.55, 0.17, 0);
        else at.copy(inBlood[MEAL + 5 + i]).x += wob(i, 4);
        insulin.setMatrixAt(i, m.compose(at, FLIP, size.setScalar(i < sent ? 1 : 0)));
      }
      glucose.instanceMatrix.needsUpdate = insulin.instanceMatrix.needsUpdate = true;
      doors.forEach((d, i) => (d.rotation.z = i < nOpen ? 1.35 : 0));
      panel.set([`Glucose in the blood: ${blood}`, `Insulin sent: ${sent}`]);
      S.say(
        (answer >= 70
          ? "A meal pours glucose (the pale balls) into the blood. The pancreas answers with insulin (blue). Insulin lands on the cell and signals: open the doors. Glucose goes in, and in about two hours the blood is back to where it began."
          : "Here the cells answer insulin weakly. The pancreas sends more and more insulin, yet few doors open, and glucose stays high for hours. When this goes on for years it is type 2 diabetes. Many things lead to it, and blame helps no one.") +
          (moving ? " A working muscle opens some doors even without insulin: one reason moving helps." : "") +
          " (Simplified: a real cell has many thousands of doors.)",
      );
    };
    body3Clock(S, "Hours after a meal", [0, 4, hours, 0.05], " h", 0.25, (v) => {
      hours = v;
      draw();
    });
    S.slider("Cells answer insulin", [20, 100, answer, 5], "%", (v) => {
      answer = v;
      draw();
    });
    S.toggle("Muscle is working", moving, (on) => {
      moving = on;
      draw();
    });
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      draw();
    });
  },
};

SIMS["settling-bottle"] = {
  title: "The settling bottle",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(21),
      N = 280,
      BASE = -2.1,
      KINDS = {
        Rava: { fall: 0.3, colour: [0xf2e2b6, 0xe8d39a], size: 0.05 },
        "Tea leaves": { fall: 0.15, colour: [0x4a2c14, 0x6b3f1c], size: 0.07 },
        Glitter: { fall: 0.075, colour: [0xffd54a, 0x7fd3ff, 0xff7ab0, 0xc8ff8a], size: 0.06 },
      },
      bits = new T.InstancedMesh(new T.BoxGeometry(1, 0.5, 1), lifeMat(T, 0xffffff), N),
      // each bit: where it floats just after the shake, where it comes to rest, and how fast it swirls and sinks
      each = Array.from({ length: N }, (_, i) => ({
        r: 1.15 * Math.sqrt(rnd()),
        a: rnd() * 7,
        y: BASE + 0.2 + rnd() * 3.7,
        rest: BASE + 0.05 + (i / N) * 0.45,
        swirl: 2 + rnd() * 3,
        slow: 0.6 + rnd() * 0.8,
      })),
      breath = lifeMesh(T, new T.SphereGeometry(1, 24, 16), lifeMat(T, 0x8fd3ff, 0.45), [3.2, 0.2, 0]),
      m = new T.Matrix4(),
      at = new T.Vector3(),
      q = new T.Quaternion(),
      e = new T.Euler(),
      size = new T.Vector3(),
      col = new T.Color();
    let kind = "Rava",
      secs = 3;
    camera.position.set(1, 1, 10.2);
    S.orbit.target.set(1, 0.1, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    scene.add(
      bits,
      breath,
      lifeMesh(T, new T.CylinderGeometry(1.3, 1.3, 4.3, 32), lifeMat(T, 0xa9dcff, 0.2, { depthWrite: false }), [
        0,
        BASE + 2.1,
        0,
      ]),
      lifeMesh(
        T,
        new T.CylinderGeometry(0.5, 0.75, 0.5, 24),
        lifeMat(T, 0xa9dcff, 0.25, { depthWrite: false }),
        [0, 2.5, 0],
      ),
      lifeMesh(T, new T.CylinderGeometry(0.55, 0.55, 0.35, 24), lifeMat(T, 0xff7a59), [0, 2.9, 0]),
    );
    const breathName = S.label("", [3.2, -1.3, 0], 0.65);
    const draw = () => {
      const { fall, colour, size: s } = KINDS[kind],
        swirled = 3 * (1 - Math.exp(-secs / 3)), // the swirl dies away in the first few seconds
        inward = secs % 8 < 4,
        part = ((secs % 8) % 4) / 4,
        settled = secs > 3.9 / (fall * 0.6);
      each.forEach((b, i) => {
        const a = b.a + b.swirl * swirled,
          y = Math.max(b.rest, b.y - fall * b.slow * secs);
        at.set(b.r * Math.cos(a), y, b.r * Math.sin(a));
        q.setFromEuler(e.set(a * 3, a, y > b.rest ? secs * b.slow * 2 : 0));
        bits.setMatrixAt(i, m.compose(at, q, size.setScalar(s * 2)));
        bits.setColorAt(i, col.set(colour[i % colour.length]));
      });
      bits.instanceMatrix.needsUpdate = bits.instanceColor.needsUpdate = true;
      breath.scale.setScalar(0.55 + 0.4 * (inward ? part : 1 - part));
      breathName.userData.set(inward ? "Breathe in…" : "Breathe out…");
      S.say(
        (secs < 2
          ? "Shaken! Everything swirls, the way a big feeling swirls inside you. Hold the bottle still and breathe slowly with the blue ball."
          : !settled
            ? "Slowly the bits sink. Nobody pushes them down. Keeping still and waiting is enough."
            : "Settled. The bits are all still there, resting at the bottom, and the water is clear. A big feeling is real too, and given time it settles.") +
          " The bottle does not fix what upset you. If a big feeling stays, tell a grown-up you trust.",
      );
    };
    const clock = body3Clock(S, "Seconds since the shake", [0, 60, secs, 0.5], " s", 1, (v) => {
      secs = v;
      draw();
    });
    S.buttons([
      [
        "Shake",
        () => {
          clock.set(0);
          clock.run(true);
        },
      ],
      ...Object.keys(KINDS).map((name) => [name, () => ((kind = name), draw())]),
    ]);
    clock.run(true);
  },
};

SIMS["same-spoon-two-pots"] = {
  title: "The same spoon in a tumbler and a bucket",
  run(S) {
    const { T, scene, camera } = S,
      FLOOR = -2.3,
      SMALL = 0.25, // litres in the tumbler
      glass = lifeMat(T, 0xcfe8ff, 0.28, { side: T.DoubleSide, depthWrite: false }),
      // a pot of water that holds v litres, drawn at one scale: the same shape, bigger or smaller
      pot = (x) => {
        const g = new T.Group(),
          water = lifeMesh(T, new T.CylinderGeometry(0.42, 0.38, 0.95, 28), lifeMat(T, 0xffffff), [0, 0.5, 0]);
        g.add(water, lifeMesh(T, new T.CylinderGeometry(0.46, 0.4, 1.1, 28, 1, true), glass, [0, 0.55, 0]));
        g.position.set(x, FLOOR, 0);
        g.userData.water = water;
        scene.add(g);
        return g;
      },
      pots = [pot(-3.6), pot(1.2)],
      names = [S.label("", [0, 0, 0], 0.7), S.label("", [0, 0, 0], 0.7)],
      PLAIN = new T.Color(0xcfeaff),
      DEEP = new T.Color(0x5b2a9e);
    let spoons = 1,
      litres = 15,
      numbers = false;
    camera.position.set(0, 0.8, 10.4);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    scene.add(lifeMesh(T, new T.BoxGeometry(10.5, 0.12, 5), lifeMat(T, 0x33405e), [0, FLOOR - 0.06, 0]));
    const draw = () => {
      [SMALL, litres].forEach((v, i) => {
        const k = Math.cbrt(v / SMALL),
          each = spoons / v, // spoons in every litre
          word = !spoons
            ? "Plain water"
            : each > 8
              ? "Very strong"
              : each > 2
                ? "Strong"
                : each > 0.4
                  ? "Weak"
                  : "Hardly there";
        pots[i].scale.setScalar(k);
        pots[i].userData.water.material.color.copy(PLAIN).lerp(DEEP, 1 - Math.exp(-each / 5));
        names[i].position.set(pots[i].position.x, FLOOR + 1.15 * k + 0.45, 0);
        names[i].userData.set(numbers && spoons ? `${+each.toFixed(1)} a litre` : word);
      });
      S.say(
        (!spoons
          ? "Two pots of plain water. Add salt: the same number of spoons goes into each."
          : `The same ${spoons > 1 ? spoons + " spoons" : "spoon"} of salt in each. In the small tumbler the water is strong. In the big pot the salt spreads through much more water and is ${litres > 4 ? "hardly noticed" : "weaker"}. (Darker colour stands for stronger. Real salt water stays clear.)${numbers ? " The numbers are spoons in each litre." : ""}`) +
          " A dose spreads through a body in the same way, so a dose that suits a grown-up is far too much for a small child. But a child is not just a small grown-up, so a doctor works out the dose. Never taste or test a medicine yourself.",
      );
    };
    S.slider("Spoons of salt in each", [0, 6, spoons, 1], "", (v) => {
      spoons = v;
      draw();
    });
    S.slider("Size of the big pot", [0.25, 20, litres, 0.25], " litres", (v) => {
      litres = v;
      draw();
    });
    S.toggle("Show numbers", numbers, (on) => {
      numbers = on;
      draw();
    });
  },
};

SIMS["thin-edge-dough"] = {
  title: "Why a thin edge cuts",
  run(S) {
    const { T, scene, camera } = S,
      TOP = -0.3,
      THICK = 2, // how thick the block of dough is
      DEEP = 2.2,
      doughMat = lifeMat(T, 0xe9d3a4),
      dough = new T.Mesh(new T.BufferGeometry(), doughMat),
      bar = lifeMesh(
        T,
        new T.BoxGeometry(1, 1.7, DEEP + 0.3),
        lifeMat(T, 0xb8c4d0, 1, { metalness: 0.5, roughness: 0.35 }),
        [0, 0, 0],
      ),
      push = new T.ArrowHelper(new T.Vector3(0, -1, 0), new T.Vector3(0, 0, 0), 1, 0xff7a59, 0.45, 0.4),
      // small arrows on the edge, down to where it meets the dough: the push that each bit of dough feels
      felt = Array.from(
        { length: 9 },
        () => new T.ArrowHelper(new T.Vector3(0, -1, 0), new T.Vector3(0, 0, 0), 1, 0xffe27a, 0.16, 0.14),
      );
    let mm = 12,
      force = 1.5,
      numbers = false;
    camera.position.set(1.8, 1.6, 10);
    S.orbit.target.set(0, -0.3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    scene.add(dough, bar, push, ...felt);
    scene.add(lifeMesh(T, new T.BoxGeometry(9, 0.14, 3.6), lifeMat(T, 0x6b5a3c), [0, TOP - THICK - 0.07, 0]));
    S.label("Dough", [-3, TOP - THICK / 2, DEEP / 2 + 0.1], 0.65);
    const pushName = S.label("The push", [0, 0, 0], 0.6),
      feltName = S.label("", [0, TOP - THICK - 0.7, DEEP / 2 + 0.2], 0.75);
    const draw = () => {
      const w = mm / 10,
        dent = Math.min(THICK - 0.15, (2.4 * force) / mm),
        through = dent >= THICK - 0.25,
        side = new T.Shape(),
        n = Math.max(1, Math.min(9, Math.round(w / 0.33))),
        each = Math.min(1.5, (0.12 * force * 30) / mm);
      // the dough seen from the side, with the dent the edge has made, then given its depth
      side.moveTo(-3.6, TOP - THICK);
      side.lineTo(-3.6, TOP);
      side.lineTo(-w / 2 - 0.04, TOP);
      side.lineTo(-w / 2, TOP - dent);
      side.lineTo(w / 2, TOP - dent);
      side.lineTo(w / 2 + 0.04, TOP);
      side.lineTo(3.6, TOP);
      side.lineTo(3.6, TOP - THICK);
      dough.geometry.dispose();
      dough.geometry = new T.ExtrudeGeometry(side, { depth: DEEP, bevelEnabled: false });
      dough.position.z = -DEEP / 2;
      bar.scale.x = w;
      bar.position.y = TOP - dent + 0.85;
      push.position.set(0, bar.position.y + 0.9 + 0.5 + force * 0.5, 0);
      push.setLength(0.5 + force * 0.5, 0.45, 0.4);
      pushName.position.set(1.5, push.position.y - 0.2, 0);
      felt.forEach((a, i) => {
        a.visible = i < n;
        a.position.set(n > 1 ? -w / 2 + ((i + 0.5) * w) / n : 0, TOP - dent + 0.14 + each, DEEP / 2 + 0.3);
        a.setLength(0.12 + each, Math.min(0.16, 0.08 + each / 3), 0.14);
      });
      feltName.userData.set(
        numbers ? `×${+(30 / mm).toFixed(1)} on each bit` : mm <= 4 ? "Huge push here" : "Push spread out",
      );
      S.say(
        (through
          ? "Cut through! The push is no bigger. A thin edge puts all of it on a tiny strip, so each bit of dough there feels a huge push and gives way."
          : mm > 15
            ? "A wide edge spreads the push over a lot of dough. Each bit feels only a small push, so the dent is shallow."
            : "Make the edge thinner. The same push lands on less dough, so each bit feels more, and the dent gets deeper.") +
          " That is the secret of every knife, needle and tooth. It is also why your hand goes on the handle." +
          (numbers ? " (The number compares each bit's push with a 30 mm edge.)" : ""),
      );
    };
    S.slider("Edge width", [1, 30, mm, 1], " mm", (v) => {
      mm = v;
      draw();
    });
    S.slider("Push: gentle to hard", [1, 3, force, 0.5], "", (v) => {
      force = v;
      draw();
    });
    S.toggle("Show numbers", numbers, (on) => {
      numbers = on;
      draw();
    });
  },
};

SIMS["two-point-touch"] = {
  title: "Two points or one? Sensors in the skin",
  run(S) {
    const { T, scene, camera } = S,
      MM = 12.5, // millimetres of skin in 1 unit of the picture. Sensors are drawn 3 mm apart on the fingertip, 40 mm on the back.
      skins = [
        { name: "Fingertip skin", y: 1.2, gap: 3 / MM, rows: 7, colour: 0xf0b9a0 },
        { name: "Back skin", y: -1.9, gap: 40 / MM, rows: 1, colour: 0xe3a98c },
      ].map((skin) => {
        const cols = 2 * Math.floor(4.6 / skin.gap) + 1,
          spots = [];
        for (let c = 0; c < cols; c++)
          for (let r = 0; r < skin.rows; r++)
            spots.push([(c - (cols - 1) / 2) * skin.gap, (r - (skin.rows - 1) / 2) * skin.gap]);
        const dots = new T.InstancedMesh(new T.SphereGeometry(0.065, 10, 8), lifeMat(T, 0xffffff), spots.length),
          // the patch of skin that one sensor answers for, shown under a sensor that is pressed
          patches = [0, 1].map(() => {
            const p = lifeMesh(
              T,
              new T.CylinderGeometry(skin.gap / 2, skin.gap / 2, 0.03, 32),
              lifeMat(T, 0xffe27a, 0.45),
              [0, skin.y + 0.27, 0],
            );
            scene.add(p);
            return p;
          }),
          pencils = [0, 1].map(() => {
            const g = new T.Group(),
              wood = lifeMesh(T, new T.ConeGeometry(0.16, 0.9, 12), lifeMat(T, 0xe8c07a), [0, 0.45, 0]),
              shaft = lifeMesh(T, new T.CylinderGeometry(0.16, 0.16, 0.9, 12), lifeMat(T, 0xf2c230), [0, 1.35, 0]);
            wood.rotation.x = Math.PI;
            g.add(wood, shaft, lifeMesh(T, new T.SphereGeometry(0.05, 8, 6), lifeMat(T, 0x333333), [0, 0.02, 0]));
            scene.add(g);
            return g;
          });
        scene.add(lifeMesh(T, new T.BoxGeometry(9.8, 0.5, 2.6), lifeMat(T, skin.colour), [0, skin.y, 0]), dots);
        S.label(skin.name, [-2.9, skin.y - 0.62, 1.3], 0.6);
        return { ...skin, spots, dots, patches, pencils, feels: S.label("", [2.9, skin.y - 0.62, 1.3], 0.65) };
      }),
      m = new T.Matrix4(),
      at = new T.Vector3(),
      q = new T.Quaternion(),
      size = new T.Vector3(),
      DIM = new T.Color(0x7a4a3a),
      LIT = new T.Color(0xffe27a);
    let mm = 10;
    camera.position.set(0, 4.6, 11.2);
    S.orbit.target.set(0, -0.2, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 17;
    const draw = () => {
      for (const skin of skins) {
        // each point presses the sensor nearest to it
        const half = mm / MM / 2,
          hit = Math.round(half / skin.gap) * skin.gap,
          two = hit > 0;
        skin.spots.forEach(([x, z], i) => {
          const lit = z === 0 && Math.abs(Math.abs(x) - hit) < 0.01;
          at.set(x, skin.y + 0.25, z);
          skin.dots.setMatrixAt(i, m.compose(at, q, size.setScalar(lit ? 1.6 : 1)));
          skin.dots.setColorAt(i, lit ? LIT : DIM);
        });
        skin.dots.instanceMatrix.needsUpdate = skin.dots.instanceColor.needsUpdate = true;
        skin.pencils.forEach((p, k) => p.position.set((k ? 1 : -1) * half, skin.y + 0.27, 0));
        skin.patches.forEach((p, k) => (p.position.x = (k ? 1 : -1) * hit));
        skin.feels.userData.set(two ? "Feels like TWO" : "Feels like ONE");
      }
      S.say(
        `Two pencil points, ${mm} mm apart, touch both skins. The dots are touch sensors. On a fingertip they are crowded, about 3 mm apart${mm >= 3 ? ", so the points press different sensors and you feel two" : ", but these points are so close that they press the same one"}. On the back they are about 4 cm apart${mm >= 40 ? ", and now the points reach two of them" : ", so both points fall in one sensor's patch and you feel one"}. (Simplified: real sensors overlap, and the brain does the telling apart. Only you can feel a touch from the inside.)`,
      );
    };
    S.slider("Gap between the points", [1, 60, mm, 1], " mm", (v) => {
      mm = v;
      draw();
    });
  },
};

SIMS["read-through-pore"] = {
  title: "Reading DNA through a tiny hole",
  run(S) {
    const { T, scene, camera } = S,
      DNA = "ATGGCTTACGATCCAG",
      // each letter, as it passes, lets a different amount of current through (tidy, pretend levels)
      BASES = { A: [0x4caf50, 0.82], C: [0x4a90e2, 0.6], G: [0xf2c14e, 0.38], T: [0xe5534b, 0.16] },
      X = -2.9,
      STEP = 0.56,
      rnd = simRandom(17),
      noise = Array.from({ length: 400 }, () => rnd() - 0.5),
      board = body3Board(S, 5, 4.2, [1.9, 0.2, 0]),
      letterMat = Object.fromEntries(
        Object.keys(BASES).map((b) => {
          const cv = document.createElement("canvas"),
            g = cv.getContext("2d");
          cv.width = cv.height = 64;
          g.font = "700 50px sans-serif";
          g.textAlign = "center";
          g.textBaseline = "middle";
          g.fillStyle = "#101522";
          g.fillText(b, 32, 35);
          return [b, new T.SpriteMaterial({ map: new T.CanvasTexture(cv), depthTest: false })];
        }),
      ),
      beads = [...DNA].map((b) => {
        const g = new T.Group(),
          letter = new T.Sprite(letterMat[b]);
        letter.scale.setScalar(0.42);
        letter.renderOrder = 6;
        g.add(lifeMesh(T, new T.SphereGeometry(0.26, 16, 12), lifeMat(T, BASES[b][0]), [0, 0, 0]), letter);
        scene.add(g);
        return g;
      });
    let passed = 5,
      noisy = false;
    camera.position.set(0, 0.6, 10.4);
    S.orbit.target.set(0, 0.1, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    S.orbit.minAzimuthAngle = -1;
    S.orbit.maxAzimuthAngle = 1;
    // the thin skin (membrane) with the pore, a protein with a hole through the middle
    for (const s of [-1, 1])
      scene.add(lifeMesh(T, new T.BoxGeometry(1.1, 0.45, 1.6), lifeMat(T, 0x2f8f8a, 0.85), [X + s * 1.05, 0, 0]));
    scene.add(
      lifeMesh(
        T,
        new T.CylinderGeometry(0.52, 0.42, 1, 24, 1, true),
        lifeMat(T, 0x9b6bd6, 0.6, { side: T.DoubleSide, depthWrite: false }),
        [X, 0, 0],
      ),
      lifeMesh(T, new T.CylinderGeometry(0.035, 0.035, 7.4, 6), lifeMat(T, 0xd0d6e0), [X, 0, 0]),
    );
    S.label("DNA strand", [X, 3.45, 0], 0.6);
    S.label("Pore", [X + 1.25, 0.6, 0.8], 0.6);
    S.label("Electric current", [1.9, 2.65, 0], 0.65);
    const draw = () => {
      const { g, W, H } = board,
        L = 46,
        B = H - 70,
        y = (v) => B - v * (B - 16),
        x = (i) => L + (i / DNA.length) * (W - L - 10);
      beads.forEach((b, i) => {
        b.position.set(X, (i - passed + 0.5) * STEP, 0);
        b.visible = Math.abs(b.position.y) < 3.5;
      });
      g.clearRect(0, 0, W, H);
      g.fillStyle = "rgba(8,14,32,.85)";
      g.fillRect(0, 0, W, H);
      g.font = "700 30px sans-serif";
      g.textAlign = "center";
      g.textBaseline = "middle";
      for (const [b, [colour, v]] of Object.entries(BASES)) {
        g.fillStyle = g.strokeStyle = `#${colour.toString(16).padStart(6, "0")}`;
        g.fillText(b, 22, y(v));
        g.globalAlpha = 0.35;
        g.lineWidth = 2;
        g.beginPath();
        g.moveTo(L, y(v));
        g.lineTo(W - 10, y(v));
        g.stroke();
        g.globalAlpha = 1;
      }
      // the trace so far: one step for each letter that has gone through
      g.strokeStyle = "#fff";
      g.lineWidth = 4;
      g.lineJoin = "round";
      g.beginPath();
      for (let k = 0; k <= passed * 20; k++) {
        const i = Math.min(DNA.length - 1, Math.floor(k / 20));
        g.lineTo(x(k / 20), y(BASES[DNA[i]][1] + (noisy ? noise[k] * 0.3 : 0)));
      }
      g.stroke();
      g.fillStyle = "#fff";
      g.textAlign = "left";
      g.fillText(`Read: ${DNA.slice(0, Math.floor(passed))}`, 14, H - 30);
      board.done();
      S.say(
        "One strand of DNA is pulled through a tiny hole in a protein, a nanopore. A small electric current flows through the hole. Each letter blocks the current by a different amount while passing, and a computer turns the steps back into letters. " +
          (noisy
            ? "Real signals wobble like this, and several letters sit in the hole at once, so the computer still makes some mistakes."
            : "(Tidy here so you can see the steps. Real signals are noisy.)") +
          " A reader like this can be as small as a chocolate bar.",
      );
    };
    body3Clock(S, "Letters through the pore", [0, DNA.length, passed, 0.05], "", 1.2, (v) => {
      passed = v;
      draw();
    });
    S.toggle("Noisy, like a real signal", noisy, (on) => {
      noisy = on;
      draw();
    });
  },
};

SIMS["body-remembers"] = {
  title: "The body remembers a germ",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(13),
      SPAN = 14,
      ILL = 35, // above this many germs (out of 100 at the worst) the person feels ill, in this model
      spot = () => new T.Vector3(-4.7 + rnd() * 3.9, -2.6 + rnd() * 4.9, (rnd() - 0.5) * 1.6),
      germAt = Array.from({ length: 44 }, spot),
      cellAt = Array.from({ length: 16 }, spot),
      germs = new T.InstancedMesh(new T.SphereGeometry(0.15, 6, 4), lifeMat(T, 0xe5534b, 1, { flatShading: true }), 44),
      cells = new T.InstancedMesh(new T.SphereGeometry(0.3, 16, 12), lifeMat(T, 0x6fb1ff), 16),
      // memory cells: the same kind of defender, drawn with a gold ring so you can tell who they are
      rings = new T.InstancedMesh(new T.TorusGeometry(0.36, 0.05, 8, 20), lifeMat(T, 0xffd54a), 3),
      board = body3Board(S, 4.6, 3.9, [2.35, 0.2, 0]),
      m = new T.Matrix4(),
      at = new T.Vector3(),
      q = new T.Quaternion(),
      size = new T.Vector3();
    let day = 2,
      vaccine = false,
      clock = 0;
    camera.position.set(0, 0.5, 10.6);
    S.orbit.target.set(0, 0.1, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    S.orbit.minAzimuthAngle = -1;
    S.orbit.maxAzimuthAngle = 1;
    scene.add(germs, cells, rings);
    // one of each beside its name, so nobody has to go by colour alone
    scene.add(
      lifeMesh(T, germs.geometry, germs.material, [-4.75, 3, 0]),
      lifeMesh(T, cells.geometry, cells.material, [-2.75, 3, 0], [0.8, 0.8, 0.8]),
    );
    S.label("Germs", [-3.95, 3, 0], 0.6);
    S.label("Defenders", [-1.6, 3, 0], 0.6);
    const memoryName = S.label("Memory cell", [0, 0, 0], 0.55);
    // a model of one illness: how many germs, and how many defenders who fit this germ, on each day
    const germCount = (t, v) => (v ? 12 * Math.exp(-(((t - 1.5) / 1) ** 2)) : 100 * Math.exp(-(((t - 6) / 2.2) ** 2))),
      ready = (t, v) => 1 / (1 + Math.exp(-(t - (v ? 1.2 : 6.5)) / (v ? 0.4 : 0.9))),
      leaving = (t, v) => 1 - 0.7 / (1 + Math.exp(-(t - (v ? 6 : 11))));
    const draw = () => {
      const nGerms = Math.round((germCount(day, vaccine) / 100) * 44),
        nCells = Math.max(3, Math.round(16 * ready(day, vaccine) * leaving(day, vaccine))),
        memory = vaccine || day > 9.5,
        wob = (i, k) => 0.07 * Math.sin(clock * 1.5 + i * 1.9 + k),
        { g, W, H } = board,
        L = 14,
        B = H - 44,
        x = (t) => L + (t / SPAN) * (W - L - 12),
        y = (v) => B - (v / 110) * (B - 14);
      germAt.forEach((p, i) => {
        at.set(p.x + wob(i, 0), p.y + wob(i, 2), p.z);
        germs.setMatrixAt(i, m.compose(at, q, size.setScalar(i < nGerms ? 1 : 0)));
      });
      cellAt.forEach((p, i) => {
        at.set(p.x + wob(i, 3), p.y + wob(i, 5), p.z);
        // with no memory, the first three are defenders who have not met this germ: they wait, small, until they find the fit
        cells.setMatrixAt(
          i,
          m.compose(at, q, size.setScalar(i < nCells ? (i < 3 && !memory && day < 5 ? 0.7 : 1) : 0)),
        );
        if (i < 3) rings.setMatrixAt(i, m.compose(at, q, size.setScalar(memory ? 1 : 0)));
      });
      germs.instanceMatrix.needsUpdate = cells.instanceMatrix.needsUpdate = rings.instanceMatrix.needsUpdate = true;
      memoryName.visible = memory;
      memoryName.position.set(cellAt[0].x, cellAt[0].y + 0.62, cellAt[0].z);
      g.clearRect(0, 0, W, H);
      g.fillStyle = "rgba(8,14,32,.85)";
      g.fillRect(0, 0, W, H);
      g.font = "600 24px sans-serif";
      g.textBaseline = "top";
      g.fillStyle = "#fff";
      g.textAlign = "left";
      g.fillText("How many germs", L + 6, 10);
      g.textAlign = "center";
      for (let t = 0; t <= SPAN; t += 7) g.fillText(t === SPAN ? "day 14" : t, Math.min(x(t), W - 50), B + 8);
      g.strokeStyle = "#ffd54a";
      g.lineWidth = 2;
      g.setLineDash([8, 8]);
      g.beginPath();
      g.moveTo(L, y(ILL));
      g.lineTo(W - 12, y(ILL));
      g.stroke();
      g.fillStyle = "#ffd54a";
      g.textAlign = "right";
      g.textBaseline = "bottom";
      g.fillText("feels ill above", W - 16, y(ILL) - 4);
      // both stories: the one chosen as a solid line, the other one faint
      for (const v of [!vaccine, vaccine]) {
        g.strokeStyle = v === vaccine ? "#ff7a70" : "rgba(255,255,255,.4)";
        g.lineWidth = v === vaccine ? 5 : 3;
        g.setLineDash(v === vaccine ? [] : [6, 8]);
        g.beginPath();
        for (let t = 0; t <= SPAN; t += 0.1) g.lineTo(x(t), y(germCount(t, v)));
        g.stroke();
      }
      g.setLineDash([]);
      g.strokeStyle = "#fff";
      g.lineWidth = 2;
      g.beginPath();
      g.moveTo(x(day), 40);
      g.lineTo(x(day), B);
      g.stroke();
      board.done();
      S.say(
        (vaccine
          ? day < 1
            ? "A vaccine, given earlier, showed the body a harmless piece of this germ. Memory cells (gold rings) were made then, with no illness. Now the real germ arrives."
            : day < 4
              ? "The memory cells know this germ at once. Within hours they multiply, and the germs never become many."
              : "Stopped early. The person may not feel ill at all, and the memory cells stay on."
          : day < 3
            ? "A new germ arrives. No defender cell has met this germ before. The germs multiply while the defence searches for cells who fit."
            : day < 8.5
              ? "It takes days to make enough defenders who fit. Meanwhile the germs are many, and the person feels ill."
              : "The defenders win. Most of them then die away, but a few stay for years as memory cells (gold rings), ready for next time.") +
          " (A model. Real germs and vaccines differ, and some protection fades with time.)",
      );
    };
    body3Clock(S, "Days since the germ arrived", [0, SPAN, day, 0.1], "", 1, (v) => {
      day = v;
      draw();
    });
    S.toggle("Vaccinated earlier", vaccine, (on) => {
      vaccine = on;
      draw();
    });
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      draw();
    });
  },
};
