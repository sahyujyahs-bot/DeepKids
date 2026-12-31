/* 3D scenes about climate and its change, ice ages, and landforms (lists: app/content/3d_sims/batch07.md and 10).
   Engine and the way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, life4Name
   (12-sims-life4.js), n18View and n18Dots (12-sims-next18.js), n16View (12-sims-next16.js), n17Globe and n17Face
   (12-sims-next17.js), n11Clock and n11Flat (12-sims-next11.js), n13Numbers (12-sims-next13.js), n24Chips and n24Rod
   (12-sims-next24.js). Everything here that is not a scene starts with n30. Most scenes are drawn flat, facing the
   child, in a space 10 wide and 5 tall. */

// a flat shape with some thickness, standing in the picture: its outline as [[x, y], …]
const n30Shape = (T, pts, deep) =>
  new T.ExtrudeGeometry(new T.Shape(pts.map(([x, y]) => new T.Vector2(x, y))), {
    depth: deep,
    bevelEnabled: false,
  }).translate(0, 0, -deep / 2);
// a flat shape that is drawn again when its outline changes: gives the mesh and set(outline)
const n30Slab = (S, color, deep, extra) => {
  const mesh = new S.T.Mesh(new S.T.BufferGeometry(), simMat(S.T, color, 0.9, extra));
  S.scene.add(mesh);
  return { mesh, set: (pts) => simReshape(mesh, n30Shape(S.T, pts, deep)) };
};
// a block, put in the scene
const n30Box = (S, size, color, at, extra) => {
  const box = simShape(S.T, new S.T.BoxGeometry(...size), color, at, extra);
  S.scene.add(box);
  return box;
};
// a ball, put in the scene
const n30Ball = (S, r, color, at, extra) => {
  const ball = simShape(S.T, new S.T.SphereGeometry(r, 24, 16), color, at, extra);
  S.scene.add(ball);
  return ball;
};
// a name tag of the size used in these scenes
const n30Tag = (S, text, at) => life4Name(S, text, at, 0.52);
// new words on a name tag, with the letters kept the same size (a tag is made for the words it starts with)
const n30Retag = (tag, text) => {
  tag.scale.multiplyScalar(Math.max(1, text.length / 12.5) / Math.max(1, tag.userData.text.length / 12.5));
  tag.userData.set(text);
};
// carbon dioxide in the air, in parts per million: from ice cores before 1958, then measured on Mauna Loa (yearly means)
const N30_CO2 = [
  [1750, 278],
  [1850, 285],
  [1900, 296],
  [1950, 311],
  [1958, 315],
  [1970, 326],
  [1980, 339],
  [1990, 354],
  [2000, 370],
  [2010, 390],
  [2020, 414],
  [2024, 425],
];
const n30Ppm = (year) => {
  const i = Math.max(
    1,
    N30_CO2.findIndex(([y]) => y >= Math.min(year, 2024)),
  );
  const [y0, p0] = N30_CO2[i - 1],
    [y1, p1] = N30_CO2[i];
  return simMix(p0, p1, simSpan(year, y0, y1));
};

/* ---------- climate and climate change ---------- */
const N30_PLACES = [
  [0, "Equator"],
  [10, "Kochi"],
  [19, "Mumbai"],
  [29, "Delhi"],
  [34, "Leh"],
  [51, "London"],
  [65, "Far north"],
];
SIMS["sun-by-latitude"] = {
  title: "One sunbeam, straight or slanting",
  run(S) {
    const { T, scene } = S,
      [R, W, TURN] = [1.75, 0.32, 1.0],
      mid = new T.Vector3(-1.5, -0.3, 0),
      toSun = new T.Vector3(Math.cos(TURN), 0, Math.sin(TURN)),
      across = new T.Vector3(-Math.sin(TURN), 0, Math.cos(TURN)),
      globe = n17Globe(T, R),
      beam = new T.Mesh(new T.BoxGeometry(W, W, 1), n11Flat(T, 0xffe066, 0.5)),
      patch = new T.Mesh(
        new T.PlaneGeometry(1, 1, 8, 8),
        new T.MeshBasicMaterial({ color: 0xff5a00, side: T.DoubleSide }),
      ),
      spot = patch.geometry.attributes.position,
      flat = patch.geometry.clone().attributes.position,
      beamTag = n30Tag(S, "Sunbeam", [0, 0, 0]),
      placeTag = n30Tag(S, "00°N Far north", [0, 0, 0]),
      spreadTag = n30Tag(S, "Covers 0.0 times the ground", [2.2, -1.5, 1]),
      heatTag = n30Tag(S, "Heat on each bit: 100%", [2.2, -2.15, 1]),
      p = new T.Vector3();
    globe.position.copy(mid);
    n17Face(T, globe, 78, [toSun.x, toSun.z]);
    beam.quaternion.setFromUnitVectors(new T.Vector3(0, 0, 1), toSun);
    beam.scale.z = 4.4;
    patch.frustumCulled = false;
    scene.add(globe, beam, patch);
    n30Tag(S, "Model: no tilt", [-3.9, -2.2, 1]);
    n18View(S);
    const draw = (lat) => {
      const up = R * Math.sin(lat * DEG),
        spread = 1 / Math.cos(lat * DEG),
        near = N30_PLACES.find(([at]) => Math.abs(at - lat) <= 2);
      // each corner of the beam's square goes straight on until it meets the globe
      for (let i = 0; i < spot.count; i++) {
        const u = flat.getX(i) * W,
          v = up + flat.getY(i) * W,
          along = Math.sqrt(Math.max(0, R * R - u * u - v * v));
        p.copy(toSun).multiplyScalar(along).addScaledVector(across, u);
        p.y = v;
        p.multiplyScalar(1.012).add(mid);
        spot.setXYZ(i, p.x, p.y, p.z);
      }
      spot.needsUpdate = true;
      p.copy(toSun)
        .multiplyScalar(R * Math.cos(lat * DEG))
        .add(mid);
      p.y += up;
      beam.position.copy(p).addScaledVector(toSun, 2.2);
      beamTag.position.copy(p).addScaledVector(toSun, 2.6);
      beamTag.position.y += 0.5;
      placeTag.position.set(p.x - 1.5, p.y + 0.55, p.z + 0.4);
      n30Retag(placeTag, `${lat}°N${near ? " " + near[1] : ""}`);
      n30Retag(spreadTag, `Covers ${spread.toFixed(1)} times the ground`);
      n30Retag(heatTag, `Heat on each bit: ${Math.round(100 / spread)}%`);
      S.say(
        lat < 3
          ? "At the Equator the sunbeam meets the ground straight on. A small orange patch gets all of its heat."
          : `At ${lat}° north the same beam meets the ground at a slant. It spreads over ${spread.toFixed(1)} times the ground, so each bit gets less heat.`,
      );
    };
    const lat = S.slider("Latitude", [0, 65, 29, 1], "° N", draw);
    S.buttons([
      ["Kochi", () => lat.set(10)],
      ["Delhi", () => lat.set(29)],
      ["Leh", () => lat.set(34)],
      ["Far north", () => lat.set(65)],
    ]);
  },
};

SIMS["rain-shadow-ghats"] = {
  title: "The wet side and the dry side",
  run(S) {
    const { T, scene } = S,
      SEA = -1.6,
      land = n30Slab(S, 0x6f8f4e, 2),
      rain = n18Dots(S, 0x7cc8ff, 0.05, 80),
      rnd = n13Numbers(7, 160),
      clouds = [-0.8, 2.7].map((x) => {
        const g = new T.Group();
        for (const [dx, dy, r] of [
          [0, 0, 0.5],
          [-0.55, -0.08, 0.38],
          [0.55, -0.05, 0.42],
          [0.2, 0.25, 0.36],
        ])
          g.add(simShape(T, new T.SphereGeometry(r, 16, 12), 0xf4f7fb, [dx, dy, 0]));
        g.position.x = x;
        scene.add(g);
        return g;
      }),
      wind = [0, 1, 2].map(() => simArrow(S, 0xffffff, 0.06)),
      hillTag = n30Tag(S, "Mountains", [0, 0, 0]),
      farTag = n30Tag(S, "Far side", [0, 0, 0]),
      wetTag = n30Tag(S, "Rain: 000 cm a year", [-1.2, -2.25, 1.1]),
      dryTag = n30Tag(S, "Rain: 000 cm a year", [2.9, -2.25, 1.1]);
    let high = 1200,
      wet = 100,
      clock = 0;
    n30Box(S, [3.4, 0.9, 2], 0x2f6fd0, [-3.7, SEA - 0.45, 0]);
    n30Tag(S, "Sea", [-4.2, SEA - 0.3, 1.1]);
    n30Tag(S, "Wet wind", [-3.7, SEA + 1.45, 0]);
    n18View(S);
    const top = () => SEA + 0.12 + (high / 1500) * 2.5,
      ground = (x) =>
        x < 0.3
          ? simMix(SEA + 0.1, top(), simEase(x, -2.2, 0.3))
          : simMix(top(), SEA + 0.1 + (top() - SEA - 0.1) * 0.35, simEase(x, 0.3, 2.4)),
      // typical rain in a year on each side, in centimetres
      rains = () => {
        const k = high / 1500;
        return [(wet / 100) * (200 + 400 * k), (wet / 100) * (200 - 135 * k)];
      };
    const shape = () => {
      land.set([
        ...Array.from({ length: 37 }, (_, i) => [-2.2 + i * 0.2, ground(-2.2 + i * 0.2)]),
        [5, -2.5],
        [-2.2, -2.5],
      ]);
      wind[0].set(-4.7, SEA + 0.9, 0, 1.9, 0, 0);
      wind[1].set(-2.4, SEA + 0.85, 0, 2.1, top() + 0.45 - SEA - 0.85, 0);
      wind[2].set(0.7, top() + 0.4, 0, 2.2, ground(2.9) + 0.7 - top() - 0.4, 0);
      n30Retag(hillTag, high < 200 ? "Flat land" : "Mountains");
      hillTag.position.set(0.5, (SEA + top()) / 2 - 0.25, 1.1);
      farTag.position.set(3.6, ground(3.6) + 0.42, 1.1);
    };
    const draw = () => {
      const [near, far] = rains(),
        roof = top() + 0.95;
      clouds.forEach((cloud, i) => {
        cloud.position.y = roof + 0.25;
        cloud.scale.setScalar(i ? (far / 600) * 1.6 : 0.45 + near / 750);
      });
      rain.put(
        Array.from({ length: 80 }, (_, i) => i).flatMap((i) => {
          const lee = i >= 40,
            x = lee ? 0.9 + rnd[i] * 3.8 : -1.9 + rnd[i] * 2.1;
          if ((i % 40) / 40 >= (lee ? far : near) / 600) return [];
          return [[x, roof - ((rnd[i + 80] + clock * 0.7) % 1) * (roof - ground(x)), rnd[i] - 0.5]];
        }),
      );
      n30Retag(wetTag, `Rain: ${Math.round(near / 10) * 10} cm a year`);
      n30Retag(dryTag, `Rain: ${Math.round(far / 10) * 10} cm a year`);
      n30Retag(farTag, high < 200 ? "Far side" : "Dry side");
      S.say(
        high < 200
          ? "Over flat land the wet wind blows straight across. Both sides get about the same rain."
          : "The mountains push the wet wind up. It cools and drops its rain on the sea side, so the far side stays dry: a rain shadow. The numbers are typical ones.",
      );
    };
    S.slider("Mountains", [0, 1500, high, 100], " m", (v) => ((high = v), shape(), draw()));
    S.slider("Wet in the wind", [30, 100, wet, 10], "%", (v) => ((wet = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      draw();
    });
  },
};

// the ways a carbon dioxide molecule sends a ray out again, turn after turn (degrees round from "to the right")
const N30_WAYS = [215, 80, 320, 175, 265, 10];
SIMS["gas-catches-heat"] = {
  title: "Which gas catches a heat ray?",
  run(S) {
    const { T } = S,
      [LX, RX, MY] = [-2.6, 2.4, 0.5],
      rays = n18Dots(S, 0xff5a4d, 0.06, 24),
      pair = [-0.42, 0.42].map((dx) => n30Ball(S, 0.45, 0x5b8def, [LX + dx, MY, 0])),
      carbon = n30Ball(S, 0.4, 0x8a8f98, [RX, MY, 0]),
      oxygens = [-1, 1].map((side) => n30Ball(S, 0.45, 0xe5484d, [RX + side, MY, 0])),
      bonds = [0, 1].map(() => n24Rod(S, 0xdfe6f0, 0.09)),
      leftTag = n30Tag(S, "Nitrogen", [LX - 1.3, MY + 0.8, 0.5]),
      rayTag = n30Tag(S, "Heat ray", [0, 0, 0.5]),
      stateTag = n30Tag(S, "Sent out: to space", [RX, MY - 1.05, 0.5]);
    let turn = 0,
      last = 0;
    S.scene.add(simRod(T, [LX - 0.42, MY, 0], [LX + 0.42, MY, 0], 0.09, simMat(T, 0xdfe6f0, 0.6)));
    n30Box(S, [10, 0.4, 1.6], 0x8a5a3c, [0, -2.3, 0]);
    n30Tag(S, "Warm ground", [0, -2.3, 0.9]);
    n30Tag(S, "Carbon dioxide", [RX, MY + 1.1, 0.5]);
    n30Tag(S, "Passes through", [LX - 1.2, MY - 0.8, 0.5]);
    n30Tag(S, "Model: not to scale", [1.2, 2.3, 0]);
    n18View(S);
    // a short wavy ray whose head is at [x, y] and which travels along the angle `way`
    const ray = (x, y, way) =>
      Array.from({ length: 12 }, (_, i) => {
        const back = i * 0.12,
          wave = 0.13 * Math.sin(back * 10);
        return [x - Math.cos(way) * back - Math.sin(way) * wave, y - Math.sin(way) * back + Math.cos(way) * wave, 0.2];
      });
    const draw = (t) => {
      if (t < last - 1) turn++;
      last = t;
      const way = N30_WAYS[turn % N30_WAYS.length] * DEG,
        shake = t > 12 && t < 28 ? Math.sin(((t - 12) / 16) * Math.PI) * Math.sin(t * 2.4) * 0.3 : 0,
        leftY = -1.9 + (t / 40) * 3.9,
        out = 0.7 + ((t - 28) / 12) * 2.4,
        where = Math.sin(way) < -0.3 ? "back down" : Math.sin(way) > 0.3 ? "to space" : "sideways";
      carbon.position.y = MY - shake;
      oxygens.forEach((o, i) => {
        o.position.y = MY + shake;
        bonds[i]([RX, MY - shake, 0], [o.position.x, MY + shake, 0]);
      });
      rays.put([
        ...ray(LX, leftY, Math.PI / 2),
        ...(t <= 12
          ? ray(RX, -1.9 + (t / 12) * 1.7, Math.PI / 2)
          : t >= 28
            ? ray(RX + Math.cos(way) * out, MY + Math.sin(way) * out, way)
            : []),
      ]);
      rayTag.position.set(LX + 1.3, leftY, 0.5);
      n30Retag(stateTag, t <= 12 ? "Ray coming" : t < 28 ? "Caught: shakes" : `Sent out: ${where}`);
      S.say(
        t <= 12
          ? "Heat rays (infrared light) leave the warm ground. Watch what each molecule of the air does."
          : t < 28
            ? "Carbon dioxide catches the ray and shakes. The two matching atoms of the other molecule cannot catch it, so their ray goes straight on."
            : `Carbon dioxide sends a ray out again, any way at all: this one goes ${where}. The gas makes no heat. It slows the heat leaving.`,
      );
    };
    const clock = n11Clock(S, "Time", [0, 40, 0, 1], "", 7, draw, 0.3);
    S.buttons([["Another ray", () => (turn++, clock.slider.set(0))]]);
    n24Chips(S, ["Nitrogen", "Oxygen"], 0, (i) => {
      pair.forEach((ball) => ball.material.color.set(i ? 0xe5484d : 0x5b8def));
      n30Retag(leftTag, i ? "Oxygen" : "Nitrogen");
    });
  },
};

// the four stores of carbon in the picture: name, middle [x, y], size [w, h], colour, dots at the start
const N30_STORES = [
  ["Air", [0, 1.7], [9.4, 1.2], 0x8fc7ff, 28],
  ["Plants and soil", [-3.3, -0.2], [2.9, 1.5], 0x4f9a52, 30],
  ["Sea", [3.3, -0.2], [2.9, 1.5], 0x2f6fd0, 30],
  ["Coal, oil, gas", [0, -1.95], [4.4, 1.0], 0x4a4e57, 45],
];
SIMS["carbon-stores"] = {
  title: "Buried carbon goes back to the air",
  run(S) {
    const dots = n18Dots(S, 0xffc233, 0.09, 180),
      burnArrow = simArrow(S, 0xff5a4d, 0.12),
      airTag = n30Tag(S, "Air: 000 ppm", [0, 2.05, 0.3]),
      burnTag = n30Tag(S, "Burning", [0, -0.35, 0.3]),
      yearTag = n30Tag(S, "Year 0000", [-3.7, -1.95, 0.3]);
    let year = 1750,
      burning = true;
    N30_STORES.forEach(([name, [x, y], [w, h], color], i) => {
      n30Box(S, [w, h, 0.1], color, [x, y, -0.1], { transparent: true, opacity: 0.55 });
      if (i) n30Tag(S, name, i === 3 ? [3.75, y, 0.3] : [x, y + 0.52, 0.3]);
    });
    // carbon goes in and out of the plants and the sea all the time
    for (const x of [-3.3, 3.3]) {
      n30Tag(S, "In and out", [x * 0.45, 0.83, 0.3]);
      simArrow(S, 0xffffff, 0.05).set(x - 0.45, 1.08, 0.2, 0, -0.5, 0);
      simArrow(S, 0xffffff, 0.05).set(x + 0.45, 0.58, 0.2, 0, 0.5, 0);
    }
    n18View(S);
    const draw = () => {
      const ppm = burning ? n30Ppm(year) : 278,
        up = Math.round((ppm - 278) / 10),
        toSea = Math.round(up * 0.63),
        counts = [28 + up, 30, 30 + toSea, 45 - up - toSea];
      dots.put(
        N30_STORES.flatMap(([, [x, y], [w, h]], i) => {
          const cols = Math.floor((w - 0.3) / 0.27);
          return Array.from({ length: counts[i] }, (_, k) => [
            x - w / 2 + 0.27 + (k % cols) * 0.27,
            y - h / 2 + 0.22 + Math.floor(k / cols) * 0.27,
            0.05,
          ]);
        }),
      );
      burnArrow.set(0, -1.4, 0.1, 0, burning && year > 1800 ? 2.45 : 0, 0);
      burnTag.visible = burning && year > 1800;
      n30Retag(airTag, `Air: ${Math.round(ppm)} ppm`);
      n30Retag(yearTag, `Year ${Math.round(year)}`);
      S.say(
        !burning
          ? "Without burning, the buried carbon stays down. Plants and sea beings took millions of years to bury it."
          : up < 1
            ? "Carbon goes in and out of plants and sea all the time, and the stores stay steady. Coal, oil and gas lie buried."
            : `By ${Math.round(year)}, burning has sent ${up + toSea} dots of buried carbon up. About half stays in the air (measured); the sea takes most of the rest (estimated).`,
      );
    };
    n11Clock(S, "Year", [1750, 2024, year, 1], "", 28, (v) => ((year = v), draw()), 2);
    S.toggle("Burning", true, (on) => ((burning = on), draw()));
  },
};

SIMS["air-count-1958"] = {
  title: "Counting carbon dioxide since 1958",
  run(S) {
    const { T, scene } = S,
      [BX, BY, BW, BH] = [-1.9, 0.25, 6, 4.2],
      board = simSheet(T, BW, BH, 600, true),
      { g, W, H } = board,
      grid = new Float32Array(30000),
      reds = n18Dots(S, 0xff4d4d, 0.1, 5),
      rnd = n13Numbers(31, 10),
      headTag = n30Tag(S, "0000: 000 ppm", [0, 0, 0.3]),
      fromTag = n30Tag(S, "0000", [BX - BW / 2 + 0.45, BY - BH / 2 - 0.3, 0.3]),
      toTag = n30Tag(S, "0000", [BX + BW / 2 - 0.45, BY - BH / 2 - 0.3, 0.3]),
      lowTag = n30Tag(S, "000 ppm", [BX - BW / 2 + 0.75, BY - BH / 2 + 0.3, 0.3]),
      highTag = n30Tag(S, "000 ppm", [BX - BW / 2 + 0.75, BY + BH / 2 - 0.3, 0.3]),
      countTag = n30Tag(S, "Carbon dioxide: 0", [3.25, -1.05, 0.3]);
    let year = 1958,
      close = false;
    for (let i = 0; i < 10000; i++)
      grid.set([3.25 + ((i % 100) - 49.5) * 0.027, 0.75 + (Math.floor(i / 100) - 49.5) * 0.027, 0], i * 3);
    const air = new T.Points(
      new T.BufferGeometry().setAttribute("position", new T.BufferAttribute(grid, 3)),
      new T.PointsMaterial({ color: 0x9fc4ff, size: 0.012 }),
    );
    board.mesh.position.set(BX, BY, 0);
    scene.add(board.mesh, air);
    n30Tag(S, "10,000 bits of air", [3.25, 2.35, 0.3]);
    n18View(S);
    // what the instruments read month by month: the yearly mean with the small wave of each year (high in May)
    const reading = (y) => n30Ppm(y) + 3 * Math.sin((y % 1) * 2 * Math.PI - 0.75);
    const draw = () => {
      const [y0, y1] = close ? [simClamp(year - 1, 1958, 2022), simClamp(year - 1, 1958, 2022) + 2] : [1958, 2024],
        mid = n30Ppm((y0 + y1) / 2),
        [p0, p1] = close ? [mid - 8, mid + 8] : [305, 435],
        px = (y) => 30 + ((y - y0) / (y1 - y0)) * (W - 60),
        py = (p) => H - 30 - ((p - p0) / (p1 - p0)) * (H - 60),
        now = reading(year),
        count = Math.round(now / 100);
      g.clearRect(0, 0, W, H);
      g.fillStyle = "rgba(10,16,34,.8)";
      g.fillRect(0, 0, W, H);
      g.strokeStyle = "rgba(255,255,255,.35)";
      g.lineWidth = 2;
      g.strokeRect(30, 30, W - 60, H - 60);
      g.strokeStyle = "#ffb347";
      g.lineWidth = 5;
      g.lineJoin = "round";
      g.beginPath();
      for (let y = y0; y <= Math.min(year, y1) + 0.001; y += (y1 - y0) / 400) g.lineTo(px(y), py(reading(y)));
      g.stroke();
      g.fillStyle = "#fff";
      g.beginPath();
      g.arc(px(Math.min(year, y1)), py(now), 9, 0, 7);
      g.fill();
      board.done();
      headTag.position.set(
        simClamp(BX - BW / 2 + (px(Math.min(year, y1)) / W) * BW, BX - 1.3, BX + 1.5),
        BY + BH / 2 - (py(now) / H) * BH + 0.45,
        0.3,
      );
      n30Retag(headTag, `${Math.floor(year)}: ${Math.round(now)} ppm`);
      n30Retag(fromTag, `${Math.round(y0)}`);
      n30Retag(toTag, `${Math.round(y1)}`);
      n30Retag(lowTag, `${Math.round(p0)} ppm`);
      n30Retag(highTag, `${Math.round(p1)} ppm`);
      reds.put(Array.from({ length: count }, (_, i) => [2.1 + rnd[i] * 2.3, -0.4 + rnd[i + 5] * 2.3, 0.1, 1]));
      n30Retag(countTag, `Carbon dioxide: ${count}`);
      S.say(
        close
          ? "Each northern summer, growing plants take in carbon dioxide and the line dips. Each winter it climbs back, a little higher than before."
          : `In ${Math.floor(year)}, the instruments on Mauna Loa counted ${Math.round(now)} bits of carbon dioxide in every million bits of air. Measured daily since 1958, the line keeps climbing.`,
      );
    };
    n11Clock(S, "Year", [1958, 2024, year, 0.25], "", 7, (v) => ((year = v), draw()), 2);
    S.toggle("Two years close up", false, (on) => ((close = on), draw()));
  },
};

SIMS["ice-stupa-cone"] = {
  title: "Flat ice or an ice stupa?",
  run(S) {
    const { T, scene } = S,
      [M, GROUND, X, ICE] = [0.2, -2, -1.7, 212], // M: scene units to a metre; ICE: cubic metres of ice
      ghost = new T.Mesh(
        new T.ConeGeometry(1, 1, 40),
        new T.MeshBasicMaterial({ color: 0xffffff, wireframe: true, transparent: true, opacity: 0.25 }),
      ),
      pile = new T.Mesh(new T.ConeGeometry(1, 1, 40), simMat(T, 0xdff3ff, 0.35)),
      stream = n30Box(S, [2.2, 0.06, 0.5], 0x4fa8ff, [2.3, GROUND + 0.03, 0.4]),
      leftTag = n30Tag(S, "Ice left: 100%", [0, 0, 0.5]),
      lastsTag = n30Tag(S, "Lasts 00 days", [2.3, 0.55, 0.5]),
      startTag = n30Tag(S, "Size at start", [0, 0, 0.5]),
      waterTag = n30Tag(S, "Meltwater", [2.7, GROUND + 0.4, 0.5]);
    let tall = 10,
      day = 0;
    scene.add(ghost, pile);
    n30Box(S, [10, 0.5, 2.4], 0x9a7b55, [0, GROUND - 0.25, 0]);
    n30Ball(S, 0.42, 0xffd54a, [3.9, 2.0, -0.5], { emissive: 0xffb300 });
    n30Tag(S, "Spring Sun", [3.9, 1.3, 0]);
    n30Tag(S, "Field", [4.0, GROUND + 0.75, 0.5]);
    for (let i = 0; i < 6; i++)
      scene.add(simShape(T, new T.ConeGeometry(0.1, 0.4, 8), 0x4f9a52, [3.4 + i * 0.26, GROUND + 0.2, 0.6]));
    n18View(S);
    const draw = () => {
      // a cone of the same ice, `tall` metres high: its radius, the skin it shows to the Sun, and how long it lasts
      const r = Math.sqrt((3 * ICE) / (Math.PI * tall)),
        skin = Math.PI * r * Math.hypot(r, tall),
        lasts = Math.round((3 * ICE) / (0.0547 * skin)),
        size = Math.max(0, 1 - day / lasts),
        left = Math.round(size ** 3 * 100);
      ghost.scale.set(r * M, tall * M, r * M);
      ghost.position.set(X, GROUND + (tall * M) / 2, 0);
      pile.scale.set(r * M * size, tall * M * size, r * M * size);
      pile.position.set(X, GROUND + (tall * M * size) / 2, 0);
      pile.visible = size > 0;
      stream.visible = waterTag.visible = size > 0 && day > 0;
      leftTag.position.set(X + r * M * size * 0.5 + 1.35, GROUND + tall * M * size * 0.4 + 0.3, 0.5);
      n30Retag(leftTag, `Ice left: ${left}%`);
      n30Retag(lastsTag, `Lasts ${lasts} days`);
      startTag.position.set(X, GROUND + tall * M + 0.35, 0.5);
      S.say(
        day < 3
          ? "In Ladakh, Chewang Norphel stored winter water as flat ice. Sonam Wangchuk's team piled it into a cone, the ice stupa. Same ice: which lasts longer?"
          : size > 0
            ? `${tall < 3 ? "Spread flat, the ice shows a lot of itself to the Sun" : "Piled up, the ice shows less of itself to the Sun"}. Day ${Math.round(day)}: ${left}% is left to water the fields at sowing time.`
            : `All melted by day ${lasts}. Glacier streams swell only in June, so ice that lasts into May helps the sowing.`,
      );
    };
    S.slider("Pile height", [1, 16, tall, 1], " m", (v) => ((tall = v), draw()));
    n11Clock(S, "Days of sun", [0, 90, day, 1], "", 9, (v) => ((day = v), draw()), 2);
  },
};

/* ---------- ice ages ---------- */
const N30_RAINS = [110, 130, 60, 100, 140, 45, 120]; // the rain of the tree's first seven years, in centimetres
SIMS["tree-ring-rain"] = {
  title: "A tree keeps a record of the rain",
  run(S) {
    const { T, scene } = S,
      [CX, CY, BASE, SIDE] = [-2.7, 0.1, -1.6, 3.6],
      board = simSheet(T, SIDE, SIDE, 512, true),
      { g, W } = board,
      rains = [...N30_RAINS, 90],
      bars = Array.from({ length: 12 }, (_, i) => n30Box(S, [0.24, 1, 0.24], 0x4fa8ff, [0.8 + i * 0.33, BASE, 0])),
      barkTag = n30Tag(S, "Bark", [0, 0, 0.3]),
      nowTag = n30Tag(S, "Year 00", [0, 0, 0.3]),
      wide = (rain) => 5 + rain * 0.1, // how wide a ring is, before the drawing is made to fill the board
      ring = (r, fill, edge, width) => {
        g.beginPath();
        g.arc(W / 2, W / 2, r, 0, 7);
        if (fill) (g.fillStyle = fill), g.fill();
        g.strokeStyle = edge;
        g.lineWidth = width;
        g.stroke();
      };
    board.mesh.position.set(CX, CY, 0);
    scene.add(board.mesh);
    n30Box(S, [4.3, 0.06, 0.4], 0x9aa7b8, [2.6, BASE - 0.03, 0]);
    n30Tag(S, "Red ring: dry year", [CX, 2.3, 0.3]);
    n30Tag(S, "Blue ring: wet year", [CX, -2.1, 0.3]);
    n30Tag(S, "Rain each year", [2.6, 1.8, 0.3]);
    n18View(S);
    const draw = () => {
      const edges = [],
        dry = rains.indexOf(Math.min(...rains)),
        wet = rains.indexOf(Math.max(...rains)),
        rain = rains.at(-1);
      // the drawing is made bigger while the tree is young, so that the rings can be told apart
      const zoom = Math.min(2.4, 235 / rains.reduce((r, cm) => r + wide(cm), 6));
      rains.reduce((r, cm) => (edges.push(r + wide(cm) * zoom), r + wide(cm) * zoom), 0);
      g.clearRect(0, 0, W, W);
      ring(edges.at(-1) + 6, "#5b3a22", "#3d2616", 3);
      for (let i = edges.length - 1; i >= 0; i--)
        ring(edges[i], i === edges.length - 1 ? "#ffd58a" : i % 2 ? "#e3c08a" : "#d6ae74", "#7a4f27", 2.5);
      [
        [dry, "#e5484d"],
        [wet, "#3b82f6"],
      ].forEach(([i, colour]) => ring(edges[i] - (wide(rains[i]) * zoom) / 2, "", colour, (wide(rains[i]) - 4) * zoom));
      board.done();
      bars.forEach((bar, i) => {
        const tall = ((rains[i] || 0) / 150) * 2.6;
        bar.visible = i < rains.length;
        bar.scale.y = tall || 1;
        bar.position.y = BASE + tall / 2;
        bar.material.color.set(i === rains.length - 1 ? 0xffb347 : i === dry ? 0xe5484d : 0x4fa8ff);
      });
      barkTag.position.set(
        CX + ((edges.at(-1) + 6) / W) * SIDE * 0.72 + 0.5,
        CY - ((edges.at(-1) + 6) / W) * SIDE * 0.72,
        0.3,
      );
      nowTag.position.set(0.8 + (rains.length - 1) * 0.33, BASE - 0.4, 0.3);
      n30Retag(nowTag, `Year ${rains.length}`);
      S.say(
        `Year ${rains.length}: with ${rain} cm of rain the tree adds a ${rain < 70 ? "thin" : rain > 110 ? "wide" : "middling"} ring. ${
          rains.length < 10
            ? "Count the rings from the middle to find any year."
            : "A ring also answers to heat and to the tree's age, so readers compare many trees."
        }`,
      );
    };
    const rainNow = S.slider(
      "Rain this year",
      [30, 150, 90, 10],
      " cm",
      (v) => ((rains[rains.length - 1] = v), draw()),
    );
    S.buttons([
      [
        "Next year",
        () => {
          if (rains.length < 12) rains.push(90);
          rainNow.set(90);
        },
      ],
    ]);
  },
};

// rough coasts of the south of India and of Sri Lanka as [longitude, latitude], and the shallow sea between them
const N30_INDIA = [
  [74.8, 12.6],
  [75.4, 11.5],
  [76.0, 10.5],
  [76.3, 9.6],
  [76.6, 8.9],
  [77.0, 8.3],
  [77.55, 8.08],
  [78.1, 8.4],
  [78.2, 8.9],
  [78.9, 9.2],
  [79.45, 9.15],
  [79.3, 9.3],
  [78.95, 9.6],
  [79.2, 10.3],
  [79.85, 10.3],
  [79.85, 11.0],
  [79.8, 11.9],
  [80.1, 12.6],
];
const N30_LANKA = [
  [79.75, 9.05],
  [79.95, 9.6],
  [80.0, 9.82],
  [80.25, 9.82],
  [80.9, 9.0],
  [81.2, 8.55],
  [81.7, 7.7],
  [81.85, 7.0],
  [81.65, 6.4],
  [81.1, 6.1],
  [80.55, 5.93],
  [80.2, 6.03],
  [79.85, 6.9],
  [79.8, 7.6],
  [79.7, 8.2],
  [79.95, 8.9],
  [79.75, 9.05],
];
const N30_PALK = [
  [79.85, 10.3],
  [80.3, 10.05],
  [80.25, 9.82],
  [80.0, 9.82],
  [79.95, 9.6],
  [79.75, 9.05],
  [79.45, 9.15],
  [79.3, 9.3],
  [78.95, 9.6],
  [79.2, 10.3],
];
// is the place inside the outline?
const n30Inside = (poly, x, y) =>
  poly.reduce((inside, [xi, yi], i) => {
    const [xj, yj] = poly.at(i - 1);
    return yi > y !== yj > y && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi ? !inside : inside;
  }, false);
// how far the place is from a coast line, in degrees
const n30Near = (line, x, y) =>
  line.slice(1).reduce((best, [bx, by], i) => {
    const [ax, ay] = line[i],
      k = simClamp(((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2));
    return Math.min(best, Math.hypot(x - ax - k * (bx - ax), y - ay - k * (by - ay)));
  }, 99);
// the height of the land or (minus) the depth of the sea at a place, in metres: a rough model, not a survey
const n30Height = (lon, lat) => {
  const coast = Math.min(n30Near(N30_INDIA, lon, lat), n30Near(N30_LANKA, lon, lat)),
    india = n30Inside(N30_INDIA, lon, lat);
  if (india || n30Inside(N30_LANKA, lon, lat)) {
    const hills = india
      ? Math.exp(-(((lon - 77.1) / 0.45) ** 2) - ((lat - 10.1) / 1.1) ** 2)
      : Math.exp(-(((lon - 80.75) / 0.4) ** 2) - ((lat - 7) / 0.45) ** 2);
    return 20 + Math.min(1, coast / 0.3) * (60 + 2200 * hills);
  }
  const shelf = coast < 0.35 ? 8 + (coast / 0.35) * 90 : Math.min(3500, 98 + (coast - 0.35) * 7000);
  return -(n30Inside(N30_PALK, lon, lat) ? Math.min(shelf, 3 + Math.min(1, coast / 0.25) * 10) : shelf);
};
// how high a height is drawn: the shallow depths are stretched most, so that 120 metres can be seen
const n30Drawn = (m) => (m >= 0 ? 0.03 + (m / 2500) ** 0.7 * 0.6 : -(1 - Math.exp(m / 150)) * 1.1);
SIMS["lower-the-sea"] = {
  title: "Lower the sea: India and Sri Lanka join",
  run(S) {
    const { T, scene } = S,
      SIDE = 9,
      at = (lon, lat, up) => [((lon - 78.8) / 7) * SIDE, up, (-(lat - 8.9) / 7) * SIDE],
      geo = new T.PlaneGeometry(SIDE, SIDE, 80, 80).rotateX(-Math.PI / 2),
      pos = geo.attributes.position,
      tint = new Float32Array(pos.count * 3),
      c = new T.Color(),
      water = new T.Mesh(
        new T.PlaneGeometry(SIDE, SIDE).rotateX(-Math.PI / 2),
        simMat(T, 0x2f6fd0, 0.3, { transparent: true, opacity: 0.86 }),
      ),
      gapTag = n30Tag(S, "Palk Strait", at(79.75, 9.85, 0.45)),
      seaTag = n30Tag(S, "Sea: 000 m lower", at(81.4, 11.5, 0.5));
    for (let i = 0; i < pos.count; i++) {
      const m = n30Height(78.8 + (pos.getX(i) / SIDE) * 7, 8.9 - (pos.getZ(i) / SIDE) * 7);
      pos.setY(i, n30Drawn(m));
      if (m >= 0) c.set(0x5fa052).lerp(new T.Color(0x8a7a4a), simClamp(m / 1800));
      else c.set(0xdcc790).lerp(new T.Color(0x34466e), simSpan(-m, 130, 1500));
      c.toArray(tint, i * 3);
    }
    geo.setAttribute("color", new T.BufferAttribute(tint, 3));
    geo.computeVertexNormals();
    scene.add(new T.Mesh(geo, simMat(T, 0xffffff, 0.95, { vertexColors: true })), water);
    n30Tag(S, "India", at(77.7, 10.4, 0.9));
    n30Tag(S, "Sri Lanka", at(80.8, 7.7, 0.9));
    n30Tag(S, "Rough model", at(81.4, 10.7, 0.5));
    n16View(S, [0, 10, 6.5], [0, 0, -0.5], [6, 22]);
    S.slider("Sea level", [-120, 0, 0, 5], " m", (sea) => {
      water.position.y = n30Drawn(sea) - 0.004;
      n30Retag(gapTag, sea <= -15 ? "Dry land" : "Palk Strait");
      n30Retag(seaTag, sea ? `Sea: ${-sea} m lower` : "Sea: as today");
      S.say(
        sea > -15
          ? "Today the Palk Strait between India and Sri Lanka is only about 10 metres deep. Lower the sea and watch the sandy bed. Depths are stretched."
          : sea > -100
            ? "The shallow strait has dried out. A bridge of dry land joins India and Sri Lanka, and grows wider as the sea falls."
            : "About 20,000 years ago, ice sheets held so much water that the sea stood about 120 metres lower. People and animals could walk across.",
      );
    });
  },
};

SIMS["snow-pile-years"] = {
  title: "When does a snow pile grow?",
  run(S) {
    const { T, scene } = S,
      [M, LEAN] = [0.06, Math.atan2(-1.2, 10)], // M: scene units to a metre of snow
      rnd = n13Numbers(23, 80),
      layers = Array.from({ length: 11 }, () => {
        const box = n30Box(S, [10.05, 1, 2], 0xffffff, [0, 0, 0]);
        box.rotation.z = LEAN;
        return box;
      }),
      flakes = n18Dots(S, 0xffffff, 0.045, 40),
      sun = n30Ball(S, 0.36, 0xffd54a, [4.3, 1.95, -0.5], { emissive: 0xffb300 }),
      seasonTag = n30Tag(S, "Winter: snow falls", [1.4, 2.35, 0.3]),
      pileTag = n30Tag(S, "Pile: 00 m", [0, 0, 1.1]),
      iceTag = n30Tag(S, "Old snow: now ice", [0, 0, 1.1]),
      yearTag = n30Tag(S, "Year 00", [-3.9, -2.25, 1.1]);
    let melt = 2,
      snow = 3,
      years = 2.3;
    scene.add(
      new T.Mesh(
        n30Shape(
          T,
          [
            [-5, -0.9],
            [5, -2.1],
            [5, -2.6],
            [-5, -2.6],
          ],
          2,
        ),
        simMat(T, 0x7a6a55, 0.9),
      ),
    );
    n30Tag(S, "Hillside", [2.8, -2.3, 1.1]);
    n18View(S);
    const draw = () => {
      const full = Math.min(10, Math.floor(years)),
        part = years - full,
        kept = Math.max(0, snow - melt),
        fresh = full >= 10 ? 0 : Math.max(0, part < 0.5 ? snow * part * 2 : snow - melt * (part - 0.5) * 2),
        winter = part < 0.5 && full < 10;
      let base = 0;
      layers.forEach((box, i) => {
        const thick = (i < full ? kept : i === full ? fresh : 0) * M;
        box.visible = thick > 0.004;
        box.scale.y = thick || 1;
        box.position.set(-Math.sin(LEAN) * (base + thick / 2), -1.5 + Math.cos(LEAN) * (base + thick / 2), 0);
        box.material.color.set(i === full ? 0xffffff : i % 2 ? 0xb9daf2 : 0xd3e9f9);
        base += thick;
      });
      flakes.put(
        winter
          ? Array.from({ length: 40 }, (_, i) => {
              const x = -4.8 + rnd[i] * 9.6,
                floor = -1.5 - 0.12 * x + base;
              return [x, 2.6 - ((rnd[i + 40] + part * 4) % 1) * (2.6 - floor), 0.3 * (rnd[i] - 0.5)];
            })
          : [],
      );
      sun.scale.setScalar(winter ? 0.7 : 1.35);
      n30Retag(seasonTag, winter ? "Winter: snow falls" : "Summer: Sun melts");
      pileTag.position.set(-2.6, -1.19 + base + 0.4, 1.1);
      n30Retag(pileTag, `Pile: ${Math.round(base / M)} m`);
      iceTag.visible = full >= 3 && kept * full * M > 0.5;
      iceTag.position.set(1.2, -1.64 + (kept * full * M) / 2, 1.1);
      n30Retag(yearTag, `Year ${Math.min(10, full + 1)}`);
      S.say(
        kept > 0
          ? `Each summer melts only ${melt} m of the ${snow} m of winter snow, so ${kept} m is left every year. The pile grows and presses into ice: an ice sheet begins this way.`
          : `Summer can melt all ${snow} m of the winter snow, so nothing lasts from one year to the next. No ice sheet can grow here.`,
      );
    };
    S.slider("Summer melt", [0, 5, melt, 0.5], " m", (v) => ((melt = v), draw()));
    S.slider("Winter snow", [1, 5, snow, 0.5], " m", (v) => ((snow = v), draw()));
    n11Clock(S, "Years", [0, 10, years, 0.05], "", 0.8, (v) => ((years = v), draw()), 2);
  },
};

// what a layer of the model core holds besides snow: [layer, colour, name tag, what it tells]
const N30_BANDS = [
  [7, 0x7d828c, "Grey: volcano ash", "Its grey band is ash from a far volcano, which gives the layer a date."],
  [12, 0xb9966a, "Brown: dust", "Its brown dust tells of a dry, windy time."],
  [18, 0xb9966a, "Brown: dust", "Its brown dust tells of a dry, windy time."],
];
SIMS["ice-core-read"] = {
  title: "Read an ice core",
  run(S) {
    const { T, scene } = S,
      [X, TOP, R, TIP] = [-3, 2.3, 0.5, 0.55],
      rnd = n13Numbers(19, 60),
      raw = Array.from({ length: 24 }, (_, i) => 0.93 ** i * (0.65 + 0.7 * rnd[i])),
      all = raw.reduce((a, b) => a + b),
      colour = (i) => N30_BANDS.find(([n]) => n === i + 1)?.[1] ?? (i % 2 ? 0xcfe4f5 : 0xeef8ff),
      mids = [],
      mark = new T.Mesh(new T.TorusGeometry(R + 0.1, 0.05, 10, 40).rotateX(Math.PI / 2), n11Flat(T, 0xffd54a)),
      slice = new T.Mesh(new T.CylinderGeometry(1.5, 1.5, 0.5, 48), simMat(T, 0xffffff, 0.4)),
      bubbles = n18Dots(S, 0xffffff, 0.07, 12),
      ageTag = n30Tag(S, "Snow of 00 years ago", [1.9, 2.25, 0.3]),
      sizeTag = n30Tag(S, "Squashed thin by weight", [1.9, 1.62, 0.3]),
      bandTag = n30Tag(S, "Grey: volcano ash", [1.9, 0.99, 0.3]);
    raw.reduce((y, thick, i) => {
      const h = (thick / all) * 4.6;
      scene.add(simShape(T, new T.CylinderGeometry(R, R, h, 28), colour(i), [X, y - h / 2, 0]));
      mids.push(y - h / 2);
      return y - h;
    }, TOP);
    slice.position.set(1.9, -0.7, 0);
    slice.rotation.x = TIP;
    scene.add(mark, slice);
    n30Tag(S, "Newest snow", [X + 1.6, TOP - 0.1, 0.3]);
    n30Tag(S, "Oldest", [X + 1.25, TOP - 4.5, 0.3]);
    n30Tag(S, "Bubbles: old air", [1.9, -1.95, 0.3]);
    n18View(S);
    S.slider("Layer", [1, 24, 7, 1], "", (n) => {
      const band = N30_BANDS.find(([at]) => at === n),
        deep = n > 15;
      mark.position.set(X, mids[n - 1], 0);
      slice.material.color.set(colour(n - 1));
      // the bubbles lie on the top of the slice, which is tipped towards the child; deep ones are squeezed small
      bubbles.put(
        Array.from({ length: 12 }, (_, i) => {
          const [u, w] = [(rnd[i + 24] - 0.5) * 2.1, (rnd[i + 36] - 0.5) * 2.1];
          return [
            1.9 + u,
            -0.7 + 0.27 * Math.cos(TIP) - w * Math.sin(TIP),
            0.27 * Math.sin(TIP) + w * Math.cos(TIP),
            deep ? 0.55 : 1,
          ];
        }),
      );
      n30Retag(ageTag, `Snow of ${n} year${n > 1 ? "s" : ""} ago`);
      n30Retag(sizeTag, deep ? "Squashed thin by weight" : rnd[n - 1] > 0.5 ? "Thick: much snow" : "Thin: little snow");
      n30Retag(bandTag, band ? band[2] : "White: clean snow");
      S.say(
        n < 4
          ? "Each layer is one year's snow, newest on top. This model has 24; real cores are up to 3 km long and hold 8 lakh years."
          : `Layer ${n} is the snow of ${n} years ago. ${band ? band[3] : deep ? "Deep layers are squashed thin by the ice above." : "Its bubbles hold air of that year, so the carbon dioxide of long ago can be measured."}`,
      );
    });
  },
};

// where the front of the glacier is along the valley, at a time from 1 to 100 (thousand years)
const n30IceFront = (t) =>
  t < 10 ? -5 : t < 40 ? simMix(-4.5, 2, (t - 10) / 30) : t < 62 ? 2 : simMix(2, -5, simSpan(t, 62, 92));
// the height of the valley's ground at a place and time: a V cut by the river, ground into a U where the ice passed, with
// the ridge of stones the ice dropped at its furthest reach
const n30Valley = (t, x, z) => {
  const a = Math.abs(x),
    u = simClamp((a - 0.7) / 1.9);
  return (
    -z * 0.07 +
    simMix(2.3 * Math.min(1, a / 3.2), 2.3 * u * u * (3 - 2 * u), simEase(t, 25, 60) * (1 - simSpan(z, 1.6, 2.6))) +
    0.4 * simEase(t, 40, 62) * Math.exp(-(((z - 2.1) / 0.3) ** 2)) * (1 - simClamp(a / 2.4))
  );
};
const n30IceTop = (t, z) =>
  z < n30IceFront(t) ? -z * 0.07 + 1.5 * Math.sqrt(simClamp((n30IceFront(t) - z) / 1.5)) : -9;
const N30_BOULDERS = [
  [-0.4, 0.6],
  [0.5, -0.9],
  [0.15, 1.6],
  [-0.3, -2.4],
];
SIMS["ice-carves-valley"] = {
  title: "Ice carves a valley",
  run(S) {
    const { T, scene } = S,
      land = new T.Mesh(new T.PlaneGeometry(8, 9, 40, 45).rotateX(-Math.PI / 2), simMat(T, 0x7f8f5a, 0.95)),
      ice = new T.Mesh(new T.PlaneGeometry(6.4, 9, 32, 45).rotateX(-Math.PI / 2), simMat(T, 0xdff1ff, 0.35)),
      river = n18Dots(S, 0x4fa8ff, 0.07, 46),
      rocks = n18Dots(S, 0x8a8f98, 0.17, 4),
      shapeTag = n30Tag(S, "V-shaped valley", [0, 3.3, -1.5]),
      iceTag = n30Tag(S, "Glacier", [0, 0, 0]),
      ridgeTag = n30Tag(S, "Moraine", [0, 0, 0]),
      rockTag = n30Tag(S, "Boulder from far", [0, 0, 0]),
      riverTag = n30Tag(S, "River", [0, 0, 0]);
    land.frustumCulled = ice.frustumCulled = false;
    scene.add(land, ice);
    n16View(S, [3.5, 7, 9], [0, 0.9, 0], [6, 24]);
    n11Clock(
      S,
      "Time",
      [1, 100, 1, 1],
      ",000 years",
      8,
      (t) => {
        const front = n30IceFront(t),
          covered = (x, z) => n30IceTop(t, z) > n30Valley(t, x, z),
          lay = (mesh, y) => {
            const p = mesh.geometry.attributes.position;
            for (let i = 0; i < p.count; i++) p.setY(i, y(p.getX(i), p.getZ(i)));
            p.needsUpdate = true;
            mesh.geometry.computeVertexNormals();
          };
        lay(land, (x, z) => n30Valley(t, x, z));
        lay(ice, (x, z) => (covered(x, z) ? n30IceTop(t, z) : n30Valley(t, x, z) - 0.06));
        river.put(
          Array.from({ length: 46 }, (_, i) => -4.5 + i * 0.2).flatMap((z) => {
            const x = 0.15 * Math.sin(z * 1.3);
            return covered(x, z) ? [] : [[x, n30Valley(t, x, z) + 0.04, z]];
          }),
        );
        // the ice carries boulders down the valley and leaves them where it melts
        rocks.put(
          N30_BOULDERS.flatMap(([x, z]) =>
            t >= 40 || front >= z ? [[x, Math.max(n30Valley(t, x, z), n30IceTop(t, z)) + 0.12, z]] : [],
          ),
        );
        n30Retag(shapeTag, t < 45 ? "V-shaped valley" : "U-shaped valley");
        iceTag.visible = front > -4.2;
        iceTag.position.set(0, n30IceTop(t, front - 1.2) + 0.55, front - 1.2);
        ridgeTag.visible = t > 52;
        ridgeTag.position.set(2.3, n30Valley(t, 2.3, 2.1) + 0.5, 2.1);
        rockTag.visible = t > 80;
        rockTag.position.set(-1.9, n30Valley(t, -0.4, 0.6) + 0.7, 0.6);
        riverTag.position.set(0, n30Valley(t, 0, 3.7) + 0.4, 3.7);
        S.say(
          t < 10
            ? "A river cuts a valley shaped like a V, narrow at the bottom."
            : t < 40
              ? "In a cold time the snow never melts. A glacier, a slow river of ice, creeps down the valley and drags rocks along."
              : t < 62
                ? "The ice and its rocks grind the floor and the walls. The valley becomes wide with a flat floor: a U shape."
                : t < 92
                  ? "The climate warms and the ice melts back. It leaves a ridge of stones, the moraine, and boulders from far up the valley."
                  : "The ice is gone, but the U shape, the moraine and the far-travelled boulders show a glacier was here. Many high Himalayan valleys look like this.",
        );
      },
      2,
    );
  },
};

/* ---------- landforms ---------- */
SIMS["deccan-lava-steps"] = {
  title: "Lava floods build the Deccan",
  run(S) {
    const { T, scene } = S,
      [BASE, THICK, LEFT] = [-1.9, 0.36, -4.7],
      sheets = Array.from({ length: 8 }, () => [
        n30Box(S, [1, THICK - 0.04, 2], 0x3b3f46, [0, 0, 0]),
        n30Box(S, [1, 0.04, 2], 0x9c4a3a, [0, 0, 0]),
      ]),
      soil = n30Box(S, [1, 1, 2], 0x1b1715, [0, 0, 0]),
      crack = n30Box(S, [0.16, 1, 0.3], 0xff7a1a, [-2.6, 0, 0.95]),
      river = n30Box(S, [1.3, 0.08, 2], 0x4fa8ff, [4.2, BASE + 0.04, 0]),
      cotton = new T.Group(),
      countTag = n30Tag(S, "Lava floods: 0", [3.1, 2.3, 0.3]),
      topTag = n30Tag(S, "Basalt rock", [0, 0, 1.1]),
      crackTag = n30Tag(S, "Old crack", [-2.6, BASE - 0.3, 1.2]),
      soilTag = n30Tag(S, "Black soil", [0, 0, 1.1]),
      cottonTag = n30Tag(S, "Cotton", [0, 0, 1.1]),
      stepsTag = n30Tag(S, "Steps", [0, 0, 1.1]),
      riverTag = n30Tag(S, "River", [4.2, BASE + 0.4, 1.1]);
    let floods = 3,
      worn = 0;
    for (let i = 0; i < 5; i++)
      cotton.add(
        simRod(T, [-3.9 + i * 0.95, 0, 0.5], [-3.9 + i * 0.95, 0.4, 0.5], 0.03, simMat(T, 0x4f9a52)),
        simShape(T, new T.SphereGeometry(0.11, 12, 8), 0xffffff, [-3.9 + i * 0.95, 0.45, 0.5]),
      );
    scene.add(cotton);
    n30Box(S, [10, 0.6, 2], 0x9a8468, [0, BASE - 0.3, 0]);
    n30Tag(S, "Old land", [2.6, BASE - 0.3, 1.1]);
    n18View(S);
    const draw = () => {
      const top = BASE + floods * THICK,
        edge = (i) => 4.7 - worn * (0.4 + i * 0.45),
        earth = 0.2 * worn;
      sheets.forEach(([rock, red], i) => {
        const w = edge(i) - LEFT;
        rock.visible = red.visible = i < floods;
        rock.scale.x = red.scale.x = w;
        rock.position.set(LEFT + w / 2, BASE + i * THICK + (THICK - 0.04) / 2, 0);
        red.position.set(LEFT + w / 2, BASE + (i + 1) * THICK - 0.02, 0);
        rock.material.color.set(i === floods - 1 && !worn ? 0xff7a1a : i % 2 ? 0x4a4e57 : 0x3b3f46);
      });
      soil.visible = soilTag.visible = worn > 0.1;
      soil.scale.set(edge(floods - 1) - LEFT, earth || 1, 1);
      soil.position.set((LEFT + edge(floods - 1)) / 2, top + earth / 2, 0);
      crack.scale.y = top - BASE + 0.6;
      crack.position.y = (top + BASE - 0.6) / 2;
      crack.material.color.set(worn ? 0x7a4a3a : 0xff7a1a);
      n30Retag(crackTag, worn ? "Old crack" : "Crack");
      river.visible = riverTag.visible = worn > 0.15;
      cotton.visible = cottonTag.visible = worn > 0.55;
      cotton.position.y = top + earth;
      n30Retag(countTag, `Lava floods: ${floods}`);
      n30Retag(topTag, worn ? "Basalt rock" : "Fresh lava");
      topTag.position.set(-0.6, top - THICK / 2, 1.1);
      soilTag.position.set(-3.4, top + earth + 0.95, 1.1);
      cottonTag.position.set(-0.6, top + earth + 0.95, 1.1);
      stepsTag.visible = worn > 0.3 && floods > 1;
      stepsTag.position.set(edge(floods / 2) + 0.75, BASE + (floods * THICK) / 2 + 0.45, 1.1);
      S.say(
        worn
          ? "Rain and rivers wear the edges back into giant steps. The top basalt crumbles into black soil that holds water well, good for cotton."
          : `Runny lava pours from long cracks and spreads flat, flood upon flood: ${floods} in this model. About 66 million years ago, hundreds of such floods built the Deccan.`,
      );
    };
    S.slider("Lava floods", [1, 8, floods, 1], "", (v) => ((floods = v), draw()));
    S.slider("Rain and rivers", [0, 66, 0, 2], " million yrs", (v) => ((worn = v / 66), draw()));
  },
};

SIMS["tray-river-delta"] = {
  title: "A river in a tray builds a delta",
  run(S) {
    const { T, scene } = S,
      [PX, PY, LONG] = [1, -1.3, 5.2],
      rnd = n13Numbers(41, 80),
      soil = n30Slab(S, 0x8a5a3c, 2),
      gully = n30Slab(S, 0x4f331f, 2.04),
      delta = n30Slab(S, 0xb98a5a, 2.02),
      pond = n30Box(S, [3.8, 0.9, 2], 0x4fa8ff, [2.9, -1.95, 0], { transparent: true, opacity: 0.6 }),
      drops = n18Dots(S, 0x7cc8ff, 0.05, 20),
      silt = n18Dots(S, 0xe3b27a, 0.055, 24),
      grass = Array.from({ length: 12 }, () => simShape(T, new T.ConeGeometry(0.09, 0.34, 8), 0x4f9a52, [0, 0, 0])),
      rainTag = n30Tag(S, "Rain", [0, 0, 0.3]),
      soilTag = n30Tag(S, "Grass holds soil", [0, 0, 1.1]),
      gullyTag = n30Tag(S, "Gully", [0, 0, 1.1]),
      deltaTag = n30Tag(S, "Delta", [0, 0, 1.1]),
      scoreTag = n30Tag(S, "Soil moved: 00 of 10", [2.6, 0.7, 0.3]),
      clear = new T.Color(0x4fa8ff),
      muddy = new T.Color(0x9a7b55);
    let lean = 15,
      rain = 5,
      cover = false,
      clock = 0;
    scene.add(...grass);
    n30Tag(S, "Still water", [3.6, -2.0, 1.1]);
    n18View(S);
    const draw = () => {
      const [dx, dy] = [Math.cos(lean * DEG), -Math.sin(lean * DEG)], // the way down the slope
        [hx, hy] = [PX - dx * LONG, PY - dy * LONG],
        on = (s, up = 0) => [hx + dx * LONG * s - dy * up, hy + dy * LONG * s + dx * up],
        carried = simClamp((rain / 10) * (-dy / 0.5) * (cover ? 0.15 : 1)),
        reach = 0.25 + 2.3 * carried,
        cut = 0.05 + 0.4 * carried;
      soil.set([
        [hx, hy],
        [PX, PY],
        [PX, -2.4],
        [hx, -2.4],
      ]);
      gully.set([on(0.12), on(1), on(1, -cut), on(0.12, -cut * 0.3)]);
      delta.set([
        [PX, PY - 0.02],
        [PX + reach, -1.5],
        [PX + reach * 1.5, -2.38],
        [PX, -2.38],
      ]);
      pond.material.color.copy(clear).lerp(muddy, carried * 0.7);
      grass.forEach((tuft, i) => {
        tuft.visible = cover;
        tuft.position.set(...on(0.06 + i * 0.08, 0.15), i % 2 ? 0.55 : -0.3);
        tuft.rotation.z = -lean * DEG;
      });
      drops.put(
        Array.from({ length: rain * 2 }, (_, i) => {
          const [x, y] = on(0.03 + rnd[i] * 0.5),
            roof = Math.min(2.45, y + 1.5);
          return [x, roof - ((rnd[i + 20] + clock * 0.9) % 1) * (roof - y), 0.6 * (rnd[i] - 0.5)];
        }),
      );
      silt.put(
        Array.from({ length: Math.round(carried * 24) }, (_, i) => [
          ...on((rnd[i + 40] + clock * (0.1 - dy * 0.6)) % 1, 0.07),
          1.08,
        ]),
      );
      rainTag.position.set(hx + 1.3, Math.min(2.35, hy + 1.75), 0.3);
      n30Retag(soilTag, cover ? "Grass holds soil" : "Bare soil");
      soilTag.position.set(on(0.45)[0] - 0.4, Math.max(-2.2, on(0.45)[1] - 0.95), 1.1);
      gullyTag.position.set(...on(0.7, 0.42), 1.1);
      deltaTag.position.set(PX + reach * 0.6 + 0.3, -1.12, 1.1);
      n30Retag(scoreTag, `Soil moved: ${Math.round(carried * 10)} of 10`);
      S.say(
        cover
          ? "Grass slows the water and its roots hold the soil, so little is carried off. The pond stays clear and the delta stays small."
          : `Water on the ${lean > 18 ? "steep" : "gentle"} bare slope cuts a gully and carries soil off. Where it slows in the pond, it drops the silt and builds a delta, as the Ganga does.`,
      );
    };
    S.slider("Slope", [5, 30, lean, 1], "°", (v) => ((lean = v), draw()));
    S.slider("Rain", [1, 10, rain, 1], " cans", (v) => ((rain = v), draw()));
    S.toggle("Grass", false, (on) => ((cover = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      draw();
    });
  },
};

SIMS["floating-mountains"] = {
  title: "Mountains float, with deep roots",
  run(S) {
    const LEVEL = 0.3,
      liquid = n30Box(S, [10.4, 2.8, 1.6], 0x3f7fd6, [0, LEVEL - 1.4, 0], { transparent: true, opacity: 0.55 }),
      blocks = [-3.2, 0, 3.2].map((x) => n30Box(S, [1.7, 1, 1.4], 0xb98a55, [x, 0, 0])),
      before = n30Box(S, [1.9, 0.04, 1.5], 0xffffff, [0, 0, 0]),
      sideTags = [-3.2, 3.2].map((x) => n30Tag(S, "Plateau", [x, 0, 0.8])),
      aboveTag = n30Tag(S, "Above: 00 km", [0.9, 0, 0.8]),
      rootTag = n30Tag(S, "Below: 00 km", [0, 0, 0.8]),
      beforeTag = n30Tag(S, "Top before", [-1.7, 0, 0.8]),
      liquidTag = n30Tag(S, "Mantle: flows slowly", [-2.9, -2.2, 0.9]),
      bendTag = n30Tag(S, "Real crust also bends", [2.6, -2.2, 0.9]);
    let thick = 2,
      worn = 0,
      earth = 0;
    n18View(S);
    const draw = () => {
      const under = earth ? 0.85 : 0.6, // the share of a block that sits below the surface
        size = (v) => (earth ? `${Math.round(v * 20)} km` : `${Math.round(v * 10)} cm`),
        now = thick - worn;
      liquid.material.color.set(earth ? 0xb5532f : 0x3f7fd6);
      blocks.forEach((block, i) => {
        const tall = [1, now, 1.8][i];
        block.scale.y = tall;
        block.position.y = LEVEL - under * tall + tall / 2;
        block.material.color.set(earth ? 0x9a9488 : 0xb98a55);
      });
      sideTags.forEach((tag, i) => {
        tag.position.y = LEVEL + (1 - under) * [1, 1.8][i] + 0.32;
        n30Retag(tag, earth ? ["Plain", "Plateau"][i] : ["Thin", "Thick"][i]);
      });
      before.visible = beforeTag.visible = worn > 0;
      before.position.y = LEVEL + (1 - under) * thick;
      beforeTag.position.y = before.position.y + 0.3;
      bendTag.visible = !!earth;
      aboveTag.position.y = LEVEL + (1 - under) * now + 0.32;
      n30Retag(aboveTag, `Above: ${size((1 - under) * now)}`);
      rootTag.position.y = LEVEL - under * now + 0.3;
      n30Retag(rootTag, `Below: ${size(under * now)}`);
      n30Retag(liquidTag, earth ? "Mantle: flows slowly" : "Water");
      S.say(
        worn
          ? `Wear ${size(worn)} off the top and the block floats up by ${size(under * worn)}. Its top ends only ${size((1 - under) * worn)} lower than before.`
          : earth
            ? "The Earth's crust floats on the slowly flowing mantle in the same way. A high range like the Himalaya has a deep root of crust below it."
            : "The thickest block stands highest, and also reaches deepest. Six tenths of every wooden block sits under the water.",
      );
    };
    S.slider("Thickness", [1, 3, thick, 0.1], "", (v) => ((thick = v), draw()));
    S.slider("Wear off the top", [0, 0.8, 0, 0.1], "", (v) => ((worn = v), draw()));
    n24Chips(S, ["Wood on water", "Crust on mantle"], 0, (i) => ((earth = i), draw()));
  },
};

SIMS["coral-atoll-ring"] = {
  title: "A sinking volcano and a ring of coral",
  run(S) {
    const { T, scene } = S,
      SUNK = 2.7, // how far the volcano sinks in the 30 million years of the model
      flank = (r) => 1.6 - 0.75 * r,
      volcano = new T.Mesh(
        new T.LatheGeometry(
          [0.001, 0.5, 4.6].map((r) => new T.Vector2(r, flank(r))),
          48,
        ),
        simMat(T, 0x6f7a4c, 0.9, { side: T.DoubleSide }),
      ),
      reef = new T.Mesh(new T.BufferGeometry(), simMat(T, 0xf29ab2, 0.8, { side: T.DoubleSide })),
      islets = new T.Group(),
      peakTag = n30Tag(S, "Volcano island", [0, 0, 0]),
      sunkTag = n30Tag(S, "Old volcano", [0, 0, 0.6]),
      reefTag = n30Tag(S, "Coral reef", [0, 0, 0]),
      isletTag = n30Tag(S, "Sand island", [2.6, 0.55, 0.9]);
    let grow = true,
      time = 0;
    for (const turn of [0.4, 2.3, 4.4])
      islets.add(
        simAt(
          new T.Mesh(new T.SphereGeometry(0.3, 16, 10).scale(1, 0.3, 1), simMat(T, 0xf3e3b0)),
          2.47 * Math.cos(turn),
          0,
          2.47 * Math.sin(turn),
        ),
        simShape(T, new T.SphereGeometry(0.13, 12, 8), 0x4f9a52, [2.47 * Math.cos(turn), 0.15, 2.47 * Math.sin(turn)]),
      );
    scene.add(
      volcano,
      reef,
      islets,
      new T.Mesh(
        new T.CylinderGeometry(4.7, 4.7, 4.7, 48),
        simMat(T, 0x2f6fd0, 0.3, { transparent: true, opacity: 0.42, depthWrite: false }),
      ).translateY(-2.35),
    );
    n30Tag(S, "Sea", [3.9, 0.35, 2.2]);
    n16View(S, [0, 4.6, 9.5], [0, -0.2, 0], [6, 22]);
    const draw = () => {
      const sunk = (time / 30) * SUNK,
        peak = 1.6 - sunk,
        // living corals keep the top of the reef at the surface; a dead reef goes down with the volcano
        top = grow ? -0.02 : -0.02 - sunk,
        foot = grow ? sunk : 0;
      volcano.position.y = -sunk;
      simReshape(
        reef,
        new T.LatheGeometry(
          [
            [2, Math.min(top - 0.05, flank(2) - foot + (top + 0.02))],
            [2.2, top],
            [2.75, top],
            [3.05, flank(3.05) - foot + (top + 0.02)],
          ].map(([r, y]) => new T.Vector2(r, y)),
          48,
        ),
      );
      islets.visible = isletTag.visible = grow && time > 20;
      n30Retag(peakTag, peak > 0 ? "Volcano island" : "Lagoon");
      peakTag.position.set(0, Math.max(peak, 0) + 0.45, 0);
      sunkTag.visible = peak < -0.4;
      sunkTag.position.y = peak - 0.3;
      n30Retag(reefTag, grow || !time ? "Coral reef" : "Dead reef");
      reefTag.position.set(-2.6, top + 0.5, 1.2);
      S.say(
        !grow && time
          ? "With no living corals, the reef sinks with the volcano into dark water. No atoll forms."
          : time < 3
            ? "Corals are tiny animals who build stone cups. They grow a reef round a volcano island, in warm, sunlit, shallow water."
            : peak > 0
              ? "The old volcano sinks very slowly. The corals keep building upward to the light, so the top of the reef stays at the surface."
              : "The volcano is under water. A ring of reef round a calm lagoon is left: an atoll. Lakshadweep's islands are sand heaped on such reefs.",
      );
    };
    n11Clock(S, "Million years", [0, 30, 0, 0.5], "", 3, (v) => ((time = v), draw()), 2);
    S.toggle("Corals alive", true, (on) => ((grow = on), draw()));
  },
};

SIMS["walking-dune"] = {
  title: "A dune that walks",
  run(S) {
    const { T, scene } = S,
      [GROUND, START, HIGH] = [-1.9, -1.4, 1.2],
      rnd = n13Numbers(53, 30),
      dune = n30Slab(S, 0xe0b668, 2),
      grains = n18Dots(S, 0xfff0c2, 0.05, 26),
      windArrow = simArrow(S, 0xffffff, 0.07),
      grass = Array.from({ length: 8 }, () => simShape(T, new T.ConeGeometry(0.09, 0.34, 8), 0x4f9a52, [0, 0, 0])),
      movedTag = n30Tag(S, "Moved: 00 m", [0, 0, 1.1]),
      upTag = n30Tag(S, "Sand hops up", [0, 0, 1.1]),
      downTag = n30Tag(S, "Slides down", [0, 0, 1.1]);
    let wind = 4,
      years = 0,
      held = false,
      clock = 0;
    scene.add(
      ...grass,
      simRod(T, [START, GROUND, -1.1], [START, GROUND + 2.1, -1.1], 0.04, simMat(T, 0xdfe6f0)),
      simShape(T, new T.BoxGeometry(0.5, 0.3, 0.04), 0xe5484d, [START + 0.27, GROUND + 1.95, -1.1]),
      simShape(T, new T.BoxGeometry(0.8, 0.6, 0.8), 0xc98a5e, [4.6, GROUND + 0.3, 0]),
      simShape(T, new T.ConeGeometry(0.7, 0.45, 4).rotateY(Math.PI / 4), 0x9c4a3a, [4.6, GROUND + 0.82, 0]),
    );
    n30Box(S, [10.4, 0.6, 2.4], 0xcfa35a, [0, GROUND - 0.3, 0]);
    n30Tag(S, "Crest at start", [START, GROUND + 2.5, 0]);
    n30Tag(S, "Hut", [4.6, GROUND + 2.2, 0.5]);
    n30Tag(S, "Wind", [-4, 2.1, 0]);
    n18View(S);
    const draw = () => {
      const moved = years * wind * 0.34 * (held ? 0.1 : 1), // metres, in this model
        x = START + moved / 10,
        slope = (u) =>
          u < 0.75
            ? [x - 3.4 + (u / 0.75) * 3.4, GROUND + (u / 0.75) * HIGH]
            : [x + (u - 0.75) * 7.6, GROUND + HIGH * (1 - (u - 0.75) * 4)];
      dune.set([
        [x - 3.4, GROUND],
        [x, GROUND + HIGH],
        [x + 1.9, GROUND],
      ]);
      grains.put(
        wind
          ? rnd.slice(0, 26).map((r, i) => {
              const u = (r + clock * wind * (held ? 0.006 : 0.05)) % 1,
                [gx, gy] = slope(u);
              return [gx, gy + 0.06 + (u < 0.75 ? Math.abs(Math.sin(u * 60 + i)) * 0.22 : 0), 1.06];
            })
          : [],
      );
      grass.forEach((tuft, i) => {
        tuft.visible = held;
        tuft.position.set(...slope(0.08 + i * 0.085).map((v, k) => v + k * 0.15), i % 2 ? 0.5 : -0.3);
      });
      windArrow.set(-4.7, 1.6, 0, 0.3 + wind * 0.22, 0, 0);
      movedTag.position.set(x - 0.7, GROUND + 0.42, 1.1);
      n30Retag(movedTag, `Moved: ${Math.round(moved)} m`);
      upTag.position.set(x - 2.7, GROUND + 1.3, 1.1);
      downTag.position.set(x + 1.6, GROUND + 1.3, 1.1);
      S.say(
        !wind
          ? "No wind: the sand lies still and the dune stays where it is."
          : held
            ? "Grass and shrubs slow the wind near the sand, and their roots hold it. In the Thar, people plant them to keep dunes off fields and roads."
            : `Wind bounces grains up the gentle side. They slide down the steep side, so grain by grain the whole dune walks: ${Math.round(moved)} m in ${Math.round(years)} years, in this model.`,
      );
    };
    S.slider("Wind", [0, 10, wind, 1], "", (v) => ((wind = v), draw()));
    n11Clock(S, "Years", [0, 10, 0, 0.1], "", 1, (v) => ((years = v), draw()), 2);
    S.toggle("Plant grass", false, (on) => ((held = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      draw();
    });
  },
};
