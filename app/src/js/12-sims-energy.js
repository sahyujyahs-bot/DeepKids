/* 3D scenes about energy, and about forces that add, balance and turn (list: app/content/3d_sims/batch03.md, batch04.md
   and batch07.md). Engine and the way a scene is written: 12-sim-engine.js. The small pieces come from the other scene
   files: text panels (`mechText` in 12-sims-mechanics.js), arrows, rods, boxes, the room and the
   clock (`mot*` in 12-sims-motion.js), a graph (`frcPlot` in 12-sims-forces.js), people (`mo2Person` in 12-sims-motion2.js)
   and colours for hot and cold (`heat*` in 12-sims-heat.js). The helpers `nrg*` below are shared by the scenes in this file. */

// a round bar or disc standing upright (or lying along z when `flat`), added to a parent
const nrgCyl = (T, parent, [r, h], mat, [x, y, z], flat) => {
  const m = new T.Mesh(new T.CylinderGeometry(r, r, h, 24), mat);
  m.position.set(x, y, z);
  if (flat) m.rotation.x = Math.PI / 2;
  parent.add(m);
  return m;
};
// a whole number written the Indian way: 1048576 → "10,48,576"
const nrgCount = (n) => Math.round(n).toLocaleString("en-IN");
// a "▶ Play" button that turns into "⏸ Pause": gives a function that says whether it is playing
const nrgPlay = (S, start) => {
  let on = start && !S.calm;
  S.buttons([
    [
      on ? "⏸ Pause" : "▶ Play",
      (bt) => {
        on = !on;
        bt.textContent = on ? "⏸ Pause" : "▶ Play";
      },
    ],
  ]);
  return () => on;
};

/* ---------- Energy around us ---------- */

// how wide a crater a marble digs in loose flour (cm), from the energy it lands with (joules). Craters in sand and
// flour grow with about the fourth root of the energy (measured for balls dropped into grains); the 9.5 fits a marble
// in atta roughly, and a real tray will differ.
const craterWidth = (joules) => 9.5 * joules ** 0.25;
SIMS["atta-crater"] = {
  title: "The atta crater: a higher drop does more",
  run(S) {
    const { T, scene, camera } = S,
      TOP = 0.32, // the top of the atta, in drawn units (one unit is 10 cm)
      MARBLES = [
        { grams: 5, r: 0.078 },
        { grams: 20, r: 0.124 },
      ];
    let cm = 80,
      heavy = 0,
      numbers = false,
      phase = "ready",
      t = 0,
      last = null,
      before = null,
      said = "",
      started = false;
    motRoom(S, 0x24385e, 0x6b5a4a);
    motBox(T, scene, [3.3, 0.3, 2.3], simMat(T, 0x9aa3ad, 0.4), [0, 0.15, 0]); // the steel tray
    motBox(T, scene, [3.1, 0.3, 2.1], simMat(T, 0xead9b5, 1), [0, TOP - 0.16, 0]); // the atta
    motBox(T, scene, [3.1, 0.012, 2.1], simMat(T, 0xa9805f, 1), [0, TOP, 0]); // a dusting of ragi flour, so a crater shows
    motBox(T, scene, [0.14, 8.6, 0.03], new T.MeshBasicMaterial({ color: 0xfff3c4 }), [2.3, TOP + 4.3, -0.4]); // the tape
    for (const mark of [20, 40, 60, 80]) {
      motBox(T, scene, [0.5, 0.04, 0.04], new T.MeshBasicMaterial({ color: 0xffffff }), [2.3, TOP + mark / 10, -0.4]);
      S.label(`${mark} cm`, [3.6, TOP + mark / 10, -0.4], 0.9);
    }
    S.label("Tape measure", [3.2, TOP + 0.7, -0.4], 0.9);
    S.label("Steel tray", [-2.6, -0.5, 1.3], 0.9);
    S.label("Atta", [-2.6, TOP + 0.5, 1.3], 0.9);
    const marbleName = S.label("Marble (big)", [0, 0, 0], 0.9),
      craterName = S.label("Crater", [0, 0, 0], 0.9);
    const glass = new T.MeshStandardMaterial({ color: 0x3fa7ff, roughness: 0.2, metalness: 0.1 }),
      big = new T.Mesh(new T.SphereGeometry(1, 24, 16), glass), // the marble drawn big, so it can be seen from far
      real = new T.Mesh(new T.SphereGeometry(1, 24, 16), glass), // the marble at its real size, for the close view
      hole = new T.Mesh(new T.CircleGeometry(1, 40), new T.MeshBasicMaterial({ color: 0xf6ecd2 })),
      rim = new T.Mesh(new T.RingGeometry(0.92, 1.2, 40), new T.MeshBasicMaterial({ color: 0xcdb58a })),
      close = new T.OrthographicCamera(-0.5, 0.5, 0.5, -0.5, 0.1, 10);
    big.layers.set(1);
    real.layers.set(2);
    for (const m of [hole, rim]) m.rotation.x = -Math.PI / 2;
    hole.position.y = TOP + 0.008;
    rim.position.y = TOP + 0.01;
    scene.add(big, real, hole, rim);
    // a ruler beside the crater in the close view: every stripe is 1 cm
    for (let i = 0; i < 8; i++) {
      const stripe = motBox(
        T,
        scene,
        [0.1, 0.01, 0.07],
        new T.MeshBasicMaterial({ color: i % 2 ? 0xd6402b : 0xffffff }),
        [-0.35 + i * 0.1, TOP + 0.02, 0.42],
      );
      stripe.layers.set(2);
    }
    close.position.set(0, 3, 0);
    close.up.set(0, 0, -1);
    close.lookAt(0, TOP, 0);
    close.layers.enable(2);
    S.inset(close, "Crater from above: 1 stripe = 1 cm", [0.03, 0.34, 0.3]);
    camera.position.set(-2.6, 4.1, 18);
    S.orbit.target.set(-2.2, 1.4, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    const marble = () => MARBLES[heavy],
      joules = () => (marble().grams / 1000) * MECH_G * (cm / 100),
      width = () => craterWidth(joules()),
      thud = () => (joules() < 0.015 ? "soft" : joules() < 0.06 ? "medium" : "loud");
    const show = () => {
      const r = marble().r,
        fell = phase === "ready" ? 0 : Math.min(cm / 100, 0.5 * MECH_G * t * t), // metres fallen so far
        y = phase === "landed" ? TOP + r * 0.4 : TOP + (cm / 100 - fell) * 10 + r,
        w = phase === "landed" ? (width() / 20) * Math.min(1, t / 0.15) : 0;
      big.scale.setScalar(heavy ? 0.36 : 0.25);
      big.position.set(0, Math.max(y, TOP + big.scale.x * 0.6), 0);
      real.scale.setScalar(r);
      real.position.set(0, y, 0);
      hole.scale.setScalar(Math.max(w, 0.001));
      rim.scale.setScalar(Math.max(w, 0.001));
      hole.visible = rim.visible = w > 0;
      marbleName.position.set(0.1, big.position.y + big.scale.x + 0.9, 0);
      craterName.position.set(0, TOP + 0.1, 1.5);
      craterName.visible = w > 0;
    };
    const speak = (text) => {
      said = text;
      S.say(numbers ? `${text} Energy: ${motNum(joules() * 1000)} thousandths of a joule.` : text);
    };
    const landed = () => {
      phase = "landed";
      t = 0;
      const was = last && (last.cm !== cm || last.heavy !== heavy) ? last : before;
      before = was;
      last = { cm, heavy, w: width(), j: joules() };
      const more = was && last.j >= was.j,
        times = was ? (more ? last.j / was.j : was.j / last.j) : 1,
        than = !was
          ? "Change the height and drop again."
          : times < 1.05
            ? "Same energy as the drop before, same crater."
            : `${motNum(times)}× ${more ? "more" : "less"} energy than before, but a crater only ${motNum(more ? last.w / was.w : was.w / last.w, 2)}× as ${more ? "wide" : "narrow"}. The rest went into the thud, flying atta and warmth.`;
      speak(`${cm} cm drop: crater ${motNum(last.w)} cm wide, ${thud()} thud. ${than}`);
    };
    const ready = () => {
      phase = "ready";
      t = 0;
      speak(`A ${marble().grams} g marble waits ${cm} cm up, storing energy. Guess the crater, then press Drop.`);
      show();
    };
    const drop = () => {
      if (phase === "landed") ready();
      phase = "fall";
      t = 0;
      if (S.calm) landed();
      show();
    };
    S.slider("Height of the drop", [20, 80, 80, 10], " cm", (v) => {
      cm = v;
      if (started) ready();
    });
    S.buttons([["Drop", drop]]);
    S.toggle("Heavy marble (20 g)", false, (on) => {
      heavy = on ? 1 : 0;
      if (started) ready();
    });
    S.toggle("Show the numbers", false, (on) => {
      numbers = on;
      if (started) speak(said);
    });
    started = true;
    ready();
    if (!S.calm) drop();
    S.frame((dt) => {
      if (phase === "ready" || S.calm) return;
      t += phase === "fall" ? dt / 2 : dt; // the fall is shown at half speed
      if (phase === "fall" && 0.5 * MECH_G * t * t >= cm / 100) landed();
      show();
    });
  },
};

/* ---------- Engines and fridges ---------- */

const ENGINE_STROKES = [
  {
    name: "take in",
    petrol: "the piston slides down, the inlet valve opens, and air mixed with petrol mist is drawn in.",
    diesel: "the piston slides down and draws in air alone. A diesel engine has no spark plug.",
  },
  {
    name: "squeeze",
    petrol: "both valves shut. The piston slides up and squeezes the mixture. Squeezing a gas heats it.",
    diesel: "the air is squeezed to an eighteenth of its space and gets hotter than 500 °C from squeezing alone.",
  },
  {
    name: "push",
    petrol: "a spark lights the mixture; hot gas drives the piston down. Only this stroke pushes (yellow arrow).",
    diesel:
      "diesel sprays into the hot air and lights with no spark; hot gas drives the piston down. Only this stroke pushes (yellow arrow).",
  },
  {
    name: "clear out",
    petrol: "the outlet valve opens and the piston pushes the burnt gas out. That gas is still hot: wasted heat.",
    diesel: "the outlet valve opens and the piston pushes the burnt gas out. That gas is still hot: wasted heat.",
  },
];
SIMS["four-stroke-engine"] = {
  title: "Inside an engine: four strokes",
  run(S) {
    const { T, scene, camera } = S,
      R = 0.9, // the crank: how far its pin is from the middle of the wheel
      ROD = 2.4,
      TDC = R + ROD + 0.4, // the top of the piston at its highest
      N = 70,
      FUEL = 14,
      rand = heatRand(7),
      steel = simMat(T, 0x8d98a6, 0.45),
      dark = simMat(T, 0x39424f, 0.6),
      head = new T.Group(),
      spots = [...Array(N + FUEL)].map(() => [rand(), rand(), rand(), rand() * 6.3]),
      cloud = (n, size, color) => {
        const geo = new T.BufferGeometry();
        geo.setAttribute("position", new T.BufferAttribute(new Float32Array(n * 3), 3));
        const pts = new T.Points(geo, new T.PointsMaterial({ size, color, sizeAttenuation: true }));
        pts.frustumCulled = false;
        scene.add(pts);
        return pts;
      },
      air = cloud(N, 0.16, 0x8fc8ff),
      fuel = cloud(FUEL, 0.2, 0xffe14a);
    let angle = 0,
      diesel = false,
      now = 0;
    scene.add(head);
    motBox(T, scene, [3.4, 6.6, 0.2], simMat(T, 0x1c2536, 1), [0, 2.4, -0.75]); // a dark plate behind, so the gas shows
    for (const side of [-1, 1]) motBox(T, scene, [0.22, 3.2, 1.2], steel, [side * 1.12, 3.1, 0]);
    motBox(T, head, [2.46, 0.3, 1.2], steel, [0, 0.15, 0]);
    motBox(T, head, [0.5, 1.1, 0.5], dark, [-0.62, 0.8, 0]); // the pipe in
    motBox(T, head, [0.5, 1.1, 0.5], dark, [0.62, 0.8, 0]); // the pipe out
    nrgCyl(T, head, [0.07, 0.9], simMat(T, 0xe8e8e8, 0.3), [0, 0.35, 0.3]); // the spark plug, or the diesel sprayer
    const valves = [-0.62, 0.62].map((x) => nrgCyl(T, head, [0.27, 0.07], simMat(T, 0xd9a441, 0.4), [x, 0, 0.3])),
      spark = new T.Mesh(new T.SphereGeometry(0.2, 12, 8), new T.MeshBasicMaterial({ color: 0xfff27a })),
      piston = motBox(T, scene, [1.98, 0.8, 1.1], simMat(T, 0xc7ccd4, 0.35), [0, 0, 0]),
      wheel = nrgCyl(T, scene, [1.25, 0.2], dark, [0, 0, -0.3], true),
      pin = nrgCyl(T, scene, [0.14, 0.5], steel, [0, 0, 0.1], true),
      rod = motRod(S, 0.1, steel),
      push = simArrow(S, 0xffd23f, 0.09),
      plugName = S.label("Spark plug", [0, TDC + 2.1, 0.3], 0.85),
      inName = S.label("Air + petrol in", [-3.4, TDC + 1.2, 0], 0.85),
      gasName = S.label("Gas (dots)", [-3.4, 3, 0], 0.85),
      pistonName = S.label("Piston", [3.4, 3, 0], 0.85),
      rodName = S.label("Rod", [2, 1, 0], 0.85);
    head.add(spark);
    S.label("Valves", [3.4, TDC + 0.3, 0], 0.85);
    S.label("Burnt gas out", [3.4, TDC + 1.2, 0], 0.85);
    S.label("Wheel", [-2.7, -1.1, 0], 0.85);
    camera.position.set(0.4, 1.2, 14);
    S.orbit.target.set(0, 0.7, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    const gap = () => (2 * R) / ((diesel ? 18 : 10) - 1); // the space left above the piston at the top: 1/10 or 1/18 of the whole
    const show = () => {
      const a = (angle * Math.PI) / 180,
        stroke = Math.min(3, Math.floor(angle / 180)),
        part = (angle - stroke * 180) / 180, // how far through this stroke, 0 to 1
        px = R * Math.sin(a),
        py = R * Math.cos(a),
        pinY = py + Math.sqrt(ROD * ROD - px * px),
        top = pinY + 0.4,
        roof = TDC + gap(),
        squeeze = (2 * R + gap()) / (roof - top), // how many times smaller than the full space
        // rough temperatures of the gas, in °C: warmed by squeezing, very hot after burning, cooling as it pushes
        temp = [40, 300 * squeeze ** 0.35 - 273, 2500 * squeeze ** 0.3 * (diesel ? 18 : 10) ** -0.3 - 273, 700][stroke],
        open = (v) => 0.28 * Math.sin(Math.PI * part) * (stroke === v ? 1 : 0);
      head.position.y = roof;
      piston.position.y = pinY;
      wheel.rotation.y = -a;
      pin.position.set(px, py, 0.1);
      rod.set(px, py, 0, pinY, 0.1);
      valves[0].position.y = -open(0);
      valves[1].position.y = -open(3);
      spark.position.set(0, -0.12, 0.3);
      spark.visible = stroke === 2 && part < 0.12;
      spark.material.color.set(diesel ? 0xff9a3a : 0xfff27a);
      // the gas fills the space between the piston and the roof; more of it shows as it is drawn in, less as it leaves
      const place = (pts, from, n, shake) => {
        const pos = pts.geometry.attributes.position;
        for (let i = 0; i < n; i++) {
          const [u, v, w, ph] = spots[from + i],
            j = S.calm ? 0 : shake * 0.05;
          pos.setXYZ(
            i,
            -0.86 + u * 1.72 + j * Math.sin(now * 9 + ph),
            top + 0.07 + v * (roof - top - 0.14) + j * 0.3 * Math.cos(now * 11 + ph * 2),
            -0.4 + w * 0.8,
          );
        }
        pos.needsUpdate = true;
        pts.geometry.setDrawRange(0, n);
      };
      const share = stroke === 0 ? part : stroke === 3 ? 1 - part * 0.9 : 1;
      place(air, 0, Math.round(N * share), 0.4 + temp / 500);
      place(
        fuel,
        N,
        diesel ? (stroke === 2 && part < 0.1 ? FUEL : 0) : stroke < 2 ? Math.round(FUEL * share) : 0,
        0.4 + temp / 500,
      );
      heatColor(air.material.color, stroke === 3 ? 500 : temp, 0, 1500);
      if (stroke === 3) air.material.color.lerp(new T.Color(0x9a9a9a), 0.6);
      push.set(1.6, top + 0.3, 0.75, 0, stroke === 2 ? -1.6 * (1 - part * 0.7) : 0, 0);
      plugName.userData.set(diesel ? "Diesel sprayer" : "Spark plug");
      inName.userData.set(diesel ? "Air in" : "Air + petrol in");
      gasName.userData.set(diesel ? "Air (dots)" : "Gas (dots)");
      gasName.position.y = top + 0.35;
      pistonName.position.y = pinY - 0.4;
      rodName.position.set(px / 2 + 2, (py + pinY) / 2 - 0.5, 0);
      S.say(
        `Stroke ${stroke + 1} of 4, ${ENGINE_STROKES[stroke].name}: ${ENGINE_STROKES[stroke][diesel ? "diesel" : "petrol"]} Gas about ${Math.round(temp / 50) * 50} °C (rough).`,
      );
    };
    const slider = S.slider("Turn the crank", [0, 720, 0, 2], "°", (v) => {
      angle = Math.min(v, 719.9);
      show();
    });
    const playing = nrgPlay(S, true);
    S.buttons([["Next stroke ▶", () => slider.set(((Math.floor(angle / 180) + 1) % 4) * 180 + 60)]]);
    S.toggle("Diesel engine", false, (on) => {
      diesel = on;
      show();
    });
    S.frame((dt, time) => {
      now = time;
      if (playing()) slider.set((angle + dt * 80) % 720);
      else if (!S.calm) show();
    });
  },
};

/* ---------- Heat ---------- */

// The "Stuck at Zero" test: a tumbler with 100 g of crushed ice at 0 °C stands in a big warm bath at 30 °C. Heat flows
// in faster the bigger the gap in temperature (ICE_FLOW watts for each degree). Melting takes 334 joules for each gram;
// warming water takes 4.18 joules for each gram and degree.
const ICE_GRAMS = 100,
  ICE_BATH = 30,
  ICE_FLOW = 1.7,
  ICE_MELTED = (ICE_GRAMS * 334) / (ICE_FLOW * ICE_BATH) / 60; // the minute the last ice melts
// after `min` minutes: the thermometer in the tumbler, the share of ice left, and the heat that has gone in (kilojoules)
const iceAfter = (min) => {
  if (min <= ICE_MELTED) return { temp: 0, ice: 1 - min / ICE_MELTED, kj: (ICE_FLOW * ICE_BATH * min * 60) / 1000 };
  const temp = ICE_BATH * (1 - Math.exp((-(min - ICE_MELTED) * 60 * ICE_FLOW) / (ICE_GRAMS * 4.18)));
  return { temp, ice: 0, kj: (ICE_GRAMS * (334 + 4.18 * temp)) / 1000 };
};
SIMS["ice-stuck-at-zero"] = {
  title: "Stuck at zero: melting without warming",
  run(S) {
    const { T, scene, camera } = S,
      rand = heatRand(11),
      X = -2.6, // where the tumbler stands
      bath = motBox(
        T,
        scene,
        [3.6, 1.5, 2.6],
        new T.MeshStandardMaterial({ color: 0xff9a5a, transparent: true, opacity: 0.35, roughness: 0.3 }),
        [X, 0.78, 0],
      ),
      water = nrgCyl(
        T,
        scene,
        [0.8, 1.7],
        new T.MeshStandardMaterial({ color: 0x6fb7ff, transparent: true, opacity: 0.55, roughness: 0.2 }),
        [X, 1.05, 0],
      ),
      ice = [...Array(26)].map(() => {
        const m = motBox(T, scene, [0.34, 0.3, 0.34], simMat(T, 0xf4fbff, 0.25), [0, 0, 0]);
        m.userData.at = [rand() * 6.3, 0.15 + rand() * 0.5, rand(), rand() * 3];
        m.rotation.set(m.userData.at[3], m.userData.at[0], 0);
        return m;
      }),
      red = nrgCyl(T, scene, [0.07, 1], new T.MeshBasicMaterial({ color: 0xff3b30 }), [X, 0, 0.55]),
      reading = S.label("0 °C", [X + 1.4, 4.1, 0.55], 1.1),
      iceName = S.label("Ice", [X - 2.1, 1.9, 0], 0.85),
      plot = frcPlot(S, [0.6, 5.7, 0], 0.0086, { xmax: 20, ymax: 30, xl: "minutes", yl: "°C in the tumbler" }),
      flows = [-1, 1].map(() => simArrow(S, 0xff7a2a, 0.09)),
      warm = new T.Color(0xffa060);
    let min = 6;
    bath.renderOrder = 2;
    motRoom(S, 0x22335a, 0x6b5a4a);
    motBox(T, scene, [3.9, 0.12, 2.9], simMat(T, 0x8d98a6, 0.4), [X, 0.06, 0]); // the bottom of the bath
    nrgCyl(
      T,
      scene,
      [0.86, 2.3],
      new T.MeshStandardMaterial({ color: 0xdfe9f2, transparent: true, opacity: 0.22, roughness: 0.1 }),
      [X, 1.3, 0],
    ); // the tumbler
    nrgCyl(T, scene, [0.11, 3.7], new T.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: 0.45 }), [
      X,
      2.6,
      0.55,
    ]); // the thermometer's glass
    S.label("Warm bath, 30 °C", [X, -0.5, 1.5], 1);
    S.label("Tumbler", [X - 2.1, 2.9, 0], 0.85);
    S.label("Water", [X - 2.1, 1.1, 0], 0.85);
    S.label("Thermometer", [X - 2.1, 4.1, 0.55], 0.85);
    S.label("Heat flows in", [1.5, 1.0, 0.9], 1);
    camera.position.set(0, 2, 13);
    S.orbit.target.set(0, 1.2, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    const show = () => {
      const { temp, ice: left, kj } = iceAfter(min),
        size = Math.cbrt(left),
        pts = [];
      ice.forEach((m, i) => {
        const [turn, out, up] = m.userData.at;
        m.visible = left > 0.01;
        m.scale.setScalar(Math.max(size, 0.01));
        // the ice floats: as it melts, what is left gathers at the top of the water
        m.position.set(
          X + Math.cos(turn) * out * 0.95,
          1.75 - up * 1.45 * size + (i % 3) * 0.02,
          Math.sin(turn) * out * 0.95,
        );
      });
      red.scale.y = 0.6 + temp * 0.09;
      red.position.y = 0.9 + red.scale.y / 2;
      reading.userData.set(`${motNum(temp)} °C`);
      water.material.color.set(0x6fb7ff).lerp(warm, temp / 45);
      flows.forEach((f, i) => {
        const side = i ? 1 : -1,
          len = ((ICE_BATH - temp) / ICE_BATH) * 0.95; // less heat flows as the gap in temperature closes
        f.set(X + side * (0.95 + len), 0.9, 0.9, -side * len, 0, 0);
      });
      for (let m = 0; m <= min + 0.001; m += 0.25) pts.push([m, iceAfter(m).temp]);
      plot.draw([{ pts, color: "#ff8a5a" }], [[min, temp, "#fff"]]);
      iceName.visible = left > 0.01;
      S.say(
        min < 0.3
          ? "Crushed ice at 0 °C in a warm bath. Orange arrows are heat flowing in. Guess what the thermometer will do, then slide the time."
          : left > 0
            ? `Minute ${motNum(min)}: ${Math.round(left * 100)} in 100 ice left, thermometer stuck at 0 °C. All the heat (${motNum(kj)} kJ so far) melts ice. See the flat line.`
            : `Minute ${motNum(min)}: the last ice melted at about minute ${Math.round(ICE_MELTED)}. Now heat warms the water, so the line climbs. (Bath cooling left out.)`,
      );
    };
    const slider = S.slider("Time", [0, 20, 6, 0.25], " min", (v) => {
      min = v;
      show();
    });
    const playing = nrgPlay(S, false);
    S.buttons([["From the start", () => slider.set(0)]]);
    S.frame((dt) => {
      if (playing() && min < 20) slider.set(Math.min(20, min + dt * 0.8));
    });
  },
};

/* ---------- The laws of energy ---------- */

// how many ways n coins can land with k heads: n! ÷ (k! × (n − k)!)
const coinWays = (n, k) => {
  let ways = 1;
  for (let i = 1; i <= k; i++) ways = (ways * (n - k + i)) / i;
  return Math.round(ways);
};
SIMS["coin-shake"] = {
  title: "The coin shake: why mixed is likely",
  run(S) {
    const { T, scene, camera } = S,
      MAX = 20,
      face = (letter, fill) => {
        const cv = document.createElement("canvas"),
          g = cv.getContext("2d");
        cv.width = cv.height = 96;
        g.fillStyle = fill;
        g.fillRect(0, 0, 96, 96);
        g.fillStyle = "#1c1410";
        g.font = "700 64px sans-serif";
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.fillText(letter, 48, 52);
        return new T.MeshStandardMaterial({ map: new T.CanvasTexture(cv), roughness: 0.4, metalness: 0.3 });
      },
      sides = [simMat(T, 0xb8923a, 0.4), face("H", "#f2c84b"), face("T", "#c9ced6")],
      coins = [...Array(MAX)].map(() => {
        const m = new T.Mesh(new T.CylinderGeometry(0.33, 0.33, 0.07, 28), sides);
        scene.add(m);
        return m;
      }),
      bars = simPicture(S, [0, 2.7, -2.8], [512, 300], 0.0145);
    let n = 10,
      rand = heatRand(5),
      tally = Array(MAX + 1).fill(0),
      shakes = 0,
      heads = [],
      from = [],
      to = [],
      t = 1,
      numbers = false,
      started = false;
    motRoom(S, 0x22335a, 0x5b4a3e);
    motBox(T, scene, [5, 0.12, 3.9], simMat(T, 0x2f6b4f, 1), [0, 0.06, 0]); // the tray
    for (const [w, d, x, z] of [
      [5.2, 0.14, 0, -2],
      [5.2, 0.14, 0, 2],
      [0.14, 3.9, -2.55, 0],
      [0.14, 3.9, 2.55, 0],
    ])
      motBox(T, scene, [w, 0.4, d], simMat(T, 0x8a5a2b, 0.8), [x, 0.2, z]);
    S.label("Tray", [-3.7, 0.5, 0.5], 0.9);
    S.label("Coins", [3.7, 0.8, -0.8], 0.9);
    S.label("H = heads up", [-2.3, 0.2, 3], 0.9);
    S.label("T = tails up", [2.3, 0.2, 3], 0.9);
    camera.position.set(0, 9, 11.4);
    S.orbit.target.set(0, 0.8, 0.8);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.45;
    // where coin i lies: its place in a grid, moved a little by chance, and which face is up (0 heads, π tails)
    const spot = (i, up) => {
      const cols = n > 10 ? 5 : n > 4 ? 4 : 2,
        rows = Math.ceil(n / cols);
      return [
        ((i % cols) - (cols - 1) / 2) * 0.9 + (rand() - 0.5) * 0.25,
        (Math.floor(i / cols) - (rows - 1) / 2) * 0.86 + (rand() - 0.5) * 0.2,
        up ? 0 : Math.PI,
      ];
    };
    const drawBars = () => {
      const { g } = bars,
        top = Math.max(4, ...tally.slice(0, n + 1)),
        w = 440 / (n + 1);
      g.clearRect(0, 0, 512, 300);
      g.fillStyle = "rgba(8,14,32,.85)";
      g.beginPath();
      g.roundRect(2, 2, 508, 296, 18);
      g.fill();
      g.font = "600 26px sans-serif";
      g.fillStyle = "#fff";
      g.textAlign = "left";
      g.fillText("Bars: shakes with this many heads", 16, 34);
      g.textAlign = "center";
      for (let k = 0; k <= n; k++) {
        const h = (tally[k] / top) * 170;
        g.fillStyle = k === n ? "#f2c84b" : "#7fb2ff";
        g.fillRect(36 + k * w + 2, 240 - h, w - 4, h + 2);
        if (k === 0 || k === n || (k === n / 2 && n > 2)) {
          g.fillStyle = k === n ? "#f2c84b" : "#fff";
          g.textAlign = k === n ? "right" : "center";
          g.fillText(k === n ? "all heads" : k === 0 ? "0 H" : `${k} H`, k === n ? 500 : 36 + k * w + w / 2, 276);
          g.textAlign = "center";
        }
      }
      bars.done();
    };
    const show = () => {
      const s = S.calm ? 1 : Math.min(1, t),
        hop = Math.sin(Math.PI * s);
      coins.forEach((c, i) => {
        c.visible = i < n;
        if (i >= n) return;
        c.position.set(
          from[i][0] + (to[i][0] - from[i][0]) * s,
          0.16 + hop * (1 + (i % 4) * 0.25),
          from[i][1] + (to[i][1] - from[i][1]) * s,
        );
        c.rotation.y = Math.PI / 2;
        c.rotation.x = from[i][2] + (to[i][2] + 4 * Math.PI - from[i][2]) * s;
      });
    };
    const tell = () => {
      const count = heads.filter(Boolean).length,
        half = Math.floor(n / 2);
      S.say(
        shakes === 0
          ? `${n} coins, all heads up (H). Shake the tray: how often will they all be heads again?`
          : `Last shake: ${count} heads of ${n}. All heads came up ${tally[n]} times in ${shakes} (1 way in ${nrgCount(2 ** n)}${numbers ? `; ${half} heads has ${nrgCount(coinWays(n, half))} ways` : ""}). Mixed ways far outnumber neat ones; heat spreads the same way.`,
      );
    };
    const shake = (times) => {
      from = to.map((p, i) => [p[0], p[1], heads[i] ? 0 : Math.PI]);
      for (let k = 0; k < times; k++) {
        heads = heads.map(() => rand() < 0.5);
        const count = heads.filter(Boolean).length;
        tally[count]++;
        shakes++;
      }
      to = heads.map((up, i) => spot(i, up));
      t = 0;
      drawBars();
      tell();
      show();
    };
    const fresh = () => {
      rand = heatRand(5 + n);
      tally = Array(MAX + 1).fill(0);
      shakes = 0;
      heads = [...Array(n)].map(() => true);
      to = heads.map((up, i) => spot(i, up));
      from = to;
      t = 1;
      drawBars();
      tell();
      show();
    };
    S.slider("Coins in the tray", [2, MAX, 10, 2], "", (v) => {
      n = v;
      if (started) fresh();
    });
    S.buttons([
      ["Shake", () => shake(1)],
      ["Shake 20 times", () => shake(20)],
      ["All heads again", fresh],
    ]);
    S.toggle("Show the numbers", false, (on) => {
      numbers = on;
      if (started) tell();
    });
    started = true;
    fresh();
    shake(1);
    S.frame((dt) => {
      if (t >= 1) return;
      t += dt / 0.8;
      show();
    });
  },
};

/* ---------- Energy sources ---------- */

// what can push the blades of a turbine: [button, name on the picture, colour of the push, what to say]
const GENERATOR_PUSHES = [
  ["Steam", "Steam push", 0xe8eef5, "Steam, boiled by coal, gas or atom heat, pushes the blades."],
  ["Water", "Water push", 0x4aa8ff, "Water falling from a dam, lifted by the Sun, pushes the blades."],
  ["Wind", "Wind push", 0x9fe0c0, "Wind, set moving by the Sun, pushes the blades."],
];
SIMS["spin-generator"] = {
  title: "Electricity is made by spinning",
  run(S) {
    const { T, scene, camera } = S,
      Y = 2.3, // the height of the shaft
      copper = simMat(T, 0xd98a3a, 0.35),
      steel = simMat(T, 0x9aa3ad, 0.4),
      spinner = new T.Group(),
      rings = [];
    let speed = 1,
      coils = 2,
      turn = 0.9,
      push = 0,
      started = false;
    motRoom(S, 0x22335a, 0x4f5a4a);
    spinner.position.set(0, Y, 0);
    scene.add(spinner);
    const shaft = nrgCyl(T, spinner, [0.09, 5.2], steel, [-1.4, 0, 0]);
    shaft.rotation.z = Math.PI / 2;
    motBox(T, spinner, [0.55, 0.95, 0.55], simMat(T, 0xd6402b, 0.8), [0, 0.475, 0]); // the magnet's north end
    motBox(T, spinner, [0.55, 0.95, 0.55], simMat(T, 0x2f6fd0, 0.8), [0, -0.475, 0]); // and its south end
    const hub = nrgCyl(T, spinner, [0.3, 0.3], steel, [-3.3, 0, 0]);
    hub.rotation.z = Math.PI / 2;
    for (let i = 0; i < 8; i++) {
      const blade = motBox(T, spinner, [0.12, 1.1, 0.5], simMat(T, 0xcfd6de, 0.4), [-3.3, 0, 0]),
        a = (i / 8) * 2 * Math.PI;
      blade.position.set(-3.3, Math.cos(a) * 0.8, Math.sin(a) * 0.8);
      blade.rotation.x = a;
    }
    for (const side of [-1, 1])
      motBox(T, scene, [0.2, Y, 0.5], simMat(T, 0x5b4a3e, 0.8), [side === 1 ? -1.7 : -4.4, Y / 2, 0]); // two posts hold the shaft
    // the coil: rings of wire above and below the magnet (each ring stands for many turns of wire)
    for (const side of [-1, 1])
      for (let i = 0; i < 3; i++) {
        const ring = new T.Mesh(new T.TorusGeometry(0.62, 0.075, 10, 36), copper);
        ring.rotation.x = Math.PI / 2;
        ring.position.set(0, Y + side * (1.3 + i * 0.2), 0);
        ring.userData.n = i;
        scene.add(ring);
        rings.push(ring);
      }
    // wires from the coil to the bulb and the meter, and back
    const wire = (ax, ay, bx, by) => motRod(S, 0.035, copper).set(ax, ay, bx, by, 0);
    wire(0.62, Y + 1.3, 3, Y + 1.3);
    wire(3, Y + 1.3, 3, 3.05);
    wire(0.62, Y - 1.3, 3, Y - 1.3);
    wire(3, Y - 1.3, 3, 1.5);
    const bulb = new T.Mesh(new T.SphereGeometry(0.42, 24, 16), new T.MeshBasicMaterial({ color: 0x55523a })),
      glow = new T.Mesh(
        new T.SphereGeometry(0.9, 24, 16),
        new T.MeshBasicMaterial({ color: 0xffe27a, transparent: true, opacity: 0, depthWrite: false }),
      ),
      dial = new T.Mesh(new T.CircleGeometry(0.62, 32, 0, Math.PI), new T.MeshBasicMaterial({ color: 0xf5f0e0 })),
      needle = new T.Group(),
      flow = simArrow(S, 0xe8eef5, 0.1),
      flowName = S.label("Steam push", [-3.3, Y + 2.35, 0], 0.85),
      dim = new T.Color(0x55523a),
      lit = new T.Color(0xfff3a0);
    bulb.position.set(3, 2.75, 0);
    glow.position.copy(bulb.position);
    dial.position.set(3, 0.85, 0);
    needle.position.set(3, 0.88, 0.02);
    motBox(T, needle, [0.04, 0.55, 0.02], new T.MeshBasicMaterial({ color: 0xd6402b }), [0, 0.275, 0]);
    motBox(T, scene, [0.3, 0.3, 0.3], steel, [3, 2.25, 0]);
    scene.add(bulb, glow, dial, needle);
    S.label("Magnet", [1.5, Y + 0.7, 0], 0.85);
    S.label("Red N, blue S", [1.4, Y - 0.15, 0], 0.85);
    S.label("Coil of wire", [1.5, Y + 2.3, 0], 0.85);
    S.label("Current meter", [3.1, 0.2, 0], 0.85);
    S.label("Blades", [-3.3, 0.5, 0], 0.85);
    S.label("Shaft", [-0.5, 1.4, 0], 0.85);
    S.label("Post", [-5, 1.4, 0.4], 0.85);
    S.label("Post", [-1.3, 0.4, 0.4], 0.85);
    S.label("Wire: carrier", [5.2, 1.8, 0], 0.85);
    S.label("Bulb", [4.2, 3.0, 0], 0.85);
    camera.position.set(-0.3, 2.4, 13);
    S.orbit.target.set(-0.3, 1.5, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    const tell = () => {
      const [, , , how] = GENERATOR_PUSHES[push];
      const bulb = speed === 0 ? "off" : coils * speed < 2 ? "dim" : coils * speed < 4.5 ? "bright" : "very bright";
      S.say(
        speed === 0
          ? "The magnet is still. A still magnet pushes no current, however strong it is. Spin it."
          : `${how} The spinning magnet pushes current through the coil to the bulb. ${motNum(speed, 2)} turns/s, ${coils} coils: bulb ${bulb}. (Slowed; real ones spin 50 times a second.)`,
      );
    };
    const draw = () => {
      const [, name, color] = GENERATOR_PUSHES[push],
        volts = coils * speed * Math.sin(turn), // the push on the current: more coils and faster spinning give more
        bright = Math.min(1, (volts * volts) / 10);
      spinner.rotation.x = turn;
      rings.forEach((r) => (r.visible = r.userData.n < coils));
      needle.rotation.z = -Math.max(-1.3, Math.min(1.3, volts * 0.22));
      bulb.material.color.copy(dim).lerp(lit, bright);
      glow.material.opacity = bright * 0.5;
      flow.g.children.forEach((m) => m.material.color.set(color));
      flow.set(-3.3, Y + 1.9, 0.9, 0, speed ? -0.5 - speed * 0.35 : 0, 0);
      flowName.userData.set(name);
    };
    S.slider("How fast it spins", [0, 3, 1, 0.25], " turns/s", (v) => {
      speed = v;
      if (started) tell(), draw();
    });
    S.slider("Coils of wire", [1, 3, 2, 1], "", (v) => {
      coils = v;
      if (started) tell(), draw();
    });
    S.buttons(GENERATOR_PUSHES.map(([label], i) => [label, () => ((push = i), tell(), draw())]));
    started = true;
    tell();
    motClock(S, (dt) => (turn += speed * 2 * Math.PI * dt), draw);
  },
};

/* ---------- Energy transfers ---------- */

SIMS["energy-sankey"] = {
  title: "From coal to light: where the energy goes",
  run(S) {
    const { T, scene, camera } = S,
      K = 0.04, // drawn units for each joule: the widths of the bands are true to the numbers
      TOP = 4.5,
      X = [-6.6, -4.9, -1.2, 0.5, 3.1], // where each band starts; the last is where the light leaves
      share = [35, 82, 35], // what each link passes on, in every 100
      flat = (color) => new T.MeshBasicMaterial({ color }),
      bands = [0x5a4a3c, 0xf2c84b, 0xf2c84b, 0xfff6c8].map((c) => motBox(T, scene, [1, 1, 0.5], flat(c), [0, 0, 0])),
      heats = [0, 1, 2].map(() => ({
        leg: motBox(T, scene, [1, 1, 0.5], flat(0xe0453a), [0, 0, 0]),
        tip: new T.Mesh(new T.ConeGeometry(1, 0.5, 3), flat(0xe0453a)),
        name: S.label("", [0, 0, 0], 0.85),
      })),
      names = ["Coal", "Electricity", "At home", "Light"].map((n) => ({ n, sp: S.label(n, [0, 0, 0.4], 0.85) }));
    let started = false;
    motBox(T, scene, [30, 16, 0.2], flat(0x1c2536), [0, 3, -0.6]);
    ["Power station", "Power lines", "Bulb"].forEach((n, i) => {
      motBox(T, scene, [0.16, 4.6, 0.7], flat(0x9aa3ad), [X[i + 1], TOP - 2.1, 0]);
      S.label(n, [X[i + 1] + (i === 2 ? 1.0 : 0.2), TOP + 0.6 + (i === 0 ? 0 : 0.9), 0], 0.85);
    });
    for (const h of heats) {
      h.tip.rotation.x = Math.PI;
      scene.add(h.tip);
    }
    camera.position.set(-1.6, 1.5, 12.6);
    S.orbit.target.set(-1.6, 1.5, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    const show = () => {
      const j = [100];
      share.forEach((s, i) => j.push((j[i] * s) / 100));
      bands.forEach((b, i) => {
        const len = (i < 3 ? X[i + 1] : X[4] + 1.5) - X[i];
        b.scale.set(len, Math.max(j[i] * K, 0.02), 1);
        b.position.set(X[i] + len / 2, TOP - (j[i] * K) / 2, 0);
        names[i].sp.position.set(
          i === 3 ? X[4] + 0.9 : X[i] + len / 2,
          i === 3 ? TOP - 0.5 : i === 2 ? TOP + 0.5 : TOP - (j[i] * K) / 2,
          0.4,
        );
        names[i].sp.userData.set(`${names[i].n} ${motNum(j[i], j[i] < 10 ? 1 : 0)} J`);
      });
      heats.forEach((h, i) => {
        const lost = j[i] - j[i + 1],
          w = Math.max(lost * K, 0.02),
          from = TOP - j[i + 1] * K, // the heat peels off the bottom of the band and turns down
          to = 1.3 - (i % 2) * 0.5;
        h.leg.scale.set(w, from - to, 1);
        h.leg.position.set(X[i + 1] + 0.08 + w / 2, (from + to) / 2, 0);
        h.tip.scale.set(Math.max(w * 0.9, 0.12), 1, 0.3);
        h.tip.position.set(X[i + 1] + 0.08 + w / 2, to - 0.25, 0);
        h.name.position.set(X[i + 1] + 0.08 + Math.max(w / 2, 0.5) + (i === 2 ? 1.6 : 0), to - 0.8, 0.4);
        h.name.userData.set(`Heat ${motNum(lost, lost < 10 ? 1 : 0)} J`);
      });
      S.say(
        `Coal holds 100 joules (J); only ${motNum(j[3], 1)} J leave the bulb as light, ${motNum(100 - j[3], 1)} J turn to heat (red). ${share.join("% × ")}% = ${motNum(j[3], 1)}%, so mending the worst link helps most. (Bands to scale.)`,
      );
    };
    const sliders = [
      ["Power station passes on", [20, 60, 35, 1]],
      ["Power lines pass on", [70, 99, 82, 1]],
      ["Bulb turns into light", [2, 40, 35, 1]],
    ].map(([label, range], i) =>
      S.slider(label, range, "%", (v) => {
        share[i] = v;
        if (started) show();
      }),
    );
    S.buttons([
      ["Old filament bulb", () => sliders[2].set(5)],
      ["LED bulb", () => sliders[2].set(35)],
    ]);
    started = true;
    show();
  },
};

/* ---------- Using the Sun ---------- */

// A box cooker in the Sun, as a made-simple sum. Sunlight that is absorbed brings heat in (in "degrees of warming": the
// 59 makes a full box settle near 120 °C); heat leaves faster the hotter the box is than the air (32 °C), and four times
// as fast with no lid, because moving air carries the warm air away. The box settles where heat out equals heat in.
const SUNBOX_AIR = 32;
const sunBox = ({ black, lid, flap }, min) => {
  const heatIn = 59 * (black ? 1 : 0.35) * (flap ? 1.5 : 1),
    leak = lid ? 1 : 4,
    rise = (heatIn / leak) * (1 - Math.exp((-min * leak) / 40));
  return { temp: SUNBOX_AIR + rise, heatIn, heatOut: leak * rise };
};
SIMS["sun-box"] = {
  title: "The Sun box: gather, absorb, keep in",
  run(S) {
    const { T, scene, camera } = S,
      parts = { black: true, lid: true, flap: true },
      card = simMat(T, 0xb98a55, 1),
      inside = simMat(T, 0x151515, 1),
      potSkin = simMat(T, 0x151515, 0.6),
      // the Sun is in front and high; a ray goes down and towards the back
      RAY = [0, -0.8, -0.6],
      ray = (color, thick) => simArrow(S, color, thick),
      direct = [-0.9, 0.9].map(() => ray(0xffd23f, 0.07)),
      toFlap = [-0.35, 0.35].map(() => ray(0xffd23f, 0.07)),
      offFlap = [-0.35, 0.35].map(() => ray(0xffd23f, 0.07)),
      bounced = [-0.9, 0.9].map(() => ray(0xfff3a0, 0.05)),
      leaving = [-0.8, 0, 0.8].map(() => ray(0xff5a3a, 0.08)),
      bars = [0xffd23f, 0xff5a3a].map((c, i) =>
        motBox(T, scene, [0.5, 1, 0.5], new T.MeshBasicMaterial({ color: c }), [4.4 + i * 1.2, 0, 0]),
      );
    let min = 30,
      started = false;
    motRoom(S, 0x3a6ea5, 0x8a7a5a);
    // the box: a floor, four walls, and a dark or plain lining just inside them
    motBox(T, scene, [3.2, 0.12, 2.6], card, [0, 0.06, 0]);
    for (const [w, d, x, z] of [
      [3.2, 0.12, 0, -1.24],
      [3.2, 0.12, 0, 1.24],
      [0.12, 2.6, -1.54, 0],
      [0.12, 2.6, 1.54, 0],
    ])
      motBox(T, scene, [w, 1.5, d], card, [x, 0.75, z]);
    motBox(T, scene, [2.94, 0.04, 2.34], inside, [0, 0.14, 0]);
    motBox(T, scene, [2.94, 1.3, 0.04], inside, [0, 0.78, -1.16]);
    motBox(T, scene, [0.04, 1.3, 2.34], inside, [-1.46, 0.78, 0]);
    motBox(T, scene, [0.04, 1.3, 2.34], inside, [1.46, 0.78, 0]);
    nrgCyl(T, scene, [0.55, 0.75], potSkin, [0, 0.55, 0]);
    nrgCyl(T, scene, [0.6, 0.06], potSkin, [0, 0.95, 0]);
    const lid = motBox(
        T,
        scene,
        [3.2, 0.05, 2.6],
        new T.MeshStandardMaterial({ color: 0xbfe6ff, transparent: true, opacity: 0.3, roughness: 0.1 }),
        [0, 1.53, 0],
      ),
      flap = motBox(T, scene, [3.2, 2.3, 0.06], simMat(T, 0xe6ebf0, 0.15), [0, 2.63, -1.5]),
      names = {
        lid: S.label("Clear lid", [-2.6, 1.7, 1.3], 0.85),
        flap: S.label("Foil flap", [-1.6, 4.1, -1.5], 0.85),
        lining: S.label("Black inside", [2.9, 0.4, 1.3], 0.85),
        bounced: S.label("Bounced light", [3.2, 2.9, 0.2], 0.85),
      },
      barNames = [S.label("Heat in", [0, 0, 0.6], 0.85), S.label("Heat out", [0, 0, 0.6], 0.85)];
    flap.material.metalness = 0.8;
    flap.rotation.x = -0.17; // leaning back a little, so the light it catches goes down into the box
    S.label("Sunlight", [2.3, 4.9, 1.6], 0.85);
    S.label("Pot of dal", [0, 0.7, 1.5], 0.85);
    S.label("Cardboard box", [-3.2, 0.4, 1.3], 0.85);
    S.label("Heat leaving", [-2.9, 2.7, -0.5], 0.85);
    camera.position.set(2.4, 3.2, 11.5);
    S.orbit.target.set(0.9, 1.0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.5;
    const show = () => {
      const { temp, heatIn, heatOut } = sunBox(parts, min),
        along = (a, x, y, z, len, dir = RAY) => a.set(x, y, z, dir[0] * len, dir[1] * len, dir[2] * len);
      inside.color.set(parts.black ? 0x151515 : 0xc9a070);
      potSkin.color.set(parts.black ? 0x151515 : 0xc9ced6);
      lid.visible = names.lid.visible = parts.lid;
      flap.visible = names.flap.visible = parts.flap;
      direct.forEach((a, i) => along(a, i ? 0.9 : -0.9, 4.2, 2.2, 3.1));
      toFlap.forEach((a, i) => along(a, i ? 0.35 : -0.35, 5, 0.35, parts.flap ? 2.9 : 0));
      offFlap.forEach((a, i) => along(a, i ? 0.35 : -0.35, 2.7, -1.42, parts.flap ? 1.9 : 0, [0, -0.55, 0.84]));
      bounced.forEach((a, i) => along(a, i ? 1.1 : -1.1, 1.7, 0.2, parts.black ? 0 : 1.6, [0, 0.8, 0.6]));
      leaving.forEach((a, i) => a.set((i - 1) * 0.8, 1.75, -0.5, 0, heatOut * 0.022, 0));
      bars.forEach((b, i) => {
        b.scale.y = Math.max((i ? heatOut : heatIn) * 0.035, 0.02);
        b.position.y = b.scale.y / 2;
        barNames[i].position.set(b.position.x, b.scale.y + 0.6 + i * 0.9, 0.6);
      });
      names.lining.userData.set(parts.black ? "Black inside" : "Plain inside");
      names.bounced.visible = !parts.black;
      const missing = !parts.lid
          ? "No lid: moving air carries heat away fast."
          : !parts.black
            ? "No black inside: most light bounces out (pale arrows)."
            : !parts.flap
              ? "No foil flap: less sunlight comes in."
              : "Flap gathers light, black absorbs it, lid keeps heat in.",
        settled = heatOut > heatIn * 0.97;
      S.say(
        `${Math.round(min)} min: inside ${Math.round(temp)} °C, outside ${SUNBOX_AIR} °C. ${missing} ${settled ? "Heat out equals heat in (the bars), so it stays put" : "Heat in beats heat out (the bars), so it is still warming"}${temp >= 90 ? ": hot enough for dal." : "."} (Simple model.)`,
      );
    };
    S.slider("Minutes in the Sun", [0, 180, 30, 5], " min", (v) => {
      min = v;
      if (started) show();
    });
    for (const [label, key] of [
      ["Black inside", "black"],
      ["Clear lid", "lid"],
      ["Foil flap", "flap"],
    ])
      S.toggle(label, true, (on) => {
        parts[key] = on;
        if (started) show();
      });
    started = true;
    show();
  },
};

/* ---------- Work and power ---------- */

SIMS["ramp-work"] = {
  title: "The ramp: less push, longer way",
  run(S) {
    const { T, scene, camera } = S,
      K = 1.6, // drawn units for each metre
      WEIGHT = 500, // a 50 kg crate presses down with about 500 newtons
      RUB = 0.2, // how hard a rough plank rubs: a fifth of the press of the crate on the plank
      plank = motBox(T, scene, [1, 0.12, 1.5], simMat(T, 0xa8743f, 0.8), [0, 0, 0]),
      crate = motBox(T, scene, [0.9, 0.9, 0.9], simMat(T, 0xd9a441, 0.8), [0, 0, 0]),
      pushArrow = simArrow(S, 0xffd23f, 0.09),
      useful = motBox(T, scene, [1, 1, 0.05], new T.MeshBasicMaterial({ color: 0xffd23f }), [0, 0, -5.4]),
      wasted = motBox(T, scene, [1, 1, 0.05], new T.MeshBasicMaterial({ color: 0xe0453a }), [0, 0, -5.4]),
      workName = S.label("", [0, 0, -5.3], 1),
      areaName = S.label("Area = work", [0, 0, -5.3], 1),
      crateName = S.label("Crate, 50 kg", [0, 0, 0.5], 0.85),
      plankName = S.label("Plank", [0, 0, 1], 0.85),
      pushName = S.label("Your push", [0, 0, 1], 0.85),
      heatName = S.label("Friction heat", [0, 0, -5.3], 0.85);
    let len = 4,
      rough = false,
      go = 0.5,
      started = false;
    motRoom(S, 0x24385e, 0x6b6a5a);
    motBox(T, scene, [3, K, 2], simMat(T, 0x3f6fa8, 0.8), [1.5, K / 2, 0]); // the back of the lorry, 1 m high
    for (const x of [0.7, 2.3]) nrgCyl(T, scene, [0.45, 2.2], simMat(T, 0x1d1d1d, 0.8), [x, 0.45, 0], true);
    S.label("Lorry, 1 m high", [2.2, 0.8, 1.2], 0.85);
    S.label("Wheel", [1.5, 0.0, 1.3], 0.85);
    camera.position.set(-2.6, 2.0, 14.4);
    S.orbit.target.set(-2.6, 1.3, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    const sums = () => {
      const sin = 1 / len,
        cos = Math.sqrt(1 - sin * sin),
        rub = rough ? RUB * WEIGHT * cos : 0;
      return { sin, cos, rub, push: WEIGHT * sin + rub };
    };
    const show = () => {
      const { sin, cos, rub, push } = sums(),
        tilt = Math.asin(sin),
        at = (0.08 + go * 0.84) * len * K, // how far up the plank the crate is
        cx = -len * K * cos + at * cos,
        cy = at * sin,
        // the picture on the wall: as wide as the distance, as tall as the push, so its area is the work
        w = len,
        h = (WEIGHT * sin) / 130,
        extra = rub / 130;
      plank.scale.x = len * K;
      plank.rotation.z = tilt;
      plank.position.set((-len * K * cos) / 2, K / 2 - 0.06 * cos, 0);
      crate.rotation.z = tilt;
      crate.position.set(cx - 0.51 * sin, cy + 0.51 * cos, 0);
      pushArrow.set(
        crate.position.x - (0.6 + push / 200) * cos,
        crate.position.y - (0.6 + push / 200) * sin,
        0.85,
        (push / 200) * cos,
        (push / 200) * sin,
        0,
      );
      useful.scale.set(w, h, 1);
      useful.position.set(-8 + w / 2, 2.6 + h / 2, -5.4);
      wasted.visible = rough;
      wasted.scale.set(w, Math.max(extra, 0.01), 1);
      wasted.position.set(-8 + w / 2, 2.6 + h + extra / 2, -5.4);
      workName.position.set(-8 + w / 2, 2.1, -5.3);
      areaName.position.set(-8 + w / 2, 3.1 + h + extra, -5.3);
      heatName.position.set(-8 + w + 1.6, 2.6 + h + extra / 2, -5.3);
      heatName.visible = rough;
      crateName.position.set(crate.position.x, crate.position.y + 1, 0.5);
      plankName.position.set(plank.position.x - 0.5, plank.position.y + 0.9, 1);
      pushName.position.set(
        crate.position.x - (1.2 + push / 200) * cos,
        crate.position.y - (1.2 + push / 200) * sin - 0.6,
        1,
      );
      workName.userData.set(`${motNum(len)} m × ${Math.round(push)} N`);
      S.say(
        len === 1
          ? "Straight up: a push of 500 newtons (N) for 1 m is 500 joules (J) of work to lift the 50 kg crate. Now make the plank longer."
          : `${motNum(len)} m plank: push ${Math.round(push)} N for ${motNum(len)} m = ${Math.round(push * len)} J. The yellow box changes shape; its area stays 500 J. A ramp never saves work.${rough ? ` Rubbing adds ${Math.round(rub * len)} J (red) as heat.` : ""}`,
      );
    };
    S.slider("Length of the plank", [1, 5, 4, 0.5], " m", (v) => {
      len = v;
      if (started) show();
    });
    S.toggle("Rough plank (friction)", false, (on) => {
      rough = on;
      if (started) show();
    });
    started = true;
    show();
    S.frame((dt, time) => {
      if (S.calm) return;
      go = Math.min(1, (time % 5) / 3.5); // the crate goes up, waits, and starts again
      show();
    });
  },
};

/* ---------- Balanced forces ---------- */

// how hard the floor can grip a puller before the feet slip, and once they are sliding (shares of the puller's weight)
const TUG_GRIP = { floor: [0.6, 0.5], towel: [0.25, 0.2] };
SIMS["tug-of-war"] = {
  title: "Who really wins the tug of war?",
  run(S) {
    const { T, scene, camera } = S,
      START = 2.2, // how far each puller stands from the middle line, in metres
      pullers = [
        { name: "Left", side: -1, kg: 30, body: mo2Person(T, 0x2f7fbf) },
        { name: "Right", side: 1, kg: 30, body: mo2Person(T, 0xd9534f) },
      ],
      rope = motRod(S, 0.035, simMat(T, 0xe8d9a8, 0.8)),
      towel = motBox(T, scene, [1.1, 0.05, 1], simMat(T, 0xf2f2f2, 1), [0, 0.025, 0]),
      towelName = S.label("Towel", [0, 0, 0], 0.75),
      meter = S.label("", [0, 1.7, 0], 0.75),
      pullerNames = ["Left puller", "Right puller"].map((n, i) => S.label(n, [0, 3.2 + i * 0.7, 0], 0.75));
    let pull = 100,
      onTowel = 0, // which puller sits on the towel: 0 left, 1 right, -1 nobody
      over = null,
      started = false;
    motRoom(S, 0x24385e, 0x8a7a5a);
    motBox(T, scene, [0.08, 0.02, 3], new T.MeshBasicMaterial({ color: 0xffffff }), [0, 0.01, 0]);
    pullers[1].body.g.rotation.y = Math.PI;
    for (const p of pullers) {
      scene.add(p.body.g);
      p.ropeArrow = simArrow(S, 0xffd23f, 0.07);
      p.groundArrow = simArrow(S, 0x4fd27a, 0.07);
    }
    S.label("Yellow = pull", [-1.5, -0.6, 0.9], 0.75);
    S.label("Green = push", [1.5, -0.6, 0.9], 0.75);
    S.label("Middle line", [0, 0.6, 0], 0.75);
    camera.position.set(0, 1.0, 10.4);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 14;
    S.orbit.maxPolarAngle = Math.PI * 0.52;
    // the most the ground can push a puller back: [before the feet slip, while sliding], in newtons
    const grip = (p, i) => TUG_GRIP[i === onTowel ? "towel" : "floor"].map((share) => share * p.kg * MECH_G);
    const tell = () => {
      const slid = pullers.filter((p) => p.sliding),
        p = slid[0];
      S.say(
        pull === 0
          ? "Nobody is pulling yet. Slide the pull up and watch the yellow and green arrows on each puller."
          : !p
            ? `The rope pulls each puller with ${pull} newtons (N); the ground pushes each one back with ${pull} N. Balanced: nobody moves. Pull harder, or try the towel.`
            : `The rope pulls both with ${pull} N, but the ground pushes back only ${pullers.map((q) => `${q.name} ${Math.round(q.push)} N`).join(", ")}, so ${slid.length > 1 ? "both slide" : `${p.name} slides`}${over ? " to the line" : ""}. The one the ground pushes harder wins. (Rough numbers.)`,
      );
    };
    const fresh = () => {
      over = null;
      pullers.forEach((p) => Object.assign(p, { x: START, v: 0, sliding: false, push: 0 }));
      tell();
    };
    const step = (dt) => {
      if (over) return;
      let changed = false;
      pullers.forEach((p, i) => {
        const [hold, slide] = grip(p, i),
          was = p.sliding;
        if (!p.sliding && pull > hold) p.sliding = true;
        if (p.sliding) {
          p.v += ((pull - slide) / p.kg) * dt;
          if (p.v <= 0) {
            p.v = 0;
            p.sliding = pull > hold;
          }
          p.x -= p.v * dt;
        }
        p.push = p.sliding ? slide : pull;
        changed = changed || was !== p.sliding;
        if (p.x <= 0.45) over = p;
      });
      if (changed || over) tell();
    };
    const draw = () => {
      pullers.forEach((p, i) => {
        const x = p.side * p.x,
          size = 0.8 + p.kg / 150,
          hand = x - p.side * 0.3 * size;
        p.body.g.position.set(x, 0, 0);
        p.body.g.scale.setScalar(size);
        p.body.g.rotation.z = Math.min(0.5, pull / 500);
        p.hand = hand;
        p.ropeArrow.set(x, 2.15 * size, 0, (-p.side * pull) / 110, 0, 0);
        p.groundArrow.set(x, 0.08, 0.75, (p.side * p.push) / 110, 0, 0);
        if (i === onTowel) {
          towel.position.x = x;
          towelName.position.set(x + p.side * 0.9, 0.3, 1);
        }
        pullerNames[i].position.x = x;
      });
      towel.visible = towelName.visible = onTowel >= 0;
      rope.set(pullers[0].hand, 1.05, pullers[1].hand, 1.05);
      meter.userData.set(`Rope: ${pull} N each way`);
    };
    S.slider("Pull on the rope", [0, 300, 100, 10], " N", (v) => {
      pull = v;
      if (started) fresh();
    });
    S.slider("Left puller's mass", [20, 60, 30, 5], " kg", (v) => {
      pullers[0].kg = v;
      if (started) fresh();
    });
    S.buttons([
      ["Towel under Left", () => ((onTowel = 0), fresh())],
      ["Towel under Right", () => ((onTowel = 1), fresh())],
      ["No towel", () => ((onTowel = -1), fresh())],
    ]);
    S.buttons([["Pull again", fresh]]);
    started = true;
    fresh();
    motClock(S, step, draw);
  },
};

/* ---------- Changing motion ---------- */

SIMS["bend-wall"] = {
  title: "The bend wall: where does the marble go?",
  run(S) {
    const { T, scene, camera } = S,
      R = 2.2, // the marble's circle round the middle of the wall
      LANE = 3, // the straight run before the wall begins
      wall = [...Array(51)].map((_, i) => {
        const a = (i * 6 * Math.PI) / 180,
          m = motBox(T, scene, [0.14, 0.4, 0.29], simMat(T, 0xd9a441, 0.8), [
            (R + 0.27) * Math.cos(a),
            0.2,
            -(R + 0.27) * Math.sin(a),
          ]);
        m.rotation.y = a;
        return m;
      }),
      marble = new T.Mesh(
        new T.SphereGeometry(0.19, 24, 16),
        new T.MeshStandardMaterial({ color: 0x3fa7ff, roughness: 0.2 }),
      ),
      trail = motTrail(S, 0xffffff),
      push = simArrow(S, 0xff5a3a, 0.07),
      pushName = S.label("Wall pushes in", [0, 0.9, 0], 1),
      marbleName = S.label("Marble", [0, 0.4, 0], 1),
      wallName = S.label("Curved wall", [0, 0.4, 0], 1);
    let end = 180,
      speed = 2.5,
      s = 0, // how far the marble has rolled
      rest = 0,
      phase = "",
      started = false;
    motRoom(S, 0x22335a, 0x3f6b52);
    scene.add(marble);
    S.label("Start", [R, 0.5, LANE + 0.5], 1);
    S.label("Path (white)", [R - 3.3, 0.1, 1.5], 1);
    S.label("Floor", [-5, 0, 3], 1);
    camera.position.set(-0.4, 13.3, 9.7);
    S.orbit.target.set(-0.4, 0, 1.5);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.42;
    // where the marble is after rolling a distance d: [x, z, which part of the run it is on]
    const spot = (d) => {
      const e = (end * Math.PI) / 180;
      if (d < LANE) return [R, LANE - d, "lane"];
      if (d < LANE + R * e) {
        const a = (d - LANE) / R;
        return [R * Math.cos(a), -R * Math.sin(a), "wall"];
      }
      const far = d - LANE - R * e; // past the end of the wall: straight on, the way it was heading
      return [R * Math.cos(e) - Math.sin(e) * far, -R * Math.sin(e) - Math.cos(e) * far, "free"];
    };
    const tell = (part) => {
      if (part === phase) return;
      phase = part;
      S.say(
        part === "lane"
          ? "The marble rolls straight at the curved wall. Guess: where will it go when the wall ends?"
          : part === "wall"
            ? "The wall pushes the marble sideways, towards the middle, all the time (red arrow). That bends the path. A faster marble needs a bigger push."
            : "The wall has ended: nothing pushes sideways, so the marble goes straight on. Nothing throws it outwards. (No friction here.)",
      );
    };
    const fresh = () => {
      s = rest = 0;
      trail.clear();
      wall.forEach((m, i) => (m.visible = i * 6 <= end));
    };
    const step = (dt) => {
      const [x, z] = spot(s);
      if (Math.abs(x) > 6.5 || Math.abs(z) > 4.6) {
        rest += dt;
        if (rest > 1.2) fresh();
        return;
      }
      s += speed * dt;
      const [nx, nz] = spot(s);
      trail.add(nx, 0.06, nz);
    };
    const draw = () => {
      const [x, z, part] = spot(s),
        len = part === "wall" ? Math.min(1.7, (0.28 * speed * speed) / R + 0.25) : 0;
      marble.position.set(x, 0.19, z);
      push.set(x, 0.5, z, (-x / R) * len, 0, (-z / R) * len);
      pushName.visible = part === "wall";
      pushName.position.set(x * 0.45, 0.95, z * 0.45);
      marbleName.position.set(x, 0.4, z + 0.9);
      const mid = (Math.min(end, 180) * Math.PI) / 360;
      wallName.position.set((R + 1.5) * Math.cos(mid), 0.4, -(R + 1.5) * Math.sin(mid));
      tell(part);
    };
    S.slider("How far round the wall goes", [60, 300, 180, 6], "°", (v) => {
      end = v;
      if (started) fresh();
    });
    S.slider("Speed of the marble", [1, 4, 2.5, 0.5], "", (v) => {
      speed = v;
      if (started) fresh();
    });
    S.buttons([["Roll again", fresh]]);
    started = true;
    fresh();
    s = LANE + R * 1.2; // start part of the way round, so the push and the path show at once
    for (let d = 0; d <= s; d += 0.1) trail.add(spot(d)[0], 0.06, spot(d)[1]);
    motClock(S, step, draw);
  },
};

/* ---------- Direction and size of forces ---------- */

SIMS["two-ropes"] = {
  title: "Two ropes, one box: pulls at an angle",
  run(S) {
    const { T, scene, camera } = S,
      A = 50, // the blue rope's pull, in newtons
      GRIP = 60, // the most the floor's friction can hold the box with; a little less once it slides
      N = 0.04, // drawn units for each newton
      rig = new T.Group(),
      box = motBox(T, rig, [1, 0.8, 1], simMat(T, 0xb98a55, 0.8), [0, 0.4, 0]),
      kids = [0x2f7fbf, 0xf08a24].map((c) => {
        const k = mo2Person(T, c);
        rig.add(k.g);
        return k.g;
      }),
      ropes = kids.map(() => motBox(T, rig, [1, 0.05, 0.05], simMat(T, 0xe8d9a8, 0.8), [0, 0.6, 0])),
      arrows = [0x4aa8ff, 0xf08a24, 0xffffff, 0xff5a3a].map((c, i) => simArrow(S, c, i === 2 ? 0.1 : 0.07)),
      ghost = simArrow(S, 0xf7c48f, 0.04),
      sumName = S.label("Together", [0, 0, 0], 0.8),
      gripName = S.label("Friction", [0, 0, 0], 0.8),
      blueName = S.label("Blue rope pull", [0, 0, 0], 0.8),
      orangeName = S.label("Orange rope pull", [0, 0, 0], 0.8),
      copyName = S.label("Orange copy", [0, 0, 0], 0.8),
      kidNames = ["Blue child", "Orange child"].map((n) => S.label(n, [0, 0, 0], 0.8)),
      boxName = S.label("Box", [0, 0.5, 0], 0.8);
    let angle = 60,
      b = 50,
      moved = 0,
      v = 0,
      rest = 0,
      started = false;
    motRoom(S, 0x22335a, 0x7a6a55);
    scene.add(rig);
    box.castShadow = false;
    camera.position.set(1, 12, 12);
    S.orbit.target.set(1, 0.4, 3);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.45;
    // the two pulls as arrows on the floor [east, towards you], and what they add up to
    const sums = () => {
      const h = (angle * Math.PI) / 360,
        pa = [A * Math.cos(h), A * Math.sin(h)],
        pb = [b * Math.cos(h), -b * Math.sin(h)],
        sum = [pa[0] + pb[0], pa[1] + pb[1]],
        size = Math.hypot(sum[0], sum[1]);
      return { h, pa, pb, sum, size, dir: size > 0.01 ? [sum[0] / size, sum[1] / size] : [1, 0] };
    };
    const tell = () => {
      const { size } = sums(),
        goes =
          size > GRIP
            ? "more than friction can hold, so the box slides"
            : "not enough to beat friction, so the box stays";
      S.say(
        angle === 0
          ? `Both ropes pull the same way, so the pulls add: ${A} + ${b} = ${Math.round(size)} newtons (N). That is ${goes}. Friction holds up to ${GRIP} N.`
          : angle === 180
            ? `The ropes pull opposite ways, so the pulls take away: ${Math.round(size)} N is left. That is ${goes}. Friction holds up to ${GRIP} N.`
            : `At ${angle}° apart, ${A} N and ${b} N make ${Math.round(size)} N together, not ${A + b}. Nobody pulls the white arrow's way. That is ${goes}. Friction holds up to ${GRIP} N.`,
      );
    };
    const fresh = () => {
      moved = v = rest = 0;
      tell();
    };
    const step = (dt) => {
      const { size } = sums();
      if (moved > 2.4) {
        rest += dt;
        if (rest > 1) moved = v = rest = 0;
        return;
      }
      if (size > GRIP || v > 0) v = Math.max(0, v + ((size - GRIP * 0.85) / 20) * dt); // a 20 kg box
      moved += v * dt;
    };
    const draw = () => {
      const { h, pa, pb, sum, size, dir } = sums(),
        ox = dir[0] * moved,
        oz = dir[1] * moved,
        held = Math.min(size, moved > 0 ? GRIP * 0.85 : GRIP);
      rig.position.set(ox, 0, oz);
      kids.forEach((k, i) => {
        const side = i ? -1 : 1;
        k.position.set(3.1 * Math.cos(h), 0, side * 3.1 * Math.sin(h));
        k.rotation.y = -side * h;
        ropes[i].scale.x = 2.3;
        ropes[i].position.set(1.65 * Math.cos(h), 0.75, side * 1.65 * Math.sin(h));
        ropes[i].rotation.y = -side * h;
      });
      arrows[0].set(ox, 1.3, oz, pa[0] * N, 0, pa[1] * N);
      arrows[1].set(ox, 1.3, oz, pb[0] * N, 0, pb[1] * N);
      arrows[2].set(ox, 1.3, oz, sum[0] * N, 0, sum[1] * N);
      arrows[3].set(ox - dir[0] * 0.55, 0.12, oz - dir[1] * 0.55, -dir[0] * held * N, 0, -dir[1] * held * N);
      ghost.set(ox + pa[0] * N, 1.3, oz + pa[1] * N, pb[0] * N, 0, pb[1] * N);
      sumName.visible = size > 4;
      sumName.position.set(ox + sum[0] * N + 0.9, 1.2, oz + sum[1] * N);
      const side = (v, sign) => {
        const len = Math.hypot(v[0], v[1]) || 1;
        return [(-sign * v[1]) / len, (sign * v[0]) / len];
      };
      blueName.position.set(ox + pa[0] * N + side(pa, 1)[0] * 1.4, 1.2, oz + pa[1] * N + side(pa, 1)[1] * 0.8);
      orangeName.position.set(ox + pb[0] * N + side(pb, -1)[0] * 1.4, 1.2, oz + pb[1] * N + side(pb, -1)[1] * 0.8);
      copyName.position.set(ox + (pa[0] + pb[0] * 0.5) * N, 1.2, oz + (pa[1] + pb[1] * 0.5) * N);
      copyName.visible = angle > 0 && angle < 180 && b > 5;
      kidNames.forEach((n, i) => {
        const side = i ? -1 : 1;
        n.position.set(4.6 * Math.cos(h) + 1.6, 0.3, side * 3.6 * Math.sin(h) + side * 0.5);
      });
      boxName.position.set(ox + 1.3, 0.2, oz + 0.4);
      gripName.visible = held > 4;
      gripName.position.set(ox - dir[0] * (0.9 + held * N), 0.5, oz - dir[1] * (0.9 + held * N) + 0.5);
    };
    S.slider("Angle between the ropes", [0, 180, 60, 5], "°", (val) => {
      angle = val;
      if (started) fresh();
    });
    S.slider("Pull of the orange rope", [0, 100, 50, 5], " N", (val) => {
      b = val;
      if (started) fresh();
    });
    started = true;
    fresh();
    motClock(S, step, draw);
  },
};

/* ---------- Physics of sport ---------- */

// A kicked football: its path as points [metres along, metres up, seconds], from the ground until it lands. With air,
// the air slows it by KICK_AIR × speed² (a size-5 football of 430 g; spin is left out).
const KICK_AIR = 0.0133;
const kickPath = (speed, deg, air) => {
  const a = (deg * Math.PI) / 180,
    dt = 0.005,
    pts = [[0, 0, 0]];
  let [x, y, vx, vy, t] = [0, 0, speed * Math.cos(a), speed * Math.sin(a), 0];
  while (y >= 0 && pts.length < 4000) {
    const drag = air ? KICK_AIR * Math.hypot(vx, vy) : 0;
    const [wasX, wasY] = [vx, vy];
    vx -= drag * vx * dt;
    vy -= (MECH_G + drag * vy) * dt;
    x += ((wasX + vx) / 2) * dt; // the average of the speed before and after the step: exact when there is no air
    y += ((wasY + vy) / 2) * dt;
    t += dt;
    pts.push([x, y, t]);
  }
  // the last step went a little under the ground: bring it back to the moment of landing
  const [a1, b1] = [pts[pts.length - 2], pts[pts.length - 1]],
    part = a1[1] / (a1[1] - b1[1]);
  pts[pts.length - 1] = [a1[0] + (b1[0] - a1[0]) * part, 0, a1[2] + (b1[2] - a1[2]) * part];
  return pts;
};
SIMS["kick-lab"] = {
  title: "The best angle for a kick",
  run(S) {
    const { T, scene, camera } = S,
      M = 1 / 3, // drawn units for each metre
      X0 = -6.6,
      ball = new T.Mesh(new T.SphereGeometry(0.2, 20, 14), simMat(T, 0xffffff, 0.5)),
      aim = simArrow(S, 0xffd23f, 0.06),
      now = motTrail(S, 0xffffff, 900),
      olds = [0, 1, 2].map(() => ({
        line: motTrail(S, 0x9fb4d8, 900),
        pole: motBox(T, scene, [0.05, 1, 0.05], new T.MeshBasicMaterial({ color: 0xffd23f }), [0, -9, -0.6]),
        name: mechText(S, [0, -9, -0.6], 0.0115, 1),
      })),
      kicker = mo2Person(T, 0x2fa36b),
      ballName = S.label("Ball", [0, 0, 0], 0.9),
      pathName = S.label("Ball's path", [0, 0, 0], 0.9),
      flagName = S.label("Landing flag", [0, -9, 0], 0.9);
    let deg = 45,
      speed = 18,
      air = false,
      path = [],
      t = 0,
      flying = false,
      kicks = 0,
      started = false;
    motRoom(S, 0x3a6ea5, 0x3f7f4a);
    kicker.g.position.set(X0 - 0.45, 0, 0);
    kicker.g.scale.setScalar(0.62);
    scene.add(ball, kicker.g);
    for (let m = 10; m <= 40; m += 10) {
      motBox(T, scene, [0.05, 0.02, 2.4], new T.MeshBasicMaterial({ color: 0xffffff }), [X0 + m * M, 0.01, 0]);
      S.label(`${m} m`, [X0 + m * M, -0.4, 1.3], 0.9);
    }
    S.label("Kicker", [X0 - 0.45, 1.9, 0], 0.9);
    S.label("Kick direction", [X0 + 2.4, 1.3, 0.4], 0.9);
    S.label("Grass", [X0 + 0.4, -0.4, 1.3], 0.9);
    camera.position.set(-0.2, 1.6, 14);
    S.orbit.target.set(-0.2, 1.4, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 22;
    S.orbit.maxPolarAngle = Math.PI * 0.52;
    const last = () => path[path.length - 1],
      high = () => Math.max(...path.map((p) => p[1]));
    const landed = () => {
      flying = false;
      t = last()[2];
      const o = olds[kicks++ % 3],
        x = X0 + last()[0] * M,
        tall = 0.8 + (kicks % 3) * 0.45; // flags of different heights, so near ones can both be read
      o.line.clear();
      for (let i = 0; i < path.length; i += 8) o.line.add(X0 + path[i][0] * M, path[i][1] * M, -0.6);
      o.pole.scale.y = tall;
      o.pole.position.set(x, tall / 2, -0.6);
      o.name.sp.position.set(x, tall + 0.25, -0.6);
      o.name.set([`${deg}°: ${motNum(last()[0])} m`]);
      flagName.position.set(x, tall + 1, -0.6);
      S.say(
        air
          ? `With air, ${deg}°: lands ${motNum(last()[0])} m away, highest ${motNum(high())} m. Shorter than with no air. The best angle is a little below 45°. (Ball drawn big.)`
          : `No air, ${deg}°: lands ${motNum(last()[0])} m away, highest ${motNum(high())} m. Try 30° and 60°: same spot; 45° goes furthest. Then add air. (Ball drawn big.)`,
      );
    };
    const kick = () => {
      path = kickPath(speed, deg, air);
      now.clear();
      t = 0;
      flying = true;
      S.say(
        `Kick at ${deg}°, ${speed} m each second, ${air ? "through the air" : "with no air at all"}. Guess where the ball will land.`,
      );
      if (S.calm) landed();
    };
    const step = (dt) => {
      if (!flying) return;
      t += dt;
      if (t >= last()[2]) landed();
    };
    const draw = () => {
      const i = Math.min(path.length - 1, Math.round(t / 0.005)),
        a = (deg * Math.PI) / 180;
      ball.position.set(X0 + path[i][0] * M, path[i][1] * M + 0.2, 0);
      if (flying) now.add(ball.position.x, ball.position.y, 0);
      aim.set(X0, 0.2, 0.4, Math.cos(a) * (0.5 + speed * 0.07), Math.sin(a) * (0.5 + speed * 0.07), 0);
      ballName.position.set(ball.position.x, ball.position.y + 0.8, 0);
      const mid = path[Math.floor(path.length / 2)];
      pathName.position.set(X0 + mid[0] * M, Math.max(0.9, mid[1] * M - 0.9), 0);
      flagName.visible = kicks > 0;
    };
    const set = (fn) => (v) => {
      fn(v);
      if (started) kick();
    };
    S.slider(
      "Angle of the kick",
      [10, 80, 45, 5],
      "°",
      set((v) => (deg = v)),
    );
    S.slider(
      "Speed of the kick",
      [8, 20, 18, 1],
      " m/s",
      set((v) => (speed = v)),
    );
    S.buttons([["Kick again", kick]]);
    S.toggle(
      "Add the air",
      false,
      set((on) => (air = on)),
    );
    started = true;
    kick();
    motClock(S, step, draw);
  },
};

/* ---------- Fields ---------- */

SIMS["late-news"] = {
  title: "The late news: a change in a field takes time",
  run(S) {
    const { T, scene, camera } = S,
      X = -5.6, // where the charge sits
      SPOTS = [3, 1], // the two heights the charge can be moved between
      charge = new T.Mesh(new T.SphereGeometry(0.34, 24, 16), new T.MeshBasicMaterial({ color: 0xffd23f })),
      ripple = new T.Mesh(
        new T.RingGeometry(0.97, 1, 96),
        new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.8, side: T.DoubleSide }),
      ),
      watchers = [2.6, 5.2, 7.8, 10.4].map((d) => {
        const x = X + d,
          ball = new T.Mesh(new T.SphereGeometry(0.2, 20, 14), new T.MeshBasicMaterial({ color: 0x4aa8ff }));
        ball.position.set(x, 2, 0);
        scene.add(ball);
        return { x, arrow: simArrow(S, 0xff8a5a, 0.06), note: mechText(S, [x, 3.55, 0], 0.0125, 1) };
      }),
      rippleName = S.label("News ripple", [0, 0, 0], 0.9);
    let speed = 2.5,
      at = 0, // which of the two spots the charge is on now
      since = 99; // seconds since the charge was last moved
    motBox(T, scene, [30, 16, 0.2], new T.MeshBasicMaterial({ color: 0x141c30 }), [0, 2, -0.6]);
    scene.add(charge, ripple);
    S.label("Yellow charge", [X, 4.5, 0], 0.9);
    S.label("Blue watchers", [X + 6.5, 0.4, 0], 0.9);
    S.label("Orange = pull", [X + 6.5, 1.2, 0], 0.9);
    camera.position.set(-0.4, 1.3, 13);
    S.orbit.target.set(-0.4, 1.3, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    const move = () => {
      at = 1 - at;
      since = 0;
    };
    const draw = () => {
      const y = SPOTS[at],
        reach = since * speed; // how far the news of the move has travelled
      let told = 0;
      charge.position.set(X, y, 0);
      ripple.visible = since < 90 && reach < 14;
      ripple.position.set(X, y, -0.1);
      ripple.scale.setScalar(Math.max(reach, 0.01));
      for (const w of watchers) {
        const far = Math.hypot(w.x - X, 2 - y),
          knows = reach >= far,
          aim = knows ? y : SPOTS[1 - at], // until the news arrives, the pull still points to where the charge was
          len = Math.hypot(X - w.x, aim - 2);
        w.arrow.set(w.x, 2, 0.1, ((X - w.x) / len) * 0.95, ((aim - 2) / len) * 0.95, 0);
        w.note.set([since > 90 ? "" : knows ? `after ${motNum(far / speed)} s` : "old news"].filter(Boolean));
        told += knows ? 1 : 0;
      }
      const rx = X + reach * 0.87,
        ry = y + reach * 0.5;
      rippleName.visible = ripple.visible && reach > 0.8 && rx < 4.5 && ry < 6;
      rippleName.position.set(rx, ry, 0);
      S.say(
        since > 90
          ? "Each blue watcher feels the pull of the yellow charge (orange arrows). Move the charge and watch when each arrow turns."
          : told < 4
            ? `${told} of 4 watchers know. The far arrows still point to where the charge was: the news spreads as a ripple, near watchers first.`
            : "Now every arrow points to the new place: a change in a field takes time to arrive. (Slowed hugely: real news travels 3 lakh km a second; from the Sun, 8 min 20 s.)",
      );
    };
    S.slider("Speed of the news", [1, 5, 2.5, 0.5], "", (v) => (speed = v));
    S.buttons([["Move the charge", move]]);
    if (!S.calm) move();
    motClock(S, (dt) => (since += dt), draw);
  },
};
