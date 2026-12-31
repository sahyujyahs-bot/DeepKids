/* 3D scenes, group "next28": rivers, the water cycle and clouds (lists: app/content/3d_sims/batch10.md). Engine and the way a
   scene is written: 12-sim-engine.js. Reuses name tags and the view lift (life4Name, life4Lift in 12-sims-life4.js), the
   shared pieces (12-sims-00-shared.js) and waveDots (12-sims-waves.js). */

const N28_WATER = 0x3d8fd6;
// a flat ribbon through points [[x, z], …] that is redrawn in place: set(points, half width, height)
const n28Ribbon = (T, max, material) => {
  const geo = new T.BufferGeometry(),
    pos = new Float32Array(max * 6),
    idx = [];
  for (let i = 0; i < max - 1; i++) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2);
  geo.setAttribute("position", new T.BufferAttribute(pos, 3));
  geo.setIndex(idx);
  geo.setDrawRange(0, 0);
  const mesh = new T.Mesh(geo, material);
  mesh.frustumCulled = false;
  return {
    mesh,
    set(pts, w, y = 0) {
      pts.forEach(([x, z], i) => {
        const [x0, z0] = pts[Math.max(0, i - 1)],
          [x1, z1] = pts[Math.min(pts.length - 1, i + 1)],
          len = Math.hypot(x1 - x0, z1 - z0) || 1,
          nx = (-(z1 - z0) / len) * w,
          nz = ((x1 - x0) / len) * w;
        pos.set([x - nx, y, z - nz, x + nx, y, z + nz], i * 6);
      });
      geo.attributes.position.needsUpdate = true;
      geo.setDrawRange(0, (pts.length - 1) * 6);
    },
  };
};
// a see-through sheet of water (or anything flat) as a plain mesh
const n28Sheet = (T, w, d, color, opacity, [x, y, z]) =>
  simShape(T, new T.PlaneGeometry(w, d).rotateX(-Math.PI / 2), color, [x, y, z], {
    transparent: true,
    opacity,
    side: T.DoubleSide,
  });
// a box standing on the ground at [x, z] whose base is at height y
const n28Block = (T, [w, h, d], color, [x, y, z]) => simShape(T, new T.BoxGeometry(w, h, d), color, [x, y + h / 2, z]);
// a little house with a roof (base at height y)
const n28House = (T, [x, y, z], wall = 0xe8d9b5, roof = 0xb04a38) => {
  const g = new T.Group();
  g.add(n28Block(T, [0.5, 0.36, 0.5], wall, [0, 0, 0]));
  g.add(simShape(T, new T.ConeGeometry(0.42, 0.28, 4), roof, [0, 0.5, 0]));
  g.children[1].rotation.y = Math.PI / 4;
  g.position.set(x, y, z);
  return g;
};
// a round tree (base at height y)
const n28Tree = (T, [x, y, z], size = 1) => {
  const g = new T.Group();
  g.add(simShape(T, new T.CylinderGeometry(0.04, 0.05, 0.3, 6), 0x6b4a2b, [0, 0.15, 0]));
  g.add(simShape(T, new T.SphereGeometry(0.22, 10, 8), 0x3f8a3c, [0, 0.42, 0]));
  g.position.set(x, y, z);
  g.scale.setScalar(size);
  return g;
};

/* water.rivers: the tray river. A sand tray tilted so the water runs one way. This is a drawn model, not a physics run: the
   channel is cut along a path that bends round a rock, deeper with time, tilt and pouring, and the sand it cuts out is
   dropped as a fan where the tray goes flat (so what is dug and what is dropped match). */
const N28_TRAY = { NX: 32, NZ: 40, POOL: 8, CELL: 0.25 };
// the sand height at row r, column c: tilted sand, the channel cut into it, the fan dropped in the pool
const n28TrayLand = (tilt, pour, time, rock, r, c) => {
  const { NX, NZ, POOL, CELL } = N28_TRAY,
    k = simEase(time, 0, 100),
    mid = (rr) => NX / 2 + 2.5 * k * Math.sin(rr * 0.22) + (rock ? 4 * Math.exp(-(((rr - 15.5) / 3) ** 2)) : 0),
    width = 0.9 + 0.25 * pour + 0.5 * k,
    depth = k * simClamp(0.08 + 0.02 * tilt + 0.04 * pour, 0, 0.5),
    give = k * (depth / 0.5) * (0.5 + 0.2 * pour),
    lip = NZ - POOL,
    flat = r < lip ? 0.02 + (lip - r) * Math.tan((tilt * Math.PI) / 180) * CELL : -0.3,
    cut = r < lip + 2 ? depth * Math.exp(-(((c - mid(r)) / width) ** 2)) * (r < 1 ? 0.3 : 1) : 0,
    dr = (r - lip) * 0.8,
    dc = c - mid(lip),
    R = 2 + 7 * Math.sqrt(give),
    fan = r >= lip ? (0.1 + 1.2 * give) * Math.max(0, 1 - Math.hypot(dr, dc) / R) ** 1.4 : 0;
  return {
    y: flat - cut + fan,
    wet: cut > 0.012 || (r < 2 && Math.abs(c - mid(r)) < 1.2) || Math.abs(c - mid(r)) < 0.6,
  };
};
SIMS["river-tray"] = {
  title: "The tray river",
  run(S) {
    const { T, scene, camera } = S,
      { NX, NZ, POOL } = N28_TRAY,
      geo = new T.PlaneGeometry(8, 10, NX, NZ).rotateX(-Math.PI / 2),
      pos = geo.attributes.position,
      col = new Float32Array(pos.count * 3),
      paint = new T.Color(),
      sand = new T.Color(0xdcc28f),
      wetSand = new T.Color(0x8d99a0),
      blue = new T.Color(N28_WATER),
      stone = new T.Group(),
      rockTag = life4Name(S, "Rock", [0, 1.5, -1.1]);
    let tilt = 10,
      pour = 2,
      rock = false,
      time = 45,
      clock = 0,
      slider;
    geo.setAttribute("color", new T.BufferAttribute(col, 3));
    scene.add(new T.Mesh(geo, new T.MeshStandardMaterial({ vertexColors: true, roughness: 1, flatShading: true })));
    scene.add(
      simShape(T, new T.BoxGeometry(8.3, 0.35, 10.3), 0x8a5a36, [0, -0.65, 0]),
      n28Sheet(T, 8, (POOL / NZ) * 10, N28_WATER, 0.5, [0, 0, 5 - ((POOL / NZ) * 10) / 2]),
      stone,
    );
    [
      [-0.2, 0.5, 0.45],
      [0.15, 0.3, 0.38],
      [-0.05, 0.12, 0.34],
    ].forEach(([x, y, r]) => stone.add(simShape(T, new T.SphereGeometry(r, 6, 4), 0x777777, [x, y, 0.1 * y])));
    const draw = () => {
      for (let i = 0; i < pos.count; i++) {
        const { y, wet } = n28TrayLand(tilt, pour, time, rock, Math.floor(i / (NX + 1)), i % (NX + 1));
        pos.setY(i, y);
        paint.copy(sand);
        if (wet) paint.lerp(wetSand, 0.2).lerp(blue, 0.65);
        col.set([paint.r, paint.g, paint.b], i * 3);
      }
      pos.needsUpdate = geo.attributes.color.needsUpdate = true;
      geo.computeVertexNormals();
      const top = 0.02 + (NZ - POOL - 15.5) * Math.tan((tilt * Math.PI) / 180) * 0.25;
      stone.visible = rockTag.visible = rock;
      stone.position.set(0, top, -1.1);
      rockTag.position.set(0, top + 1.5, -1.1);
      S.say(
        `${time < 12 ? "Water runs down the steepest way and picks up sand." : time < 60 ? "The water has cut a channel and carries sand down." : "Where the tray goes flat the water slows and drops its sand: a delta."} ${tilt > 14 ? "Steep tray: fast water cuts deep." : tilt < 7 ? "Gentle tray: slow water, shallow cut." : "A tray model: real rivers have more."}`,
      );
    };
    life4Name(S, "Water in", [0, 1.7, -5.5]);
    life4Name(S, "Sand tray", [-3.2, 0.7, -2.6]);
    life4Name(S, "Sand drops here", [0, 0.6, 3.5]);
    life4Name(S, "Water pool", [0, 0.2, 5.6]);
    life4Name(S, "Tray model", [3.1, 0.2, 6.6], 0.5);
    S.slider("Tilt", [4, 20, 10, 1], "°", (v) => ((tilt = v), draw()));
    S.slider("Pour", [1, 4, 2, 1], "", (v) => ((pour = v), draw()));
    S.toggle("Add a rock", false, (on) => ((rock = on), draw()));
    slider = S.slider("Time", [0, 100, 45, 1], "", (v) => ((time = v), draw()));
    // the water keeps running on its own (the child steps it with the slider when motion is off)
    S.frame((dt) => {
      if (S.calm || time >= 100) return;
      clock += dt;
      if (clock > 0.2) (clock = 0), slider.set(time + 1);
    });
    camera.position.set(0, 10, 14);
    S.orbit.target.set(0, 0.2, 1);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    life4Lift(S);
  },
};

/* water.rivers: a bend that walks, then is cut off. The river's path is a curve whose swing grows with the years; when two
   bends nearly touch the river takes the short way and the old bend is left as an ox-bow lake. Drawn from above. */
// the river's centre line when its bends swing `swing` (radians): heading = swing × sin, followed step by step
const n28Meander = (swing) => {
  const N = 240,
    pts = [];
  let x = 0,
    z = 0;
  for (let i = 0; i <= N; i++) {
    pts.push([x, z]);
    const th = swing * Math.sin((4 * Math.PI * i) / N);
    x += Math.cos(th) * (14 / N);
    z += Math.sin(th) * (14 / N);
  }
  const xs = pts.map((q) => q[0]),
    zs = pts.map((q) => q[1]),
    [x0, x1, z0, z1] = [Math.min(...xs), Math.max(...xs), Math.min(...zs), Math.max(...zs)],
    k = Math.min(11 / (x1 - x0), 5 / (z1 - z0)); // the river always fits the same box
  return pts.map(([a, b]) => [(a - (x0 + x1) / 2) * k, (b - (z0 + z1) / 2) * k]);
};
// two stretches of the river that come close without being near each other along the river: where the neck is
const n28Neck = (pts, gap) => {
  for (let i = 0; i < pts.length; i++)
    for (let j = i + 30; j < pts.length; j++)
      if (Math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]) < gap) return [i, j];
  return null;
};
SIMS["meander-oxbow"] = {
  title: "A bend moves, then is cut off",
  run(S) {
    const { T, scene, camera } = S,
      cutSwing = (() => {
        let a = 0.4;
        while (a < 3 && !n28Neck(n28Meander(a), 0.5)) a += 0.02;
        return a;
      })(),
      water = new T.MeshBasicMaterial({ color: N28_WATER, side: T.DoubleSide }),
      lakeMat = new T.MeshBasicMaterial({ color: N28_WATER, side: T.DoubleSide }),
      river = n28Ribbon(T, 260, water),
      lake = n28Ribbon(T, 260, lakeMat),
      blue = new T.Color(N28_WATER),
      reeds = new T.Color(0x6f9a52),
      outTag = life4Name(S, "Water cuts here", [0, 0.3, 0]),
      inTag = life4Name(S, "Sand builds here", [0, 0.3, 0]),
      lakeTag = life4Name(S, "Ox-bow lake", [0, 0.3, 0]);
    scene.add(simShape(T, new T.BoxGeometry(14, 0.2, 9), 0x93b26a, [0, -0.15, 0]), river.mesh, lake.mesh);
    const draw = (years) => {
      const grow = Math.min(years, 170) / 170,
        swing = 0.5 + (cutSwing - 0.5) * grow,
        all = n28Meander(swing),
        neck = years >= 170 && n28Neck(all, 0.5),
        main = neck ? all.slice(0, neck[0] + 1).concat(all.slice(neck[1])) : all;
      river.set(main, 0.16, 0.02);
      lake.set(neck ? all.slice(neck[0], neck[1] + 1) : [], 0.16, 0.03);
      lakeMat.color.copy(blue).lerp(reeds, 0.6 * simSpan(years, 175, 200));
      outTag.visible = inTag.visible = !neck;
      // the first big bend is a quarter of the way along
      const [bx, bz] = all[60];
      outTag.position.set(bx, 0.6, bz + 0.9);
      inTag.position.set(bx, 0.6, bz - 0.9);
      lakeTag.visible = !!neck;
      if (neck)
        lakeTag.position.set(
          all[Math.round((neck[0] + neck[1]) / 2)][0],
          0.6,
          all[Math.round((neck[0] + neck[1]) / 2)][1],
        );
      S.say(
        years < 60
          ? "Fast water digs the outside of a bend. Slow water on the inside drops sand."
          : years < 170
            ? "Bends grow bigger as the years go by. The land between two bends gets thin."
            : "A flood broke through! The old bend is cut off: an ox-bow lake, slowly turning to marsh.",
      );
    };
    S.slider("Years (a model)", [0, 200, 20, 1], "", draw);
    camera.position.set(0, 12, 6);
    S.orbit.target.set(0, 0, -0.3);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    life4Lift(S);
  },
};

/* water.rivers: a slice across a bend. The soil is cut on the outside (deep, fast water) and sand is dropped on the inside
   (shallow, slow water), so the whole river slides sideways. */
SIMS["river-bend-slice"] = {
  title: "Across a river's bend",
  run(S) {
    const { T, scene, camera } = S,
      NS = 80,
      soil = new T.Group(),
      river = new T.Group(),
      top = new T.PlaneGeometry(12, 3, NS, 1).rotateX(-Math.PI / 2),
      pos = top.attributes.position,
      col = new Float32Array(pos.count * 3),
      paint = new T.Color(),
      arrows = [0, 1, 2].map(() => simArrow(S, 0xffffff, 0.09)),
      dots = waveDots(T, 36, 0xffffff, 0.07),
      spots = Array.from({ length: 36 }, (_, i) => [(i % 12) / 12, ((i * 7) % 12) / 12]),
      tags = {
        out: life4Name(S, "Outside of bend", [0, 2.4, 0]),
        inn: life4Name(S, "Inside of bend", [0, 2.4, 0]),
        fast: life4Name(S, "Fast", [0, 0.2, 1.7]),
        slow: life4Name(S, "Slow", [0, 0.2, 1.7]),
        cut: life4Name(S, "Bank cut away", [0, 1.3, 1.7]),
        bar: life4Name(S, "Sand builds", [0, 0.8, 1.7]),
      };
    let years = 0;
    top.setAttribute("color", new T.BufferAttribute(col, 3));
    scene.add(soil, new T.Mesh(top, new T.MeshStandardMaterial({ vertexColors: true, roughness: 1 })), river, dots);
    // the ground across the river at a share t of the years: outside bank on the left, gentle inside on the right
    const ground = (x, t) => {
      const xl = -2.6 - 1.6 * t,
        xr = 1.2 - 1.6 * t,
        u = (x - xl) / (xr - xl);
      if (u >= 0 && u <= 1) return -1.8 * Math.sin(Math.PI * Math.pow(u, 0.65)) ** 0.9 - 0.05;
      return x < xl ? 1 : Math.min(1, -0.05 + (x - xr) * 0.45);
    };
    const draw = (v) => {
      years = v;
      const t = v / 100,
        xr = 1.2 - 1.6 * t,
        xl = -2.6 - 1.6 * t,
        pts = [];
      for (let i = 0; i < pos.count; i++) {
        const x = pos.getX(i),
          y = ground(x, t);
        pos.setY(i, y + 0.02);
        paint.set(y < -0.1 ? 0x8a6a48 : x > xr && x < 1.7 + 0.2 * t ? 0xdcc28f : y > 0.9 ? 0x6fa04c : 0x7a5a3a);
        col.set([paint.r, paint.g, paint.b], i * 3);
      }
      for (let i = 0; i <= NS; i++) pts.push([-6 + (12 * i) / NS, ground(-6 + (12 * i) / NS, t)]);
      const shape = new T.Shape([[-6, -2.6], ...pts, [6, -2.6]].map(([x, y]) => new T.Vector2(x, y)));
      const bed = pts.filter(([, y]) => y < -0.02),
        wet = new T.Shape([[bed[0][0], 0], ...bed, [bed[bed.length - 1][0], 0]].map(([x, y]) => new T.Vector2(x, y)));
      river.clear();
      river.add(
        simShape(T, new T.ExtrudeGeometry(wet, { depth: 3, bevelEnabled: false }), N28_WATER, [0, 0, -1.5], {
          transparent: true,
          opacity: 0.6,
        }),
      );
      soil.clear();
      soil.add(simShape(T, new T.ExtrudeGeometry(shape, { depth: 3, bevelEnabled: false }), 0x8a6a48, [0, 0, -1.5]));
      pos.needsUpdate = top.attributes.color.needsUpdate = true;
      top.computeVertexNormals();
      const speed = [xl + 0.9, (xl + xr) / 2, xr - 0.5];
      arrows.forEach((a, i) => a.set(speed[i], 0.25, -0.2, 0, 0, [1.8, 1.1, 0.35][i]));
      tags.out.position.set(xl + 0.3, 2.3, 0);
      tags.inn.position.set(xr + 1.5, 2.3, 0);
      tags.fast.position.set(xl + 1.0, 0.45, 1.6);
      tags.slow.position.set(xr - 0.5, 0.45, 1.6);
      tags.cut.position.set(xl - 0.9, 1.3, 1.6);
      tags.bar.position.set(xr + 1.7, 1.3, 1.6);
      S.say(
        v < 8
          ? "Water speeds along the outside of the bend and slows on the inside. Slide the years."
          : "The outside bank is cut away and sand builds on the inside. The whole river moves sideways.",
      );
    };
    // little dots drift with the water, fast on the outside and slow on the inside
    S.frame((dt, now) => {
      const t = years / 100,
        xl = -2.6 - 1.6 * t,
        xr = 1.2 - 1.6 * t;
      spots.forEach(([a, b], i) => {
        const u = 0.1 + 0.8 * a,
          run = S.calm ? 0.5 : now * (1.2 - u) * 0.5 + b;
        dots.userData.put(i, xl + u * (xr - xl), -0.05, -1.4 + (run % 1) * 2.8);
      });
      dots.userData.done();
    });
    S.slider("Years (a model)", [0, 100, 0, 1], "", draw);
    camera.position.set(0, 6.5, 10);
    S.orbit.target.set(-0.5, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    life4Lift(S);
  },
};

/* water.rivers: a dam on a river valley, seen from the side. The dam makes a lake behind it and lets some water on. Heavy rain
   makes the river below rise. The scene shows what a dam gives and what it takes, and does not choose for the child. */
const n28Valley = (x) => 2.4 * Math.max(0, 1 - (x + 8) / 16) ** 1.3; // the height of the river bed at x
// water lying in the valley from x0 to x1 with its top at height top(x): lay(x0, x1, top). It is as wide as the valley is at
// that height (the valley is a bowl across), so it fills the bed and no more
const n28Stream = (T, opacity = 0.75) => {
  const mesh = new T.Mesh(
      new T.PlaneGeometry(1, 1, 24, 1).rotateX(-Math.PI / 2),
      new T.MeshStandardMaterial({ color: N28_WATER, transparent: true, opacity, side: T.DoubleSide }),
    ),
    p = mesh.geometry.attributes.position;
  mesh.frustumCulled = false;
  mesh.userData.lay = (x0, x1, top) => {
    let any = false;
    for (let i = 0; i < p.count; i++) {
      const x = x0 + ((x1 - x0) * (i % 25)) / 24,
        y = top(x),
        deep = Math.max(0, y - n28Valley(x)),
        half = Math.min(3.9, (deep / 0.35) ** (1 / 1.3));
      any ||= deep > 0.02;
      p.setXYZ(i, x, y + 0.01, i < 25 ? -half : half);
    }
    p.needsUpdate = true;
    mesh.visible = any;
  };
  return mesh;
};
SIMS["dam-valley"] = {
  title: "A dam in the valley",
  run(S) {
    const { T, scene, camera } = S,
      ground = new T.PlaneGeometry(16, 8, 64, 16).rotateX(-Math.PI / 2),
      pos = ground.attributes.position,
      col = new Float32Array(pos.count * 3),
      paint = new T.Color(),
      lake = n28Stream(T, 0.8),
      wall = simShape(T, new T.BoxGeometry(0.5, 1, 4.6), 0xb7b0a2, [0, 0, 0]),
      above = n28Stream(T),
      below = n28Stream(T),
      hill = n28House(T, [-5, n28Valley(-5) + 0.86, 2]),
      town = n28House(T, [4.5, n28Valley(4.5) + 0.78, 1.2]),
      fields = [-1.6, -2.6].map((z) =>
        n28Block(T, [2.6, 0.05, 0.8], 0x6fa04c, [5.8, n28Valley(5.8) + 0.35 * Math.abs(z) ** 1.3, z]),
      ),
      tags = {
        lake: life4Name(S, "Lake", [-3.2, 1.5, 0]),
        dam: life4Name(S, "Dam", [0, 3.9, 0]),
        hill: life4Name(S, "Hill village", [-5, 3.7, 2]),
        town: life4Name(S, "Town", [3.6, 1.9, 1.8]),
        fields: life4Name(S, "Fields", [6.4, 1.2, -3.2]),
        river: life4Name(S, "River", [7.3, 0.3, 0.5]),
      };
    let height = 1.5,
      gates = 60,
      rain = false;
    ground.setAttribute("color", new T.BufferAttribute(col, 3));
    for (let i = 0; i < pos.count; i++) {
      const x = pos.getX(i),
        z = pos.getZ(i);
      pos.setY(i, n28Valley(x) + 0.35 * Math.abs(z) ** 1.3);
      paint.set(Math.abs(z) < 0.5 ? 0x9a8460 : 0x6fa04c);
      col.set([paint.r, paint.g, paint.b], i * 3);
    }
    ground.computeVertexNormals();
    scene.add(new T.Mesh(ground, new T.MeshStandardMaterial({ vertexColors: true, roughness: 1 })), lake, wall);
    scene.add(above, below, hill, town, ...fields);
    const draw = () => {
      const dam = height > 0.15,
        inflow = rain ? 3 : 1,
        release = dam ? (inflow * gates) / 100 : inflow,
        level = n28Valley(0) + height,
        under = dam && level > n28Valley(-5) + 0.35 * 2 ** 1.3 + 0.9,
        flooded = release > 2.1;
      wall.visible = tags.lake.visible = tags.dam.visible = dam;
      wall.scale.y = height;
      wall.position.set(0, n28Valley(0) + height / 2, 0);
      tags.dam.position.y = n28Valley(0) + height + 0.9;
      lake.userData.lay(-8, -0.2, () => (dam ? level : -9));
      above.userData.lay(-8, 0, (x) => n28Valley(x) + 0.04 + 0.26 * inflow);
      below.userData.lay(0.3, 8, (x) => n28Valley(x) + 0.04 + 0.26 * release);
      town.children[0].material.color.set(flooded ? 0xc46a5a : 0xf0e4c8);
      hill.children[0].material.color.set(under ? 0x6a86a8 : 0xe8d9b5);
      fields.forEach((f) => f.material.color.set(release < 0.4 ? 0xa08a58 : 0x6fa04c));
      tags.town.userData.set(flooded ? "Town flooded" : "Town");
      tags.hill.userData.set(under ? "Under the lake" : "Hill village");
      tags.fields.userData.set(release < 0.4 ? "Fields dry" : "Fields");
      S.say(
        `${dam ? (under ? "The lake stores water for dry months but covers the hill village." : "The lake stores water for the dry months.") : "No dam: the river runs free."} ${flooded ? "The flood is too big: the town below is under water." : release < 0.4 ? "Little water goes on: the river below runs dry." : "The river below keeps flowing to the town and fields."}`,
      );
    };
    S.slider("Dam height", [0, 3, 1.5, 0.1], " m", (v) => ((height = v), draw()));
    S.slider("Gates open", [0, 100, 60, 5], "%", (v) => ((gates = v), draw()));
    S.toggle("Heavy rain", false, (on) => ((rain = on), draw()));
    camera.position.set(3, 10, 16.5);
    S.orbit.target.set(0, 0.5, 0);
    S.orbit.minDistance = 10;
    S.orbit.maxDistance = 30;
    life4Lift(S);
  },
};

/* water.rivers: stones down a river. Near the mountain the water is fast and the stones are big and sharp; the further it goes
   the more they knock together and wear down, until the bed is sand. One stretch of bed that changes along the river. */
SIMS["pebbles-downriver"] = {
  title: "Stones along a river",
  run(S) {
    const { T, scene, camera } = S,
      MAX = 90,
      kinds = [new T.SphereGeometry(1, 5, 4), new T.SphereGeometry(1, 7, 5), new T.SphereGeometry(1, 16, 12)],
      stones = kinds.map((g, i) => {
        const m = new T.InstancedMesh(
          g,
          new T.MeshStandardMaterial({ color: [0x9a8f84, 0xb0a08a, 0xc9b79a][i], roughness: 0.9, flatShading: i < 2 }),
          MAX,
        );
        m.frustumCulled = false;
        return m;
      }),
      rnd = simRandom(5),
      shape = Array.from({ length: MAX }, () => [rnd(), rnd(), 0.7 + 0.6 * rnd(), 0.5 + 0.4 * rnd(), rnd() * 6]),
      m4 = new T.Matrix4(),
      euler = new T.Euler(),
      flow = simArrow(S, 0xffffff, 0.08),
      marker = simShape(T, new T.SphereGeometry(0.22, 12, 8), 0xffd34d, [0, 0.1, -3.6]),
      kind = life4Name(S, "Boulders", [0, 1.1, 2.5]),
      speed = life4Name(S, "Fast water", [-3.2, 1.1, 2.5]);
    scene.add(
      ...stones,
      flow.g,
      marker,
      simShape(T, new T.BoxGeometry(9, 0.3, 4), 0x7a6a55, [0, -0.2, 0]),
      n28Sheet(T, 9, 4, N28_WATER, 0.35, [0, 0.55, 0]),
      simShape(T, new T.BoxGeometry(8.4, 0.05, 0.05), 0x889aae, [0, 0, -3.6]),
    );
    life4Name(S, "Mountain", [-4.2, 0.9, -3.6], 0.5);
    life4Name(S, "Sea", [4.2, 0.9, -3.6], 0.5);
    const you = life4Name(S, "You are here", [0, 1.6, -3.6], 0.5);
    const draw = (v) => {
      const d = v / 100,
        r = 0.75 * (1 - d) ** 1.6 + 0.07,
        n = Math.min(MAX, Math.round(8 + 80 * d ** 1.3)),
        cols = Math.ceil(Math.sqrt(n * 2.6)),
        rows = Math.ceil(n / cols),
        stage = d < 0.35 ? 0 : d < 0.7 ? 1 : 2;
      stones.forEach((mesh, k) => {
        mesh.count = k === stage ? n : 0;
        mesh.instanceMatrix.needsUpdate = true;
      });
      for (let i = 0; i < n; i++) {
        const [a, b, sx, sy, spin] = shape[i],
          x = -4 + ((i % cols) + 0.5 + (a - 0.5) * 0.5) * (8 / cols),
          z = -1.5 + (Math.floor(i / cols) + 0.5 + (b - 0.5) * 0.5) * (3 / rows);
        stones[stage].setMatrixAt(
          i,
          m4.compose(
            new T.Vector3(x, 0.1 + r * sy * 0.6, z),
            new T.Quaternion().setFromEuler(euler.set(0, spin, 0)),
            new T.Vector3(r * sx, r * sy, r),
          ),
        );
      }
      stones[stage].instanceMatrix.needsUpdate = true;
      flow.set(-3.8, 0.9, 0, 7.6 * (1 - d) ** 0.7 + 0.5, 0, 0);
      kind.userData.set(["Big sharp rocks", "Pebbles", "Sand"][stage]);
      speed.userData.set(d < 0.5 ? "Fast water" : "Slow water");
      kind.position.x = 1.6;
      marker.position.x = -4.2 + 8.4 * d;
      you.position.x = marker.position.x;
      S.say(
        [
          "High in the mountains the water is fast. It carries big sharp rocks.",
          "Rolling and bumping knock off the corners. The stones get smaller and rounder.",
          "Far from the mountain the water is slow. Only fine sand is left.",
        ][stage],
      );
    };
    S.slider("Along the river", [0, 100, 20, 1], "", draw);
    camera.position.set(0, 7.5, 8.5);
    S.orbit.target.set(0, 0, -0.8);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    life4Lift(S);
  },
};

/* water.rivers: a river fed by snow and a river fed by rain. Month by month: the Ganga (melting snow and monsoon rain) never
   runs dry, the Godavari (rain only) is nearly dry before the monsoon. The shapes are rough guides, not measured numbers. */
const N28_MONTHS = [
  "January",
  "February",
  "March",
  "April",
  "May",
  "June",
  "July",
  "August",
  "September",
  "October",
  "November",
  "December",
];
const N28_FLOW = {
  snowGanga: [0.22, 0.2, 0.24, 0.36, 0.5, 0.52, 0.42, 0.34, 0.26, 0.2, 0.18, 0.18],
  rainGanga: [0.02, 0.03, 0.04, 0.04, 0.08, 0.24, 0.58, 0.66, 0.54, 0.18, 0.05, 0.03],
  rainGodavari: [0.08, 0.05, 0.03, 0.02, 0.03, 0.12, 0.5, 0.95, 0.9, 0.4, 0.15, 0.1],
  snowCover: [1, 1, 0.9, 0.7, 0.5, 0.35, 0.3, 0.3, 0.4, 0.6, 0.8, 1],
  monsoon: [0, 0, 0, 0, 0.1, 0.5, 1, 1, 0.8, 0.3, 0.1, 0],
};
SIMS["snow-or-rain-river"] = {
  title: "A river of snow, a river of rain",
  run(S) {
    const { T, scene, camera } = S,
      H = 4,
      tube = (x) =>
        simShape(T, new T.CylinderGeometry(0.7, 0.7, H, 20, 1, true), 0xcfe6f2, [x, H / 2, 1], {
          transparent: true,
          opacity: 0.22,
          side: T.DoubleSide,
        }),
      fill = (x, color) => simShape(T, new T.CylinderGeometry(0.62, 0.62, 1, 20), color, [x, 0, 1]),
      snowFill = fill(-2.6, 0xe8f6ff),
      rainFill = fill(-2.6, N28_WATER),
      godFill = fill(2.6, N28_WATER),
      cap = simShape(T, new T.ConeGeometry(1, 1, 16), 0xffffff, [-3.6, 4, -3]),
      cloud = new T.Group(),
      drops = waveDots(T, 40, 0x9fd0ff, 0.06),
      month = life4Name(S, "June", [0, 8.4, 0], 0.9);
    scene.add(
      tube(-2.6),
      tube(2.6),
      snowFill,
      rainFill,
      godFill,
      cap,
      simShape(T, new T.ConeGeometry(2.2, 4.4, 14), 0x8c8479, [-3.6, 2.2, -3]),
      simShape(T, new T.ConeGeometry(2.6, 2, 14), 0x5a9a3c, [3.6, 1, -3]),
      simShape(T, new T.BoxGeometry(12, 0.2, 8), 0x7aa05a, [0, -0.1, -0.5]),
      cloud,
      drops,
    );
    [
      [0, 0, 0, 1],
      [-1, -0.2, 0.2, 0.7],
      [1, -0.1, 0, 0.8],
      [0.2, 0.3, 0.2, 0.7],
    ].forEach(([x, y, z, r]) =>
      cloud.add(simShape(T, new T.SphereGeometry(r, 12, 8), 0xdfe6ee, [x * 1.4, y, z], { transparent: true })),
    );
    cloud.position.set(3.2, 6, 0);
    life4Name(S, "Ganga", [-2.6, -0.8, 1.2]);
    life4Name(S, "Godavari", [2.6, -0.8, 1.2]);
    life4Name(S, "Pale: snow melt", [-2.6, 4.7, 1.6], 0.55);
    life4Name(S, "Blue: rain", [2.6, 4.7, 1.6], 0.55);
    life4Name(S, "Rough guide", [0, 6.4, 1.4], 0.5);
    life4Name(S, "Snow", [-5, 3.4, -2], 0.55);
    const monsoonTag = life4Name(S, "Monsoon cloud", [3.2, 7.4, 0], 0.55);
    let m = 5;
    const draw = (v) => {
      m = v - 1;
      const sg = N28_FLOW.snowGanga[m],
        rg = N28_FLOW.rainGanga[m],
        rv = N28_FLOW.rainGodavari[m],
        rain = N28_FLOW.monsoon[m],
        set = (mesh, from, h) => ((mesh.scale.y = Math.max(0.001, h)), (mesh.position.y = from + h / 2));
      set(snowFill, 0, sg * H);
      set(rainFill, sg * H, rg * H);
      set(godFill, 0, rv * H);
      cap.scale.set(
        1.1 * N28_FLOW.snowCover[m] + 0.01,
        1.3 * N28_FLOW.snowCover[m] + 0.01,
        1.1 * N28_FLOW.snowCover[m] + 0.01,
      );
      cap.position.y = 4.4 - 0.65 * N28_FLOW.snowCover[m];
      cloud.visible = monsoonTag.visible = rain > 0.05;
      cloud.children.forEach((c) => (c.material.opacity = 0.3 + 0.7 * rain));
      cloud.scale.setScalar(0.5 + 0.5 * rain);
      for (let i = 0; i < 40; i++) {
        const k = (i * 0.618) % 1;
        if (rain > 0.3 && i < 40 * rain) drops.userData.put(i, 2.2 + 2 * ((i * 0.37) % 1), 5.4 - 5 * k, 0.3);
        else drops.userData.put(i, 0, -9, 0, 0.001);
      }
      drops.userData.done();
      month.userData.set(N28_MONTHS[m]);
      S.say(
        rv < 0.1 && sg > 0.15
          ? "No monsoon rain now. The Ganga is fed by melting snow; the Godavari is nearly dry."
          : rain > 0.5
            ? "Monsoon rain fills both rivers. The Godavari swells the most."
            : "The Ganga keeps flowing from snow and rain. The Godavari lives on rain alone.",
      );
    };
    S.slider("Month", [1, 12, 5, 1], "", draw);
    camera.position.set(0, 4.5, 14);
    S.orbit.target.set(0, 3.2, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 24;
    life4Lift(S);
  },
};

/* water.rivers: a flood on a plain, across the river. The river spills over its banks onto the plain, and when it goes back it
   leaves a layer of silt. The silt is drawn thicker than it is. */
const n28Plain = (x) => (Math.abs(x) < 2.2 ? 0.8 - 1.9 * Math.cos((Math.PI * x) / 4.4) ** 0.8 : 0.8);
// a solid slab of the picture's side view between two heights along x: from points [[x, y], …] and a floor at y = base
const n28Slab = (T, pts, base, color, extra) =>
  simShape(
    T,
    new T.ExtrudeGeometry(
      new T.Shape([[pts[0][0], base], ...pts, [pts[pts.length - 1][0], base]].map(([x, y]) => new T.Vector2(x, y))),
      { depth: 3, bevelEnabled: false },
    ),
    color,
    [0, 0, -1.5],
    extra,
  );
SIMS["flood-silt"] = {
  title: "A flood and the silt it leaves",
  run(S) {
    const { T, scene, camera } = S,
      xs = Array.from({ length: 71 }, (_, i) => -7 + i * 0.2),
      holder = new T.Group(),
      house = n28House(T, [3.2, 0.8, 0.9]),
      mound = simShape(T, new T.CylinderGeometry(0.7, 1.4, 0.9, 12), 0x8a6a48, [-5.4, 1.25, 0.4]),
      home = n28House(T, [-5.4, 1.7, 0.4]),
      fields = [-3.8, 4.8].map((x) => n28Block(T, [1.8, 0.04, 1.8], 0x8fb35a, [x, 0.8, 0.5])),
      tags = {
        river: life4Name(S, "River", [0, 0.3, 1.9]),
        low: life4Name(S, "Low house", [2.6, 1.8, 0.9]),
        mound: life4Name(S, "House on a mound", [-4.6, 2.8, 0.4], 0.5),
        field: life4Name(S, "Field", [5.6, 1.2, 1.8]),
      };
    let size = 5,
      after = false;
    scene.add(holder, mound, house, home, ...fields);
    const draw = () => {
      const reach = 0.15 + 0.17 * size,
        level = after ? 0.15 : reach,
        silt = after ? 0.16 * Math.max(0, reach - 0.8) : 0,
        ground = xs.map((x) => [x, n28Plain(x)]),
        wet = ground.filter(([, y]) => y < level);
      holder.clear();
      holder.add(n28Slab(T, ground, -2.6, 0x8a6a48));
      if (wet.length)
        holder.add(
          n28Slab(
            T,
            wet.map(([x, y]) => [x, y]),
            level,
            N28_WATER,
            { transparent: true, opacity: 0.6 },
          ),
        );
      if (silt > 0.004)
        holder.add(
          ...[
            [-7, -2.2],
            [2.2, 7],
          ].map(([a, b]) =>
            n28Slab(
              T,
              ground.filter(([x]) => x >= a && x <= b).map(([x, y]) => [x, y + silt]),
              0.78,
              0x4a3426,
            ),
          ),
        );
      fields.forEach((f) => f.material.color.set(silt > 0.004 ? 0x3f9a3c : 0x8fb35a));
      house.children[0].material.color.set(!after && reach > 0.95 ? 0xc46a5a : 0xe8d9b5);
      home.children[0].material.color.set(!after && reach > 1.85 ? 0xc46a5a : 0xe8d9b5);
      tags.low.userData.set(!after && reach > 0.95 ? "Flooded house" : "Low house");
      S.say(
        after
          ? "The water has gone back. It left fresh silt, rich soil that crops love."
          : reach < 0.8
            ? "The river stays inside its banks. Make the flood bigger."
            : reach < 1.85
              ? "The river spilled over its banks onto the plain. It covers the fields and the low house."
              : "A huge flood: even the house on the mound is in danger.",
      );
    };
    S.slider("Flood size", [0, 10, 5, 1], "", (v) => ((size = v), draw()));
    S.toggle("After the flood", false, (on) => ((after = on), draw()));
    camera.position.set(0, 3.5, 14.5);
    S.orbit.target.set(0, 0.5, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
    life4Lift(S);
  },
};

/* water.rivers: the Godavari from hills to sea. A side view of its height, stretched upright about 400 times so that the slope
   can be seen. It starts about 100 km from the Arabian Sea and flows east all the way to the Bay of Bengal, 1,465 km. */
const n28Godavari = (km) => (km < 0 ? 920 * Math.max(0, 1 + km / 100) ** 0.8 : 920 * (1 - km / 1465) ** 2.2); // height in metres
SIMS["godavari-east"] = {
  title: "The Godavari goes east",
  run(S) {
    const { T, scene, camera } = S,
      X = (km) => km * 0.0075,
      Y = (m) => m * 0.0039,
      prof = Array.from({ length: 80 }, (_, i) => -100 + (1565 * i) / 79).map((km) => [X(km), Y(n28Godavari(km))]),
      river = prof.filter(([x]) => x >= 0),
      marker = simShape(T, new T.SphereGeometry(0.2, 14, 10), 0xffd34d, [0, 0, 0.8]),
      here = life4Name(S, "", [0, 0, 0.8], 0.6),
      west = simArrow(S, 0xff9b6b, 0.07);
    scene.add(
      n28Slab(T, prof, -0.6, 0x8aa85a),
      simShape(T, new T.BoxGeometry(3, 0.6, 3), N28_WATER, [X(-100) - 1.5, -0.3, 0], {
        transparent: true,
        opacity: 0.7,
      }),
      simShape(T, new T.BoxGeometry(3, 0.6, 3), N28_WATER, [X(1465) + 1.5, -0.3, 0], {
        transparent: true,
        opacity: 0.7,
      }),
      simTube(
        T,
        river.map(([x, y]) => new T.Vector3(x, y + 0.06, 1.5)),
        0.07,
        simMat(T, N28_WATER, 0.4),
        120,
      ),
      marker,
    );
    west.set(0, 3.9, 1.5, -1.3, 0, 0);
    life4Name(S, "Arabian Sea", [-2.1, 0.6, 1.5], 0.55);
    life4Name(S, "Bay of Bengal", [X(1465) + 1.2, 0.6, 1.5], 0.55);
    life4Name(S, "Western Ghats", [-1.4, 1.8, 1.5], 0.55);
    life4Name(S, "Near sea: not this way", [-2.6, 3.0, 1.5], 0.5);
    life4Name(S, "Height stretched 500×", [8, 4.2, 1.5], 0.5);
    S.slider("Along the river", [0, 1465, 0, 5], " km", (km) => {
      const m = n28Godavari(km),
        at = new T.Vector3(X(km), Y(m) + 0.3, 1.6);
      marker.position.copy(at);
      here.position.set(at.x + 2.6, at.y + 0.4, at.z);
      here.userData.set(km < 5 ? "Starts 920 m up" : `about ${Math.round(m / 10) * 10} m high`);
      S.say(
        km < 5
          ? "The Godavari starts near Nashik, only about 100 km from the Arabian Sea. But the river turns east."
          : `It runs downhill all the way east, 1,465 km, to the Bay of Bengal. ${km > 1400 ? "Here it meets the sea." : "Slide on to follow it."}`,
      );
    });
    camera.position.set(5.5, 3, 15);
    S.orbit.target.set(5.5, 1.8, 0);
    S.orbit.minDistance = 10;
    S.orbit.maxDistance = 24;
    life4Lift(S);
  },
};

/* water.water-cycle: salty water boiled, and only steam leaves. A pot of salty water on a flame, a tube to a cool cup. The
   steam is water alone: the salt stays in the pot, and the cup fills with water that is not salty. */
SIMS["salt-stays-behind"] = {
  title: "Salt stays behind",
  run(S) {
    const { T, scene, camera } = S,
      POT = 1.5,
      rnd = simRandom(9),
      water = simShape(T, new T.CylinderGeometry(POT - 0.05, POT - 0.05, 1, 24), 0x6fb0c8, [-2.6, 1, 0], {
        transparent: true,
        opacity: 0.85,
      }),
      crust = simShape(T, new T.CylinderGeometry(POT - 0.08, POT - 0.08, 1, 24), 0xffffff, [-2.6, 0.55, 0]),
      cup = simShape(T, new T.CylinderGeometry(0.7, 0.7, 1, 20), 0x6fb0c8, [3.2, 0.5, 0], {
        transparent: true,
        opacity: 0.85,
      }),
      flame = simShape(T, new T.ConeGeometry(0.7, 1, 12), 0xff9a3c, [-2.6, -0.1, 0], { emissive: 0xff6a00 }),
      grains = waveDots(T, 50, 0xffffff, 0.07),
      steam = waveDots(T, 24, 0xdfe9ef, 0.1),
      path = new T.CatmullRomCurve3(
        [
          new T.Vector3(-2, 3.3, 0),
          new T.Vector3(-0.5, 4.2, 0),
          new T.Vector3(1.5, 4.2, 0),
          new T.Vector3(3.2, 3.3, 0),
          new T.Vector3(3.2, 1.4, 0),
        ],
        false,
        "catmullrom",
        0.2,
      ),
      spots = Array.from({ length: 50 }, () => [rnd() * 6.28, Math.sqrt(rnd()), rnd()]);
    let flameSize = 60,
      minutes = 40,
      run = 0;
    scene.add(
      water,
      crust,
      cup,
      flame,
      grains,
      steam,
      simShape(T, new T.CylinderGeometry(POT, POT * 0.9, 2.6, 24, 1, true), 0xc9ced4, [-2.6, 1.3, 0], {
        transparent: true,
        opacity: 0.35,
        side: T.DoubleSide,
      }),
      simShape(T, new T.CylinderGeometry(0.72, 0.72, 1.4, 20, 1, true), 0xc9ced4, [3.2, 0.7, 0], {
        transparent: true,
        opacity: 0.35,
        side: T.DoubleSide,
      }),
      simTube(T, path.getPoints(30), 0.1, simMat(T, 0x9fb4c2, 0.5), 30),
      simShape(T, new T.CylinderGeometry(POT * 1.05, POT * 1.05, 0.12, 24), 0x9fb4c2, [-2.6, 2.6, 0]),
    );
    life4Name(S, "Salty water", [-2.6, 3.3, 1.8], 0.6);
    life4Name(S, "Steam", [0.5, 5.1, 0]);
    life4Name(S, "Cool tube", [3.3, 3.4, 0.6], 0.5);
    life4Name(S, "Clean water", [3.2, -0.4, 1.4], 0.6);
    life4Name(S, "Flame", [-2.6, -0.9, 1.4], 0.5);
    const saltTag = life4Name(S, "Salt stays", [-2.6, 0.9, 1.9], 0.6);
    const draw = () => {
      const gone = 0.75 * (minutes / 100) * (0.25 + 0.75 * (flameSize / 100)),
        level = Math.max(0.25, 2.2 * (1 - gone)),
        settle = simEase(gone, 0.3, 0.7);
      water.scale.y = level;
      water.position.y = 0.25 + level / 2;
      crust.scale.y = 0.04 + 0.5 * settle;
      crust.position.y = 0.04 + (0.04 + 0.5 * settle) / 2 + 0.2;
      cup.scale.y = 0.05 + 1.2 * gone * 1.3;
      cup.position.y = 0.05 + cup.scale.y / 2;
      flame.scale.set(1, 0.3 + (flameSize / 100) * 1.2, 1);
      flame.position.y = -0.1 + flame.scale.y / 2;
      grains.userData.at = spots.map(([a, r, h]) => [
        -2.6 + Math.cos(a) * r * (POT - 0.2),
        0.3 + simMix(h * level, 0, settle),
        Math.sin(a) * r * (POT - 0.2),
      ]);
      saltTag.visible = settle > 0.2;
      show();
      S.say(
        gone < 0.1
          ? "Heat the salty water. The steam that rises is only water."
          : gone < 0.35
            ? "The steam turns back to water in the cool tube. The cup has no salt in it."
            : "The pot has less water but the same salt. Salt does not rise. That is why rain is not salty.",
      );
    };
    // steam drifts along the tube to the cup (still, with its picture frozen, when motion is off)
    const show = () => {
      spots.forEach((_, i) => {
        const [x, y, z] = grains.userData.at[i];
        grains.userData.put(i, x, y, z);
      });
      grains.userData.done();
      for (let i = 0; i < 24; i++) {
        const u = ((i / 24 + run) % 1) * 0.999,
          on = minutes > 3 && flameSize > 5;
        if (!on) steam.userData.put(i, 0, -9, 0, 0.001);
        else if (u < 0.3)
          steam.userData.put(i, -2.6 + Math.cos(i * 2.4) * 0.8 * u, 2.7 + u * 6, Math.sin(i * 2.4) * 0.5 * u);
        else {
          const p = path.getPoint((u - 0.3) / 0.7);
          steam.userData.put(i, p.x, p.y, p.z, 1 - 0.5 * ((u - 0.3) / 0.7));
        }
      }
      steam.userData.done();
    };
    S.frame((dt) => {
      if (S.calm) return;
      run = (run + (dt * flameSize) / 400) % 1;
      show();
    });
    S.slider("Flame", [0, 100, 60, 5], "%", (v) => ((flameSize = v), draw()));
    S.slider("Minutes", [0, 100, 40, 5], "", (v) => ((minutes = v), draw()));
    camera.position.set(0.3, 3.5, 13);
    S.orbit.target.set(0.3, 1.8, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    life4Lift(S);
  },
};

/* water.water-cycle: where rain goes. Rain on a hillside that runs down to a river. It does not go round in one neat circle:
   some runs off, some soaks in, some dries up, some is used by plants. How much of each depends on the ground. The shares
   are rough guides. */
const N28_GROUNDS = {
  Forest: {
    shares: [0.1, 0.45, 0.15, 0.3],
    says: "Forest: most rain soaks in and the trees drink some. Little runs off.",
  },
  Field: { shares: [0.3, 0.35, 0.2, 0.15], says: "Field: some soaks in and some runs off to the river." },
  Town: {
    shares: [0.65, 0.1, 0.2, 0.05],
    says: "Town: roofs and roads stop soaking. Most rain runs off fast, and floods come easier.",
  },
};
const n28Hill = (x) => 0.3 + 2.6 * Math.max(0, 1 - (x + 6) / 10.2) ** 1.2 - (x > 4.2 ? 0.5 : 0);
SIMS["rain-many-routes"] = {
  title: "Where does the rain go?",
  run(S) {
    const { T, scene, camera } = S,
      xs = Array.from({ length: 61 }, (_, i) => -6 + i * 0.2),
      ground = xs.map((x) => [x, n28Hill(x)]),
      rnd = simRandom(3),
      holder = new T.Group(),
      deep = simShape(T, new T.BoxGeometry(12, 0.8, 3), N28_WATER, [0, -2, 0], { transparent: true, opacity: 0.55 }),
      rain = waveDots(T, 60, 0x8fd3ff, 0.06),
      rainAt = Array.from({ length: 60 }, () => [rnd() * 12 - 6, rnd()]),
      kit = {
        Forest: new T.Group(),
        Field: new T.Group(),
        Town: new T.Group(),
      },
      arrows = [0xe8c27a, 0x6fc3ff, 0xffffff, 0x7fdc6a].map((c) => simArrow(S, c, 0.08)),
      names = ["Runs off", "Soaks in", "Dries up", "Plants use it"],
      tags = names.map((n) => life4Name(S, n, [0, 0, 0], 0.55)),
      where = life4Name(S, "Forest ground", [-1, 5.8, 0], 0.6);
    let kind = "Forest",
      amount = 5,
      fall = 0;
    for (let i = 0; i < 16; i++) {
      const x = -5.6 + i * 0.6 + rnd() * 0.3;
      kit.Forest.add(n28Tree(T, [x, n28Hill(x), (rnd() - 0.5) * 1.6], 1.1 + rnd() * 0.4));
    }
    for (let i = 0; i < 12; i++) {
      const x = -5.6 + i * 0.75;
      kit.Field.add(n28Block(T, [0.3, 0.2, 2], 0xc8b84a, [x, n28Hill(x), 0]));
    }
    for (let i = 0; i < 7; i++) {
      const x = -5.2 + i * 0.95;
      kit.Town.add(n28House(T, [x, n28Hill(x), (i % 2) * 0.8 - 0.4], 0xd8d0c0, 0x8a8a92));
    }
    scene.add(
      holder,
      deep,
      rain,
      kit.Forest,
      kit.Field,
      kit.Town,
      ...arrows.map((a) => a.g),
      n28Block(T, [1.7, 0.08, 3], N28_WATER, [5.4, -0.15, 0]),
    );
    holder.add(n28Slab(T, ground, -1.6, 0x8a6a48));
    life4Name(S, "River", [5.4, 0.5, 1.8], 0.5);
    life4Name(S, "Water under the ground", [-1.5, -1.9, 1.8], 0.45);
    const show = () => {
      const { shares, says } = N28_GROUNDS[kind],
        spot = -1.2,
        slope = (n28Hill(spot + 0.2) - n28Hill(spot - 0.2)) / 0.4,
        y = n28Hill(spot),
        k = (i) => 0.4 + shares[i] * amount * 0.7;
      Object.entries(kit).forEach(([name, g]) => (g.visible = name === kind));
      arrows[0].set(spot - 0.6, y + 0.15, 1.65, 1.8, slope * 1.8, 0);
      arrows[1].set(spot, y, 1.65, 0, -1.2, 0);
      arrows[2].set(spot + 1.8, y + 0.1, 1.65, 0, 1.6, 0);
      arrows[3].set(spot - 2.6, y + 0.4, 1.65, 0, 1.9, 0);
      arrows.forEach((a, i) => a.g.scale.set(k(i), 1, k(i)));
      tags[0].position.set(spot + 2.2, y + slope * 1.8 - 0.3, 1.7);
      tags[1].position.set(spot - 0.2, y - 1.5, 1.7);
      tags[2].position.set(spot + 1.8, y + 2.1, 1.7);
      tags[3].position.set(spot - 2.6, y + 2.4, 1.7);
      deep.scale.y = 0.6 + shares[1] * 1.5;
      where.userData.set(`${kind} ground`);
      S.say(`${says} ${amount > 7 ? "Heavy rain: more runs off everywhere." : "Shares are rough."}`);
    };
    const place = () => {
      rainAt.forEach(([x, k], i) => {
        const t = (fall + k) % 1,
          y = 7 - 7 * t;
        if (i < amount * 6 && y > n28Hill(x) && x < 4.2) rain.userData.put(i, x, y, (k - 0.5) * 2);
        else rain.userData.put(i, 0, -9, 0, 0.001);
      });
      rain.userData.done();
    };
    S.buttons(Object.keys(N28_GROUNDS).map((n) => [n, () => ((kind = n), show())]));
    S.slider("Rain", [1, 10, 5, 1], "", (v) => ((amount = v), show(), place()));
    S.frame((dt) => {
      if (S.calm) return;
      fall = (fall + dt * 0.7) % 1;
      place();
    });
    camera.position.set(0, 3.5, 15);
    S.orbit.target.set(0, 1.6, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 22;
    life4Lift(S);
  },
};

/* weather.clouds-and-rain: where a cloud begins. A bubble of warm air is pushed up (by hot ground, a hill, or meeting air).
   It spreads out as it rises and so cools, about 10 °C for each km, while its dew point falls only about 2 °C. When the two
   meet the water in it turns to drops: the cloud base, about 125 m for each degree between air and dew point. */
SIMS["cloud-base-parcel"] = {
  title: "Where a cloud begins",
  run(S) {
    const { T, scene, camera } = S,
      KM = 1.5,
      ground = simShape(T, new T.BoxGeometry(11, 0.2, 5), 0x7aa05a, [0, -0.1, 0]),
      parcel = simShape(T, new T.SphereGeometry(0.4, 18, 12), 0xffa24a, [0, 0.4, 0], {
        transparent: true,
        opacity: 0.85,
      }),
      line = simShape(T, new T.BoxGeometry(9, 0.03, 0.03), 0xffffff, [0, 0, 0]),
      cloud = new T.Group(),
      puffs = [
        [-1.2, 0, 0.5],
        [-0.4, 0.25, 0.7],
        [0.5, 0.3, 0.7],
        [1.3, 0, 0.5],
        [0, 0.7, 0.6],
      ],
      lifts = [new T.Group(), new T.Group(), new T.Group()],
      airTag = life4Name(S, "Air", [0, 0, 0], 0.75),
      baseTag = life4Name(S, "Cloud starts here", [-2.8, 0, 0], 0.7),
      dewTag = life4Name(S, "Dew point", [3.6, 1.3, 1], 0.7),
      liftTags = ["Hot ground", "Hill pushes air up", "Cool air pushes under"].map((t) =>
        life4Name(S, t, [0, 0.6, 1.5], 0.5),
      );
    let heat = 30,
      damp = 60,
      lift = 0,
      u = 0.7;
    puffs.forEach(([x, y, r]) => cloud.add(simShape(T, new T.SphereGeometry(r, 12, 8), 0xf4f7fb, [x, y, 0])));
    // the three pushes
    lifts[0].add(
      simShape(T, new T.CylinderGeometry(1.1, 1.1, 0.06, 20), 0xff7a2a, [0, 0.02, 0], { emissive: 0xff5a00 }),
    );
    lifts[1].add(simShape(T, new T.SphereGeometry(1, 20, 10), 0x6f8a52, [0.9, -0.4, 0]));
    lifts[1].children[0].scale.set(3, 1, 2);
    lifts[2].add(
      simShape(T, new T.BoxGeometry(2.4, 0.9, 3), 0x9ec5e8, [1.9, 0.45, 0], { transparent: true, opacity: 0.8 }),
    );
    lifts[2].children[0].geometry.translate(0, 0, 0);
    scene.add(ground, parcel, line, cloud, ...lifts);
    for (let k = 1; k <= 4; k++) {
      life4Name(S, `${k} km`, [-4.9, k * KM, 0], 0.7);
      scene.add(simShape(T, new T.BoxGeometry(0.3, 0.03, 0.03), 0xaab6c8, [-4.2, k * KM, 0]));
    }
    scene.add(simShape(T, new T.BoxGeometry(0.03, 4 * KM, 0.03), 0xaab6c8, [-4.2, 2 * KM, 0]));
    const show = () => {
      const spread = (100 - damp) / 5,
        base = spread * 0.125,
        dew = heat - spread,
        h = u * 4.2,
        cold = h < base ? heat - 9.8 * h : heat - 9.8 * base - 6 * (h - base);
      parcel.position.set(lift === 1 ? -0.4 + h * 0.15 : 0, 0.4 + h * KM, 0);
      parcel.material.color.set(h > base ? 0xdde7f2 : 0xffa24a);
      cloud.visible = base < 3.9;
      cloud.position.set(0, base * KM + 0.5, 0);
      line.position.y = base * KM;
      line.visible = base < 4;
      baseTag.userData.set(base < 4 ? `Cloud starts at ${base.toFixed(1)} km` : "No cloud: too dry");
      baseTag.position.y = base < 4 ? base * KM + 0.6 : 4.5 * KM;
      airTag.userData.set(`Air ${Math.round(cold)} °C`);
      airTag.position.set(parcel.position.x + 1.7, parcel.position.y, 0);
      dewTag.userData.set(`Dew point ${Math.round(dew)} °C`);
      lifts.forEach((g, i) => (g.visible = liftTags[i].visible = i === lift));
      S.say(
        base < 3.9
          ? `Pushed-up air spreads out and cools. At ${base.toFixed(1)} km it is as cold as its dew point and a cloud begins.`
          : "This air is so dry it cools all the way up without making a cloud. Make it damper.",
      );
    };
    S.buttons(["Hot ground", "Hill", "Meeting air"].map((n, i) => [n, () => ((lift = i), show())]));
    S.slider("Ground heat", [15, 42, 30, 1], "°C", (v) => ((heat = v), show()));
    S.slider("Damp air", [30, 98, 60, 1], "%", (v) => ((damp = v), show()));
    S.frame((dt) => {
      if (S.calm) return;
      u = (u + dt / 7) % 1;
      show();
    });
    liftTags.forEach((t, i) => t.position.set([0, 0.9, 1.9][i], 0.55, 1.8));
    camera.position.set(0.5, 3.8, 13);
    S.orbit.target.set(0, 3, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
    life4Lift(S);
  },
};

/* weather.clouds-and-rain: the ten kinds of cloud at their usual heights (typical for a plain; the heights differ by place).
   One cloud is picked with the slider: it grows and the others fade, and its name, height and rain are said. */
const N28_CLOUDS = [
  ["Stratus", 0.6, 0, "A low grey sheet. At most a little drizzle."],
  ["Stratocumulus", 1.3, 1, "Low grey rolls. Rain is rare and light."],
  ["Cumulus", 1.6, 2, "Puffy fair-weather clouds. They can grow into storm clouds."],
  ["Nimbostratus", 2.1, 3, "A thick dark sheet. It brings steady rain."],
  ["Cumulonimbus", 5.5, 4, "From 0.5 to 12 km tall. Heavy showers, thunder and lightning."],
  ["Altostratus", 3.6, 5, "A grey veil over the Sun. Rain may come later."],
  ["Altocumulus", 4.6, 6, "Patches of small puffs. No rain by themselves."],
  ["Cirrostratus", 7.4, 7, "A thin ice veil that makes a ring round the Sun or Moon."],
  ["Cirrocumulus", 8.3, 8, "Tiny ripples of ice high up. No rain."],
  ["Cirrus", 9.2, 9, "Thin ice wisps. No rain, but weather may change soon."],
];
// the lane across the picture and the height scale for each cloud kind
const N28_LANE = [-3.6, -1.2, 1.2, 3.6];
const n28LaneOf = (i) => [0, 1, 2, 3, 3, 1, 0, 2, 0, 1][i];
// one cloud kind drawn from puffs [x, y, r, sx, sy] (sphere radius, squash across and up) in a group with its own material
const n28CloudKit = (T, i) => {
  const mat = simMat(
      T,
      [0xc9ced6, 0xd5d9df, 0xf6f8fb, 0x6f7885, 0x8a919c, 0xbfc5cd, 0xe9edf2, 0xe9f0f8, 0xf4f7fb, 0xf4f7fb][i],
      0.9,
      {
        transparent: true,
      },
    ),
    g = new T.Group(),
    puff = (x, y, r, sx = 1, sy = 1, sz = 1) =>
      g
        .add(simAt(new T.Mesh(new T.SphereGeometry(r, 12, 8), mat), x, y, 0))
        .children.at(-1)
        .scale.set(sx, sy, sz),
    bits = {
      0: () => puff(0, 0, 1.3, 1.4, 0.18, 0.8),
      1: () => [-1.2, -0.4, 0.5, 1.2].forEach((x, k) => puff(x, (k % 2) * 0.1, 0.5, 1.3, 0.55, 0.8)),
      2: () =>
        [
          [-0.7, 0, 0.55],
          [0, 0.25, 0.7],
          [0.75, 0, 0.55],
          [0.1, 0.65, 0.5],
        ].forEach(([x, y, r]) => puff(x, y, r)),
      3: () => puff(0, 0, 1.4, 1.5, 0.4, 0.9),
      4: () => {
        [
          [0, 0, 0.9],
          [0.1, 1, 0.8],
          [-0.1, 2, 0.8],
          [0, 3, 0.7],
        ].forEach(([x, y, r]) => puff(x, y * 1.4, r, 1, 1.2, 1));
        puff(0, 4.3, 1.6, 1.2, 0.22, 0.9);
      },
      5: () => puff(0, 0, 1.3, 1.5, 0.28, 0.9),
      6: () =>
        [-1.1, 0, 1.1].forEach((x, k) => [-0.3, 0.3].forEach((z, j) => puff(x, (k + j) * 0.05, 0.38, 1, 0.7, 1))),
      7: () => puff(0, 0, 1.5, 1.4, 0.08, 0.9),
      8: () => [-1, -0.5, 0, 0.5, 1].forEach((x, k) => [0, 0.35].forEach((y) => puff(x, y + k * 0.03, 0.16))),
      9: () =>
        [
          [-0.6, 0.3, 0.5],
          [0.2, 0, -0.3],
          [0.9, 0.3, 0.2],
        ].forEach(([x, y, a]) => puff(x, y + a * 0.2, 0.7, 1, 0.07, 0.15)),
    };
  bits[i]();
  return { g, mat };
};
SIMS["sky-ladder"] = {
  title: "The sky ladder: ten clouds",
  run(S) {
    const { T, scene, camera } = S,
      Y = 0.72,
      kits = N28_CLOUDS.map(([name, km, ,], i) => {
        const kit = n28CloudKit(T, i),
          lane = N28_LANE[n28LaneOf(i)];
        kit.g.position.set(lane, i === 4 ? 0.5 * Y : km * Y, 0);
        kit.g.scale.setScalar(i === 4 ? 0.9 : 1);
        scene.add(kit.g);
        kit.tag = life4Name(S, name, [lane, (i === 4 ? 0.5 : km) * Y + 1.1, 1.2], 0.8);
        return kit;
      });
    scene.add(
      simShape(T, new T.BoxGeometry(14, 0.2, 5), 0x7aa05a, [-0.5, -0.1, 0]),
      simShape(T, new T.BoxGeometry(0.04, 12 * Y, 0.04), 0xaab6c8, [-6.4, 6 * Y, 0]),
      simShape(T, new T.ConeGeometry(0.45, 8.8 * Y, 8), 0xffffff, [-5.6, 4.4 * Y, 0]),
      simShape(T, new T.BoxGeometry(0.7, 0.12, 0.12), 0xffffff, [-5.6, 10 * Y, 0]),
    );
    life4Name(S, "Everest 8.8 km", [-5.4, 9.4 * Y, 0], 0.55);
    life4Name(S, "Aeroplane 10 km", [-5.0, 10.9 * Y, 0], 0.55);
    for (const k of [2, 4, 6, 8, 10, 12])
      scene.add(simShape(T, new T.BoxGeometry(0.3, 0.03, 0.03), 0xaab6c8, [-6.4, k * Y, 0]));
    const pick = (v) => {
      const [name, km, , says] = N28_CLOUDS[v - 1];
      kits.forEach((kit, i) => {
        kit.mat.opacity = i === v - 1 ? 1 : 0.35;
        kit.g.scale.setScalar(i === v - 1 ? 1.25 : i === 4 ? 0.9 : 1);
        kit.tag.visible = i === v - 1;
      });
      S.say(`${name}: ${v === 5 ? "" : `about ${km} km up. `}${says}`);
    };
    S.slider("Pick a cloud", [1, 10, 5, 1], "", pick);
    camera.position.set(-0.5, 4.5, 16.5);
    S.orbit.target.set(-0.5, 4.4, 0);
    S.orbit.minDistance = 12;
    S.orbit.maxDistance = 30;
    life4Lift(S);
  },
};

/* weather.clouds-and-rain: a drop begins on a speck. Zoomed in far beyond real: a speck in the middle and water vapour flying
   about. As the air cools, vapour sticks to the speck and a drop grows. Without a speck it has nothing to hold on to. */
const N28_SPECKS = {
  Dust: { start: 50, tag: "Dust speck" },
  Salt: { start: 15, tag: "Salt grain" },
  Pollen: { start: 40, tag: "Pollen grain" },
  Bacterium: { start: 30, tag: "Bacterium (alive)" },
  None: { start: 999, tag: "No speck" },
};
const n28Speck = (T, kind) => {
  const g = new T.Group();
  if (kind === "Dust") g.add(simShape(T, new T.SphereGeometry(0.8, 6, 4), 0x8c8479, [0, 0, 0], { flatShading: true }));
  if (kind === "Salt") g.add(simShape(T, new T.BoxGeometry(1.1, 1.1, 1.1), 0xf4f4f4, [0, 0, 0]));
  if (kind === "Pollen") {
    g.add(simShape(T, new T.SphereGeometry(0.7, 14, 10), 0xe8c93a, [0, 0, 0]));
    for (let i = 0; i < 14; i++) {
      const a = Math.acos(1 - (2 * (i + 0.5)) / 14),
        b = i * 2.4,
        cone = simShape(T, new T.ConeGeometry(0.12, 0.35, 6), 0xd9a81e, [0, 0, 0]);
      cone.position.set(Math.sin(a) * Math.cos(b), Math.cos(a), Math.sin(a) * Math.sin(b)).multiplyScalar(0.82);
      cone.lookAt(cone.position.clone().multiplyScalar(2));
      cone.rotateX(Math.PI / 2);
      g.add(cone);
    }
  }
  if (kind === "Bacterium") {
    g.add(simShape(T, new T.CapsuleGeometry(0.45, 0.9, 6, 12), 0x5fae5a, [0, 0, 0]));
    g.rotation.z = 0.7;
  }
  return g;
};
SIMS["drop-on-speck"] = {
  title: "A drop begins on a speck",
  run(S) {
    const { T, scene, camera } = S,
      N = 120,
      rnd = simRandom(4),
      dots = waveDots(T, N, 0x6fc3ff, 0.12),
      home = Array.from({ length: N }, () => {
        const a = rnd() * 6.283,
          c = rnd() * 2 - 1,
          r = 1.6 + rnd() * 2.6;
        return [r * Math.sqrt(1 - c * c) * Math.cos(a), r * c, r * Math.sqrt(1 - c * c) * Math.sin(a), rnd() * 6.283];
      }),
      shell = simShape(T, new T.SphereGeometry(1, 28, 18), 0x6fc3ff, [0, 0, 0], { transparent: true, opacity: 0.4 }),
      holder = new T.Group(),
      what = life4Name(S, "Dust speck", [0, -1.5, 1.5], 0.7),
      air = life4Name(S, "Air", [-3.4, -3.4, 0], 0.7);
    let kind = "Dust",
      cool = 0,
      time = 0;
    scene.add(dots, shell, holder);
    life4Name(S, "Water vapour", [3.4, 2.7, 0], 0.6);
    life4Name(S, "Drawn huge", [3.4, -3.4, 0], 0.5);
    const drop = life4Name(S, "Water drop", [0, 0, 1.5], 0.6);
    const draw = () => {
      const { start, tag } = N28_SPECKS[kind],
        grown = simEase(cool, start, start + 30),
        R = 1 + 2.4 * grown,
        stuck = Math.floor(N * 0.8 * grown);
      holder.clear();
      holder.add(n28Speck(T, kind));
      shell.visible = drop.visible = grown > 0.02;
      shell.scale.setScalar(R);
      drop.position.set(0, R + 0.5, 1.5);
      what.userData.set(tag);
      air.userData.set(`Air ${Math.round(25 - 0.25 * cool)} °C`);
      for (let i = 0; i < N; i++) {
        const [x, y, z, ph] = home[i],
          len = Math.hypot(x, y, z),
          wob = S.calm ? 0 : Math.sin(time * 1.5 + ph) * 0.35;
        if (i < stuck) dots.userData.put(i, (x / len) * (R + 0.05), (y / len) * (R + 0.05), (z / len) * (R + 0.05));
        else dots.userData.put(i, x + wob, y + Math.cos(time + ph) * (S.calm ? 0 : 0.3), z + wob * 0.6);
      }
      dots.userData.done();
      S.say(
        kind === "None"
          ? "With no speck the vapour has nothing to hold on to. No drop begins, however cold it gets."
          : grown < 0.05
            ? "The air is warm. Water vapour flies about and does not stick."
            : grown < 0.95
              ? `The air is cooling. Vapour sticks to the ${tag.toLowerCase().replace(" (alive)", "")} and a drop grows.${kind === "Bacterium" ? " She is alive, and water gathers on her too." : ""}`
              : "A cloud drop is born! Billions of these make a cloud. Real specks are far smaller than the dot on an i.",
      );
    };
    S.buttons(Object.keys(N28_SPECKS).map((k) => [k, () => ((kind = k), draw())]));
    S.slider("Cool the air", [0, 100, 55, 1], "", (v) => ((cool = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      time += dt;
      draw();
    });
    camera.position.set(0, 1, 12.5);
    S.orbit.target.set(0, 0.5, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    life4Lift(S);
  },
};

/* weather.clouds-and-rain: dew. On a clear night the grass loses heat to the sky and gets colder than the air. Colder than its
   dew point, it makes drops from the water vapour in the air. A cloud blanket sends heat back, so there is no dew. */
SIMS["dew-night"] = {
  title: "Dew on a clear night",
  run(S) {
    const { T, scene, camera } = S,
      N = 220,
      rnd = simRandom(6),
      blades = new T.InstancedMesh(new T.ConeGeometry(0.05, 0.7, 4), simMat(T, 0x4f9a46, 0.9), N),
      beads = new T.InstancedMesh(new T.SphereGeometry(0.06, 8, 6), simMat(T, 0xdff3ff, 0.2), N),
      spot = Array.from({ length: N }, () => [(rnd() - 0.5) * 9, (rnd() - 0.5) * 3, 0.6 + rnd() * 0.3]),
      m4 = new T.Matrix4(),
      blanket = new T.Group(),
      out = simArrow(S, 0xff9b3c, 0.09),
      back = simArrow(S, 0xff6b8b, 0.09),
      airTag = life4Name(S, "Air", [3.2, 3.4, 1], 0.6),
      grassTag = life4Name(S, "Grass", [-3.6, 1.3, 1.9], 0.6),
      dewTag = life4Name(S, "Dew drops", [0.6, 0.8, 2.1], 0.6),
      backTag = life4Name(S, "Heat sent back", [3, 4.4, 1], 0.55);
    let hours = 8,
      cloudy = false;
    blades.frustumCulled = beads.frustumCulled = false;
    spot.forEach(([x, z, h], i) =>
      blades.setMatrixAt(i, m4.makeTranslation(x, h / 2 + 0.05, z).scale({ x: 1, y: h, z: 1 })),
    );
    [-2.5, 0, 2.5].forEach((x) =>
      blanket.add(
        simShape(T, new T.SphereGeometry(1.3, 14, 8), 0xaeb7c4, [x, 0, 0], { transparent: true, opacity: 0.9 }),
      ),
    );
    blanket.children.forEach((c) => c.scale.set(1.6, 0.45, 1));
    blanket.position.set(0, 6.2, -0.5);
    scene.add(
      blades,
      beads,
      blanket,
      out.g,
      back.g,
      simShape(T, new T.BoxGeometry(10, 0.3, 4), 0x5a4a3a, [0, -0.1, 0]),
      simShape(T, new T.SphereGeometry(0.5, 16, 12), 0xfff2c8, [-4.2, 7.6, -1], { emissive: 0xfff2c8 }),
    );
    life4Name(S, "Moon", [-4.2, 8.5, -1], 0.5);
    life4Name(S, "Dew point 14 °C", [3.2, 2.4, 1], 0.6);
    life4Name(S, "Heat leaves", [-2.8, 3.6, 1.4], 0.55);
    const cloudTag = life4Name(S, "Cloud blanket", [0, 7, 0], 0.6);
    const draw = () => {
      const air = 24 - 0.6 * hours,
        grass = cloudy ? 24 - 0.7 * hours : 24 - 1.6 * hours,
        dew = simSpan(14 - grass, 0, 4);
      blanket.visible = cloudTag.visible = backTag.visible = cloudy;
      beads.count = Math.floor(N * dew);
      for (let i = 0; i < beads.count; i++) {
        const [x, z, h] = spot[i];
        beads.setMatrixAt(i, m4.makeTranslation(x + 0.04, h + 0.02, z));
      }
      beads.instanceMatrix.needsUpdate = blades.instanceMatrix.needsUpdate = true;
      dewTag.visible = dew > 0.05;
      out.set(-1.2, 1.1, 1.4, 0, cloudy ? 2.8 : 5.6, 0);
      back.set(1.2, cloudy ? 3.9 : 1.1, 1.4, 0, cloudy ? -2.6 : 0, 0);
      backTag.position.set(2.8, 4.7, 1.4);
      grassTag.userData.set(`Grass ${Math.round(grass)} °C`);
      airTag.userData.set(`Air ${Math.round(air)} °C`);
      S.say(
        cloudy
          ? "Clouds send heat back down, so the grass stays warm. It is not colder than the dew point: no dew."
          : grass < 14
            ? "Heat escapes to the clear sky. The grass is colder than the dew point, so the air's water turns to drops on it."
            : "Heat escapes to the clear sky and the grass cools. Slide on to later in the night.",
      );
    };
    S.slider("Night hours", [0, 10, 8, 1], "", (v) => ((hours = v), draw()));
    S.toggle("Cloud blanket", false, (on) => ((cloudy = on), draw()));
    camera.position.set(0, 4.5, 14);
    S.orbit.target.set(0, 3.6, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
    life4Lift(S);
  },
};
