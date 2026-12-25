/* 3D scenes about forces, floating and falling (list: app/content/3d_sims/MASTER.md, batches 4, 5 and 9). Engine and
   the way a scene is written: 12-sim-engine.js. The helpers `frc*` below are shared by the scenes in this file; the
   text panels come from 12-sims-mechanics.js (`mechText`). Sizes in the pictures are drawn for
   the screen, and each scene says so. */
// a plain arrow made of a bar and a cone (a thin line would be too faint on a phone): set(x, y, z, direction x, y, length)
const frcArrow = (S, color, parent = S.scene) => {
  const { T } = S,
    mat = new T.MeshBasicMaterial({ color }),
    shaft = new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 1, 8).translate(0, 0.5, 0), mat),
    head = new T.Mesh(new T.ConeGeometry(0.22, 0.45, 12), mat),
    g = new T.Group();
  g.add(shaft, head);
  g.visible = false;
  parent.add(g);
  return {
    g,
    set(x, y, z, dx, dy, len) {
      g.visible = len > 0.1;
      if (!g.visible) return;
      g.position.set(x, y, z);
      g.rotation.z = Math.atan2(dy, dx) - Math.PI / 2;
      shaft.scale.y = Math.max(len - 0.4, 0.01);
      head.position.y = Math.max(len - 0.22, 0.22);
    },
  };
};
// a small graph on a panel in the scene: frcPlot(S, [x, y, z], units per pixel, { xmax, ymax, xl, yl }).draw(lines, dots)
// where a line is { pts: [[x, y], …], color } and a dot is [x, y, color]; a third argument [xmax, ymax] changes the scale
const frcPlot = (S, [x, y, z], unit, { xmax, ymax, xl, yl }) => {
  const { T } = S,
    W = 512,
    H = 340,
    cv = document.createElement("canvas"),
    g = cv.getContext("2d"),
    sp = new T.Sprite(new T.SpriteMaterial({ map: new T.CanvasTexture(cv), depthTest: false, transparent: true })),
    px = (v, top) => 62 + (v / top) * (W - 90),
    py = (v, top) => H - 62 - (v / top) * (H - 100);
  cv.width = W;
  cv.height = H;
  sp.scale.set(W * unit, H * unit, 1);
  sp.center.set(0, 1);
  sp.position.set(x, y, z);
  sp.renderOrder = 10;
  sp.layers.set(1);
  S.scene.add(sp);
  return {
    sp,
    draw(lines, dots = [], [xm, ym] = [xmax, ymax]) {
      g.clearRect(0, 0, W, H);
      g.fillStyle = "rgba(8,14,32,.85)";
      g.beginPath();
      g.roundRect(2, 2, W - 4, H - 4, 18);
      g.fill();
      g.strokeStyle = "#8aa0d0";
      g.lineWidth = 3;
      g.beginPath();
      g.moveTo(px(0, xm), py(ym, ym));
      g.lineTo(px(0, xm), py(0, ym));
      g.lineTo(px(xm, xm), py(0, ym));
      g.stroke();
      g.fillStyle = "#fff";
      g.font = "600 24px sans-serif";
      g.textAlign = "right";
      g.fillText(+ym.toFixed(1), px(0, xm) - 8, py(ym, ym) + 20);
      g.textAlign = "center";
      g.fillText(+xm.toFixed(1), px(xm, xm), py(0, ym) + 28);
      g.font = "600 30px sans-serif";
      g.fillText(xl, W / 2 + 20, H - 14);
      g.textAlign = "left";
      g.fillText(yl, 14, 36);
      g.lineWidth = 5;
      for (const { pts, color, dash } of lines) {
        g.strokeStyle = color;
        g.setLineDash(dash ? [14, 10] : []);
        g.beginPath();
        pts.forEach(([a, b], i) => g[i ? "lineTo" : "moveTo"](px(Math.min(a, xm), xm), py(Math.min(b, ym), ym)));
        g.stroke();
      }
      g.setLineDash([]);
      for (const [a, b, color] of dots) {
        g.fillStyle = color;
        g.beginPath();
        g.arc(px(Math.min(a, xm), xm), py(Math.min(b, ym), ym), 9, 0, 7);
        g.fill();
      }
      sp.material.map.needsUpdate = true;
    },
  };
};

SIMS["friction-rig"] = {
  title: "Friction on a slope",
  run(S) {
    const { T, scene, camera } = S,
      // [name, how hard it grips before it slips, how hard it grips once sliding, board colour]; rough numbers for dry things
      SURFACES = [
        ["Ice", 0.1, 0.05, 0xbfe6f5],
        ["Plastic", 0.3, 0.22, 0xd9534f],
        ["Wood", 0.5, 0.35, 0xa8743f],
        ["Rubber", 0.9, 0.7, 0x3a3a3f],
      ],
      LEN = 8.4,
      BLOCK_KG = 2,
      BRICK_KG = 1,
      pivot = new T.Group(),
      board = new T.Mesh(new T.BoxGeometry(LEN, 0.3, 2.6), simMat(T, 0xa8743f, 0.8)),
      block = new T.Mesh(new T.BoxGeometry(1, 1, 1), simMat(T, 0x4a7fd0, 0.8)),
      bricks = [...Array(4)].map(() => new T.Mesh(new T.BoxGeometry(1.1, 0.4, 0.9), simMat(T, 0xb5472f, 0.8))),
      pull = frcArrow(S, 0x2fb457, pivot),
      grip = frcArrow(S, 0xe0453a, pivot),
      weightArrow = frcArrow(S, 0x4aa3ff),
      pullName = S.label("Pull", [0, 0, 0.6], 0.7),
      gripName = S.label("Friction", [0, 0, 0.6], 0.7),
      surfaceName = S.label("Wood on wood", [0, 0, 0.6], 0.6),
      blockName = S.label("Block", [0, 0, 0.6], 0.6),
      bricksName = S.label("Bricks", [0, 0, 0.6], 0.6),
      boardName = S.label("Board", [0, 0, 0.6], 0.6),
      weightName = S.label("Weight", [0, 0, 0.6], 0.6),
      keyNames = [S.label("Red: friction", [-4.3, 4.15, 0], 0.5), S.label("Yellow: grip limit", [-1.2, 4.15, 0], 0.5)],
      panel = mechText(S, [-6.3, 4.6, 0], 0.017, 4, true),
      plot = frcPlot(S, [-6.3, 4.6, 0], 0.014, { xmax: 6, ymax: 40, xl: "time (s)", yl: "friction (N)" });
    let surface = 2,
      tilt = 12,
      bricksOn = 0,
      force = 4,
      narrow = false,
      numbers = false,
      showPlot = false,
      s = 3,
      v = 0,
      grips = [],
      clock = 0,
      lastSay = "";
    board.position.set(LEN / 2, -0.15, 0);
    pivot.add(board, block, ...bricks);
    scene.add(pivot);
    camera.position.set(0, 1.1, 11);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    S.orbit.minAzimuthAngle = -0.9;
    S.orbit.maxAzimuthAngle = 0.9;
    S.orbit.maxPolarAngle = Math.PI / 2 + 0.2;
    const mass = () => BLOCK_KG + bricksOn * BRICK_KG,
      height = () => (narrow ? 1.7 : 1),
      layout = () => {
        block.scale.set(narrow ? 0.9 : 1.7, height(), 1.7);
        block.position.set(s, height() / 2, 0);
        bricks.forEach((b, i) => {
          b.visible = i < bricksOn;
          b.position.set(s, height() + 0.2 + i * 0.4, 0);
        });
      },
      // one small step of the sums. Along the board, up the slope is positive. While stuck, friction matches whatever
      // else is pushing, up to its limit; once the limit is passed the block slides and friction drops to the sliding value
      step = (dt) => {
        const m = mass(),
          th = (tilt * Math.PI) / 180,
          press = m * MECH_G * Math.cos(th),
          along = force - m * MECH_G * Math.sin(th),
          [, mus, muk] = SURFACES[surface];
        let fr;
        if (v === 0 && Math.abs(along) <= mus * press) fr = -along;
        else {
          const dir = v !== 0 ? Math.sign(v) : Math.sign(along);
          fr = -dir * muk * press;
          const before = v;
          v += ((along + fr) / m) * dt;
          if (before * v < 0) v = 0;
        }
        s += v * dt;
        if (s < 1.1 || s > LEN - 1.1) {
          s = Math.min(LEN - 1.1, Math.max(1.1, s));
          v = 0;
        }
        return { fr, along, press, limit: mus * press, sliding: v !== 0 };
      },
      draw = (r) => {
        const th = (tilt * Math.PI) / 180;
        pivot.rotation.z = th;
        // the board turns about its middle, which stays where it is in the picture
        pivot.position.set(-(LEN / 2) * Math.cos(th), 1.5 - (LEN / 2) * Math.sin(th), 0);
        layout();
        board.material.color.setHex(SURFACES[surface][3]);
        const y0 = height() / 2,
          right = s + (narrow ? 0.45 : 0.85);
        pull.set(right, y0, 1.1, 1, 0, Math.min(5, force * 0.25));
        // friction arrow starts at the block's base and points against the way it would go or is going
        grip.set(s, 0.05, 1.1, Math.sign(r.fr) || 1, 0, Math.min(5, Math.abs(r.fr) * 0.25));
        // a spot on the board (along it, up from it) in the picture
        const spot = (x, y) => [
          pivot.position.x + x * Math.cos(th) - y * Math.sin(th),
          pivot.position.y + x * Math.sin(th) + y * Math.cos(th),
        ];
        weightArrow.set(...spot(s, y0), 1.1, 0, -1, numbers ? Math.min(4.5, mass() * MECH_G * 0.05) : 0);
        pullName.position.set(...spot(right + 0.9, y0 + 0.7), 0.6);
        pullName.visible = force > 0.8;
        gripName.position.set(...spot(s - Math.sign(r.fr) * 0.7, -0.6), 0.6);
        gripName.visible = Math.abs(r.fr) > 0.8;
        blockName.position.set(...spot(s - 1.6, y0 + 0.2), 0.6);
        bricksName.visible = bricksOn > 0;
        bricksName.position.set(...spot(s - 1.7, height() + bricksOn * 0.4 + 0.2), 0.6);
        boardName.position.set(...spot(LEN - 1.6, -0.7), 0.6);
        surfaceName.position.set(...spot(1.7, -0.6), 0.6);
        weightName.visible = numbers;
        const [wx, wy] = spot(s, y0);
        weightName.position.set(wx + 0.9, wy - Math.min(4.5, mass() * MECH_G * 0.05) / 2, 0.6);
        keyNames.forEach((k) => (k.visible = showPlot));
        const rows = [`Pull ${force.toFixed(1)} N`, `Friction ${Math.abs(r.fr).toFixed(1)} N`];
        if (numbers) rows.push(`Grip limit ${r.limit.toFixed(1)} N`, `Pressing on board ${r.press.toFixed(1)} N`);
        panel.set(showPlot ? [] : rows);
        if (showPlot)
          plot.draw(
            [
              { pts: grips.map(([t, f]) => [t, f]), color: "#ff6b5e" },
              {
                pts: [
                  [0, r.limit],
                  [6, r.limit],
                ],
                color: "#ffd75e",
                dash: true,
              },
            ],
            [],
          );
        plot.sp.visible = showPlot;
        const near = !r.sliding && Math.abs(r.along) > 0.85 * r.limit,
          words = r.sliding
            ? "It slides! Friction is smaller now than just before it slipped: moving is easier than starting."
            : near
              ? "Nearly slipping! Friction is almost at its limit."
              : "It stays still. Friction pushes back exactly as hard as everything else pushes, up to its limit.";
        const say = `${words} Wide or narrow face: almost the same. (Rough numbers.)`;
        if (say !== lastSay) S.say((lastSay = say));
      };
    S.slider("Pull (newtons)", [0, 40, force, 0.1], " N", (x) => (force = x));
    S.slider("Tilt the board", [0, 40, tilt, 1], "°", (x) => (tilt = x));
    S.slider("Bricks on top", [0, 4, 0, 1], "", (x) => (bricksOn = x));
    S.buttons(
      SURFACES.map(([name], i) => [
        name,
        () => {
          surface = i;
          surfaceName.userData.set(`${name} on ${name.toLowerCase()}`);
        },
      ]),
    );
    S.buttons([
      [
        "Block back",
        () => {
          s = 3;
          v = 0;
          grips = [];
        },
      ],
    ]);
    S.toggle("Narrow face down", false, (on) => (narrow = on));
    S.toggle("Numbers", false, (on) => (numbers = on));
    S.toggle("Graph", false, (on) => (showPlot = on));
    S.frame((dt) => {
      let r;
      for (let i = 0; i < 4; i++) r = step(Math.min(dt, 0.05) / 4);
      clock += dt;
      if (clock > 0.05) {
        clock = 0;
        grips.push([(grips.length ? grips[grips.length - 1][0] : 0) + 0.05, Math.abs(r.fr)]);
        if (grips.length > 120) grips = grips.slice(1).map(([t, f]) => [t - 0.05, f]);
      }
      draw(r);
    });
  },
};

// how far each thing stretches (cm) under `n` coins (about 5 g each). A steel spring: the same stretch per coin until its
// limit at 8 coins, then more per coin. A rubber band: the first coin stretches it a lot, later ones less (a rough curve).
const SPRING_LIMIT = 8;
const springStretch = (band, n, perm) =>
  band ? 3 * Math.log(1 + n / 0.4) : 0.8 * n + Math.max(perm, Math.max(0, n - SPRING_LIMIT));

SIMS["spring-coins"] = {
  title: "Coin by coin: stretching a spring",
  run(S) {
    const { T, scene, camera } = S,
      CM = 0.26, // one centimetre of stretch, in picture units
      TOP = 4.6,
      REST = 2.4,
      MAXN = 14,
      steel = simMat(T, 0xb8c2cc, 0.35),
      band = simMat(T, 0xd8453a, 0.6),
      coinMat = simMat(T, 0xd8b04a, 0.35),
      springHolder = new T.Group(),
      pan = new T.Group(),
      coins = [...Array(MAXN)].map(() => new T.Mesh(new T.CylinderGeometry(0.5, 0.5, 0.12, 20), coinMat)),
      strands = [-0.12, 0.12].map((z) => new T.Mesh(new T.CylinderGeometry(0.14, 0.14, 1, 10), band)),
      pointer = new T.Mesh(new T.BoxGeometry(1, 0.05, 0.05), simMat(T, 0xe0453a, 0.8)),
      plot = frcPlot(S, [1.2, 5.4, 0], 0.011, { xmax: MAXN, ymax: 20, xl: "coins", yl: "stretch (cm)" }),
      curve = (b) => [...Array(MAXN + 1)].map((_, n) => [n, springStretch(b, n, 0)]);
    let useBand = false,
      n = 4,
      perm = 0,
      shown = 0,
      speed = 0,
      showPlot = false,
      spring = null,
      lastSay = "";
    const bar = new T.Mesh(new T.BoxGeometry(4.4, 0.4, 1), simMat(T, 0x6b4a2b, 0.8)),
      rod = new T.Mesh(new T.BoxGeometry(0.08, 1, 0.08), steel),
      tray = new T.Mesh(new T.CylinderGeometry(1.2, 1.2, 0.12, 28), steel);
    bar.position.set(-3.2, TOP + 0.2, 0);
    tray.position.y = -0.9;
    pan.add(tray, ...coins);
    scene.add(bar, springHolder, pan, rod, pointer, ...strands);
    // the ruler: a mark for every centimetre, a longer one every five, from where the spring ends when empty
    const rulerX = -1.4,
      ruler = new T.Group();
    ruler.add(
      new T.Mesh(new T.BoxGeometry(0.9, 18 * CM + 0.3, 0.05), simMat(T, 0xf0e2a8, 0.8)).translateY(TOP - REST - 9 * CM),
    );
    ruler.children[0].translateX(0.1);
    for (let cm = 0; cm <= 17; cm++) {
      const tick = new T.Mesh(new T.BoxGeometry(cm % 5 ? 0.3 : 0.55, 0.03, 0.06), simMat(T, 0x333333, 0.8));
      tick.position.set(-0.17 - (cm % 5 ? 0 : 0.12), TOP - REST - cm * CM, 0.04);
      ruler.add(tick);
    }
    ruler.position.x = rulerX;
    scene.add(ruler);
    for (const cm of [5, 10, 15]) life4Name(S, `${cm}`, [rulerX + 0.55, TOP - REST - cm * CM, 0.1], 0.5);
    life4Name(S, "0 cm", [rulerX + 0.6, TOP - REST + 0.4, 0.1], 0.5);
    life4Name(S, "Ruler", [rulerX + 0.1, TOP - REST + 1.3, 0.1], 0.5);
    life4Name(S, "Wooden bar", [-3.2, TOP + 0.9, 0], 0.5);
    const kindName = life4Name(S, "Steel spring", [-5.4, TOP - 1.4, 0], 0.5),
      panName = life4Name(S, "Pan", [-5.4, 0, 0], 0.5),
      coinsName = life4Name(S, "Coins", [-5.4, 0, 0], 0.5),
      pointerName = life4Name(S, "Pointer", [0.6, 0, 0], 0.5);
    camera.position.set(0, 1.3, 17.6);
    S.orbit.target.set(0, 1.3, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 24;
    S.orbit.minAzimuthAngle = -0.9;
    S.orbit.maxAzimuthAngle = 0.9;
    const SX = -3.2,
      build = (len) => {
        // a spring as a tube wound fourteen times round a line down from the bar to its lower end `len` long
        if (spring) {
          springHolder.remove(spring);
          spring.geometry.dispose();
        }
        if (useBand) return;
        const pts = [];
        for (let i = 0; i <= 14 * 12; i++) {
          const a = (i / 12) * 2 * Math.PI;
          pts.push(new T.Vector3(SX + 0.45 * Math.cos(a), TOP - 0.2 - (i / 168) * (len - 0.4), 0.45 * Math.sin(a)));
        }
        spring = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 336, 0.07, 6), steel);
        springHolder.add(spring);
      },
      look = () => {
        const len = REST + shown * CM,
          end = TOP - len;
        build(len);
        strands.forEach((m, i) => {
          m.visible = useBand;
          m.scale.set(Math.sqrt(REST / len), len, Math.sqrt(REST / len));
          m.position.set(SX + (i ? 0.25 : -0.25), TOP - len / 2, 0);
        });
        rod.scale.y = 0.6;
        rod.position.set(SX, end - 0.3, 0);
        pan.position.set(SX, end - 0.6, 0);
        coins.forEach((c, i) => {
          c.visible = i < n;
          c.position.set(i % 2 ? 0.45 : -0.45, -0.78 + Math.floor(i / 2) * 0.13, 0);
        });
        kindName.position.y = TOP - len / 2;
        panName.position.y = end - 2.1;
        coinsName.visible = n > 0;
        coinsName.position.y = end - 1.2 + Math.ceil(n / 2) * 0.13;
        pointerName.visible = !showPlot;
        pointerName.position.y = end;
        pointer.scale.x = 1.9;
        pointer.position.set((SX + rulerX) / 2 - 0.1, end, 0.05);
      },
      explain = () => {
        const sp = springStretch(useBand, n, perm);
        let words;
        if (useBand)
          words = `${n} coin${n === 1 ? "" : "s"}: ${sp.toFixed(1)} cm. The first coin stretches the band most, then less and less.`;
        else if (n > SPRING_LIMIT)
          words = `${n} coins: ${sp.toFixed(1)} cm. Past its limit! Each coin stretches it more and it stays bent.`;
        else if (perm > 0)
          words = `${n} coin${n === 1 ? "" : "s"}: ${sp.toFixed(1)} cm. It was pulled past its limit and is bent for good.`;
        else
          words = `${n} coin${n === 1 ? "" : "s"}: ${sp.toFixed(1)} cm. Each coin adds the same stretch: double the coins, double the stretch.`;
        const say = `${words} (Rough numbers.)`;
        if (say !== lastSay) S.say((lastSay = say));
      },
      change = () => {
        if (!useBand && n > SPRING_LIMIT) perm = Math.max(perm, 0.6 * (n - SPRING_LIMIT));
        speed = 0;
        if (S.calm) shown = springStretch(useBand, n, perm);
        explain();
        kindName.userData.set(useBand ? "Rubber band" : "Steel spring");
        plot.sp.visible = showPlot;
        if (showPlot)
          plot.draw(
            [{ pts: curve(useBand), color: useBand ? "#ff7a6b" : "#9fd0ff" }],
            [[n, springStretch(useBand, n, perm), "#ffd75e"]],
          );
      };
    S.slider("Coins on the pan", [0, MAXN, n, 1], "", (x) => {
      n = x;
      change();
    });
    S.buttons([
      [
        "Steel spring",
        () => {
          useBand = false;
          change();
        },
      ],
      [
        "Rubber band",
        () => {
          useBand = true;
          change();
        },
      ],
      [
        "New spring",
        () => {
          perm = 0;
          change();
        },
      ],
    ]);
    S.toggle("Graph", false, (on) => {
      showPlot = on;
      change();
    });
    shown = springStretch(useBand, n, perm) - 3;
    S.frame((dt) => {
      // the lower end bounces and settles like a real weight on a spring
      const goal = springStretch(useBand, n, perm);
      if (S.calm) shown = goal;
      else {
        speed += (-120 * (shown - goal) - 5 * speed) * Math.min(dt, 0.03);
        shown += speed * Math.min(dt, 0.03);
      }
      look();
    });
    life4Lift(S);
  },
};

// things to drop in the water: a name and its ways of being shaped. mass in grams; hull = the space it takes up (cm³)
// when all of it is under water, hollow shapes counted with the air inside
const FLOAT_THINGS = {
  Wood: [{ label: "Wood block", kind: "box", mass: 54, hull: 90, color: 0xc79a5b }],
  Clay: [
    { label: "Clay lump", kind: "cyl", mass: 108, hull: 60, color: 0xc77b4a },
    { label: "Clay boat", kind: "bowl", mass: 108, hull: 260, color: 0xc77b4a },
  ],
  Steel: [
    { label: "Steel lump", kind: "cyl", mass: 234, hull: 30, color: 0xaab4be },
    { label: "Steel katori", kind: "bowl", mass: 234, hull: 420, color: 0xaab4be },
  ],
  Orange: [
    { label: "Orange", kind: "ball", mass: 180, hull: 200, color: 0xf28c1c },
    { label: "Peeled orange", kind: "ball", mass: 140, hull: 133, color: 0xf7c56a },
  ],
};
const FLOAT_ROOM = 18 * 10; // the tank's floor, in cm²: water that is pushed aside makes the level rise by volume ÷ this
// its size in cm: how tall, and how much of it is under water when its lowest point is `d` cm below the water
const floatSize = ({ kind, hull }) => {
  const r = kind === "ball" ? Math.cbrt((3 * hull) / (4 * Math.PI)) : Math.cbrt(hull / (1.2 * Math.PI));
  return { r, h: kind === "box" ? Math.cbrt(hull) : kind === "ball" ? 2 * r : kind === "cyl" ? 1.2 * r : hull / 64 };
};
const floatUnder = ({ kind, hull }, { r, h }, d) => {
  const dd = Math.min(h, Math.max(0, d));
  if (kind === "ball") return (Math.PI * dd * dd * (3 * r - dd)) / 3;
  return (hull / h) * dd; // a box, a lump or a bowl has the same area all the way up
};

SIMS["float-or-sink"] = {
  title: "Float, sink or hang",
  run(S) {
    const { T, scene, camera } = S,
      SC = 0.5, // one centimetre is half a picture unit
      WATER0 = 9, // the water is 9 cm deep before anything goes in
      thing = new T.Group(),
      body = new T.Group(),
      coinMat = simMat(T, 0xd8b04a, 0.35),
      coins = [...Array(40)].map(() => new T.Mesh(new T.CylinderGeometry(0.6, 0.6, 0.12, 20), coinMat)),
      plate = new T.Mesh(new T.CylinderGeometry(0.95, 0.95, 0.05, 20), simMat(T, 0x888e99, 0.8)),
      water = new T.Mesh(
        new T.BoxGeometry(9, 1, 5),
        new T.MeshStandardMaterial({ color: 0x3d8fd6, transparent: true, opacity: 0.32, depthWrite: false }),
      ),
      glass = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(9, 7, 5)),
        new T.LineBasicMaterial({ color: 0xa8c8f0 }),
      ),
      weightBar = new T.Mesh(new T.BoxGeometry(1.2, 1, 0.8), simMat(T, 0x9aa3b2, 0.8)),
      pushBar = new T.Mesh(new T.BoxGeometry(1.2, 1, 0.8), simMat(T, 0x2f8fe0, 0.8)),
      name = life4Name(S, "Clay boat", [0, 8, 0.5], 0.6),
      coinsName = life4Name(S, "Coins", [3, 0, 0.5], 0.5),
      plateName = life4Name(S, "Plate", [-2.6, 0, 0.5], 0.5),
      panel = mechText(S, [-6.2, 9.4, 0], 0.02, 4, true);
    let pick = "Clay",
      shape = 1,
      coinCount = 6,
      salt = 0,
      numbers = false,
      bottom = 11,
      speed = 0,
      level = WATER0,
      lastSay = "",
      variant = FLOAT_THINGS.Clay[1],
      dims = floatSize(variant);
    glass.position.y = 3.5;
    water.position.set(0, 0, 0);
    for (const [bar, x] of [
      [weightBar, 5.8],
      [pushBar, 8],
    ]) {
      bar.position.x = x;
      const back = new T.Mesh(new T.BoxGeometry(1.5, 6.6, 0.6), simMat(T, 0x1b2a4a, 0.8));
      back.position.set(x, 3.3, -0.3);
      scene.add(bar, back);
    }
    life4Name(S, "Its weight", [5.8, 7.2, 0.5], 0.5);
    life4Name(S, "Push up", [8, 7.9, 0.5], 0.5);
    life4Name(S, "Water", [-3.2, 1.2, 2.7], 0.55);
    life4Name(S, "Glass tank", [3.4, -0.6, 2.7], 0.55);
    const floor = new T.Mesh(new T.BoxGeometry(9.6, 0.3, 5.4), simMat(T, 0x55627a, 0.8));
    floor.position.y = -0.15;
    thing.add(body, plate, ...coins);
    scene.add(floor, glass, water, thing);
    camera.position.set(2, 15.3, 14);
    S.orbit.target.set(2, 3.4, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 30;
    S.orbit.minAzimuthAngle = -0.9;
    S.orbit.maxAzimuthAngle = 0.9;
    const rhoW = () => 1 + (0.2 * salt) / 100,
      total = () => variant.mass + 5 * coinCount,
      under = () => floatUnder(variant, dims, level - bottom),
      // the things drawn for the picked shape, with its coins
      rebuild = () => {
        variant = FLOAT_THINGS[pick][Math.min(shape, FLOAT_THINGS[pick].length - 1)];
        dims = floatSize(variant);
        for (const m of [...body.children]) {
          body.remove(m);
          m.geometry.dispose();
        }
        const { r, h } = dims,
          mat = simMat(T, variant.color, 0.7),
          add = (g, x, y, z) => {
            const m = new T.Mesh(g, mat);
            m.position.set(x * SC, y * SC, z * SC);
            body.add(m);
          };
        if (variant.kind === "box") add(new T.BoxGeometry(h * SC, h * SC, h * SC), 0, h / 2, 0);
        else if (variant.kind === "cyl") add(new T.CylinderGeometry(r * SC, r * SC, h * SC, 28), 0, h / 2, 0);
        else if (variant.kind === "ball") add(new T.SphereGeometry(r * SC, 28, 18), 0, r, 0);
        else {
          add(new T.BoxGeometry(8 * SC, 0.3 * SC, 8 * SC), 0, 0.15, 0);
          for (const s of [-1, 1]) {
            add(new T.BoxGeometry(8 * SC, h * SC, 0.3 * SC), 0, h / 2, s * 3.85);
            add(new T.BoxGeometry(0.3 * SC, h * SC, 8 * SC), s * 3.85, h / 2, 0);
          }
        }
        const inBowl = variant.kind === "bowl",
          base = inBowl ? 0.3 : h + 0.1,
          perLayer = inBowl ? 6 : 2;
        plate.visible = !inBowl;
        plate.position.y = base * SC - 0.01;
        coins.forEach((c, i) => {
          const layer = Math.floor(i / perLayer),
            k = i % perLayer;
          c.position.set(
            (inBowl ? (k % 3) - 1 : k - 0.5) * (inBowl ? 2.7 : 2.4) * SC * 0.5 + (inBowl ? 0 : 0),
            (base + 0.12 + layer * 0.25) * SC,
            inBowl ? (Math.floor(k / 3) - 0.5) * 2.8 * SC * 0.5 : 0,
          );
          c.scale.set(1, 1, 1);
        });
        name.userData.set(variant.label);
      },
      drop = () => {
        bottom = 11;
        speed = 0;
      },
      // one small step of the water pushing back: the push up is the weight of the water pushed aside
      step = (dt) => {
        const m = total(),
          push = rhoW() * under(),
          a = ((push - m) / m) * 250 - 6 * speed;
        speed += a * dt;
        bottom = Math.max(0, bottom + speed * dt);
        if (bottom === 0 && speed < 0) speed = 0;
        level = WATER0 + under() / FLOAT_ROOM;
      },
      show = () => {
        const m = total(),
          push = rhoW() * under(),
          ratio = m / (rhoW() * variant.hull),
          top = bottom + dims.h + (coinCount && variant.kind !== "bowl" ? 1 + Math.ceil(coinCount / 2) * 0.25 : 0);
        thing.position.y = bottom * SC;
        water.scale.y = level * SC;
        water.position.y = (level * SC) / 2;
        water.material.color.setHex(salt > 50 ? 0x3478b8 : 0x3d8fd6);
        coins.forEach((c, i) => (c.visible = i < coinCount));
        plate.visible = coinCount > 0 && variant.kind !== "bowl";
        weightBar.scale.y = Math.max(0.01, m / 80);
        weightBar.position.y = weightBar.scale.y / 2;
        pushBar.scale.y = Math.max(0.01, push / 80);
        pushBar.position.y = pushBar.scale.y / 2;
        name.position.set(0, Math.min(11, top * SC + 1.2), 0.5);
        coinsName.visible = coinCount > 0;
        coinsName.position.y = bottom * SC + (variant.kind === "bowl" ? dims.h * SC + 0.2 : top * SC - 0.2);
        plateName.visible = plate.visible;
        plateName.position.y = bottom * SC + dims.h * SC + 0.5;
        const dens = m / variant.hull;
        panel.set(
          numbers
            ? [
                `Mass ${Math.round(m)} g`,
                `Space ${variant.hull} cm³`,
                `Thing: ${dens.toFixed(2)} g per cm³`,
                `Water: ${rhoW().toFixed(2)} g per cm³`,
              ]
            : [],
        );
        const first =
          ratio > 1.015
            ? variant.kind === "bowl"
              ? "It sinks! Too heavy now, it goes down with the water that came in."
              : "It sinks: even fully under, the water it pushes aside weighs less than it does."
            : ratio > 0.985
              ? bottom < 0.3
                ? "It lies on the bottom, only just heavier than water. More salt lifts it."
                : "It hangs in the middle: as heavy as the water it pushes aside."
              : "It floats: it sinks in until the water it pushes aside weighs what it does.";
        const second =
          salt > 0
            ? "Salty water is denser, so it pushes up harder."
            : variant.kind === "bowl"
              ? ratio > 1
                ? "A hollow shape floats only while its load stays light."
                : "It and its air weigh less than the water pushed aside."
              : pick === "Orange"
                ? shape
                  ? "No peel, no air pockets."
                  : "The peel holds tiny air pockets."
                : "It is about weight for its size.";
        const say = `${first} ${second}`;
        if (say !== lastSay) S.say((lastSay = say));
      },
      change = () => {
        if (S.calm) {
          for (let i = 0; i < 4000; i++) step(1 / 120);
        }
        show();
      };
    S.buttons(Object.keys(FLOAT_THINGS).map((k) => [k, () => ((pick = k), (shape = 0), start())]));
    const [shapeBtn] = S.buttons([
        ["Shape", () => ((shape = shape ? 0 : 1), start())],
        ["Drop again", () => start()],
      ]),
      start = () => {
        rebuild();
        shapeBtn.style.display = FLOAT_THINGS[pick].length > 1 ? "" : "none";
        shapeBtn.textContent = pick === "Orange" ? (shape ? "Peeled" : "With peel") : shape ? "Hollow" : "Lump";
        drop();
        change();
      };
    S.slider("Coins in or on it", [0, 40, coinCount, 1], "", (x) => {
      coinCount = x;
      change();
    });
    S.slider("Salt in the water", [0, 100, salt, 1], "%", (x) => {
      salt = x;
      change();
    });
    S.toggle("Numbers", false, (on) => {
      numbers = on;
      show();
    });
    start();
    S.frame((dt) => {
      if (S.calm) return;
      for (let i = 0; i < 4; i++) step(Math.min(dt, 0.04) / 4);
      show();
    });
    life4Lift(S);
  },
};

// a fall from rest through `h` metres where gravity pulls at g and the air slows by k × speed² (k = 0 in a vacuum):
// land = time of landing; at(t) = how far it has dropped (m) and its speed (m/s) after t seconds
const frcFlight = (g, k, h) => {
  const dt = 1 / 240,
    ds = [0],
    vs = [0];
  let d = 0,
    v = 0;
  while (d < h && ds.length < 7000) {
    v += (g - k * v * v) * dt;
    d += v * dt;
    ds.push(d);
    vs.push(v);
  }
  const n = ds.length - 1,
    land = (n - (ds[n] - h) / (vs[n] * dt)) * dt;
  return {
    land,
    at(t) {
      if (t >= land) return { d: h, v: 0 };
      const i = Math.min(n, t / dt),
        j = Math.floor(i),
        f = i - j,
        nx = Math.min(n, j + 1);
      return { d: Math.min(h, ds[j] + (ds[nx] - ds[j]) * f), v: vs[j] + (vs[nx] - vs[j]) * f };
    },
  };
};
// a time slider with "Drop" (plays the fall from the start) and "Slow motion"; onTime(t) runs whenever the time changes.
// Playing stops at endAt(). A child who asked for less motion gets the end of the fall at once instead.
const frcClock = (S, start, endAt, onTime) => {
  let playing = false,
    slow = false,
    t = start;
  const bar = S.slider("Time since let go", [0, 12, start, 0.01], " s", (v) => {
    t = v;
    onTime(v);
  });
  S.buttons([
    [
      "▶ Drop",
      () => {
        playing = !S.calm;
        bar.set(S.calm ? endAt() : 0);
      },
    ],
  ]);
  S.toggle("Slow motion", false, (on) => (slow = on));
  S.frame((dt) => {
    if (!playing) return;
    const end = endAt();
    t = Math.min(end, t + dt * (slow ? 0.25 : 1));
    if (t >= end) playing = false;
    bar.set(t);
  });
  return {
    play() {
      playing = !S.calm;
      bar.set(0);
    },
  };
};

// things to drop: how heavy (kg), how much of its face meets the air (m²), how blunt it is. Rough, everyday numbers.
const DROP_THINGS = {
  Stone: { m: 0.2, area: 0.0015, cd: 0.5 },
  Bottle: { m: 0.5, area: 0.0045, cd: 0.8 },
  Spoon: { m: 0.04, area: 0.0009, cd: 1 },
  "Paper ball": { m: 0.005, area: 0.0025, cd: 0.9 },
  "Flat paper": { m: 0.005, area: 0.06, cd: 1.2 },
  Feather: { m: 0.0003, area: 0.002, cd: 1.2 },
};
const dropShape = (T, name) => {
  const g = new T.Group(),
    add = (geo, mat, x = 0, y = 0, sx = 1, sy = 1, sz = 1) => {
      const m = new T.Mesh(geo, mat);
      m.position.set(x, y, 0);
      m.scale.set(sx, sy, sz);
      g.add(m);
    },
    flat = (c) => new T.MeshStandardMaterial({ color: c, roughness: 0.8, flatShading: true });
  if (name === "Stone") add(new T.SphereGeometry(0.34, 6, 5), flat(0x8a8f98));
  else if (name === "Bottle") {
    add(new T.CylinderGeometry(0.26, 0.26, 0.8, 16), flat(0x5aa6e8));
    add(new T.CylinderGeometry(0.11, 0.11, 0.18, 12), flat(0xe8e8f0), 0, 0.49);
  } else if (name === "Spoon") {
    add(new T.CylinderGeometry(0.04, 0.05, 0.7, 8), simMat(T, 0xc9d0d8, 0.3), 0, -0.1);
    add(new T.SphereGeometry(0.2, 14, 10), simMat(T, 0xc9d0d8, 0.3), 0, 0.35, 0.8, 1.2, 0.35);
  } else if (name === "Paper ball") add(new T.SphereGeometry(0.3, 5, 4), flat(0xf1f0ea));
  else if (name === "Flat paper") add(new T.BoxGeometry(1.15, 0.03, 0.85), flat(0xfbfbf4));
  else add(new T.SphereGeometry(0.4, 12, 8), flat(0xe28fb0), 0, 0, 0.18, 1, 0.4);
  return g;
};

SIMS["drop-race"] = {
  title: "Drop race: heavy and light",
  run(S) {
    const { T, scene, camera } = S,
      names = Object.keys(DROP_THINGS),
      TOP = 7,
      X = [-1.9, 1.9],
      EARTH = 9.81,
      wall = new T.Mesh(new T.BoxGeometry(8.4, TOP + 1.2, 0.3), simMat(T, 0x3d4a66, 0.8)),
      ground = new T.Mesh(new T.BoxGeometry(8.4, 0.3, 3), simMat(T, 0x5b6a4a, 0.8)),
      group = [0, 1].map(() => new T.Group()),
      flashes = [0xffd75e, 0x7fe0ff].map(
        (color) => new T.Points(new T.BufferGeometry(), new T.PointsMaterial({ color, size: 0.2 })),
      ),
      names3d = [0, 1].map((i) => life4Name(S, "", [X[i], 0, 0.6], 0.5)),
      heights = [0.25, 0.5, 0.75, 1].map((f) => life4Name(S, "", [-3.5, TOP * f + 0.3, 0.3], 0.45)),
      airName = life4Name(S, "Air dots", [3.1, 6.9, 0.6], 0.5),
      panel = mechText(S, [-6.4, 11.3, 0], 0.017, 5, true),
      specks = new T.Points(new T.BufferGeometry(), new T.PointsMaterial({ color: 0xbfd4ff, size: 0.08 }));
    let pick = [0, 5],
      air = true,
      height = 5,
      numbers = false,
      fl = [],
      now = 0.7,
      lastSay = "";
    wall.position.set(0, (TOP + 1.2) / 2 - 0.15, -1.3);
    ground.position.set(0, -0.15, 0);
    // a still cloud of dots for the air, so a room full of air looks different from a vacuum
    const seed = [...Array(300)].map((_, i) => [
      ((i * 7919) % 97) / 97,
      ((i * 104729) % 89) / 89,
      ((i * 1299709) % 83) / 83,
    ]);
    specks.geometry.setAttribute(
      "position",
      new T.Float32BufferAttribute(
        seed.flatMap(([a, b, c]) => [(a - 0.5) * 8, b * 8.2, (c - 0.5) * 2.4]),
        3,
      ),
    );
    for (const f of flashes)
      f.geometry.setAttribute("position", new T.Float32BufferAttribute(new Float32Array(3 * 80), 3));
    scene.add(wall, ground, specks, ...group, ...flashes);
    scene.background = new T.Color(0x1d3b66);
    life4Name(S, "Ground", [3.2, 0.8, 0.6], 0.5);
    life4Name(S, "Tower wall", [3.2, 3.6, 0.6], 0.5);
    life4Name(S, "Not to scale", [0, 4.4, 0.6], 0.5);
    life4Name(S, "Dots: 0.2 s apart", [3.0, 5.2, 0.6], 0.45);
    camera.position.set(0, 5.5, 15.5);
    S.orbit.target.set(0, 4.3, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 24;
    S.orbit.minAzimuthAngle = -0.8;
    S.orbit.maxAzimuthAngle = 0.8;
    const flights = () =>
        pick.map((p) => {
          const { m, area, cd } = DROP_THINGS[names[p]];
          return frcFlight(EARTH, air ? (0.5 * 1.2 * cd * area) / m : 0, height);
        }),
      end = () => Math.max(...fl.map((f) => f.land)) + 0.3,
      show = (t) => {
        now = t;
        const rows = [`Time ${t.toFixed(2)} s`];
        pick.forEach((p, i) => {
          const st = fl[i].at(t),
            landed = t >= fl[i].land;
          group[i].position.set(X[i], 0.4 + TOP * (1 - st.d / height), 0);
          names3d[i].position.y = group[i].position.y + 1.1;
          rows.push(
            numbers
              ? `${names[p]} ${landed ? "landed" : st.v.toFixed(1) + " m/s"}`
              : landed
                ? `${names[p]} landed at ${fl[i].land.toFixed(2)} s`
                : `${names[p]} is falling`,
          );
          const arr = flashes[i].geometry.attributes.position;
          let k = 0;
          for (let j = 0; j * 0.2 <= Math.min(t, fl[i].land) && k < 80; j++, k++) {
            const q = fl[i].at(j * 0.2);
            arr.setXYZ(k, X[i], 0.4 + TOP * (1 - q.d / height), 0.1);
          }
          flashes[i].geometry.setDrawRange(0, k);
          arr.needsUpdate = true;
        });
        panel.set(rows);
      },
      explain = () => {
        const [a, b] = pick.map((p) => names[p]),
          [ta, tb] = fl.map((f) => f.land);
        let words;
        if (!air) words = `No air: ${a} and ${b} land together, whatever they weigh or look like.`;
        else if (Math.abs(ta - tb) < 0.06)
          words = `${a} and ${b} land together, even if one is much heavier. Try the vacuum!`;
        else
          words = `${ta < tb ? a : b} lands first: the air pushes up on the other more, so it speeds up less. Try the vacuum!`;
        const say = words;
        if (say !== lastSay) S.say((lastSay = say));
      },
      change = () => {
        fl = flights();
        scene.background.setHex(air ? 0x1d3b66 : 0x04060c);
        specks.visible = air;
        airName.userData.set(air ? "Air dots" : "No air");
        names3d.forEach((l, i) => l.userData.set(names[pick[i]]));
        heights.forEach((l, i) => l.userData.set(`${+(height * [0.25, 0.5, 0.75, 1][i]).toFixed(1)} m`));
        group.forEach((g, i) => {
          g.clear();
          g.add(dropShape(T, names[pick[i]]));
          g.scale.setScalar(1.5);
        });
        explain();
        show(Math.min(now, 12));
      };
    S.slider("Height of the tower", [2, 10, height, 0.5], " m", (x) => {
      height = x;
      if (fl.length) change();
    });
    fl = flights();
    const clock = frcClock(S, now, end, (t) => show(t)),
      cyc = S.buttons([
        [`Left: ${names[pick[0]]}`, () => ((pick[0] = (pick[0] + 1) % names.length), refresh())],
        [`Right: ${names[pick[1]]}`, () => ((pick[1] = (pick[1] + 1) % names.length), refresh())],
      ]),
      refresh = () => {
        cyc.forEach((b, i) => (b.textContent = `${i ? "Right" : "Left"}: ${names[pick[i]]}`));
        change();
        clock.play();
      };
    S.toggle("Air in the room", true, (on) => {
      air = on;
      if (fl.length) {
        change();
        clock.play();
      }
    });
    S.toggle("Numbers", false, (on) => {
      numbers = on;
      show(now);
    });
    change();
    if (!S.calm) clock.play();
    life4Lift(S);
  },
};

// worlds to weigh a sack on: [name, pull in newtons on each kilogram, ground colour, sky colour, no ground to stand on]
// (for the four big gas worlds the pull is at the top of the clouds)
const WEIGH_WORLDS = [
  ["Moon", 1.62, 0x8c8c90, 0x05060a, false],
  ["Mercury", 3.7, 0x7a6f66, 0x05060a, false],
  ["Mars", 3.71, 0xb5603a, 0x6e4636, false],
  ["Uranus", 8.69, 0x7fd1d8, 0x5fb8c4, true],
  ["Venus", 8.87, 0x9c7a3c, 0x8a6a30, false],
  ["Earth", 9.81, 0x4f7a3b, 0x2d5f9a, false],
  ["Saturn", 10.4, 0xcdb97a, 0xb59c5c, true],
  ["Neptune", 11.15, 0x3c64d4, 0x2a46a0, true],
  ["Jupiter", 24.8, 0xc99a68, 0xa87848, true],
];

SIMS["weigh-on-worlds"] = {
  title: "Weigh a sack on other worlds",
  run(S) {
    const { T, scene, camera } = S,
      sackMat = simMat(T, 0xc9a26b, 0.9),
      metal = simMat(T, 0x9aa3ad, 0.4),
      wood = simMat(T, 0x6b4a2b, 0.8),
      // a sack of rice: a fat ball with a tied top, as big as its cube root of the mass
      sack = () => {
        const g = new T.Group(),
          body = new T.Mesh(new T.SphereGeometry(0.6, 20, 14), sackMat),
          knot = new T.Mesh(new T.ConeGeometry(0.2, 0.4, 10), sackMat);
        body.scale.y = 0.85;
        knot.position.y = 0.6;
        g.add(body, knot);
        return g;
      },
      hung = sack(),
      onPan = sack(),
      weights = [...Array(10)].map(() => new T.Mesh(new T.CylinderGeometry(0.4, 0.4, 0.28, 18), metal)),
      ground = new T.Mesh(new T.BoxGeometry(17, 0.5, 4), simMat(T, 0x4f7a3b, 0.8)),
      rod = new T.Mesh(new T.BoxGeometry(0.1, 1, 0.1), metal),
      pointer = new T.Mesh(new T.BoxGeometry(0.75, 0.1, 0.1), simMat(T, 0xe0453a, 0.8)),
      spring = new T.Mesh(new T.BoxGeometry(1, 0.05, 0.05), simMat(T, 0x444444, 0.8)),
      leftPan = new T.Mesh(new T.CylinderGeometry(0.95, 0.95, 0.1, 24), metal),
      rightPan = new T.Mesh(new T.CylinderGeometry(0.95, 0.95, 0.1, 24), metal),
      worldName = life4Name(S, "Earth", [0, 6.8, 0.5], 0.8),
      pullName = life4Name(S, "Pull", [-3.6, 0, 0.5], 0.5),
      hungName = life4Name(S, "Sack", [-2.2, 0, 0.5], 0.5),
      sackName = life4Name(S, "Sack", [1, 0, 0.5], 0.5),
      weightsName = life4Name(S, "Weights", [5.8, 0, 0.5], 0.5),
      groundName = life4Name(S, "Ground", [6.5, -2.6, 1], 0.5);
    let world = 5,
      kg = 5;
    // the spring scale: a hanging case, a dial down its front, and a hook that is pulled down by the weight
    const sg = new T.Group(),
      SX = -3.6,
      BX = 3.4,
      casing = new T.Mesh(new T.BoxGeometry(1.1, 3.6, 0.5), simMat(T, 0xe8e2d0, 0.8)),
      beam = new T.Mesh(new T.BoxGeometry(2.4, 0.3, 0.8), wood),
      stand = new T.Mesh(new T.BoxGeometry(0.3, 4.6, 0.3), wood),
      base = new T.Mesh(new T.BoxGeometry(2.6, 0.3, 1.2), wood),
      arm = new T.Mesh(new T.BoxGeometry(5.4, 0.16, 0.3), metal);
    beam.position.set(SX, 5.65, 0);
    casing.position.set(SX, 3.7, 0);
    spring.position.set(SX, 5.2, 0.27);
    spring.scale.x = 0.2;
    stand.position.set(BX, -0.5, 0);
    base.position.set(BX, -2.9, 0);
    arm.position.set(BX, 1.8, 0);
    for (let i = 0; i <= 8; i++) {
      const tick = new T.Mesh(new T.BoxGeometry(i % 4 ? 0.3 : 0.5, 0.04, 0.05), simMat(T, 0x333333, 0.8));
      tick.position.set(SX - 0.3, 5.3 - i * 0.375, 0.28);
      sg.add(tick);
    }
    pointer.position.set(SX - 0.2, 5.3, 0.3);
    ground.position.y = -3.35;
    for (const [pan, x] of [
      [leftPan, BX - 2.4],
      [rightPan, BX + 2.4],
    ])
      pan.position.set(x, 0.4, 0);
    for (const x of [BX - 2.4, BX + 2.4]) {
      const string = new T.Mesh(new T.BoxGeometry(0.04, 1.4, 0.04), metal);
      string.position.set(x, 1.1, 0);
      scene.add(string);
    }
    sg.position.y = -0.5;
    sg.add(beam, casing, spring, pointer, rod, hung);
    scene.add(sg, stand, base, arm, onPan, leftPan, rightPan, ground);
    const tray = new T.Group();
    tray.position.set(BX + 2.4, 0.5, 0);
    for (const w of weights) tray.add(w);
    scene.add(tray);
    life4Name(S, "Spring scale", [SX - 2.7, 4.2, 0.5], 0.5);
    life4Name(S, "Balance", [BX, 3.3, 0.5], 0.5);
    life4Name(S, "Not to scale", [-6.2, -2.6, 1], 0.45);
    camera.position.set(0, 1.9, 18.5);
    S.orbit.target.set(0, 1.8, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 24;
    S.orbit.minAzimuthAngle = -0.8;
    S.orbit.maxAzimuthAngle = 0.8;
    scene.background = new T.Color(0x2d5f9a);
    const draw = () => {
      const [name, g, groundColor, sky, gas] = WEIGH_WORLDS[world],
        pull = g * kg,
        size = Math.cbrt(kg / 5),
        stretch = 0.3 + (g / 25) * 2.2;
      scene.background.setHex(sky);
      ground.visible = !gas;
      ground.material.color.setHex(groundColor);
      pointer.position.y = 5.3 - (g / 25) * 3 - 0.1;
      rod.scale.y = stretch;
      rod.position.set(SX, 1.9 - stretch / 2, 0);
      hung.scale.setScalar(size);
      hung.position.set(SX, 1.9 - stretch - 0.5 * size, 0);
      onPan.scale.setScalar(size);
      onPan.position.set(BX - 2.4, 0.45 + 0.5 * size, 0);
      weights.forEach((w, i) => {
        w.visible = i < kg;
        w.position.set(0, 0.2 + i * 0.28, 0);
      });
      worldName.userData.set(name);
      groundName.visible = !gas;
      const hangEnd = 1.9 - stretch - size;
      pullName.position.y = hangEnd - 0.7;
      pullName.userData.set(`Pull ${+pull.toFixed(1)} N`);
      hungName.position.y = hangEnd + 0.4;
      sackName.position.y = 0.45 + size + 0.9;
      sackName.userData.set(`Sack ${kg} kg`);
      weightsName.position.y = 0.5 + kg * 0.28 + 0.7;
      weightsName.userData.set(`Weights ${kg} kg`);
      const say = gas
        ? `Mass is ${kg} kg on every world. ${name} has no ground: its cloud-top pull makes the spring scale show ${+pull.toFixed(1)} N. The balance does not change.`
        : name === "Earth"
          ? `Mass is ${kg} kg on every world. On Earth the spring scale shows ${+pull.toFixed(1)} N; the balance does not change. Shops say "weight" but mean mass.`
          : `Mass is ${kg} kg on every world. On ${name} the spring scale shows ${+pull.toFixed(1)} N, ${(g / 9.81).toFixed(2)} times Earth's pull. The balance does not change.`;
      S.say(say);
    };
    S.slider("Mass of the sack", [1, 10, kg, 1], " kg", (x) => {
      kg = x;
      draw();
    });
    S.buttons(
      WEIGH_WORLDS.map(([name], i) => [
        name,
        () => {
          world = i;
          draw();
        },
      ]),
    );
    draw();
    life4Lift(S);
  },
};

// worlds to drop a parachute on: [name, how hard it pulls (m/s² of speeding up), how thick the air is (kg per m³), sky, ground]
const CHUTE_WORLDS = [
  ["Earth", 9.81, 1.2, 0x2d5f9a, 0x4f7a3b],
  ["Mars", 3.71, 0.02, 0x7a4a3a, 0xb5603a],
  ["Moon", 1.62, 0, 0x05060a, 0x8c8c90],
];
SIMS["parachute-drop"] = {
  title: "Parachute drop",
  run(S) {
    const { T, scene, camera } = S,
      TOP = 6.6, // the picture's height for the 8 m fall
      FALL = 8,
      X = -1.2,
      stripes = document.createElement("canvas"),
      silk = new T.CanvasTexture(stripes),
      canopyMat = new T.MeshStandardMaterial({ map: silk, side: T.DoubleSide, roughness: 0.8 }),
      lines = new T.LineSegments(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xf5f5f5 })),
      bag = new T.Mesh(new T.BoxGeometry(0.55, 0.55, 0.55), simMat(T, 0xd8453a, 0.8)),
      group = new T.Group(),
      ground = new T.Mesh(new T.BoxGeometry(18, 0.4, 4), simMat(T, 0x4f7a3b, 0.8)),
      weightArrow = frcArrow(S, 0x4aa3ff),
      pushArrow = frcArrow(S, 0xff6b5e),
      weightName = life4Name(S, "Weight", [X + 1.3, 0, 0.5], 0.5),
      pushName = life4Name(S, "Air push", [X + 1.4, 0, 0.5], 0.5),
      canopyName = life4Name(S, "Canopy", [X, 0, 0.5], 0.5),
      stringsName = life4Name(S, "Strings", [X - 1.5, 0, 0.5], 0.5),
      loadName = life4Name(S, "Load", [X + 1.3, 0, 0.5], 0.5),
      plot = frcPlot(S, [2.4, 10.2, 0], 0.012, { xmax: 10, ymax: 12, xl: "time (s)", yl: "speed (m/s)" }),
      panel = mechText(S, [-6.3, 10.2, 0], 0.016, 5, true);
    stripes.width = 256;
    stripes.height = 4;
    const sg = stripes.getContext("2d");
    for (let i = 0; i < 8; i++) {
      sg.fillStyle = i % 2 ? "#f4f0e6" : "#e8782a";
      sg.fillRect(i * 32, 0, 32, 4);
    }
    silk.needsUpdate = true;
    let canopy = null,
      width = 60,
      loadG = 100,
      vent = false,
      world = 0,
      fl = null,
      now = 1.2,
      k = 0,
      lastSay = "";
    group.position.x = X;
    ground.position.y = -0.2;
    scene.add(ground, group, lines, weightArrow.g, pushArrow.g);
    life4Name(S, "Ground", [X + 5.6, 0.5, 1.5], 0.5);
    life4Name(S, "Not to scale", [X - 4.6, 0.5, 1.5], 0.45);
    camera.position.set(2, 5.3, 19.5);
    S.orbit.target.set(2, 5, 0);
    S.orbit.minDistance = 10;
    S.orbit.maxDistance = 26;
    S.orbit.minAzimuthAngle = -0.8;
    S.orbit.maxAzimuthAngle = 0.8;
    const R = () => width * 0.02, // the picture's canopy is drawn four times as wide as the real one
      mass = () => loadG / 1000,
      build = () => {
        if (canopy) {
          group.remove(canopy);
          canopy.geometry.dispose();
        }
        const cut = vent ? 0.16 : 0;
        canopy = new T.Mesh(new T.SphereGeometry(1, 28, 10, 0, 2 * Math.PI, cut, Math.PI / 2 - cut), canopyMat);
        canopy.scale.set(R(), R() * 0.55, R());
        canopy.position.y = 1.5;
        group.add(canopy);
        const pts = [];
        for (let i = 0; i < 6; i++) {
          const a = (i / 6) * 2 * Math.PI;
          pts.push(X + R() * Math.cos(a), 1.5, R() * Math.sin(a), X, 0.25, 0);
        }
        lines.geometry.setAttribute("position", new T.Float32BufferAttribute(pts, 3));
      },
      show = (t) => {
        now = t;
        const st = fl.at(t),
          y = 0.4 + 0.3 + TOP * (1 - st.d / FALL),
          [name, g] = CHUTE_WORLDS[world],
          push = mass() * k * st.v * st.v,
          weight = mass() * g,
          sp = Math.min(t, fl.land);
        group.position.y = y;
        lines.position.y = y;
        weightArrow.set(X + 0.9, y - 0.05, 0.3, 0, -1, Math.min(3.4, weight * 2.2));
        pushArrow.set(X + R() + 0.3, y + 1.5, 0.3, 0, 1, Math.min(3.4, push * 2.2));
        weightName.position.set(X + 1.8, y - 0.9, 0.5);
        weightName.visible = weightArrow.g.visible;
        pushName.position.set(X + R() + 1.3, y + 2.4, 0.5);
        pushName.visible = pushArrow.g.visible;
        canopyName.position.set(X, y + 1.5 + R() * 0.55 + 0.6, 0.5);
        stringsName.position.set(X - R() * 0.6 - 1.1, y + 0.8, 0.5);
        loadName.position.set(X + 1.1, y + 0.2, 0.5);
        const vt = k > 0 ? Math.sqrt(g / k) : 0,
          pts = [];
        for (let u = 0; u < fl.land - 0.02; u += fl.land / 60) pts.push([u, fl.at(u).v]);
        plot.draw(
          [
            { pts, color: "#7fd1ff" },
            ...(vt
              ? [
                  {
                    pts: [
                      [0, vt],
                      [10, vt],
                    ],
                    color: "#ffd75e",
                    dash: true,
                  },
                ]
              : []),
          ],
          [[sp, st.v, "#ff6b5e"]],
          [Math.ceil(fl.land + 0.5), Math.max(1, Math.ceil(Math.max(vt * 1.1, fl.at(fl.land - 0.01).v * 1.1)))],
        );
        panel.set([
          `Time ${t.toFixed(1)} s`,
          `Speed ${st.v.toFixed(1)} m/s`,
          t >= fl.land ? `Landed at ${fl.land.toFixed(1)} s` : name,
          "Red dot: now",
          ...(vt ? ["Dashed line: top speed"] : []),
        ]);
      },
      explain = () => {
        const [name, g] = CHUTE_WORLDS[world],
          vt = k > 0 ? Math.sqrt(g / k) : 0,
          steady = vt > 0 && fl.at(fl.land - 0.01).v > 0.95 * vt;
        let words;
        if (k === 0) words = "No air on the Moon, so nothing pushes up on the canopy: it falls like a stone.";
        else if (!steady && world !== 0)
          words = `${name} has very thin air: a parachute hardly helps and the speed keeps growing.`;
        else
          words = `The faster it falls, the harder the air pushes up. At about ${vt.toFixed(1)} m/s push equals weight, so it stops speeding up.`;
        const say = `${words} Try a wider canopy, a lighter load or a hole.`;
        if (say !== lastSay) S.say((lastSay = say));
      },
      change = () => {
        const [, g, rho, sky, groundColor] = CHUTE_WORLDS[world],
          A = Math.PI * (width / 200) ** 2 + 0.004;
        k = (0.5 * rho * (vent ? 1.25 : 1.4) * A) / mass();
        fl = frcFlight(g, k, FALL);
        scene.background = new T.Color(sky);
        ground.material.color.setHex(groundColor);
        build();
        explain();
        show(Math.min(now, 12));
      };
    S.slider("Canopy width", [10, 100, width, 5], " cm", (x) => {
      width = x;
      if (fl) change();
    });
    S.slider("Load", [50, 300, loadG, 10], " g", (x) => {
      loadG = x;
      if (fl) change();
    });
    let clock = null;
    S.toggle("Hole at the top", false, (on) => {
      vent = on;
      if (fl) change();
    });
    S.buttons(
      CHUTE_WORLDS.map(([name], i) => [
        name,
        () => {
          world = i;
          change();
          clock.play();
        },
      ]),
    );
    group.add(bag);
    bag.position.y = 0.25;
    change();
    clock = frcClock(S, now, () => fl.land + 0.5, show);
    if (!S.calm) clock.play();
    life4Lift(S);
  },
};

SIMS["water-pushes-up"] = {
  title: "Why water pushes up",
  run(S) {
    const { T, scene, camera } = S,
      SC = 0.5, // one centimetre is half a picture unit
      SIDE = 6, // the cube is 6 cm across
      DEEP = 18, // the water is 18 cm deep
      PER_CM = 0.2, // an arrow is this long for each centimetre of water above its face
      water = new T.Mesh(
        new T.BoxGeometry(9, DEEP * SC, 5),
        new T.MeshStandardMaterial({ color: 0x3d8fd6, transparent: true, opacity: 0.3, depthWrite: false }),
      ),
      glass = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(9, 10, 5)),
        new T.LineBasicMaterial({ color: 0xa8c8f0 }),
      ),
      cube = new T.Mesh(new T.BoxGeometry(SIDE * SC, SIDE * SC, SIDE * SC), simMat(T, 0xd8b04a, 0.5)),
      arrows = {
        top: [-0.8, 0.8].map(() => frcArrow(S, 0xff9a3c)),
        bottom: [-0.8, 0.8].map(() => frcArrow(S, 0xff9a3c)),
        left: [0, 1, 2].map(() => frcArrow(S, 0xff9a3c)),
        right: [0, 1, 2].map(() => frcArrow(S, 0xff9a3c)),
      },
      panel = mechText(S, [4.9, 9.4, 0], 0.016, 3, true),
      cubeName = life4Name(S, "Cube", [0, 0, 1.7], 0.55),
      downName = life4Name(S, "Push down", [0, 0, 0.5], 0.5),
      upName = life4Name(S, "Push up", [0, 0, 0.5], 0.5),
      inName = life4Name(S, "Push in", [0, 0, 0.5], 0.5);
    let depth = 3,
      sides = true,
      numbers = false,
      lastSay = "";
    water.position.y = (DEEP * SC) / 2;
    glass.position.y = 5;
    scene.add(water, glass, cube);
    life4Name(S, "Water", [-3.4, 0.8, 2.7], 0.55);
    life4Name(S, "Glass tank", [3.4, 1.8, 2.7], 0.55);
    life4Name(S, "Water top", [3.4, 9.5, 2.7], 0.5);
    camera.position.set(0, 8.4, 19.7);
    S.orbit.target.set(0, 5.1, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 26;
    S.orbit.minAzimuthAngle = -0.8;
    S.orbit.maxAzimuthAngle = 0.8;
    const floor = new T.Mesh(new T.BoxGeometry(9.6, 0.3, 5.4), simMat(T, 0x55627a, 0.8));
    floor.position.y = -0.15;
    scene.add(floor);
    const draw = () => {
      const topDepth = depth, // cm of water above the cube's top
        botDepth = depth + SIDE,
        half = (SIDE * SC) / 2,
        cy = (DEEP - depth - SIDE / 2) * SC,
        area = (SIDE / 100) ** 2,
        push = (cm) => 1000 * MECH_G * (cm / 100) * area; // newtons from `cm` of water above the face
      cube.position.y = cy;
      cubeName.position.y = cy;
      downName.visible = depth >= 1;
      downName.position.set(0, cy + half + topDepth * PER_CM + 0.7, 0.5);
      upName.position.set(0, cy - half - botDepth * PER_CM - 0.6, 0.5);
      inName.visible = sides;
      inName.position.set(-(half + (topDepth + 5) * PER_CM) - 1, cy + half - 3 * SC, 0.5);
      arrows.top.forEach((a, i) => a.set(i ? 0.7 : -0.7, cy + half + topDepth * PER_CM, 0, 0, -1, topDepth * PER_CM));
      arrows.bottom.forEach((a, i) => a.set(i ? 0.7 : -0.7, cy - half - botDepth * PER_CM, 0, 0, 1, botDepth * PER_CM));
      [arrows.left, arrows.right].forEach((list, side) =>
        list.forEach((a, i) => {
          const cm = topDepth + 1 + i * 2,
            len = sides ? cm * PER_CM : 0;
          a.set((side ? 1 : -1) * (half + len), cy + half - (1 + i * 2) * SC, 0, side ? -1 : 1, 0, len);
        }),
      );
      const down = push(topDepth),
        up = push(botDepth);
      panel.set(
        numbers
          ? [`Down on top ${down.toFixed(1)} N`, `Up below ${up.toFixed(1)} N`, `Net up ${(up - down).toFixed(1)} N`]
          : [],
      );
      const say = `Water pushes on every side of the cube, harder where deeper (orange arrows). The push up below beats the push down on top by ${(up - down).toFixed(1)} N: the weight of the water pushed aside.`;
      if (say !== lastSay) S.say((lastSay = say));
    };
    S.slider("Depth of the cube", [0, 5, depth, 0.5], " cm", (x) => {
      depth = x;
      draw();
    });
    S.toggle("Pushes on the sides", true, (on) => {
      sides = on;
      draw();
    });
    S.toggle("Numbers", false, (on) => {
      numbers = on;
      draw();
    });
    life4Lift(S);
  },
};
