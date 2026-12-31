/* 3D scenes about stored energy, fields, and how diseases spread (lists: app/content/3d_sims/batch03.md, 04 and 05).
   Engine and the way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, life4Name
   (12-sims-life4.js), n18View, n18Dots and n18Frame (12-sims-next18.js), elfChosen (12-sims-earthlife.js), magPoles
   (12-sims-magnets.js), earthSkin and onEarth (12-sims-seasons.js). Most scenes are drawn flat, facing the child, in a
   space 10 wide and 5 tall. */

// a row of buttons of which one is chosen: pick(i) is called when the child chooses another
const n24Chips = (S, names, start, pick) => {
  const chips = S.buttons(names.map((name, i) => [name, () => (elfChosen(chips, i), pick(i))]));
  elfChosen(chips, start);
  return chips;
};
// a rod that can be laid between two points again and again: gives lay([x, y, z], [x, y, z])
const n24Rod = (S, color, r) => {
  const { T } = S,
    rod = new T.Mesh(new T.CylinderGeometry(r, r, 1, 10), simMat(T, color, 0.6));
  S.scene.add(rod);
  return (a, b) => simLay(T, rod, new T.Vector3(...a), new T.Vector3(...b));
};
// a plain person standing on the floor at `x`, about 2.7 tall, without a face: gives the group
const n24Person = (S, x, floor, color) => {
  const { T } = S,
    g = new T.Group();
  g.add(
    simShape(T, new T.CapsuleGeometry(0.42, 1.1, 6, 16), color, [0, 1.05, 0]),
    simShape(T, new T.SphereGeometry(0.42, 20, 14), 0xc98a5e, [0, 2.4, 0]),
  );
  g.position.set(x, floor, 0);
  S.scene.add(g);
  return g;
};

/* ---------- stored energy ---------- */
const N24_JAR_TURN = 25; // centimetres the jar rolls for one turn (a jar 8 cm across)
const N24_JAR_BACK = 0.7; // the share of the way the jar comes back in this model; the rest spreads out as heat
SIMS["roll-back-jar"] = {
  title: "The roll-back jar",
  run(S) {
    const { T, scene } = S,
      CM = 0.08,
      FLOOR = -2.1,
      R = 4 * CM,
      START = 4.1,
      jar = new T.Group(),
      band = n18Dots(S, 0xf2b84b, 0.06, 80),
      jarTag = life4Name(S, "Jar", [0, 0, 0.3], 0.55),
      farTag = life4Name(S, "Rolled back: 000 cm", [-2.9, 0.2, 0.3], 0.55),
      steel = simMat(T, 0x9aa7b8, 0.4, { metalness: 0.5 });
    let turns = 2,
      roll = 0,
      waited = false,
      running = false,
      time = null;
    // the rolling jar, seen end on: a ring with spokes, so that its turning shows
    jar.add(
      new T.Mesh(new T.TorusGeometry(R, 0.05, 10, 32), simMat(T, 0xbfe3ff, 0.3)),
      simRod(T, [-R, 0, 0], [R, 0, 0], 0.03, steel),
      simRod(T, [0, -R, 0], [0, R, 0], 0.03, steel),
    );
    scene.add(
      jar,
      simShape(T, new T.BoxGeometry(9.6, 0.1, 1.2), 0x6b4a2f, [0, FLOOR - 0.05, 0]),
      simRod(T, [START, FLOOR, 0.5], [START, FLOOR + 0.5, 0.5], 0.03, steel),
      // the same jar cut open, far bigger, seen from the side
      simShape(T, new T.CylinderGeometry(0.75, 0.75, 5, 32).rotateZ(Math.PI / 2), 0xbfe3ff, [1.2, 1.45, 0], {
        transparent: true,
        opacity: 0.2,
        depthWrite: false,
      }),
      simShape(T, new T.BoxGeometry(0.5, 0.55, 0.3), 0x8a93a3, [1.2, 1.0, 0]),
    );
    life4Name(S, "Inside the jar", [-3.3, 1.45, 0.3], 0.55);
    life4Name(S, "Rubber band", [1.2, 2.5, 0.3], 0.55);
    life4Name(S, "Weight", [2.4, 0.95, 0.3], 0.55);
    life4Name(S, "Start", [START, FLOOR - 0.38, 0.3], 0.45);
    [50, 100].forEach((cm) => {
      scene.add(simRod(T, [START - cm * CM, FLOOR, 0.5], [START - cm * CM, FLOOR + 0.3, 0.5], 0.03, steel));
      life4Name(S, `${cm} cm`, [START - cm * CM, FLOOR - 0.38, 0.3], 0.45);
    });
    n18View(S);
    const draw = () => {
      const k = simEase(roll, 0, 1),
        back = turns * N24_JAR_TURN * N24_JAR_BACK,
        twists = turns * (1 - k),
        x = START - back * k * CM;
      jar.position.set(x, FLOOR + R + 0.05, 0);
      jar.rotation.z = turns * k * 2 * Math.PI;
      jarTag.position.set(x, FLOOR + 2 * R + 0.45, 0.3);
      // two strands of the band, wound round each other once for each turn
      band.put(
        Array.from({ length: 80 }, (_, i) => {
          const u = (i >> 1) / 39,
            side = i % 2 ? 1 : -1,
            a = Math.PI * 2 * twists * u;
          return [-1.2 + 4.8 * u, 1.45 + side * 0.13 * Math.cos(a), side * 0.13 * Math.sin(a)];
        }),
      );
      farTag.userData.set(`Rolled back: ${Math.round(back * k)} cm`);
      farTag.visible = roll > 0;
      S.say(
        !turns
          ? "No turns: the band is not twisted, so no energy waits in it and the jar stays put."
          : roll <= 0
            ? waited
              ? `Held still for a minute, the band stays twisted ${turns} turns. The energy waits in the twist until you let go.`
              : `Rolling the jar away twisted the band ${turns} turns, because the weight stays down. Energy waits in the twist: press Let go.`
            : `The band untwists and rolls the jar back about ${Math.round(back)} cm. More turns store more energy. A model: your jar will differ.`,
      );
    };
    S.slider("Turns", [0, 4, turns, 0.5], "", (v) => ((turns = v), draw()));
    time = S.slider("Roll back", [0, 1, 0, 0.02], "", (v) => ((roll = v), draw()));
    S.toggle("Wait 1 minute", false, (on) => ((waited = on), draw()));
    S.buttons([["Let go", () => (S.calm ? time.set(1) : ((running = true), time.set(0)))]]);
    S.frame((dt) => {
      if (!running) return;
      time.set(Math.min(1, roll + dt * 0.4));
      if (roll >= 1) running = false;
    });
  },
};

const N24_HOLES = [27, 15, 3]; // how high each hole is above the bottle's base, in centimetres
SIMS["three-hole-bottle"] = {
  title: "Three holes in a bottle",
  run(S) {
    const { T, scene } = S,
      CM = 0.085,
      FLOOR = -2.3,
      STAND = 20,
      BX = -2.2,
      BASE = FLOOR + STAND * CM,
      water = simShape(T, new T.CylinderGeometry(0.64, 0.64, 1, 32), 0x3b8fd6, [BX, 0, 0], {
        transparent: true,
        opacity: 0.8,
      }),
      jets = n18Dots(S, 0x8fd3ff, 0.065, 90),
      levelTag = life4Name(S, "Water: 30 cm", [BX, BASE + 36 * CM, 0.3], 0.55),
      speedTags = N24_HOLES.map((h) => life4Name(S, "0.0 m/s", [BX + 1.75, BASE + h * CM + 0.32, 0.3], 0.48));
    let level = 30,
      speeds = false,
      flow = 0;
    scene.add(
      water,
      simShape(T, new T.CylinderGeometry(0.7, 0.7, 32 * CM, 32), 0xdff3ff, [BX, BASE + 16 * CM, 0], {
        transparent: true,
        opacity: 0.22,
        depthWrite: false,
      }),
      simShape(T, new T.BoxGeometry(1.7, STAND * CM, 1.2), 0x8a5a2b, [BX, FLOOR + (STAND * CM) / 2, 0]),
      simShape(T, new T.BoxGeometry(9.6, 0.1, 1.6), 0x4a5568, [0, FLOOR - 0.05, 0]),
    );
    ["Top hole", "Middle hole", "Low hole"].forEach((name, i) =>
      life4Name(S, name, [BX - 1.85, BASE + N24_HOLES[i] * CM, 0.3], 0.5),
    );
    life4Name(S, "Stand", [BX, FLOOR + 0.8, 0.7], 0.5);
    n18View(S);
    const draw = () => {
      const pts = [],
        reach = [];
      water.scale.y = level * CM;
      water.position.y = BASE + (level * CM) / 2;
      levelTag.userData.set(`Water: ${level} cm`);
      N24_HOLES.forEach((h, i) => {
        // water leaves a hole as fast as if it had fallen from the water's top to the hole, then falls as a thrown thing
        const deep = level - h,
          speed = deep > 0 ? Math.sqrt(2 * 981 * deep) : 0,
          fall = Math.sqrt((2 * (h + STAND)) / 981);
        reach.push(speed * fall);
        speedTags[i].visible = speeds && deep > 0;
        speedTags[i].userData.set(`${(speed / 100).toFixed(1)} m/s`);
        if (deep <= 0) return;
        for (let j = 0; j < 30; j++) {
          const t = (((j + flow) % 30) / 30) * fall;
          pts.push([BX + 0.7 + speed * t * CM, BASE + (h - 490.5 * t * t) * CM, 0]);
        }
      });
      jets.put(pts);
      S.say(
        level <= N24_HOLES[2]
          ? "The water is below every hole, so nothing flows. Slide the water level up."
          : level <= N24_HOLES[0]
            ? `Water ${level} cm deep: the top hole is dry. The low hole still has the most water above it, so its jet is the fastest.`
            : `The low hole has the most water above it, so its jet shoots out fastest (${Math.round(reach[2])} cm far). A tank on the roof pushes tap water the same way.`,
      );
    };
    S.slider("Water level", [0, 30, level, 1], " cm", (v) => ((level = v), draw()));
    S.toggle("Speeds", false, (on) => ((speeds = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      flow = (flow + dt * 12) % 30;
      draw();
    });
  },
};

// the hills of the marble scene: how high the ground is at `x`. A deep valley on the left, a broad hill in the middle,
// and a small dip high on the right, behind a little hill of its own
const n24Hill = (x) =>
  0.9 - 2.4 * Math.exp(-(((x + 2.5) / 1.4) ** 2)) - 0.55 * Math.exp(-(((x - 2.3) / 0.75) ** 2)) + 0.0045 * x ** 4;
const n24Slope = (x) => (n24Hill(x + 0.001) - n24Hill(x - 0.001)) / 0.002;
// where a marble let go at `x` with a push comes to rest, and each place on the way (a step is 1/120 of a second)
const n24Roll = (x, v) => {
  const way = [x];
  for (let i = 0; i < 6000; i++) {
    const s = n24Slope(x);
    v += ((-5 * s) / (1 + s * s) - 0.6 * v) / 120;
    x += v / 120;
    way.push(x);
    if (Math.abs(v) < 0.01 && Math.abs(s) < 0.02) break;
  }
  return way;
};
SIMS["marble-hills"] = {
  title: "Marble on the hills",
  run(S) {
    const { T, scene } = S,
      N = 90,
      R = 0.2,
      ground = new T.Mesh(
        new T.PlaneGeometry(9, 1, N, 1),
        new T.MeshBasicMaterial({ color: 0x2f6b4f, side: T.DoubleSide }),
      ),
      pos = ground.geometry.attributes.position,
      marble = simShape(T, new T.SphereGeometry(R, 24, 16), 0xf2c94c, [0, 0, 0.1]),
      rest = new T.Mesh(new T.TorusGeometry(R * 1.3, 0.03, 8, 28), new T.MeshBasicMaterial({ color: 0xffffff })),
      restTag = life4Name(S, "Rests here", [0, 0, 0.4], 0.5),
      push = simArrow(S, 0xff8a65, 0.06),
      pushTag = life4Name(S, "Push", [0, 0, 0.4], 0.5),
      // the bottoms and tops of the ground, found by walking along it
      turns = [];
    for (let x = -4.4; x < 4.4; x += 0.01) if (n24Slope(x) * n24Slope(x + 0.01) <= 0) turns.push(x);
    const [valley, hilltop, dip] = turns;
    for (let i = 0; i <= N; i++) {
      pos.setY(i, n24Hill(-4.5 + (9 * i) / N));
      pos.setY(N + 1 + i, -2.7);
    }
    ground.frustumCulled = false;
    scene.add(ground, marble, rest);
    life4Name(S, "Deep valley", [valley, n24Hill(valley) - 0.45, 0.3], 0.52);
    life4Name(S, "Hilltop", [hilltop, n24Hill(hilltop) - 0.45, 0.3], 0.52);
    life4Name(S, "Small dip", [dip + 0.3, n24Hill(dip) - 0.45, 0.3], 0.52);
    life4Name(S, "Higher = more stored", [-0.6, 2.35, 0.3], 0.5);
    n18View(S);
    let place = dip,
      shove = 0,
      way = [place],
      step = 0,
      running = false;
    const put = (x) => {
      const s = n24Slope(x),
        n = Math.hypot(s, 1);
      marble.position.set(x - (s / n) * R, n24Hill(x) + R / n, 0.1);
    };
    const draw = () => {
      const end = way[way.length - 1],
        done = step >= way.length - 1 && way.length > 1,
        near = (a) => Math.abs(end - a) < 0.25;
      put(way[Math.min(step, way.length - 1)]);
      rest.visible = restTag.visible = done;
      rest.position.set(end, n24Hill(end) + R, 0.1);
      restTag.position.set(end, n24Hill(end) + 0.85, 0.4);
      push.set(place, n24Hill(place) + R, 0.4, way.length > 1 ? 0 : shove * 0.3, 0, 0);
      pushTag.visible = way.length === 1 && shove !== 0;
      pushTag.position.set(place + shove * 0.15, n24Hill(place) + 0.75, 0.4);
      S.say(
        !done
          ? "The height of the ground stands for stored energy. Choose a place and a push, then press Let go: where will the marble rest?"
          : near(hilltop)
            ? "Balanced on the hilltop. The smallest push would send the marble down one side: a tippy place."
            : near(dip)
              ? "The marble settles in the small dip: steady for now, though a much lower valley waits beyond the little hill."
              : place > hilltop
                ? "The push lifted the marble over the little hill, and far more energy came out on the long roll down. Such a small push is called a trigger."
                : "The marble rolls to and fro, loses a little energy to rubbing each time, and rests on the valley floor: the steadiest place.",
      );
    };
    const reset = () => ((way = [place]), (step = 0), (running = false), draw());
    S.slider("Place", [-4, 4, +dip.toFixed(1), 0.1], "", (v) => ((place = v), reset()));
    S.slider("Push", [-4, 4, 0, 0.5], "", (v) => ((shove = v), reset()));
    S.buttons([
      [
        "Let go",
        () => {
          way = n24Roll(place, shove);
          if (way.length === 1) way.push(place);
          step = S.calm ? way.length - 1 : 0;
          running = !S.calm;
          draw();
        },
      ],
    ]);
    S.frame((dt) => {
      if (!running) return;
      step = Math.min(way.length - 1, step + Math.round(dt * 360));
      if (step >= way.length - 1) running = false;
      draw();
    });
  },
};

SIMS["nail-pendulum"] = {
  title: "The nail pendulum",
  run(S) {
    const { T, scene } = S,
      CM = 0.068,
      PX = -0.3,
      PY = 2.3,
      L = 50 * CM,
      upper = n24Rod(S, 0xf2f2f2, 0.025),
      lower = n24Rod(S, 0xf2f2f2, 0.025),
      level = n24Rod(S, 0x8fd3ff, 0.02),
      bob = simShape(T, new T.SphereGeometry(0.24, 24, 16), 0xe0b040, [0, 0, 0]),
      ghost = simShape(T, new T.SphereGeometry(0.24, 24, 16), 0xe0b040, [0, 0, 0], {
        transparent: true,
        opacity: 0.35,
      }),
      nail = simShape(T, new T.CylinderGeometry(0.08, 0.08, 0.9, 12).rotateX(Math.PI / 2), 0xc0c6d0, [PX, 0, 0]),
      nailTag = life4Name(S, "Nail", [0, 0, 0.3], 0.52),
      bobTag = life4Name(S, "Bob", [0, 0, 0.3], 0.52),
      ghostTag = life4Name(S, "Climbs to here", [0, 0, 0.3], 0.52),
      levelTag = life4Name(S, "Start height", [0, 0, 0.3], 0.5);
    let angle = 35,
      down = 25,
      swing = 0,
      run = 0,
      running = false,
      time = null;
    scene.add(bob, ghost, nail, simShape(T, new T.BoxGeometry(3, 0.16, 0.6), 0x8a5a2b, [PX, PY + 0.08, 0]));
    life4Name(S, "Thread", [PX - 0.75, PY - 0.7, 0.3], 0.5);
    n18View(S);
    const draw = () => {
      const a0 = (angle * Math.PI) / 180,
        high = L * (1 - Math.cos(a0)), // how far above its lowest point the bob starts
        ny = PY - down * CM,
        short = L - down * CM,
        far = Math.acos(1 - high / short), // the angle that brings the bob back to its start height
        at = (p) => {
          if (p <= 0.5) {
            const a = a0 * Math.cos(Math.PI * p);
            return [PX - L * Math.sin(a), PY - L * Math.cos(a), 0];
          }
          const a = far * Math.sin(Math.PI * (p - 0.5));
          return [PX + short * Math.sin(a), ny - short * Math.cos(a), 0];
        },
        now = at(swing),
        top = at(1),
        bent = down > 0 && swing > 0.5;
      bob.position.set(...now);
      ghost.position.set(...top);
      upper([PX, PY, 0], bent ? [PX, ny, 0] : now);
      lower([PX, ny, 0], bent ? now : [PX, ny, 0]);
      level([-4.4, PY - L + high, -0.2], [4.4, PY - L + high, -0.2]);
      nail.visible = nailTag.visible = down > 0;
      nail.position.y = ny;
      nailTag.position.set(PX + 0.7, ny, 0.3);
      bobTag.position.set(now[0], now[1] - 0.5, 0.3);
      ghostTag.position.set(Math.min(3.2, top[0] + 1.6), top[1] + 0.45, 0.3);
      levelTag.position.set(-3.4, PY - L + high + 0.3, 0.3);
      S.say(
        down > 0
          ? "The nail makes the swing tighter, yet the bob climbs to its start height: only height counts, not the road. A real bob falls a little short."
          : "No nail: the bob climbs to its start height on the far side. The energy stored at the top comes back as height.",
      );
    };
    S.slider("Start angle", [10, 45, angle, 1], "°", (v) => ((angle = v), draw()));
    S.slider("Nail down", [0, 35, down, 1], " cm", (v) => ((down = v), draw()));
    time = S.slider("Swing", [0, 1, 0, 0.01], "", (v) => ((swing = v), draw()));
    S.buttons([["Let go", () => (S.calm ? time.set(1) : ((run = 0), (running = true)))]]);
    S.frame((dt) => {
      if (!running) return;
      run += dt * 0.55;
      time.set(run % 2 < 1 ? run % 2 : 2 - (run % 2));
      if (run >= 4) (running = false), time.set(0);
    });
  },
};

// balls to drop: [name, the share of its height each one bounces back to]. Round figures for a hard floor
const N24_BALLS = [
  ["Rubber", 0.75],
  ["Tennis", 0.55],
  ["Clay", 0.05],
];
SIMS["bounce-heights"] = {
  title: "The bounce ratio",
  run(S) {
    const { T, scene } = S,
      CM = 0.021,
      FLOOR = -2.2,
      R = 0.2,
      path = n18Dots(S, 0xffffff, 0.035, 80),
      peaks = n18Dots(S, 0x9aa7b8, R * 0.8, 6),
      ball = simShape(T, new T.SphereGeometry(R, 24, 16), 0xe5484d, [0, 0, 0.1]),
      dropTag = life4Name(S, "Drop: 000 cm", [0, 0, 0.3], 0.52),
      nowTag = life4Name(S, "Bounce 0: 000 cm", [0, 0, 0.3], 0.52),
      xAt = (i) => -4 + i * 1.55;
    let drop = 120,
      kind = 0,
      count = 2,
      clock = 0;
    scene.add(ball, simShape(T, new T.BoxGeometry(9.6, 0.1, 1.6), 0x4a5568, [0, FLOOR - 0.05, 0]));
    life4Name(S, "Heat and sound", [xAt(0.5) + 0.6, FLOOR - 0.4, 0.3], 0.5);
    n18View(S);
    const high = (i) => drop * N24_BALLS[kind][1] ** i,
      // where the ball is, `f` of the way from the top of one bounce to the top of the next
      where = (i, f) => {
        const a = Math.sqrt(high(i)) / (Math.sqrt(high(i)) + Math.sqrt(high(i + 1))),
          h = f < a ? high(i) * (1 - (f / a) ** 2) : high(i + 1) * (1 - (1 - (f - a) / (1 - a)) ** 2);
        return [xAt(i + f), FLOOR + R + h * CM, 0.1];
      };
    const draw = () => {
      const pct = Math.round(N24_BALLS[kind][1] * 100),
        // the ball runs from the drop to the top of the chosen bounce, waits there, and starts again
        along = count && !S.calm ? Math.min(count, clock * 1.2) : count,
        i = Math.min(4, Math.floor(along));
      path.put(Array.from({ length: 75 }, (_, n) => where(Math.floor(n / 15), (n % 15) / 15)));
      peaks.put(Array.from({ length: 6 }, (_, n) => [xAt(n), FLOOR + R + high(n) * CM, -0.2]));
      ball.position.set(...where(i, along - i));
      dropTag.userData.set(`Drop: ${drop} cm`);
      dropTag.position.set(xAt(0) + 0.5, FLOOR + R + drop * CM + 0.45, 0.3);
      nowTag.userData.set(`Bounce ${count}: ${Math.round(high(count))} cm`);
      nowTag.visible = count > 0;
      nowTag.position.set(xAt(count) + 0.3, Math.max(FLOOR + 1.3, FLOOR + R + high(count) * CM + 0.45), 0.3);
      S.say(
        kind === 2
          ? "Clay hardly bounces: nearly all the stored energy spreads out at once, as heat, sound and a squashed shape."
          : `Each bounce climbs back to about ${pct}% of the height before, from any drop height. The rest of the energy spreads out as heat and sound.`,
      );
    };
    S.slider("Drop height", [40, 200, drop, 10], " cm", (v) => ((drop = v), draw()));
    S.slider("Bounces", [0, 5, count, 1], "", (v) => ((count = v), (clock = 0), draw()));
    n24Chips(
      S,
      N24_BALLS.map((b) => b[0]),
      0,
      (i) => ((kind = i), (clock = 0), draw()),
    );
    S.frame((dt) => {
      if (S.calm || !count) return;
      clock = (clock + dt) % (count / 1.2 + 1.2);
      draw();
    });
  },
};

const N24_FLOOR_RUB = 0.3; // how hard the cloth floor rubs the marble (the share of its weight)
const N24_RAMP_RUB = 0.12; // the same for a rough ramp
SIMS["same-height-roads"] = {
  title: "Same height, two roads",
  run(S) {
    const { T, scene } = S,
      CM = 0.045,
      FOOT = -1.2,
      wood = simMat(T, 0xb07a45, 0.7),
      rows = [
        ["Steep ramp", 12, 0.45],
        ["Long ramp", 70, -2.1],
      ].map(([name, base, floor]) => {
        scene.add(simShape(T, new T.BoxGeometry(5.9, 0.08, 0.9), 0x5a6b8c, [FOOT + 2.95, floor - 0.04, 0]));
        return {
          base,
          floor,
          ramp: n24Rod(S, 0xb07a45, 0.06),
          marble: simShape(T, new T.SphereGeometry(0.16, 20, 14), 0xf2c94c, [0, 0, 0.1]),
          flag: simRod(T, [0, 0, 0], [0, 0.6, 0], 0.03, wood),
          name: life4Name(S, name, [0, 0, 0.3], 0.5),
          stop: life4Name(S, "Stops: 000 cm", [0, 0, 0.3], 0.5),
        };
      });
    let height = 30,
      rough = false,
      roll = 0,
      running = false,
      time = null;
    rows.forEach((r) => scene.add(r.marble, r.flag));
    life4Name(S, "Cloth floor", [3.6, -2.5, 0.3], 0.45);
    n18View(S);
    const draw = () => {
      rows.forEach((r) => {
        // rubbing on a ramp takes the same energy as rubbing along the ramp's shadow on the floor
        const left = Math.max(0, height - (rough ? N24_RAMP_RUB * r.base : 0)),
          far = left / N24_FLOOR_RUB,
          top = [FOOT - r.base * CM, r.floor + height * CM, 0],
          k = Math.min(1, roll / 0.35) ** 2,
          w = simClamp((roll - 0.35) / 0.65),
          x = roll < 0.35 ? simMix(top[0], FOOT, k) : FOOT + far * CM * (1 - (1 - w) ** 2);
        r.ramp(top, [FOOT, r.floor, 0]);
        r.marble.position.set(x, (roll < 0.35 ? simMix(top[1], r.floor, k) : r.floor) + 0.2, 0.1);
        r.flag.position.set(FOOT + far * CM, r.floor, -0.3);
        r.name.position.set(Math.max(-3.6, top[0] - 0.2), r.floor + height * CM + 0.5, 0.3);
        r.stop.userData.set(`Stops: ${Math.round(far)} cm`);
        r.stop.position.set(Math.min(3.4, FOOT + far * CM + 0.4), r.floor + 0.95, 0.3);
      });
      S.say(
        rough
          ? "On rough ramps the long road rubs for longer, so more of the stored energy turns to heat on the way down. Rubbing never gives energy back."
          : `Both marbles start ${height} cm high, so they hold the same stored energy and roll equally far. On a smooth ramp only the height counts, not the road.`,
      );
    };
    S.slider("Start height", [10, 30, height, 1], " cm", (v) => ((height = v), draw()));
    time = S.slider("Roll", [0, 1, 0, 0.02], "", (v) => ((roll = v), draw()));
    S.toggle("Rough ramps", false, (on) => ((rough = on), draw()));
    S.buttons([["Let go", () => (S.calm ? time.set(1) : ((running = true), time.set(0)))]]);
    S.frame((dt) => {
      if (!running) return;
      time.set(Math.min(1, roll + dt * 0.35));
      if (roll >= 1) running = false;
    });
  },
};

/* ---------- fields ---------- */
const N24_CLIP_HOLD = 3; // the widest gap, in centimetres, across which this magnet holds this clip up
SIMS["clip-on-leash"] = {
  title: "A clip on a leash",
  run(S) {
    const { T, scene } = S,
      CM = 0.4,
      TABLE = -2.2,
      TOP = TABLE + 1.3, // the top of the clip when the magnet holds it up
      magnet = new T.Group(),
      thread = n24Rod(S, 0xf2f2f2, 0.02),
      clip = simShape(T, new T.CapsuleGeometry(0.07, 0.3, 4, 10), 0xc0c6d0, [0, 0, 0], { metalness: 0.6 }),
      card = simShape(T, new T.BoxGeometry(1.9, 0.04, 1), 0xfff6d8, [0, 0, 0]),
      plate = simShape(T, new T.BoxGeometry(1.9, 0.1, 1), 0x7d8794, [0, 0, 0], { metalness: 0.7 }),
      pull = simArrow(S, 0xff5a4a, 0.06),
      weight = simArrow(S, 0xffffff, 0.06),
      pullTag = life4Name(S, "Pull", [0, 0, 0.3], 0.52),
      weightTag = life4Name(S, "Weight", [0, 0, 0.3], 0.52),
      gapTag = life4Name(S, "Gap: 0.0 cm", [0, 0, 0.3], 0.52),
      magTag = life4Name(S, "Magnet", [0, 0, 0.3], 0.52),
      inTag = life4Name(S, "Steel plate", [0, 0, 0.3], 0.5),
      mapTag = life4Name(S, "Arrows: field map", [-3, 2.45, 0.3], 0.5),
      spots = [-3.7, -2.7, -1.7, 1.7, 2.7, 3.7].flatMap((x) => [-1.3, -0.3, 0.7, 1.7].map((y) => [x, y])),
      arrows = spots.map(() => simArrow(S, 0xffd166, 0.045));
    let gap = 2,
      thing = 0,
      map = false;
    magnet.add(
      simShape(T, new T.BoxGeometry(0.8, 0.5, 0.6), 0xd9363e, [0, 0.25, 0]),
      simShape(T, new T.BoxGeometry(0.8, 0.5, 0.6), 0x2f6fd0, [0, 0.75, 0]),
    );
    scene.add(magnet, clip, card, plate, simShape(T, new T.BoxGeometry(9.6, 0.12, 2), 0x8a5a2b, [0, TABLE - 0.06, 0]));
    life4Name(S, "Thread", [-0.9, TABLE + 0.25, 0.3], 0.5);
    n18View(S);
    const draw = () => {
      // the pull on the clip against its weight: it falls away fast as the gap grows (a round model)
      const ratio = (thing === 2 ? 0.1 : 1) * (N24_CLIP_HOLD / gap) ** 3,
        held = ratio >= 1,
        bottom = TOP + gap * CM,
        cx = held ? 0 : 1.15,
        cy = held ? TOP - 0.2 : TABLE + 0.08,
        long = simClamp(0.45 * ratio, 0.12, 1.5),
        field = magPoles([
          [0, bottom + 0.1, 0, 1],
          [0, bottom + 0.9, 0, -1],
        ]);
      magnet.position.y = bottom;
      thread([0, TABLE, 0], held ? [0, TOP - 0.4, 0] : [0.9, TABLE + 0.06, 0]);
      clip.position.set(cx, cy, 0);
      clip.rotation.z = held ? 0 : Math.PI / 2;
      card.visible = thing === 1;
      plate.visible = thing === 2;
      card.position.y = plate.position.y = TOP + (gap * CM) / 2;
      inTag.visible = thing > 0;
      inTag.userData.set(thing === 1 ? "Paper" : "Steel plate");
      inTag.position.set(1.9, TOP + (gap * CM) / 2, 0.3);
      pull.set(cx + 0.3, cy, 0.2, 0, long, 0);
      weight.set(cx - 0.3, cy, 0.2, 0, -0.45, 0);
      pullTag.position.set(cx + 0.95, cy + 0.1, 0.3);
      weightTag.position.set(held ? -1.15 : cx - 0.3, held ? cy + 0.05 : cy - 0.75, 0.3);
      gapTag.userData.set(`Gap: ${gap} cm`);
      gapTag.position.set(-1.5, bottom + 0.2, 0.3);
      magTag.position.set(1.35, bottom + 0.75, 0.3);
      mapTag.visible = map;
      spots.forEach(([x, y], i) => {
        const [bx, by] = field(x, y, 0),
          m = Math.hypot(bx, by),
          len = map ? 0.32 + 0.5 * simClamp(Math.sqrt(m)) : 0;
        arrows[i].set(x - (bx / m) * len * 0.5, y - (by / m) * len * 0.5, 0, (bx / m) * len, (by / m) * len, 0);
      });
      S.say(
        map
          ? "The arrows are our drawing of the field: which way a tiny compass would point at each spot, longer where the field is stronger."
          : thing === 2
            ? "The steel plate leads much of the field away into itself, so less reaches the clip."
            : held
              ? `Across a ${gap} cm gap, with nothing touching, the magnet's pull beats the clip's weight${thing ? ", and paper does not stop it" : ""}. Widen the gap: when does the clip fall?`
              : `At ${gap} cm the pull is weaker than the clip's weight, so the clip lies down. The pull fades fast with distance.`,
      );
    };
    S.slider("Gap", [0.5, 6, gap, 0.5], " cm", (v) => ((gap = v), draw()));
    n24Chips(S, ["Air", "Paper", "Steel"], 0, (i) => ((thing = i), draw()));
    S.toggle("Field arrows", false, (on) => ((map = on), draw()));
  },
};

// where the north magnetic pole (the spot where a free needle points straight down) has been: [year, degrees north,
// degrees east]. From the world magnetic model's published table, rounded
const N24_POLE = [
  [1900, 70.5, -96.2],
  [1910, 70.8, -96.7],
  [1920, 71.3, -97.4],
  [1930, 72.3, -98.7],
  [1940, 73.3, -99.9],
  [1950, 74.6, -100.9],
  [1960, 75.3, -101.0],
  [1970, 75.9, -101.0],
  [1980, 76.9, -101.7],
  [1990, 78.1, -103.7],
  [2000, 81.0, -109.6],
  [2010, 85.0, -132.8],
  [2020, 86.5, 162.9],
];
// which way the magnetic pole lay from the Earth's centre in a year (an arrow of length 1)
const n24PoleAt = (T, year) => {
  const i = simClamp(Math.floor((year - 1900) / 10), 0, 11),
    [, lat, lon] = N24_POLE[i],
    [, lat2, lon2] = N24_POLE[i + 1];
  return onEarth(T, lat, lon, 1)
    .lerp(onEarth(T, lat2, lon2, 1), (year - 1900) / 10 - i)
    .normalize();
};
SIMS["wandering-north"] = {
  title: "The magnet pole that wanders",
  run(S) {
    const { T, scene, camera } = S,
      R = 2.6,
      pin = n24Rod(S, 0xff5a4a, 0.04),
      trail = n18Dots(S, 0xffd166, 0.055, 13),
      spinTag = life4Name(S, "Spin pole", [0, 0, 0], 0.36),
      magTag = life4Name(S, "Magnet pole 0000", [0, 0, 0], 0.36),
      oldTag = life4Name(S, "1900", onEarth(T, 66, -94, R + 0.2).toArray(), 0.34),
      lands = [
        ["North America", 38, -100],
        ["Europe", 52, 15],
        ["Greenland", 73, -40],
      ].map(([name, lat, lon]) => ({
        tag: life4Name(S, name, onEarth(T, lat, lon, R + 0.2).toArray(), 0.38),
        up: onEarth(T, lat, lon, 1),
      })),
      aside = onEarth(T, 0, 70, 1),
      left = onEarth(T, 0, 165, 1);
    let year = 1980,
      path = true;
    scene.add(
      new T.Mesh(new T.SphereGeometry(R, 64, 40), new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 })),
      simRod(T, [0, R, 0], [0, R + 0.8, 0], 0.04, simMat(T, 0xffffff)),
    );
    spinTag.position.copy(aside).multiplyScalar(1.1).y = R + 0.95;
    camera.position.copy(onEarth(T, 78, -105, 11));
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    const draw = () => {
      const p = n24PoleAt(T, year),
        before = n24PoleAt(T, year < 1910 ? year + 10 : year - 10),
        km = Math.round(((90 - (Math.asin(p.y) * 180) / Math.PI) * 111.2) / 10) * 10,
        speed = Math.round((p.angleTo(before) * 6371) / 10);
      pin(
        p.clone().multiplyScalar(R).toArray(),
        p
          .clone()
          .multiplyScalar(R + 0.8)
          .toArray(),
      );
      magTag.userData.set(`Magnet pole ${year}`);
      magTag.position
        .copy(p)
        .multiplyScalar(R + 0.5)
        .addScaledVector(left, 1.25);
      trail.put(
        N24_POLE.filter(([y]) => path && y <= year).map(([y]) =>
          n24PoleAt(T, y)
            .multiplyScalar(R + 0.03)
            .toArray(),
        ),
      );
      oldTag.visible = path;
      S.say(
        `In ${year} the magnet pole lay about ${km} km from the spin pole, drifting about ${speed} km a year. Liquid iron churning deep inside the Earth makes the field, so its pole wanders.`,
      );
    };
    S.slider("Year", [1900, 2020, year, 5], "", (v) => ((year = v), draw()));
    S.toggle("Show the path", true, (on) => ((path = on), draw()));
    // names on the far side of the Earth would shine through: show only those facing the child
    S.frame(() => {
      const eye = camera.position.clone().normalize();
      for (const land of lands) land.tag.visible = land.up.dot(eye) > 0.25;
    });
  },
};

// the Earth's magnetic field at one place, in microtesla, as [towards north, up, towards east]: 40 north and 30 down
// make 50 in all. Round figures, close to the field at Delhi
const N24_FIELD = [40, -30, 0];
SIMS["arrow-three-numbers"] = {
  title: "Three numbers of an arrow",
  run(S) {
    const { T, scene } = S,
      phone = new T.Group(),
      MID = new T.Vector3(0, 1.2, 0), // the middle of the phone, from the middle of its bottom edge
      flat = new T.Quaternion().setFromAxisAngle(new T.Vector3(1, 0, 0), -Math.PI / 2),
      B = new T.Vector3(...N24_FIELD),
      axes = [
        ["x", 0xff6b6b, [1, 0, 0]],
        ["y", 0x7bd389, [0, 1, 0]],
        ["z", 0x6fb7ff, [0, 0, 1]],
      ].map(([name, color, dir]) => {
        const arrow = simArrow(S, color, 0.05);
        phone.add(arrow.g);
        arrow.set(MID.x, MID.y, MID.z, dir[0] * 1.5, dir[1] * 1.5, dir[2] * 1.5);
        return { name, dir: new T.Vector3(...dir), tag: life4Name(S, `${name}: 00`, [0, 0, 0], 0.55) };
      }),
      totalTag = life4Name(S, "Total: 50", [3.3, 2.35, 0], 0.55),
      field = simArrow(S, 0xffd166, 0.08),
      north = simArrow(S, 0xffffff, 0.05),
      q = new T.Quaternion(),
      turned = new T.Quaternion(),
      up = new T.Vector3(0, 1, 0),
      across = new T.Vector3(1, 0, 0);
    let turn = 30,
      tilt = 0;
    phone.add(
      simShape(T, new T.BoxGeometry(1.3, 2.4, 0.12), 0x22304f, [0, 1.2, 0]),
      simShape(T, new T.BoxGeometry(1.1, 2.1, 0.02), 0x5fa8ff, [0, 1.2, 0.07]),
    );
    phone.position.set(0.3, -1.25, 1.1);
    scene.add(phone, simShape(T, new T.CylinderGeometry(3.6, 3.6, 0.1, 48), 0x8a5a2b, [0.3, -1.38, 0]));
    field.set(-3.6, 2.2, 0, B.x * 0.048, B.y * 0.048, B.z * 0.048);
    north.set(2.3, -1.25, 2.2, 1.1, 0, 0);
    life4Name(S, "Field arrow: 50", [-2.9, 2.5, 0], 0.55);
    life4Name(S, "North", [2.9, -0.9, 2.2], 0.5);
    life4Name(S, "Phone", [-1.4, -1.0, 2.2], 0.5);
    S.camera.position.set(0, 3.2, 10);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 17;
    life4Lift(S);
    const draw = () => {
      // lying flat, then lifted by its top edge, then turned round on the table
      q.copy(turned.setFromAxisAngle(up, (turn * Math.PI) / 180))
        .multiply(flat)
        .multiply(turned.setFromAxisAngle(across, (tilt * Math.PI) / 180));
      phone.quaternion.copy(q);
      phone.updateMatrixWorld();
      const parts = axes.map((a) => {
        const part = B.dot(a.dir.clone().applyQuaternion(q));
        a.tag.userData.set(`${a.name}: ${Math.round(part)}`);
        a.tag.position.copy(phone.localToWorld(a.dir.clone().multiplyScalar(1.85).add(MID)));
        return part;
      });
      totalTag.userData.set(`Total: ${Math.round(Math.hypot(...parts))}`);
      S.say(
        `The phone reads the one field arrow as three numbers (in microtesla): ${parts.map((p) => Math.round(p)).join(", ")}. Turn or tilt the phone: the three change, but the total stays 50.`,
      );
    };
    S.slider("Turn", [0, 360, turn, 5], "°", (v) => ((turn = v), draw()));
    S.slider("Tilt", [0, 90, tilt, 5], "°", (v) => ((tilt = v), draw()));
  },
};

SIMS["metal-shell"] = {
  title: "A metal shell keeps a field out",
  run(S) {
    const { T, scene } = S,
      R = 1.55,
      CX = 1.3,
      CY = 0.05,
      spots = [],
      charge = simShape(T, new T.SphereGeometry(0.26, 20, 14), 0xe5484d, [0, CY, 0]),
      chargeTag = life4Name(S, "+ charge", [0, 0, 0.3], 0.52),
      shellMat = simMat(T, 0xc0c6d0, 0.35, { metalness: 0.6 }),
      whole = new T.Mesh(new T.TorusGeometry(R, 0.08, 10, 64), shellMat),
      holed = new T.Mesh(new T.TorusGeometry(R, 0.08, 10, 64, Math.PI * 2 - 0.8), shellMat),
      shellTag = life4Name(S, "Metal shell", [CX, CY + R + 0.4, 0.3], 0.52),
      inTag = life4Name(S, "Inside: no field", [CX, CY, 0.3], 0.5),
      minus = n18Dots(S, 0x4f9dff, 0.1, 20),
      plus = n18Dots(S, 0xff7b6b, 0.1, 20),
      minusTag = life4Name(S, "Minus gathers", [CX - 1.5, CY - R - 0.4, 0.3], 0.48),
      plusTag = life4Name(S, "Plus is left", [CX + 1.6, CY - R - 0.4, 0.3], 0.48);
    for (let x = -4.5; x <= 4.51; x += 0.75) for (let y = -2.05; y <= 1.71; y += 0.75) spots.push([x, y]);
    const arrows = spots.map(() => simArrow(S, 0xffd166, 0.032));
    let px = -3.2,
      shell = true,
      hole = false;
    holed.rotation.z = Math.PI + 0.4;
    whole.position.set(CX, CY, 0);
    holed.position.set(CX, CY, 0);
    scene.add(charge, whole, holed);
    life4Name(S, "Arrows: our drawing", [-2.4, 2.5, 0.3], 0.48);
    n18View(S);
    // the push on a tiny + tester from a charge q at (qx, CY)
    const from = (q, qx, x, y) => {
      const dx = x - qx,
        dy = y - CY,
        d3 = Math.hypot(dx, dy) ** 3 + 1e-6;
      return [(q * dx) / d3, (q * dy) / d3];
    };
    const draw = () => {
      const d = CX - px,
        // outside a metal ball with no charge of its own, the field is that of the charge, a smaller opposite charge
        // inside the ball on the line to the charge, and an equal one at the middle (the method of mirror charges)
        fieldAt = (x, y) => {
          const bare = from(1, px, x, y),
            r = Math.hypot(x - CX, y - CY);
          if (!shell) return bare;
          if (r < R) {
            // a rough picture of what a gap lets in: strongest just inside the gap
            const leak = hole ? 0.6 * Math.exp(-Math.hypot(x - (CX - R), y - CY) / 0.8) : 0;
            return [bare[0] * leak, bare[1] * leak];
          }
          const mirror = from(-R / d, CX - (R * R) / d, x, y),
            middle = from(R / d, CX, x, y);
          return [bare[0] + mirror[0] + middle[0], bare[1] + mirror[1] + middle[1]];
        },
        dots = [[], []];
      charge.position.x = px;
      chargeTag.position.set(px, CY + 0.65, 0.3);
      whole.visible = shell && !hole;
      holed.visible = shell && hole;
      shellTag.visible = inTag.visible = minusTag.visible = plusTag.visible = shell;
      inTag.userData.set(hole ? "Some gets in" : "Inside: no field");
      spots.forEach(([x, y], i) => {
        const r = Math.hypot(x - CX, y - CY),
          [ex, ey] = fieldAt(x, y),
          m = Math.hypot(ex, ey),
          hide = Math.hypot(x - px, y - CY) < 0.45 || (shell && Math.abs(r - R) < 0.2) || m < 0.004,
          len = hide ? 0 : simClamp(0.75 * Math.sqrt(m), 0.14, 0.62);
        arrows[i].set(x - (ex / m) * len * 0.5, y - (ey / m) * len * 0.5, 0, (ex / m) * len, (ey / m) * len, 0);
      });
      // the metal's own charges: where the field just outside points into the shell, minus has gathered
      for (let i = 0; shell && i < 20; i++) {
        const a = (i / 20) * Math.PI * 2 + 0.16,
          [ex, ey] = fieldAt(CX + (R + 0.02) * Math.cos(a), CY + (R + 0.02) * Math.sin(a)),
          out = ex * Math.cos(a) + ey * Math.sin(a);
        if (hole && Math.abs(a - Math.PI) < 0.45) continue;
        dots[out < 0 ? 0 : 1].push([
          CX + R * Math.cos(a),
          CY + R * Math.sin(a),
          0.1,
          simClamp(Math.sqrt(Math.abs(out)) * 2.2, 0.35, 1.3),
        ]);
      }
      minus.put(dots[0]);
      plus.put(dots[1]);
      S.say(
        !shell
          ? "The + charge pushes a tiny + tester away at every point; each arrow shows that push there. The arrows are our way of picturing the field."
          : hole
            ? "Through the gap some of the field gets in. A shield must be closed all the way round, like foil wrapped right round a phone."
            : "The charge's field moves the metal's own charges until their field cancels the charge's field inside. Inside a closed metal shell, no arrows are left.",
      );
    };
    S.slider("Charge place", [-4.2, -1.2, px, 0.1], "", (v) => ((px = v), draw()));
    S.toggle("Metal shell", true, (on) => ((shell = on), draw()));
    S.toggle("Gap in shell", false, (on) => ((hole = on), draw()));
  },
};

SIMS["wind-and-warmth"] = {
  title: "Arrows and numbers: two kinds of field",
  run(S) {
    const { T, scene } = S,
      spots = [-2.3, 0.4, 3.1].flatMap((x) => [1.5, 0, -1.5].map((y) => [x, y])),
      posts = spots.map(([x, y]) => ({
        arrow: simArrow(S, 0xffffff, 0.05),
        tag: life4Name(S, "00°", [x - 0.1, y - 0.42, 0.3], 0.52),
      })),
      windTag = life4Name(S, "Arrow: wind", [-0.4, 2.55, 0.3], 0.5),
      warmTag = life4Name(S, "Number: warmth", [2.9, 2.55, 0.3], 0.5);
    let breeze = 6,
      wind = true,
      warm = true;
    n18Frame(S, [0.2, 0], [9.2, 4.4], 0.05, 0x8a93a3);
    scene.add(simShape(T, new T.BoxGeometry(0.16, 1.6, 0.16), 0x8fd3ff, [-4.4, 0, 0]));
    spots.forEach(([x, y]) => scene.add(simShape(T, new T.SphereGeometry(0.09, 12, 8), 0xffd166, [x, y, 0])));
    life4Name(S, "Window", [-3.9, 1.15, 0.3], 0.5);
    n18View(S);
    const draw = () => {
      windTag.visible = wind;
      warmTag.visible = warm;
      spots.forEach(([x, y], i) => {
        // the breeze fans out from the window and weakens; the cooler outside air cools the near side most
        const dx = x + 4.4,
          far = Math.hypot(dx, y),
          long = wind ? (breeze / 10) * (3.3 / far) : 0;
        posts[i].arrow.set(x, y, 0, (dx / far) * long, (y / far) * long, 0);
        posts[i].tag.visible = warm;
        posts[i].tag.userData.set(`${Math.round(31 - breeze * 0.8 * Math.exp(-far / 3.2))}°`);
      });
      S.say(
        !wind && !warm
          ? "Both fields are hidden, yet the wind and the warmth are still there at every point. Switch one back on."
          : !breeze
            ? "No breeze: every arrow has shrunk to nothing and the room is 31° at every point. A field may be the same everywhere."
            : "Wind is a field of arrows: at each point, how hard it blows and which way. Warmth is a field of numbers: one number at each point is enough.",
      );
    };
    S.slider("Breeze", [0, 10, breeze, 1], "", (v) => ((breeze = v), draw()));
    S.toggle("Wind arrows", true, (on) => ((wind = on), draw()));
    S.toggle("Warmth", true, (on) => ((warm = on), draw()));
  },
};

/* ---------- how diseases spread ---------- */
SIMS["sneeze-drops"] = {
  title: "Where a sneeze goes",
  run(S) {
    const { T, scene } = S,
      M = 2.3, // one metre in the scene
      FLOOR = -2.2,
      AX = -4.2,
      MX = AX + 0.45, // the sneezer's mouth
      MY = FLOOR + 2.35,
      rnd = simRandom(7),
      drops = Array.from({ length: 110 }, (_, i) => {
        const d = { big: i < 36, a: (rnd() - 0.5) * 0.7, q: rnd(), w: rnd() * 6.28, land: 99 };
        d.reach = d.big ? 0.9 + rnd() * 2.9 : 1.2 + rnd() * 4.6;
        return d;
      }),
      bigDots = n18Dots(S, 0x8fd3ff, 0.085, 36),
      smallDots = n18Dots(S, 0xfff2a8, 0.045, 74),
      friend = n24Person(S, 0, FLOOR, 0x5b8def),
      arm = n24Rod(S, 0xc98a5e, 0.13),
      mask = simShape(T, new T.BoxGeometry(0.16, 0.36, 0.6), 0xffffff, [MX - 0.02, MY - 0.08, 0]),
      friendTag = life4Name(S, "Near friend: 00", [0, 0, 0.3], 0.52),
      windowTag = life4Name(S, "Window shut", [3.5, 2.55, 0.3], 0.48),
      steel = simMat(T, 0x9aa7b8, 0.5);
    let time = 3,
      far = 2,
      cover = 0,
      breeze = false,
      running = false,
      clock = null;
    // where a drop is `t` seconds after the sneeze. Big drops fly out, slow and fall; tiny specks slow and then hang
    const flight = (d, t) => {
      const g = 1 - Math.exp(-t / (d.big ? 0.45 : 1.1)),
        x = MX + d.reach * g * Math.cos(d.a),
        y = MY + d.reach * g * Math.sin(d.a);
      return d.big
        ? [x, y - 1.1 * t * t, 0]
        : [
            x + 0.1 * t * Math.cos(d.w) + (breeze ? 0.03 * t * t + 0.25 * t : 0),
            y + 0.12 * Math.sin(t * 0.9 + d.w) + 0.04 * t * Math.sin(d.w) + (breeze ? 0.1 * t : 0),
            Math.sin(d.w * 3) * 0.3,
          ];
    };
    for (const d of drops.filter((d) => d.big))
      for (let t = 0; t < 4 && d.land > 90; t += 0.02) if (flight(d, t)[1] < FLOOR + 0.06) d.land = t;
    n24Person(S, AX, FLOOR, 0xe8a23d);
    n18Frame(S, [4.35, 1.5], [0.5, 1.3], 0.04, 0x9aa7b8);
    scene.add(mask, simShape(T, new T.BoxGeometry(9.6, 0.1, 1.6), 0x4a5568, [0, FLOOR - 0.05, 0]));
    [1, 2, 3].forEach((m) => {
      scene.add(simRod(T, [AX + m * M, FLOOR, 0.7], [AX + m * M, FLOOR + 0.25, 0.7], 0.03, steel));
      life4Name(S, `${m} m`, [AX + m * M, FLOOR - 0.36, 0.7], 0.45);
    });
    life4Name(S, "Big drops fall", [-2.2, FLOOR + 0.5, 0.9], 0.5);
    life4Name(S, "Tiny specks float", [-0.4, 2.15, 0.3], 0.5);
    life4Name(S, "A model: not exact", [-3.3, 2.6, 0.3], 0.45);
    n18View(S);
    const draw = () => {
      const fx = AX + far * M,
        caught = (d) => d.q < [0, d.big ? 0.9 : 0.6, d.big ? 0.95 : 0.5][cover],
        spots = [[], []];
      let near = 0;
      friend.position.x = fx;
      mask.visible = cover === 2;
      arm(...(cover === 1 ? [[AX + 0.1, FLOOR + 1.75, 0.3], [MX + 0.12, MY - 0.05, 0.25]] : [[AX, FLOOR + 1.6, 0], [AX, FLOOR + 1.6, 0]])); // prettier-ignore
      for (const d of drops) {
        const p = caught(d)
          ? [MX + 0.1, MY - 0.25 + 0.35 * d.q, Math.sin(d.w) * 0.25]
          : flight(d, Math.min(time, d.land));
        if (p[0] > 4.7 || p[1] > 2.7) continue; // carried out by the fresh air
        if (!caught(d) && Math.hypot(p[0] - fx + 0.2, p[1] - MY) < 0.6) near++;
        spots[d.big ? 0 : 1].push(p);
      }
      bigDots.put(spots[0]);
      smallDots.put(spots[1]);
      friendTag.userData.set(`Near friend: ${near}`);
      friendTag.position.set(Math.min(3.3, fx), FLOOR + 3.25, 0.3);
      windowTag.userData.set(breeze ? "Window open" : "Window shut");
      S.say(
        [
          `The big drops fall to the floor within a metre or two; the tiny specks float on, even to a friend ${far} m away.`,
          "A bent elbow catches most drops at the way out, and keeps them off the hands that touch things.",
          "A mask is a mesh that catches most big drops and many tiny specks as they leave.",
        ][cover] +
          (breeze
            ? " Fresh air from the open window carries floating specks away and thins the rest."
            : cover
              ? ""
              : " Scientists still argue how much each matters."),
      );
    };
    clock = S.slider("Seconds after", [0, 12, time, 0.25], " s", (v) => ((time = v), draw()));
    S.slider("Friend's distance", [0.5, 3.5, far, 0.25], " m", (v) => ((far = v), draw()));
    n24Chips(S, ["Open", "Elbow", "Mask"], 0, (i) => ((cover = i), draw()));
    S.toggle("Open window", false, (on) => ((breeze = on), draw()));
    S.buttons([["Sneeze", () => ((running = !S.calm), clock.set(0))]]);
    S.frame((dt) => {
      if (!running) return;
      clock.set(Math.min(12, time + dt * 1.5));
      if (time >= 12) running = false;
    });
  },
};

// four routes germs take from one body to the next, each as three links, with one way to block each link, and where the
// path across passes: [across, up]
const N24_ROUTES = [
  {
    name: "Air",
    thing: "Drops",
    links: ["A sneeze", "Drops in air", "A breath in"],
    blocks: ["Cover the sneeze", "Open a window", "Wear a mask"],
    mid: [0, 0.75],
    says: "Cold viruses leave in a sneeze, ride on drops in the air, and go in with the next breath.",
  },
  {
    name: "Touch",
    thing: "Tap",
    links: ["A wet hand", "The tap", "Rubbing an eye"],
    blocks: ["Wash with soap", "Wipe the tap", "Hands off face"],
    mid: [0, -0.5],
    says: "Germs leave on a wet hand, wait on the tap, and go in when the next hand rubs an eye.",
  },
  {
    name: "Water",
    thing: "Well",
    links: ["Stools", "Well water", "A drink"],
    blocks: ["Use a toilet", "Cover the well", "Boil the water"],
    mid: [0, -1.0],
    says: "Germs who live in the gut leave in stools, reach the well water, and go in with a drink.",
  },
  {
    name: "Mosquito",
    thing: "Mosquito",
    links: ["Her first bite", "She flies", "Her next bite"],
    blocks: ["A net on the bed", "No still water", "Net and cream"],
    mid: [0, 0.8],
    says: "A mosquito takes blood to make her eggs, and germs ride with her from bite to bite. She is not an enemy.",
  },
];
SIMS["germ-three-links"] = {
  title: "The chain of three links",
  run(S) {
    const { T, scene } = S,
      FLOOR = -2.2,
      FACE = FLOOR + 2.4,
      germs = n18Dots(S, 0xb6e86a, 0.085, 12),
      plate = simShape(T, new T.BoxGeometry(0.14, 1.1, 1.1), 0x7bd389, [0, 0, 0]),
      blockTag = life4Name(S, "Hands off face", [0, 0, 0.3], 0.5),
      endTag = life4Name(S, "Germs get in", [3.5, 1.2, 0.3], 0.5),
      thingTag = life4Name(S, "Mosquito", [0, 0, 0.3], 0.5),
      linkTags = [-3.0, 0, 3.0].map((x) => life4Name(S, "Rubbing an eye", [x, 1.95, 0.3], 0.46)),
      soft = { transparent: true, opacity: 0.25, depthWrite: false },
      stone = simMat(T, 0x9aa7b8, 0.6),
      // what the path crosses, one for each route: a cloud of drops, a tap, a well and a mosquito
      things = [
        [simShape(T, new T.SphereGeometry(0.6, 20, 14), 0xdff3ff, [0, 0.75, 0], soft)],
        [
          simRod(T, [0, FLOOR, 0], [0, -0.5, 0], 0.08, stone),
          simRod(T, [0, -0.6, 0], [0.55, -0.6, 0], 0.07, stone),
          simShape(T, new T.BoxGeometry(0.5, 0.1, 0.16), 0xe5484d, [0, -0.38, 0]),
        ],
        [
          simShape(T, new T.CylinderGeometry(0.75, 0.75, 1.0, 28), 0x8a7a66, [0, FLOOR + 0.5, 0]),
          simShape(T, new T.CylinderGeometry(0.62, 0.62, 0.06, 28), 0x3b8fd6, [0, FLOOR + 1.03, 0]),
        ],
        [
          simShape(T, new T.CapsuleGeometry(0.1, 0.6, 4, 10).rotateZ(Math.PI / 2), 0x5a4a3a, [0, 0.8, 0]),
          simShape(T, new T.SphereGeometry(0.45, 14, 10).scale(1, 0.12, 0.45), 0xffffff, [0.05, 1.0, 0.2], soft),
          simShape(T, new T.SphereGeometry(0.45, 14, 10).scale(1, 0.12, 0.45), 0xffffff, [0.05, 1.0, -0.2], soft),
        ],
      ].map((parts) => {
        const g = new T.Group();
        g.add(...parts);
        scene.add(g);
        return g;
      });
    let route = 0,
      block = 0,
      phase = 0,
      curve = null;
    n24Person(S, -4.2, FLOOR, 0xe8a23d);
    n24Person(S, 4.2, FLOOR, 0x5b8def);
    scene.add(plate, simShape(T, new T.BoxGeometry(9.6, 0.1, 1.6), 0x4a5568, [0, FLOOR - 0.05, 0]));
    ["1 Way out", "2 Across", "3 Way in"].forEach((name, i) => life4Name(S, name, [-3.0 + i * 3.0, 2.5, 0.3], 0.52));
    n18View(S);
    const move = () => {
      const stop = [2, 0.14, 0.5, 0.86][block];
      germs.put(
        Array.from({ length: 12 }, (_, i) => (i / 12 + phase) % 1)
          .filter((u) => u < stop)
          .map((u) => curve.getPoint(u).toArray()),
      );
    };
    const draw = () => {
      const r = N24_ROUTES[route],
        at = block && curve.getPoint([0.14, 0.5, 0.86][block - 1]);
      things.forEach((g, i) => (g.visible = i === route));
      linkTags.forEach((tag, i) => tag.userData.set(r.links[i]));
      thingTag.userData.set(r.thing);
      thingTag.position.set(-1.25, r.mid[1] + 0.45, 0.3);
      plate.visible = blockTag.visible = block > 0;
      if (at) {
        plate.position.copy(at);
        blockTag.userData.set(r.blocks[block - 1]);
        blockTag.position.set(simClamp(at.x, -3, 3), at.y - 0.9, 0.3);
      }
      endTag.userData.set(block ? "Chain broken" : "Germs get in");
      move();
      S.say(
        block
          ? `${r.blocks[block - 1]}: link ${block} is blocked, so the chain breaks and the germs do not reach the next person.`
          : `${r.says} Block any one link to break the chain. Nobody is to blame.`,
      );
    };
    const pick = (i) => {
      route = i;
      curve = new T.CatmullRomCurve3(
        [[-3.75, FACE], N24_ROUTES[i].mid, [3.75, FACE]].map(([x, y]) => new T.Vector3(x, y, 0)),
      );
      draw();
    };
    pick(0);
    S.slider("Block link", [0, 3, block, 1], "", (v) => ((block = v), draw()));
    n24Chips(
      S,
      N24_ROUTES.map((r) => r.name),
      0,
      pick,
    );
    S.frame((dt) => {
      if (S.calm) return;
      phase = (phase + dt * 0.12) % 1;
      move();
    });
  },
};

// what is left of a mark of 64 dots on the first hand after: no wash, a rinse in water, a wash with soap (the mark is an
// oily paste, as in the lesson's experiment; round figures)
const N24_WASHES = [
  ["No wash", 64],
  ["Water", 26],
  ["Soap", 2],
];
SIMS["marked-hand"] = {
  title: "The marked hand",
  run(S) {
    const { T, scene } = S,
      NAMES = ["Hand 1", "Tumbler", "Hand 2", "Door", "Hand 3", "Roti"],
      REACHED = ["hand 1", "the tumbler", "hand 2", "the door", "hand 3", "the roti"],
      xAt = (i) => -4.2 + i * 1.68,
      Y = 0.55,
      rnd = simRandom(23),
      specks = Array.from({ length: 64 }, () => {
        const a = rnd() * 6.28,
          r = Math.sqrt(rnd()) * 0.42;
        return [r * Math.cos(a), r * Math.sin(a) * 1.1];
      }),
      mark = n18Dots(S, 0xff8a1f, 0.05, 64),
      tags = NAMES.map((name, i) => life4Name(S, `${name}: 00`, [xAt(i), i % 2 ? -1.15 : -0.6, 0.3], 0.48)),
      touch = simArrow(S, 0xffffff, 0.05),
      touchTag = life4Name(S, "Touch", [0, 0, 0.3], 0.5),
      skin = simMat(T, 0xc98a5e, 0.7),
      hand = (x) => {
        const g = new T.Group();
        g.add(new T.Mesh(new T.SphereGeometry(0.5, 20, 14).scale(1, 1.05, 0.3), skin));
        [-0.33, -0.11, 0.11, 0.33].forEach((fx, n) =>
          g.add(simAt(new T.Mesh(new T.CapsuleGeometry(0.09, 0.4 + (n % 3 ? 0.1 : 0), 4, 8), skin), fx, 0.7, 0)),
        );
        return simAt(g, x, Y - 0.2, 0);
      };
    let touches = 3,
      wash = 0;
    scene.add(
      hand(xAt(0)),
      hand(xAt(2)),
      hand(xAt(4)),
      simShape(T, new T.CylinderGeometry(0.42, 0.34, 1.1, 24), 0xc0c6d0, [xAt(1), Y, -0.2], { metalness: 0.6 }),
      simShape(T, new T.BoxGeometry(0.9, 1.5, 0.12), 0x8a5a2b, [xAt(3), Y, -0.2]),
      simShape(T, new T.CylinderGeometry(0.55, 0.55, 0.05, 28).rotateX(Math.PI / 2), 0xe2c08a, [xAt(5), Y, -0.1]),
    );
    life4Name(S, "Orange dots: the mark", [0, -1.95, 0.3], 0.5);
    n18View(S);
    const draw = () => {
      // each touch passes on about half of what is there
      const has = NAMES.map((_, i) => (i ? 0 : N24_WASHES[wash][1])),
        pts = [];
      for (let k = 1; k <= touches; k++) {
        has[k] = Math.floor(has[k - 1] / 2);
        has[k - 1] -= has[k];
      }
      let n = 0;
      has.forEach((count, i) => {
        tags[i].userData.set(`${NAMES[i]}: ${count}`);
        for (let c = 0; c < count; c++, n++) pts.push([xAt(i) + specks[n][0], Y + specks[n][1], 0.22]);
      });
      mark.put(pts);
      touch.set(xAt(Math.max(0, touches - 1)) + 0.2, 1.9, 0, touches ? 1.28 : 0, 0, 0);
      touchTag.visible = touches > 0;
      touchTag.position.set(xAt(touches) - 0.84, 2.35, 0.3);
      const last = has.reduce((far, count, i) => (count ? i : far), 0);
      S.say(
        wash === 2
          ? "Soap lifted nearly all the oily mark off the first hand, so there is almost nothing to pass on. Germs travel by touch in the same way."
          : !touches
            ? `${wash ? "Water alone left much of the oily mark on the hand." : "One hand carries a mark of 64 dots."} Slide the touches and watch how far it travels.`
            : `After ${touches} ${touches > 1 ? "touches" : "touch"} the mark has reached ${REACHED[last]}, far from the first hand. Each touch here passes on about half; real touches vary.`,
      );
    };
    S.slider("Touches", [0, 5, touches, 1], "", (v) => ((touches = v), draw()));
    n24Chips(
      S,
      N24_WASHES.map((w) => w[0]),
      0,
      (i) => ((wash = i), draw()),
    );
  },
};

SIMS["dip-or-pour"] = {
  title: "Dip or pour: the drinking water pot",
  run(S) {
    const { T, scene } = S,
      PX = -0.8,
      PY = -0.55,
      rnd = simRandom(31),
      // places for germs inside the water
      spots = Array.from({ length: 60 }, () => {
        const a = rnd() * 6.28,
          r = Math.sqrt(rnd()) * 1.15;
        return [PX + r * Math.cos(a), PY - 0.35 + (rnd() - 0.5) * 1.1 * Math.sqrt(1 - (r / 1.25) ** 2), 0.3];
      }),
      germs = n18Dots(S, 0xb6e86a, 0.075, 60),
      skin = simMat(T, 0xc98a5e, 0.7),
      steel = simMat(T, 0xc0c6d0, 0.4, { metalness: 0.6 }),
      // the three ways to take water out: a tumbler dipped by hand, a long-handled ladle, a tap near the bottom
      ways = [
        [
          simRod(T, [1.4, 2.4, 0], [PX + 0.45, PY + 1.0, 0], 0.14, skin),
          simShape(T, new T.SphereGeometry(0.24, 16, 12), 0xc98a5e, [PX + 0.4, PY + 0.85, 0]),
          simAt(new T.Mesh(new T.CylinderGeometry(0.22, 0.17, 0.45, 20), steel), PX + 0.2, PY + 0.55, 0),
        ],
        [
          simRod(T, [1.9, 2.3, 0], [PX + 0.2, PY + 0.75, 0], 0.045, steel),
          simAt(new T.Mesh(new T.SphereGeometry(0.24, 16, 12, 0, 6.3, 1.57, 1.6), steel), PX + 0.2, PY + 0.7, 0),
          simShape(T, new T.SphereGeometry(0.24, 16, 12), 0xc98a5e, [1.95, 2.35, 0]),
        ],
        [
          simRod(T, [PX + 1.3, PY - 1.0, 0], [PX + 2.0, PY - 1.0, 0], 0.08, steel),
          simRod(T, [PX + 1.95, PY - 1.0, 0], [PX + 1.95, PY - 1.55, 0], 0.045, simMat(T, 0x7cc4ff, 0.3)),
          simAt(new T.Mesh(new T.CylinderGeometry(0.22, 0.17, 0.45, 20), steel), PX + 1.95, PY - 1.6, 0),
        ],
      ].map((parts) => {
        const g = new T.Group();
        g.add(...parts);
        scene.add(g);
        return g;
      }),
      wayTag = life4Name(S, "Hand in the water", [0, 0, 0.3], 0.5),
      countTag = life4Name(S, "Germs added: 00", [-3.4, 2.3, 0.3], 0.52);
    let people = 6,
      way = 0;
    scene.add(
      simShape(T, new T.SphereGeometry(1.7, 40, 28).scale(1, 0.92, 1), 0xb5633a, [PX, PY, 0], {
        transparent: true,
        opacity: 0.38,
        depthWrite: false,
      }),
      simAt(
        new T.Mesh(new T.TorusGeometry(0.75, 0.12, 10, 32).rotateX(Math.PI / 2), simMat(T, 0xb5633a)),
        PX,
        PY + 1.5,
        0,
      ),
      simShape(T, new T.SphereGeometry(1.5, 32, 20, 0, 6.3, 1.25, 1.9).scale(1, 0.9, 1), 0x3b8fd6, [PX, PY, 0], {
        transparent: true,
        opacity: 0.7,
      }),
      simShape(T, new T.BoxGeometry(9.6, 0.1, 2.4), 0x6b4a2f, [0, PY - 1.72, 0]),
    );
    life4Name(S, "Matka", [PX - 2.4, PY + 0.9, 0.3], 0.52);
    life4Name(S, "Drinking water", [PX - 2.7, PY - 0.5, 0.3], 0.5);
    n18View(S);
    const draw = () => {
      const added = way ? 0 : people * 4;
      ways.forEach((g, i) => (g.visible = i === way));
      germs.put(spots.slice(0, added));
      countTag.userData.set(added ? `Germs added: ${added}` : "Germs added: none");
      wayTag.userData.set(["Hand in the water", "Hand stays out", "Tap: nothing goes in"][way]);
      wayTag.position.set(...[[2.6, 1.3, 0.3], [2.4, 1.3, 0.3], [2.7, -0.9, 0.3]][way]); // prettier-ignore
      S.say(
        way
          ? `${people} people took water with ${way === 1 ? "a long-handled ladle" : "the tap"}: no hand touched the water, so nothing was added. The water stays clean for the next person.`
          : `${people} people dipped a tumbler: each time fingers touch the water, and any germs on them stay in for everyone. Germs are drawn huge; real ones are far too small to see.`,
      );
    };
    S.slider("People served", [0, 12, people, 1], "", (v) => ((people = v), draw()));
    n24Chips(S, ["Dip", "Ladle", "Tap"], 0, (i) => ((way = i), draw()));
  },
};

SIMS["mask-mesh"] = {
  title: "A mask is a mesh",
  run(S) {
    const { T, scene } = S,
      LAYERS = [-0.4, 0.4, 1.2],
      FIBRE = 0.07,
      rnd = simRandom(5),
      grey = simMat(T, 0xdfe6ee, 0.8),
      // each layer: fibres seen end on, about half a unit apart
      layers = LAYERS.map((x) => {
        const g = new T.Group(),
          ys = Array.from({ length: 8 }, (_, i) => -2.0 + i * 0.55 + (rnd() - 0.5) * 0.24);
        ys.forEach((y) =>
          g.add(simAt(new T.Mesh(new T.CylinderGeometry(FIBRE, FIBRE, 0.3, 10).rotateX(Math.PI / 2), grey), x, y, 0)),
        );
        scene.add(g);
        return { x, ys, g };
      }),
      // drops of three sizes: 12 big, 16 middling, 20 tiny. `side` decides who slips round the edge of the mask
      drops = Array.from({ length: 48 }, (_, i) => ({
        r: i < 12 ? 0.14 : i < 28 ? 0.07 : 0.035,
        y: -1.9 + rnd() * 3.6,
        side: rnd(),
        u: rnd(),
      })),
      dots = n18Dots(S, 0x8fd3ff, 1, 48),
      bigTag = life4Name(S, "Big drop", [0, 0, 0.3], 0.48),
      tinyTag = life4Name(S, "Tiny speck", [0, 0, 0.3], 0.48),
      caughtTag = life4Name(S, "Caught: 00 of 48", [-2.6, 2.55, 0.3], 0.52),
      edgeTag = life4Name(S, "Gap at the edge", [1.2, 2.6, 0.3], 0.48),
      breath = simArrow(S, 0xffffff, 0.05);
    let count = 2,
      gap = 0,
      phase = 0;
    breath.set(-4.6, -2.45, 0, 1.3, 0, 0);
    life4Name(S, "Breath", [-3.9, -2.1, 0.3], 0.5);
    life4Name(S, "Fibres", [0.4, -2.55, 0.3], 0.5);
    life4Name(S, "Zoomed in a lot", [3.3, -2.55, 0.3], 0.45);
    n18View(S);
    // the layer that stops a drop (or -1): a drop that touches a fibre sticks. A tiny speck jiggles as it goes, so it
    // touches fibres that its size alone would miss
    const stoppedAt = (d) =>
      d.side < gap / 100
        ? -1
        : layers.findIndex(
            (l, n) => n < count && l.ys.some((y) => Math.abs(y - d.y) < FIBRE + d.r + (d.r < 0.05 ? 0.04 : 0)),
          );
    const draw = () => {
      let caught = 0;
      layers.forEach((l, n) => (l.g.visible = n < count));
      edgeTag.visible = gap > 0;
      dots.put(
        drops.map((d, i) => {
          const stop = stoppedAt(d),
            round = d.side < gap / 100,
            u = (d.u + phase) % 1,
            x = stop < 0 ? -4.7 + 9.4 * u : Math.min(-4.7 + 9.4 * u, LAYERS[stop] - FIBRE - d.r),
            // air that slips round the edge climbs over the top of the mask
            y = round ? simMix(d.y, 2.05 + d.side * 0.8, simEase(x, -2.2, -0.8) - simEase(x, 1.6, 3)) : d.y;
          if (stop >= 0) caught++;
          if (i === 0) bigTag.position.set(x, y + 0.42, 0.3);
          if (i === 40) tinyTag.position.set(x, y + 0.36, 0.3);
          return [x, y, 0, d.r];
        }),
      );
      caughtTag.userData.set(`Caught: ${caught} of 48`);
      S.say(
        `${count} ${count > 1 ? "layers" : "layer"} of fibres: a drop that touches a fibre sticks. ${caught} of 48 are caught; the tiny specks slip through most. ` +
          (gap
            ? "Air that slips round a gap at the edge is not filtered at all: the fit matters."
            : "How much masks help a whole town is still argued."),
      );
    };
    S.slider("Layers", [1, 3, count, 1], "", (v) => ((count = v), draw()));
    S.slider("Gap at edge", [0, 40, gap, 5], "%", (v) => ((gap = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      phase = (phase + dt * 0.07) % 1;
      draw();
    });
  },
};
