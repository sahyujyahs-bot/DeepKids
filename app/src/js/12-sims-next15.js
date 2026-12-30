/* 3D scenes, set "next15": flight (how a plane turns, a spinning seed, geese in a V, shapes in the wind, air molecules under
   a wing), the story of life (copying a chain, a hot vent, a soap skin, a warm pool, the bush of life, how small the first
   cells were) and how places change (seeds waiting in soil, a starfish shore, the wolves of Yellowstone, a lake that tips).
   Lists: app/content/3d_sims/batch03.md and batch04.md. Engine: 12-sim-engine.js. Pieces from other files: life4Name,
   life4Lift (12-sims-life4.js), waveDots, waveClock (12-sims-waves.js), w2Sign, w2Line (12-sims-waves2.js), elfChosen
   (12-sims-earthlife.js) and the shared pieces (12-sims-00-shared.js). */

// ---- Pieces the scenes here share --------------------------------------------------------------------------------------
// the view: `far` from the middle of the scene (0, 0, 0), looking down by `tilt` and from the side by `turn`, with the action
// kept in the top two thirds of the picture. At far = 12 the clear part is about 12.5 across and 6 high. Call it after the
// name tags are made, so that they are sized for the view. `up` is how high the middle of the view is
const n15View = (S, far = 12, tilt = 0, turn = 0, up = 0) => {
  S.camera.position.set(
    far * Math.cos(tilt) * Math.sin(turn),
    up + far * Math.sin(tilt),
    far * Math.cos(tilt) * Math.cos(turn),
  );
  S.orbit.target.set(0, up, 0);
  S.orbit.minDistance = far * 0.6;
  S.orbit.maxDistance = far * 1.6;
  life4Lift(S);
};
// many small balls, each with a colour of its own: put(i, x, y, z, size, colour) places one (hide() puts it away), done()
// shows the change
const n15Balls = (T, count, r) => {
  const mesh = new T.InstancedMesh(new T.SphereGeometry(r, 10, 8), simMat(T, 0xffffff, 0.6), count),
    m = new T.Matrix4(),
    c = new T.Color();
  mesh.frustumCulled = false;
  mesh.userData.put = (i, x, y, z, size = 1, colour = 0xffffff) => {
    mesh.setMatrixAt(i, m.makeScale(size, size, size).setPosition(x, y, z));
    mesh.setColorAt(i, c.set(colour));
  };
  mesh.userData.hide = (i) => mesh.userData.put(i, 0, -99, 0, 0.001);
  mesh.userData.done = () => {
    mesh.instanceMatrix.needsUpdate = true;
    mesh.instanceColor.needsUpdate = true;
  };
  return mesh;
};
// a number that is always the same for the same two whole numbers, from 0 up to 1 (so a slider can go back and forth and
// show the same picture again)
const n15Dice = (a, b) => {
  let x = Math.imul((a * 374761393 + b * 668265263) | 0, 1274126177);
  x = Math.imul(x ^ (x >>> 13), 1274126177);
  return ((x ^ (x >>> 16)) >>> 0) / 4294967296;
};
// a flat slab of ground, water or rock
const n15Slab = (T, [w, h, d], color, at, extra) => simShape(T, new T.BoxGeometry(w, h, d), color, at, extra);

// ---- Pitch, roll and yaw (forces.flight) -----------------------------------------------------------------------------------
SIMS["pitch-roll-yaw"] = {
  title: "How a plane turns",
  run(S) {
    const { T, scene } = S,
      plane = new T.Group(),
      skin = simMat(T, 0xe8edf5, 0.5),
      orange = simMat(T, 0xff8a3d, 0.5),
      part = (geo, mat, x, y, z) => plane.add(simAt(new T.Mesh(geo, mat), x, y, z)),
      // a flap hinged along its front edge
      flap = (span, x, y, z, upright) => {
        const hinge = new T.Group();
        hinge.add(
          simAt(new T.Mesh(new T.BoxGeometry(0.5, upright ? span : 0.09, upright ? 0.09 : span), orange), -0.25, 0, 0),
        );
        hinge.position.set(x, y, z);
        plane.add(hinge);
        return hinge;
      },
      ailerons = [flap(1.9, -0.45, 0, 2.8), flap(1.9, -0.45, 0, -2.8)],
      elevators = [flap(1.2, -2.95, 0.1, 0.8), flap(1.2, -2.95, 0.1, -0.8)],
      rudder = flap(1.2, -2.95, 0.8, 0, true),
      path = waveDots(T, 10, 0xffd25a, 0.1),
      lift = simArrow(S, 0x6fe08a, 0.08),
      tags = {
        elevator: life4Name(S, "elevator", [0, 0, 0], 0.55),
        aileron: life4Name(S, "aileron", [0, 0, 0], 0.55),
        rudder: life4Name(S, "rudder", [0, 0, 0], 0.55),
        lift: life4Name(S, "lift", [0, 0, 0], 0.55),
        path: life4Name(S, "path ahead", [0, 0, 0]),
      },
      v = new T.Vector3(),
      at = (tag, x, y, z, up) => tag.position.copy(plane.localToWorld(v.set(x, y, z))).add(v.set(0, up, 0));
    let moved = "ailerons";
    const ctl = { elevator: 0, ailerons: 0, rudder: 0 };
    part(new T.CapsuleGeometry(0.42, 4.2, 6, 14).rotateZ(Math.PI / 2), skin, 0, 0, 0);
    part(new T.BoxGeometry(1.5, 0.12, 7.6), skin, 0.3, 0, 0);
    part(new T.BoxGeometry(0.9, 0.1, 2.8), skin, -2.5, 0.1, 0);
    part(new T.BoxGeometry(1.0, 1.3, 0.1), skin, -2.45, 0.75, 0);
    part(new T.SphereGeometry(0.3, 14, 10), simMat(T, 0x4fb0c6, 0.3), 1.5, 0.3, 0);
    plane.scale.setScalar(0.72);
    plane.position.set(-1.6, 0, 0);
    plane.rotation.order = "YZX";
    scene.add(plane, path);
    n15View(S, 12, 0.42, -0.75);
    const draw = () => {
      const pitch = ctl.elevator * 0.35,
        roll = ctl.ailerons * 0.6,
        yaw = ctl.rudder * 0.3;
      plane.rotation.set(roll, -yaw, pitch);
      ailerons[0].rotation.z = -ctl.ailerons * 0.5; // the right wing's flap goes up to roll right
      ailerons[1].rotation.z = ctl.ailerons * 0.5;
      elevators.forEach((e) => (e.rotation.z = -ctl.elevator * 0.5));
      rudder.rotation.y = ctl.rudder * 0.5;
      plane.updateMatrixWorld(true);
      // the path ahead: a tilted plane goes round a bend, a nose-up plane climbs
      let [x, y, z] = plane.localToWorld(v.set(2.9, 0, 0)).toArray(),
        heading = yaw;
      for (let i = 0; i < 10; i++) {
        heading += (0.3 * Math.tan(roll) + 0.05 * ctl.rudder) * 0.5;
        x += Math.cos(pitch) * Math.cos(heading) * 0.5;
        y += Math.sin(pitch) * 0.5;
        z += Math.cos(pitch) * Math.sin(heading) * 0.5;
        path.userData.put(i, x, y, z);
      }
      path.userData.done();
      tags.path.position.set(x, y + 0.7, z);
      const up = plane.localToWorld(v.set(0, 3.2, 0)).sub(plane.position);
      lift.set(...plane.position.toArray(), up.x, up.y, up.z);
      tags.lift.position.copy(plane.position).addScaledVector(up, 1.25);
      at(tags.aileron, -0.8, 0, 3.3, -0.75);
      at(tags.elevator, -3.3, 0.1, 1.4, -0.7);
      at(tags.rudder, -3.2, 1.5, 0, 0.75);
      const big = Math.abs(ctl[moved]) > 0.15;
      S.say(
        !big
          ? "Straight and level. Move one slider and watch which orange flap moves."
          : moved === "ailerons"
            ? "Ailerons: one flap up, one down. One wing lifts less and drops, so the plane rolls. The tilted lift then pulls the plane round the bend."
            : moved === "elevator"
              ? `The elevator tips the nose ${ctl.elevator > 0 ? "up, and the plane climbs" : "down, and the plane dives"}. This is pitch.`
              : "The rudder swings the nose sideways: yaw. It only tidies a turn. A plane turns by rolling, not like a boat.",
      );
    };
    const set = (name) => (x) => {
      if (ctl[name] !== x) moved = name;
      ctl[name] = x;
      draw();
    };
    S.slider("Ailerons (roll)", [-1, 1, 0.7, 0.1], "", set("ailerons"));
    S.slider("Elevator (pitch)", [-1, 1, 0, 0.1], "", set("elevator"));
    S.slider("Rudder (yaw)", [-1, 1, 0, 0.1], "", set("rudder"));
    moved = "ailerons";
    draw();
  },
};

// ---- Seed spinners (forces.flight) -----------------------------------------------------------------------------------------
const N15_DROP = 4; // metres the seeds fall
// seconds a spinning seed with a wing this long (cm) takes to fall: the wing sweeps a disc of air, and a bigger disc falls
// more slowly (a round model: about 1 metre a second for a 4.5 cm wing, as measured for real winged seeds)
const n15SpinTime = (wing) => (N15_DROP * wing) / 4.5;
SIMS["seed-spinner"] = {
  title: "A seed that spins down",
  run(S) {
    const { T, scene } = S,
      M = 1.4, // scene steps for a metre
      TOP = 2.7,
      bare = simShape(T, new T.SphereGeometry(0.3, 14, 10), 0x8a5a2b, [-3.6, TOP, 0]),
      seed = new T.Group(),
      blade = simShape(T, new T.BoxGeometry(1, 0.04, 0.45).translate(0.5, 0, 0), 0xd9b36a, [0.15, 0, 0]),
      air = [-0.5, 0.5].map(() => simArrow(S, 0x6ab7ff, 0.07)),
      tags = {
        bare: life4Name(S, "", [0, 0, 0], 0.62),
        seed: life4Name(S, "", [0, 0, 0], 0.62),
        air: life4Name(S, "air pushed down", [0, 0, 0], 0.6),
      },
      clock = waveClock(S, 0.4),
      bareTime = Math.sqrt((2 * N15_DROP) / 9.8);
    let wing = 4;
    seed.add(simShape(T, new T.SphereGeometry(0.3, 14, 10), 0x8a5a2b, [0, 0, 0]), blade);
    blade.rotation.z = 0.25;
    scene.add(
      bare,
      seed,
      n15Slab(T, [13, 0.3, 3], 0x6b8f4a, [0, TOP - N15_DROP * M - 0.35, 0]),
      simRod(T, [-6, TOP + 0.35, 0], [6, TOP + 0.35, 0], 0.13, simMat(T, 0x6b4a2e, 0.9)),
    );
    life4Name(S, "branch", [5, TOP + 0.75, 0], 0.6);
    life4Name(S, "model, drawn big", [-0.9, 2.5, 0], 0.5);
    n15View(S, 12);
    const draw = () => {
      const fall = n15SpinTime(wing),
        t = clock.t % (fall + 1.5),
        down = Math.min(N15_DROP, (N15_DROP * t) / fall),
        y = TOP - down * M,
        spinning = down < N15_DROP;
      bare.position.y = TOP - Math.min(N15_DROP, 4.9 * t * t) * M;
      seed.position.set(2.2, y, 0);
      seed.rotation.y = spinning ? -t * (40 / wing) : 0.6;
      blade.scale.x = wing * 0.4;
      air.forEach((a, i) => a.set(2.2 + (i - 0.5) * wing * 0.4, y - 0.55, 0, 0, spinning ? -0.8 : 0, 0));
      tags.bare.position.set(-3.6, bare.position.y + 0.8, 0);
      tags.seed.position.set(2.2, y + 0.85, 0);
      tags.air.position.set(2.2, y - 1.75, 0);
      tags.air.visible = spinning && down < N15_DROP - 1.5;
      tags.bare.userData.set(`bare seed ${bareTime.toFixed(1)} s`);
      tags.seed.userData.set(`winged seed ${fall.toFixed(1)} s`);
    };
    S.slider("Wing length", [2, 7, 4, 0.5], " cm", (x) => {
      wing = x;
      draw();
      S.say(
        `A ${wing} cm wing spins and pushes air down, so the seed takes ${n15SpinTime(wing).toFixed(1)} s to fall 4 m. ${
          wing >= 5.5
            ? "A long wing sweeps more air: a slow fall, and more time for wind to carry the seed away."
            : wing <= 2.5
              ? "A short wing sweeps little air, so the fall is nearly as fast as a bare seed's."
              : `The bare seed takes ${bareTime.toFixed(1)} s.`
        }`,
      );
    });
    S.buttons([clock.button]);
    S.frame(draw);
  },
};

// ---- The V of geese (forces.flight) ----------------------------------------------------------------------------------------
const N15_SPAN = 2.4; // a goose's wingspan in the scene
// how hard a goose works (alone = 100) flying this far to the side of the bird ahead, in wingspans: harder right behind,
// where the air goes down, and easier beside the wing tip, where the air goes up. A model: savings measured on live birds
// are about a tenth
const n15GooseEffort = (side) =>
  100 + 8 * Math.exp(-((side / 0.4) ** 2)) - 12 * Math.exp(-(((side - 0.9) / 0.32) ** 2));
SIMS["geese-v"] = {
  title: "Why geese fly in a V",
  run(S) {
    const { T, scene } = S,
      goose = (color, x, z) => {
        const g = new T.Group(),
          mat = simMat(T, color, 0.7),
          wings = [1, -1].map((side) => {
            const w = new T.Group();
            w.add(simAt(new T.Mesh(new T.BoxGeometry(N15_SPAN / 2, 0.06, 0.6), mat), (side * N15_SPAN) / 4, 0, 0));
            return w;
          });
        g.add(
          simAt(new T.Mesh(new T.CapsuleGeometry(0.22, 1, 4, 10).rotateX(Math.PI / 2), mat), 0, 0, 0),
          simAt(new T.Mesh(new T.SphereGeometry(0.16, 10, 8), mat), 0, 0.05, -1),
          ...wings,
        );
        g.userData.flap = (a) => wings.forEach((w, i) => (w.rotation.z = (i ? -1 : 1) * a));
        g.position.set(x, 0, z);
        scene.add(g);
        return g;
      },
      Z = -2.7, // where the leader flies
      BACK = 2.1, // how far behind the next row flies
      flock = [
        goose(0xcfd3d8, 0, Z),
        goose(0xcfd3d8, -0.9 * N15_SPAN, Z + BACK),
        goose(0xcfd3d8, -1.8 * N15_SPAN, Z + BACK * 2),
        goose(0xcfd3d8, 1.8 * N15_SPAN, Z + BACK * 2),
        goose(0xff9a3d, 0, Z + BACK),
      ],
      mine = flock[4],
      clock = waveClock(S, 0.25),
      tags = {
        mine: life4Name(S, "your goose", [0, 0, 0], 0.6),
        effort: life4Name(S, "", [0, 0, 0], 0.6),
      };
    let side = 0.9;
    // behind the leader: the air goes down in the middle and curls up outside each wing tip
    for (const s of [-1, 0, 1]) {
      const a = simArrow(S, s ? 0xffb14a : 0x6ab7ff, 0.09);
      a.set(s * 0.9 * N15_SPAN, s ? -0.6 : 0.6, Z + 1, 0, s ? 1.2 : -1.2, 0);
      if (s)
        scene.add(
          simAt(
            new T.Mesh(new T.TorusGeometry(0.34, 0.04, 8, 24), new T.MeshBasicMaterial({ color: 0xa9c7ff })),
            (s * N15_SPAN) / 2,
            0,
            Z + 1,
          ),
        );
    }
    life4Name(S, "leader", [0, 0, Z - 1.7], 0.6);
    life4Name(S, "air goes up", [-0.9 * N15_SPAN - 2.2, 0.3, Z + 0.6], 0.55);
    life4Name(S, "air goes down", [0, 0, Z + BACK * 2 - 0.6], 0.55);
    life4Name(S, "swirl", [N15_SPAN / 2 + 0.2, 0, Z - 0.1], 0.5);
    n15View(S, 12.5, 1.05);
    const draw = () => {
      const x = side * N15_SPAN;
      mine.position.x = x;
      tags.mine.position.set(x + 2.6, 0, Z + BACK - 0.3);
      tags.effort.position.set(x + 2.6, 0, Z + BACK + 0.55);
      tags.effort.userData.set(`effort ${Math.round(n15GooseEffort(side))}`);
      flock.forEach((g, i) => g.userData.flap(S.calm ? 0.2 : Math.sin(clock.t * 7 - i * 0.6) * 0.4));
    };
    const slider = S.slider("To the side", [0, 2, 0.9, 0.1], " wings", (x) => {
      side = x;
      draw();
      const effort = Math.round(n15GooseEffort(side));
      S.say(
        effort > 102
          ? `Right behind the leader the air is going down, so your goose works harder: ${effort}, against 100 alone.`
          : effort < 95
            ? `Beside the wing tip the air curls up and lifts your goose: effort ${effort}, against 100 alone. Bar-headed geese cross the Himalaya in a V.`
            : `Out here the leader's air hardly reaches your goose: effort ${effort}. A model: real savings are small, but measured.`,
      );
    });
    S.buttons([["Best place", () => slider.set(0.9)], ["Right behind", () => slider.set(0)], clock.button]);
    S.frame(draw);
  },
};

// ---- Shapes in the wind (forces.flight) ------------------------------------------------------------------------------------
// four shapes of the same width facing the wind. half(x) is how far the shape reaches from the middle line at x; `wake` is
// how wide and how long the messy air behind is; `cd` is the usual drag number for the shape (flat disc 1.17, ball 0.47,
// cone point first 0.5, streamlined body 0.04)
const N15_SHAPES = [
  {
    name: "flat plate",
    button: "Flat",
    cd: 1.17,
    from: -0.1,
    to: 0.1,
    half: () => 1,
    wake: [1, 3.2, 30],
    says: "A flat plate: the air cannot close up behind. A big messy wake pulls the plate back.",
  },
  {
    name: "ball",
    button: "Ball",
    cd: 0.47,
    from: -1,
    to: 1,
    half: (x) => Math.sqrt(Math.max(0, 1 - x * x)),
    wake: [0.8, 2.2, 16],
    says: "A ball: the air follows the round front, then breaks away behind. A middle-sized wake.",
  },
  {
    name: "point first",
    button: "Point",
    cd: 0.5,
    from: -2,
    to: 1,
    half: (x) => (x + 2) / 3,
    wake: [1, 3, 26],
    says: "A sharp point in front, but a flat back: the wake is still big. The back matters more than the point.",
  },
  {
    name: "drop shape",
    button: "Drop",
    cd: 0.04,
    from: -1.5,
    to: 3.5,
    half: (x) => (x < -0.5 ? Math.sqrt(Math.max(0, 1 - (x + 0.5) ** 2)) : 1 - ((x + 0.5) / 4) ** 1.5),
    wake: [0.12, 0.5, 2],
    says: "Round front, long gentle back: the air closes up neatly. Under a tenth of the flat plate's drag, like a fish or a bird.",
  },
];
SIMS["shape-drag"] = {
  title: "Shapes in the wind",
  run(S) {
    const { T, scene } = S,
      X0 = -1.8,
      LANES = [0.25, 0.7, 1.2, 1.8, 2.5].flatMap((y) => [y, -y]),
      bodies = N15_SHAPES.map((s) => {
        const pts = Array.from({ length: 41 }, (_, i) => {
            const x = simMix(s.from, s.to, i / 40);
            return new T.Vector2(Math.max(0.001, s.half(x)), x);
          }),
          mesh = new T.Mesh(
            new T.LatheGeometry([new T.Vector2(0.001, s.from), ...pts, new T.Vector2(0.001, s.to)], 32).rotateZ(
              -Math.PI / 2,
            ),
            simMat(T, 0xe8a04a, 0.5, { side: T.DoubleSide }),
          );
        mesh.position.x = X0;
        scene.add(mesh);
        return mesh;
      }),
      air = waveDots(T, LANES.length * 9, 0xbfe0ff, 0.08),
      mess = waveDots(T, 30, 0xff7a4a, 0.09),
      drag = simArrow(S, 0xff5a5a, 0.1),
      wind = simArrow(S, 0xbfe0ff, 0.07),
      clock = waveClock(S, 0.3),
      tags = {
        name: life4Name(S, "", [X0, -1.6, 0]),
        wake: life4Name(S, "", [0, 0, 0], 0.6),
        drag: life4Name(S, "", [0, 0, 0]),
      };
    let which = 0,
      speed = 2,
      chips = [];
    scene.add(air, mess);
    wind.set(-6, 3.05, 0, 1.5, 0, 0);
    life4Name(S, "wind", [-3.6, 3.05, 0], 0.62);
    life4Name(S, "smooth air", [3.6, 3.05, 0], 0.62);
    n15View(S, 12);
    // how far the air is pushed out from the middle line at x: round the shape, then round the wake, which dies away
    const out = (s, x) =>
        x < s.from
          ? s.half(s.from + 0.001) * simEase(x, s.from - 1.2, s.from)
          : x <= s.to
            ? Math.max(s.half(x), s.wake[0] * simEase(x, s.from, s.to))
            : s.wake[0] * Math.exp(-(x - s.to) / s.wake[1]),
      draw = () => {
        const s = N15_SHAPES[which],
          t = clock.t * speed * 0.12;
        LANES.forEach((y0, lane) => {
          for (let i = 0; i < 9; i++) {
            const x = -6.3 + ((i / 9 + lane * 0.37 + t) % 1) * 12.6;
            air.userData.put(lane * 9 + i, x, Math.sign(y0) * Math.hypot(y0, out(s, x - X0) * 1.15), 0);
          }
        });
        air.userData.done();
        for (let i = 0; i < 30; i++) {
          const turn = clock.t * speed * (1.5 + n15Dice(i, 3)) + i;
          if (i >= s.wake[2]) mess.userData.put(i, 0, -99, 0, 0.001);
          else
            mess.userData.put(
              i,
              X0 + s.to + 0.35 + n15Dice(i, 1) * s.wake[1] * 0.9 + Math.cos(turn) * 0.2,
              (n15Dice(i, 2) - 0.5) * 1.7 * s.wake[0] * (1 - n15Dice(i, 1) * 0.5) + Math.sin(turn) * 0.2,
              0,
            );
        }
        mess.userData.done();
      },
      tell = () => {
        const s = N15_SHAPES[which],
          push = Math.round(s.cd * speed * speed * 10);
        bodies.forEach((b, i) => (b.visible = i === which));
        elfChosen(chips, which);
        drag.set(X0 - 0.4, -2.55, 0, 0.3 + (5.2 * push) / 190, 0, 0);
        tags.name.userData.set(s.name);
        tags.drag.userData.set(`drag ${push}`);
        tags.drag.position.set(X0 + 1.3 + (5.2 * push) / 190, -2.55, 0);
        tags.wake.userData.set(s.wake[2] > 4 ? "messy wake" : "tiny wake");
        tags.wake.position.set(X0 + s.to + 1.6, s.wake[0] + 0.75, 0);
        draw();
        S.say(speed >= 3 ? `Drag ${push} on the ${s.name}. Twice the wind gives about four times the drag.` : s.says);
      };
    S.slider("Wind speed", [1, 4, 2, 0.5], "×", (x) => {
      speed = x;
      tell();
    });
    chips = S.buttons(N15_SHAPES.map((s, i) => [s.button, () => ((which = i), tell())]));
    S.buttons([clock.button]);
    tell();
    S.frame(draw);
  },
};

// ---- Air molecules under a wing (forces.flight) ----------------------------------------------------------------------------
SIMS["air-bumps-wing"] = {
  title: "Lift is molecules bumping",
  run(S) {
    const { T, scene } = S,
      N = 150,
      HALF = 2.6,
      dice = simRandom(7),
      balls = n15Balls(T, N, 0.075),
      wing = n15Slab(T, [HALF * 2, 0.12, 2], 0xe8edf5, [0, 0, 0]),
      mols = Array.from({ length: N }, () => ({
        x: dice() * 12.6 - 6.3,
        y: dice() * 6.4 - 3.2,
        vx: dice() * 2 - 1,
        vy: dice() * 2 - 1,
        hit: 0,
      })),
      under = simArrow(S, 0xffb14a, 0.09),
      over = simArrow(S, 0x6ab7ff, 0.09),
      lift = simArrow(S, 0x6fe08a, 0.11),
      clock = waveClock(S, 0.3),
      tags = {
        under: life4Name(S, "push up", [0, 0, 0], 0.62),
        over: life4Name(S, "push down", [0, 0, 0], 0.62),
        lift: life4Name(S, "", [0, 0, 0]),
      };
    let tilt = 12,
      speed = 1,
      last = 0;
    scene.add(balls, wing);
    life4Name(S, "wing", [-HALF - 0.9, 0.9, 0], 0.62);
    life4Name(S, "air molecules", [3.9, 3.05, 0], 0.6);
    life4Name(S, "model: far too few", [-3.6, 3.05, 0], 0.5);
    n15View(S, 12);
    // one small step of time: each molecule flies on, and bounces off the wing if it crosses it
    const step = (dt) => {
        const a = (tilt * Math.PI) / 180,
          [nx, ny] = [Math.sin(a), Math.cos(a)];
        for (const m of mols) {
          const before = m.x * nx + m.y * ny;
          m.x += (m.vx * 1.6 + speed * 1.5) * dt;
          m.y += m.vy * 1.6 * dt;
          m.hit = Math.max(0, m.hit - dt);
          const after = m.x * nx + m.y * ny;
          if (before * after < 0 && Math.abs(m.x * ny - m.y * nx) < HALF) {
            const v = (m.vx * 1.6 + speed * 1.5) * nx + m.vy * 1.6 * ny;
            m.vx -= (2 * v * nx) / 1.6;
            m.vy -= (2 * v * ny) / 1.6;
            m.x -= 2 * after * nx;
            m.y -= 2 * after * ny;
            m.hit = 0.3;
          }
          if (m.x > 6.3) Object.assign(m, { x: -6.3, y: dice() * 6.4 - 3.2, vx: dice() * 2 - 1, vy: dice() * 2 - 1 });
          if (m.x < -6.3) m.x = 6.3;
          if (Math.abs(m.y) > 3.2) m.y = -Math.sign(m.y) * 3.2;
        }
      },
      draw = () => {
        mols.forEach((m, i) => balls.userData.put(i, m.x, m.y, 0, m.hit ? 1.9 : 1, m.hit ? 0xffd25a : 0xbfe0ff));
        balls.userData.done();
      },
      tell = () => {
        const a = (tilt * Math.PI) / 180,
          k = 2 * speed * Math.sin(a),
          up = (1 + k) ** 2,
          down = Math.max(0, 1 - k) ** 2,
          net = up - down;
        wing.rotation.z = -a;
        under.set(0.4, -0.5 - up * 0.55, 0, 0, up * 0.55, 0);
        over.set(-0.4, 0.5 + down * 0.55, 0, 0, -down * 0.55, 0);
        lift.set(HALF + 1.2, -0.4, 0, 0, net * 0.5, 0);
        tags.under.position.set(-1.4, -1.3, 0);
        tags.over.position.set(0.9, 1.5, 0);
        tags.lift.userData.set(net > 0.12 ? "lift" : "no lift");
        tags.lift.position.set(HALF + 1.2, -0.95, 0);
        draw();
        S.say(
          net <= 0.12
            ? speed === 0
              ? "Still air: molecules bump the wing equally from above and below. That steady push is air pressure. No lift."
              : "The wing is flat to the wind: bumps above and below are equal. No lift. Tilt the wing."
            : "The tilted wing meets more molecules on its underside, and harder. Fewer bump the top. The difference is lift.",
        );
      };
    S.slider("Wing tilt", [0, 20, 12, 1], "°", (x) => {
      tilt = x;
      tell();
    });
    S.slider("Wind speed", [0, 2, 1, 0.25], "×", (x) => {
      speed = x;
      tell();
    });
    S.buttons([clock.button]);
    for (let i = 0; i < 40; i++) step(0.05); // the start already shows molecules bouncing off
    draw();
    S.frame(() => {
      let dt = clock.t - last;
      last = clock.t;
      if (!dt) return;
      for (; dt > 0; dt -= 0.03) step(Math.min(dt, 0.03));
      draw();
    });
  },
};

// ---- Copy the chain (evolution.story-of-life) ------------------------------------------------------------------------------
// the four RNA letters with a colour each; A pairs with U and C with G (each letter's partner is the next or the one before)
const N15_RNA = [
  ["A", 0xe8663d],
  ["U", 0xf2c94c],
  ["C", 0x4fb0c6],
  ["G", 0x8bc34a],
];
const N15_CHAIN = [3, 0, 1, 2, 2, 0, 3, 1, 0, 2, 3, 1, 0, 3, 2, 1]; // the first chain, as places in N15_RNA
// the chain after it has been copied `copies` times, when each letter goes wrong with chance `rate` at each copying. A
// changed letter is passed on to every later copy
const n15Copied = (letters, copies, rate) => {
  const chain = N15_CHAIN.slice(0, letters);
  for (let c = 1; c <= copies; c++)
    for (let i = 0; i < letters; i++)
      if (n15Dice(c, i) < rate) chain[i] = (chain[i] + 1 + Math.floor(n15Dice(c + 50, i) * 3)) % 4;
  return chain;
};
SIMS["copy-the-chain"] = {
  title: "Copy the chain",
  run(S) {
    const { T, scene } = S,
      ROWS = [1.95, 0.35, -1.8], // the first chain, its partner, the latest copy
      beads = n15Balls(T, 48, 0.3),
      signs = N15_RNA.map(([letter]) => w2Sign(T, letter, "#fff")),
      letters = Array.from({ length: 48 }, () => {
        const sp = new T.Sprite(signs[0]);
        sp.scale.setScalar(0.5);
        sp.renderOrder = 5;
        scene.add(sp);
        return sp;
      }),
      rings = Array.from({ length: 16 }, () =>
        simAt(new T.Mesh(new T.TorusGeometry(0.4, 0.05, 8, 24), new T.MeshBasicMaterial({ color: 0xff4a4a })), 0, 0, 0),
      ),
      links = Array.from({ length: 16 }, () =>
        simRod(T, [0, ROWS[0] - 0.3, 0], [0, ROWS[1] + 0.3, 0], 0.03, simMat(T, 0x9aa4c0)),
      ),
      tags = {
        partner: life4Name(S, "partner: A–U, C–G", [0, ROWS[1] - 0.68, 0], 0.5),
        copy: life4Name(S, "", [0, ROWS[2] + 0.8, 0], 0.6),
        changed: life4Name(S, "", [0, ROWS[2] - 0.85, 0], 0.6),
      };
    let count = 12,
      copies = 4,
      rate = 0.1,
      pairs = false;
    scene.add(beads, ...rings, ...links);
    life4Name(S, "first chain", [0, ROWS[0] + 0.8, 0], 0.6);
    n15View(S, 12);
    const draw = () => {
      const now = n15Copied(count, copies, rate),
        gap = Math.min(0.8, 12 / count),
        rows = [N15_CHAIN, N15_CHAIN.map((l) => l ^ 1), now];
      let changed = 0;
      for (let i = 0; i < 16; i++) {
        const x = (i - (count - 1) / 2) * gap,
          wrong = i < count && now[i] !== N15_CHAIN[i];
        changed += wrong;
        rows.forEach((row, r) => {
          const show = i < count && (r !== 1 || pairs);
          letters[r * 16 + i].visible = show;
          if (!show) return beads.userData.hide(r * 16 + i);
          beads.userData.put(r * 16 + i, x, ROWS[r], 0, gap / 0.8, N15_RNA[row[i]][1]);
          letters[r * 16 + i].material = signs[row[i]];
          letters[r * 16 + i].position.set(x, ROWS[r], 0.4);
        });
        rings[i].visible = wrong;
        rings[i].position.set(x, ROWS[2], 0);
        rings[i].scale.setScalar(gap / 0.8);
        links[i].visible = pairs && i < count;
        links[i].position.x = x;
      }
      beads.userData.done();
      tags.partner.visible = pairs;
      tags.copy.userData.set(copies ? `copy ${copies}` : "not copied yet");
      tags.changed.userData.set(`${changed} changed`);
      S.say(
        pairs && !copies
          ? "A pairs with U, and C with G. Loose letters line up on a chain to make a partner. Copying the partner gives the first chain back."
          : !copies
            ? "A chain of RNA letters carries a message. Many scientists think early life copied chains like this: an idea, not settled. Slide the copies."
            : !rate
              ? "No mistakes at all: every copy is the same. But then nothing new can ever appear."
              : !changed
                ? `Copy ${copies}: none of the ${count} letters has changed yet. Short chains are easy to keep.`
                : changed / count > 0.4
                  ? `Copy ${copies}: ${changed} of ${count} letters changed. The message is getting lost. A long chain needs a careful copier.`
                  : `Copy ${copies}: ${changed} of ${count} letters changed, and each change is passed on. A few changes are how new kinds appear.`,
      );
    };
    S.slider("Copies", [0, 12, 4, 1], "", (x) => ((copies = x), draw()));
    S.slider("Mistakes", [0, 30, 10, 1], "%", (x) => ((rate = x / 100), draw()));
    S.slider("Letters", [4, 16, 12, 1], "", (x) => ((count = x), draw()));
    S.toggle("Partner chain", false, (on) => ((pairs = on), draw()));
  },
};

// ---- A hot vent on the sea floor (evolution.story-of-life) -----------------------------------------------------------------
const N15_VENTS = [
  {
    button: "Black smoker",
    heat: 350,
    real: "real: 350 °C, acid",
    extra: "black grains",
    cool: 0x55555f,
  },
  {
    button: "Alkaline vent",
    heat: 70,
    real: "real: 40–90 °C",
    extra: "hydrogen gas",
    cool: 0xcfe4ff,
  },
];
SIMS["hot-vent"] = {
  title: "A hot vent on the sea floor",
  run(S) {
    const { T, scene } = S,
      FLOOR = -2.6,
      TOP = -0.5, // the chimney's mouth
      plume = n15Balls(T, 80, 0.11),
      chimneys = [0x2a2a30, 0xe9e4d6].map((color, kind) => {
        const g = new T.Group();
        for (const [x, h, r] of kind
          ? [
              [0, 2.1, 0.42],
              [-0.6, 1.3, 0.3],
              [0.55, 1.0, 0.28],
            ]
          : [[0, 2.1, 0.5]])
          g.add(
            simShape(T, new T.CylinderGeometry(r * 0.6, r, h, 14), color, [x, FLOOR + h / 2, 0], { roughness: 0.9 }),
          );
        scene.add(g);
        return g;
      }),
      microbes = waveDots(T, 26, 0x7be08a, 0.07),
      clock = waveClock(S, 0.3),
      hot = new T.Color(),
      tags = {
        real: life4Name(S, "", [-4.2, 2.2, 0], 0.55),
        extra: life4Name(S, "", [2.6, 1.5, 0], 0.55),
        water: life4Name(S, "", [-2.5, 0.6, 0], 0.55),
      };
    let kind = 0,
      heat = 350,
      chips = [];
    for (let i = 0; i < 26; i++)
      microbes.userData.put(
        i,
        (i % 2 ? 1 : -1) * (0.55 + n15Dice(i, 4) * (i < 12 ? 0.25 : 1.6)),
        i < 12 ? FLOOR + 0.2 + n15Dice(i, 5) * 1.2 : FLOOR + 0.08,
        0.3,
      );
    microbes.userData.done();
    scene.add(plume, microbes, n15Slab(T, [14, 0.8, 4], 0x4a4038, [0, FLOOR - 0.4, 0]));
    life4Name(S, "cold sea, 2 °C", [-4.2, 3.0, 0], 0.55);
    life4Name(S, "no sunlight", [4.3, 3.0, 0], 0.55);
    life4Name(S, "microbes", [2.9, FLOOR + 0.55, 0], 0.55);
    life4Name(S, "chimney", [-2, FLOOR + 0.9, 0], 0.55);
    n15View(S, 12);
    const rise = () => Math.sqrt(Math.max(0, heat - 2) / 350) ** 0.7, // how strongly the water rises, 0 to about 1
      draw = () => {
        const k = rise(),
          vent = N15_VENTS[kind];
        for (let i = 0; i < 80; i++) {
          const age = (n15Dice(i, 1) + clock.t * (0.1 + 0.35 * k)) % 1,
            side = n15Dice(i, 2) - 0.5,
            gas = kind && i < 12; // bubbles of hydrogen go straight up
          if (heat <= 4) plume.userData.put(i, Math.sign(side) * (0.35 + age * 1.3), TOP - age * 1.9, 0, 1, 0x7fa8d8);
          else
            plume.userData.put(
              i,
              side * (0.3 + age * (gas ? 0.6 : 3.2) * (1.3 - k)),
              TOP + age * 5.6 * (gas ? 1 : k),
              0,
              gas ? 0.6 : 1 + age * 0.7,
              gas ? 0xffffff : hot.set(0xff8a3d).lerp(new T.Color(vent.cool), Math.min(1, age * 1.6)),
            );
        }
        plume.userData.done();
      },
      tell = () => {
        const vent = N15_VENTS[kind];
        chimneys.forEach((c, i) => (c.visible = i === kind));
        elfChosen(chips, kind);
        tags.real.userData.set(vent.real);
        tags.extra.userData.set(vent.extra);
        tags.extra.visible = heat > 4;
        tags.water.userData.set(heat > 4 ? "hot water rises" : "cold water sinks");
        tags.water.position.y = heat > 4 ? 0.6 : TOP - 0.2;
        draw();
        S.say(
          heat <= 4
            ? "Water as cold as the sea does not rise: it spills down the chimney. Only warmer, lighter water rises."
            : kind
              ? `Alkaline vent: warm water at ${heat} °C rises gently and builds white chimneys. One idea says life began in vents like this; another says warm pools on land.`
              : `Black smoker: water at ${heat} °C shoots up into the cold sea, and its metals turn to black grains. Microbes here live on chemicals, with no sunlight.`,
        );
      };
    const slider = S.slider("Vent water", [2, 400, 350, 2], " °C", (x) => {
      heat = x;
      tell();
    });
    chips = S.buttons(N15_VENTS.map((v, i) => [v.button, () => ((kind = i), slider.set(v.heat))]));
    S.buttons([clock.button]);
    tell();
    S.frame(draw);
  },
};

// ---- A skin that forms by itself (evolution.story-of-life) -----------------------------------------------------------------
SIMS["soap-skin"] = {
  title: "A skin that forms by itself",
  run(S) {
    const { T, scene } = S,
      MAX = 120,
      TAIL = 0.42,
      [CX, CY] = [0.3, 0], // the middle of the bubble
      heads = n15Balls(T, MAX, 0.11),
      tails = new T.InstancedMesh(new T.CylinderGeometry(0.035, 0.035, 1, 6), simMat(T, 0xf2c94c), MAX),
      m = new T.Matrix4(),
      q = new T.Quaternion(),
      zAxis = new T.Vector3(0, 0, 1),
      // one fatty molecule: its head at (x, y), its tail pointing the way `turn`
      put = (i, x, y, turn, length = TAIL) => {
        heads.userData.put(i, x, y, 0, 1, 0x4fb0c6);
        tails.setMatrixAt(
          i,
          m.compose(
            new T.Vector3(x + Math.cos(turn) * (length / 2 + 0.08), y + Math.sin(turn) * (length / 2 + 0.08), 0),
            q.setFromAxisAngle(zAxis, turn - Math.PI / 2),
            new T.Vector3(1, length, 1),
          ),
        );
      },
      tags = {
        inside: life4Name(S, "water inside", [CX, CY + 0.35, 0], 0.55),
        skin: life4Name(S, "skin: 2 layers", [CX, CY - 0.45, 0], 0.55),
        specks: life4Name(S, "salt specks", [4.7, -1.55, 0], 0.55),
      };
    let count = 90,
      salt = 0;
    tails.frustumCulled = false;
    scene.add(
      heads,
      tails,
      simShape(T, new T.SphereGeometry(0.26, 16, 12), 0x4fb0c6, [-5.5, 2.25, 0]),
      simRod(T, [-5.3, 2.25, 0], [-4.2, 2.25, 0], 0.07, simMat(T, 0xf2c94c)),
    );
    life4Name(S, "head likes water", [-4.5, 2.95, 0], 0.5);
    life4Name(S, "tail hides from water", [-4.1, 1.6, 0], 0.5);
    life4Name(S, "a skin, not a cell", [4.5, 2.95, 0], 0.5);
    n15View(S, 12);
    const draw = () => {
      const stuck = Math.round(count * salt * 0.75),
        free = count - stuck,
        loose = free < 36 ? free : 8,
        inSkin = free - loose,
        R = ((inSkin * 0.24) / (2 * Math.PI) + 0.95) / 2,
        outer = Math.round((inSkin * R) / (2 * R - 0.95));
      for (let i = 0; i < MAX; i++) {
        if (i >= count) {
          heads.userData.hide(i);
          tails.setMatrixAt(i, m.makeScale(0.001, 0.001, 0.001).setPosition(0, -99, 0));
        } else if (i < stuck) {
          // pulled out of the water into solid specks on the bottom
          const speck = Math.floor(i / 9);
          put(
            i,
            3.2 + (speck % 5) * 0.62 + n15Dice(i, 1) * 0.3,
            -2.75 + Math.floor(speck / 5) * 0.5 + n15Dice(i, 2) * 0.3,
            n15Dice(i, 3) * 6.3,
            0.2,
          );
        } else if (i < stuck + inSkin) {
          // the skin: an outer ring with tails pointing in, an inner ring with tails pointing out
          const k = i - stuck,
            out = k < outer,
            turn = ((out ? k / outer : (k - outer) / (inSkin - outer)) + 0.01) * 2 * Math.PI,
            r = out ? R : R - 0.95;
          put(i, CX + Math.cos(turn) * r, CY + Math.sin(turn) * r, out ? turn + Math.PI : turn);
        } else {
          // loose in the water, outside the bubble
          let x = 0,
            y = 0;
          for (let n = 0; n < 20; n++) {
            x = n15Dice(i, n + 10) * 11.6 - 5.8;
            y = n15Dice(i, n + 40) * 5 - 2.6;
            if (Math.hypot(x - CX, y - CY) > (inSkin ? R + 0.7 : 0) && !(x < -2 && y > 1.2) && !(x > 2.8 && y < -1.2))
              break;
          }
          put(i, x, y, n15Dice(i, 5) * 6.3);
        }
      }
      heads.userData.done();
      tails.instanceMatrix.needsUpdate = true;
      tags.inside.visible = tags.skin.visible = inSkin > 0 && R > 1.4;
      tags.specks.visible = stuck > 0;
      S.say(
        !inSkin
          ? salt > 0.3
            ? "Salt has pulled most fatty molecules into solid specks. Too few are left in the water to make a skin."
            : "Too few fatty molecules: they drift alone. Add more."
          : salt > 0.05
            ? "Salt pulls some molecules into specks, so the bubble is smaller. Sea-salty water makes skins harder to form: a puzzle for where life began."
            : "Enough fatty molecules line up by themselves, tails tucked in and heads to the water, and close into a hollow bubble. Nobody builds it.",
      );
    };
    S.slider("Fatty molecules", [10, 120, 90, 2], "", (x) => ((count = x), draw()));
    S.slider("Salt (1 = sea)", [0, 1, 0, 0.1], "", (x) => ((salt = x), draw()));
  },
};

// ---- A warm pool that dries and fills (evolution.story-of-life) ------------------------------------------------------------
SIMS["wet-dry-pool"] = {
  title: "A pool that dries and fills",
  run(S) {
    const { T, scene } = S,
      FLOOR = -2.2,
      RIM = -0.4,
      N = 60,
      rock = new T.Shape(
        [
          [-6.6, -3.6],
          [-6.6, RIM],
          [-3.6, RIM],
          [-2.6, FLOOR],
          [2.6, FLOOR],
          [3.6, RIM],
          [6.6, RIM],
          [6.6, -3.6],
        ].map(([x, y]) => new T.Vector2(x, y)),
      ),
      blocks = n15Balls(T, N, 0.1),
      water = n15Slab(T, [1, 1, 1.8], 0x3f8fd8, [0, 0, 0], { transparent: true, opacity: 0.45 }),
      skin = simAt(
        new T.Mesh(new T.TorusGeometry(1, 0.05, 8, 32), new T.MeshBasicMaterial({ color: 0xf2c94c })),
        0,
        0,
        0,
      ),
      tags = {
        pool: life4Name(S, "", [0, 0, 0], 0.55),
        blocks: life4Name(S, "", [0, 0, 0], 0.55),
        skin: life4Name(S, "skin", [0, 0, 0], 0.5),
      };
    let cycles = 0,
      sea = false;
    scene.add(
      simAt(
        new T.Mesh(new T.ExtrudeGeometry(rock, { depth: 2, bevelEnabled: false }), simMat(T, 0x8a6a4e, 0.95)),
        0,
        0,
        -1,
      ),
      blocks,
      water,
      skin,
      simShape(T, new T.ConeGeometry(0.7, 0.7, 16), 0xa5633a, [-4.9, RIM + 0.35, 0]),
      simShape(T, new T.SphereGeometry(0.5, 20, 14), 0xffd25a, [5.3, 2.5, 0], { emissive: 0xffb000 }),
    );
    for (const [x, y] of [
      [-4.9, 0.6],
      [-4.7, 1.1],
      [-5.05, 1.5],
    ])
      scene.add(
        simShape(T, new T.SphereGeometry(0.16, 10, 8), 0xffffff, [x, y, 0], { transparent: true, opacity: 0.5 }),
      );
    life4Name(S, "hot spring", [-4.8, 2.1, 0], 0.55);
    life4Name(S, "Sun's UV light", [4.4, 1.6, 0], 0.55);
    life4Name(S, "rock", [4.6, RIM - 0.8, 1.1], 0.55);
    n15View(S, 12);
    const draw = () => {
      const whole = Math.floor(cycles),
        part = cycles - whole,
        dry = sea ? 0 : (1 - Math.cos(2 * Math.PI * part)) / 2,
        dried = whole + (part >= 0.5 ? 1 : 0), // how many times the pool has dried out so far
        long = sea ? 1 : Math.min(10, 1 + Math.ceil(dried / 2)), // the longest chains now
        level = sea ? 1.7 : FLOOR + 0.06 + 1.6 * (1 - dry);
      water.scale.set(sea ? 13.2 : 5.2 + (level - FLOOR) * 1.1, level - FLOOR, 1);
      water.position.y = (level + FLOOR) / 2;
      for (let i = 0; i < N; i++) {
        const chain = Math.floor(i / long),
          k = (i % long) - (long - 1) / 2,
          turn = n15Dice(chain, 99) * 3.14,
          wetX = (n15Dice(chain, whole + 1) - 0.5) * (sea ? 11 : 4.2) + k * 0.2 * Math.cos(turn),
          wetY =
            FLOOR + 0.35 + n15Dice(chain, whole + 7) * (sea ? 3.3 : 0.9) + k * 0.2 * Math.sin(turn) * (sea ? 1 : 0.5);
        blocks.userData.put(
          i,
          simMix(wetX, -2.4 + (i / (N - 1)) * 4.8, dry),
          simMix(wetY, FLOOR + 0.1 + (i % 2) * 0.17, dry),
          0.2,
          1,
          long > 1 ? 0xffb14a : 0xdfeaff,
        );
      }
      blocks.userData.done();
      const wrapped = !sea && whole >= 6 && dry < 0.3;
      skin.visible = tags.skin.visible = wrapped;
      skin.position.set((n15Dice(0, whole + 1) - 0.5) * 4.2, FLOOR + 0.35 + n15Dice(0, whole + 7) * 0.9, 0.2);
      skin.scale.set(long * 0.1 + 0.3, 0.45, 1);
      tags.skin.position.set(skin.position.x, skin.position.y + 0.75, 0.2);
      tags.pool.userData.set(sea ? "open sea" : dry > 0.6 ? "dry pool" : "warm pool");
      tags.pool.position.set(0, sea ? 2.7 : RIM + 1.1, 0);
      tags.blocks.userData.set(long > 1 ? `chains, up to ${long}` : "building blocks");
      tags.blocks.position.set(0, sea ? 2.1 : RIM + 0.4, 0);
      S.say(
        sea
          ? "In the open sea there is water everywhere, and water breaks new joins apart. The building blocks stay loose."
          : !dried && dry < 0.3
            ? "A warm pool beside a hot spring, with loose building blocks in the water. Slide to let the pool dry and fill."
            : dry > 0.6
              ? "The pool has dried. The building blocks are crowded on the rock, and some join into chains."
              : whole >= 6
                ? `Wet again: chains up to ${long} long, and fatty skins wrap some. An idea tested in Sudha Rajamani's lab in Pune; the Sun's UV is one problem for it.`
                : `Filled again: chains up to ${long} long. Each drying joins more. This is one idea of where life began; hot sea vents are another.`,
      );
    };
    S.slider("Dry and fill", [0, 20, 0, 0.25], " times", (x) => ((cycles = x), draw()));
    S.toggle("Open sea", false, (on) => ((sea = on), draw()));
  },
};

// ---- A bush, not a ladder (evolution.story-of-life) ------------------------------------------------------------------------
// the bush drawn here. Each fork or tip: name (tips only), where it stands (across, back), the fork it grew from, when its
// line began and, for a tip, when it ended (crore years ago; 0 = alive today), colour. People are put in the middle on
// purpose: no place in a bush is the top. The dates are rough, and argued over
const N15_BUSH = [
  ["", 1.9, 0, -1, 420, 400, 0xffffff], // 0: the shared ancestor of all life today
  ["", -3.1, 0, 0, 400, 210, 0xb388eb], // 1: archaea, and the line to cells like ours
  ["", 1.2, 0, 1, 210, 160, 0xd8d8d8], // 2: cells with a bacterium living inside
  ["", -2, 0, 2, 160, 120, 0xd8d8d8], // 3: fungi and animals
  ["", 0.2, 0, 3, 120, 60, 0xd8d8d8], // 4: animals
  ["", -1.5, 0, 4, 60, 32, 0xd8d8d8], // 5: animals with backbones
  ["", 1.9, 0, 4, 60, 54, 0xd8d8d8], // 6: animals with jointed legs
  ["archaea", -6, 0.6, 1, 210, 0, 0xb388eb],
  ["mushroom", -4.2, -0.6, 3, 120, 0, 0xe0a070],
  ["human", -2.4, 0.5, 5, 32, 0, 0xe8663d],
  ["peafowl", -0.6, -0.5, 5, 32, 0, 0x3fb6a8],
  ["bee", 1.2, 0.6, 6, 54, 0, 0xf2c94c],
  ["trilobites", 2.6, 0, 6, 54, 25, 0x9aa4c0],
  ["banyan", 4.4, -0.6, 2, 160, 0, 0x8bc34a],
  ["bacteria", 6.2, 0.5, 0, 400, 0, 0x4fb0c6],
];
const n15BushY = (ago) => -3.3 + ((420 - ago) / 420) * 5;
SIMS["bush-not-ladder"] = {
  title: "A bush, not a ladder",
  run(S) {
    const { T, scene } = S,
      WIDE = 0.9, // the bush is drawn a little narrower than its list, to leave room for the names at its edges
      beads = n15Balls(T, 640, 0.075),
      spots = [], // every bead: [x, y, z, colour]
      along = (a, b, colour) => {
        const n = Math.max(1, Math.round(Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]) / 0.11));
        for (let i = 0; i < n; i++) spots.push([...a.map((v, k) => simMix(v, b[k], i / n) * (k ? 1 : WIDE)), colour]);
      },
      tips = N15_BUSH.filter((b) => b[0]).map(([name, x, z, , , end, colour], i) => ({
        ball: simShape(T, new T.SphereGeometry(0.17, 14, 10), colour, [x * WIDE, n15BushY(end), z]),
        tag: life4Name(
          S,
          name,
          end ? [x * WIDE + 0.5, n15BushY(60) - 0.45, 0] : [x * WIDE, n15BushY(0) + (i % 2 ? 1.1 : 0.5), 0],
          0.5,
        ),
        end,
      })),
      tags = {
        time: life4Name(S, "", [-4.9, n15BushY(400) + 0.4, 0], 0.55),
        root: life4Name(S, "shared ancestor", [1.9, n15BushY(400) + 0.5, 0], 0.5),
        merge: life4Name(S, "a bacterium moved in", [3.7, n15BushY(207) - 0.5, 0], 0.5),
      },
      today = w2Line(
        T,
        [
          [-6.9, 0, 0],
          [6.9, 0, 0],
        ],
        0xffffff,
      );
    N15_BUSH.forEach(([, x, z, from, born, end, colour]) => {
      const [px, pz] = from < 0 ? [x, z] : [N15_BUSH[from][1], N15_BUSH[from][2]];
      along([px, n15BushY(born), pz], [x, n15BushY(born), z], colour);
      along([x, n15BushY(born), z], [x, n15BushY(end), z], colour);
    });
    // the bacterium who came to live inside a bigger cell: a link from the bacteria to the line of cells like ours
    along([6.2, n15BushY(207), 0.5], [1.2, n15BushY(207), 0], 0xffb14a);
    scene.add(beads, today, ...tips.map((t) => t.ball));
    n15View(S, 13);
    const draw = (ago) => {
      const y = n15BushY(ago);
      for (let i = 0; i < 640; i++) {
        const spot = spots[i];
        if (spot && spot[1] <= y + 0.01) beads.userData.put(i, ...spot.slice(0, 3), 1, spot[3]);
        else beads.userData.hide(i);
      }
      beads.userData.done();
      today.position.y = y;
      tips.forEach((t) => (t.ball.visible = t.tag.visible = ago <= t.end));
      tags.time.userData.set(ago ? `${ago} crore yr ago` : "today");
      tags.root.visible = ago <= 400;
      tags.merge.visible = ago <= 207;
      S.say(
        !ago
          ? "Every living tip reaches today. The lines of bacteria, banyan, bee and human are all the same age: nobody is higher, or left behind. Dates are rough."
          : ago > 400
            ? "Life's earliest cells. All life today comes from one family of them, the shared ancestor. There was earlier life before them."
            : ago > 210
              ? "Only bacteria and archaea, each a single cell. They filled about half of life's whole story, and they are still everywhere."
              : ago > 120
                ? "A bacterium moved into a bigger cell and stayed, as Lynn Margulis showed. Cells like ours, and the banyan's, come from that merger."
                : ago > 54
                  ? "The lines to plants, fungi and animals have parted. All of them are still small, and live in water."
                  : ago > 25
                    ? "Animals with shells and legs, such as trilobites, fill the seas. Their fossils lie in the rocks of Spiti, in the Himalaya."
                    : "The trilobites' line has ended. Most kinds of living beings who ever lived are gone, and that is no failure.",
      );
    };
    S.slider("Crore years ago", [0, 420, 0, 5], "", draw);
  },
};

// ---- How small were the first cells? (evolution.story-of-life) -------------------------------------------------------------
SIMS["first-cell-size"] = {
  title: "How small were the first cells?",
  run(S) {
    // one step in the scene is a tenth of a millimetre: the hair is 1 across, a cell 0.02
    const { T, scene, camera } = S,
      FRONT = 0.51, // the front of the hair, where the cells sit
      FAR = 21.7, // how far the view is at zoom 1, to show 2.4 mm across
      cells = waveDots(T, 50, 0x9fe870, 0.01),
      tag = (text, h) => {
        const sp = S.label(text, [0, 0, FRONT], 1);
        sp.userData.h = h;
        sp.userData.wide = sp.userData.tw / sp.scale.x;
        return sp;
      },
      tags = {
        dot: tag("pen dot", 0.6),
        hair: tag("one hair", 0.6),
        row: tag("50 cells across", 0.6),
        cell: tag("one cell", 0.6),
        zoom: tag("", 0.55),
      };
    for (let i = 0; i < 50; i++) cells.userData.put(i, 0, (i - 24.5) * 0.02, FRONT);
    cells.userData.done();
    scene.add(
      cells,
      simShape(T, new T.CylinderGeometry(0.5, 0.5, 80, 40).rotateZ(Math.PI / 2), 0x4a3426, [0, 0, 0], {
        roughness: 0.6,
      }),
      simAt(new T.Mesh(new T.CircleGeometry(2.5, 40), new T.MeshBasicMaterial({ color: 0x2f55d4 })), -5.5, 3.2, 0),
    );
    camera.near = 0.01;
    S.orbit.enableZoom = false;
    const draw = (v) => {
      const zoom = 10 ** (v / 5),
        far = FAR / zoom,
        u = far / 12; // one step of a picture drawn for a view 12 away
      camera.position.set(0, -0.145 * far, FRONT + far);
      S.orbit.target.set(0, -0.145 * far, FRONT);
      camera.updateProjectionMatrix();
      const place = (sp, x, y, show) => {
        const h = sp.userData.h * u * 1.14;
        sp.visible = show;
        sp.position.set(x, y, FRONT);
        sp.scale.set(h * 8, h, 1);
        sp.userData.tw = sp.userData.wide * h * 8;
      };
      tags.zoom.userData.set(`zoom ×${zoom < 10 ? zoom.toFixed(1) : Math.round(zoom)}`);
      tags.zoom.userData.wide = tags.zoom.userData.tw / tags.zoom.scale.x;
      place(tags.zoom, 4.6 * u, 2.9 * u, true);
      place(tags.dot, -5.5, 3.2, zoom < 2.5);
      place(tags.hair, zoom < 9 ? 3.2 * u : -3.8 * u, zoom < 9 ? 0.5 + 0.7 * u : 2.4 * u, true);
      place(tags.row, 2.9 * u, -0.9 * u, zoom > 4 && zoom < 40);
      place(tags.cell, 0.02 + 1.7 * u, 0.01, zoom >= 40);
      S.say(
        zoom < 3
          ? "A pen dot and one hair from a head, drawn to scale. The first living beings were far too small to see. Zoom in."
          : zoom < 40
            ? "Now the hair fills the picture. About 50 of the smallest cells, side by side, just stretch across one hair."
            : "One cell, about 2 thousandths of a millimetre across, like many bacteria today. The first living beings were single cells about this small.",
      );
    };
    const slider = S.slider("Zoom in", [0, 11, 0, 0.25], "", draw);
    S.buttons([
      ["Whole hair", () => slider.set(0)],
      ["50 cells", () => slider.set(5)],
      ["One cell", () => slider.set(10.5)],
    ]);
  },
};

// ---- The soil remembers (ecology.how-ecosystems-change) --------------------------------------------------------------------
SIMS["soil-remembers"] = {
  title: "The soil remembers",
  run(S) {
    const { T, scene } = S,
      TOP = -0.9, // the top of the soil
      LEFT = -3.2,
      RIGHT = 3.2,
      seeds = n15Balls(T, 33, 0.09),
      green = [0x6fc04a, 0x3f9a4a, 0xa4c840].map((c) => simMat(T, c, 0.7)),
      leaf = new T.SphereGeometry(0.2, 10, 8),
      stalk = new T.CylinderGeometry(0.04, 0.04, 1, 8),
      // a sprout: a stalk that can be laid from a seed to its tip, with two leaves
      sprout = (i) => {
        const g = { rod: new T.Mesh(stalk, green[i % 3]), leaves: [-1, 1].map(() => new T.Mesh(leaf, green[i % 3])) };
        g.leaves.forEach((l) => l.scale.set(1, 0.35, 0.6));
        scene.add(g.rod, ...g.leaves);
        return g;
      },
      sprouts = Array.from({ length: 17 }, (_, i) => sprout(i)),
      from = new T.Vector3(),
      to = new T.Vector3(),
      // the sprout of a seed at (x, y) that woke `days` ago: up through the soil first, then into the air
      grow = (g, x, y, days, tall) => {
        const up = days <= 0 ? 0 : Math.min(TOP - y + tall, days * 0.3);
        g.rod.visible = up > 0.05;
        g.leaves.forEach((l, k) => {
          l.visible = up > 0.05 && y + up > TOP + 0.15;
          l.position.set(x + (k ? 0.18 : -0.18), y + up, 0.85);
        });
        if (g.rod.visible) simLay(T, g.rod, from.set(x, y, 0.85), to.set(x, y + up, 0.85));
        return up > 0.05 && y + up > TOP + 0.15;
      },
      tags = {
        count: life4Name(S, "", [LEFT, 2.0, 0], 0.55),
        bare: life4Name(S, "", [RIGHT, 2.0, 0], 0.55),
        wait: life4Name(S, "waiting seeds", [LEFT, TOP - 0.3, 0.85], 0.5),
        dead: life4Name(S, "dead seeds", [RIGHT, TOP - 0.3, 0.85], 0.5),
        wind: life4Name(S, "blown-in seed", [RIGHT + 0.9, TOP + 0.5, 0.85], 0.5),
      };
    let day = 12,
      count = 10;
    scene.add(
      seeds,
      n15Slab(T, [5, 2.6, 1.6], 0x6b4a2e, [LEFT, TOP - 1.3, 0]),
      n15Slab(T, [5, 2.6, 1.6], 0x3a2c22, [RIGHT, TOP - 1.3, 0]),
    );
    life4Name(S, "soil as dug", [LEFT, 2.7, 0], 0.6);
    life4Name(S, "roasted soil", [RIGHT, 2.7, 0], 0.6);
    n15View(S, 12);
    const draw = () => {
      let up = 0;
      for (let i = 0; i < 16; i++) {
        const x = (n15Dice(i, 1) - 0.5) * 4.2,
          y = TOP - 0.55 - n15Dice(i, 2) * 1.3,
          wakes = n15Dice(i, 4) < 0.75; // some seeds go on waiting, for years
        if (i >= count) {
          seeds.userData.hide(i);
          seeds.userData.hide(i + 16);
          grow(sprouts[i], 0, 0, 0, 0);
          continue;
        }
        seeds.userData.put(i, LEFT + x, y, 0.85, 1, 0xe8c880);
        seeds.userData.put(i + 16, RIGHT + x, y, 0.85, 1, 0x1c1814);
        up += grow(sprouts[i], LEFT + x, y, wakes ? day - 2 - n15Dice(i, 3) * 13 : 0, 0.8 + n15Dice(i, 5) * 1.2);
      }
      // late on, one seed arrives on the wind and sprouts in the roasted soil too
      const came = day >= 20;
      if (came) seeds.userData.put(32, RIGHT + 0.9, TOP + 0.08, 0.85, 1, 0xe8c880);
      else seeds.userData.hide(32);
      const grown = grow(sprouts[16], RIGHT + 0.9, TOP + 0.08, came ? day - 23 : 0, 1.4);
      seeds.userData.done();
      tags.wind.visible = came && !grown;
      tags.wait.visible = tags.dead.visible = count > 0;
      tags.count.userData.set(`${up} sprout${up === 1 ? "" : "s"}`);
      tags.bare.userData.set(grown ? "1 sprout" : "bare");
      S.say(
        !count
          ? "This soil holds no waiting seeds, like fresh lava or deep sand. Not every place has a seed bank: here plants come only when seeds arrive."
          : day < 3
            ? "Nobody sows anything. Both pots are only watered. Slide the days."
            : grown
              ? `Day ${day}: a seed blown in on the wind has sprouted in the roasted soil too. Seeds wait in the soil, and seeds also arrive.`
              : `Day ${day}: ${up} sprouts in the soil as dug, from seeds who were waiting there. Roasting killed the other pot's seeds, so that soil stays bare.`,
      );
    };
    S.slider("Days", [0, 30, 12, 1], "", (x) => ((day = x), draw()));
    S.slider("Seeds in soil", [0, 16, 10, 1], "", (x) => ((count = x), draw()));
  },
};

// ---- A starfish and the rock (ecology.how-ecosystems-change) ---------------------------------------------------------------
// who lives fixed or crawling on the rock: name, colour, shape (each drawn lying on the rock, facing the child), and the
// years between which mussels crowd that kind out once the starfish are gone (a model: on Robert Paine's shore 15 kinds
// fell to 8 within a year, and mussels held nearly all the rock after five)
const N15_SHORE = [
  ["mussels", 0x27304f, (T) => new T.SphereGeometry(0.42, 14, 10).scale(1, 1.25, 0.45), 0, 0],
  ["barnacles", 0xeeeadf, (T) => new T.ConeGeometry(0.4, 0.35, 8).rotateX(Math.PI / 2), 2.4, 9],
  ["limpets", 0xc9a36a, (T) => new T.ConeGeometry(0.44, 0.22, 20).rotateX(Math.PI / 2), 1.5, 3.5],
  ["sea snails", 0x9a6a44, (T) => new T.SphereGeometry(0.3, 14, 10).scale(1, 0.85, 0.8), 0.5, 1.9],
  ["seaweed", 0x4f9a3a, (T) => new T.ConeGeometry(0.26, 0.95, 6), 0.3, 1],
  ["anemones", 0xe86a9a, (T) => new T.CylinderGeometry(0.34, 0.24, 0.3, 12).rotateX(Math.PI / 2), 0.2, 0.8],
];
SIMS["starfish-pool"] = {
  title: "The starfish and the rock",
  run(S) {
    const { T, scene } = S,
      at = (i) => [((i % 8) - 3.5) * 1.3, (Math.floor(i / 8) - 1.5) * 1.3 - 0.2],
      first = (i) => ((i % 8) * 2 + Math.floor(i / 8) * 3 + (i % 3)) % 6, // who lives on each spot at the start
      geos = N15_SHORE.map(([, , shape]) => shape(T)),
      mats = N15_SHORE.map(([, colour]) => simMat(T, colour, 0.6)),
      spots = Array.from({ length: 32 }, (_, i) =>
        N15_SHORE.map((_, k) => {
          const mesh = simAt(new T.Mesh(geos[k], mats[k]), ...at(i), 0.15);
          scene.add(mesh);
          return mesh;
        }),
      ),
      stars = [
        [-2.6, 0.45],
        [3.25, -0.85],
      ].map(([x, y]) => {
        const g = new T.Group(),
          mat = simMat(T, 0xff7a2f, 0.6);
        for (let a = 0; a < 5; a++) {
          const arm = new T.Mesh(new T.ConeGeometry(0.2, 0.75, 8).translate(0, 0.45, 0), mat);
          arm.rotation.z = (a * 2 * Math.PI) / 5;
          g.add(arm);
        }
        g.add(new T.Mesh(new T.SphereGeometry(0.25, 12, 8), mat));
        g.position.set(x, y, 0.45);
        scene.add(g);
        return g;
      }),
      tags = {
        kinds: life4Name(S, "", [-4.3, 3.1, 0], 0.6),
        star: life4Name(S, "starfish", [-2.6, 1.45, 0.5], 0.5),
        names: N15_SHORE.map(([name]) => life4Name(S, name, [0, 0, 0], 0.45)),
      };
    let years = 0,
      hunter = true;
    scene.add(n15Slab(T, [11, 5.6, 0.5], 0x6f6a66, [0, -0.2, -0.25], { roughness: 1 }));
    life4Name(S, "rock at low tide", [3.4, 3.1, 0], 0.5);
    n15View(S, 12, 0.12);
    const draw = () => {
      // who holds each spot now: -1 is bare rock, where a starfish has eaten the mussels
      const now = spots.map((_, i) =>
          hunter
            ? first(i) === 0 && n15Dice(i, Math.floor(years * 2) + 7) < 0.45
              ? -1
              : first(i)
            : first(i) === 0 || simMix(N15_SHORE[first(i)][3], N15_SHORE[first(i)][4], n15Dice(i, 1)) < years
              ? 0
              : first(i),
        ),
        named = [];
      spots.forEach((meshes, i) => meshes.forEach((m, k) => (m.visible = now[i] === k)));
      stars.forEach((st) => (st.visible = hunter));
      tags.star.visible = hunter;
      // each kind is named once, on the spot furthest from the names already placed
      tags.names.forEach((tag, k) => {
        const best = now
          .map((who, i) => (who === k ? i : -1))
          .filter((i) => i >= 0)
          .sort(
            (a, b) =>
              Math.min(9, ...named.map((n) => Math.hypot(at(b)[0] - at(n)[0], at(b)[1] - at(n)[1]))) -
              Math.min(9, ...named.map((n) => Math.hypot(at(a)[0] - at(n)[0], at(a)[1] - at(n)[1]))),
          )[0];
        tag.visible = best !== undefined;
        if (!tag.visible) return;
        named.push(best);
        tag.position.set(at(best)[0], at(best)[1] - 0.62, 0.5);
      });
      const kinds = new Set(now.filter((who) => who >= 0)).size;
      tags.kinds.userData.set(`${kinds} kinds`);
      S.say(
        hunter
          ? "The starfish eats mussels and leaves bare patches, so mussels cannot take the whole rock. All 6 kinds keep a place. Take the starfish away."
          : !years
            ? "The starfish is gone. Slide the years and watch the mussels."
            : `Year ${years} without the starfish: mussels crowd out the others, and ${kinds} kind${kinds === 1 ? " is" : "s are"} left. On this shore one hunter held the community together. Not every hunter does.`,
      );
    };
    S.slider("Years", [0, 5, 0, 0.5], "", (x) => ((years = x), draw()));
    S.toggle("Starfish", true, (on) => ((hunter = on), draw()));
  },
};

// ---- Wolves, elk and willows (ecology.how-ecosystems-change) ---------------------------------------------------------------
// thousands of elk on Yellowstone's northern range `years` after 1995, in this model: about 17 at the start, and about 8
// ten years on when both the wolves and the other changes (hunters, bears, dry years) are there, as was counted. How the
// fall is shared between the two is the model's guess: that share is what scientists argue about
const n15Elk = (years, wolves, others) => 17 - ((wolves ? 4.5 : 0) + (others ? 5.5 : 0)) * (1 - Math.exp(-years / 6));
SIMS["wolves-willow"] = {
  title: "Wolves, elk and willows",
  run(S) {
    const { T, scene } = S,
      beast = (color, size, x, z, upright) => {
        const g = new T.Group(),
          mat = simMat(T, color, 0.8);
        g.add(
          new T.Mesh(new T.CapsuleGeometry(0.16, 0.42, 4, 8).rotateZ(upright ? 0 : Math.PI / 2), mat),
          simAt(new T.Mesh(new T.SphereGeometry(0.13, 10, 8), mat), upright ? 0 : 0.36, upright ? 0.5 : 0.16, 0),
        );
        g.scale.setScalar(size);
        g.position.set(x, (upright ? 0.4 : 0.22) * size, z);
        scene.add(g);
        return g;
      },
      elk = Array.from({ length: 17 }, (_, i) =>
        beast(0xa9743f, 1.15, -5.6 + n15Dice(i, 1) * 11.2, -2.4 + n15Dice(i, 2) * 2.3),
      ),
      wolves = Array.from({ length: 6 }, (_, i) => beast(0xc8ccd4, 0.95, -4.5 + i * 1.7, -0.35 + (i % 2) * 0.5)),
      others = [beast(0xff8a3d, 1.3, 1.6, -3.4, true), beast(0xff8a3d, 1.3, 2.4, -3.3, true)].concat(
        [-5.2, -4.2].map((x) => beast(0x4a3020, 1.7, x, -3.3)),
      ),
      willows = Array.from({ length: 12 }, (_, i) => {
        const g = new T.Group();
        g.add(
          simShape(T, new T.CylinderGeometry(0.05, 0.07, 0.6, 6), 0x7a5a3a, [0, 0.3, 0]),
          simShape(T, new T.SphereGeometry(0.3, 10, 8), 0x7ccf5a, [0, 0.7, 0]),
        );
        g.position.set(-6.05 + i * 1.1, 0, 0.75);
        scene.add(g);
        return g;
      }),
      dams = [2, 4.6].map((x) =>
        simShape(T, new T.SphereGeometry(0.35, 12, 8).scale(1.4, 0.6, 1), 0x7a5a3a, [x, 0.1, 1.6]),
      ),
      tags = {
        elk: life4Name(S, "", [-1.5, 1, -2.2], 0.55),
        wolves: life4Name(S, "wolves", [-5.3, 0.9, -0.35], 0.5),
        tall: life4Name(S, "willows", [4.4, 0, 0.75], 0.5),
        short: life4Name(S, "stay short", [-1.7, 1.25, 0.75], 0.5),
        dam: life4Name(S, "beaver dam", [3.3, -0.35, 2.7], 0.5),
        hunters: life4Name(S, "hunters", [2, 1.6, -3.4], 0.5),
        bears: life4Name(S, "bears", [-4.7, 1.2, -3.3], 0.5),
        seen: life4Name(S, "", [-1.6, 2.5, -3.4], 0.55),
      };
    let years = 10,
      pack = true,
      rest = true;
    scene.add(
      n15Slab(T, [14, 0.3, 8], 0x6f9a55, [0, -0.15, 0]),
      n15Slab(T, [7, 0.06, 0.9], 0x3f8fd8, [3.5, 0.02, 1.6]),
      n15Slab(T, [7, 0.06, 0.9], 0x7a5a3a, [-3.5, 0.02, 1.6]),
      n15Slab(T, [7, 0.07, 0.4], 0x2a5f9a, [-3.5, 0.03, 1.6]),
      ...dams,
    );
    life4Name(S, "deep stream", [-3.4, -0.35, 2.7], 0.5);
    n15View(S, 13, 0.5, 0, 1.2);
    const draw = () => {
      const herd = n15Elk(years, pack, rest),
        back = simClamp((17 - herd) / 8) * simEase(years, 2, 14), // how far the willows have come back
        thousands = Math.round(herd);
      elk.forEach((e, i) => (e.visible = i < thousands));
      wolves.forEach((w, i) => (w.visible = pack && i < 1 + Math.round(5 * (1 - Math.exp(-years / 5)))));
      others.forEach((o) => (o.visible = rest));
      // by the deep-cut stream the water has sunk out of reach of willow roots, so those willows stay short
      willows.forEach((w, i) => w.scale.setScalar(0.75 + back * (i < 6 ? 0.3 : 1.25)));
      dams.forEach((d) => (d.visible = back > 0.7));
      tags.elk.userData.set(`elk: ${thousands},000`);
      tags.wolves.visible = pack;
      tags.hunters.visible = tags.bears.visible = rest;
      tags.tall.position.y = 1.3 + back * 1.3;
      tags.short.visible = back > 0.35;
      tags.dam.visible = back > 0.7;
      tags.seen.userData.set(pack && rest ? "as it happened" : "what if? a model");
      S.say(
        !years
          ? "1995: no wolves for 70 years. About 17,000 elk eat the young willows down to stubs. Slide the years."
          : pack && rest
            ? years >= 18
              ? "Some willows are tall, and beavers are back. By the deep-cut stream the water has sunk out of reach of roots, so willows there stay short."
              : `As it happened: wolves came back, and hunters, bears and dry years changed too. Elk fell to about ${thousands},000. How much the wolves did is argued.`
            : pack
              ? `What if only the wolves had come? In this model elk fall to ${thousands},000. Nobody can run the real park again to check.`
              : rest
                ? `What if no wolves came, only hunters, bears and dry years? Elk still fall, to ${thousands},000 in this model. That is why scientists argue.`
                : "No wolves and no other change: the elk stay many, and the willows stay stubs.",
      );
    };
    S.slider("Years after 1995", [0, 25, 10, 1], "", (x) => ((years = x), draw()));
    S.toggle("Wolves", true, (on) => ((pack = on), draw()));
    S.toggle("Other changes", true, (on) => ((rest = on), draw()));
  },
};

// ---- A lake that tips (ecology.how-ecosystems-change) ----------------------------------------------------------------------
SIMS["lake-tips"] = {
  title: "A lake that tips",
  run(S) {
    const { T, scene } = S,
      FLOOR = -2.5,
      LEVEL = 0.4,
      bed = new T.Shape(
        [
          [-6.6, -3.6],
          [-6.6, 0.8],
          [-5.2, 0.8],
          [-4, FLOOR],
          [4, FLOOR],
          [5.2, 0.8],
          [6.6, 0.8],
          [6.6, -3.6],
        ].map(([x, y]) => new T.Vector2(x, y)),
      ),
      water = n15Slab(T, [9.4, LEVEL - FLOOR, 1.8], 0x3f8fd8, [0, (LEVEL + FLOOR) / 2, 0], {
        transparent: true,
        opacity: 0.5,
      }),
      plants = Array.from({ length: 9 }, (_, i) => {
        const g = new T.Group();
        g.add(simShape(T, new T.CylinderGeometry(0.05, 0.05, 1.3, 6), 0x3f9a4a, [0, 0.65, 0]));
        for (const [x, y] of [
          [-0.2, 0.5],
          [0.2, 0.8],
          [-0.15, 1.15],
          [0.1, 1.35],
        ])
          g.add(simShape(T, new T.SphereGeometry(0.17, 8, 6).scale(1.3, 0.5, 0.6), 0x5fc04a, [x, y, 0]));
        g.position.set(-3.4 + i * 0.85, FLOOR, 0.3);
        scene.add(g);
        return g;
      }),
      dots = n15Balls(T, 130, 0.08), // 80 algae, 20 grains of mud, 12 tiny animals, 18 bits of sewage
      clear = new T.Color(0x3f8fd8),
      tags = {
        water: life4Name(S, "", [0, 1.2, 0], 0.6),
        plants: life4Name(S, "", [0, FLOOR + 1.9, 0.3], 0.5),
        algae: life4Name(S, "algae", [2.6, LEVEL - 0.45, 0.3], 0.5),
        mud: life4Name(S, "", [-2.4, FLOOR + 0.35, 0.9], 0.5),
        fleas: life4Name(S, "tiny animals", [2.5, FLOOR + 1.1, 0.9], 0.5),
      };
    let sewage = 3,
      green = false;
    scene.add(
      simAt(
        new T.Mesh(new T.ExtrudeGeometry(bed, { depth: 2, bevelEnabled: false }), simMat(T, 0x8a6a4e, 0.95)),
        0,
        0,
        -1,
      ),
      water,
      dots,
      simRod(T, [-6.6, 1.9, 0], [-4.9, 1.3, 0], 0.16, simMat(T, 0x9aa4b0, 0.5)),
    );
    life4Name(S, "sewage", [-5.3, 2.5, 0], 0.55);
    n15View(S, 12);
    const draw = () => {
      const algae = green ? 50 + sewage * 3 : Math.round(sewage * 2.5);
      for (let i = 0; i < 80; i++)
        if (i < algae)
          dots.userData.put(
            i,
            (n15Dice(i, 1) - 0.5) * 8.6,
            LEVEL - 0.1 - n15Dice(i, 2) * (green ? 1.6 : 0.35),
            0.5,
            1,
            0x7be04a,
          );
        else dots.userData.hide(i);
      for (let i = 0; i < 20; i++)
        dots.userData.put(
          80 + i,
          (n15Dice(i, 3) - 0.5) * 7.4,
          FLOOR + 0.08 + (green ? n15Dice(i, 4) * 1.2 : 0),
          0.5,
          1,
          0x5a4030,
        );
      for (let i = 0; i < 12; i++)
        if (green) dots.userData.hide(100 + i);
        else
          dots.userData.put(
            100 + i,
            (n15Dice(i, 5) - 0.5) * 6.6,
            FLOOR + 0.4 + n15Dice(i, 6) * 1.1,
            0.7,
            0.8,
            0xffffff,
          );
      for (let i = 0; i < 18; i++)
        if (i < sewage * 1.8)
          dots.userData.put(112 + i, -4.75 + n15Dice(i, 7) * 0.5, 1.15 - (i / 18) * 1.3, 0, 1, 0x9a8a5a);
        else dots.userData.hide(112 + i);
      dots.userData.done();
      plants.forEach((p) => p.scale.setScalar(green ? 0.25 : 1));
      water.material.color.copy(clear).lerp(new T.Color(0x4f9a3a), green ? 0.9 : sewage * 0.03);
      water.material.opacity = green ? 0.75 : 0.5;
      tags.water.userData.set(green ? "green water" : "clear water");
      tags.plants.userData.set(green ? "plants dying" : "bottom plants");
      tags.plants.position.y = FLOOR + (green ? 0.95 : 1.9);
      tags.mud.userData.set(green ? "mud stirs up" : "mud held down");
      tags.fleas.visible = !green;
      tags.algae.visible = algae > 4;
    };
    const slider = S.slider("Sewage", [0, 10, 3, 0.5], "", (x) => {
      const was = green;
      sewage = x;
      green = x >= 7.5 || (green && x > 1.5);
      draw();
      S.say(
        green && x >= 7.5
          ? "Tipped! Algae turn the water green and shade the bottom plants, who die. The loose mud then feeds still more algae."
          : green
            ? `Sewage is back down to ${x}, where the lake was clear before. But the lake stays green: the plants who kept it clear are gone. Cut much further.`
            : was
              ? "With very little sewage the water clears, and the plants return. Healing needed a far bigger cut than the push that tipped the lake."
              : x >= 5
                ? "More sewage and fertiliser wash in, and the lake still looks clear. The harm does not show yet. Keep going."
                : "A clear lake: bottom plants hold the mud down and shelter tiny animals who eat the floating algae.",
      );
    });
    S.buttons([
      ["Cut back to 4", () => slider.set(4)],
      ["Cut to 1", () => slider.set(1)],
    ]);
  },
};
