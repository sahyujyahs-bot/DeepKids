/* 3D scenes about forces, turning, swings and energy (list: app/content/3d_sims/batch03.md, batch04.md and batch07.md),
   one more for each topic. Engine and the way a scene is written: 12-sim-engine.js. The small pieces come from the other
   scene files: text panels (`mechText` in 12-sims-mechanics.js), rods, boxes, the room, the trail and the clock (`mot*` in
   12-sims-motion.js), round bars and the play button (`nrg*` in 12-sims-energy.js), hot and cold colours and a flame
   (`heat*` in 12-sims-heat.js) and the camera (`c2Look` in 12-sims-chem2.js). The helpers `m3*` below are shared by the
   scenes in this file. Sizes are drawn for the screen, and each scene says what is a model. */

// a column standing on a spot whose height can change (a bar of a bar chart): gives set(height) and its colour, `paint`
const m3Column = (T, parent, [x, y, z], [w, d], color) => {
  const m = new T.Mesh(new T.BoxGeometry(w, 1, d), new T.MeshBasicMaterial({ color }));
  parent.add(m);
  return {
    paint: m.material.color,
    set(h, base = y) {
      m.visible = h > 0.005;
      m.scale.y = Math.max(h, 0.005);
      m.position.set(x, base + h / 2, z);
    },
  };
};
// small round dots that can each be moved and coloured: m3Dots(S, how many, radius) gives the InstancedMesh and
// put(i, x, y, z, colour); a dot that is not wanted is put far away with hide(i)
const m3Dots = (S, n, r, color = 0xffffff) => {
  const T = S.T,
    mesh = new T.InstancedMesh(new T.SphereGeometry(r, 8, 6), new T.MeshBasicMaterial({ color }), n),
    m = new T.Matrix4(),
    put = (i, x, y, z, c) => {
      mesh.setMatrixAt(i, m.makeTranslation(x, y, z));
      mesh.instanceMatrix.needsUpdate = true;
      if (c) {
        mesh.setColorAt(i, c);
        mesh.instanceColor.needsUpdate = true;
      }
    };
  mesh.frustumCulled = false;
  S.scene.add(mesh);
  for (let i = 0; i < n; i++) put(i, 0, -99, 0);
  return { mesh, put, hide: (i) => put(i, 0, -99, 0) };
};
// a steel pot or katori, open at the top, standing on y: a round wall and a base
const m3Pot = (T, parent, [x, y, z], r, h, color = 0xc9d2dc) => {
  const mat = simMat(T, color, 0.3, { metalness: 0.7, side: T.DoubleSide }),
    wall = new T.Mesh(new T.CylinderGeometry(r, r * 0.86, h, 28, 1, true), mat),
    base = new T.Mesh(new T.CircleGeometry(r * 0.86, 28), mat);
  wall.position.set(x, y + h / 2, z);
  base.position.set(x, y + 0.01, z);
  base.rotation.x = -Math.PI / 2;
  parent.add(wall, base);
};

/* ---------- Friction: a rope round a post ---------- */

const ROPE_LOAD = 216; // the bottle pulls like this many paper clips (a small bottle of about 200 grams)

SIMS["rope-round-post"] = {
  title: "Wrap the rope: each turn multiplies the grip",
  run(S) {
    const { T, scene } = S,
      R = 0.7, // the rope's distance from the middle of the post
      Y = 3.3, // the height of the post
      PITCH = 0.05, // how far the rope moves along the post for each radian it goes round
      rope = new T.Mesh(new T.BufferGeometry(), simMat(T, 0xf0e2b0, 0.9)),
      bottle = new T.Group(),
      pan = new T.Group(),
      clips = new T.InstancedMesh(
        new T.BoxGeometry(0.17, 0.05, 0.08),
        simMat(T, 0xdfe6ee, 0.3, { metalness: 0.7 }),
        90,
      ),
      m = new T.Matrix4(),
      holdName = S.label("Pan of clips", [0, 0, 0], 0.6),
      loadName = S.label("Bottle", [0, 0, 0], 0.6),
      ropeName = S.label("Rope", [0, 0, 0], 0.6),
      hud = mechText(S, [0, 0, 0], 0.012, 2, true);
    let extra = 1,
      slick = false,
      started = false;
    motRoom(S, 0x1f2f55, 0x6b5a48);
    nrgCyl(T, scene, [R - 0.06, 3.6], simMat(T, 0xa9753f, 0.8), [0, Y, 0], true);
    motBox(T, scene, [0.3, Y + 0.3, 0.2], simMat(T, 0x7b5530, 0.9), [0, Y / 2, -1.7]);
    nrgCyl(T, bottle, [0.3, 0.8], simMat(T, 0x4aa8ff, 0.2, { transparent: true, opacity: 0.75 }), [0, -0.75, 0]);
    nrgCyl(T, bottle, [0.11, 0.3], simMat(T, 0x2f6fb0, 0.4), [0, -0.22, 0]);
    nrgCyl(T, pan, [0.55, 0.06], simMat(T, 0x8a6a3a, 0.8), [0, -0.6, 0]);
    for (const [dx, dz] of [
      [0.45, 0],
      [-0.45, 0],
      [0, 0.45],
      [0, -0.45],
    ])
      pan.add(simRod(T, [0, 0, 0], [dx, -0.6, dz], 0.012, rope.material));
    pan.add(clips);
    scene.add(rope, bottle, pan);
    S.label("Post", [0, Y + 1.1, 0], 0.6);
    S.label("Stand", [1.3, 1.2, -1.7], 0.6);
    c2Look(S, [-5, 3, 7.6], [0, 1.1, 0], 5, 16);
    const draw = () => {
      const turns = 0.5 + extra,
        per = slick ? 2 : 6, // how many times smaller the hold gets with each whole turn
        hold = ROPE_LOAD / per ** turns,
        around = turns * 2 * Math.PI,
        z0 = (-PITCH * around) / 2,
        pts = [
          [-R, 1.5, z0],
          [-R, 2.1, z0],
          [-R, 2.7, z0],
        ],
        shown = Math.min(90, Math.round(hold));
      for (let a = 0; a <= around + 0.001; a += around / Math.ceil(around / 0.35))
        pts.push([-R * Math.cos(a), Y + R * Math.sin(a), z0 + PITCH * a]);
      pts.push([R, 2.9, -z0], [R, 2.5, -z0], [R, 2.1, -z0]);
      simReshape(rope, simPipe(T, pts, 0.035, pts.length * 5));
      bottle.position.set(-R, 1.5, z0);
      pan.position.set(R, 2.1, -z0);
      clips.count = shown;
      for (let i = 0; i < shown; i++) {
        const layer = Math.floor(i / 15),
          k = i % 15;
        clips.setMatrixAt(
          i,
          m.makeTranslation(((k % 5) - 2) * 0.19, -0.54 + layer * 0.06, (Math.floor(k / 5) - 1) * 0.1),
        );
      }
      clips.instanceMatrix.needsUpdate = true;
      const count = hold >= 10 ? Math.round(hold) : +hold.toFixed(1);
      holdName.position.set(R + 1.1, 2.3, -z0);
      loadName.position.set(-R - 1.1, 0.8, z0);
      ropeName.position.set(-R - 1.1, 2.3, z0);
      hud.set([`Bottle pulls like ${ROPE_LOAD} clips`, hold < 1 ? "The empty pan holds it" : `${count} clips hold it`]);
      if (!started) return;
      S.say(
        `The rope goes ${extra ? `${extra} and a half turns` : "half a turn"} round the post. The bottle pulls like ${ROPE_LOAD} clips, but ${hold < 1 ? "the empty pan alone" : `about ${count} clips`} hold it. Each turn: ${per} times less. (A model.)`,
      );
    };
    S.slider("Whole turns added", [0, 3, 1, 1], "", (v) => {
      extra = v;
      draw();
    });
    S.toggle("Slippery rope", false, (on) => {
      slick = on;
      draw();
    });
    started = true;
    draw();
  },
};

/* ---------- Changing motion: tap the ball ---------- */

const TAP_RUB = 0.5; // how fast the floor and the air slow the rolling ball, in metres per second every second

SIMS["tap-the-ball"] = {
  title: "Tap the ball: start, stop, speed up, turn",
  run(S) {
    const { T, scene, camera } = S,
      R = 0.35,
      ball = new T.Mesh(
        new T.SphereGeometry(R, 28, 18),
        new T.MeshStandardMaterial({
          roughness: 0.5,
          map: simSkin(T, 64, 32, (g) => {
            g.fillStyle = "#e0442f";
            g.fillRect(0, 0, 64, 32);
            g.fillStyle = "#ffe27a";
            g.fillRect(0, 0, 16, 32);
            g.fillRect(32, 0, 16, 32);
          }),
        }),
      ),
      tiles = new T.InstancedMesh(new T.BoxGeometry(1, 0.02, 1), simMat(T, 0x39507f, 0.9), 220),
      m = new T.Matrix4(),
      paddle = motBox(T, scene, [0.14, 0.34, 0.5], simMat(T, 0xf2c078, 0.7), [0, 0.3, 0]),
      ballName = S.label("Ball", [0, 0, 0], 0.5),
      tapName = S.label("Tapper", [0, 0, 0], 0.5),
      goName = S.label("Movement", [0, 0, 0], 0.5),
      pathName = S.label("Path", [0, 0, 0], 0.5),
      floorName = S.label("Floor", [0, 0, 0], 0.5),
      going = simArrow(S, 0x7fe0a0, 0.06),
      trail = motTrail(S, 0xffe27a, 500),
      hud = mechText(S, [0, 0, 0], 0.011, 2, true),
      pos = { x: 0, z: 0 },
      v = { x: 2.5, z: 0 },
      axis = new T.Vector3();
    let head = { x: 1, z: 0 }, // the way the ball last moved
      from = { x: 1, z: 0 }, // the way the last tap pushed
      tap = 2,
      rub = true,
      flash = 0,
      moving = true;
    motBox(T, scene, [400, 0.02, 400], simMat(T, 0x2a3c66, 0.9), [0, -0.02, 0]);
    let i = 0;
    for (let a = -10; a < 10; a++)
      for (let b = -5; b < 6; b++) tiles.setMatrixAt(i++, m.makeTranslation(a * 2 + (b & 1), 0, b * 2 + (b & 1)));
    scene.add(ball, tiles);
    c2Look(S, [0, 4.2, 6], [0, -0.6, 0], 4, 16);
    S.orbit.maxPolarAngle = Math.PI * 0.45;
    const speed = () => Math.hypot(v.x, v.z);
    const hit = (kind) => {
      const before = speed();
      if (before > 0.05) head = { x: v.x / before, z: v.z / before };
      from = kind === "behind" ? head : kind === "front" ? { x: -head.x, z: -head.z } : { x: -head.z, z: head.x };
      v.x += from.x * tap;
      v.z += from.z * tap;
      flash = 0.35;
      moving = true;
      const after = speed();
      S.say(
        kind === "side"
          ? "A tap from the side turns the ball: the new path is the old movement and the tap together."
          : kind === "behind"
            ? before < 0.05
              ? "The ball was still. A push is needed to start anything moving."
              : "A tap from behind, the way the ball is going, makes it faster."
            : before < 0.05
              ? "The ball was still, so this tap starts it the other way."
              : after < 0.05
                ? "A tap from the front, as big as the movement, stops the ball."
                : tap > before
                  ? "This tap was bigger than the movement: the ball stopped and came back."
                  : "A tap from the front, against the movement, slows the ball.",
      );
    };
    const step = (dt) => {
      const sp = speed();
      flash = Math.max(0, flash - dt);
      if (sp < 0.0001) return;
      const left = rub ? Math.max(0, sp - TAP_RUB * dt) : sp;
      v.x *= left / sp;
      v.z *= left / sp;
      pos.x += v.x * dt;
      pos.z += v.z * dt;
      ball.rotateOnWorldAxis(axis.set(v.z, 0, -v.x).normalize(), (left * dt) / R);
      if (left === 0 && moving) {
        moving = false;
        S.say("The floor and the air rubbed the ball to a stop. Switch the rubbing off and tap again.");
      }
    };
    const draw = () => {
      const sp = speed(),
        k = 1 - flash / 0.35,
        back = 0.5 + 0.5 * k;
      camera.position.x += pos.x - S.orbit.target.x;
      camera.position.z += pos.z - S.orbit.target.z;
      S.orbit.target.set(pos.x, -0.6, pos.z);
      ball.position.set(pos.x, R, pos.z);
      tiles.position.set(Math.round(pos.x / 2) * 2, 0, Math.round(pos.z / 2) * 2);
      paddle.position.set(pos.x - from.x * (R + back), 0.3, pos.z - from.z * (R + back));
      paddle.rotation.y = -Math.atan2(from.z, from.x);
      paddle.scale.set(1, 0.6 + 0.3 * tap, 0.5 + 0.4 * tap);
      going.set(pos.x, R * 2 + 0.25, pos.z, v.x * 0.45, 0, v.z * 0.45);
      ballName.position.set(pos.x, -0.2, pos.z + 0.3);
      tapName.position.set(paddle.position.x, 1, paddle.position.z);
      goName.visible = sp > 0.3;
      goName.position.set(pos.x + v.x * 0.225, 1.3, pos.z + v.z * 0.225);
      pathName.position.set(pos.x - head.x * 3.2, 0.2, pos.z - head.z * 3.2 + 0.4);
      floorName.position.set(pos.x + 2.6, -0.2, pos.z + 1.0);
      trail.add(pos.x, 0.03, pos.z);
      hud.set([`Speed: ${motNum(sp)} m/s`, rub ? "The floor and air rub" : "No rubbing at all"]);
    };
    S.buttons([
      ["Tap from behind", () => hit("behind")],
      ["Tap in front", () => hit("front")],
      ["Tap the side", () => hit("side")],
    ]);
    S.slider("Size of the tap", [1, 3, 2, 1], "", (val) => (tap = val));
    S.toggle("Floor and air rub", true, (on) => {
      rub = on;
      moving = true;
      if (!on)
        S.say("No rubbing (no real floor is like this): the ball keeps its speed, in a straight line, until pushed.");
    });
    S.say("The ball rolls right; the green arrow shows its movement. The floor and air rub it slower. Try a tap!");
    motClock(S, step, draw);
  },
};

/* ---------- Simple machines: count the ropes ---------- */

const PULLEY_LOAD = 12; // the bucket of water, in kilograms

SIMS["count-the-ropes"] = {
  title: "Pulleys: count the ropes that hold the bucket",
  run(S) {
    const { T, scene } = S,
      TOP = 5, // the height of the beam
      GAP = 0.5, // the space between one rope and the next
      ropeMat = simMat(T, 0xf0e2b0, 0.9),
      wheelMat = simMat(T, 0x8a94a6, 0.4, { metalness: 0.5 }),
      ropes = Array.from({ length: 5 }, () => motRod(S, 0.03, ropeMat)),
      upper = Array.from({ length: 3 }, () => nrgCyl(T, scene, [GAP / 2, 0.12], wheelMat, [0, 0, 0], true)),
      lower = Array.from({ length: 2 }, () => nrgCyl(T, scene, [GAP / 2, 0.12], wheelMat, [0, 0, 0], true)),
      bucket = new T.Group(),
      hand = new T.Mesh(new T.SphereGeometry(0.16, 16, 12), simMat(T, 0xc98b5a, 0.8)),
      tape = nrgCyl(T, scene, [0.05, 0.14], new T.MeshBasicMaterial({ color: 0xff5a3a }), [0, 0, 0]),
      pull = simArrow(S, 0xffb347, 0.07),
      weight = simArrow(S, 0xff5a3a, 0.07),
      hud = mechText(S, [0, 0, 0], 0.012, 3, true),
      handName = S.label("Your hand", [0, 0, 0], 0.5),
      pullName = S.label("Your pull", [0, 0, 0], 0.5),
      tapeName = S.label("Red tape", [0, 0, 0], 0.5),
      ropeName = S.label("Rope", [0, 0, 0], 0.5),
      wheelName = S.label("Wheel", [0, 0, 0], 0.5),
      bucketName = S.label("Bucket", [0, 0, 0], 0.5),
      weightName = S.label("Weight", [0, 0, 0], 0.5);
    let n = 2,
      lift = 0.3,
      started = false;
    motRoom(S, 0x1f2f55, 0x5d6b4a);
    motBox(T, scene, [5, 0.25, 0.5], simMat(T, 0x7b5530, 0.9), [0.3, TOP + 0.12, 0]);
    for (const x of [-2.1, 2.7]) motBox(T, scene, [0.25, TOP, 0.4], simMat(T, 0x7b5530, 0.9), [x, TOP / 2, 0]);
    m3Pot(T, bucket, [0, -0.9, 0], 0.42, 0.7, 0xb9c2cc);
    nrgCyl(T, bucket, [0.37, 0.5], simMat(T, 0x4aa8ff, 0.3), [0, -0.6, 0]);
    bucket.add(
      simRod(T, [-0.4, -0.25, 0], [0, 0, 0], 0.02, ropeMat),
      simRod(T, [0.4, -0.25, 0], [0, 0, 0], 0.02, ropeMat),
    );
    scene.add(bucket, hand);
    S.label("Beam", [1.6, TOP + 0.12, 0.3], 0.5);
    S.label("Post", [-2.5, 3.3, 0.3], 0.5);
    c2Look(S, [0.4, 2.2, 10.5], [0.4, 1.5, 0], 6, 18);
    const draw = () => {
      const xs = Array.from({ length: n }, (_, i) => (i - (n - 1) / 2) * GAP),
        xHand = xs[n - 1] + GAP,
        yBlock = 1.9 + lift, // where the ropes meet the bucket's block
        yUp = TOP - 0.45,
        yHand = 3.9 - n * lift * 0.5;
      // rope i (counted from the left) hangs between the two blocks; the last one goes over the top wheel to the hand
      ropes.forEach((r, i) => {
        if (i < n) r.set(xs[i], yBlock, xs[i], i === 0 && n % 2 === 0 ? TOP : yUp, 0);
        else if (i === n) r.set(xHand, yHand, xHand, yUp, 0);
        else r.set(0, -5, 0, -5.01, 0);
      });
      // wheels on the beam join rope n-1 to the hand's rope, then n-2 to n-3…; wheels on the bucket join n-1 to n-2, n-3 to n-4…
      upper.forEach((w, k) => {
        const right = n - 2 * k; // the slot of the rope on the wheel's right (slot n is the hand's rope)
        w.visible = right >= 1;
        w.position.set(xs[0] + (right - 0.5) * GAP, yUp, 0);
      });
      lower.forEach((w, k) => {
        const right = n - 1 - 2 * k;
        w.visible = right >= 1;
        w.position.set(xs[0] + (right - 0.5) * GAP, yBlock, 0);
      });
      bucket.position.set(0, yBlock - (n > 1 ? 0.25 : 0), 0);
      hand.position.set(xHand, yHand, 0);
      tape.position.set(xHand, yHand + 0.5, 0);
      handName.position.set(xHand + 1.0, yHand + 0.05, 0);
      tapeName.position.set(xHand + 1.0, yHand + 0.65, 0);
      pullName.position.set(xHand + 1.1, yHand - 0.8 / n - 0.5, 0);
      ropeName.position.set(xs[0] - 0.8, yBlock + 0.5, 0);
      wheelName.position.set(xs[0] - 0.9, yUp - 0.55, 0);
      bucketName.position.set(0, yBlock - 1.5, 0);
      weightName.position.set(-1.5, yBlock - 1.7, 0);
      pull.set(xHand + 0.35, yHand, 0, 0, -1.6 / n, 0);
      weight.set(-0.75, yBlock - 0.6, 0, 0, -1.6, 0);
      hud.set([
        `Bucket: ${PULLEY_LOAD} kg, held by ${n} rope${n > 1 ? "s" : ""}`,
        `Pull: like lifting ${+(PULLEY_LOAD / n).toFixed(1)} kg`,
        `Bucket up ${motNum(lift)} m, rope pulled ${motNum(lift * n)} m`,
      ]);
      if (!started) return;
      S.say(
        n === 1
          ? "One rope holds the bucket, so you pull its whole weight. The wheel only turns your pull around."
          : `Count the ropes holding the bucket: ${n}. They share the weight, so your pull is ${n} times smaller, but you pull ${n} times more rope. (Real wheels rub a little.)`,
      );
    };
    S.slider("Ropes holding the bucket", [1, 4, 2, 1], "", (v) => {
      n = v;
      draw();
    });
    S.slider("Lift the bucket", [0, 1, 0.3, 0.05], " m", (v) => {
      lift = v;
      draw();
    });
    started = true;
    draw();
  },
};

/* ---------- Balanced forces: the bullock cart ---------- */

const CART_KG = 500; // the loaded cart
const CART_GRIP = 200; // the ground's hold on a still cart, and its drag on a moving one, in newtons
const CART_DRAG = 80; // extra drag for each metre per second (a simple model of soft ground and air)

// a bullock made of simple shapes, facing right, feet on y = 0: { g, legs }
const m3Bullock = (T) => {
  const g = new T.Group(),
    hide = simMat(T, 0xe9e4da, 0.9),
    dark = simMat(T, 0x3a2f28, 0.8),
    legs = [
      [0.55, 0.22],
      [0.55, -0.22],
      [-0.55, 0.22],
      [-0.55, -0.22],
    ].map(([x, z]) => {
      const hip = new T.Group();
      hip.position.set(x, 0.85, z);
      motBox(T, hip, [0.16, 0.85, 0.16], hide, [0, -0.42, 0]);
      g.add(hip);
      return hip;
    });
  motBox(T, g, [1.6, 0.75, 0.7], hide, [0, 1.15, 0]);
  motBox(T, g, [0.5, 0.45, 0.42], hide, [1.02, 1.5, 0]);
  motBox(T, g, [0.2, 0.2, 0.3], dark, [1.3, 1.42, 0]);
  const hump = new T.Mesh(new T.SphereGeometry(0.28, 14, 10), hide);
  hump.position.set(0.45, 1.6, 0);
  g.add(hump);
  for (const z of [-0.17, 0.17]) {
    const horn = new T.Mesh(new T.ConeGeometry(0.05, 0.32, 8), dark);
    horn.position.set(0.95, 1.86, z);
    horn.rotation.x = z * 2;
    g.add(horn);
  }
  g.add(simRod(T, [-0.8, 1.4, 0], [-0.95, 0.7, 0], 0.03, dark));
  return { g, legs };
};

SIMS["bullock-cart-pull"] = {
  title: "The bullock cart: balanced, yet moving",
  run(S) {
    const { T, scene } = S,
      N = 0.005, // drawn units for each newton
      wood = simMat(T, 0x8a5a2b, 0.85),
      ox = m3Bullock(T),
      wheels = [-0.85, 0.85].map((z) => {
        const w = new T.Group();
        w.add(new T.Mesh(new T.TorusGeometry(0.62, 0.07, 8, 28), wood));
        motBox(T, w, [1.2, 0.07, 0.05], wood, [0, 0, 0]);
        motBox(T, w, [0.07, 1.2, 0.05], wood, [0, 0, 0]);
        w.position.set(-2.1, 0.69, z);
        scene.add(w);
        return w;
      }),
      trees = Array.from({ length: 8 }, () => {
        const t = new T.Group();
        nrgCyl(T, t, [0.1, 1.2], simMat(T, 0x6b4a2a, 0.9), [0, 0.6, 0]);
        const top = new T.Mesh(new T.SphereGeometry(0.6, 12, 10), simMat(T, 0x3f8f4a, 0.9));
        top.position.y = 1.6;
        t.add(top);
        scene.add(t);
        return t;
      }),
      pullArrow = simArrow(S, 0xffb347, 0.08),
      dragArrow = simArrow(S, 0xff5a3a, 0.08),
      netArrow = simArrow(S, 0xffffff, 0.08),
      netName = S.label("Left over", [0, 0, 0], 0.5),
      treeName = S.label("Trees", [0, 2.9, -3.6], 0.55),
      hud = mechText(S, [0, 0, 0], 0.012, 3, true);
    let pull = 320,
      v = 0,
      gone = 0,
      state = "";
    motRoom(S, 0x7fb6e6, 0xb89a6a);
    ox.g.position.x = 1.2;
    scene.add(ox.g);
    motBox(T, scene, [2.4, 0.14, 1.4], wood, [-2.1, 1.0, 0]);
    for (const z of [-0.66, 0.66]) motBox(T, scene, [2.4, 0.45, 0.06], wood, [-2.1, 1.3, z]);
    for (const [x, z] of [
      [-2.6, 0.2],
      [-1.8, -0.2],
      [-2.2, 0.05],
    ])
      motBox(T, scene, [0.75, 0.42, 0.55], simMat(T, 0xd9c79a, 0.95), [x, x === -2.2 ? 1.7 : 1.28, z]);
    scene.add(simRod(T, [-0.9, 1.05, 0], [1.75, 1.6, 0], 0.045, wood));
    S.label("Pull", [3.2, 2.45, 0.6], 0.5);
    S.label("Drag", [-3.6, 0.85, 1.2], 0.5);
    S.label("Bullock", [1.4, 2.5, 0], 0.5);
    S.label("Cart", [-2.1, 2.65, 0], 0.5);
    S.label("Sacks", [-2.1, 2.05, 0.9], 0.5);
    S.label("Wheel", [-2.1, 0.1, 1.5], 0.5);
    S.label("Pole", [-0.2, 1.1, 0.9], 0.5);
    S.label("Ground", [3.4, 0.05, 1.5], 0.5);
    c2Look(S, [0.3, 2.6, 9.6], [0, 0.6, 0], 6, 16);
    S.orbit.maxPolarAngle = Math.PI * 0.48;
    // the drag of the ground and air: it matches the pull while the cart stands still, up to the ground's hold
    const drag = () => (v > 0 ? CART_GRIP + CART_DRAG * v : Math.min(pull, CART_GRIP));
    const tell = () => {
      const net = pull - drag(),
        now = v === 0 && net <= 0 ? "still" : Math.abs(net) < 6 ? "steady" : net > 0 ? "faster" : "slower";
      if (now === state) return;
      state = now;
      S.say(
        now === "still"
          ? "The ground holds back exactly as hard as the bullock pulls, so the cart stays still. Pull harder!"
          : now === "faster"
            ? "The pull is bigger than the drag. The white arrow is what is left over: it speeds the cart up."
            : now === "slower"
              ? "The drag is bigger than the pull, so the cart slows down, but not at once."
              : "Pull and drag are equal: nothing is left over. Balanced, yet the cart keeps moving at a steady speed. (A simple model.)",
      );
    };
    const step = (dt) => {
      v = Math.max(0, v + ((pull - drag()) / CART_KG) * dt);
      if (v === 0 && pull > CART_GRIP) v = 0.001;
      gone += v * dt;
    };
    const draw = () => {
      const d = drag(),
        net = pull - d,
        walk = Math.sin(gone * 3.2) * 0.45;
      ox.legs.forEach((leg, i) => (leg.rotation.z = i % 3 ? -walk : walk));
      wheels.forEach((w) => (w.rotation.z = -gone / 0.69));
      trees.forEach((t, i) => t.position.set(((((i * 5 - gone) % 40) + 40) % 40) - 20, 0, -3.2 - (i % 2)));
      const near = trees.reduce((a, t) => (Math.abs(t.position.x) < Math.abs(a.position.x) ? t : a));
      treeName.position.x = near.position.x;
      treeName.position.z = near.position.z;
      pullArrow.set(2.4, 1.9, 0.6, pull * N, 0, 0);
      dragArrow.set(-3, 0.35, 1.2, -d * N, 0, 0);
      netArrow.set(-0.6, 3, 0, net * N, 0, 0);
      netName.visible = Math.abs(net) * N > 0.06;
      netName.position.set(-0.6 + (net * N) / 2, 3.45, 0);
      hud.set([
        `Pull ${Math.round(pull)} N, drag ${Math.round(d)} N`,
        `Left over: ${Math.round(net)} N`,
        `Speed: ${motNum(v)} m/s`,
      ]);
      tell();
    };
    S.slider("The bullock's pull", [0, 600, 320, 20], " N", (val) => (pull = val));
    motClock(S, step, draw);
  },
};

/* ---------- Direction and size of forces: the sagging line ---------- */

SIMS["sagging-line"] = {
  title: "The washing line: flatter pulls harder",
  run(S) {
    const { T, scene } = S,
      HALF = 3, // half the distance between the poles, in metres
      TOP = 3.8,
      N = 0.012, // drawn units for each newton
      LONGEST = 2.9, // arrows longer than this are cut short, and the panel says so
      lineMat = simMat(T, 0xf0e2b0, 0.9),
      sides = [motRod(S, 0.03, lineMat), motRod(S, 0.03, lineMat)],
      bag = new T.Mesh(new T.SphereGeometry(0.4, 18, 14), simMat(T, 0x4aa8ff, 0.9)),
      hang = motRod(S, 0.02, lineMat),
      pulls = [simArrow(S, 0xffb347, 0.07), simArrow(S, 0xffb347, 0.07)],
      weight = simArrow(S, 0xff5a3a, 0.07),
      up = simArrow(S, 0xffffff, 0.04),
      upName = S.label("Both together", [0, 0, 0], 0.45),
      lineName = S.label("Line", [0, 0, 0], 0.45),
      pullName = S.label("Line's pull", [0, 0, 0], 0.45),
      weightName = S.label("Weight", [0, 0, 0], 0.45),
      bagName = S.label("Wet clothes", [0, 0, 0], 0.45),
      hud = mechText(S, [0, 0, 0], 0.012, 3, true);
    let sag = 0.6,
      kg = 3,
      started = false;
    motRoom(S, 0x7fb6e6, 0x7a9a5a);
    for (const x of [-HALF, HALF]) nrgCyl(T, scene, [0.09, TOP], simMat(T, 0x7b5530, 0.9), [x, TOP / 2, 0]);
    scene.add(bag);
    S.label("Pole", [-HALF - 0.9, TOP - 0.4, 0], 0.45);
    c2Look(S, [0, 2.4, 9.8], [0, 1.7, 0], 6, 16);
    const draw = () => {
      const y = TOP - sag,
        len = Math.hypot(HALF, sag),
        w = kg * 10, // a kilogram weighs about 10 newtons
        t = (w * len) / (2 * sag), // each side's pull: the two upward parts together carry the weight
        shown = Math.min(t * N, LONGEST);
      sides[0].set(-HALF, TOP, 0, y, 0);
      sides[1].set(0, y, HALF, TOP, 0);
      hang.set(0, y, 0, y - 0.5, 0);
      bag.position.set(0, y - 0.85, 0);
      bag.scale.setScalar(0.7 + kg * 0.1);
      pulls.forEach((a, i) => a.set(0, y, 0.25, ((i ? 1 : -1) * HALF * shown) / len, (sag * shown) / len, 0));
      weight.set(0, y, 0.25, 0, -w * N, 0);
      up.set(0.18, y, 0.25, 0, w * N, 0);
      upName.position.set(0.18, y + w * N + 0.5, 0.25);
      lineName.position.set(-2.3, y + sag * 0.23 - 0.5, 0.25);
      pullName.position.set(2, y + sag * 0.67 - 0.6, 0.25);
      weightName.position.set(-1.1, y - 0.5, 0.25);
      bagName.position.set(1.5, y - 1.2, 0.25);
      hud.set([
        `Wet clothes: ${kg} kg, about ${w} N`,
        `Each side pulls: ${Math.round(t)} N`,
        t * N > LONGEST ? "(orange arrows cut short)" : `The line dips ${motNum(sag, 2)} m`,
      ]);
      if (!started) return;
      S.say(
        `The clothes pull down ${w} N, so each side must pull ${Math.round(t)} N: only its small upward part helps. ${t > w ? "That is more than the weight! " : ""}Flatter line, harder pull; never perfectly flat.`,
      );
    };
    S.slider("How far the line dips", [0.1, 2, 0.6, 0.05], " m", (v) => {
      sag = v;
      draw();
    });
    S.slider("Wet clothes", [1, 6, 3, 0.5], " kg", (v) => {
      kg = v;
      draw();
    });
    started = true;
    draw();
  },
};

/* ---------- Spinning: the rolling race ---------- */

const ROLL_LEN = 2; // the slope, in metres
// how fast a thing that rolls without slipping gains speed down a slope: `rim` is the share of its weight that acts as if
// it were at the rim (1 for a thin ring, a half for a solid disc)
const rollGain = (deg, rim) => (MECH_G * Math.sin((deg * Math.PI) / 180)) / (1 + rim);

SIMS["ring-disc-race"] = {
  title: "Rolling race: a bangle against a carrom striker",
  run(S) {
    const { T, scene } = S,
      SC = 3, // drawn units for each metre
      X0 = -2.9,
      board = motBox(T, scene, [ROLL_LEN * SC + 0.8, 0.1, 1.9], simMat(T, 0xb98a55, 0.8), [0, 0, 0]),
      prop = motBox(T, scene, [0.2, 1, 1.9], simMat(T, 0x7b5530, 0.9), [X0 - 0.2, 0, 0]),
      racers = [
        { name: "Striker (solid)", rim: 0.5, r: 0.3, z: 0.6, g: new T.Group() },
        { name: "Bangle (ring)", rim: 1, r: 0.3, z: -0.6, g: new T.Group() },
      ],
      bangle = new T.Mesh(new T.TorusGeometry(0.27, 0.035, 10, 36), simMat(T, 0xe0442f, 0.3, { metalness: 0.4 })),
      hud = mechText(S, [0, 0, 0], 0.012, 2, true);
    let deg = 10,
      t = 0,
      heavy = false,
      started = false;
    motRoom(S, 0x1f2f55, 0x5a6a7a);
    nrgCyl(T, racers[0].g, [0.3, 0.12], simMat(T, 0xf4ecd8, 0.5), [0, 0, 0], true);
    motBox(T, racers[0].g, [0.5, 0.07, 0.13], simMat(T, 0x2f7fbf, 0.6), [0, 0, 0]);
    racers[1].g.add(bangle);
    const bead = new T.Mesh(new T.SphereGeometry(0.07, 10, 8), simMat(T, 0xffe27a, 0.4));
    bead.position.x = 0.27;
    racers[1].g.add(bead);
    racers.forEach((r) => {
      scene.add(r.g);
      r.label = S.label(r.name, [0, 0, 0], 0.5);
    });
    const rampName = S.label("Ramp", [0, 0, 1.1], 0.5),
      standName = S.label("Stand", [0, 0, 1.1], 0.5),
      beadName = S.label("Bead", [0, 0, 0.5], 0.45);
    c2Look(S, [3, 4.4, 8.6], [-0.3, 0.6, 0], 5, 16);
    const timeOf = (r) => Math.sqrt((2 * ROLL_LEN) / rollGain(deg, r.rim));
    const tell = () =>
      S.say(
        `The solid striker wins on every slope. The bangle's weight is all at its rim, so more goes into turning, less into moving along. ${heavy ? "Heavier changes nothing: only where the weight sits matters. " : ""}(No slipping.)`,
      );
    const draw = () => {
      const a = (deg * Math.PI) / 180,
        cos = Math.cos(a),
        sin = Math.sin(a),
        y0 = 0.3 + ROLL_LEN * SC * sin;
      board.position.set(
        X0 + cos * (ROLL_LEN * SC * 0.5 + 0.1) - sin * 0.05,
        y0 - sin * (ROLL_LEN * SC * 0.5 + 0.1) - cos * 0.05,
        0,
      );
      board.rotation.z = -a;
      prop.scale.y = y0 + 0.2;
      prop.position.y = (y0 + 0.2) / 2 - 0.15;
      racers.forEach((r) => {
        const s = Math.min(ROLL_LEN, 0.5 * rollGain(deg, r.rim) * t * t) * SC;
        r.g.position.set(X0 + cos * s + sin * r.r, y0 - sin * s + cos * r.r, r.z);
        r.g.rotation.z = -s / r.r;
        r.label.position.set(r.g.position.x, r.g.position.y + (r.z < 0 ? 0.85 : -0.95), r.z);
      });
      const rim = racers[1].g;
      beadName.position.set(
        rim.position.x + 0.27 * Math.cos(rim.rotation.z),
        rim.position.y + 0.27 * Math.sin(rim.rotation.z) + 0.4,
        0.5,
      );
      rampName.position.set(board.position.x + 2.2 * cos, board.position.y - 2.2 * sin + 0.7, 1.1);
      standName.position.set(prop.position.x - 0.1, prop.position.y, 1.1);
      hud.set(racers.map((r) => `${r.name}: ${t >= timeOf(r) ? `${motNum(timeOf(r), 2)} s` : "rolling…"}`));
    };
    S.slider("Slope", [5, 30, 10, 1], "°", (v) => {
      deg = v;
      t = 0;
      if (started) tell();
      draw();
    });
    S.buttons([["Let go again", () => (t = 0)]]);
    S.toggle("Heavier bangle", false, (on) => {
      heavy = on;
      bangle.scale.setScalar(1);
      simReshape(bangle, new T.TorusGeometry(on ? 0.24 : 0.27, on ? 0.065 : 0.035, 10, 36));
      t = 0;
      if (started) tell();
    });
    started = true;
    tell();
    motClock(
      S,
      (dt) => (t = Math.min(t + dt, 6)),
      () => {
        if (t >= 6 && !S.calm) t = 0;
        draw();
      },
    );
  },
};

/* ---------- Swings and pendulums: push at the right time ---------- */

const SWING_LEN = 2.5; // the ropes of the swing, in metres
const SWING_PUSH = 0.3; // the speed each small push adds, in radians per second
const SWING_AIR = 0.1; // how fast the air and the hooks take the swinging away

SIMS["push-the-swing"] = {
  title: "Push the swing at the right time",
  run(S) {
    const { T, scene } = S,
      TOP = 4.6,
      LEN = 3.2, // the ropes as drawn
      own = 2 * Math.PI * Math.sqrt(SWING_LEN / MECH_G), // the swing's own beat for small swings, in seconds
      wood = simMat(T, 0x8a5a2b, 0.85),
      swing = new T.Group(),
      hand = motBox(T, scene, [0.16, 0.5, 0.6], simMat(T, 0xffb347, 0.7), [0, 0, 0]),
      push = simArrow(S, 0xffb347, 0.07),
      names = ["Seat", "Bundle", "Rope", "Hand", "Push"].map((t) => S.label(t, [0, 0, 0], 0.5)),
      hud = mechText(S, [0, 0, 0], 0.012, 3, true);
    let every = 3.2,
      th = 0,
      w = 0,
      clock = 0,
      flash = 0,
      peak = 0,
      reach = 0;
    motRoom(S, 0x7fb6e6, 0x7a9a5a);
    motBox(T, scene, [0.3, 0.3, 3.4], wood, [0, TOP + 0.1, 0]);
    for (const z of [-1.6, 1.6])
      for (const x of [-1.5, 1.5]) scene.add(simRod(T, [x, 0, z], [0, TOP + 0.1, z], 0.09, wood));
    for (const z of [-0.55, 0.55]) swing.add(simRod(T, [0, 0, z], [0, -LEN, z], 0.03, simMat(T, 0xf0e2b0, 0.9)));
    motBox(T, swing, [0.7, 0.1, 1.4], simMat(T, 0xb98a55, 0.8), [0, -LEN, 0]);
    const bundle = new T.Mesh(new T.SphereGeometry(0.36, 16, 12), simMat(T, 0xe0442f, 0.9));
    bundle.position.set(0, -LEN + 0.38, 0);
    swing.add(bundle);
    swing.position.y = TOP;
    scene.add(swing);
    S.label("Frame", [1.9, TOP + 0.6, 1.6], 0.5);
    c2Look(S, [1.5, 2.2, 8.4], [0, 1.4, 0], 6, 18);
    const tell = () => {
      const ratio = every / own;
      S.say(
        Math.abs(ratio - 1) < 0.07
          ? `The swing's own beat is about ${motNum(own)} s, and each push comes just as it is ready. The pushes add up: the swing goes high. This is resonance.`
          : Math.abs(ratio - 2) < 0.1
            ? "A push at every second swing is still in step with the swing's own beat, so pushes add up, only slower."
            : `The pushes miss the swing's own beat of about ${motNum(own)} s. Some help, some push against it, so the swing stays small.`,
      );
    };
    const step = (dt) => {
      clock += dt;
      flash = Math.max(0, flash - dt);
      if (clock >= every) {
        clock -= every;
        w += SWING_PUSH; // the push always comes from the left, on the clock, whether the swing is ready or not
        flash = 0.4;
      }
      const before = th;
      w += (-(MECH_G / SWING_LEN) * Math.sin(th) - SWING_AIR * w) * dt;
      th += w * dt;
      peak = Math.max(peak, Math.abs(th));
      if (before * th < 0) {
        reach = peak;
        peak = 0;
      }
    };
    const draw = () => {
      const k = flash / 0.4,
        x = -0.75 - (1 - k) * 0.7;
      swing.rotation.z = th;
      const sx = Math.sin(th) * LEN,
        sy = TOP - Math.cos(th) * LEN;
      names[0].position.set(sx + 1.3, sy - 0.1, 0);
      names[1].position.set(sx + 1.3, sy + 0.6, 0);
      names[2].position.set(sx / 2 + 0.8, (sy + TOP) / 2, 0.55);
      names[3].position.set(x - 0.3, TOP - LEN + 0.95, 0);
      names[4].visible = k > 0;
      names[4].position.set(x - 0.6, TOP - LEN - 0.2, 0.9);
      hand.position.set(x, TOP - LEN + 0.35, 0);
      push.set(x - 0.9, TOP - LEN + 0.35, 0.9, k > 0 ? 0.8 : 0, 0, 0);
      hud.set([
        `Swing's own beat: ${motNum(own)} s`,
        `A push every ${motNum(every)} s`,
        `The swing reaches ${Math.round((reach * 180) / Math.PI)}°`,
      ]);
    };
    S.slider("A push every", [1.5, 6.4, 3.2, 0.1], " s", (v) => {
      every = v;
      clock = 0;
      tell();
    });
    S.buttons([["Stop the swing", () => (th = w = peak = reach = clock = 0)]]);
    motClock(S, step, draw);
  },
};

/* ---------- Heat: a sweater makes no warmth ---------- */

const SWEATER_ROOM = 32; // a warm day, in °C
const SWEATER_MELTS = 24; // coconut oil melts at about this temperature
// a katori after `min` minutes in the room: its temperature and how much of its oil has melted (0 to 1). `slow` is how many
// minutes the katori's wrapping holds the heat back (a model: real times depend on the katori, the oil and the sweater)
const sweaterAfter = (min, slow, hot) => {
  if (hot) return { temp: SWEATER_ROOM + 38 * Math.exp(-min / (slow * 2.5)), melt: 1 };
  let heat = 0; // heat taken in so far: 16 warms the hard oil to its melting point, 40 more melts it, the rest warms the liquid
  const tempAt = (h) => (h < 16 ? 8 + h : h < 56 ? SWEATER_MELTS : SWEATER_MELTS + (h - 56));
  for (let t = 0; t < min; t += 0.25) heat += ((SWEATER_ROOM - tempAt(heat)) / slow) * 0.25;
  return { temp: tempAt(heat), melt: simClamp((heat - 16) / 40) };
};

SIMS["sweater-katori"] = {
  title: "A sweater makes no warmth",
  run(S) {
    const { T, scene } = S,
      bowls = [
        { x: -1.7, slow: 6, name: "Bare" },
        { x: 1.7, slow: 20, name: "In a sweater" },
      ].map((b) => {
        m3Pot(T, scene, [b.x, 0, 0], 0.8, 0.55);
        S.label(b.name, [b.x - 0.1, 1.45, 0], 0.55);
        return {
          ...b,
          what: S.label("Oil", [b.x, 0.5, 0.8], 0.45),
          hotName: S.label("Warmth", [b.x + 1.05, 1, -0.5], 0.45),
          heatName: S.label("Heat", [b.x - 1.0, 0.95, 0.3], 0.5),
          hard: nrgCyl(T, scene, [0.66, 0.3], simMat(T, 0xffffff, 0.6), [b.x, 0.2, 0]),
          pool: nrgCyl(T, scene, [0.68, 0.1], simMat(T, 0xf2dc8a, 0.2), [b.x, 0.08, 0]),
          bar: m3Column(T, scene, [b.x + 1.05, 0, -0.5], [0.3, 0.3], 0xffffff),
          flow: simArrow(S, 0xffb347, b.slow > 10 ? 0.04 : 0.09),
        };
      }),
      wool = new T.Mesh(
        new T.CylinderGeometry(1.02, 1.02, 0.95, 28, 1, true, Math.PI / 3, (Math.PI * 4) / 3),
        simMat(T, 0xc2453a, 1, { side: T.DoubleSide }),
      ),
      hud = mechText(S, [0, 0, 0], 0.012, 3, true);
    let min = 15,
      hot = false,
      started = false;
    motRoom(S, 0x24365e, 0x8a6a48);
    wool.position.set(1.7, 0.47, 0);
    scene.add(wool);
    S.label("Sweater", [2.3, -0.05, 0.9], 0.45);
    c2Look(S, [0, 2.7, 6.6], [0, 0.3, 0], 4, 14);
    S.orbit.maxPolarAngle = Math.PI * 0.47;
    const draw = () => {
      const lines = bowls.map((b) => {
        const { temp, melt } = sweaterAfter(min, b.slow, hot),
          flow = (Math.abs(SWEATER_ROOM - temp) / b.slow) * (hot ? 0.16 : 0.42);
        b.what.userData.set(hot ? "Hot dal" : "Coconut oil");
        b.hard.visible = !hot && melt < 0.98;
        b.hard.scale.set(1 - melt * 0.75, 1 - melt * 0.6, 1 - melt * 0.75);
        b.pool.visible = hot || melt > 0.01;
        b.pool.scale.y = hot ? 3.4 : 0.5 + melt * 3;
        b.pool.position.y = 0.03 + b.pool.scale.y * 0.05;
        b.pool.material.color.set(hot ? 0xe8b83a : 0xf2dc8a);
        b.bar.set(0.15 + (temp / 70) * 1.5);
        b.hotName.position.y = 0.15 + (temp / 70) * 1.5 + 0.35;
        heatColor(b.bar.paint, temp, 5, 70);
        // heat flows in to a cold katori and out of a hot one
        if (hot) b.flow.set(b.x - 1.1, 0.5, 0.3, -flow, 0, 0);
        else b.flow.set(b.x - 1.1 - flow, 0.5, 0.3, flow, 0, 0);
        return `${b.name}: ${
          hot
            ? temp > 55
              ? "still hot"
              : temp > 40
                ? "warm"
                : temp > 34
                  ? "just warm"
                  : "like the room"
            : melt <= 0
              ? "cold and hard"
              : melt >= 1
                ? "all melted"
                : `${Math.round(melt * 100)}% melted`
        }`;
      });
      hud.set([`After ${min} minutes`, ...lines]);
      if (!started) return;
      S.say(
        hot
          ? "Hot dal in a warm room. Heat flows out (arrows). The sweater slows it, so its dal stays hot longer. It makes no warmth. (Times: a model.)"
          : "Cold, hard coconut oil in a warm room. Heat flows in (arrows). The sweater only slows it, so its oil stays hard longer. (Times: a model.)",
      );
    };
    S.slider("Minutes in the room", [0, 120, 15, 1], "", (v) => {
      min = v;
      draw();
    });
    S.toggle("Hot dal instead", false, (on) => {
      hot = on;
      draw();
    });
    started = true;
    draw();
  },
};

/* ---------- Energy sources: a gobar gas plant ---------- */

// how hard the microbes work at a temperature of the pit (0 to 1): slowly in the cold, fastest near body warmth
const gobarPace = (temp) => 0.08 + 0.92 * simClamp((temp - 10) / 25);

SIMS["gobar-gas-plant"] = {
  title: "A gobar gas plant: microbes make cooking gas",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(11),
      steel = simMat(T, 0x9aa4b2, 0.35, { metalness: 0.6, side: T.DoubleSide }),
      drum = new T.Group(),
      gas = new T.Mesh(
        new T.PlaneGeometry(2.3, 1),
        new T.MeshBasicMaterial({ color: 0xffe27a, transparent: true, opacity: 0.45 }),
      ),
      hose = motRod(S, 0.04, simMat(T, 0x2a2a2a, 0.6)),
      flame = heatFlame(T, 3.7, 0.92),
      heap = new T.Mesh(new T.SphereGeometry(0.5, 14, 8), simMat(T, 0x5a4326, 1)),
      bubbles = m3Dots(S, 26, 0.06, 0xf4e9b0),
      seeds = Array.from({ length: 26 }, () => [rnd() * 2.2 - 1.1, rnd(), 0.5 + rnd()]),
      hud = mechText(S, [0, 0, 0], 0.012, 2, true);
    let warm = 30,
      food = 1,
      store = 0.35,
      cooking = true,
      fed = 0,
      clock = 0,
      told = "";
    // the ground, cut away at the front so the pit can be seen: sky, soil, grass on top
    scene.add(simAt(new T.Mesh(new T.PlaneGeometry(80, 40), new T.MeshBasicMaterial({ color: 0x7fb6e6 })), 0, 20, -9));
    motBox(T, scene, [80, 5, 8], simMat(T, 0x6b4a2a, 1), [0, -2.5, -5.6]);
    motBox(T, scene, [80, 0.06, 8], simMat(T, 0x7a9a5a, 1), [0, 0, -5.6]);
    for (const x of [-3.4, 4.1]) {
      motBox(T, scene, [x < 0 ? 3.7 : 5.1, 5, 1.45], simMat(T, 0x6b4a2a, 1), [x, -2.5, -0.875]);
      motBox(T, scene, [x < 0 ? 3.7 : 5.1, 0.06, 1.45], simMat(T, 0x7a9a5a, 1), [x, 0, -0.875]);
    }
    const wall = new T.Mesh(
      new T.CylinderGeometry(1.55, 1.55, 3, 28, 1, true, Math.PI / 2, Math.PI),
      simMat(T, 0xb5593a, 0.9, { side: T.DoubleSide }),
    );
    wall.position.y = -1.5;
    scene.add(wall, simAt(new T.Mesh(new T.PlaneGeometry(3, 2.3), simMat(T, 0x6e5a2e, 1)), 0, -1.85, -0.02));
    drum.add(
      new T.Mesh(new T.CylinderGeometry(1.25, 1.25, 1.6, 28, 1, true, Math.PI / 2, Math.PI), steel),
      simAt(new T.Mesh(new T.CircleGeometry(1.25, 28, 0, Math.PI), steel), 0, 0.8, 0),
    );
    drum.children[1].rotation.x = -Math.PI / 2;
    scene.add(drum, gas, flame, heap);
    flame.position.z = -0.7;
    // dung and water go in on the left; the used slurry comes out on the right
    motBox(T, scene, [1, 0.5, 0.9], simMat(T, 0xb5593a, 0.9), [-3.1, 0.25, -0.7]);
    scene.add(
      simRod(T, [-2.8, 0.1, -0.5], [-1.1, -2.4, -0.1], 0.13, simMat(T, 0x7a7f88, 0.6)),
      simRod(T, [1.1, -1.6, -0.1], [2.4, 0.05, -0.5], 0.13, simMat(T, 0x7a7f88, 0.6)),
      simRod(T, [0, 2, 0], [3.7, 2, -0.7], 0.04, simMat(T, 0x2a2a2a, 0.6)),
      simRod(T, [3.7, 2, -0.7], [3.7, 0.95, -0.7], 0.04, simMat(T, 0x2a2a2a, 0.6)),
    );
    heap.position.set(2.55, 0, -0.6);
    motBox(T, scene, [0.9, 0.9, 0.8], simMat(T, 0x8a94a6, 0.5), [3.7, 0.45, -0.7]);
    m3Pot(T, scene, [3.7, 1.25, -0.7], 0.36, 0.34);
    S.label("Dung + water", [-3.1, 0.95, 0], 0.48);
    S.label("Microbes", [0, -2.3, 0.3], 0.55);
    S.label("Manure", [2.7, 0.75, -0.6], 0.48);
    S.label("Stove", [3.7, 2.45, 0], 0.48);
    S.label("Pipe in", [-2.3, -1.5, 0], 0.5);
    S.label("Pipe out", [2.2, -0.9, 0], 0.5);
    S.label("Gas pipe", [1.9, 2.45, 0], 0.5);
    S.label("Flame", [4.8, 1.25, 0], 0.5);
    S.label("Pot", [4.6, 1.8, 0], 0.5);
    S.label("Soil", [-4.7, -1.4, 0], 0.5);
    S.label("Pit wall", [1.95, -1.9, 0.3], 0.5);
    const drumName = S.label("Gas drum", [0, 0, 0], 0.48);
    c2Look(S, [0.4, 0.5, 10.5], [0.4, -1.9, 0], 7, 18);
    S.orbit.maxPolarAngle = Math.PI * 0.5;
    const tell = (key, text) => {
      if (key === told) return;
      told = key;
      S.say(text);
    };
    const step = (dt) => {
      const made = 0.05 * gobarPace(warm) * food * dt;
      clock += dt;
      food -= made * 0.8;
      store = simClamp(store + made - (cooking && store > 0 ? 0.03 * dt : 0));
    };
    const draw = () => {
      const top = -0.55 + 1.5 * store,
        busy = Math.round(26 * gobarPace(warm) * Math.min(1, food * 1.3));
      drum.position.y = top - 0.8;
      gas.visible = store > 0.02;
      gas.scale.y = top + 0.6;
      gas.position.set(0, (top - 0.6) / 2, 0.02);
      hose.set(0, top, 0, 2, 0);
      drumName.position.set(-1.9, top + 0.35, 0);
      flame.userData.size(cooking && store > 0.01 ? 0.45 : 0, clock);
      heap.scale.setScalar(0.5 + Math.min(fed, 6) * 0.15);
      seeds.forEach(([x, phase, pace], i) =>
        i < busy ? bubbles.put(i, x, -2.9 + ((phase + clock * pace * 0.25) % 1) * 2.2, 0.05) : bubbles.hide(i),
      );
      hud.set([
        `Dung left to eat: ${Math.round(simClamp(food) * 100)}%`,
        `Gas in the drum: ${Math.round(store * 100)}%`,
      ]);
      if (cooking && store <= 0.01)
        tell(
          "out",
          "The drum is empty, so the flame is out. Add dung, switch the stove off and wait: gas is made slowly.",
        );
      else if (warm < 18) tell("cold", "The pit is cold, so the microbes work slowly and make little gas.");
      else
        tell(
          "go",
          "Living microbes in the closed pit eat the dung and give off a gas that burns (mostly methane). It lifts the drum and flows to the stove. (Time runs fast here.)",
        );
    };
    S.slider("Warmth of the pit", [10, 35, 30, 1], "°C", (v) => (warm = v));
    S.buttons([
      [
        "Add dung and water",
        () => {
          food = Math.min(1.5, food + 0.5);
          fed++;
        },
      ],
    ]);
    S.toggle("Stove on", true, (on) => (cooking = on));
    motClock(S, step, draw);
  },
};

/* ---------- Stored energy: the soap slider ---------- */

const SOAP_SLIDE = 2.5; // centimetres of slide for a pull-back of 1 cm; the slide grows with the square of the pull-back
const SOAP_RUB = 300; // how fast the floor slows the soap, in centimetres per second every second

SIMS["soap-slider"] = {
  title: "The soap slider: twice the pull, four times the slide",
  run(S) {
    const { T, scene } = S,
      C = 0.06, // drawn units for each centimetre
      bandMat = simMat(T, 0xd9482b, 0.7),
      band = [-0.3, 0.3].map((z) => {
        const rod = new T.Mesh(new T.CylinderGeometry(0.025, 0.025, 1, 8), bandMat);
        scene.add(rod);
        return { z, rod };
      }),
      a = new T.Vector3(),
      b = new T.Vector3(),
      soap = motBox(T, scene, [0.42, 0.22, 0.36], simMat(T, 0xf29bb8, 0.5), [0, 0.1, 0]),
      bars = [
        ["Stored", 0xffd23f],
        ["Moving", 0x7fe0a0],
        ["Heat", 0xff5a3a],
      ].map(([name, color], i) => {
        S.label(name, [3.6 + i * 0.95, 2.45, -1.5], 0.4);
        return m3Column(T, scene, [3.6 + i * 0.95, 0, -1.5], [0.5, 0.2], color);
      }),
      marks = [1, 2, 3, 4, 5, 6].map((p) => {
        const d = SOAP_SLIDE * p * p,
          post = motBox(T, scene, [0.04, 0.02, 0.9], new T.MeshBasicMaterial({ color: 0xffe27a }), [
            d * C + 0.21,
            0.02,
            0,
          ]),
          name = S.label(`${d} cm`, [d * C + 0.21, 0.5 + (p % 2) * 0.42, -0.6], 0.42);
        post.visible = name.visible = p === 2;
        return { post, name };
      }),
      hud = mechText(S, [0, 0, 0], 0.012, 2, true);
    let pull = 4,
      t = -1, // seconds since the soap was let go; before that it is held
      started = false;
    motRoom(S, 0x24365e, 0x9aa4b2);
    for (const z of [-0.3, 0.3]) nrgCyl(T, scene, [0.05, 0.5], simMat(T, 0xf2c14e, 0.6), [0, 0.25, z]);
    motBox(T, scene, [6, 0.02, 0.12], simMat(T, 0xf4ecd8, 0.8), [3, 0.015, 0.75]);
    for (let cm = 0; cm <= 90; cm += 10)
      motBox(T, scene, [0.03, 0.03, cm % 30 ? 0.12 : 0.26], simMat(T, 0x20304f, 0.8), [cm * C + 0.21, 0.03, 0.75]);
    const soapName = S.label("Soap", [0, 1, 0.3], 0.5);
    S.label("Pencil", [0.1, 1.6, -0.3], 0.45);
    S.label("Rubber band", [-1.0, 0.45, 0.2], 0.45);
    S.label("Ruler", [-0.3, 0.05, 1.25], 0.45);
    S.label("30 cm", [30 * C + 0.21, 0.05, 1.25], 0.36);
    S.label("90 cm", [90 * C + 0.21, 0.05, 1.25], 0.36);
    c2Look(S, [2.1, 2, 7.4], [2.1, -0.2, 0], 5, 16);
    S.orbit.maxPolarAngle = Math.PI * 0.46;
    const tell = () =>
      S.say(
        t < 0
          ? `The band is pulled back ${pull} cm and stores energy (yellow bar). Let go!`
          : `Pulled back ${pull} cm, the soap slides ${SOAP_SLIDE * pull * pull} cm. Twice the pull-back, four times the energy, four times the slide. Rubbing turns it into heat. (A perfect band.)`,
      );
    const draw = () => {
      const far = SOAP_SLIDE * pull * pull,
        v0 = Math.sqrt(2 * SOAP_RUB * far),
        stop = v0 / SOAP_RUB,
        at = t < 0 ? -pull : t >= stop ? far : v0 * t - 0.5 * SOAP_RUB * t * t,
        x = at * C,
        all = (pull * pull) / 36, // the energy stored, as a share of the most the band is ever given
        warmth = t < 0 ? 0 : at / far,
        back = Math.min(x - 0.21, 0);
      soap.position.x = x;
      soapName.position.x = x;
      // each half of the band runs from its pencil to the back of the soap (straight across once the soap has gone)
      band.forEach(({ z, rod }) => simLay(T, rod, a.set(0, 0.2, z), b.set(back, 0.2, back < 0 ? z * 0.4 : 0)));
      bars[0].set(t < 0 ? all * 2 : 0);
      bars[1].set(t < 0 ? 0 : all * 2 * (1 - warmth));
      bars[2].set(all * 2 * warmth);
      if (t >= stop) marks[pull - 1].post.visible = marks[pull - 1].name.visible = true;
      hud.set([`Pull-back: ${pull} cm`, t >= stop ? `Slide: ${far} cm` : t < 0 ? "Held" : "Sliding…"]);
    };
    S.slider("Pull the soap back", [1, 6, 4, 1], " cm", (v) => {
      pull = v;
      t = -1;
      if (started) tell();
    });
    S.buttons([
      [
        "Let go",
        () => {
          t = S.calm ? 9 : 0;
          tell();
        },
      ],
      [
        "Pull back",
        () => {
          t = -1;
          tell();
        },
      ],
    ]);
    started = true;
    tell();
    if (!S.calm) t = -0.9;
    S.frame((dt) => {
      const held = t < 0;
      if (t > -1 && !S.calm) t += dt;
      if (held && t >= 0) tell();
      draw();
    });
  },
};

/* ---------- Energy around us: the clicking coin ---------- */

const COIN_ROOM = 30; // the room and the table, in °C
const COIN_LIFT = 0.012; // the share by which the air inside must out-push the air outside to lift the coin (in this
// picture; a real, wet-rimmed coin lifts with less, so it clicks more often)

SIMS["clicking-coin"] = {
  title: "The clicking coin",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(5),
      N = 60,
      col = new T.Color(),
      glass = simMat(T, 0x9fd8ff, 0.1, { transparent: true, opacity: 0.22, side: T.DoubleSide }),
      coin = nrgCyl(T, scene, [0.4, 0.07], simMat(T, 0xe8c04a, 0.3, { metalness: 0.7 }), [0, 0, 0]),
      air = m3Dots(S, N, 0.07),
      dots = Array.from({ length: N }, () => {
        const a = rnd() * 6.283,
          r = Math.sqrt(rnd()) * 0.8,
          dir = new T.Vector3(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).normalize();
        return { at: new T.Vector3(r * Math.cos(a), 0.15 + rnd() * 2.3, r * Math.sin(a)), dir };
      }),
      flows = [simArrow(S, 0xffb347, 0.08), simArrow(S, 0xffb347, 0.08)],
      puff = simArrow(S, 0xffffff, 0.05),
      hud = mechText(S, [0, 0, 0], 0.012, 3, true);
    let from = -10,
      temp = -10,
      inside = 1, // how much air is left in the bottle, as a share of what it started with
      clicks = 0,
      lifted = 0,
      started = false;
    motRoom(S, 0x24365e, 0x8a6a48);
    scene.add(
      simAt(new T.Mesh(new T.CylinderGeometry(0.95, 0.95, 2.6, 28, 1, true), glass), 0, 1.3, 0),
      simAt(new T.Mesh(new T.CylinderGeometry(0.32, 0.95, 0.5, 28, 1, true), glass), 0, 2.85, 0),
      simAt(new T.Mesh(new T.CylinderGeometry(0.32, 0.32, 0.4, 28, 1, true), glass), 0, 3.3, 0),
    );
    S.label("Coin", [0.95, 3.75, 0], 0.5);
    S.label("Heat in", [-2.0, 1.9, 0], 0.5);
    S.label("Bottle", [1.9, 0.8, 0], 0.5);
    S.label("Air inside", [2.0, 1.8, 0], 0.5);
    S.label("Table", [-2.2, 0.15, 1], 0.5);
    const puffName = S.label("Puff of air", [-1.7, 4.3, 0], 0.5);
    c2Look(S, [0, 1.6, 9], [0, 0.9, 0], 5, 14);
    const tell = () =>
      S.say(
        from >= COIN_ROOM - 2
          ? "The bottle is as warm as the room. No heat moves from one thing to another, so nothing happens. (Dots: the air inside, never still.)"
          : temp > COIN_ROOM - 1.5
            ? `The clicks stopped after ${clicks}: the air inside is as warm as the room, so no more heat moves. Energy makes things happen only while it moves.`
            : "Heat moves from the warm room into the cold bottle (orange arrows). The air inside pushes harder, lifts the coin and puffs out: click! Dots are air, blue cold to red warm (not to scale).",
      );
    const again = () => {
      temp = from;
      inside = 1;
      clicks = lifted = 0;
      tell();
    };
    const step = (dt) => {
      const was = temp > COIN_ROOM - 1.5,
        pace = 2.2 * Math.sqrt((temp + 273) / 300) * dt;
      temp += ((COIN_ROOM - temp) / 14) * dt;
      lifted = Math.max(0, lifted - dt);
      // the push of the air inside against the push outside: more when warmer, less after each puff
      if ((inside * (temp + 273)) / (from + 273) > 1 + COIN_LIFT) {
        inside /= 1 + COIN_LIFT;
        clicks++;
        lifted = 0.3;
        sfx("tick");
      }
      if (!was && temp > COIN_ROOM - 1.5) tell();
      for (const d of dots) {
        d.at.addScaledVector(d.dir, pace);
        const r = Math.hypot(d.at.x, d.at.z);
        if (r > 0.82) {
          // bounce off the round wall: turn the sideways part of the movement back inwards
          const nx = d.at.x / r,
            nz = d.at.z / r,
            out = d.dir.x * nx + d.dir.z * nz;
          if (out > 0) {
            d.dir.x -= 2 * out * nx;
            d.dir.z -= 2 * out * nz;
          }
        }
        if ((d.at.y < 0.12 && d.dir.y < 0) || (d.at.y > 2.5 && d.dir.y > 0)) d.dir.y *= -1;
      }
    };
    const draw = () => {
      const gap = (COIN_ROOM - temp) / 40,
        shown = Math.round(N * inside);
      heatColor(col, temp, -10, 45);
      dots.forEach((d, i) => (i < shown ? air.put(i, d.at.x, d.at.y, d.at.z, col) : air.hide(i)));
      coin.position.set(lifted ? 0.08 : 0, 3.54 + (lifted ? 0.12 : 0), 0);
      coin.rotation.z = lifted ? 0.3 : 0;
      flows.forEach((f, i) => f.set((i ? 1 : -1) * (1.15 + gap * 1.6), 1.3, 0, (i ? -1 : 1) * gap * 1.6, 0, 0));
      puff.set(-0.3, 3.6, 0, lifted ? -0.5 : 0, lifted ? 0.5 : 0, 0);
      puffName.visible = lifted > 0;
      hud.set([`Room: ${COIN_ROOM}°C`, `Air inside: ${Math.round(temp)}°C`, `Clicks: ${clicks}`]);
    };
    S.slider("The bottle starts at", [-10, 30, -10, 5], "°C", (v) => {
      from = v;
      if (started) again();
    });
    S.buttons([["Chill it again", again]]);
    started = true;
    again();
    motClock(S, step, draw);
  },
};

/* ---------- Engines and fridges: the fridge loop ---------- */

const FRIDGE_ROOM = 30; // the kitchen, in °C
// the loop of pipe, as points [x, y]: from the compressor up the zigzag at the back, through the narrow valve into the
// box, along the cold pipes inside, and back down to the compressor
const FRIDGE_LOOP = [
  [1.9, 0.75],
  [2.25, 1.2],
  [1.6, 1.5],
  [2.25, 1.8],
  [1.6, 2.1],
  [2.25, 2.4],
  [1.6, 2.7],
  [2.25, 3.0],
  [1.6, 3.3],
  [1.85, 3.85],
  [1.2, 3.95],
  [0.75, 3.95],
  [0.2, 3.8],
  [0.85, 3.55],
  [0.2, 3.3],
  [0.85, 3.05],
  [0.2, 2.8],
  [0.8, 2.5],
  [0.95, 1.6],
  [1.0, 0.75],
  [1.45, 0.55],
];
// how hot the fluid is at a place along the loop (0 to 1 round it), in °C: a model of a real fridge's loop
const fridgeFluid = (u) =>
  u < 0.03
    ? 70
    : u < 0.47
      ? 70 - ((u - 0.03) / 0.44) * 32
      : u < 0.52
        ? 38
        : u < 0.85
          ? -22 + ((u - 0.52) / 0.33) * 14
          : -8;

SIMS["fridge-loop"] = {
  title: "A fridge carries heat out",
  run(S) {
    const { T, scene } = S,
      N = 44,
      col = new T.Color(),
      path = new T.CatmullRomCurve3(
        FRIDGE_LOOP.map(([x, y]) => new T.Vector3(x, y, 0.2)),
        true,
      ),
      at = new T.Vector3(),
      wallMat = simMat(T, 0xe6ebf2, 0.6),
      door = new T.Group(),
      cold = new T.Mesh(
        new T.BoxGeometry(2.5, 3.7, 1.1),
        new T.MeshBasicMaterial({ color: 0x4aa8ff, transparent: true, opacity: 0.2, depthWrite: false }),
      ),
      fluid = m3Dots(S, N, 0.075),
      heatIn = [simArrow(S, 0xffb347, 0.06), simArrow(S, 0xffb347, 0.06)],
      heatOut = [simArrow(S, 0xff5a3a, 0.07), simArrow(S, 0xff5a3a, 0.07), simArrow(S, 0xff5a3a, 0.07)],
      hud = mechText(S, [0, 0, 0], 0.012, 2, true);
    let speed = 1,
      open = false,
      inside = 4,
      round = 0,
      told = "";
    motRoom(S, 0x3a4a6e, 0x8a7a68);
    // the box, cut open from the side: thick walls that slow heat, the door on the left, shelves and food
    motBox(T, scene, [3, 0.22, 1.4], wallMat, [-0.2, 0.4, -0.2]);
    motBox(T, scene, [3, 0.22, 1.4], wallMat, [-0.2, 4.3, -0.2]);
    motBox(T, scene, [0.22, 3.9, 1.4], wallMat, [1.2, 2.35, -0.2]);
    motBox(T, scene, [3, 4.1, 0.1], wallMat, [-0.2, 2.35, -0.9]);
    motBox(T, door, [0.22, 4.1, 1.4], wallMat, [0, 0, 0.7]);
    door.position.set(-1.6, 2.35, -0.9);
    for (const y of [1.6, 2.7]) motBox(T, scene, [2.4, 0.05, 1.1], simMat(T, 0xb9c2cc, 0.4), [-0.3, y, -0.25]);
    motBox(T, scene, [0.45, 0.75, 0.45], simMat(T, 0xffffff, 0.5), [-0.9, 2.0, -0.2]);
    motBox(T, scene, [0.6, 0.4, 0.5], simMat(T, 0xe0662f, 0.7), [-0.2, 1.83, -0.2]);
    scene.add(
      simAt(new T.Mesh(new T.SphereGeometry(0.28, 14, 10), simMat(T, 0x3f8f4a, 0.8)), -0.9, 0.8, -0.2),
      simAt(new T.Mesh(new T.SphereGeometry(0.22, 14, 10), simMat(T, 0xd43a3a, 0.6)), -0.2, 0.75, -0.2),
      simAt(new T.Mesh(new T.SphereGeometry(0.36, 16, 12), simMat(T, 0x20242c, 0.5)), 1.75, 0.62, 0.2),
      new T.Mesh(new T.TubeGeometry(path, 160, 0.045, 8, true), simMat(T, 0x8a94a6, 0.4, { metalness: 0.5 })),
      simAt(new T.Mesh(new T.BoxGeometry(0.3, 0.2, 0.2), simMat(T, 0xf2c14e, 0.5)), 1.2, 3.95, 0.2),
      door,
      simAt(cold, -0.2, 2.35, -0.25),
    );
    S.label("Compressor", [2.3, 0.2, 0.4], 0.45);
    S.label("Hot pipes", [2.9, 3.6, 0.2], 0.45);
    S.label("Cold pipes", [-0.7, 4.75, 0.4], 0.45);
    S.label("Narrow valve", [1.5, 4.75, 0.2], 0.45);
    S.label("Heat out", [3.5, 1.1, 0.2], 0.45);
    S.label("Heat in", [-1.0, 3.2, 0.3], 0.45);
    S.label("Food", [-0.55, 1.15, 0.6], 0.45);
    S.label("Shelf", [-1.3, 2.7, 0.6], 0.4);
    S.label("Door", [-2.4, 3.6, 0.5], 0.45);
    S.label("Fluid", [0.5, 0.9, 0.5], 0.4);
    c2Look(S, [0.6, 1.8, 9.6], [0.4, 1.2, 0], 6, 16);
    const tell = (key, text) => {
      if (key === told) return;
      told = key;
      S.say(text);
    };
    const step = (dt) => {
      round = (round + speed * 0.1 * dt) % 1;
      // heat leaks in through the walls (much faster through an open door), and the loop carries it out
      inside += ((FRIDGE_ROOM - inside) * (open ? 0.5 : 0.06) - 1.56 * speed) * dt;
      inside = Math.max(inside, 2);
    };
    const draw = () => {
      const carried = speed * 0.9;
      for (let i = 0; i < N; i++) {
        const u = (i / N + round) % 1;
        path.getPointAt(u, at);
        heatColor(col, fridgeFluid(u), -22, 70);
        fluid.put(i, at.x, at.y, at.z, col);
      }
      door.rotation.y = open ? -1.25 : 0;
      cold.material.opacity = 0.32 * simClamp((FRIDGE_ROOM - inside) / 26);
      heatIn[0].set(-0.75, 2.05, 0.3, carried * 0.75, carried * 0.75, 0);
      heatIn[1].set(-0.2, 2.5, 0.3, carried * 0.45, carried * 0.45, 0);
      heatOut.forEach((a, i) => a.set(2.4, 1.5 + i * 0.75, 0.2, carried * 1.2, 0, 0));
      hud.set([`Kitchen: ${FRIDGE_ROOM}°C`, `Inside the fridge: ${Math.round(inside)}°C`]);
      if (speed < 0.05)
        tell(
          "off",
          "The compressor is off, so nothing carries heat out. Heat leaks in through the walls until inside is as warm as the kitchen.",
        );
      else if (open)
        tell(
          "open",
          "Door open: warm air pours in. A fridge cannot cool a kitchen: the heat it takes from inside, plus its motor's heat, comes out at the back.",
        );
      else
        tell(
          "go",
          "A fridge carries heat out; it does not make cold. Cold fluid (blue dots) takes heat from the food. The compressor makes it hot (red) and the back pipes give the heat away.",
        );
    };
    S.slider("Compressor", [0, 1, 1, 0.1], "", (v) => (speed = v));
    S.toggle("Door open", false, (on) => (open = on));
    motClock(S, step, draw);
  },
};

/* ---------- Heat moves: the ice cube race ---------- */

// minutes for each cube to melt (a model: the order is what matters, and real times depend on the cube and the room)
const ICE_RACE = [
  { name: "In air", melts: 60, layer: 0.4 },
  { name: "Still water", melts: 15, layer: 0.3 },
  { name: "Stirred water", melts: 5, layer: 0.06 },
];

SIMS["ice-cube-race"] = {
  title: "The ice cube race: air, still water, stirred water",
  run(S) {
    const { T, scene } = S,
      iceNames = [],
      bowls = ICE_RACE.map((b, i) => {
        const x = (i - 1) * 2.5,
          wet = i > 0;
        m3Pot(T, scene, [x, 0, 0], 1, 0.8, 0xdfe6ee);
        if (wet)
          nrgCyl(T, scene, [0.88, 0.55], simMat(T, 0x4aa8ff, 0.2, { transparent: true, opacity: 0.55 }), [x, 0.29, 0]);
        S.label(b.name, [x, 1.75, 0], 0.5);
        iceNames[i] = S.label("Ice", [x, 1.15, 0.3], 0.45);
        if (wet) S.label("Water", [x, 0.6, 0.62], 0.45);
        return {
          ...b,
          puddleName: wet ? null : S.label("Puddle", [x, 0.12, 0.62], 0.45),
          x,
          y: wet ? 0.5 : 0.02,
          cube: motBox(T, scene, [0.62, 0.62, 0.62], simMat(T, 0xf4fbff, 0.15, { transparent: true, opacity: 0.9 }), [
            x,
            0,
            0,
          ]),
          skin: simAt(
            new T.Mesh(
              new T.SphereGeometry(1, 18, 12),
              new T.MeshBasicMaterial({
                color: wet ? 0x1b4fd0 : 0xcfd8e6,
                transparent: true,
                opacity: 0.3,
                depthWrite: false,
              }),
            ),
            x,
            0,
            0,
          ),
          puddle: nrgCyl(T, scene, [0.8, 0.03], simMat(T, 0x4aa8ff, 0.2), [x, 0.03, 0]),
        };
      }),
      spoon = new T.Group(),
      hud = mechText(S, [0, 0, 0], 0.012, 3, true);
    let min = 2,
      layers = true,
      spin = 0;
    motRoom(S, 0x24365e, 0x8a6a48);
    bowls.forEach((b) => scene.add(b.skin));
    spoon.add(simRod(S.T, [0.6, 0.15, 0], [0.75, 1.6, 0], 0.04, simMat(T, 0xc9d2dc, 0.3, { metalness: 0.7 })));
    spoon.position.x = 2.5;
    scene.add(spoon);
    S.label("Spoon", [3.6, 1.15, 0], 0.45);
    const layerName = S.label("Cold layer", [1.3, 0.9, 0.3], 0.45);
    c2Look(S, [0, 3.7, 7.6], [0, -0.2, 0], 5, 14);
    S.orbit.maxPolarAngle = Math.PI * 0.47;
    const draw = () => {
      const left = bowls.map((b, i) => {
        const k = Math.max(0, 1 - min / b.melts), // the side of the cube, as a share of what it was
          side = 0.62 * k;
        b.cube.visible = iceNames[i].visible = k > 0;
        b.cube.scale.setScalar(Math.max(k, 0.001));
        b.cube.position.y = b.y + (b.y > 0.1 ? -side * 0.35 : side / 2);
        b.skin.visible = layers && k > 0;
        b.skin.scale.setScalar(side * 0.75 + b.layer);
        b.skin.position.y = b.cube.position.y;
        b.puddle.visible = b.y < 0.1 && k < 0.98;
        if (b.puddleName) b.puddleName.visible = b.puddle.visible;
        b.puddle.scale.set(1 - k, 1, 1 - k);
        return Math.round(k * k * k * 100);
      });
      layerName.visible = layers;
      spoon.rotation.y = spin;
      hud.set([
        `After ${motNum(min)} minutes`,
        `Ice left: in air ${left[0]}%`,
        `still ${left[1]}%, stirred ${left[2]}%`,
      ]);
    };
    const bar = S.slider("Minutes", [0, 60, 2, 0.5], "", (v) => {
      min = v;
      draw();
    });
    const playing = nrgPlay(S, true);
    S.toggle("Show the still layer", true, (on) => {
      layers = on;
      draw();
    });
    S.say(
      "Three equal ice cubes. Water passes heat on far better than air. A chilled layer (dark blue) clings round the ice and slows the heat; stirring sweeps it away. (Times are a model.)",
    );
    S.frame((dt) => {
      if (S.calm || !playing()) return;
      spin += dt * 4;
      if (min < 60) bar.set(Math.min(60, min + dt * 1.5));
      else draw();
    });
  },
};

/* ---------- Energy transfers: three stoves ---------- */

// the share of the fuel's or the electricity's energy that gets into the pot (rough figures; a real stove and pot will differ)
const STOVES = [
  { name: "Chulha", share: 0.12 },
  { name: "Gas stove", share: 0.5 },
  { name: "Induction", share: 0.85 },
];
const STOVE_STATION = 0.33; // the share of coal's energy that a power station turns into electricity

SIMS["three-stoves"] = {
  title: "Chulha, gas and induction: where does the energy go?",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(3),
      col = new T.Color(),
      mud = simMat(T, 0xb5693a, 1),
      fire = heatFlame(T, -2.6, 0.12),
      gasFlame = new T.Mesh(new T.ConeGeometry(0.3, 0.3, 14), new T.MeshBasicMaterial({ color: 0x4a8cff })),
      glow = new T.Mesh(
        new T.RingGeometry(0.18, 0.4, 24),
        new T.MeshBasicMaterial({ color: 0xff5a3a, side: T.DoubleSide }),
      ),
      smoke = m3Dots(S, 18, 0.11, 0x9a9a9a),
      steam = m3Dots(S, 18, 0.05, 0xffffff),
      puffs = Array.from({ length: 18 }, () => [rnd() - 0.5, rnd(), rnd() - 0.5]),
      stoves = STOVES.map((s, i) => {
        const x = (i - 1) * 2.6;
        m3Pot(T, scene, [x, 0.75, 0], 0.5, 0.5);
        return {
          ...s,
          x,
          water: nrgCyl(T, scene, [0.44, 0.36], new T.MeshBasicMaterial({ color: 0x4aa8ff }), [x, 0.95, 0]),
          pot: m3Column(T, scene, [x - 0.2, 1.9, -1.2], [0.5, 0.2], 0x6fd08c),
          air: m3Column(T, scene, [x - 0.2, 1.9, -1.2], [0.5, 0.2], 0x8a94a6),
          said: S.label("", [x - 0.2, 1.62, -1.2], 0.5),
        };
      }),
      steamName = S.label("Steam", [0, 0, 0], 0.4),
      hud = mechText(S, [0, 0, 0], 0.012, 2, true);
    let used = 1.5, // the energy each stove has been given, counted in pots: 1 is what it takes to boil one pot
      station = false,
      clock = 0,
      started = false;
    motRoom(S, 0x24365e, 0x8a7a68);
    // the chulha: three mud walls round a wood fire
    motBox(T, scene, [0.25, 0.75, 1.1], mud, [-3.15, 0.37, 0]);
    motBox(T, scene, [0.25, 0.75, 1.1], mud, [-2.05, 0.37, 0]);
    motBox(T, scene, [1.1, 0.75, 0.25], mud, [-2.6, 0.37, -0.45]);
    for (const dx of [-0.15, 0.1, 0.25])
      scene.add(simRod(T, [-2.6 + dx, 0.08, 0.1], [-2.6 + dx * 2.4, 0.1, 1.3], 0.06, simMat(T, 0x6b4a2a, 0.9)));
    // the gas stove and its cylinder; the induction plate
    motBox(T, scene, [1.3, 0.3, 1], simMat(T, 0xc9d2dc, 0.3, { metalness: 0.6 }), [0, 0.45, 0]);
    for (const [x, z] of [
      [-0.5, 0.35],
      [0.5, 0.35],
      [-0.5, -0.35],
      [0.5, -0.35],
    ])
      motBox(T, scene, [0.08, 0.3, 0.08], simMat(T, 0x5a6270, 0.5), [x, 0.15, z]);
    nrgCyl(T, scene, [0.3, 0.9], simMat(T, 0xd43a3a, 0.5), [1.05, 0.45, -0.4]);
    motBox(T, scene, [1.3, 0.12, 1.1], simMat(T, 0x16181d, 0.2), [2.6, 0.68, 0]);
    motBox(T, scene, [1.1, 0.62, 0.9], simMat(T, 0x8a6a48, 0.9), [2.6, 0.31, 0]);
    gasFlame.position.set(0, 0.68, 0);
    glow.position.set(2.6, 0.745, 0);
    glow.rotation.x = -Math.PI / 2;
    scene.add(fire, gasFlame, glow);
    stoves.forEach((s) => S.label(s.name, [s.x, 0.3, 1.0], 0.5));
    S.label("Pot", [-1.3, 1.45, 0.5], 0.45);
    S.label("Wood", [-3.7, 0.5, 1.2], 0.4);
    S.label("Fire", [-2.0, 0.9, 0.9], 0.4);
    S.label("Smoke", [-4.1, 2.8, 0], 0.5);
    S.label("Blue flame", [-0.95, 0.75, 0.6], 0.4);
    S.label("Gas cylinder", [1.15, 1.15, 0.6], 0.4);
    S.label("Green: in pot", [4.0, 2.4, -1.2], 0.45);
    S.label("Grey: heats air", [4.0, 3.2, -1.2], 0.45);
    c2Look(S, [0, 1.9, 9.2], [0, 0.4, 0], 6, 16);
    S.orbit.maxPolarAngle = Math.PI * 0.47;
    const shareOf = (s) => s.share * (station && s.name === "Induction" ? STOVE_STATION : 1);
    const draw = () => {
      steamName.visible = false;
      stoves.forEach((s, i) => {
        const share = shareOf(s),
          heat = Math.min(1, share * used); // 1 is boiling
        s.pot.set(1.6 * share);
        s.air.set(1.6 * (1 - share), 1.9 + 1.6 * share);
        s.said.userData.set(`${Math.round(share * 100)} in 100`);
        if (heat >= 1 && !steamName.visible) {
          steamName.visible = true;
          steamName.position.set(s.x + 0.8, 1.9, 0.3);
        }
        heatColor(col, 25 + 75 * heat, 25, 100);
        s.water.material.color.copy(col);
        for (let k = 0; k < 6; k++) {
          const [dx, phase, dz] = puffs[i * 6 + k];
          if (heat >= 1) steam.put(i * 6 + k, s.x + dx * 0.6, 1.3 + ((phase + clock * 0.5) % 1) * 0.9, dz * 0.6);
          else steam.hide(i * 6 + k);
        }
      });
      puffs.forEach(([dx, phase, dz], k) =>
        used > 0
          ? smoke.put(k, -2.6 + dx * (0.5 + phase), 1.4 + ((phase + clock * 0.2) % 1) * 2.2, dz * 0.8 - 0.3)
          : smoke.hide(k),
      );
      fire.userData.size(used > 0 ? 0.7 : 0, clock);
      gasFlame.visible = glow.visible = used > 0;
      hud.set([`Each gets ${motNum(used, 2)} pots' worth`, "Green: into the pot"]);
      if (!started) return;
      S.say(
        station
          ? `If the electricity comes from burning coal, only a third of the coal's energy becomes electricity: about ${Math.round(shareOf(stoves[2]) * 100)} parts in 100 reach the pot. Sun or wind burn no fuel.`
          : "Each stove gets the same energy. Green reaches the pot; grey warms the kitchen air. The chulha loses most and its smoke harms lungs, but wood is free. Who decides? (Rough figures.)",
      );
    };
    S.slider("Energy given to each stove", [0, 9, 1.5, 0.25], "", (v) => {
      used = v;
      draw();
    });
    S.toggle("Count the power station", false, (on) => {
      station = on;
      draw();
    });
    started = true;
    draw();
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      draw();
    });
  },
};
