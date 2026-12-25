/* 3D scenes about animals, plants, sorting living beings and what life is (list: app/content/3d_sims/MASTER.md).
   Engine and the way a scene is written: 12-sim-engine.js. Small pieces shared by the scenes in this file start with `nat`. */
const natMesh = (T, geo, color, pos, scale, opacity) => lifeMesh(T, geo, lifeMat(T, color, opacity), pos, scale);
const natBall = (T, r, color, pos, scale, opacity) =>
  natMesh(T, new T.SphereGeometry(r, 20, 14), color, pos, scale, opacity);
// a round bar between two points
const natRod = (T, a, b, r, color) => {
  const va = new T.Vector3(...a),
    vb = new T.Vector3(...b),
    m = new T.Mesh(new T.CylinderGeometry(r, r, va.distanceTo(vb), 8), lifeMat(T, color));
  m.position.copy(va).add(vb).multiplyScalar(0.5);
  m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), vb.sub(va).normalize());
  return m;
};
// the same "chance" numbers every time, so Start again gives the same picture
const natRandom = (seed) => () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646;
const natMix = (a, b, t) => a + (b - a) * Math.max(0, Math.min(1, t));
// a row of buttons where one is chosen: natChoice(S, ["A", "B"], 0, (i) => …) gives pick(i)
const natChoice = (S, names, start, fn) => {
  const pick = (i) => {
      elfChosen(bts, i);
      fn(i);
    },
    bts = S.buttons(names.map((n, i) => [n, () => pick(i)]));
  pick(start);
  return pick;
};
// a Play button that moves a slider from lo to hi and round again; for a child who asked for less motion it steps instead
const natPlay = (S, slider, [lo, hi], seconds, now) => {
  let on = false;
  S.buttons([
    [
      S.calm ? "Next step ▶" : "▶ Play",
      (bt) => {
        if (S.calm) return slider.set(now() >= hi ? lo : Math.min(hi, now() + (hi - lo) / 8));
        on = !on;
        bt.textContent = on ? "⏸ Pause" : "▶ Play";
      },
    ],
  ]);
  S.frame((dt) => on && slider.set(now() >= hi ? lo : Math.min(hi, now() + (dt * (hi - lo)) / seconds)));
};
// the hour in a child's words: 15 gives "3 in the afternoon"
const natHour = (h) => {
  const n = Math.round(h) % 24;
  return n === 0
    ? "Midnight"
    : n === 12
      ? "Noon"
      : `${n % 12} ${n < 5 ? "at night" : n < 12 ? "in the morning" : n < 17 ? "in the afternoon" : n < 20 ? "in the evening" : "at night"}`;
};
// a flat floor
const natFloor = (T, color, [w, d], [x, y, z]) => natMesh(T, new T.BoxGeometry(w, 0.2, d), color, [x, y - 0.1, z]);
// a simple bird looking along +x, feet at y = 0: { g, head, wings, tail }
const natBird = (T, { body = 0x1d1f24, collar, beak = 0x2a2a2a, size = 1 }) => {
  const g = new T.Group(),
    head = new T.Group(),
    wings = [1, -1].map((s) => natBall(T, 0.42, body, [-0.05, 0.98, s * 0.42], [1.2, 0.5, 0.25])),
    tail = natMesh(T, new T.BoxGeometry(0.8, 0.07, 0.32), body, [-1, 0.85, 0]),
    bill = natMesh(T, new T.ConeGeometry(0.1, 0.42, 10), beak, [0.62, 0.1, 0]);
  bill.rotation.z = -Math.PI / 2;
  head.add(natBall(T, 0.3, body, [0.22, 0.14, 0]), bill);
  for (const s of [1, -1]) head.add(natBall(T, 0.05, 0xffffff, [0.36, 0.22, s * 0.22]));
  head.position.set(0.55, 1.12, 0);
  tail.rotation.z = 0.2;
  g.add(natBall(T, 0.5, body, [0, 0.9, 0], [1.5, 1, 1]), head, tail, ...wings);
  if (collar) g.add(natBall(T, 0.34, collar, [0.5, 1.08, 0], [1, 1.1, 1.05]));
  for (const s of [1, -1]) g.add(natRod(T, [0.1, 0.5, s * 0.16], [0.1, 0, s * 0.16], 0.035, 0x8a6a3a));
  g.scale.setScalar(size);
  return { g, head, wings, tail };
};

// a name tag: long words get a bigger tag so they are not shrunk too small to read (tags are made for a view 10.5 away;
// natFit sizes them for the real view)
const natName = (S, text, at, h = 0.62) => S.label(text, at, h * Math.max(1, text.length / 12.5));
// sizes a name tag for a view d away; it can be called again when the view moves
const natFit = (tag, d) => {
  const f = d / 10.5 / (tag.userData.fit || 1);
  tag.scale.multiplyScalar(f);
  tag.userData.tw *= f;
  tag.userData.fit = d / 10.5;
};
// moves the view so that what the scene shows sits in the top two thirds of the picture, clear of the text panel
const natUp = (S) => {
  const { camera, orbit, T } = S,
    up = new T.Vector3(0, 1, 0);
  camera.lookAt(orbit.target);
  up.applyQuaternion(camera.quaternion).multiplyScalar(-0.145 * camera.position.distanceTo(orbit.target));
  camera.position.add(up);
  orbit.target.add(up);
};
// natUp, and every name tag sized for the view (for a scene whose view does not move by itself)
const natLift = (S) => {
  const d = S.camera.position.distanceTo(S.orbit.target);
  natUp(S);
  S.scene.children.filter((o) => o.userData.set).forEach((tag) => natFit(tag, d));
};

/* ---------- How animals learn: the crow and the tube ---------- */
const CROW_TUBE = { r: 0.5, h: 3.1, start: 1.3, reach: 2.4, stone: 0.22 };
SIMS["crow-tube"] = {
  title: "The crow and the tube of water",
  run(S) {
    const { T, scene, camera } = S,
      C = CROW_TUBE,
      area = Math.PI * C.r * C.r,
      stoneRise = ((4 / 3) * Math.PI * C.stone ** 3) / area, // how far one sunk stone lifts the water
      corkRise = stoneRise * 0.24, // a floating cork only pushes aside water as heavy as the cork
      glass = new T.Mesh(
        new T.CylinderGeometry(C.r + 0.04, C.r + 0.04, C.h, 32, 1, true),
        new T.MeshStandardMaterial({ color: 0xcfe8ff, transparent: true, opacity: 0.22, side: T.DoubleSide }),
      ),
      water = natMesh(T, new T.CylinderGeometry(C.r, C.r, 1, 32), 0x3b8fe0, [0, 0, 0], [1, 1, 1], 0.6),
      sand = natMesh(T, new T.CylinderGeometry(C.r, C.r, C.start, 32), 0xd9b56c, [0, C.start / 2, 0]),
      float = new T.Group(),
      line = natMesh(T, new T.TorusGeometry(C.r + 0.07, 0.025, 8, 40), 0xffffff, [0, C.reach, 0]),
      things = [],
      crow = natBird(T, { collar: 0x7c8086, size: 0.95 }),
      perch = natMesh(T, new T.BoxGeometry(1.5, C.reach + 0.55, 1.2), 0x8a6a48, [1.75, (C.reach + 0.55) / 2, 0]);
    glass.position.y = C.h / 2;
    line.rotation.x = Math.PI / 2;
    float.add(
      natMesh(T, new T.CylinderGeometry(0.16, 0.16, 0.1, 16), 0xc9a26b, [0, 0, 0]),
      natMesh(T, new T.CapsuleGeometry(0.05, 0.22, 4, 8), 0xff8f9c, [0, 0.1, 0]),
    );
    float.children[1].rotation.z = Math.PI / 2;
    crow.g.position.set(1.45, C.reach + 0.55, 0);
    crow.g.rotation.y = Math.PI;
    for (let i = 0; i < 24; i++) {
      const m = natMesh(T, new T.SphereGeometry(C.stone, 7, 5), 0x8d9096, [0, 0, 0]);
      things.push(m);
      scene.add(m);
    }
    scene.add(natFloor(T, 0x5d7f56, [7, 4], [0.5, 0, 0]), glass, water, sand, float, line, crow.g, perch);
    natName(S, "Beak reaches here", [-2.4, C.reach + 0.45, 0]);
    natName(S, "House crow", [1.6, C.reach + 2.0, 0]);
    natName(S, "Glass tube", [-1.5, C.h + 0.35, 0]);
    natName(S, "Rock", [2.9, 1.2, 0.8]);
    const worm = natName(S, "Worm on a float", [-2.7, C.start, 0]),
      waterName = natName(S, "Water", [0, 1.0, 0.9]),
      heapName = natName(S, "Stones", [0, 0.3, 0.9]);
    camera.position.set(-0.6, 2.9, 12.8);
    S.orbit.target.set(0.3, 1.9, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 14;
    natLift(S);
    let n = 6,
      kind = 0;
    const draw = () => {
      const top = C.start + (kind === 0 ? n * stoneRise : kind === 1 ? n * corkRise : 0),
        got = top >= C.reach;
      water.visible = kind < 2;
      sand.visible = kind === 2;
      water.scale.y = top;
      water.position.y = top / 2;
      things.forEach((m, i) => {
        const layer = Math.floor(i / 3),
          a = (i % 3) * 2.094 + layer * 1.047,
          // stones sink to the bottom (or lie on the sand); corks float in a heap on the water
          y =
            kind === 0
              ? C.stone + layer * 0.3
              : kind === 1
                ? top + 0.05 + layer * 0.3
                : C.start + C.stone + layer * 0.3;
        m.visible = i < n && y < C.h;
        m.position.set(Math.cos(a) * 0.26, y, Math.sin(a) * 0.26);
        m.material.color.set(kind === 1 ? 0xcaa06a : 0x8d9096);
      });
      float.position.set(0, kind === 2 ? C.start + 0.05 : top + 0.02, 0);
      worm.position.y = Math.min(float.position.y - 0.3, C.reach - 0.8);
      waterName.userData.set(kind === 2 ? "Sand" : "Water");
      waterName.position.y = Math.max(1.15, top - 0.45);
      heapName.userData.set(kind === 1 ? "Corks" : "Stones");
      crow.head.rotation.z = got ? -1.1 : -0.35;
      const tail = got ? "The worm is in reach!" : "The worm is still too low.";
      S.say(
        kind === 0
          ? `${n} stones in: each sinks and pushes the water up. ${tail} Crows do this in tests; scientists still argue whether they know why.`
          : kind === 1
            ? `${n} corks in. Corks float, so they push aside little water and it hardly rises. ${tail} In tests, crows mostly chose things that sink.`
            : `${n} stones on sand. Sand cannot flow round them, so nothing rises. ${tail} In tests, crows chose water over sand.`,
      );
    };
    S.slider("How many dropped in", [0, 24, 6, 1], "", (v) => {
      n = v;
      draw();
    });
    natChoice(S, ["Stones", "Light corks", "Stones on sand"], 0, (i) => {
      kind = i;
      draw();
    });
  },
};

/* ---------- Born knowing: turtle hatchlings and the lights ---------- */
SIMS["turtle-run"] = {
  title: "Which way to the sea?",
  run(S) {
    const { T, scene, camera } = S,
      STEPS = 120,
      LAMP = [4.6, 0, -1.2],
      rnd = natRandom(41),
      babies = [],
      lampLight = new T.PointLight(0xffd27a, 0, 14, 1.2),
      glow = new T.Mesh(
        new T.PlaneGeometry(4.6, 3),
        new T.MeshBasicMaterial({ color: 0xbfd4ff, transparent: true, opacity: 0.4 }),
      ),
      bulb = new T.Mesh(new T.SphereGeometry(0.22, 16, 12), new T.MeshBasicMaterial({ color: 0xffd27a })),
      hood = natMesh(T, new T.ConeGeometry(0.5, 0.45, 16, 1, true), 0x2c2f38, [LAMP[0], 2.75, LAMP[2]]);
    S.ambient.intensity = 0.55;
    S.sun.intensity = 0.7;
    S.sun.color.set(0xa9c4ff);
    S.sun.position.set(-8, 6, 0);
    glow.position.set(-5.8, 0.02, 0);
    glow.rotation.x = -Math.PI / 2; // moonlight lying on the water
    bulb.position.set(LAMP[0], 2.5, LAMP[2]);
    lampLight.position.copy(bulb.position);
    hood.material.side = T.DoubleSide;
    scene.add(
      natFloor(T, 0xcdb98a, [7.6, 7], [0.3, 0, 0]),
      natFloor(T, 0x1d417a, [5, 7], [-6, -0.04, 0]),
      natFloor(T, 0x3c4a34, [2.2, 7], [5.6, 0.12, 0]),
      natBall(T, 0.45, 0xf3f1e4, [-7.4, 2.6, -3]),
      natRod(T, [LAMP[0], 0, LAMP[2]], [LAMP[0], 2.5, LAMP[2]], 0.06, 0x555a66),
      natBall(T, 0.45, 0xb9a57a, [1.6, -0.05, 0.2], [1, 0.25, 1]),
      glow,
      bulb,
      lampLight,
      hood,
    );
    for (let i = 0; i < 12; i++) {
      const g = new T.Group(),
        shell = 0x3d4a3e;
      g.scale.setScalar(1.7);
      g.add(natBall(T, 0.16, shell, [0, 0.08, 0], [1.25, 0.5, 1]), natBall(T, 0.07, 0x55624f, [0.22, 0.09, 0]));
      for (const [fx, fz] of [
        [0.1, 0.2],
        [0.1, -0.2],
        [-0.14, 0.15],
        [-0.14, -0.15],
      ])
        g.add(natBall(T, 0.09, 0x55624f, [fx, 0.04, fz], [0.7, 0.2, 1.3]));
      scene.add(g);
      babies.push({
        g,
        z0: (rnd() - 0.5) * 1.2,
        x0: 1.6 + (rnd() - 0.5) * 0.6,
        pull: 0.45 + rnd() * 1.1,
        wob: rnd() * 6,
        path: [],
      });
    }
    natName(S, "Sea", [-5.4, 0.5, 2.4]);
    natName(S, "Moon", [-7.4, 3.5, -3]);
    natName(S, "Bright sea sky", [-5.9, 1.2, -3]);
    natName(S, "Odisha beach", [0.6, 0.4, 3.0]);
    natName(S, "Nest", [1.6, 0.5, -2.6]);
    natName(S, "Street lamp", [LAMP[0], 3.5, LAMP[2]]);
    natName(S, "Road", [5.6, 0.5, 2.6]);
    const babyName = natName(S, "Hatchlings", [0, 0, 0]);
    camera.position.set(-0.7, 11.2, 14.4);
    S.orbit.target.set(-0.7, 0, 0.8);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = 1.45;
    natLift(S);
    let lamp = 7,
      shade = false,
      time = 7;
    // every hatchling turns to where the low light is brightest: the sky over the sea pulls one way, the lamp the other
    const walk = () => {
      const power = (lamp / 10) * (shade ? 0.12 : 1) * 1.5;
      for (const b of babies) {
        let [x, z] = [b.x0, b.z0],
          done = "";
        b.path = [];
        for (let s = 0; s <= STEPS; s++) {
          b.path.push([x, z, done]);
          if (done) continue;
          const lx = LAMP[0] - x,
            lz = LAMP[2] - z,
            d = Math.hypot(lx, lz),
            w = (power * b.pull) / (1 + (d / 4.5) ** 2),
            dx = -1 + (w * lx) / d + Math.sin(s * 0.3 + b.wob) * 0.35,
            dz = (w * lz) / d + Math.cos(s * 0.23 + b.wob) * 0.35,
            len = Math.hypot(dx, dz) || 1;
          x += (dx / len) * 0.075;
          z = Math.max(-3.2, Math.min(3.2, z + (dz / len) * 0.075));
          if (x < -3.6) done = "sea";
          else if (d < 0.6 + b.pull * 0.5 || x > 4) done = "lamp";
        }
        b.end = b.path[STEPS][2];
      }
    };
    const draw = () => {
      const s = Math.round((time / 10) * STEPS);
      let sea = 0,
        lost = 0;
      for (const b of babies) {
        const [x, z, done] = b.path[s],
          [px, pz] = b.path[Math.max(0, s - 3)];
        b.g.position.set(x, 0, z);
        if (s > 2 && (x !== px || z !== pz)) b.g.rotation.y = Math.atan2(-(z - pz), x - px);
        else if (s <= 2) b.g.rotation.y = Math.PI;
        b.g.visible = done !== "sea";
        if (done === "sea") sea++;
        if (done === "lamp") lost++;
      }
      const first = babies.find((b) => b.g.visible);
      babyName.visible = !!first;
      if (first) babyName.position.set(first.g.position.x, 0.9, first.g.position.z + 1.1);
      lampLight.intensity = lamp * (shade ? 1.2 : 3);
      bulb.material.color.setScalar(1).multiplyScalar(0.25 + lamp * 0.075);
      bulb.material.color.b *= 0.5;
      hood.visible = shade;
      const lampSays =
        lamp === 0
          ? "The lamp is off."
          : shade
            ? "The hood keeps the lamp's light off the beach."
            : `The lamp is on (${lamp} of 10).`;
      S.say(
        `${lampSays} After ${time} minutes, ${sea} of 12 olive ridley hatchlings are in the sea and ${lost} went to the lamp. They crawl toward the brightest low light, usually the sky over the sea.`,
      );
    };
    S.slider("Street lamp", [0, 10, 7, 1], "", (v) => {
      lamp = v;
      walk();
      draw();
    });
    const clock = S.slider("Minutes since hatching", [0, 10, 7, 0.25], "", (v) => {
      time = v;
      draw();
    });
    S.toggle("Hood on the lamp", false, (on) => {
      shade = on;
      walk();
      draw();
    });
    natPlay(S, clock, [0, 10], 9, () => time);
  },
};

/* ---------- Finding food and staying alive: hide the caterpillar ---------- */
const HIDE_PLACES = [
  { name: "On green leaves", base: [74, 150, 58], word: "green leaves" },
  { name: "On brown bark", base: [124, 86, 52], word: "brown bark" },
];
const HIDE_YELLOW = [185, 177, 60]; // the colour half way along the slider
// a picture of many leaves (or flakes of bark) in shades near one colour
const hideGround = (T, [r, g, b]) => {
  const c = document.createElement("canvas"),
    x = c.getContext("2d"),
    rnd = natRandom(7);
  c.width = c.height = 512;
  x.fillStyle = `rgb(${r * 0.8},${g * 0.8},${b * 0.8})`;
  x.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 260; i++) {
    const k = 0.72 + rnd() * 0.5;
    x.fillStyle = `rgb(${r * k},${g * k},${b * k})`;
    x.beginPath();
    x.ellipse(rnd() * 512, rnd() * 512, 26 + rnd() * 30, 9 + rnd() * 10, rnd() * Math.PI, 0, 2 * Math.PI);
    x.fill();
  }
  return new T.CanvasTexture(c);
};
SIMS["hide-the-caterpillar"] = {
  title: "Hide the caterpillar",
  run(S) {
    const { T, scene, camera } = S,
      rnd = natRandom(19),
      skin = new T.MeshStandardMaterial({ roughness: 0.8 }),
      floor = new T.Mesh(new T.PlaneGeometry(9, 6.6), new T.MeshStandardMaterial({ roughness: 1 })),
      maps = HIDE_PLACES.map((p) => hideGround(T, p.base)),
      bird = natBird(T, { body: 0x6a4a2c, beak: 0xe0a030, size: 0.8 }),
      cats = [],
      order = [3, 8, 0, 6, 1, 9, 4, 7, 2, 5]; // who is spotted first, second, third…
    floor.rotation.x = -Math.PI / 2;
    bird.g.position.set(-4.2, 0, -2.6);
    bird.g.rotation.y = -0.6;
    scene.add(floor, bird.g);
    for (let i = 0; i < 10; i++) {
      const g = new T.Group(),
        ring = natMesh(T, new T.TorusGeometry(0.55, 0.035, 8, 32), 0xffffff, [0, 0.05, 0]),
        segs = [];
      for (let k = 0; k < 6; k++) {
        const m = new T.Mesh(new T.SphereGeometry(0.11, 12, 8), skin);
        m.position.set((k - 2.5) * 0.15, 0.1, 0);
        segs.push(m);
        g.add(m);
      }
      ring.rotation.x = Math.PI / 2;
      g.add(ring);
      g.position.set(-3.4 + (i % 5) * 1.7 + (rnd() - 0.5) * 0.9, 0, (i < 5 ? -1.5 : 1.4) + (rnd() - 0.5) * 1.6);
      g.rotation.y = rnd() * Math.PI;
      scene.add(g);
      cats.push({ g, segs, ring, luck: (order[i] + 0.5) / 10, wave: rnd() * 6 });
    }
    natName(S, "Hunting bird", [-4.2, 1.9, -2.6]);
    natName(S, "Caterpillar", [cats[3].g.position.x, 0.8, cats[3].g.position.z + 0.45]);
    natName(S, "Ring: spotted", [3.6, 0.5, -2.7]);
    const groundName = natName(S, "Green leaves", [-2.7, 0.3, 3.1]);
    scene.add(natMesh(T, new T.TorusGeometry(0.55, 0.035, 8, 32), 0xffffff, [3.6, 0.05, -2.2]).rotateX(Math.PI / 2));
    camera.position.set(0, 10.8, 6.2);
    S.orbit.target.set(0, 0, 0.1);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = 1.3;
    natLift(S);
    let hue = 3,
      place = 0,
      moving = false;
    const draw = () => {
      const [from, to] = hue <= 5 ? [HIDE_PLACES[0].base, HIDE_YELLOW] : [HIDE_YELLOW, HIDE_PLACES[1].base],
        col = from.map((c, i) => natMix(c, to[i], (hue <= 5 ? hue : hue - 5) / 5)),
        gap = Math.hypot(...col.map((c, i) => c - HIDE_PLACES[place].base[i])) / 110, // how different the two colours are
        seen = Math.min(1, 0.1 + gap * 0.95 + (moving ? 0.35 : 0)),
        found = cats.filter((c) => (c.ring.visible = c.luck < seen)).length;
      skin.color.setRGB(col[0] / 255, col[1] / 255, col[2] / 255, T.SRGBColorSpace);
      floor.material.map = maps[place];
      floor.material.needsUpdate = true;
      groundName.userData.set(place ? "Brown bark" : "Green leaves");
      S.say(
        `In one minute the bird found ${found} of 10 caterpillars (ringed). ${
          found <= 3
            ? "Their colour matches the " + HIDE_PLACES[place].word + ": camouflage."
            : found >= 8
              ? "Their colour stands out against the " + HIDE_PLACES[place].word + "."
              : "Some match well enough to be missed."
        }${moving ? " Wriggling gives them away." : ""}`,
      );
    };
    S.slider("Caterpillar colour: green to brown", [0, 10, 3, 1], "", (v) => {
      hue = v;
      draw();
    });
    natChoice(
      S,
      HIDE_PLACES.map((p) => p.name),
      0,
      (i) => {
        place = i;
        draw();
      },
    );
    S.toggle("Caterpillars wriggle", false, (on) => {
      moving = on;
      draw();
    });
    S.frame((dt, t) => {
      for (const c of cats)
        c.segs.forEach((m, k) => (m.position.z = moving && !S.calm ? Math.sin(t * 5 + k * 0.9 + c.wave) * 0.07 : 0));
    });
  },
};

/* ---------- Animal minds: brains side by side ---------- */
// brains as balls with the same volume as the real brain; 1 unit is about 1 cm. Weights: elephant about 5 kg, human
// about 1.35 kg, house crow about 10 g, honeybee about 1 mg.
const BRAINS = [
  { name: "Elephant", x: 0, r: 10.6, zoom: 0, col: 0xe6a6a0, grams: "about 5 kilograms" },
  { name: "Human", x: 19, r: 6.9, zoom: 14, col: 0xeab0a6, grams: "about 1.3 kilograms" },
  { name: "Crow", x: 28, r: 1.34, zoom: 52, col: 0xe2a59c, grams: "about 10 grams" },
  { name: "Bee", x: 30.2, r: 0.062, zoom: 100, col: 0xe8c58a, grams: "about 1 milligram" },
];
SIMS["brain-line-up"] = {
  title: "Brain line-up: is bigger cleverer?",
  run(S) {
    const { T, scene, camera } = S,
      names = BRAINS.map((b) => {
        const g = new T.Group();
        // two halves side by side, with a groove between
        for (const s of [1, -1]) g.add(natBall(T, b.r, b.col, [0, 0, s * b.r * 0.32], [1.05, 0.9, 0.66]));
        g.position.set(b.x, b.r * 0.9, 0);
        scene.add(g);
        return natName(S, b.name, [b.x, 0, 0]);
      }),
      seed = natBall(T, 0.15, 0xf0e2c0, [30.55, 0.05, 0], [1, 0.33, 0.6]),
      seedName = natName(S, "Sesame seed", [30.45, 0, 0]);
    scene.add(natFloor(T, 0x39465f, [60, 30], [14, 0, 0]), seed);
    S.orbit.enableZoom = false;
    let zoom = 0,
      numbers = false;
    const at = () => BRAINS.reduce((a, b) => (Math.abs(b.zoom - zoom) < Math.abs(a.zoom - zoom) ? b : a));
    const draw = () => {
      const t = zoom / 100,
        dist = 62 * (0.75 / 62) ** t,
        tx = t < 0.5 ? natMix(13, 28, t * 2) : natMix(28, 30.3, (t - 0.5) * 2),
        ty = natMix(7, 0.08, t ** 0.5),
        dir = camera.position.clone().sub(S.orbit.target).normalize();
      if (!Number.isFinite(dir.x) || dir.lengthSq() < 0.5) dir.set(0, 0.25, 1).normalize();
      S.orbit.target.set(tx, ty, 0);
      camera.position.copy(S.orbit.target).addScaledVector(dir, dist);
      S.orbit.minDistance = S.orbit.maxDistance = dist;
      camera.near = dist / 50;
      camera.updateProjectionMatrix();
      natUp(S);
      // the name tags keep the same size on the screen, above each brain that is big enough to see
      const tag = (dist * 0.62) / 10.5;
      names.forEach((n, i) => {
        const { x, r } = BRAINS[i];
        n.visible = dist > r * 1.6 && r / dist > 0.02;
        n.position.set(x, r * 1.8 + tag * 0.9, 0);
        natFit(n, dist);
      });
      seedName.visible = dist < 3;
      seedName.position.set(30.45, -tag * 0.7, 0);
      natFit(seedName, dist);
      const b = at(),
        w = numbers ? ` (${b.grams})` : "";
      S.say(
        (b.name === "Elephant"
          ? `The elephant's brain${w} is the biggest here, far bigger than ours. Elephants remember far-off water and know themselves in a mirror.`
          : b.name === "Human"
            ? `A human brain${w} is smaller than an elephant's. Zoom in to find the crow and the bee.`
            : b.name === "Crow"
              ? `A crow's brain${w} would sit on a spoon, yet some crows make hooked tools. Small nerve cells packed close let many fit in.`
              : `A honeybee's brain${w} is smaller than a sesame seed, yet bees learn colours and smells and tell each other where flowers are.`) +
          " (Sizes are true to each other; shapes are simple balls.)",
      );
    };
    camera.position.set(13, 22, 66);
    S.orbit.target.set(13, 7, 0);
    const slider = S.slider("Zoom in", [0, 100, 0, 1], "", (v) => {
      zoom = v;
      draw();
    });
    S.buttons(BRAINS.map((b) => [b.name, () => slider.set(b.zoom)]));
    S.toggle("Show weights", false, (on) => {
      numbers = on;
      draw();
    });
  },
};

/* ---------- Animals around us: a burrow on a hot day ---------- */
// the ground in the sun and the air deep in a burrow through one summer day in the Thar desert, in °C. The numbers are
// made to be like real ones (sand in the sun can pass 60 °C; half a metre down the day's swing is about a degree).
const burrowGround = (h) => {
  const day = h >= 6.5 && h <= 20,
    base = day ? natMix(22, 24, (h - 6.5) / 13.5) : natMix(24, 22, ((h + 4) % 24) / 10.5);
  return base + (day ? 37 * Math.sin((Math.PI * (h - 6.5)) / 13.5) ** 1.3 : 0);
};
const burrowDeep = (h) => 31 + Math.sin((2 * Math.PI * (h - 16)) / 24);
const burrowWord = (t) => (t < 27 ? "cool" : t < 35 ? "warm" : t < 45 ? "hot" : "burning hot");
SIMS["burrow-cool"] = {
  title: "A burrow on a hot day",
  run(S) {
    const { T, scene, camera } = S,
      top = natMesh(T, new T.BoxGeometry(9, 0.16, 2.6), 0xd9c08a, [0, 0, -1.3]),
      sun = new T.Mesh(new T.SphereGeometry(0.45, 20, 14), new T.MeshBasicMaterial({ color: 0xffd23d })),
      room = natBall(T, 0.75, 0x4a3524, [1.6, -2.3, 0.02], [1.25, 0.8, 0.12]),
      gerbil = new T.Group(),
      fur = 0xc9a36a,
      hole = [-2.2, 0, 0.05],
      bend = [-0.6, -1.5, 0.05];
    gerbil.add(
      natBall(T, 0.3, fur, [0, 0.26, 0], [1.4, 0.9, 0.9]),
      natBall(T, 0.2, fur, [0.42, 0.36, 0]),
      natBall(T, 0.04, 0x111111, [0.55, 0.42, 0.14]),
      natBall(T, 0.08, 0xb98d5a, [0.36, 0.56, 0.12]),
      natBall(T, 0.08, 0xb98d5a, [0.36, 0.56, -0.12]),
      natRod(T, [-0.38, 0.2, 0], [-0.95, 0.42, 0], 0.03, 0xb98d5a),
    );
    scene.add(
      natMesh(T, new T.BoxGeometry(9, 3.6, 2.6), 0x8a6844, [0, -1.88, -1.3]),
      top,
      sun,
      room,
      natRod(T, hole, bend, 0.24, 0x4a3524),
      natRod(T, bend, [1.2, -2.2, 0.05], 0.24, 0x4a3524),
      natBall(T, 0.24, 0x4a3524, bend),
      gerbil,
    );
    const groundName = mechText(S, [1.8, 0.75, 0], 0.011, 2),
      deepName = mechText(S, [3.3, -3.0, 0.3], 0.011, 2);
    natName(S, "Burrow tunnel", [-0.2, -0.75, 0.3]);
    natName(S, "Nest room", [-1.1, -3.0, 0.3]);
    natName(S, "Sand and soil", [-2.9, -1.9, 0.3]);
    const sunName = natName(S, "Sun", [0, 0, 0]),
      gerbilName = natName(S, "Desert gerbil", [0, 0, 0]);
    camera.position.set(0, 1.2, 11);
    S.orbit.target.set(0, -0.7, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    natLift(S);
    let hour = 14,
      numbers = false;
    const draw = () => {
      const g = burrowGround(hour),
        d = burrowDeep(hour),
        up = Math.sin((Math.PI * (hour - 6.5)) / 13.5),
        day = hour >= 6.5 && hour <= 20,
        out = day && g < 40,
        num = (t) => (numbers ? `, about ${Math.round(t)} °C` : "");
      sun.visible = day;
      sun.position.set(-4 * Math.cos((Math.PI * (hour - 6.5)) / 13.5), 1.2 + up * 1.2, -2.5);
      S.sun.position.copy(sun.position);
      S.sun.intensity = day ? 0.6 + up * 1.8 : 0.15;
      S.ambient.intensity = day ? 1.1 : 0.55;
      top.material.color.set(0xd9c08a).lerp(new T.Color(0xff5a2a), natMix(0, 1, (g - 30) / 30));
      gerbil.position.set(out ? -3.3 : 1.5, out ? 0.08 : -2.75, out ? -0.6 : 0.2);
      gerbilName.position.set(gerbil.position.x, gerbil.position.y + 1.0, 0.4);
      sunName.visible = day;
      sunName.position.set(sun.position.x, sun.position.y + 0.9, sun.position.z);
      groundName.set(["Ground: " + burrowWord(g), ...(numbers ? [`about ${Math.round(g)} °C`] : [])]);
      deepName.set(["Burrow: " + burrowWord(d), ...(numbers ? [`about ${Math.round(d)} °C`] : [])]);
      S.say(
        `${natHour(hour)}. Open ground: ${burrowWord(g)}${num(g)}. Deep in the burrow: ${burrowWord(d)}${num(d)}, hardly changing all day. ${
          out
            ? "The desert gerbil is out feeding while the ground is not too hot."
            : day
              ? "The gerbil rests below, where the soil keeps the Sun's heat out."
              : "The gerbil sleeps below, where the soil holds some of the day's warmth."
        }${numbers ? " (Made-up numbers, like the Thar in summer.)" : ""}`,
      );
    };
    const clock = S.slider("Hour of the day", [0, 24, 14, 0.5], "", (v) => {
      hour = v;
      draw();
    });
    S.toggle("Show temperatures", false, (on) => {
      numbers = on;
      draw();
    });
    natPlay(S, clock, [0, 24], 16, () => hour);
  },
};

/* ---------- How animals choose partners: the long tail ---------- */
SIMS["long-tail-flight"] = {
  title: "The cost of a long tail",
  run(S) {
    const { T, scene, camera } = S,
      male = natBird(T, { body: 0x17181c, beak: 0x9fb6c9, size: 0.9 }),
      female = natBird(T, { body: 0x9a7a4c, beak: 0xb9a27a, size: 0.6 }),
      feathers = [-0.12, -0.04, 0.04, 0.12].map((z) =>
        natMesh(T, new T.BoxGeometry(1, 0.11, 0.07), 0x17181c, [0, 0, z]),
      ),
      tufts = [],
      bars = [0x7ad36b, 0xff8a4a].map((c, i) => natMesh(T, new T.BoxGeometry(0.5, 1, 0.5), c, [3.0 + i * 1.7, 0, -1])),
      rnd = natRandom(5);
    for (const s of [1, -1]) male.g.add(natBall(T, 0.16, 0xe8452c, [0.2, 1.2, s * 0.36], [1.3, 0.6, 0.5]));
    male.tail.visible = false;
    feathers.forEach((f) => male.g.add(f));
    male.g.position.set(-0.6, 2.3, 0);
    female.g.position.set(-4.3, 0.9, 2);
    female.g.rotation.y = 0.5;
    scene.add(
      natFloor(T, 0x6f9a4a, [12, 6], [0, 0, 0]),
      male.g,
      female.g,
      natRod(T, [-4.3, 0, 2], [-4.3, 0.9, 2], 0.04, 0xb9a35a),
      ...bars,
    );
    for (let i = 0; i < 26; i++) {
      const m = natMesh(T, new T.ConeGeometry(0.09, 0.5 + rnd() * 0.5, 5), 0x9fb85a, [
        rnd() * 12 - 6,
        0.3,
        rnd() * 4.4 - 2.6,
      ]);
      tufts.push(m);
      scene.add(m);
    }
    const tailName = natName(S, "Long tail", [-2.5, 1.0, 0.6]);
    natName(S, "Male widowbird", [-0.6, 4.1, 0]);
    natName(S, "Female", [-4.3, 2.2, 2]);
    natName(S, "Grass", [-4.6, 0.3, -1.6]);
    natName(S, "Chosen", [3.0, 0.45, 0.1]);
    natName(S, "Cost", [4.7, 0.45, 0.1]);
    natName(S, "Model bars", [3.85, 4.0, -1], 0.5);
    camera.position.set(-0.3, 3.2, 11.8);
    S.orbit.target.set(-0.3, 1.8, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    natLift(S);
    let cm = 50;
    // the name tag sits under the middle of the tail, which turns with him
    const tailAt = () => {
      const k = cm / 75,
        a = 0.12 + k * 0.2 + 0.1,
        len = (0.2 + k * 3.6) * 0.55,
        [x, y] = [-0.7 - Math.cos(a) * len, 0.88 - Math.sin(a) * len],
        r = male.g.rotation.z;
      tailName.position.set(
        male.g.position.x + x * Math.cos(r) - y * Math.sin(r),
        male.g.position.y + x * Math.sin(r) + y * Math.cos(r) - 0.6,
        0.6,
      );
    };
    const draw = () => {
      const k = cm / 75; // 0 to 1: no tail to the longest tail tried
      feathers.forEach((f, i) => {
        f.scale.x = 0.2 + k * 3.6;
        // each feather hangs from the same root, a little lower than the one before, like a fan seen from the side
        f.rotation.z = 0.12 + k * 0.2 + i * 0.07;
        f.position.set(
          -0.7 - (Math.cos(f.rotation.z) * f.scale.x) / 2,
          0.88 - (Math.sin(f.rotation.z) * f.scale.x) / 2,
          f.position.z,
        );
      });
      male.g.rotation.z = k * 0.3; // a heavy tail drags: he flies tilted up, and slowly
      tailAt();
      bars.forEach((b, i) => {
        b.scale.y = 0.3 + k * (i ? 2.6 : 2.9);
        b.position.y = b.scale.y / 2;
      });
      S.say(
        cm < 20
          ? `A ${cm} cm tail: easy, fast flying, but females seldom choose a short-tailed male.`
          : cm <= 55
            ? `A ${cm} cm tail, like a real male widowbird in Kenya. He flies slowly and a hunter can spot him, yet females nest most with long-tailed males.`
            : `A ${cm} cm tail, longer than any real one. In 1982 Malte Andersson glued extra tail on males: they won the most nests, but such a tail costs more. (Bars: rough model.)`,
      );
    };
    const slider = S.slider("Tail length", [5, 75, 50, 5], " cm", (v) => {
      cm = v;
      draw();
    });
    S.buttons([
      ["Cut short", () => slider.set(15)],
      ["Real", () => slider.set(50)],
      ["Extra long", () => slider.set(75)],
    ]);
    S.frame((dt, t) => {
      if (S.calm) return;
      const k = cm / 75,
        flap = Math.sin(t * (9 + k * 7)) * 0.7;
      male.wings.forEach((w, i) => (w.rotation.x = (i ? 1 : -1) * flap));
      male.g.position.y = 2.3 + Math.sin(t * 2) * 0.12;
      tailAt();
      for (const m of tufts) m.position.x = m.position.x < -6 ? 6 : m.position.x - dt * (2.6 - k * 1.7); // the grass slides by more slowly when he is slow
    });
  },
};

/* ---------- Keys and kingdoms: the hidden tree ---------- */
// four messages copied from one first message, with a few letters changed at each copying: 1 and 2 are sisters, so are
// 3 and 4 (see the Hidden Tree Test in the lesson)
const HIDDEN_MESSAGES = ["GCTAATTCAAGT", "GCTCATTCAAGG", "TATCAGTCGACT", "GATCAGACGACT"];
const HIDDEN_PAIRS = [
  [0, 1],
  [0, 2],
  [0, 3],
  [1, 2],
  [1, 3],
  [2, 3],
];
const HIDDEN_COLOURS = { A: "#3f9d55", C: "#3f7fd0", G: "#d9a520", T: "#d0503f" };
SIMS["hidden-tree"] = {
  title: "The hidden family tree",
  run(S) {
    const { T, scene, camera } = S,
      faces = {},
      rows = [],
      tree = new T.Group(),
      marks = [];
    for (const [l, col] of Object.entries(HIDDEN_COLOURS)) {
      const c = document.createElement("canvas"),
        x = c.getContext("2d");
      c.width = c.height = 64;
      x.fillStyle = col;
      x.fillRect(0, 0, 64, 64);
      x.fillStyle = "#fff";
      x.font = "700 46px sans-serif";
      x.textAlign = "center";
      x.textBaseline = "middle";
      x.fillText(l, 32, 35);
      faces[l] = new T.CanvasTexture(c);
    }
    const rowY = (i) => 3.3 - i * 1.1;
    HIDDEN_MESSAGES.forEach((msg, i) => {
      const tiles = [...msg].map((l, k) => {
        const m = new T.Mesh(
          new T.BoxGeometry(0.5, 0.5, 0.2),
          new T.MeshStandardMaterial({ map: faces[l], roughness: 0.7, transparent: true }),
        );
        m.position.set(-2.4 + k * 0.56, rowY(i), 0);
        scene.add(m);
        return m;
      });
      rows.push(tiles);
      natName(S, `Message ${i + 1}`, [5.5, rowY(i), 0], 0.5);
    });
    for (let k = 0; k < 12; k++) {
      const m = natMesh(T, new T.BoxGeometry(0.56, 0.12, 0.3), 0xffffff, [-2.4 + k * 0.56, 0, 0]);
      marks.push(m);
      scene.add(m);
    }
    // the tree: sisters join close to the messages, the two pairs join further back
    const twig = (a, b) => tree.add(natRod(T, a, b, 0.05, 0xf3e6b0));
    for (const [a, b] of [
      [0, 1],
      [2, 3],
    ]) {
      twig([-3.6, rowY(a), 0], [-4.3, rowY(a), 0]);
      twig([-3.6, rowY(b), 0], [-4.3, rowY(b), 0]);
      twig([-4.3, rowY(a), 0], [-4.3, rowY(b), 0]);
      twig([-4.3, (rowY(a) + rowY(b)) / 2, 0], [-5.2, (rowY(a) + rowY(b)) / 2, 0]);
    }
    twig([-5.2, rowY(0.5), 0], [-5.2, rowY(2.5), 0]);
    twig([-5.2, rowY(1.5), 0], [-5.8, rowY(1.5), 0]);
    scene.add(tree);
    const first = natName(S, "First message", [-5.2, rowY(1.5) + 0.7, 0], 0.5),
      sisters = [0.5, 2.5].map((r) => natName(S, "Sisters", [-3.5, rowY(r), 0], 0.45)),
      barName = natName(S, "White bar: change", [0.6, 0, 0.4], 0.5);
    natName(S, "Gene letters A C G T", [0.7, rowY(0) + 0.85, 0], 0.5);
    camera.position.set(-0.4, 1.8, 12.8);
    S.orbit.target.set(-0.4, 1.7, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    natLift(S);
    let pair = 1,
      shown = false;
    const draw = () => {
      const [a, b] = HIDDEN_PAIRS[pair],
        diff = [...HIDDEN_MESSAGES[a]].map((l, k) => l !== HIDDEN_MESSAGES[b][k]),
        n = diff.filter(Boolean).length;
      rows.forEach((tiles, i) =>
        tiles.forEach((m, k) => {
          m.material.opacity = i === a || i === b ? 1 : 0.25;
          m.position.z = (i === a || i === b) && diff[k] ? 0.35 : 0;
        }),
      );
      // a white bar under each letter that differs, below the lower of the two rows
      marks.forEach((m, k) => {
        m.visible = diff[k];
        m.position.y = rowY(b) - 0.36;
      });
      tree.visible = first.visible = shown;
      sisters.forEach((t) => (t.visible = shown));
      barName.visible = n > 0;
      barName.position.set(-2.4 + ([...diff].indexOf(true) + diff.lastIndexOf(true)) * 0.28, rowY(3) - 0.95, 0.4);
      S.say(
        `Messages ${a + 1} and ${b + 1} differ in ${n} of 12 letters (pushed forward, white bar). ${
          n <= 2
            ? "Very few changes: sisters, copied from one message not long ago."
            : "Many changes: their shared ancestor is further back."
        } ${
          shown
            ? "The tree joins the fewest differences first. Scientists read family trees from gene letters like this."
            : "Try all six pairs and guess the sisters, then show the tree."
        }`,
      );
    };
    S.slider("Which pair to compare", [1, 6, 2, 1], "", (v) => {
      pair = v - 1;
      draw();
    });
    S.toggle("Show the hidden tree", false, (on) => {
      shown = on;
      draw();
    });
  },
};

/* ---------- Sorting living things: looks like, or is related to ---------- */
const LOOKS_CLUES = [
  {
    name: "Breathing",
    tags: ["Gills", "Lungs", "Lungs"],
    say: "Shark: gills. Dolphin and hippo: lungs, so the dolphin must come up for air.",
  },
  {
    name: "Baby food",
    tags: ["No milk", "Milk", "Milk"],
    say: "Dolphin and hippo mothers feed their babies milk. A shark pup finds food alone.",
  },
  {
    name: "Skeleton",
    tags: ["Bendy gristle", "Bone", "Bone"],
    say: "Shark: bendy gristle, like your ear. Dolphin and hippo: bone, even finger bones inside the flipper.",
  },
];
SIMS["looks-or-family"] = {
  title: "Looks alike, or is family?",
  run(S) {
    const { T, scene, camera } = S,
      grey = 0x7f8fa3,
      shark = new T.Group(),
      dolphin = new T.Group(),
      hippo = new T.Group(),
      fin = (g, col, pos, rot, [sx, sy, sz]) => {
        const m = natMesh(T, new T.ConeGeometry(0.3, 0.7, 4), col, pos, [sx, sy, sz]);
        m.rotation.set(...rot);
        g.add(m);
      };
    // shark: tail fin stands upright and beats side to side; gill slits behind the head
    shark.add(natBall(T, 0.5, grey, [0, 0, 0], [3.2, 0.85, 0.75]), natBall(T, 0.05, 0x111111, [1.2, 0.12, 0.25]));
    fin(shark, grey, [0, 0.6, 0], [0, 0, -0.4], [1, 1, 0.25]);
    fin(shark, grey, [-1.75, 0.35, 0], [0, 0, 0.7], [1, 1.3, 0.2]);
    fin(shark, grey, [-1.7, -0.25, 0], [0, 0, 2.3], [0.8, 0.9, 0.2]);
    for (const s of [1, -1]) fin(shark, grey, [0.5, -0.25, s * 0.4], [s * 1.9, 0, -0.5], [1, 1, 0.2]);
    for (let i = 0; i < 4; i++)
      shark.add(natMesh(T, new T.BoxGeometry(0.03, 0.3, 0.02), 0x2a3340, [0.6 + i * 0.1, 0, 0.345 - i * 0.012]));
    // dolphin: tail lies flat and beats up and down; a blowhole on top
    dolphin.add(
      natBall(T, 0.5, 0x8fa3b8, [0, 0, 0], [2.8, 0.95, 0.85]),
      natBall(T, 0.16, 0x8fa3b8, [1.45, -0.05, 0], [1.9, 0.6, 0.7]),
      natBall(T, 0.05, 0x111111, [1.05, 0.1, 0.3]),
      natBall(T, 0.06, 0x222a33, [0.75, 0.42, 0]),
    );
    fin(dolphin, 0x8fa3b8, [-0.1, 0.62, 0], [0, 0, -0.5], [1, 0.9, 0.25]);
    for (const s of [1, -1]) {
      fin(dolphin, 0x8fa3b8, [-1.55, 0, s * 0.3], [s * 1.57, 0, 0.9 * s], [1, 1, 0.2]);
      fin(dolphin, 0x8fa3b8, [0.55, -0.3, s * 0.42], [s * 1.9, 0, -0.5], [0.8, 0.9, 0.2]);
    }
    // hippo: a barrel on four short legs
    hippo.add(
      natBall(T, 0.8, 0x9a8690, [0, 0.2, 0], [1.6, 1, 1]),
      natBall(T, 0.5, 0x9a8690, [1.35, 0.35, 0], [1.3, 0.95, 0.95]),
      natBall(T, 0.3, 0xa8929a, [1.85, 0.2, 0], [1, 0.9, 1.3]),
      natBall(T, 0.05, 0x111111, [1.5, 0.72, 0.3]),
      natBall(T, 0.09, 0x9a8690, [1.15, 0.85, 0.3]),
      natBall(T, 0.09, 0x9a8690, [1.15, 0.85, -0.3]),
    );
    for (const [x, z] of [
      [0.75, 0.45],
      [0.75, -0.45],
      [-0.75, 0.45],
      [-0.75, -0.45],
    ])
      hippo.add(natMesh(T, new T.CylinderGeometry(0.22, 0.22, 0.7, 12), 0x8d7a84, [x, -0.75, z]));
    const sea = natMesh(T, new T.BoxGeometry(7.2, 2.6, 3), 0x2f79c4, [-2.6, -0.2, 0], [1, 1, 1], 0.28),
      bank = natFloor(T, 0x8fae5e, [4, 3], [3.2, -1.1, 0]),
      link = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffe08a })),
      linkName = natName(S, "", [0, 2.6, 0]),
      beasts = [shark, dolphin, hippo],
      names = ["Shark", "Dolphin", "Hippo"].map((n) => natName(S, n, [0, 0, 0])),
      tags = [0, 1, 2].map(() => natName(S, "", [0, 0, 0], 0.5));
    natName(S, "Sea", [-5.5, 1.0, 1.7]);
    natName(S, "Land", [5.1, -0.75, 1.5]);
    for (const b of beasts) b.scale.setScalar(0.72);
    scene.add(sea, bank, link, natFloor(T, 0x24507f, [7.2, 3], [-2.6, -1.5, 0]), ...beasts);
    camera.position.set(0, 2.2, 13.6);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    natLift(S);
    let family = 0,
      clue = 0;
    const draw = () => {
      const xs = [natMix(-3.9, -4.3, family), natMix(-1.3, 0.2, family), 3.3],
        pair = family < 0.5 ? [0, 1] : [1, 2],
        top = 2.2;
      beasts.forEach((b, i) => {
        b.position.set(xs[i], i === 2 ? 0 : 0.1, i === 2 ? 0 : 0.2);
        names[i].position.set(xs[i], -1.05, 1.4);
        tags[i].position.set(xs[i], 1.15, 0);
        tags[i].userData.set(LOOKS_CLUES[clue].tags[i]);
      });
      link.geometry.setFromPoints(
        [
          [xs[pair[0]], 1.5],
          [xs[pair[0]], top],
          [xs[pair[1]], top],
          [xs[pair[1]], 1.5],
        ].map(([x, y]) => new T.Vector3(x, y, 0)),
      );
      linkName.position.x = (xs[pair[0]] + xs[pair[1]]) / 2;
      linkName.userData.set(family < 0.5 ? "Look alike" : "Close family");
      S.say(
        (family < 0.5
          ? "By looks, shark and dolphin match: smooth, finned, living in the sea."
          : "By family, dolphin and hippo are close cousins, both mammals. The shark is a fish.") +
          ` ${LOOKS_CLUES[clue].say}`,
      );
    };
    S.slider("From looks to family", [0, 1, 0, 0.05], "", (v) => {
      family = v;
      draw();
    });
    natChoice(
      S,
      LOOKS_CLUES.map((c) => c.name),
      0,
      (i) => {
        clue = i;
        draw();
      },
    );
  },
};

/* ---------- Five levels of life: from one crow to the biosphere ---------- */
const LEVELS_OF_LIFE = [
  {
    name: "Organism",
    say: "Organism: one living being, here a house crow in Chennai.",
    cam: [2.6, 3.8, 6.2],
    at: [0, 3, 0],
  },
  {
    name: "Population",
    say: "Population: all the house crows of the city. They roost together and find mates among each other.",
    cam: [0, 5.2, 14],
    at: [0, 2.2, 0],
  },
  {
    name: "Community",
    say: "Community: every kind of living being here: crows, mynas, squirrels, neem trees, ants, and moulds too small to see.",
    cam: [0, 5.5, 14.5],
    at: [0, 2.2, 0],
  },
  {
    name: "Ecosystem",
    say: "Ecosystem: the community plus what is not alive: sunshine, rain, air and soil. Water and energy flow through it.",
    cam: [0, 7, 19],
    at: [0, 3.4, 0],
  },
  {
    name: "Biosphere",
    say: "Biosphere: every place on Earth where anything lives, a thin skin of land, water and air (drawn far thicker).",
    cam: [0, 2.5, 15],
    at: [0, 0, 0],
  },
];
SIMS["crow-five-levels"] = {
  title: "From one crow to the whole living Earth",
  run(S) {
    const { T, scene, camera } = S,
      town = new T.Group(),
      world = new T.Group(),
      rnd = natRandom(23),
      byLevel = [[], [], [], [], []],
      add = (level, ...objs) => objs.forEach((o) => (byLevel[level].push(o), town.add(o))),
      crow = (pos, turn, size = 0.55) => {
        const b = natBird(T, { collar: 0x7c8086, size });
        b.g.position.set(...pos);
        b.g.rotation.y = turn;
        return b.g;
      },
      tree = (x, z, h) => {
        const g = new T.Group();
        g.add(natMesh(T, new T.CylinderGeometry(0.16, 0.24, h, 10), 0x7a5a3c, [0, h / 2, 0]));
        for (const [dx, dy, dz, r] of [
          [0, 0.5, 0, 1.2],
          [0.9, 0, 0.2, 0.9],
          [-0.9, 0.1, -0.2, 0.95],
        ])
          g.add(natBall(T, r, 0x4f9a52, [dx, h + dy, dz], [1, 0.8, 1]));
        g.position.set(x, 0, z);
        return g;
      };
    // level 1: one crow on a branch of a neem tree
    add(0, crow([0, 2.45, 0.4], 0.4, 0.6), natRod(T, [-1.6, 2.4, 0.4], [1.2, 2.45, 0.4], 0.07, 0x7a5a3c));
    add(
      0,
      natMesh(T, new T.CylinderGeometry(0.16, 0.24, 4.2, 10), 0x7a5a3c, [-1.6, 2.1, 0.2]),
      natBall(T, 1.3, 0x4f9a52, [-1.7, 4.6, 0], [1.2, 0.8, 1]),
    );
    for (let i = 0; i < 9; i++)
      add(1, crow([rnd() * 9 - 4.5, i % 3 ? 0 : 1.6 + rnd() * 3, rnd() * 4 - 2.5], rnd() * 6, 0.5));
    add(2, tree(3.6, -1.6, 3), tree(-4.6, -2.2, 3.4));
    for (const [x, z] of [
      [2.2, 1.6],
      [-3.2, 1.9],
    ]) {
      const myna = natBird(T, { body: 0x5a3d28, beak: 0xf0c020, size: 0.42 }),
        squirrel = new T.Group();
      myna.g.position.set(x, 0, z);
      squirrel.add(
        natBall(T, 0.16, 0x9a8468, [0, 0.16, 0], [1.5, 1, 1]),
        natBall(T, 0.1, 0x9a8468, [0.26, 0.26, 0]),
        natBall(T, 0.14, 0xb09a7c, [-0.3, 0.36, 0], [0.8, 1.6, 0.8]),
      );
      squirrel.position.set(-x * 0.6, 0, z + 0.6);
      add(2, myna.g, squirrel);
    }
    for (let i = 0; i < 14; i++) add(2, natBall(T, 0.05, 0x111111, [0.6 + i * 0.16, 0.03, 2.4 + Math.sin(i) * 0.12]));
    const sun = new T.Mesh(new T.SphereGeometry(0.7, 20, 14), new T.MeshBasicMaterial({ color: 0xffd23d })),
      cloud = new T.Group();
    sun.position.set(-6, 8, -3);
    for (const [x, r] of [
      [0, 0.9],
      [0.9, 0.7],
      [-0.9, 0.65],
    ])
      cloud.add(natBall(T, r, 0xe8eef6, [x, 0, 0], [1, 0.7, 1]));
    for (let i = 0; i < 7; i++)
      cloud.add(natRod(T, [-1.2 + i * 0.4, -0.8, 0], [-1.3 + i * 0.4, -1.5 - (i % 2) * 0.3, 0], 0.02, 0x8fc4ff));
    cloud.position.set(5.2, 7.2, -2);
    add(3, sun, cloud, natMesh(T, new T.BoxGeometry(14, 1, 7), 0x7a5a3c, [0, -0.72, 0]));
    town.add(natFloor(T, 0x7fae62, [14, 7], [0, 0, 0]));
    // name tags with the levels they show on (their words are sized for the view of that level)
    const tags = [],
      tag = (text, at, from, to) => tags.push({ sp: natName(S, text, at, 0.68), from, to });
    tag("House crow", [0.2, 3.9, 0.4], 0, 0);
    tag("Neem tree", [-1.7, 4.4, 1.4], 0, 2);
    tag("House crows", [2.8, 5.4, 0], 1, 3);
    tag("Myna", [2.2, 1.1, 1.6], 2, 3);
    tag("Squirrel", [-1.3, 0.9, 2.2], 2, 3);
    tag("Ants", [1.7, 0.4, 2.9], 2, 3);
    tag("Sun", [-6, 9.2, -3], 3, 3);
    tag("Rain", [5.2, 8.6, -2], 3, 3);
    tag("Soil", [0, -0.8, 3.6], 3, 3);
    const globeName = natName(S, "Earth", [-3.9, 2.6, 0], 0.68),
      // the whole Earth, with the thin layer where life is
      globe = new T.Mesh(
        new T.SphereGeometry(3, 48, 32),
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 }),
      ),
      spot = onEarth(T, 13, 80.3, 3.03),
      cityName = natName(S, "Chennai", [spot.x, spot.y + 0.45, spot.z], 0.55),
      skinName = natName(S, "Biosphere", [0, 3.75, 0], 0.7);
    globe.rotation.y = 0;
    world.add(
      globe,
      natBall(T, 3.12, 0x9dffb0, [0, 0, 0], [1, 1, 1], 0.22),
      natBall(T, 0.07, 0xffe04a, [spot.x, spot.y, spot.z]),
    );
    world.rotation.y = -Math.atan2(spot.x, spot.z); // turn India to face the child
    cityName.position.applyAxisAngle(new T.Vector3(0, 1, 0), world.rotation.y);
    scene.add(town, world);
    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 30;
    const draw = (level) => {
      const L = LEVELS_OF_LIFE[level];
      byLevel.forEach((objs, i) => objs.forEach((o) => (o.visible = i <= level)));
      town.visible = level < 4;
      world.visible = level === 4;
      camera.position.set(...L.cam);
      S.orbit.target.set(...L.at);
      natUp(S);
      const d = camera.position.distanceTo(S.orbit.target);
      for (const t of tags) {
        t.sp.visible = level >= t.from && level <= t.to;
        natFit(t.sp, d);
      }
      for (const t of [cityName, skinName, globeName]) {
        t.visible = level === 4;
        natFit(t, d);
      }
      S.say(`${level + 1}. ${L.say} The edges between levels are not sharp: a crow can fly to the next town.`);
    };
    S.slider("Zoom out: level", [1, 5, 2, 1], "", (v) => draw(v - 1));
  },
};

/* ---------- Homes near our home: lift the stone ---------- */
SIMS["lift-the-stone"] = {
  title: "Who lives under a stone?",
  run(S) {
    const { T, scene, camera } = S,
      hinge = new T.Group(),
      stone = natMesh(T, new T.SphereGeometry(1.6, 9, 6), 0x9a9c9f, [1.6, 0.12, 0], [1, 0.22, 0.8]),
      patch = natMesh(T, new T.CylinderGeometry(1.45, 1.45, 0.05, 28), 0x3a2a1c, [0, 0.03, 0], [1, 1, 0.8]),
      worm = new T.Mesh(
        new T.TubeGeometry(
          new T.CatmullRomCurve3(
            [
              [-0.7, 0],
              [-0.3, 0.25],
              [0.1, -0.05],
              [0.5, 0.2],
              [0.8, 0],
            ].map(([x, z]) => new T.Vector3(x, 0.1, z)),
          ),
          24,
          0.09,
          8,
        ),
        lifeMat(T, 0xd98a8a),
      ),
      bugs = [0, 1, 2, 3].map(() => natBall(T, 0.15, 0x6d7078, [0, 0.1, 0], [1.4, 0.8, 1])),
      ants = [0, 1, 2, 3, 4, 5].map((i) =>
        natBall(T, i % 2 ? 0.06 : 0.055, i % 2 ? 0xf4f0e0 : 0x161616, [0, 0.06, 0], [1.5, 1, 1]),
      ),
      hole = natMesh(T, new T.CylinderGeometry(0.13, 0.13, 0.02, 14), 0x120c08, [-0.85, 0.065, -0.5]);
    S.gl.shadowMap.enabled = true;
    S.sun.position.set(-3, 8, 3);
    S.sun.castShadow = true;
    S.sun.shadow.mapSize.set(1024, 1024);
    Object.assign(S.sun.shadow.camera, { left: -5, right: 5, top: 5, bottom: -5, near: 1, far: 25 });
    S.sun.shadow.bias = -0.002;
    stone.castShadow = true;
    hinge.add(stone);
    hinge.position.set(-1.6, 0.08, 0);
    const ground = natFloor(T, 0xb89a68, [9, 6], [0, 0, 0]);
    for (const m of [ground, patch]) m.receiveShadow = true;
    scene.add(ground, patch, hinge, worm, hole, ...bugs, ...ants);
    for (const [x, z, c] of [
      [-3.2, 1.6, 0x7a9a3a],
      [3.4, -1.7, 0xa8813a],
      [3, 1.9, 0x8aa84a],
      [-3.5, -1.5, 0xa8813a],
    ])
      scene.add(natBall(T, 0.4, c, [x, 0.03, z], [1.5, 0.05, 0.8]));
    const names = [
        natName(S, "Earthworm", [2.3, 0.3, 0.6], 0.5),
        natName(S, "Pill bugs", [2.1, 0.3, -1], 0.5),
        natName(S, "Ants and eggs", [-0.6, 0.2, 1.7], 0.5),
        natName(S, "Hole", [-1.0, 0.3, -1.1], 0.5),
      ],
      stoneName = natName(S, "Stone", [0, 0.8, 0.9]);
    natName(S, "Ground", [3.4, 0.2, 2.0]);
    natName(S, "Plants", [-3.3, 0.3, 1.5], 0.5);
    camera.position.set(0.5, 8.2, 8.6);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 14;
    S.orbit.maxPolarAngle = 1.4;
    natLift(S);
    const draw = (lift) => {
      const open = lift / 10,
        fear = natMix(0, 1, (lift - 5) / 5); // past half way the sun reaches them and they start to leave
      hinge.rotation.z = open * 1.35;
      stoneName.position.set(-1.6 + 1.6 * Math.cos(open * 1.35), 0.4 + 1.6 * Math.sin(open * 1.35), 0.9);
      patch.material.color.set(0x3a2a1c).lerp(new T.Color(0x8a6c48), fear * 0.8);
      // the worm slides down a hole; the pill bugs run to the edge that is still shaded; the ants carry the eggs down
      worm.position.set(-0.15 * fear, -0.2 * fear, -0.5 * fear);
      worm.scale.setScalar(1 - fear * 0.75);
      bugs.forEach((b, i) =>
        b.position.set(
          natMix(0.5 + (i % 2) * 0.5, -1.15 - (i % 2) * 0.12, fear),
          0.1,
          natMix(-0.7 + i * 0.12, -0.45 + i * 0.3, fear),
        ),
      );
      ants.forEach((a, i) => {
        a.position.set(natMix(-0.5 + i * 0.2, -0.85, fear), 0.06, natMix(0.75 + (i % 3) * 0.1, -0.5, fear));
        a.visible = fear < 0.5 + i * 0.09;
      });
      names.forEach((n, i) => (n.visible = lift >= 2 && (i < 3 || lift >= 6)));
      S.say(
        lift < 2
          ? "Under a stone the ground is dark, damp and cool. Lift it to see who lives here."
          : lift < 6
            ? "An earthworm, pill bugs and ants live here. The earthworm breathes through her damp skin; pill bugs dry out fast in the sun."
            : "Sun and dry air reach the soil. Pill bugs rush to shade, the earthworm digs down, ants carry eggs below. Put the stone back gently: it is their roof.",
      );
    };
    const slider = S.slider("Lift the stone", [0, 10, 4, 1], "", draw);
    S.buttons([["Put it back gently", () => slider.set(0)]]);
  },
};

/* ---------- Why life lives where it does: near island, far island ---------- */
// how far each kind of traveller usually gets across the sea (made-up chances, to show the pattern)
const ISLAND_TRAVELLERS = [
  { name: "Fluffy seeds", reach: 3.2, how: "Fluffy seeds ride the wind" },
  { name: "Coconuts", reach: 6, how: "Coconuts float on the sea for weeks" },
  { name: "Heavy seeds", reach: 0.9, how: "Heavy seeds drop close to the parent tree" },
  { name: "Frogs", reach: 0.5, how: "Salt water harms a frog's thin skin, so frogs almost never cross the sea" },
];
SIMS["far-island"] = {
  title: "Near island, far island",
  run(S) {
    const { T, scene, camera } = S,
      SHORE = -4.4,
      NEAR = -2,
      R = 1,
      landed = lifeMat(T, 0xffe04a),
      lost = lifeMat(T, 0x9fc4e8, 0.45),
      dots = Array.from({ length: 100 }, () => new T.Mesh(new T.SphereGeometry(0.09, 8, 6), lost)),
      island = (x) => natMesh(T, new T.CylinderGeometry(R, R * 1.15, 0.3, 28), 0xd9c58a, [x, 0.05, 0]),
      far = island(0),
      palm = natMesh(T, new T.ConeGeometry(0.4, 0.9, 8), 0x4f9a52, [0, 0.8, 0]),
      farName = natName(S, "Far island", [0, 1.7, 0]);
    far.add(palm);
    scene.add(
      natFloor(T, 0x2f79c4, [12.4, 7], [0.8, 0, 0]),
      natMesh(T, new T.BoxGeometry(1.6, 0.5, 7), 0x8fae5e, [SHORE - 0.8, 0.15, 0]),
      island(NEAR),
      far,
      ...dots,
    );
    natName(S, "Mainland", [SHORE - 0.6, 1.3, -2]);
    natName(S, "Near island", [NEAR, 1.3, 0]);
    natName(S, "Sea", [-0.4, 0.3, 1.4]);
    const travName = natName(S, ISLAND_TRAVELLERS[0].name, [SHORE + 1.5, 0.5, 2.8]);
    natName(S, "Yellow: landed", [1.2, 0.3, 2.8], 0.5);
    natName(S, "Pale: lost", [4.6, 0.3, 2.8], 0.5);
    camera.position.set(0.6, 10.5, 10.5);
    S.orbit.target.set(0.6, 0, 0.4);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    S.orbit.maxPolarAngle = 1.35;
    natLift(S);
    let farX = 3,
      kind = 0,
      seed = 77;
    const draw = () => {
      const rnd = natRandom(seed),
        K = ISLAND_TRAVELLERS[kind],
        count = [0, 0];
      far.position.x = farName.position.x = farX;
      travName.userData.set(K.name);
      for (const d of dots) {
        const far0 = -K.reach * Math.log(1 - rnd() * 0.999), // most fall short, a few go a long way
          x = SHORE + far0,
          z = (rnd() + rnd() - 1) * (0.5 + far0 * 0.22),
          on = [NEAR, farX].findIndex((c) => Math.hypot(x - c, z) < R);
        if (on >= 0) count[on]++;
        d.visible = x < 6.8;
        d.material = on >= 0 ? landed : lost;
        d.position.set(x, on >= 0 ? 0.3 : 0.12, z);
      }
      S.say(
        `${K.how}. Of 100 sent, ${count[0]} landed on the near island and ${count[1]} on the far one. A far island gets only the best travellers. (Made-up chances.)`,
      );
    };
    S.slider("Move the far island", [0.5, 5.5, 3, 0.5], "", (v) => {
      farX = v;
      draw();
    });
    natChoice(
      S,
      ISLAND_TRAVELLERS.map((k) => k.name),
      0,
      (i) => {
        kind = i;
        draw();
      },
    );
    S.buttons([
      [
        "Send 100 more",
        () => {
          seed = (seed * 31 + 7) % 99991;
          draw();
        },
      ],
    ]);
  },
};

/* ---------- Kinds of plants: five kinds, by their stems ---------- */
const PLANT_KINDS = [
  {
    name: "All",
    x: 0,
    h: 5.4,
    say: "Three questions sort most plants: Is the stem woody or soft? One trunk or many stems? Can it stand up alone?",
  },
  {
    name: "Tree",
    x: -4.4,
    h: 4.2,
    say: "A tree, like neem: one thick, woody trunk that stands alone, with branches high up.",
  },
  {
    name: "Shrub",
    x: -2.2,
    h: 2.2,
    say: "A shrub, like hibiscus: many woody stems from near the ground. Shorter than a tree.",
  },
  {
    name: "Herb",
    x: 0,
    h: 1.3,
    say: "A herb, like mint or coriander: a small plant with a soft green stem that bends easily.",
  },
  {
    name: "Climber",
    x: 2.2,
    h: 2.7,
    say: "A climber, like a bean: a thin, weak stem that grows up by holding on to something else.",
  },
  {
    name: "Creeper",
    x: 4.4,
    h: 1.5,
    say: "A creeper, like pumpkin: a thin, weak stem that spreads along the ground.",
  },
  {
    name: "Banana?",
    x: 6.8,
    h: 3.2,
    say: "A banana looks like a tree, but the trunk has no wood: it is leaf stalks rolled tight. So banana is a giant herb. Some plants fit none of the five kinds.",
  },
];
SIMS["five-kinds-of-plant"] = {
  title: "Five kinds of plant, sorted by their stems",
  run(S) {
    const { T, scene, camera } = S,
      WOOD = 0x7a5a3c,
      SOFT = 0x6fbf4a,
      LEAF = 0x3f8f45,
      plants = PLANT_KINDS.slice(1).map((k) => {
        const g = new T.Group();
        g.position.set(k.x, 0, 0);
        scene.add(g);
        return g;
      }),
      [treeG, shrub, herb, climber, creeper, banana] = plants,
      vine = new T.Group(),
      leaf = (g, pos, r = 0.16, col = LEAF) => g.add(natBall(T, r, col, pos, [1.4, 0.35, 0.9])),
      tube = (pts, r, col) =>
        new T.Mesh(
          new T.TubeGeometry(new T.CatmullRomCurve3(pts.map((p) => new T.Vector3(...p))), 40, r, 6),
          lifeMat(T, col),
        );
    treeG.add(natMesh(T, new T.CylinderGeometry(0.2, 0.3, 2.4, 12), WOOD, [0, 1.2, 0]));
    for (const [x, y, z, r] of [
      [0, 3, 0, 0.95],
      [0.7, 2.6, 0.2, 0.7],
      [-0.7, 2.7, -0.1, 0.75],
    ])
      treeG.add(natBall(T, r, LEAF, [x, y, z], [1, 0.85, 1]));
    for (const a of [-0.5, -0.2, 0.15, 0.45]) {
      shrub.add(natRod(T, [a * 0.3, 0, 0], [Math.sin(a) * 1.5, Math.cos(a) * 1.5, a * 0.4], 0.05, WOOD));
      shrub.add(natBall(T, 0.38, LEAF, [Math.sin(a) * 1.5, Math.cos(a) * 1.5, a * 0.4], [1, 0.8, 1]));
      shrub.add(natBall(T, 0.11, 0xe2364a, [Math.sin(a) * 1.75, Math.cos(a) * 1.6, a * 0.4 + 0.3]));
    }
    herb.add(natRod(T, [0, 0, 0], [0, 0.9, 0], 0.035, SOFT));
    for (let i = 0; i < 6; i++) leaf(herb, [i % 2 ? 0.2 : -0.2, 0.25 + i * 0.13, 0], 0.15, 0x58b04e);
    climber.add(natRod(T, [0, 0, 0], [0, 2.3, 0], 0.045, 0xb9955a), vine);
    vine.add(
      tube(
        Array.from({ length: 25 }, (_, i) => [Math.cos(i * 1.05) * 0.12, i * 0.088, Math.sin(i * 1.05) * 0.12]),
        0.028,
        SOFT,
      ),
    );
    for (let i = 0; i < 6; i++) leaf(vine, [Math.cos(i * 2.1) * 0.3, 0.4 + i * 0.32, Math.sin(i * 2.1) * 0.3]);
    creeper.add(
      tube(
        [
          [-0.9, 0.05, 0.3],
          [-0.4, 0.05, -0.2],
          [0.1, 0.05, 0.25],
          [0.6, 0.05, -0.15],
          [1, 0.05, 0.2],
        ],
        0.03,
        SOFT,
      ),
      natBall(T, 0.24, 0xe8892c, [0.75, 0.2, 0.35], [1.15, 0.8, 1.15]),
    );
    for (let i = 0; i < 5; i++) leaf(creeper, [-0.8 + i * 0.42, 0.14, i % 2 ? -0.25 : 0.3], 0.2);
    banana.add(natMesh(T, new T.CylinderGeometry(0.2, 0.26, 1.7, 12), 0x9cc46a, [0, 0.85, 0]));
    for (let i = 0; i < 5; i++) {
      const blade = natBall(
        T,
        0.5,
        0x4fa54a,
        [Math.cos(i * 1.26) * 0.75, 2 + (i % 2) * 0.15, Math.sin(i * 1.26) * 0.75],
        [1.9, 0.08, 0.55],
      );
      blade.rotation.set(0, -i * 1.26, 0.55);
      banana.add(blade);
    }
    scene.add(natFloor(T, 0x8a6844, [16, 4], [1.2, 0, 0]));
    // name tags: [the view they show in (0 is "All"), the words, where]
    const tags = [
        [0, "Tree", [-4.4, 4.5, 0]],
        [0, "Shrub", [-2.2, 2.6, 0]],
        [0, "Herb", [0, 1.6, 0]],
        [0, "Climber", [2.2, 2.9, 0]],
        [0, "Creeper", [4.4, 1.0, 0]],
        [1, "Woody trunk", [-4.4, 1.1, 0.7]],
        [1, "Leaves", [-4.4, 3.0, 1.3]],
        [2, "Woody stems", [-2.2, 0.6, 0.9]],
        [2, "Red flowers", [-1.7, 2.3, 0.4]],
        [2, "Leaves", [-3.4, 1.4, 0.5]],
        [3, "Soft green stem", [-0.9, 0.5, 0.4]],
        [3, "Leaves", [0.8, 1.0, 0.4]],
        [4, "Bean stem", [1.3, 1.1, 0.4]],
        [4, "Stick", [3.0, 1.2, 0.4]],
        [4, "Leaves", [3.2, 2.2, 0.4]],
        [5, "Creeping stem", [4.4, 0.5, 0.9]],
        [5, "Pumpkin", [5.5, 0.7, 0.4]],
        [5, "Leaves", [3.3, 0.55, 0.3]],
        [6, "Leaf stalks", [6.8, 1.0, 0.8]],
        [6, "Leaves", [8.2, 2.4, 0.3]],
      ].map(([kind, text, at]) => ({ kind, sp: natName(S, text, at, 0.68) })),
      groundName = natName(S, "Ground", [0, 0.1, 2.0]),
      stickName = tags.find((t) => t.sp.userData.text === "Stick").sp;
    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 22;
    let wind = 3,
      kind = 0,
      held = true;
    const BEND = [0.008, 0.016, 0.05, 0.012, 0, 0.02], // how far each stem leans for each step of wind
      lean = (t) => {
        plants.forEach((g, i) => (g.rotation.z = -wind * BEND[i] * (1 + (S.calm ? 0 : 0.25 * Math.sin(t * 2.2 + i)))));
        // with no stick, the climber's weak stem cannot hold itself up
        vine.rotation.x = held ? 0 : 1.5;
        climber.children[0].visible = held;
      },
      draw = () => {
        const K = PLANT_KINDS[kind];
        banana.visible = kind === 6;
        camera.position.set(K.x, K.h * 0.55, K.h * 2.3);
        S.orbit.target.set(K.x, K.h * 0.42, 0);
        natUp(S);
        const d = camera.position.distanceTo(S.orbit.target);
        for (const t of tags) {
          t.sp.visible = t.kind === kind;
          natFit(t.sp, d);
        }
        stickName.visible &&= held;
        groundName.position.set(K.x, 0.1, K.h * 0.45);
        natFit(groundName, d);
        lean(0);
        S.say(
          `${K.say}${wind > 5 && kind < 6 ? " Wind bends soft stems most." : ""}${held ? "" : " No stick: the bean lies down, its stem too weak to stand."}`,
        );
      };
    S.slider("Wind", [0, 10, 3, 1], "", (v) => {
      wind = v;
      draw();
    });
    natChoice(
      S,
      PLANT_KINDS.map((k) => k.name),
      0,
      (i) => {
        kind = i;
        draw();
      },
    );
    S.toggle("Climber has a stick", true, (on) => {
      held = on;
      draw();
    });
    S.frame((dt, t) => lean(t));
  },
};

/* ---------- Plants near me: drops on leaves ---------- */
// how far each leaf must tip before a drop rolls, and how the drop sits (how tall it stands, how wide it spreads)
const DROP_LEAVES = [
  { name: "Lotus", x: -2.7, col: 0x3f9a58, rolls: 3, tall: 0.95, wide: 1 },
  { name: "Cabbage", x: 0, col: 0x9fcf96, rolls: 12, tall: 0.8, wide: 1.1 },
  { name: "Palak", x: 2.7, col: 0x2f7a3a, rolls: 99, tall: 0.16, wide: 2.3 },
];
SIMS["drops-on-leaves"] = {
  title: "Drops on leaves",
  run(S) {
    const { T, scene, camera } = S,
      rnd = natRandom(11),
      close = new T.Group(),
      leaves = DROP_LEAVES.map((L) => {
        const g = new T.Group(),
          drop = natBall(T, 0.27, 0x8fd0ff, [0, 0, 0], [1, 1, 1], 0.85),
          dust = Array.from({ length: 12 }, (_, i) =>
            natBall(T, 0.035, 0x6a4a2a, [
              -0.9 + (i % 6) * 0.36 + rnd() * 0.1,
              0.07,
              (i < 6 ? -0.12 : 0.14) + rnd() * 0.1,
            ]),
          );
        g.add(
          natMesh(
            T,
            new T.CylinderGeometry(1.25, 1.25, 0.08, 32),
            L.col,
            [0, 0, 0],
            [1, 1, L.name === "Palak" ? 0.7 : 0.9],
          ),
        );
        g.add(natMesh(T, new T.BoxGeometry(2.4, 0.02, 0.04), 0xd8f0c8, [0, 0.045, 0]), drop, ...dust);
        g.position.set(L.x, 1.3, 0);
        scene.add(g, natRod(T, [L.x, 0, 0], [L.x, 1.3, 0], 0.04, 0x6a8a4a));
        return { ...L, g, drop, dust, at: -0.7, tag: natName(S, L.name + " leaf", [L.x, 0.25, 1.4]) };
      });
    // very close: the wax bumps of a lotus leaf, with a drop resting on their tips (drawn hugely bigger than they are)
    for (let i = 0; i < 45; i++)
      close.add(
        natMesh(T, new T.ConeGeometry(0.22, 0.5, 10), 0x7fc48e, [
          ((i % 9) - 4) * 0.62,
          0.25,
          (Math.floor(i / 9) - 2) * 0.62,
        ]),
      );
    close.add(natFloor(T, 0x3f9a58, [6, 3.4], [0, 0, 0]), natBall(T, 2.4, 0x8fd0ff, [0, 2.9, 0], [1, 1, 1], 0.7));
    close.position.y = 40;
    scene.add(close, natFloor(T, 0x6f8f5a, [10, 4], [0, 0, 0]));
    const closeNames = [
        natName(S, "Water drop", [0, 43.6, 0]),
        natName(S, "Wax bumps", [-2.2, 40.9, 1.8], 0.5),
        natName(S, "Air", [2.3, 40.45, 1.8], 0.5),
        natName(S, "Lotus leaf", [-2.0, 40.1, 2.4], 0.5),
      ],
      dropName = natName(S, "Water drop", [0, 0, 0.8]),
      dustName = natName(S, "Dust", [0, 0, 0.8]),
      groundName = natName(S, "Table", [-4.3, 0.25, 0.4]),
      stalkName = natName(S, "Stalk", [3.3, 0.6, 0.3]);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    let tilt = 8,
      dusty = true,
      near = false;
    const say = () =>
      S.say(
        near
          ? "Very close, a lotus leaf has tiny wax bumps (drawn hugely bigger). The drop rests on their tips with air below, so it hardly touches the leaf."
          : `Tipped ${tilt}°. ${tilt >= 3 ? "The round lotus drop rolls off." : "The lotus drop sits up round."} ${
              tilt >= 12
                ? "The waxy cabbage drop rolls too."
                : "The waxy cabbage drop stays round until the leaf tips more."
            } On palak the water spreads flat and wets the leaf.${dusty && tilt >= 3 ? " Rolling drops carry dust away." : ""}`,
      );
    const place = (dt) => {
      for (const L of leaves) {
        const rolling = tilt >= L.rolls;
        // a drop that can roll speeds along the leaf and stops at the low edge; for a child who asked for less motion it is simply there
        L.at = rolling
          ? dt === null
            ? 1.1
            : Math.min(1.1, L.at + dt * (0.5 + (tilt - L.rolls) * 0.09))
          : L.at >= 1.1
            ? -0.7
            : L.at;
        L.g.rotation.z = (-tilt * Math.PI) / 180;
        L.drop.scale.set(L.wide, L.tall, L.wide);
        L.drop.position.set(L.at, 0.04 + 0.27 * L.tall, 0);
        L.dust.forEach(
          (d) => (d.visible = dusty && !(L.rolls < 99 && d.position.x < L.at - 0.05 && d.position.x > -0.75)),
        );
        L.drop.material.color.set(dusty && L.at > 0 && L.rolls < 99 ? 0x9fb4a8 : 0x8fd0ff);
      }
      // two name tags ride on the tipped leaves: one on the lotus drop, one on the palak dust
      const [lotus, , palak] = leaves,
        th = (-tilt * Math.PI) / 180,
        on = (L, x, y) => [L.x + x * Math.cos(th) - y * Math.sin(th), 1.3 + x * Math.sin(th) + y * Math.cos(th)];
      dropName.position.set(...on(lotus, lotus.at, 0.95), 0.8);
      dustName.position.set(...on(palak, 0.6, 0.45), 0.8);
      dustName.visible = dusty && !near;
    };
    const view = () => {
      closeNames.forEach((n) => (n.visible = near));
      [dropName, groundName, stalkName].forEach((n) => (n.visible = !near));
      leaves.forEach((L) => (L.tag.visible = !near));
      dustName.visible = !near && dusty;
      camera.position.set(0, near ? 42.2 : 4.1, near ? 8 : 9.4);
      S.orbit.target.set(0, near ? 41.4 : 1.2, 0);
      natUp(S);
      const d = camera.position.distanceTo(S.orbit.target);
      S.scene.children.filter((o) => o.userData.set).forEach((tag) => natFit(tag, d));
      say();
    };
    S.slider("Tip the leaves", [0, 30, 8, 1], "°", (v) => {
      tilt = v;
      place(S.calm ? null : 0);
      say();
    });
    S.buttons([
      [
        "New drops",
        () => {
          leaves.forEach((L) => (L.at = -0.7));
          place(S.calm ? null : 0);
        },
      ],
    ]);
    S.toggle("Dust on the leaves", true, (on) => {
      dusty = on;
      place(S.calm ? null : 0);
      say();
    });
    S.toggle("Look very close", false, (on) => {
      near = on;
      view();
    });
    S.frame((dt) => !S.calm && place(dt));
  },
};

/* ---------- Apes, our closest cousins: same plan, different measures ---------- */
// arm and leg lengths as a share of the body's trunk (after Adolph Schultz's measurements, rounded), and each ape's coat
const APE_MEASURES = [
  {
    name: "Human",
    arm: 1.5,
    leg: 1.7,
    fur: 0xa5724a,
    say: "A human: legs longer than arms, good for walking far on two feet.",
  },
  {
    name: "Chimpanzee",
    arm: 1.75,
    leg: 1.3,
    fur: 0x26221f,
    say: "A chimpanzee: arms a little longer than legs, good for climbing and knuckle-walking.",
  },
  {
    name: "Hoolock gibbon",
    arm: 2.4,
    leg: 1.45,
    fur: 0x1b1a1a,
    say: "A hoolock gibbon, India's only ape (North-east forests): arms far longer than legs, for swinging under branches.",
  },
];
SIMS["ape-measures"] = {
  title: "Same body plan, different measures",
  run(S) {
    const { T, scene, camera } = S,
      fur = lifeMat(T, 0x26221f),
      skin = lifeMat(T, 0xc9a07a),
      bar = () => new T.Mesh(new T.CylinderGeometry(0.09, 0.09, 1, 10), fur),
      ball = (r, mat) => new T.Mesh(new T.SphereGeometry(r, 16, 12), mat),
      arms = [bar(), bar()],
      legs = [bar(), bar()],
      hands = [ball(0.12, skin), ball(0.12, skin)],
      feet = [ball(0.13, skin), ball(0.13, skin)],
      torso = new T.Mesh(new T.CapsuleGeometry(0.3, 0.55, 6, 14), fur),
      head = ball(0.27, fur),
      face = ball(0.17, skin),
      branch = natRod(T, [-3, 5.3, 0], [3, 5.3, 0], 0.09, 0x7a5a3c),
      ground = natFloor(T, 0x7fae62, [8, 3], [0, 0, 0]),
      tip = natName(S, "Reach: below knee", [0, 0, 0]),
      noTail = natName(S, "No tail", [0, 0, 0], 0.5),
      who = natName(S, "", [0, 0, 0], 0.7),
      parts = ["Head", "Body", "Arm", "Leg"].map((t) => natName(S, t, [0, 0, 0], 0.5)),
      branchName = natName(S, "Branch", [-2.7, 5.9, 0]),
      groundName = natName(S, "Ground", [-3.0, 0.3, 1.0]),
      // put a bar between two points of the picture
      span = (m, [ax, ay], [bx, by]) => {
        m.position.set((ax + bx) / 2, (ay + by) / 2, 0);
        m.scale.y = Math.hypot(bx - ax, by - ay);
        m.rotation.z = Math.atan2(by - ay, bx - ax) - Math.PI / 2;
      };
    face.scale.set(1, 1, 0.6);
    scene.add(...arms, ...legs, ...hands, ...feet, torso, head, face, branch, ground);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    const tags = [tip, noTail, who, ...parts, branchName, groundName];
    let arm = 1.75,
      leg = 1.3,
      hang = false;
    const draw = () => {
      const feetY = hang ? 5.3 - arm - 0.95 - leg : 0,
        hip = feetY + leg,
        sh = hip + 0.95,
        ape = APE_MEASURES.find((a) => Math.abs(a.arm - arm) < 0.08 && Math.abs(a.leg - leg) < 0.08),
        reach = (sh - arm - feetY) / leg, // how high up the leg the fingertips come when the ape stands
        where =
          reach > 0.9
            ? "the hip"
            : reach > 0.56
              ? "the thigh"
              : reach > 0.44
                ? "the knee"
                : reach > 0.1
                  ? "below the knee"
                  : "the ground";
      fur.color.set(ape ? ape.fur : 0x6a6660);
      [1, -1].forEach((s, i) => {
        // arms too long to hang straight rest their knuckles on the ground, out to the side
        const drop = Math.min(arm * 0.99, sh - 0.1),
          hand = hang ? [s * 0.4, 5.3] : [s * (0.52 + Math.sqrt(Math.max(0, arm * arm - drop * drop))), sh - drop];
        span(arms[i], [s * 0.36, sh], hand);
        hands[i].position.set(hand[0], hand[1] + (hang ? -0.05 : 0), 0);
        span(legs[i], [s * 0.16, hip], [s * 0.24, feetY + 0.1]);
        feet[i].position.set(s * 0.26, feetY + 0.1, 0.08);
      });
      torso.position.set(0, hip + 0.48, 0);
      head.position.set(0, sh + 0.42, 0);
      face.position.set(0, sh + 0.4, 0.2);
      ground.visible = !hang || feetY < 0.3;
      tip.visible = !hang;
      tip.position.set(2.0, Math.max(0.25, sh - arm), 0);
      tip.userData.set("Reach: " + where.replace("the ", ""));
      noTail.position.set(-1.3, hip - 0.15, 0);
      who.position.set(hang ? 2.7 : 0, hang ? 5.9 : sh + 1.3, 0);
      who.userData.set(ape ? ape.name : "In between");
      parts[0].position.set(-1.0, sh + 0.5, 0);
      parts[1].position.set(-1.1, hip + 0.55, 0);
      parts[2].position.set(0.95 + (hang ? 0.2 : 0), (sh + (hang ? 5.3 : sh - arm)) / 2 + 0.2, 0);
      parts[3].position.set(0.8, hip - leg / 2 + 0.2, 0);
      branch.visible = branchName.visible = hang;
      groundName.visible = ground.visible;
      camera.position.set(0, hang ? 3.2 : sh * 0.6 + 0.4, hang ? 12 : (sh + 0.8) * 2.4);
      S.orbit.target.set(0, hang ? 3 : sh * 0.5 + 0.3, 0);
      natUp(S);
      const d = camera.position.distanceTo(S.orbit.target);
      tags.forEach((t) => natFit(t, d));
      S.say(
        `${ape ? ape.say : "No living ape has exactly these measures. Try the three buttons."} ${
          hang ? "Long arms reach far to the next hold." : `Standing straight, the fingertips reach ${where}.`
        } Apes are our cousins: same plan, different measures. (Drawn the same size.)`,
      );
    };
    const armSlider = S.slider("Arm length", [1.2, 2.6, 1.75, 0.05], "", (v) => {
        arm = v;
        draw();
      }),
      legSlider = S.slider("Leg length", [1.1, 1.9, 1.3, 0.05], "", (v) => {
        leg = v;
        draw();
      });
    S.buttons(APE_MEASURES.map((a) => [a.name, () => (armSlider.set(a.arm), legSlider.set(a.leg))]));
    S.toggle("Hang from a branch", false, (on) => {
      hang = on;
      draw();
    });
  },
};

/* ---------- The edge of life: soap and the fatty coat ---------- */
// points spread evenly over a ball
const natOnBall = (i, n) => {
  const y = 1 - (2 * (i + 0.5)) / n,
    r = Math.sqrt(1 - y * y),
    a = i * 2.39996;
  return [Math.cos(a) * r, y, Math.sin(a) * r];
};
SIMS["soap-and-coat"] = {
  title: "Soap and a virus's coat of fat",
  run(S) {
    const { T, scene, camera } = S,
      FATS = 110,
      SPIKES = 14,
      SOAPS = 40,
      virus = new T.Group(),
      shell = natBall(T, 0.82, 0x8a6fd0, [0, 0, 0]),
      bare = new T.Group(),
      clump = (j) => natOnBall(j, 6).map((c) => c * 2.7),
      fats = Array.from({ length: FATS }, (_, i) => {
        const m = natBall(T, 0.13, 0xf2c94c, [0, 0, 0]);
        return {
          m,
          home: natOnBall(i, FATS).map((c) => c * 1.08),
          to: clump(i % 6).map((c, k) => c + natOnBall(i, FATS)[k] * 0.32),
          when: ((i * 37) % FATS) / FATS,
        };
      }),
      spikes = Array.from({ length: SPIKES }, (_, i) => {
        const g = new T.Group(),
          d = natOnBall(i, SPIKES);
        g.add(
          natMesh(T, new T.CylinderGeometry(0.035, 0.035, 0.4, 6), 0xe2564a, [0, 0.2, 0]),
          natBall(T, 0.09, 0xe2564a, [0, 0.44, 0]),
        );
        g.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), new T.Vector3(...d));
        return {
          m: g,
          home: d.map((c) => c * 1.15),
          to: clump(i % 6).map((c, k) => c + d[k] * 0.45),
          when: ((i * 5) % SPIKES) / SPIKES,
        };
      }),
      soaps = Array.from({ length: SOAPS }, (_, i) => {
        const g = new T.Group(),
          d = natOnBall(i, SOAPS);
        // a soap molecule: a head that likes water and a tail that likes fat. The tail points at the fat.
        g.add(
          natBall(T, 0.09, 0x5ab0ff, [0, 0.3, 0]),
          natMesh(T, new T.CylinderGeometry(0.025, 0.025, 0.3, 6), 0xdfe6ee, [0, 0.13, 0]),
        );
        g.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), new T.Vector3(...d));
        return { m: g, d, to: clump(i % 6).map((c, k) => c + d[k] * 0.5) };
      });
    for (let i = 0; i < 30; i++)
      bare.add(
        natBall(
          T,
          0.2,
          0x7d63c4,
          natOnBall(i, 30).map((c) => c * 0.8),
        ),
      );
    virus.add(shell, bare, ...fats.map((f) => f.m), ...spikes.map((f) => f.m), ...soaps.map((f) => f.m));
    scene.add(virus);
    const names = [
        natName(S, "Coat of fat", [-2.1, 1.55, 0.6], 0.5),
        natName(S, "Spike", [2.0, 1.6, 0.6], 0.5),
        natName(S, "Soap molecule", [2.6, -1.2, 0.6], 0.5),
        natName(S, "Protein shell", [0, -1.75, 0.6], 0.5),
        natName(S, "Fat blobs", [-3.2, -1.4, 0.6], 0.5),
      ],
      title = natName(S, "Flu virus", [0, 2.55, 0], 0.55);
    camera.position.set(0, 1.4, 10.6);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    natLift(S);
    let soap = 3,
      coat = true;
    const lerp = (m, a, b, t) => m.position.set(natMix(a[0], b[0], t), natMix(a[1], b[1], t), natMix(a[2], b[2], t));
    const draw = () => {
      const torn = coat ? natMix(0, 1, (soap - 3) / 7) : 0, // how much of the coat has been pulled away
        gone = (when) => natMix(0, 1, (torn * 1.25 - when) * 5);
      bare.visible = !coat;
      for (const f of fats) {
        f.m.visible = coat;
        lerp(f.m, f.home, f.to, gone(f.when));
      }
      for (const f of spikes) {
        f.m.visible = coat;
        lerp(f.m, f.home, f.to, gone(f.when));
      }
      soaps.forEach((f, i) => {
        f.m.visible = i < soap * 4;
        // soap first sticks its tail into the fat; once the coat tears, soap rides off round each blob of fat
        lerp(
          f.m,
          f.d.map((c) => c * (coat ? 1.22 : 1.5)),
          f.to,
          coat ? gone(i / SOAPS) : 0,
        );
      });
      names[0].visible = names[1].visible = coat && torn < 0.5;
      names[2].visible = soap > 0;
      names[3].visible = !coat || torn > 0.9;
      names[4].visible = coat && torn > 0.3;
      title.userData.set(coat ? "Flu virus" : "Virus, no fat coat");
      S.say(
        !coat
          ? "Some viruses have only a tough protein shell, which soap cannot pull apart so easily. Washing still lifts them off the skin and down the drain."
          : soap === 0
            ? "Flu viruses wear a thin coat of fat taken from the cell that built them. The spikes that open a cell's door sit in this coat. Add soap."
            : torn < 0.3
              ? "Each soap molecule has a head that likes water (blue) and a tail that likes fat. The tails push into the coat of fat."
              : torn < 0.95
                ? "Soap tails pull the fat apart: the coat tears into blobs and the spikes come away. Keep rubbing, about twenty seconds."
                : "The coat of fat and the spikes are gone. Without spikes the virus cannot get into a cell. Water rinses the pieces away.",
      );
    };
    S.slider("Soap and rubbing", [0, 10, 3, 1], "", (v) => {
      soap = v;
      draw();
    });
    S.toggle("Virus has a coat of fat", true, (on) => {
      coat = on;
      draw();
    });
    S.frame((dt) => !S.calm && (virus.rotation.y += dt * 0.15));
  },
};

/* ---------- Signs of life: a plant's day, speeded up ---------- */
SIMS["plant-day"] = {
  title: "A plant's day, speeded up",
  run(S) {
    const { T, scene, camera } = S,
      plant = new T.Group(),
      stem = natMesh(T, new T.CylinderGeometry(0.05, 0.07, 1, 8), 0x6a8a3a, [0, 0, 0]),
      sun = new T.Mesh(new T.SphereGeometry(0.4, 20, 14), new T.MeshBasicMaterial({ color: 0xffd23d })),
      moon = natBall(T, 0.3, 0xe8e6d8, [3.9, 3.9, -2]),
      sky = new T.Mesh(new T.PlaneGeometry(3.2, 3.6), new T.MeshBasicMaterial({ color: 0x8cc4ea })),
      leaves = [0, 1, 2, 3, 4].map((i) => {
        const g = new T.Group(),
          side = i % 2 ? -1 : 1,
          flaps = [];
        g.add(natRod(T, [0, 0, 0], [side * 1.25, 0, 0], 0.022, 0x6a8a3a));
        for (let k = 0; k < 6; k++)
          for (const z of [1, -1]) {
            const hinge = new T.Group();
            hinge.add(natBall(T, 0.2, 0x4fa54a, [0, 0, z * 0.22], [0.45, 0.12, 1.15]));
            hinge.position.set(side * (0.25 + k * 0.19), 0, 0);
            flaps.push({ hinge, z });
            g.add(hinge);
          }
        plant.add(g);
        return { g, side, flaps };
      });
    sky.position.set(3.6, 2.9, -2.4);
    plant.add(stem);
    scene.add(
      plant,
      sun,
      moon,
      sky,
      natMesh(T, new T.CylinderGeometry(0.55, 0.4, 0.7, 20), 0xb5653a, [0, 0.35, 0]),
      natFloor(T, 0x8a7a66, [9, 4], [0.6, 0, 0]),
      natMesh(T, new T.BoxGeometry(3.5, 0.14, 0.14), 0xe8e0d0, [3.6, 1.05, -2.3]),
      natMesh(T, new T.BoxGeometry(3.5, 0.14, 0.14), 0xe8e0d0, [3.6, 4.75, -2.3]),
      natMesh(T, new T.BoxGeometry(0.14, 3.8, 0.14), 0xe8e0d0, [1.9, 2.9, -2.3]),
      natMesh(T, new T.BoxGeometry(0.14, 3.8, 0.14), 0xe8e0d0, [5.3, 2.9, -2.3]),
    );
    plant.position.y = 0.7;
    plant.scale.setScalar(1.45);
    natName(S, "Window", [3.6, 5.3, -2.3], 0.5);
    natName(S, "Flower pot", [1.5, 0.35, 0.9], 0.5);
    const stemName = natName(S, "Stem", [-1.0, 1.0, 0.3], 0.5),
      leafName = natName(S, "Leaf", [0, 0, 0.6], 0.5),
      leafletName = natName(S, "Leaflets", [0, 0, 0.6], 0.5),
      sunName = natName(S, "Sun", [0, 0, 0], 0.5),
      moonName = natName(S, "Moon", [0, 0, 0], 0.5);
    camera.position.set(1.5, 5.7, 10.4);
    S.orbit.target.set(1.5, 2.4, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    natLift(S);
    let hour = 10,
      day = 5;
    const draw = () => {
      // how open the leaves are: wide by day, folded at night, changing over about two hours at dawn and dusk
      const open = natMix(0, 1, (hour - 5) / 2) * natMix(1, 0, (hour - 17) / 2),
        up = Math.sin((Math.PI * (hour - 6)) / 12),
        tall = 1 + day * 0.13,
        grown = 1 + Math.floor(day / 2.4); // how many leaves have come out so far
      stem.scale.y = tall;
      stem.position.y = tall / 2;
      plant.rotation.z = -day * 0.022; // day after day the shoot leans a little more to the window's light
      leaves.forEach((L, i) => {
        L.g.visible = i < grown;
        L.g.position.y = tall * (0.3 + (0.7 * (i + 0.6)) / grown);
        L.g.rotation.z = L.side * natMix(-0.5, 0.25, open); // the whole leaf droops at night
        L.flaps.forEach((f) => (f.hinge.rotation.x = -f.z * natMix(1.35, 0, open)));
      });
      sun.visible = sunName.visible = up > 0;
      sun.position.set(3.6 - Math.cos((Math.PI * (hour - 6)) / 12) * 1.3, 1.3 + up * 3, -2.5);
      sunName.position.set(sun.position.x, sun.position.y - 0.75, -2.3);
      moon.visible = moonName.visible = up <= 0;
      moonName.position.set(3.9, 3.15, -2);
      // the name tags ride on the plant: the stem low down, and the tip of the first leaf (leaflets half way along it)
      plant.updateMatrixWorld(true);
      const at = (x) => {
        const v = new T.Vector3(x * leaves[0].side, 0.22, 0).applyEuler(leaves[0].g.rotation).add(leaves[0].g.position);
        return plant.localToWorld(v);
      };
      stemName.position.set(-1.0, 0.7 + 1.45 * 0.12 * tall, 0.3);
      leafName.position.copy(at(1.3)).add(new T.Vector3(0.3, 0.5, 0.6));
      leafletName.position.copy(at(0.6)).add(new T.Vector3(0.3, -0.6, 0.6));
      sky.material.color.set(0x0c1430).lerp(new T.Color(0x8cc4ea), natMix(0, 1, up * 3 + 0.3));
      S.ambient.intensity = natMix(0.35, 1.1, up * 3 + 0.3);
      S.sun.intensity = natMix(0.2, 2, up * 3);
      S.say(
        `Day ${day}, ${natHour(hour).toLowerCase()}. ${
          open > 0.9
            ? "Leaves spread wide to catch the light."
            : open < 0.1
              ? "Leaflets fold and leaves droop, as this plant does every night."
              : "The leaflets are slowly moving."
        } Plants move, sense light and grow, only slowly: a whole day here takes a few seconds.`,
      );
    };
    const clock = S.slider("Hour of the day", [0, 24, 10, 0.5], "", (v) => {
      hour = v;
      draw();
    });
    S.slider("Days since sprouting", [1, 10, 5, 1], "", (v) => {
      day = v;
      draw();
    });
    natPlay(S, clock, [0, 24], 12, () => hour);
  },
};
