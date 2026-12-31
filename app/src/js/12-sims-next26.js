/* 3D scenes about particles, liquids up close, and evaporation and condensation (lists: app/content/3d_sims/batch09.md).
   Engine and the way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js; name tags: life4Name and
   life4Lift (12-sims-life4.js). Every name here starts with n26. Particles in these scenes are drawn far too big and far too
   slow, and each scene says so. */

// the camera: where it stands, what it looks at, how near and far it may go; the picture is lifted into the top of the
// view, so call this after every name tag is made
const n26View = (S, pos, target, near, far) => {
  S.camera.position.set(...pos);
  S.orbit.target.set(...target);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
  life4Lift(S);
};
// many small round things drawn in one go: put(i, x, y, z, size) places one (size 0 hides it), tint(i, colour) colours one
const n26Balls = (S, n, color, alpha = 1) => {
  const { T } = S,
    mesh = new T.InstancedMesh(
      new T.SphereGeometry(1, 10, 7),
      new T.MeshStandardMaterial({ roughness: 0.45, transparent: alpha < 1, opacity: alpha }),
      n,
    ),
    m = mesh.instanceMatrix.array,
    paint = new T.Color(color);
  for (let i = 0; i < n; i++) mesh.setColorAt(i, paint);
  mesh.instanceMatrix.setUsage(T.DynamicDrawUsage);
  mesh.frustumCulled = false;
  S.scene.add(mesh);
  return {
    mesh,
    put(i, x, y, z, size) {
      const o = i * 16;
      m[o] = m[o + 5] = m[o + 10] = size;
      m[o + 12] = x;
      m[o + 13] = y;
      m[o + 14] = z;
      m[o + 15] = 1;
      mesh.instanceMatrix.needsUpdate = true;
    },
    tint(i, colour) {
      mesh.setColorAt(i, paint.set(colour));
      mesh.instanceColor.needsUpdate = true;
    },
  };
};
// the outline of a glass box [width, height, depth] standing on the ground at x, z
const n26Glass = (S, [w, h, d], [x, z], color = 0xa9c0f0) => {
  const { T } = S,
    box = new T.LineSegments(
      new T.EdgesGeometry(new T.BoxGeometry(w, h, d)),
      new T.LineBasicMaterial({ color, transparent: true, opacity: 0.8 }),
    );
  box.position.set(x, h / 2, z);
  S.scene.add(box);
  return box;
};
// a pane of water: a see-through box [width, height, depth] standing on the ground at x, z, its top at `level`
const n26Water = (S, [w, h, d], [x, z], color = 0x3d8fe0, alpha = 0.25) => {
  const water = new S.T.Mesh(
    new S.T.BoxGeometry(w, 1, d),
    new S.T.MeshStandardMaterial({ color, transparent: true, opacity: alpha, roughness: 0.2, depthWrite: false }),
  );
  water.position.x = x;
  water.position.z = z;
  water.userData.level = (level) => {
    water.scale.y = Math.max(level, 0.001) / 1;
    water.position.y = Math.max(level, 0.001) / 2;
  };
  water.userData.level(h);
  S.scene.add(water);
  return water;
};
// something that moves by itself: step(seconds) every frame, or, for a child who wants less motion, a button that makes one
// step at a time
const n26Time = (S, step, size = 0.3) =>
  S.calm ? S.buttons([["Next moment", () => step(size)]]) : S.frame((dt) => step(dt));
// a random number from a bell curve (most near 0), from a plain random number maker
const n26Bell = (rnd) => Math.sqrt(-2 * Math.log(rnd() + 1e-9)) * Math.cos(2 * Math.PI * rnd());

SIMS["n26-still-colour"] = {
  title: "Colour spreads by itself",
  run(S) {
    const rnd = simRandom(26),
      W = 3.4, // half the width of the water
      H = 3.6, // its depth
      D = 1.1, // half its thickness
      dye = n26Balls(S, 150, 0xe0245e),
      wet = n26Balls(S, 90, 0x9cc9ff, 0.5),
      dots = [],
      water = [],
      share = life4Name(S, "", [0, H + 1.7, 0], 0.6);
    n26Glass(S, [W * 2, H, D * 2], [0, 0]);
    n26Water(S, [W * 2, H, D * 2], [0, 0]);
    life4Name(S, "Colour drop", [-2.4, H + 0.8, 1.2], 0.5);
    life4Name(S, "Water", [2.7, 0.35, 1.3], 0.5);
    life4Name(S, "Drawn too big", [2.4, H + 0.8, 1.2], 0.5);
    for (let i = 0; i < 150; i++) {
      const r = 0.42 * Math.cbrt(rnd());
      dots.push({ x: r * Math.cos(i), y: H * 0.7 + r * Math.sin(i * 1.7), z: r * Math.cos(i * 2.3) });
    }
    for (let i = 0; i < 90; i++) water.push({ x: (rnd() * 2 - 1) * W, y: rnd() * H, z: (rnd() * 2 - 1) * D });
    let warmth = 20,
      stir = 0,
      clock = 0,
      line = "";
    const bounce = (p, lim) => (Math.abs(p) > lim ? Math.sign(p) * (2 * lim - Math.abs(p)) : p),
      draw = () => {
        dots.forEach((p, i) => dye.put(i, p.x, p.y, p.z, 0.09));
        water.forEach((p, i) => wet.put(i, p.x, p.y, p.z, 0.07));
        const sd = Math.sqrt(dots.reduce((s, p) => s + p.x * p.x, 0) / dots.length),
          out = Math.round(simClamp(sd / ((W * 2) / Math.sqrt(12))) * 100);
        share.userData.set(`Spread: ${out}%`);
        const now = stir > 0.3 ? "stir" : warmth > 32 ? "warm" : warmth < 12 ? "cold" : "room";
        if (now === line) return;
        line = now;
        S.say(
          {
            stir: "Stirring carries the colour about fast. Stop stirring and it still keeps spreading, only slowly.",
            warm: "Warm water: its particles hit harder and faster, so the colour spreads faster. No stirring at all!",
            cold: "Cold water: slow bumping, so the colour spreads slowly. Real water takes hours. These dots are far too big.",
            room: "Nobody is stirring. Water particles keep bumping the colour dots, so it spreads by itself. Real glass: hours!",
          }[now],
        );
      },
      step = (dt) => {
        clock += dt;
        stir = Math.max(0, stir - dt * 0.3);
        const hop = 0.22 * Math.sqrt(simClamp(1 + 0.03 * (warmth - 20), 0.4, 3) * dt),
          flow = (p) => [
            Math.sin(1.3 * p.y + 2 * clock) * stir * 2,
            Math.cos(1.1 * p.x - 1.7 * clock) * stir * 1.2,
            Math.sin(0.9 * p.x + p.y) * stir * 0.6,
          ];
        for (const p of dots) {
          const [fx, fy, fz] = flow(p);
          p.x = bounce(p.x + n26Bell(rnd) * hop + fx * dt, W);
          p.y = bounce(p.y + n26Bell(rnd) * hop + fy * dt, H);
          if (p.y < 0) p.y = -p.y;
          p.z = bounce(p.z + n26Bell(rnd) * hop + fz * dt, D);
        }
        for (const p of water) {
          p.x = bounce(p.x + n26Bell(rnd) * 0.35 * Math.sqrt(dt * 12), W);
          p.y = Math.abs(bounce(p.y + n26Bell(rnd) * 0.35 * Math.sqrt(dt * 12), H));
          p.z = bounce(p.z + n26Bell(rnd) * 0.35 * Math.sqrt(dt * 12), D);
        }
        draw();
      };
    S.slider("Water warmth", [5, 45, 20, 1], "°C", (v) => ((warmth = v), draw()));
    S.buttons([["Stir", () => ((stir = 1), draw())]]);
    n26Time(S, step, 0.5);
    draw();
    n26View(S, [0, 3.0, 11.5], [0, 2.1, 0], 6, 20);
  },
};

SIMS["n26-pollen-jiggle"] = {
  title: "The pollen grain that jiggles",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(7),
      W = 3.3, // half the width of the box
      H = 2.0, // half its height
      N = 150,
      SMALL = 0.11, // radius of a water particle
      small = n26Balls(S, N, 0x8fc4ff, 0.55),
      grainGeo = new T.SphereGeometry(1, 9, 6),
      grain = new T.Mesh(grainGeo, simMat(T, 0xf2c230, 0.8, { flatShading: true })),
      trail = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xff8a2b })),
      TRAIL = 300,
      line = new Float32Array(TRAIL * 3),
      depth = Array.from({ length: N }, () => (rnd() - 0.5) * 0.5),
      water = Array.from({ length: N }, () => {
        const a = rnd() * 6.283;
        return { x: (rnd() * 2 - 1) * W, y: (rnd() * 2 - 1) * H, vx: Math.cos(a) * 2.4, vy: Math.sin(a) * 2.4 };
      }),
      one = { x: 0, y: 0, vx: 0, vy: 0, R: 0.45, M: 0 },
      name = life4Name(S, "Pollen grain", [0, 0, 0.8], 0.55);
    // a pollen grain is bumpy: push each corner of the ball in or out a little
    const pos = grainGeo.attributes.position;
    for (let i = 0; i < pos.count; i++)
      pos.setXYZ(i, ...[0, 1, 2].map((k) => pos.getComponent(i, k) * (0.85 + 0.3 * rnd())));
    grainGeo.computeVertexNormals();
    n26Glass(S, [W * 2, H * 2, 1.2], [0, 0]).position.y = H;
    scene.add(grain, trail);
    trail.geometry.setAttribute("position", new T.BufferAttribute(line, 3));
    trail.frustumCulled = false;
    life4Name(S, "Water particle", [-2.4, 0.1, 0.9], 0.45);
    life4Name(S, "Orange: its path", [2.1, 0.1, 0.9], 0.45);
    life4Name(S, "Drawn too big", [-2.3, H * 2 + 0.7, 0.9], 0.45);
    life4Name(S, "Drawn too slow", [2.3, H * 2 + 0.7, 0.9], 0.45);
    let heat = 1,
      points = 0,
      size = "";
    const bump = (p) => {
        // a water particle meets the grain: they swap push along the line between them, like two billiard balls
        const dx = p.x - one.x,
          dy = p.y - one.y,
          gap = Math.hypot(dx, dy);
        if (gap >= one.R + SMALL || !gap) return;
        const nx = dx / gap,
          ny = dy / gap,
          rel = (p.vx - one.vx) * nx + (p.vy - one.vy) * ny;
        p.x = one.x + nx * (one.R + SMALL);
        p.y = one.y + ny * (one.R + SMALL);
        if (rel >= 0) return;
        const j = (2 * rel) / (1 + 1 / one.M);
        p.vx -= j * nx;
        p.vy -= j * ny;
        one.vx += (j * nx) / one.M;
        one.vy += (j * ny) / one.M;
      },
      wall = (p, r) => {
        if (Math.abs(p.x) > W - r) (p.x = Math.sign(p.x) * (W - r)), (p.vx = -p.vx);
        if (Math.abs(p.y) > H - r) (p.y = Math.sign(p.y) * (H - r)), (p.vy = -p.vy);
      },
      draw = () => {
        water.forEach((p, i) => small.put(i, p.x, p.y + H, depth[i], SMALL));
        grain.position.set(one.x, one.y + H, 0);
        grain.scale.setScalar(one.R);
        name.position.set(one.x, one.y + H + one.R + 0.5, 0.8);
      },
      mark = () => {
        if (points === TRAIL) line.copyWithin(0, 3);
        else points++;
        line.set([one.x, one.y + H, 0], (points - 1) * 3);
        trail.geometry.setDrawRange(0, points);
        trail.geometry.attributes.position.needsUpdate = true;
      },
      step = (dt) => {
        const n = Math.ceil(dt / 0.012);
        for (let s = 0; s < n; s++) {
          const h = dt / n;
          for (const p of water) {
            p.x += p.vx * h;
            p.y += p.vy * h;
            wall(p, SMALL);
            bump(p);
          }
          one.x += one.vx * h;
          one.y += one.vy * h;
          wall(one, one.R);
        }
        mark();
        draw();
      },
      speak = () => {
        const now = one.R > 0.62 ? "big" : heat > 1.5 ? "hot" : "small";
        if (now === size) return;
        size = now;
        S.say(
          {
            big: "A big grain is hit from all sides almost equally, so it hardly moves. Try a smaller grain!",
            hot: "Heat makes the water particles faster, so the hits are harder and the grain jiggles more.",
            small:
              "Water particles, far too small to see, keep hitting the grain. Robert Brown saw it jiggle in 1827; Einstein explained why in 1905.",
          }[now],
        );
      };
    S.slider("Grain size", [0.3, 0.8, 0.45, 0.01], "", (v) => {
      one.R = v;
      one.M = 3 * Math.pow(v / 0.3, 3);
      draw();
      speak();
    });
    S.slider("Heat", [0.3, 2, 1, 0.05], "", (v) => {
      const k = Math.sqrt(v / heat);
      water.forEach((p) => ((p.vx *= k), (p.vy *= k)));
      one.vx *= k;
      one.vy *= k;
      heat = v;
      speak();
    });
    n26Time(S, step, 0.3);
    for (let k = 0; k < 120; k++) step(0.05);
    n26View(S, [0, 3.6, 10.5], [0, 2.1, 0], 6, 18);
  },
};

SIMS["n26-squeeze-three"] = {
  title: "The squeeze test: air, water, both",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(11),
      H = 3.4, // how long the barrel is
      R = 0.85, // how wide
      XS = [-3.3, 0, 3.3],
      glass = simMat(T, 0xcfe4ff, 0.2, { transparent: true, opacity: 0.22, side: T.DoubleSide, depthWrite: false }),
      grey = simMat(T, 0xd8deea, 0.6),
      // each syringe: how many particles of air and of water, and how far the plunger can go in at most
      kinds = [
        { air: 12, rows: 0, give: 0.7 },
        { air: 0, rows: 9, give: 0.02 },
        { air: 6, rows: 4, give: 0.7 },
      ],
      WET = 0.36, // the height of one row of water particles
      air = n26Balls(S, 18, 0xe8f4ff),
      wet = n26Balls(S, 117, 0x2f86e0),
      plungers = [],
      says = [],
      seeds = Array.from({ length: 18 }, () => [rnd(), rnd() * 6.283, Math.sqrt(rnd()) * (R - 0.25), rnd() * 6.283]);
    let push = 0,
      clock = 0,
      line = "";
    kinds.forEach((k, i) => {
      const x = XS[i],
        barrel = simAt(new T.Mesh(new T.CylinderGeometry(R, R, H + 0.3, 24, 1, true), glass), x, (H + 0.3) / 2, 0),
        tip = simAt(new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 0.7, 10), grey), x, -0.35, 0),
        slab = new T.Mesh(new T.CylinderGeometry(R, R, 0.16, 24), grey),
        rod = simAt(new T.Mesh(new T.CylinderGeometry(0.1, 0.1, 1.6, 10), grey), 0, 0.8, 0),
        grip = simAt(new T.Mesh(new T.CylinderGeometry(0.5, 0.5, 0.12, 20), grey), 0, 1.6, 0);
      slab.add(rod, grip);
      scene.add(barrel, tip, slab);
      plungers.push(slab);
      slab.position.x = x;
      life4Name(S, ["Air", "Water", "Water + air"][i], [x, H + 2.2, 0], 0.55);
      says.push(life4Name(S, "", [x, -1.1, 0], 0.5));
    });
    life4Name(S, "Air pocket", [XS[2] + 2.2, 3.0, 0], 0.45);
    life4Name(S, "Drawn too big", [0, -2.1, 0], 0.45);
    const draw = () => {
      let a = 0,
        w = 0;
      kinds.forEach((k, i) => {
        const waterH = k.rows * WET,
          airH = (k.air ? H - waterH : 0) * (1 - k.give * push),
          top = waterH + airH - (k.air ? 0 : waterH * k.give * push),
          scale = k.air ? 1 : top / waterH;
        plungers[i].position.y = 0.3 + top + 0.08;
        // water: rows of three by three, packed tight from the bottom
        for (let r = 0; r < k.rows; r++)
          for (let c = 0; c < 9; c++)
            wet.put(
              w++,
              XS[i] + ((c % 3) - 1) * 0.42,
              0.3 + 0.18 + r * WET * scale,
              (Math.floor(c / 3) - 1) * 0.42,
              0.2,
            );
        // air: spread over the room that is left, wobbling more where there is more room
        for (let j = 0; j < k.air; j++) {
          const [u, ph, rad, ph2] = seeds[a],
            wob = airH * 0.04 * Math.sin(clock * 3 + ph2);
          air.put(
            a++,
            XS[i] + Math.cos(ph) * rad + wob,
            0.3 + waterH + 0.2 + u * Math.max(0, airH - 0.4) + wob * 1.5,
            Math.sin(ph) * rad,
            0.17,
          );
        }
      });
      for (let j = a; j < 18; j++) air.put(j, 0, -9, 0, 0);
      for (let j = w; j < 117; j++) wet.put(j, 0, -9, 0, 0);
      const left = kinds.map((k) => {
        const waterH = k.rows * WET,
          total = k.air ? H : waterH,
          now = k.air ? waterH + (H - waterH) * (1 - k.give * push) : waterH * (1 - k.give * push);
        return Math.round((now / total) * 100);
      });
      says.forEach((tag, i) => tag.userData.set(`Room left: ${left[i]}%`));
      const now = push < 0.05 ? "start" : "push";
      if (now === line) return;
      line = now;
      S.say(
        now === "start"
          ? "Push each plunger. Air particles are far apart, with big gaps. Water particles already touch."
          : "Air squashes: its particles move closer and fill the gaps. Water cannot: its particles already touch.",
      );
    };
    S.slider("Push all three", [0, 1, 0, 0.01], "", (v) => ((push = v), draw()));
    if (!S.calm) S.frame((dt) => ((clock += dt), draw()));
    n26View(S, [0, 3.4, 13.5], [0, 2.2, 0], 7, 20);
  },
};

SIMS["n26-drop-zoom"] = {
  title: "Zoom into a drop of water",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(5),
      NM = 150, // molecules in the crowd
      oxy = n26Balls(S, NM, 0xe0463c, 0.99),
      hyd = n26Balls(S, NM * 2, 0xf4f4f4, 0.99),
      bond = 0.34,
      half = (104.5 / 2) * (Math.PI / 180),
      stages = [0, 1, 2, 3].map(() => new T.Group()),
      // a ball whose see-through-ness is set by the zoom (`top` is the most solid it gets)
      ball = (r, color, top, group) => {
        const mat = simMat(T, color, 0.3, { transparent: true, depthWrite: top === 1 });
        mat.userData.top = top;
        group.add(new T.Mesh(new T.SphereGeometry(r, 28, 18), mat));
        return group.children[group.children.length - 1];
      },
      homes = Array.from({ length: NM }, () => {
        const r = 2.3 * Math.cbrt(rnd()),
          a = rnd() * 6.283,
          b = Math.acos(2 * rnd() - 1);
        return [
          r * Math.sin(b) * Math.cos(a),
          r * Math.cos(b),
          r * Math.sin(b) * Math.sin(a),
          rnd() * 6.283,
          rnd() * 3 + 1,
        ];
      }),
      // the names that go with each stage
      tags = [
        [life4Name(S, "A drop of water", [0, 4.2, 0], 0.65)],
        [life4Name(S, "Water molecules", [0, 4.2, 0], 0.65)],
        [
          life4Name(S, "One molecule", [0, 4.2, 0], 0.65),
          life4Name(S, "Oxygen atom", [-2.1, 1.0, 1.2], 0.5),
          life4Name(S, "Hydrogen atom", [2.3, -1.6, 1.2], 0.5),
        ],
        [
          life4Name(S, "One atom", [0, 4.2, 0], 0.65),
          life4Name(S, "Nucleus", [-1.6, -0.9, 1.2], 0.5),
          life4Name(S, "Electron cloud", [2.2, 1.9, 1.5], 0.5),
          life4Name(S, "Not to scale", [2.4, -2.6, 0], 0.5),
        ],
      ],
      size = life4Name(S, "", [0, -3.0, 0], 0.55),
      sizes = ["About 5 mm wide", "Molecules: 0.3 nm", "0.3 nm across", "0.1 nm across"],
      says = [
        "A drop of water looks smooth. Slide the zoom to look inside it!",
        "Water is a crowd of tiny molecules, all touching. One drop holds about 2 followed by 21 zeros of them! Drawn far too big.",
        "One water molecule: 1 oxygen atom and 2 hydrogen atoms in a V. A nanometre (nm) is a millionth of a millimetre.",
        "Inside an atom: a tiny middle, the nucleus, in a big fuzzy cloud of electrons. Mostly empty space.",
      ];
    let z = 0,
      clock = 0,
      line = -1;
    ball(1.8, 0x4a9de8, 1, stages[0]);
    ball(0.8, 0xe0463c, 1, stages[2]);
    [-1, 1].forEach((side) => {
      const h = ball(0.45, 0xf4f4f4, 1, stages[2]);
      h.position.set(side * Math.sin(half) * 1.5, -Math.cos(half) * 1.5, 0);
    });
    ball(2.4, 0x6aa9ff, 0.3, stages[3]);
    ball(0.12, 0xffd23f, 1, stages[3]);
    stages.forEach((g) => scene.add(g));
    const draw = () => {
      const near = Math.round(z),
        sc = Math.pow(2.2, z - 1),
        w1 = Math.max(0, 1 - Math.abs(z - 1)),
        q = new T.Quaternion(),
        axis = new T.Vector3(),
        at = new T.Vector3(),
        hh = new T.Vector3();
      stages.forEach((g, k) => {
        const w = Math.max(0, 1 - Math.abs(z - k));
        g.visible = w > 0.01;
        g.scale.setScalar(Math.pow(2.2, z - k));
        g.children.forEach((o) => (o.material.opacity = w * o.material.userData.top));
      });
      [oxy, hyd].forEach((b) => ((b.mesh.visible = w1 > 0.01), (b.mesh.material.opacity = w1)));
      homes.forEach(([x, y, zz, ph, sp], i) => {
        q.setFromAxisAngle(
          axis.set(Math.sin(sp), Math.cos(sp), 0.3).normalize(),
          ph + (S.calm ? 0 : Math.sin(clock * 0.8 + ph) * 0.6),
        );
        at.set(x, y, zz).multiplyScalar(sc);
        oxy.put(i, at.x, at.y, at.z, 0.25 * sc);
        [-1, 1].forEach((side, j) => {
          hh.set(side * Math.sin(half) * bond, -Math.cos(half) * bond, 0)
            .applyQuaternion(q)
            .multiplyScalar(sc)
            .add(at);
          hyd.put(i * 2 + j, hh.x, hh.y, hh.z, 0.15 * sc);
        });
      });
      tags.forEach((list, k) => list.forEach((t) => (t.visible = k === near)));
      size.userData.set(sizes[near]);
      if (line === near) return;
      line = near;
      S.say(says[near]);
    };
    const zoom = S.slider("Zoom in", [0, 3, 0, 0.01], "", (v) => ((z = v), draw()));
    S.buttons(["Drop", "Crowd", "Molecule", "Atom"].map((t, k) => [t, () => zoom.set(k)]));
    if (!S.calm) S.frame((dt) => ((clock += dt), draw()));
    n26View(S, [0, 0.3, 12], [0, 0.2, 0], 7, 20);
  },
};

SIMS["n26-syrup-race"] = {
  title: "A race of thick and thin liquids",
  run(S) {
    const { T, scene } = S,
      HALF = 4, // half the length of each lane
      TILT = -0.12,
      // viscosity at 20 °C, relative to water, and how fast it drops as the liquid warms (ketchup flows when shaken)
      lanes = [
        { name: "Water", color: 0x4aa3ff, v: 1, k: 0.02, high: 0.12 },
        { name: "Oil", color: 0xe8c33a, v: 60, k: 0.04, high: 0.16 },
        { name: "Honey", color: 0xe08a1e, v: 5000, k: 0.1, high: 0.26 },
        { name: "Ketchup", color: 0xc3261a, v: 50000, k: 0.03, high: 0.3 },
      ],
      // a place on the tilted lane: x along it, y up
      at = (x, y) => [x * Math.cos(TILT) - y * Math.sin(TILT), x * Math.sin(TILT) + y * Math.cos(TILT), 0],
      rows = lanes.map((lane, i) => {
        const y = 4.0 - i * 1.35,
          plate = simShape(T, new T.BoxGeometry(HALF * 2 + 1.2, 0.14, 1.1), 0x6b5a4a, at(0, y)),
          end = simShape(T, new T.BoxGeometry(0.06, 0.2, 1.1), 0xffffff, at(HALF + 0.15, y + 0.1)),
          smear = simShape(T, new T.BoxGeometry(1, 0.05, 0.5), lane.color, at(0, y + 0.1), {
            transparent: true,
            opacity: 0.55,
          }),
          blob = simShape(T, new T.SphereGeometry(1, 20, 12), lane.color, at(-HALF, y + 0.2), { roughness: 0.2 });
        [plate, end, smear, blob].forEach((m) => (m.rotation.z = TILT));
        scene.add(plate, end, smear, blob);
        life4Name(S, lane.name, [...at(-HALF - 1.9, y + 0.15).slice(0, 2), 0], 0.55);
        return { lane, y, smear, blob, time: life4Name(S, "", [...at(HALF + 1.9, y + 0.15).slice(0, 2), 0], 0.55) };
      });
    life4Name(S, "Model times: sped up", [0, 6.2, 0], 0.45);
    let warm = 20,
      shake = false,
      clock = 6,
      playing = false,
      line = "";
    const finish = ({ lane }) =>
        1.5 * Math.pow((lane.v * Math.exp(-lane.k * (warm - 20))) / (lane.name === "Ketchup" && shake ? 25 : 1), 0.33),
      draw = () => {
        rows.forEach((r) => {
          const done = finish(r),
            f = simClamp(clock / done),
            x = -HALF + 2 * HALF * f;
          r.blob.position.set(...at(x, r.y + 0.1 + r.lane.high));
          r.blob.scale.set(0.3 + 0.2 * r.lane.high * 3, r.lane.high, 0.42);
          r.smear.position.set(...at(-HALF + (x + HALF) / 2, r.y + 0.12));
          r.smear.scale.x = Math.max(0.01, x + HALF);
          r.time.userData.set(f >= 1 ? `${done.toFixed(1)} s` : "…");
        });
        const now = shake ? "shake" : warm >= 50 ? "hot" : "start";
        if (now === line) return;
        line = now;
        S.say(
          {
            start:
              "Thin water wins, then oil, then honey. The thicker the liquid, the slower it flows. Make them warm!",
            hot: "Warm liquids flow more easily. Careful: air does the opposite, and warm air flows a little less easily.",
            shake: "Ketchup is thick when it sits still and runnier when shaken or stirred.",
          }[now],
        );
      };
    const time = S.slider("Race clock", [0, 40, 6, 0.1], " s", (v) => ((clock = v), draw()));
    S.slider("Warmth", [10, 60, 20, 1], "°C", (v) => ((warm = v), draw()));
    S.toggle("Shake the ketchup", false, (on) => ((shake = on), draw()));
    if (!S.calm) {
      S.buttons([
        [
          "Race!",
          () => {
            playing = true;
            time.set(0);
          },
        ],
      ]);
      S.frame((dt) => {
        if (!playing) return;
        if (clock >= 40) playing = false;
        else time.set(Math.min(40, clock + dt * 3));
      });
    }
    n26View(S, [0, 3.0, 13.5], [0, 2.6, 0], 8, 22);
  },
};

SIMS["n26-water-skin"] = {
  title: "The skin on water",
  run(S) {
    const { T, scene } = S,
      SEG = 120,
      WIDE = 5,
      DEEP = 3,
      FEET = [-1.5, -0.95, -0.35, 0.35, 0.95, 1.5], // where her six feet stand, across, from her middle
      depthZ = [0.35, -0.35, 0.35, -0.35, 0.35, -0.35],
      sheet = new T.Mesh(
        new T.PlaneGeometry(WIDE * 2, DEEP, SEG, 1),
        new T.MeshStandardMaterial({
          color: 0x2f86e0,
          transparent: true,
          opacity: 0.38,
          side: T.DoubleSide,
          depthWrite: false,
        }),
      ),
      top = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xbfe6ff })),
      topLine = new Float32Array((SEG + 1) * 3),
      dots = n26Balls(S, 34, 0x9cc9ff, 0.8),
      pull = [],
      body = simShape(T, new T.SphereGeometry(1, 16, 10), 0x2b2b2b, [0, 0, 0]),
      head = simShape(T, new T.SphereGeometry(0.2, 12, 8), 0x2b2b2b, [0, 0, 0]),
      legMat = simMat(T, 0x2b2b2b, 0.6),
      legs = FEET.map(() => new T.Mesh(new T.CylinderGeometry(0.04, 0.04, 1, 6), legMat)),
      pullNames = [
        life4Name(S, "Pulled all round", [-3.0, -1.5, 0.5], 0.4),
        life4Name(S, "Nothing above", [-3.0, 0.5, 0.5], 0.4),
      ],
      name = life4Name(S, "She: water strider", [0, 0, 0.5], 0.5);
    let soap = 0,
      pos = 0,
      line = "",
      shown = false;
    for (let i = 0; i < 7; i++) pull.push(simArrow(S, i < 4 ? 0x6bff8a : 0xffb04a, 0.045));
    scene.add(sheet, top, body, head, ...legs);
    top.geometry.setAttribute("position", new T.BufferAttribute(topLine, 3));
    top.frustumCulled = false;
    sheet.position.y = -DEEP / 2;
    sheet.userData.tint = new T.Color();
    life4Name(S, "Skin of the water", [3.6, 0.9, 0.5], 0.5);
    life4Name(S, "Pond water", [-3.4, -2.2, 0.5], 0.5);
    life4Name(S, "Not to scale", [3.4, -2.2, 0.5], 0.5);
    const sink = () => simEase(soap, 0.78, 0.95), // the skin gives way
      dent = () => (0.2 / Math.pow(1 - 0.75 * soap, 1.6)) * (1 - sink()), // how deep each foot presses
      surface = (x) => {
        let y = 0;
        FEET.forEach((f) => (y -= dent() * Math.exp(-(((x - pos - f) / 0.3) ** 2))));
        return y;
      },
      draw = () => {
        const attr = sheet.geometry.attributes.position;
        for (let i = 0; i <= SEG; i++) {
          const x = -WIDE + (i / SEG) * WIDE * 2,
            y = surface(x);
          attr.setXYZ(i, x, DEEP / 2 + y, 0);
          topLine.set([x, y, 0], i * 3);
        }
        attr.needsUpdate = true;
        top.geometry.attributes.position.needsUpdate = true;
        sheet.material.color.setHex(0x2f86e0).lerp(sheet.userData.tint.setHex(0xb8d65a), soap);
        const fall = sink() * 2.6,
          by = 0.62 - fall + (sink() ? 0 : -dent() * 0.8);
        body.position.set(pos, by, 0);
        body.scale.set(0.75, 0.2, 0.28);
        head.position.set(pos + 0.85, by + 0.03, 0);
        FEET.forEach((f, i) => {
          const a = new T.Vector3(pos + f * 0.3, by - 0.05, depthZ[i] * 0.3),
            b = new T.Vector3(pos + f, surface(pos + f) + 0.03 - fall, depthZ[i]);
          simLay(T, legs[i], a, b);
        });
        name.position.set(pos, by + 1.0, 0.5);
        // a row of surface molecules, and below it a row inside, to see what holds the skin together
        for (let i = 0; i < 17; i++) {
          const x = -WIDE + 0.4 + i * 0.6;
          dots.put(i, x, surface(x) - 0.12, 0, 0.14);
          dots.put(17 + i, x + 0.3, -0.75, 0, 0.14);
        }
        const spots = [
          [-4.1, -0.75, -0.9, 0], // inside, pulled all round
          [-4.1, -0.75, 0.9, 0],
          [-4.1, -0.75, 0, 0.9],
          [-4.1, -0.75, 0, -0.9],
          [-4.1, surface(-4.1) - 0.12, -0.9, 0], // at the top, with nothing above to pull
          [-4.1, surface(-4.1) - 0.12, 0.9, 0],
          [-4.1, surface(-4.1) - 0.12, 0, -0.9],
        ];
        pull.forEach((a, i) => {
          a.set(spots[i][0], spots[i][1], 0.3, spots[i][2], spots[i][3], 0);
          a.g.visible = shown;
        });
        pullNames.forEach((t) => (t.visible = shown));
        const now = sink() > 0.5 ? "sunk" : soap > 0.3 ? "soapy" : "clean";
        if (now === line) return;
        line = now;
        S.say(
          {
            clean:
              "Water particles pull on each other, which makes a stretchy skin on top. It holds her up: see the little dents under her feet.",
            soapy: "Soap weakens the pull, so the skin stretches more and the dents get deeper. Add a little more…",
            sunk: "The skin is too weak and she sinks. Keep soap out of ponds: it hurts the small beings who live there.",
          }[now],
        );
      };
    S.slider("Soap in the water", [0, 1, 0, 0.01], "", (v) => ((soap = v), draw()));
    S.slider("Where she stands", [-3, 3, 0, 0.05], "", (v) => ((pos = v), draw()));
    S.toggle("Show the pulls", false, (on) => ((shown = on), draw()));
    n26View(S, [0, 1.6, 11], [0, 0.3, 0], 6, 18);
  },
};

SIMS["n26-joined-vessels"] = {
  title: "Joined vessels: water finds its level",
  run(S) {
    const { T, scene } = S,
      TALL = 4.2,
      // how wide each vessel is at a height y above its own bottom
      shapes = [
        { name: "Wide jar", r: () => 1.05 },
        { name: "Thin tube", r: () => 0.32 },
        { name: "Funnel", r: (y) => 0.35 + 0.75 * (y / TALL) },
        { name: "Round flask", r: (y) => 0.4 + 0.75 * Math.sin(Math.PI * Math.min(y / 3.6, 1)) },
      ],
      XS = [-4.35, -1.45, 1.45, 4.35],
      glass = simMat(T, 0xcfe4ff, 0.2, { transparent: true, opacity: 0.2, side: T.DoubleSide, depthWrite: false }),
      wet = simMat(T, 0x2f86e0, 0.2, { transparent: true, opacity: 0.7 }),
      curve = (r, to) => Array.from({ length: Math.round(to / 0.1) + 1 }, (_, i) => new T.Vector2(r(i * 0.1), i * 0.1)),
      // the water in a vessel up to local height h: a shape turned round the middle
      fill = (r, h) => new T.LatheGeometry(curve(r, Math.max(h, 0.1)), 24),
      vessels = shapes.map(({ r, name }, i) => {
        const g = new T.Group(),
          water = new T.Mesh(fill(r, 0.1), wet);
        g.add(new T.Mesh(new T.LatheGeometry(curve(r, TALL), 24), glass), water);
        g.position.x = XS[i];
        scene.add(g);
        return { g, water, r, name, tag: life4Name(S, name, [XS[i], TALL + 0.9, 0], 0.5) };
      }),
      pipe = simRod(T, [XS[0], -0.3, 0], [XS[3], -0.3, 0], 0.13, simMat(T, 0x9aa7b8, 0.5)),
      hose = new T.Mesh(new T.CylinderGeometry(0.1, 0.1, 1, 8), simMat(T, 0x9aa7b8, 0.5)),
      level = simShape(T, new T.BoxGeometry(XS[3] - XS[0] + 3.2, 0.05, 0.05), 0xffe14d, [0, 0, 0.9]),
      levelName = life4Name(S, "Same height", [0, 0, 1.0], 0.5);
    let lift = 0,
      total = 16,
      line = "";
    scene.add(pipe, hose, level);
    life4Name(S, "Pipe joins them", [0, -1.1, 0], 0.5);
    // the water in vessel i, to height h above the ground, as a volume
    const volume = (v, bottom, h) => {
        let sum = 0;
        for (let y = 0.025; y < Math.min(h - bottom, TALL); y += 0.05) sum += Math.PI * v.r(y) ** 2 * 0.05;
        return sum;
      },
      draw = () => {
        const bottoms = [lift, 0, 0, 0],
          have = (h) => vessels.reduce((sum, v, i) => sum + volume(v, bottoms[i], h), 0),
          room = have(99) * 0.95,
          want = Math.min(total, room);
        let lo = 0,
          hi = TALL + lift;
        for (let k = 0; k < 24; k++) {
          const mid = (lo + hi) / 2;
          if (have(mid) < want) lo = mid;
          else hi = mid;
        }
        vessels.forEach((v, i) => {
          v.g.position.y = bottoms[i];
          simReshape(v.water, fill(v.r, Math.min(Math.max(lo - bottoms[i], 0.08), TALL)));
          v.water.visible = lo > bottoms[i] + 0.05;
          v.tag.position.y = TALL + bottoms[i] + 0.9;
        });
        const a = new T.Vector3(XS[0], -0.3, 0),
          b = new T.Vector3(XS[0], lift, 0);
        hose.visible = lift > 0.05;
        if (hose.visible) simLay(T, hose, a, b);
        level.position.y = lo;
        levelName.position.set(0, lo + 0.45, 1.0);
        const now = lift > 0.05 ? "lift" : "start";
        if (now === line) return;
        line = now;
        S.say(
          now === "start"
            ? "Water runs between the vessels until its top is at the same height in all of them, whatever their shape."
            : "Lift the jar: its water flows into the others. The tops still match, but now the jar can be empty!",
        );
      };
    S.slider("Water in all", [6, 26, 16, 0.5], "", (v) => ((total = v), draw()));
    S.slider("Lift the jar", [0, 2, 0, 0.05], "", (v) => ((lift = v), draw()));
    n26View(S, [0, 3.4, 16.5], [0, 2.6, 0], 8, 24);
  },
};

SIMS["n26-hydraulic-arm"] = {
  title: "A push that goes everywhere in water",
  run(S) {
    const { T, scene } = S,
      BAR = 3.6, // how long each barrel is
      R1 = 0.55, // the small piston
      X1 = -2.4,
      X2 = 2.2,
      PUSH = 2.4, // how far the small piston can go in
      glass = simMat(T, 0xcfe4ff, 0.2, { transparent: true, opacity: 0.22, side: T.DoubleSide, depthWrite: false }),
      wet = simMat(T, 0x2f86e0, 0.3, { transparent: true, opacity: 0.7 }),
      grey = simMat(T, 0xd8deea, 0.6),
      mk = (geo, mat, at) => simAt(new T.Mesh(geo, mat), ...at),
      barrels = [X1, X2].map((x) =>
        mk(new T.CylinderGeometry(1, 1, BAR + 0.3, 28, 1, true), glass, [x, (BAR - 0.3) / 2, 0]),
      ),
      waters = [X1, X2].map((x) => mk(new T.CylinderGeometry(1, 1, 1, 28), wet, [x, 0, 0])),
      pistons = [X1, X2].map((x) => mk(new T.CylinderGeometry(1, 1, 0.2, 28), grey, [x, 0, 0])),
      rod = mk(new T.CylinderGeometry(0.1, 0.1, 1.6, 10), grey, [X1, 0, 0]),
      brick = mk(new T.BoxGeometry(1.5, 0.8, 1), simMat(T, 0xb5563a, 0.8), [X2, 0, 0]),
      bubble = mk(new T.SphereGeometry(1, 14, 10), simMat(T, 0xffffff, 0.3), [(X1 + X2) / 2, -0.3, 0]),
      pipe = simRod(T, [X1, -0.3, 0], [X2, -0.3, 0], 0.17, glass),
      pipeWater = simRod(T, [X1, -0.3, 0], [X2, -0.3, 0], 0.13, wet),
      small = simArrow(S, 0xffb04a, 0.07),
      big = simArrow(S, 0x6bff8a, 0.07),
      smallName = life4Name(S, "", [X1, 0, 0], 0.5),
      bigName = life4Name(S, "", [X2 + 2, 0, 0], 0.5);
    let R2 = 1.1,
      push = 0.4,
      air = false,
      line = "";
    scene.add(...barrels, ...waters, ...pistons, rod, brick, pipe, pipeWater);
    scene.add(bubble);
    life4Name(S, "Small piston", [X1, BAR + 2.4, 0], 0.5);
    life4Name(S, "Big piston", [X2, BAR + 2.4, 0], 0.5);
    life4Name(S, "Water", [0, 1.4, 0.8], 0.5);
    const draw = () => {
      const area = (R2 / R1) ** 2,
        shown = push * PUSH,
        // air in the tube soaks up the first part of the push by squashing; then the rest goes on to the big piston
        squash = air ? Math.min(push / 0.6, 1) : 0,
        reach = air ? Math.max(0, push - 0.6 * 0.5) / 0.7 : push,
        up = Math.min(reach, 1) * PUSH * (R1 / R2) ** 2,
        y1 = BAR - 0.4 - shown,
        y2 = 0.5 + up;
      barrels[1].scale.set(R2, 1, R2);
      barrels[0].scale.set(R1, 1, R1);
      pistons[0].scale.set(R1, 1, R1);
      pistons[1].scale.set(R2, 1, R2);
      pistons[0].position.y = y1;
      pistons[1].position.y = y2;
      rod.position.y = y1 + 0.9;
      brick.position.y = y2 + 0.5;
      waters[0].scale.set(R1 * 0.98, y1 + 0.3, R1 * 0.98);
      waters[0].position.y = (y1 - 0.3) / 2;
      waters[1].scale.set(R2 * 0.98, y2 + 0.3, R2 * 0.98);
      waters[1].position.y = (y2 - 0.3) / 2;
      bubble.visible = air;
      bubble.scale.setScalar(0.3 * (1 - 0.65 * squash));
      small.set(X1, BAR + 1.6 - shown, 0, 0, -0.9, 0);
      big.set(X2 + R2 + 0.8, 0.6, 0, 0, Math.min(0.9 * area, 3.6), 0);
      smallName.position.set(X1 - 1.6, BAR + 1.0 - shown, 0);
      smallName.userData.set("Push × 1");
      bigName.userData.set(`Push × ${area.toFixed(1)}`);
      bigName.position.set(X2 + R2 + 1.6, 1.4, 0);
      const now = air ? "air" : push > 0.05 ? "water" : "start";
      if (now === line) return;
      line = now;
      S.say(
        {
          start: "Push the small piston. The push goes through the trapped water and lifts the big piston.",
          water:
            "Water cannot be squashed, so the push goes everywhere. The wide piston gets a bigger push, but moves less.",
          air: "With air in the tube, part of your push only squashes the air bubble. Less reaches the brick.",
        }[now],
      );
    };
    S.slider("Push the small piston", [0, 1, 0.4, 0.01], "", (v) => ((push = v), draw()));
    S.slider("Big piston width", [0.8, 1.6, 1.1, 0.02], "", (v) => ((R2 = v), draw()));
    S.toggle("Air in the tube", false, (on) => ((air = on), draw()));
    n26View(S, [0, 3.0, 13], [0, 2.7, 0], 7, 20);
  },
};

SIMS["n26-why-it-cools"] = {
  title: "Why drying cools the water",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(3),
      N = 80,
      W = 2.4, // half the width of the water
      H = 3.0, // how deep it is
      X0 = -1.3, // where the glass stands
      GAUGE = 4.1,
      ROOM = 2.2, // how tall the gauge bar is when the water is as warm as the room
      slow = new T.Color(0x2f6bd8),
      fast = new T.Color(0xff4a2b),
      tint = new T.Color(),
      wet = n26Balls(S, N, 0x4a8fe0),
      mist = n26Balls(S, 30, 0xffffff, 0.7),
      parts = Array.from({ length: N }, () => ({
        x: (rnd() * 2 - 1) * W,
        y: rnd() * H,
        z: (rnd() - 0.5) * 0.7,
        E: 1,
        a: rnd() * 6.283,
      })),
      away = Array.from({ length: 30 }, () => ({ x: 0, y: 0, vx: 0, vy: 0, life: 0 })),
      oil = simShape(T, new T.BoxGeometry(W * 2, 0.3, 1.2), 0xe8c33a, [X0, H + 0.15, 0], {
        transparent: true,
        opacity: 0.8,
      }),
      bar = simShape(T, new T.BoxGeometry(0.6, 1, 0.6), 0x2f6bd8, [GAUGE, 0, 0]),
      oilName = life4Name(S, "Oil lid", [X0, H + 0.9, 0.8], 0.5);
    n26Glass(S, [W * 2, H + 0.6, 1.2], [X0, 0]);
    n26Water(S, [W * 2, H, 1.2], [X0, 0]);
    scene.add(oil, bar, simShape(T, new T.BoxGeometry(1.1, 0.05, 0.1), 0xffffff, [GAUGE, ROOM, 0]));
    life4Name(S, "Warmth: average", [GAUGE, ROOM + 1.2, 0], 0.5);
    life4Name(S, "As in the room", [GAUGE, ROOM + 0.55, 0], 0.4);
    life4Name(S, "Flying off as vapour", [X0 - 0.2, H + 1.5, 0.8], 0.5);
    life4Name(S, "Fast = red, slow = blue", [X0, -0.8, 0.8], 0.45);
    life4Name(S, "Drawn too big", [GAUGE, -0.8, 0], 0.4);
    let lid = false,
      wind = 0.4,
      next = 0,
      line = "";
    const draw = () => {
        let sum = 0;
        parts.forEach((p, i) => {
          wet.put(i, X0 + p.x, p.y, p.z, 0.11);
          wet.tint(i, tint.copy(slow).lerp(fast, simClamp((p.E - 0.2) / 3)));
          sum += p.E;
        });
        away.forEach((v, i) => mist.put(i, X0 + v.x, v.y, 0, v.life > 0 ? 0.09 * simClamp(v.life) : 0));
        const mean = sum / N;
        bar.scale.y = ROOM * mean;
        bar.position.y = (ROOM * mean) / 2;
        bar.material.color.copy(slow).lerp(fast, simClamp((mean - 0.4) / 0.7));
        oil.visible = oilName.visible = lid;
        const now = lid ? "lid" : "open";
        if (now === line) return;
        line = now;
        S.say(
          now === "lid"
            ? "With the oil lid nothing flies off, so the water warms back up. One particle has no temperature: the bar is an average."
            : "The fastest particles at the top fly off as vapour. The slower ones are left, so the water cools: the bar falls.",
        );
      },
      step = (dt) => {
        for (const p of parts) {
          const sp = 2 * Math.sqrt(p.E);
          p.x += Math.cos(p.a) * sp * dt;
          p.y += Math.sin(p.a) * sp * dt;
          p.E += (1 - p.E) * 0.05 * dt; // the room warms the water
          if (Math.abs(p.x) > W) (p.x = Math.sign(p.x) * (2 * W - Math.abs(p.x))), (p.a = Math.PI - p.a);
          if (p.y < 0) (p.y = -p.y), (p.a = -p.a);
          if (p.y > H) {
            if (!lid && p.E > 1.6 && rnd() < wind * 1.5) {
              // the fastest ones at the top get away: the water loses them, and their share of the heat
              const v = away[next++ % away.length];
              Object.assign(v, { x: p.x, y: H, vx: Math.cos(p.a) * 0.7, vy: 0.8 + sp * 0.3, life: 3 });
              Object.assign(p, { y: rnd() * 0.5, E: 1 });
            } else (p.y = 2 * H - p.y), (p.a = -p.a);
          }
          if (rnd() < 5 * dt) {
            const q = parts[Math.floor(rnd() * N)],
              all = p.E + q.E,
              share = rnd();
            p.E = all * share;
            q.E = all - p.E;
            p.a = rnd() * 6.283;
            q.a = rnd() * 6.283;
          }
        }
        for (const v of away) if (v.life > 0) (v.x += v.vx * dt), (v.y += v.vy * dt), (v.life -= dt * 0.35);
        draw();
      };
    S.slider("Wind over the glass", [0, 1, 0.4, 0.05], "", (v) => (wind = v));
    S.toggle("Oil lid", false, (on) => ((lid = on), draw()));
    n26Time(S, step, 0.3);
    for (let k = 0; k < 300; k++) step(0.03);
    n26View(S, [0, 2.8, 13], [1.0, 2.0, 0], 7, 22);
  },
};

SIMS["n26-dew-point"] = {
  title: "Why a cold glass gets wet outside",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(19),
      R = 1.1, // the glass
      TALL = 3.2,
      NV = 140, // the most vapour particles drawn
      ND = 130, // the most drops on the glass
      glassMat = simMat(T, 0xcfe4ff, 0.15, { transparent: true, opacity: 0.22, side: T.DoubleSide, depthWrite: false }),
      glass = simShape(T, new T.CylinderGeometry(R, R * 0.9, TALL, 28, 1, true), 0xcfe4ff, [0, TALL / 2, 0]),
      water = simShape(T, new T.CylinderGeometry(R * 0.97, R * 0.88, TALL * 0.75, 28), 0x3d8fe0, [0, TALL * 0.375, 0], {
        transparent: true,
        opacity: 0.55,
      }),
      air = n26Balls(S, NV, 0xbfe3ff, 0.55),
      drops = n26Balls(S, ND, 0xf2fbff, 0.9),
      vapour = Array.from({ length: NV }, () => ({
        x: (rnd() * 2 - 1) * 5,
        y: rnd() * 5,
        z: (rnd() * 2 - 1) * 2,
        a: rnd() * 6.283,
        b: rnd() * 3.14,
      })),
      onGlass = [], // where each drop sits: angle round the glass and height
      glassName = life4Name(S, "", [0, TALL + 0.6, 0], 0.5),
      dewName = life4Name(S, "", [0, TALL + 1.5, 0], 0.5);
    glass.material = glassMat;
    scene.add(glass, water);
    life4Name(S, "Vapour (unseen)", [-3.6, 0.7, 0.8], 0.45);
    life4Name(S, "Drops on the glass", [3.3, 1.2, 1.5], 0.45);
    life4Name(S, "Example numbers", [0, -0.7, 1.2], 0.45);
    let cold = 8,
      warm = 28,
      damp = 60,
      line = "";
    const dew = () => {
        const g = Math.log(damp / 100) + (17.62 * warm) / (243.12 + warm);
        return (243.12 * g) / (17.62 - g);
      },
      vapourCount = () =>
        Math.round(simClamp(((damp / 100) * 6.112 * Math.exp((17.62 * warm) / (243.12 + warm))) / 66) * NV),
      draw = () => {
        const n = vapourCount();
        vapour.forEach((v, i) => air.put(i, v.x, v.y, v.z, i < n ? 0.13 : 0));
        for (let i = 0; i < ND; i++) {
          const d = onGlass[i];
          drops.put(
            i,
            ...(d ? [Math.cos(d[0]) * (R + 0.03), d[1], Math.sin(d[0]) * (R + 0.03)] : [0, -9, 0]),
            d ? 0.06 : 0,
          );
        }
        const td = dew(),
          mist = cold < td;
        glassName.userData.set(`Glass: ${Math.round(cold)}°C`);
        dewName.userData.set(`Dew point: ${Math.round(td)}°C`);
        const now = mist ? "mist" : "dry";
        if (now === line) return;
        line = now;
        S.say(
          mist
            ? "The glass is colder than the dew point, so vapour that touches it turns back into water drops. Warm, damp air has more vapour."
            : "The glass is warmer than the dew point, so vapour just bounces off. Make the glass colder or the air damper!",
        );
      },
      step = (dt) => {
        const n = vapourCount(),
          td = dew(),
          target = Math.round(ND * simSpan(td - cold, 0, 12));
        for (let i = 0; i < n; i++) {
          const v = vapour[i];
          v.a += (rnd() - 0.5) * 3 * dt * 6;
          v.b += (rnd() - 0.5) * 3 * dt * 6;
          v.x += Math.cos(v.a) * Math.sin(v.b) * 1.4 * dt * 2;
          v.y += Math.cos(v.b) * 1.4 * dt * 2;
          v.z += Math.sin(v.a) * Math.sin(v.b) * 1.4 * dt * 2;
          if (Math.abs(v.x) > 5) v.x = Math.sign(v.x) * 5 - (v.x - Math.sign(v.x) * 5);
          if (v.y < 0 || v.y > 5) (v.y = v.y < 0 ? -v.y : 10 - v.y), (v.b = Math.PI - v.b);
          if (Math.abs(v.z) > 2) v.z = Math.sign(v.z) * 2;
          const rad = Math.hypot(v.x, v.z);
          if (v.y < TALL && rad < R + 0.3) {
            if (cold < td && onGlass.length < target) {
              onGlass.push([Math.atan2(v.z, v.x), v.y]);
              v.x = (rnd() < 0.5 ? -1 : 1) * 4.8;
            } else {
              v.x = (v.x / (rad || 1)) * (R + 0.2);
              v.z = (v.z / (rad || 1)) * (R + 0.2);
            }
          }
        }
        // when the glass warms, the drops dry up again
        if (onGlass.length > target) onGlass.splice(0, Math.ceil(dt * 20));
        draw();
      };
    S.slider("Glass temperature", [0, 30, 8, 1], "°C", (v) => ((cold = v), draw()));
    S.slider("Room warmth", [15, 40, 28, 1], "°C", (v) => ((warm = v), draw()));
    S.slider("Air dampness", [20, 95, 60, 1], "%", (v) => ((damp = v), draw()));
    n26Time(S, step, 0.3);
    for (let k = 0; k < 300; k++) step(0.03);
    n26View(S, [0, 3.6, 13.5], [0, 2.2, 0], 8, 22);
  },
};

SIMS["n26-kettle-cloud"] = {
  title: "Steam you cannot see, and the cloud you can",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(23),
      N = 170,
      START = [-2.4, 2.2], // where the steam leaves the spout
      vap = n26Balls(S, N, 0x9cc9ff, 0.55),
      cloud = n26Balls(S, N, 0xffffff, 0.85),
      grey = simMat(T, 0xb8c0cc, 0.4),
      parcels = Array.from({ length: N }, (_, i) => ({
        at: i / N,
        ox: rnd() - 0.5,
        oz: rnd() - 0.5,
        big: 0.8 + rnd() * 0.5,
      })),
      vapName = life4Name(S, "Unseen vapour", [0, 0, 0], 0.5),
      cloudName = life4Name(S, "Cloud: tiny drops", [0, 0, 0], 0.5);
    let room = 18,
      amount = 0.7,
      slide = 0,
      line = "";
    scene.add(simAt(new T.Mesh(new T.CylinderGeometry(0.9, 1.1, 1.8, 20), grey), -4.2, 0.9, 0));
    scene.add(simAt(new T.Mesh(new T.CylinderGeometry(0.13, 0.22, 1.5, 12), grey), -3.1, 1.75, 0));
    scene.children[scene.children.length - 1].rotation.z = -1.0;
    scene.add(simAt(new T.Mesh(new T.TorusGeometry(0.7, 0.09, 8, 20, Math.PI), grey), -4.9, 1.1, 0));
    scene.children[scene.children.length - 1].rotation.z = Math.PI / 2 + 0.2;
    scene.add(simAt(new T.Mesh(new T.SphereGeometry(0.9, 16, 8, 0, 6.283, 0, 0.5), grey), -4.2, 1.7, 0));
    life4Name(S, "Kettle", [-4.2, -0.5, 0.8], 0.5);
    life4Name(S, "Spout", [-3.0, 3.2, 0.8], 0.45);
    life4Name(S, "Drawn too big", [3.5, -0.5, 0], 0.45);
    // along the steam's way (0 at the spout, 1 far off) where it is, and the sizes
    const way = (s) => [START[0] + 5.6 * s, START[1] + 2.2 * Math.pow(s, 0.75)],
      // the steam is vapour at first; it turns to drops when the room's air has cooled it, and the drops dry up again
      edges = () => [0.1 + (room - 5) * 0.005, 0.92 - (room - 5) * 0.02 + 0.3 * (amount - 0.7)],
      draw = () => {
        const [a, b] = edges();
        parcels.forEach((p, i) => {
          const s = (p.at + slide) % 1,
            [x, y] = way(s),
            spread = 0.1 + s * 1.0,
            show = i / N < 0.3 + 0.7 * amount,
            drop = show && s > a && s < b,
            fade = drop ? 1 - simSpan(s, b - 0.12, b) : 1;
          vap.put(i, x + p.ox * spread * 0.4, y + p.oz * spread, p.oz * spread, show && !drop && s < 0.95 ? 0.12 : 0);
          cloud.put(
            i,
            x + p.ox * spread,
            y + p.oz * spread * 0.6,
            p.oz * spread,
            drop ? (0.18 + 0.3 * s) * p.big * fade : 0,
          );
        });
        const mid = way(Math.max(a, 0.02) / 2),
          cl = way((a + Math.max(a, b)) / 2);
        vapName.position.set(mid[0], mid[1] - 0.9, 0.8);
        cloudName.position.set(cl[0], cl[1] + 1.4, 0.8);
        cloudName.visible = b > a + 0.03;
        const now = b > a + 0.03 ? "cloud" : "none";
        if (now === line) return;
        line = now;
        S.say(
          now === "cloud"
            ? "Right at the spout the steam is unseen vapour. A little further out it cools into tiny drops: those make the white cloud."
            : "In a very warm room the air cannot cool the steam enough, so almost no cloud forms. The vapour stays unseen!",
        );
      };
    S.slider("Room warmth", [0, 40, 18, 1], "°C", (v) => ((room = v), draw()));
    S.slider("Steam", [0.2, 1, 0.7, 0.05], "", (v) => ((amount = v), draw()));
    n26Time(S, (dt) => ((slide += dt * 0.1), draw()), 0.4);
    n26View(S, [0, 2.8, 13.5], [0.5, 2.3, 0], 8, 22);
  },
};

SIMS["n26-smell-spread"] = {
  title: "How a smell crosses a room",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(31),
      N = 240,
      LONG = 5, // half the length of the room
      WIDE = 2.6,
      TALL = 2.4,
      dots = n26Balls(S, N, 0xffa23a, 0.8),
      bits = Array.from({ length: N }, () => ({
        x: -4 + (rnd() - 0.5) * 0.3,
        y: 0.9 + (rnd() - 0.5) * 0.3,
        z: (rnd() - 0.5) * 0.3,
      })),
      grey = simMat(T, 0x4a5568, 0.8),
      you = life4Name(S, "", [4, 3.4, 0], 0.55);
    n26Glass(S, [LONG * 2, TALL, WIDE * 2], [0, 0], 0x6f84b0);
    scene.add(simShape(T, new T.BoxGeometry(LONG * 2, 0.1, WIDE * 2), 0x2b3550, [0, -0.05, 0]));
    // the incense stick, and a child standing at the far end
    scene.add(simShape(T, new T.CylinderGeometry(0.04, 0.04, 0.9, 8), 0xb5834a, [-4, 0.45, 0]));
    scene.add(simShape(T, new T.CylinderGeometry(0.3, 0.3, 1.1, 12), 0x3d8fe0, [4, 0.55, 0]));
    scene.add(simShape(T, new T.SphereGeometry(0.3, 14, 10), 0xe0b080, [4, 1.4, 0]));
    scene.add(simAt(new T.Mesh(new T.BoxGeometry(0.01, 0.01, 0.01), grey), 0, -9, 0));
    life4Name(S, "Incense", [-4, 3.0, 0], 0.5);
    life4Name(S, "Smell particles", [0, 3.4, 0], 0.5);
    life4Name(S, "Drawn too big", [-3.2, -0.9, 1.2], 0.45);
    life4Name(S, "Time sped up", [3.2, -0.9, 1.2], 0.45);
    let warm = 20,
      fan = 0,
      line = "";
    const draw = () => {
        bits.forEach((b, i) => dots.put(i, b.x, b.y, b.z, 0.12));
        const near = bits.filter((b) => Math.hypot(b.x - 4, b.z) < 1.4 && b.y < 2).length,
          smelt = near > 3;
        you.userData.set(smelt ? "You smell it!" : "You");
        const now = smelt ? "smelt" : fan > 0.3 ? "fan" : warm > 30 ? "warm" : "wait";
        if (now === line) return;
        line = now;
        S.say(
          {
            wait: "The smell particles bump about and drift apart by themselves. Across a room that takes very long without any air moving.",
            fan: "A fan carries the smell along much faster than bumping alone. This is why a breeze brings smells.",
            warm: "In warm air the particles move faster, so the smell spreads quicker.",
            smelt: "The smell has reached you! Air in a real room always moves a little, so this happens in minutes.",
          }[now],
        );
      },
      step = (dt) => {
        const hop = 0.9 * Math.sqrt(((273 + warm) / 293) * dt);
        for (const b of bits) {
          b.x += n26Bell(rnd) * hop + fan * 2.2 * dt;
          b.y += n26Bell(rnd) * hop * 0.7;
          b.z += n26Bell(rnd) * hop;
          for (const [k, lim, lo] of [
            ["x", LONG, -LONG],
            ["y", TALL, 0],
            ["z", WIDE, -WIDE],
          ]) {
            if (b[k] > lim) b[k] = 2 * lim - b[k];
            if (b[k] < lo) b[k] = 2 * lo - b[k];
            b[k] = simClamp(b[k], lo, lim);
          }
        }
        draw();
      };
    S.slider("Fan", [0, 1, 0, 0.05], "", (v) => ((fan = v), draw()));
    S.slider("Room warmth", [10, 40, 20, 1], "°C", (v) => ((warm = v), draw()));
    n26Time(S, step, 0.5);
    for (let k = 0; k < 80; k++) step(0.05);
    n26View(S, [0, 7.5, 13], [0, 0.8, 0], 8, 22);
  },
};

SIMS["n26-round-drops"] = {
  title: "Why drops are round",
  run(S) {
    const { T, scene } = S,
      MM = 0.55, // one millimetre in the picture
      CAP = 2.7, // water's skin only holds a drop up to about this thick (mm, times a share for the angle)
      surfaces = [
        { name: "Waxy leaf", angle: 140, color: 0x4f8f4a },
        { name: "Clean glass", angle: 35, color: 0x8fb5c9 },
        { name: "Lotus leaf", angle: 160, color: 0x2f7f55 },
      ],
      mat = simMat(T, 0x58b6ff, 0.1, { transparent: true, opacity: 0.8 }),
      drop = new T.Mesh(new T.BufferGeometry(), mat),
      floor = simShape(T, new T.BoxGeometry(9, 0.3, 4), surfaces[0].color, [0, -0.15, 0]),
      sizeName = life4Name(S, "", [0, 0, 1.2], 0.5),
      angleName = life4Name(S, "", [3.2, 1.4, 1.2], 0.5);
    scene.add(drop, floor);
    life4Name(S, "Water drop", [-3.2, 1.4, 1.2], 0.5);
    life4Name(S, "Surface", [-3.2, -0.9, 1.2], 0.5);
    life4Name(S, "Side view", [3.2, -0.9, 1.2], 0.45);
    let pick = 0,
      size = 1.5,
      soap = false,
      note = "";
    const angle = () => surfaces[pick].angle * (soap ? 0.4 : 1),
      draw = () => {
        floor.material.color.setHex(surfaces[pick].color);
        // the drop is a slice of a ball: as thick as its angle makes it, but never thicker than the weight allows
        const th = (angle() * Math.PI) / 180,
          vol = (4 / 3) * Math.PI * size ** 3,
          ball = Math.cbrt((3 * vol) / (Math.PI * (2 + Math.cos(th)) * (1 - Math.cos(th)) ** 2)),
          thick = Math.min(ball * (1 - Math.cos(th)), CAP * 2 * Math.sin(th / 2)),
          wide = Math.sqrt(Math.max(0, (6 * vol) / (Math.PI * thick) - thick * thick) / 3),
          ro = (wide * wide + thick * thick) / (2 * thick),
          pts = Array.from({ length: 41 }, (_, i) => {
            const y = (i / 40) * thick;
            return new T.Vector2(i ? Math.sqrt(Math.max(0, ro * ro - (y - (thick - ro)) ** 2)) : wide, y);
          });
        simReshape(drop, new T.LatheGeometry(pts, 36));
        drop.scale.setScalar(MM);
        sizeName.position.set(0, thick * MM + 0.8, 1.2);
        sizeName.userData.set(`${(size * 2).toFixed(1)} mm across`);
        angleName.userData.set(`Edge angle: ${Math.round((2 * Math.atan(thick / wide) * 180) / Math.PI)}°`);
        const now = soap ? "soap" : thick < ball * (1 - Math.cos(th)) - 0.01 ? "big" : "round";
        if (now === note) return;
        note = now;
        S.say(
          {
            round: "Water's skin pulls a small drop into a round ball. Raindrops are round too, never tear-shaped.",
            big: "A big drop is squashed flat by its own weight. Try a smaller one, or a different surface.",
            soap: "Soap weakens water's skin, so the drop gives up being a ball and spreads out.",
          }[now],
        );
      };
    S.slider("Drop size", [0.4, 5, 1.5, 0.05], "", (v) => ((size = v), draw()));
    S.buttons(surfaces.map((s, i) => [s.name, () => ((pick = i), draw())]));
    S.toggle("Soap", false, (on) => ((soap = on), draw()));
    n26View(S, [0, 2.4, 11], [0, 1.1, 0], 6, 18);
  },
};

SIMS["n26-foam-angles"] = {
  title: "Soap films meet at 120°",
  run(S) {
    const { T, scene } = S,
      posts = [new T.Vector3(-3.5, 0, 1.8), new T.Vector3(3.5, 0, 1.8), new T.Vector3(0, 0, -3.2)],
      films = posts.map(() =>
        simAt(
          new T.Mesh(
            new T.PlaneGeometry(1, 2),
            new T.MeshStandardMaterial({
              color: 0x9be0ff,
              transparent: true,
              opacity: 0.45,
              side: T.DoubleSide,
              depthWrite: false,
            }),
          ),
          0,
          1,
          0,
        ),
      ),
      middle = simShape(T, new T.CylinderGeometry(0.05, 0.05, 2, 8), 0xffe14d, [0, 1, 0]),
      angles = posts.map(() => life4Name(S, "", [0, 0.1, 0], 0.55)),
      meet = life4Name(S, "Meeting line", [0, 2.6, 0], 0.5),
      names = ["Post A", "Post B", "Post C"].map((t) => life4Name(S, t, [0, 2.6, 0], 0.5));
    scene.add(...films, middle, simShape(T, new T.BoxGeometry(11, 0.2, 9), 0x2b3550, [0, -0.1, 0]));
    posts.forEach((p) =>
      scene.add(simShape(T, new T.CylinderGeometry(0.12, 0.12, 2.2, 10), 0xc9d3e6, [p.x, 1.1, p.z])),
    );
    life4Name(S, "Soap film", [-2.2, 1.9, 2.6], 0.5);
    let line = "";
    const joint = new T.Vector3(),
      draw = () => {
        // the soap pulls the films as short as they can be: the spot with the least film in all
        joint
          .set(0, 0, 0)
          .add(posts[0])
          .add(posts[1])
          .add(posts[2])
          .multiplyScalar(1 / 3);
        for (let k = 0; k < 80; k++) {
          const w = posts.map((p) => 1 / Math.max(0.02, p.distanceTo(joint)));
          joint.set(0, 0, 0);
          posts.forEach((p, i) => joint.addScaledVector(p, w[i]));
          joint.multiplyScalar(1 / (w[0] + w[1] + w[2]));
        }
        const dirs = posts.map((p) => new T.Vector3().subVectors(p, joint).setY(0));
        films.forEach((f, i) => {
          const d = dirs[i],
            len = Math.max(d.length(), 0.001);
          f.position.set(joint.x + d.x / 2, 1, joint.z + d.z / 2);
          f.scale.x = len;
          f.rotation.y = -Math.atan2(d.z, d.x);
          names[i].position.set(posts[i].x, 2.9, posts[i].z);
        });
        middle.position.set(joint.x, 1, joint.z);
        meet.position.set(joint.x, 2.6, joint.z + 0.4);
        // each wedge between two films, and how wide it is
        const wedge = [
          [0, 1],
          [1, 2],
          [2, 0],
        ].map(([i, j]) => {
          const a = dirs[i].clone().normalize(),
            b = dirs[j].clone().normalize(),
            deg = (Math.acos(simClamp(a.dot(b), -1, 1)) * 180) / Math.PI;
          return { deg, at: a.add(b).normalize().multiplyScalar(1.3).add(joint) };
        });
        wedge.forEach((w, i) => {
          angles[i].position.set(w.at.x, 0.2, w.at.z);
          angles[i].userData.set(`${Math.round(w.deg)}°`);
        });
        const flat = dirs.some((d) => d.length() < 0.05),
          now = flat ? "pinned" : "even";
        if (now === line) return;
        line = now;
        S.say(
          now === "even"
            ? "Soap films pull as short as they can. Three films always meet at 120°, however you move the posts."
            : "Post C is so close that the meeting line slides onto it. Only two films meet there now: pull it back out!",
        );
      };
    S.slider("Move post C across", [-5, 5, 0, 0.1], "", (v) => ((posts[2].x = v), draw()));
    S.slider("Move post C back", [-6, 0, -3.2, 0.1], "", (v) => ((posts[2].z = v), draw()));
    n26View(S, [7, 11, 9], [0, 0, -0.6], 8, 22);
  },
};
