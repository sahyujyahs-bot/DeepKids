/* 3D scenes about everyday forces, motion, materials and energy for younger children (lists: app/content/3d_sims/
   batch03.md, batch04.md, batch06.md and batch07.md). Engine and the way a scene is written: 12-sim-engine.js. Arrows
   and colours come from the shared file, text panels from mechText (12-sims-mechanics.js). The
   small helpers `ev*` are shared by the scenes in this file. Sizes and numbers in the pictures are drawn for the
   screen, and each scene says so. */
const EV_G = 9.8; // pull of the Earth on each kilogram, in newtons (metres per second squared)
// a floor slab seen from the side: evSlab(S, [width, depth], colour, [x, z]) lies with its top at height 0
const evSlab = (S, [w, d], color, [x, z] = [0, 0]) => {
  const m = new S.T.Mesh(new S.T.BoxGeometry(w, 0.2, d), simMat(S.T, color, 0.8));
  m.position.set(x, -0.1, z);
  m.receiveShadow = true;
  S.scene.add(m);
  return m;
};
// a box with its centre at [x, y, z]
const evBox = (T, [w, h, d], color, [x, y, z], parent) => {
  const m = new T.Mesh(new T.BoxGeometry(w, h, d), simMat(T, color, 0.8));
  m.position.set(x, y, z);
  parent?.add(m);
  return m;
};

SIMS["push-the-box"] = {
  title: "Push the box",
  run(S) {
    const { T, scene, camera } = S,
      rough = 0xc9b38a,
      slick = 0x9fc2d6,
      floor = evSlab(S, [11.4, 3.4], rough, [4.7, 0]),
      box = new T.Group(),
      crate = evBox(T, [0.9, 0.8, 0.9], 0xd9822b, [0, 0.4, 0], box),
      books = [0x2f6fd0, 0x3fa34d, 0xc2453a, 0x8a4fc0].map((c, i) =>
        evBox(T, [0.8, 0.16, 0.7], c, [0, 0.88 + i * 0.16, 0], box),
      ),
      push = simArrow(S, 0xe0412f, 0.09),
      stops = [0, 1].map((i) => {
        const m = new T.Mesh(new T.CylinderGeometry(0.06, 0.06, 1.1, 8), simMat(T, i ? 0xe0412f : 0x8a8f9c, 0.8));
        m.position.y = 0.55;
        m.visible = false;
        scene.add(m);
        return m;
      });
    for (let i = 0; i <= 10; i += 2) {
      evBox(T, [0.05, 0.02, 3.4], 0x6b5a3a, [i, 0.01, 0], scene);
      S.label(String(i), [i, 0.05, 2.1], 0.55);
    }
    S.label("metres", [5, 0.05, 2.7], 0.5);
    const boxName = life4Name(S, "Box", [0, 2.7, 0]),
      bookName = life4Name(S, "Books", [0, 2.7, 0]),
      pushName = life4Name(S, "Red arrow: push", [0, 1.4, 0]),
      stopName = life4Name(S, "Stopped here", [0, 0.35, 1.3]),
      lastName = life4Name(S, "Last time", [0, 0.35, 1.3]),
      floorName = life4Name(S, "Rough floor", [8.5, 0.05, -1.0]);
    crate.castShadow = true;
    box.scale.setScalar(1.3);
    scene.add(box);
    camera.position.set(4.7, 4.2, 11);
    S.orbit.target.set(4.7, 0.5, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 22;
    let strength = 5,
      load = 0,
      slippery = false,
      x = 0,
      v = 0,
      going = false;
    const mass = () => 1 + 0.5 * load,
      slow = () => (slippery ? 1.3 : 2), // how hard the floor rubs back, in metres per second squared
      speedAfter = () => (strength * 0.5) / mass(),
      show = () => {
        box.position.x = x;
        books.forEach((b, i) => (b.visible = i < load));
        push.set(x - 1.9 - strength * 0.1, 0.6, 0, strength * 0.1 + 0.6, 0, 0);
        push.g.visible = pushName.visible = !going;
        boxName.position.x = x;
        bookName.position.x = x + 1.6;
        bookName.position.y = 1.7;
        bookName.visible = load > 0;
        boxName.position.y = load > 0 ? 3.0 : 2.0;
        pushName.position.x = x - 2.4 - strength * 0.05;
        stopName.visible = stops[1].visible;
        stopName.position.x = stops[1].position.x;
        lastName.visible = stops[0].visible;
        lastName.position.x = stops[0].position.x;
        S.say(
          going
            ? "The box slows down. The floor rubs on it and stops it. That rub is a force called friction."
            : `Push ${strength}, books ${load}: it went ${x.toFixed(1)} m. A bigger push goes further; books or a rough floor make it go less far. (Made-up numbers.)`,
        );
      },
      stop = () => {
        going = false;
        stops[1].visible = true;
        stops[1].position.x = x + 0.6;
      },
      go = () => {
        if (stops[1].visible) (stops[0].visible = true), (stops[0].position.x = stops[1].position.x);
        stops[1].visible = false;
        x = 0;
        v = speedAfter();
        going = true;
        if (S.calm) {
          x = Math.min((v * v) / (2 * slow()), 9.8);
          stop();
        }
        show();
      };
    S.frame((dt) => {
      if (!going) return;
      x += v * dt;
      v -= slow() * dt;
      if (v <= 0 || x > 9.8) stop();
      show();
    });
    S.slider("Push", [1, 10, 6, 1], "", (s) => ((strength = s), show()));
    S.slider("Books on it", [0, 4, 0, 1], "", (n) => ((load = n), show()));
    S.toggle("Slippery floor", false, (on) => {
      slippery = on;
      floor.material.color.set(on ? slick : rough);
      floorName.userData.set(on ? "Slippery floor" : "Rough floor");
    });
    S.buttons([
      ["▶ Push!", go],
      [
        "Back",
        () => {
          going = false;
          x = 0;
          stops.forEach((m) => (m.visible = false));
          show();
        },
      ],
    ]);
    life4Lift(S);
    if (!S.calm) go();
    else show();
  },
};

SIMS["table-dips"] = {
  title: "A table pushes because it bends",
  run(S) {
    const { T, scene, camera } = S,
      LEN = 8,
      plank = new T.Mesh(new T.BoxGeometry(LEN, 0.3, 2.4, 32, 1, 1), simMat(T, 0xb5793a, 0.8)),
      flat = Float32Array.from(plank.geometry.attributes.position.array),
      pos = plank.geometry.attributes.position,
      stack = new T.Group(),
      pull = simArrow(S, 0xe0412f, 0.09),
      pushUp = simArrow(S, 0x2f9e57, 0.09),
      // a zoomed-in bit of the table, drawn far below the table and shown in a small second view
      atoms = new T.Group(),
      rows = 4,
      ball = new T.SphereGeometry(0.3, 16, 12),
      atomMat = simMat(T, 0x7cc4ff, 0.5),
      grid = [-0.8, 0, 0.8].map((x) =>
        [...Array(rows)].map(() => {
          const m = new T.Mesh(ball, atomMat);
          m.position.x = x;
          atoms.add(m);
          return m;
        }),
      ),
      springs = grid.flatMap((col) =>
        col.slice(1).map(() => {
          const m = new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 1, 8), simMat(T, 0xffffff, 0.8));
          atoms.add(m);
          return m;
        }),
      ),
      slab = evBox(T, [2.8, 0.3, 1], 0x2f6fd0, [0, 0, 0], atoms),
      zoom = new T.PerspectiveCamera(40, 1, 0.1, 100);
    for (const x of [-3.4, 3.4]) {
      const leg = new T.Mesh(new T.CylinderGeometry(0.2, 0.2, 2, 12), simMat(T, 0x7a5a30, 0.8));
      leg.position.set(x, -1.15, 0);
      scene.add(leg);
    }
    evSlab(S, [14, 4], 0xb8b0a0, [0, 0]).position.y = -2.3;
    scene.add(plank);
    stack.position.x = 0;
    const colours = [0x2f6fd0, 0xc2453a, 0x3fa34d, 0xe0a82e, 0x8a4fc0, 0x16a6b6, 0xd9822b, 0x6b7a8f];
    colours.forEach((c, i) => evBox(T, [1.7, 0.34, 1.2], c, [0, 0.17 + i * 0.34, 0], stack));
    scene.add(stack);
    atoms.position.set(0, -31.8, 0);
    scene.add(atoms);
    zoom.position.set(0, -30, 6.2);
    zoom.lookAt(0, -30, 0);
    S.inset(zoom, "Zoom: atoms and springs", [0.78, 0.7, 0.21]);
    life4Name(S, "Red: Earth pulls", [-3.2, 2.1, 0]);
    life4Name(S, "Green: table pushes", [0.2, -1.5, 0.5]);
    life4Name(S, "Table", [3.4, -1.0, 1.6]);
    life4Name(S, "Table leg", [-4.4, -1.4, 0.6]);
    life4Name(S, "Floor", [4.6, -2.2, 1.6]);
    const bookName = life4Name(S, "Books", [0, 0, 0]);
    camera.position.set(0, 2.2, 11.5);
    S.orbit.target.set(0, -0.5, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    let books = 3,
      thin = false,
      numbers = false;
    const show = () => {
      const dip = 0.06 * books * (thin ? 2.4 : 1);
      for (let i = 0; i < pos.count; i++) {
        const x = flat[i * 3];
        pos.setY(i, flat[i * 3 + 1] - dip * (1 - (x / (LEN / 2)) ** 2));
      }
      pos.needsUpdate = true;
      plank.geometry.computeVertexNormals();
      stack.position.y = 0.15 - dip;
      stack.children.forEach((b, i) => (b.visible = i < books));
      const len = books * 0.3;
      pull.set(-1.5, 0.15 + books * 0.34 - dip, 0, 0, -len, 0);
      pushUp.set(1.5, 0.15 - dip, 0, 0, len, 0);
      const gap = Math.max(0.5, 1.3 - 0.1 * books * (thin ? 1.6 : 1));
      grid.forEach((col, c) =>
        col.forEach((a, r) => {
          a.position.y = (rows - 1 - r) * gap;
          if (r) {
            const sp = springs[c * (rows - 1) + r - 1];
            sp.scale.y = gap - 0.45;
            sp.position.set(a.position.x, a.position.y + gap / 2, 0);
          }
        }),
      );
      slab.position.y = (rows - 1) * gap + 0.65;
      bookName.visible = books > 0;
      bookName.position.set(0, 0.15 - dip + books * 0.34 + 0.55, 0);
      S.say(
        `${books ? `${books} book${books > 1 ? "s" : ""}: ` : ""}The Earth pulls the books down. The table bends a little, like a spring, and pushes back up just as hard. ${thin ? "A thin table bends more. " : ""}${numbers ? `${books} books ≈ ${books} kg: pull ${books * 10} N, push ${books * 10} N. ` : ""}(Bend drawn far too big.)`,
      );
    };
    S.slider("Books", [0, 8, 3, 1], "", (n) => ((books = n), show()));
    S.toggle("Thin table", false, (on) => ((thin = on), show()));
    S.toggle("Numbers", false, (on) => ((numbers = on), show()));
  },
};

// bottles that roll down a slope: how much of a thing must spin as it rolls (1 means all of it, like a thin shell)
const EV_BOTTLES = [
  { name: "Sand", spin: 0.55, fill: 0xe0b24a },
  { name: "Water", spin: 0.11, fill: 0x3a8fe0 }, // drawn as staying still inside; real water is swirled a little by the bottle
  { name: "Empty", spin: 1, fill: null },
];
SIMS["bottle-race"] = {
  title: "The bottle race",
  run(S) {
    const { T, scene, camera } = S,
      R = 0.45,
      LEN = 1.7,
      RUN = 5.5,
      ramp = new T.Group(),
      shellMat = new T.MeshStandardMaterial({ color: 0xdde8f0, transparent: true, opacity: 0.3, roughness: 0.2 }),
      bottles = EV_BOTTLES.map((b, i) => {
        const g = new T.Group(),
          spin = new T.Group(),
          part = (geo, mat) => {
            const m = new T.Mesh(geo, mat);
            m.rotation.x = Math.PI / 2;
            return m;
          },
          shell = part(new T.CylinderGeometry(R, R, LEN, 24), shellMat);
        spin.add(shell);
        evBox(T, [0.5, 0.2, 0.2], 0xc2453a, [0, R + 0.02, 0], spin); // the cap, and a stripe, to see the turning
        evBox(T, [0.1, 0.1, LEN * 0.96], 0x1d2a44, [R * 0.98, 0, 0], spin);
        if (b.fill) {
          const inside = part(new T.CylinderGeometry(R * 0.86, R * 0.86, LEN * 0.9, 24), simMat(T, b.fill, 0.9));
          (i === 0 ? spin : g).add(inside);
        }
        g.add(spin);
        g.position.z = (i - 1) * 2.3;
        ramp.add(g);
        return {
          g,
          spin,
          k: b.spin,
          name: b.name,
          label: life4Name(S, b.name, [0, 0, 0], 0.42),
          s: 0,
          t: 0,
          done: null,
        };
      });
    ramp.add(evBox(T, [8.4, 0.3, 7.2], 0xb5793a, [0, -0.15, 0]), evBox(T, [0.2, 0.5, 7], 0x1d2a44, [-3.3, 0.2, 0]));
    scene.add(ramp);
    const rampTags = [
      [life4Name(S, "Ramp", [0, 0, 0], 0.5), [-3.4, 0.2, 3.9]],
      [life4Name(S, "Red cap: see it turn", [0, 0, 0], 0.5), [0.6, 0.2, 3.9]],
    ];
    camera.position.set(0.5, 11, 11.5);
    S.orbit.target.set(0, 2.0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 24;
    life4Lift(S);
    let angle = 12,
      clock = 0,
      running = false;
    const accel = (b) => (EV_G * Math.sin((angle * Math.PI) / 180)) / (1 + b.k),
      place = () => {
        ramp.rotation.z = (angle * Math.PI) / 180;
        ramp.position.set(0, 2.2, 0);
        for (const b of bottles) {
          b.g.position.x = 3 - b.s;
          b.g.position.y = R;
          b.spin.rotation.z = b.s / R;
          const w = new T.Vector3(b.g.position.x, R + 0.9, b.g.position.z);
          b.label.position.copy(ramp.localToWorld(w));
        }
        for (const [tag, at] of rampTags) tag.position.copy(ramp.localToWorld(new T.Vector3(...at)));
      },
      say = () => {
        const order = bottles.filter((b) => b.done !== null).sort((a, c) => a.done - c.done);
        S.say(
          running
            ? "Watch the red caps. Sand turns with the bottle. The water here stays still inside, so less has to spin."
            : order.length
              ? `Finished: ${order.map((b, i) => `${i + 1} ${b.name} ${b.done.toFixed(1)} s`).join(", ")}. Less spinning means faster rolling. (Water is simplified.)`
              : "A rolling thing spends some of its push on spinning. The less has to spin, the faster it rolls. (Water is simplified: real water swirls a little.)",
        );
      },
      reset = () => {
        clock = 0;
        running = false;
        for (const b of bottles) (b.s = 0), (b.done = null);
        place();
        say();
      },
      release = () => {
        reset();
        for (const b of bottles) b.t = Math.sqrt((2 * RUN) / accel(b));
        if (S.calm) {
          for (const b of bottles) (b.s = RUN), (b.done = b.t);
          place();
        } else running = true;
        say();
      };
    S.frame((dt) => {
      if (!running) return;
      clock += dt;
      for (const b of bottles) {
        b.s = Math.min(RUN, 0.5 * accel(b) * clock * clock);
        if (b.s >= RUN && b.done === null) b.done = b.t;
      }
      running = bottles.some((b) => b.done === null);
      place();
      if (!running) say();
    });
    S.slider("Slope", [5, 25, 12, 1], "°", (a) => ((angle = a), reset()));
    S.buttons([
      ["▶ Release", release],
      ["Back", reset],
    ]);
    if (!S.calm) release();
  },
};

// a simple walker: body, head and two legs that swing; evWalker(T, colour) gives { g, pose(phase) }
const evWalker = (T, color) => {
  const g = new T.Group(),
    legs = [0, 1].map((i) => {
      const hip = new T.Group(),
        leg = evBox(T, [0.14, 0.6, 0.14], 0x333a4d, [0, -0.3, 0], hip);
      leg.castShadow = true;
      hip.position.set(0, 0.62, (i - 0.5) * 0.24);
      g.add(hip);
      return hip;
    });
  evBox(T, [0.26, 0.6, 0.42], color, [0, 0.92, 0], g);
  const head = new T.Mesh(new T.SphereGeometry(0.2, 16, 12), simMat(T, 0xe8b98a, 0.8));
  head.position.y = 1.45;
  g.add(head);
  return {
    g,
    pose(phase) {
      legs[0].rotation.z = Math.sin(phase * Math.PI) * 0.55;
      legs[1].rotation.z = -Math.sin(phase * Math.PI) * 0.55;
    },
  };
};
SIMS["step-race"] = {
  title: "Step race",
  run(S) {
    const { T, scene, camera } = S,
      END = 10,
      lanes = [
        { name: "Red", color: 0xc2453a, z: -1.3, len: 0.5, rate: 2, head: 0 },
        { name: "Blue", color: 0x2f6fd0, z: 1.3, len: 0.6, rate: 2, head: 0 },
      ];
    evSlab(S, [END + 3, 4], 0xc9b38a, [END / 2, 0]);
    evBox(T, [0.1, 0.03, 4], 0xffffff, [0, 0.01, 0], scene);
    evBox(T, [0.2, 0.03, 4], 0x1d2a44, [END, 0.01, 0], scene);
    life4Name(S, "Start line", [0, 0.2, 2.6]);
    life4Name(S, "Finish line", [END, 0.2, 2.6]);
    life4Name(S, "Footprints", [5.5, 0.1, 0]);
    for (const l of lanes) {
      const w = evWalker(T, l.color);
      l.w = w;
      scene.add(w.g);
      l.marks = [...Array(40)].map(() => {
        const m = evBox(T, [0.22, 0.02, 0.1], l.color, [0, 0.015, l.z], scene);
        return m;
      });
      l.tag = life4Name(S, `${l.name}: 0.60 m × 2 = 1.2 m/s`, [0, 2.1, l.z]);
      l.d = 0;
    }
    camera.position.set(END / 2, 8, 9);
    S.orbit.target.set(END / 2, 0.3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    let running = false,
      winner = "";
    const speed = (l) => l.len * l.rate,
      place = () => {
        for (const l of lanes) {
          const x = l.head + l.d;
          l.w.g.position.set(x, 0, l.z);
          l.w.pose(l.d / l.len);
          l.tag.position.set(x, 2.1, l.z);
          l.tag.userData.set(`${l.name}: ${l.len.toFixed(2)} m × ${l.rate} = ${speed(l).toFixed(1)} m/s`);
          l.marks.forEach((m, i) => {
            const mx = l.head + (i + 1) * l.len;
            m.visible = mx < END;
            m.position.x = mx;
            m.rotation.y = i % 2 ? 0.2 : -0.2;
          });
        }
        S.say(
          winner
            ? `${winner} reached the finish first. Speed = step length × steps a second, as shown above each walker.`
            : "Each footprint is one step. Longer steps or more steps a second make a faster walker. Speed = step length × steps a second.",
        );
      },
      reset = () => {
        running = false;
        winner = "";
        for (const l of lanes) l.d = 0;
        place();
      },
      go = () => {
        reset();
        running = true;
        if (S.calm) {
          for (const l of lanes) l.d = Math.max(0, END - l.head);
          const times = lanes.map((l) => (END - l.head) / speed(l));
          winner = times[0] === times[1] ? "Both" : times[0] < times[1] ? "Red" : "Blue";
          running = false;
          place();
        }
      };
    S.frame((dt) => {
      if (!running) return;
      for (const l of lanes) l.d = Math.min(END - l.head, l.d + speed(l) * dt);
      const done = lanes.filter((l) => l.head + l.d >= END);
      if (done.length && !winner) winner = done.length === 2 ? "Both" : done[0].name;
      if (done.length === 2) running = false;
      place();
    });
    S.slider("Blue step length", [0.3, 0.9, 0.6, 0.05], " m", (v) => ((lanes[1].len = v), reset()));
    S.slider("Blue steps a second", [1, 3, 2, 0.5], "", (v) => ((lanes[1].rate = v), reset()));
    S.slider("Red head start", [0, 4, 0, 0.5], " m", (v) => ((lanes[0].head = v), reset()));
    S.buttons([
      ["▶ Go", go],
      ["Back", reset],
    ]);
    if (!S.calm) go();
  },
};

// two kinds of ball for a drop: how stiff they are (k), how much they rub inside as they squash (soft floors add more),
// and whether they spring back (rubber) or stay squashed (dough)
const EV_BALLS = {
  Rubber: { k: 1650, zeta: 0.07, spring: true, color: 0xc2453a },
  Dough: { k: 1200, zeta: 0.3, spring: false, color: 0xe0c28a },
};
SIMS["squash-and-spring"] = {
  title: "Squash and spring",
  run(S) {
    const { T, scene, camera } = S,
      R = 0.5,
      ball = new T.Mesh(new T.SphereGeometry(R, 32, 20), simMat(T, 0xc2453a, 0.6)),
      floor = evSlab(S, [6, 3], 0xb8b0a0),
      mark = evBox(T, [3, 0.03, 0.03], 0xffd23f, [0, 0, -1.2], scene),
      best = evBox(T, [3, 0.03, 0.03], 0x7cc4ff, [0, 0, -1.2], scene);
    ball.castShadow = true;
    scene.add(ball);
    const dropName = life4Name(S, "Yellow: dropped here", [-2, 0, -1.2]),
      bestName = life4Name(S, "Blue: first bounce", [2.2, 0, -1.2]),
      ballName = life4Name(S, "Rubber ball", [1.3, 0, 0]),
      floorName = life4Name(S, "Floor", [2.4, 0.1, 1.2]);
    camera.position.set(0, 3, 7.5);
    S.orbit.target.set(0, 1.9, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    let kind = "Rubber",
      soft = false,
      slow = 0.25,
      height = 3,
      y = height,
      v = 0,
      state = "hover", // hover, fall, rest
      wait = 0,
      squashMax = 0,
      bounce = 0,
      apex = 0,
      held = 0;
    const draw = () => {
      const sy = y < R ? Math.max(y / R, 0.3) : 1;
      ball.position.y = y;
      ball.scale.set(1 / Math.sqrt(sy), sy, 1 / Math.sqrt(sy));
      mark.position.y = height + R;
      dropName.position.y = height + R + 0.4;
      best.visible = bestName.visible = bounce > 0;
      best.position.y = apex + R;
      bestName.position.y = apex + R + 0.4;
      ballName.position.y = y;
      S.say(
        `${
          kind === "Rubber"
            ? `Rubber squashes on the floor, then springs back and pushes the ball up again.${soft ? " A soft floor takes some of the bounce." : ""}`
            : "Dough squashes on the floor and stays squashed, so it does not bounce."
        } Squashed ${Math.round(Math.max(0, 1 - Math.max(y / R, 0.3)) * 100)}%, most ${Math.round(squashMax * 100)}%. (Squash drawn bigger than real.)`,
      );
    };
    const reset = () => {
      y = height;
      v = 0;
      state = "hover";
      wait = 0.8;
      squashMax = 0;
      bounce = 0;
      apex = 0;
      held = 0;
      draw();
    };
    const drop = () => {
      reset();
      state = "fall";
    };
    const step = (h) => {
      const b = EV_BALLS[kind],
        zeta = b.zeta + (soft ? 0.33 : 0),
        c = 2 * zeta * Math.sqrt(b.k);
      let a = -EV_G;
      const d = R - y;
      if (d > 0) {
        if (!b.spring && v >= 0) {
          [state, v, y, held] = ["rest", 0, R - d * 0.85, 0]; // dough stays squashed
          return;
        }
        a += Math.max(0, b.k * d - c * v);
        squashMax = Math.max(squashMax, d / R);
      }
      const before = v;
      v += a * h;
      y += v * h;
      if (before > 0 && v <= 0 && y > R) {
        bounce += 1;
        if (bounce === 1) apex = y;
      }
      if (b.spring && y <= R && Math.abs(v) < 0.4 && bounce > 0) [state, v, y, held] = ["rest", 0, R, 0];
    };
    S.frame((dt) => {
      if (state === "hover") {
        if (!S.calm && (wait -= dt) <= 0) state = "fall";
        return;
      }
      if (state === "rest") {
        if (!S.calm && (held += dt) > 1.6) drop();
        return;
      }
      const sim = dt * slow,
        n = Math.min(Math.ceil(sim / 0.00025), 800);
      for (let i = 0; i < n && state === "fall"; i++) step(sim / n);
      draw();
    });
    const pick = (name) => () => {
      kind = name;
      ballName.userData.set(`${name} ball`);
      ball.material.color.set(EV_BALLS[name].color);
      return S.calm ? reset() : drop(); // a child who asked for less motion taps Drop
    };
    S.slider("Speed", [0.05, 1, 0.25, 0.05], "×", (s) => (slow = s));
    S.slider("Drop height", [1, 4, 3, 0.5], " m", (h) => ((height = h), reset()));
    S.buttons([
      ["Rubber ball", pick("Rubber")],
      ["Dough ball", pick("Dough")],
      ["▶ Drop", drop],
    ]);
    S.toggle(
      "Soft floor",
      false,
      (on) => (
        (soft = on),
        floor.material.color.set(on ? 0x8aa86b : 0xb8b0a0),
        floorName.userData.set(on ? "Soft floor" : "Floor"),
        draw()
      ),
    );
    life4Lift(S);
    reset();
  },
};

// things to try in the gap of a tester: how many ohms they have across the gap (made-up round numbers, a model), and
// how they look. Water is set by the spoons of salt in it.
const EV_STUFF = {
  Spoon: { ohms: 0.05, color: 0xb0b6bf, shape: [1.9, 0.12, 0.35] },
  Ruler: { ohms: 1e12, color: 0xe8c84a, shape: [1.9, 0.06, 0.4] },
  "Pencil lead": { ohms: 15, color: 0x3a3d45, shape: [1.9, 0.14, 0.14] },
  Water: { ohms: 0, color: 0x4a9be0, shape: [1.7, 0.6, 0.8] },
  Nothing: { ohms: 1e12, color: 0, shape: [0, 0, 0] },
};
SIMS["material-tester"] = {
  title: "Two testers: spoon, ruler and salty water",
  run(S) {
    const { T, scene, camera } = S,
      volts = 3,
      // a tester is a cell, two clips with a gap, and a lamp, joined by wire in a loop
      build = (y, kind) => {
        const lamp = new T.Mesh(
            kind === "Bulb" ? new T.SphereGeometry(0.5, 24, 16) : new T.SphereGeometry(0.32, 20, 14),
            new T.MeshStandardMaterial({
              color: kind === "Bulb" ? 0xf2efe0 : 0xe0412f,
              roughness: 0.3,
              emissive: 0x000000,
            }),
          ),
          halo = new T.Mesh(
            new T.SphereGeometry(1, 16, 12),
            new T.MeshBasicMaterial({
              color: kind === "Bulb" ? 0xffe27a : 0xff6a5a,
              transparent: true,
              opacity: 0,
              depthWrite: false,
            }),
          ),
          item = evBox(T, [1, 1, 1], 0xffffff, [0, y - 0.9, 0.15], scene),
          wire = (ax, ay, bx, by) => {
            const w = evBox(
              T,
              [Math.hypot(bx - ax, by - ay) + 0.08, 0.08, 0.08],
              0x303644,
              [(ax + bx) / 2, y + (ay + by) / 2, 0],
              scene,
            );
            w.rotation.z = Math.atan2(by - ay, bx - ax);
          };
        lamp.position.set(3, y, 0);
        halo.position.copy(lamp.position);
        scene.add(lamp, halo);
        evBox(T, [0.9, 1.2, 0.6], 0x8a8f9c, [-3.2, y, 0], scene);
        evBox(T, [0.5, 0.25, 0.4], 0xd9a82e, [-3.2, y + 0.7, 0], scene);
        wire(-3.2, 0.9, 3, 0.9);
        wire(3, 0.9, 3, 0.5);
        wire(3, -0.5, 3, -0.9);
        wire(3, -0.9, 0.85, -0.9);
        wire(-0.85, -0.9, -3.2, -0.9);
        wire(-3.2, -0.9, -3.2, -0.6);
        for (const x of [-0.85, 0.85]) evBox(T, [0.3, 0.4, 0.4], 0xc2453a, [x, y - 0.9, 0], scene);
        life4Name(S, `${kind} tester`, [-2.5, y + 1.55, 0]);
        life4Name(S, "Battery", [-3.2, y + 0.15, 0.5]);
        life4Name(S, kind === "Bulb" ? "Torch bulb" : "LED lamp", [3.0, y + 1.25, 0]);
        life4Name(S, "Wire", [0.8, y + 1.15, 0]);
        life4Name(S, "Clips", [1.2, y - 1.5, 0]);
        const itemName = life4Name(S, "Water", [0, y - 0.15, 0.4]);
        return { lamp, halo, item, kind, y, itemName };
      },
      testers = [build(1.9, "Bulb"), build(-1.5, "LED")];
    camera.position.set(0, 0.8, 13.5);
    S.orbit.target.set(0, 0.5, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 22;
    life4Lift(S);
    let stuff = "Water",
      salt = 6;
    const ohms = () => (stuff === "Water" ? 100000 / (1 + 40 * salt) : EV_STUFF[stuff].ohms),
      // a torch bulb needs a good current; an LED lights with a tiny one (made-up model numbers)
      show = () => {
        const r = ohms(),
          current = [volts / (10 + r), Math.max(0, volts - 2) / (220 + r)],
          light = [Math.min(1, Math.max(0, (current[0] - 0.04) / 0.15)), Math.min(1, current[1] / 0.003) ** 0.7];
        testers.forEach((t, i) => {
          const glow = new T.Color(i ? 0xff3b2a : 0xffd45a).multiplyScalar(light[i]);
          t.lamp.material.emissive.copy(glow);
          t.halo.material.opacity = light[i] * 0.35;
          t.halo.scale.setScalar(0.5 + light[i] * 0.8 + (i ? -0.15 : 0.1));
          const s = EV_STUFF[stuff];
          t.item.visible = stuff !== "Nothing";
          t.item.scale.set(...s.shape);
          t.item.material.color.set(s.color);
          t.item.material.transparent = stuff === "Water";
          t.item.material.opacity = stuff === "Water" ? 0.75 : 1;
        });
        const what =
          stuff === "Water"
            ? salt
              ? `salty water (${salt} spoon${salt > 1 ? "s" : ""})`
              : "plain water"
            : stuff.toLowerCase();
        testers.forEach((t) => {
          t.itemName.visible = stuff !== "Nothing";
          t.itemName.userData.set(stuff === "Water" ? (salt ? "Salty water" : "Plain water") : stuff);
        });
        S.say(
          `In the gap: ${what}. ${
            light[1] < 0.05
              ? "Neither lamp lights. Almost no charge can move through it: it is an insulator."
              : light[0] > 0.5
                ? "Both lamps light. Charge moves through it easily: it is a good conductor."
                : light[0] > 0.05
                  ? "The bulb is dim and the LED is bright. A weaker conductor."
                  : "The LED glows but the bulb stays dark. The LED needs only a tiny current, so it notices a weak conductor. Salty water is one."
          }${numbers ? ` Current: bulb ${(current[0] * 1000).toFixed(1)} mA, LED ${(current[1] * 1000).toFixed(1)} mA.` : ""} Use small cells only, never a wall socket.`,
        );
      };
    let numbers = false;
    S.slider("Salt in water", [0, 10, 6, 1], " spoons", (n) => {
      salt = n;
      stuff = "Water";
      show();
    });
    S.buttons(["Spoon", "Ruler", "Pencil lead"].map((n) => [n, () => ((stuff = n), show())]));
    S.buttons(["Water", "Nothing"].map((n) => [n, () => ((stuff = n), show())]));
    S.toggle("Numbers", false, (on) => ((numbers = on), show()));
  },
};

// a point a fraction u (0 to 1) of the way along a path of points
const evAlong = (T, path, u) => {
  const lens = path.slice(1).map((p, i) => p.distanceTo(path[i])),
    total = lens.reduce((a, b) => a + b, 0);
  let d = (((u % 1) + 1) % 1) * total,
    i = 0;
  while (i < lens.length - 1 && d > lens[i]) d -= lens[i++];
  return new T.Vector3().lerpVectors(path[i], path[i + 1], Math.min(1, d / lens[i]));
};
// a mynah: a small brown bird facing along x, standing on the wire, with its feet at height 0; evBird(T) gives { g, legs(spread) }
const evBird = (T) => {
  const g = new T.Group(),
    brown = simMat(T, 0x6b4a2a, 0.8),
    part = (geo, mat, [x, y, z], [sx, sy, sz] = [1, 1, 1]) => {
      const m = new T.Mesh(geo, mat);
      m.position.set(x, y, z);
      m.scale.set(sx, sy, sz);
      g.add(m);
      return m;
    },
    legMat = simMat(T, 0xe0a82e, 0.8),
    legs = [1, -1].map(() => part(new T.CylinderGeometry(0.015, 0.015, 1, 6), legMat, [0, 0, 0]));
  part(new T.SphereGeometry(0.2, 16, 12), brown, [0, 0.32, 0], [1.3, 0.85, 0.85]);
  part(new T.SphereGeometry(0.11, 14, 10), simMat(T, 0x2a1d10, 0.8), [0.27, 0.43, 0]);
  part(new T.ConeGeometry(0.04, 0.14, 8), simMat(T, 0xf2c230, 0.8), [0.4, 0.42, 0]).rotation.z = -Math.PI / 2;
  part(new T.BoxGeometry(0.3, 0.04, 0.14), brown, [-0.34, 0.3, 0]).rotation.z = 0.3;
  part(new T.SphereGeometry(0.06, 10, 8), simMat(T, 0xf5f5f0, 0.8), [-0.02, 0.36, 0.13], [1.6, 0.6, 0.4]);
  return {
    g,
    // feet on one wire (spread 0) or on two wires (spread = how far apart they are, in the bird's own size)
    legs(spread) {
      legs.forEach((l, i) => {
        const side = i ? -1 : 1,
          top = side * 0.07,
          foot = side * Math.max(0.07, spread / 2),
          len = Math.hypot(0.2, top - foot);
        l.scale.y = len;
        l.position.set(0.03, 0.1, (top + foot) / 2);
        l.rotation.x = Math.asin((top - foot) / len);
      });
    },
  };
};
SIMS["bird-and-wire"] = {
  title: "Why the bird is safe on the wire",
  run(S) {
    const { T, scene, camera } = S,
      V = (x, y, z) => new T.Vector3(x, y, z),
      wireY = 4,
      loop = [V(-4.4, wireY, 0.4), V(4.4, wireY, 0.4), V(4.4, wireY, -0.4), V(-4.4, wireY, -0.4), V(-4.4, wireY, 0.4)],
      fallen = [V(-4.4, wireY, 0.4), V(0, wireY, 0.4), V(0.6, 2, 0.8), V(1.3, 0.1, 1.2)],
      branch = [V(0, wireY, 0.4), V(0, wireY + 0.8, 0.2), V(0, wireY + 0.8, -0.2), V(0, wireY, -0.4)],
      goldMat = new T.MeshBasicMaterial({ color: 0xffd23f }),
      hotMat = new T.MeshBasicMaterial({ color: 0xff7a1a }),
      bead = (mat) => {
        const m = new T.Mesh(new T.SphereGeometry(1, 8, 6), mat);
        scene.add(m);
        return m;
      },
      dots = [...Array(24)].map(() => bead(goldMat)),
      hot = [...Array(8)].map(() => bead(hotMat)),
      rings = [0, 1, 2].map(() => {
        const m = new T.Mesh(
          new T.RingGeometry(0.92, 1, 48),
          new T.MeshBasicMaterial({ color: 0xff7a1a, transparent: true, opacity: 0.8, side: T.DoubleSide }),
        );
        m.rotation.x = -Math.PI / 2;
        m.position.set(1.3, 0.03, 1.2);
        scene.add(m);
        return m;
      }),
      puddle = new T.Mesh(
        new T.CircleGeometry(1, 40),
        new T.MeshBasicMaterial({ color: 0x3a8fe0, transparent: true, opacity: 0.35 }),
      ),
      bird = evBird(T),
      child = evWalker(T, 0x3fa34d),
      status = S.label("", [0, 6.4, 0], 0.85),
      birdName = S.label("", [0, 5.3, 0], 0.5),
      cut = evBox(T, [4.4, 0.06, 0.06], 0x303644, [2.2, wireY, 0.4], scene),
      pole = (x) => {
        evBox(T, [0.25, 4.6, 0.25], 0x7a5a30, [x, 2.3, 0], scene);
        evBox(T, [0.2, 0.2, 1.6], 0x7a5a30, [x, wireY - 0.1, 0], scene);
      };
    puddle.rotation.x = -Math.PI / 2;
    puddle.position.set(1.3, 0.02, 1.2);
    scene.add(puddle, bird.g, child.g);
    evSlab(S, [18, 9], 0x6aa05a, [0, 0]);
    pole(-4.4);
    pole(4.4);
    evBox(T, [8.8, 0.06, 0.06], 0x303644, [0, wireY, -0.4], scene);
    evBox(T, [4.4, 0.06, 0.06], 0x303644, [-2.2, wireY, 0.4], scene);
    evBox(T, [1, 0.8, 0.8], 0xd8c9a8, [4.9, 0.4, 0], scene);
    evBox(T, [0.7, 0.5, 0.5], 0x8a8f9c, [-4.9, 3.3, 0], scene);
    child.g.position.set(-2.4, 0, 2.6);
    life4Name(S, "Wire 1", [-2.6, 4.6, 0.4]);
    life4Name(S, "Wire 2", [-2.6, 3.4, -0.4]);
    life4Name(S, "Home", [5.6, 1.5, 0]);
    life4Name(S, "Pole", [-4.4, 1.4, 0.6]);
    life4Name(S, "Pole", [3.6, 1.4, 0.6]);
    life4Name(S, "Power box", [-4.9, 2.6, 0.6]);
    life4Name(S, "Ground", [6.5, 0.1, 2.4]);
    life4Name(S, "Gold dots: charge", [0, 2.7, 1.2]);
    const throughName = life4Name(S, "Orange: through bird", [3.4, 5.3, 0]),
      ringName = life4Name(S, "Orange rings: spread", [3.6, 0.5, 2.6]),
      wetName = life4Name(S, "Wet ground", [-0.6, 0.3, 2.2]),
      fallenName = life4Name(S, "Fallen wire", [2.8, 1.8, 1.2]);
    camera.position.set(0, 5.2, 13.5);
    S.orbit.target.set(0, 3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    let mode = 0,
      power = 5,
      wet = false,
      t = 0;
    const words = [
        "A mynah sits on one wire. The charge has no way out through the bird, so it stays safe.",
        "A big bird touching two wires gives the charge a way in and out. Not safe: never touch wires.",
        "On a fallen wire the ground is a way out, and wet ground spreads it wider. Stay far away. Call 112 and tell a grown-up.",
      ],
      reach = () => (0.6 + 0.15 * power) * (wet ? 1.6 : 1),
      draw = () => {
        const path = mode === 2 ? fallen : loop,
          r = 0.03 + power * 0.004;
        dots.forEach((d, i) => {
          d.position.copy(evAlong(T, path, i / dots.length + t));
          d.scale.setScalar(r);
        });
        hot.forEach((d, i) => {
          d.visible = mode === 1;
          d.position.copy(evAlong(T, branch, i / hot.length + t * 1.5));
          d.scale.setScalar(r * 1.5);
        });
        rings.forEach((m, i) => {
          m.visible = mode === 2;
          m.scale.setScalar(Math.max(0.1, reach() * ((S.calm ? 0.33 * (i + 1) : t * 3 + i / 3) % 1 || 1)));
        });
        puddle.visible = wetName.visible = mode === 2 && wet;
        throughName.visible = mode === 1;
        ringName.visible = fallenName.visible = mode === 2;
        puddle.scale.setScalar(reach());
        cut.visible = mode !== 2;
      },
      setMode = (m) => {
        mode = m;
        bird.g.visible = m < 2;
        child.g.visible = childName.visible = m === 2;
        birdName.visible = m < 2;
        bird.g.scale.setScalar(m === 1 ? 3 : 1.6);
        bird.g.position.set(0, wireY + 0.03, m === 1 ? 0 : 0.4);
        bird.legs(m === 1 ? 0.8 / 3 : 0);
        birdName.position.set(0, m === 1 ? 5.6 : 5, 0);
        birdName.userData.set(m === 1 ? "A big bird" : "A mynah");
        status.userData.set(["No way out: safe", "A way in and out!", "The ground is a way out"][m]);
        S.say(words[m] + " (Simple picture: real lines are much stronger.)");
        draw();
      },
      childName = life4Name(S, "Stay far away", [-2.4, 2.3, 2.6]);
    S.frame((dt) => {
      if (S.calm) return;
      t = (t + dt * 0.04 * power) % 1;
      draw();
    });
    S.slider("Line power", [1, 10, 5, 1], "", (p) => ((power = p), draw()));
    S.toggle("Wet ground", false, (on) => ((wet = on), draw()));
    S.buttons([
      ["Bird, 1 wire", () => setMode(0)],
      ["Bird, 2 wires", () => setMode(1)],
      ["Fallen wire", () => setMode(2)],
    ]);
    life4Lift(S);
    setMode(0);
  },
};

SIMS["two-bowls"] = {
  title: "Two bowls: a forest and a heap of coal",
  run(S) {
    const { T, scene, camera } = S,
      K = 36, // the most trees the forest holds, and the lumps in the coal heap at the start
      slots = (x0) => [...Array(K)].map((_, i) => [x0 + (i % 6) * 0.85, Math.floor(i / 6) * 0.85 - 2]),
      order = [...Array(K)].map((_, i) => (i * 17 + 5) % K), // the order the slots empty in
      trunk = new T.CylinderGeometry(0.07, 0.1, 0.5, 8),
      crown = new T.ConeGeometry(0.34, 0.9, 10),
      lump = new T.SphereGeometry(0.3, 10, 8),
      trees = slots(-5.2).map(([x, z]) => {
        const g = new T.Group();
        const t = new T.Mesh(trunk, simMat(T, 0x7a5a30, 0.8)),
          c = new T.Mesh(crown, simMat(T, 0x2f8f46, 0.8));
        t.position.y = 0.25;
        c.position.y = 0.95;
        g.add(t, c);
        g.position.set(x, 0, z);
        scene.add(g);
        return g;
      }),
      coal = slots(1.2).map(([x, z]) => {
        const m = new T.Mesh(lump, simMat(T, 0x25272e, 0.4));
        m.scale.set(1, 0.7, 1);
        m.position.set(x, 0.2, z);
        scene.add(m);
        return m;
      });
    evSlab(S, [13, 5.5], 0xc8b98f, [0, -0.4]);
    life4Name(S, "Forest: grows back", [-3.1, 2.0, 0]);
    life4Name(S, "Coal: does not", [3.6, 1.6, 0]);
    life4Name(S, "Green cones: trees", [-3.1, 0.2, 2.6]);
    life4Name(S, "Black lumps: coal", [3.6, 0.2, 2.6]);
    life4Name(S, "Table", [0, 0.1, -3.4]);
    const rateName = life4Name(S, "Take 2 a year, regrow 0.3", [0, 3.3, 0]);
    camera.position.set(0, 8.5, 10.5);
    S.orbit.target.set(0, 0.5, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 22;
    life4Lift(S);
    let take = 2,
      speed = 0.3,
      year = 0,
      n = 30,
      c = K,
      clock = 0;
    const draw = () => {
        rateName.userData.set(`Take ${take} a year, regrow ${speed}`);
        trees.forEach((g, i) => (g.visible = order.indexOf(i) < Math.round(n)));
        coal.forEach((m, i) => (m.visible = order.indexOf(i) < Math.round(c)));
        S.say(
          `Year ${year}: trees ${Math.round(n)}, coal ${Math.round(c)}. ${
            Math.round(n) === 0
              ? "The forest is gone too: a renewable source can run out if we take it faster than it grows back."
              : Math.round(c) === 0
                ? "The coal is finished: it took millions of years to form. The forest still stands because it grows back."
                : "The same number is taken each year. The forest grows new trees; the coal only goes down. (Years go fast here.)"
          }`,
        );
      },
      next = () => {
        year += 1;
        n = Math.max(0, n + speed * n * (1 - n / K) - take);
        if (n < 1) n = 0;
        c = Math.max(0, c - take);
        draw();
      },
      reset = () => {
        [year, n, c, clock] = [0, 30, K, 0];
        draw();
      };
    S.frame((dt) => {
      if (S.calm || year >= 60) return;
      clock += dt;
      if (clock > 0.7) (clock = 0), next();
    });
    S.slider("Take a year", [0, 6, 2, 1], "", (v) => ((take = v), draw()));
    S.slider("Regrow speed", [0.1, 0.5, 0.3, 0.05], "", (v) => ((speed = v), draw()));
    S.buttons([
      ["Next year", next],
      ["Start over", reset],
    ]);
    reset();
  },
};

SIMS["sieve-bench"] = {
  title: "The sieve: sorting by size",
  run(S) {
    const { T, scene, camera } = S,
      kinds = [
        { name: "Sand", mm: 0.5, n: 24, color: 0xd9bf8a },
        { name: "Rava", mm: 1, n: 20, color: 0xf0e2b0 },
        { name: "Mustard", mm: 2, n: 14, color: 0x4a3a22 },
        { name: "Dal", mm: 4, n: 8, color: 0xe0a82e },
      ],
      sieveY = 2.2,
      trayY = 0.3,
      cv = document.createElement("canvas"),
      g2 = cv.getContext("2d"),
      mesh = new T.Mesh(
        new T.PlaneGeometry(8.2, 1.9),
        new T.MeshBasicMaterial({ map: new T.CanvasTexture(cv), transparent: true, side: T.DoubleSide }),
      ),
      frame = new T.Group(),
      rnd = (i) => ((x) => x - Math.floor(x))(Math.sin(i * 127.1 + 311.7) * 43758.5453), // the same 'luck' for a grain every time
      grains = [];
    cv.width = 256;
    cv.height = 64;
    mesh.rotation.x = -Math.PI / 2;
    mesh.position.y = sieveY;
    frame.add(mesh);
    for (const [w, d, x, z] of [
      [8.4, 0.12, 0, 0.99],
      [8.4, 0.12, 0, -0.99],
      [0.12, 2.1, 4.15, 0],
      [0.12, 2.1, -4.15, 0],
    ])
      evBox(T, [w, 0.2, d], 0xb5793a, [x, sieveY, z], frame);
    scene.add(frame);
    evBox(T, [8.4, 0.2, 2.2], 0x8a8f9c, [0, trayY - 0.1, 0], scene);
    evSlab(S, [11, 4], 0xc8b98f, [0, 0]).position.y = -0.1;
    kinds.forEach((k, ki) => {
      const r = 0.06 + 0.075 * Math.log2(k.mm * 2), // drawn much bigger than life so they can be seen
        im = new T.InstancedMesh(new T.SphereGeometry(r, 10, 8), simMat(T, k.color, 0.7), k.n),
        x0 = -2.7 + ki * 1.8;
      scene.add(im);
      life4Name(S, `${k.name} ${k.mm} mm`, [x0, sieveY + (ki % 2 ? 1.75 : 1.1), 0]);
      for (let i = 0; i < k.n; i++) {
        const a = i * 2.4,
          rad = 1.25 * r * Math.sqrt(i + 0.5),
          id = ki * 100 + i;
        grains.push({
          im,
          i,
          r,
          mm: k.mm,
          home: new T.Vector3(x0 + Math.cos(a) * rad, sieveY + 0.12 + r, Math.sin(a) * rad),
          tray: new T.Vector3((rnd(id) - 0.5) * 7.6, trayY + r, (rnd(id + 50) - 0.5) * 1.6),
          luck: rnd(id + 99),
          at: new T.Vector3(),
        });
      }
    });
    for (const gr of grains) gr.at.copy(gr.home);
    life4Name(S, "Sieve (holes)", [-3.2, sieveY - 0.35, 1.5]);
    life4Name(S, "Tray", [3.6, trayY - 0.1, 1.5]);
    camera.position.set(0, 8.5, 10.5);
    S.orbit.target.set(0, 1.3, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    let hole = 1.5,
      shakes = 0,
      jiggle = 0;
    const m4 = new T.Matrix4(),
      stuckBelow = () => Math.max(0.04, 0.2 - 0.07 * shakes), // a few small ones always stay on the sieve
      through = (gr) => gr.mm < hole && gr.luck >= stuckBelow(),
      redraw = () => {
        g2.clearRect(0, 0, 256, 64);
        g2.strokeStyle = "#cfd6e4";
        g2.lineWidth = 2.5;
        const cell = hole * 6 + 4;
        g2.beginPath();
        for (let x = 0; x <= 256; x += cell) g2.moveTo(x, 0), g2.lineTo(x, 64);
        for (let y = 0; y <= 64; y += cell) g2.moveTo(0, y), g2.lineTo(256, y);
        g2.stroke();
        mesh.material.map.needsUpdate = true;
      },
      put = (gr) => {
        m4.setPosition(gr.at);
        gr.im.setMatrixAt(gr.i, m4);
        gr.im.instanceMatrix.needsUpdate = true;
      },
      show = () => {
        const n = grains.filter(through).length;
        const left = grains.filter((gr) => gr.mm < hole && !through(gr)).length;
        S.say(
          `Holes ${hole} mm: ${n} grains fell through, ${grains.length - n} stayed. Only grains smaller than the holes fall through. ${left ? "A few small ones stay behind: shake more. " : ""}(Grains drawn bigger than life.)`,
        );
        redraw();
        if (S.calm) for (const gr of grains) gr.at.copy(through(gr) ? gr.tray : gr.home), put(gr);
      };
    S.frame((dt) => {
      if (S.calm) return;
      jiggle = Math.max(0, jiggle - dt);
      frame.position.x = Math.sin(jiggle * 60) * 0.06 * Math.min(1, jiggle * 4);
      const k = Math.min(1, dt * 6);
      for (const gr of grains) {
        const goal = through(gr) ? gr.tray : gr.home;
        if (gr.at.distanceToSquared(goal) < 1e-6) continue;
        gr.at.lerp(goal, k);
        put(gr);
      }
    });
    S.slider("Hole size", [0.5, 5, 1.5, 0.5], " mm", (v) => ((hole = v), (jiggle = 0.5), show()));
    S.buttons([
      [
        "Shake more",
        () => {
          shakes += 1;
          jiggle = 0.8;
          show();
        },
      ],
      [
        "Start over",
        () => {
          shakes = 0;
          show();
        },
      ],
    ]);
    for (const gr of grains) put(gr);
  },
};
