/* 3D scenes about nerves, the brain and the senses, and a few about plants and germs (list: app/content/3d_sims/batch07.md
   and batch08.md, ch01, ch05). Engine and the way a scene is written: 12-sim-engine.js. Uses lifeMat/lifeMesh (12-sims-life.js),
   bodyTube/bodyAlong/bodyRandom (12-sims-body.js) and mechText (12-sims-mechanics.js). */

const mindRound = (v, n = 0) => +v.toFixed(n);
const mindClamp = (v, lo = 0, hi = 1) => Math.max(lo, Math.min(hi, v));
// 0 before `a`, 1 after `b`, a smooth ramp between
const mindRamp = (v, a, b) => {
  const k = mindClamp((v - a) / (b - a));
  return k * k * (3 - 2 * k);
};
// a thin round limb between two points, drawn in the group `g`
const mindLimb = (T, g, a, b, r, mat) => {
  const va = new T.Vector3(...a),
    vb = new T.Vector3(...b),
    m = new T.Mesh(new T.CapsuleGeometry(r, va.distanceTo(vb), 6, 12), mat);
  m.position.copy(va).lerp(vb, 0.5);
  m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), vb.clone().sub(va).normalize());
  g.add(m);
  return m;
};
// a small glowing ball that rides along a line of points
const mindDot = (T, scene, color, r = 0.13) => {
  const m = new T.Mesh(new T.SphereGeometry(r, 14, 10), new T.MeshBasicMaterial({ color, transparent: true }));
  m.visible = false;
  scene.add(m);
  return m;
};

SIMS["nerve-message"] = {
  title: "A message along a nerve",
  run(S) {
    const { T, scene, camera } = S,
      X0 = -2.6,
      LEN = 5.2,
      NODES = 6,
      PITCH = LEN / NODES;
    S.ambient.intensity = 1.5;
    S.sun.intensity = 1.4;
    const panel = mechText(S, [0, 0, 0], 0.009, 3, true);
    let width = 8, // axon width in thousandths of a millimetre
      t = S.calm ? 2.4 : 0,
      play = !S.calm,
      showNums = false;
    // the speed of a message along a nerve, in metres a second: a bare thin fibre is slow, a wrapped one far quicker
    const realSpeed = (wrapped) => (wrapped ? 6 * width : 0.5 * Math.sqrt(width)),
      // the race is slowed down and squeezed so that it can be watched: the screen speed grows more slowly than the real one
      shownSpeed = (wrapped) => 0.9 * Math.sqrt(realSpeed(wrapped));
    const lanes = [
      { y: 0.9, wrapped: false, name: "Bare fibre" },
      { y: -1.5, wrapped: true, name: "Wrapped fibre" },
    ].map(({ y, wrapped, name }) => {
      const g = new T.Group(),
        axonMat = lifeMat(T, 0xf0c040, 1, { emissive: 0x000000 }),
        axon = lifeMesh(T, new T.CylinderGeometry(1, 1, LEN, 14), axonMat, [X0 + LEN / 2, 0, 0]),
        sheaths = [],
        rings = [],
        wrapMat = lifeMat(T, 0xf4eadc, 0.92),
        pulse = new T.Mesh(new T.SphereGeometry(1, 16, 12), new T.MeshBasicMaterial({ color: 0x7ff3ff })),
        muscleMat = lifeMat(T, 0xc4453a, 1, { emissive: 0x000000 }),
        muscle = lifeMesh(T, new T.BoxGeometry(1.1, 0.9, 0.9), muscleMat, [3.75, 0, 0]);
      g.position.y = y;
      axon.rotation.z = Math.PI / 2;
      g.add(axon, pulse, muscle);
      g.add(lifeMesh(T, new T.SphereGeometry(0.55, 24, 16), lifeMat(T, 0xe58fb4), [-3.25, 0, 0]));
      for (const [dx, dy] of [
        [-1, 0.75],
        [-1.15, -0.1],
        [-0.85, -0.85],
        [-0.3, 1],
      ])
        g.add(
          bodyTube(
            T,
            [
              [-3.25, 0, 0],
              [-3.25 + dx * 0.55, dy * 0.45, 0],
              [-3.25 + dx, dy, 0],
            ],
            0.05,
            lifeMat(T, 0xe58fb4),
          ),
        );
      g.add(lifeMesh(T, new T.SphereGeometry(0.3, 16, 12), axonMat, [X0 + LEN + 0.15, 0, 0]));
      if (wrapped)
        for (let i = 0; i < NODES; i++) {
          const s = lifeMesh(T, new T.CylinderGeometry(1, 1, PITCH * 0.82, 16), wrapMat, [
            X0 + PITCH * (i + 0.5),
            0,
            0,
          ]);
          s.rotation.z = Math.PI / 2;
          sheaths.push(s);
          g.add(s);
          if (i) {
            const ring = lifeMesh(
              T,
              new T.TorusGeometry(1, 0.22, 8, 20),
              lifeMat(T, 0xffa500, 1, { emissive: 0x000000 }),
              [X0 + PITCH * i, 0, 0],
            );
            ring.rotation.y = Math.PI / 2;
            rings.push(ring);
            g.add(ring);
          }
        }
      // the chemical messengers that cross the gap
      const drops = Array.from({ length: 9 }, (_, i) => {
        const d = new T.Mesh(new T.SphereGeometry(0.07, 8, 6), new T.MeshBasicMaterial({ color: 0xffe36b }));
        d.userData.k = i;
        d.visible = false;
        g.add(d);
        return d;
      });
      scene.add(g);
      const label = S.label(name, [-0.3, y + 0.85, 0], 0.5);
      return { y, wrapped, g, axon, sheaths, rings, pulse, muscle, muscleMat, drops, axonMat, label };
    });
    S.label("Cell body", [-3.2, 0.9 - 0.95, 0], 0.5);
    S.label("Gap", [2.95, -1.5 - 0.8, 0], 0.5);
    S.label("Muscle", [3.9, 0.9 + 0.85, 0], 0.5);
    const setWidth = () => {
      const r = 0.05 + width * 0.0085;
      for (const l of lanes) {
        l.axon.scale.set(r, 1, r);
        l.sheaths.forEach((s) => s.scale.set(r * 2, 1, r * 2));
        l.rings.forEach((s) => s.scale.setScalar(r * 1.5));
        l.pulse.scale.setScalar(r * 1.6 + 0.05);
      }
    };
    const put = () => {
      const lines = [];
      for (const l of lanes) {
        const sp = shownSpeed(l.wrapped),
          arrive = LEN / sp,
          p = mindClamp((t * sp) / LEN),
          k = p * NODES;
        // a wrapped fibre's pulse jumps from gap to gap; a bare one runs along
        const x = l.wrapped
          ? X0 + PITCH * (Math.floor(Math.min(k, NODES - 1e-6)) + mindRamp(k % 1, 0.15, 0.85))
          : X0 + LEN * p;
        l.pulse.position.x = x;
        l.pulse.visible = p > 0 && p < 1;
        l.rings.forEach((r, i) => {
          const near = Math.max(0, 1 - Math.abs(x - r.position.x) / 0.5);
          r.material.emissive.setRGB(near, near * 0.55, 0);
        });
        const after = t - arrive; // seconds since the pulse reached the gap
        l.drops.forEach((d) => {
          const f = mindClamp((after - d.userData.k * 0.04) / 0.7);
          d.visible = f > 0 && f < 1;
          d.position.set(
            X0 + LEN + 0.38 + f * 0.5,
            Math.sin(d.userData.k * 2.1) * 0.15,
            Math.cos(d.userData.k * 1.7) * 0.15,
          );
        });
        const twitch = mindRamp(after, 0.6, 0.9);
        l.muscleMat.emissive.setRGB(0.7 * twitch, 0.2 * twitch, 0.1 * twitch);
        l.muscle.scale.set(1 - 0.2 * twitch, 1 + 0.15 * twitch, 1);
        const v = realSpeed(l.wrapped);
        lines.push(`${l.wrapped ? "Wrapped" : "Bare"}: ${mindRound(v, v < 10 ? 1 : 0)} m a second`);
      }
      if (showNums)
        lines.push(`1 metre: ${mindRound(1 / realSpeed(false), 1)} s or ${mindRound(1 / realSpeed(true), 2)} s`);
      else lines.push(`(slow motion)`);
      panel.set(lines);
    };
    const slide = S.slider("Slow motion time (seconds)", [0, 9, t, 0.05], "", (v) => {
      t = v;
      put();
    });
    S.slider("Fibre width (thousandths of a mm)", [1, 20, width, 1], "", (v) => {
      width = v;
      setWidth();
      put();
    });
    const [go] = S.buttons([
      [
        "▶ Fire!",
        () => {
          play = !S.calm;
          slide.set(0);
        },
      ],
    ]);
    go.setAttribute("aria-label", "Send a new message along both fibres");
    S.toggle("Show numbers", false, (on) => {
      showNums = on;
      put();
    });
    S.say(
      "Press Fire. A pulse runs along each fibre, then chemical messengers cross the gap and the muscle twitches. The wrapped fibre is far faster: its pulse jumps from gap to gap. This is slowed down, and fibres are drawn short and fat. A pulse is not current in a wire: it is a wave of tiny charged particles moving in and out.",
    );
    S.orbit.target.set(0, -0.3, 0);
    camera.position.set(0.4, 0.2, 9.5);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    S.frame((dt) => {
      if (play && !S.calm) {
        t += dt;
        if (t >= 9) play = false;
        slide.set(Math.min(t, 9));
      }
    });
  },
};

SIMS["reflex-arc"] = {
  title: "A reflex: touch a hot tawa",
  run(S) {
    const { T, scene, camera } = S,
      V = (p) => new T.Vector3(...p);
    S.ambient.intensity = 1.5;
    S.sun.intensity = 1.3;
    const panel = mechText(S, [0, 0, 0], 0.009, 2, true),
      skin = lifeMat(T, 0xb97a4f),
      glass = lifeMat(T, 0xd9a777, 0.2, { depthWrite: false }),
      IN = 0xff9a2e,
      OUT = 0x5be07a;
    // the body, seen from the front and drawn see-through: spinal cord, brain, the arm that touches the tawa
    scene.add(lifeMesh(T, new T.CapsuleGeometry(0.9, 2.2, 8, 20), glass, [0, 0.9, 0]));
    scene.add(lifeMesh(T, new T.SphereGeometry(1.15, 24, 16), glass, [0, 3.6, 0]));
    scene.add(
      bodyTube(
        T,
        [
          [0, 3.1, 0],
          [0, 1.0, 0],
          [0, -0.1, 0],
        ],
        0.12,
        lifeMat(T, 0xf3e6a8),
      ),
    );
    const brain = lifeMesh(
      T,
      new T.SphereGeometry(0.75, 20, 14),
      lifeMat(T, 0xe8a0b4, 1, { emissive: 0x000000 }),
      [0, 3.65, 0],
      [1.1, 0.85, 0.9],
    );
    scene.add(brain);
    const arm = new T.Group(),
      hand = [2.05, -1.95, 0],
      elbow = [0.9, -1.2, 0],
      muscleAt = [0.55, -0.75, 0];
    arm.position.set(1.0, 2.2, 0);
    mindLimb(T, arm, [0, 0, 0], elbow, 0.22, skin);
    mindLimb(T, arm, elbow, hand, 0.18, skin);
    arm.add(lifeMesh(T, new T.SphereGeometry(0.26, 14, 10), skin, hand));
    const muscle = lifeMesh(
      T,
      new T.SphereGeometry(0.28, 14, 10),
      lifeMat(T, 0xc4453a, 1, { emissive: 0x000000 }),
      muscleAt,
      [1, 1.6, 1],
    );
    muscle.quaternion.setFromUnitVectors(V([0, 1, 0]), V([0.55, -0.45, 0]).normalize());
    arm.add(muscle);
    // the nerves: orange carries news in, green carries the order out
    const spineIn = [0, 2.1, 0],
      nerveIn = bodyTube(T, [hand, elbow, [0, 0, 0]], 0.05, lifeMat(T, IN)),
      nerveOut = bodyTube(
        T,
        [[0, 0.06, 0.12], [0.3, -0.35, 0.12], muscleAt.map((q, i) => (i === 2 ? 0.12 : q))],
        0.05,
        lifeMat(T, OUT),
      );
    arm.add(nerveIn, nerveOut);
    scene.add(arm);
    scene.add(bodyTube(T, [[1.0, 2.2, 0], spineIn], 0.05, lifeMat(T, IN)));
    scene.add(
      bodyTube(
        T,
        [
          [1.0, 2.2, 0.12],
          [0.5, 2.15, 0.12],
          [spineIn[0], spineIn[1] - 0.04, 0.12],
        ],
        0.05,
        lifeMat(T, OUT),
      ),
    );
    scene.add(
      bodyTube(
        T,
        [
          [0.05, 2.1, 0],
          [0.05, 3.0, 0],
        ],
        0.04,
        lifeMat(T, IN),
      ),
    );
    scene.add(
      bodyTube(
        T,
        [
          [-0.05, 3.0, 0.1],
          [-0.05, 2.1, 0.1],
        ],
        0.04,
        lifeMat(T, OUT),
      ),
    );
    // the hot tawa
    scene.add(
      lifeMesh(
        T,
        new T.CylinderGeometry(1.0, 1.0, 0.16, 28),
        lifeMat(T, 0x3a3a3f, 1, { emissive: 0xff4a10, emissiveIntensity: 0.9 }),
        [3.1, -0.3, 0],
      ),
    );
    scene.add(lifeMesh(T, new T.BoxGeometry(2.6, 0.2, 1.6), lifeMat(T, 0x7a5a3a), [3.1, -0.48, 0]));
    S.label("Brain", [0, 4.95, 0], 0.5);
    S.label("Spinal cord", [-1.5, 0.3, 0], 0.5);
    S.label("Hot tawa", [3.3, -1.05, 0], 0.5);
    S.label("Muscle", [2.35, 1.45, 0], 0.45);
    const dotIn = mindDot(T, scene, IN),
      dotUp = mindDot(T, scene, IN),
      dotOut = mindDot(T, scene, OUT);
    let t = 0.12,
      chosen = false,
      play = false;
    // where the news and the order are, in seconds after the touch (a guess for a grown-up: real times differ)
    const TIMES = {
      arrive: 0.02,
      brain: 0.035,
      reflexOut: [0.025, 0.045],
      pull: 0.05,
      think: 0.2,
      chosenOut: [0.2, 0.25],
    };
    const ride = (dot, pts, a, b) => {
      const u = (t - a) / (b - a);
      dot.visible = u > 0 && u < 1;
      if (dot.visible) bodyAlong(dot.position, pts, u);
    };
    const put = () => {
      const start = chosen ? TIMES.chosenOut[1] : TIMES.pull;
      arm.rotation.z = (mindRamp(t, start, start + 0.15) * 65 * Math.PI) / 180;
      arm.updateMatrixWorld(true);
      const w = (p) => arm.localToWorld(V(p)),
        spine = V(spineIn),
        up = V([0, 3.4, 0]);
      ride(dotIn, [w(hand), w(elbow), w([0, 0, 0]), spine], 0, TIMES.arrive);
      ride(dotUp, [spine, up], TIMES.arrive, TIMES.brain);
      if (chosen) ride(dotOut, [up, spine, w([0, 0, 0]), w(muscleAt)], ...TIMES.chosenOut);
      else ride(dotOut, [spine, w([0, 0, 0]), w(muscleAt)], ...TIMES.reflexOut);
      const mu = mindRamp(t, start - 0.01, start + 0.03);
      muscle.material.emissive.setRGB(0.6 * mu, 0.1 * mu, 0.05 * mu);
      const thinking = chosen ? mindRamp(t, TIMES.brain, 0.05) * (1 - mindRamp(t, TIMES.think - 0.02, TIMES.think)) : 0,
        news = mindRamp(t, TIMES.brain, TIMES.brain + 0.02);
      brain.material.emissive.setRGB(0.5 * news * 0.5 + 0.5 * thinking, 0.25 * news * 0.5, 0.35 * news * 0.5);
      panel.set([
        `${mindRound(t, 3)} seconds after the touch`,
        chosen ? "Brain decides, then the arm moves" : "Spinal cord answers, arm moves",
      ]);
      S.say(
        chosen
          ? t < TIMES.brain
            ? "Ouch, hot! News runs in along the orange nerve."
            : t < TIMES.think
              ? "The brain has the news and is deciding. The arm is still on the tawa."
              : "The order comes down the green nerve. A chosen move takes about a quarter of a second."
          : t < TIMES.pull
            ? "Hot! The news reaches the spinal cord, which sends an order straight to the arm muscle."
            : "The arm is already pulling away. The brain got the news too, so now you feel it. The brain can sometimes hold a reflex back.",
      );
    };
    const slide = S.slider("Time after the touch (seconds)", [0, 0.4, t, 0.005], "", (v) => {
      t = v;
      put();
    });
    const [bReflex, bChosen] = S.buttons([
      ["Reflex", () => pick(false)],
      ["Chosen move", () => pick(true)],
      [
        "▶ Slow motion",
        () => {
          play = !S.calm;
          slide.set(0);
        },
      ],
    ]);
    const pick = (c) => {
      chosen = c;
      bReflex.setAttribute("aria-pressed", !c);
      bChosen.setAttribute("aria-pressed", c);
      bReflex.classList.toggle("soft", c);
      bChosen.classList.toggle("soft", !c);
      put();
    };
    pick(false);
    S.orbit.target.set(1.0, 1.3, 0);
    camera.position.set(1.2, 1.6, 11);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    S.frame((dt) => {
      if (play && !S.calm) {
        slide.set(Math.min(0.4, t + dt * 0.06));
        if (t >= 0.4) play = false;
      }
    });
  },
};

SIMS["pupil-reflex"] = {
  title: "The pupil reflex",
  run(S) {
    const { T, scene, camera } = S,
      V = (p) => new T.Vector3(...p),
      IN = 0xff9a2e,
      OUT = 0x5be07a,
      R = 0.95,
      lampPos = V([2.5, 2.3, 2.2]);
    S.ambient.intensity = 1.2;
    const panel = mechText(S, [0, 0, 0], 0.009, 2, true),
      white = lifeMat(T, 0xf2efe8, 1, { transparent: true }),
      capGeo = (theta, up = 0.012) =>
        new T.SphereGeometry(R + up, 32, 6, 0, Math.PI * 2, 0, theta).rotateX(Math.PI / 2),
      eyes = [-1.25, 1.25].map((x) => {
        const g = new T.Group(),
          ball = lifeMesh(T, new T.SphereGeometry(R, 32, 24), white, [0, 0, 0]),
          iris = lifeMesh(T, capGeo(0.62), lifeMat(T, 0x6a4128, 1, { side: T.DoubleSide }), [0, 0, 0]),
          pupil = lifeMesh(T, capGeo(0.4, 0.03), new T.MeshBasicMaterial({ color: 0x050505 }), [0, 0, 0]);
        pupil.renderOrder = 2;
        pupil.scale.set(1, 1, 1);
        g.position.set(x, 0, 0);
        g.add(ball, iris, pupil);
        scene.add(g);
        return { g, pupil, ball };
      });
    // the brain's light-checker sits behind the eyes: orange nerves carry news in, green nerves carry the order back
    const relay = lifeMesh(T, new T.SphereGeometry(0.5, 16, 12), lifeMat(T, 0xe8a0b4), [0, 0.2, -3.4], [1.5, 0.8, 0.8]);
    scene.add(relay);
    const paths = [];
    for (let i = 0; i < eyes.length; i++) {
      const s = i ? 1 : -1,
        inn = new T.CatmullRomCurve3([
          V([s * 0.4 + s * 1.25 * 0.4, 0.05, -R]),
          V([s * 0.7, 0.1, -2.0]),
          V([s * 0.3, 0.2, -3.2]),
        ]),
        out = new T.CatmullRomCurve3([
          V([s * 0.5, 0.3, -3.2]),
          V([s * 2.6, 0.5, -2.2]),
          V([s * 2.7, 0.2, -0.2]),
          V([s * 2.2 + 0.0, 0.0, 0.55]),
        ]);
      for (const [c, col] of [
        [inn, IN],
        [out, OUT],
      ])
        scene.add(lifeMesh(T, new T.TubeGeometry(c, 24, 0.045, 8), lifeMat(T, col), [0, 0, 0]));
      paths.push({ inn, out, dotIn: mindDot(T, scene, IN, 0.1), dotOut: mindDot(T, scene, OUT, 0.1) });
    }
    // the lamp
    const lamp = lifeMesh(
        T,
        new T.SphereGeometry(0.4, 18, 12),
        new T.MeshBasicMaterial({ color: 0xfff2a0, transparent: true }),
        [lampPos.x, lampPos.y, lampPos.z],
      ),
      beams = eyes.map((e) => {
        const a = new T.ArrowHelper(V([0, 0, 1]), lampPos, 1, 0xfff2a0, 0.25, 0.15);
        scene.add(a);
        return a;
      });
    scene.add(lamp);
    S.label("Light", [lampPos.x, lampPos.y + 0.8, lampPos.z], 0.45);
    S.label("Pupil", [-1.25, -1.3, R], 0.5);
    S.label("Brain", [0, 1.15, -3.4], 0.5);
    let light = 0.2,
      one = false,
      size = 0, // 0 to 1: how wide the pupil is right now
      pulse = 0;
    const target = () => (1 - light) ** 1.5,
      mmOf = (w) => 2 + 6 * w;
    const put = () => {
      for (const e of eyes) e.pupil.scale.set(0.2 + 0.8 * size, 0.2 + 0.8 * size, 1);
      lamp.scale.setScalar(0.35 + 0.5 * light);
      lamp.material.opacity = 0.35 + 0.65 * light;
      S.sun.intensity = 0.3 + 2.4 * light;
      beams.forEach((a, i) => {
        a.visible = light > 0.05 && (!one || i === 0);
        const to = eyes[i].g.position.clone().add(V([0, 0, R])),
          d = to.clone().sub(lampPos);
        a.position.copy(lampPos);
        a.setDirection(d.clone().normalize());
        a.setLength(d.length() - 0.2, 0.25, 0.15);
      });
      panel.set([
        `Pupil: about ${mindRound(mmOf(size), 1)} mm wide`,
        `${light > 0.6 ? "Bright light" : light > 0.3 ? "Room light" : "Dim light"}`,
      ]);
      S.say(
        `${light > 0.6 ? "Bright light: the pupil gets small, so less light gets in." : light < 0.3 ? "Dim light: the pupil opens wide to catch more light." : "Medium light: a middle-sized pupil."} The news goes in along the orange nerve and the order comes back along the green one. You can't stop it by trying. ${one ? "Light on one eye only: both pupils still change." : ""}`,
      );
    };
    S.slider("Light", [0, 1, light, 0.01], "", (v) => {
      light = v;
      if (S.calm) size = target();
      put();
    });
    S.toggle("Light on one eye only", false, (on) => {
      one = on;
      put();
    });
    size = target();
    put();
    S.orbit.target.set(0, 0.1, -0.6);
    camera.position.set(2.0, 1.4, 8.2);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;
    S.frame((dt) => {
      const goal = target();
      if (Math.abs(goal - size) > 0.002) {
        size += (goal - size) * Math.min(1, dt * 3.5);
        put();
      }
      pulse = (pulse + dt * 0.5) % 1;
      for (const p of paths) {
        const u = S.calm ? 0.5 : pulse;
        p.dotIn.visible = u < 0.5;
        p.dotOut.visible = u >= 0.5;
        if (p.dotIn.visible) p.inn.getPoint(u * 2, p.dotIn.position);
        else p.out.getPoint(u * 2 - 1, p.dotOut.position);
      }
    });
  },
};

SIMS["balance-team"] = {
  title: "Balance is a team of three",
  run(S) {
    const { T, scene, camera } = S,
      FX = -1.7; // the child stands left of the middle; the bars of "how much the brain trusts each helper" stand on the right
    S.ambient.intensity = 1.5;
    S.sun.intensity = 1.4;
    const panel = mechText(S, [0, 0, 0], 0.009, 2, true),
      floor = lifeMesh(T, new T.CylinderGeometry(2.1, 2.1, 0.3, 32), lifeMat(T, 0x8d8f99), [FX, -0.15, 0]),
      foamTop = lifeMesh(T, new T.CylinderGeometry(1.9, 2.0, 0.5, 32), lifeMat(T, 0x5fb7c9), [FX, 0.1, 0]),
      kid = new T.Group(),
      skin = lifeMat(T, 0xb97a4f),
      shirt = lifeMat(T, 0xe6742f);
    scene.add(floor, foamTop, kid);
    kid.position.set(FX, 0, 0);
    mindLimb(T, kid, [-0.2, 0.05, 0], [-0.2, 1.4, 0], 0.17, lifeMat(T, 0x3a4a8a));
    mindLimb(T, kid, [0.2, 0.05, 0], [0.2, 1.4, 0], 0.17, lifeMat(T, 0x3a4a8a));
    mindLimb(T, kid, [0, 1.4, 0], [0, 2.6, 0], 0.42, shirt);
    kid.add(lifeMesh(T, new T.SphereGeometry(0.5, 20, 14), skin, [0, 3.2, 0]));
    mindLimb(T, kid, [-0.5, 2.4, 0], [-0.75, 1.4, 0], 0.11, skin);
    const reach = mindLimb(T, kid, [0.5, 2.4, 0], [1.2, 2.2, 0], 0.11, skin),
      eyeBand = lifeMesh(T, new T.BoxGeometry(0.62, 0.14, 0.1), lifeMat(T, 0x111111), [0, 3.25, 0.46]);
    kid.add(eyeBand);
    const wallPost = lifeMesh(T, new T.CylinderGeometry(0.1, 0.1, 3.4, 10), lifeMat(T, 0x8a6a4a), [FX + 1.3, 1.7, 0]);
    scene.add(wallPost);
    // the room: posts in a ring that can spin round the child
    const room = new T.Group(),
      posts = [];
    for (let i = 0; i < 20; i++) {
      const a = (i / 20) * Math.PI * 2,
        post = lifeMesh(T, new T.CylinderGeometry(0.07, 0.07, 2.4, 8), lifeMat(T, i % 2 ? 0xe9c46a : 0x2a9d8f), [
          Math.cos(a) * 3.3,
          1.2,
          Math.sin(a) * 3.3,
        ]);
      posts.push(post);
      room.add(post);
    }
    room.position.set(FX, 0, 0);
    scene.add(room);
    // a scribble of where the top of the head has been, drawn on the floor (magnified)
    const N = 200,
      trace = new T.Points(new T.BufferGeometry(), new T.PointsMaterial({ color: 0xffd23f, size: 0.09 }));
    trace.geometry.setAttribute("position", new T.BufferAttribute(new Float32Array(N * 3), 3));
    trace.frustumCulled = false;
    scene.add(trace);
    // bars: how much the brain trusts each helper
    const names = ["Eyes", "Ears", "Feet", "Touch"],
      bars = names.map((n, i) => {
        const b = lifeMesh(T, new T.BoxGeometry(0.5, 1, 0.5), lifeMat(T, [0x4aa3ff, 0xc18bff, 0x5be07a, 0xffa94d][i]), [
          1.5 + i * 0.95,
          0,
          0,
        ]);
        scene.add(b);
        S.label(n, [1.5 + i * 1.05, -0.55, 0.3], 0.4);
        return b;
      });
    let soft = 0.0,
      spin = 0,
      eyesShut = false,
      finger = false,
      t = 1.3,
      roomAngle = 0;
    const weights = () => {
      const eyes = eyesShut ? 0 : 1 - 0.6 * spin, // a spinning room makes the eyes a poor guide
        feet = 1 - 0.7 * soft,
        touch = finger ? 0.9 : 0;
      return [eyes, 1, feet, touch];
    };
    const amount = () => {
      const w = weights(),
        trust = w.reduce((a, b) => a + b, 0);
      // how far the sway is drawn, in degrees: the fewer good helpers, the bigger (drawn bigger than real so it can be seen)
      return (5 * 3.2) / (0.2 + trust) + spin * 5 * (eyesShut ? 0 : 1);
    };
    const swayAt = (time) => [
      Math.sin(time * 0.9 + 0.3) * 0.6 + Math.sin(time * 1.7 + 1.1) * 0.4 + Math.sin(time * 2.9) * 0.2,
      Math.sin(time * 0.7 + 2.0) * 0.6 + Math.sin(time * 1.3 + 0.2) * 0.4 + Math.sin(time * 2.3 + 1) * 0.2,
    ];
    const drawTrace = () => {
      const A = (amount() * Math.PI) / 180,
        pos = trace.geometry.attributes.position;
      for (let i = 0; i < N; i++) {
        const [sx, sz] = swayAt(t - (N - 1 - i) * 0.04);
        pos.setXYZ(i, FX + 9 * Math.sin(A * sx), 0.05, 9 * Math.sin(A * sz));
      }
      pos.needsUpdate = true;
      const [sx, sz] = swayAt(t);
      kid.rotation.set(A * sz, 0, -A * sx);
    };
    const put = () => {
      const w = weights();
      bars.forEach((b, i) => {
        const h = Math.max(0.04, w[i] * 2);
        b.scale.y = h;
        b.position.y = h / 2;
      });
      foamTop.visible = soft > 0.05;
      foamTop.scale.y = 0.2 + soft * 0.8;
      foamTop.position.y = 0.0 + (0.5 * (0.2 + soft * 0.8)) / 2;
      kid.position.y = foamTop.visible ? 0.5 * (0.2 + soft * 0.8) : 0;
      trace.position.y = kid.position.y;
      eyeBand.visible = eyesShut;
      reach.visible = wallPost.visible = finger;
      drawTrace();
      const a = amount();
      panel.set([
        `Sway: ${a < 7 ? "small" : a < 11 ? "bigger" : "big"}`,
        `Helpers the brain can trust: ${w.filter((x) => x > 0.5).length}`,
      ]);
      S.say(
        `${eyesShut ? "Eyes shut: only the inner ears and feet tell the brain how you lean." : "Eyes, inner ears and feet each tell the brain how you lean."} ${soft > 0.5 ? "A soft floor makes the feet's news fuzzy." : ""} ${spin > 0.5 ? "A moving room tricks the eyes." : ""} ${finger ? "A light fingertip on a post gives the brain more news." : ""} Fewer good helpers means more sway, but you rarely fall. (Sway and the yellow scribble are drawn bigger than real.)`,
      );
    };
    S.slider("Soft floor (a folded blanket)", [0, 1, soft, 0.01], "", (v) => {
      soft = v;
      put();
    });
    S.slider("Room spins round you", [0, 1, spin, 0.01], "", (v) => {
      spin = v;
      put();
    });
    S.toggle("Eyes shut", false, (on) => {
      eyesShut = on;
      put();
    });
    S.toggle("Fingertip on a post", false, (on) => {
      finger = on;
      put();
    });
    S.orbit.target.set(0.9, 1.6, 0);
    camera.position.set(1.0, 3.8, 11);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    S.frame((dt) => {
      roomAngle += S.calm ? 0 : dt * spin * 1.2;
      room.rotation.y = S.calm ? spin * 0.6 : roomAngle;
      if (!S.calm) {
        t += dt;
        drawTrace();
      }
    });
  },
};

SIMS["dizzy-canals"] = {
  title: "Spinning and dizzy",
  run(S) {
    const { T, scene, camera } = S,
      TAU = 4, // seconds: how long the fluid takes to catch up with a turning canal (a round figure, people differ)
      SPIN_FOR = 8; // the child spins for 8 seconds, then stops
    S.ambient.intensity = 1.6;
    S.sun.intensity = 1.2;
    const panel = mechText(S, [0, 0, 0], 0.009, 3, true),
      head = new T.Group(),
      CE = [1.45, 0, 0.1], // where the right ear's canals sit in the head (drawn far bigger than real)
      ringMat = (o = 0.55) => lifeMat(T, 0xf4d9b0, o, { depthWrite: false }),
      ring = (rot) => {
        const m = lifeMesh(T, new T.TorusGeometry(1.05, 0.08, 10, 40), ringMat(0.7), CE);
        m.rotation.set(...rot);
        head.add(m);
        return m;
      };
    scene.add(head);
    head.add(
      lifeMesh(
        T,
        new T.SphereGeometry(2.6, 32, 20),
        lifeMat(T, 0xc98a5e, 0.22, { depthWrite: false }),
        [0, 0, 0],
        [0.95, 1.1, 1.0],
      ),
    );
    head.add(lifeMesh(T, new T.ConeGeometry(0.4, 0.8, 16), lifeMat(T, 0xc98a5e), [0, 0, 2.9]).rotateX(Math.PI / 2));
    for (const s of [-1, 1])
      head.add(lifeMesh(T, new T.SphereGeometry(0.3, 12, 8), lifeMat(T, 0xc98a5e), [s * 2.5, 0, 0], [0.4, 1, 0.9]));
    ring([Math.PI / 2, 0, 0]); // the horizontal canal: it notices turning round, like a spin
    ring([0, Math.PI / 4, 0]); // the two upright canals notice nodding and tilting
    ring([0, -Math.PI / 4, 0]);
    // the fluid in the horizontal canal, a ring of beads; they are placed in the head's own frame
    const beads = Array.from({ length: 16 }, () => {
      const b = new T.Mesh(new T.SphereGeometry(0.1, 10, 8), new T.MeshBasicMaterial({ color: 0x6ad4ff }));
      head.add(b);
      return b;
    });
    const flap = lifeMesh(T, new T.BoxGeometry(0.06, 0.32, 0.5), lifeMat(T, 0xff7a5a), [CE[0], 0, CE[2] - 1.05]);
    head.add(flap);
    // the room does not turn: a fixed ring of marks on the floor to see how far the head has turned
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2;
      scene.add(
        lifeMesh(T, new T.BoxGeometry(0.15, 0.1, i === 0 ? 0.7 : 0.3), lifeMat(T, i === 0 ? 0xff7a5a : 0xaab3d0), [
          Math.sin(a) * 3.9,
          -2.9,
          Math.cos(a) * 3.9,
        ]).rotateY(a),
      );
    }
    const canalName = S.label("Canal", [0, 0, 0], 0.5),
      nose = S.label("Nose", [0, 0, 0], 0.45);
    let spinSpeed = 180, // degrees a second while spinning
      t = 11,
      play = false;
    const angles = () => {
      const W = (spinSpeed * Math.PI) / 180,
        spinT = Math.min(t, SPIN_FOR),
        fHead = W * spinT,
        fStop = W * (SPIN_FOR - TAU * (1 - Math.exp(-SPIN_FOR / TAU))),
        wStop = W * (1 - Math.exp(-SPIN_FOR / TAU));
      let fluid, wf, wh;
      if (t <= SPIN_FOR) {
        wh = W;
        wf = W * (1 - Math.exp(-t / TAU));
        fluid = W * (t - TAU * (1 - Math.exp(-t / TAU)));
      } else {
        wh = 0;
        wf = wStop * Math.exp(-(t - SPIN_FOR) / TAU);
        fluid = fStop + wStop * TAU * (1 - Math.exp(-(t - SPIN_FOR) / TAU));
      }
      return { head: fHead, fluid, signal: wh - wf, W, wh, wf };
    };
    const put = () => {
      const a = angles();
      head.rotation.y = a.head;
      const rel = a.fluid - a.head;
      beads.forEach((b, i) => {
        const th = (i / beads.length) * Math.PI * 2 + rel;
        b.position.set(CE[0] + Math.cos(th) * 1.05, 0, CE[2] + Math.sin(th) * 1.05);
      });
      const sig = a.W ? a.signal / a.W : 0;
      flap.rotation.y = 0;
      flap.rotation.z = -sig * 0.9;
      const feel = Math.abs(sig) < 0.12 ? "no spin" : sig > 0 ? "spin" : "spin, other way",
        deg = (v) => Math.round((v * 180) / Math.PI),
        [c, sn] = [Math.cos(a.head), Math.sin(a.head)],
        at = (x, y, z) => [x * c + z * sn, y, -x * sn + z * c];
      nose.position.set(...at(0, 0, 3.9));
      canalName.position.set(...at(CE[0] + 1.0, 0.9, 1.7));
      panel.set([
        `Head turning: ${deg(a.wh)}° a second`,
        `Fluid moving: ${deg(a.wf)}° a second`,
        `Brain feels: ${feel}`,
      ]);
      S.say(
        t < 2
          ? "The head starts to spin. The walls of the canal move, but the fluid inside lags behind. The brain feels the spin."
          : t <= SPIN_FOR
            ? "Still spinning. The fluid slowly catches up, so the brain feels less and less spin."
            : Math.abs(sig) > 0.12
              ? "The head has stopped, but the fluid keeps moving for a while. The brain feels a spin the other way: dizzy! The room is not moving. The fluid is."
              : "The fluid has slowed down. The dizzy feeling is gone. (The canals are drawn far bigger than real: each is about as wide as a coin's rim.)",
      );
    };
    const slide = S.slider("Time (seconds)", [0, 24, t, 0.1], "", (v) => {
      t = v;
      put();
    });
    S.slider("How fast you spin", [30, 360, spinSpeed, 10], "°", (v) => {
      spinSpeed = v;
      put();
    });
    S.buttons([
      [
        "▶ Spin and stop",
        () => {
          play = !S.calm;
          slide.set(0);
        },
      ],
    ]);
    S.orbit.target.set(0, -0.3, 0);
    camera.position.set(0, 7.6, 5.6);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 14;
    S.frame((dt) => {
      if (play && !S.calm) {
        slide.set(Math.min(24, t + dt));
        if (t >= 24) play = false;
      }
    });
  },
};

// the five slabs of a box with its front left open, so that you can look in: used for a cut-open plant cell
const mindOpenBox = (T, [hx, hy, hz], th, mat) => {
  const g = new T.Group(),
    add = (size, pos) => g.add(lifeMesh(T, new T.BoxGeometry(...size), mat, pos));
  add([hx * 2, hy * 2, th], [0, 0, -hz]);
  add([th, hy * 2, hz * 2], [-hx, 0, 0]);
  add([th, hy * 2, hz * 2], [hx, 0, 0]);
  add([hx * 2, th, hz * 2], [0, hy, 0]);
  add([hx * 2, th, hz * 2], [0, -hy, 0]);
  return g;
};

// where the green food-makers sit, as fractions of the cell's inside (they line the skin)
const CHLORO = [
  [-0.8, -0.88, -0.3],
  [0.2, -0.9, 0.3],
  [0.8, -0.88, -0.2],
  [-0.9, 0.2, 0.4],
  [0.9, -0.3, 0.3],
  [0.9, 0.5, -0.4],
  [0.3, 0.88, -0.3],
  [-0.3, 0.9, 0.3],
  [-0.8, -0.3, -0.9],
  [0.5, 0.1, -0.9],
  [0.1, -0.6, -0.9],
];

SIMS["plant-cell-firm"] = {
  title: "Inside a plant cell: firm or floppy",
  run(S) {
    const { T, scene, camera } = S,
      H = [1.8, 1.3, 1.3]; // half the cell's width, height and depth
    S.ambient.intensity = 1.5;
    S.sun.intensity = 1.5;
    const plant = new T.Group(),
      animal = new T.Group(),
      wall = mindOpenBox(T, H, 0.2, lifeMat(T, 0xc9b26a, 0.8, { depthWrite: false })),
      membrane = mindOpenBox(T, [1, 1, 1], 0.03, lifeMat(T, 0xff8fa8, 0.8)),
      jelly = new T.Mesh(new T.BoxGeometry(2, 2, 2)),
      vacuole = lifeMesh(
        T,
        new T.SphereGeometry(1, 28, 18),
        lifeMat(T, 0x6cc3ff, 0.5, { depthWrite: false }),
        [0, 0, 0],
      ),
      nucleus = lifeMesh(T, new T.SphereGeometry(0.36, 18, 12), lifeMat(T, 0x8a5cd6), [0, 0, 0]),
      CH = CHLORO.map((p) => lifeMesh(T, new T.SphereGeometry(0.19, 12, 8), lifeMat(T, 0x2fb34a), p, [1.5, 0.8, 1])),
      cellBody = lifeMesh(
        T,
        new T.SphereGeometry(1, 28, 18),
        lifeMat(T, 0xffa8c0, 0.55, { depthWrite: false }),
        [0, 0, 0],
        [1.7, 1.25, 1.2],
      ),
      animalNucleus = lifeMesh(T, new T.SphereGeometry(0.42, 18, 12), lifeMat(T, 0x8a5cd6), [-0.2, 0.1, 0.2]);
    // jelly: the six sides of a box, the front one invisible
    jelly.material = [0, 1, 2, 3, 4, 5].map((i) =>
      i === 4 ? new T.MeshBasicMaterial({ visible: false }) : lifeMat(T, 0xf6e7a0, 0.13, { depthWrite: false }),
    );
    plant.add(wall, membrane, jelly, vacuole, nucleus, ...CH);
    animal.add(cellBody, animalNucleus);
    for (const [x, y, z] of [
      [0.8, -0.4, 0.5],
      [0.5, 0.5, 0.4],
      [-0.7, -0.5, 0.4],
    ])
      animal.add(lifeMesh(T, new T.SphereGeometry(0.16, 10, 8), lifeMat(T, 0xffc247), [x, y, z], [1.6, 0.8, 1]));
    scene.add(plant, animal);
    // the whole plant in a little pot, seen in a second small view: its stem is a chain of pieces that bend as the cells go soft
    const pot = new T.Group(),
      stem = [],
      leaves = [];
    pot.position.set(40, 0, 0);
    pot.add(lifeMesh(T, new T.CylinderGeometry(0.7, 0.5, 0.8, 20), lifeMat(T, 0xb5532f), [0, 0.4, 0]));
    let top = new T.Group();
    top.position.y = 0.8;
    pot.add(top);
    for (let i = 0; i < 6; i++) {
      const seg = new T.Group();
      seg.add(lifeMesh(T, new T.CylinderGeometry(0.06, 0.07, 0.5, 8), lifeMat(T, 0x3c8f3c), [0, 0.25, 0]));
      const lf = [-1, 1].map((s) => {
        const l = new T.Group();
        l.add(lifeMesh(T, new T.SphereGeometry(0.3, 10, 8), lifeMat(T, 0x2e9a43), [s * 0.28, 0, 0], [1, 0.12, 0.6]));
        l.position.set(0, 0.35, 0);
        seg.add(l);
        return { l, s };
      });
      leaves.push(...lf);
      top.add(seg);
      stem.push(seg);
      const next = new T.Group();
      next.position.y = 0.5;
      seg.add(next);
      top = next;
    }
    scene.add(pot);
    const view = new T.PerspectiveCamera(40, 1, 0.1, 50);
    view.position.set(40, 2.3, 6.6);
    view.lookAt(40, 1.9, 0);
    S.inset(view, "The whole plant", [0.66, 0.03, 0.31]);
    const wallName = S.label("Stiff wall", [0, 0, 0], 0.5),
      memName = S.label("Thin skin", [0, 0, 0], 0.5),
      vacName = S.label("Water bag", [0, 0, 0], 0.5),
      nucName = S.label("Nucleus", [0, 0, 0], 0.5),
      chName = S.label("Green food-makers", [0, 0, 0], 0.45);
    const animalName = S.label("No wall", [0, 1.9, 0], 0.5);
    let water = 0.9,
      isAnimal = false,
      wob = 0;
    const put = () => {
      const m = 0.52 + 0.47 * mindRamp(water, 0, 0.8), // the thin skin shrinks away from the wall when the cell is very dry
        size = 0.9 + 0.1 * water, // and a floppy cell is a little smaller
        v = 0.25 + 0.68 * water;
      plant.visible = !isAnimal;
      animal.visible = isAnimal;
      for (const n of [wallName, memName, vacName, nucName, chName]) n.visible = !isAnimal;
      animalName.visible = isAnimal;
      wall.scale.setScalar(size);
      const inner = [H[0] - 0.12, H[1] - 0.12, H[2] - 0.12].map((q) => q * size * m);
      membrane.scale.set(...inner);
      jelly.scale.set(...inner);
      vacuole.scale.set(inner[0] * v, inner[1] * v, inner[2] * v);
      nucleus.position.set(-inner[0] * 0.78, inner[1] * 0.6, -inner[2] * 0.55);
      CH.forEach((c, i) => {
        const p = CHLORO[i];
        c.position.set(p[0] * inner[0], p[1] * inner[1], p[2] * inner[2]);
      });
      wallName.position.set(H[0] * size + 0.1, H[1] * size + 0.65, 0.6);
      memName.position.set(-H[0] * size - 0.1, -H[1] * size - 0.6, 0.6);
      vacName.position.set(0.6, 0.15, H[2]);
      nucName.position.set(-inner[0] * 0.78, inner[1] * 0.6 + 0.65, 0.2);
      chName.position.set(0.5, -inner[1] - 0.45 - (1 - m) * 0.0, 0.6);
      cellBody.scale.set(1.7 * (0.85 + 0.15 * water), 1.25 * (0.85 + 0.15 * water), 1.2 * (0.85 + 0.15 * water));
      const droop = (1 - mindRamp(water, 0.1, 0.8)) * 1.0;
      stem.forEach((seg, i) => (seg.rotation.z = -droop * (0.04 + 0.1 * i)));
      leaves.forEach(({ l, s }) => (l.rotation.z = -s * droop * 1.1));
      S.say(
        isAnimal
          ? "An animal cell has no stiff wall, so it is soft and round. Animals keep their shape with bones, shells or soft body tissue."
          : water > 0.7
            ? "Full of water: the water bag pushes the thin skin against the stiff wall. The cell is firm, like a full tyre, and the stem stands up."
            : water > 0.3
              ? "Less water: the water bag shrinks, the cell goes softer and the leaves begin to droop."
              : "Very little water: the bag is small, the skin pulls away from the wall, and the stem droops. Water brings it back. (Colours and sizes are chosen to help. A real cell is crowded and mostly clear.)",
      );
    };
    S.slider("Water in the plant", [0, 1, water, 0.01], "", (v) => {
      water = v;
      put();
    });
    S.toggle("Show an animal cell", false, (on) => {
      isAnimal = on;
      put();
    });
    S.orbit.target.set(0, 0, 0);
    camera.position.set(0.8, 0.5, 6.6);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 13;
    S.frame((dt) => {
      if (isAnimal && !S.calm) {
        wob += dt;
        cellBody.rotation.z = Math.sin(wob * 1.3) * 0.05;
        animalNucleus.position.y = 0.1 + Math.sin(wob * 1.7) * 0.05;
      }
    });
  },
};

// the bean-shaped pair of guard cells round one pore; `open` from 0 (pressed together) to 1 (bowed apart); full of
// water they are plump (`plump` 1), short of it they are slack and thin
const mindGuardCells = (T, open, plump) => {
  const r = 0.13 + 0.1 * plump,
    L = 0.65,
    out = [];
  for (const s of [-1, 1]) {
    const pts = [];
    for (let k = -8; k <= 8; k++) {
      const u = k / 8;
      pts.push(new T.Vector3(s * (r * 0.95 + 0.4 * open * (1 - u * u)), 0.12, u * L));
    }
    out.push(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 24, r, 10));
  }
  return out;
};

SIMS["leaf-doors"] = {
  title: "The doors in a leaf's skin",
  run(S) {
    const { T, scene, camera } = S,
      rnd = bodyRandom(5),
      SPOTS = [-2.6, 2.6], // the two pores, left and right
      PER = 36; // dots in each stream
    S.ambient.intensity = 1.5;
    S.sun.intensity = 1.5;
    const panel = mechText(S, [0, 0, 0], 0.009, 2, true),
      skin = lifeMat(T, 0x8fd18a, 0.85),
      guardMat = lifeMat(T, 0x2f9e44);
    // the skin: flat cells that fit together, with a pore (and two guard cells) in two places
    for (let row = -3; row <= 3; row++)
      for (let col = -4; col <= 4; col++) {
        const x = col * 1.7 + (row & 1 ? 0.85 : 0),
          z = row * 1.5;
        if (SPOTS.some((sx) => Math.hypot(x - sx, z) < 1.25)) continue;
        const c = lifeMesh(T, new T.CylinderGeometry(0.9, 0.9, 0.24, 6), skin.clone(), [x, 0, z], [1, 1, 0.9]);
        c.material.color.offsetHSL((rnd() - 0.5) * 0.05, 0, (rnd() - 0.5) * 0.08);
        c.rotation.y = Math.PI / 6 + (rnd() - 0.5) * 0.15;
        scene.add(c);
      }
    // under the skin: green working cells, with air between them
    scene.add(lifeMesh(T, new T.BoxGeometry(16, 0.8, 11), lifeMat(T, 0x1f6b3a), [0, -0.7, 0]));
    const pairs = SPOTS.map((sx) => {
      const g = new T.Group(),
        meshes = [0, 1].map(() => new T.Mesh(new T.BufferGeometry(), guardMat));
      g.position.set(sx, 0, 0);
      g.add(...meshes);
      scene.add(g);
      return meshes;
    });
    const grease = lifeMesh(
      T,
      new T.CylinderGeometry(1.5, 1.5, 0.12, 28),
      lifeMat(T, 0xf2d95a, 0.75, { depthWrite: false }),
      [SPOTS[0], 0.32, 0],
    );
    scene.add(grease);
    const dotMat = (c) => new T.PointsMaterial({ color: c, size: 0.34, sizeAttenuation: true, depthWrite: false }),
      streams = SPOTS.map((sx) => {
        const make = (color) => {
          const geo = new T.BufferGeometry(),
            pts = new T.Points(geo, dotMat(color)),
            seed = Array.from({ length: PER }, () => [rnd(), (rnd() - 0.5) * 0.5, (rnd() - 0.5) * 0.5]);
          geo.setAttribute("position", new T.BufferAttribute(new Float32Array(PER * 3), 3));
          pts.frustumCulled = false;
          scene.add(pts);
          return { pts, seed, sx };
        };
        return { vapour: make(0x9fe8ff), co2: make(0xffa94d) };
      });
    // water already in the air (more in damp air, few in dry air): dry air pulls water out of the leaf faster
    const airGeo = new T.BufferGeometry(),
      airSeed = Array.from({ length: 80 }, () => [(rnd() - 0.5) * 12, 0.8 + rnd() * 3.2, (rnd() - 0.5) * 8]);
    airGeo.setAttribute("position", new T.BufferAttribute(new Float32Array(80 * 3), 3));
    airSeed.forEach((p, i) => airGeo.attributes.position.setXYZ(i, ...p));
    const moist = new T.Points(
      airGeo,
      new T.PointsMaterial({ color: 0xcfeeff, size: 0.18, transparent: true, opacity: 0.6, depthWrite: false }),
    );
    moist.frustumCulled = false;
    scene.add(moist);
    S.label("Pore", [SPOTS[1], 0.5, 1.2], 0.5);
    S.label("Guard cells", [SPOTS[1] + 0.2, 0.4, -1.6], 0.45);
    S.label("Water out", [SPOTS[1] + 1.2, 2.9, 0.4], 0.5);
    S.label("CO₂ in", [SPOTS[1] - 1.5, 1.7, 0.4], 0.5);
    const greaseName = S.label("Grease", [SPOTS[0], 1.0, 1.4], 0.5);
    let light = 0.8,
      water = 0.9,
      dry = 0.4,
      greased = false,
      clock = 0,
      shown = -1;
    const openness = () => light * mindRamp(water, 0.2, 0.7);
    const place = () => {
      const o = openness();
      if (Math.abs(o + water - shown) > 0.005) {
        shown = o + water;
        pairs.forEach((meshes) =>
          mindGuardCells(T, o, water).forEach((geo, i) => (meshes[i].geometry.dispose(), (meshes[i].geometry = geo))),
        );
      }
      const rate = [greased ? 0 : 1, 1].map((g) => g * o);
      streams.forEach((st, i) => {
        // dots rise out through the pore (water vapour, more in dry air) and sink in through it (carbon dioxide)
        const out = Math.round(PER * rate[i] * (0.3 + 0.7 * dry)),
          inn = Math.round(PER * rate[i]);
        for (const [s, n, dir] of [
          [st.vapour, out, 1],
          [st.co2, inn, -1],
        ]) {
          const pos = s.pts.geometry.attributes.position;
          s.seed.forEach(([u0, dx, dz], k) => {
            const u = (u0 + (S.calm ? 0 : clock * 0.25)) % 1,
              h = dir > 0 ? -0.4 + u * 3 : 2.6 - u * 3,
              spread = 0.08 + 0.35 * Math.max(0, h);
            pos.setXYZ(k, s.sx + dx * spread * 1.6, h, dz * spread * 1.6);
          });
          pos.needsUpdate = true;
          s.pts.geometry.setDrawRange(0, n);
        }
      });
      moist.geometry.setDrawRange(0, Math.round(80 * (1 - dry)));
      grease.visible = greaseName.visible = greased;
      panel.set([
        `Pore: ${o < 0.1 ? "shut" : o < 0.5 ? "a little open" : "wide open"}`,
        `Water lost: ${rate[1] < 0.05 ? "very little" : dry > 0.6 ? "a lot" : "some"}`,
      ]);
      S.say(
        `${o < 0.1 ? "The pore is shut: no water escapes, but no carbon dioxide gets in either." : "Open pore: carbon dioxide (orange) drifts in and water vapour (blue) drifts out."} A leaf cannot take in air without losing water. ${water < 0.4 ? "With too little water the guard cells go slack and shut the pore." : "Guard cells open when full of water and light."} The pores are drawn big: real ones are too small to see.`,
      );
    };
    S.slider("Light", [0, 1, light, 0.01], "", (v) => {
      light = v;
      place();
    });
    S.slider("Water in the plant", [0, 1, water, 0.01], "", (v) => {
      water = v;
      place();
    });
    S.slider("Dry air", [0, 1, dry, 0.01], "", (v) => {
      dry = v;
      place();
    });
    S.toggle("Grease the left pore", false, (on) => {
      greased = on;
      place();
    });
    S.orbit.target.set(0, 0.8, 0);
    camera.position.set(0.3, 8.4, 6.0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    S.frame((dt) => {
      if (!S.calm) {
        clock += dt;
        place();
      }
    });
  },
};

const TOWN = { WELL: 0, SICK: 1, BETTER: 2, SAFE: 3 },
  TOWN_DAYS_A_SECOND = 1.6,
  TOWN_SICK_DAYS = 6;
// a small town of walking people: when a sick person comes near someone well, the germ may pass on. `protectedShare` is
// the part of the town already protected by a vaccine. The same seed always gives the same town.
const mindTown = ({ n = 180, half = 6, protectedShare = 0, seed = 7 }) => {
  const rnd = bodyRandom(seed),
    x = new Float32Array(n),
    z = new Float32Array(n),
    a = new Float32Array(n),
    state = new Uint8Array(n),
    since = new Float32Array(n),
    passed = new Uint16Array(n),
    near = new Uint8Array(n * n);
  for (let i = 0; i < n; i++) {
    x[i] = (rnd() * 2 - 1) * half;
    z[i] = (rnd() * 2 - 1) * half;
    a[i] = rnd() * 6.283;
  }
  const order = Array.from({ length: n }, (_, i) => i).sort(() => rnd() - 0.5);
  order.slice(0, 3).forEach((i) => (state[i] = TOWN.SICK));
  order.slice(3, 3 + Math.round(protectedShare * n)).forEach((i) => (state[i] = TOWN.SAFE));
  const w = { n, x, z, state, day: 0, caught: 3, better: 0, spread: 0, history: [3] };
  // move the town on by `days` (in small steps); `speed` is how far people walk in a day, `chance` how likely a meeting passes the germ on
  w.step = (days, speed, chance) => {
    const h = 0.05,
      reach2 = 0.36;
    for (let s = 0; s < Math.round(days / h); s++) {
      for (let i = 0; i < n; i++) {
        a[i] += (rnd() - 0.5) * 1.2;
        x[i] += Math.cos(a[i]) * speed * h;
        z[i] += Math.sin(a[i]) * speed * h;
        if (Math.abs(x[i]) > half) (x[i] = Math.sign(x[i]) * half), (a[i] = Math.PI - a[i]);
        if (Math.abs(z[i]) > half) (z[i] = Math.sign(z[i]) * half), (a[i] = -a[i]);
      }
      for (let i = 0; i < n; i++)
        for (let j = i + 1; j < n; j++) {
          const k = i * n + j;
          if ((x[i] - x[j]) ** 2 + (z[i] - z[j]) ** 2 >= reach2) near[k] = 0;
          else if (!near[k]) {
            near[k] = 1; // a new meeting
            const [p, q] = state[i] === TOWN.SICK ? [i, j] : [j, i];
            if (state[p] === TOWN.SICK && state[q] === TOWN.WELL && rnd() < chance) {
              state[q] = TOWN.SICK;
              since[q] = 0;
              passed[p]++;
              w.caught++;
            }
          }
        }
      for (let i = 0; i < n; i++)
        if (state[i] === TOWN.SICK && (since[i] += h) >= TOWN_SICK_DAYS) {
          state[i] = TOWN.BETTER;
          w.better++;
          w.spread += passed[i];
        }
      w.day += h;
      if (s % 10 === 9) w.history.push(state.reduce((c, q) => c + (q === TOWN.SICK), 0));
    }
  };
  w.count = (k) => state.reduce((c, q) => c + (q === k), 0);
  return w;
};

SIMS["outbreak-town"] = {
  title: "An outbreak in a town",
  run(S) {
    const { T, scene, camera } = S,
      N = 180,
      HALF = 6;
    S.ambient.intensity = 1.6;
    S.sun.intensity = 1.3;
    // the town: a square of ground, and houses round it (they only stand there)
    scene.add(lifeMesh(T, new T.BoxGeometry(HALF * 2 + 1, 0.2, HALF * 2 + 1), lifeMat(T, 0xcdb48a), [0, -0.1, 0]));
    const rnd = bodyRandom(3);
    for (let i = 0; i < 28; i++) {
      const side = i % 4,
        u = (Math.floor(i / 4) / 7) * (HALF * 2 + 2) - HALF - 1,
        far = HALF + 1.8,
        [px, pz] = [
          [u, -far],
          [u, far],
          [-far, u],
          [far, u],
        ][side];
      scene.add(
        lifeMesh(
          T,
          new T.BoxGeometry(1.5, 0.8 + rnd() * 0.9, 1.5),
          lifeMat(T, [0xe9c9a0, 0xd9876a, 0xe7d98a, 0xb8c7d9][i % 4]),
          [px, 0.4, pz],
        ),
      );
    }
    const people = new T.InstancedMesh(new T.CapsuleGeometry(0.13, 0.3, 4, 8), lifeMat(T, 0xffffff), N),
      LOOK = [0x6fb7ff, 0xff5a3c, 0x7bdc7b, 0xc9a0ff],
      colour = new T.Color(),
      dummy = new T.Object3D();
    people.frustumCulled = false;
    scene.add(people);
    // the little panel in the corner: counts, and the curve of how many are sick each day
    const cv = document.createElement("canvas"),
      g = cv.getContext("2d"),
      panel = new T.Sprite(new T.SpriteMaterial({ map: new T.CanvasTexture(cv), depthTest: false, transparent: true }));
    cv.width = 512;
    cv.height = 290;
    panel.scale.set(512 * 0.028, 290 * 0.028, 1);
    panel.center.set(0, 1);
    panel.renderOrder = 10;
    panel.layers.set(1);
    panel.userData = { hud: true, tw: panel.scale.x, th: panel.scale.y };
    scene.add(S.keepIn(panel));
    const drawPanel = (w, lines) => {
      g.clearRect(0, 0, 512, 290);
      g.fillStyle = "rgba(8,14,32,.72)";
      g.beginPath();
      g.roundRect(2, 2, 508, 286, 18);
      g.fill();
      g.font = "600 30px sans-serif";
      g.textBaseline = "middle";
      g.fillStyle = "#fff";
      lines.forEach((t, i) => g.fillText(t, 16, 28 + i * 40));
      // the curve: days across, sick people up
      const [x0, y0, W, Hh] = [16, 272, 480, 105],
        days = Math.max(40, w.day),
        peak = Math.max(0.12 * N, ...w.history);
      g.strokeStyle = "rgba(255,255,255,.5)";
      g.beginPath();
      g.moveTo(x0, y0);
      g.lineTo(x0 + W, y0);
      g.stroke();
      g.strokeStyle = "#ff5a3c";
      g.lineWidth = 3;
      g.beginPath();
      w.history.forEach((c, i) => {
        const px = x0 + ((i * 0.5) / days) * W,
          py = y0 - (c / peak) * Hh;
        i ? g.lineTo(px, py) : g.moveTo(px, py);
      });
      g.stroke();
      g.lineWidth = 1;
      g.font = "600 20px sans-serif";
      g.fillStyle = "#ffd9c8";
      g.fillText("sick people, day by day", x0 + 4, y0 - Hh + 12);
      panel.material.map.needsUpdate = true;
    };
    let mix = 0.5,
      masks = 0,
      vaccinated = 0,
      town = mindTown({ n: N, half: HALF }),
      running = !S.calm,
      owed = 0;
    const show = () => {
      for (let i = 0; i < N; i++) {
        const k = town.state[i];
        dummy.position.set(town.x[i], k === TOWN.SICK ? 0.34 : 0.28, town.z[i]);
        dummy.scale.set(1, k === TOWN.SICK ? 1.35 : 1, 1);
        dummy.updateMatrix();
        people.setMatrixAt(i, dummy.matrix);
        people.setColorAt(i, colour.setHex(LOOK[k]));
      }
      people.instanceMatrix.needsUpdate = people.instanceColor.needsUpdate = true;
      const well = town.count(TOWN.WELL),
        sick = town.count(TOWN.SICK),
        better = town.count(TOWN.BETTER),
        safe = town.count(TOWN.SAFE),
        r = town.better >= 3 ? town.spread / town.better : null;
      drawPanel(town, [
        `Well ${well} · Sick ${sick} · Better ${better}`,
        `Protected ${safe} · Day ${Math.floor(town.day)}`,
        r === null ? "Passed on to: not known yet" : `Each sick person passed it to ${mindRound(r, 1)}`,
      ]);
      S.say(
        `Blue people are well, tall orange ones are sick, green ones are better (and safe for now), violet ones are protected by a vaccine. ${
          sick === 0
            ? `The outbreak is over: ${town.caught} of ${N} caught it. Nobody is to blame, germs just travel.`
            : vaccinated > 0.45
              ? "So many are protected that the germ keeps meeting people it cannot enter. That also guards people who cannot be vaccinated."
              : r !== null && r < 1
                ? "Each sick person is passing it on to fewer than one other: the outbreak fades."
                : "Each sick person passes it on to others while they walk about."
        } This is a tiny model: real towns have homes, travel and much more.`,
      );
    };
    const fresh = () => {
      town = mindTown({ n: N, half: HALF, protectedShare: vaccinated });
      owed = 0;
      show();
    };
    S.slider("People mixing together", [0.1, 1, mix, 0.01], "", (v) => (mix = v));
    S.slider("Masks and hand washing", [0, 0.9, masks, 0.01], "", (v) => (masks = v));
    S.slider("Protected by vaccine", [0, 0.9, vaccinated, 0.01], "", (v) => {
      vaccinated = v;
      fresh();
    });
    const [again, pause] = S.buttons([
      ["New outbreak", fresh],
      [
        S.calm ? "Next 5 days" : "⏸ Pause",
        (bt) => {
          if (S.calm) return advance(5);
          running = !running;
          bt.textContent = running ? "⏸ Pause" : "▶ Go";
        },
      ],
    ]);
    again.setAttribute("aria-label", "Start a new outbreak with the same town");
    pause.setAttribute("aria-label", S.calm ? "Move on five days" : "Pause or go on");
    const advance = (days) => {
      town.step(days, 0.4 + 2.6 * mix, 0.14 * (1 - masks));
      show();
    };
    S.orbit.target.set(0, 0, 2.2);
    camera.position.set(0, 14.5, 11);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 28;
    // the start: a few days in, so that there is already something to see
    advance(3);
    S.frame((dt) => {
      if (!running || S.calm) return;
      owed += dt * TOWN_DAYS_A_SECOND;
      if (owed >= 0.05) {
        advance(owed);
        owed = 0;
      }
    });
  },
};

SIMS["key-shop"] = {
  title: "The Key Shop: defenders that fit",
  run(S) {
    const { T, scene, camera } = S,
      KINDS = 60, // the shapes a germ could have, in this model
      M = 240, // defender cells in the dish
      CLONES = 200,
      rnd = bodyRandom(17),
      order = Array.from({ length: KINDS }, (_, i) => i).sort(() => rnd() - 0.5), // which shapes this body happens to have, in turn
      germList = [22, 41, 9, 27, 3, 55, 14, 35]; // the shape (its place in `order`) of each germ we can try
    S.ambient.intensity = 1.6;
    S.sun.intensity = 1.3;
    const panel = mechText(S, [0, 0, 0], 0.009, 3, true),
      home = Array.from({ length: M }, () => {
        const u = rnd(),
          v = rnd() * 2 - 1,
          th = rnd() * 6.283,
          r = 3.4 * Math.cbrt(u),
          s = Math.sqrt(1 - v * v);
        return [r * s * Math.cos(th), r * v, r * s * Math.sin(th)];
      }),
      shell = Array.from({ length: M + CLONES }, () => {
        const v = rnd() * 2 - 1,
          th = rnd() * 6.283,
          s = Math.sqrt(1 - v * v),
          r = 1.5 + rnd() * 1.3;
        return [r * s * Math.cos(th), r * v, r * s * Math.sin(th)];
      }),
      cells = new T.InstancedMesh(new T.SphereGeometry(0.11, 12, 8), lifeMat(T, 0xffffff), M + CLONES),
      colour = new T.Color(),
      dummy = new T.Object3D(),
      germs = new T.InstancedMesh(
        new T.SphereGeometry(0.13, 8, 6),
        lifeMat(T, 0xd8392b, 1, { emissive: 0x330000 }),
        150,
      ),
      germHome = Array.from({ length: 150 }, () => {
        const v = rnd() * 2 - 1,
          th = rnd() * 6.283,
          s = Math.sqrt(1 - v * v),
          r = 0.9 + rnd() * 2.6;
        return [r * s * Math.cos(th), r * v, r * s * Math.sin(th)];
      });
    cells.frustumCulled = germs.frustumCulled = false;
    scene.add(cells, germs);
    // the dish
    scene.add(
      lifeMesh(T, new T.SphereGeometry(4.1, 32, 20), lifeMat(T, 0x9ad0ff, 0.08, { depthWrite: false }), [0, 0, 0]),
    );
    // the germ in the middle: a ball with spikes and a patch of the shape that a fitting defender can grip
    const germ = new T.Group(),
      patch = lifeMesh(
        T,
        new T.CylinderGeometry(0.3, 0.3, 0.12, 14),
        lifeMat(T, 0xffffff, 1, { emissive: 0x222222 }),
        [0, 0, 0.62],
      );
    germ.add(lifeMesh(T, new T.SphereGeometry(0.5, 18, 12), lifeMat(T, 0xd8392b), [0, 0, 0]));
    for (let i = 0; i < 14; i++) {
      const v = (i / 13) * 2 - 1,
        th = i * 2.4,
        s = Math.sqrt(1 - v * v),
        d = new T.Vector3(s * Math.cos(th), v, s * Math.sin(th)),
        spike = lifeMesh(T, new T.ConeGeometry(0.07, 0.3, 6), lifeMat(T, 0xd8392b), [0, 0, 0]);
      spike.position.copy(d).multiplyScalar(0.6);
      spike.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d);
      germ.add(spike);
    }
    patch.rotation.x = Math.PI / 2;
    germ.add(patch);
    scene.add(germ);
    const germName = S.label("Germ", [0, 1.15, 0], 0.55);
    S.label("Defender cells", [2.6, 3.7, 0], 0.5);
    const fitName = S.label("Fit the germ", [0, -1.0, 2.2], 0.5);
    let kinds = 30,
      pick = 0, // which germ of germList is here
      day = 3,
      clock = 0;
    const hue = (k) => colour.setHSL(k / KINDS, 0.85, 0.58);
    const kindOf = (i) => order[i % kinds],
      shape = () => order[germList[pick]];
    const fits = () => germList[pick] < kinds;
    // how many cells fit at the start, and how many fitting cells and germs there are on day d
    const count0 = () =>
      fits() ? Array.from({ length: M }, (_, i) => i).filter((i) => i % kinds === germList[pick]).length : 0;
    const world = (d) => {
      const n0 = count0(),
        cap = n0 + CLONES,
        nAt = (k) => Math.min(cap, n0 * 2 ** k);
      let g = 10;
      for (let k = 0; k < Math.floor(d); k++) g = Math.max(0, g * 1.8 - 0.35 * nAt(k));
      const next = Math.max(0, g * 1.8 - 0.35 * nAt(Math.floor(d)));
      return { n0, n: Math.round(nAt(d)), g: Math.min(300, g + (next - g) * (d - Math.floor(d))) };
    };
    const place = () => {
      const w = world(day),
        pull = mindRamp(day, 0.1, 1.6),
        n0 = w.n0,
        nCells = w.n,
        sway = (i, k) => (S.calm ? 0 : Math.sin(clock * 0.7 + i * 1.3 + k) * 0.12);
      // each cell: the fitting ones swim to the germ, the others stay and drift
      let clone = 0;
      for (let i = 0; i < M + CLONES; i++) {
        let p,
          big = 1;
        if (i < M) {
          const mine = kindOf(i) === shape() && fits();
          p = mine ? home[i].map((q, k) => q + (shell[i][k] - q) * pull) : home[i];
          big = mine && pull > 0.2 ? 1.5 : 1;
          hue(kindOf(i));
        } else {
          clone++;
          const show = clone <= nCells - n0;
          p = shell[i];
          big = show ? 1.4 : 0;
          hue(shape());
        }
        dummy.position.set(p[0] + sway(i, 0), p[1] + sway(i, 1), p[2] + sway(i, 2));
        dummy.scale.setScalar(big);
        dummy.updateMatrix();
        cells.setMatrixAt(i, dummy.matrix);
        cells.setColorAt(i, colour);
      }
      cells.instanceMatrix.needsUpdate = cells.instanceColor.needsUpdate = true;
      const shownGerms = Math.min(150, Math.round(w.g));
      for (let i = 0; i < 150; i++) {
        dummy.position.set(...germHome[i]);
        dummy.scale.setScalar(i < shownGerms ? 1 : 0);
        dummy.updateMatrix();
        germs.setMatrixAt(i, dummy.matrix);
      }
      germs.instanceMatrix.needsUpdate = true;
      hue(shape());
      patch.material.color.copy(colour);
      patch.material.emissive.copy(colour).multiplyScalar(0.35);
      fitName.visible = fits() && pull > 0.2;
      germName.position.set(0, 1.15, 0);
      panel.set([
        `Kinds of defender: ${kinds}`,
        fits() ? `Cells that fit: ${n0} → ${Math.max(n0, nCells)}` : "Cells that fit: none",
        `Germs: ${w.g < 1 ? "none left" : w.g > 150 ? "very many" : "about " + Math.round(w.g)}`,
      ]);
      S.say(
        fits()
          ? day < 1.5
            ? "A germ arrives. The few defender cells whose shape fits it swim over and grab on. The body does not copy the germ: it copies the defender that fits."
            : w.g < 1
              ? "Copies of the fitting defender won. The germs are gone. The body keeps some of these cells, to meet the germ faster next time."
              : "The fitting defender keeps making copies. More copies mean more germs caught."
          : "No defender fits this germ's shape yet. The germ grows. With more kinds of defender, more germs find a fit. (A real body has millions of kinds, not 60. Colours stand for shapes here.)",
      );
    };
    S.slider("Days since the germ arrived", [0, 10, day, 0.05], "", (v) => {
      day = v;
      place();
    });
    S.slider("Kinds of defender cell", [5, KINDS, kinds, 1], "", (v) => {
      kinds = v;
      place();
    });
    S.buttons([
      [
        "Try another germ",
        () => {
          pick = (pick + 1) % germList.length;
          place();
        },
      ],
    ]);
    S.orbit.target.set(0, 0, 0);
    camera.position.set(0, 1.5, 10.5);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      germ.rotation.y += dt * 0.5;
      place();
    });
  },
};
