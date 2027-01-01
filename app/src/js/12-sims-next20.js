/* 3D scenes, group "next20": simple circuits, static charge and special materials (lists: app/content/3d_sims/batch03.md).
   Engine and the way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js; name tags: life4Name and
   life4Lift (12-sims-life4.js). Everything here that is not a scene starts with n20. Electrons and current are drawn as dots:
   a picture, not what atoms look like. */

// many small balls of one colour: put(i, x, y, z, size), then done(); a ball not put is out of sight
const n20Balls = (T, scene, count, color, r) => {
  const mesh = new T.InstancedMesh(new T.SphereGeometry(r, 10, 8), new T.MeshBasicMaterial({ color }), count),
    m = new T.Matrix4();
  mesh.frustumCulled = false;
  scene.add(mesh);
  return {
    mesh,
    put: (i, x, y, z, s = 1) => mesh.setMatrixAt(i, m.makeScale(s, s, s).setPosition(x, y, z)),
    done: () => (mesh.instanceMatrix.needsUpdate = true),
  };
};
// a path of straight pieces: at(u) gives the point a part u of the way along (a closed path goes round and round)
const n20Walk = (T, pts, closed = true) => {
  const v = pts.map((p) => new T.Vector3(...p)),
    cum = [0];
  if (closed) v.push(v[0]);
  for (let i = 1; i < v.length; i++) cum.push(cum[i - 1] + v[i].distanceTo(v[i - 1]));
  return (u) => {
    const d = (((u % 1) + 1) % 1) * cum[cum.length - 1];
    let i = 1;
    while (i < cum.length - 1 && cum[i] < d) i++;
    return v[i - 1].clone().lerp(v[i], (d - cum[i - 1]) / (cum[i] - cum[i - 1]));
  };
};
// the view: what the picture holds from `top` to `bottom` (up) and `halfW` either side of `cx`, kept in the top part of the
// view, clear of the text panel; `tilt` looks down on it by that many radians (call after every name tag is made)
const n20Fit = (S, top, bottom, halfW, cx = 0, tilt = 0.12) => {
  const d = Math.max((top - bottom) / 0.58, halfW * 1.9),
    ty = top - 0.26 * d;
  S.orbit.target.set(cx, ty, 0);
  S.camera.position.set(cx, ty + d * Math.sin(tilt), d * Math.cos(tilt));
  S.orbit.minDistance = d * 0.6;
  S.orbit.maxDistance = d * 1.8;
  life4Lift(S);
};
// a battery cell lying along x (length len): body, and a little cap at the plus end
const n20Cell = (T, [x, y, z], len) => {
  const g = new T.Group(),
    body = new T.Mesh(new T.CylinderGeometry(0.4, 0.4, len, 20), simMat(T, 0x2f6fb5, 0.4, { metalness: 0.3 })),
    cap = new T.Mesh(new T.CylinderGeometry(0.16, 0.16, 0.14, 14), simMat(T, 0xd8b040, 0.3, { metalness: 0.6 }));
  cap.position.y = len / 2 + 0.07;
  g.add(body, cap);
  g.rotation.z = -Math.PI / 2;
  return simAt(g, x, y, z);
};
// a lamp drawn like a circuit picture: a glass ball with a glowing middle; glow(k) from 0 (dark) to 1 (bright)
const n20Lamp = (S, [x, y, z], r) => {
  const T = S.T,
    g = new T.Group(),
    core = new T.Mesh(new T.SphereGeometry(r * 0.55, 16, 12), new T.MeshBasicMaterial({ color: 0x4a4038 })),
    glass = new T.Mesh(
      new T.SphereGeometry(r, 20, 14),
      simMat(T, 0xcfe8ff, 0.1, { transparent: true, opacity: 0.28, depthWrite: false }),
    ),
    halo = new T.Sprite(
      new T.SpriteMaterial({
        map: simFade(T, [
          [0, "rgba(255,225,130,1)"],
          [1, "rgba(255,200,80,0)"],
        ]),
        blending: T.AdditiveBlending,
        transparent: true,
        depthTest: false,
      }),
    );
  halo.layers.set(1);
  g.add(core, glass, halo);
  S.scene.add(simAt(g, x, y, z));
  return {
    g,
    glow(k) {
      core.material.color.setRGB(0.29 + 0.71 * k, 0.25 + 0.7 * k, 0.22 + 0.4 * k);
      halo.material.opacity = k;
      halo.scale.setScalar(r * (2 + 4 * k));
      halo.visible = k > 0.02;
    },
  };
};

SIMS["thin-thick-wire"] = {
  title: "Thin wire, thick wire",
  run(S) {
    const { T, scene } = S,
      copper = simMat(T, 0xc9733a, 0.4, { metalness: 0.5 }),
      thinMat = simMat(T, 0xb8bcc4, 0.4, { metalness: 0.5 }),
      thin = simRod(T, [-1.3, 1.5, 0], [1.3, 1.5, 0], 1, thinMat),
      dots = n20Balls(T, scene, 26, 0x6ec8ff, 0.17),
      walk = n20Walk(T, [
        [-4, -1.5, 0.3],
        [4, -1.5, 0.3],
        [4, 1.5, 0.3],
        [-4, 1.5, 0.3],
      ]),
      cells = [0, 1, 2].map((i) => {
        const c = n20Cell(T, [-4, -0.75 + i * 0.62, 0], 0.5);
        scene.add(c);
        return c;
      }),
      status = life4Name(S, "Thin wire", [0, 2.5, 0.3]),
      glowTag = life4Name(S, "", [0, 3.3, 0.3]),
      halo = new T.Sprite(
        new T.SpriteMaterial({
          map: simFade(T, [
            [0, "rgba(255,170,60,1)"],
            [1, "rgba(255,120,30,0)"],
          ]),
          blending: T.AdditiveBlending,
          transparent: true,
          depthTest: false,
        }),
      );
    halo.layers.set(1);
    halo.position.set(0, 1.5, 0.3);
    scene.add(halo, thin);
    [
      [-4, -1.5, 4, -1.5],
      [4, -1.5, 4, 1.5],
      [4, 1.5, 1.3, 1.5],
      [-1.3, 1.5, -4, 1.5],
      [-4, 1.5, -4, -1.5],
    ].forEach(([a, b, c, d]) => scene.add(simRod(T, [a, b, 0], [c, d, 0], 0.15, copper)));
    life4Name(S, "Battery", [-2.9, 0, 0.3]);
    life4Name(S, "Thick wire: stays cool", [0, -2.4, 0.3]);
    life4Name(S, "Blue dots = flow", [2.4, 0.2, 0.3]);
    n20Fit(S, 3.9, -2.9, 5.2);
    let size = 1,
      push = 2,
      heat = 0,
      at = 0;
    const draw = () => {
      const r = 0.03 + 0.03 * (size - 1);
      thin.scale.set(r, 1, r);
      heat = simClamp((((0.15 / r) ** 2 - 1) / 24) * (push / 2.2));
      thinMat.emissive.setRGB(heat, heat * 0.45, 0);
      thinMat.color.setRGB(0.72 + 0.28 * heat, 0.74 - 0.3 * heat, 0.77 - 0.55 * heat);
      halo.material.opacity = heat;
      halo.scale.setScalar(1 + 3 * heat);
      cells.forEach((c, i) => (c.visible = i < push));
      status.userData.set(size === 5 ? "Same wire" : "Thin wire");
      glowTag.userData.set(heat > 0.6 ? "Hot and glowing!" : heat > 0.1 ? "Warm" : "Cool");
      S.say(
        heat > 0.6
          ? "The same dots go round everywhere. The thin part is a tight squeeze, so it gets hot and glows."
          : heat > 0.1
            ? "A little warm. Try a thinner wire or more batteries to make it glow."
            : "The wire is as thick as the rest, so the dots slip through and it stays cool.",
      );
    };
    S.slider("Thickness", [1, 5, 1, 1], "", (v) => ((size = v), draw()));
    S.slider("Batteries", [1, 3, 2, 1], "", (v) => ((push = v), draw()));
    const move = (dt) => {
      at += dt * 0.025 * push;
      for (let i = 0; i < 26; i++) {
        const p = walk(at + i / 26);
        dots.put(i, p.x, p.y, p.z);
      }
      dots.done();
    };
    move(0);
    S.frame((dt) => !S.calm && move(dt));
  },
};

SIMS["home-in-parallel"] = {
  title: "Why homes are wired side by side",
  run(S) {
    const { T, scene } = S,
      copper = simMat(T, 0xc9733a, 0.4, { metalness: 0.5 }),
      X = [-1.6, 0.9, 3.4],
      names = ["Lamp 1", "Lamp 2", "Fan"],
      on = [true, true, true],
      TOP = 2.2,
      BOT = -2.0,
      lamps = [0, 1].map((i) => n20Lamp(S, [X[i], -0.3, 0.2], 0.55)),
      fan = new T.Group(),
      levers = X.map(() => new T.Group()),
      mainLever = new T.Group(),
      topDots = n20Balls(T, scene, 12, 0x6ec8ff, 0.13),
      botDots = n20Balls(T, scene, 12, 0x6ec8ff, 0.13),
      branchDots = X.map(() => n20Balls(T, scene, 7, 0x6ec8ff, 0.13)),
      state = life4Name(S, "", [2.4, 3.55, 0.3]);
    let main = true,
      cells = 2,
      at = 0;
    const rod = (a, b, c, d) => scene.add(simRod(T, [a, b, 0], [c, d, 0], 0.09, copper));
    rod(-4.6, TOP, -3.9, TOP);
    rod(-3.0, TOP, X[2], TOP);
    rod(-4.6, BOT, X[2], BOT);
    X.forEach((x, i) => (rod(x, TOP, x, 1.3), rod(x, 0.7, x, BOT), scene.add(simAt(levers[i], x, 1.3, 0))));
    levers.forEach((l) => l.add(simRod(T, [0, 0, 0], [0, -0.6, 0], 0.09, copper)));
    mainLever.add(simRod(T, [0, 0, 0], [0.9, 0, 0], 0.09, copper));
    scene.add(simAt(mainLever, -3.9, TOP, 0));
    scene.add(simAt(n20Cell(T, [-4.6, 0.1, 0], 1.6), -4.6, 0.1, 0));
    rod(-4.6, TOP, -4.6, 0.9);
    rod(-4.6, BOT, -4.6, -0.7);
    // the house behind
    scene.add(
      simShape(T, new T.BoxGeometry(10.6, 5.6, 0.2), 0xf0d9a8, [-0.6, 0.1, -0.8], { transparent: true, opacity: 0.3 }),
    );
    // the fan: three blades on a hub inside a ring
    fan.add(new T.Mesh(new T.TorusGeometry(0.62, 0.05, 8, 24), simMat(T, 0x9aa5b5)));
    for (let i = 0; i < 3; i++) {
      const b = simShape(T, new T.BoxGeometry(0.1, 0.52, 0.04), 0x5ab0e8, [0, 0, 0]);
      b.geometry.translate(0, 0.3, 0);
      b.rotation.z = (i * Math.PI * 2) / 3;
      fan.add(b);
    }
    scene.add(simAt(fan, X[2], -0.3, 0.2));
    life4Name(S, "Battery", [-4.3, -1.15, 0.3]);
    life4Name(S, "Main switch", [-3.3, 3.1, 0.3]);
    names.forEach((n, i) => life4Name(S, n, [X[i], -1.35, 0.3]));
    life4Name(S, "Switch", [X[1] + 0.05, 2.0, 0.3], 0.5);
    life4Name(S, "A model: never touch real sockets", [0, -3.1, 0.3], 0.6);
    n20Fit(S, 3.9, -3.5, 5.8);
    const lit = (i) => main && on[i];
    const draw = () => {
      const k = 0.35 + 0.22 * cells,
        n = [0, 1, 2].filter(lit).length;
      lamps.forEach((l, i) => l.glow(lit(i) ? k : 0));
      fan.children.forEach((c) => c.material.color.setHex(lit(2) ? 0xffffff : 0x666b75));
      levers.forEach((l, i) => (l.rotation.z = on[i] ? 0 : 0.8));
      mainLever.rotation.z = main ? 0 : 0.6;
      state.userData.set(!main ? "All dark" : n === 3 ? "All on" : n === 0 ? "All off" : `${n} on`);
      S.say(
        !main
          ? "The main switch is in the one path they all share, so the whole house goes dark."
          : "Each lamp has its own path from the battery, so each gets the full push. Switch one off: the others stay on.",
      );
    };
    names.forEach((n, i) => S.toggle(n, true, (v) => ((on[i] = v), draw())));
    S.toggle("Main", true, (v) => ((main = v), draw()));
    S.slider("Batteries", [1, 3, 2, 1], "", (v) => ((cells = v), draw()));
    const move = (dt) => {
      at += dt * 0.12 * cells;
      const xmax = [0, 1, 2].filter(lit).reduce((mx, i) => Math.max(mx, X[i]), -4.6);
      for (let i = 0; i < 12; i++) {
        const u = (at + i / 12) % 1,
          reach = xmax + 4.6;
        topDots.put(i, xmax > -4.6 ? -4.6 + u * reach : 0, xmax > -4.6 ? TOP : -99, 0.15);
        botDots.put(i, xmax > -4.6 ? xmax - u * reach : 0, xmax > -4.6 ? BOT : -99, 0.15);
      }
      X.forEach((x, b) => {
        for (let i = 0; i < 7; i++)
          lit(b)
            ? branchDots[b].put(i, x, TOP - 4.2 * ((at * 1.5 + i / 7) % 1), 0.15)
            : branchDots[b].put(i, 0, -99, 0);
        branchDots[b].done();
      });
      topDots.done();
      botDots.done();
    };
    move(0);
    S.frame((dt) => !S.calm && move(dt));
    S.frame((dt) => !S.calm && lit(2) && (fan.rotation.z -= dt * 3 * cells));
  },
};

SIMS["inside-a-bulb"] = {
  title: "Inside a light bulb",
  run(S) {
    const { T, scene } = S,
      s = 2.4,
      metal = simMat(T, 0x9aa0aa, 0.35, { metalness: 0.7 }),
      copper = simMat(T, 0xc9733a, 0.4, { metalness: 0.5 }),
      coilPts = [],
      glass = new T.Mesh(
        new T.SphereGeometry(0.56 * s, 28, 20),
        simMat(T, 0xdcefff, 0.05, { transparent: true, opacity: 0.22, depthWrite: false }),
      ),
      coilMat = new T.MeshBasicMaterial({ color: 0x6a5a48 }),
      halo = new T.Sprite(
        new T.SpriteMaterial({
          map: simFade(T, [
            [0, "rgba(255,225,130,1)"],
            [1, "rgba(255,200,80,0)"],
          ]),
          blending: T.AdditiveBlending,
          transparent: true,
          depthTest: false,
        }),
      ),
      dots = n20Balls(T, scene, 22, 0x6ec8ff, 0.1),
      fx = [-0.16, 0.16].map((x) => x * s);
    for (let i = 0; i <= 40; i++) {
      const u = i / 40;
      coilPts.push([
        fx[0] + (fx[1] - fx[0]) * u,
        0.7 * s + 0.07 * s * Math.sin(u * 62.8),
        0.07 * s * Math.cos(u * 62.8),
      ]);
    }
    const coil = [coilPts.slice(0, 18), coilPts.slice(17, 24), coilPts.slice(23)].map((pts) =>
        simTube(T, pts, 0.025 * s, coilMat, 80),
      ),
      CX = 1.5,
      CY = -1.0 * s,
      LOW = -0.75 * s,
      // the way the current goes: out of the cell, in at the tip, up one support, through the thin wire, down the other
      // and out at the side, back to the cell
      way = [
        [0, -0.5 * s, 0],
        [-0.12 * s, 0.1 * s, 0],
        ...coilPts.filter((_, i) => i % 4 === 0),
        [0.12 * s, 0.1 * s, 0],
        [0.26 * s, -0.12 * s, 0],
        [CX, -0.12 * s, 0],
        [CX, CY, 0],
        [-CX, CY, 0],
        [-CX, LOW, 0],
        [0, LOW, 0],
      ],
      walk = n20Walk(T, way);
    glass.position.y = 0.62 * s;
    halo.layers.set(1);
    halo.position.set(0, 0.7 * s, 0);
    scene.add(glass, halo, ...coil);
    scene.add(simShape(T, new T.CylinderGeometry(0.26 * s, 0.26 * s, 0.45 * s, 20), 0x9aa0aa, [0, -0.125 * s, 0]));
    scene.add(simShape(T, new T.CylinderGeometry(0.12 * s, 0.12 * s, 0.14 * s, 14), 0xd8b040, [0, -0.43 * s, 0]));
    for (let i = 0; i < 3; i++)
      scene.add(simShape(T, new T.TorusGeometry(0.265 * s, 0.025 * s, 6, 24), 0x7d838d, [0, (0.0 - i * 0.12) * s, 0]));
    [-1, 1].forEach((d) =>
      scene.add(simRod(T, [d * 0.12 * s, 0.1 * s, 0], [d * 0.16 * s, 0.7 * s, 0], 0.035 * s, metal)),
    );
    // the wires outside the bulb, from the tip and the side down to the cell
    [
      [0, -0.5 * s, 0, LOW],
      [0, LOW, -CX, LOW],
      [-CX, LOW, -CX, CY],
      [0.26 * s, -0.12 * s, CX, -0.12 * s],
      [CX, -0.12 * s, CX, CY],
    ].forEach(([a, b, c, d]) => scene.add(simRod(T, [a, b, 0], [c, d, 0], 0.07, copper)));
    scene.add(simRod(T, [-CX, CY, 0], [-0.9, CY, 0], 0.07, copper), simRod(T, [0.9, CY, 0], [CX, CY, 0], 0.07, copper));
    scene.add(n20Cell(T, [0, CY, 0], 1.3));
    life4Name(S, "Glass", [-2.3, 2.6, 0.4]);
    life4Name(S, "Thin wire", [2.4, 1.9, 0.4]);
    life4Name(S, "Tip contact", [-2.8, -1.3, 0.4]);
    life4Name(S, "Side contact", [2.9, -0.3, 0.4]);
    life4Name(S, "Battery", [0, CY - 0.85, 0.4]);
    n20Fit(S, 3.1, -3.3, 3.8);
    let push = 2,
      cut = false,
      at = 0;
    const draw = () => {
      const k = cut ? 0 : push / 3;
      coilMat.color.setRGB(0.42 + 0.58 * k, 0.35 + 0.55 * k, 0.28 + 0.2 * k);
      halo.material.opacity = k;
      halo.scale.setScalar(s * (0.4 + 1.3 * k));
      halo.visible = k > 0.02;
      coil[1].visible = !cut;
      S.say(
        cut
          ? "The thin wire is broken, so the loop is open. No dots can go round and the bulb stays dark."
          : push === 0
            ? "No battery, no push, no glow. The dots wait."
            : "Dots go in at the tip, through the thin wire and out at the side. The thin wire is the part that glows.",
      );
    };
    S.slider("Batteries", [0, 3, 2, 1], "", (v) => ((push = v), draw()));
    S.toggle("Break the wire", false, (v) => ((cut = v), draw()));
    const move = (dt) => {
      at += dt * 0.03 * push;
      for (let i = 0; i < 22; i++) {
        const p = walk(at + i / 22);
        cut || push === 0 ? dots.put(i, 0, -99, 0) : dots.put(i, p.x, p.y, p.z + 0.1);
      }
      dots.done();
    };
    move(0);
    S.frame((dt) => !S.calm && move(dt));
  },
};

// the things you can rub together, from the one that gives electrons away most easily to the one that holds on to them
const N20_LADDER = ["Hair", "Wool", "Silk", "Cotton", "Wood", "Rubber", "Plastic wrap", "PVC pipe"];

SIMS["charge-ladder"] = {
  title: "The charge ladder",
  run(S) {
    const { T, scene } = S,
      plus = n20Balls(T, scene, 12, 0xff5a4f, 0.14),
      minus = n20Balls(T, scene, 24, 0x59a8ff, 0.14),
      spot = (k) =>
        [
          [1.4, 2.0],
          [1.4, -0.5],
        ][k],
      rungs = N20_LADDER.map((name, i) => {
        const y = 3.3 - i * 0.68,
          shade = new T.Color(0xe0554a).lerp(new T.Color(0x4a8ee0), i / 7),
          bar = simShape(T, new T.BoxGeometry(2.7, 0.56, 0.2), shade.getHex(), [-3.5, y, 0]);
        scene.add(bar);
        life4Name(S, name, [-3.5, y, 0.35], 0.5);
        return bar;
      }),
      pick = [1, 7],
      mark = [life4Name(S, "A", [-5.3, 0, 0.3], 0.6), life4Name(S, "B", [-5.3, 0, 0.3], 0.6)],
      tag = [
        life4Name(S, "", [spot(0)[0], spot(0)[1] + 1.15, 0.4]),
        life4Name(S, "", [spot(1)[0], spot(1)[1] + 1.15, 0.4]),
      ],
      blocks = [0, 1].map((k) =>
        simShape(T, new T.BoxGeometry(3.1, 1.7, 0.3), k ? 0x6c7ea0 : 0xa6896a, [...spot(k), 0]),
      );
    let rubbed = 70;
    scene.add(...blocks);
    life4Name(S, "Gives electrons away", [-3.5, 4.1, 0.35], 0.5);
    life4Name(S, "Holds on tight", [-3.5, -2.1, 0.35], 0.5);
    life4Name(S, "Red dot = plus", [1.4, 4.8, 0.4], 0.5);
    life4Name(S, "Blue dot = electron", [1.4, 4.05, 0.4], 0.5);
    n20Fit(S, 5.2, -2.5, 4.4, -1.0, 0.05);
    const draw = () => {
      const [a, b] = pick,
        gap = Math.abs(a - b),
        top = a < b ? 0 : 1,
        n = gap === 0 ? 0 : Math.min(5, Math.ceil(gap * 0.75)),
        moved = Math.round((n * rubbed) / 100),
        count = [
          6 - (top === 0 ? moved : 0) + (top === 1 ? moved : 0),
          6 + (top === 0 ? moved : 0) - (top === 1 ? moved : 0),
        ];
      let ip = 0,
        im = 0;
      [0, 1].forEach((k) => {
        const [x, y] = spot(k);
        for (let j = 0; j < 6; j++) plus.put(ip++, x - 1.2 + (j % 2) * 0.4, y + 0.5 - Math.floor(j / 2) * 0.5, 0.25);
        for (let j = 0; j < count[k]; j++)
          minus.put(im++, x + 0.1 + (j % 4) * 0.4, y + 0.5 - Math.floor(j / 4) * 0.5, 0.25);
        const net = count[k] === 6 ? 0 : 6 - count[k];
        tag[k].userData.set(
          net === 0 ? N20_LADDER[pick[k]] : `${N20_LADDER[pick[k]]}: ${net > 0 ? "lost" : "gained"} ${Math.abs(net)}`,
        );
      });
      for (; ip < 12; ) plus.put(ip++, 0, -99, 0);
      for (; im < 24; ) minus.put(im++, 0, -99, 0);
      plus.done();
      minus.done();
      rungs.forEach((r, i) => r.scale.set(1, 1, i === a || i === b ? 1.8 : 1));
      mark.forEach((m, k) => m.position.set(-5.4, 3.3 - pick[k] * 0.68 + (a === b ? (k ? -0.25 : 0.25) : 0), 0.4));
      S.say(
        gap === 0
          ? "Two of the same: nothing moves. Pick two different things."
          : moved === 0
            ? "Rub them! Electrons will pass from the one higher on the ladder to the lower one."
            : `${N20_LADDER[pick[top]]} gave electrons to ${N20_LADDER[pick[1 - top]]}. Lists differ a little; why rubbing moves them is still argued.`,
      );
    };
    const [bA, bB] = S.buttons([
      ["A: Wool", () => change(0)],
      ["B: PVC pipe", () => change(1)],
    ]);
    const rub = S.slider("Rub", [0, 100, 70, 5], "", (v) => ((rubbed = v), draw()));
    const change = (k) => {
      pick[k] = (pick[k] + 1) % 8;
      [bA, bB][k].textContent = `${"AB"[k]}: ${N20_LADDER[pick[k]]}`;
      rub.set(0);
    };
  },
};

SIMS["two-tapes"] = {
  title: "Two tapes: two kinds of charge",
  run(S) {
    const { T, scene } = S,
      L = 3,
      Y = 3.4,
      kinds = [1, -1],
      holds = [0, 1].map(() => new T.Group()),
      reds = n20Balls(T, scene, 12, 0xff5a4f, 0.13),
      blues = n20Balls(T, scene, 12, 0x59a8ff, 0.13),
      names = [life4Name(S, "", [-2, Y + 1.1, 0.3]), life4Name(S, "", [2, Y + 1.1, 0.3])],
      verdict = life4Name(S, "", [0, -0.7, 0.3]);
    let gap = 1.8;
    scene.add(simShape(T, new T.BoxGeometry(8.6, 0.16, 0.3), 0x8d6e4a, [0, Y + 0.08, 0]));
    holds.forEach((h) => {
      h.add(
        simShape(T, new T.BoxGeometry(0.5, L, 0.05), 0xe8d9a0, [0, -L / 2, 0], { transparent: true, opacity: 0.85 }),
      );
      scene.add(h);
    });
    life4Name(S, "Red dots = plus", [-2.6, -1.3, 0.4], 0.5);
    life4Name(S, "Blue dots = minus", [2.6, -1.3, 0.4], 0.5);
    n20Fit(S, 5.0, -1.9, 4.5);
    const draw = () => {
      const same = kinds[0] === kinds[1],
        a = same
          ? Math.min(0.75, 2.4 / gap ** 2)
          : Math.min(0.75, 2.4 / gap ** 2, Math.asin(Math.min(1, gap / (2 * L)))),
        sw = same ? -a : a;
      holds.forEach((h, i) => {
        h.position.set((i ? 1 : -1) * (gap / 2), Y, 0);
        h.rotation.z = i ? -sw : sw;
      });
      let ir = 0,
        ib = 0;
      holds.forEach((h, i) => {
        for (let j = 0; j < 5; j++) {
          const d = 0.5 + j * 0.55,
            p = [h.position.x + Math.sin(h.rotation.z) * d, Y - Math.cos(h.rotation.z) * d];
          kinds[i] > 0 ? reds.put(ir++, p[0], p[1], 0.1) : blues.put(ib++, p[0], p[1], 0.1);
        }
        names[i].userData.set(kinds[i] > 0 ? "Top tape" : "Bottom tape");
        names[i].position.set((i ? 1 : -1) * (gap / 2 + 1.4), Y + 1.0, 0.3);
      });
      for (; ir < 12; ) reds.put(ir++, 0, -99, 0);
      for (; ib < 12; ) blues.put(ib++, 0, -99, 0);
      reds.done();
      blues.done();
      verdict.userData.set(a < 0.06 ? "Too far apart" : same ? "Push apart" : "Pull together");
      S.say(
        same
          ? "Two tapes of the same kind push each other away. Bring them closer to push harder."
          : "A top tape and a bottom tape pull together. There are two kinds of charge, and different kinds attract.",
      );
    };
    S.buttons([
      ["Both top", () => ((kinds[0] = kinds[1] = 1), draw())],
      ["Both bottom", () => ((kinds[0] = kinds[1] = -1), draw())],
      ["One each", () => ((kinds[0] = 1), (kinds[1] = -1), draw())],
    ]);
    S.slider("Distance apart", [0.8, 5, 1.8, 0.1], "", (v) => ((gap = v), draw()));
  },
};

// the push or pull of two charges on a line: field lines traced from each charge, arrows for the force
SIMS["charge-push-pull"] = {
  title: "Charges: push, pull and distance",
  run(S) {
    const { T, scene } = S,
      Y = 1.4,
      q = [2, -2],
      MAXSEG = 3600,
      pos = new Float32Array(MAXSEG * 6),
      lines = new T.LineSegments(
        new T.BufferGeometry().setAttribute("position", new T.BufferAttribute(pos, 3)),
        new T.LineBasicMaterial({ color: 0xffe08a }),
      ),
      balls = [0, 1].map(() => new T.Mesh(new T.SphereGeometry(1, 24, 16), simMat(T, 0xff5a4f, 0.4))),
      arrows = [0, 1].map(() => simArrow(S, 0xffffff, 0.13)),
      tags = [life4Name(S, "", [-1, Y - 1.5, 0.4]), life4Name(S, "", [1, Y - 1.5, 0.4])];
    let d = 4,
      numbers = false,
      showLines = true;
    lines.frustumCulled = false;
    scene.add(lines, ...balls);
    life4Name(S, "White arrows: push or pull", [0, Y + 2.9, 0.4], 0.5);
    life4Name(S, "Yellow lines: the field", [0, Y - 2.6, 0.4], 0.5);
    n20Fit(S, 4.8, -2.0, 5.6);
    const field = (x, y) => {
      let ex = 0,
        ey = 0;
      [-d / 2, d / 2].forEach((cx, i) => {
        const dx = x - cx,
          r2 = dx * dx + y * y,
          r3 = r2 * Math.sqrt(r2);
        ex += (q[i] * dx) / r3;
        ey += (q[i] * y) / r3;
      });
      return [ex, ey];
    };
    const trace = () => {
      let n = 0;
      [-d / 2, d / 2].forEach((cx, i) => {
        if (!q[i]) return;
        const r0 = 0.4 + 0.12 * Math.abs(q[i]) + 0.05;
        for (let a = 0; a < 12; a++) {
          let x = cx + r0 * Math.cos((a / 12) * 6.283),
            y = r0 * Math.sin((a / 12) * 6.283);
          for (let s = 0; s < 150 && n < MAXSEG; s++) {
            const [ex, ey] = field(x, y),
              m = Math.hypot(ex, ey) || 1,
              nx = x + ((q[i] > 0 ? 1 : -1) * (0.1 * ex)) / m,
              ny = y + ((q[i] > 0 ? 1 : -1) * (0.1 * ey)) / m;
            pos.set([x, y + Y, 0, nx, ny + Y, 0], n++ * 6);
            x = nx;
            y = ny;
            if (
              Math.abs(x) > 5.4 ||
              Math.abs(y) > 3 ||
              [-d / 2, d / 2].some((c, j) => j !== i && Math.hypot(x - c, y) < 0.5)
            )
              break;
          }
        }
      });
      lines.geometry.setDrawRange(0, n * 2);
      lines.geometry.attributes.position.needsUpdate = true;
    };
    const draw = () => {
      const f = Math.abs(q[0] * q[1]) / (d * d),
        len = Math.min(3.2, 8 * f),
        dir = Math.sign(q[0] * q[1]);
      balls.forEach((b, i) => {
        b.position.set((i ? 1 : -1) * (d / 2), Y, 0);
        b.scale.setScalar(0.35 + 0.12 * Math.abs(q[i]));
        b.material.color.setHex(q[i] > 0 ? 0xff5a4f : q[i] < 0 ? 0x4f9bff : 0x9aa0aa);
        tags[i].position.set(b.position.x, Y - 1.5, 0.4);
        tags[i].userData.set(`${i ? "Right" : "Left"}: ${q[i] > 0 ? "+" + q[i] : q[i] < 0 ? "−" + -q[i] : "none"}`);
        arrows[i].set(b.position.x, Y + 1.0 + 0.1 * Math.abs(q[i]), 0.3, (i ? -1 : 1) * (dir < 0 ? 1 : -1) * len, 0, 0);
      });
      lines.visible = showLines;
      trace();
      const how =
        dir < 0
          ? "Different kinds pull together."
          : dir > 0
            ? "The same kind push apart."
            : "A charge of none feels nothing.";
      S.say(
        numbers && dir
          ? `${how} Force = ${Math.abs(q[0])} × ${Math.abs(q[1])} ÷ (${d} × ${d}) = ${f.toFixed(2)} (model units).`
          : `${how} Twice as far: only a quarter of the force. Lines are a picture of the field.`,
      );
    };
    S.slider("Distance", [2, 8, 4, 1], "", (v) => ((d = v), draw()));
    S.slider("Left charge", [-3, 3, 2, 1], "", (v) => ((q[0] = v), draw()));
    S.slider("Right charge", [-3, 3, -2, 1], "", (v) => ((q[1] = v), draw()));
    S.toggle("Lines", true, (v) => ((showLines = v), draw()));
    S.toggle("Numbers", false, (v) => ((numbers = v), draw()));
  },
};

SIMS["metal-box-shield"] = {
  title: "A metal box keeps the field out",
  run(S) {
    const { T, scene } = S,
      YC = 1.6,
      COLS = 7,
      ROWS = 5,
      N = COLS * ROWS,
      shafts = new T.InstancedMesh(new T.BoxGeometry(1, 0.07, 0.07), new T.MeshBasicMaterial({ color: 0xffe08a }), N),
      heads = new T.InstancedMesh(new T.ConeGeometry(0.17, 0.3, 10), new T.MeshBasicMaterial({ color: 0xffe08a }), N),
      m = new T.Matrix4(),
      q = new T.Quaternion().setFromAxisAngle(new T.Vector3(0, 0, 1), -Math.PI / 2),
      box = simShape(T, new T.BoxGeometry(3.4, 3.2, 1.4), 0xaeb7c4, [0, YC, 0], {
        transparent: true,
        depthWrite: false,
        metalness: 0.8,
      }),
      bead = new T.Group(),
      state = life4Name(S, "", [0, YC + 2.6, 0.9]);
    let gaps = 0;
    shafts.frustumCulled = heads.frustumCulled = false;
    box.renderOrder = 2;
    scene.add(
      shafts,
      heads,
      box,
      new T.LineSegments(new T.EdgesGeometry(box.geometry), new T.LineBasicMaterial({ color: 0xffffff })),
    );
    scene.children[scene.children.length - 1].position.y = YC;
    scene.add(simShape(T, new T.BoxGeometry(0.2, 4.4, 1.4), 0xe0554a, [-4.9, YC, 0]));
    scene.add(simShape(T, new T.BoxGeometry(0.2, 4.4, 1.4), 0x4a8ee0, [4.9, YC, 0]));
    bead.add(
      simRod(T, [0, 0, 0], [0, -1.1, 0], 0.02, simMat(T, 0xffffff)),
      simShape(T, new T.SphereGeometry(0.22, 14, 10), 0xffd040, [0, -1.1, 0]),
    );
    scene.add(simAt(bead, 0, YC + 1.3, 0));
    life4Name(S, "Plus plate", [-3.8, YC + 2.6, 0.4], 0.5);
    life4Name(S, "Minus plate", [3.8, YC + 2.6, 0.4], 0.5);
    life4Name(S, "Metal box", [0, 0.2, 0.9]);
    life4Name(S, "Light bead", [2.55, YC - 0.2, 0.9], 0.5);
    life4Name(S, "Arrows = the push", [0, YC - 3.0 + 0.4, 0.9], 0.5);
    n20Fit(S, 4.6, -1.8, 5.2, 0, 0.2);
    const draw = () => {
      const leak = gaps / 100;
      let i = 0;
      for (let r = 0; r < ROWS; r++)
        for (let c = 0; c < COLS; c++) {
          const x0 = -4.2 + 1.2 * c,
            y = YC + (r - 2) * 1.1,
            inside = Math.abs(x0 + 0.5) < 1.7 && Math.abs(y - YC) < 1.6,
            L = inside ? leak : 1,
            show = L > 0.12;
          shafts.setMatrixAt(
            i,
            show
              ? m.makeScale(Math.max(0.01, L - 0.2), 1, 1).setPosition(x0 + (L - 0.2) / 2, y, 0.1)
              : m.makeScale(0, 0, 0),
          );
          heads.setMatrixAt(
            i,
            show ? m.compose(new T.Vector3(x0 + L - 0.1, y, 0.1), q, new T.Vector3(1, 1, 1)) : m.makeScale(0, 0, 0),
          );
          i++;
        }
      shafts.instanceMatrix.needsUpdate = heads.instanceMatrix.needsUpdate = true;
      box.material.opacity = 0.55 - 0.45 * leak;
      bead.rotation.z = 0.55 * leak;
      state.userData.set(leak < 0.05 ? "Nothing inside" : leak > 0.8 ? "Wide open" : "Some gets in");
      S.say(
        leak < 0.05
          ? "A closed metal box: the field inside is zero. The charges in the metal shuffle to cancel it. A car works this way in lightning."
          : "The bigger the gaps, the more field gets in. The light bead leans to show how much.",
      );
    };
    S.slider("Gaps in the box", [0, 100, 0, 5], "%", (v) => ((gaps = v), draw()));
  },
};

SIMS["transistor-switch"] = {
  title: "A switch with nothing that moves",
  run(S) {
    const { T, scene } = S,
      Z = 1.2,
      copper = simMat(T, 0xc9733a, 0.4, { metalness: 0.5 }),
      lamp = n20Lamp(S, [1.2, 3.4, Z], 0.55),
      channel = simShape(T, new T.BoxGeometry(3.6, 0.14, 2.24), 0x7d8798, [0, -0.07, 0]),
      gate = simShape(T, new T.BoxGeometry(3.4, 0.4, 2.2), 0xb8a060, [0, 0.38, 0]),
      plus = n20Balls(T, scene, 8, 0xff5a4f, 0.13),
      dots = n20Balls(T, scene, 22, 0x6ec8ff, 0.12),
      walk = n20Walk(T, [
        [-3, 0.15, Z],
        [3, 0.15, Z],
        [3, 3.4, Z],
        [-3, 3.4, Z],
      ]),
      tag = life4Name(S, "", [0, 0.2, Z + 0.4], 0.5);
    let push = 70,
      who = false,
      at = 0;
    scene.add(channel, gate, simShape(T, new T.BoxGeometry(8.4, 1.0, 2.2), 0x8a96a8, [0, -0.52, 0]));
    scene.add(
      simShape(T, new T.BoxGeometry(3.4, 0.1, 2.2), 0xe8f0ff, [0, 0.12, 0], { transparent: true, opacity: 0.6 }),
    );
    [-3, 3].forEach((x) => scene.add(simShape(T, new T.BoxGeometry(2.2, 1.02, 2.2), 0x4aa8d8, [x, -0.51, 0])));
    [
      [-3, 0, -3, 3.4],
      [3, 0, 3, 3.4],
      [-3, 3.4, -2.1, 3.4],
      [-1.1, 3.4, 0.65, 3.4],
      [1.75, 3.4, 3, 3.4],
    ].forEach(([a, b, c, d]) => scene.add(simRod(T, [a, b, Z], [c, d, Z], 0.08, copper)));
    scene.add(n20Cell(T, [-1.6, 3.4, Z], 1.0));
    life4Name(S, "Source", [-3, -0.5, Z + 0.3]);
    life4Name(S, "Drain", [3, -0.5, Z + 0.3]);
    life4Name(S, "Gate", [0, 1.3, Z]);
    life4Name(S, "Silicon", [0, -0.6, Z + 0.2], 0.5);
    life4Name(S, "Lamp", [1.2, 4.3, Z]);
    life4Name(S, "Battery", [-1.6, 4.2, Z]);
    life4Name(S, "Red dots = push on the gate", [0, 2.1, Z], 0.5);
    n20Fit(S, 4.6, -1.2, 4.6, 0, 0.3);
    const draw = () => {
      const open = simSpan(push, 40, 60);
      channel.material.color.setRGB(0.49 - 0.2 * open, 0.53 + 0.3 * open, 0.6 + 0.35 * open);
      gate.material.color.setRGB(0.72 + 0.28 * (push / 100), 0.63 - 0.15 * (push / 100), 0.38);
      for (let i = 0; i < 8; i++)
        i < Math.round(push / 12.5) ? plus.put(i, -1.4 + i * 0.4, 0.8, Z - 0.5) : plus.put(i, 0, -99, 0);
      plus.done();
      lamp.glow(open);
      tag.userData.set(open > 0.5 ? "Channel: open" : "Channel: shut");
      S.say(
        who
          ? "J. C. Bose used crystals to catch radio waves around 1900. Bardeen, Brattain and Shockley made the transistor in 1947; many unnamed workers, many of them women, built the chips."
          : open > 0.5
            ? "A high push on the gate pulls electrons into the channel. The switch is on and the lamp lights."
            : "A low push on the gate: the channel is shut, no dots cross and the lamp is dark.",
      );
    };
    S.slider("Gate push", [0, 100, 70, 5], "", (v) => ((push = v), draw()));
    S.toggle("Who made it?", false, (v) => ((who = v), draw()));
    const move = (dt) => {
      at += dt * 0.07 * simSpan(push, 40, 60);
      for (let i = 0; i < 22; i++) {
        const p = walk(at + i / 22);
        dots.put(i, p.x, p.y, p.z);
      }
      dots.done();
    };
    move(0);
    S.frame((dt) => !S.calm && move(dt));
  },
};

SIMS["super-cold-wire"] = {
  title: "Zero resistance when very cold",
  run(S) {
    const { T, scene } = S,
      TC = 92,
      DX = -3.0,
      disc = simShape(T, new T.CylinderGeometry(1.6, 1.6, 0.3, 40), 0x888d95, [DX, 0.15, 0]),
      magnet = new T.Group(),
      graph = simPicture(S, [2.5, 1.2, 0], [200, 150], 0.032, false, true),
      stateTag = life4Name(S, "", [DX, 3.4, 0.5]);
    let temp = 70,
      float = 0,
      bob = 0;
    scene.add(disc, simShape(T, new T.CylinderGeometry(1.8, 1.8, 0.7, 40), 0xdfe8f0, [DX, -0.35, 0]));
    magnet.add(
      simShape(T, new T.BoxGeometry(0.9, 0.3, 0.6), 0xd9453a, [-0.25, 0, 0]),
      simShape(T, new T.BoxGeometry(0.5, 0.3, 0.6), 0xeeeeee, [0.45, 0, 0]),
    );
    scene.add(magnet);
    life4Name(S, "Cold disc", [DX, -1.2, 0.5]);
    life4Name(S, "Magnet", [DX, 2.6, 0.5]);
    n20Fit(S, 3.9, -1.7, 5.6, 0.3, 0.3);
    const R = (t, sup) => (sup ? (t < TC ? 0 : 0.3 + (0.7 * (t - TC)) / (300 - TC)) : 0.04 + 0.96 * (t / 300)),
      px = (t) => 30 + (t / 300) * 160,
      py = (r) => 112 - r * 80;
    const plot = () => {
      const g = graph.g;
      g.clearRect(0, 0, 200, 150);
      g.fillStyle = "rgba(8,14,32,.85)";
      g.fillRect(0, 0, 200, 150);
      g.strokeStyle = "#8a96b0";
      g.lineWidth = 1.5;
      g.beginPath();
      g.moveTo(30, 22);
      g.lineTo(30, 112);
      g.lineTo(194, 112);
      g.stroke();
      g.setLineDash([3, 3]);
      g.beginPath();
      g.moveTo(px(TC), 22);
      g.lineTo(px(TC), 112);
      g.stroke();
      g.setLineDash([]);
      [
        [false, "#b0b8c8"],
        [true, "#5fd8ff"],
      ].forEach(([sup, col]) => {
        g.strokeStyle = col;
        g.lineWidth = 3;
        g.beginPath();
        for (let t = 0; t <= 300; t += 4) (t ? g.lineTo : g.moveTo).call(g, px(t), py(R(t, sup)));
        g.stroke();
      });
      g.fillStyle = "#ffe08a";
      g.beginPath();
      g.arc(px(temp), py(R(temp, true)), 6, 0, 6.283);
      g.fill();
      g.font = "700 15px sans-serif";
      g.fillStyle = "#fff";
      g.fillText("Resistance", 34, 16);
      g.fillStyle = "#c4ccdc";
      g.fillText("Copper", 128, 76);
      g.fillStyle = "#5fd8ff";
      g.fillText("This disc", 100, 38);
      g.fillStyle = "#fff";
      g.fillText("Colder → warmer", 60, 146);
      g.fillText("92 K", px(TC) - 14, 126);
      graph.done();
    };
    const draw = () => {
      const cold = temp < TC;
      disc.material.color.setHex(cold ? 0x2f78c8 : 0x888d95);
      stateTag.userData.set(cold ? "Floating!" : "Sitting");
      plot();
      S.say(
        cold
          ? "Below about 92 K the disc has no resistance at all, and the magnet floats. Real ones need liquid nitrogen, −196 °C."
          : "Warm: the disc has resistance like any material, so the magnet just sits on it. Slide colder.",
      );
    };
    S.slider("Temperature", [20, 300, 70, 5], " K", (v) => ((temp = v), draw()));
    const lift = (dt) => {
      float += ((temp < TC ? 1 : 0) - float) * Math.min(1, dt * 4);
      bob += S.calm ? 0 : dt;
      magnet.position.set(DX, 0.45 + 1.2 * float + 0.05 * float * Math.sin(bob * 2.5), 0);
    };
    float = temp < TC ? 1 : 0;
    lift(0);
    S.frame(lift);
  },
};

SIMS["peel-to-one-layer"] = {
  title: "Peeling graphite to one layer",
  run(S) {
    const { T, scene } = S,
      B = 0.42,
      GAP = 0.8,
      A = B * Math.sqrt(3),
      atoms = [],
      bonds = [],
      seenA = new Map(),
      seenB = new Set(),
      key = (x, z) => `${Math.round(x * 100)},${Math.round(z * 100)}`;
    for (let i = -2; i <= 2; i++)
      for (let j = -2; j <= 2; j++) {
        if (Math.abs(i + j) > 2) continue;
        const cx = i * A + (j * A) / 2,
          cz = (j * A * Math.sqrt(3)) / 2,
          ring = [0, 1, 2, 3, 4, 5].map((k) => [
            cx + B * Math.cos(Math.PI / 6 + (k * Math.PI) / 3),
            cz + B * Math.sin(Math.PI / 6 + (k * Math.PI) / 3),
          ]);
        ring.forEach(([x, z], k) => {
          if (!seenA.has(key(x, z))) seenA.set(key(x, z), 1), atoms.push([x, z]);
          const [x2, z2] = ring[(k + 1) % 6],
            id = [key(x, z), key(x2, z2)].sort().join("|");
          if (!seenB.has(id)) seenB.add(id), bonds.push([x, z, x2, z2]);
        });
      }
    const LAYERS = 6,
      mat = new T.MeshStandardMaterial({ color: 0x6fd3ff, roughness: 0.4, transparent: true, opacity: 0.6 }),
      ball = new T.InstancedMesh(new T.SphereGeometry(0.1, 12, 8), mat, atoms.length * LAYERS),
      stick = new T.InstancedMesh(new T.CylinderGeometry(0.03, 0.03, 1, 6), mat, bonds.length * LAYERS),
      m = new T.Matrix4(),
      up = new T.Vector3(0, 1, 0),
      tape = simShape(T, new T.BoxGeometry(4.6, 0.05, 3.2), 0xf0c040, [0, 0, 0], { transparent: true, opacity: 0.55 }),
      tapeTag = life4Name(S, "Sticky tape", [3.0, 0, 0.8], 0.5),
      look = life4Name(S, "", [0, -1.1, 1.4]);
    ball.frustumCulled = stick.frustumCulled = false;
    for (let l = 0; l < LAYERS; l++) {
      const off = l % 2 ? B : 0;
      atoms.forEach(([x, z], i) => ball.setMatrixAt(l * atoms.length + i, m.makeTranslation(x + off, l * GAP, z)));
      bonds.forEach(([x, z, x2, z2], i) => {
        const a = new T.Vector3(x + off, l * GAP, z),
          b = new T.Vector3(x2 + off, l * GAP, z2),
          d = b.clone().sub(a);
        stick.setMatrixAt(
          l * bonds.length + i,
          m.compose(
            a.lerp(b, 0.5),
            new T.Quaternion().setFromUnitVectors(up, d.clone().normalize()),
            new T.Vector3(1, d.length(), 1),
          ),
        );
      });
    }
    scene.add(ball, stick, tape);
    life4Name(S, "Carbon atoms", [-2.7, 0.2, 1.7], 0.5);
    life4Name(S, "Bonds: strong", [-2.7, 1.0, 1.7], 0.5);
    life4Name(S, "Atoms drawn far too big", [0, -1.9, 1.4], 0.5);
    n20Fit(S, 5.8, -1.6, 3.4, 0, 0.8);
    let n = 8;
    const draw = () => {
      const k = (n - 1) / 5;
      ball.count = atoms.length * n;
      stick.count = bonds.length * n;
      mat.color.setRGB(0.43 - 0.2 * k, 0.83 - 0.6 * k, 1 - 0.7 * k);
      mat.opacity = 0.55 + 0.45 * k;
      tape.position.y = (n - 1) * GAP + 0.7;
      tapeTag.position.y = tape.position.y + 0.4;
      look.userData.set(n === 1 ? "1 layer: nearly clear" : n < 4 ? `${n} layers: hard to see` : `${n} layers: greyer`);
      S.say(
        n === 1
          ? "One layer of carbon, graphene. It is nearly see-through, and very strong for how thin it is."
          : "Graphite, like pencil lead, is stacked layers. The bonds in a layer are strong; the layers slip apart. A pencil mark has thousands.",
      );
    };
    const sl = S.slider("Layers", [1, 6, 6, 1], "", (v) => ((n = v), draw()));
    S.buttons([["Peel one off", () => n > 1 && sl.set(n - 1)]]);
  },
};

// the stages of the zoom: what it is, how big, and a short line
const N20_ZOOM = [
  ["Phone chip", "Fingernail size", "The small black square in a phone holds the switches that think."],
  ["Inside the chip", "Many blocks", "The chip is made of blocks, each with millions of switches."],
  ["Rows of switches", "Billions of them", "Zoom in: billions of tiny switches in rows, joined by thin wires."],
  ["One switch", "Virus-sized", "One transistor: source, gate and drain, with no moving parts."],
  ["Silicon atoms", "Dozens of atoms", "The switch is built from silicon atoms in a neat grid."],
];

SIMS["zoom-into-chip"] = {
  title: "Zooming into a computer chip",
  run(S) {
    const { T, scene } = S,
      stage = [0, 1, 2, 3, 4].map(() => new T.Group()),
      add = (i, geo, color, p, extra) => stage[i].add(simShape(T, geo, color, p, extra)),
      dots = new T.InstancedMesh(new T.SphereGeometry(0.17, 10, 8), simMat(T, 0x9ac4ff, 0.4), 90),
      m = new T.Matrix4(),
      title = life4Name(S, "", [0, 3.0, 0.5]),
      size = life4Name(S, "", [0, -2.6, 0.5]),
      part = [
        life4Name(S, "Source", [-3.0, -1.2, 0.8], 0.6),
        life4Name(S, "Gate", [0, 1.6, 0.8], 0.6),
        life4Name(S, "Drain", [3.0, -1.2, 0.8], 0.6),
      ];
    add(0, new T.BoxGeometry(2.3, 3.9, 0.3), 0x2b3550, [0, 0, 0]);
    add(0, new T.BoxGeometry(2.0, 3.5, 0.05), 0x5a78b8, [0, 0, 0.17]);
    add(0, new T.BoxGeometry(0.8, 0.8, 0.12), 0x14181f, [0, 0.4, 0.24]);
    add(1, new T.BoxGeometry(3.9, 3.9, 0.2), 0x1c3a30, [0, 0, 0]);
    for (let r = 0; r < 5; r++)
      for (let c = 0; c < 5; c++)
        add(1, new T.BoxGeometry(0.58, 0.58, 0.1), [0x3a8a6a, 0x4a9bb0, 0x8a7ad0][(r + c) % 3], [
          (c - 2) * 0.72,
          (r - 2) * 0.72,
          0.15,
        ]);
    add(2, new T.BoxGeometry(5, 4, 0.1), 0x24304a, [0, 0, 0]);
    for (let r = 0; r < 6; r++)
      for (let c = 0; c < 8; c++)
        add(2, new T.BoxGeometry(0.38, 0.2, 0.1), 0xe0b050, [(c - 3.5) * 0.6, (r - 2.5) * 0.65, 0.1]);
    for (let r = 0; r < 6; r++) add(2, new T.BoxGeometry(5, 0.04, 0.04), 0xc9733a, [0, (r - 2.5) * 0.65 + 0.3, 0.13]);
    add(3, new T.BoxGeometry(6.4, 0.6, 2), 0x8a96a8, [0, -1.0, 0]);
    add(3, new T.BoxGeometry(1.6, 0.62, 2), 0x4aa8d8, [-2.4, -0.7, 0]);
    add(3, new T.BoxGeometry(1.6, 0.62, 2), 0x4aa8d8, [2.4, -0.7, 0]);
    add(3, new T.BoxGeometry(3, 0.5, 2), 0xb8a060, [0, 0.0, 0]);
    for (let r = 0; r < 6; r++)
      for (let c = 0; c < 15; c++) dots.setMatrixAt(r * 15 + c, m.makeTranslation((c - 7) * 0.5, (r - 2.5) * 0.55, 0));
    stage[4].add(dots);
    stage.forEach((g) => scene.add(g));
    const mats = stage.map((g) => {
      const list = [];
      g.traverse((o) => o.material && list.push(o.material));
      list.forEach((mt) => ((mt.transparent = true), (mt.depthWrite = false)));
      return list;
    });
    n20Fit(S, 3.5, -2.9, 3.8, 0, 0.05);
    const draw = (z) => {
      let best = 0;
      stage.forEach((g, i) => {
        const near = Math.abs(z - i),
          fade = 1 - simSpan(near, 0.45, 1.0);
        g.scale.setScalar(1.1 * Math.exp((z - i) * 2));
        g.visible = fade > 0.01;
        mats[i].forEach((mt) => (mt.opacity = fade));
        if (near < Math.abs(z - best)) best = i;
      });
      const [name, big, line] = N20_ZOOM[best];
      title.userData.set(name);
      size.userData.set(big);
      part.forEach((p) => (p.visible = best === 3));
      S.say(`${line} Rough sizes; the pictures are simplified.`);
    };
    S.slider("Zoom in", [0, 4, 1, 0.05], "", draw);
  },
};
