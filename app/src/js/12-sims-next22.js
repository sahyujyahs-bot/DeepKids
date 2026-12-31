/* 3D scenes about pollination, how seeds travel and how they wake (lists: app/content/3d_sims/batch08.md). Engine and the
   way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, lifeMat and lifeMesh (12-sims-life.js),
   life4Name and life4Lift (12-sims-life4.js), earthSkin and onEarth (12-sims-seasons.js), elfChosen (12-sims-earthlife.js). */

// the camera for a scene: where it stands, what it looks at, and the lift that keeps the action in the top of the picture
const n22View = (S, pos, target, near = 5, far = 22) => {
  S.camera.position.set(...pos);
  S.orbit.target.set(...target);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
  life4Lift(S);
};
// a flower seen from above-ish: petals round a middle. n petals of the colour, r wide, the middle of its own colour
const n22Bloom = (T, { color, middle = 0xf2b705, r = 1, n = 5, tilt = 0.5, petalW = 0.5 }) => {
  const g = new T.Group(),
    petal = new T.SphereGeometry(1, 14, 10),
    mat = lifeMat(T, color, 1, { side: T.DoubleSide });
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2,
      p = lifeMesh(T, petal, mat, [Math.cos(a) * r * 0.5, 0, Math.sin(a) * r * 0.5], [r * 0.5, r * 0.08, r * petalW]);
    p.rotation.y = -a;
    p.rotation.z = tilt;
    p.position.y = r * 0.12;
    g.add(p);
  }
  g.add(
    lifeMesh(T, new T.SphereGeometry(1, 14, 10), lifeMat(T, middle), [0, r * 0.15, 0], [r * 0.2, r * 0.2, r * 0.2]),
  );
  return g;
};
// a stem from the ground to a flower head
const n22Stem = (T, x, z, top) => simRod(T, [x, 0, z], [x, top, z], 0.07, lifeMat(T, PLANT_GREEN));
// a bee: dark head and body with a yellow stripe, and two wings. size 1 is about a unit long
const n22Bee = (T, fuzz = 1) => {
  const g = new T.Group(),
    ball = new T.SphereGeometry(1, 16, 12),
    dark = lifeMat(T, 0x2b2118),
    gold = lifeMat(T, 0xf2b705),
    wing = lifeMat(T, 0xdff1ff, 0.55, { side: T.DoubleSide });
  g.add(
    lifeMesh(T, ball, dark, [0.45, 0, 0], [0.32, 0.3, 0.3]),
    lifeMesh(T, ball, gold, [0, 0, 0], [0.42 * fuzz, 0.36 * fuzz, 0.36 * fuzz]),
    lifeMesh(T, ball, dark, [-0.5, 0, 0], [0.45, 0.32, 0.32]),
    lifeMesh(T, ball, gold, [-0.35, 0, 0], [0.12, 0.34, 0.34]),
  );
  for (const s of [-1, 1]) {
    const w = lifeMesh(T, ball, wing, [-0.05, 0.3, s * 0.35], [0.45, 0.03, 0.2]);
    w.rotation.x = s * 0.5;
    g.add(w);
  }
  return g;
};
// a butterfly, a bat or a bird of the plain kind, as one flat shape with two wings
const n22Wings = (T, color, w, h) => {
  const g = new T.Group(),
    mat = lifeMat(T, color, 1, { side: T.DoubleSide });
  for (const s of [-1, 1]) {
    const wing = lifeMesh(T, new T.SphereGeometry(1, 14, 8), mat, [0, 0, s * w * 0.5], [h, 0.04, w * 0.5]);
    wing.rotation.x = s * 0.35;
    g.add(wing);
  }
  g.add(lifeMesh(T, new T.SphereGeometry(1, 12, 8), lifeMat(T, 0x2b2118), [0, 0, 0], [h * 0.45, 0.1, 0.1]));
  return g;
};
// a hornbill seen from the side, flying to the right: dark body, white tail, a big yellow beak and two wings that flap
const n22Bird = (T) => {
  const g = new T.Group(),
    ball = new T.SphereGeometry(1, 14, 10),
    dark = lifeMat(T, 0x2b2118);
  g.add(
    lifeMesh(T, ball, dark, [0, 0, 0], [0.7, 0.28, 0.28]),
    lifeMesh(T, ball, dark, [0.75, 0.12, 0], [0.22, 0.2, 0.2]),
    lifeMesh(T, ball, lifeMat(T, 0xf2b705), [1.15, 0.1, 0], [0.38, 0.1, 0.1]),
    lifeMesh(T, ball, lifeMat(T, 0xf4f0e0), [-0.85, 0, 0], [0.4, 0.07, 0.2]),
  );
  for (const s of [-1, 1]) {
    const wing = new T.Group();
    wing.add(lifeMesh(T, ball, dark, [-0.1, 0.5, 0], [0.5, 0.5, 0.05]));
    wing.position.set(0, 0.1, s * 0.1);
    g.add(wing);
  }
  return g;
};
// a long flat ground to stand things on
const n22Ground = (T, w, d, color = 0x3d2a1a) => simShape(T, new T.BoxGeometry(w, 0.2, d), color, [0, -0.1, 0]);

// ---------- pollination: a flower and the one who visits it ----------
const N22_FLOWERS = [
  { name: "Hibiscus", by: ["Bee", "Butterfly"], open: [6, 18] },
  { name: "Brinjal", by: ["Bee"], open: [6, 18] },
  { name: "Mahua", by: ["Bat"], open: [18, 30] },
  { name: "Maize", by: ["Wind"], open: [0, 24] },
];
const n22IsOpen = (f, h) => (h >= f.open[0] && h < f.open[1]) || h + 24 < f.open[1];
SIMS["read-the-flower"] = {
  title: "Read the flower",
  run(S) {
    const { T, scene } = S,
      X = [-4.8, -1.6, 1.6, 4.8],
      kinds = ["Bee", "Butterfly", "Bat", "Wind"],
      who = [n22Bee(T), n22Wings(T, 0xf28a30, 1.1, 0.45), n22Wings(T, 0x4a3f3a, 1.9, 0.5), new T.Group()],
      rings = X.map(() => simShape(T, new T.TorusGeometry(1.15, 0.05, 8, 32), 0xffffff, [0, 0, 0])),
      state = X.map((x) => life4Name(S, "", [x, 4.3, 0], 0.55)),
      mahua = new T.Group(),
      tassel = new T.Group(),
      wind = simArrow(S, 0x9ad8ff, 0.08);
    let visitor = 0,
      hour = 12;
    scene.add(n22Ground(T, 13, 3.4), ...rings, ...who);
    // hibiscus: one wide red flower; brinjal: a purple flower with a yellow cone
    const hib = n22Bloom(T, { color: 0xd8274b, r: 1.1, tilt: 0.6, petalW: 0.6, middle: 0xf2b705 }),
      brin = n22Bloom(T, { color: 0x8a5cc2, r: 0.85, tilt: 0.35, petalW: 0.55, middle: 0xf2b705 });
    simAt(hib, X[0], 2.1, 0).rotation.x = -0.5;
    simAt(brin, X[1], 2.0, 0);
    scene.add(hib, brin, n22Stem(T, X[0], 0, 1.9), n22Stem(T, X[1], 0, 1.8));
    brin.add(simShape(T, new T.ConeGeometry(0.2, 0.55, 12), 0xf2b705, [0, 0.35, 0]));
    // mahua: a hanging cluster of small cream bells; maize: a green stalk with a tassel on top
    for (let i = 0; i < 6; i++)
      mahua.add(
        simShape(T, new T.SphereGeometry(0.2, 12, 10), 0xf4ecd0, [Math.cos(i) * 0.5, -i * 0.12, Math.sin(i) * 0.5]),
      );
    simAt(mahua, X[2], 2.5, 0);
    scene.add(mahua, simRod(T, [X[2], 0, 0], [X[2], 2.9, 0], 0.08, lifeMat(T, 0x7a5a3c)));
    for (let i = 0; i < 7; i++) {
      const a = (i / 7) * 6.28;
      tassel.add(simRod(T, [0, 0, 0], [Math.cos(a) * 0.5, 0.5, Math.sin(a) * 0.5], 0.03, lifeMat(T, 0xd7d37a)));
    }
    simAt(tassel, X[3], 3.0, 0);
    scene.add(tassel, n22Stem(T, X[3], 0, 3.0), wind.g);
    X.forEach((x, i) => life4Name(S, N22_FLOWERS[i].name, [x, -0.65, 1.2], 0.55));
    n22View(S, [0, 5.4, 16.4], [0, 1.6, 0], 8, 24);
    const draw = () => {
      const night = hour < 6 || hour >= 18;
      S.ambient.intensity = night ? 0.45 : 1.1;
      S.sun.intensity = night ? 0.4 : 2;
      N22_FLOWERS.forEach((f, i) => {
        const open = n22IsOpen(f, hour),
          fits = open && f.by.includes(kinds[visitor]);
        rings[i].visible = fits;
        rings[i].position.set(X[i], i === 3 ? 3.0 : i === 2 ? 2.4 : 2.1, 0);
        rings[i].rotation.x = Math.PI / 2;
        state[i].userData.set(open ? (fits ? "Fits" : "Open") : "Shut");
      });
      const at = N22_FLOWERS.findIndex((f, i) => rings[i].visible);
      who.forEach((w, i) => (w.visible = i === visitor && at >= 0));
      wind.set(X[3] - 3.6, 3.0, 0, visitor === 3 ? 2.4 : 0, 0, 0);
      S.say(
        at < 0
          ? `No open flower suits the ${kinds[visitor].toLowerCase()} at ${hour} o'clock. Slide the time.`
          : `The ${kinds[visitor].toLowerCase()} suits ${N22_FLOWERS.filter((g, i) => rings[i].visible)
              .map((g) => g.name)
              .join(" and ")}: look at the ring. Not a strict rule; many flowers have more than one visitor.`,
      );
    };
    S.slider("Time of day", [0, 23, 12, 1], " o'clock", (v) => ((hour = v), draw()));
    const btn = S.buttons(kinds.map((k, i) => [k, () => (elfChosen(btn, (visitor = i)), draw())]));
    elfChosen(btn, 0);
    S.frame((dt, t) => {
      const at = N22_FLOWERS.findIndex((f, i) => rings[i].visible);
      if (at < 0) return;
      const y = at === 3 ? 3.7 : at === 2 ? 1.6 : 3.2,
        bob = S.calm ? 0 : Math.sin(t * 3) * 0.12;
      if (visitor < 3) who[visitor].position.set(X[at] + 0.2, y + bob, 0.9);
      if (visitor < 3) who[visitor].scale.setScalar(visitor === 2 ? 1.1 : 0.9);
      if (!S.calm) who[visitor].rotation.z = Math.sin(t * 9) * 0.05;
    });
  },
};

// ---------- buzz pollination: a brinjal flower and a bee who shakes it ----------
const N22_PUFFS = 90;
SIMS["buzz-flower"] = {
  title: "The salt-shaker flower",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(31),
      dirs = Array.from({ length: N22_PUFFS }, () => {
        const a = rnd() * 6.28,
          up = 0.4 + rnd() * 0.6;
        return [Math.cos(a) * (1 - up) * 1.6, up, Math.sin(a) * (1 - up) * 1.6, 0.5 + rnd() * 0.5];
      }),
      puffs = new T.InstancedMesh(new T.SphereGeometry(0.05, 8, 6), lifeMat(T, 0xffe45c), N22_PUFFS),
      m = new T.Matrix4(),
      bee = n22Bee(T),
      bloom = n22Bloom(T, { color: 0x8a5cc2, r: 1.9, tilt: 0.3, petalW: 0.5, middle: 0x8a5cc2 }),
      TIP = new T.Vector3(0, 2.15, 0);
    let buzz = 60,
      kind = 0;
    puffs.frustumCulled = false;
    scene.add(puffs, bee, bloom, n22Ground(T, 9, 5), n22Stem(T, 0, 0, 0.4));
    bloom.position.y = 0.6;
    // five yellow anthers make a cone; each has a small hole (a pore) at its tip
    for (let i = 0; i < 5; i++) {
      const a = (i / 5) * 6.28,
        x = Math.cos(a) * 0.22,
        z = Math.sin(a) * 0.22;
      scene.add(simRod(T, [x, 0.8, z], [x * 0.5, 2.1, z * 0.5], 0.13, lifeMat(T, 0xf2b705)));
    }
    life4Name(S, "Pore", [-1.5, 2.6, 0.6]);
    life4Name(S, "Anthers", [2.2, 1.7, 1.2]);
    life4Name(S, "Petals", [-2.8, 0.6, 1.4]);
    life4Name(S, "Pollen puffs", [2.4, 3.3, 0.6]);
    const who = life4Name(S, "Carpenter bee", [0, 4.3, 0]);
    n22View(S, [0, 4.2, 10], [0, 2.1, 0], 5, 16);
    const draw = (t) => {
      const amount = simClamp((buzz - 15) / 60) * (kind ? 0.12 : 1),
        n = Math.round(N22_PUFFS * amount);
      for (let i = 0; i < N22_PUFFS; i++) {
        const [dx, dy, dz, sp] = dirs[i],
          k = S.calm ? 0.25 + sp * 0.5 : (t * 0.7 * sp + i / N22_PUFFS) % 1;
        m.makeTranslation(TIP.x + dx * k * 3, TIP.y + dy * k * 3 - 2.4 * k * k, TIP.z + dz * k * 3);
        if (i >= n) m.makeScale(0.001, 0.001, 0.001);
        puffs.setMatrixAt(i, m);
      }
      puffs.instanceMatrix.needsUpdate = true;
      const shake = S.calm ? 0 : (kind ? 0.2 : 1) * (buzz / 100) * 0.05 * Math.sin(t * 120);
      bee.position.set(shake, 2.5 + shake, 0);
      bee.scale.setScalar(kind ? 0.7 : 1);
      who.userData.set(kind ? "Honeybee" : "Carpenter bee");
      S.say(
        kind
          ? "A honeybee grips and does not shake the flower, so only a little pollen falls. Slide the buzz; it barely helps."
          : amount < 0.05
            ? "She is sitting still: nothing falls out. Slide the buzz up."
            : "She shakes the flower with her flight muscles, and pollen puffs out of the pores, like salt from a shaker.",
      );
    };
    let clock = 0;
    S.slider("Buzz", [0, 100, 60, 5], "%", (v) => ((buzz = v), draw(clock)));
    const bt = S.buttons([
      ["Carpenter bee", () => (elfChosen(bt, (kind = 0)), draw(clock))],
      ["Honeybee", () => (elfChosen(bt, (kind = 1)), draw(clock))],
    ]);
    elfChosen(bt, 0);
    S.frame((dt, t) => {
      clock = t;
      if (!S.calm) draw(t);
    });
  },
};

// ---------- be the bee: how much pollen goes from flower to flower ----------
const N22_LOAD = 70;
// what a bee carries after each flower, and what each stigma got: she leaves some on each flower and picks up new
const n22Trip = (flowers, hairy, groom) => {
  const cap = hairy ? 60 : 14,
    pick = hairy ? 34 : 8,
    got = [];
  let load = 0;
  for (let i = 0; i < flowers; i++) {
    const give = Math.round(load * 0.3);
    got.push(give);
    load = Math.min(cap, load - give + pick);
    if (groom) load = Math.round(load * 0.35);
  }
  return { got, load };
};
SIMS["be-the-bee"] = {
  title: "Be the bee",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(77),
      X = [-6.4, -3.8, -1.3, 1.3, 3.8, 6.4],
      spots = Array.from({ length: N22_LOAD }, () => {
        const a = rnd() * 6.28,
          b = (rnd() - 0.5) * 3;
        return [Math.cos(b) * 0.5 * Math.cos(a), Math.sin(b) * 0.46, Math.cos(b) * 0.4 * Math.sin(a)];
      }),
      grains = new T.InstancedMesh(new T.SphereGeometry(0.05, 8, 6), lifeMat(T, 0xffe45c), N22_LOAD),
      m = new T.Matrix4(),
      bee = n22Bee(T),
      counts = X.map((x) => life4Name(S, "", [x, 4.0, 0], 0.55)),
      who = life4Name(S, "Bee", [0, 0, 0], 0.55),
      grainTag = life4Name(S, "Pollen grains", [0, 0, 0], 0.55);
    let flowers = 4,
      hairy = true,
      groom = false;
    scene.add(n22Ground(T, 16, 3.4), bee);
    bee.add(grains);
    X.forEach((x, i) => {
      const f = n22Bloom(T, { color: [0xd8274b, 0xf28a30, 0xf06292, 0xffd23f, 0xd8274b, 0xf28a30][i], r: 0.8 });
      scene.add(simAt(f, x, 1.9, 0), n22Stem(T, x, 0, 1.8));
      scene.add(simShape(T, new T.SphereGeometry(0.09, 8, 6), 0xe0589a, [x, 2.1, 0]));
    });
    life4Name(S, "Grains that landed", [0, 4.9, 0], 0.55);
    n22View(S, [0, 4.6, 12.4], [0, 2.2, 0], 6, 20);
    const draw = () => {
      const trip = n22Trip(flowers, hairy, groom);
      grains.count = trip.load;
      for (let i = 0; i < trip.load; i++) grains.setMatrixAt(i, m.makeTranslation(...spots[i]));
      grains.instanceMatrix.needsUpdate = true;
      bee.position.set(X[flowers - 1] - 0.1, 2.8, 0.5);
      bee.scale.setScalar(1.3);
      who.position.set(bee.position.x - 1.5, 2.6, 0.5);
      grainTag.position.set(bee.position.x + 2.1, 3.0, 0.5);
      grainTag.visible = trip.load > 0;
      counts.forEach((c, i) => c.userData.set(i < flowers ? `${trip.got[i]}` : ""));
      S.say(
        `${hairy ? "Her hairy body holds lots of pollen" : "A smooth body holds little"}${groom ? "; grooming brushes it into her leg baskets, so less lands" : ""}. Numbers: grains landed on each flower.`,
      );
    };
    S.slider("Flowers visited", [1, 6, 4, 1], "", (v) => ((flowers = v), draw()));
    S.toggle("Smooth body", false, (on) => ((hairy = !on), draw()));
    S.toggle("Groom", false, (on) => ((groom = on), draw()));
    S.frame((dt, t) => {
      if (!S.calm) bee.position.y = 2.8 + Math.sin(t * 3) * 0.1;
    });
  },
};

// ---------- the fig and her wasp ----------
const N22_FIG_R = 2.1;
SIMS["fig-and-wasp"] = {
  title: "The fig and her wasp",
  run(S) {
    const { T, scene } = S,
      Y0 = 2.8,
      // tiny flowers on the inside wall of the fig, spread round the back: twelve long ones (green) that will make seeds,
      // twelve short ones (orange) that will hold wasp eggs
      inside = Array.from({ length: 24 }, (_, i) => {
        const a = i * 2.4,
          r = Math.sqrt((i + 0.5) / 24) * N22_FIG_R * 0.78,
          x = Math.cos(a) * r,
          y = Math.sin(a) * r;
        return new T.Vector3(x, Y0 + y * 1.1, -Math.sqrt(N22_FIG_R * N22_FIG_R - x * x - y * y) + 0.12);
      }),
      order = [...inside.keys()].sort((p, q) => ((p * 7) % 24) - ((q * 7) % 24)),
      green = order.slice(0, 12).map((i) => inside[i]),
      orange = order.slice(12).map((i) => inside[i]),
      flowerDots = [...green.map((p) => [p, 0x7cc24a]), ...orange.map((p) => [p, 0xf28a30])].map(([p, c]) =>
        simShape(T, new T.SphereGeometry(0.15, 10, 8), c, [p.x, p.y, p.z]),
      ),
      wasp = () => {
        const g = new T.Group();
        g.add(
          lifeMesh(T, new T.SphereGeometry(1, 10, 8), lifeMat(T, 0x1c140e), [0, 0, 0], [0.42, 0.17, 0.17]),
          lifeMesh(T, new T.SphereGeometry(1, 8, 6), lifeMat(T, 0xe9f4ff, 0.7), [0, 0.15, 0.1], [0.28, 0.03, 0.14]),
        );
        return g;
      },
      mother = wasp(),
      young = Array.from({ length: 5 }, wasp),
      grain = new T.Mesh(new T.SphereGeometry(0.1, 8, 6), lifeMat(T, 0xffe45c)),
      pollen = green
        .slice(0, 6)
        .map((p) => simShape(T, new T.SphereGeometry(0.07, 8, 6), 0xffe45c, [p.x, p.y + 0.18, p.z + 0.05])),
      tags = ["Doorway", "Mother wasp", "Green = seeds", "Orange = eggs", "Young wasps"].map((n) =>
        life4Name(S, n, [0, 0, 0], 0.5),
      ),
      door = new T.Vector3(0, Y0 + N22_FIG_R * 1.1 + 0.05, 0.1),
      shell = new T.Mesh(
        new T.SphereGeometry(N22_FIG_R, 32, 20, Math.PI, Math.PI),
        lifeMat(T, 0x8a3a5a, 1, { side: T.DoubleSide }),
      );
    shell.position.y = Y0;
    shell.scale.y = 1.1;
    mother.scale.setScalar(1.3);
    mother.add(grain);
    grain.position.set(-0.1, -0.2, 0);
    scene.add(shell, mother, ...young, ...pollen, ...flowerDots, n22Ground(T, 10, 4));
    scene.add(
      simShape(T, new T.CylinderGeometry(0.1, 0.14, 0.5, 8), 0x7a5a3c, [0, Y0 + N22_FIG_R * 1.1 + 0.2, 0]),
      simShape(T, new T.SphereGeometry(0.14, 10, 8), 0x1c140e, [door.x, door.y - 0.1, 0.05]),
    );
    n22View(S, [0, 3.8, 12.5], [0, 3.0, 0], 6, 18);
    const lerp = (a, b, k) => a.clone().lerp(b, k);
    const draw = (v) => {
      const enter = simEase(v, 0, 0.2),
        lay = simEase(v, 0.2, 0.45),
        grow = simSpan(v, 0.45, 0.7),
        leave = simEase(v, 0.72, 1),
        out = door.clone().add(new T.Vector3(2.4, -0.2, 0.4));
      mother.visible = v < 0.5;
      mother.position.copy(lay > 0 ? lerp(door, green[3], lay) : lerp(out, door, enter));
      grain.visible = v < 0.2;
      pollen.forEach((p, i) => (p.visible = lay > 0.15 && i < Math.round(lay * 6)));
      young.forEach((w, i) => {
        const home = orange[i].clone().add(new T.Vector3(0, 0.2, 0.1));
        w.visible = grow > 0.05;
        w.scale.setScalar(grow > 0.05 ? 1.1 : 0);
        w.position.copy(
          i >= 2 && leave > 0
            ? lerp(home, door.clone().add(new T.Vector3(1.2 + i * 1.1, 1.8 - i * 0.2, 0.4)), leave)
            : home,
        );
      });
      tags[0].position.set(door.x, door.y + 0.9, 0.2);
      tags[1].position.set(mother.position.x + 1.4, mother.position.y + 0.55, 0.5);
      tags[2].position.set(-2.7, Y0 + 1.3, 0.5);
      tags[3].position.set(2.7, Y0 - 1.5, 0.5);
      tags[4].position.set(young[0].position.x - 1.5, young[0].position.y + 0.55, 0.5);
      const show = [v < 0.3 || v > 0.7, v < 0.45, true, v > 0.3, grow > 0.1 && v < 0.75];
      tags.forEach((t, i) => (t.visible = show[i]));
      S.say(
        v < 0.2
          ? "A mother wasp, so small, squeezes into the fig through a tiny doorway. She carries pollen from another fig."
          : v < 0.45
            ? "Inside, she spreads pollen on the green flowers and lays her eggs in the orange ones."
            : v < 0.72
              ? "The eggs grow in the orange flowers while the green flowers make seeds. The young wasps mate inside."
              : "The young females leave with pollen, to find another fig. Fig and wasp need each other: two beings, or one team?",
      );
    };
    S.slider("Weeks pass", [0, 1, 0.1, 0.01], "", draw);
  },
};

// ---------- pollen on the wind ----------
const N22_GRAINS = 220;
SIMS["wind-pollen"] = {
  title: "Catching pollen from the wind",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(5),
      X0 = -5,
      TOP = 4.4,
      CATCH_Y = 1.5,
      STIGMA = [0.6, 2.6, 4.6],
      grains = Array.from({ length: N22_GRAINS }, () => ({
        v: 0.5 + rnd() * 0.9,
        z: (rnd() - 0.5) * 1.1,
        ph: rnd(),
        s: rnd(),
      })),
      dots = new T.InstancedMesh(new T.SphereGeometry(0.06, 8, 6), lifeMat(T, 0xffe45c), N22_GRAINS),
      m = new T.Matrix4(),
      knobs = STIGMA.map((x) => simShape(T, new T.SphereGeometry(0.4, 14, 10), 0xe0589a, [x, CATCH_Y, 0])),
      hair = STIGMA.map((x) => {
        const g = new T.Group();
        for (let i = 0; i < 10; i++) {
          const a = (i / 10) * 6.28;
          g.add(simRod(T, [0, 0, 0], [Math.cos(a) * 0.5, 0.25, Math.sin(a) * 0.5], 0.02, lifeMat(T, 0xe0589a)));
        }
        return simAt(g, x, CATCH_Y, 0);
      }),
      counts = STIGMA.map((x) => life4Name(S, "", [x, 2.6, 0], 0.55)),
      wind = simArrow(S, 0x9ad8ff, 0.09),
      tassel = new T.Group();
    let breeze = 2,
      size = 1.2,
      feathery = false,
      hitOf = [],
      caught = [];
    dots.frustumCulled = false;
    scene.add(dots, ...knobs, ...hair, wind.g, tassel, n22Ground(T, 16, 3.6));
    STIGMA.forEach((x) => scene.add(n22Stem(T, x, 0, CATCH_Y)));
    for (let i = 0; i < 8; i++) {
      const a = (i / 8) * 6.28;
      tassel.add(simRod(T, [0, 0, 0], [Math.cos(a) * 0.6, 0.4, Math.sin(a) * 0.6], 0.04, lifeMat(T, 0xd7d37a)));
    }
    simAt(tassel, X0, TOP, 0);
    scene.add(n22Stem(T, X0, 0, TOP));
    life4Name(S, "Pollen dust", [X0 + 0.6, TOP + 1.0, 0], 0.55);
    life4Name(S, "Grains caught", [2.6, 3.7, 0], 0.55);
    life4Name(S, "Wind", [X0 + 3.4, 6.5, 0], 0.55);
    n22View(S, [0, 4.6, 14.5], [-0.2, 2.4, 0], 8, 22);
    // where each grain is when it has fallen part of the way: it drifts sideways at the speed of the wind
    const spot = (g, p) => [X0 + breeze * g.v * 3.4 * p, TOP - (TOP - 0.05) * p, g.z];
    const work = () => {
      const r = 0.3 * size * (feathery ? 1.7 : 1),
        pc = (TOP - CATCH_Y) / (TOP - 0.05);
      caught = STIGMA.map(() => 0);
      hitOf = grains.map((g) => {
        const [x, , z] = spot(g, pc),
          hit = STIGMA.findIndex((sx) => Math.hypot(x - sx, z) < r + 0.25);
        if (hit >= 0) caught[hit]++;
        return hit;
      });
      knobs.forEach((k, i) => ((k.visible = !feathery), k.scale.setScalar(size)));
      hair.forEach((h) => ((h.visible = feathery), h.scale.setScalar(size)));
      counts.forEach((c, i) => c.userData.set(`${caught[i]}`));
      wind.set(X0 + 0.3, 6.5, 0, breeze * 1.0, 0, 0);
      S.say(
        breeze < 0.3
          ? "No wind: the dust falls straight down and no stigma catches any."
          : `A stigma ${feathery ? "with feathery hairs" : "that is bigger"} catches more. The wind decides where the dust goes: ${caught.reduce((a, b) => a + b, 0)} of ${N22_GRAINS} grains were caught.`,
      );
    };
    const draw = (t) => {
      let n = 0,
        k = 0;
      grains.forEach((g, i) => {
        const hit = hitOf[i];
        if (hit < 0) {
          const p = S.calm ? g.ph : (t * 0.22 * g.v + g.ph) % 1;
          dots.setMatrixAt(n++, m.makeTranslation(...spot(g, p)));
        } else {
          const a = i * 2.4;
          dots.setMatrixAt(
            n++,
            m.makeTranslation(
              STIGMA[hit] + Math.cos(a) * 0.35 * size,
              CATCH_Y + 0.2 + (k++ % 5) * 0.03,
              Math.sin(a) * 0.35 * size,
            ),
          );
        }
      });
      dots.count = n;
      dots.instanceMatrix.needsUpdate = true;
    };
    S.slider("Wind", [0, 3, 2, 0.1], "", (v) => ((breeze = v), work(), draw(0)));
    S.slider("Stigma size", [0.5, 2, 1.2, 0.1], "", (v) => ((size = v), work(), draw(0)));
    S.toggle("Feathery", false, (on) => ((feathery = on), work(), draw(0)));
    S.frame((dt, t) => !S.calm && draw(t));
  },
};

// ---------- coconuts on the sea ----------
const N22_NUTS = 10;
SIMS["coconut-sea"] = {
  title: "A coconut crosses the sea",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(21),
      nuts = Array.from({ length: N22_NUTS }, (_, i) => ({
        arrive: 22 + rnd() * 30, // days to reach the island
        sink: 3 + rnd() * 6, // days before a cracked one fills with salt water and sinks
        row: (i - 4.5) * 0.55,
        miss: i % 5 === 4, // swept past the island
      })),
      balls = nuts.map(() => simShape(T, new T.SphereGeometry(0.28, 12, 10), 0x6b4423, [0, 0, 0])),
      sprouts = nuts.map(() => simShape(T, new T.ConeGeometry(0.06, 0.35, 8), 0x6fbf3a, [0, 0, 0])),
      arrow = simArrow(S, 0xffffff, 0.07),
      one = life4Name(S, "Coconut", [0, 0, 0], 0.55);
    let days = 40,
      cracked = false;
    scene.add(
      simShape(T, new T.BoxGeometry(11, 0.2, 6.2), 0x2e86e8, [0, -0.15, 0], { transparent: true, opacity: 0.6 }),
      simShape(T, new T.BoxGeometry(2.0, 0.3, 6.2), 0xe6cf93, [-5.0, 0, 0]),
      simShape(T, new T.CylinderGeometry(1.5, 1.7, 0.3, 24), 0xe6cf93, [4.7, 0, 0]),
      simShape(T, new T.CylinderGeometry(0.9, 1.1, 0.35, 24), 0x4c9a3a, [4.7, 0.1, 0]),
      ...balls,
      ...sprouts,
    );
    arrow.set(-1.2, 0.15, -2.85, 4.4, 0, 0);
    life4Name(S, "Home beach", [-3.9, 0.7, 3.3], 0.55);
    life4Name(S, "New island", [3.9, 0.9, 2.5], 0.55);
    life4Name(S, "Sea current", [-3.0, 0.7, -2.85], 0.55);
    n22View(S, [0, 12.5, 12], [0, 0, 0], 8, 22);
    const draw = (t) => {
      nuts.forEach((n, i) => {
        const sunkAt = cracked ? n.sink : Infinity,
          d = Math.min(days, sunkAt),
          go = simSpan(d, 0, n.arrive),
          bob = S.calm ? 0 : Math.sin(t * 2 + i) * 0.04,
          sunk = days >= sunkAt,
          landed = !n.miss && !sunk && days >= n.arrive,
          x = -4.2 + (n.miss ? 9.6 : 8.4) * (n.miss ? go * 0.9 : go),
          z = n.row * (n.miss ? 1 : 1 - 0.55 * go) + (n.miss ? go * 0.5 * Math.sign(n.row) : 0);
        balls[i].position.set(x, sunk ? -0.55 : 0.05 + bob, z);
        balls[i].material.color.set(sunk ? 0x3a2a1a : 0x6b4423);
        sprouts[i].visible = landed && days > n.arrive + 14;
        sprouts[i].position.set(x, 0.4, z);
      });
      const n0 = nuts[2],
        sunk0 = cracked && days >= n0.sink;
      one.position.set(balls[2].position.x, 0.9, balls[2].position.z);
      one.userData.set(sunk0 ? "Sunk" : days >= n0.arrive ? "Landed" : "Coconut");
      const sunkN = cracked ? nuts.filter((n) => days >= n.sink).length : 0,
        landN = nuts.filter((n) => !n.miss && days >= n.arrive && !(cracked && days >= n.sink)).length;
      S.say(
        cracked
          ? `A cracked shell fills with salt water and sinks: ${sunkN} of 10 are on the sea floor. Slide the days.`
          : landN
            ? `The sealed husk floats for months. ${landN} of 10 washed up on the island, and some are sprouting. People also carried coconuts in boats.`
            : "A whole coconut floats on its husk and drifts with the current for weeks. Slide the days.",
      );
    };
    let clock = 0;
    S.slider("Days afloat", [0, 100, 40, 1], " days", (v) => ((days = v), draw(clock)));
    S.toggle("Cracked shell", false, (on) => ((cracked = on), draw(clock)));
    S.frame((dt, t) => ((clock = t), !S.calm && draw(t)));
  },
};

// ---------- animals that carry seeds ----------
// three small stories, each a list of what moves as the slider goes from 0 to 1
const n22Tree = (T, x, fruit) => {
  const g = new T.Group();
  g.add(
    simRod(T, [x, 0, 0], [x, 2.2, 0], 0.18, lifeMat(T, 0x6b4a2b)),
    simShape(T, new T.SphereGeometry(1.5, 16, 12), 0x3f8f3a, [x, 3.2, 0]),
  );
  if (fruit)
    for (let i = 0; i < 5; i++)
      g.add(
        simShape(T, new T.SphereGeometry(0.16, 10, 8), fruit, [
          x + Math.cos(i * 1.3) * 1.2,
          3.1 + Math.sin(i * 2.1) * 0.7,
          0.9,
        ]),
      );
  return g;
};
// a four-legged animal walking to the right: body, head and four legs
const n22Walker = (T, color) => {
  const g = new T.Group(),
    mat = lifeMat(T, color);
  g.add(
    lifeMesh(T, new T.BoxGeometry(1.6, 0.7, 0.6), mat, [0, 0.9, 0]),
    lifeMesh(T, new T.BoxGeometry(0.5, 0.45, 0.4), mat, [1.0, 1.2, 0]),
  );
  [-0.6, 0.6].forEach((x) =>
    [-0.2, 0.2].forEach((z) => g.add(lifeMesh(T, new T.BoxGeometry(0.14, 0.7, 0.14), mat, [x, 0.4, z]))),
  );
  return g;
};
const N22_STORIES = ["Hornbill", "Fur", "Ant"];
SIMS["animals-carry"] = {
  title: "Animals carry seeds",
  run(S) {
    const { T, scene } = S,
      groups = N22_STORIES.map(() => new T.Group()),
      seed = (c, r = 0.14) => simShape(T, new T.SphereGeometry(r, 10, 8), c, [0, 0, 0]),
      sprout = () => simShape(T, new T.ConeGeometry(0.12, 0.6, 8), 0x6fbf3a, [0, 0.3, 0]),
      // 1: a hornbill eats a fig on one tree and the seed is dropped under another
      bird = n22Bird(T),
      figSeed = seed(0xd8274b, 0.18),
      figSprout = sprout(),
      // 2: a goat-like animal brushes past a burr plant
      walker = n22Walker(T, 0x8a6a4a),
      burrs = Array.from({ length: 4 }, () => seed(0x7a5a2a, 0.1)),
      burrPlant = simShape(T, new T.SphereGeometry(0.5, 10, 8), 0x6fbf3a, [-4.2, 0.5, 0]),
      burrSprout = sprout(),
      // 3: an ant carries a castor seed with its snack to the nest
      ant = new T.Group(),
      castor = seed(0x6b4a3a, 0.3),
      snack = seed(0xf4ecd0, 0.14),
      nest = simShape(T, new T.SphereGeometry(0.9, 14, 8, 0, 6.28, 0, 1.57), 0x2a1c10, [3.6, 0, 0]),
      antSprout = sprout(),
      names = [
        ["Fruit tree", "Hornbill", "Seed inside her", "New seedling"],
        ["Burr plant", "Animal", "Burrs stick to fur", "Burrs fall off"],
        ["Castor seed", "Ant", "Snack on the seed", "Nest"],
      ].map((list, g) => list.map((n) => life4Name(S, n, [0, 0, 0], 0.5)));
    let story = 0,
      time = 0.4;
    scene.add(n22Ground(T, 12, 3.6), ...groups);
    groups[0].add(n22Tree(T, -4, 0xd8274b), n22Tree(T, 4, 0xd8274b), bird, figSeed, figSprout);
    groups[1].add(walker, ...burrs, burrPlant, burrSprout);
    groups[2].add(ant, castor, snack, nest, antSprout);
    ant.add(
      lifeMesh(T, new T.SphereGeometry(1, 8, 6), lifeMat(T, 0x2b2118), [0, 0, 0], [0.22, 0.14, 0.14]),
      lifeMesh(T, new T.SphereGeometry(1, 8, 6), lifeMat(T, 0x2b2118), [0.28, 0.02, 0], [0.12, 0.1, 0.1]),
    );
    ant.scale.setScalar(2.2);
    n22View(S, [0, 4.6, 14], [0, 1.8, 0], 8, 20);
    const place = (tag, p, dy = 0.6) => tag.position.set(p.x, p.y + dy, 0.8),
      V = (x, y) => new T.Vector3(x, y, 0.4);
    const draw = (t) => {
      const k = time,
        fly = simEase(k, 0.2, 0.6),
        fell = simEase(k, 0.6, 0.75),
        grow = simSpan(k, 0.75, 1);
      groups.forEach((g, i) => (g.visible = i === story));
      names.forEach((list, i) => list.forEach((n) => (n.visible = i === story)));
      // hornbill: along an arch from the left tree to the right tree
      const bx = simMix(-3.6, 3.8, fly),
        by = 3.2 + Math.sin(fly * Math.PI) * 0.9;
      bird.position.set(bx, by, 1.7);
      bird.children
        .slice(4)
        .forEach((w, i) => (w.scale.y = S.calm ? 1 : 0.4 + 0.6 * Math.abs(Math.sin(t * 7 + i * 0.3))));
      figSeed.position.set(simMix(bx, 4.4, fell), simMix(by - 0.1, 0.2, fell), simMix(1.7, 0.9, fell));
      figSeed.visible = k > 0.15;
      figSprout.visible = grow > 0.05;
      figSprout.position.set(4.4, 0.3 * grow, 0.9);
      figSprout.scale.setScalar(Math.max(0.05, grow));
      place(names[0][0], V(-4, 4.2), 1.3);
      place(names[0][1], bird.position, 0.8);
      place(names[0][2], bird.position, -0.6);
      place(names[0][3], V(4.4, 0.4), 1.1);
      names[0][2].visible = story === 0 && k > 0.15 && k < 0.6;
      names[0][3].visible = story === 0 && grow > 0.3;
      // fur: an animal walks past the burr plant
      const wx = simMix(-5.6, 5.2, simEase(k, 0.1, 0.9));
      walker.position.set(wx, 0, 0.6);
      const stuck = wx > -4 && wx < 3;
      burrs.forEach((b, i) => {
        const dropped = wx >= 3 || k > 0.9;
        b.position.set(
          dropped ? 2.8 + i * 0.35 : stuck ? wx - 0.5 + i * 0.35 : -4.2 + i * 0.2,
          dropped ? 0.1 : stuck ? 0.55 : 0.8,
          0.6,
        );
      });
      burrSprout.visible = k > 0.93;
      burrSprout.position.set(3.0, 0.3, 0.6);
      place(names[1][0], V(-4.2, 0.9), 1.3);
      place(names[1][1], walker.position.clone().add(V(0, 2.2)), 0.8);
      place(names[1][2], burrs[2].position, 1.0);
      place(names[1][3], V(3.2, 0), 1.0);
      names[1][2].visible = story === 1 && stuck && wx < 2.9;
      names[1][3].visible = story === 1 && wx >= 3;
      // ant: carries the seed to the nest, eats the snack, leaves the seed outside
      const ax = simMix(-4.2, 3.0, simEase(k, 0.1, 0.55)),
        back = simEase(k, 0.65, 0.9);
      ant.position.set(ax + back * 3, 0.2, 0.6);
      ant.visible = k < 0.9;
      castor.position.set(k < 0.55 ? ax + 1.0 : 2.4, k < 0.55 ? 0.5 : 0.3, 0.6);
      snack.visible = k < 0.55;
      snack.position.set(ax + 1.0, 0.9, 0.6);
      antSprout.visible = grow > 0.05;
      antSprout.position.set(2.4, 0.3 * grow, 0.6);
      antSprout.scale.setScalar(Math.max(0.05, grow));
      place(names[2][0], castor.position, 0.9);
      place(names[2][1], ant.position, 0.2);
      place(names[2][2], snack.position, 1.2);
      place(names[2][3], V(3.6, 0.9), 0.7);
      names[2][0].visible = story === 2 && k >= 0.55;
      names[2][2].visible = story === 2 && k < 0.5;
      S.say(
        [
          k < 0.2
            ? "A hornbill swallows a whole fruit. Only a big bird can take a fruit this big."
            : k < 0.75
              ? "She flies far. The seed travels in her, unharmed, and drops in her droppings."
              : "A new seedling grows far from the parent tree, with some manure to start.",
          k < 0.3
            ? "Burrs have tiny hooks. An animal brushes past the plant."
            : k < 0.85
              ? "The burrs cling to the fur and ride along, far from the plant."
              : "The burrs fall off, or are rubbed off, far away.",
          k < 0.55
            ? "A castor seed has a tasty snack on it. The ant carries the seed home to eat the snack."
            : "She eats the snack and puts the seed out with the rubbish. The seed grows there, safe from harm.",
        ][story],
      );
    };
    let clock = 0;
    S.slider("The story", [0, 1, 0.4, 0.01], "", (v) => ((time = v), draw(clock)));
    const bt = S.buttons(N22_STORIES.map((n, i) => [n, () => (elfChosen(bt, (story = i)), draw(clock))]));
    elfChosen(bt, 0);
    S.frame((dt, t) => ((clock = t), !S.calm && story === 0 && draw(t)));
  },
};

// ---------- a pod that dries, twists and throws its seeds ----------
const N22_POD_SEEDS = 7;
const N22_POD_STEPS = 18;
// a long strip, bent into an arc and twisted along its length: k bends it, tw twists it
const n22Strip = (geo, k, tw, half, side) => {
  const pos = geo.attributes.position;
  let x = 0,
    y = 0,
    a = 0;
  for (let i = 0; i <= N22_POD_STEPS; i++) {
    const s = i / N22_POD_STEPS,
      phi = tw * s,
      nx = -Math.sin(a),
      ny = Math.cos(a);
    // across the strip: z turned round the strip's own length by the twist
    for (const e of [-1, 1])
      pos.setXYZ(
        i * 2 + (e + 1) / 2,
        x + nx * Math.sin(phi) * half * e,
        y + ny * Math.sin(phi) * half * e,
        side * 0.14 + Math.cos(phi) * half * e * 0.9,
      );
    a += k / N22_POD_STEPS;
    x += (Math.cos(a) * 4) / N22_POD_STEPS;
    y += (Math.sin(a) * 4) / N22_POD_STEPS;
  }
  pos.needsUpdate = true;
  geo.computeVertexNormals();
};
SIMS["twisting-pod"] = {
  title: "A pod that throws its seeds",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(14),
      mats = [lifeMat(T, 0x9a6a3a, 1, { side: T.DoubleSide }), lifeMat(T, 0x8a5a2a, 1, { side: T.DoubleSide })],
      halves = [1, -1].map((side) => {
        const geo = new T.PlaneGeometry(1, 1, 1, N22_POD_STEPS),
          mesh = new T.Mesh(geo, mats[side > 0 ? 0 : 1]);
        mesh.userData.side = side;
        scene.add(mesh);
        return mesh;
      }),
      seeds = Array.from({ length: N22_POD_SEEDS }, (_, i) => ({
        at: i * 0.5,
        to: [(rnd() - 0.5) * 7, (rnd() - 0.5) * 3],
        mesh: simShape(T, new T.SphereGeometry(0.17, 10, 8), 0x3b2a1a, [0, 0, 0]),
      }));
    let dry = 0.3;
    scene.add(
      n22Ground(T, 10, 4),
      ...seeds.map((s) => s.mesh),
      simRod(T, [-3, 2.2, 0], [-2.2, 2.2, 0], 0.08, lifeMat(T, 0x7a5a3c)),
    );
    life4Name(S, "Pod halves", [0.6, 3.6, 0.6], 0.5);
    life4Name(S, "Seeds", [-0.4, 1.3, 1.0], 0.5);
    life4Name(S, "Twig", [-3.3, 2.7, 0], 0.5);
    n22View(S, [0, 7.4, 9.5], [0, 1.6, 0], 6, 16);
    const draw = () => {
      const bend = simEase(dry, 0.1, 0.8),
        throwK = simSpan(dry, 0.8, 1);
      halves.forEach((h) => {
        const side = h.userData.side;
        n22Strip(h.geometry, side * bend * 5.2, side * bend * 1.5, 0.45, side);
        h.position.set(-2.2, 2.2, 0);
      });
      seeds.forEach((s) => {
        const k = throwK,
          x0 = -1.8 + s.at;
        s.mesh.position.set(
          k <= 0 ? x0 : simMix(x0, s.to[0], simEase(k, 0, 1)),
          k <= 0 ? 2.2 : 0.2 + 2 * (1 - k) + 2.2 * k * (1 - k),
          k <= 0 ? 0 : simMix(0, s.to[1], k),
        );
      });
      S.say(
        throwK > 0
          ? "Snap! The dry halves twist apart and fling the seeds. No muscles at all."
          : bend > 0.05
            ? "As the pod dries, its two halves shrink unevenly and begin to curl and twist."
            : "A wet pod stays shut and flat. Dry it in the sun and watch.",
      );
    };
    const slider = S.slider("Drying", [0, 1, 0.3, 0.02], "", (v) => ((dry = v), draw()));
    S.buttons([
      ["Wet it", () => slider.set(0)],
      ["Dry it", () => slider.set(1)],
    ]);
  },
};

// ---------- where our food plants came from ----------
// each food: its stops as [lat, lon, year it got there], the name of the last place, and a plain note
const N22_FOODS = [
  {
    name: "Chilli",
    end: "India",
    stops: [
      [19, -99, 1400],
      [39, -9, 1500],
      [15, 74, 1550],
    ],
    note: "Chilli began in Central America. Ships brought it to India about 500 years ago, and Indian farmers bred hundreds of kinds.",
  },
  {
    name: "Potato",
    end: "India",
    stops: [
      [-13, -72, 1400],
      [39, -9, 1570],
      [15, 74, 1650],
    ],
    note: "Potato began in the Andes mountains. It reached India about 400 years ago, and farmers made it their own.",
  },
  {
    name: "Mango",
    end: "Brazil",
    stops: [
      [22, 78, 1400],
      [-4, 40, 1450],
      [-13, -38, 1700],
    ],
    note: "Mango began in South Asia, and Indian growers made its many kinds. Traders carried it to Africa and then Brazil.",
  },
];
SIMS["dinner-journey"] = {
  title: "Where did my dinner come from?",
  run(S) {
    const { T, scene } = S,
      R = 2.6,
      globe = new T.Mesh(
        new T.SphereGeometry(R, 40, 28),
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 1 }),
      ),
      dot = simShape(T, new T.SphereGeometry(0.11, 10, 8), 0xffe45c, [0, 0, 0]),
      trail = new T.Mesh(new T.BufferGeometry(), simMat(T, 0xffe45c, 0.5)),
      from = life4Name(S, "", [0, 0, 0], 0.5),
      to = life4Name(S, "", [0, 0, 0], 0.5),
      year = life4Name(S, "", [0, R + 0.9, 0], 0.6),
      toWorld = (p) => globe.localToWorld(p.clone());
    let food = 0,
      when = 1530;
    globe.add(dot, trail);
    scene.add(globe);
    n22View(S, [0, 2.6, 9], [0, 1.0, 0], 6, 14);
    // a place on the globe from its latitude and longitude, lifted a little off the ground
    const at = (lat, lon, up = 0.04) => onEarth(T, lat, lon, R + up);
    // a point on the way from one stop to the next, rising over the sea like a flight path
    const along = (a, b, k) =>
      at(a[0], a[1], 1)
        .lerp(at(b[0], b[1], 1), k)
        .normalize()
        .multiplyScalar(R + 0.05 + Math.sin(Math.PI * k) * 0.35);
    const draw = () => {
      const f = N22_FOODS[food],
        pts = [];
      for (let i = 0; i + 1 < f.stops.length; i++) {
        const k = simSpan(when, f.stops[i][2], f.stops[i + 1][2]);
        for (let j = 0; j <= 12; j++) if (k > 0 && j / 12 <= k) pts.push(along(f.stops[i], f.stops[i + 1], j / 12));
      }
      const last = pts[pts.length - 1] || at(f.stops[0][0], f.stops[0][1]);
      dot.position.copy(last);
      simReshape(
        trail,
        pts.length > 1
          ? new T.TubeGeometry(new T.CatmullRomCurve3(pts), pts.length * 2, 0.04, 6)
          : new T.BufferGeometry(),
      );
      // turn the globe so the dot faces the child
      const lon = Math.atan2(last.x, last.z);
      globe.rotation.y = -lon;
      globe.updateMatrixWorld();
      const [a, z] = [f.stops[0], f.stops[2]];
      from.position.copy(toWorld(at(a[0], a[1], 0.5)));
      to.position.copy(toWorld(at(z[0], z[1], 0.5)));
      from.visible = from.position.z > 0.8;
      to.visible = to.position.z > 0.8;
      from.userData.set("Began here");
      to.userData.set(f.end);
      year.userData.set(when >= 2000 ? "Today" : `About ${when}`);
      S.say(f.note);
    };
    S.slider("Year", [1400, 2000, 1530, 10], "", (v) => ((when = v), draw()));
    const bt = S.buttons(N22_FOODS.map((f, i) => [f.name, () => (elfChosen(bt, (food = i)), draw())]));
    elfChosen(bt, 0);
  },
};

// ---------- open a seed ----------
// a bean and a grain of maize, each cut in two halves that swing open like a book
const N22_SEEDS = [
  {
    name: "Bean",
    size: [0.95, 0.55, 1.6],
    coat: 0x9a3b34,
    face: 0xf2e6c4,
    says: "A bean: a tough coat, two fat halves that are the food store, and a tiny baby plant tucked in between.",
    iodine: "Iodine turns starch dark blue-black: the fat halves are full of food. The baby plant stays pale.",
  },
  {
    name: "Maize",
    size: [0.9, 0.5, 1.2],
    coat: 0xe3b23c,
    face: 0xfaf3dc,
    says: "A maize grain: a thin coat, a big white food store, and a small baby plant tucked low at one side.",
    iodine: "Iodine turns the big food store dark blue-black. The small baby plant stays pale.",
  },
];
SIMS["open-a-seed"] = {
  title: "Open a seed",
  run(S) {
    const { T, scene } = S,
      halves = [-1, 1].map(() => new T.Group()),
      faces = halves.map(() => lifeMat(T, 0xf2e6c4, 1, { side: T.DoubleSide })),
      coats = halves.map(() => lifeMat(T, 0x9a3b34, 1, { side: T.DoubleSide })),
      dome = new T.SphereGeometry(1, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2),
      disc = new T.CircleGeometry(1, 28),
      rim = new T.TorusGeometry(1, 0.05, 8, 40),
      baby = new T.Group(),
      names = ["Seed coat", "Food store", "Baby plant"].map((n) => life4Name(S, n, [0, 0, 0], 0.55));
    let kind = 0,
      open = 0.75,
      iodine = false;
    // each half: a dome of coat behind, a flat cut face in front (the food store) and a ring of coat round its edge. The
    // faces look along x when shut, and the halves swing round like the pages of a book as the slider opens them
    halves.forEach((g, i) => {
      const side = i ? 1 : -1,
        d = lifeMesh(T, dome, coats[i], [0, 0, 0]),
        f = lifeMesh(T, disc, faces[i], [0, 0, 0]),
        r = lifeMesh(T, rim, coats[i], [0, 0, 0]);
      d.rotation.z = -side * (Math.PI / 2);
      f.rotation.y = r.rotation.y = Math.PI / 2;
      g.add(d, f, r);
      scene.add(g);
    });
    // the baby plant lies on the face of the left half: a root tip and a first bud with two tiny leaves
    baby.add(
      lifeMesh(T, new T.ConeGeometry(0.16, 0.7, 10), lifeMat(T, 0xf6efe0), [0.03, 0, 0], [1, 1, 1]),
      lifeMesh(T, new T.SphereGeometry(0.2, 10, 8), lifeMat(T, 0x8ccf5e), [0.03, 0, 0.45]),
    );
    baby.children[0].rotation.x = Math.PI / 2;
    baby.children[0].position.z = -0.1;
    halves[0].add(baby);
    n22View(S, [0, 4.5, 11], [0, 0.2, 0], 6, 16);
    const draw = () => {
      const sd = N22_SEEDS[kind],
        k = simEase(open, 0, 1);
      halves.forEach((g, i) => {
        const side = i ? 1 : -1;
        g.position.set(side * k * 1.9, 0, 0);
        g.rotation.y = side * k * (Math.PI / 2);
        g.children[0].scale.set(sd.size[0], sd.size[1], sd.size[2]);
        g.children[1].scale.set(sd.size[2], sd.size[0], 1);
        g.children[2].scale.set(sd.size[2], sd.size[0], 1);
        coats[i].color.set(sd.coat);
        faces[i].color.set(iodine ? 0x1b1245 : sd.face);
      });
      // the baby plant: bigger in a bean, lower and smaller in maize
      baby.position.set(0.04, kind ? -0.5 : 0.05, 0);
      baby.rotation.y = 0;
      baby.scale.setScalar(kind ? 0.7 : 1);
      // name tags ride on the halves
      scene.updateMatrixWorld(true);
      const pt = (g, x, y, z) => g.localToWorld(new T.Vector3(x, y, z));
      names[0].position.copy(pt(halves[1], 0, sd.size[0] + 0.45, 0));
      names[1].position.copy(pt(halves[1], 0.1, -0.1, 0));
      names[2].position.copy(pt(halves[0], 0.1, (kind ? -0.5 : 0.05) - 0.7, 0));
      S.say(iodine ? sd.iodine : sd.says);
    };
    S.slider("Open it", [0, 1, 0.75, 0.01], "", (v) => ((open = v), draw()));
    S.toggle("Iodine", false, (on) => ((iodine = on), draw()));
    const bt = S.buttons(N22_SEEDS.map((s, i) => [s.name, () => (elfChosen(bt, (kind = i)), draw())]));
    elfChosen(bt, 0);
  },
};

// ---------- thirty seeds on a wet cloth: they wake at different times ----------
const N22_COLS = 6;
const N22_COUNT = 30;
SIMS["waking-curve"] = {
  title: "Thirty seeds wake up",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(44),
      // the days each seed needs at a mild warmth; three never wake
      need = Array.from({ length: N22_COUNT }, (_, i) => (i % 10 === 9 ? 99 : 1.2 + rnd() * rnd() * 5 + rnd() * 2.2)),
      seeds = need.map((n, i) =>
        simShape(T, new T.SphereGeometry(0.17, 12, 10), 0x6e8f3a, [
          ((i % N22_COLS) - 2.5) * 0.72,
          0.15,
          (Math.floor(i / N22_COLS) - 2) * 0.7 + 0.7,
        ]),
      ),
      roots = seeds.map(() => simShape(T, new T.ConeGeometry(0.07, 1, 8), 0xffffff, [0, 0, 0])),
      curve = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffe45c })),
      marker = simShape(T, new T.SphereGeometry(0.09, 10, 8), 0xffffff, [0, 0, 0]),
      count = life4Name(S, "", [0, 0.1, 3.6], 0.6),
      GX = [-2.6, 2.6],
      GY = [1.2, 3.4];
    let day = 4,
      warm = 25,
      wet = true;
    scene.add(
      simShape(T, new T.BoxGeometry(5.0, 0.1, 4.0), wet ? 0xdde6f0 : 0xf0e9d8, [0, -0.05, 0.7]),
      ...seeds,
      ...roots,
      curve,
      marker,
      simRod(T, [GX[0], GY[0], -2.2], [GX[1], GY[0], -2.2], 0.03, lifeMat(T, 0xffffff)),
      simRod(T, [GX[0], GY[0], -2.2], [GX[0], GY[1], -2.2], 0.03, lifeMat(T, 0xffffff)),
    );
    life4Name(S, "Seeds awake", [-2.9, GY[1] + 0.5, -2.2], 0.5);
    life4Name(S, "Days", [GX[1] - 0.4, GY[0] - 0.4, -2.2], 0.5);
    n22View(S, [0, 5.2, 9.5], [0, 1.4, 0], 6, 14);
    const cloth = scene.children.find((o) => o.geometry && o.geometry.type === "BoxGeometry");
    const speed = () => (wet ? 0.25 + 0.75 * simSpan(warm, 8, 32) : 0);
    const awake = (d) => need.filter((n) => d * speed() >= n).length;
    const draw = () => {
      const sp = speed();
      seeds.forEach((s, i) => {
        const g = simSpan(day * sp - need[i], 0, 1.8),
          up = day * sp >= need[i];
        s.material.color.set(up ? 0xb8d86a : 0x6e8f3a);
        roots[i].visible = up;
        roots[i].scale.set(1, 0.05 + g * 0.6, 1);
        roots[i].position.set(s.position.x + 0.05, 0.12, s.position.z + 0.15 + g * 0.3);
        roots[i].rotation.x = Math.PI / 2;
      });
      cloth.material.color.set(wet ? 0xb8d0e8 : 0xf0e9d8);
      const pts = [];
      for (let d = 0; d <= 10; d++)
        pts.push(new T.Vector3(simMix(GX[0], GX[1], d / 10), simMix(GY[0], GY[1], awake(d) / N22_COUNT), -2.2));
      curve.geometry.setFromPoints(pts);
      marker.position.set(simMix(GX[0], GX[1], day / 10), simMix(GY[0], GY[1], awake(day) / N22_COUNT), -2.2);
      const n = awake(day);
      count.userData.set(`${n} of 30 awake`);
      S.say(
        !wet
          ? "A dry cloth: no seed wakes. Seeds need water before anything else."
          : `Day ${day}: ${Math.round((n / 30) * 100)} out of 100 seeds have woken. They do not all wake together, and a few never do. Warmth speeds it up.`,
      );
    };
    S.slider("Days", [0, 10, 4, 0.5], "", (v) => ((day = v), draw()));
    S.slider("Warmth", [8, 32, 25, 1], "°C", (v) => ((warm = v), draw()));
    S.toggle("Wet cloth", true, (on) => ((wet = on), draw()));
  },
};

// ---------- two ways a seedling comes up ----------
SIMS["two-ways-up"] = {
  title: "Two ways a seedling comes up",
  run(S) {
    const { T, scene } = S,
      green = lifeMat(T, PLANT_GREEN),
      root = lifeMat(T, PLANT_ROOT),
      ball = new T.SphereGeometry(1, 14, 10),
      DEPTH = -1.1,
      X = [-2.6, 2.6],
      stems = X.map(() => new T.Mesh(new T.BufferGeometry(), green)),
      roots = X.map(() => new T.Mesh(new T.BufferGeometry(), root)),
      seedLeaves = X.map((x) =>
        [-1, 1].map(() => lifeMesh(T, ball, lifeMat(T, 0xb9d86a), [x, DEPTH, 0], [0.42, 0.1, 0.28])),
      ),
      leaves = X.map((x) => [-1, 1].map(() => lifeMesh(T, ball, green, [x, 0, 0], [0.32, 0.06, 0.2]))),
      tags = [life4Name(S, "Seed leaves", [0, 0, 0], 0.5), life4Name(S, "Seed leaves", [0, 0, 0], 0.5)];
    let stage = 0.6;
    scene.add(
      ...X.map((x) =>
        simShape(T, new T.BoxGeometry(4.2, 2.4, 1.2), 0x4a2c17, [x, -1.2, -0.1], {
          transparent: true,
          opacity: 0.5,
          depthWrite: false,
        }),
      ),
      simShape(T, new T.BoxGeometry(11, 0.06, 1.3), 0x7fbf5a, [0, 0.02, -0.1]),
      ...stems,
      ...roots,
      ...seedLeaves.flat(),
      ...leaves.flat(),
    );
    life4Name(S, "Moong", [X[0], 4.4, 0], 0.6);
    life4Name(S, "Chana", [X[1], 4.4, 0], 0.6);
    life4Name(S, "Soil", [0, -2.0, 0.9], 0.55);
    n22View(S, [0, 4.0, 12.5], [0, 0.9, 0], 7, 18);
    const draw = () => {
      X.forEach((x, c) => {
        const up = simEase(stage, 0.1, 0.75),
          h = up * (c ? 3.0 : 3.4),
          hook = c ? 0 : 0.5 * (1 - simSpan(stage, 0.5, 0.8)),
          // moong: the stem arches and drags the seed leaves up; chana: the first leaves climb from a bud, and the seed stays down
          top = c ? DEPTH + h * 1.0 : DEPTH + h * 1.2;
        const pts = [
          [x, DEPTH, 0],
          [x, DEPTH + (top - DEPTH) * 0.5, 0],
          [x + hook * 0.6, top, 0],
        ];
        simReshape(stems[c], pts[2][1] > DEPTH + 0.05 ? simPipe(T, pts, 0.07, 16) : new T.BufferGeometry());
        simReshape(
          roots[c],
          simPipe(
            T,
            [
              [x, DEPTH, 0],
              [x - 0.1, DEPTH - 0.5 * (0.3 + up), 0],
              [x + 0.05, DEPTH - 1.0 * (0.3 + up), 0],
            ],
            0.04,
            12,
          ),
        );
        const open = simSpan(stage, 0.7, 0.95);
        seedLeaves[c].forEach((l, i) => {
          const s = i ? 1 : -1;
          if (c === 0) {
            l.position.set(x + s * (0.15 + open * 0.35) + hook * 0.6, top, 0);
            l.rotation.z = s * -open * 0.5;
            l.scale.set(0.42, 0.1, 0.28);
          } else {
            l.position.set(x + s * 0.28, DEPTH, 0);
            l.scale.set(0.42, 0.14, 0.28);
            l.rotation.z = 0;
          }
        });
        leaves[c].forEach((l, i) => {
          const s = i ? 1 : -1,
            g = simSpan(stage, 0.8, 1);
          l.visible = g > 0.02;
          l.position.set(x + s * 0.28 * g, top + 0.05, 0);
          l.rotation.z = s * -0.5;
          l.scale.setScalar(Math.max(0.01, g) * 1);
          l.scale.set(0.5 * g, 0.06, 0.3 * g);
          if (c === 0) l.position.y = top + 0.5;
        });
      });
      tags[0].position.set(X[0] + 1.3, DEPTH + simEase(stage, 0.1, 0.75) * 3.4 * 1.2 + 0.2, 0.3);
      tags[1].position.set(X[1] + 1.3, DEPTH + 0.5, 0.3);
      tags[0].userData.set("Seed leaves up");
      tags[1].userData.set("Seed leaves stay");
      S.say(
        stage < 0.1
          ? "Two seeds sleep in the soil. Slide to let them grow."
          : "Moong: the stem arches up and pulls the seed leaves into the light. Chana: the seed leaves stay below, and a bud climbs up.",
      );
    };
    S.slider("Growing", [0, 1, 0.6, 0.01], "", (v) => ((stage = v), draw()));
  },
};

// ---------- a dry seed in the freezer ----------
const N22_DROPS = 70;
SIMS["dry-seed-freezer"] = {
  title: "A dry seed in the freezer",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(63),
      spots = Array.from({ length: N22_DROPS }, () => {
        const a = rnd() * 6.28,
          b = Math.acos(2 * rnd() - 1),
          r = Math.cbrt(rnd()) * 1.55;
        return [r * Math.sin(b) * Math.cos(a), r * Math.cos(b), r * Math.sin(b) * Math.sin(a), rnd() * 6.28];
      }),
      drops = new T.InstancedMesh(new T.SphereGeometry(1, 10, 8), lifeMat(T, 0x56b4ff), N22_DROPS),
      shards = new T.InstancedMesh(new T.ConeGeometry(1, 1, 5), lifeMat(T, 0xe8f6ff), N22_DROPS),
      skinMat = lifeMat(T, 0xf2d27a, 0.35, { side: T.DoubleSide, depthWrite: false }),
      m = new T.Matrix4(),
      q = new T.Quaternion(),
      v = new T.Vector3(),
      e = new T.Euler(),
      state = life4Name(S, "", [0, 3.1, 0], 0.7);
    let water = 45,
      cold = -10;
    drops.frustumCulled = shards.frustumCulled = false;
    scene.add(
      new T.Mesh(new T.SphereGeometry(2, 32, 24), skinMat),
      drops,
      shards,
      lifeMesh(T, new T.SphereGeometry(1, 16, 12), lifeMat(T, 0x8a5cc2), [0.2, -0.1, 0.1], [0.45, 0.45, 0.45]),
    );
    life4Name(S, "Cell skin", [2.3, 1.3, 0.8], 0.5);
    life4Name(S, "Nucleus", [-2.1, -0.3, 1.3], 0.5);
    const water_ = life4Name(S, "Water", [-2.2, 1.3, 0.8], 0.5);
    n22View(S, [0, 3.2, 10], [0, 0.6, 0], 6, 15);
    const draw = () => {
      const n = Math.round(N22_DROPS * simSpan(water, 3, 55)),
        freezing = cold < 0,
        // water below about a fifth of the seed's weight is bound to its stuff and cannot freeze into crystals
        grow = freezing ? simSpan(water, 18, 55) * simSpan(-cold, 0, 20) : 0,
        hurt = grow > 0.3;
      for (let i = 0; i < N22_DROPS; i++) {
        const [x, y, z, a] = spots[i],
          on = i < n;
        e.set(a, a * 2, a * 3);
        q.setFromEuler(e);
        v.set(on && (!freezing || grow < 0.05) ? 0.1 + simSpan(water, 3, 55) * 0.1 : 0.0001, 0, 0);
        drops.setMatrixAt(i, m.compose(new T.Vector3(x, y, z), q, v.clone().setScalar(v.x)));
        const len = on && grow > 0.05 ? 0.25 + grow * 1.6 : 0.0001;
        shards.setMatrixAt(i, m.compose(new T.Vector3(x, y, z), q, new T.Vector3(len * 0.3, len, len * 0.3)));
      }
      drops.instanceMatrix.needsUpdate = shards.instanceMatrix.needsUpdate = true;
      skinMat.color.set(hurt ? 0xe0463c : new T.Color(0xf2d27a).lerp(new T.Color(0xbfe3ff), simSpan(-cold, 0, 20)));
      water_.userData.set(grow > 0.05 ? "Ice" : "Water");
      state.userData.set(hurt ? "Cell hurt" : "Cell safe");
      S.say(
        hurt
          ? "Ice crystals grow big and sharp in a wet cell, and tear its skin. The seed will not wake again."
          : freezing && water > 18
            ? "A little ice, but small. Slide the water up and see the crystals grow."
            : "Dry, there is almost no free water to freeze. India's seed bank in Delhi keeps dried seeds at −20 °C for years. A cell is drawn much bigger than real.",
      );
    };
    const sl = S.slider("Water in seed", [3, 55, 45, 1], "%", (x) => ((water = x), draw()));
    S.slider("Cold", [-20, 20, -10, 1], "°C", (x) => ((cold = x), draw()));
    S.buttons([
      ["Dry it first", () => sl.set(8)],
      ["Wet seed", () => sl.set(45)],
    ]);
  },
};

// ---------- which way is up? ----------
SIMS["seed-any-way"] = {
  title: "A seed planted any way up",
  run(S) {
    const { T, scene } = S,
      green = lifeMat(T, PLANT_GREEN),
      white = lifeMat(T, PLANT_ROOT),
      rootM = new T.Mesh(new T.BufferGeometry(), white),
      shootM = new T.Mesh(new T.BufferGeometry(), green),
      seed = lifeMesh(T, new T.SphereGeometry(1, 14, 10), lifeMat(T, 0x9a3b34), [0, 0, 0], [0.55, 0.36, 0.36]),
      ROOT_Y = -1.3,
      tags = ["Root", "Shoot", "Seed"].map((n) => life4Name(S, n, [0, 0, 0], 0.55));
    let turn = 110,
      grown = 0.8;
    scene.add(
      simShape(T, new T.BoxGeometry(6, 3.2, 1.2), 0x4a2c17, [0, -1.6, -0.1], {
        transparent: true,
        opacity: 0.5,
        depthWrite: false,
      }),
      seed,
      rootM,
      shootM,
      simShape(T, new T.BoxGeometry(11, 0.06, 1.3), 0x7fbf5a, [0, 0.02, -0.1]),
    );
    seed.position.y = ROOT_Y + 0.4;
    life4Name(S, "Soil", [2.4, -0.7, 0.9], 0.55);
    n22View(S, [0, 3.2, 12], [0, 0.6, 0], 7, 18);
    const D = Math.PI / 180;
    // a stalk that sets out in one direction and bends to its own: the root toward the ground, the shoot toward the sky
    const stalk = (a0, a1, len, from) => {
      const pts = [],
        p = from.clone();
      for (let i = 0; i <= 14; i++) {
        pts.push([p.x, p.y, 0]);
        const s = i / 14,
          a = simMix(a0, a1, simSpan(s, 0.15, 0.7)) * D;
        p.x += Math.cos(a) * (len / 14);
        p.y += Math.sin(a) * (len / 14);
      }
      return pts;
    };
    const draw = () => {
      const o = new T.Vector3(0, ROOT_Y + 0.4, 0),
        r = stalk(-90 + turn, -90, 2.6 * grown + 0.1, o),
        sh = stalk(90 + turn, 90, 4.2 * grown + 0.1, o);
      seed.rotation.z = (-90 + turn) * D;
      simReshape(rootM, simPipe(T, r, 0.09, 28));
      simReshape(shootM, simPipe(T, sh, 0.09, 28));
      tags[0].position.set(r[14][0] + 0.9, r[14][1], 0.4);
      tags[1].position.set(sh[14][0] + 0.8, sh[14][1] + 0.2, 0.4);
      tags[2].position.set(o.x - 1.0, o.y + 0.3, 0.4);
      S.say(
        turn < 15
          ? "The seed lies root-down, the easy way. The root goes down and the shoot goes up."
          : "The seed lies at a slant, but the root still bends down and the shoot still bends up. They sense which way is down.",
      );
    };
    S.slider("Seed turned", [0, 180, 110, 5], "°", (v) => ((turn = v), draw()));
    S.slider("Days", [0, 1, 0.8, 0.02], "", (v) => ((grown = v), draw()));
  },
};
