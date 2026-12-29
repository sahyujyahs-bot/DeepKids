/* 3D scenes, group "next2": friction (where surfaces touch, which way friction pushes, atoms that jiggle, rollers, the
   Moon's slow goodbye) and moons, asteroids and comets (list: app/content/3d_sims/batch04.md and batch08.md). Engine and the
   way a scene is written: 12-sim-engine.js. Pieces from other files: name tags and the view (`life4Name`, `life4Lift`,
   `life4Bone` in 12-sims-life4.js), the space pieces (`spaceStars`, `spaceGlow`, `spaceRing`, `spacePlay`, `spaceDice`) in
   12-sims-space.js, `sp2Ball`, `sp2Sun`, `sp2Round` and `sp2Run` (12-sims-space2.js), and the Earth's skin (`earthSkin`,
   `onEarth`, 12-sims-seasons.js). Every scene names what it draws, keeps its action in the top of the picture, and says in
   few words what is a model. */

// the view for a scene: where the child looks from and at, and how near and far the view may go; the picture is lifted so
// that the scene sits in its top two thirds, and the name tags are sized for the distance. Call it after every tag is made.
const nx2View = (S, at, from, near, far) => {
  S.camera.position.set(...from);
  S.orbit.target.set(...at);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
  life4Lift(S);
};
// a round bar of colour from `from` to `to` drawn on a flat picture that faces the child, with the place `at` (0 to 1)
// marked: gives draw(at)
const nx2Scale = (S, [x, y, z], from, to) => {
  const pic = simPicture(S, [x, y, z], [256, 28], 0.011, false, true);
  return (at) => {
    const g = pic.g,
      fade = g.createLinearGradient(8, 0, 248, 0);
    g.clearRect(0, 0, 256, 28);
    fade.addColorStop(0, from);
    fade.addColorStop(1, to);
    g.fillStyle = fade;
    g.fillRect(8, 12, 240, 14);
    g.fillStyle = "#fff";
    g.beginPath();
    g.moveTo(8 + at * 240, 11);
    g.lineTo(8 + at * 240 - 7, 0);
    g.lineTo(8 + at * 240 + 7, 0);
    g.fill();
    pic.done();
  };
};

// ---------- friction: where two surfaces really touch (forces.friction) ----------
const CONTACT_COLS = 6; // bumps across each block
const CONTACT_ROWS = 3; // bumps front to back
SIMS["contact-spots"] = {
  title: "Where two surfaces really touch",
  run(S) {
    const { T, scene } = S,
      dice = simRandom(31),
      n = CONTACT_COLS * CONTACT_ROWS,
      at = (i) => [((i % CONTACT_COLS) - (CONTACT_COLS - 1) / 2) * 0.8, (Math.floor(i / CONTACT_COLS) - 1) * 0.8],
      low = Array.from({ length: n }, () => 0.3 + dice() * 0.4),
      high = Array.from({ length: n }, () => 0.3 + dice() * 0.4),
      wood = simMat(T, 0xb98a5a, 0.8),
      stone = simMat(T, 0x7f8a9a, 0.8),
      top = new T.Group(),
      spotMat = new T.MeshBasicMaterial({ color: 0xff3b30 }),
      spots = low.map(() => {
        const m = new T.Mesh(new T.SphereGeometry(1, 12, 8), spotMat);
        scene.add(m);
        return m;
      }),
      tag = life4Name(S, "Touching spot", [0, 0, 0]);
    let press = 60,
      more = false;
    scene.add(simShape(T, new T.BoxGeometry(5.4, 0.6, 3.4), 0x6e7a8a, [0, -0.3, 0]));
    top.add(simShape(T, new T.BoxGeometry(5.4, 0.6, 3.4), 0xc89b6a, [0, 0.3, 0]));
    scene.add(top);
    low.forEach((h, i) => {
      const [x, z] = at(i);
      scene.add(simAt(new T.Mesh(new T.CylinderGeometry(0.04, 0.26, h, 12), stone), x, h / 2, z));
    });
    high.forEach((h, i) => {
      const [x, z] = at(i);
      top.add(simAt(new T.Mesh(new T.CylinderGeometry(0.26, 0.04, h, 12), wood), x, -h / 2, z));
    });
    life4Name(S, "Top block", [-2.2, 2.7, 0]);
    life4Name(S, "Bottom block", [-1.9, -0.3, 1.8]);
    life4Name(S, "Air gap", [3.3, 0.7, 0]);
    const draw = () => {
      const gap = 1.45 - press * 0.0055;
      let touching = 0,
        best = -1,
        bestAt = 0;
      top.position.y = gap;
      spots.forEach((m, i) => {
        const over = low[i] + high[i] - gap,
          [x, z] = at(i);
        m.visible = over > 0;
        if (over <= 0) return;
        touching++;
        m.position.set(x, low[i] - over / 2, z);
        m.scale.set(0.1 + over * 0.5, 0.07, 0.1 + over * 0.5);
        if (over > best) (best = over), (bestAt = i);
      });
      tag.visible = touching > 0;
      if (touching) tag.position.set(at(bestAt)[0], low[bestAt] - 0.65, at(bestAt)[1] + 1.4);
      S.say(
        more
          ? "At the red spots, atoms of the two blocks pull on each other and stick. Bumps catching is not the only grip."
          : touching
            ? `Only ${touching} of ${n} bumps touch, at tiny red spots. Press harder: more spots, and bigger ones.`
            : "No bumps touch yet, so there is no grip. Press harder.",
      );
    };
    S.slider("Press down", [0, 100, press, 1], "", (v) => ((press = v), draw()));
    S.toggle("What holds them?", false, (on) => ((more = on), draw()));
    S.sun.position.set(2, 8, 8);
    nx2View(S, [0, 1, 0], [0.6, 2.6, 9], 5, 16);
  },
};

// ---------- friction: which way it pushes (forces.friction) ----------
const WALK_LEG = 2; // how long a leg is
SIMS["friction-forward"] = {
  title: "Which way does friction push?",
  run(S) {
    const { T, scene } = S,
      skin = 0xe0a878,
      legA = life4Bone(T, scene, 0x2f5fb3),
      legB = life4Bone(T, scene, 0x6f8fd6),
      body = life4Bone(T, scene, 0xe8663d),
      head = simShape(T, new T.SphereGeometry(0.34, 20, 14), skin, [0, 0, 0]),
      shoeA = simShape(T, new T.BoxGeometry(0.7, 0.16, 0.4), 0x222222, [0, 0.08, 0]),
      shoeB = simShape(T, new T.BoxGeometry(0.7, 0.16, 0.4), 0x222222, [0, 0.08, 0]),
      pushBack = simArrow(S, 0x4aa3ff, 0.07),
      friction = simArrow(S, 0xff9a2e, 0.07),
      floor = simShape(T, new T.BoxGeometry(14, 0.3, 2.4), 0x6b5a4a, [0, -0.15, 0]),
      names = [life4Name(S, "Foot pushes back", [0, 0, 0]), life4Name(S, "Friction: forward", [0, 0, 0])],
      hip = new T.Vector3(),
      foot = new T.Vector3(),
      shoulder = new T.Vector3(),
      other = new T.Vector3();
    let step = 0.35,
      ice = false;
    scene.add(head, shoeA, shoeB, floor);
    for (let i = -6; i <= 6; i++) scene.add(simShape(T, new T.BoxGeometry(0.1, 0.02, 2.4), 0x4a3c30, [i, 0.01, 0]));
    const draw = () => {
      const slide = ice ? step * 1.6 : 0,
        dx = -0.8 + 1.6 * step,
        fx = -0.4 - slide,
        hx = fx + dx,
        hy = Math.sqrt(WALK_LEG * WALK_LEG - dx * dx) + 0.16,
        gx = hx + dx, // the other foot swings from behind the hip to in front of it
        lift = 0.5 * Math.sin(Math.PI * step);
      legA(hip.set(hx, hy, 0), foot.set(fx, 0.16, 0), 0.13);
      shoeA.position.set(fx + 0.15, 0.08, 0);
      other.set(gx, 0.16 + lift, 0);
      legB(hip, other, 0.13);
      shoeB.position.set(gx + 0.15, 0.08 + lift, 0);
      body(hip, shoulder.set(hx + 0.1, hy + 1.5, 0), 0.2);
      head.position.set(hx + 0.12, hy + 1.95, 0);
      pushBack.set(fx + 0.5, 0.15, 1.1, -1.4, 0, 0);
      friction.set(fx - 0.3, 0.55, 0.3, ice ? 0.15 : 1.4, 0, 0);
      names[0].position.set(fx - 0.4, -0.45, 1.3);
      names[1].position.set(fx + 2.3, 0.95, 0.3);
      S.say(
        ice
          ? "On ice friction is tiny, so your foot slides back and you stay where you are. No grip, no walking."
          : "Your foot pushes the ground back. The ground's friction pushes you forward: that is how you walk.",
      );
    };
    const stepper = S.slider("Step", [0, 1, step, 0.01], "", (v) => ((step = v), draw()));
    sp2Run(S, stepper, () => step, 0.35, 1, true);
    S.toggle("Ice", false, (on) => ((ice = on), floor.material.color.set(on ? 0xbfe3f2 : 0x6b5a4a), draw()));
    nx2View(S, [0, 2.2, 0], [0.5, 3.2, 11.5], 6, 18);
  },
};

// ---------- friction: atoms that jiggle (forces.friction) ----------
const ATOM_GAP = 0.62; // the space between atoms
const ATOM_BLOCK = [6, 2, 3]; // atoms across, up and front to back, in each block
// how warm the rubbed atoms are, 0 (cool) to 1 (hot), after `s` seconds of rubbing at this speed and press
const atomHeat = (h, s, speed, press) => h + (0.004 * speed * press * (1 - h) - 0.02 * h) * s;
SIMS["atoms-jiggle"] = {
  title: "Rubbing makes atoms jiggle",
  run(S) {
    const { T, scene } = S,
      [nx, ny, nz] = ATOM_BLOCK,
      per = nx * ny * nz,
      spot = [],
      pos = new Float32Array(per * 2 * 3),
      col = new Float32Array(per * 2 * 3),
      geo = new T.BufferGeometry(),
      cool = new T.Color(0x3a8bff),
      hot = new T.Color(0xff3b1f),
      tint = new T.Color(),
      bar = nx2Scale(S, [0, -2.0, 0], "#3a8bff", "#ff3b1f"),
      outline = (y, color) =>
        simAt(
          new T.Mesh(
            new T.BoxGeometry(nx * ATOM_GAP + 0.2, ny * ATOM_GAP + 0.1, nz * ATOM_GAP + 0.1),
            new T.MeshBasicMaterial({ color, transparent: true, opacity: 0.16, depthWrite: false }),
          ),
          0,
          y,
          0,
        );
    let heat = 0.3,
      speed = 5,
      press = 3,
      phase = 0;
    for (let b = 0; b < 2; b++)
      for (let k = 0; k < per; k++) {
        const x = (k % nx) - (nx - 1) / 2,
          y = Math.floor(k / nx) % ny,
          z = Math.floor(k / (nx * ny)) - (nz - 1) / 2;
        spot.push([
          x * ATOM_GAP + (b ? 0.5 * ATOM_GAP * (y % 2 ? 1 : 0) : 0),
          (b ? y + ny - 1 : y - ny + 1) * ATOM_GAP - 0.3,
          z * ATOM_GAP,
        ]);
      }
    geo.setAttribute("position", new T.BufferAttribute(pos, 3));
    geo.setAttribute("color", new T.BufferAttribute(col, 3));
    const atoms = new T.Points(
      geo,
      new T.PointsMaterial({
        map: simFade(T, [
          [0, "rgba(255,255,255,1)"],
          [0.55, "rgba(255,255,255,.9)"],
          [1, "rgba(255,255,255,0)"],
        ]),
        size: 0.85,
        vertexColors: true,
        transparent: true,
        depthWrite: false,
      }),
    );
    atoms.frustumCulled = false;
    scene.add(atoms, outline(-0.61, 0x9aa7bd), outline(0.63, 0xd9b08a));
    life4Name(S, "Top block", [-2.3, 1.75, 0]);
    life4Name(S, "Bottom block", [-2.1, -1.5, 0]);
    life4Name(S, "Atoms: fuzzy clouds", [0.4, 3.0, 0]);
    life4Name(S, "Cool", [-1.5, -2.25, 0], 0.55);
    life4Name(S, "Hot", [1.5, -2.25, 0], 0.55);
    life4Name(S, "Heat", [0, -2.25, 0], 0.55);
    const draw = (t) => {
      const amp = 0.02 + 0.13 * heat,
        rate = 5 + 14 * heat,
        slide = Math.sin(phase) * 0.55;
      tint.copy(cool).lerp(hot, heat);
      for (let i = 0; i < per * 2; i++) {
        const [x, y, z] = spot[i],
          q = i * 2.399;
        pos.set(
          [
            x + (i >= per ? slide : 0) + amp * Math.sin(t * rate + q),
            y + amp * Math.sin(t * rate * 1.3 + q * 2),
            z + amp * Math.sin(t * rate * 0.9 + q * 3),
          ],
          i * 3,
        );
        col.set([tint.r, tint.g, tint.b], i * 3);
      }
      geo.attributes.position.needsUpdate = geo.attributes.color.needsUpdate = true;
      bar(heat);
      S.say(
        `${heat < 0.3 ? "Cool" : heat < 0.65 ? "Warm" : "Hot"}: rubbing faster or harder makes atoms jiggle more. Atoms are fuzzy clouds, not hard balls.`,
      );
    };
    let now = 0;
    S.frame((dt, t) => {
      now = t;
      if (!S.calm) {
        phase += dt * speed * 0.9;
        heat = atomHeat(heat, dt, speed, press);
      }
      draw(S.calm ? 0.4 : t);
    });
    S.slider("Rub speed", [0, 10, speed, 1], "", (v) => (speed = v));
    S.slider("Press down", [1, 5, press, 1], "", (v) => (press = v));
    S.buttons([
      [
        "Rub 5 s",
        () => {
          for (let i = 0; i < 50; i++) heat = atomHeat(heat, 0.1, Math.max(speed, 2), press);
          phase += 2;
          draw(now);
        },
      ],
      [
        "Cool down",
        () => {
          heat = 0;
          draw(now);
        },
      ],
    ]);
    S.sun.position.set(2, 8, 8);
    nx2View(S, [0, 0.2, 0], [0, 1.4, 7.8], 5, 16);
  },
};

// ---------- friction: rolling lowers it (forces.friction) ----------
const ROLL_WAYS = [
  ["Sliding", 0.25, 0],
  ["Rollers", 0.03, 0.44],
  ["Balls", 0.01, 0.44],
]; // the way the box goes: its name, how much pull for each kilogram (in tens of newtons), how high it rides
SIMS["rollers-balls"] = {
  title: "Sliding, rollers and ball bearings",
  run(S) {
    const { T, scene } = S,
      box = new T.Group(),
      roll = Array.from({ length: 5 }, () => {
        const m = new T.Mesh(
          new T.CylinderGeometry(0.22, 0.22, 2.1, 20),
          simMat(T, 0xc9ccd4, 0.35, { metalness: 0.4 }),
        );
        m.rotation.x = Math.PI / 2;
        m.add(simShape(T, new T.BoxGeometry(0.08, 2.12, 0.12), 0xe8663d, [0.14, 0, 0]));
        scene.add(m);
        return m;
      }),
      balls = Array.from({ length: 5 }, () => {
        const m = simShape(T, new T.SphereGeometry(0.2, 18, 12), 0xc9ccd4, [0, 0, 0], { metalness: 0.4 });
        m.add(simShape(T, new T.BoxGeometry(0.1, 0.1, 0.1), 0xe8663d, [0.18, 0, 0]));
        scene.add(m);
        return m;
      }),
      bricks = Array.from({ length: 5 }, (_, i) => {
        const m = simShape(T, new T.BoxGeometry(1.5, 0.26, 1), i % 2 ? 0xc0583a : 0xd9694a, [
          i % 2 ? 0.08 : -0.08,
          1.14 + i * 0.27,
          0,
        ]);
        box.add(m);
        return m;
      }),
      pull = simArrow(S, 0xff9a2e, 0.08),
      grip = simArrow(S, 0xff4a4a, 0.08),
      pullName = life4Name(S, "Pull", [0, 0, 0]),
      gripName = life4Name(S, "Friction", [0, 0, 0]),
      plate = simShape(T, new T.BoxGeometry(5.6, 0.1, 2.1), 0x8a93a3, [0, 0.05, 0]);
    let way = 0,
      load = 3,
      move = 0.6;
    box.add(simShape(T, new T.BoxGeometry(3.2, 1, 1.8), 0xb98a5a, [0, 0.5, 0]));
    scene.add(box, plate, simShape(T, new T.BoxGeometry(13, 0.3, 3), 0x4a4f5c, [0.5, -0.15, 0]));
    for (let i = -6; i <= 7; i++) scene.add(simShape(T, new T.BoxGeometry(0.06, 0.02, 3), 0x6b7080, [i, 0.01, 0]));
    const boxName = life4Name(S, "Box", [0, 0, 0]);
    const draw = () => {
      const [name, perKg, lift] = ROLL_WAYS[way],
        newtons = perKg * load * 10,
        bx = -1.4 + move,
        base = lift ? lift + 0.1 : 0,
        under = (list, on, y, spin) =>
          list.forEach((m, i) => {
            m.visible = on;
            m.position.set(-2.6 + i * 0.9 + move / 2 + (way === 1 ? 0 : -0.1), y, 0);
            m.rotation.z = -move / 2 / spin;
          });
      box.position.set(bx, base, 0);
      plate.visible = way === 2;
      under(roll, way === 1, 0.23, 0.22);
      under(balls, way === 2, 0.31, 0.2);
      bricks.forEach((m, i) => (m.visible = i < load));
      pull.set(bx + 1.6, base + 0.35, 0, newtons * 0.16, 0, 0);
      grip.set(bx + 1.6, base + 0.08, 1.05, -newtons * 0.16, 0, 0);
      pullName.position.set(bx + 2.9 + newtons * 0.16, base + 0.35, 0);
      boxName.position.set(bx - 0.9, base + 0.55, 1);
      gripName.position.set(bx + 1.6 - newtons * 0.08, -0.5, 1.2);
      pullName.userData.set(`Pull: ${+newtons.toFixed(1)} N`);
      S.say(
        way
          ? `${name}: only ${+newtons.toFixed(1)} N of pull for the same box. Rolling still has some friction, never none.`
          : `Sliding: it takes ${+newtons.toFixed(1)} N of pull. Try rollers or balls under the box.`,
      );
    };
    const slide = S.slider("Slide along", [0, 2, move, 0.02], "", (v) => ((move = v), draw()));
    S.slider("Bricks on top", [1, 5, load, 1], "", (v) => ((load = v), draw()));
    sp2Run(S, slide, () => move, 0.5, 2, false);
    S.buttons(ROLL_WAYS.map(([name], i) => [name, () => ((way = i), draw())]));
    nx2View(S, [0.8, 0.9, 0], [1, 2.4, 10.5], 6, 18);
  },
};

// ---------- friction: the Moon's slow goodbye (forces.friction) ----------
const GOODBYE_EARTH = 1.6;
const GOODBYE_LEAD = 0.4; // how far ahead of the Moon the water bulge is dragged, drawn much bigger than it is
SIMS["moon-goodbye"] = {
  title: "The Moon's slow goodbye",
  run(S) {
    const { T, scene } = S,
      earth = new T.Mesh(
        new T.SphereGeometry(GOODBYE_EARTH, 40, 24),
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 }),
      ),
      bulge = new T.Mesh(
        new T.SphereGeometry(1, 32, 20),
        new T.MeshBasicMaterial({ color: 0x5ec8ff, transparent: true, opacity: 0.35, depthWrite: false }),
      ),
      moon = sp2Ball(T, 0.5, 0xcfcfd4),
      ring = spaceRing(T, 1, 0x5a6a94, 0.5),
      spin = simArrow(S, 0xffffff, 0.06),
      names = {
        moon: life4Name(S, "Moon", [0, 0, 0]),
        bulge: life4Name(S, "Water bulge", [0, 0, 0]),
        day: life4Name(S, "", [0, 3.15, 0]),
        spin: life4Name(S, "Earth turns", [0, -2.3, 1.9]),
      };
    let time = 0,
      angle = 0.9;
    bulge.scale.set(GOODBYE_EARTH * 1.3, GOODBYE_EARTH * 1.05, GOODBYE_EARTH * 1.05);
    scene.add(earth, bulge, moon, ring);
    scene.add(spaceStars(T, 60));
    spin.set(-0.8, 0.1, GOODBYE_EARTH + 0.35, 1.6, 0, 0);
    const draw = () => {
      const km = 384400 + 380 * time,
        r = 6 * (1 + (10 * (km - 384400)) / 384400),
        hours = +(24 + 0.05 * time).toFixed(1),
        lead = angle + GOODBYE_LEAD,
        [mx, , mz] = sp2Round(r, angle),
        [bx, , bz] = sp2Round(GOODBYE_EARTH * 1.45, lead);
      moon.position.set(mx, 0, mz);
      ring.scale.setScalar(r);
      bulge.rotation.y = lead;
      names.moon.position.set(mx, 0.95, mz);
      names.bulge.position.set(bx, 0.7, bz);
      names.day.userData.set(`A day: ${hours} hours`);
      S.say(
        `${time === 0 ? "Today" : `${Math.abs(time)} crore years ${time < 0 ? "ago" : "later"}`}: a day is about ${hours} hours, the Moon ${(Math.round(km / 1000) * 1000).toLocaleString("en-IN")} km away. Tides drag Earth's turning and push the Moon out 3.8 cm a year (not to scale).`,
      );
    };
    S.slider("Time (crore years)", [-40, 40, time, 1], "", (v) => ((time = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      angle += dt * 0.55;
      earth.rotation.y += dt * 1.6;
      draw();
    });
    nx2View(S, [0, 0, 0], [0, 9, 13.5], 8, 26);
  },
};

// ---------- moons, asteroids and comets: the dust trail behind a comet (sky.moons-asteroids-comets) ----------
const DUST_SHOWERS = [
  ["Geminids", 347, "Phaethon, a rocky body that sheds dust", "Gemini"],
  ["Perseids", 223, "comet Swift-Tuttle", "Perseus"],
  ["Orionids", 293, "Halley's comet", "Orion"],
]; // the shower, the day of the year (1 January is 0) the Earth crosses the trail, who left the dust, the star group it seems to come from
const DUST_EARTH = 3; // the Earth's path, drawn this wide (the Sun to the Earth)
const DUST_E = 0.758; // how stretched the trail's oval is
const DUST_P = 1.934; // its width at the Sun, so that it crosses the Earth's path at 118° from its nearest point
const DUST_CROSS = 2.058; // that angle in radians
const DUST_STREAKS = 16; // most shooting stars shown at once
// the Earth's place on its path on this day of the year (an angle)
const dustAngle = (day) => (2 * Math.PI * (day - 80)) / 365;
// a place on the dust trail at angle nu from its nearest point, when it crosses the Earth's path at angle `cross`
const dustSpot = (cross, nu) => {
  const r = DUST_P / (1 + DUST_E * Math.cos(nu));
  return sp2Round(r, cross - DUST_CROSS + nu);
};
SIMS["dust-trail"] = {
  title: "Crossing a comet's dust trail",
  run(S) {
    const { T, scene } = S,
      dice = simRandom(5),
      mat = new T.MeshBasicMaterial({ color: 0xffb14a, transparent: true, opacity: 0.32, depthWrite: false }),
      trail = new T.Mesh(new T.BufferGeometry(), mat),
      dust = spaceDots(
        T,
        Array.from({ length: 1080 }, () => 0),
        0.14,
        0xffc87a,
      ),
      earth = sp2Ball(T, 0.32, 0x4f9fe8),
      names = {
        sun: life4Name(S, "Sun", [0, 0.9, 0]),
        earth: life4Name(S, "Earth", [0, 0, 0], 0.6),
        trail: life4Name(S, "Dust trail", [0, 0, 0], 0.6),
        path: life4Name(S, "Earth's path", [0, 0, 0], 0.55),
      },
      sky = new T.Group(),
      side = new T.PerspectiveCamera(55, 1, 0.1, 100),
      lines = new T.LineSegments(
        new T.BufferGeometry(),
        new T.LineBasicMaterial({ vertexColors: true, blending: T.AdditiveBlending, transparent: true }),
      ),
      starPos = Array.from({ length: 70 }, () => [300 + (dice() - 0.5) * 15, (dice() - 0.5) * 15, -9.9]),
      mark = spaceGlow(T, 0xffd76a, 1.1);
    let day = DUST_SHOWERS[0][1],
      shower = 0,
      now = 0;
    const seg = new Float32Array(DUST_STREAKS * 6),
      shade = new Float32Array(DUST_STREAKS * 6),
      hash = (n) => (((Math.sin(n * 127.1) * 43758.5453) % 1) + 1) % 1;
    lines.geometry.setAttribute("position", new T.BufferAttribute(seg, 3));
    lines.geometry.setAttribute("color", new T.BufferAttribute(shade, 3));
    lines.frustumCulled = false;
    sp2Sun(S, 0.45);
    scene.add(spaceStars(T, 60), spaceRing(T, DUST_EARTH, 0x4f9fe8, 0.7), trail, dust, earth);
    // the small night-sky view, kept far off to one side where only its own camera looks
    sky.add(
      simAt(new T.Mesh(new T.PlaneGeometry(16, 16), new T.MeshBasicMaterial({ color: 0x0a1230 })), 300, 0, -10),
      spaceDots(T, starPos.flat(), 0.22, 0xdfe6ff),
      simAt(mark, 301.5, 2, -9.8),
      lines,
    );
    sky.traverse((o) => o.layers.set(2));
    scene.add(sky);
    side.layers.set(2);
    side.position.set(300, 0, 0);
    side.lookAt(300, 0, -10);
    S.inset(side, "Night sky", [0.66, 0.47, 0.32]);
    const draw = () => {
      const [name, peak, source, group] = DUST_SHOWERS[shower],
        cross = dustAngle(peak),
        off = Math.abs(((day - peak + 182.5) % 365) - 182.5),
        near = Math.exp(-((off / 5) ** 2)),
        [ex, , ez] = sp2Round(DUST_EARTH, dustAngle(day)),
        pts = [],
        grains = dust.geometry.attributes.position;
      for (let nu = -0.8; nu <= 2.3; nu += 0.1) pts.push(dustSpot(cross, nu));
      simReshape(trail, simPipe(T, pts, 0.13, 80));
      for (let i = 0; i < 120; i++) {
        const [x, , z] = dustSpot(cross, -0.8 + (i / 119) * 3.1);
        for (let k = 0; k < 3; k++) {
          const wide = 0.1 + 0.1 * k;
          grains.setXYZ(
            i * 3 + k,
            x + wide * (hash(i * 3 + k) - 0.5),
            wide * (hash(i + k * 91) - 0.5),
            z + wide * (hash(i * 7 + k) - 0.5),
          );
        }
      }
      grains.needsUpdate = true;
      earth.position.set(ex, 0, ez);
      names.earth.position.set(ex * 0.62, 0.9, ez * 0.62);

      names.earth.userData.set(`Earth: ${dateName(day)}`);
      // the trail's name goes where it is farthest from the other names, so that they do not pile up
      const path = sp2Round(DUST_EARTH, dustAngle(day) + Math.PI),
        crowd = [
          [ex, ez],
          [ex * 0.62, ez * 0.62],
          [0, 0],
          [path[0], path[2]],
        ],
        room = (p) => Math.min(...crowd.map(([x, z]) => Math.hypot(p[0] - x, p[2] - z))),
        far = [0.2, 1.2, 2.3].map((nu) => dustSpot(cross, nu)).sort((p, q) => room(q) - room(p))[0];
      names.trail.position.set(far[0], 0.6, far[2]);
      names.path.position.set(path[0], 0.2, path[2]);
      sky.userData.count = Math.round(near * DUST_STREAKS) + (near > 0.03 ? 1 : 0);
      S.say(
        near > 0.5
          ? `${dateName(day)}: Earth is crossing dust left by ${source}. Grains burn in our air: shooting stars from one spot, in ${group}.`
          : `${dateName(day)}: little dust here. The ${name} come when Earth meets the trail, about ${dateName(peak)}. Trail drawn far too thick.`,
      );
    };
    S.frame((dt, t) => {
      now = S.calm ? 0.5 : t;
      const n = sky.userData.count;
      for (let i = 0; i < DUST_STREAKS; i++) {
        const k = now * 0.7 + i * 0.37,
          cycle = Math.floor(k),
          life = k - cycle,
          a = hash(i * 31 + cycle * 7) * 6.2832,
          r0 = 1.2 + hash(i * 17 + cycle * 3) * 4,
          len = 1.2 + hash(i * 13 + cycle) * 1.6,
          b = i < n ? Math.sin(Math.PI * life) : 0,
          [x, y] = [301.5 + Math.cos(a) * r0, 2 + Math.sin(a) * r0];
        seg.set([x, y, -9.8, x + Math.cos(a) * len, y + Math.sin(a) * len, -9.8], i * 6);
        shade.set([b, b, b, b * 0.2, b * 0.2, b * 0.2], i * 6);
      }
      lines.geometry.attributes.position.needsUpdate = lines.geometry.attributes.color.needsUpdate = true;
    });
    const date = S.slider("Date", [0, 364, day, 1], "", (v) => ((day = v), draw()));
    sp2Run(S, date, () => day, 25, 365, false);
    S.buttons(
      DUST_SHOWERS.map(([name, peak], i) => [
        name,
        () => {
          shower = i;
          date.set(peak);
        },
      ]),
    );
    nx2View(S, [2.2, 0, 0.3], [2.2, 11.5, 8.6], 6, 24);
  },
};

// ---------- a shooting star: why it glows (sky.moons-asteroids-comets) ----------
const METEOR_TOP = 125; // how high up (km) the grain starts, in this picture
const METEOR_STEP = 0.05; // how high a kilometre is drawn
const METEOR_SIZES = [
  ["Grain", "A grain of sand", 95, 0.06, 0.4],
  ["Pebble", "A pebble", 82, 0.1, 0.4],
  ["Ball", "A cricket ball", 62, 0.16, 0.5],
  ["Rock", "A football-size rock", 0, 0.24, 0.7],
  ["Boulder", "A boulder", -40, 0.36, 0.7],
]; // the button, the words, how high a 30 km/s fall ends (km), how big it is drawn, how much faster speed lifts the end
// where a falling thing starts to glow, and where its fall ends (0 when it reaches the ground), in km up
const meteorFall = (size, speed) => {
  const [, , base, , lift] = METEOR_SIZES[size],
    glow = Math.min(118, 105 + (speed - 30) * 0.4);
  return { glow, end: Math.max(0, Math.min(base + (speed - 30) * lift, glow - 6)) };
};
SIMS["shooting-star-glow"] = {
  title: "Why a shooting star glows",
  run(S) {
    const { T, scene } = S,
      back = simSheet(T, 7, 6.6, 128, true),
      grain = simShape(T, new T.SphereGeometry(1, 16, 12), 0x7a6a5c, [0, 0, 0]),
      glow = spaceGlow(T, 0xffb060, 1),
      outer = new T.Mesh(
        new T.CylinderGeometry(1, 1, 1, 10),
        new T.MeshBasicMaterial({ color: 0xff8a2a, transparent: true, opacity: 0.45 }),
      ),
      inner = new T.Mesh(new T.CylinderGeometry(1, 1, 1, 10), new T.MeshBasicMaterial({ color: 0xfff0a0 })),
      tag = life4Name(S, "Meteor", [0, 0, 0]),
      up = new T.Vector3(),
      down = new T.Vector3();
    let size = 1,
      speed = 30,
      fall = 0.25;
    const g = back.g;
    for (let y = 0; y < back.H; y++) {
      g.fillStyle = `rgb(${Math.round(8 + (y / back.H) * 120)},${Math.round(14 + (y / back.H) * 150)},${Math.round(40 + (y / back.H) * 190)})`;
      g.fillRect(0, y, back.W, 1);
    }
    g.fillStyle = "rgba(255,255,255,.35)";
    for (const km of [100, 50]) g.fillRect(0, back.H * (1 - (km * METEOR_STEP) / 6.6), back.W, 1);
    back.done();
    scene.add(
      simAt(back.mesh, 0, 3.3, -0.6),
      simShape(T, new T.BoxGeometry(7, 0.5, 2), 0x6b5a3a, [0, -0.25, 0]),
      grain,
      glow,
      outer,
      inner,
    );
    life4Name(S, "Ground", [-2.7, 0.35, 0.2]);
    life4Name(S, "50 km up", [-2.5, 2.5, 0.2]);
    life4Name(S, "100 km up", [-2.5, 5, 0.2]);
    life4Name(S, "Space", [-2.9, 6.1, 0.2]);
    const at = (km) => [-1.5 + (METEOR_TOP - km) * 0.014, km * METEOR_STEP, 0];
    const draw = () => {
      const { glow: start, end } = meteorFall(size, speed),
        alt = Math.max(0, METEOR_TOP - fall * METEOR_TOP),
        lands = end === 0,
        burnt = !lands && alt <= end,
        past = lands ? 0 : Math.max(0, end - alt) / 10,
        shine = alt <= start && !burnt,
        here = at(burnt ? end : alt),
        tail = Math.min(start - alt, 8 + speed * 0.35);
      grain.visible = !burnt;
      grain.position.set(...here);
      grain.scale.setScalar(METEOR_SIZES[size][3] * 0.5 + 0.05);
      glow.visible = (shine || (burnt && past < 1)) && alt <= start;
      glow.position.set(...here);
      glow.scale.setScalar((0.6 + speed * 0.02) * (burnt ? 1 + 2 * (1 - past) : 1) * (lands && alt === 0 ? 0 : 1));
      const trail = glow.visible && tail > 0 && alt > 0;
      [outer, inner].forEach((m, i) => {
        m.visible = trail;
        if (trail) {
          simLay(T, m, up.set(...at(Math.min(alt + tail, start))), down.set(...here));
          m.scale.x = m.scale.z = (i ? 0.03 : 0.07) + METEOR_SIZES[size][3] * 0.15;
        }
      });
      const phase = burnt ? "" : lands && alt === 0 ? "Meteorite" : shine ? "Meteor" : "Meteoroid";
      tag.visible = !!phase;
      tag.userData.set(phase || "Meteor");
      tag.position.set(here[0] + 1.0, here[1] + 0.35, 0.3);
      const [, words] = METEOR_SIZES[size];
      S.say(
        lands
          ? `${words} at ${speed} km/s is too big to burn up. It reaches the ground: a meteorite.`
          : `${words} at ${speed} km/s glows high up and burns away: a meteor. The glow is hot squashed air and burning grain.`,
      );
    };
    const drop = S.slider("Fall", [0, 1.3, fall, 0.01], "", (v) => ((fall = v), draw()));
    S.slider("Speed", [11, 72, speed, 1], " km/s", (v) => ((speed = v), draw()));
    const play = spacePlay(S, true);
    S.frame((dt) => {
      if (!play.on || S.calm) return;
      const end = meteorFall(size, speed).end,
        next = fall + dt * 0.25;
      drop.set(next > (end ? (METEOR_TOP - end) / METEOR_TOP + 0.15 : 1.25) ? 0 : next);
    });
    S.buttons(METEOR_SIZES.map(([name], i) => [name, () => ((size = i), draw())]));
    nx2View(S, [0, 3.2, 0], [0, 3.4, 12], 6, 18);
  },
};

// ---------- three moons cut open (sky.moons-asteroids-comets) ----------
// a ball that can be cut open: gives { ball, show(layers, wedge, skin) }; show draws it with a wedge taken out (an angle, 0 to a quarter turn)
// and each layer ([from, to] as shares of the radius, colour) shown on the two cut faces
const nx2Slice = (S, R) => {
  const { T } = S,
    ball = new T.Group();
  S.scene.add(ball);
  const show = (layers, wedge, skin) => {
    ball.children.slice().forEach((o) => (o.geometry.dispose(), o.material.dispose(), ball.remove(o)));
    ball.add(
      new T.Mesh(
        new T.SphereGeometry(R, 48, 32, -Math.PI, 2 * Math.PI - wedge),
        new T.MeshStandardMaterial({ color: skin, roughness: 0.9, side: T.DoubleSide }),
      ),
    );
    if (wedge > 0.03)
      for (const turn of [0, -wedge])
        for (const [from, to, colour] of layers) {
          const face = new T.Mesh(
            new T.RingGeometry(R * from, R * to, 48, 1, -Math.PI / 2, Math.PI),
            new T.MeshStandardMaterial({ color: colour, roughness: 0.8, side: T.DoubleSide }),
          );
          face.rotation.y = turn;
          ball.add(face);
        }
  };
  return { ball, show };
};
const MOONS = [
  {
    name: "Ganymede",
    R: 2.63,
    skin: 0x9d9183,
    layers: [
      [0, 0.28, 0xf2a33a, "Hot metal"],
      [0.28, 0.62, 0x8a6a4a, "Rock"],
      [0.62, 0.68, 0x1f6fd0, "Salty water"],
      [0.68, 1, 0xd7e6f2, "Ice"],
    ],
    says: "Wider than the planet Mercury, with its own magnetic field, so liquid metal must move deep inside. Layers are best guesses.",
  },
  {
    name: "Europa",
    R: 1.56,
    skin: 0xe8dccb,
    layers: [
      [0, 0.3, 0xf2a33a, "Hot metal"],
      [0.3, 0.88, 0x8a6a4a, "Rock"],
      [0.88, 0.96, 0x1f6fd0, "Salty ocean"],
      [0.96, 1, 0xf2f6fa, "Thin ice"],
    ],
    says: "A deep salty ocean hides under Europa's ice. Nobody saw it: salt water answers Jupiter's changing magnetism, and a spacecraft felt that.",
  },
  {
    name: "Titan",
    R: 2.58,
    skin: 0xa8895a,
    haze: 0xe0a040,
    layers: [
      [0, 0.55, 0x8a6a4a, "Rock core"],
      [0.55, 0.85, 0xbfd3e6, "Deep ice"],
      [0.85, 0.93, 0x1f6fd0, "Salty ocean"],
      [0.93, 1, 0xe3edf5, "Ice crust"],
    ],
    says: "Titan has thick hazy air, and rain, rivers and seas of methane, not water. A probe landed there in 2005. Layers are best guesses.",
  },
];
SIMS["three-moons"] = {
  title: "Three moons cut open",
  run(S) {
    const { T, scene } = S,
      cut = nx2Slice(S, 1),
      haze = new T.Mesh(
        new T.SphereGeometry(1.12, 32, 20),
        new T.MeshBasicMaterial({ color: 0xe0a040, transparent: true, opacity: 0.3, depthWrite: false }),
      ),
      ours = sp2Ball(T, 1.74, 0xcfcfd4),
      tags = MOONS[0].layers.map(() => life4Name(S, "", [0, 0, 0])),
      leads = MOONS[0].layers.map(
        () => new T.Mesh(new T.CylinderGeometry(1, 1, 1, 6), new T.MeshBasicMaterial({ color: 0xffffff })),
      ),
      from = new T.Vector3(),
      to = new T.Vector3(),
      title = life4Name(S, "", [0, 0, 0]);
    let pick = 0,
      open = 1;
    life4Name(S, "Our Moon", [-4.4, 2.1, 0]);
    simAt(ours, -4.4, 0, 0);
    scene.add(haze, ours, ...leads);
    const draw = () => {
      const m = MOONS[pick];
      cut.ball.scale.setScalar(m.R);
      cut.ball.position.set(1.4, 0, 0);
      cut.show(m.layers, open * (Math.PI / 2), m.skin);
      haze.visible = !!m.haze;
      haze.scale.setScalar(m.R);
      haze.position.set(1.4, 0, 0);
      tags.forEach((tag, i) => {
        const [lo, hi, , name] = m.layers[i],
          mid = ((lo + hi) / 2) * m.R,
          row = m.layers.length - 1 - i,
          x = 1.4 + m.R + 1.35;
        tag.visible = leads[i].visible = open > 0.1;
        tag.userData.set(name);
        tag.position.set(x, 1.3 - row * 0.8, 0.1);
        simLay(
          T,
          leads[i],
          from.set(1.4 + mid * Math.cos(0.4), mid * Math.sin(0.4), 0.06),
          to.set(x - 0.95, 1.3 - row * 0.8, 0.06),
        );
        leads[i].scale.x = leads[i].scale.z = 0.02;
      });
      title.userData.set(m.name);
      title.position.set(1.4, m.R + 0.9, 0);
      S.say(m.says);
    };
    S.slider("Cut open", [0, 100, 100, 1], "%", (v) => ((open = v / 100), draw()));
    S.buttons(MOONS.map((m, i) => [m.name, () => ((pick = i), draw())]));
    nx2View(S, [0.8, 0, 0], [4, 3, 14.5], 7, 22);
  },
};

// ---------- how empty the asteroid belt is (sky.moons-asteroids-comets) ----------
const BELT_IN = 5.3; // the belt's inner and outer edges, drawn from the Sun (the Earth's path is 2.4)
const BELT_OUT = 7.7;
const BELT_AT = [6.4, 0, 0]; // the place in the belt the child flies into
// put the view between a far place and a near one (k from 0 to 1), looking at a point that also moves; the picture is lifted
// so that the scene sits in its top two thirds
const nx2Fly = (S, far, near, k) => {
  const { camera, orbit, T } = S,
    from = new T.Vector3(...far[0]).lerp(new T.Vector3(...near[0]), k),
    at = new T.Vector3(...far[1]).lerp(new T.Vector3(...near[1]), k);
  camera.position.copy(from);
  camera.lookAt(at);
  const up = new T.Vector3(0, 1, 0).applyQuaternion(camera.quaternion).multiplyScalar(-0.145 * from.distanceTo(at));
  camera.position.add(up);
  orbit.target.copy(at).add(up);
};
SIMS["empty-belt"] = {
  title: "How empty is the asteroid belt?",
  run(S) {
    const { T, scene, orbit } = S,
      dice = simRandom(11),
      rock = (r, color) => new T.Mesh(new T.SphereGeometry(r, 7, 5), simMat(T, color, 1, { flatShading: true })),
      far = [
        [0, 24, 16],
        [0, 0, 0],
      ],
      near = [
        [BELT_AT[0] + 0.3, 2.2, 6.5],
        [BELT_AT[0], 0, 0],
      ],
      belt = new T.Points(
        new T.BufferGeometry(),
        new T.PointsMaterial({ color: 0xcfc3b0, size: 2.4, sizeAttenuation: false, transparent: true }),
      ),
      here = new T.Group(),
      film = new T.Group(),
      real = new T.Group(),
      ruler = simRod(T, [-1.75, -0.45, 0.2], [1.75, -0.45, 0.2], 0.02, new T.MeshBasicMaterial({ color: 0xffffff })),
      moonBar = simRod(T, [-0.67, -1, 0.2], [0.67, -1, 0.2], 0.03, new T.MeshBasicMaterial({ color: 0x5ec8ff })),
      probe = simShape(T, new T.ConeGeometry(0.07, 0.25, 8), 0xff9a2e, [0.1, 0.3, 0.4]),
      farTags = [
        life4Name(S, "Sun", [0, 0.6, -2], 1.8),
        life4Name(S, "Mars's path", [-3.8, 0, 2.4], 1.5),
        life4Name(S, "Rocks of the belt", [-7.8, 0, -5.4], 1.5),
        life4Name(S, "Jupiter's path", [8.9, 0, -8.9], 1.5),
      ],
      nearTags = [
        life4Name(S, "Rock", [BELT_AT[0] - 1.75, 0.5, 0.2], 0.42),
        life4Name(S, "Rock", [BELT_AT[0] + 1.75, 0.5, 0.2], 0.42),
        life4Name(S, "About 10 lakh km", [BELT_AT[0], -0.1, 0.2], 0.42),
        life4Name(S, "Earth to Moon", [BELT_AT[0], -1.4, 0.2], 0.42),
        life4Name(S, "Spacecraft", [BELT_AT[0] + 0.1, 0.85, 0.4], 0.42),
      ],
      filmTag = life4Name(S, "Film belt: not real", [BELT_AT[0], 1.7, 1], 0.42),
      pos = [];
    let zoom = 0,
      crowded = false;
    for (let i = 0; i < 2500; i++) {
      const r = Math.sqrt(BELT_IN ** 2 + dice() * (BELT_OUT ** 2 - BELT_IN ** 2)),
        a = dice() * 6.2832;
      pos.push(r * Math.cos(a), (dice() - 0.5) * 1.2, -r * Math.sin(a));
    }
    belt.geometry.setAttribute("position", new T.Float32BufferAttribute(pos, 3));
    sp2Sun(S, 0.5);
    scene.add(spaceStars(T, 80), spaceRing(T, 3.65, 0xd9694a, 0.6), spaceRing(T, 12.5, 0xe0b27a, 0.6), belt, here);
    here.position.set(...BELT_AT);
    here.add(real, film);
    real.add(
      simAt(rock(0.12, 0x9a8a7a), -1.75, 0, 0.2),
      simAt(rock(0.1, 0x8a7a6a), 1.75, 0.15, 0.2),
      simAt(rock(0.08, 0x8a7a6a), 0.4, 0.5, -3.6),
      ruler,
      moonBar,
      probe,
    );
    for (let i = 0; i < 40; i++)
      film.add(
        simAt(
          rock(0.25 + dice() * 0.45, i % 2 ? 0x8a7a6a : 0xa6968a),
          (dice() - 0.5) * 6.4,
          (dice() - 0.5) * 2.4,
          (dice() - 0.5) * 4,
        ),
      );
    const draw = () => {
      const k = simEase(zoom, 0, 1);
      nx2Fly(S, far, near, k);
      belt.material.opacity = 1 - simSpan(k, 0.55, 0.85);
      here.visible = k > 0.7;
      real.visible = !crowded;
      film.visible = crowded;
      farTags.forEach((t) => (t.visible = k < 0.5));
      nearTags.forEach((t) => (t.visible = k > 0.9 && !crowded));
      filmTag.visible = k > 0.9 && crowded;
      S.say(
        k < 0.5
          ? "Every dot is one rock of the belt, drawn far too big. Fly in to see how much space lies between them."
          : crowded
            ? "Films show a crowded belt. That is not true: real rocks are millions of km apart."
            : k > 0.9
              ? "Real rocks are about 10 lakh km apart, more than twice Earth to Moon, and far smaller than drawn. Spacecraft cross without dodging."
              : "Flying into the belt… the rocks are drawn far too big, and still hard to find.",
      );
    };
    S.slider("Fly in", [0, 100, 0, 1], "%", (v) => ((zoom = v / 100), draw()));
    S.toggle("Film belt", false, (on) => ((crowded = on), draw()));
    orbit.minDistance = 2;
    orbit.maxDistance = 45;
  },
};

// ---------- the day the asteroid came (sky.moons-asteroids-comets) ----------
const DAY_PLACES = [
  ["Mexico", 21, -90, 25],
  ["India", 21, 78, 20],
]; // the place, how far north, how far east (or west, below 0), and how near it must be to count as facing the asteroid
const DAY_EARTH = 2;
SIMS["asteroid-day"] = {
  title: "The day the asteroid came",
  run(S) {
    const { T, scene, camera } = S,
      earth = new T.Mesh(
        new T.SphereGeometry(DAY_EARTH, 48, 32),
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 }),
      ),
      dark = new T.Mesh(
        new T.SphereGeometry(1, 32, 20),
        new T.MeshBasicMaterial({ color: 0x1c1410, transparent: true, opacity: 0, depthWrite: false }),
      ),
      rock = simShape(T, new T.SphereGeometry(0.22, 12, 8), 0x7a6a5c, [0, 0, 0]),
      glow = spaceGlow(T, 0xffb060, 1.3),
      flash = spaceGlow(T, 0xffe9a0, 1),
      aim = onEarth(T, 21, -90, DAY_EARTH),
      start = new T.Vector3(6, 3.4, 3.4),
      pins = DAY_PLACES.map(([name, lat, lon]) => {
        const pin = simShape(T, new T.SphereGeometry(0.07, 10, 8), 0xffe34a, [0, 0, 0]);
        pin.position.copy(onEarth(T, lat, lon, DAY_EARTH + 0.03));
        earth.add(pin);
        return { pin, tag: life4Name(S, name, [0, 0, 0], 0.5) };
      }),
      lava = simAt(spaceGlow(T, 0xff5a1e, 0.9), 0, 0, 0),
      lavaTag = life4Name(S, "Deccan lava", [0, 0, 0], 0.5),
      hitTag = life4Name(S, "", [aim.x + 1.1, aim.y + 0.7, aim.z], 0.5),
      rockTag = life4Name(S, "Asteroid", [0, 0, 0], 0.5),
      spot = new T.Vector3(),
      view = new T.Vector3();
    let hour = 0,
      time = 0.2,
      deccan = false;
    lava.position.copy(onEarth(T, 19, 74, DAY_EARTH + 0.04));
    earth.add(lava);
    scene.add(earth, dark, rock, glow, flash, spaceStars(T, 60));
    // the tags of places that are on the side facing the child, and not those round the back
    const follow = () => {
      earth.updateMatrixWorld();
      const turned = (o, tag, show) => {
        o.getWorldPosition(spot);
        tag.visible = show && spot.normalize().dot(view.copy(camera.position).normalize()) > 0.3;
        tag.position.copy(o.getWorldPosition(spot)).multiplyScalar(1.12);
      };
      pins.forEach(({ pin, tag }) => turned(pin, tag, true));
      turned(lava, lavaTag, deccan);
    };
    const draw = () => {
      const fly = simEase(time, 0, 0.35),
        hit = time >= 0.35,
        night = simSpan(time, 0.45, 0.95),
        lon = ((((-90 - hour * 15 + 180) % 360) + 360) % 360) - 180,
        place = DAY_PLACES.find(([, , l, near]) => Math.abs(lon - l) < near);
      earth.rotation.y = (hour / 24) * 2 * Math.PI;
      earth.material.color.set(0xffffff).lerp(new T.Color(0x3a3a48), night);
      rock.visible = glow.visible = !hit;
      rock.position.copy(start).lerp(aim, fly);
      glow.position.copy(rock.position);
      rockTag.visible = !hit;
      rockTag.position.copy(rock.position).add(view.set(0.1, 0.7, 0));
      flash.visible = hit;
      flash.position.copy(aim);
      flash.scale.setScalar(0.8 + 3.2 * (1 - simSpan(time, 0.35, 0.5)));
      hitTag.visible = hit;
      hitTag.userData.set(place ? `Hit: ${place[0]}` : "Hit here");
      dark.scale.setScalar(DAY_EARTH * (1.03 + 0.2 * night));
      dark.material.opacity = 0.8 * night;
      lava.material.opacity = deccan ? 1 : 0;
      lava.visible = deccan;
      follow();
      S.say(
        !hit
          ? `An asteroid about 10 km wide heads for Earth, and ${place ? `${place[0]} faces it` : "no famous place faces it"} at this hour. Turn the hour to see more (not to scale).`
          : `Dust and soot dimmed the Sun for months. ${deccan ? "India's volcanoes erupted then too (turn the hour to see them); scientists argue how much they mattered." : "That long dark ended most dinosaurs."}`,
      );
    };
    S.slider("Hour it arrives", [0, 23, 0, 0.5], " h", (v) => ((hour = v), draw()));
    const clock = S.slider("Time", [0, 1, time, 0.01], "", (v) => ((time = v), draw()));
    S.toggle("Deccan lava", false, (on) => ((deccan = on), draw()));
    sp2Run(S, clock, () => time, 0.12, 1.02, false);
    S.frame(follow);
    nx2View(S, [0, 0.3, 0], [0.4, 2.2, 10.5], 6, 20);
  },
};

// ---------- tap it aside: a small early push (sky.moons-asteroids-comets) ----------
const TAP_EARTH = 1.1; // the Earth, drawn this wide
const TAP_FROM = -6.4; // where the asteroid starts, and the Earth sits at TAP_AT
const TAP_AT = 4.6;
// how far off its path (in Earth radii) a push of `push` mm/s turns an asteroid in `years`: a speed change grows into a distance
const tapMiss = (push, years) => (push * 1e-3 * years * 3.156e7) / 6.371e6;
SIMS["tap-aside"] = {
  title: "Tap it aside",
  run(S) {
    const { T, scene } = S,
      earth = new T.Mesh(
        new T.SphereGeometry(TAP_EARTH, 32, 20),
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 }),
      ),
      rock = simShape(T, new T.SphereGeometry(0.22, 12, 8), 0x8a7a6a, [0, 0, 0]),
      craft = simShape(T, new T.ConeGeometry(0.14, 0.4, 8), 0xff9a2e, [0, 0, 0]),
      oldPath = new T.Mesh(new T.CylinderGeometry(1, 1, 1, 8), new T.MeshBasicMaterial({ color: 0xff5a4a })),
      newPath = new T.Mesh(new T.CylinderGeometry(1, 1, 1, 8), new T.MeshBasicMaterial({ color: 0x5ad08a })),
      flash = spaceGlow(T, 0xffe9a0, 3),
      names = {
        earth: life4Name(S, "Earth", [TAP_AT, -1.9, 0]),
        old: life4Name(S, "Old path", [0, 0, 0]),
        fresh: life4Name(S, "New path", [0, 0, 0]),
        tap: life4Name(S, "Tap here", [0, 0, 0]),
        rock: life4Name(S, "Asteroid", [0, 0, 0]),
        off: life4Name(S, "", [TAP_AT, 2.1, 0]),
      },
      a = new T.Vector3(),
      b = new T.Vector3();
    let years = 10,
      push = 10,
      u = 1,
      wait = 0;
    simAt(earth, TAP_AT, 0, 0);
    scene.add(earth, rock, craft, oldPath, newPath, flash, spaceStars(T, 60));
    const way = () => {
      const miss = tapMiss(push, years),
        x0 = TAP_AT - ((TAP_AT - TAP_FROM - 0.8) * years) / 20,
        drawn = miss * TAP_EARTH,
        slope = drawn / (TAP_AT - x0);
      return { miss, x0, slope, hits: miss < 1.2 };
    };
    // where the asteroid is when it has gone this share of the way across the picture
    const spot = (w, k) => {
      const x = TAP_FROM + k * (TAP_AT + 2 - TAP_FROM),
        y = x > w.x0 ? (x - w.x0) * w.slope : 0;
      return w.hits && x > TAP_AT - TAP_EARTH - 0.25 ? [TAP_AT - TAP_EARTH - 0.25, y] : [x, y];
    };
    const draw = () => {
      const w = way(),
        [rx, ry] = spot(w, u),
        end = [TAP_AT + 2, (TAP_AT + 2 - w.x0) * w.slope];
      simLay(T, oldPath, a.set(TAP_FROM, 0, 0), b.set(TAP_AT - TAP_EARTH, 0, 0));
      simLay(T, newPath, a.set(w.x0, 0, 0), b.set(...end, 0));
      oldPath.scale.x = oldPath.scale.z = newPath.scale.x = newPath.scale.z = 0.035;
      rock.position.set(rx, ry, 0);
      craft.position.set(w.x0, 0.5, 0);
      craft.rotation.z = Math.PI;
      flash.visible = w.hits && u > 0.97;
      flash.position.set(TAP_AT - TAP_EARTH, 0, 0);
      names.rock.position.set(rx, ry + 0.75, 0);
      names.old.position.set((TAP_FROM + w.x0) / 2, -0.55, 0);
      names.fresh.position.set(
        (w.x0 + TAP_AT) / 2,
        (w.hits ? -0.55 : 0.9) + Math.max(0, w.slope * (TAP_AT - w.x0) * 0.5),
        0,
      );
      names.tap.position.set(w.x0, 1.2, 0);
      names.off.userData.set(`${+(w.miss / 2).toFixed(2)} Earths off`);
      S.say(
        w.hits
          ? `A tap of ${push} mm/s, ${years} years early, is not enough: it still hits. Push earlier or harder.`
          : `Missed! A tiny tap ${years} years early grows into a big miss. The bend is drawn far bigger than real.`,
      );
    };
    S.slider("Years early", [1, 20, years, 1], " yrs", (v) => ((years = v), (u = 0), draw()));
    S.slider("Push", [2, 30, push, 1], " mm/s", (v) => ((push = v), (u = 0), draw()));
    S.buttons([["Replay", () => ((u = 0), draw())]]);
    S.frame((dt) => {
      if (S.calm) return (u = 1), draw();
      if (u < 1) (u = Math.min(1, u + dt * 0.22)), draw();
      else if ((wait += dt) > 1.5) (wait = 0), (u = 0);
    });
    nx2View(S, [-0.2, 0.3, 0], [-0.2, 1.5, 14.5], 8, 22);
  },
};

// ---------- three moons that keep step (sky.moons-asteroids-comets) ----------
const KEEP_MOONS = [
  ["Io", 1.77, 2.6, 0xe8c34a],
  ["Europa", 3.55, 4.1, 0xe8dccb],
  ["Ganymede", 7.15, 6.6, 0xa89a8a],
]; // the moon, days for one lap round Jupiter, how far out it is drawn, its colour
SIMS["moons-keep-step"] = {
  title: "Three moons that keep step",
  run(S) {
    const { T, scene } = S,
      stripes = simSkin(T, 64, 64, (g) => {
        ["#c9a27a", "#e8d3b0", "#b9825a", "#ead9bd", "#c08a5e", "#e6cfa8", "#b9825a", "#d8bf9a"].forEach((c, i) => {
          g.fillStyle = c;
          g.fillRect(0, i * 8, 64, 8);
        });
      }),
      jupiter = new T.Mesh(new T.SphereGeometry(1.4, 32, 16), new T.MeshBasicMaterial({ map: stripes })),
      moons = KEEP_MOONS.map(([name, , r, color]) => {
        scene.add(spaceRing(T, r, color, 0.45));
        const ball = sp2Ball(T, 0.24, color, true);
        scene.add(ball);
        return { ball, tag: life4Name(S, name, [0, 0, 0]) };
      }),
      meet = simRod(T, [1.5, 0, 0], [7.4, 0, 0], 0.03, new T.MeshBasicMaterial({ color: 0xffffff }));
    let day = 3;
    life4Name(S, "Io meets Europa", [4.7, 0.2, -0.8], 0.55);
    life4Name(S, "Jupiter", [0, 0.5, 0.2]);
    scene.add(spaceStars(T, 60), jupiter, meet);
    const draw = () => {
      moons.forEach((m, i) => {
        const [, lap, r] = KEEP_MOONS[i],
          turn = (day / lap) * 2 * Math.PI + (i === 2 ? (3 * Math.PI) / 2 : 0),
          [x, , z] = sp2Round(r, turn);
        m.ball.position.set(x, 0, z);
        m.tag.position.set(x, 0.5, z + 0.6);
      });
      const laps = KEEP_MOONS.map(([, lap]) => Math.floor(day / lap));
      const said = `Day ${Math.floor(day)}: Io ${laps[0]} ${laps[0] === 1 ? "lap" : "laps"}, Europa ${laps[1]}, Ganymede ${laps[2]}: always 4 : 2 : 1. Their regular tugs squeeze the moons and warm them inside.`;
      S.say(said);
    };
    const days = S.slider("Day", [0, 30, day, 0.05], "", (v) => ((day = v), draw()));
    sp2Run(S, days, () => day, 1.5, 30, false);
    nx2View(S, [0, 0, 0], [0, 12, 8.5], 6, 22);
  },
};

// ---------- how often a rock of each size hits (sky.moons-asteroids-comets) ----------
const OFTEN_STEP = 0.3; // how high a power of ten of seconds is drawn
// how long one has to wait for a rock this wide (log10 of metres) to meet the Earth, as log10 of seconds. The points are
// rough: a sand grain (many a second, lakhs a night), 20 m (once in several decades), 1 km (several lakh years) and
// 10 km (about 10 crore years), joined by straight lines.
const OFTEN_PTS = [
  [-3, 0],
  [1.3, 9],
  [3, 13.2],
  [4, 15.5],
];
const oftenWait = (lg) => {
  const i = lg > OFTEN_PTS[2][0] ? 3 : lg > OFTEN_PTS[1][0] ? 2 : 1,
    [x0, y0] = OFTEN_PTS[i - 1],
    [x1, y1] = OFTEN_PTS[i];
  return y0 + ((lg - x0) / (x1 - x0)) * (y1 - y0);
};
// a length in metres in plain words
const oftenSize = (m) =>
  m < 0.01
    ? `${+(m * 1000).toPrecision(2)} mm`
    : m < 1
      ? `${+(m * 100).toPrecision(2)} cm`
      : m < 1000
        ? `${+m.toPrecision(2)} m`
        : `${+(m / 1000).toPrecision(2)} km`;
// a wait of 10^lg seconds in plain words
const oftenTime = (lg) => {
  const s = 10 ** lg;
  return s < 1.5
    ? "every second"
    : s < 3600
      ? `every ${Math.round(s)} seconds`
      : s < 86400 * 365
        ? `every ${Math.round(s / 86400)} days`
        : s < 86400 * 365 * 1e5
          ? `every ${Math.round(s / 3.156e7).toLocaleString("en-IN")} years`
          : s < 86400 * 365 * 1e7
            ? `every ${+(s / 3.156e12).toPrecision(2)} lakh years`
            : `every ${+(s / 3.156e14).toPrecision(2)} crore years`;
};
SIMS["rock-often"] = {
  title: "Small rocks often, big rocks rarely",
  run(S) {
    const { T, scene } = S,
      bar = simShape(T, new T.BoxGeometry(0.7, 1, 0.7), 0xff9a2e, [0, 0, 0]),
      rock = simShape(T, new T.SphereGeometry(1, 14, 10), 0x8a7a6a, [0, 0, 0]),
      here = life4Name(S, "", [0, 0, 0]),
      marks = [
        ["Sand grain", -3],
        ["20 m: Chelyabinsk", 1.3],
        ["1 km", 3],
        ["10 km: dinosaurs", 4],
      ];
    let lg = 0;
    scene.add(bar, rock, simShape(T, new T.BoxGeometry(7.5, 0.2, 2), 0x4a4f5c, [0, -0.1, 0]));
    for (const [name, at] of [
      ["1 second", 0],
      ["1 day", 4.94],
      ["1 year", 7.5],
      ["1 lakh years", 12.5],
      ["10 crore yrs", 15.5],
    ]) {
      scene.add(simShape(T, new T.BoxGeometry(1.6, 0.025, 0.1), 0x9aa7bd, [1.0, at * OFTEN_STEP, 0]));
      life4Name(S, name, [3.1, at * OFTEN_STEP + 0.15, 0], 0.5);
    }
    marks.forEach(([name, at], i) =>
      life4Name(S, name, [-3.4, oftenWait(at) * OFTEN_STEP + [0.1, 0.05, -0.2, 0.3][i], 0.2], 0.5),
    );
    const draw = () => {
      const wait = oftenWait(lg),
        size = 10 ** lg,
        r = 0.12 + ((lg + 3) / 7) * 0.8;
      bar.scale.y = Math.max(wait * OFTEN_STEP, 0.02);
      bar.position.y = bar.scale.y / 2;
      rock.scale.setScalar(r);
      rock.position.y = Math.max(wait * OFTEN_STEP, 0.02) + r;
      here.position.set(0, rock.position.y + r + 0.55, 0);
      here.userData.set(oftenSize(size));
      S.say(
        `A rock ${oftenSize(size)} wide meets the Earth about ${oftenTime(wait)} (rough). Small rocks are common; big ones, very rare.`,
      );
    };
    S.slider("Rock size", [-3, 4, lg, 0.05], "", (v) => ((lg = v), draw()));
    nx2View(S, [0, 3.4, 0], [0, 4, 15], 8, 24);
  },
};

// ---------- a comet's dirty snowball in the Sun (sky.moons-asteroids-comets) ----------
const SNOW_R = 2; // the nucleus, drawn this wide when fresh
const SNOW_JETS = [
  [-0.9, 0.35, 0.3],
  [-0.7, -0.5, 0.5],
  [-0.8, 0.1, -0.6],
]; // where gas jets leave the sunny side (the way each points)
const SNOW_PER = 36; // dots in a jet
const SNOW_TAIL = 140; // dots in the tail
// how busy the comet is after `t` per cent of the time in sunshine: jets start up, then choke as the dirt crust thickens
const snowBusy = (t) => simSpan(t, 0, 10) * (1 - 0.65 * (t / 100));
SIMS["dirty-snowball"] = {
  title: "A comet's dirty snowball",
  run(S) {
    const { T, scene } = S,
      dice = simRandom(23),
      cut = nx2Slice(S, 1),
      jets = spaceDots(T, new Array(SNOW_JETS.length * SNOW_PER * 3).fill(0), 0.3, 0xdff0ff),
      tail = spaceDots(T, new Array(SNOW_TAIL * 3).fill(0), 0.3, 0xcfd8ff),
      sun = spaceGlow(T, 0xffc83d, 3),
      beam = simArrow(S, 0xffd76a, 0.08),
      spread = Array.from({ length: SNOW_TAIL }, () => [dice() - 0.5, dice() - 0.5]),
      names = {
        ice: life4Name(S, "Ice inside", [0.9, -0.3, 0.1], 0.6),
        crust: life4Name(S, "Dirt crust", [3.1, 2.5, 0.1], 0.6),
        jet: life4Name(S, "Gas jet", [-3.3, 1.7, 0.4], 0.6),
        tail: life4Name(S, "Dust tail", [4.2, 1.0, 0], 0.6),
        sun: life4Name(S, "Sun", [-5.3, 1.1, 0], 0.6),
        beam: life4Name(S, "Sunlight", [-3.6, 0.6, 0], 0.6),
      },
      lead = new T.Mesh(new T.CylinderGeometry(1, 1, 1, 6), new T.MeshBasicMaterial({ color: 0xffffff })),
      from = new T.Vector3(),
      to = new T.Vector3();
    let sunshine = 35,
      busy = 0,
      now = 0,
      radius = SNOW_R;
    jets.frustumCulled = tail.frustumCulled = false;
    scene.add(spaceStars(T, 60), jets, tail, simAt(sun, -5.4, 0, 0), lead);
    beam.set(-4.6, 0, 0, 1.7, 0, 0);
    const move = (t) => {
      const jp = jets.geometry.attributes.position,
        tp = tail.geometry.attributes.position;
      SNOW_JETS.forEach((dir, j) => {
        const len = Math.hypot(...dir);
        for (let i = 0; i < SNOW_PER; i++) {
          const u = (t * 0.4 + i / SNOW_PER + j * 0.31) % 1,
            k = radius + u * 1.5 * busy;
          jp.setXYZ(j * SNOW_PER + i, (dir[0] / len) * k, (dir[1] / len) * k + u * u * 0.3, (dir[2] / len) * k);
        }
      });
      for (let i = 0; i < SNOW_TAIL; i++) {
        const u = (t * 0.25 + i / SNOW_TAIL) % 1;
        tp.setXYZ(i, radius * 0.7 + u * 5.2, spread[i][0] * u * 1.6, spread[i][1] * u * 1.6);
      }
      jp.needsUpdate = tp.needsUpdate = true;
      jets.material.opacity = tail.material.opacity = busy;
    };
    const draw = () => {
      const share = sunshine / 100,
        crust = 0.06 + 0.34 * share;
      busy = snowBusy(sunshine);
      radius = SNOW_R * (1 - 0.2 * share);
      cut.ball.scale.setScalar(radius);
      cut.show(
        [
          [0, 1 - crust, 0xdff0ff],
          [1 - crust, 1, 0x2b2420],
        ],
        Math.PI / 2,
        new T.Color(0x9a9a98).lerp(new T.Color(0x1d1a18), simSpan(share, 0, 0.5)),
      );
      simLay(
        T,
        lead,
        from.set(radius * (1 - crust / 2) * Math.cos(0.8), radius * (1 - crust / 2) * Math.sin(0.8), 0.06),
        to.set(2.7, 2.35, 0.06),
      );
      lead.scale.x = lead.scale.z = 0.02;
      names.jet.visible = names.tail.visible = busy > 0.15;
      move(now);
      S.say(
        `Sunlight turns the comet's ice into gas, which drags dust off in jets and a tail. ${
          sunshine < 30
            ? "The surface is still bright ice."
            : sunshine < 70
              ? "Dirt left behind builds a dark crust."
              : "The thick crust leaves less ice showing, so fewer jets."
        }`,
      );
    };
    S.frame((dt, t) => {
      if (S.calm) return;
      now = t;
      move(t);
    });
    S.slider("Time in the Sun", [0, 100, sunshine, 1], "", (v) => ((sunshine = v), draw()));
    nx2View(S, [0.3, 0, 0], [3, 2.6, 12], 6, 20);
  },
};
