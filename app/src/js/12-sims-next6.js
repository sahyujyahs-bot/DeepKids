/* 3D scenes about heat (what a thermometer shows, how long things take to meet the room, heat and temperature, what warms
   fast and slow, why steel feels cold, flasks, wet cloth) and about weight and mass (what the table pushes back, balance
   points, toppling, stacks, how the pull thins out, weighing the Earth). Lists: app/content/3d_sims/batch03.md and
   batch05.md. Engine and the way a scene is written: 12-sim-engine.js. Name tags and the view: life4Name and life4Lift
   (12-sims-life4.js); colours and flames: heatColor and heatFlame (12-sims-heat.js). The helpers `n6*` are shared by the
   scenes in this file. */

// where the view looks from and at, how near and far the child can go, then the picture lifted clear of the text panel;
// call it after the name tags are made (life4Lift sizes them)
const n6View = (S, [x, y, z], [tx, ty, tz], [near, far]) => {
  S.camera.position.set(x, y, z);
  S.orbit.target.set(tx, ty, tz);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
  life4Lift(S);
};
// clear glass
const n6Glass = (T, opacity = 0.28) =>
  new T.MeshStandardMaterial({ color: 0xcfe8ff, transparent: true, opacity, roughness: 0.1, depthWrite: false });
// the side of a steel tumbler or pot, see-through enough to show what is inside; `at` puts it in place
const n6Steel = (T, [top, bottom, height], [x, y]) =>
  new T.Mesh(
    new T.CylinderGeometry(top, bottom, height, 28, 1, true),
    simMat(T, 0xc9ccd4, 0.3, {
      metalness: 0.5,
      transparent: true,
      opacity: 0.4,
      side: T.DoubleSide,
      depthWrite: false,
    }),
  )
    .translateX(x)
    .translateY(y);
// the colour of water from cool (blue) to hot (orange), written into the colour `c`
const N6_WARM = [
  [0, 0x3f86e0],
  [0.35, 0x6fd2e6],
  [0.65, 0xffcf5a],
  [1, 0xff4a2e],
];
const n6Warm = (c, deg, lo, hi) => {
  const k = simSpan(deg, lo, hi),
    i = N6_WARM.findIndex((_, j) => k <= N6_WARM[j + 1][0]),
    [a, from] = N6_WARM[i],
    [b, to] = N6_WARM[i + 1];
  return c.set(from).lerp(new c.constructor(to), (k - a) / (b - a));
};
// a mesh with its own material, so that its colour can change
const n6Part = (T, geo, color, [x, y, z], extra) => {
  const m = new T.Mesh(geo, simMat(T, color, 0.55, extra));
  return simAt(m, x, y, z);
};
// small balls that jiggle in place: put(i, x, y, z, how far it wanders) sets where each one rests, show(n) draws the first n;
// when `calm` nothing moves by itself
const n6Jiggle = (S, count, radius, color) => {
  const { T } = S,
    balls = new T.InstancedMesh(new T.SphereGeometry(radius, 10, 8), simMat(T, 0xffffff, 0.45), count),
    home = new Float32Array(count * 3),
    wander = new Float32Array(count),
    m = new T.Matrix4(),
    tint = new T.Color();
  let shown = count;
  const draw = (time) => {
    for (let i = 0; i < shown; i++)
      balls.setMatrixAt(
        i,
        m.makeTranslation(
          home[i * 3] + wander[i] * Math.sin(time * (7 + (i % 5)) + i * 1.7),
          home[i * 3 + 1] + wander[i] * Math.sin(time * (8 + (i % 4)) + i * 2.3),
          home[i * 3 + 2] + wander[i] * Math.sin(time * (6 + (i % 3)) + i * 0.9),
        ),
      );
    balls.count = shown;
    balls.instanceMatrix.needsUpdate = true;
  };
  S.scene.add(balls);
  S.frame((dt, t) => S.calm || draw(t));
  return {
    balls,
    put(i, x, y, z, far) {
      home.set([x, y, z], i * 3);
      wander[i] = far;
    },
    colour: (i, c) => balls.setColorAt(i, tint.set(c)),
    show(n) {
      shown = n;
      if (balls.instanceColor) balls.instanceColor.needsUpdate = true;
      draw(0);
    },
  };
};

// ---------- a thermometer ----------
SIMS["thermo-tube"] = {
  title: "How a thermometer works",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(11),
      top = (deg) => 1.7 + (deg / 100) * 4.3, // height of the liquid's top for a temperature
      water = n6Part(T, new T.CylinderGeometry(2.1, 1.95, 2.5, 32), 0x4f9be0, [0, 1.35, 0], {
        transparent: true,
        opacity: 0.7,
      }),
      plate = n6Part(T, new T.BoxGeometry(5.4, 0.22, 5.4), 0x394a73, [0, -0.11, 0]),
      red = simMat(T, 0xe0322f, 0.4),
      column = new T.Mesh(new T.CylinderGeometry(0.09, 0.09, 1, 10), red),
      dots = n6Jiggle(S, 26, 0.075, 0xffd0d0),
      climb = life4Name(S, "", [-1.9, 3, 0.3]);
    scene.add(
      water,
      plate,
      column,
      n6Part(T, new T.CylinderGeometry(2.25, 2.05, 3.1, 32, 1, true), 0xcfe8ff, [0, 1.45, 0], {
        transparent: true,
        opacity: 0.22,
        side: T.DoubleSide,
        depthWrite: false,
      }),
      n6Part(T, new T.SphereGeometry(0.62, 24, 18), 0xe0322f, [0, 0.85, 0]),
      new T.Mesh(new T.CylinderGeometry(0.24, 0.24, 5.9, 16, 1, true), n6Glass(T, 0.3)).translateY(3.6),
    );
    // the dots of liquid sit in the bulb, and a few in the column
    const rest = Array.from({ length: 26 }, (_, i) => {
      const a = rnd() * 6.283,
        r = 0.4 * Math.sqrt(rnd());
      dots.colour(i, 0xffd0d0);
      return [Math.cos(a) * r, 0.85 + (rnd() - 0.5) * 0.7, Math.sin(a) * r];
    });
    for (let i = 0; i <= 10; i++) {
      scene.add(simShape(T, new T.BoxGeometry(i % 5 ? 0.25 : 0.45, 0.05, 0.05), 0xffffff, [0.5, top(i * 10), 0.1]));
    }
    life4Name(S, "Bulb", [-1.5, 0.85, 1.2]);
    life4Name(S, "Thin tube", [2.4, 3.6, 0.3]);
    life4Name(S, "Water", [1.4, 0.25, 1.9]);
    life4Name(S, "0", [1.15, top(0), 0.1], 0.5);
    life4Name(S, "100", [1.25, top(100), 0.1], 0.5);
    n6View(S, [0, 4.6, 14], [0, 3.1, 0], [8, 24]);
    const draw = (deg) => {
      const h = top(deg) - 0.85;
      column.scale.y = h;
      column.position.y = 0.85 + h / 2;
      water.material.color.lerpColors(new T.Color(0x4f9be0), new T.Color(0xff9a4a), deg / 100);
      plate.material.color.lerpColors(new T.Color(0x394a73), new T.Color(0xd9482b), deg / 100);
      climb.position.y = top(deg);
      climb.userData.set(`Liquid ${deg} °C`);
      rest.forEach((p, i) => dots.put(i, ...p, 0.02 + deg * 0.0017));
      dots.show(26);
      S.say(
        deg < 25
          ? "Cold water: the tiny bits of liquid jiggle slowly and huddle close, so the liquid sits low."
          : "Warmer water: the tiny bits jiggle harder and need more room. The liquid has nowhere to go but up the thin tube.",
      );
    };
    const slide = S.slider("Water", [0, 100, 45, 1], " °C", draw);
    S.buttons([
      ["Ice water", () => slide.set(2)],
      ["Hot water", () => slide.set(95)],
    ]);
  },
};

// ---------- hot and cold tumblers meet the room ----------
// a steel tumbler of water: gives { set(temperature) } that colours the water
const n6Tumbler = (S, x) => {
  const { T, scene } = S,
    water = n6Part(T, new T.CylinderGeometry(0.85, 0.75, 1.7, 28), 0xffffff, [x, 1.05, 0], {
      transparent: true,
      opacity: 0.95,
    });
  scene.add(
    water,
    n6Steel(T, [0.95, 0.82, 2.2], [x, 1.1]),
    n6Part(T, new T.CylinderGeometry(0.82, 0.82, 0.08, 28), 0xc9ccd4, [x, 0.04, 0], { metalness: 0.6 }),
  );
  return { set: (deg) => n6Warm(water.material.color, deg, 0, 80) };
};
const TUMBLER_HOT = 80,
  TUMBLER_COLD = 5;
SIMS["tumblers-room"] = {
  title: "Hot and cold tumblers meet the room",
  run(S) {
    const { T, scene } = S,
      hot = n6Tumbler(S, -3.2),
      cold = n6Tumbler(S, 3.2),
      GW = 10.4, // the graph's size in the scene, and the dots it is drawn in (a hundred to the unit)
      GH = 3.6,
      graph = simSheet(T, GW, GH, GW * 100, true),
      g = graph.g,
      L = 110,
      W = graph.W - L - 30,
      H = graph.H - 100,
      across = (min) => L + (min / 60) * W,
      up = (deg) => 20 + H - (deg / 90) * H,
      // where a place on the drawing is in the scene
      world = (x, y) => [(x - graph.W / 2) / 100, 5.1 + (graph.H / 2 - y) / 100, 0.1],
      hotTag = life4Name(S, "Hot water", [-3.2, -0.55, 0.9]),
      coldTag = life4Name(S, "Cold water", [3.2, -0.55, 0.9]),
      onHot = life4Name(S, "Hot", [0, 0, 0.1], 0.55),
      onCold = life4Name(S, "Cold", [0, 0, 0.1], 0.55),
      roomTag = life4Name(S, "Room", [0, 0, 0.1], 0.55);
    graph.mesh.position.set(0, 5.1, 0);
    scene.add(graph.mesh, simShape(T, new T.BoxGeometry(11.2, 0.12, 3), 0x2c3a5e, [0, -0.06, 0]));
    life4Name(S, "Minutes", [0, 3.2, 0.1], 0.5);
    let minutes = 20,
      room = 28;
    const temp = (start) => room + (start - room) * Math.exp(-minutes / 18),
      draw = () => {
        g.clearRect(0, 0, graph.W, graph.H);
        g.fillStyle = "rgba(8,14,32,.78)";
        g.fillRect(0, 0, graph.W, graph.H);
        g.font = "600 50px sans-serif";
        g.textBaseline = "middle";
        g.textAlign = "right";
        g.lineWidth = 2;
        for (let d = 0; d <= 80; d += 20) {
          g.strokeStyle = "rgba(255,255,255,.18)";
          g.beginPath();
          g.moveTo(L, up(d));
          g.lineTo(L + W, up(d));
          g.stroke();
          g.fillStyle = "#dfe7ff";
          g.fillText(String(d), L - 14, up(d));
        }
        g.textAlign = "center";
        g.textBaseline = "top";
        for (let m = 0; m <= 60; m += 20) g.fillText(String(m), across(m), 20 + H + 10);
        // the room, then the two curves, then where we are now
        g.setLineDash([24, 16]);
        g.strokeStyle = "#8fe39a";
        g.lineWidth = 7;
        g.beginPath();
        g.moveTo(L, up(room));
        g.lineTo(L + W, up(room));
        g.stroke();
        g.setLineDash([]);
        for (const [start, colour] of [
          [TUMBLER_HOT, "#ff7a45"],
          [TUMBLER_COLD, "#6cc0ff"],
        ]) {
          g.strokeStyle = colour;
          g.lineWidth = 10;
          g.beginPath();
          for (let m = 0; m <= 60; m += 2) {
            const y = up(room + (start - room) * Math.exp(-m / 18));
            m ? g.lineTo(across(m), y) : g.moveTo(across(m), y);
          }
          g.stroke();
          g.fillStyle = colour;
          g.beginPath();
          g.arc(across(minutes), up(temp(start)), 18, 0, 6.283);
          g.fill();
        }
        g.strokeStyle = "rgba(255,255,255,.5)";
        g.lineWidth = 3;
        g.beginPath();
        g.moveTo(across(minutes), 20);
        g.lineTo(across(minutes), 20 + H);
        g.stroke();
        graph.done();
        const h = Math.round(temp(TUMBLER_HOT)),
          c = Math.round(temp(TUMBLER_COLD)),
          early = minutes < 30; // later the two lines lie on the room's, so the names go to the right end
        hot.set(temp(TUMBLER_HOT));
        cold.set(temp(TUMBLER_COLD));
        hotTag.userData.set(`Hot water ${h} °C`);
        coldTag.userData.set(`Cold water ${c} °C`);
        onHot.position.set(...world(across(minutes) + (early ? 120 : -80), up(temp(TUMBLER_HOT)) - (early ? 0 : 60)));
        onCold.position.set(...world(across(minutes) + (early ? 120 : -80), up(temp(TUMBLER_COLD)) + (early ? 0 : 60)));
        roomTag.position.set(...world(graph.W + 140, up(room)));
        roomTag.userData.set(`Room ${room} °C`);
        S.say(
          h - c > 3
            ? "Heat moves from the warmer to the cooler. Both tumblers drift towards the room's warmth."
            : "They have met the room's warmth. Nothing is moving between them now, so the lines stay flat.",
        );
      };
    n6View(S, [0, 5.2, 15], [0, 3.4, 0], [8, 26]);
    S.slider("Minutes", [0, 60, 20, 1], "", (v) => ((minutes = v), draw()));
    S.slider("Room", [15, 40, 28, 1], " °C", (v) => ((room = v), draw()));
  },
};

// ---------- heat and temperature: a small hot cup and a big cooler pot ----------
const MIX_CUP = 8, // dots in the cup (a dot stands for a little water: the pot has this many for each cup of its size)
  MIX_CUP_TEMP = 80,
  MIX_POT_TEMP = 40;
SIMS["cup-and-pot"] = {
  title: "A hot cup and a big warm pot",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(23),
      spots = Array.from({ length: MIX_CUP * 9 }, () => [rnd(), rnd(), rnd()]),
      dots = n6Jiggle(S, MIX_CUP * 9, 0.09, 0xffffff),
      col = new T.Color(),
      cupWater = n6Part(T, new T.CylinderGeometry(0.8, 0.7, 1, 24), 0xffffff, [-3.6, 0.8, 0], {
        transparent: true,
        opacity: 0.8,
      }),
      potWater = n6Part(T, new T.CylinderGeometry(1, 1, 1, 32), 0xffffff, [1.1, 0.9, 0], {
        transparent: true,
        opacity: 0.8,
      }),
      potWall = n6Steel(T, [1, 1, 2], [1.1, 1]),
      bars = [0, 1].map((i) => n6Part(T, new T.BoxGeometry(1, 0.38, 0.38), 0xffa54a, [0, -0.55, 1.2])),
      tags = [
        life4Name(S, "", [-3.6, 2.45, 0.6]),
        life4Name(S, "", [1.1, 2.9, 0.6]),
        life4Name(S, "", [-3.6, -1.1, 1.2]),
        life4Name(S, "", [1.1, -1.1, 1.2]),
      ];
    let size = 5,
      pour = 0;
    scene.add(
      cupWater,
      potWater,
      potWall,
      ...bars,
      n6Steel(T, [0.88, 0.75, 1.9], [-3.6, 0.95]),
      simShape(T, new T.BoxGeometry(10.4, 0.12, 3.4), 0x2c3a5e, [-1.2, -0.06, 0.4]),
    );
    n6View(S, [0, 4.4, 11.4], [-1.3, 1.4, 0], [7, 22]);
    const draw = () => {
      const r = 0.55 * Math.sqrt(size) + 0.45, // the pot's width follows its size
        fromCup = Math.round(pour * MIX_CUP),
        potCount = MIX_CUP * size + fromCup,
        potTemp = (size * MIX_POT_TEMP + pour * MIX_CUP_TEMP) / (size + pour),
        cupTemp = MIX_CUP_TEMP,
        level = 1.1 + 0.07 * size + 0.1 * pour;
      potWall.scale.set(r, 1, r);
      potWater.scale.set(r * 0.94, level, r * 0.94);
      potWater.position.set(1.1, level / 2 + 0.05, 0);
      n6Warm(potWater.material.color, potTemp, 0, 90);
      cupWater.scale.y = 1.4 * (1 - pour) + 0.001;
      cupWater.position.y = 0.05 + (1.4 * (1 - pour)) / 2;
      cupWater.visible = pour < 0.99;
      n6Warm(cupWater.material.color, cupTemp, 0, 90);
      // the dots: the cup's own, then the pot's; the ones poured in join the pot
      let n = 0;
      const place = (i, x, y, w, h, temp) => {
        const [a, b, c] = spots[i % spots.length],
          ang = a * 6.283,
          rad = Math.sqrt(b) * (w - 0.12);
        dots.put(n, x + Math.cos(ang) * rad, y + c * (h - 0.2) + 0.1, Math.sin(ang) * rad, 0.02 + 0.0025 * temp);
        dots.colour(n++, n6Warm(col, temp, 0, 90));
      };
      for (let i = fromCup; i < MIX_CUP; i++) place(i, -3.6, 0.05, 0.62, 1.4, cupTemp);
      for (let i = 0; i < potCount; i++) place(i + MIX_CUP, 1.1, 0.05, r * 0.94, level, potTemp);
      // dots that were in the cup and now are in the pot
      dots.show(n);
      const potHeat = (size + pour) * 100,
        cupHeat = (1 - pour) * 100;
      bars[0].scale.x = Math.max(0.001, cupHeat / 130);
      bars[0].position.x = -3.6;
      bars[1].scale.x = potHeat / 130;
      bars[1].position.x = 1.1;
      bars[0].visible = pour < 0.99;
      tags[0].visible = pour < 0.99;
      tags[0].userData.set(`Cup ${cupTemp} °C`);
      tags[1].position.y = level + 0.9;
      tags[1].userData.set(`${pour > 0.99 ? "Mixed" : "Pot"} ${Math.round(potTemp)} °C`);
      tags[2].visible = pour < 0.99;
      tags[2].userData.set("Heat: a little");
      tags[3].userData.set("Heat: a lot");
      S.say(
        pour > 0.99
          ? "Mixed: the pot hardly warmed. The cup's hot water had little heat to give."
          : "The cup is hotter. The big pot holds more heat, because it has so much more water.",
      );
    };
    S.slider("Pot size", [2, 8, 5, 1], " cups", (v) => ((size = v), draw()));
    S.slider("Pour the cup in", [0, 100, 0, 5], "%", (v) => ((pour = v / 100), draw()));
  },
};

// ---------- the same heat in water, oil and sand ----------
// what a material warms by for each minute of flame: degrees per minute for 100 g at the middle flame (from how much heat
// each gram needs for one degree: water 4.2 joules, oil about 2, dry sand about 0.8)
const WARM_STUFF = [
  { name: "Water", colour: 0x4f9be0, perMinute: 5 },
  { name: "Oil", colour: 0xe6b422, perMinute: 10.5 },
  { name: "Sand", colour: 0xd9b27a, perMinute: 26 },
];
SIMS["same-flame-three"] = {
  title: "Same flame: water, oil and sand",
  run(S) {
    const { T, scene } = S,
      flames = [],
      tubes = [],
      tags = [],
      high = (deg) => 0.2 + ((deg - 25) / 170) * 4.4; // height of the liquid in a thermometer
    WARM_STUFF.forEach(({ name, colour }, i) => {
      const x = (i - 1) * 3.1,
        flame = heatFlame(T, x - 0.35, 0.12),
        tube = new T.Mesh(new T.CylinderGeometry(0.13, 0.13, 1, 10), simMat(T, 0xe0322f, 0.4));
      flames.push(flame);
      tubes.push(tube);
      scene.add(
        flame,
        tube,
        n6Part(T, new T.CylinderGeometry(0.88, 0.8, 1.2, 28), colour, [x - 0.35, 1.85, 0]),
        n6Steel(T, [0.95, 0.85, 1.5], [x - 0.35, 1.85]),
        new T.Mesh(new T.CylinderGeometry(0.2, 0.2, 4.6, 12, 1, true), n6Glass(T, 0.4))
          .translateX(x + 1.05)
          .translateY(2.3),
        simShape(T, new T.SphereGeometry(0.34, 14, 10), 0xe0322f, [x + 1.05, 0.1, 0]),
      );
      tags.push(life4Name(S, name, [x, -0.7, 1]));
    });
    scene.add(simShape(T, new T.BoxGeometry(10.5, 0.12, 2.6), 0x2c3a5e, [0, -0.06, 0]));
    n6View(S, [0, 5, 13.4], [0, 2.3, 0], [8, 22]);
    let minutes = 2,
      power = 1;
    const draw = () => {
      const temps = WARM_STUFF.map((m) => 28 + m.perMinute * power * minutes);
      temps.forEach((deg, i) => {
        const h = high(deg);
        tubes[i].scale.y = h;
        tubes[i].position.set((i - 1) * 3.1 + 1.05, 0.1 + h / 2, 0);
        tags[i].userData.set(`${WARM_STUFF[i].name} ${Math.round(deg)} °C`);
        tags[i].position.y = -0.7;
        flames[i].userData.size(0.35 + 0.65 * power, 0);
      });
      S.say(
        minutes < 0.2
          ? "All three start at room warmth. Switch on the flame and slide the minutes."
          : "Same flame, same 100 g each. Sand warms most, oil less, water least: water needs the most heat for each degree.",
      );
    };
    S.frame((dt, t) => S.calm || flames.forEach((f) => f.userData.size(0.35 + 0.65 * power, t)));
    S.slider("Minutes", [0, 4, 2, 0.1], "", (v) => ((minutes = v), draw()));
    S.slider("Flame", [0.5, 1.5, 1, 0.1], "×", (v) => ((power = v), draw()));
  },
};

// ---------- sea and sand through a day ----------
// hours from sunrise (0) to the next sunrise (24): the sun warms for 12 hours, then both cool. Sand warms and cools about six
// times as much as the same weight of sea (rounded numbers; real beaches vary)
const BEACH = { sand: [14, 17], sea: [2.5, 3.5] }, // [warms by day, cools by night]
  BEACH_START = 24;
SIMS["sea-and-sand"] = {
  title: "Sea and sand: day and night",
  run(S) {
    const { T, scene } = S,
      sand = n6Part(T, new T.BoxGeometry(3.6, 1.6, 3.2), 0xd9b27a, [-2.2, 0.8, 0]),
      sea = n6Part(T, new T.BoxGeometry(3.6, 1.6, 3.2), 0x3f86d8, [2.2, 0.8, 0], { transparent: true, opacity: 0.85 }),
      sun = new T.Mesh(new T.SphereGeometry(0.7, 20, 14), new T.MeshBasicMaterial({ color: 0xffd23f })),
      moon = new T.Mesh(new T.SphereGeometry(0.5, 20, 14), new T.MeshBasicMaterial({ color: 0xe8ecff })),
      tubes = [-2.2, 2.2].map((x) => {
        const tube = new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 1, 10), simMat(T, 0xe0322f, 0.4));
        scene.add(
          tube,
          new T.Mesh(new T.CylinderGeometry(0.2, 0.2, 3.8, 12, 1, true), n6Glass(T, 0.4))
            .translateX(x)
            .translateY(1.9)
            .translateZ(2),
          simShape(T, new T.SphereGeometry(0.34, 14, 10), 0xe0322f, [x, 0.1, 2]),
        );
        return tube;
      }),
      tags = [life4Name(S, "", [-2.2, 4.2, 2]), life4Name(S, "", [2.2, 4.2, 2])],
      hot = life4Name(S, "Sun shines", [0, 5.8, 0]);
    scene.add(sand, sea, sun, moon, simShape(T, new T.BoxGeometry(9.6, 0.1, 3.6), 0x2c3a5e, [0, -0.05, 0]));
    life4Name(S, "Sand", [-3.1, 0.8, 1.7]);
    life4Name(S, "Sea", [3.1, 0.8, 1.7]);
    n6View(S, [0, 5, 14], [0, 2.7, 0], [8, 24]);
    const draw = (hour) => {
      const day = hour <= 12,
        temps = [BEACH.sand, BEACH.sea].map(([up, down]) =>
          day ? BEACH_START + (up * hour) / 12 : BEACH_START + up - (down * (hour - 12)) / 12,
        );
      temps.forEach((deg, i) => {
        const h = 0.4 + ((deg - 18) / 20) * 3.3;
        tubes[i].scale.y = h;
        tubes[i].position.set(i ? 2.2 : -2.2, 0.1 + h / 2, 2);
        tags[i].position.y = 0.1 + h + 0.5;
        tags[i].userData.set(`${deg.toFixed(1)} °C`);
      });
      sand.material.color.set(0xd9b27a).lerp(new T.Color(0xe0553a), simSpan(temps[0], 24, 40) * 0.5);
      sun.position.set(-4.4 + (hour / 12) * 8.8, 4.9, -1);
      sun.visible = day;
      moon.position.set(-4.4 + ((hour - 12) / 12) * 8.8, 4.9, -1);
      moon.visible = !day;
      hot.userData.set(day ? "Sun shines" : "Night");
      hot.position.x = day ? sun.position.x : moon.position.x;
      hot.position.y = 5.8;
      S.say(
        day
          ? "The sun gives sand and sea the same heat. Sand warms a lot; the sea hardly warms. Rounded numbers."
          : "At night the sand cools fast and the sea slowly. By dawn the sea is the warmer one.",
      );
    };
    S.slider("Hour", [0, 24, 9, 0.5], "", draw);
  },
};

// ---------- why steel feels colder than wood ----------
// how quickly each stuff takes heat from skin (rounded numbers, the skin's own is about 1000), and its look
const TOUCH_STUFF = [
  { name: "Wood", take: 400, colour: 0xa8743c },
  { name: "Steel", take: 7500, colour: 0xb8bdc8 },
  { name: "Foam", take: 40, colour: 0xf3e6a0 },
];
const TOUCH_SKIN = 1000,
  TOUCH_SKIN_TEMP = 33;
SIMS["steel-or-wood"] = {
  title: "Why steel feels colder than wood",
  run(S) {
    const { T, scene } = S,
      skin = simMat(T, 0xc68642, 0.6),
      fingers = [],
      arrows = TOUCH_STUFF.map(() => simArrow(S, 0xff9a3c, 0.1)),
      feel = TOUCH_STUFF.map((m, i) => life4Name(S, "", [(i - 1) * 3.3, i === 1 ? 5.2 : 4.4, 0.4])),
      heat = TOUCH_STUFF.map((m, i) => life4Name(S, "Heat", [(i - 1) * 3.3 + 1.15, 3.2, 1.3], 0.5));
    let warmth = 20,
      mint = false;
    TOUCH_STUFF.forEach(({ name, colour }, i) => {
      const x = (i - 1) * 3.3,
        finger = new T.Mesh(new T.CapsuleGeometry(0.5, 1.5, 6, 16), skin);
      finger.position.set(x, 2.5, 0);
      fingers.push(finger);
      scene.add(
        finger,
        simShape(T, new T.BoxGeometry(2.6, 1.2, 2.2), colour, [x, 0.6, 0], { metalness: i === 1 ? 0.6 : 0 }),
      );
      life4Name(S, name, [x, 0.55, 1.25]);
    });
    scene.add(simShape(T, new T.BoxGeometry(10.8, 0.1, 3), 0x2c3a5e, [0, -0.05, 0]));
    n6View(S, [0, 5.4, 14], [0, 2.3, 0], [8, 24]);
    const draw = () => {
      let coldest = 99;
      TOUCH_STUFF.forEach(({ take }, i) => {
        const x = (i - 1) * 3.3,
          touch = (TOUCH_SKIN * TOUCH_SKIN_TEMP + take * warmth) / (TOUCH_SKIN + take), // where skin and block meet
          flow = ((take * TOUCH_SKIN) / (take + TOUCH_SKIN)) * (TOUCH_SKIN_TEMP - warmth), // how much heat moves, out of the skin if above 0
          tipped = mint && i === 2;
        coldest = Math.min(coldest, touch);
        arrows[i].set(x + 1.15, flow > 0 ? 2.6 : 1.5, 1.3, 0, Math.abs(flow) > 500 ? -flow / 9000 : 0, 0);
        heat[i].visible = Math.abs(flow) > 500;
        fingers[i].material = tipped ? simMat(T, 0x6fd68a, 0.6) : skin;
        feel[i].userData.set(tipped ? "Mint: cold!" : `Skin ${Math.round(touch)} °C`);
      });
      S.say(
        mint
          ? "Mint tricks the cold sensors in your skin. The foam finger feels cold, but no extra heat has left it."
          : Math.abs(warmth - TOUCH_SKIN_TEMP) < 2
            ? "The blocks are as warm as your skin, so no heat moves and nothing feels hot or cold."
            : warmth < TOUCH_SKIN_TEMP
              ? `All three blocks are ${warmth} °C. Steel takes heat from your finger fastest, so it feels coldest.`
              : `All three blocks are ${warmth} °C. Steel pushes heat into your finger fastest, so it feels hottest.`,
      );
    };
    S.slider("Blocks are", [5, 60, 20, 1], " °C", (v) => ((warmth = v), draw()));
    S.toggle("Mint on foam", false, (on) => ((mint = on), draw()));
  },
};

// ---------- the flask: three ways heat leaves, and what shuts each ----------
// how fast each way takes heat from the tea (rounded, for the picture), with the gap full of air or empty, the glass bare
// or silvered, the top open or stopped; the hours the tea takes to lose most of its extra warmth is about 6 divided by the total
const FLASK_WAYS = [
  { name: "Touching", at: 1.2, colour: 0xff9a3c, rate: (full, silver, plug) => (full ? 1 : 0.06) },
  { name: "Moving air", at: 2.5, colour: 0xffd23f, rate: (full) => (full ? 1.5 : 0) },
  { name: "Rays", at: 3.7, colour: 0xff5a5a, rate: (full, silver) => (silver ? 0.12 : 1.2) },
];
// a thin line from the name tags on the left to a part of the flask, at height y, ending at across x
const n6Point = (T, y, x) => simRod(T, [-3.2, y, 0.9], [x, y, 0.9], 0.03, simMat(T, 0xffffff, 0.5));
const FLASK_TOP = (plug) => (plug ? 0.25 : 3);
SIMS["flask-layers"] = {
  title: "Inside a flask",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(31),
      air = n6Jiggle(S, 36, 0.06, 0xbfe3ff),
      arrows = FLASK_WAYS.map((w) => simArrow(S, w.colour, 0.1)),
      topArrow = simArrow(S, 0xffffff, 0.1),
      tea = n6Part(T, new T.BoxGeometry(2.7, 3.5, 1.2), 0xffffff, [0, 2.15, 0], { transparent: true, opacity: 0.85 }),
      silver = [-1, 1].map((side) =>
        simShape(T, new T.BoxGeometry(0.05, 3.9, 1.4), 0xf1f4fa, [side * 1.5, 2.3, 0], { metalness: 0.9 }),
      ),
      plug = simShape(T, new T.BoxGeometry(2.9, 0.7, 1.3), 0xb98a52, [0, 4.55, 0]),
      ways = FLASK_WAYS.map((w) => life4Name(S, w.name, [0, w.at, 1])),
      topTag = life4Name(S, "Open top", [0, 6, 1]),
      gapTag = life4Name(S, "", [-4.3, 3.4, 1]),
      silverTag = life4Name(S, "Silver coat", [-4.3, 2.5, 1]),
      silverPoint = n6Point(T, 2.5, -1.5),
      teaTag = life4Name(S, "", [0, 2.2, 0.8]);
    for (const side of [-1, 1]) {
      // the steel case, the glass wall, and the gap between
      scene.add(
        simShape(T, new T.BoxGeometry(0.16, 4.8, 1.5), 0x9aa3b5, [side * 2.05, 2.5, 0], { metalness: 0.6 }),
        simShape(T, new T.BoxGeometry(0.12, 4, 1.3), 0xcfe8ff, [side * 1.42, 2.3, 0], {
          transparent: true,
          opacity: 0.5,
        }),
      );
    }
    scene.add(
      tea,
      plug,
      ...silver,
      simShape(T, new T.BoxGeometry(4.3, 0.3, 1.5), 0x9aa3b5, [0, 0.1, 0], { metalness: 0.6 }),
    );
    for (let i = 0; i < 36; i++) {
      const side = i < 18 ? -1 : 1;
      air.put(i, side * (1.62 + rnd() * 0.3), 0.5 + rnd() * 3.8, (rnd() - 0.5) * 1, 0.03);
      air.colour(i, 0xbfe3ff);
    }
    life4Name(S, "Steel case", [-4.3, 4.3, 1]);
    life4Name(S, "Glass", [-4.3, 1.6, 1]);
    scene.add(n6Point(T, 4.3, -2.05), n6Point(T, 3.4, -1.75), n6Point(T, 1.6, -1.42), silverPoint);
    n6View(S, [0, 4.6, 13.6], [1, 3.2, 0], [8, 24]);
    let vacuum = true,
      silvered = true,
      stopped = true,
      hours = 3;
    const draw = () => {
      const rates = FLASK_WAYS.map((w) => w.rate(!vacuum, silvered, stopped)),
        top = FLASK_TOP(stopped),
        total = rates.reduce((a, b) => a + b, 0) + top,
        deg = 28 + 52 * Math.exp((-hours * total) / 6);
      rates.forEach((r, i) => {
        const len = Math.min(2.1, r * 1.3);
        arrows[i].set(2.4, FLASK_WAYS[i].at, 0, len, 0, 0);
        ways[i].visible = len > 0.06;
        ways[i].position.x = 2.4 + len + 1.25;
      });
      topArrow.set(0, 5.1, 0, 0, Math.min(1.3, top * 0.45), 0);
      topTag.visible = !stopped;
      topTag.position.x = 1.7;
      topTag.position.y = 5.3 + Math.min(1.3, top * 0.45);
      plug.visible = stopped;
      silver.forEach((m) => (m.visible = silvered));
      silverTag.visible = silverPoint.visible = silvered;
      air.show(vacuum ? 0 : 36);
      gapTag.userData.set(vacuum ? "Gap: empty" : "Gap: air");
      n6Warm(tea.material.color, deg, 20, 80);
      teaTag.userData.set(`Tea ${Math.round(deg)} °C`);
      S.say(
        total < 0.6
          ? "All three ways are shut, so the tea stays hot for hours. Even the best flask lets a little heat out."
          : "Heat gets out through every way left open. Shut one, then the next, and watch the tea keep its warmth.",
      );
    };
    S.slider("Hours", [0, 8, 3, 0.5], " h", (v) => ((hours = v), draw()));
    S.toggle("Empty gap", true, (on) => ((vacuum = on), draw()));
    S.toggle("Silver", true, (on) => ((silvered = on), draw()));
    S.toggle("Stopper", true, (on) => ((stopped = on), draw()));
  },
};

// ---------- a wet cloth cools the bottle ----------
SIMS["wet-cloth"] = {
  title: "A wet cloth cools the bottle",
  run(S) {
    const { T, scene } = S,
      drops = new T.InstancedMesh(new T.SphereGeometry(0.07, 8, 6), simMat(T, 0xbfe3ff, 0.3), 30),
      m = new T.Matrix4(),
      rnd = simRandom(41),
      seeds = Array.from({ length: 30 }, () => [rnd() * 6.283, rnd(), rnd()]),
      wind = [0, 1, 2].map((i) => simArrow(S, 0xbfe3ff, 0.08)),
      water = [-2.4, 2.4].map((x) => {
        const w = n6Part(T, new T.CylinderGeometry(0.85, 0.85, 2.4, 28), 0xffffff, [x, 1.5, 0], {
          transparent: true,
          opacity: 0.9,
        });
        scene.add(
          w,
          new T.Mesh(new T.CylinderGeometry(0.9, 0.9, 2.8, 28, 1, true), n6Glass(T, 0.25))
            .translateX(x)
            .translateY(1.5),
          simShape(T, new T.CylinderGeometry(0.32, 0.5, 0.8, 20), 0xcfe8ff, [x, 3.3, 0], {
            transparent: true,
            opacity: 0.4,
          }),
          simShape(T, new T.CylinderGeometry(0.36, 0.36, 0.25, 20), 0xe05a3a, [x, 3.85, 0]),
        );
        return w;
      }),
      tags = [life4Name(S, "", [-2.4, -0.7, 1]), life4Name(S, "", [2.4, -0.7, 1])],
      cloth = n6Part(T, new T.CylinderGeometry(1.0, 1.0, 2.5, 28, 1, true), 0xd9c9a0, [2.4, 1.5, 0], {
        side: T.DoubleSide,
        transparent: true,
        opacity: 0.6,
      });
    scene.add(cloth, drops, simShape(T, new T.BoxGeometry(9.6, 0.1, 3), 0x2c3a5e, [0, -0.05, 0]));
    life4Name(S, "Wet cloth", [4.6, 2.2, 1]);
    life4Name(S, "Water bits leave", [2.4, 5.3, 1]);
    life4Name(S, "Wind", [-4.6, 5.2, 1]);
    n6View(S, [0, 4.6, 12.5], [0, 2.4, 0], [8, 24]);
    let minutes = 12,
      breeze = 0.5,
      shift = 0;
    // a water bit rises from the cloth and thins away; phase 0..1 is how far along its way it is
    const place = () => {
      seeds.forEach(([a, h, off], i) => {
        const k = (off + shift) % 1,
          r = 1.02 + k * 0.5;
        drops.setMatrixAt(
          i,
          m
            .makeTranslation(2.4 + Math.cos(a) * r, 0.6 + h * 1.9 + k * 1.3, Math.sin(a) * r)
            .scale({ x: 1 - k, y: 1 - k, z: 1 - k }),
        );
      });
      drops.instanceMatrix.needsUpdate = true;
    };
    const draw = () => {
      const tau = 18 / (0.4 + 1.6 * breeze),
        wet = 35 - 8 * (1 - Math.exp(-minutes / tau));
      water.forEach((w, i) => n6Warm(w.material.color, i ? wet : 35, 20, 40));
      tags[0].userData.set("Dry bottle 35 °C");
      tags[1].userData.set(`Wet bottle ${wet.toFixed(1)} °C`);
      wind.forEach((a, i) => a.set(-4.9, 1 + i * 1.3, 0.6, breeze * 1.8, 0, 0));
      drops.count = breeze < 0.03 ? 5 : 30;
      place();
      S.say(
        "The fastest bits of water leave the cloth and take heat with them, so the wet bottle cools. Wind helps more of them leave.",
      );
    };
    S.frame((dt) => {
      if (S.calm) return;
      shift = (shift + dt * (0.1 + breeze * 0.5)) % 1;
      place();
    });
    S.slider("Minutes", [0, 30, 12, 1], "", (v) => ((minutes = v), draw()));
    S.slider("Wind", [0, 100, 50, 5], "%", (v) => ((breeze = v / 100), draw()));
  },
};

// ---------- the push that holds a book up ----------
const BOOK_COLOURS = [0xd9483b, 0x3f86d8, 0xe0b23a, 0x4fae6a, 0x9a5fc4, 0xe07a3a];
SIMS["book-push"] = {
  title: "What holds the books up?",
  run(S) {
    const { T, scene } = S,
      PIVOT = -4.6,
      plank = new T.Group(),
      stack = new T.Group(),
      dough = n6Part(T, new T.BoxGeometry(2.4, 1.2, 1.6), 0xf0d9a0, [0, 0.6, 0]),
      weight = simArrow(S, 0xff5a5a, 0.1),
      push = simArrow(S, 0x4fe08a, 0.1),
      grip = simArrow(S, 0xffa13c, 0.1),
      pull = simArrow(S, 0x6cc0ff, 0.1),
      string = simRod(T, [0, 0, 0], [0, 1, 0], 0.03, simMat(T, 0xdfe7ff, 0.5)),
      names = {
        weight: life4Name(S, "Weight", [0, 0, 1.4]),
        push: life4Name(S, "Table's push", [0, 0, 1.4]),
        grip: life4Name(S, "Grip", [0, 0, 1.4]),
        pull: life4Name(S, "String pull", [0, 0, 1.4]),
      };
    BOOK_COLOURS.forEach((c, i) =>
      stack.add(simShape(T, new T.BoxGeometry(2.2, 0.34, 1.5), c, [0, 0.17 + i * 0.36, 0])),
    );
    plank.add(
      simShape(T, new T.BoxGeometry(10, 0.3, 2.6), 0xa8743c, [5, -0.15, 0]),
      simAt(dough, 5.2, 0, 0),
      simAt(stack, 5.2, 1.2, 0),
    );
    plank.position.set(PIVOT, 0, 0);
    scene.add(plank, string, simShape(T, new T.BoxGeometry(0.8, 0.6, 2.6), 0x6b4a26, [PIVOT - 0.3, -0.35, 0]));
    const doughTag = life4Name(S, "Dough", [PIVOT + 8.4, 0.5, 1.5]);
    life4Name(S, "Table", [PIVOT + 1.6, -0.75, 1.5]);
    n6View(S, [0, 4.6, 13], [0, 3, 0], [8, 24]);
    let books = 3,
      tilt = 0,
      lift = 0;
    const draw = () => {
      const a = (tilt * Math.PI) / 180,
        W = books, // one book weighs "1"
        F = lift * W * 0.9, // what the string takes, straight up
        N = (W - F) * Math.cos(a), // the table's push
        G = (W - F) * Math.sin(a), // the grip along the slope
        sc = 0.6, // how long an arrow is for one book's weight
        sq = Math.max(0.35, 1 - (0.6 * N) / 6), // how much the dough is squashed
        toWorld = (x, y) => [PIVOT + x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)],
        top = 1.2 * sq + books * 0.36,
        [cx, cy] = toWorld(5.2, 1.2 * sq + (books * 0.36) / 2);
      plank.rotation.z = a;
      dough.scale.y = sq;
      dough.position.y = 0.6 * sq;
      stack.position.y = 1.2 * sq;
      stack.children.forEach((b, i) => (b.visible = i < books));
      weight.set(cx - 1.7, cy, 1.1, 0, -W * sc, 0);
      push.set(...toWorld(6.9, 0.05), 1.1, -Math.sin(a) * N * sc, Math.cos(a) * N * sc, 0);
      grip.set(...toWorld(7.9, 0.35), 1.1, Math.cos(a) * G * sc, Math.sin(a) * G * sc, 0);
      const [tx, ty] = toWorld(5.2, top);
      pull.set(tx, ty, 1.1, 0, F * sc, 0);
      simLay(T, string, new T.Vector3(tx, ty + F * sc, 0.8), new T.Vector3(tx, 7.4, 0.8));
      string.visible = F > 0.05;
      names.weight.position.set(cx - 3, cy - (W * sc) / 2, 1.4);
      names.push.position.set(...toWorld(6.9, N * sc + 0.9), 1.4);
      names.grip.position.set(...toWorld(9.2 + G * sc, 1.1), 1.4);
      names.grip.visible = G * sc > 0.06;
      names.pull.position.set(tx - 2.4, ty + F * sc + 0.9, 1.4);
      names.pull.visible = F * sc > 0.06;
      doughTag.position.set(...toWorld(5.2, -0.85), 1.5);
      S.say(
        F > 0.05
          ? "The string takes some of the load, so the table pushes less and the dough squashes less."
          : tilt > 1
            ? "Tilted, the table pushes less: it holds only part of the weight, and grip stops the slide."
            : "The table pushes up as hard as the books push down. The squeezed dough shows it. More books, more push.",
      );
    };
    S.slider("Books", [1, 6, 3, 1], "", (v) => ((books = v), draw()));
    S.slider("Tilt", [0, 30, 0, 1], "°", (v) => ((tilt = v), draw()));
    S.slider("Lift with string", [0, 100, 0, 5], "%", (v) => ((lift = v / 100), draw()));
  },
};

// ---------- where does it balance? hang a card from a pin ----------
// flat cards (outlines as [across, up]) and places inside each, in a line the pin can be slid along
const HANG_CARDS = [
  {
    name: "Triangle",
    pts: [
      [-1.7, -1.2],
      [1.7, -1.2],
      [0, 1.9],
    ],
    path: [
      [-1.1, -0.9],
      [0, 1.2],
      [1.1, -0.9],
    ],
  },
  {
    name: "L shape",
    pts: [
      [-1.5, -1.5],
      [1.5, -1.5],
      [1.5, -0.4],
      [-0.4, -0.4],
      [-0.4, 1.5],
      [-1.5, 1.5],
    ],
    path: [
      [-1, 1.1],
      [-1, -1],
      [1.1, -1],
    ],
  },
  {
    name: "C shape",
    pts: [
      [1.5, 1.5],
      [-1.5, 1.5],
      [-1.5, -1.5],
      [1.5, -1.5],
      [1.5, -0.7],
      [-0.7, -0.7],
      [-0.7, 0.7],
      [1.5, 0.7],
    ],
    path: [
      [1, 1.1],
      [-1.1, 1.1],
      [-1.1, -1.1],
      [1, -1.1],
    ],
  },
];
const HANG_HOOK = [0, 5.2];
// is the point (x, y) inside the outline
const hangInside = (pts, x, y) =>
  pts.reduce((inside, [ax, ay], i) => {
    const [bx, by] = pts[(i + 1) % pts.length];
    return ay > y !== by > y && x < ((bx - ax) * (y - ay)) / (by - ay) + ax ? !inside : inside;
  }, false);
// the balance point of the flat card (the middle of its area)
const hangCentre = (pts) => {
  let a = 0,
    cx = 0,
    cy = 0;
  pts.forEach(([ax, ay], i) => {
    const [bx, by] = pts[(i + 1) % pts.length],
      k = ax * by - bx * ay;
    a += k;
    cx += (ax + bx) * k;
    cy += (ay + by) * k;
  });
  return [cx / (3 * a), cy / (3 * a)];
};
SIMS["hang-a-card"] = {
  title: "Where does it balance?",
  run(S) {
    const { T, scene } = S,
      card = new T.Group(),
      body = new T.Mesh(new T.BufferGeometry(), simMat(T, 0xd9b27a, 0.7)),
      middle = simShape(T, new T.SphereGeometry(0.2, 16, 12), 0xffd23f, [0, 0, 0.2]),
      lineMat = new T.MeshBasicMaterial({ color: 0xff6a1a }),
      kept = [0, 1, 2].map(() => new T.Mesh(new T.CylinderGeometry(0.05, 0.05, 1, 6), lineMat)),
      plumb = simShape(T, new T.CylinderGeometry(0.03, 0.03, HANG_HOOK[1] - 0.3, 6), 0xffffff, [
        HANG_HOOK[0],
        (HANG_HOOK[1] + 0.3) / 2,
        0.35,
      ]),
      names = {
        pin: life4Name(S, "Pin", [1.1, HANG_HOOK[1] + 0.5, 0.4]),
        plumb: life4Name(S, "Plumb line", [-1.9, 0.9, 0.4]),
        middle: life4Name(S, "Balance point", [0, 0, 0.4]),
        kept: life4Name(S, "Kept line", [0, 0, 0.4]),
      },
      sim = { which: 0, p: [0, 0], ang: 0, keptAt: [] };
    card.add(body, middle, ...kept);
    scene.add(
      card,
      plumb,
      simShape(T, new T.SphereGeometry(0.16, 14, 10), 0xffffff, [HANG_HOOK[0], HANG_HOOK[1], 0.35]),
      simShape(T, new T.SphereGeometry(0.22, 14, 10), 0xffffff, [0, 0.3, 0.35]),
    );
    n6View(S, [0, 3.6, 11.6], [0, 2.9, 0], [8, 22]);
    let showMiddle = false,
      along = 0, // where the pin is on the slider
      ready = false;
    const shape = () => HANG_CARDS[sim.which],
      centre = () => hangCentre(shape().pts),
      // the angle at which the card hangs when pinned at p: the balance point straight below
      rest = (p) => {
        const [cx, cy] = centre();
        return Math.hypot(cx - p[0], cy - p[1]) < 0.01 ? sim.ang : -Math.PI / 2 - Math.atan2(cy - p[1], cx - p[0]);
      },
      // a point of the card, where it is in the scene
      at = ([x, y], a = sim.ang) => [
        HANG_HOOK[0] + (x - sim.p[0]) * Math.cos(a) - (y - sim.p[1]) * Math.sin(a),
        HANG_HOOK[1] + (x - sim.p[0]) * Math.sin(a) + (y - sim.p[1]) * Math.cos(a),
      ],
      draw = () => {
        const [cx, cy] = centre(),
          [mx, my] = at([cx, cy]);
        card.rotation.z = sim.ang;
        [card.position.x, card.position.y] = at([0, 0]);
        // the pin and where the card hangs
        const showMid = showMiddle || sim.keptAt.length > 1;
        middle.position.set(cx, cy, 0.2);
        middle.visible = showMid;
        names.middle.visible = showMid;
        names.middle.position.set(mx + 1.7, my - 0.5, 0.4);
        kept.forEach((rod, i) => {
          const p = sim.keptAt[i],
            [dx, dy] = p ? [cx - p[0], cy - p[1]] : [0, 1],
            len = Math.hypot(dx, dy) || 1;
          rod.visible = !!p && len > 0.01;
          if (p)
            simLay(
              T,
              rod,
              new T.Vector3(p[0], p[1], 0.14),
              new T.Vector3(p[0] + (dx / len) * 3.6, p[1] + (dy / len) * 3.6, 0.14),
            );
        });
        const first = sim.keptAt[0];
        names.kept.visible = !!first;
        if (first) {
          const [kx, ky] = at([first[0], first[1]]);
          names.kept.position.set(kx - 1.7, ky + 0.2, 0.4);
        }
        const going = sim.keptAt.length;
        S.say(
          going < 2
            ? "The card hangs with its balance point straight under the pin. Keep a line, move the pin, keep another."
            : sim.which === 2
              ? "The lines cross at the balance point. In this shape it is out in the empty gap, not on the card!"
              : "The lines cross at the balance point. Put a finger right there and the card balances.",
        );
      },
      pinAt = (p) => {
        sim.p = p;
        sim.target = rest(p);
        if (S.calm) sim.ang = sim.target;
        draw();
      },
      onPath = (v) => {
        const path = shape().path,
          k = (v / 100) * (path.length - 1),
          i = Math.min(path.length - 2, Math.floor(k)),
          f = k - i;
        return [simMix(path[i][0], path[i + 1][0], f), simMix(path[i][1], path[i + 1][1], f)];
      },
      keep = () => {
        sim.keptAt = [...sim.keptAt.slice(-2), sim.p.slice()];
        draw();
      },
      choose = (n) => {
        sim.which = n;
        simReshape(
          body,
          new T.ExtrudeGeometry(new T.Shape(shape().pts.map(([x, y]) => new T.Vector2(x, y))), {
            depth: 0.2,
            bevelEnabled: false,
          }).translate(0, 0, -0.1),
        );
        // a first line is kept from the start of the path, then the pin goes to where the slider is
        sim.keptAt = [onPath(0)];
        sim.p = onPath(along);
        sim.ang = sim.target = rest(sim.p);
        draw();
      };
    S.slider("Move the pin", [0, 100, 40, 1], "", (v) => {
      along = v;
      if (ready) pinAt(onPath(v));
    });
    ready = true;
    choose(0);
    S.buttons(HANG_CARDS.map((c, i) => [c.name, () => choose(i)]));
    S.buttons([
      ["Keep line", keep],
      ["Clear lines", () => ((sim.keptAt = []), draw())],
    ]);
    S.toggle("Show balance point", false, (on) => ((showMiddle = on), draw()));
    // drag the pin to any place on the card
    const held = simDrag(S, {
      where: () => [card.position.x, card.position.y],
      reach: 3.2,
      move(x, y) {
        const dx = x - card.position.x,
          dy = y - card.position.y,
          p = [dx * Math.cos(sim.ang) + dy * Math.sin(sim.ang), -dx * Math.sin(sim.ang) + dy * Math.cos(sim.ang)];
        if (hangInside(shape().pts, p[0], p[1])) pinAt(p);
      },
    });
    let wasHeld = false;
    S.frame((dt) => {
      if (!S.calm) {
        let diff = sim.target - sim.ang;
        diff -= Math.round(diff / 6.2832) * 6.2832;
        sim.ang += diff * (1 - Math.exp(-dt * 7));
        draw();
      }
      if (wasHeld && !held()) keep();
      wasHeld = held();
    });
  },
};

// ---------- tip the box ----------
SIMS["tip-box"] = {
  title: "When does a box topple?",
  run(S) {
    const { T, scene } = S,
      PIVOT = 1.6,
      WIDE = 2,
      box = new T.Group(),
      body = n6Part(T, new T.BoxGeometry(WIDE, 1, 1.8), 0x3f86d8, [-1, 0.5, 0], { transparent: true, opacity: 0.75 }),
      lead = n6Part(T, new T.BoxGeometry(WIDE, 1, 1.8), 0x555d6e, [-1, 0.5, 0]),
      middle = simShape(T, new T.SphereGeometry(0.2, 16, 12), 0xffd23f, [-1, 1, 1]),
      plumb = new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 6), simMat(T, 0xffffff, 0.5)),
      land = simShape(T, new T.SphereGeometry(0.17, 12, 8), 0x4fe08a, [0, 0.1, 1]),
      names = {
        middle: life4Name(S, "Balance point", [0, 0, 1.3]),
        plumb: life4Name(S, "Plumb line", [0, 0, 1.3]),
        over: life4Name(S, "Toppled!", [-2.5, 1.2, 1.3]),
      };
    box.add(body, lead, middle);
    box.position.set(PIVOT, 0, 0);
    scene.add(
      box,
      plumb,
      land,
      simShape(T, new T.BoxGeometry(14, 0.1, 3), 0x2c3a5e, [-1.5, -0.05, 0]),
      simShape(T, new T.BoxGeometry(WIDE, 0.08, 1.8), 0x4fe08a, [PIVOT - WIDE / 2, 0.04, 0]),
    );
    life4Name(S, "Base", [PIVOT - WIDE / 2, -0.45, 1.4]);
    life4Name(S, "Corner", [PIVOT + 1.3, -0.45, 1.4]);
    n6View(S, [0, 3.4, 9.6], [0, 2.1, 0], [7, 22]);
    let tall = 2.4,
      heavy = 0,
      tilt = 20,
      goal = 0, // where the box is heading: the tilt, or flat on its side once it has toppled
      shown = 0;
    const draw = () => {
      const g = tall * (0.5 - 0.32 * heavy), // how high the balance point is
        crit = (Math.atan(WIDE / 2 / g) * 180) / Math.PI,
        falls = tilt > crit;
      goal = falls ? 90 : tilt;
      if (S.calm) shown = goal;
      const a = (shown * Math.PI) / 180,
        gx = PIVOT + (-WIDE / 2) * Math.cos(a) + g * Math.sin(a),
        gy = (WIDE / 2) * Math.sin(a) + g * Math.cos(a);
      body.scale.y = tall;
      body.position.y = tall / 2;
      lead.scale.y = 0.15 + 0.55 * heavy;
      lead.position.y = lead.scale.y / 2;
      lead.visible = heavy > 0.02;
      middle.position.y = g;
      box.rotation.z = -a;
      simLay(T, plumb, new T.Vector3(gx, gy, 1), new T.Vector3(gx, 0.05, 1));
      land.position.x = gx;
      land.material.color.set(gx > PIVOT ? 0xff5a5a : 0x4fe08a);
      names.middle.position.set(gx - 2.4, gy + 0.3, 1.3);
      names.plumb.position.set(gx + 1.9, 0.6, 1.3);
      names.plumb.visible = gy > 1 && shown < 60;
      names.over.visible = shown > 80;
      names.over.position.set(PIVOT + (gx > PIVOT ? 1 : -2.5), 2.3 + tall * 0.2, 1.3);
      S.say(
        falls
          ? `Past ${Math.round(crit)}° the balance point goes over the corner, and the box topples.`
          : `It rocks back while the balance point stays over the base. This box topples at about ${Math.round(crit)}°.`,
      );
    };
    S.frame((dt) => {
      if (S.calm || Math.abs(shown - goal) < 0.05) return;
      shown += (goal - shown) * (1 - Math.exp(-dt * (goal > 60 ? 4 : 14)));
      draw();
    });
    S.slider("Tilt", [0, 60, 20, 1], "°", (v) => ((tilt = v), draw()));
    S.slider("Tall", [1, 4, 2.4, 0.2], "", (v) => ((tall = v), draw()));
    S.slider("Weight at the bottom", [0, 100, 0, 5], "%", (v) => ((heavy = v / 100), draw()));
  },
};

// ---------- the spreading square ----------
const SPREAD_WALL = 5; // squares across a wall
SIMS["spreading-square"] = {
  title: "The spreading square",
  run(S) {
    const { T, scene } = S,
      CAN = [-6, 2.3],
      at = (d) => CAN[0] + 2 * d, // where the wall stands, d steps from the can
      wall = simSheet(T, SPREAD_WALL, SPREAD_WALL, 400, true),
      g = wall.g,
      edge = new T.LineSegments(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffd9a0 })),
      tags = {
        count: life4Name(S, "", [0, 0, 0.4]),
        thin: life4Name(S, "", [0, 0, 0.4]),
      };
    wall.mesh.rotation.y = Math.PI / 2;
    wall.mesh.position.y = CAN[1];
    scene.add(
      wall.mesh,
      edge,
      simShape(T, new T.CylinderGeometry(0.28, 0.28, 1.2, 14), 0xd9483b, [CAN[0] - 0.4, CAN[1], 0], {}).rotateZ(
        -Math.PI / 2,
      ),
    );
    life4Name(S, "Spray can", [CAN[0] - 1.4, CAN[1] - 1, 0.5]);
    n6View(S, [7, 3.4, 9.8], [-1.6, 2.6, 0], [7, 24]);
    const draw = (d) => {
      wall.mesh.position.x = at(d);
      g.clearRect(0, 0, wall.W, wall.H);
      g.fillStyle = "rgba(235,240,255,.9)";
      g.fillRect(0, 0, wall.W, wall.H);
      const cell = wall.W / SPREAD_WALL,
        lo = ((SPREAD_WALL - d) / 2) * cell;
      g.fillStyle = `rgba(230,70,40,${0.95 / (d * d)})`;
      g.fillRect(lo, lo, d * cell, d * cell);
      g.strokeStyle = "rgba(60,70,100,.55)";
      g.lineWidth = 2;
      for (let i = 0; i <= SPREAD_WALL; i++) {
        g.beginPath();
        g.moveTo(i * cell, 0);
        g.lineTo(i * cell, wall.H);
        g.moveTo(0, i * cell);
        g.lineTo(wall.W, i * cell);
        g.stroke();
      }
      wall.done();
      // the four edges of the spray, from the can to the corners of the patch
      const h = d / 2,
        tip = new T.Vector3(CAN[0], CAN[1], 0),
        pts = [];
      for (const [y, z] of [
        [-h, -h],
        [h, -h],
        [h, h],
        [-h, h],
      ])
        pts.push(tip, new T.Vector3(at(d), CAN[1] + y, z));
      edge.geometry.setFromPoints(pts);
      tags.count.position.set(at(d) + 0.2, CAN[1] + h + 0.8, 0);
      tags.count.userData.set(`Wall: ${d * d} ${d === 1 ? "square" : "squares"}`);
      tags.thin.position.set(at(d) + (d === 1 ? 2 : 0.9), CAN[1] - h - 0.9, 0);
      tags.thin.userData.set(d === 1 ? "Thick paint" : `Paint 1/${d * d} as thick`);
      S.say(
        d === 1
          ? "Close to the can, the paint covers one square, thick and strong."
          : `Wall ${d} times as far: the paint covers ${d * d} squares, each ${d * d} times thinner. A pull thins out like this too. This is a picture of it.`,
      );
    };
    S.slider("Wall distance", [1, 4, 2, 1], "", draw);
  },
};

// ---------- weighing the Earth ----------
SIMS["weigh-the-earth"] = {
  title: "Weighing the Earth",
  run(S) {
    const { T, scene } = S,
      twist = new T.Group(),
      rod = simShape(T, new T.CylinderGeometry(0.06, 0.06, 4, 8), 0xc9ccd4, [0, 0, 0]).rotateZ(Math.PI / 2),
      small = [-1, 1].map((side) => simShape(T, new T.SphereGeometry(0.35, 20, 14), 0x7d8794, [side * 2, 0, 0])),
      big = [-1, 1].map(() => simShape(T, new T.SphereGeometry(1, 28, 20), 0x4f5868, [0, 0, 0])),
      wire = simShape(T, new T.CylinderGeometry(0.025, 0.025, 3.6, 6), 0xffe9a0, [0, 1.8, 0]),
      names = {
        big: life4Name(S, "Big ball", [0, 0, 0]),
        small: life4Name(S, "Small ball", [0, 0, 0]),
      };
    twist.add(rod, ...small);
    twist.position.y = 0;
    scene.add(twist, wire, ...big, simShape(T, new T.BoxGeometry(11, 0.1, 9), 0x2c3a5e, [0, -1.4, 0]));
    life4Name(S, "Wire", [1.1, 2, 0]);
    life4Name(S, "Rod", [0, 0.6, 0.3]);
    life4Name(S, "Cavendish, 1798", [0, 4.4, 0]);
    n6View(S, [0, 8, 9.5], [0, 1.2, 0], [7, 20]);
    let side = 0.8,
      heft = 1;
    const draw = () => {
      const psi = side * 0.55, // where the big balls sit: how far round from the small ones
        r = 0.55 + 0.55 * heft, // the big ball's size grows with its weight
        turn = 0.3 * side * heft; // the twist, drawn big: the real one is far too small to see
      twist.rotation.y = turn;
      big.forEach((b, i) => {
        const dir = i ? -1 : 1;
        b.scale.setScalar(r);
        b.position.set(dir * Math.cos(-psi) * 3.5, 0, dir * Math.sin(-psi) * 3.5);
      });
      const [bx, , bz] = big[0].position.toArray();
      names.big.position.set(bx + 0.3, r + 0.7, bz + 0.5);
      names.small.position.set(-2 * Math.cos(turn) - 0.4, -0.75, 2 * Math.sin(turn) + 0.5);
      S.say(
        Math.abs(side) < 0.1
          ? "The big balls are in line with the rod, so their pull goes straight along it. Nothing twists."
          : "The big balls pull the small ones a tiny bit and twist the wire (drawn much bigger here). Michell's idea, Cavendish's test: it weighed the Earth.",
      );
    };
    S.slider("Big balls move", [-1, 1, 0.8, 0.1], "", (v) => ((side = v), draw()));
    S.slider("Big ball weight", [0.2, 1, 1, 0.1], "", (v) => ((heft = v), draw()));
  },
};

// ---------- the block stack that hangs over the edge ----------
const STACK_LONG = 2; // the length of a block
SIMS["block-stack"] = {
  title: "How far can a stack lean out?",
  run(S) {
    const { T, scene } = S,
      blocks = Array.from({ length: 8 }, (_, i) =>
        simShape(T, new T.BoxGeometry(STACK_LONG, 0.5, 1.4), BOOK_COLOURS[i % 6], [0, 0, 0]),
      ),
      middle = simShape(T, new T.SphereGeometry(0.2, 14, 10), 0xffd23f, [0, 0, 0.9]),
      line = new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 6), simMat(T, 0xffffff, 0.5)),
      names = {
        middle: life4Name(S, "Balance point", [0, 0, 1.2]),
        out: life4Name(S, "", [0, 0, 1.2]),
        falls: life4Name(S, "It falls!", [-1, 1, 1.2]),
      };
    scene.add(
      ...blocks,
      middle,
      line,
      simShape(T, new T.BoxGeometry(9, 1.2, 3), 0x8a5a2b, [-4.5, -0.6, 0]),
      simShape(T, new T.BoxGeometry(14, 0.1, 4), 0x2c3a5e, [-1, -3.5, 0]),
    );
    life4Name(S, "Table edge", [0.2, -1.6, 1.8]);
    n6View(S, [0, 3.4, 12.5], [-1.4, 1.5, 0], [7, 22]);
    let count = 4,
      push = 0.9,
      drop = 0;
    const spot = () => {
        // block k from the top sticks out past the one under it by a half, a quarter, a sixth ... of a block
        const out = (k) => {
          let sum = 0;
          for (let i = k; i <= count; i++) sum += 1 / (2 * i);
          return sum * push;
        };
        return blocks.map((b, i) => {
          const k = count - i; // 1 for the top block
          return i < count ? [out(k) * STACK_LONG - STACK_LONG / 2, 0.25 + i * 0.5] : null;
        });
      },
      draw = () => {
        const where = spot(),
          fall = drop > 0,
          over = where[count - 1][0] + STACK_LONG / 2; // how far the top block reaches past the edge
        let gx = 0;
        blocks.forEach((b, i) => {
          b.visible = i < count;
          if (!where[i]) return;
          gx += where[i][0] / count;
          b.position.set(
            where[i][0] + (fall ? (i + 1) * 0.5 * Math.min(drop, 1.5) : 0),
            where[i][1] - (fall ? 3 * simEase(drop, 0, 1.2) * (1 + i * 0.12) : 0),
            0,
          );
          b.rotation.z = fall ? -0.25 * (i + 2) * simEase(drop, 0, 1.5) : 0;
        });
        middle.position.set(gx, count * 0.25 + 0.25, 0.9);
        middle.visible = !fall;
        simLay(T, line, new T.Vector3(gx, count * 0.5 + 0.7, 0.9), new T.Vector3(gx, -0.9, 0.9));
        line.visible = !fall;
        names.middle.visible = !fall;
        names.middle.position.set(gx - 2.2, count * 0.5 + 1, 1.2);
        names.out.visible = !fall;
        names.out.position.set(over / 2 + 1.4, count * 0.5 + 0.9, 1.2);
        names.out.userData.set(`Out ${(over / STACK_LONG).toFixed(2)} blocks`);
        names.falls.visible = fall;
        S.say(
          fall
            ? "Pushed too far! The balance point of the pile went past the table edge, so it falls."
            : `The pile's balance point stays over the table. ${count === 1 ? "One block leans" : `${count} blocks lean`} out ${(over / STACK_LONG).toFixed(1)} block-lengths. More blocks add reach, but slowly.`,
        );
      };
    S.frame((dt) => {
      if (S.calm || !drop || drop > 2.4) return;
      drop += dt;
      draw();
    });
    S.slider("Blocks", [1, 8, 4, 1], "", (v) => ((count = v), draw()));
    S.slider("Push out", [0, 110, 90, 5], "%", (v) => {
      push = v / 100;
      drop = push > 1.0001 ? (S.calm ? 2.4 : 0.01) : 0;
      draw();
    });
  },
};
