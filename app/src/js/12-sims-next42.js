/* 3D scenes, group "next42": describing motion, the physics of sport, and fractals and spirals (list:
   app/content/3d_sims/batch07.md). Engine and the way a scene is written: 12-sim-engine.js. Reuses the shared pieces
   (12-sims-00-shared.js), the room of 12-sims-motion.js, the view of 12-sims-chem2.js (c2Look) and the name tags and view
   lift of 12-sims-life4.js. */

// the sky, the floor and a view from the front, `far` away, looking at a point `high` above the floor
const n42Stage = (S, sky, ground, far = 14.6, high = 3.4) => {
  motRoom(S, sky, ground);
  c2Look(S, [0, high + 1, far], [0, high, 0], 5, 26);
};
// a clock slider that also runs by itself: it plays from 0 to `max`, rests, and plays again. A child who drags it has it
// by hand from then on, and so does a child who asked for less motion. `show(t)` draws the moment t. Call it after
// everything `show` needs is made. Gives { now(), again() }; again() starts the play from 0 (or just redraws by hand)
const n42Play = (S, label, max, unit, show, rate = 1) => {
  let t = max,
    auto = false,
    rest = 0,
    byCode = false;
  const slider = S.slider(label, [0, max, max, max / 100], unit, (v) => {
      t = v;
      if (!byCode) auto = false;
      show(v);
    }),
    set = (v) => {
      byCode = true;
      slider.set(v);
      byCode = false;
    },
    again = () => {
      if (S.calm) return show(t);
      auto = true;
      rest = 0;
      set(0);
    };
  auto = !S.calm;
  if (!S.calm) S.buttons([["Play ▶", again]]);
  S.frame((dt) => {
    if (!auto) return;
    if (t < max) return set(Math.min(max, t + dt * rate));
    rest += dt;
    if (rest > 2.5) again();
  });
  return { now: () => t, again };
};
// many small balls of one colour (a trail, a path): put(i, x, y, z) places one, show(n) shows the first n
const n42Beads = (S, parent, max, r, color) => {
  const T = S.T,
    mesh = new T.InstancedMesh(new T.SphereGeometry(r, 10, 8), new T.MeshBasicMaterial({ color }), max),
    at = new T.Matrix4();
  mesh.count = 0;
  mesh.frustumCulled = false;
  parent.add(mesh);
  return {
    put: (i, x, y, z) => mesh.setMatrixAt(i, at.makeTranslation(x, y, z)),
    show(n) {
      mesh.count = n;
      mesh.instanceMatrix.needsUpdate = true;
    },
  };
};
// a simple person: a body and a head, standing on y = 0 of the group
const n42Person = (T, color) => {
  const g = new T.Group();
  g.add(
    simShape(T, new T.CapsuleGeometry(0.28, 0.9, 6, 12), color, [0, 0.75, 0]),
    simShape(T, new T.SphereGeometry(0.26, 16, 12), 0x8d5a3b, [0, 1.68, 0]),
  );
  return g;
};
// a flat board to draw on, standing in front of the child, and how to turn a place on it (in dots) into a place in the
// scene: gives the simSheet and at(px, py) -> [x, y, z]
const n42Board = (S, w, h, px) => {
  const board = simSheet(S.T, w, h, px, true);
  board.mesh.position.set(0, 3.6, 0);
  S.scene.add(board.mesh);
  c2Look(S, [0, 3.6, 12.6], [0, 3.6, 0], 4, 22);
  board.at = (x, y) => [(x / board.W - 0.5) * w, 3.6 + (0.5 - y / board.H) * h, 0.1];
  return board;
};

// ---------- describing motion: the dot trail ----------
SIMS["dot-trail-auto"] = {
  title: "The dot trail: gaps between dots show the speed",
  run(S) {
    const { T, scene } = S,
      M = 0.34, // drawing units for a metre
      X0 = -4.9,
      auto = new T.Group(),
      dots = n42Beads(S, scene, 7, 0.17, 0xffffff),
      arrow = simArrow(S, 0x2e9e4f, 0.09),
      board = simSheet(T, 4, 2.2, 352, true),
      tags = {
        auto: life4Name(S, "Auto", [0, 0, 0]),
        speed: life4Name(S, "Speed", [0, 0, 0]),
        dots: life4Name(S, "1 dot each second", [X0 + 1.3, 0.8, 1.6], 0.55),
        gaps: life4Name(S, "Gaps shrink: slower", [-2.2, 4.45, 0]),
      };
    let v0 = 1,
      change = 0.4,
      play;
    n42Stage(S, 0xbfe0f5, 0x6f6f72, 10.5, 2.2);
    auto.add(
      simShape(T, new T.BoxGeometry(1.1, 0.5, 0.7), 0xf2c21a, [0, 0.5, 0]),
      simShape(T, new T.BoxGeometry(0.85, 0.42, 0.7), 0x1f7a3d, [-0.1, 0.96, 0]),
    );
    for (const [x, z] of [
      [0.42, 0],
      [-0.38, 0.36],
      [-0.38, -0.36],
    ]) {
      const wheel = simShape(T, new T.CylinderGeometry(0.2, 0.2, 0.12, 16), 0x222222, [x, 0.2, z]);
      wheel.rotation.x = Math.PI / 2;
      auto.add(wheel);
    }
    board.mesh.position.set(3.4, 3.7, -1);
    scene.add(auto, board.mesh);
    const speedAt = (t) => Math.max(0, v0 + change * t),
      goneAt = (t) => {
        const ts = change < 0 ? Math.min(t, v0 / -change) : t;
        return v0 * ts + (change * ts * ts) / 2;
      };
    const graph = (t) => {
      const { g, W, H } = board,
        px = (s) => 34 + (s / 6) * (W - 46),
        py = (v) => H - 26 - (v / 6) * (H - 40);
      g.clearRect(0, 0, W, H);
      g.fillStyle = "rgba(10,18,40,.82)";
      g.fillRect(0, 0, W, H);
      g.strokeStyle = "#fff";
      g.lineWidth = 2;
      g.beginPath();
      g.moveTo(px(0), py(6));
      g.lineTo(px(0), py(0));
      g.lineTo(px(6), py(0));
      g.stroke();
      g.fillStyle = "#fff";
      g.font = "600 17px sans-serif";
      g.fillText("Speed graph", 60, 20);
      g.fillText("fast", 2, py(5.2));
      g.fillText("seconds", W - 78, H - 5);
      g.strokeStyle = "#7be07b";
      g.lineWidth = 5;
      g.beginPath();
      g.moveTo(px(0), py(v0));
      for (let s = 0.1; s <= t + 0.001; s += 0.1) g.lineTo(px(s), py(speedAt(s)));
      g.stroke();
      board.done();
    };
    const show = (t) => {
      const x = X0 + M * goneAt(t),
        v = speedAt(t),
        n = Math.floor(t + 0.001) + 1;
      auto.position.x = x;
      for (let k = 0; k < n; k++) dots.put(k, X0 + M * goneAt(k), 0.17, 1.1);
      dots.show(n);
      arrow.set(x + 0.7, 1.7, 0, v * 0.45, 0, 0);
      tags.auto.position.set(x - 0.5, 2, 0);
      tags.speed.position.set(x + 1.2, 2.2, 0);
      tags.speed.visible = v > 0.15;
      const still = v0 === 0 && change <= 0;
      tags.gaps.userData.set(
        still
          ? "Not moving"
          : change > 0.05
            ? "Gaps grow: faster"
            : change < -0.05
              ? "Gaps shrink: slower"
              : "Same gaps: steady",
      );
      S.say(
        still
          ? "The auto is not moving, so every dot falls on the same spot."
          : change > 0.05
            ? "The auto drops a dot each second. The gaps grow, so the auto is speeding up."
            : change < -0.05
              ? `The gaps shrink, so the auto is slowing down.${v === 0 ? " Now the auto has stopped and the dots pile up." : ""}`
              : "Every gap is the same, so the speed is steady. Equal gaps in equal times means steady speed.",
      );
      if (board.mesh.visible) graph(t);
    };
    S.slider("Start speed", [0, 3, v0, 0.5], " m/s", (v) => {
      v0 = v;
      play?.again();
    });
    S.slider("Change each second", [-0.5, 0.5, change, 0.1], " m/s", (v) => {
      change = v;
      play?.again();
    });
    S.toggle("Speed graph", false, (on) => {
      board.mesh.visible = on;
      if (play) show(play.now());
    });
    play = n42Play(S, "Clock", 6, " s", show);
    life4Lift(S);
  },
};

// ---------- describing motion: tilting water ----------
SIMS["tilting-water-pull"] = {
  title: "Tilting water: what tilts the water in a tumbler?",
  run(S) {
    const { T, scene } = S,
      R = 1.3,
      DEEP = 2,
      rig = new T.Group(),
      water = simShape(T, new T.CylinderGeometry(R * 0.95, R * 0.95, DEEP, 36, 1), 0x3d9be0, [0, 0.12 + DEEP / 2, 0], {
        transparent: true,
        opacity: 0.88,
      }),
      flat = water.geometry.attributes.position.array.slice(),
      glass = simShape(T, new T.CylinderGeometry(R, R, 3.2, 36, 1, true), 0xe6f6ff, [0, 1.72, 0], {
        transparent: true,
        opacity: 0.25,
        side: T.DoubleSide,
      }),
      mark = new T.Mesh(new T.TorusGeometry(R, 0.03, 8, 40), new T.MeshBasicMaterial({ color: 0xffffff })),
      speed = simArrow(S, 0x2e9e4f, 0.09),
      change = simArrow(S, 0xe8663d, 0.09),
      tags = {
        phase: life4Name(S, "Slowing down", [0, 5.6, 0]),
        water: life4Name(S, "Water", [0, 0, 0]),
        level: life4Name(S, "Level mark", [0, 0, 0]),
        towel: life4Name(S, "Towel", [0, 0, 0]),
        speed: life4Name(S, "Speed", [0, 0, 0]),
        change: life4Name(S, "Speed change", [0, 0, 0]),
      };
    let pull = 3;
    n42Stage(S, 0xf3e3c3, 0x9a6a3c, 12, 2.8);
    mark.rotation.x = Math.PI / 2;
    mark.position.y = 0.12 + DEEP;
    rig.add(simShape(T, new T.BoxGeometry(4.2, 0.12, 3), 0xd9534f, [0, 0.06, 0]), water, glass, mark);
    scene.add(rig);
    // the pull: still, speeding up, steady, slowing down, still. Gives the speed change at a moment (soft at its ends)
    const changeAt = (t) =>
      pull * (simEase(t, 1, 1.2) * (1 - simEase(t, 1.8, 2)) - simEase(t, 4, 4.2) * (1 - simEase(t, 4.8, 5)));
    const show = (t) => {
      let v = 0,
        gone = 0;
      for (let s = 0; s < t; s += 0.02) {
        v += changeAt(s) * 0.02;
        gone += v * 0.02;
      }
      const a = changeAt(t),
        span = 2 + pull * 0.8,
        x = -span / 2 + (span * gone) / (2.4 * pull),
        pos = water.geometry.attributes.position;
      // a simple model: the water surface is a flat sheet that leans by (speed change ÷ gravity); real water also sloshes
      for (let i = 0; i < pos.count; i++) if (flat[i * 3 + 1] > 0) pos.setY(i, DEEP / 2 - (flat[i * 3] * a) / 9.8);
      pos.needsUpdate = true;
      rig.position.x = x;
      speed.set(x - 0.6, 3.75, 0, v * 0.45, 0, 0);
      change.set(x - 0.4 * Math.sign(a), 4.45, 0, a * 0.36, 0, 0);
      tags.water.position.set(x, 1, 1.5);
      tags.level.position.set(x - 2.9, 2.2, 0.5);
      tags.towel.position.set(x + 1.9, 0.5, 1.8);
      tags.speed.position.set(x - 1.6, 3.75, 0);
      tags.speed.visible = v > 0.12;
      tags.change.position.set(x + 0.2, 5, 0);
      tags.change.visible = Math.abs(a) > 0.15;
      const now = a > 0.15 ? "Speeding up" : a < -0.15 ? "Slowing down" : v > 0.12 ? "Steady speed" : "Still";
      tags.phase.userData.set(now);
      S.say(
        a > 0.15
          ? "The towel speeds up and the water piles up at the back. A harder pull tilts the water more."
          : a < -0.15
            ? "The towel slows down and the water piles up at the front. The water tilts only while the speed changes."
            : v > 0.12
              ? "Moving steadily, the water lies level, just as when still. Steady motion cannot be told from rest."
              : "Still: the water is level. Simple model: real water also sloshes.",
      );
    };
    const play = n42Play(S, "Clock", 6, " s", show, 0.7);
    S.slider("Pull", [1, 5, pull, 0.5], "", (v) => {
      pull = v;
      show(play.now());
    });
    play.again();
    life4Lift(S);
  },
};

// ---------- describing motion: find my sticker ----------
SIMS["find-my-sticker"] = {
  title: "Find my sticker: how many numbers say where?",
  run(S) {
    const { T, scene } = S,
      U = 1.1,
      OUT = 0.85,
      place = (a, b, c) => new T.Vector3(-2.75 + a * U, 0.3 + b * U, c * OUT),
      lines = (list, color) => {
        const geo = new T.BufferGeometry();
        geo.setAttribute("position", new T.Float32BufferAttribute(list.flat(), 3));
        return new T.LineSegments(geo, new T.LineBasicMaterial({ color, transparent: true, opacity: 0.7 }));
      },
      six = [0, 1, 2, 3, 4, 5],
      wall = lines(
        six.flatMap((i) => [place(i, 0, 0), place(i, 5, 0), place(0, i, 0), place(5, i, 0)].map((p) => p.toArray())),
        0xbfd4ff,
      ),
      floor = lines(
        six.flatMap((i) => [place(i, 0, 0), place(i, 0, 5), place(0, 0, i), place(5, 0, i)].map((p) => p.toArray())),
        0xbfd4ff,
      ),
      sticker = simShape(T, new T.SphereGeometry(0.3, 20, 14), 0xff4f6d, [0, 0, 0]),
      start = simShape(T, new T.SphereGeometry(0.24, 20, 14), 0xffd24a, [0, 0, 0]),
      legs = [0xff8a5c, 0x6cc4ff, 0x8be07b].map(
        (c) => new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 1, 10), simMat(T, c)),
      ),
      tags = {
        sticker: life4Name(S, "Sticker", [0, 0, 0]),
        start: life4Name(S, "Start point", [0, 0, 0]),
        legs: [life4Name(S, "", [0, 0, 0]), life4Name(S, "", [0, 0, 0]), life4Name(S, "", [0, 0, 0])],
      },
      at = [3, 2, 4]; // across, up, out
    let kind = 3,
      other = false,
      chips = [];
    c2Look(S, [4.6, 6.6, 13.4], [0, 3.1, 1.4], 5, 24);
    scene.add(wall, floor, sticker, start, ...legs);
    const draw = () => {
      const up = kind > 1 ? at[1] : 0,
        out = kind > 2 ? at[2] : 0,
        from = other ? 5 : 0,
        across = Math.abs(at[0] - from),
        corners = [place(from, 0, 0), place(at[0], 0, 0), place(at[0], 0, out), place(at[0], up, out)],
        words = [`${across} across`, `${out} out`, `${up} up`],
        size = [across, out, up];
      wall.visible = kind > 1;
      floor.visible = kind > 2;
      sticker.position.copy(corners[3]);
      start.position.copy(corners[0]);
      legs.forEach((leg, i) => {
        leg.visible = tags.legs[i].visible = size[i] > 0;
        if (!leg.visible) return;
        simLay(T, leg, corners[i], corners[i + 1]);
        tags.legs[i].userData.set(words[i]);
        tags.legs[i].position.copy(corners[i]).lerp(corners[i + 1], 0.5);
        tags.legs[i].position.x += i === 2 ? 1.2 : 0;
        tags.legs[i].position.y += i === 2 ? 0 : -0.45;
      });
      tags.sticker.position.copy(corners[3]).add(new T.Vector3(0, 0.7, 0));
      tags.start.position.copy(corners[0]).add(new T.Vector3(other ? 0.9 : -0.9, 0.75, 0));
      chips.forEach((c, i) => c.setAttribute("aria-pressed", i + 1 === kind));
      S.say(
        other
          ? `Same sticker, new start point: now ${across} across. The place did not move, only the numbers did.`
          : kind === 1
            ? `On a line, 1 number finds the sticker: ${across} steps across from the start point.`
            : kind === 2
              ? `On a flat sheet, 2 numbers are needed: ${across} across and ${up} up.`
              : `In a room, 3 numbers are needed: ${across} across, ${out} out and ${up} up from the start point.`,
      );
    };
    chips = S.buttons(
      ["Line", "Sheet", "Room"].map((name, i) => [
        name,
        () => {
          kind = i + 1;
          draw();
        },
      ]),
    );
    ["Across", "Up", "Out"].forEach((name, i) =>
      S.slider(name, [0, 5, at[i], 1], "", (v) => {
        at[i] = v;
        draw();
      }),
    );
    S.toggle("Other start", false, (on) => {
      other = on;
      draw();
    });
    life4Lift(S);
  },
};

// ---------- describing motion: the falling string test ----------
SIMS["falling-nuts-beat"] = {
  title: "Falling nuts: which string gives an even beat?",
  run(S) {
    const { T, scene } = S,
      PLATE = 0.4,
      ROWS = [
        { x: -5.6, parts: [4, 8, 12, 16], color: 0xff9a4a, name: "Equal gaps", y: 4.7 },
        { x: -2.3, parts: [1, 4, 9, 16], color: 0x58d0e8, name: "Gaps 1,3,5,7", y: 2.5 },
      ],
      rows = ROWS.map((row) => ({
        ...row,
        nuts: row.parts.map(() => simShape(T, new T.CylinderGeometry(0.24, 0.24, 0.2, 6), row.color, [row.x, 0, 0])),
        string: new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 6), simMat(T, 0xf0e2b0)),
        ticks: row.parts.map(() => simShape(T, new T.BoxGeometry(0.16, 0.9, 0.16), row.color, [0, row.y, 0])),
        name: life4Name(S, row.name, [row.x, 0, 0], 0.58),
        end: life4Name(S, row.parts[0] === 1 ? "Even beat" : "Bunched up", [4.9, row.y + 0.95, 0], 0.58),
      })),
      now = simShape(T, new T.BoxGeometry(0.05, 4.2, 0.05), 0xffffff, [0, 3.6, 0]),
      up = new T.Vector3();
    let gap = 10; // centimetres in one part
    n42Stage(S, 0xdfe9f2, 0x8a7a66);
    scene.add(simShape(T, new T.CylinderGeometry(2.3, 2.3, 0.12, 40), 0xc9ced6, [-4.05, PLATE - 0.16, 0]), now);
    life4Name(S, "Steel plate", [-4.05, 0.95, 1.9], 0.58);
    life4Name(S, "Clicks", [1.7, 5.65, 0], 0.58);
    for (const row of rows) {
      scene.add(...row.nuts, row.string, ...row.ticks);
      scene.add(simShape(T, new T.BoxGeometry(5, 0.05, 0.05), 0xffffff, [3.7, row.y - 0.45, 0]));
    }
    const show = (t) => {
      const metre = 3.7 / (gap / 10), // drawing units for one metre
        last = Math.sqrt((2 * 16 * gap) / 100 / 9.81),
        fallen = 4.905 * t * t,
        across = (s) => 1.4 + 4.6 * (s / last);
      now.position.x = across(Math.min(t, last));
      for (const row of rows) {
        let top = PLATE,
          done = 0;
        row.parts.forEach((part, i) => {
          const high = Math.max(0, (part * gap) / 100 - fallen),
            hit = Math.sqrt((2 * part * gap) / 100 / 9.81);
          row.nuts[i].position.y = PLATE + high * metre + i * 0.02;
          top = Math.max(top, row.nuts[i].position.y);
          row.ticks[i].position.x = across(hit);
          row.ticks[i].visible = t >= hit;
          done += t >= hit;
        });
        simLay(T, row.string, up.set(row.x, PLATE, 0), new T.Vector3(row.x, top + 0.01, 0));
        row.name.position.set(row.x, Math.min(7, PLATE + 1.6 * metre + 0.6), 0);
        row.end.visible = done === 4;
      }
      S.say(
        t >= last
          ? "Nuts at 1, 4, 9 and 16 parts click in an even beat. Falling things speed up, so equal gaps click faster and faster."
          : "Both strings fall together, in slow motion. Watch the clicks: which string gives an even beat? (No air in this model.)",
      );
    };
    const play = n42Play(S, "Clock", 0.6, " s", show, 0.2);
    S.slider("One part", [5, 10, gap, 1], " cm", (v) => {
      gap = v;
      show(play.now());
    });
    life4Lift(S);
  },
};

// ---------- describing motion: the wheel and the arches ----------
SIMS["rolling-wheel-dot"] = {
  title: "The rolling dot: arches or a circle?",
  run(S) {
    const { T, scene } = S,
      R = 1.25,
      X0 = -4.6,
      road = new T.Group(),
      ride = new T.Group(),
      wheel = new T.Group(),
      arches = n42Beads(S, road, 200, 0.075, 0xffd24a),
      ring = new T.Mesh(new T.TorusGeometry(1, 0.035, 8, 60), new T.MeshBasicMaterial({ color: 0xffd24a })),
      dot = simShape(T, new T.SphereGeometry(0.19, 16, 12), 0xff4f6d, [0, 0, 0.12]),
      tags = {
        dot: life4Name(S, "Dot", [0, 0, 0]),
        wheel: life4Name(S, "Wheel", [0, 0, 0]),
        path: life4Name(S, "Road view: straight", [0, 5.5, 0]),
      };
    let where = 1,
      hub = false,
      play;
    n42Stage(S, 0xbfe0f5, 0x6f6f72, 12, 2.8);
    wheel.add(new T.Mesh(new T.TorusGeometry(R - 0.07, 0.07, 10, 48), simMat(T, 0x222222)));
    for (let i = 0; i < 6; i++) {
      const spoke = simShape(T, new T.CylinderGeometry(0.025, 0.025, 2 * R - 0.2, 6), 0xd8d8d8, [0, 0, 0]);
      spoke.rotation.z = (i * Math.PI) / 6;
      wheel.add(spoke);
    }
    wheel.add(simShape(T, new T.SphereGeometry(0.13, 12, 10), 0x555555, [0, 0, 0]), dot);
    ride.add(wheel, ring);
    ride.position.y = R;
    for (let x = -20; x <= 20; x += 1.5)
      road.add(simShape(T, new T.BoxGeometry(0.7, 0.04, 0.3), 0xffffff, [x, 0.02, 1.2]));
    scene.add(road, ride);
    const show = (turns) => {
      const th = turns * 2 * Math.PI,
        x = X0 + R * th,
        n = Math.max(1, Math.round((turns / 1.15) * 200));
      for (let i = 0; i < n; i++) {
        const a = (th * i) / Math.max(1, n - 1);
        arches.put(i, X0 + R * a - where * R * Math.sin(a), R - where * R * Math.cos(a), 0.12);
      }
      arches.show(hub ? 0 : n);
      ring.visible = hub && where > 0.05;
      ring.scale.setScalar(Math.max(0.01, where * R));
      wheel.rotation.z = -th;
      dot.position.set(0, -where * R, 0.12);
      ride.position.x = hub ? 0 : x;
      road.position.x = hub ? -x : 0;
      const dx = ride.position.x - where * R * Math.sin(th),
        dy = R - where * R * Math.cos(th);
      tags.dot.position.set(dx, dy + 0.55, 0.3);
      tags.wheel.position.set(ride.position.x, 2 * R + 0.75, 0);
      tags.path.userData.set(
        where < 0.05
          ? hub
            ? "Hub view: still"
            : "Road view: straight"
          : hub
            ? "Hub view: circle"
            : "Road view: arches",
      );
      S.say(
        hub
          ? "Riding along with the hub, the dot just goes round in a circle. Same dot, same motion, another watcher."
          : where < 0.05
            ? "A dot on the hub goes in a straight line. Move the dot out to the rim to see arches."
            : "Seen from the road, the dot draws arches. It stops for a moment each time it touches the road.",
      );
    };
    S.slider("Dot place", [0, 1, where, 0.1], "", (v) => {
      where = v;
      if (play) show(play.now());
    });
    S.toggle("Ride on hub", false, (on) => {
      hub = on;
      if (play) show(play.now());
    });
    play = n42Play(S, "Turns", 1.15, "", show, 0.3);
    life4Lift(S);
  },
};

// ---------- describing motion: two watchers ----------
SIMS["train-ball-two-views"] = {
  title: "Two watchers: a ball dropped in a moving train",
  run(S) {
    const { T, scene } = S,
      M = 1.4, // drawing units for a metre
      CX = -2.6,
      FALL = 0.553, // seconds to fall 1.5 m
      car = new T.Group(),
      land = new T.Group(),
      ball = simShape(T, new T.SphereGeometry(0.2, 16, 12), 0xff4f6d, [0, 0, 0.3]),
      straight = n42Beads(S, car, 30, 0.07, 0xffffff),
      curve = n42Beads(S, land, 30, 0.07, 0xffd24a),
      rider = n42Person(T, 0x7a4fc9),
      watcher = n42Person(T, 0x2e8f6b),
      tags = {
        rider: life4Name(S, "Rider", [0, 0, 0]),
        watcher: life4Name(S, "Watcher", [0, 0, 0]),
        ball: life4Name(S, "Ball", [0, 0, 0]),
        straight: life4Name(S, "Rider sees", [0, 0, 0]),
        curve: life4Name(S, "Watcher sees", [0, 0, 0]),
      };
    let speed = 4,
      inside = false,
      play;
    n42Stage(S, 0xbfe0f5, 0x8a7a66);
    car.add(
      simShape(T, new T.BoxGeometry(5.6, 0.2, 2), 0x2f5d9e, [0, 0.9, 0]),
      simShape(T, new T.BoxGeometry(5.6, 0.2, 2), 0x2f5d9e, [0, 4.5, 0]),
      simShape(T, new T.BoxGeometry(5.6, 3.5, 0.08), 0x9cc3ee, [0, 2.7, -1], { transparent: true, opacity: 0.55 }),
      ball,
      simAt(rider, -1.1, 1, 0),
    );
    for (const x of [-2.7, 2.7]) car.add(simShape(T, new T.BoxGeometry(0.16, 3.5, 0.16), 0x2f5d9e, [x, 2.7, 0.9]));
    for (const x of [-1.9, 1.9]) {
      const wheel = simShape(T, new T.CylinderGeometry(0.42, 0.42, 2.1, 20), 0x222222, [x, 0.42, 0]);
      wheel.rotation.x = Math.PI / 2;
      car.add(wheel);
    }
    land.add(simShape(T, new T.BoxGeometry(60, 0.5, 1.6), 0xc9b79a, [0, 0.25, 2.6]), simAt(watcher, 4.4, 0.5, 2.6));
    for (let x = -30; x <= 30; x += 1.2)
      land.add(simShape(T, new T.BoxGeometry(0.3, 0.06, 2.6), 0x5b4632, [x, 0.03, 0]));
    scene.add(car, land);
    const show = (t) => {
      const moved = speed * t * M,
        dropAt = (s) => 3.2 - 4.905 * s * s * M,
        n = Math.max(1, Math.round((t / FALL) * 30));
      for (let i = 0; i < n; i++) {
        const s = (t * i) / Math.max(1, n - 1);
        straight.put(i, 0.2, dropAt(s), 0.3);
        curve.put(i, CX + speed * s * M + 0.2, dropAt(s), 0.3);
      }
      straight.show(n);
      curve.show(n);
      ball.position.set(0.2, dropAt(t), 0.3);
      car.position.x = inside ? -0.4 : CX + moved;
      land.position.x = inside ? -0.4 - CX - moved : 0;
      const cx = car.position.x;
      tags.rider.position.set(cx - 1.1, 3.55, 0.4);
      tags.watcher.position.set(land.position.x + 4.4, 3.05, 2.6);
      tags.ball.position.set(cx + 0.9, dropAt(t) + 0.1, 0.4);
      tags.straight.position.set(cx + 1.6, 3.9, 0.4);
      tags.curve.position.set(land.position.x + CX - 1.3, 2.3, 0.4);
      tags.curve.visible = speed > 0 && t > 0.1;
      S.say(
        speed === 0
          ? "The train is still, so the rider and the watcher both see the ball fall straight down."
          : "The rider sees the ball fall straight down; the watcher on the platform sees a curve. Both are right: the path depends on who watches.",
      );
    };
    S.slider("Train speed", [0, 6, speed, 0.5], " m/s", (v) => {
      speed = v;
      play?.again();
    });
    S.toggle("Ride inside", false, (on) => {
      inside = on;
      if (play) show(play.now());
    });
    play = n42Play(S, "Clock", FALL, " s", show, 0.2);
    life4Lift(S);
  },
};

// ---------- physics of sport ----------
// a playing field seen from high up at one side
const n42Field = (S, sky, ground) => {
  motRoom(S, sky, ground);
  c2Look(S, [0, 8.8, 11], [0, 0.3, 0], 5, 26);
};

SIMS["spin-curve-ball"] = {
  title: "Curve ball: kick off the middle",
  run(S) {
    const { T, scene } = S,
      M = 0.4, // drawing units for a metre
      FAR = 25, // metres to the goal
      X0 = -5,
      ball = new T.Mesh(
        new T.SphereGeometry(0.34, 24, 16),
        new T.MeshStandardMaterial({
          map: simSkin(T, 128, 64, (g) => {
            g.fillStyle = "#fff";
            g.fillRect(0, 0, 128, 64);
            g.fillStyle = "#1c1c1c";
            for (let i = 0; i < 4; i++) g.fillRect(i * 32, 12, 14, 40);
          }),
        }),
      ),
      boot = simShape(T, new T.BoxGeometry(0.5, 0.22, 0.22), 0xd9342b, [0, 0.3, 0]),
      straight = n42Beads(S, scene, 24, 0.06, 0xffffff),
      curve = n42Beads(S, scene, 60, 0.08, 0xffd24a),
      push = simArrow(S, 0xe8663d, 0.08),
      tags = {
        ball: life4Name(S, "Spin ↺", [0, 0, 0]),
        push: life4Name(S, "Air push", [0, 0, 0], 0.58),
        boot: life4Name(S, "Kick here", [0, 0, 0], 0.58),
        straight: life4Name(S, "No spin: straight", [1.2, 0.5, 0.75], 0.58),
        goal: life4Name(S, "Goal", [4.9, 0.3, 2.7], 0.58),
      };
    let side = 0.7,
      play;
    n42Field(S, 0xbfe0f5, 0x4f9a4a);
    scene.add(ball, boot);
    for (const z of [-1.6, 1.6])
      scene.add(simShape(T, new T.CylinderGeometry(0.06, 0.06, 1.1, 8), 0xffffff, [5, 0.55, z]));
    scene.add(simShape(T, new T.BoxGeometry(0.1, 0.1, 3.3), 0xffffff, [5, 1.1, 0]));
    for (let i = 0; i < 24; i++) straight.put(i, X0 + (i / 23) * FAR * M, 0.08, 0);
    straight.show(24);
    // the air push on a spinning ball, made simple: the sideways drift grows with the square of the distance gone
    const drift = (m) => -0.0064 * side * m * m * M,
      high = (u) => 0.34 + 1.4 * u * (1 - u);
    const show = (u) => {
      const n = Math.max(1, Math.round(u * 60)),
        x = X0 + u * FAR * M,
        z = drift(u * FAR);
      for (let i = 0; i < n; i++) {
        const w = (u * i) / Math.max(1, n - 1);
        curve.put(i, X0 + w * FAR * M, 0.08, drift(w * FAR));
      }
      curve.show(n);
      ball.position.set(x, high(u), z);
      ball.rotation.y = side * u * 40;
      boot.position.set(X0 - 0.62, 0.3, side * 0.22);
      push.set(x, high(u), z, 0, 0, -side * 1.5);
      tags.ball.userData.set(Math.abs(side) < 0.05 ? "No spin" : side > 0 ? "Spin ↺" : "Spin ↻");
      tags.ball.position.set(x - 0.2, high(u), z + (side < 0 ? -1.1 : 1.1));
      tags.push.position.set(x - 0.2, high(u), z - side * 2.2);
      tags.push.visible = Math.abs(side) > 0.05;
      tags.boot.position.set(X0 + 0.2, 0.3, 1.5);
      S.say(
        Math.abs(side) < 0.05
          ? "Kicked through the middle, the ball does not spin, so it flies straight."
          : `Kicked on the ${side > 0 ? "right" : "left"} side, the ball spins, and the air pushes the spinning ball to the kicker's ${side > 0 ? "left" : "right"}. (Air push made simple.)`,
      );
    };
    S.slider("Kick side", [-1, 1, side, 0.1], "", (v) => {
      side = v;
      play?.again();
    });
    play = n42Play(S, "Flight", 1, "", show, 0.45);
    life4Lift(S);
  },
};

SIMS["cricket-swing-seam"] = {
  title: "Swing: the seam bends a cricket ball",
  run(S) {
    const { T, scene } = S,
      X0 = -5, // a 20 m pitch drawn 10 units long
      BIG = 3, // the sideways move is drawn this many times bigger
      ball = new T.Group(),
      straight = n42Beads(S, scene, 20, 0.06, 0xffffff),
      curve = n42Beads(S, scene, 50, 0.08, 0xffd24a),
      push = simArrow(S, 0xe8663d, 0.08),
      tags = {
        ball: life4Name(S, "Seam", [0, 0, 0]),
        push: life4Name(S, "Air push", [0, 0, 0], 0.58),
        swing: life4Name(S, "Swing 80 cm", [3.3, 3.2, -3]),
        idea: life4Name(S, "One leading idea", [-3, 3.2, -3], 0.58),
      };
    let seam = 20, // degrees
      speed = 110, // km an hour
      play;
    n42Field(S, 0xbfe0f5, 0x4f9a4a);
    ball.add(
      simShape(T, new T.SphereGeometry(0.34, 24, 16), 0xa3151b, [0, 0, 0]),
      simShape(T, new T.TorusGeometry(0.34, 0.035, 8, 40), 0xf5f0df, [0, 0, 0]),
    );
    scene.add(ball, simShape(T, new T.BoxGeometry(10.6, 0.04, 1.6), 0xd9c08a, [0, 0.02, 0]));
    for (const x of [-5, 5])
      for (const z of [-0.12, 0, 0.12])
        scene.add(simShape(T, new T.CylinderGeometry(0.03, 0.03, 0.7, 6), 0xf5f0df, [x, 0.35, z]));
    life4Name(S, "Bowler", [-4.9, 0.3, -2.6], 0.58);
    life4Name(S, "Batter", [4.9, 0.3, -2.6], 0.58);
    for (let i = 0; i < 20; i++) straight.put(i, X0 + (i / 19) * 10, 0.08, 0);
    straight.show(20);
    // how far the ball swings by the batter's end, in metres: most with the seam near 20° and a middling speed (a rough
    // fit to wind tunnel tests of new balls)
    const swing = () => {
      const a = Math.abs(seam),
        byAngle = a <= 20 ? Math.sin(((a / 20) * Math.PI) / 2) : 1 - (0.3 * (a - 20)) / 10,
        bySpeed =
          speed <= 110
            ? simMix(0.6, 1, (speed - 80) / 30)
            : speed <= 130
              ? simMix(1, 0.6, (speed - 110) / 20)
              : simMix(0.6, 0.15, (speed - 130) / 20);
      return 0.8 * byAngle * bySpeed * Math.sign(seam);
    };
    const show = (u) => {
      const far = swing(),
        n = Math.max(1, Math.round(u * 50)),
        z = far * u * u * 0.5 * BIG,
        x = X0 + u * 10,
        y = 0.4 + 0.9 * Math.abs(Math.cos(u * 2.2));
      for (let i = 0; i < n; i++) {
        const w = (u * i) / Math.max(1, n - 1);
        curve.put(i, X0 + w * 10, 0.08, far * w * w * 0.5 * BIG);
      }
      curve.show(n);
      ball.position.set(x, y, z);
      ball.rotation.y = (-seam * Math.PI) / 180;
      push.set(x, y, z, 0, 0, far * 2);
      tags.ball.position.set(x - 0.2, y, z + (far > 0 ? -1.1 : 1.1));
      tags.push.position.set(x - 0.2, y, z + far * 2.2 + 0.8 * Math.sign(far));
      tags.push.visible = Math.abs(far) > 0.05;
      tags.swing.userData.set(`Swing ${Math.round(Math.abs(far) * 100)} cm`);
      S.say(
        seam === 0
          ? "With the seam straight, the air leaves both sides of the ball alike, so the ball goes straight."
          : `The seam roughens the air on one side, so the air pushes the ball toward that side: ${Math.round(Math.abs(far) * 100)} cm here, drawn 3 times bigger. ${speed > 130 ? "A very fast ball swings less this way." : "This is one leading idea; people still test it."}`,
      );
    };
    S.slider("Seam angle", [-30, 30, seam, 5], "°", (v) => {
      seam = v;
      play?.again();
    });
    S.slider("Speed", [80, 150, speed, 5], " km/h", (v) => {
      speed = v;
      play?.again();
    });
    play = n42Play(S, "Flight", 1, "", show, 0.5);
    life4Lift(S);
  },
};

SIMS["chappal-grip-tilt"] = {
  title: "Grip number: tilt until the chappal slips",
  run(S) {
    const { T, scene } = S,
      HX = -4.6,
      HY = 0.5,
      LONG = 8,
      GROUNDS = [
        ["Bare board", 0.5, 0xc79a5b],
        ["Rough cover", 0.8, 0x6b4a2e],
        ["Powder", 0.25, 0xf2efe6],
      ],
      board = new T.Group(),
      cover = simShape(T, new T.BoxGeometry(LONG, 0.06, 2.4), GROUNDS[0][2], [LONG / 2, 0.13, 0]),
      chappal = new T.Group(),
      run = new T.Mesh(new T.CylinderGeometry(0.04, 0.04, 1, 8), simMat(T, 0xffffff)),
      rise = new T.Mesh(new T.CylinderGeometry(0.04, 0.04, 1, 8), simMat(T, 0xffd24a)),
      pull = simArrow(S, 0xe8663d, 0.08),
      grip = simArrow(S, 0x2e9e4f, 0.08),
      tags = {
        run: life4Name(S, "Run", [0, 0, 0], 0.58),
        rise: life4Name(S, "Rise", [0, 0, 0], 0.58),
        pull: life4Name(S, "Pull down", [0, 0, 0], 0.58),
        grip: life4Name(S, "Grip", [0, 0, 0], 0.58),
        slope: life4Name(S, "Slope now 0.00", [-3.8, 6.95, 0], 0.58),
        number: life4Name(S, "Grip number 0.25", [-3.8, 5.75, 0], 0.58),
      };
    let tilt = 15,
      ground = 0,
      slid = 0,
      chips = [];
    n42Stage(S, 0xdfe9f2, 0x8a7a66);
    board.position.set(HX, HY, 0);
    board.add(simShape(T, new T.BoxGeometry(LONG, 0.2, 2.4), 0x9a6a3c, [LONG / 2, 0, 0]), cover, chappal);
    chappal.add(
      simShape(T, new T.BoxGeometry(1.9, 0.2, 0.8), 0x2f6fd0, [0, 0.1, 0]),
      simShape(T, new T.TorusGeometry(0.36, 0.05, 8, 20, Math.PI), 0xffd24a, [0.35, 0.2, 0]),
    );
    chappal.children[1].rotation.y = Math.PI / 2;
    scene.add(board, run, rise);
    const draw = () => {
      const th = (tilt * Math.PI) / 180,
        mu = GROUNDS[ground][1],
        slope = Math.tan(th),
        slips = slope > mu,
        cos = Math.cos(th),
        sin = Math.sin(th),
        along = 6.4 - slid * 5,
        cx = HX + along * cos - 0.9 * sin,
        cy = HY + along * sin + 0.9 * cos,
        end = new T.Vector3(HX + LONG * cos, HY + LONG * sin, 1.3),
        corner = new T.Vector3(end.x, HY, 1.3);
      board.rotation.z = th;
      chappal.position.set(along, 0.16, 0);
      cover.material.color.set(GROUNDS[ground][2]);
      simLay(T, run, new T.Vector3(HX, HY, 1.3), corner);
      simLay(T, rise, corner, end);
      rise.visible = tags.rise.visible = tilt > 3;
      tags.run.position.set((HX + end.x) / 2, HY - 0.05, 2.2);
      tags.rise.position.set(end.x + 0.95, (HY + end.y) / 2, 1.3);
      pull.set(cx, cy, 0.6, -cos * sin * 3.4, -sin * sin * 3.4, 0);
      grip.set(cx, cy, 0.6, cos * Math.min(sin, mu * cos) * 3.4, sin * Math.min(sin, mu * cos) * 3.4, 0);
      tags.pull.position.set(cx - cos * 1.6 - 0.5, cy - sin * 1.6 + 0.75, 0.6);
      tags.grip.position.set(cx + cos * 1.3 + 0.2, cy + sin * 1.3 + 0.7, 0.6);
      tags.pull.visible = tags.grip.visible = tilt > 5;
      tags.slope.userData.set(slips ? "It slips!" : `Slope now ${slope.toFixed(2)}`);
      tags.number.userData.set(`Grip number ${mu}`);
      chips.forEach((c, i) => c.setAttribute("aria-pressed", i === ground));
      S.say(
        slips
          ? `The slope (rise ÷ run) passed the grip number ${mu}, so the pull down the board beat the grip and the chappal slides.`
          : `Slope ${slope.toFixed(2)} is under the grip number ${mu}, so the chappal holds. ${ground === 2 ? "Carrom players powder the board to get this low grip." : "Kho-kho runners need a big grip number to turn."}`,
      );
      return slips;
    };
    S.slider("Tilt", [0, 45, tilt, 1], "°", (v) => {
      tilt = v;
      if (!draw()) slid = 0;
      else if (S.calm) slid = 1;
      draw();
    });
    chips = S.buttons(
      GROUNDS.map(([name], i) => [
        name,
        () => {
          ground = i;
          slid = 0;
          if (draw() && S.calm) slid = 1;
          draw();
        },
      ]),
    );
    S.frame((dt) => {
      if (S.calm || slid >= 1 || !draw()) return;
      slid = Math.min(1, slid + dt * (0.25 + 1.5 * (Math.tan((tilt * Math.PI) / 180) - GROUNDS[ground][1])));
      draw();
    });
    life4Lift(S);
  },
};

SIMS["kho-kho-turn"] = {
  title: "Kho-kho: leaning into the turn round the pole",
  run(S) {
    const { T, scene } = S,
      GROUNDS = [
        ["Dry mud", 0.7, 0xb98a5a],
        ["Mat", 0.9, 0x3f7fb5],
        ["Wet mud", 0.35, 0x75553a],
      ],
      floor = simShape(T, new T.CylinderGeometry(6.2, 6.2, 0.04, 48), GROUNDS[0][2], [0, 0.02, 0]),
      ring = new T.Mesh(new T.TorusGeometry(1, 0.02, 6, 80), new T.MeshBasicMaterial({ color: 0xffffff })),
      runner = n42Person(T, 0xe8663d),
      push = simArrow(S, 0x2e9e4f, 0.09),
      lean = new T.Vector3(),
      tags = {
        runner: life4Name(S, "Runner", [0, 0, 0]),
        push: life4Name(S, "Ground push", [0, 0, 0], 0.58),
        lean: life4Name(S, "Slips out!", [-3.4, 3.2, -3]),
        need: life4Name(S, "Needs 0.00, has 0.00", [2.9, 3.2, -3]),
      };
    let speed = 4,
      turn = 3,
      ground = 0,
      angle = 0.9,
      out = S.calm ? 1.2 : 0,
      chips = [];
    n42Field(S, 0xbfe0f5, 0x6b8f4e);
    ring.rotation.x = Math.PI / 2;
    ring.position.y = 0.06;
    scene.add(floor, ring, runner, simShape(T, new T.CylinderGeometry(0.09, 0.09, 1.3, 12), 0xf5f0df, [0, 0.65, 0]));
    life4Name(S, "Pole", [0, 1.9, 0], 0.58);
    const draw = () => {
      const need = (speed * speed) / (turn * 9.8),
        mu = GROUNDS[ground][1],
        slips = need > mu,
        cos = Math.cos(angle),
        sin = Math.sin(angle),
        far = slips ? out : 0,
        x = 0.8 * turn * cos - sin * far, // 1 m is drawn 0.8 units
        z = 0.8 * turn * sin + cos * far,
        tip = Math.atan(need);
      ring.scale.setScalar(0.8 * turn);
      runner.position.set(x, 0.04, z);
      runner.quaternion.setFromAxisAngle(lean.set(-sin, 0, cos), slips ? 0 : tip);
      push.set(x, 0.15, z, -cos * Math.min(mu, need) * 2, 0, -sin * Math.min(mu, need) * 2);
      floor.material.color.set(GROUNDS[ground][2]);
      tags.runner.position.set(x + cos * 1.3, 2.3, z + sin * 1.3);
      tags.push.position.set(x + cos * 1.5, 0.2, z + sin * 1.5 + 0.5);
      tags.lean.userData.set(slips ? "Slips out!" : `Lean ${Math.round((tip * 180) / Math.PI)}°`);
      tags.need.userData.set(`Needs ${need.toFixed(2)}, has ${mu}`);
      chips.forEach((c, i) => c.setAttribute("aria-pressed", i === ground));
      S.say(
        slips
          ? `This turn needs a grip of ${need.toFixed(2)}, but ${GROUNDS[ground][0].toLowerCase()} gives only about ${mu}. The feet slide and the runner goes straight on.`
          : `The runner leans in, and the ground pushes the feet toward the pole: that push makes the turn. Faster or tighter turns need more grip (rough numbers).`,
      );
      return slips;
    };
    S.slider("Speed", [2, 8, speed, 0.5], " m/s", (v) => {
      speed = v;
      draw();
    });
    S.slider("Turn size", [1, 4, turn, 0.5], " m", (v) => {
      turn = v;
      draw();
    });
    chips = S.buttons(
      GROUNDS.map(([name], i) => [
        name,
        () => {
          ground = i;
          draw();
        },
      ]),
    );
    S.frame((dt) => {
      if (S.calm) return;
      if (draw()) {
        out += dt * speed * 0.6;
        if (out > 3) out = 0;
      } else {
        out = 0;
        angle += (dt * speed * 0.5) / turn;
      }
      draw();
    });
    life4Lift(S);
  },
};

SIMS["gilli-danda-tumble"] = {
  title: "Gilli-danda: the tumbling gilli and its smooth arc",
  run(S) {
    const { T, scene } = S,
      M = 1.6, // drawing units for a metre
      X0 = -4.6,
      UP = 7, // metres a second
      ALONG = 4.2,
      LAST = (2 * UP) / 9.81,
      wood = simMat(T, 0xb07a3f, 0.6),
      makeGilli = (mat) => {
        const g = new T.Group(),
          body = new T.Mesh(new T.CylinderGeometry(0.14, 0.14, 0.9, 12), mat);
        body.rotation.z = Math.PI / 2;
        g.add(body);
        for (const side of [-1, 1]) {
          const end = new T.Mesh(new T.ConeGeometry(0.14, 0.38, 12), side > 0 ? simMat(T, 0xff4f6d) : mat);
          end.rotation.z = (-side * Math.PI) / 2;
          end.position.x = side * 0.64;
          g.add(end);
        }
        scene.add(g);
        return g;
      },
      gilli = makeGilli(wood),
      ghosts = [1, 2, 3, 4, 5].map(() => makeGilli(simMat(T, 0xb07a3f, 0.6, { transparent: true, opacity: 0.35 }))),
      middle = n42Beads(S, scene, 60, 0.06, 0xffffff),
      tip = n42Beads(S, scene, 160, 0.055, 0xff8a5c),
      child = n42Person(T, 0x2e8f6b),
      tags = {
        gilli: life4Name(S, "Gilli", [0, 0, 0]),
        middle: life4Name(S, "Middle: smooth", [-0.2, 6.2, 0], 0.6),
        tip: life4Name(S, "Tip: loops", [3.6, 5.2, 0], 0.6),
      };
    let spin = 3, // turns a second
      tipOn = true,
      play;
    n42Stage(S, 0xbfe0f5, 0x9a8a5a);
    scene.add(simAt(child, -6.2, 0, 0), simRod(T, [-5.9, 1.1, 0.3], [-5, 1.9, 0.3], 0.05, wood));
    life4Name(S, "Danda", [-5.6, 2.5, 0.3], 0.58);
    const at = (s) => [X0 + ALONG * s * M, 0.7 + (UP * s - 4.905 * s * s) * M, s * spin * 2 * Math.PI],
      place = (g, s) => {
        const [x, y, turn] = at(s);
        g.position.set(x, y, 0);
        g.rotation.z = turn;
      };
    const show = (t) => {
      const n = Math.max(1, Math.round((t / LAST) * 160));
      for (let i = 0; i < n; i++) {
        const [x, y, turn] = at((t * i) / Math.max(1, n - 1));
        tip.put(i, x + 0.83 * Math.cos(turn), y + 0.83 * Math.sin(turn), 0.1);
        if (i < 60) middle.put(i, ...at((t * i) / Math.max(1, Math.min(n, 60) - 1)).slice(0, 2), 0.1);
      }
      tip.show(tipOn ? n : 0);
      middle.show(Math.min(n, 60));
      place(gilli, t);
      ghosts.forEach((g, k) => {
        g.visible = t > ((k + 1) * LAST) / 6 + 0.05;
        place(g, ((k + 1) * LAST) / 6);
      });
      tags.gilli.position.set(gilli.position.x, gilli.position.y + 1.25, 0);
      tags.tip.visible = tipOn && spin > 0;
      S.say(
        spin === 0
          ? "With no spin, the whole gilli flies along one smooth arc, like a thrown ball."
          : "The gilli tumbles, yet its middle flies along one smooth arc, like a thrown ball. Only the ends loop round it. (Gilli drawn big.)",
      );
    };
    S.slider("Spin", [0, 6, spin, 0.5], " turns/s", (v) => {
      spin = v;
      if (play) show(play.now());
    });
    S.toggle("Tip path", true, (on) => {
      tipOn = on;
      if (play) show(play.now());
    });
    play = n42Play(S, "Clock", +LAST.toFixed(2), " s", show, 0.4);
    life4Lift(S);
  },
};

SIMS["soft-hands-catch"] = {
  title: "Soft hands: why catchers pull their hands back",
  run(S) {
    const { T, scene } = S,
      M = 2.4, // drawing units for a metre
      HX = -1.2,
      HY = 3,
      fielder = n42Person(T, 0x2f6fd0),
      ball = simShape(T, new T.SphereGeometry(0.2, 20, 14), 0xa3151b, [0, HY, 0]),
      hands = simShape(T, new T.BoxGeometry(0.16, 0.6, 0.9), 0x8d5a3b, [0, HY, 0]),
      arms = [-0.45, 0.45].map((z) => ({
        z,
        rod: new T.Mesh(new T.CylinderGeometry(0.09, 0.09, 1, 8), simMat(T, 0x2f6fd0)),
      })),
      bar = simShape(T, new T.BoxGeometry(0.7, 1, 0.7), 0xe8663d, [5, 0, 0]),
      tags = {
        ball: life4Name(S, "Ball", [0, 0, 0]),
        hands: life4Name(S, "Hands", [0, 0, 0]),
        back: life4Name(S, "Back 40 cm", [0, 0, 0], 0.58),
        push: life4Name(S, "Push on hands", [4.4, 0, 0], 0.58),
        kilo: life4Name(S, "like 1000 kg", [4.4, 0, 0], 0.58),
      };
    let back = 5, // centimetres
      speed = 20; // metres a second
    n42Stage(S, 0xbfe0f5, 0x4f9a4a, 12, 2.8);
    fielder.scale.setScalar(2);
    scene.add(simAt(fielder, -3.6, 0, 0), ball, hands, bar, ...arms.map((a) => a.rod));
    const show = (u) => {
      const d = back / 100,
        w = simClamp(u - 1),
        moved = d * (2 * w - w * w) * M,
        push = (0.16 * speed * speed) / (2 * d), // newtons, for a 160 g cricket ball stopped evenly
        tall = Math.min(4.6, push / 220),
        hx = HX - moved;
      ball.position.x = u < 1 ? simMix(6.4, HX + 0.28, u) : hx + 0.28;
      hands.position.x = hx;
      for (const a of arms) simLay(T, a.rod, new T.Vector3(-3.6, 2.7, a.z), new T.Vector3(hx, HY, a.z));
      bar.scale.y = tall;
      bar.position.y = tall / 2;
      tags.ball.position.set(ball.position.x + 0.3, HY + 0.7, 0);
      tags.hands.position.set(hx - 0.5, HY - 0.95, 0.6);
      tags.back.userData.set(`Back ${back} cm`);
      tags.back.position.set(HX - 0.4, HY + 1.6, 0);
      tags.push.position.y = tall + 1.25;
      tags.kilo.userData.set(`like ${Math.round(push / 9.8)} kg`);
      tags.kilo.position.y = tall + 0.55;
      S.say(
        `Stopping the ball over ${back} cm makes a push on the hands like holding ${Math.round(push / 9.8)} kg. ${back >= 20 ? "Soft hands that move back make the push small." : "Stiff hands stop the ball at once: a big push that stings."}`,
      );
    };
    const play = n42Play(S, "Moment", 2, "", show, 0.9);
    S.slider("Hands go back", [2, 40, back, 1], " cm", (v) => {
      back = v;
      play.again();
    });
    S.slider("Ball speed", [5, 25, speed, 1], " m/s", (v) => {
      speed = v;
      play.again();
    });
    life4Lift(S);
  },
};

// ---------- fractals and spirals ----------
// the dark sheet behind a drawing on a board
const n42Paper = ({ g, W, H }) => {
  g.clearRect(0, 0, W, H);
  g.fillStyle = "#0e1a36";
  g.fillRect(0, 0, W, H);
};

SIMS["koch-curve-grow"] = {
  title: "The Koch curve: a line that keeps getting longer",
  run(S) {
    const board = n42Board(S, 12.4, 6.6, 1024),
      A = [70, 430],
      B = [954, 430],
      tags = {
        long: life4Name(S, "Length 113.8 cm", board.at(512, 48)),
        start: life4Name(S, "Start", board.at(70, 480), 0.58),
        end: life4Name(S, "End", board.at(954, 480), 0.58),
      };
    let steps = 3,
      zoom = 1;
    // one step: every straight piece a-b becomes four pieces with a bump in the middle
    const bump = (a, b, n, out) => {
      if (!n) return out.push(b);
      const dx = (b[0] - a[0]) / 3,
        dy = (b[1] - a[1]) / 3,
        p = [a[0] + dx, a[1] + dy],
        q = [a[0] + 2 * dx, a[1] + 2 * dy],
        top = [(a[0] + b[0]) / 2 + (dy * Math.sqrt(3)) / 2, (a[1] + b[1]) / 2 - (dx * Math.sqrt(3)) / 2];
      bump(a, p, n - 1, out);
      bump(p, top, n - 1, out);
      bump(top, q, n - 1, out);
      bump(q, b, n - 1, out);
    };
    const draw = () => {
      const { g } = board,
        pts = [A],
        piece = (884 / 3 ** steps) * zoom; // how long one straight piece is drawn, in dots
      bump(A, B, steps, pts);
      n42Paper(board);
      g.strokeStyle = "#ffd24a";
      g.lineWidth = 5;
      g.lineJoin = "round";
      g.beginPath();
      pts.forEach(([x, y], i) => g[i ? "lineTo" : "moveTo"](A[0] + (x - A[0]) * zoom, A[1] + (y - A[1]) * zoom));
      g.stroke();
      board.done();
      tags.long.userData.set(`Length ${+(27 * (4 / 3) ** steps).toFixed(1)} cm`);
      tags.end.visible = zoom < 1.05;
      S.say(
        zoom < 1.05
          ? steps
            ? `Step ${steps}: every straight piece grew a bump, so the line is one third longer than before. The ends stay 27 cm apart.`
            : "A straight line, 27 cm long. Each step puts a bump on every straight piece."
          : piece > 60
            ? `Zoomed in, you see straight pieces: this drawing stops at step ${steps}. The maths curve never stops; a real fern or coast does.`
            : "Zoomed in, a small part looks just like the whole curve. That is what makes a fractal.",
      );
    };
    S.slider("Steps", [0, 5, steps, 1], "", (v) => {
      steps = v;
      draw();
    });
    S.slider("Zoom", [1, 9, zoom, 0.5], "×", (v) => {
      zoom = v;
      draw();
    });
    life4Lift(S);
  },
};

SIMS["chaos-game-dots"] = {
  title: "The chaos game: a pattern from a die",
  run(S) {
    const board = n42Board(S, 12.4, 6.6, 1024),
      CORNERS = [
        [512, 70, "#ff8a5c"],
        [170, 500, "#6cc4ff"],
        [854, 500, "#8be07b"],
      ],
      newest = life4Name(S, "Newest dot", [0, 0, 0], 0.58);
    let dots = 1500,
      jump = 0.5;
    life4Name(S, "Die 1 or 2", board.at(512, 28), 0.58);
    life4Name(S, "Die 3 or 4", board.at(120, 528), 0.58);
    life4Name(S, "Die 5 or 6", board.at(904, 528), 0.58);
    const draw = () => {
      const { g } = board,
        die = simRandom(7);
      let x = 420,
        y = 330,
        to = CORNERS[0];
      n42Paper(board);
      for (let i = 0; i < dots; i++) {
        to = CORNERS[Math.floor(die() * 3)];
        x += (to[0] - x) * jump;
        y += (to[1] - y) * jump;
        g.fillStyle = to[2];
        g.fillRect(x - 1.5, y - 1.5, 3, 3);
      }
      g.strokeStyle = "#fff";
      g.lineWidth = 2;
      g.beginPath();
      g.moveTo(x, y);
      g.lineTo(to[0], to[1]);
      g.stroke();
      g.fillStyle = "#fff";
      g.beginPath();
      g.arc(x, y, 7, 0, 7);
      g.fill();
      for (const [cx, cy, colour] of CORNERS) {
        g.fillStyle = colour;
        g.beginPath();
        g.arc(cx, cy, 11, 0, 7);
        g.fill();
      }
      board.done();
      newest.position.set(...board.at(x + (x < 512 ? -90 : 90), y - 26));
      S.say(
        dots < 40
          ? "Roll the die, go part of the way to that corner and make a dot. So far the dots look scattered."
          : Math.abs(jump - 0.5) < 0.01
            ? "Each dot goes half way to the corner the die picks. Chance picks, yet the same triangle of triangles appears every time: this one is exact maths."
            : jump > 0.5
              ? "Jumping more than half way leaves bigger gaps between the small triangles."
              : "Jumping less than half way smears the dots together. Only half way gives clean triangles.",
      );
    };
    S.slider("Dots", [3, 6000, dots, 1], "", (v) => {
      dots = v;
      draw();
    });
    S.slider("Jump", [0.3, 0.7, jump, 0.05], "", (v) => {
      jump = v;
      draw();
    });
    life4Lift(S);
  },
};

SIMS["coast-ruler-walk"] = {
  title: "How long is the coast? It depends on the ruler",
  run(S) {
    const board = n42Board(S, 12.4, 6.6, 1024),
      KM = 600 / 944, // kilometres in one dot of the board
      coast = [],
      long = life4Name(S, "Coast: 1234 km", board.at(512, 48));
    let ruler = 100,
      boxes = false;
    // a made-up crinkly coast: start with a straight line and push the middle of every piece up or down, again and again
    (() => {
      const rnd = simRandom(5),
        high = new Float32Array(1025);
      for (let step = 512, push = 70; step >= 1; step /= 2, push *= 0.8)
        for (let i = step; i < 1025; i += step * 2)
          high[i] = (high[i - step] + high[i + step]) / 2 + (rnd() - 0.5) * 2 * push;
      for (let i = 0; i < 1025; i++) coast.push([40 + (i * 944) / 1024, 300 + high[i]]);
    })();
    life4Name(S, "Sea", board.at(140, 110), 0.58);
    life4Name(S, "Land", board.at(140, 505), 0.58);
    life4Name(S, "A made-up coast", board.at(800, 505), 0.58);
    const draw = () => {
      const { g, W, H } = board,
        size = ruler / KM,
        stops = [coast[0]];
      n42Paper(board);
      g.fillStyle = "#3f8f5a";
      g.beginPath();
      g.moveTo(0, H);
      g.lineTo(0, coast[0][1]);
      coast.forEach(([x, y]) => g.lineTo(x, y));
      g.lineTo(W, coast[1024][1]);
      g.lineTo(W, H);
      g.fill();
      // walk the ruler along the coast: each step ends at the first place that is one ruler away from the last
      for (const p of coast) {
        const at = stops[stops.length - 1];
        if (Math.hypot(p[0] - at[0], p[1] - at[1]) >= size) stops.push(p);
      }
      const at = stops[stops.length - 1],
        rest = Math.hypot(coast[1024][0] - at[0], coast[1024][1] - at[1]),
        km = Math.round(((stops.length - 1) * size + rest) * KM);
      let touched = 0;
      if (boxes) {
        const seen = new Set(coast.map(([x, y]) => Math.floor(x / size) + ":" + Math.floor(y / size)));
        touched = seen.size;
        g.fillStyle = "rgba(255,138,92,.5)";
        g.strokeStyle = "rgba(255,255,255,.55)";
        g.lineWidth = 1;
        for (const key of seen) {
          const [bx, by] = key.split(":").map(Number);
          g.fillRect(bx * size, by * size, size, size);
          g.strokeRect(bx * size, by * size, size, size);
        }
      } else {
        g.lineWidth = 5;
        [...stops, coast[1024]].forEach((p, i, all) => {
          if (!i) return;
          g.strokeStyle = i % 2 ? "#ffd24a" : "#fff";
          g.beginPath();
          g.moveTo(...all[i - 1]);
          g.lineTo(...p);
          g.stroke();
        });
      }
      board.done();
      long.userData.set(boxes ? `Boxes: ${touched}` : `Coast: ${km} km`);
      S.say(
        boxes
          ? `${touched} boxes ${ruler} km wide touch the coast. Halve the box: a straight line doubles the count, a crinkly coast goes up by more.`
          : ruler <= 20
            ? `With a ${ruler} km ruler the coast is ${km} km. A ruler smaller than a pebble stops making sense, so a coast has no single true length.`
            : ruler <= 50
              ? `With a ${ruler} km ruler the coast is ${km} km. India's coast was 7,516 km in older books and is 11,098 km on newer, finer maps.`
              : `With a ${ruler} km ruler this coast is ${km} km long. A shorter ruler goes into more bays, so the same coast measures longer.`,
      );
    };
    S.slider("Ruler", [10, 200, ruler, 10], " km", (v) => {
      ruler = v;
      draw();
    });
    S.toggle("Count boxes", false, (on) => {
      boxes = on;
      draw();
    });
    life4Lift(S);
  },
};

SIMS["stick-and-wander"] = {
  title: "Stick and wander: branches with no plan",
  run(S) {
    const board = n42Board(S, 12.4, 6.6, 1024),
      N = 101, // cells across the square
      MID = 50,
      LEFT = 512 - (N * 5) / 2;
    let sticky = 1,
      stuck = [],
      play;
    life4Name(S, "Seed: white", board.at(120, 180), 0.58);
    life4Name(S, "First: blue", board.at(120, 60), 0.58);
    life4Name(S, "Last: yellow", board.at(120, 120), 0.58);
    // every walker starts on a ring round the cluster, steps by chance, and stays where it first touches and sticks
    const grow = () => {
      const full = new Uint8Array(N * N),
        rnd = simRandom(11),
        touches = (x, y) =>
          full[y * N + x - 1] || full[y * N + x + 1] || full[(y - 1) * N + x] || full[(y + 1) * N + x];
      let reach = 0;
      full[MID * N + MID] = 1;
      stuck = [[MID, MID]];
      while (reach < 46) {
        const a = rnd() * 2 * Math.PI;
        let x = Math.round(MID + (reach + 4) * Math.cos(a)),
          y = Math.round(MID + (reach + 4) * Math.sin(a));
        for (let step = 0; step < 20000; step++) {
          if (touches(x, y) && rnd() < sticky) {
            full[y * N + x] = 1;
            stuck.push([x, y]);
            reach = Math.max(reach, Math.hypot(x - MID, y - MID));
            break;
          }
          const way = Math.floor(rnd() * 4),
            nx = x + (way === 0) - (way === 1),
            ny = y + (way === 2) - (way === 3);
          if (Math.hypot(nx - MID, ny - MID) > reach + 9) break;
          if (!full[ny * N + nx]) (x = nx), (y = ny);
        }
      }
    };
    const show = (v) => {
      const { g } = board,
        n = Math.max(1, Math.round((v / 100) * stuck.length));
      n42Paper(board);
      for (let i = 0; i < n; i++) {
        g.fillStyle = `hsl(${210 - (160 * i) / stuck.length},90%,62%)`;
        g.fillRect(LEFT + stuck[i][0] * 5, stuck[i][1] * 5, 5, 5);
      }
      g.fillStyle = "#fff";
      g.fillRect(LEFT + MID * 5 - 2, MID * 5 - 2, 9, 9);
      board.done();
      S.say(
        sticky > 0.8
          ? "Each walker wanders by chance and sticks where it first touches. Tips that stick out catch the most, so branches grow with no plan."
          : "Less sticky walkers slip deeper in before they stick, so the branches are fatter. Frost on glass looks roughly like this, not exactly.",
      );
    };
    S.slider("Sticky", [0.1, 1, sticky, 0.3], "", (v) => {
      sticky = v;
      grow();
      play?.again();
    });
    play = n42Play(S, "Grown", 100, " %", show, 25);
    life4Lift(S);
  },
};

SIMS["leaf-staircase"] = {
  title: "The leaf staircase: how far does each leaf turn?",
  run(S) {
    const { T, scene } = S,
      LIT = new T.Color(0x6fd46a),
      DIM = new T.Color(0x2b6338),
      leaves = Array.from({ length: 14 }, () => {
        const arm = new T.Group(),
          leaf = simShape(T, new T.SphereGeometry(1, 20, 12), 0x6fd46a, [1.45, 0, 0]);
        leaf.scale.set(1.15, 0.06, 0.52);
        arm.add(leaf);
        scene.add(arm);
        return { arm, leaf };
      }),
      light = simArrow(S, 0xffd24a, 0.08),
      tags = {
        shade: life4Name(S, "In shade: 14 of 14", [-4.4, 5.2, -3], 0.58),
        newest: life4Name(S, "Newest leaf", [0, 0, 0], 0.58),
        oldest: life4Name(S, "Oldest leaf", [0, 0, 0], 0.58),
      };
    let turn = 137.5,
      count = 9,
      chips = [];
    c2Look(S, [0, 13.4, 10.6], [0, 3, 0], 5, 26);
    scene.add(simShape(T, new T.CylinderGeometry(0.12, 0.16, 6.6, 12), 0x8a6a3c, [0, 3.3, 0]));
    light.set(4.2, 6.2, -2, 0, -1.6, 0);
    life4Name(S, "Light", [5.3, 5.5, -2], 0.58);
    const draw = () => {
      let dim = 0;
      leaves.forEach(({ arm, leaf }, i) => {
        arm.visible = i < count;
        arm.position.y = 0.5 + i * 0.44;
        arm.rotation.y = (-i * turn * Math.PI) / 180;
        // a simple count: light comes from straight above, and only the six leaves next above can shade a leaf
        let shaded = false;
        for (let j = i + 1; j < Math.min(count, i + 7); j++) {
          const apart = Math.abs((((((j - i) * turn) % 360) + 540) % 360) - 180);
          if (apart < 22) shaded = true;
        }
        leaf.material.color.copy(shaded ? DIM : LIT);
        dim += shaded && i < count;
      });
      const top = ((count - 1) * turn * Math.PI) / 180;
      tags.newest.position.set(Math.cos(top) * 2.6, 0.9 + count * 0.44, Math.sin(top) * 2.6);
      tags.oldest.position.set(2.6, 0.1, 0.9);
      tags.shade.userData.set(`In shade: ${dim} of ${count}`);
      chips.forEach((c) => c.setAttribute("aria-pressed", +c.dataset.turn === turn));
      S.say(
        turn === 180
          ? "A half turn: every leaf sits right over the leaf two below, in two rows. Grasses grow like this."
          : turn === 120
            ? "A third of a turn: three rows, and each leaf sits right over the leaf three below."
            : turn === 144
              ? "Two fifths of a turn: five rows, and each leaf sits over the leaf five below. Many plants turn like this."
              : turn === 137.5
                ? "A turn of 137.5° never puts one leaf exactly over another, so the leaves share the light. Not every plant turns this much."
                : `${dim} of ${count} leaves sit under a leaf close above. (A simple count, with light from straight above.)`,
      );
    };
    const slider = S.slider("Turn", [90, 180, turn, 0.5], "°", (v) => {
      turn = v;
      draw();
    });
    S.slider("Leaves", [4, 14, count, 1], "", (v) => {
      count = v;
      draw();
    });
    chips = S.buttons(
      [
        ["½", 180],
        ["⅓", 120],
        ["⅖", 144],
        ["137.5°", 137.5],
      ].map(([name, v]) => [name, () => slider.set(v)]),
    );
    [180, 120, 144, 137.5].forEach((v, i) => (chips[i].dataset.turn = v));
    draw();
    life4Lift(S);
  },
};

SIMS["romanesco-cones"] = {
  title: "Romanesco: buds on buds on buds",
  run(S) {
    const { T, scene } = S,
      BUDS = [34, 16, 9], // how many buds a cone of each round carries
      SHADES = [0x86b63a, 0xa3cf47, 0xbfe05a, 0xdcf07a],
      geo = new T.ConeGeometry(1, 1.5, 10).translate(0, 0.75, 0),
      head = new T.InstancedMesh(geo, simMat(T, 0xffffff, 0.75), 5500),
      rounds = [[], [], [], []], // the cones of each round, as where and how big they are
      up = new T.Vector3(0, 1, 0),
      shade = new T.Color(),
      tags = {
        bud: life4Name(S, "Bud: a small copy", [0, 0, 0], 0.58),
        small: life4Name(S, "Bud on a bud", [0, 0, 0], 0.58),
      };
    let turn = 137.5,
      shown = 2;
    c2Look(S, [0, 5.2, 9.6], [0, 3, 0], 4, 20);
    scene.add(head);
    life4Name(S, "Whole head", [0, 5.2, 0], 0.58);
    const grow = (at, round) => {
      rounds[round].push(at);
      if (round === 3) return;
      const n = BUDS[round];
      for (let k = 1; k <= n; k++) {
        const far = 0.14 + 0.86 * (k / n), // how far down the side from the tip
          a = (k * turn * Math.PI) / 180,
          lean = new T.Quaternion().setFromUnitVectors(
            up,
            new T.Vector3(1.5 * Math.cos(a), 1, 1.5 * Math.sin(a)).normalize(),
          );
        grow(
          at
            .clone()
            .multiply(
              new T.Matrix4().compose(
                new T.Vector3(far * Math.cos(a), 1.5 * (1 - far), far * Math.sin(a)),
                lean,
                new T.Vector3().setScalar(0.08 + 0.24 * far),
              ),
            ),
          round + 1,
        );
      }
    };
    const draw = () => {
      let n = 0;
      rounds.forEach((list) => (list.length = 0));
      grow(new T.Matrix4().makeScale(2.4, 2.4, 2.4).setPosition(0, 1.1, 0), 0);
      rounds.slice(0, shown + 1).forEach((list, round) =>
        list.forEach((at) => {
          head.setMatrixAt(n, at);
          head.setColorAt(n++, shade.set(SHADES[round]));
        }),
      );
      head.count = n;
      head.instanceMatrix.needsUpdate = true;
      head.instanceColor.needsUpdate = true;
      tags.bud.visible = shown > 0;
      tags.small.visible = shown > 1;
      tags.bud.position.set(3.4, 2.6, 1.2);
      tags.small.position.set(-3.3, 3.9, 1.2);
      S.say(
        shown === 0
          ? "One plain cone. Add a round to grow buds on the cone."
          : Math.abs(turn - 137.5) > 1
            ? "With this turn between buds, the buds line up in rays or leave gaps. Near 137.5° they pack in neat spirals."
            : shown === 1
              ? "Every bud is a small cone: a copy of the whole head. Each new bud turns 137.5° from the last."
              : "Each bud carries smaller buds of the same shape. A real Romanesco stops after about 4 rounds; a maths fractal never stops.",
      );
    };
    S.slider("Turn", [120, 150, turn, 2.5], "°", (v) => {
      turn = v;
      draw();
    });
    S.slider("Rounds", [0, 3, shown, 1], "", (v) => {
      shown = v;
      draw();
    });
    life4Lift(S);
  },
};
