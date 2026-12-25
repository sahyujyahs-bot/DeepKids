/* 3D scenes about pushes in pairs and about describing motion (list: app/content/3d_sims/batch07.md): two skaters
   pushing apart, a cannon on a cart, a rocket in space, a race to find speed, a bus trip (speedometer and average
   speed) and walking to draw a distance-time graph. Engine and the way a scene is written: 12-sim-engine.js. The sums
   run in fixed steps of MECH_STEP through motClock (12-sims-motion.js); the small pieces it reuses (simArrow, motRod,
   motBox, motRoom, motNum) and the text panel (mechText) come from there. Every scene says what is drawn too big,
   too short or too fast. */

// a person standing with their feet on y = 0, facing the right: { g, legs: [two legs that can swing] }. `fat` widens the body
const mo2Person = (T, shirt, fat = 1) => {
  const g = new T.Group(),
    legs = [-1, 1].map((side) => {
      const hip = new T.Group(),
        leg = new T.Mesh(new T.CapsuleGeometry(0.075, 0.42, 4, 8), simMat(T, 0x24303f, 0.8));
      hip.position.set(0, 0.56, side * 0.1 * fat);
      leg.position.y = -0.28;
      hip.add(leg);
      g.add(hip);
      return hip;
    }),
    body = new T.Mesh(new T.CapsuleGeometry(0.2, 0.42, 4, 12), simMat(T, shirt, 0.8)),
    head = new T.Mesh(new T.SphereGeometry(0.17, 18, 12), simMat(T, 0xc98b5a, 0.8)),
    hair = new T.Mesh(new T.SphereGeometry(0.18, 18, 12), simMat(T, 0x1c1410, 0.8));
  body.position.y = 0.98;
  body.scale.set(fat, 1, fat);
  head.position.y = 1.52;
  hair.position.set(-0.03, 1.55, 0);
  hair.scale.set(1, 0.85, 1);
  g.add(body, head, hair);
  return { g, legs };
};
// a stopwatch-style number: 3.46 → "3.5"
const mo2Sec = (t) => motNum(t, 1);
// dots in a row that grow one at a time (a graph drawn point by point): { mesh, add(x, y, z), clear() }
const mo2Dots = (S, color, max, radius = 0.075) => {
  const T = S.T,
    mesh = new T.InstancedMesh(new T.SphereGeometry(radius, 10, 8), new T.MeshBasicMaterial({ color }), max),
    m = new T.Matrix4();
  mesh.count = 0;
  mesh.frustumCulled = false;
  S.scene.add(mesh);
  return {
    mesh,
    clear() {
      mesh.count = 0;
    },
    add(x, y, z) {
      if (mesh.count === max) return;
      mesh.setMatrixAt(mesh.count++, m.makeTranslation(x, y, z));
      mesh.instanceMatrix.needsUpdate = true;
    },
  };
};

/* ---------- Newton's third law ---------- */

SIMS["pair-pushers"] = {
  title: "Two skaters push each other",
  run(S) {
    const { T, camera } = S,
      PUSH = 0.5, // how long the hands push, in seconds (shown slowed down)
      cfg = { m1: 40, m2: 60, F: 100 };
    let s1, // Asha: { x, v }
      s2,
      t,
      numbers = false;
    motRoom(S, 0x1d2c4f, 0xcfe6f2);
    motBox(T, S.scene, [14, 0.04, 2.4], simMat(T, 0xe6f4fb, 0.3), [0, 0.02, 0]);
    const a = mo2Person(T, 0xe0662f),
      b = mo2Person(T, 0x2f8f8f),
      arm1 = motRod(S, 0.07, simMat(T, 0xe0662f, 0.8)),
      arm2 = motRod(S, 0.07, simMat(T, 0x2f8f8f, 0.8)),
      on1 = simArrow(S, 0xffb27a, 0.07),
      on2 = simArrow(S, 0x7fe0e0, 0.07),
      name1 = life4Name(S, "Asha", [0, 2.35, 0.3], 0.8),
      name2 = life4Name(S, "Ravi", [0, 2.35, 0.3], 0.8),
      push1 = life4Name(S, "Push on Asha", [0, 0, 0], 0.7),
      push2 = life4Name(S, "Push on Ravi", [0, 0, 0], 0.7);
    life4Name(S, "Ice", [-3.0, 0.3, 0.9], 0.7);
    b.g.rotation.y = Math.PI;
    S.scene.add(a.g, b.g);
    camera.position.set(0, 2.0, 8.2);
    S.orbit.target.set(0, 1.4, 0);
    S.orbit.minDistance = 5.5;
    S.orbit.maxDistance = 14;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    const pushing = () => t < PUSH,
      say = () => {
        const v1 = (cfg.F * PUSH) / cfg.m1,
          v2 = (cfg.F * PUSH) / cfg.m2,
          who =
            cfg.m1 === cfg.m2
              ? "Both move at the same speed."
              : cfg.m1 < cfg.m2
                ? "Asha is lighter, so she moves faster."
                : "Ravi is lighter, so he moves faster.";
        S.say(
          pushing()
            ? `Asha and Ravi push each other with ${cfg.F} newtons each. The pushes are on two different people, so they never cancel.`
            : `Same push, same time. Asha now moves at ${motNum(v1)} m/s one way, Ravi at ${motNum(v2)} m/s the other. ${who}${numbers ? " Speed = push × time ÷ mass." : ""}`,
        );
      };
    const go = () => {
      s1 = { x: -0.5, v: 0 };
      s2 = { x: 0.5, v: 0 };
      t = 0;
      say();
    };
    let wasPushing = true;
    const step = (dt) => {
      if (Math.abs(s1.x) > 2.9 || Math.abs(s2.x) > 2.9) return;
      const slow = pushing() ? 0.3 : 1; // the push is shown in slow motion; the gliding afterwards at full speed
      if (pushing()) {
        s1.v -= (cfg.F / cfg.m1) * dt * slow;
        s2.v += (cfg.F / cfg.m2) * dt * slow;
      }
      s1.x += s1.v * dt * slow;
      s2.x += s2.v * dt * slow;
      t += dt * slow;
    };
    const draw = () => {
      const on = pushing(),
        mid = (s1.x + s2.x) / 2,
        len = cfg.F * 0.013;
      if (on !== wasPushing) {
        wasPushing = on;
        say();
      }
      a.g.position.x = s1.x;
      b.g.position.x = s2.x;
      a.g.scale.set(0.8 + cfg.m1 / 150, 1, 0.8 + cfg.m1 / 150);
      b.g.scale.set(0.8 + cfg.m2 / 150, 1, 0.8 + cfg.m2 / 150);
      // the arms are only out while the hands touch; afterwards they are put away below the ice
      arm1.set(s1.x + 0.1, on ? 1.15 : -9, mid, on ? 1.15 : -9, 0.1);
      arm2.set(s2.x - 0.1, on ? 1.15 : -9, mid, on ? 1.15 : -9, -0.1);
      // both arrows are on at the same moments, drawn at the touching hands: each acts on a different skater
      on1.set(mid, 1.15, 0.45, on ? -len : 0, 0, 0);
      on2.set(mid, 1.15, -0.45, on ? len : 0, 0, 0);
      name1.position.set(s1.x - 0.5, 2.35, 0.3);
      name2.position.set(s2.x + 0.5, 2.35, 0.3);
      name1.userData.set(`Asha ${cfg.m1} kg`);
      name2.userData.set(`Ravi ${cfg.m2} kg`);
      push1.visible = push2.visible = on;
      push1.position.set(mid - len / 2, 1.6, 0.45);
      push2.position.set(mid + len / 2, 0.7, -0.45);
      push1.userData.set(`Push on Asha: ${cfg.F} N`);
      push2.userData.set(`Push on Ravi: ${cfg.F} N`);
    };
    const set = (key) => (v) => {
      cfg[key] = v;
      if (s1) go();
    };
    S.slider("Asha's mass", [20, 80, 40, 10], " kg", set("m1"));
    S.slider("Ravi's mass", [20, 80, 60, 10], " kg", set("m2"));
    S.slider("Push strength", [40, 200, 100, 20], " N", set("F"));
    S.buttons([["Push again", go]]);
    S.toggle("Show the numbers", false, (on) => {
      numbers = on;
      say();
    });
    go();
    motClock(S, step, draw);
    life4Lift(S);
  },
};

// a cannon on a cart that fires a ball: the ball goes one way, the cart rolls the other
SIMS["cart-cannon"] = {
  title: "A cannon on a cart",
  run(S) {
    const { T, camera } = S,
      PUSH = 0.3, // how long the spring pushes, in seconds (shown slowed down)
      cfg = { J: 3, m: 1, load: 1 };
    let cart, // { x, v }
      ball,
      t,
      numbers = false;
    motRoom(S, 0x23345c, 0x55606e);
    for (let x = -5; x <= 5; x++) motBox(T, S.scene, [0.05, 0.02, 1.1], simMat(T, 0xdfe3ea, 0.8), [x, 0.011, 0]); // one metre apart
    const car = motCart(S, 0x2f7fbf),
      tube = new T.Mesh(new T.CylinderGeometry(0.17, 0.17, 1, 14), simMat(T, 0x3d4350, 0.8)),
      spring = new T.Mesh(new T.CylinderGeometry(0.2, 0.2, 1, 12), simMat(T, 0xe9b44c, 0.4)),
      shot = new T.Mesh(new T.SphereGeometry(0.17, 16, 12), simMat(T, 0xe9b44c, 0.8)),
      onBall = simArrow(S, 0xffe08a, 0.07),
      onCart = simArrow(S, 0x7cc4ff, 0.07),
      nameBall = life4Name(S, "Ball", [0, 3.2, 0.3], 0.8),
      nameCart = life4Name(S, "Cart", [0, 2.2, 0.3], 0.8),
      pushBall = life4Name(S, "Push on ball", [0, 0, 0], 0.7),
      pushCart = life4Name(S, "Push on cart", [0, 0, 0], 0.7),
      speeds = life4Name(S, "", [0, 0, 0], 0.7),
      springName = life4Name(S, "Spring", [0, 0, 0], 0.7);
    life4Name(S, "Marks 1 m apart", [3.6, 0.15, 1.0], 0.6);
    tube.rotation.z = spring.rotation.z = Math.PI / 2;
    tube.scale.y = 0.9;
    car.g.add(tube, spring);
    S.scene.add(shot);
    camera.position.set(0, 2.2, 10);
    S.orbit.target.set(0, 1.5, 0);
    S.orbit.minDistance = 5.5;
    S.orbit.maxDistance = 14;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    const mass = () => 5 + cfg.load,
      CH = () => [0.42, 0.73, 0.73, 1.05, 1.05, 1.37][cfg.load] + 0.2, // the cannon sits on top of the load
      F = () => cfg.J / PUSH,
      say = () => {
        const vb = cfg.J / cfg.m,
          vc = cfg.J / mass();
        S.say(
          t < PUSH + 0.5
            ? `The spring pushes the ball forward and the cart back, each with ${motNum(F(), 0)} newtons. Two pushes, on two different things.`
            : `The ball flies off at ${motNum(vb)} m/s. The heavier cart rolls back at only ${motNum(vc)} m/s. ${numbers ? `Ball: ${cfg.m} × ${motNum(vb)}. Cart: ${mass()} × ${motNum(vc)}: the same. ` : ""}(Slippery floor, ball flying level.)`,
        );
      };
    const go = () => {
      cart = { x: 1.6, v: 0 };
      ball = { x: 2.3, v: 0 };
      t = -0.6; // a moment to look, then it fires
      car.load(cfg.load);
      tube.position.set(0.1, CH(), 0);
      say();
    };
    let said = 0;
    const step = (dt) => {
      if (cart.x < -4.6) return;
      const push = t >= 0 && t < PUSH,
        slow = push ? 0.3 : 1;
      if (push) {
        ball.v += (F() / cfg.m) * dt * slow;
        cart.v -= (F() / mass()) * dt * slow;
      }
      if (t >= 0) {
        ball.x += ball.v * dt * slow;
        cart.x += cart.v * dt * slow;
      }
      t += dt * slow;
      const stage = t < 0 ? 0 : t < PUSH ? 1 : 2;
      if (stage !== said) {
        said = stage;
        say();
      }
    };
    const draw = () => {
      const push = t >= 0 && t < PUSH,
        len = F() * 0.1;
      car.g.position.x = cart.x;
      shot.position.set(ball.x, CH(), 0);
      shot.visible = ball.x < 5.4;
      const squash = t < 0 ? 0.62 - 0.08 * cfg.J : 0.62; // a stronger spring is pressed in further before it is let go
      spring.scale.y = squash;
      spring.position.set(-0.4 + squash / 2, CH(), 0);
      onBall.set(cart.x + 0.7, CH(), 0.35, push ? len : 0, 0, 0);
      onCart.set(cart.x - 0.3, CH(), 0.35, push ? -len : 0, 0, 0);
      nameBall.visible = shot.visible;
      nameBall.position.set(Math.min(ball.x, 3.4), 3.2, 0.3);
      nameCart.position.set(cart.x - 0.2, 2.5, 0.3);
      nameBall.userData.set(`Ball ${cfg.m} kg`);
      nameCart.userData.set(`Cart ${mass()} kg`);
      pushBall.visible = pushCart.visible = push;
      pushBall.position.set(cart.x + 1.2, CH() + 0.5, 0.35);
      pushCart.position.set(cart.x - 0.8, CH() + 0.5, 0.35);
      pushBall.userData.set(`Push on ball ${motNum(F(), 0)} N`);
      pushCart.userData.set(`Push on cart ${motNum(F(), 0)} N`);
      springName.position.set(cart.x + 0.1, CH() - 0.55, 0.5);
      speeds.visible = t > PUSH;
      speeds.position.set(-0.5, 0.15, 1.0);
      speeds.userData.set(`Ball ${motNum(ball.v)} m/s, cart ${motNum(-cart.v)} m/s`);
    };
    const set = (key) => (v) => {
      cfg[key] = v;
      if (cart) go();
    };
    S.slider("Ball's mass", [0.5, 3, 1, 0.5], " kg", set("m"));
    S.slider("Load on the cart", [0, 5, 1, 1], " kg", set("load"));
    S.slider("Spring push", [1, 6, 3, 0.5], "", set("J"));
    S.buttons([["Fire again", go]]);
    S.toggle("Show the numbers", false, (on) => {
      numbers = on;
      say();
    });
    go();
    motClock(S, step, draw);
    life4Lift(S);
  },
};

// a rocket in empty space throwing gas backward
SIMS["rocket-gas"] = {
  title: "A rocket needs no air to push on",
  run(S) {
    const { T, camera } = S,
      POOL = 140,
      PERIOD = 14,
      cfg = { u: 6, rate: 1, dry: 4 },
      FUEL = 4;
    let X, // how far the rocket has gone (m)
      v,
      fuel,
      t,
      next, // which gas dot to use next
      owed, // gas dots still to let out
      air = false;
    const gas = Array.from({ length: POOL }, () => ({ x: 0, y: 0, vx: 0, vy: 0, age: 9 })),
      sky = new T.Mesh(new T.PlaneGeometry(80, 40), new T.MeshBasicMaterial({ color: 0x050816 })),
      stars = new T.Group(),
      airDots = new T.Group(),
      rocket = new T.Group(),
      white = new T.MeshBasicMaterial({ color: 0xffffff }),
      m = new T.Matrix4(),
      puffs = new T.InstancedMesh(new T.SphereGeometry(0.1, 8, 6), new T.MeshBasicMaterial({ color: 0xffb35c }), POOL),
      thrust = simArrow(S, 0xffe08a, 0.07),
      onGas = simArrow(S, 0xff8a7a, 0.07),
      nameR = life4Name(S, "Rocket", [0, 1.9, 0.3], 0.8),
      nameG = life4Name(S, "Gas", [-3.2, 0.2, 0.3], 0.8),
      nameP = life4Name(S, "Gas pushes rocket", [0, 0, 0], 0.6),
      nameQ = life4Name(S, "Rocket pushes gas", [0, 0, 0], 0.6),
      nameF = life4Name(S, "", [0, 0, 0], 0.7),
      nameA = life4Name(S, "Air dots", [0, 0, 0], 0.7);
    sky.position.set(0, 10, -6);
    S.scene.add(sky, stars, airDots, rocket, puffs);
    puffs.frustumCulled = false;
    const rnd = (() => {
      let s = 7;
      return () => (s = (s * 16807) % 2147483647) / 2147483647;
    })();
    for (let i = 0; i < 70; i++) {
      const p = new T.Mesh(new T.SphereGeometry(0.04 + rnd() * 0.04, 6, 4), white);
      p.position.set(-PERIOD + rnd() * PERIOD * 3, 0.4 + rnd() * 4.8, -3 + rnd() * 2);
      stars.add(p);
    }
    const blue = new T.MeshBasicMaterial({ color: 0x7fb8ff });
    for (let i = 0; i < 60; i++) {
      const p = new T.Mesh(new T.SphereGeometry(0.06, 6, 4), blue);
      p.position.set(-PERIOD + rnd() * PERIOD * 3, 0.4 + rnd() * 4.8, -0.8 + rnd() * 1.6);
      airDots.add(p);
    }
    const hull = new T.Mesh(new T.CylinderGeometry(0.32, 0.32, 1.5, 16), simMat(T, 0xe8e6df, 0.4)),
      nose = new T.Mesh(new T.ConeGeometry(0.32, 0.7, 16), simMat(T, 0xd6402b, 0.8)),
      tank = new T.Mesh(new T.CylinderGeometry(0.33, 0.33, 0.5, 16), simMat(T, 0x2f8f8f, 0.8));
    hull.rotation.z = nose.rotation.z = tank.rotation.z = -Math.PI / 2;
    nose.position.x = 1.1;
    tank.position.x = 0.25;
    for (const s of [-1, 1]) {
      const fin = motBox(T, rocket, [0.5, 0.05, 0.4], simMat(T, 0xd6402b, 0.8), [-0.65, 0, s * 0.4]);
      fin.rotation.x = s * 0.4;
    }
    rocket.add(hull, nose, tank);
    camera.position.set(0, 2.0, 9.5);
    S.orbit.target.set(0, 2.0, 0);
    S.orbit.minDistance = 5.5;
    S.orbit.maxDistance = 14;
    const fuelNow = () => Math.max(0, fuel),
      spent = () => fuel <= 0.001,
      say = () => {
        S.say(
          spent()
            ? "The fuel is gone, so the push has stopped. The rocket keeps its speed: nothing pushes or slows it."
            : air
              ? "The rocket throws gas back, and the gas pushes it forward, not on the air. The blue air dots only slow it a little."
              : "The rocket throws gas back, and the gas pushes it forward. No air is needed. (Far from any planet: no gravity.)",
        );
      };
    const go = () => {
      X = 0;
      v = 0;
      fuel = FUEL;
      t = 0;
      next = 0;
      owed = 0;
      gas.forEach((p) => (p.age = 9));
      say();
    };
    let wasSpent = false;
    const step = (dt) => {
      if (t > 13) return;
      t += dt;
      const burn = Math.min(cfg.rate * dt, fuelNow());
      if (burn > 0) {
        v += (cfg.u * burn) / (cfg.dry + fuel);
        fuel -= burn;
        owed += burn * 45;
      }
      if (air) v -= 0.05 * v * dt;
      X += v * dt;
      for (; owed >= 1; owed--) {
        const p = gas[next++ % POOL];
        Object.assign(p, {
          x: X - 1.0,
          y: (rnd() - 0.5) * 0.3,
          vx: v - cfg.u * (0.8 + rnd() * 0.4),
          vy: (rnd() - 0.5) * 0.8,
          age: 0,
        });
      }
      for (const p of gas) {
        p.x += p.vx * dt;
        p.y += p.vy * dt;
        p.age += dt;
      }
    };
    const draw = () => {
      const hold = (fuelNow() > 0 ? cfg.rate : 0) * cfg.u,
        len = hold * 0.1;
      if (spent() !== wasSpent) {
        wasSpent = spent();
        say();
      }
      rocket.position.set(-1.5, 1.5, 0);
      stars.position.x = -((X * 0.5) % PERIOD); // far stars slide slowly
      airDots.position.x = -(X % PERIOD);
      airDots.visible = air;
      gas.forEach((p, i) => {
        const k = Math.max(0.001, 1 - p.age / 2.2);
        m.makeScale(k, k, k).setPosition(-1.5 + p.x - X, 1.5 + p.y, 0); // the gas stays where it left, while the rocket moves on
        puffs.setMatrixAt(i, m);
      });
      puffs.instanceMatrix.needsUpdate = true;
      thrust.set(-1.5 + 0.9, 1.5, 0.5, len, 0, 0);
      onGas.set(-1.5 - 1.0, 1.5, -0.5, -len, 0, 0);
      nameR.position.set(-0.8, 2.4, 0.3);
      nameR.userData.set(`Rocket ${motNum(v)} m/s`);
      nameG.position.set(-3.6, 2.2, 0.3);
      nameP.visible = nameQ.visible = len > 0.06;
      nameP.position.set(1.0, 0.7, 0.5);
      nameQ.position.set(-3.6, 0.7, -0.5);
      nameP.userData.set(`Gas pushes rocket ${motNum(hold, 0)} N`);
      nameF.position.set(-1.2, 3.1, 0.3);
      nameF.userData.set(`Fuel left ${motNum(fuelNow())} kg`);
      nameA.visible = air;
      nameA.position.set(2.8, 3.3, 0);
    };
    S.slider("Gas speed", [3, 9, 6, 1], " m/s", (x) => (cfg.u = x));
    S.slider("Burn rate", [0.5, 2, 1, 0.25], " kg/s", (x) => (cfg.rate = x));
    S.slider("Load carried", [2, 10, 4, 1], " kg", (x) => (cfg.dry = x));
    S.buttons([["Fire again", go]]);
    S.toggle("Put air around it", false, (on) => {
      air = on;
      if (t !== undefined) say();
    });
    go();
    motClock(S, step, draw);
    life4Lift(S);
  },
};

/* ---------- Describing motion ---------- */

// two runners on a track, to find speed = distance ÷ time
SIMS["runner-speed"] = {
  title: "How fast is a runner?",
  run(S) {
    const { T, camera } = S,
      LEN = 40, // the track, in metres
      U = 6, // metres to one unit of the picture (people are drawn far too big, so they can be seen)
      cfg = { v1: 4, v2: 6 };
    let d1, // how far each has run (m)
      d2,
      t,
      sum = false;
    motRoom(S, 0x2a4a73, 0x4f7a3f);
    motBox(T, S.scene, [LEN / U + 3, 0.05, 2.6], simMat(T, 0xb4573c, 0.8), [0, 0.03, 0]);
    motBox(T, S.scene, [0.16, 0.08, 2.6], simMat(T, 0xd6402b, 0.8), [LEN / U / 2, 0.07, 0]); // the finish line
    for (let m = 0; m <= LEN; m += 10) {
      motBox(T, S.scene, [0.08, 0.06, 2.6], simMat(T, 0xffffff, 0.8), [m / U - LEN / U / 2, 0.06, 0]);
      life4Name(S, `${m} m`, [m / U - LEN / U / 2, 0.4, 1.0], 0.6);
    }
    const r1 = mo2Person(T, 0xe0662f),
      r2 = mo2Person(T, 0x2f8f8f),
      clock = life4Name(S, "", [0, 2.8, 0], 0.8);
    life4Name(S, "Finish line", [LEN / U / 2 - 0.6, 1.4, 0], 0.7);
    r1.g.scale.setScalar(0.8);
    r2.g.scale.setScalar(0.8);
    r1.g.position.z = 0.55;
    r2.g.position.z = -0.55;
    S.scene.add(r1.g, r2.g);
    const nameA = life4Name(S, "Asha", [0, 1.5, 0.55], 0.8),
      nameB = life4Name(S, "Ravi", [0, 2.1, -0.55], 0.8);
    camera.position.set(0, 2.0, 9.5);
    S.orbit.target.set(0, 1.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    const over = () => Math.max(d1, d2) >= LEN,
      px = (d) => d / U - LEN / U / 2,
      say = () =>
        S.say(
          over()
            ? `Time is up at ${mo2Sec(t)} s. Asha ran ${motNum(d1)} m, Ravi ${motNum(d2)} m. Speed is distance ÷ time: how far in each second.`
            : "Two runners at steady speeds race to the red line. Speed is how far you go in one second. The runners are drawn too big.",
        );
    const go = () => {
      d1 = d2 = t = 0;
      say();
    };
    let wasOver = false;
    const step = (dt) => {
      if (over()) return;
      t += dt;
      d1 = Math.min(LEN, d1 + cfg.v1 * dt);
      d2 = Math.min(LEN, d2 + cfg.v2 * dt);
    };
    const draw = () => {
      if (over() !== wasOver) {
        wasOver = over();
        say();
      }
      [
        [r1, d1, nameA, 0.55, 1.5, "Asha"],
        [r2, d2, nameB, -0.55, 2.2, "Ravi"],
      ].forEach(([r, d, name, z, h, who]) => {
        r.g.position.x = px(d);
        r.legs[0].rotation.z = Math.sin(d * 1.6) * 0.8;
        r.legs[1].rotation.z = -Math.sin(d * 1.6) * 0.8;
        name.position.set(px(d), h, z);
        name.userData.set(
          sum && t > 0.2 ? `${who} ${motNum(d)} ÷ ${mo2Sec(t)} = ${motNum(d / t)} m/s` : `${who} ${motNum(d)} m`,
        );
      });
      clock.userData.set(`Stopwatch ${mo2Sec(t)} s`);
    };
    S.slider("Asha's speed", [2, 8, 4, 1], " m/s", (v) => {
      cfg.v1 = v;
      if (t !== undefined) go();
    });
    S.slider("Ravi's speed", [2, 8, 6, 1], " m/s", (v) => {
      cfg.v2 = v;
      if (t !== undefined) go();
    });
    S.buttons([["Run again", go]]);
    S.toggle("Show distance ÷ time", false, (on) => (sum = on));
    go();
    motClock(S, step, draw);
    life4Lift(S);
  },
};

// a bus trip in three stretches: the needle (speed now) against the average speed of the whole trip
SIMS["speedo-average"] = {
  title: "Speedometer and average speed",
  run(S) {
    const { T, camera } = S,
      STRETCH = [
        { name: "the town", short: "Town", km: 2, key: "a" },
        { name: "the highway", short: "Highway", km: 6, key: "b" },
        { name: "the hill road", short: "Hill road", km: 2, key: "c" },
      ],
      U = 0.5, // km to one unit of the picture (the whole trip is drawn short)
      FAST = 60, // one second on the screen is one minute of the trip
      TOTAL = 10,
      cfg = { a: 30, b: 80, c: 20 };
    let km, // how far the bus has gone
      v, // the needle now (km/h)
      hours,
      middle = false,
      lastSay = "";
    motRoom(S, 0x7aa9d6, 0x6d9a52);
    const world = new T.Group();
    S.scene.add(world);
    [
      [-6, 4, 0x4a4f59],
      [4, 16, 0x2f333b],
      [16, 26, 0x4a4540],
    ].forEach(([a, b, color]) => motBox(T, world, [b - a, 0.06, 1.7], simMat(T, color, 0.8), [(a + b) / 2, 0.03, 0]));
    for (let x = -5.5; x < 25; x += 1.2) motBox(T, world, [0.5, 0.07, 0.07], simMat(T, 0xf2f2f2, 0.8), [x, 0.07, 0]);
    for (let i = 0; i < 6; i++) {
      const h = motBox(
        T,
        world,
        [0.9, 0.9 + (i % 3) * 0.3, 0.8],
        simMat(T, [0xe9b44c, 0xd9726a, 0x9fc5e8][i % 3], 0.8),
        [-4.2 + i * 1.1, 0.5 + (i % 3) * 0.15, -1.6],
      );
      h.rotation.y = 0.1 * i;
    }
    for (let i = 0; i < 7; i++) {
      const hill = new T.Mesh(new T.ConeGeometry(1.1, 1.8 + (i % 2) * 0.6, 12), simMat(T, 0x4f7a3f, 0.8));
      hill.position.set(16.3 + i * 0.6, 0.9, -1.8 - (i % 2) * 0.6);
      world.add(hill);
    }
    for (let i = 0; i < 6; i++) {
      const tree = new T.Mesh(new T.ConeGeometry(0.28, 0.9, 8), simMat(T, 0x2f6b34, 0.8));
      tree.position.set(5 + i * 2, 0.5, -1.4);
      world.add(tree);
    }
    const bus = new T.Group();
    motBox(T, bus, [2.0, 0.7, 0.8], simMat(T, 0xd6402b, 0.8), [0, 0.6, 0]);
    motBox(T, bus, [1.8, 0.3, 0.82], simMat(T, 0x1f2c3f, 0.8), [0, 0.8, 0]);
    for (const x of [-0.6, 0.6]) {
      const w = new T.Mesh(new T.CylinderGeometry(0.2, 0.2, 0.9, 14), simMat(T, 0x1d1d1d, 0.8));
      w.rotation.x = Math.PI / 2;
      w.position.set(x, 0.2, 0);
      bus.add(w);
    }
    S.scene.add(bus);
    bus.scale.setScalar(1.2);
    bus.position.set(-1.6, 0, 0.5);
    const dial = document.createElement("canvas"),
      g = dial.getContext("2d"),
      map = new T.CanvasTexture(dial),
      face = new T.Sprite(new T.SpriteMaterial({ map, depthTest: false, transparent: true })),
      signs = STRETCH.map((s) => life4Name(S, s.short, [0, 1.8, 0.2], 0.8)),
      tripName = life4Name(S, "", [-3.2, 4.3, 0.5], 0.7),
      avgName = life4Name(S, "", [-3.2, 3.5, 0.5], 0.7);
    life4Name(S, "Bus", [-1.6, 1.2, 0.5], 0.8);
    life4Name(S, "Speedometer: speed now", [2.9, 4.9, 0.5], 0.7);
    dial.width = dial.height = 256;
    face.scale.set(2.4, 2.4, 1);
    face.position.set(3.3, 3.4, 0.5);
    face.renderOrder = 9;
    face.layers.set(1);
    S.scene.add(face);
    camera.position.set(0, 2.4, 13.5);
    S.orbit.target.set(0, 2.4, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    const stretch = () => (km < 2 ? 0 : km < 8 ? 1 : 2),
      aim = () => cfg[STRETCH[stretch()].key],
      avg = () => (hours > 0.0005 ? km / hours : 0),
      done = () => km >= TOTAL,
      needle = (kmh) => {
        g.clearRect(0, 0, 256, 256);
        g.fillStyle = "rgba(8,14,32,.85)";
        g.beginPath();
        g.arc(128, 128, 120, 0, Math.PI * 2);
        g.fill();
        g.strokeStyle = "#fff";
        g.fillStyle = "#fff";
        g.font = "600 24px sans-serif";
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.lineWidth = 3;
        for (let k = 0; k <= 120; k += 20) {
          const a = Math.PI * 0.75 + (k / 120) * Math.PI * 1.5,
            c = Math.cos(a),
            s = Math.sin(a);
          g.beginPath();
          g.moveTo(128 + c * 98, 128 + s * 98);
          g.lineTo(128 + c * 112, 128 + s * 112);
          g.stroke();
          g.fillText(k, 128 + c * 80, 128 + s * 80);
        }
        const a = Math.PI * 0.75 + (Math.min(kmh, 120) / 120) * Math.PI * 1.5;
        g.strokeStyle = "#ff6b4a";
        g.lineWidth = 7;
        g.beginPath();
        g.moveTo(128, 128);
        g.lineTo(128 + Math.cos(a) * 88, 128 + Math.sin(a) * 88);
        g.stroke();
        g.fillStyle = "#fff";
        g.font = "700 32px sans-serif";
        g.fillText(`${Math.round(kmh)} km/h`, 128, 190);
        map.needsUpdate = true;
      },
      say = () => {
        const time = hours * 60,
          mid = (cfg.a + cfg.b + cfg.c) / 3;
        const text = done()
          ? `The trip took ${motNum(time)} minutes for ${TOTAL} km. Average = all the distance ÷ all the time = ${motNum(avg(), 0)} km/h.${middle ? ` Not the middle of the three speeds (${motNum(mid, 0)}): the bus spends more time going slowly.` : ""}`
          : `The needle shows the speed right now: ${Math.round(v)} km/h in ${STRETCH[stretch()].name}. The average so far is ${Math.round(avg())} km/h. The trip is drawn short and runs 60 times too fast.`;
        if (text !== lastSay) S.say((lastSay = text));
      };
    const go = () => {
      km = 0;
      v = 0;
      hours = 0;
      lastSay = "";
      say();
    };
    const step = (dt) => {
      if (done()) return;
      const dh = (dt * FAST) / 3600,
        want = aim();
      v += Math.max(-4800 * dh, Math.min(4800 * dh, want - v)); // the needle swings to the speed of the stretch, about 80 km/h in a minute
      km = Math.min(TOTAL, km + v * dh);
      hours += dh;
    };
    const draw = () => {
      world.position.x = -1.6 - km / U; // the bus stays where it is on the screen and the road slides by
      bus.rotation.z = 0;
      const first = [0, 2, 8];
      signs.forEach((sp, i) => {
        const x = first[i] / U + world.position.x + 0.2;
        sp.visible = Math.abs(x) < 4.4;
        sp.position.set(Math.max(-4.4, Math.min(4.4, x)), 2.4, -0.4);
        sp.userData.set(`${STRETCH[i].short} ${cfg[STRETCH[i].key]}`);
      });
      needle(v);
      tripName.userData.set(`${motNum(hours * 60)} min, ${motNum(km)} of ${TOTAL} km`);
      avgName.userData.set(
        `Average ${Math.round(avg())} km/h${middle ? `, middle ${motNum((cfg.a + cfg.b + cfg.c) / 3, 0)}` : ""}`,
      );
      say();
    };
    const set = (key) => (x) => {
      cfg[key] = x;
      if (km !== undefined) go();
    };
    S.slider("Speed in town", [10, 60, 30, 10], " km/h", set("a"));
    S.slider("Speed on highway", [40, 100, 80, 10], " km/h", set("b"));
    S.slider("Speed on hill road", [10, 60, 20, 10], " km/h", set("c"));
    S.buttons([["Drive again", go]]);
    S.toggle("Compare with the middle", false, (on) => (middle = on));
    go();
    motClock(S, step, draw);
    life4Lift(S);
  },
};

// walking along a track while a graph of distance against time is drawn point by point
SIMS["walk-graph"] = {
  title: "Draw a distance-time graph by walking",
  run(S) {
    const { T, camera } = S,
      TIME = 12, // the whole walk, in seconds
      TRACK = 10, // metres
      GX = -3.5, // the graph's left edge, and its width in the picture
      GW = 7,
      GY = 3.2, // the graph's bottom, and its height
      GH = 2.8,
      target = [
        [0, 0],
        [2, 0],
        [7, 5],
        [9, 5],
        [12, 2],
      ], // a walk to copy: wait, walk on, wait, walk back a little
      tx = (s) => GX + (s / TIME) * GW,
      ty = (m) => GY + (m / TRACK) * GH;
    let d,
      t,
      speed = 1,
      nextDot,
      lastSay = "";
    motRoom(S, 0x1d2c4f, 0x4f6a3a);
    motBox(T, S.scene, [GW + 0.4, 0.05, 1.4], simMat(T, 0xb4573c, 0.8), [0, 0.03, 0]);
    motBox(T, S.scene, [GW + 0.3, GH + 0.3, 0.05], simMat(T, 0x0b1124, 0.8), [GX + GW / 2, GY + GH / 2, -0.05]);
    const lines = [];
    for (let s = 0; s <= TIME; s += 2) lines.push(tx(s), GY, 0, tx(s), GY + GH, 0);
    for (let m = 0; m <= TRACK; m += 2) lines.push(GX, ty(m), 0, GX + GW, ty(m), 0);
    const grid = new T.LineSegments(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0x6f7fa6 }));
    grid.geometry.setAttribute("position", new T.Float32BufferAttribute(lines, 3));
    S.scene.add(grid);
    const walker = mo2Person(T, 0xe0662f),
      dots = mo2Dots(S, 0xffd166, 130, 0.07),
      copy = mo2Dots(S, 0x9fb4e0, 60, 0.06),
      youName = life4Name(S, "You", [0, 2.1, 0.2], 0.8),
      clock = life4Name(S, "", [GX + GW - 0.9, GY + GH + 0.9, 0.1], 0.7),
      copyName = life4Name(S, "Blue: walk to copy", [GX + 3.4, GY + GH - 0.95, 0.1], 0.6);
    life4Name(S, "Yellow: your walk", [GX + 3.4, GY + GH - 0.35, 0.1], 0.6);
    for (let s = 0; s <= TIME; s += 0.2) {
      const i = target.findIndex(([a]) => a >= s),
        [a0, b0] = target[Math.max(0, i - 1)],
        [a1, b1] = target[Math.max(i, 1)];
      copy.add(tx(s), ty(b0 + ((b1 - b0) * (s - a0)) / (a1 - a0 || 1)), 0);
    }
    walker.g.scale.setScalar(1);
    S.scene.add(walker.g);
    life4Name(S, "Distance (m)", [GX - 1.9, GY + GH / 2, 0.1], 0.7);
    life4Name(S, "Time (s)", [GX + GW / 2, GY - 0.45, 0.1], 0.7);
    life4Name(S, "0", [GX - 0.3, GY, 0.1], 0.7);
    life4Name(S, "10 m", [GX - 0.55, GY + GH, 0.1], 0.7);
    life4Name(S, "12 s", [GX + GW, GY - 0.45, 0.1], 0.7);
    life4Name(S, "Start", [GX, 0.3, 1.0], 0.7);
    life4Name(S, "10 m", [GX + GW, 0.3, 1.0], 0.7);
    copyName.visible = false;
    camera.position.set(0, 3.4, 14.5);
    S.orbit.target.set(0, 3.4, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    const over = () => t >= TIME,
      say = () => {
        const text = over()
          ? "The walk is over. Flat line: you stood still. Climbing: you walked on. Falling: you walked back."
          : Math.abs(speed) < 0.05
            ? "You stand still, so the line goes flat: the distance stays the same while time goes on."
            : speed > 0
              ? `You walk on at ${motNum(speed)} m/s. The line climbs; the steeper, the faster you walk.`
              : `You walk back at ${motNum(-speed)} m/s, so the line goes down. It shows where you are, not how far you walked.`;
        if (text !== lastSay) S.say((lastSay = text));
      };
    const go = () => {
      d = 0;
      t = 0;
      nextDot = 0;
      dots.clear();
      lastSay = "";
      say();
    };
    const step = (dt) => {
      if (over()) return;
      d = Math.max(0, Math.min(TRACK, d + speed * dt));
      t += dt;
      if (t >= nextDot) {
        dots.add(tx(Math.min(t, TIME)), ty(d), 0.02);
        nextDot += 0.1;
      }
    };
    const draw = () => {
      const x = (d / TRACK) * GW + GX;
      walker.g.position.set(x, 0, 0.2);
      const swing = Math.abs(speed) > 0.05 && !over() ? Math.sin(d * 5) * 0.7 : 0;
      walker.g.rotation.y = speed < -0.05 ? Math.PI : 0;
      walker.legs[0].rotation.z = swing;
      walker.legs[1].rotation.z = -swing;
      youName.position.set(x, 2.1, 0.2);
      youName.userData.set(`You ${motNum(d)} m`);
      clock.userData.set(`Time ${mo2Sec(Math.min(t, TIME))} s`);
      say();
    };
    const slide = S.slider("Walking speed (minus is back)", [-3, 3, 1, 0.5], " m/s", (v) => (speed = v));
    S.buttons([
      ["Stand still", () => slide.set(0)],
      ["Walk again", go],
    ]);
    S.toggle("Show a graph to copy", false, (on) => {
      copy.mesh.visible = copyName.visible = on;
    });
    go();
    motClock(S, step, draw);
    life4Lift(S);
  },
};
