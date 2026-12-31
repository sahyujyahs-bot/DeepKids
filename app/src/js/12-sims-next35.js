/* 3D scenes about how heat moves, work and power, and floating and sinking (topics energy.heat-moves,
   energy.work-and-power, states.floating-and-sinking). Engine and the way a scene is written: 12-sim-engine.js. Shared
   pieces: 12-sims-00-shared.js, life4Name and life4Lift (12-sims-life4.js), heatFlame and heatColor (12-sims-heat.js).
   Every name here starts with n35. */

// frames the view: the middle of the scene at `at`, `dist` away; the action is lifted into the top of the picture and the
// name tags are sized for the distance (life4Lift). Call it after the last name tag has been made
const n35View = (S, at, dist, rise = 0.1) => {
  S.camera.position.set(at[0], at[1] + dist * rise, at[2] + dist);
  S.orbit.target.set(...at);
  S.orbit.minDistance = dist * 0.6;
  S.orbit.maxDistance = dist * 1.6;
  life4Lift(S);
};
// many small balls that can each have a place, a size and a colour: put(i, x, y, z, size, colour), then done()
const n35Balls = (T, scene, count, radius) => {
  const mesh = new T.InstancedMesh(
      new T.SphereGeometry(radius, 12, 9),
      new T.MeshStandardMaterial({ color: 0xffffff, roughness: 0.5 }),
      count,
    ),
    m = new T.Matrix4(),
    c = new T.Color();
  mesh.frustumCulled = false;
  scene.add(mesh);
  mesh.setColorAt(0, c.set(0xffffff));
  return {
    mesh,
    put(i, x, y, z, size, colour) {
      mesh.setMatrixAt(i, m.makeScale(size, size, size).setPosition(x, y, z));
      mesh.setColorAt(i, colour.isColor ? colour : c.set(colour));
    },
    done() {
      mesh.instanceMatrix.needsUpdate = true;
      mesh.instanceColor.needsUpdate = true;
    },
  };
};
// a clear glass (open at the top) standing on y = 0 at x, with water in it: gives { glass, water, fill(height) }
const n35Glass = (T, scene, radius, height, x = 0, tint = 0x9fd4ff) => {
  const glass = new T.Mesh(
      new T.CylinderGeometry(radius, radius * 0.9, height, 32, 1, true),
      new T.MeshStandardMaterial({
        color: 0xdff1ff,
        transparent: true,
        opacity: 0.25,
        roughness: 0.1,
        side: T.DoubleSide,
        depthWrite: false,
      }),
    ),
    water = new T.Mesh(
      new T.CylinderGeometry(radius * 0.97, radius * 0.88, 1, 32),
      new T.MeshStandardMaterial({ color: tint, transparent: true, opacity: 0.4, roughness: 0.2, depthWrite: false }),
    );
  glass.position.set(x, height / 2, 0);
  scene.add(glass, water);
  return {
    glass,
    water,
    fill(level) {
      water.scale.y = level;
      water.position.set(x, level / 2, 0);
    },
  };
};
const n35Table = (T, scene, w, d, y = -0.1) =>
  scene.add(simShape(T, new T.BoxGeometry(w, 0.2, d), 0x7a5a3c, [0, y, 0]));

// ---------- conduction: heat climbs a ladle handle ----------
const N35_HANDLES = [
  ["Steel", 0x9aa3b0, 0.8],
  ["Copper", 0xc8794a, 6],
  ["Wood", 0x8a5a33, 0.03],
];
const N35_CELLS = 14;
// the warmth (°C) of each of the 14 places along a handle whose first place is held at 100 °C, after `secs` seconds. `k` is how
// quickly the jiggle is passed on (copper about eight times steel, wood hardly at all)
const n35Along = (k, secs) => {
  let t = Array(N35_CELLS).fill(20);
  for (let s = 0; s < secs * 20; s++) {
    t[0] = 100;
    t = t.map((v, i) => (i ? v + 0.05 * (k * ((t[i - 1] || v) + (t[i + 1] ?? v) - 2 * v) - 0.004 * (v - 20)) : v));
  }
  t[0] = 100;
  return t;
};
SIMS["ladle-line"] = {
  title: "Heat climbs a ladle",
  run(S) {
    const { T, scene } = S,
      gap = 0.7,
      balls = n35Balls(T, scene, N35_CELLS * 3, 0.27),
      rnd = simRandom(35),
      seeds = Array.from({ length: N35_CELLS * 3 }, () => [rnd() * 6.28, rnd() * 6.28, rnd() * 6.28]),
      col = new T.Color(),
      bar = simShape(T, new T.BoxGeometry(N35_CELLS * gap + 0.4, 2.4, 1.2), 0x9aa3b0, [0, 0, -0.1], {
        transparent: true,
        opacity: 0.35,
      }),
      flame = heatFlame(T, (-(N35_CELLS - 1) / 2) * gap, -2.6);
    let temps = [],
      clock = 0,
      kind = 0,
      secs = 30;
    scene.add(bar, flame);
    life4Name(S, "flame", [-4.6, -3.2, 0]);
    life4Name(S, "hot end", [-4, 2.2, 0]);
    life4Name(S, "far end", [4, 2.2, 0]);
    life4Name(S, "handle dots", [1.5, -2.4, 0]);
    const draw = () => {
      for (let i = 0; i < N35_CELLS * 3; i++) {
        const c = i % N35_CELLS,
          r = (i / N35_CELLS) | 0,
          k = simSpan(temps[c], 20, 100),
          amp = 0.03 + 0.25 * k,
          [a, b, d] = seeds[i];
        balls.put(
          i,
          (c - (N35_CELLS - 1) / 2) * gap + amp * Math.sin(clock * 15 + a),
          (r - 1) * gap + amp * Math.sin(clock * 17 + b),
          amp * Math.sin(clock * 13 + d),
          1,
          heatColor(col, temps[c], 20, 100),
        );
      }
      balls.done();
    };
    const update = () => {
      temps = n35Along(N35_HANDLES[kind][2], secs);
      bar.material.color.set(N35_HANDLES[kind][1]);
      const reach = temps.filter((t) => t > 35).length;
      S.say(
        secs
          ? `${N35_HANDLES[kind][0]}, ${secs} seconds: the jiggle has reached ${reach} of the ${N35_CELLS} dots along. The dots only jiggle on the spot.${kind === 2 ? " Wood hardly passes it on." : ""}`
          : "Not yet warm. The dots in the handle all jiggle a little.",
      );
      draw();
    };
    S.slider("Heat time", [0, 60, secs, 1], " s", (v) => ((secs = v), update()));
    S.buttons(N35_HANDLES.map(([name], i) => [name, () => ((kind = i), update())]));
    S.frame((dt, t) => {
      flame.userData.size(1.8, S.calm ? 0 : t);
      if (S.calm) return;
      clock += dt;
      draw();
    });
    n35View(S, [0, -0.2, 0], 10.5);
  },
};

// ---------- convection: a diya turns a paper spiral ----------
SIMS["diya-spiral"] = {
  title: "A diya turns a paper spiral",
  run(S) {
    const { T, scene } = S,
      count = 60,
      balls = n35Balls(T, scene, count, 0.2),
      flame = heatFlame(T, 0, 0.45),
      spiral = new T.Group(),
      warm = new T.Color(0xff8a3d),
      cool = new T.Color(0x6fb6ff),
      col = new T.Color(),
      loop = [
        [-3.4, 0.5],
        [-1.8, 0.5],
        [-0.6, 1.0],
        [0, 2.0],
        [0, 3.2],
        [0, 4.4],
        [-0.8, 5.6],
        [-2.6, 5.2],
        [-3.7, 3.6],
        [-4.2, 1.9],
      ].map(([x, y]) => new T.Vector3(x, y, 0)),
      path = new T.CatmullRomCurve3(loop, true, "catmullrom", 0.4);
    let flameSize = 0.7,
      along = 0;
    // a table, a diya (a small clay lamp), a stand and a thread with a paper spiral hanging from it
    n35Table(T, scene, 8, 3);
    scene.add(
      simShape(T, new T.CylinderGeometry(0.75, 0.5, 0.35, 24), 0xb5653a, [0, 0.18, 0]),
      flame,
      simShape(T, new T.CylinderGeometry(0.04, 0.04, 6, 8), 0x555b66, [4.3, 3, 0]),
      simRod(T, [4.3, 6, 0], [0, 6, 0], 0.04, simMat(T, 0x555b66)),
      simRod(T, [0, 6, 0], [0, 5.1, 0], 0.012, simMat(T, 0xffffff)),
    );
    const turns = Array.from({ length: 40 }, (_, i) => {
      const u = i / 39,
        a = u * Math.PI * 6;
      return [Math.cos(a) * (0.12 + u), 5.1 - u * 0.9, Math.sin(a) * (0.12 + u)];
    });
    spiral.scale.setScalar(1.5);
    spiral.position.y = -2.55;
    spiral.add(simTube(T, turns, 0.05, simMat(T, 0xfff3d6, 0.8), 200));
    scene.add(spiral);
    const draw = () => {
      for (let i = 0; i < count; i++) {
        const u = (i / (count / 2) + along) % 1,
          p = path.getPointAt(u),
          side = i % 2 ? -1 : 1,
          hot = simEase(u, 0.15, 0.3) - simEase(u, 0.62, 0.78);
        balls.put(i, p.x * side, p.y, 0.2 * Math.sin(i * 2.1), 1, col.lerpColors(cool, warm, hot));
      }
      balls.done();
    };
    life4Name(S, "diya", [2.2, 0.7, 0]);
    life4Name(S, "warm air", [0, 2.6, 0]);
    life4Name(S, "cool air", [-3.2, 1.2, 0]);
    life4Name(S, "paper spiral", [2.8, 5.0, 0]);
    S.slider("Flame", [0, 1, flameSize, 0.05], "", (v) => {
      flameSize = v;
      spiral.rotation.y = S.calm ? v * 2.4 : spiral.rotation.y;
      S.say(
        v < 0.05
          ? "No flame: the air stays still and the spiral hangs still."
          : "Warm air is lighter, so it rises and turns the spiral. Cooler air slides in at the bottom. Keep hands away from the flame.",
      );
      draw();
    });
    S.frame((dt, t) => {
      flame.userData.size(flameSize, S.calm ? 0 : t);
      if (S.calm) return;
      along = (along + dt * 0.12 * flameSize) % 1;
      spiral.rotation.y += dt * 4 * flameSize;
      draw();
    });
    n35View(S, [0, 3.1, 0], 11.5);
  },
};

// ---------- convection: hot and cold drops in a glass of water ----------
SIMS["colour-currents"] = {
  title: "Colour currents: hot and cold drops",
  run(S) {
    const { T, scene } = S,
      per = 36,
      hot = n35Balls(T, scene, per, 0.2),
      cold = n35Balls(T, scene, per, 0.2),
      rnd = simRandom(11),
      seeds = Array.from({ length: per }, () => [rnd(), rnd(), rnd()]),
      tank = n35Glass(T, scene, 2.3, 4.6);
    let time = 4,
      hotOn = true,
      coldOn = true;
    n35Table(T, scene, 6, 4);
    tank.fill(4.2);
    life4Name(S, "hot drop", [-3.7, 0.7, 0]);
    life4Name(S, "cold drop", [3.7, 3.9, 0]);
    life4Name(S, "glass of water", [3.8, 2.2, 0]);
    const draw = () => {
      const p = time / 10;
      for (let i = 0; i < per; i++) {
        const [a, b, c] = seeds[i],
          up = simEase(p, 0, 0.45 + 0.4 * c),
          side = simEase(p, 0.4, 1) * (0.3 + 0.7 * a),
          settle = 0.7 * b * simSpan(p, 0.6, 1);
        hot.put(i, -1.7 + 1.2 * a + 2.6 * side, 0.6 + 3.2 * up - settle, 0.9 * (b - 0.5), hotOn ? 1 : 0, 0xff4d3a);
        cold.put(i, 1.7 - 1.2 * a - 2.6 * side, 3.8 - 3.2 * up + settle, 0.9 * (c - 0.5), coldOn ? 1 : 0, 0x2f6bff);
      }
      hot.done();
      cold.done();
      S.say(
        hotOn && coldOn
          ? "Warm water is lighter, so the red drop floats up and spreads along the top. Cold water is heavier, so the blue drop sinks."
          : hotOn
            ? "Warm water is lighter than the water round it, so the red drop floats up and spreads along the top."
            : coldOn
              ? "Cold water is heavier than the water round it, so the blue drop sinks and spreads along the bottom."
              : "Switch a drop on to see where it goes.",
      );
    };
    const seconds = S.slider("Time", [0, 10, time, 0.1], " s", (v) => ((time = v), draw()));
    S.toggle("Hot drop", hotOn, (on) => ((hotOn = on), draw()));
    S.toggle("Cold drop", coldOn, (on) => ((coldOn = on), draw()));
    S.frame((dt) => {
      if (!S.calm && time < 10) seconds.set(Math.min(10, time + dt * 0.8));
    });
    n35View(S, [0, 2.4, 0], 10);
  },
};

// ---------- radiation: three tins in the Sun ----------
const N35_TINS = [
  ["black", 0x1b1b20, 0.95],
  ["white", 0xf3f3f3, 0.3],
  ["shiny", 0xdde3ee, 0.1],
];
SIMS["dark-white-shiny"] = {
  title: "Dark, white and shiny in the Sun",
  run(S) {
    const { T, scene } = S,
      xs = [-3.6, 0, 3.6],
      glow = new T.Sprite(
        new T.SpriteMaterial({
          map: simFade(T, [
            [0, "rgba(255,240,170,1)"],
            [0.4, "rgba(255,200,70,.6)"],
            [1, "rgba(255,190,60,0)"],
          ]),
          transparent: true,
          depthWrite: false,
        }),
      ),
      liquid = xs.map((x) => simShape(T, new T.CylinderGeometry(0.1, 0.1, 1, 10), 0xe23b2e, [x + 1.55, 0, 0])),
      names = N35_TINS.map(([name], i) => life4Name(S, name, [xs[i], 1.2, 1.4])),
      incoming = xs.map(() => simArrow(S, 0xffc83d)),
      bounced = xs.map(() => [simArrow(S, 0x8fd3ff), simArrow(S, 0x8fd3ff)]);
    let minutes = 20,
      shine = 1;
    n35Table(T, scene, 12, 3);
    glow.scale.set(3.4, 3.4, 1);
    glow.position.set(-5.4, 5.2, 0);
    scene.add(glow);
    xs.forEach((x, i) => {
      scene.add(
        simShape(T, new T.CylinderGeometry(1.1, 1.1, 2.4, 28), N35_TINS[i][1], [x, 1.2, 0], {
          metalness: i === 2 ? 0.9 : 0,
        }),
        simShape(T, new T.CylinderGeometry(0.15, 0.15, 2.7, 10), 0xe9f4ff, [x + 1.55, 1.35, 0], {
          transparent: true,
          opacity: 0.4,
        }),
        simShape(T, new T.SphereGeometry(0.3, 14, 10), 0xe23b2e, [x + 1.55, 0.1, 0]),
        liquid[i],
      );
    });
    life4Name(S, "sunlight", [-4.9, 3.6, 0]);
    life4Name(S, "bounced", [4.9, 4.7, 0]);
    life4Name(S, "Sun", [-3.0, 5.6, 0]);
    const draw = () => {
      const temps = N35_TINS.map(([, , absorb]) => 28 + 30 * absorb * shine * (1 - Math.exp(-minutes / 12)));
      xs.forEach((x, i) => {
        const absorb = N35_TINS[i][2],
          len = 0.4 + 0.6 * shine,
          h = 2.4 * simSpan(temps[i], 20, 65);
        liquid[i].scale.y = Math.max(0.01, h);
        liquid[i].position.y = h / 2;
        names[i].userData.set(`${N35_TINS[i][0]} ${Math.round(temps[i])}°C`);
        incoming[i].set(x - 1.6, 4.9, 0, 1.3 * len, -2.4 * len, 0);
        const back = (1 - absorb) * len;
        // shiny foil bounces like a mirror; white bounces in many directions; black hardly at all
        bounced[i][0].set(x - 0.3, 2.5, 0, (i === 2 ? 1.3 : 0.2) * back * 1.1, 2.4 * back * 1.1, 0);
        bounced[i][1].set(x - 0.3, 2.5, 0, i === 1 ? 1.6 * back : 0, i === 1 ? 1.2 * back : 0, 0);
      });
      S.say(
        `After ${minutes} minutes: black ${Math.round(temps[0])}°C, white ${Math.round(temps[1])}°C, shiny ${Math.round(temps[2])}°C. Dark takes in the sunlight and warms; white and shiny bounce most of it away.`,
      );
    };
    S.slider("Minutes in the Sun", [0, 30, minutes, 1], " min", (v) => ((minutes = v), draw()));
    S.slider("Sunshine", [0.3, 1, shine, 0.05], "", (v) => ((shine = v), draw()));
    n35View(S, [0, 2.9, 0], 11);
  },
};

// ---------- radiation: the Sun's rays cross empty space ----------
SIMS["sun-across-space"] = {
  title: "The Sun's heat crosses empty space",
  run(S) {
    const { T, scene } = S,
      rays = n35Balls(T, scene, 45, 0.14),
      air = n35Balls(T, scene, 70, 0.1),
      rnd = simRandom(5),
      puffs = Array.from({ length: 70 }, () => [-3 + rnd() * 7, 0.3 + rnd() * 4.2, rnd() - 0.5]),
      glow = new T.Sprite(
        new T.SpriteMaterial({
          map: simFade(T, [
            [0, "rgba(255,240,170,1)"],
            [0.5, "rgba(255,200,70,.5)"],
            [1, "rgba(255,190,60,0)"],
          ]),
          transparent: true,
          depthWrite: false,
        }),
      ),
      earth = simShape(T, new T.SphereGeometry(1.2, 28, 20), 0x3d7fd0, [4.2, 2.4, 0], { emissive: 0xff7a1a }),
      card = simShape(T, new T.BoxGeometry(0.3, 2.6, 1.8), 0xe8d9b0, [-0.4, -1.5, 0]),
      cardName = life4Name(S, "card", [-0.4, 0, 0]),
      gapName = life4Name(S, "empty space", [0, 5.3, 0]),
      state = life4Name(S, "warmed", [4.2, 0.6, 0]);
    let along = 0,
      slide = 0.6,
      airOn = false;
    scene.add(
      simAt(new T.Mesh(new T.SphereGeometry(1.7, 28, 20), new T.MeshBasicMaterial({ color: 0xffc83d })), -4.8, 2.4, 0),
    );
    glow.scale.set(8, 8, 1);
    glow.position.set(-4.8, 2.4, 0);
    scene.add(glow, earth, card);
    life4Name(S, "Sun", [-4.8, 4.6, 0]);
    life4Name(S, "Earth", [4.2, 4.2, 0]);
    life4Name(S, "heat rays", [-1.6, 3.7, 0]);
    const cardY = () => -1.5 + 3.9 * slide;
    const draw = () => {
      let lit = 0;
      for (let i = 0; i < 45; i++) {
        const row = i % 5,
          y = 2.4 + (row - 2) * 0.5,
          x = -3 + ((along + ((i / 5) | 0) / 9) % 1) * 6.4,
          blocked = x > -0.4 && Math.abs(y - cardY()) < 1.3;
        rays.put(i, x, y, 0, blocked ? 0 : 1, 0xffd34a);
      }
      for (let row = 0; row < 5; row++) lit += Math.abs(2.4 + (row - 2) * 0.5 - cardY()) < 1.3 ? 0 : 1;
      rays.done();
      puffs.forEach(([x, y, z], i) => air.put(i, x, y, z, airOn ? 1 : 0, 0x9aa9c2));
      air.done();
      earth.material.emissiveIntensity = 0.7 * (lit / 5);
      state.userData.set(lit > 3 ? "warmed" : lit ? "less warm" : "in the shade");
      card.position.y = cardY();
      cardName.position.y = cardY() + 1.9;
      gapName.userData.set(airOn ? "air" : "empty space");
      S.say(
        lit
          ? `Heat rays cross ${airOn ? "the air and" : ""} empty space to the Earth, with nothing to carry them. ${airOn ? "The air stays cool." : "Not to scale."}`
          : "The card blocks every ray, so the Earth's side is in the shade and gets no warmth.",
      );
    };
    S.slider("Slide the card in", [0, 1, slide, 0.05], "", (v) => ((slide = v), draw()));
    S.toggle("Air in the gap", airOn, (on) => ((airOn = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      along = (along + dt * 0.18) % 1;
      draw();
    });
    n35View(S, [0, 2.9, 0], 11);
  },
};

// ---------- work: lift, hold, walk or lower a bucket ----------
const N35_MOVES = [
  [
    "Lift",
    "The hand pulls up and the bucket goes up, so the hand does work on the bucket. A heavier bucket or a higher lift means more work.",
  ],
  [
    "Hold",
    "The hand pulls up, but the bucket goes nowhere: no work on the bucket. The arm still tires, because its muscles keep pulling.",
  ],
  ["Walk", "The hand pulls up, but the bucket goes along, at a right angle to the pull: no work on the bucket."],
  ["Lower", "The hand pulls up while the bucket goes down. That is negative work: energy leaves the bucket."],
];
SIMS["lift-or-hold"] = {
  title: "Lift, hold, walk or lower: is it work?",
  run(S) {
    const { T, scene } = S,
      kid = new T.Group(),
      skin = simMat(T, 0xc98a5b),
      arm = new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 1, 10), skin),
      string = new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 6), simMat(T, 0x333333)),
      bucket = new T.Mesh(new T.CylinderGeometry(0.6, 0.42, 0.8, 20), simMat(T, 0xb9c0c9, 0.35, { metalness: 0.6 })),
      pull = simArrow(S, 0x4f9cff, 0.08),
      weight = simArrow(S, 0xff5a4a, 0.08),
      moving = simArrow(S, 0x59d36b, 0.08),
      pullName = life4Name(S, "hand pull", [0, 0, 0]),
      weightName = life4Name(S, "weight", [0, 0, 0]),
      movingName = life4Name(S, "", [0, 0, 0]),
      workName = life4Name(S, "", [0, 4.6, 0]),
      shoulder = new T.Vector3(0.4, 2.0, 0),
      hand = new T.Vector3(),
      top = new T.Vector3();
    let kind = 0,
      u = 0.6,
      kg = 5,
      playing = false,
      slider;
    kid.add(
      simShape(T, new T.CylinderGeometry(0.42, 0.42, 1.9, 18), 0x3d7fd0, [0, 1.25, 0]),
      simShape(T, new T.SphereGeometry(0.4, 18, 14), 0xc98a5b, [0, 2.65, 0]),
      simShape(T, new T.CylinderGeometry(0.15, 0.15, 0.4, 10), 0x2d3a55, [-0.2, 0.2, 0]),
      simShape(T, new T.CylinderGeometry(0.15, 0.15, 0.4, 10), 0x2d3a55, [0.2, 0.2, 0]),
      arm,
      string,
      bucket,
    );
    scene.add(kid, simShape(T, new T.BoxGeometry(14, 0.2, 3), 0x6b5a45, [0, -0.1, 0]));
    for (let i = -3; i <= 3; i++)
      scene.add(simShape(T, new T.BoxGeometry(0.1, 0.12, 0.5), 0xd8c9a8, [i * 1.8, 0.02, 1.0]));
    const draw = () => {
      const k = simEase(u, 0, 1),
        hy = [1.4 + 1.4 * k, 2.1, 2.1, 2.8 - 1.4 * k][kind],
        x = kind === 2 ? -3.4 + 4.4 * u : -1.8,
        newtons = kg * 10,
        work = [1, 0, 0, -1][kind] * newtons * 1.4 * k,
        len = 0.8 + kg * 0.1;
      kid.position.x = x;
      hand.set(1.5, hy, 0);
      simLay(T, arm, shoulder, hand);
      top.set(1.5, hy - 0.45, 0);
      simLay(T, string, hand, top);
      bucket.position.set(1.5, hy - 0.9, 0);
      pull.set(x + 2.6, hy - 0.9, 0, 0, len, 0);
      weight.set(x + 2.6, hy - 0.9, 0, 0, -len, 0);
      pullName.position.set(x + 4.0, hy - 0.9 + len / 2, 0);
      weightName.position.set(x + 4.0, hy - 0.9 - len / 2, 0);
      const dir = [
        [0, 1.3],
        [0, 0],
        [1.6, 0],
        [0, -1.3],
      ][kind];
      moving.set(x - 1.1 - dir[0] / 2, hy - 0.9 - dir[1] / 2, 0, dir[0], dir[1], 0);
      movingName.userData.set(["goes up", "stays still", "goes along", "goes down"][kind]);
      movingName.position.set(x - 2.6, hy - 0.9, 0);
      workName.userData.set(`work ${Math.round(work)} J`);
      S.say(N35_MOVES[kind][1]);
    };
    slider = S.slider("Time", [0, 1, u, 0.01], "", (v) => ((u = v), draw()));
    S.buttons(
      N35_MOVES.map(([name], i) => [
        name,
        () => {
          kind = i;
          playing = !S.calm;
          slider.set(0);
        },
      ]),
    );
    S.slider("Bucket", [1, 10, kg, 1], " kg", (v) => ((kg = v), draw()));
    S.frame((dt) => {
      if (!playing) return;
      slider.set(Math.min(1, u + dt * 0.3));
      playing = u < 1;
    });
    n35View(S, [0, 2.3, 0], 11);
  },
};

// ---------- work: a push at an angle ----------
SIMS["push-angle"] = {
  title: "A push at an angle: how much of it works?",
  run(S) {
    const { T, scene } = S,
      block = simShape(T, new T.BoxGeometry(1.8, 1.3, 1.4), 0xb8864f, [0, 0.65, 0]),
      push = simArrow(S, 0x4f9cff, 0.09),
      along = simArrow(S, 0xff9a3d, 0.09),
      down = simArrow(S, 0xb07cff, 0.09),
      pushName = life4Name(S, "your push", [0, 0, 0]),
      alongName = life4Name(S, "goes along", [0, 0, 0]),
      downName = life4Name(S, "presses down", [0, 0, 0]),
      workName = life4Name(S, "", [4.2, 4.9, 0]);
    let angle = 35,
      far = 4;
    scene.add(block, simShape(T, new T.BoxGeometry(14, 0.2, 3), 0x6b5a45, [0, -0.1, 0]));
    for (let i = 0; i <= 6; i++)
      scene.add(simShape(T, new T.BoxGeometry(0.08, 0.1, 0.6), 0xd8c9a8, [-3.5 + i, 0.02, 1.0]));
    life4Name(S, "start", [-3.5, 0.0, 1.0]);
    const draw = () => {
      const a = (angle * Math.PI) / 180,
        c = Math.cos(a),
        s = Math.sin(a),
        bx = -3.5 + far,
        cx = bx - 0.9,
        tx = cx - 3 * c,
        ty = 1.15 + 3 * s;
      block.position.x = bx;
      push.set(tx, ty, 0, 3 * c, -3 * s, 0);
      along.set(tx, ty, 0, 3 * c, 0, 0);
      down.set(cx, ty, 0, 0, -3 * s, 0);
      pushName.position.set(tx + 1.5 * c - 1.4, ty - 1.5 * s - 0.6, 0);
      alongName.position.set(tx + 1.5 * c, ty + 0.6, 0);
      downName.position.set(cx + 1.5, ty - 1.5 * s, 0);
      downName.visible = s > 0.12;
      workName.userData.set(`work ${Math.round(60 * c * far)} J`);
      S.say(
        angle
          ? "Only the part of the push that goes along the floor does work, because the block moves along, not down."
          : "A push straight along the floor: all of it does work. Tilt the push and some of it only presses down.",
      );
    };
    S.slider("Angle of push", [0, 75, angle, 1], "°", (v) => ((angle = v), draw()));
    S.slider("How far", [0, 6, far, 0.25], " m", (v) => ((far = v), draw()));
    n35View(S, [0, 2.4, 0], 11);
  },
};

// ---------- power: the same lift, slow or fast ----------
SIMS["lift-power"] = {
  title: "Lift fast, lift slow: power",
  run(S) {
    const { T, scene } = S,
      lifters = [-5.2, 0].map((x) => ({
        x,
        bottle: simShape(T, new T.CylinderGeometry(0.28, 0.28, 0.9, 14), 0x6fb6ff, [x, 0.8, 0], {
          transparent: true,
          opacity: 0.8,
        }),
        pad: simShape(T, new T.CylinderGeometry(0.55, 0.55, 0.1, 18), 0x9a6b44, [x, 0.3, 0]),
        work: simShape(T, new T.BoxGeometry(0.6, 1, 0.6), 0x4f9cff, [x + 1.3, 0.5, 0]),
        power: simShape(T, new T.BoxGeometry(0.6, 1, 0.6), 0xff9a3d, [x + 2.7, 0.5, 0]),
        workName: life4Name(S, "", [x + 1.3, 1, 0], 0.55),
        powerName: life4Name(S, "", [x + 2.7, 1, 0], 0.55),
      })),
      secsOf = [10, 2];
    let clock = 12,
      playing = false,
      slider;
    scene.add(simShape(T, new T.BoxGeometry(14, 0.2, 3), 0x6b5a45, [0, -0.1, 0]));
    for (const l of lifters) {
      scene.add(
        simShape(T, new T.CylinderGeometry(0.05, 0.05, 3.2, 8), 0x555b66, [l.x, 1.6, -0.4]),
        l.bottle,
        l.pad,
        l.work,
        l.power,
      );
    }
    life4Name(S, "slow lift", [-4.2, 3.8, 0]);
    life4Name(S, "fast lift", [1.0, 3.8, 0]);
    life4Name(S, "blue: work", [4.6, 4.9, 0]);
    life4Name(S, "orange: power", [4.6, 4.2, 0]);
    const draw = () => {
      lifters.forEach((l, i) => {
        const done = simSpan(clock, 0, secsOf[i]),
          watts = 15 / secsOf[i],
          hw = 0.05 + 2 * done,
          hp = 0.05 + watts * 0.25 * (done > 0 ? 1 : 0);
        l.bottle.position.y = 0.8 + 1.5 * done;
        l.pad.position.y = 0.3 + 1.5 * done;
        l.work.scale.y = hw;
        l.work.position.y = hw / 2;
        l.power.scale.y = hp;
        l.power.position.y = hp / 2;
        l.workName.position.y = hw + 0.5;
        l.powerName.position.y = hp + 0.5;
        l.workName.userData.set(`${Math.round(15 * done)} J`);
        l.powerName.userData.set(`${+watts.toFixed(1)} W`);
      });
      S.say(
        "The same bottle goes up the same height, so the work is the same, 15 J. The faster lift takes less time, so its power is bigger.",
      );
    };
    slider = S.slider("Clock", [0, 12, clock, 0.1], " s", (v) => ((clock = v), draw()));
    S.slider("Slow lift takes", [4, 12, secsOf[0], 1], " s", (v) => ((secsOf[0] = v), draw()));
    S.slider("Fast lift takes", [1.5, 4, secsOf[1], 0.5], " s", (v) => ((secsOf[1] = v), draw()));
    S.buttons([
      [
        "Lift again",
        () => {
          playing = !S.calm;
          slider.set(0);
        },
      ],
    ]);
    S.frame((dt) => {
      if (!playing) return;
      slider.set(Math.min(12, clock + dt));
      playing = clock < 12;
    });
    n35View(S, [0, 2.4, 0], 11);
  },
};

// ---------- power: one unit on the electricity bill ----------
const N35_APPLIANCES = [
  ["Fan", 75],
  ["Bulb", 9],
  ["TV", 100],
  ["Geyser", 2000],
];
SIMS["one-unit-bill"] = {
  title: "One unit on the bill",
  run(S) {
    const { T, scene } = S,
      xs = [-4.4, -1.5, 1.4, 4.3],
      on = [true, true, true, false],
      blades = new T.Group(),
      bulb = simShape(T, new T.SphereGeometry(0.55, 20, 14), 0xfff3b0, [xs[1], 1.4, 0], { emissive: 0xffd24a }),
      screen = simShape(T, new T.BoxGeometry(1.5, 0.95, 0.06), 0x24324a, [xs[2], 1.25, 0.43]),
      heater = simShape(T, new T.SphereGeometry(0.12, 10, 8), 0xff3b2e, [xs[3], 1.3, 0.62], { emissive: 0xff3b2e }),
      disc = simShape(T, new T.CylinderGeometry(0.7, 0.7, 0.08, 24), 0xd9dde3, [-3.6, 4.5, 0.42]),
      blocks = Array.from({ length: 14 }, (_, i) =>
        simShape(T, new T.BoxGeometry(1, 0.6, 0.6), 0xffc83d, [0, 3.7 + Math.floor(i / 7) * 0.7, 0]),
      ),
      meterName = life4Name(S, "", [-3.6, 3.5, 0.6]);
    let hours = 5;
    scene.add(
      simShape(T, new T.BoxGeometry(13, 0.2, 2), 0x6b5a45, [0, -0.1, 0]),
      simShape(T, new T.BoxGeometry(2.8, 2.0, 0.8), 0x3b4a66, [-3.6, 4.1, 0]),
      disc,
      ...blocks,
      bulb,
      screen,
      heater,
      // the fan: a post, a hub and three blades
      simShape(T, new T.CylinderGeometry(0.08, 0.08, 1.6, 8), 0x555b66, [xs[0], 0.8, 0]),
      simShape(T, new T.BoxGeometry(1.6, 1.3, 0.8), 0x2b2f3a, [xs[2], 0.85, 0]),
      simShape(T, new T.CylinderGeometry(0.6, 0.6, 1.7, 24), 0xeceff3, [xs[3], 0.9, 0]),
      simShape(T, new T.CylinderGeometry(0.2, 0.3, 0.3, 14), 0xd8d8de, [xs[1], 0.15, 0]),
    );
    blades.position.set(xs[0], 1.7, 0.1);
    for (let i = 0; i < 3; i++) {
      const b = simShape(T, new T.BoxGeometry(0.28, 0.95, 0.05), 0x9fd0ff, [0, 0.55, 0]);
      b.position.applyAxisAngle(new T.Vector3(0, 0, 1), (i * Math.PI * 2) / 3);
      b.rotation.z = (i * Math.PI * 2) / 3;
      blades.add(b);
    }
    scene.add(blades);
    N35_APPLIANCES.forEach(([name, w], i) => life4Name(S, `${name} ${w} W`, [xs[i], 2.55, 0]));
    disc.rotation.x = Math.PI / 2;
    disc.add(simShape(T, new T.BoxGeometry(0.2, 0.1, 0.12), 0x222222, [0.45, 0.05, 0]));
    life4Name(S, "block = 1 unit", [2.0, 5.5, 0]);
    life4Name(S, "meter", [-3.6, 5.5, 0.6]);
    const draw = () => {
      const watts = N35_APPLIANCES.reduce((sum, [, w], i) => sum + (on[i] ? w : 0), 0),
        units = (watts / 1000) * hours;
      bulb.material.emissiveIntensity = on[1] ? 1 : 0;
      screen.material.color.set(on[2] ? 0x8fd3ff : 0x24324a);
      heater.visible = on[3];
      blocks.forEach((b, i) => {
        const part = simSpan(units, i, i + 1);
        b.visible = part > 0;
        b.scale.x = Math.max(0.05, part * 0.6);
        b.position.x = -0.8 + (i % 7) * 0.75 + (part * 0.6) / 2;
      });
      meterName.userData.set(`${units.toFixed(1)} units`);
      S.say(
        `${watts} watts for ${hours} hours is ${units.toFixed(1)} units. One unit is 1,000 watts running for 1 hour.`,
      );
    };
    S.slider("Hours", [0, 6, hours, 0.5], " h", (v) => ((hours = v), draw()));
    N35_APPLIANCES.forEach(([name], i) => S.toggle(name, on[i], (state) => ((on[i] = state), draw())));
    S.frame((dt) => {
      if (S.calm) return;
      const watts = N35_APPLIANCES.reduce((sum, [, w], i) => sum + (on[i] ? w : 0), 0);
      if (on[0]) blades.rotation.z += dt * 6;
      disc.rotateY(dt * 1.5 * Math.min(6, watts / 300));
    });
    n35View(S, [0, 3, 0], 11);
  },
};

// ---------- floating: the orange that sinks without its peel ----------
// how dense the orange is (1 is the density of water) when a share `peeled` of its peel is off: the juicy middle is a little
// denser than water, the peel is full of tiny air pockets (much lighter)
const n35OrangeDensity = (peeled) => (1.03 + 0.105 * (1 - peeled)) / (1 + 0.3 * (1 - peeled));
SIMS["peeled-orange"] = {
  title: "The orange that sinks without its peel",
  run(S) {
    const { T, scene } = S,
      surface = 3.4,
      x = -1.4,
      pulp = simShape(T, new T.SphereGeometry(0.9, 24, 18), 0xff9a1f, [x, 2.7, 0], { emissive: 0x8a3a00 }),
      peelMat = simMat(T, 0xf08a0a, 0.7, { side: T.DoubleSide, emissive: 0x5a2400 }),
      pieces = Array.from(
        { length: 6 },
        (_, i) =>
          new T.Mesh(
            new T.SphereGeometry(0.97, 14, 10, (i * Math.PI) / 3, Math.PI / 3 - 0.04, 0.12, Math.PI - 0.24),
            peelMat,
          ),
      ),
      weight = simArrow(S, 0xff5a4a, 0.08),
      push = simArrow(S, 0x4f9cff, 0.08),
      weightName = life4Name(S, "weight", [0, 0, 0]),
      pushName = life4Name(S, "push up", [0, 0, 0]),
      tank = n35Glass(T, scene, 3.3, 4.8);
    let peeled = 0.5,
      shown = 2.7,
      target = 2.7;
    tank.fill(surface);
    scene.add(pulp, ...pieces);
    life4Name(S, "orange", [x - 0.2, 5.2, 0]);
    life4Name(S, "peel has air", [1.9, 4.5, 0]);
    const place = () => {
      pulp.position.y = shown;
      pieces.forEach((p, i) => {
        const k = simEase(peeled * 6, i, i + 1);
        p.position.set(
          simMix(x, 1.9 + (i % 3) * 0.4, k),
          simMix(shown, surface + 0.08 + 0.05 * i, k) + 0.9 * Math.sin(k * Math.PI),
          simMix(0, (i - 2.5) * 0.35, k),
        );
        p.rotation.z = k * (Math.PI / 2);
      });
      const rho = n35OrangeDensity(peeled),
        down = 1.6 * rho + (rho > 1 ? 8 * (rho - 1) : 0),
        up = 1.6 * Math.min(rho, 1);
      weight.set(x + 1.6, shown + down / 2, 0, 0, -down, 0);
      push.set(x - 1.6, shown - up / 2, 0, 0, up, 0);
      weightName.position.set(x + 2.9, shown, 0);
      pushName.position.set(x - 2.8, shown, 0);
    };
    const draw = () => {
      const rho = n35OrangeDensity(peeled);
      target = rho < 1 ? surface + 0.9 * (1 - 2 * rho) : 1.0;
      if (S.calm) shown = target;
      place();
      S.say(
        rho < 1
          ? peeled > 0.05
            ? "Less peel means fewer air pockets, so the orange floats lower. The weight and the push up are still equal."
            : "A whole orange floats. The peel is full of tiny air pockets that make it light. The weight and the push up are equal."
          : "Without its peel the orange is denser than water, so the weight beats the push up and it sinks. The peel floats. The arrow gap is enlarged.",
      );
    };
    S.slider("Peel taken off", [0, 1, peeled, 0.01], "", (v) => ((peeled = v), draw()));
    S.frame((dt) => {
      if (S.calm || Math.abs(shown - target) < 0.005) return;
      shown += (target - shown) * Math.min(1, dt * 5);
      place();
    });
    n35View(S, [0, 2.7, 0], 11);
  },
};

// ---------- floating: a foil boat with coins ----------
const N35_WATERS = [
  ["Fresh", 1],
  ["Sea", 1.025],
  ["Very salty", 1.2],
];
SIMS["boat-load-line"] = {
  title: "A foil boat and its load line",
  run(S) {
    const { T, scene } = S,
      foil = simMat(T, 0xb4bcc8, 0.4, {
        metalness: 0.3,
        emissive: 0x1a2230,
        side: T.DoubleSide,
        transparent: true,
        opacity: 0.55,
        depthWrite: false,
      }),
      [floor, endA, endB, sideA, sideB] = Array.from({ length: 5 }, () => new T.Mesh(new T.BoxGeometry(1, 1, 1), foil)),
      line = simShape(T, new T.BoxGeometry(1, 0.08, 0.05), 0xff3b2e, [0, 0, 0], { emissive: 0xff3b2e }),
      coins = Array.from({ length: 20 }, (_, i) =>
        simShape(T, new T.CylinderGeometry(0.2, 0.2, 0.06, 14), 0xd9b45a, [0, 0, 0], { metalness: 0.5 }),
      ),
      ghost = simShape(T, new T.BoxGeometry(3.5, 1, 2.5), 0x4f9cff, [4.0, 0.5, 0], { transparent: true, opacity: 0.5 }),
      boatName = life4Name(S, "", [0, 0, 0.6]),
      ghostName = life4Name(S, "", [4.0, 0, 0.6]),
      lineName = life4Name(S, "load line", [-4.5, 0, 0]),
      tankX = -1.6,
      waterY = 2.8,
      tank = n35Glass(T, scene, 2.8, 3.8, tankX),
      cm = 0.5,
      boatLen = 3.5,
      boatWide = 2.5;
    let wall = 3.5,
      load = 8,
      kind = 0;
    scene.add(floor, endA, endB, sideA, sideB, ...coins, line, ghost);
    tank.fill(waterY);
    n35Table(T, scene, 13, 3.4);
    life4Name(S, "pushed aside", [4.0, 3.6, 0.6]);
    const draw = () => {
      const rho = N35_WATERS[kind][1],
        mass = 10 + 5 * load,
        draft = mass / (rho * 35),
        floats = wall > 0.4 && draft < wall,
        low = floats ? waterY - draft * cm : 0.15,
        h = wall * cm,
        gh = (floats ? draft : Math.min(wall, 3)) * cm;
      floor.scale.set(boatLen, 0.06, boatWide);
      floor.position.set(tankX, low, 0);
      endA.scale.set(0.06, h, boatWide);
      endA.position.set(tankX - boatLen / 2, low + h / 2, 0);
      endB.scale.set(0.06, h, boatWide);
      endB.position.set(tankX + boatLen / 2, low + h / 2, 0);
      sideA.scale.set(boatLen, h, 0.06);
      sideA.position.set(tankX, low + h / 2, boatWide / 2);
      sideB.scale.set(boatLen, h, 0.06);
      sideB.position.set(tankX, low + h / 2, -boatWide / 2);
      [endA, endB, sideA, sideB].forEach((m) => (m.visible = h > 0.02));
      coins.forEach((c, i) => {
        c.visible = i < load;
        c.position.set(tankX + ((i % 5) - 2) * 0.55, low + 0.07, (((i / 5) | 0) - 1.5) * 0.5);
      });
      line.visible = floats;
      line.scale.x = boatLen + 0.05;
      line.position.set(tankX, low + draft * cm, boatWide / 2 + 0.05);
      boatName.position.set(tankX, Math.max(low + h, waterY) + 0.8, 0.6);
      boatName.userData.set(`weight ${mass} g`);
      lineName.position.set(tankX - boatLen / 2 - 1.1, low + draft * cm, 0.6);
      lineName.visible = floats;
      ghost.scale.y = Math.max(0.02, gh);
      ghost.position.y = gh / 2;
      ghostName.position.y = gh + 0.7;
      ghostName.userData.set(`water ${Math.round(rho * 35 * (gh / cm))} g`);
      S.say(
        floats
          ? `The boat floats by pushing aside water that weighs as much as itself: ${mass} g. ${rho > 1 ? "Salty water is denser, so the boat rides higher." : "Add coins and it sinks deeper."}`
          : "Too heavy for its shape: water comes over the side and it sinks. The water it pushes aside weighs less than the boat.",
      );
    };
    S.slider("Fold sides up", [0, 4, wall, 0.25], " cm", (v) => ((wall = v), draw()));
    S.slider("Coins", [0, 20, load, 1], "", (v) => ((load = v), draw()));
    S.buttons(N35_WATERS.map(([name], i) => [name, () => ((kind = i), draw())]));
    n35View(S, [0, 2.6, 0], 11, 0.6);
  },
};

// ---------- floating: a tower of liquids ----------
// the things dropped in: name, density (g per mL), colour, size
const N35_DROPS = [
  ["cork", 0.25, 0xc89a5b, 0.36],
  ["plastic bead", 0.95, 0x2ec4b6, 0.3],
  ["grape", 1.1, 0x7b4fa0, 0.36],
  ["steel nut", 7.8, 0x8d939e, 0.3],
];
SIMS["density-tower"] = {
  title: "A tower of honey, water and oil",
  run(S) {
    const { T, scene } = S,
      gx = -2.2,
      band = 1.7,
      layers = [
        ["honey", 0xb8741a],
        ["water", 0x4f9cff],
        ["oil", 0xf4d03f],
      ],
      meshes = layers.map(([, colour], i) =>
        simShape(T, new T.CylinderGeometry(1.7, 1.65, band, 28), colour, [gx, 0.1 + band * (i + 0.5), 0], {
          transparent: true,
          opacity: 0.7,
        }),
      ),
      glass = simShape(T, new T.CylinderGeometry(1.8, 1.75, 5.4, 28, 1, true), 0xdff1ff, [gx, 2.8, 0], {
        transparent: true,
        opacity: 0.18,
        side: T.DoubleSide,
        depthWrite: false,
      }),
      drops = N35_DROPS.map(([, , colour, r]) => simShape(T, new T.SphereGeometry(r, 16, 12), colour, [0, 5, 0])),
      names = N35_DROPS.map(([name]) => life4Name(S, name, [3.3, 0, 0])),
      waterName = life4Name(S, "water", [-5.0, 0.1 + band * 1.5, 0]),
      leads = N35_DROPS.map(() => new T.Mesh(new T.CylinderGeometry(0.015, 0.015, 1, 6), simMat(T, 0xffffff)));
    let letGo = 1,
      salt = 0;
    scene.add(glass, ...meshes, ...drops, ...leads);
    life4Name(S, "honey", [-5.0, 0.1 + band * 0.5, 0]);
    life4Name(S, "oil", [-5.0, 0.1 + band * 2.5, 0]);
    const draw = () => {
      const dens = [1.4, 1 + 0.2 * salt, 0.92];
      meshes[1].material.color.set(0x4f9cff).lerp(new T.Color(0x9fe0ff), salt);
      waterName.userData.set(salt > 0.5 ? "salt water" : "water");
      let labelAt = -9;
      const order = N35_DROPS.map((_, i) => i);
      const restOf = N35_DROPS.map(([, d, , r]) => {
        let y = 0.1 + r;
        for (let l = 0; l < 3; l++) if (dens[l] > d) y = 0.1 + band * (l + 1) + (l === 2 ? 0.05 : r);
        return y;
      });
      order.sort((a, b) => restOf[a] - restOf[b]);
      const tagAt = [];
      order.forEach((i) => ((labelAt = Math.max(restOf[i], labelAt + 0.85)), (tagAt[i] = labelAt)));
      N35_DROPS.forEach(([, , , r], i) => {
        // it sinks until the liquid below is denser: it stops on the top of the highest layer that is denser than it is
        const y = restOf[i],
          x = gx - 1.0 + i * 0.65;
        drops[i].position.set(x, simMix(5.6, y, simEase(letGo, 0, 1)), 0);
        names[i].position.set(3.3, tagAt[i], 0);
        simLay(T, leads[i], new T.Vector3(x + r, y, 0), new T.Vector3(1.9, tagAt[i], 0));
      });
      S.say(
        salt > 0.5
          ? "Salt makes the water denser than the grape, so now the grape floats on the water. Each thing stops where the liquid below is denser."
          : "Each thing sinks until the liquid below it is denser. Heavy honey is at the bottom, light oil on top.",
      );
    };
    S.slider("Let them sink", [0, 1, letGo, 0.01], "", (v) => ((letGo = v), draw()));
    S.slider("Salt in water", [0, 1, salt, 0.05], "", (v) => ((salt = v), draw()));
    n35View(S, [0, 2.8, 0], 11.6);
  },
};

// ---------- floating: a straw that weighs a liquid ----------
SIMS["straw-hydrometer"] = {
  title: "A straw that weighs water and milk",
  run(S) {
    const { T, scene } = S,
      waterY = 3.8,
      straw = new T.Group(),
      tank = n35Glass(T, scene, 1.9, 5.0, -1.6),
      ticks = Array.from({ length: 12 }, (_, i) =>
        simShape(T, new T.BoxGeometry(i % 5 ? 0.3 : 0.5, 0.04, 0.04), 0x222222, [0, 0.6 + i * 0.3, 0.2]),
      ),
      lineName = life4Name(S, "", [2.0, waterY - 0.7, 0]),
      markName = life4Name(S, "water mark", [-4.6, 0, 0]);
    let spoons = 3,
      milk = false,
      numbers = false;
    straw.add(
      simShape(T, new T.CylinderGeometry(0.2, 0.2, 4, 14), 0xe9e2c8, [0, 2, 0]),
      simShape(T, new T.SphereGeometry(0.4, 14, 10), 0xb8643c, [0, 0.0, 0]),
      simShape(T, new T.CylinderGeometry(0.26, 0.26, 0.07, 14), 0xff3b2e, [0, 3, 0], { emissive: 0xff3b2e }),
      ...ticks,
    );
    straw.position.x = -1.6;
    scene.add(straw);
    n35Table(T, scene, 12, 3.4);
    life4Name(S, "straw", [1.3, 4.9, 0]);
    life4Name(S, "clay lump", [1.8, 1.4, 0]);
    life4Name(S, "water line", [2.0, waterY + 0.2, 0]);
    const density = () => (milk ? 1.032 : 1 + 0.025 * spoons);
    const draw = () => {
      const rho = density(),
        low = waterY - 3 / rho;
      tank.fill(waterY);
      tank.water.material.color.set(milk ? 0xf6f1e4 : 0x9fd4ff).lerp(new T.Color(0x7fb2d9), milk ? 0 : spoons / 8);
      tank.water.material.opacity = milk ? 0.75 : 0.4;
      straw.position.y = low;
      markName.position.y = low + 3;
      lineName.visible = numbers;
      lineName.userData.set(`${rho.toFixed(2)} g/mL`);
      S.say(
        milk
          ? "In milk the straw stands about as high as in 3 spoons of salt. A float tells only how dense the milk is: different things can give the same number."
          : spoons
            ? `${spoons} spoon${spoons > 1 ? "s" : ""} of salt: denser water pushes up harder, so the straw stands higher and the red ring rises above the water.`
            : "In plain water the red ring sits at the water line. Add salt and watch the straw rise.",
      );
    };
    S.slider("Salt", [0, 8, spoons, 1], " spoons", (v) => ((spoons = v), (milk = false), draw()));
    S.buttons([["Try milk", () => ((milk = true), draw())]]);
    S.toggle("Numbers", numbers, (on) => ((numbers = on), draw()));
    n35View(S, [0, 2.7, 0], 10.5);
  },
};

// ---------- floating: a bottle diver ----------
SIMS["bottle-diver"] = {
  title: "The bottle diver",
  run(S) {
    const { T, scene } = S,
      diver = new T.Group(),
      bubble = simShape(T, new T.SphereGeometry(1, 16, 12), 0xffffff, [0, 0.35, 0.3]),
      pads = [-1, 1].map((side) => simShape(T, new T.BoxGeometry(0.5, 1.6, 1.6), 0xe8a24a, [side * 2.6, 2.4, 0])),
      weight = simArrow(S, 0xff5a4a, 0.07),
      push = simArrow(S, 0x4f9cff, 0.07),
      names = ["diver", "air bubble", "weight", "push up"].map((t) => life4Name(S, t, [0, 0, 0]));
    let squeeze = 0,
      shown = 2.7,
      target = 2.7;
    scene.add(
      simShape(T, new T.CylinderGeometry(1.6, 1.6, 3.6, 28), 0x8fc8ff, [0, 2.6, 0], {
        transparent: true,
        opacity: 0.35,
        depthWrite: false,
      }),
      simShape(T, new T.CylinderGeometry(0.55, 0.9, 0.8, 20, 1, true), 0xdff1ff, [0, 4.8, 0], {
        transparent: true,
        opacity: 0.3,
        side: T.DoubleSide,
        depthWrite: false,
      }),
      simShape(T, new T.CylinderGeometry(0.62, 0.62, 0.25, 20), 0xd94a3a, [0, 5.3, 0]),
      diver,
      ...pads,
    );
    // the diver is a small tube, shut at the top, with an air bubble in it and open at the bottom
    diver.add(simShape(T, new T.CylinderGeometry(0.42, 0.42, 1.7, 16), 0xe0564a, [0, 0.85, 0]), bubble);
    life4Name(S, "bottle", [-3.6, 4.7, 0]);
    life4Name(S, "squeeze", [0, 0.4, 0]);
    const air = () => 1 / (1 + 1.2 * squeeze);
    const place = () => {
      const a = air(),
        up = 0.3 + a;
      diver.position.set(0, shown, 0);
      bubble.scale.set(0.28, 0.14 + 0.6 * Math.cbrt(a), 0.28);
      bubble.position.y = 1.55 - bubble.scale.y;
      pads.forEach((p, i) => (p.position.x = (i ? 1 : -1) * (2.6 - 0.9 * squeeze)));
      weight.set(0.9, shown + 0.85, 0, 0, -1.5, 0);
      push.set(-0.9, shown + 0.85 - up * 0.75, 0, 0, up * 1.5, 0);
      [
        [3.5, shown + 1.3],
        [3.5, shown + 0.5],
        [3.5, shown - 0.4],
        [-3.6, shown + 0.4],
      ].forEach(([nx, ny], i) => names[i].position.set(nx, ny, 0));
    };
    const draw = () => {
      target = air() > 0.7 ? 2.7 : 1.15;
      if (S.calm) shown = target;
      place();
      S.say(
        air() > 0.7
          ? "The air bubble is big, so the water pushes the diver up more than it weighs. It floats."
          : "Squeezing pushes the bubble smaller and lets water in. Now the push up is less than the weight, and the diver sinks.",
      );
    };
    S.slider("Squeeze", [0, 1, squeeze, 0.02], "", (v) => ((squeeze = v), draw()));
    S.frame((dt) => {
      if (S.calm || Math.abs(shown - target) < 0.005) return;
      shown += Math.sign(target - shown) * Math.min(Math.abs(target - shown), dt * 3);
      place();
    });
    n35View(S, [0, 2.8, 0], 10.5);
  },
};

// ---------- floating: a submarine fills its tanks ----------
SIMS["sub-tanks"] = {
  title: "A submarine floods its tanks",
  run(S) {
    const { T, scene } = S,
      top = 4.6,
      sub = new T.Group(),
      tanks = [-1.2, 1.2].map((x) => simShape(T, new T.BoxGeometry(1.5, 1, 0.9), 0x2f7fd6, [x, -0.3, 0])),
      weight = simArrow(S, 0xff5a4a, 0.08),
      push = simArrow(S, 0x4f9cff, 0.08),
      names = ["ballast tank", "weight", "push up"].map((t) => life4Name(S, t, [0, 0, 0.8]));
    let fill = 0.5,
      depth = 1.6;
    scene.add(
      simShape(T, new T.BoxGeometry(12, top, 3), 0x2a6fb5, [0, top / 2, -0.8], {
        transparent: true,
        opacity: 0.4,
        depthWrite: false,
      }),
      simShape(T, new T.BoxGeometry(12, 0.3, 3), 0x8a7550, [0, -0.1, -0.8]),
      sub,
    );
    sub.add(
      simAt(
        new T.Mesh(
          new T.SphereGeometry(1, 24, 16),
          new T.MeshStandardMaterial({
            color: 0xc4cad4,
            roughness: 0.4,
            metalness: 0.3,
            transparent: true,
            opacity: 0.6,
          }),
        ),
        0,
        0,
        0,
      ),
      simShape(T, new T.BoxGeometry(1, 0.7, 0.5), 0xaab2be, [0, 1.1, 0]),
      ...tanks,
      ...[-1.2, 1.2].map((x) =>
        simShape(T, new T.BoxGeometry(1.6, 1.1, 0.95), 0xffffff, [x, -0.25, 0], { transparent: true, opacity: 0.2 }),
      ),
    );
    sub.children[0].scale.set(3.2, 1.3, 1.2);
    life4Name(S, "sea floor", [-4.2, 0.6, 0]);
    life4Name(S, "surface", [4.6, top + 0.45, 0]);
    const density = () => 0.88 + 0.24 * fill;
    const place = () => {
      const y = top - 0.5 - depth;
      sub.position.set(0, y, 0);
      tanks.forEach((t) => {
        t.scale.y = Math.max(0.05, fill);
        t.position.y = -0.8 + fill / 2;
      });
      const rho = density(),
        surfaced = depth < 0.01 && rho < 1,
        up = surfaced ? 1.6 * rho : 1.6;
      weight.set(3.6, y + 0.8, 0, 0, -1.6 * rho, 0);
      push.set(-3.6, y - 0.8, 0, 0, up, 0);
      names[0].position.set(0, y - 1.9, 0.8);
      names[1].position.set(3.6, y + 0.8 - 1.6 * rho - 0.5, 0);
      names[2].position.set(-3.6, y - 0.8 + up + 0.5, 0);
    };
    const settle = (secs) => {
      const rho = density();
      if (Math.abs(rho - 1) > 0.004) depth = simClamp(depth + (rho - 1) * 8 * secs, 0, 3.4);
    };
    const draw = () => {
      const rho = density();
      if (S.calm) settle(50);
      place();
      S.say(
        Math.abs(rho - 1) <= 0.004
          ? "Tanks about half full: the submarine weighs the same as the water it pushes aside, so it hangs in the water."
          : rho < 1
            ? "More air in the tanks makes the submarine lighter than the water it pushes aside, so it rises and floats."
            : "More water in the tanks makes the submarine heavier than the water it pushes aside, so it sinks.",
      );
    };
    S.slider("Water in tanks", [0, 1, fill, 0.02], "", (v) => ((fill = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      settle(dt);
      place();
    });
    n35View(S, [0, 2.6, 0], 11);
  },
};
