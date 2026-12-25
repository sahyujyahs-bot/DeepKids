/* 3D scenes about the body's frame and its senses: bones, joints and muscles; the eye; the ear (list: app/content/3d_sims/MASTER.md). Engine and the way a scene is written: 12-sim-engine.js. Tap-to-name comes from labelledViewer in 12-sims-life.js */

const BONE_DEG = Math.PI / 180;
// a material for one part (each part has its own, so a tapped part can glow alone)
const boneMat = (T, color, opacity = 1, extra = {}) => lifeMat(T, color, opacity, { emissive: 0x000000, ...extra });
// a rounded rod between two points (a bone)
function boneRod(T, a, b, r, mat) {
  const d = new T.Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]),
    m = new T.Mesh(new T.CapsuleGeometry(r, Math.max(d.length() - 2 * r, 0.001), 6, 12), mat);
  m.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2);
  m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize());
  return m;
}
// stretch a mesh made from a cylinder of height 1 so that it runs from a to b (Vector3s)
function boneLink(T, mesh, a, b) {
  const d = b.clone().sub(a),
    len = d.length();
  mesh.visible = len > 1e-4;
  if (!mesh.visible) return;
  mesh.position.copy(a).add(b).multiplyScalar(0.5);
  mesh.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.divideScalar(len));
  mesh.scale.set(1, len, 1);
}
// a half tube or funnel (the near half cut away) lying along x, from x0 (radius r0) to x1 (radius r1)
function boneTube(T, x0, x1, r0, r1, mat) {
  const g = new T.CylinderGeometry(r1, r0, x1 - x0, 28, 1, true, Math.PI / 2, Math.PI);
  g.rotateZ(-Math.PI / 2);
  const m = new T.Mesh(g, mat);
  m.position.x = (x0 + x1) / 2;
  return m;
}
// sizes every name tag for how far the view is (the viewer makes them for a view 10.5 away)
function boneFit(S) {
  const d = S.camera.position.distanceTo(S.orbit.target);
  S.scene.children.filter((o) => o.userData.set).forEach((tag) => natFit(tag, d * (d < 8 ? 1.6 : 1.1)));
}

SIMS["skeleton-joints"] = {
  title: "Bones, joints and muscles that pull",
  run(S) {
    const { T, scene, camera } = S,
      iv = () => boneMat(T, 0xf1e8d2),
      rod = (a, b, r, mat) => boneRod(T, a, b, r, mat),
      ball = (r, pos, mat, sc = [1, 1, 1]) => lifeMesh(T, new T.SphereGeometry(r, 18, 12), mat, pos, sc),
      parts = {};
    S.ambient.intensity = 1.3;
    S.sun.intensity = 1.5;
    S.sun.position.set(4, 8, 8);
    camera.position.set(-7.5, 5.4, 11);
    S.orbit.target.set(0, 4, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 24;
    const add = (id, ...objs) => (
      (parts[id] = (parts[id] || []).concat(objs)), objs.forEach((o) => o.parent || scene.add(o))
    );
    // the ground
    const floor = new T.Mesh(
      new T.CircleGeometry(2.6, 40),
      new T.MeshStandardMaterial({ color: 0x24324f, roughness: 1, transparent: true, opacity: 0.8 }),
    );
    floor.rotation.x = -Math.PI / 2;
    floor.position.y = 0.18;
    floor.userData.nopick = true;
    scene.add(floor);

    // THE BODY'S MIDDLE: skull, backbone, ribs, pelvis, collarbones, shoulder blades (still)
    const spineAt = (y) => [0, y, -0.24 + 0.12 * Math.cos(((y - 3.9) / 2.4) * 2 * Math.PI * 0.95)];
    add("skull", ball(0.55, [0, 7.5, 0], iv(), [1, 1.1, 1.05]), ball(0.3, [0, 7.0, 0.22], iv(), [1.2, 0.7, 0.9]));
    add(
      "backbone",
      ...Array.from({ length: 26 }, (_, i) => {
        const [x, y, z] = spineAt(3.95 + i * 0.115),
          v = new T.Mesh(new T.CylinderGeometry(0.15 - i * 0.002, 0.16 - i * 0.002, 0.09, 12), iv());
        v.position.set(x, y, z);
        return v;
      }),
    );
    const ribMat = iv();
    add(
      "ribs",
      ...Array.from({ length: 7 }, (_, i) => {
        const r = [0.52, 0.66, 0.78, 0.84, 0.84, 0.78, 0.68][i],
          m = new T.Mesh(new T.TorusGeometry(r, 0.045, 8, 36), ribMat);
        m.rotation.x = Math.PI / 2;
        m.scale.y = 0.62;
        m.position.set(0, 6.25 - i * 0.2, 0);
        return m;
      }),
      rod([0, 6.3, 0.34], [0, 5.05, 0.42], 0.09, ribMat),
    );
    const pelvisMat = iv(),
      hip = new T.Mesh(new T.TorusGeometry(0.62, 0.17, 10, 28), pelvisMat);
    hip.rotation.x = Math.PI / 2;
    hip.scale.y = 0.7;
    hip.position.set(0, 3.85, -0.02);
    add(
      "pelvis",
      hip,
      ball(0.5, [-0.62, 4.1, -0.02], pelvisMat, [0.7, 0.9, 0.38]),
      ball(0.5, [0.62, 4.1, -0.02], pelvisMat, [0.7, 0.9, 0.38]),
    );
    const collarMat = iv(),
      bladeMat = iv();
    for (const sx of [-1, 1]) {
      add("collar", rod([0, 6.4, 0.26], [sx * 1.15, 6.35, 0.1], 0.06, collarMat));
      const blade = new T.Mesh(new T.BoxGeometry(0.6, 0.75, 0.06), bladeMat);
      blade.position.set(sx * 0.85, 6.0, -0.4);
      blade.rotation.set(0.15, sx * 0.3, 0);
      add("blade", blade);
    }

    // ONE ARM AND ONE LEG ON EACH SIDE. The arm and leg on the left of the picture move; the others stay still.
    const joints = {},
      muscleHome = {};
    const limb = (sx) => {
      const arm = new T.Group(),
        fore = new T.Group(),
        leg = new T.Group(),
        shin = new T.Group(),
        hand = new T.Object3D(),
        foot = new T.Object3D(),
        humMat = iv(),
        foreMat = iv(),
        femMat = iv(),
        tibMat = iv(),
        capMat = iv();
      for (const g of [arm, leg]) g.rotation.order = "XZY";
      arm.position.set(sx * 1.2, 6.2, 0);
      fore.position.set(0, -1.45, 0);
      leg.position.set(sx * 0.55, 3.78, 0);
      shin.position.set(0, -1.85, 0);
      arm.add(fore);
      leg.add(shin);
      const upper = [rod([0, 0, 0], [0, -1.45, 0], 0.1, humMat), ball(0.17, [0, 0, 0], humMat)],
        elbow = ball(0.13, [0, 0, 0], humMat),
        lower = [
          rod([0.05, 0.05, -0.03], [0.05, -1.3, -0.02], 0.055, foreMat),
          rod([-0.05, -0.1, 0.03], [-0.07, -1.3, 0.03], 0.055, foreMat),
        ];
      arm.add(...upper);
      fore.add(elbow, ...lower);
      add("humerus", ...upper, elbow);
      add("forearm", ...lower);
      hand.position.set(0, -1.5, 0);
      hand.add(ball(0.17, [0, 0, 0], iv(), [1, 1.2, 0.5]), rod([0, -0.1, 0], [0, -0.42, 0], 0.07, iv()));
      fore.add(hand);
      const thigh = [rod([0, 0, 0], [0, -1.85, 0], 0.13, femMat), ball(0.2, [0, 0, 0], femMat)],
        knee = ball(0.17, [0, 0, 0], femMat),
        tibia = rod([0, 0, 0], [0, -1.62, 0], 0.095, tibMat),
        cap = ball(0.17, [0, 0.04, 0.2], capMat, [1, 1.1, 0.55]);
      leg.add(...thigh);
      shin.add(knee, tibia, cap);
      add("femur", ...thigh, knee);
      add("tibia", tibia);
      add("kneecap", cap);
      foot.position.set(0, -1.7, 0.2);
      foot.add(lifeMesh(T, new T.BoxGeometry(0.3, 0.13, 0.75), iv(), [0, 0, 0]));
      shin.add(foot);
      for (const g of [arm, leg]) scene.add(g);
      return { arm, fore, leg, shin, hand, foot };
    };
    const left = limb(-1);
    limb(1);

    // THE MUSCLE PAIR on the front (biceps) and the back (triceps) of the upper arm of the moving arm. Each is one blob;
    // its two ends are tied on the shoulder blade and on the forearm, so its length is whatever the bones leave it.
    const deep = new T.Color(0xb3261e),
      pale = new T.Color(0xf0b0a8),
      ends = {
        biceps: { from: new T.Vector3(-1.05, 6.1, 0.22), to: new T.Object3D(), at: [0, -0.3, 0.12], r: 0.17 },
        triceps: { from: new T.Vector3(-1.05, 6.0, -0.24), to: new T.Object3D(), at: [0, 0.1, -0.18], r: 0.16 },
      };
    for (const [id, m] of Object.entries(ends)) {
      m.to.position.set(...m.at);
      left.fore.add(m.to);
      m.belly = new T.Mesh(new T.SphereGeometry(1, 20, 14), boneMat(T, 0xb3261e));
      m.tendon = new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 6), boneMat(T, 0xf4f0e6));
      add(id, m.belly, m.tendon);
    }
    const muscleLook = () => {
      const a = new T.Vector3(),
        b = new T.Vector3(),
        up = new T.Vector3(0, 1, 0),
        out = {};
      for (const [id, m] of Object.entries(ends)) {
        m.to.getWorldPosition(b);
        a.copy(m.from);
        const len = a.distanceTo(b);
        muscleHome[id] = muscleHome[id] || len; // its length with the arm hanging straight
        boneLink(T, m.tendon, a, b);
        m.belly.position.copy(a).add(b).multiplyScalar(0.5);
        m.belly.quaternion.setFromUnitVectors(up, b.clone().sub(a).normalize());
        const rx = m.r * Math.sqrt(muscleHome[id] / len); // the same amount of muscle: shorter means fatter
        m.belly.scale.set(rx, len * 0.36, rx);
        m.belly.material.color
          .copy(pale)
          .lerp(deep, simClamp(0.5 + (muscleHome[id] - len) / (muscleHome[id] * 0.8), 0, 1));
        out[id] = len / muscleHome[id];
      }
      return out;
    };

    // JOINTS: what each turns, how far, and which way. An angle of 0 is the arm or leg hanging straight down.
    Object.assign(joints, {
      shoulder: {
        name: "Shoulder",
        ball: true,
        range: [
          [-40, 170],
          [0, 170],
        ],
        group: left.arm,
        tip: left.hand,
        set: (a, b) => left.arm.rotation.set(-a * BONE_DEG, 0, -b * BONE_DEG),
        idle: "Shoulder: a ball-and-socket joint. The arm bone's round top sits in a cup, so the arm swings forward, back and sideways.",
      },
      elbow: {
        name: "Elbow",
        ball: false,
        range: [
          [0, 145],
          [0, 0],
        ],
        group: left.fore,
        tip: left.hand,
        set: (a) => (left.fore.rotation.x = -a * BONE_DEG),
        idle: "Elbow: a hinge joint. It opens and closes one way only, like a door.",
      },
      hip: {
        name: "Hip",
        ball: true,
        range: [
          [-25, 120],
          [-30, 45],
        ],
        group: left.leg,
        tip: left.foot,
        set: (a, b) => left.leg.rotation.set(-a * BONE_DEG, 0, -b * BONE_DEG),
        idle: "Hip: a ball-and-socket joint with a deeper cup than the shoulder, so it moves less but is stronger.",
      },
      knee: {
        name: "Knee",
        ball: false,
        range: [
          [0, 140],
          [0, 0],
        ],
        group: left.shin,
        tip: left.foot,
        set: (a) => (left.shin.rotation.x = a * BONE_DEG),
        idle: "Knee: a hinge joint. The lower leg swings back like a door, never forward or sideways.",
      },
    });
    const pose = { shoulder: [0, 0], elbow: [60, 0], hip: [0, 0], knee: [0, 0] };
    let cur = "shoulder",
      msg = "",
      stopped = false,
      syncing = false,
      viewer = null,
      s1 = null,
      s2 = null,
      btns = null;

    // the marker on the joint that is chosen: a round ball for ball-and-socket, a pin (the hinge's axle) for a hinge
    const markName = S.label("Chosen joint", [0, 0, 0], 0.45),
      handName = S.label("Hand", [0, 0, 0], 0.45),
      footName = S.label("Foot", [0, 0, 0], 0.45),
      trailName = S.label("Hand path", [0, 0, 0], 0.45);
    S.label("Floor", [2.2, 0.35, 1.2], 0.45);
    const markGlow = { color: 0x39d0ff, transparent: true, opacity: 0.42, depthTest: false };
    const markBall = new T.Mesh(new T.SphereGeometry(0.3, 18, 12), new T.MeshBasicMaterial(markGlow)),
      markPin = new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 0.7, 14), new T.MeshBasicMaterial(markGlow));
    markPin.rotation.z = Math.PI / 2;
    for (const m of [markBall, markPin]) {
      m.userData.nopick = true;
      m.renderOrder = 4;
    }

    // the dotted path of the hand or foot while the child moves a joint: a line for a hinge, a spread of dots for a ball and socket
    const trailMax = 500,
      trailPos = new Float32Array(trailMax * 3),
      trailGeo = new T.BufferGeometry(),
      trailDots = new T.Points(
        trailGeo,
        new T.PointsMaterial({ color: 0x39d0ff, size: 0.13, transparent: true, opacity: 0.9, depthTest: false }),
      );
    let trailN = 0;
    trailGeo.setAttribute("position", new T.BufferAttribute(trailPos, 3));
    trailGeo.setDrawRange(0, 0);
    trailDots.frustumCulled = false;
    trailDots.renderOrder = 5;
    scene.add(trailDots);
    const trailAdd = () => {
      const p = new T.Vector3();
      joints[cur].tip.getWorldPosition(p);
      const last =
        trailN && new T.Vector3(trailPos[trailN * 3 - 3], trailPos[trailN * 3 - 2], trailPos[trailN * 3 - 1]);
      if (trailN && last.distanceTo(p) < 0.08) return;
      if (trailN === trailMax) trailPos.copyWithin(0, 3);
      else trailN++;
      p.toArray(trailPos, trailN * 3 - 3);
      trailName.position.copy(p).add(new T.Vector3(-1, 0.45, 0.3));
      trailName.visible = true;
      trailGeo.setDrawRange(0, trailN);
      trailGeo.attributes.position.needsUpdate = true;
    };

    const apply = () => {
      for (const [id, j] of Object.entries(joints)) j.set(...pose[id]);
      scene.updateMatrixWorld(true);
      const m = muscleLook(),
        j = joints[cur],
        [a] = pose[cur];
      markBall.visible = j.ball;
      markPin.visible = !j.ball;
      j.group.add(j.ball ? markBall : markPin);
      msg = j.idle;
      if (cur === "elbow")
        msg +=
          a > 8
            ? ` Bent ${Math.round(a)}°: the biceps (front) pulls, short and fat; the triceps (back) stretches. Deeper red means pulling.`
            : " Arm straight. Bend it: the biceps pulls and the triceps stretches. Muscles only pull, so they take turns.";
      else if (m.biceps < 0.85) msg += " The elbow is bent: biceps short, triceps long.";
      if (stopped) msg += " Stopped here by bones and ligaments.";
      msg += " Muscles drawn as simple blobs.";
      // the names that follow the moving parts
      for (const [tag, spot, dx] of [
        [markName, j.group, 1.3],
        [handName, left.hand, -0.9],
        [footName, left.foot, -0.9],
      ]) {
        spot.getWorldPosition(tag.position);
        tag.position.add(new T.Vector3(dx, tag === markName ? 0.7 : -0.2, 0.4));
      }
      trailName.userData.set(cur === "hip" || cur === "knee" ? "Foot path" : "Hand path");
      viewer?.refresh();
    };
    const move = (which, v) => {
      if (syncing) return;
      const j = joints[cur],
        [lo, hi] = j.range[which],
        c = simClamp(v, lo, hi);
      pose[cur][which] = c;
      stopped = c !== v;
      if (stopped) {
        syncing = true;
        (which ? s2 : s1).set(c);
        syncing = false;
      }
      apply();
      trailAdd();
    };
    // a close view of the moving arm, and back
    S.toggle("Close up of the arm", false, (on) => {
      const to = on ? new T.Vector3(-1.3, 5.3, 0.2) : new T.Vector3(0, 4, 0),
        dir = camera.position.clone().sub(S.orbit.target).normalize();
      S.orbit.target.copy(to);
      camera.position.copy(to).addScaledVector(dir, on ? 4.6 : 13.3);
      boneFit(S);
    });
    s1 = S.slider("Bend or swing forward", [-40, 170, 0, 1], "°", (v) => move(0, v));
    s2 = S.slider("Swing sideways", [-30, 170, 0, 1], "°", (v) => move(1, v));
    const pick = (id) => {
      cur = id;
      stopped = false;
      trailN = 0;
      trailName.visible = false;
      trailGeo.setDrawRange(0, 0);
      syncing = true;
      s1.set(pose[id][0]);
      s2.set(pose[id][1]);
      syncing = false;
      btns.forEach(
        (b, i) => (b.textContent = (Object.keys(joints)[i] === id ? "● " : "") + joints[Object.keys(joints)[i]].name),
      );
      apply();
    };
    btns = lifeButtons(
      S,
      Object.keys(joints).map((id) => [joints[id].name, () => pick(id)]),
    );
    // the bones and muscles, each with its name and job
    const P = (id, name, job, at, extra = {}) => ({ id, name, job, at, objs: parts[id], ...extra });
    viewer = labelledViewer(
      S,
      [
        P("skull", "Skull", "A hard box that guards the brain. Only the lower jaw moves.", [1.4, 7.7, 0]),
        P(
          "collar",
          "Collarbone",
          "It holds the shoulder out from the chest so the arm can swing freely.",
          [2.0, 6.8, 0],
        ),
        P(
          "blade",
          "Shoulder blade",
          "A flat bone at the back. It holds the cup where the arm bone's round top sits.",
          [2.0, 5.9, -0.4],
        ),
        P(
          "ribs",
          "Rib cage",
          "A cage round the heart and lungs. You have 12 pairs of ribs; fewer are drawn.",
          [2.0, 5.0, 0],
          { rank: 1 },
        ),
        P(
          "backbone",
          "Backbone",
          "A chain of small bones (vertebrae) that holds you up, bends, and guards the nerves inside. Fewer bones drawn than real.",
          [-1.9, 4.3, -0.4],
          { rank: 1 },
        ),
        P(
          "pelvis",
          "Pelvis",
          "A bowl of hip bones. It carries the weight of your upper body and has cups for the thigh bones.",
          [1.9, 4.0, 0],
        ),
        P(
          "humerus",
          "Upper arm bone",
          "The humerus. Its round top fits the shoulder cup, and its lower end makes the elbow hinge.",
          [-2.6, 5.2, 0],
        ),
        P(
          "forearm",
          "Forearm bones",
          "Two bones side by side, the radius and the ulna. They let your hand turn over.",
          [-2.9, 3.4, 0],
        ),
        P(
          "femur",
          "Thigh bone",
          "The femur. It is the longest bone you have. Its round top fits the hip cup.",
          [2.0, 3.0, 0],
        ),
        P("kneecap", "Kneecap", "A small bone in front of the knee. It guards the joint.", [2.0, 2.0, 0.2]),
        P(
          "tibia",
          "Shin bone",
          "The tibia, the thick lower-leg bone that carries your weight. A thin one, the fibula, runs beside it (not drawn).",
          [2.0, 1.0, 0],
        ),
        P(
          "biceps",
          "Biceps",
          "The muscle on the front of the upper arm. It pulls the forearm up and bends the elbow. A muscle can only pull.",
          [-2.4, 6.1, 0.3],
        ),
        P(
          "triceps",
          "Triceps",
          "The muscle on the back of the upper arm. It pulls to straighten the elbow, so the pair take turns.",
          [-2.4, 7.0, -0.3],
        ),
      ],
      () => msg,
    );
    boneFit(S);
    natUp(S); // the body sits in the top part of the picture, clear of the text panel
    pick("shoulder");
  },
};

// THE EYE, cut open. One thin lens stands in for the cornea and the lens together, so light from a candle can be traced with real
// lens sums: 1/f = 1/distance + 1/(distance to the retina). The eye is drawn about 3 times bigger than the candle's distance allows.
SIMS["eye-focus"] = {
  title: "Inside the eye: how it focuses",
  run(S) {
    const { T, scene, camera } = S,
      LENS_X = -0.45, // where the lens stands
      F_RELAXED = 1.65, // the focal length of a relaxed (thin) lens; the retina is this far behind it in a normal eye
      F_TIGHT = 0.95, // the fattest the lens can get
      STRETCH = 1.3, // how much longer the short-sighted eyeball is
      GLASS_X = -1.95,
      GAP = LENS_X - GLASS_X, // from the glasses to the lens
      DI_LONG = 2.4 * STRETCH - 0.75,
      FAR_POINT = 1 / (1 / F_RELAXED - 1 / DI_LONG), // the farthest the long eye can see sharply
      F_GLASS = -(FAR_POINT - GAP), // the hollow glasses are made so that far things look as if they stood at the far point
      tipY = 1.15,
      footY = -1.1,
      reach = 0.38, // rays go through the pupil at these heights
      mat = (c, o = 1) => boneMat(T, c, o, { side: T.DoubleSide });
    S.ambient.intensity = 1.2;
    S.sun.intensity = 1.5;
    S.sun.position.set(-3, 6, 10);
    camera.position.set(-0.3, 0.5, 14.5);
    S.orbit.target.set(-0.3, 0, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 22;

    // the eyeball: a ball with the near half cut away, and a small opening at the front. Its axis is x; light comes from the left.
    const shell = new T.Group(),
      scleraGeo = new T.SphereGeometry(1.2, 48, 28, Math.PI, Math.PI, 0, Math.PI - 0.62),
      retinaGeo = new T.SphereGeometry(1.185, 40, 20, Math.PI, Math.PI, 0, 1.25);
    scleraGeo.rotateZ(-Math.PI / 2);
    retinaGeo.rotateZ(-Math.PI / 2);
    const sclera = new T.Mesh(scleraGeo, mat(0xf3eee4)),
      retina = new T.Mesh(retinaGeo, mat(0xd8506a)),
      nerve = rodLike(0.11),
      cornea = new T.Mesh(
        (() => {
          const g = new T.SphereGeometry(0.91, 28, 16, Math.PI, Math.PI, 0, 0.78);
          g.rotateZ(Math.PI / 2);
          return g;
        })(),
        mat(0x9fd8ff, 0.35),
      ),
      iris = new T.Mesh(new T.RingGeometry(0.4, 0.9, 40), mat(0x7a4a24)),
      lens = new T.Mesh(new T.SphereGeometry(1, 28, 18), boneMat(T, 0xffe9a8, 0.7)),
      glass = new T.Mesh(
        (() => {
          const g = new T.LatheGeometry(
            [
              [0, 0.03],
              [0.3, 0.07],
              [0.62, 0.1],
              [0.68, 0.1],
              [0.68, -0.1],
              [0.62, -0.1],
              [0.3, -0.07],
              [0, -0.03],
            ].map(([r, y]) => new T.Vector2(r, y)),
            28,
          );
          g.rotateZ(Math.PI / 2);
          return g;
        })(),
        boneMat(T, 0x8fe3ff, 0.45),
      );
    function rodLike(r) {
      return new T.Mesh(new T.CylinderGeometry(r, r, 1, 14), boneMat(T, 0xf5d36b));
    }
    nerve.rotation.z = Math.PI / 2;
    iris.rotation.y = Math.PI / 2;
    iris.position.x = -0.78;
    glass.position.x = GLASS_X;
    glass.userData.nopick = true;
    cornea.position.x = -0.36;
    shell.add(sclera, retina);
    scene.add(shell, nerve, cornea, iris, lens, glass);

    // the candle (the thing we look at) and the dots of light it sends: orange from the flame's tip, blue from the candle's foot
    const candle = new T.Group(),
      flame = lifeMesh(T, new T.ConeGeometry(0.17, 0.5, 14), new T.MeshBasicMaterial({ color: 0xffa31a }), [0, 0.9, 0]),
      wax = lifeMesh(T, new T.CylinderGeometry(0.15, 0.15, 1.9, 16), lifeMat(T, 0xf6f1e0), [0, -0.2, 0]),
      foot = lifeMesh(
        T,
        new T.CylinderGeometry(0.2, 0.2, 0.2, 16),
        new T.MeshBasicMaterial({ color: 0x4fb4ff }),
        [0, -1.1, 0],
      );
    candle.add(flame, wax, foot);
    scene.add(candle);
    const lineMat = [0xffa31a, 0x4fb4ff].map((c) => new T.MeshBasicMaterial({ color: c })),
      pool = [0, 1].map((p) =>
        Array.from({ length: 9 }, () => {
          const m = new T.Mesh(new T.CylinderGeometry(0.018, 0.018, 1, 5), lineMat[p]);
          scene.add(m);
          return m;
        }),
      ),
      spotMat = [0xffa31a, 0x4fb4ff].map((c) => new T.MeshBasicMaterial({ color: c, transparent: true, opacity: 0.8 })),
      spots = spotMat.map((m) => {
        const s = new T.Mesh(new T.SphereGeometry(1, 16, 10), m);
        s.userData.nopick = true;
        scene.add(s);
        return s;
      }),
      pic = new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 1, 5), new T.MeshBasicMaterial({ color: 0xffffff }));
    scene.add(pic);

    // the second small view looks at the retina close up
    const closeCam = new T.PerspectiveCamera(36, 1, 0.1, 40);
    S.inset(closeCam, "Picture on the retina", [0.72, 0.55, 0.26]);

    const candleName = S.label("Candle", [0, 0, 0], 0.45),
      glassName = S.label("Glasses lens", [GLASS_X, 1.3, 0], 0.45);
    S.label("Orange: flame light", [-5.3, 3.2, 0], 0.55);
    S.label("Blue: foot light", [-5.3, 2.5, 0], 0.55);
    const state = { dist: 4.5, lens: 0, short: false, glasses: false, auto: true };
    let viewer = null,
      msg = "",
      lensSlider = null,
      syncing = false;
    const V = (x, y) => new T.Vector3(x, y, 0);
    // how far the eye's lens "sees" a candle `d` away: with glasses on, it sees the glasses' picture of it instead
    const seen = (d) => (state.glasses ? GAP - 1 / (1 / F_GLASS - 1 / (d - GAP)) : d);
    function update() {
      const s = state.short ? STRETCH : 1,
        back = 2.4 * s - 1.2,
        di = back - LENS_X,
        dObj = state.dist,
        want = simClamp(1 / (1 / seen(dObj) + 1 / di), F_TIGHT, F_RELAXED),
        f = state.auto ? want : F_RELAXED - (F_RELAXED - F_TIGHT) * (state.lens / 100);
      shell.scale.x = s;
      shell.position.x = 1.2 * s - 1.2;
      nerve.scale.y = 1.3;
      nerve.position.set(back + 0.6, -0.1, 0);
      const fat = (F_RELAXED - f) / (F_RELAXED - F_TIGHT);
      lens.position.x = LENS_X;
      lens.scale.set(0.08 + 0.22 * fat, 0.5, 0.5);
      if (state.auto && lensSlider) {
        syncing = true;
        lensSlider.set(Math.round(fat * 100));
        syncing = false;
      }
      glass.visible = glassName.visible = state.glasses;
      candle.position.set(LENS_X - dObj, 0, 0);
      candleName.position.set(LENS_X - dObj, -1.6, 0);
      // trace the rays: each is a list of points; light changes direction at each lens by slope -= height / focal length
      const spread = [0, 0],
        meet = [0, 0];
      [0, 1].forEach((p) => {
        const P = [LENS_X - dObj, p ? footY : tipY],
          hits = [];
        pool[p].forEach((m) => (m.visible = false));
        [-reach, 0, reach].forEach((h, k) => {
          let x = P[0],
            y = P[1],
            slope;
          const pts = [V(x, y)];
          if (state.glasses) {
            slope = (h - y) / (GLASS_X - x);
            pts.push(V(GLASS_X, h));
            slope -= h / F_GLASS;
            y = h + slope * (LENS_X - GLASS_X);
            pts.push(V(LENS_X, y));
          } else {
            slope = (h - y) / (LENS_X - x);
            y = h;
            pts.push(V(LENS_X, y));
          }
          slope -= y / f;
          const yr = y + slope * (back - LENS_X);
          pts.push(V(back, yr));
          hits.push(yr);
          for (let i = 0; i < pts.length - 1; i++) boneLink(T, pool[p][k * 3 + i], pts[i], pts[i + 1]);
        });
        spread[p] = Math.max(...hits) - Math.min(...hits);
        meet[p] = hits.reduce((a, b) => a + b, 0) / 3;
      });
      spots.forEach((sp, p) => {
        const r = 0.04 + spread[p] * 0.9;
        sp.scale.set(r * 0.5, r, r);
        sp.position.set(back - 0.04 - (meet[p] * meet[p]) / 2.4, meet[p], 0);
      });
      boneLink(T, pic, spots[0].position, spots[1].position);
      closeCam.position.set(back - 0.5, 0, 2.3);
      closeCam.lookAt(back - 0.3, 0, 0);
      const sharp = Math.max(...spread) < 0.07,
        focusAt = 1 / (1 / f - 1 / seen(dObj)); // where the light meets, behind the lens
      msg = sharp
        ? `Sharp! The lens is ${fat < 0.35 ? "thin" : fat > 0.7 ? "fat" : "a bit fat"} for a candle this ${dObj < 4.5 ? "near" : "far"}. The picture on the retina is upside down; the brain turns it round.`
        : `Blurry: the light meets ${focusAt > di ? "behind" : "in front of"} the retina, so points become fuzzy blobs.${state.auto ? "" : " Slide the lens until it is sharp."}`;
      if (state.short && !state.glasses && !sharp) msg += " A short-sighted eye cannot get far things sharp.";
      if (state.glasses && state.short) msg += " Hollow glasses spread the light first, so the eye can focus it.";
      if (state.glasses && !state.short) msg += " These glasses are for a short-sighted eye.";
      msg += `${state.short ? " Eyeball drawn too long (short sight)." : ""} One lens stands for cornea and lens together; not to scale.`;
      viewer?.refresh();
    }
    S.slider("How far the candle is", [2.6, 7.5, 4.5, 0.1], "", (v) => {
      state.dist = v;
      update();
    });
    lensSlider = S.slider("Lens: thin to fat", [0, 100, 0, 1], "", (v) => {
      if (syncing) return;
      state.auto = false;
      state.lens = v;
      update();
    });
    state.auto = true;
    S.toggle("Lens focuses by itself", true, (on) => {
      state.auto = on;
      update();
    });
    S.toggle("Short-sighted eye", false, (on) => {
      state.short = on;
      update();
    });
    S.toggle("Glasses lens", false, (on) => {
      state.glasses = on;
      update();
    });
    viewer = labelledViewer(
      S,
      [
        {
          id: "cornea",
          name: "Cornea",
          job: "The clear window at the front. It bends light a lot as it comes in.",
          at: [-2.2, 2.0, 0],
          objs: [cornea],
        },
        {
          id: "iris",
          name: "Iris and pupil",
          job: "The coloured ring and the dark hole in its middle. The hole, the pupil, lets light in; it gets smaller in bright light.",
          at: [-1.5, -1.6, 0],
          objs: [iris],
        },
        {
          id: "lens",
          name: "Lens",
          job: "Clear and bendy. Tiny muscles make it thin for far things and fat for near things, so the picture stays sharp.",
          at: [-0.2, 1.5, 0],
          objs: [lens],
        },
        {
          id: "retina",
          name: "Retina",
          job: "The screen at the back. Cells on it catch the light and send signals to the brain.",
          at: [1.8, 1.5, 0],
          objs: [retina],
        },
        {
          id: "nerve",
          name: "Optic nerve",
          job: "It carries the signals from the retina to the brain, which makes the picture you see.",
          at: [2.6, -0.8, 0],
          objs: [nerve],
        },
        {
          id: "sclera",
          name: "White of the eye",
          job: "The tough wall that keeps the eye round.",
          at: [0.8, -2.1, 0],
          objs: [sclera],
          rank: 2,
        },
      ],
      () => msg,
    );
    boneFit(S);
    natUp(S); // the eye sits in the top part of the picture, clear of the text panel
    update();
  },
};

// THE EAR, cut open. Sound is drawn in slow motion as dots of air shaking along the ear canal.
SIMS["ear-sound"] = {
  title: "Inside the ear: how we hear",
  run(S) {
    const { T, scene, camera } = S,
      mat = (c, o = 1, extra = {}) => boneMat(T, c, o, { side: T.DoubleSide, ...extra }),
      tau = 2 * Math.PI,
      TURNS = 2.6,
      SEGS = 70,
      CY = -0.5;
    S.ambient.intensity = 1.2;
    S.sun.intensity = 1.5;
    S.sun.position.set(2, 6, 9);
    camera.position.set(0, 1, 9.8);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 18;
    const add = (...objs) => (scene.add(...objs), objs);

    // the back wall, so the cut-open ear stands out
    const wall = new T.Mesh(new T.PlaneGeometry(11, 5), new T.MeshStandardMaterial({ color: 0x1d2742, roughness: 1 }));
    wall.position.set(0, 0, -1.3);
    wall.userData.nopick = true;
    add(wall);
    // OUTER EAR: the flap (a funnel) and the canal, each cut in half lengthways
    const skin = 0xe8b6a0,
      flap = add(boneTube(T, -4.5, -3.3, 1.3, 0.34, mat(skin, 0.55)))[0],
      rim = new T.Mesh(new T.TorusGeometry(1.3, 0.09, 8, 28, Math.PI), mat(0xd9957f));
    rim.rotation.set(0, -Math.PI / 2, Math.PI / 2);
    rim.position.x = -4.5;
    add(rim);
    const canal = add(boneTube(T, -3.3, -1.05, 0.34, 0.34, mat(skin, 0.5)))[0];
    // MIDDLE EAR: an air-filled room, the eardrum and the three tiny bones
    const room = new T.Mesh(new T.SphereGeometry(1, 28, 16, Math.PI, Math.PI), mat(0xbfe3ff, 0.12));
    room.scale.set(1.0, 1.15, 0.8);
    room.position.set(-0.15, 0.4, 0);
    room.userData.nopick = true;
    add(room);
    const drum = new T.Mesh(new T.ConeGeometry(0.42, 0.2, 24, 1, true), mat(0xd7c3b8, 0.9));
    drum.rotation.z = -Math.PI / 2;
    add(drum);
    const bone = () => mat(0xf1e8d2),
      hammer = new T.Group(),
      anvil = new T.Group(),
      stirrup = new T.Group();
    hammer.position.set(-0.5, 0.72, 0);
    hammer.add(
      boneRod(T, [-0.4, -0.72, 0], [0, 0, 0], 0.05, bone()),
      lifeMesh(T, new T.SphereGeometry(0.11, 14, 10), bone(), [0, 0, 0]),
    );
    anvil.position.set(-0.28, 0.72, 0);
    anvil.add(
      lifeMesh(T, new T.SphereGeometry(0.13, 14, 10), bone(), [0, 0, 0]),
      boneRod(T, [0, 0, 0], [0.4, -0.55, 0], 0.045, bone()),
    );
    stirrup.add(
      boneRod(T, [0.12, 0.17, 0], [0.55, 0.12, 0], 0.04, bone()),
      boneRod(T, [0.16, 0.14, 0], [0.55, 0.0, 0], 0.03, bone()),
      lifeMesh(T, new T.CylinderGeometry(0.14, 0.14, 0.05, 16), bone(), [0.6, 0.1, 0]),
    );
    stirrup.children[2].rotation.z = Math.PI / 2;
    add(hammer, anvil, stirrup);

    // INNER EAR: the snail-shaped cochlea and the hearing nerve
    const coil = (u) => {
        const a = u * TURNS * tau,
          r = 0.62 * (1 - 0.72 * u);
        return {
          p: new T.Vector3(0.82 + 1.55 * u, CY + r * Math.cos(a), r * Math.sin(a)),
          n: new T.Vector3(0, Math.cos(a), Math.sin(a)),
        };
      },
      cochlea = [],
      cMat = boneMat(T, 0xe8a0b5),
      segs = Array.from({ length: SEGS }, (_, i) => {
        const u = i / (SEGS - 1),
          { p, n } = coil(u),
          m = new T.Mesh(new T.SphereGeometry(0.2 * (1 - 0.45 * u) + 0.03, 12, 8), cMat);
        m.position.copy(p);
        cochlea.push(m);
        return { m, p, n, u };
      });
    add(...cochlea);
    const nerve = boneRod(T, [2.45, CY, 0], [4.2, -0.3, -0.2], 0.1, boneMat(T, 0xf5d36b));
    add(nerve);
    // hair cells (drawn on the outside of the snail so you can see them; really they are inside), spread along it
    const hairU = Array.from({ length: 14 }, (_, k) => 0.05 + (0.9 * k) / 13),
      dead = hairU.map(() => false),
      hairs = hairU.map((u) => {
        const { p, n } = coil(u),
          m = new T.Mesh(new T.ConeGeometry(0.05, 0.18, 8), boneMat(T, 0x7cf0c0));
        m.position.copy(p).addScaledVector(n, 0.2 * (1 - 0.45 * u) + 0.1);
        m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), n);
        m.userData.base = m.quaternion.clone();
        return m;
      });
    add(...hairs);
    // a glowing spot: where the snail shakes most for this pitch
    const glow = new T.Mesh(
      new T.SphereGeometry(1, 16, 10),
      new T.MeshBasicMaterial({ color: 0xffe14d, transparent: true, opacity: 0.55 }),
    );
    glow.userData.nopick = true;
    add(glow);
    const spotLabel = S.label("Shakes most here", [0, 0, 0], 0.4);
    S.label("Start: high sounds", [1.6, CY + 1.2, 0.3], 0.38);
    S.label("Tip: low sounds", [2.7, CY - 0.65, 0], 0.38);
    S.label("Air (dots)", [-3.6, -1.3, 0.3], 0.4);
    S.label("Middle ear", [-0.1, -1.3, 0.3], 0.4);

    // the dots of air in the flap and the canal
    const N = 150,
      home = Array.from({ length: N }, () => {
        const x = -4.4 + Math.random() * 3.3,
          r = (x < -3.3 ? 1.2 - ((x + 4.4) / 1.1) * 0.86 : 0.3) * Math.sqrt(Math.random()),
          a = Math.random() * tau;
        return [x, r * Math.cos(a), r * Math.sin(a)];
      }),
      airPos = new Float32Array(N * 3),
      airGeo = new T.BufferGeometry(),
      air = new T.Points(
        airGeo,
        new T.PointsMaterial({ color: 0xffffff, size: 0.1, transparent: true, opacity: 0.9, depthTest: false }),
      );
    airGeo.setAttribute("position", new T.BufferAttribute(airPos, 3));
    air.frustumCulled = false;
    air.renderOrder = 5;
    add(air);

    const state = { pitch: 40, loud: 60, step: 25 };
    let msg = "",
      viewer = null;
    const freq = () => 50 * Math.pow(160, state.pitch / 100),
      spotU = () => 1 - Math.log(freq() / 20) / Math.log(1000),
      loudAmp = () => 0.25 + (0.75 * (state.loud - 20)) / 100,
      describe = (f) =>
        f < 150
          ? "very low, like a big drum"
          : f < 400
            ? "low, like a grown-up's voice"
            : f < 1200
              ? "in the middle, like a child's voice"
              : f < 3500
                ? "high, like a whistle"
                : "very high, like a tiny bird's chirp";
    const words = () => {
      const f = Math.round(freq()),
        near = hairU.filter((u) => Math.abs(u - spotU()) < 0.12),
        lost = near.filter((u) => dead[hairU.indexOf(u)]).length,
        say = [
          `A sound ${describe(f)} (${f} shakes a second, in slow motion). It shakes the eardrum, the three tiny bones and the liquid in the cochlea. ${f > 1200 ? "High" : f < 400 ? "Low" : "Middle"} sounds shake ${f > 1200 ? "the wide start" : f < 400 ? "the tip" : "the middle"} of the snail most, at the glowing spot.`,
        ];
      if (state.loud >= 85) say.push(`${state.loud} dB is very loud: hours of it break hair cells.`);
      if (lost) say.push(`${lost} of ${near.length} hair cells here are dead for good: they do not grow back.`);
      else if (dead.some(Boolean)) say.push("Some hair cells are dead for good, but not at this pitch.");
      say.push("Not to scale. Never put anything in your ear.");
      return say.join(" ");
    };
    const refresh = () => {
      msg = words();
      viewer?.refresh();
    };
    S.slider("Pitch: low to high", [0, 100, 40, 1], "", (v) => {
      state.pitch = v;
      refresh();
    });
    S.slider("Loudness", [20, 120, 60, 5], " dB", (v) => {
      state.loud = v;
      refresh();
    });
    S.buttons([
      [
        "Play it loud for hours",
        () => {
          if (state.loud >= 85)
            hairU.forEach((u, k) => {
              if (Math.abs(u - spotU()) < (state.loud >= 105 ? 0.2 : 0.1)) dead[k] = true;
            });
          refresh();
        },
      ],
    ]);
    if (S.calm)
      S.slider("Step the sound", [0, 100, 25, 1], "", (v) => {
        state.step = v;
      });
    S.frame((_, t) => {
      const f = 0.7 + 1.6 * (state.pitch / 100),
        phase = S.calm ? (state.step / 100) * tau : t * f * tau,
        amp = loudAmp(),
        k = tau / (2.4 - 1.9 * (state.pitch / 100)),
        wave = (x) => Math.sin(k * x - phase),
        u0 = spotU();
      for (let i = 0; i < N; i++) {
        const [x, y, z] = home[i];
        airPos[i * 3] = x + 0.16 * amp * wave(x);
        airPos[i * 3 + 1] = y;
        airPos[i * 3 + 2] = z;
      }
      airGeo.attributes.position.needsUpdate = true;
      const d = wave(-1.05) * amp;
      drum.position.x = -0.9 + 0.09 * d;
      hammer.rotation.z = 0.1 * d;
      anvil.rotation.z = -0.08 * d;
      stirrup.position.x = 0.05 * d;
      for (const s of segs) {
        const near = Math.exp(-(((s.u - u0) / 0.1) ** 2)),
          a = 0.12 * amp * near * Math.sin(phase * 1.3 + s.u * 8);
        s.m.position.copy(s.p).addScaledVector(s.n, a);
      }
      const spot = coil(u0),
        alive =
          hairU.filter((u, j) => Math.abs(u - u0) < 0.12 && !dead[j]).length /
          Math.max(1, hairU.filter((u) => Math.abs(u - u0) < 0.12).length),
        g = 0.3 + 0.12 * amp * Math.abs(Math.sin(phase * 1.3));
      glow.position.copy(spot.p);
      glow.scale.setScalar(g * (0.4 + 0.6 * alive));
      glow.material.opacity = 0.2 + 0.45 * alive;
      spotLabel.position.copy(spot.p).addScaledVector(spot.n, 0.7);
      hairs.forEach((h, j) => {
        const near = Math.exp(-(((hairU[j] - u0) / 0.1) ** 2));
        if (dead[j]) {
          h.material.color.set(0x77777f);
          h.quaternion.copy(h.userData.base);
          h.rotateX(1.1);
        } else {
          h.quaternion.copy(h.userData.base);
          h.rotateZ(0.5 * amp * near * Math.sin(phase * 1.3 + hairU[j] * 8));
        }
      });
    });
    const part = (id, name, job, at, objs, extra = {}) => ({ id, name, job, at, objs, ...extra });
    viewer = labelledViewer(
      S,
      [
        part(
          "flap",
          "Ear flap",
          "The curved part you can see. It collects sound like a funnel and guides it into the ear.",
          [-4.2, 1.7, 0],
          [flap, rim],
        ),
        part(
          "canal",
          "Ear canal",
          "A short tube to the eardrum. Earwax in it traps dust. Never put anything in it.",
          [-2.2, 0.9, 0],
          [canal],
        ),
        part(
          "drum",
          "Eardrum",
          "A thin tight skin, like the skin of a tabla. Sound makes it shake.",
          [-1.6, -1.1, 0],
          [drum],
        ),
        part(
          "hammer",
          "Hammer",
          "The first tiny bone. It is joined to the eardrum and shakes with it.",
          [-1.3, 1.5, 0],
          [hammer],
        ),
        part("anvil", "Anvil", "The second tiny bone. It passes the shaking on.", [-0.1, 2.0, 0], [anvil]),
        part(
          "stirrup",
          "Stirrup",
          "The third tiny bone, the smallest in your body. Its flat foot pushes on the cochlea.",
          [-0.1, 0.45, 0],
          [stirrup],
        ),
        part(
          "cochlea",
          "Cochlea",
          "A snail-shaped tube full of liquid. The shaking makes ripples in the liquid. High sounds shake the wide start, low sounds the tip.",
          [2.2, 1.6, 0],
          cochlea,
          { rank: 1 },
        ),
        part(
          "hair",
          "Hair cells",
          "Tiny cells with hairs on top. The ripples bend the hairs and each cell sends a signal. Loud noise breaks them, and they do not grow back.",
          [1.0, -1.9, 0],
          hairs,
        ),
        part(
          "nerve",
          "Hearing nerve",
          "It carries the signals to the brain, which makes the sound you hear.",
          [3.6, 0.3, 0],
          [nerve],
        ),
      ],
      () => msg,
    );
    boneFit(S);
    natUp(S); // the ear sits in the top part of the picture, clear of the text panel
    refresh();
  },
};
