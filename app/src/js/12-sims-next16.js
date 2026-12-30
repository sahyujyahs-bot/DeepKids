/* 3D scenes about how animals move, eat and breathe, animals without backbones, and life in water (lists:
   app/content/3d_sims/batch01.md and batch05.md). Engine and the way a scene is written: 12-sim-engine.js. Reuses the shared
   pieces (12-sims-00-shared.js), lifeMat and lifeMesh (12-sims-life.js), life4Name and life4Lift (12-sims-life4.js: make the
   name tags first, then call life4Lift) and waveDots (12-sims-waves.js). */

// the view: where the camera stands and looks, then moved so that the scene sits in the top two thirds of the picture
const n16View = (S, from, at, [near, far] = [5, 20]) => {
  S.camera.position.set(...from);
  S.orbit.target.set(...at);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
  life4Lift(S);
};
// small balls that travel along a path: at(i, u, out) puts ball i, u of the way along (0 to 1), in the vector out. rate is
// laps a second; with reduced motion the balls stand still where they are. Gives { mesh, tick(dt, rate) }
const n16Flow = (S, count, color, size, at) => {
  const mesh = waveDots(S.T, count, color, size),
    phase = Array.from({ length: count }, (_, i) => (i * 0.618) % 1),
    out = new S.T.Vector3();
  S.scene.add(mesh);
  return {
    mesh,
    tick(dt, rate) {
      for (let i = 0; i < count; i++) {
        if (!S.calm) phase[i] = (phase[i] + dt * rate) % 1;
        out.set(0, -99, 0);
        at(i, phase[i], out);
        mesh.userData.put(i, out.x, out.y, out.z, out.y < -90 ? 0.001 : 1);
      }
      mesh.userData.done();
    },
  };
};
// a point u of the way (0 to 1) along a bent path of points [[x, y, z], …], put in out
const n16Along = (pts, u, out) => {
  const at = simClamp(u) * (pts.length - 1),
    k = Math.min(Math.floor(at), pts.length - 2),
    a = pts[k],
    b = pts[k + 1],
    f = at - k;
  return out.set(simMix(a[0], b[0], f), simMix(a[1], b[1], f), simMix(a[2], b[2], f));
};

SIMS["wide-feet"] = {
  title: "Wide feet on soft sand",
  run(S) {
    const { T, scene } = S,
      sand = simShape(T, new T.BoxGeometry(9, 2, 3), 0xe3c887, [0, -1, 0], { transparent: true, opacity: 0.55 }),
      feet = [
        { x: -2.4, r: 1.05, color: 0x9a6b3c, tag: "Wide foot" },
        { x: 2.4, r: 0.22, color: 0x3a2a22, tag: "Narrow hoof" },
      ].map(({ x, r, color, tag }) => {
        const g = new T.Group(),
          leg = lifeMesh(T, new T.CylinderGeometry(0.28, 0.28, 2.4, 14), lifeMat(T, color), [0, 1.3, 0]),
          pad = lifeMesh(T, new T.CylinderGeometry(r, r, 0.3, 28), lifeMat(T, color), [0, 0, 0]),
          load = lifeMesh(T, new T.BoxGeometry(1, 1, 1), lifeMat(T, 0xd9573b), [0, 2.9, 0]);
        g.add(leg, pad, load);
        g.position.x = x;
        scene.add(g);
        life4Name(S, tag, [x, 0.65, 1.6], 0.62);
        return { g, r, load, sink: life4Name(S, "Stays on top", [x, -0.7, 1.6], 0.62) };
      }),
      weight = [0, 1].map((i) => life4Name(S, "Same weight", [i ? 2.4 : -2.4, 4.4, 0], 0.62));
    scene.add(sand);
    life4Name(S, "Soft sand", [0, 0.15, 1.6], 0.6);
    n16View(S, [0, 2.2, 13], [0, 1.6, 0]);
    const draw = (load) => {
      const note = [];
      feet.forEach(({ g, r, load: block, sink }, i) => {
        const press = load / (Math.PI * r * r),
          depth = 1.25 * (1 - Math.exp(-press / 0.97));
        g.position.y = -depth + 0.15;
        block.scale.setScalar(0.5 + load * 0.7);
        block.position.y = 2.6 + (0.5 + load * 0.7) / 2;
        weight[i].position.y = 4.4 - depth;
        sink.userData.set(depth > 0.7 ? "Sinks deep" : depth > 0.3 ? "Sinks some" : "Stays on top");
        note.push(depth);
      });
      S.say(
        `Same weight on each. The wide foot spreads it out and ${note[0] > 0.7 ? "sinks too" : "stays on top"}; the narrow hoof squeezes it into a tiny patch and ${note[1] > 0.7 ? "sinks deep" : "sinks a little"}.`,
      );
    };
    S.slider("Weight carried", [0.1, 1, 0.5, 0.05], "", draw);
  },
};

SIMS["woodpecker-hit"] = {
  title: "A woodpecker's pecking head",
  run(S) {
    const { T, scene } = S,
      mat = (c, o) => lifeMat(T, c, o),
      head = new T.Group(),
      skull = lifeMesh(T, new T.SphereGeometry(1, 24, 18), mat(0xc4473a, 0.35), [0, 0, 0], [1.15, 1, 0.85]),
      beak = lifeMesh(T, new T.ConeGeometry(0.28, 1.8, 14).rotateZ(-Math.PI / 2), mat(0x555b63), [1.9, -0.05, 0]),
      brain = lifeMesh(T, new T.SphereGeometry(0.4, 16, 12), mat(0xf29bb5), [-0.2, 0.15, 0]),
      sponge = [
        [0.85, 0.2],
        [0.7, 0.55],
        [-1.0, 0.1],
        [-0.85, 0.5],
      ].map(([x, y]) => lifeMesh(T, new T.SphereGeometry(0.2, 12, 10), mat(0xf4e2a0), [x, y, 0])),
      tongue = new T.Mesh(
        simPipe(
          T,
          [
            [1.0, -0.35, 0],
            [0.6, -0.9, 0.2],
            [-0.6, -0.95, 0.45],
            [-1.2, 0.0, 0.5],
            [-0.7, 0.95, 0.35],
            [0.4, 1.0, 0.15],
            [0.9, 0.55, 0.05],
          ],
          0.06,
          40,
        ),
        mat(0xe8556d),
      ),
      eye = lifeMesh(T, new T.SphereGeometry(0.13, 10, 8), mat(0x111111), [0.55, 0.3, 0.62]),
      body = lifeMesh(T, new T.SphereGeometry(1, 20, 14), mat(0x3b3b3b), [-3.6, -1.0, 0], [1.6, 1.05, 0.9]),
      neck = lifeMesh(T, new T.CylinderGeometry(0.4, 0.55, 1, 14), mat(0x3b3b3b), [0, 0, 0]),
      trunk = simShape(T, new T.BoxGeometry(2.4, 7, 2.6), 0x7a5230, [4.4, 0, 0]),
      arrow = simArrow(S, 0xffd23c, 0.1),
      names = {
        beak: life4Name(S, "Beak", [3.1, -0.9, 0], 0.62),
        brain: life4Name(S, "Brain", [0, 0.15, 0.9], 0.55),
        sponge: life4Name(S, "Spongy bone", [0, 1.9, 0], 0.62),
        tongue: life4Name(S, "Tongue wraps round", [0, -1.7, 0.5], 0.62),
        fast: life4Name(S, "Speeding up", [0, 2.8, 0], 0.7),
      },
      a = new T.Vector3(),
      b = new T.Vector3();
    head.add(skull, beak, brain, eye, tongue, ...sponge);
    scene.add(head, body, neck, trunk);
    life4Name(S, "Tree trunk", [4.4, 2.6, 1.4], 0.62);
    n16View(S, [1, 0.6, 12], [1, 0.9, 0], [6, 20]);
    let cushion = true,
      small = false,
      t = 0.3;
    const draw = () => {
      // one peck: speeds up, hits, stops in a flash, then draws back slowly
      const go = simEase(t, 0, 0.5),
        back = simEase(t, 0.55, 1),
        x = simMix(-1.0, 0.45, t < 0.55 ? go * go : 1 - back),
        speed = t < 0.5 ? go : 0,
        hit = Math.abs(t - 0.52) < 0.06;
      head.position.set(x, 0, 0);
      eye.scale.y = hit ? 0.2 : 1;
      a.set(-3.0, -0.8, 0);
      b.set(x - 0.6, -0.5, 0);
      simLay(T, neck, a, b);
      sponge.forEach((s) => (s.visible = cushion));
      tongue.visible = cushion;
      names.sponge.visible = names.tongue.visible = cushion;
      brain.scale.setScalar(small ? 1.5 : 1);
      brain.material.color.setHex(small ? 0xff4f8b : 0xf29bb5);
      names.brain.visible = small;
      names.beak.position.x = x + 2.3;
      names.brain.position.x = x - 0.2;
      names.sponge.position.x = x;
      names.tongue.position.x = x;
      names.fast.userData.set(hit ? "Stop!" : speed > 0.6 ? "Very fast" : t > 0.6 ? "Drawing back" : "Speeding up");
      names.fast.position.x = x + 1.8;
      arrow.set(x + 1.0, 2.2, 0.4, speed * 2.2, 0, 0);
      S.say(
        hit
          ? "The beak hits and the head stops in a blink. She pecks straight, so the head does not twist."
          : "Scientists disagree why her head is safe: cushioning spongy bone and tongue, or a tiny brain and a very quick stop.",
      );
    };
    let auto = false;
    const peck = S.slider("Slow-motion peck", [0, 1, 0.3, 0.01], "", (v) => ((t = v), draw()));
    S.toggle("Show cushions", true, (on) => ((cushion = on), draw()));
    S.toggle("Show brain size", false, (on) => ((small = on), draw()));
    if (!S.calm) S.toggle("Peck by herself", false, (on) => (auto = on));
    S.frame((dt) => auto && peck.set((t + dt * 0.2) % 1));
  },
};

SIMS["sponge-pump"] = {
  title: "A sponge: a body that pumps water",
  run(S) {
    const { T, scene } = S,
      SIDE = [
        [0.05, -1.7],
        [1.0, -1.5],
        [1.35, -0.5],
        [1.4, 0.7],
        [1.15, 1.8],
        [0.85, 2.2],
      ],
      wall = new T.Mesh(
        new T.LatheGeometry(
          SIDE.map(([r, y]) => new T.Vector2(r, y)),
          28,
        ),
        lifeMat(T, 0xe7a23d, 0.4, { side: T.DoubleSide }),
      ),
      radiusAt = (y) => {
        const k = SIDE.findIndex(([, h]) => h >= y);
        if (k < 1) return SIDE[0][0];
        const [r0, y0] = SIDE[k - 1],
          [r1, y1] = SIDE[k];
        return simMix(r0, r1, (y - y0) / (y1 - y0));
      },
      pores = Array.from({ length: 26 }, (_, i) => {
        const y = -1.0 + (i % 6) * 0.38,
          ang = i * 2.4;
        return { y, ang, r: radiusAt(y) };
      }),
      hairs = pores.slice(0, 18).map(({ y, ang, r }) => {
        const h = lifeMesh(T, new T.ConeGeometry(0.07, 0.4, 6), lifeMat(T, 0x7fd18b), [0, 0, 0]);
        h.position.set(Math.cos(ang) * (r - 0.25), y + 0.19, Math.sin(ang) * (r - 0.25));
        return h;
      }),
      rock = simShape(T, new T.CylinderGeometry(1.6, 1.9, 0.5, 24), 0x6d6a66, [0, -1.95, 0]);
    let beat = 0.6,
      dye = false;
    scene.add(wall, rock, ...hairs);
    pores.forEach(({ y, ang, r }) =>
      scene.add(
        lifeMesh(T, new T.SphereGeometry(0.1, 8, 6), lifeMat(T, 0x5b3a12), [Math.cos(ang) * r, y, Math.sin(ang) * r]),
      ),
    );
    const inPath = (i) => {
        const { y, ang, r } = pores[i % pores.length];
        return [
          [Math.cos(ang) * (r + 1.7), y - 0.4, Math.sin(ang) * (r + 1.7)],
          [Math.cos(ang) * r, y, Math.sin(ang) * r],
          [Math.cos(ang) * 0.35, y + 0.4, Math.sin(ang) * 0.35],
          [0, 1.6, 0],
          [0, 2.3, 0],
          [0.3, 3.4, 0],
        ];
      },
      paths = Array.from({ length: 52 }, (_, i) => inPath(i)),
      water = n16Flow(S, 52, 0xbfe3ff, 0.09, (i, u, out) => n16Along(paths[i], u, out)),
      bits = n16Flow(S, 16, 0x6b3b17, 0.075, (i, u, out) => {
        n16Along(paths[(i * 3) % 52], simMix(0, 0.45, u), out);
      }),
      dyeBalls = n16Flow(S, 52, 0xd81b60, 0.11, (i, u, out) => {
        n16Along(paths[i], u, out);
        if (!dye) out.set(0, -99, 0);
      });
    life4Name(S, "Pores: water in", [-3.5, 0.3, 0.6], 0.62);
    life4Name(S, "Big hole: water out", [1.3, 3.65, 0], 0.62);
    life4Name(S, "Beating hairs inside", [-3.1, -1.0, 0.6], 0.62);
    life4Name(S, "Food bits", [3.3, -0.7, 0.6], 0.62);
    n16View(S, [0, 1.2, 13], [0, 1.0, 0]);
    const say = () =>
      S.say(
        beat < 0.05
          ? "The hairs are still, so no water comes in. A sponge has no mouth, no brain and no nerves: only this pump. (Pores drawn much bigger than real.)"
          : "Tiny beating hairs pull water in through the pores and push it out of the big hole. The food bits stay inside her.",
      );
    S.frame((dt, tm) => {
      water.tick(dt, beat * 0.15);
      bits.tick(dt, beat * 0.15);
      dyeBalls.tick(dt, beat * 0.15);
      hairs.forEach((h, i) => (h.rotation.z = S.calm ? 0 : Math.sin(tm * 14 * beat + i) * 0.5 * beat));
    });
    S.slider("Beating hairs", [0, 1, 0.6, 0.05], "", (v) => ((beat = v), say()));
    S.toggle("Add dye", false, (on) => (dye = on));
  },
};

SIMS["starfish-feet"] = {
  title: "A starfish's water-powered feet",
  run(S) {
    const { T, scene } = S,
      N = 7,
      xs = Array.from({ length: N }, (_, k) => -3.6 + k * 1.2),
      arm = lifeMesh(
        T,
        new T.CapsuleGeometry(0.75, 8.4, 8, 20).rotateZ(Math.PI / 2),
        lifeMat(T, 0xe07b39, 0.4),
        [0, 2.0, 0],
      ),
      canal = simRod(T, [-4.4, 1.75, 0], [4.2, 1.75, 0], 0.09, lifeMat(T, 0x2b7fc4)),
      plate = lifeMesh(T, new T.CylinderGeometry(0.4, 0.4, 0.12, 20), lifeMat(T, 0xf4e6d0), [-4.0, 2.78, 0]),
      pipe = simRod(T, [-4.0, 2.75, 0], [-4.0, 1.75, 0], 0.07, lifeMat(T, 0x2b7fc4)),
      bulbs = xs.map((x) => lifeMesh(T, new T.SphereGeometry(0.34, 14, 10), lifeMat(T, 0x5ec2e8), [x, 2.25, 0])),
      feet = xs.map((x) => lifeMesh(T, new T.CylinderGeometry(0.13, 0.13, 1, 10), lifeMat(T, 0xf2c94c), [x, 1, 0])),
      tips = xs.map((x) =>
        lifeMesh(T, new T.CylinderGeometry(0.24, 0.24, 0.08, 14), lifeMat(T, 0xf2c94c), [x, 0.05, 0]),
      ),
      water = n16Flow(S, 20, 0xbfe3ff, 0.09, (i, u, out) =>
        n16Along(
          [
            [-4.0, 3.2, 0.1],
            [-4.0, 1.75, 0.1],
            [xs[i % N], 1.75, 0.1],
            [xs[i % N], i % 2 ? 2.2 : 1.3, 0.1],
          ],
          u,
          out,
        ),
      );
    let step = 0.35;
    scene.add(
      arm,
      canal,
      plate,
      pipe,
      ...bulbs,
      ...feet,
      ...tips,
      simShape(T, new T.BoxGeometry(11, 0.4, 3), 0xd9c08a, [0, -0.2, 0]),
    );
    life4Name(S, "Tube foot", [-2.2, 0.75, 1.3], 0.62);
    life4Name(S, "Squeeze bulb", [1.4, 3.15, 0], 0.62);
    life4Name(S, "Water pipe", [2.6, 1.45, 1.0], 0.55);
    life4Name(S, "Sticky tip", [4.1, 0.55, 1.2], 0.55);
    life4Name(S, "Sieve plate: water in", [-1.4, 3.9, 0], 0.62);
    life4Name(S, "Sand", [-4.4, -0.7, 1.2], 0.55);
    n16View(S, [0, 2.6, 12], [0, 1.6, 0]);
    const draw = () => {
      let out = 0;
      xs.forEach((_, k) => {
        // a squeeze front runs from the sieve plate along the arm; a foot it has reached stretches down
        const e = simClamp(1 - Math.abs(step * (N + 4) - 2 - k) / 2.2),
          len = 0.45 + 0.75 * e;
        bulbs[k].scale.setScalar(1 - 0.5 * e);
        feet[k].scale.y = len;
        feet[k].position.y = 1.2 - len / 2;
        tips[k].position.y = 1.2 - len;
        out += e > 0.5 ? 1 : 0;
      });
      S.say(
        out
          ? "A bulb squeezes, water pushes into its foot, and the foot stretches and sticks. The squeeze runs along the arm, so the feet step in a wave (real arms have many more)."
          : "The feet are short and the bulbs are full of water. Slide on and a squeeze runs along the arm. A starfish has no bones to push with: water does it.",
      );
    };
    const walk = S.slider("Squeeze runs along", [0, 1, 0.35, 0.01], "", (v) => ((step = v), draw()));
    let on = false;
    if (!S.calm) S.toggle("Walk by herself", false, (v) => (on = v));
    S.frame((dt) => {
      water.tick(dt, 0.2);
      on && walk.set((step + dt * 0.12) % 1);
    });
  },
};

SIMS["lotus-stem"] = {
  title: "Air holes in a lotus stem",
  run(S) {
    const { T, scene } = S,
      holes = Array.from({ length: 6 }, (_, i) => [Math.cos(i * 1.047) * 0.27, Math.sin(i * 1.047) * 0.27]),
      stem = lifeMesh(
        T,
        new T.CylinderGeometry(0.55, 0.55, 6.4, 24, 1, true),
        lifeMat(T, 0x7fae5a, 0.35, { side: T.DoubleSide }),
        [0, 0.3, 0],
      ),
      leaf = lifeMesh(T, new T.CylinderGeometry(2.1, 2.1, 0.12, 36), lifeMat(T, 0x3f9b4a), [0, 3.5, 0]),
      pond = lifeMesh(T, new T.BoxGeometry(8, 3.6, 3), lifeMat(T, 0x3d93d6, 0.28), [0, -0.9, 0]),
      mud = simShape(T, new T.BoxGeometry(8, 1.6, 3), 0x5b4129, [0, -3.5, 0]),
      root = lifeMesh(
        T,
        new T.CylinderGeometry(0.5, 0.5, 3.6, 16).rotateZ(Math.PI / 2),
        lifeMat(T, 0xd8c9a0),
        [0.4, -3.1, 0],
      ),
      slice = new T.Group(),
      paths = holes.map(([x, z]) => [
        [x * 1.2, 3.4, z * 1.2],
        [x, 2.0, z],
        [x, -1.0, z],
        [x, -3.0, z],
        [x + 0.8 + (x > 0 ? 0.5 : -0.2), -3.2, z],
      ]),
      air = n16Flow(S, 30, 0xffffff, 0.09, (i, u, out) => n16Along(paths[i % 6], u, out)),
      rootHairs = [-1.2, 0.2, 1.6].map((x) =>
        lifeMesh(T, new T.CylinderGeometry(0.06, 0.03, 0.9, 6), lifeMat(T, 0xd8c9a0), [x, -3.9, 0.4], [1, 1, 1]),
      );
    let flow = 0.7;
    slice.add(
      lifeMesh(T, new T.CylinderGeometry(1.0, 1.0, 0.2, 28).rotateX(Math.PI / 2), lifeMat(T, 0x9fcf7c), [0, 0, 0]),
    );
    holes.forEach(([x, z]) =>
      slice.add(
        lifeMesh(T, new T.CylinderGeometry(0.2, 0.2, 0.24, 14).rotateX(Math.PI / 2), lifeMat(T, 0x17320f), [
          x * 2.4,
          z * 2.4,
          0,
        ]),
      ),
    );
    slice.position.set(3.0, 1.0, 0.6);
    pond.renderOrder = -1;
    pond.material.depthWrite = false;
    scene.add(stem, leaf, pond, mud, root, slice, ...rootHairs);
    const channel = lifeMat(T, 0xcfeffc, 0.15 + 0.55 * flow); // the air channels glow brighter with more flow
    holes.forEach(([x, z]) => scene.add(simRod(T, [x, 3.4, z], [x, -3.0, z], 0.07, channel)));
    life4Name(S, "Leaf", [-2.4, 3.9, 0.5], 0.62);
    life4Name(S, "Air holes in the stem", [-3.5, 1.6, 0.8], 0.62);
    life4Name(S, "Pond water", [-3.0, -0.6, 1.2], 0.6);
    life4Name(S, "Mud: almost no air", [-2.0, -2.2, 1.6], 0.6);
    life4Name(S, "Root", [2.6, -3.6, 1.6], 0.6);
    life4Name(S, "Slice of the stem", [3.0, 2.4, 0.6], 0.6);
    n16View(S, [0, 0.6, 19.5], [0.4, 0.2, 0], [8, 28]);
    S.slider("Air flowing down", [0, 1, 0.7, 0.05], "", (v) => {
      flow = v;
      channel.opacity = 0.15 + 0.55 * v;
      S.say(
        v < 0.05
          ? "No air is moving. Mud has almost no air, so a root would be stuck with nothing to breathe."
          : "Air goes in at the leaf and runs down the long holes in the stem to the root in the mud. The slice shows the holes.",
      );
    });
    S.frame((dt) => air.tick(dt, flow * 0.18));
  },
};

SIMS["lake-layers"] = {
  title: "Warm on top, cold below: lake layers",
  run(S) {
    const { T, scene } = S,
      N = 10,
      slabs = Array.from({ length: N }, (_, i) =>
        lifeMesh(T, new T.BoxGeometry(6, 0.47, 1.4), new T.MeshBasicMaterial({ color: 0x2d6fd3 }), [
          0,
          -2 + i * 0.48 + 0.24,
          0,
        ]),
      ),
      cold = new T.Color(0x2c63c9),
      warm = new T.Color(0xf0583a),
      rand = simRandom(7),
      seeds = Array.from({ length: 34 }, () => [rand(), rand() * 2 - 1, rand()]),
      dots = n16Flow(S, 34, 0xffffff, 0.08, (i, u, out) => {
        const [r, side, ph] = seeds[i],
          y = 2.0 - r * reach * 4.2;
        out.set(side * 2.6 + Math.sin((u + ph) * 6.28) * 0.18, y, 0.78);
      }),
      fish = new T.Group(),
      note = life4Name(S, "Cold, little air", [0, -0.9, 0.9], 0.62),
      tops = [
        life4Name(S, "Warm, light water", [0, 1.75, 0.9], 0.62),
        life4Name(S, "Quick change", [0, 0.3, 0.9], 0.62),
      ];
    let heat = 0.8,
      wind = 0.2,
      reach = 0.3;
    fish.add(
      lifeMesh(T, new T.SphereGeometry(0.4, 14, 10), lifeMat(T, 0xf2994a), [0, 0, 0], [1.4, 0.8, 0.5]),
      lifeMesh(T, new T.ConeGeometry(0.3, 0.5, 10).rotateZ(Math.PI / 2), lifeMat(T, 0xf2994a), [0.7, 0, 0]),
    );
    fish.position.set(-1.0, -1.65, 0.8);
    scene.add(...slabs, fish, lifeMesh(T, new T.BoxGeometry(6.4, 0.1, 1.5), lifeMat(T, 0x8a6a3c), [0, -2.05, 0]));
    life4Name(S, "White dots: oxygen", [0.5, 2.75, 0.9], 0.55);
    n16View(S, [0, 1.2, 14], [0, 0.6, 0]);
    const draw = () => {
      // the water as it would be with no mixing: warm at the top, falling quickly to 4 degrees; then the top layer stirred
      const top = 4 + 22 * heat,
        raw = (d) => 4 + (top - 4) * Math.exp(-d / 0.22),
        mixed = simClamp(wind * 1.15),
        temps = slabs.map((_, i) => {
          const d = (N - 1 - i) / (N - 1);
          if (d >= mixed) return raw(d);
          let sum = 0,
            n = 0;
          for (let j = 0; j <= mixed * (N - 1); j++, n++) sum += raw(j / (N - 1));
          return sum / n;
        });
      slabs.forEach((s, i) => s.material.color.copy(cold).lerp(warm, simClamp((temps[i] - 4) / 22)));
      reach = Math.max(0.3, mixed);
      note.userData.set(mixed > 0.8 ? "Air mixed down" : "Cold, little air");
      tops[0].userData.set(heat < 0.25 ? "Cool water" : mixed < 0.6 ? "Warm, light water" : "Mixed water");
      tops[1].visible = heat > 0.35 && mixed < 0.6;
      const layered = heat > 0.35 && mixed < 0.6;
      S.say(
        heat < 0.25
          ? "With little sun the top is as cold as the bottom. There are no layers, so air easily reaches the bottom."
          : layered
            ? "Sun warms the top, and warm water is lighter, so it floats on the cold water. Air from the top cannot reach the bottom."
            : "Wind and cool nights stir the lake from top to bottom, so the layers mix and air reaches the bottom. (A model: real lakes vary.)",
      );
    };
    S.slider("Sun heat", [0, 1, 0.8, 0.05], "", (v) => ((heat = v), draw()));
    S.slider("Wind", [0, 1, 0.2, 0.05], "", (v) => ((wind = v), draw()));
    S.frame((dt) => dots.tick(dt, 0.12));
  },
};

SIMS["salty-fish"] = {
  title: "River fish and sea fish",
  run(S) {
    const { T, scene } = S,
      BODY = 0.35, // how salty a fish's own body is (the same for both fish here, to keep the picture simple)
      water = lifeMesh(T, new T.BoxGeometry(9, 5.2, 3), lifeMat(T, 0x3d93d6, 0.22), [0, 0.4, 0]),
      fish = new T.Group(),
      shell = lifeMesh(T, new T.SphereGeometry(1, 24, 16), lifeMat(T, 0xf2994a, 0.75), [0, 0, 0], [2.3, 1.1, 0.9]),
      tail = lifeMesh(T, new T.ConeGeometry(0.8, 1.3, 14).rotateZ(Math.PI / 2), lifeMat(T, 0xf2994a), [-2.6, 0, 0]),
      eye = lifeMesh(T, new T.SphereGeometry(0.12, 10, 8), lifeMat(T, 0x111111), [1.6, 0.25, 0.7]),
      inside = Array.from({ length: 12 }, (_, i) =>
        lifeMesh(T, new T.BoxGeometry(0.2, 0.2, 0.2), lifeMat(T, 0xffffff), [
          (i % 4) * 0.7 - 1.0,
          ((i / 4) | 0) * 0.4 - 0.4,
          0,
        ]),
      ),
      rand = simRandom(11),
      outside = Array.from({ length: 36 }, () => [rand() * 8 - 4, rand() * 4.4 - 1.7, rand() * 2 - 1]),
      grains = waveDots(T, 36, 0xffffff, 0.09),
      arrows = [-1.4, 0, 1.4].flatMap((x) => [simArrow(S, 0x6ad1ff, 0.07), simArrow(S, 0x6ad1ff, 0.07)]),
      tag = life4Name(S, "Rohu (river fish)", [0, -0.1, 1.0], 0.62),
      flow = life4Name(S, "Water leaves the body", [0, 3.3, 0], 0.7);
    let salt = 0.05,
      kind = 0;
    fish.add(shell, tail, eye, ...inside);
    water.renderOrder = -1;
    water.material.depthWrite = false;
    scene.add(water, fish, grains);
    life4Name(S, "White dots: salt", [-2.3, -2.5, 1.0], 0.55);
    n16View(S, [0, 1.8, 14], [0, 0.6, 0]);
    const draw = () => {
      const net = salt - BODY, // positive: the water outside is saltier, so water leaves the body
        fine = kind === 0 ? salt < 0.3 : salt > 0.55;
      outside.forEach(([x, y, z], i) => grains.userData.put(i, x, y, z, i / 36 < salt ? 1 : 0.001));
      grains.userData.done();
      shell.scale.set(2.3, 1.1 * (1 - net * 0.12), 0.9 * (1 - net * 0.12));
      arrows.forEach((a, i) => {
        // water going out starts at the skin and points away; water coming in points at the skin
        const up = i % 2 === 0 ? 1 : -1,
          len = Math.min(1.0, Math.abs(net) * 2.4);
        a.set([-1.4, 0, 1.4][i >> 1], up * (net > 0 ? 1.0 : 1.0 + len), 0.3, 0, up * (net > 0 ? len : -len), 0);
      });
      flow.userData.set(
        Math.abs(net) < 0.08 ? "Water in balance" : net > 0 ? "Water leaves the body" : "Water seeps in",
      );
      tag.userData.set(kind ? "Pomfret (sea fish)" : "Rohu (river fish)");
      S.say(
        fine
          ? kind
            ? "Pomfret lives in salty water. Water keeps leaving her body, so she drinks the sea and pushes the extra salt out of her gills. (Simplified.)"
            : "Fresh water keeps seeping into Rohu. Her kidneys pass out lots of water to stay balanced. (Simplified.)"
          : kind
            ? "Fresh water floods into Pomfret. Her body is made for salty water, so she swells and is in trouble."
            : "Salty water pulls the water out of Rohu. She dries out and is in trouble.",
      );
    };
    const sl = S.slider("Salt in the water", [0, 1, 0.05, 0.05], "", (v) => ((salt = v), draw()));
    S.buttons([
      ["River water", () => sl.set(0.05)],
      ["Sea water", () => sl.set(0.95)],
    ]);
    S.buttons([
      ["Rohu", () => ((kind = 0), draw())],
      ["Pomfret", () => ((kind = 1), draw())],
    ]);
    if (!S.calm) S.frame((dt, t) => (fish.position.y = Math.sin(t * 1.2) * 0.12));
  },
};

SIMS["push-to-move"] = {
  title: "Push back, go forward",
  run(S) {
    const { T, scene } = S,
      mat = (c, o) => lifeMat(T, c, o),
      add = (g, geo, color, at, scale, o) => g.add(lifeMesh(T, geo, mat(color, o), at, scale)),
      pushArrow = simArrow(S, 0xff8a3c, 0.09),
      goArrow = simArrow(S, 0x7be07b, 0.09),
      pushTag = life4Name(S, "Foot pushes ground back", [0, 0, 0], 0.62),
      goTag = life4Name(S, "Body goes forward", [0, 0, 0], 0.62),
      ground = simShape(T, new T.BoxGeometry(14, 0.3, 4), 0x7a9a4a, [0, -0.15, 0]),
      water = lifeMesh(T, new T.BoxGeometry(14, 4.6, 4), mat(0x3d93d6, 0.22), [0, 2.2, 0]),
      marks = Array.from({ length: 6 }, (_, i) =>
        simShape(T, new T.SphereGeometry(0.16, 10, 8), 0xffffff, [0, 0, -1.4 + (i % 3) * 0.2]),
      ),
      // each animal: its group, and pose(p) for p, how far through one stroke (0 to 1)
      horse = (() => {
        const g = new T.Group(),
          legs = [
            [1.0, 0.35, 0],
            [-1.0, 0.35, 0.5],
            [1.0, -0.35, 0.5],
            [-1.0, -0.35, 0],
          ].map(([x, z, late]) => {
            const pivot = new T.Group(),
              leg = lifeMesh(T, new T.CylinderGeometry(0.14, 0.1, 1, 10), mat(0x8a5a33), [0, -0.5, 0]);
            pivot.add(leg);
            pivot.position.set(x, 1.9, z);
            g.add(pivot);
            return { pivot, leg, x, late };
          });
        add(g, new T.BoxGeometry(2.8, 1.1, 1.0), 0x8a5a33, [0, 2.4, 0], [1, 1, 1]);
        add(g, new T.BoxGeometry(0.7, 1.5, 0.5), 0x8a5a33, [1.6, 3.1, 0], [1, 1, 1]);
        add(g, new T.BoxGeometry(1.1, 0.5, 0.5), 0x8a5a33, [2.0, 3.7, 0], [1, 1, 1]);
        scene.add(g);
        return {
          g,
          pose(p) {
            let foot = null;
            legs.forEach(({ pivot, leg, x, late }) => {
              const q = (p + late) % 1,
                stance = q < 0.5,
                u = stance ? q * 2 : (q - 0.5) * 2,
                th = stance ? 0.5 - u : -0.5 + u,
                len = stance ? 1.9 / Math.cos(th) : 1.1;
              pivot.rotation.z = th;
              leg.scale.y = len;
              leg.position.y = -len / 2;
              if (stance && !foot) foot = [x + len * Math.sin(th), 0.15];
            });
            return foot && { push: [foot[0], 0.3, 0.7, -1.7, 0, 0], go: [0.2, 4.6, 0.2, 1.8, 0, 0] };
          },
        };
      })(),
      bird = (() => {
        const g = new T.Group(),
          wings = [1, -1].map((s) => {
            const pivot = new T.Group();
            add(pivot, new T.BoxGeometry(1.5, 0.08, 2.6), 0x2f6fb5, [-0.2, 0, s * 1.3], [1, 1, 1]);
            pivot.position.set(0, 3.3, s * 0.3);
            g.add(pivot);
            return { pivot, s };
          });
        add(g, new T.SphereGeometry(1, 18, 12), 0x2f6fb5, [0, 3, 0], [1.6, 0.8, 0.7]);
        add(g, new T.SphereGeometry(0.5, 14, 10), 0xe8b04a, [1.6, 3.4, 0], [1, 1, 1]);
        add(g, new T.ConeGeometry(0.15, 0.6, 8).rotateZ(-Math.PI / 2), 0xe8663d, [2.25, 3.35, 0], [1, 1, 1]);
        add(g, new T.BoxGeometry(1.0, 0.1, 0.8), 0x2f6fb5, [-1.9, 3.0, 0], [1, 1, 1]);
        scene.add(g);
        return {
          g,
          pose(p) {
            const up = 0.9 * Math.cos(p * Math.PI * 2),
              down = p < 0.5;
            wings.forEach(({ pivot, s }) => (pivot.rotation.x = -s * up));
            return {
              push: down ? [-0.2, 3.1, 1.6, -0.5, -1.8, 0] : null,
              go: [0.2, 4.0, 0.2, 0.5, down ? 1.6 : 0, 0],
            };
          },
        };
      })(),
      fish = (() => {
        const g = new T.Group(),
          tail = new T.Group();
        add(tail, new T.ConeGeometry(0.7, 1.2, 12).rotateZ(Math.PI / 2), 0xf2994a, [-0.6, 0, 0], [1, 1, 0.3]);
        tail.position.set(-1.7, 2, 0);
        add(g, new T.SphereGeometry(1, 20, 14), 0xf2994a, [0, 2, 0], [1.9, 0.8, 0.6]);
        add(g, new T.SphereGeometry(0.1, 8, 6), 0x111111, [1.3, 2.2, 0.5], [1, 1, 1]);
        g.add(tail);
        scene.add(g);
        return {
          g,
          pose(p) {
            const c = Math.cos(p * Math.PI * 2),
              f = Math.abs(c);
            tail.rotation.y = 0.7 * Math.sin(p * Math.PI * 2);
            return { push: [-2.6, 2, 0.4, -1.9 * f, 0, 0], go: [0.2, 3.2, 0.2, 1.9 * f, 0, 0] };
          },
        };
      })(),
      squid = (() => {
        const g = new T.Group(),
          body = lifeMesh(T, new T.SphereGeometry(1, 20, 14), mat(0xd9798c), [0, 2.4, 0], [1.9, 0.7, 0.7]),
          jet = lifeMesh(T, new T.ConeGeometry(0.4, 1, 12).rotateZ(Math.PI / 2), mat(0xcfeefc, 0.7), [-2.2, 2.2, 0]);
        g.add(body, jet);
        for (let i = 0; i < 5; i++)
          add(
            g,
            new T.CylinderGeometry(0.06, 0.03, 1.2, 6).rotateZ(Math.PI / 2),
            0xd9798c,
            [2.7, 2.2 + (i - 2) * 0.14, (i - 2) * 0.14],
            [1, 1, 1],
          );
        add(g, new T.ConeGeometry(0.5, 0.9, 3).rotateZ(Math.PI / 2), 0xd9798c, [-1.9, 2.4, 0], [1, 1, 0.3]);
        add(g, new T.SphereGeometry(0.13, 8, 6), 0x111111, [1.4, 2.7, 0.5], [1, 1, 1]);
        scene.add(g);
        return {
          g,
          pose(p) {
            const s = p < 0.3 ? Math.sin((p / 0.3) * Math.PI) : 0;
            body.scale.set(1.9, 0.7 - 0.2 * s, 0.7 - 0.2 * s);
            jet.scale.set(2.4 * s + 0.001, 1, 1);
            jet.position.x = -1.9 - 1.2 * s;
            return s > 0.05 ? { push: [-1.9, 2.2, 0.5, -2.0 * s, 0, 0], go: [0.2, 3.5, 0.2, 2.0 * s, 0, 0] } : null;
          },
        };
      })(),
      KINDS = [
        {
          name: "Horse",
          kit: horse,
          medium: "ground",
          push: "Foot pushes ground back",
          go: "Body goes forward",
          say: "Her foot pushes the ground backwards, so the ground pushes her forwards. Slide to step.",
        },
        {
          name: "Bird",
          kit: bird,
          medium: "air",
          push: "Wing pushes air down",
          go: "Body goes up",
          say: "Her wing pushes air down, so the air pushes her up. Slide to flap.",
        },
        {
          name: "Fish",
          kit: fish,
          medium: "water",
          push: "Tail pushes water back",
          go: "Body goes forward",
          say: "Her tail pushes water back, so the water pushes her forwards. Slide to swish.",
        },
        {
          name: "Squid",
          kit: squid,
          medium: "water",
          push: "Jet pushes water back",
          go: "Body goes forward",
          say: "She squirts water backwards and shoots forwards. A squid has no backbone at all. Slide to squirt.",
        },
      ];
    let kind = 0,
      p = 0.15,
      auto = false;
    water.renderOrder = -1;
    water.material.depthWrite = false;
    scene.add(ground, water, ...marks);
    n16View(S, [3.5, 4.5, 11.5], [0.2, 2.2, 0], [5, 18]);
    const draw = () => {
      const k = KINDS[kind],
        pose = k.kit.pose(p),
        flat = k.medium === "ground";
      KINDS.forEach((o) => (o.kit.g.visible = o === k));
      ground.visible = flat;
      water.visible = k.medium === "water";
      marks.forEach((m, i) => {
        m.position.x = ((((i * 2.4 + 6 - p * 2.4) % 14.4) + 14.4) % 14.4) - 7.2;
        m.position.y = flat ? 0.2 : k.medium === "air" ? 1 + (i % 3) : 0.6 + (i % 4);
        m.material.color.setHex(flat ? 0x5b4a2a : k.medium === "air" ? 0xffffff : 0xcfeefc);
      });
      pushArrow.g.visible = goArrow.g.visible = !!pose;
      pushTag.visible = goTag.visible = !!pose;
      if (pose) {
        pushArrow.set(...pose.push);
        goArrow.set(...pose.go);
        pushTag.userData.set(k.push);
        goTag.userData.set(k.go);
        pushTag.position.set(pose.push[0] + pose.push[3] / 2, pose.push[1] - 0.9, 0.8);
        goTag.position.set(pose.go[0] + pose.go[3] / 2, pose.go[1] + 0.7, 0.4);
      }
      S.say(k.say);
    };
    const stroke = S.slider("One stroke", [0, 1, 0.15, 0.01], "", (v) => ((p = v), draw()));
    S.buttons(KINDS.map((k, i) => [k.name, () => ((kind = i), draw())]));
    if (!S.calm) S.toggle("Move by herself", false, (on) => (auto = on));
    S.frame((dt) => auto && stroke.set((p + dt * 0.5) % 1));
  },
};

// a pile of thin flat plates with gaps between them, along x: the gill threads of a fish, the pages of a spider's book lung
const n16Plates = (T, color, count) => {
  const g = new T.Group();
  for (let i = 0; i < count; i++)
    g.add(lifeMesh(T, new T.BoxGeometry(3.2, 0.1, 1.7), lifeMat(T, color, 0.85), [0, (i - (count - 1) / 2) * 0.38, 0]));
  return g;
};

SIMS["five-ways-to-breathe"] = {
  title: "Five ways to breathe",
  run(S) {
    const { T, scene } = S,
      mat = lifeMat,
      tube = (pts, r, color) => new T.Mesh(simPipe(T, pts, r, 24), mat(T, color)),
      group = (...parts) => {
        const g = new T.Group();
        g.add(...parts);
        g.visible = false;
        scene.add(g);
        return g;
      },
      ang = (i, n, r, z = 0.1) => [Math.cos((i / n) * 6.283) * r, Math.sin((i / n) * 6.283) * r, z],
      spots = [-2, -1, 0, 1, 2],
      WORM = group(
        lifeMesh(T, new T.CylinderGeometry(1.9, 1.9, 0.5, 40).rotateX(Math.PI / 2), mat(T, 0xc9776a, 0.55), [0, 0, 0]),
        lifeMesh(T, new T.TorusGeometry(1.45, 0.1, 10, 40), mat(T, 0xd62839), [0, 0, 0.1]),
        lifeMesh(T, new T.CylinderGeometry(0.6, 0.6, 0.55, 20).rotateX(Math.PI / 2), mat(T, 0x8a5a33), [0, 0, 0]),
      ),
      FISH = group(n16Plates(T, 0xf08a9b, 7)),
      LOCUST = group(
        lifeMesh(T, new T.CapsuleGeometry(1.0, 4.4, 8, 20).rotateZ(Math.PI / 2), mat(T, 0x8bc34a, 0.35), [0, 0.2, 0]),
        ...spots.flatMap((x) => [
          lifeMesh(T, new T.SphereGeometry(0.14, 10, 8), mat(T, 0x222222), [x * 0.9, 0.2, 0.95]),
          tube(
            [
              [x * 0.9, 0.2, 0.9],
              [x * 0.9, 0.2, 0.1],
              [x * 0.9, 0.8, -0.2],
            ],
            0.05,
            0xfff3c4,
          ),
          tube(
            [
              [x * 0.9, 0.2, 0.1],
              [x * 0.9, -0.5, -0.2],
            ],
            0.05,
            0xfff3c4,
          ),
        ]),
      ),
      SPIDER = group(
        lifeMesh(T, new T.BoxGeometry(3.6, 3.2, 1.9), mat(T, 0x8d7a66, 0.25), [0, 0, 0]),
        n16Plates(T, 0xf0c6c6, 8),
        lifeMesh(T, new T.BoxGeometry(0.1, 0.8, 1.0), mat(T, 0x222222), [-1.85, 1.2, 0]),
      ),
      SNAIL = group(
        lifeMesh(
          T,
          new T.SphereGeometry(2.1, 28, 16, 0, Math.PI * 2, 0, Math.PI / 2),
          mat(T, 0xd9c7a0, 0.45),
          [0, -0.9, 0],
        ),
        ...[-1.2, -0.6, 0, 0.6, 1.2].map((z) =>
          tube(
            [
              [-1.7, -0.7, z * 0.8],
              [-0.9, 0.55 - Math.abs(z) * 0.3, z],
              [0.3, 0.85 - Math.abs(z) * 0.3, z],
              [1.3, 0.3, z * 0.8],
            ],
            0.05,
            0xd62839,
          ),
        ),
        lifeMesh(T, new T.TorusGeometry(0.22, 0.07, 8, 16).rotateY(Math.PI / 2), mat(T, 0x3a2a1a), [2.05, -1.1, 0.4]),
      ),
      row = (n, from) => Array.from({ length: n }, (_, i) => from(i)),
      BREATHS = [
        {
          name: "Worm",
          g: WORM,
          say: "An earthworm has no lungs. Oxygen soaks in through her thin, wet skin into the blood just under it.",
          tags: [
            ["Thin wet skin", -2.0, 2.3, 0.5],
            ["Blood", 0, -1.8, 0.7],
            ["Her gut", 0, 0.0, 0.7],
          ],
          paths: row(8, (i) => [ang(i, 8, 3.5), ang(i, 8, 1.95), ang(i, 8, 1.45)]),
        },
        {
          name: "Fish",
          g: FISH,
          say: "A fish has gills. Water flows between thin red threads, and oxygen slips from the water into the blood inside them.",
          tags: [
            ["Gill threads", 1.6, 2.2, 0.5],
            ["Water flows in", -2.2, 2.2, 0.5],
            ["Blood inside", 0, -2.4, 0.9],
          ],
          paths: row(8, (i) => [
            [-3.8, (i - 3.5) * 0.38 + 0.19, 0],
            [-1.6, (i - 3.5) * 0.38 + 0.19, 0],
            [1.6, (i - 3.5) * 0.38 + 0.19, 0],
            [3.8, (i - 3.5) * 0.38 + 0.19, 0],
          ]),
        },
        {
          name: "Locust",
          g: LOCUST,
          say: "A locust breathes through air holes in her sides. Air tubes carry air to every part of her body, with no lungs.",
          tags: [
            ["Air holes", 0, -1.9, 1.0],
            ["Air tubes", -2.6, 1.7, 0.5],
            ["Her body", 2.4, 1.7, 0.5],
          ],
          paths: row(10, (i) => {
            const x = spots[i % 5] * 0.9;
            return [
              [x, 0.2, 2.6],
              [x, 0.2, 0.9],
              [x, 0.2, 0.1],
              [x, i % 2 ? -0.5 : 0.8, -0.2],
            ];
          }),
        },
        {
          name: "Spider",
          g: SPIDER,
          say: "A spider has book lungs: a pocket of thin pages like a book. Air slides in at a slit and oxygen passes into the blood in the pages.",
          tags: [
            ["Slit: air in", -2.4, 2.4, 0.5],
            ["Thin pages", 0.4, 2.3, 0.9],
            ["Blood", 2.2, -2.2, 0.9],
          ],
          paths: row(8, (i) => [
            [-3.9, 1.2, 0],
            [-1.85, 1.2, 0],
            [-1.2, (i - 3.5) * 0.38 + 0.19, 0],
            [1.4, (i - 3.5) * 0.38 + 0.19, 0],
          ]),
        },
        {
          name: "Snail",
          g: SNAIL,
          say: "A land snail has one lung: an air sac with a breathing hole. Oxygen passes into a net of blood vessels in the roof.",
          tags: [
            ["Breathing hole", 2.6, -2.2, 0.9],
            ["Air sac", 0, -1.5, 1.0],
            ["Blood net", -0.6, 2.0, 0.5],
          ],
          paths: row(8, (i) => [
            [3.8, -1.3, (i % 4) * 0.3 - 0.4],
            [2.1, -1.1, 0.4],
            [0.9, -0.2, (i % 4) * 0.3 - 0.4],
            [-0.2, 0.6, (i - 3.5) * 0.3],
          ]),
        },
      ],
      names = BREATHS[0].tags.map(([t, x, y, z]) => life4Name(S, "Breathing hole", [x, y, z], 0.62)),
      dots = n16Flow(S, 24, 0xcfeefc, 0.09, (i, u, out) => n16Along(cur.paths[i % cur.paths.length], u, out));
    let cur = BREATHS[0],
      speed = 0.6;
    life4Name(S, "Light dots: oxygen", [0, 3.1, 0], 0.55);
    n16View(S, [0, 1.4, 12.5], [0, 0.4, 0]);
    const show = (b) => {
      cur = b;
      BREATHS.forEach((o) => (o.g.visible = o === b));
      names.forEach((n, i) => (n.userData.set(b.tags[i][0]), n.position.set(...b.tags[i].slice(1))));
      S.say(b.say);
    };
    S.slider("Breathing speed", [0, 1, 0.6, 0.05], "", (v) => (speed = v));
    S.buttons(BREATHS.map((b) => [b.name, () => show(b)]));
    show(cur);
    S.frame((dt) => dots.tick(dt, speed * 0.2));
  },
};

SIMS["octopus-nerves"] = {
  title: "Octopus: three hearts and clever arms",
  run(S) {
    const { T, scene } = S,
      mat = lifeMat,
      ARMS = 8,
      SEG = 9,
      skin = mat(T, 0xd9694f, 0.4),
      mantle = lifeMesh(T, new T.SphereGeometry(1, 28, 18), skin, [0, 1.9, 0], [1.5, 1.3, 1.3]),
      brain = lifeMesh(T, new T.SphereGeometry(0.5, 16, 12), mat(T, 0xff8fb3), [0.2, 1.95, 0.3]),
      hearts = [
        [0, 1.4, -0.3, 0.3],
        [-0.95, 1.5, 0, 0.22],
        [0.95, 1.5, 0, 0.22],
      ].map(([x, y, z, r]) => lifeMesh(T, new T.SphereGeometry(r, 14, 10), mat(T, 0xd62839), [x, y, z])),
      eyes = [-1, 1].map((s) => lifeMesh(T, new T.SphereGeometry(0.2, 12, 10), mat(T, 0xf4e6d0), [1.2, 2.3, s * 0.65])),
      armSkin = Array.from({ length: ARMS * SEG }, (_, n) =>
        lifeMesh(T, new T.SphereGeometry(0.5 - (n % SEG) * 0.045, 12, 8), skin, [0, 0.4, 0]),
      ),
      cords = Array.from({ length: ARMS * SEG }, () =>
        lifeMesh(T, new T.SphereGeometry(0.09, 8, 6), mat(T, 0xffd23c), [0, 0.4, 0]),
      ),
      count = [
        life4Name(S, "Brain: 1 part", [0.2, 3.5, 0.3], 0.62),
        life4Name(S, "Arms: 2 parts", [-3.4, 1.2, 1.5], 0.62),
      ],
      names = [
        life4Name(S, "Brain", [0.2, 3.2, 0.3], 0.62),
        life4Name(S, "Main heart", [-2.7, 2.4, 0.9], 0.62),
        life4Name(S, "Gill heart", [2.6, 2.2, 0.9], 0.62),
        life4Name(S, "Arm nerve cord", [3.3, -0.6, 2.4], 0.6),
      ];
    const curl = new Array(ARMS).fill(0),
      shown = [true, true, true, false];
    let seeThrough = 0.7,
      poked = -1,
      since = 9;
    scene.add(
      mantle,
      brain,
      ...hearts,
      ...eyes,
      ...armSkin,
      ...cords,
      simShape(T, new T.CylinderGeometry(5.6, 5.6, 0.2, 40), 0xc9b27a, [0, -0.15, 0]),
    );
    n16View(S, [0, 9, 12.5], [0, 1.0, 0], [7, 22]);
    const draw = () => {
      skin.opacity = 0.9 - 0.75 * seeThrough;
      for (let a = 0; a < ARMS; a++) {
        let x = Math.cos((a / ARMS) * 6.283) * 1.1,
          z = Math.sin((a / ARMS) * 6.283) * 1.1,
          head = (a / ARMS) * 6.283;
        for (let k = 0; k < SEG; k++) {
          const n = a * SEG + k,
            r = 0.5 - k * 0.045;
          head += curl[a] * 0.2;
          x += Math.cos(head) * 0.45;
          z += Math.sin(head) * 0.45;
          armSkin[n].position.set(x, r * 0.9 - 0.05, z);
          cords[n].position.set(x, r * 0.9 - 0.05, z);
          // a poke sends a flash of signal from the tip up the nerve cord
          const front = (since / 0.9) * (SEG + 2) - 1,
            lit = a === poked && Math.abs(SEG - 1 - k - front) < 1.3;
          cords[n].material.color.setHex(lit ? 0xffffff : 0xffd23c);
          cords[n].scale.setScalar(lit ? 1.8 : 1);
        }
      }
      brain.visible = shown[0];
      brain.material.color.setHex(poked >= 0 && since > 0.7 && since < 1.2 ? 0xffffff : 0xff8fb3);
      hearts.forEach((h) => (h.visible = shown[1]));
      cords.forEach((c) => (c.visible = shown[2]));
      count.forEach((c) => (c.visible = shown[3]));
      names[0].visible = shown[0];
      names[1].visible = names[2].visible = shown[1];
      names[3].visible = shown[2];
      S.say(
        shown[3]
          ? "Most of an octopus's nerve cells are not in her head: about two thirds are in her arms. So each arm can work a little by herself."
          : "An octopus has three hearts: one pumps blood round the body and two pump it past the gills. Poke an arm to see the signal run.",
      );
    };
    S.slider("See inside", [0, 1, 0.7, 0.05], "", (v) => ((seeThrough = v), draw()));
    S.toggle("Hearts", true, (on) => ((shown[1] = on), draw()));
    S.toggle("Brain", true, (on) => ((shown[0] = on), draw()));
    S.toggle("Arm nerves", true, (on) => ((shown[2] = on), draw()));
    S.toggle("Count nerve cells", false, (on) => ((shown[3] = on), draw()));
    S.buttons([
      [
        "Poke an arm",
        () => {
          poked = (poked + 3) % ARMS;
          since = S.calm ? 0.45 : 0;
          curl[poked] = 0.7;
          draw();
        },
      ],
    ]);
    S.frame((dt, t) => {
      if (poked >= 0 && !S.calm && since < 2.4) {
        since += dt;
        curl[poked] = 0.7 * Math.max(0, 1 - Math.max(0, since - 0.9) / 1.0);
        draw();
      }
      hearts.forEach((h, i) => h.scale.setScalar(S.calm ? 1 : 1 + 0.18 * Math.sin(t * (i ? 5 : 4))));
    });
  },
};

SIMS["crab-moult"] = {
  title: "Outgrowing the armour: moulting",
  run(S) {
    const { T, scene } = S,
      mat = lifeMat,
      oldShell = lifeMesh(
        T,
        new T.SphereGeometry(1, 26, 16, 0, Math.PI * 2, 0, Math.PI / 2),
        mat(T, 0x8a4b3a, 0.6),
        [0, 0.5, 0],
        [2.2, 1.2, 1.6],
      ),
      crab = new T.Group(),
      shellMat = mat(T, 0xf1b8ad, 0.7),
      body = lifeMesh(T, new T.SphereGeometry(1, 26, 16), shellMat, [0, 0.9, 0], [1.9, 0.85, 1.35]),
      claws = [-1, 1].map((s) => lifeMesh(T, new T.SphereGeometry(0.45, 14, 10), shellMat, [2.1, 0.8, s * 1.4])),
      eyes = [-1, 1].map((s) => lifeMesh(T, new T.SphereGeometry(0.12, 10, 8), mat(T, 0x111111), [1.7, 1.7, s * 0.5])),
      legs = [-1, 1].flatMap((s) =>
        [-0.9, -0.2, 0.5].map((x) =>
          lifeMesh(T, new T.CylinderGeometry(0.09, 0.07, 1.4, 8).rotateX(s * 1.1), shellMat, [x, 0.55, s * 1.9]),
        ),
      ),
      state = life4Name(S, "The old shell splits", [0, 3.7, 0], 0.7),
      oldTag = life4Name(S, "Old shell", [0, 2.2, 0], 0.62);
    let t = 0.3;
    crab.add(body, ...claws, ...eyes, ...legs);
    scene.add(crab, oldShell, simShape(T, new T.BoxGeometry(12, 0.3, 5), 0xd9c08a, [0, -0.15, 0]));
    n16View(S, [0, 5.5, 10.5], [0.6, 1.0, 0], [6, 20]);
    const pale = new T.Color(0xf1b8ad),
      hard = new T.Color(0xc0452f),
      draw = () => {
        const grow = simEase(t, 0, 0.3),
          split = simEase(t, 0.3, 0.5),
          leave = simEase(t, 0.5, 0.7),
          harden = simEase(t, 0.72, 1),
          size = 0.9 + 0.3 * grow + 0.3 * leave;
        crab.scale.setScalar(size);
        crab.position.x = 0.4 * leave;
        oldShell.position.set(-split * 0.4 - leave * 3.6, 0.5 + split * 0.9 - leave * 0.8, 0);
        oldShell.rotation.z = split * 0.5 * (1 - leave);
        shellMat.color.copy(pale).lerp(hard, harden);
        shellMat.opacity = 0.6 + 0.4 * harden;
        shellMat.transparent = harden < 1;
        state.userData.set(
          t < 0.3 ? "Too tight!" : t < 0.5 ? "The old shell splits" : t < 0.72 ? "Soft: hiding" : "Hard again, bigger",
        );
        oldTag.position.set(oldShell.position.x, oldShell.position.y + 1.6, 0);
        S.say(
          t < 0.3
            ? "A crab's shell cannot stretch. As she grows inside it, the body fills it up and the shell gets tight."
            : t < 0.5
              ? "The old shell splits at the back, and she pulls herself out. She does this many times as she grows."
              : t < 0.72
                ? "Her new shell is soft and she puffs up bigger. For a while she is easy to hurt, so she hides."
                : "The new shell hardens, now with room to grow. Insects and prawns shed their armour too.",
        );
      };
    const sl = S.slider("Time passing", [0, 1, 0.3, 0.01], "", (v) => ((t = v), draw()));
    let auto = false;
    if (!S.calm) S.toggle("Grow by herself", false, (on) => (auto = on));
    S.frame((dt) => auto && sl.set((t + dt * 0.08) % 1));
  },
};

SIMS["mangrove-roots"] = {
  title: "Mangrove roots that breathe air",
  run(S) {
    const { T, scene } = S,
      mat = lifeMat,
      rand = simRandom(5),
      roots = Array.from({ length: 28 }, () => ({ x: rand() * 12 - 6, z: rand() * 4 - 2, h: 0.85 + rand() * 0.45 })),
      mud = simShape(T, new T.BoxGeometry(14, 1.2, 6), 0x5a4632, [0, -0.6, 0]),
      sea = lifeMesh(T, new T.BoxGeometry(14, 3, 6), mat(T, 0x3d93d6, 0.4), [0, 0, 0]),
      air = n16Flow(S, 22, 0xffffff, 0.09, (i, u, out) => {
        const { x, z, h } = roots[i];
        if (h < level) return;
        n16Along(
          [
            [x, h + 0.9, z + 0.1],
            [x, h, z],
            [x, 0.2, z],
            [x + 0.6, -0.5, z + 0.2],
          ],
          u,
          out,
        );
      }),
      note = life4Name(S, "Salty tide water", [3.6, 0, 1.5], 0.62);
    let level = -0.2;
    roots.forEach(({ x, z, h }) => {
      scene.add(lifeMesh(T, new T.CylinderGeometry(0.06, 0.05, h, 6), mat(T, 0x7b5a3a), [x, h / 2, z]));
    });
    [-3.6, 0.2, 3.8].forEach((x, i) => {
      const trunk = lifeMesh(T, new T.CylinderGeometry(0.2, 0.3, 2.4, 10), mat(T, 0x6b4a2a), [x, 1.4, -2.2 + i * 0.3]);
      scene.add(
        trunk,
        lifeMesh(T, new T.SphereGeometry(1.3, 16, 12), mat(T, 0x3f8f4a), [x, 3.5, -2.2 + i * 0.3], [1.3, 0.8, 1]),
      );
      for (let r = 0; r < 4; r++) {
        const side = r < 2 ? -1 : 1,
          z0 = -2.2 + i * 0.3,
          d = 0.7 + (r % 2) * 0.5;
        scene.add(
          simTube(
            T,
            [
              [x, 1.8, z0],
              [x + side * d * 0.7, 1.2, z0],
              [x + side * d * 1.3, 0.4, z0 + 0.2],
              [x + side * d * 1.5, -0.2, z0 + 0.3],
            ],
            0.07,
            mat(T, 0x6b4a2a),
          ),
        );
      }
    });
    sea.renderOrder = -1;
    sea.material.depthWrite = false;
    scene.add(mud, sea);
    life4Name(S, "Mangrove tree", [-3.6, 5.1, 0], 0.62);
    life4Name(S, "Breathing roots", [-1.2, 1.7, 1.5], 0.62);
    life4Name(S, "Mud: little air", [-3.4, -0.5, 3.1], 0.5);
    n16View(S, [0, 3.0, 11.5], [0, 1.6, 0]);
    const draw = (tide) => {
      level = -0.3 + tide * 1.7;
      sea.position.y = level - 1.5;
      note.position.set(3.6, Math.max(level, 0) + 0.5, 1.5);
      const under = roots.filter((r) => r.h < level).length;
      S.say(
        under === 0
          ? "At low tide the pencil roots stand in the air. Tiny pores at their tips let air in, and it runs down to the roots in the mud."
          : under === roots.length
            ? "At high tide the sea covers every root, so no air gets in. The mangrove waits and breathes again when the tide goes out."
            : "The tide is rising. Roots under the water cannot breathe; the tall ones still can.",
      );
    };
    S.slider("Tide", [0, 1, 0.15, 0.05], "", draw);
    S.frame((dt) => air.tick(dt, 0.3));
  },
};

SIMS["swim-bladder"] = {
  title: "A fish's gas bag: rise and sink",
  run(S) {
    const { T, scene } = S,
      mat = lifeMat,
      fish = new T.Group(),
      pond = lifeMesh(T, new T.BoxGeometry(10, 8, 3), mat(T, 0x3d93d6, 0.18), [0, 0.5, 0]),
      bladder = lifeMesh(T, new T.SphereGeometry(1, 20, 14), mat(T, 0xffffff, 0.75), [0.1, 0.15, 0]),
      up = simArrow(S, 0x7be07b, 0.09),
      down = simArrow(S, 0xff8a8a, 0.09),
      upTag = life4Name(S, "Water pushes up", [0, 0, 0.6], 0.62),
      downTag = life4Name(S, "Weight pulls down", [0, 0, 0.6], 0.62),
      bagTag = life4Name(S, "Gas bag", [0, 0, 0.9], 0.55);
    let gas = 0.5,
      y = 0;
    fish.add(
      lifeMesh(T, new T.SphereGeometry(1, 24, 16), mat(T, 0xf2994a, 0.55), [0, 0, 0], [2.2, 1.0, 0.7]),
      lifeMesh(T, new T.ConeGeometry(0.7, 1.2, 12).rotateZ(Math.PI / 2), mat(T, 0xf2994a), [-2.6, 0, 0], [1, 1, 0.4]),
      lifeMesh(T, new T.SphereGeometry(0.12, 8, 6), mat(T, 0x111111), [1.6, 0.25, 0.6]),
      bladder,
    );
    pond.renderOrder = -1;
    pond.material.depthWrite = false;
    scene.add(fish, pond, simShape(T, new T.BoxGeometry(10, 0.5, 3), 0xd9c08a, [0, -3.7, 0]));
    life4Name(S, "Pond floor", [3.4, -3.2, 1.0], 0.55);
    n16View(S, [0, 1.0, 13], [0, 0.4, 0]);
    const place = () => {
      const lift = (0.9 + 1.4 * gas) * 0.7, // the push up from the water on the fish, drawn as an arrow (1.6 is the weight pulling down)
        pull = 1.6 * 0.7;
      fish.position.y = y;
      bladder.scale.set(0.35 + 0.8 * gas, 0.2 + 0.55 * gas, 0.3);
      up.set(0.6, y + 1.0, 0.8, 0, lift, 0);
      down.set(-0.6, y - 1.0, 0.8, 0, -pull, 0);
      upTag.position.set(1.3, y + 1.0 + lift + 0.5, 0.6);
      downTag.position.set(-1.0, y - 1.0 - pull - 0.5, 0.6);
      bagTag.position.set(0.1, y + 0.15, 0.9);
      S.say(
        gas > 0.55
          ? "More gas in the bag makes her lighter, so the water pushes her up harder than her weight pulls down. She rises."
          : gas < 0.45
            ? "Less gas makes her heavier, so she sinks. Fish with this bag let gas in or out of the blood to rise or sink."
            : "The push up and the pull down are equal, so she hangs in the water without swimming.",
      );
    };
    S.slider("Gas in the bag", [0, 1, 0.5, 0.05], "", (v) => ((gas = v), place()));
    S.frame((dt) => {
      const goal = simClamp((gas - 0.5) * 8, -2.0, 1.6);
      y = S.calm ? goal : y + (goal - y) * Math.min(1, dt * 1.6);
      place();
    });
  },
};

SIMS["gills-in-air"] = {
  title: "Gills in water and in air",
  run(S) {
    const { T, scene } = S,
      mat = lifeMat,
      N = 10,
      threads = Array.from({ length: N }, () => {
        const pivot = new T.Group();
        pivot.add(lifeMesh(T, new T.BoxGeometry(0.12, 2.4, 0.9), mat(T, 0xe8556d), [0, 1.2, 0]));
        scene.add(pivot);
        return pivot;
      }),
      water = lifeMesh(T, new T.BoxGeometry(9, 5, 3), mat(T, 0x3d93d6, 0.28), [0, 0, 0]),
      xs = new Array(N).fill(0),
      rand = simRandom(3),
      lanes = Array.from({ length: 30 }, () => [rand() * 3 - 1.5, rand() * 0.6]),
      o2 = n16Flow(S, 30, 0xffffff, 0.09, (i, u, out) => {
        if (i >= visible) return;
        const [y, z] = lanes[i];
        n16Along(
          [
            [-4.0, y + 0.8, z],
            [xs[i % N] - 0.35, y + 0.8, z],
            [xs[i % N], y + 0.8, z],
          ],
          u,
          out,
        );
      }),
      state = life4Name(S, "Wet surface: lots", [0, 3.2, 0.5], 0.62),
      medium = life4Name(S, "Water", [-3.3, 2.2, 0.5], 0.62);
    let visible = 30;
    water.renderOrder = -1;
    water.material.depthWrite = false;
    scene.add(water, simShape(T, new T.BoxGeometry(5, 0.35, 1.0), 0xe9e0d0, [0, -0.15, 0]));
    life4Name(S, "Gill threads", [3.2, 1.4, 0.8], 0.62);
    life4Name(S, "Gill arch (bone)", [0, -0.9, 0.7], 0.55);
    life4Name(S, "White dots: oxygen", [0, -1.6, 0.9], 0.55);
    n16View(S, [0, 1.2, 12], [0, 1.0, 0]);
    const draw = (level) => {
      const spread = simEase(level, 0.3, 0.7); // in air the threads stick together; in water they float apart
      water.scale.y = 0.001 + level;
      water.position.y = -2.5 + 2.5 * level;
      threads.forEach((th, i) => {
        const k = i - (N - 1) / 2;
        xs[i] = k * 0.5 * (0.25 + 0.75 * spread);
        th.position.set(xs[i], 0, 0);
        th.rotation.z = -k * 0.15 * spread;
        th.scale.y = 1 - 0.3 * (1 - spread);
      });
      visible = Math.round(6 + 24 * spread);
      state.userData.set(spread > 0.5 ? "Wet surface: lots" : "Surface: tiny");
      medium.userData.set(level > 0.5 ? "Water" : "Air");
      S.say(
        spread > 0.5
          ? "In water the thin threads float apart, so there is lots of wet surface to take in oxygen."
          : "In air the soft threads stick together and flop. Little surface is left, so the fish cannot get enough oxygen. (Climbing perch have an extra air-breathing part.)",
      );
    };
    S.slider("Water level", [0, 1, 1, 0.05], "", draw);
    S.frame((dt) => o2.tick(dt, 0.2));
  },
};

SIMS["beaks-fit-food"] = {
  title: "Beaks fit the food",
  run(S) {
    const { T, scene } = S,
      mat = lifeMat,
      group = (...parts) => {
        const g = new T.Group();
        g.add(...parts);
        g.visible = false;
        scene.add(g);
        return g;
      },
      hook = (pts, r, color) => new T.Mesh(simPipe(T, pts, r, 24), mat(T, color)),
      ball = (r, color, at) => lifeMesh(T, new T.SphereGeometry(r, 10, 8), mat(T, color), at),
      head = lifeMesh(T, new T.SphereGeometry(1, 22, 16), mat(T, 0x4caf50), [-1.2, 1.2, 0], [1.1, 1, 0.9]),
      neck = lifeMesh(T, new T.CylinderGeometry(0.5, 0.7, 2.4, 12), mat(T, 0x4caf50), [-1.9, -0.1, 0]),
      eye = lifeMesh(T, new T.SphereGeometry(0.13, 10, 8), mat(T, 0x111111), [-0.55, 1.5, 0.75]),
      BIRDS = [
        {
          name: "Parakeet",
          color: 0x4caf50,
          beak: group(
            hook(
              [
                [-0.4, 1.3, 0],
                [0.4, 1.45, 0],
                [1.0, 1.2, 0],
                [1.2, 0.6, 0],
              ],
              0.3,
              0xe8663d,
            ),
          ),
          tag: "Hooked beak",
          eats: "seeds",
          why: "a strong hooked beak that cracks hard seeds",
        },
        {
          name: "Sunbird",
          color: 0x6a4fb5,
          beak: group(
            hook(
              [
                [-0.4, 1.2, 0],
                [0.8, 1.25, 0],
                [2.0, 1.1, 0],
                [2.7, 0.7, 0],
              ],
              0.07,
              0x222222,
            ),
          ),
          tag: "Long thin beak",
          eats: "nectar",
          why: "a long thin beak that reaches deep into flowers",
        },
        {
          name: "Stork",
          color: 0xeeeeee,
          beak: group(
            lifeMesh(T, new T.ConeGeometry(0.3, 3.0, 12).rotateZ(-Math.PI / 2), mat(T, 0xe8b04a), [1.1, 1.2, 0]),
          ),
          tag: "Spear beak",
          eats: "fish",
          why: "a long strong beak that grabs fish in shallow water",
        },
        {
          name: "Kite",
          color: 0x8a5a33,
          beak: group(
            hook(
              [
                [-0.4, 1.3, 0],
                [0.3, 1.4, 0],
                [0.8, 1.2, 0],
                [0.9, 0.6, 0],
              ],
              0.26,
              0x333333,
            ),
            lifeMesh(T, new T.ConeGeometry(0.12, 0.5, 8).rotateZ(Math.PI), mat(T, 0x333333), [0.9, 0.35, 0]),
          ),
          tag: "Tearing beak",
          eats: "meat",
          why: "a sharp hooked beak that tears meat into pieces",
        },
        {
          name: "Duck",
          color: 0x8d7b4a,
          beak: group(lifeMesh(T, new T.BoxGeometry(1.9, 0.16, 1.0), mat(T, 0xe8b04a), [0.7, 1.0, 0])),
          tag: "Flat beak",
          eats: "weeds",
          why: "a flat wide beak that sifts weeds and tiny food from mud and water",
        },
      ],
      FOODS = [
        {
          name: "Seeds",
          g: group(
            ...[0, 1, 2, 3, 4].map((i) => ball(0.12, 0xd9b26a, [(i % 3) * 0.28 - 0.3, Math.floor(i / 3) * 0.26, 0])),
          ),
        },
        {
          name: "Nectar",
          g: group(
            ...[0, 1, 2, 3, 4].map((i) =>
              ball(0.2, 0xff6fa5, [Math.cos(i * 1.257) * 0.35, Math.sin(i * 1.257) * 0.35, 0]),
            ),
            ball(0.17, 0xffd23c, [0, 0, 0.05]),
          ),
        },
        {
          name: "Fish",
          g: group(
            lifeMesh(T, new T.SphereGeometry(0.5, 12, 8), mat(T, 0x9fb7c8), [0, 0, 0], [1.5, 0.6, 0.5]),
            lifeMesh(T, new T.ConeGeometry(0.3, 0.5, 8).rotateZ(Math.PI / 2), mat(T, 0x9fb7c8), [-0.9, 0, 0]),
          ),
        },
        {
          name: "Meat",
          g: group(
            lifeMesh(T, new T.BoxGeometry(0.9, 0.5, 0.5), mat(T, 0xc0392b), [0, 0, 0]),
            lifeMesh(T, new T.BoxGeometry(0.4, 0.3, 0.3), mat(T, 0xe8a09a), [0.5, 0.1, 0.1]),
          ),
        },
        {
          name: "Weeds",
          g: group(
            ...[0, 1, 2, 3].map((i) =>
              lifeMesh(T, new T.CylinderGeometry(0.04, 0.04, 0.9, 6), mat(T, 0x3f8f4a), [i * 0.25 - 0.4, 0, 0]),
            ),
            lifeMesh(T, new T.BoxGeometry(1.4, 0.2, 0.8), mat(T, 0x6b5a3a), [0, -0.5, 0]),
          ),
        },
      ],
      beakTag = life4Name(S, "Long thin beak", [1.0, 2.6, 0], 0.62),
      verdict = life4Name(S, "Hard to eat", [2.4, 3.7, 0], 0.7),
      foodTag = life4Name(S, "Nectar", [4.1, 0.0, 0], 0.62);
    let bird = 0,
      food = 0,
      reach = 0.3;
    scene.add(head, neck, eye);
    n16View(S, [0.5, 2.0, 12], [1.5, 0.6, 0], [6, 18]);
    const draw = () => {
      const b = BIRDS[bird],
        fits = bird === food,
        far = 4.6, // where the food is, and how far it can be taken in
        at = fits ? simMix(far, 1.6, reach) : simMix(far, far - 1.6, Math.min(reach, 0.5) * 2 > 1 ? 1 : reach * 1.2);
      BIRDS.forEach((o, i) => (o.beak.visible = i === bird));
      FOODS.forEach((o, i) => (o.g.visible = i === food));
      [head, neck].forEach((m) => m.material.color.setHex(b.color));
      FOODS[food].g.position.set(at, 0.9, 0);
      beakTag.userData.set(b.tag);
      beakTag.position.x = bird === 1 ? 1.4 : 0.4;
      verdict.userData.set(fits ? "Fits well!" : "Hard to eat");
      foodTag.userData.set(FOODS[food].name);
      foodTag.position.x = at + 0.2;
      S.say(
        fits
          ? `The ${b.name.toLowerCase()} has ${b.why}. Food and beak fit, so eating is easy.`
          : `The ${b.name.toLowerCase()} has ${b.why}. That beak is hard to use for ${FOODS[food].name.toLowerCase()}.`,
      );
    };
    S.slider("Reach for the food", [0, 1, 0.3, 0.05], "", (v) => ((reach = v), draw()));
    S.buttons(BIRDS.map((b, i) => [b.name, () => ((bird = i), draw())]));
    S.buttons(FOODS.map((f, i) => [f.name, () => ((food = i), draw())]));
  },
};
