/* 3D scenes, group "next17": slanting light, the noon Sun, the true shape of the year, the midnight Sun (seasons); the heart's
   pace, tiny air bags, the urge to breathe (organs inside); the Himalaya crossing, the Sun compass, the dip of a needle
   (migration). Every name tag is a word a child knows. Engine and the way a scene is written: 12-sim-engine.js. Reuses
   the shared pieces (12-sims-00-shared.js), life4Name and life4Lift (12-sims-life4.js), the Earth's skin, daylight and
   dateName (12-sims-seasons.js), sunDecl and the date and clock sliders (12-sims-sunsky.js), earthClock (12-sims-earth.js). */

// the view for a scene: where the camera stands, what it looks at, how near and far it may go; the picture is moved so the
// action sits in the top part and the name tags are sized for the view. Call it after the last tag is made.
const n17View = (S, pos, target, lo, hi) => {
  S.camera.position.set(...pos);
  S.orbit.target.set(...target);
  S.orbit.minDistance = lo;
  S.orbit.maxDistance = hi;
  life4Lift(S);
};
// a ball for the Earth, with the land drawn on it, turned about its up-down axis so that longitude `lon` points the way
// (tx, tz) is, plus `extra` radians
const n17Globe = (T, R) => new T.Mesh(new T.SphereGeometry(R, 48, 32), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) }));
const n17Face = (T, globe, lon, [tx, tz], extra = 0) => {
  const v = onEarth(T, 0, lon, 1);
  globe.rotation.y = Math.atan2(v.z, v.x) - Math.atan2(tz, tx) + extra;
};

// ---- Straight or slanting light ----------------------------------------------------------------------------------------
SIMS["slant-patch"] = {
  title: "Straight or slanting light",
  run(S) {
    const { T, scene } = S,
      [CW, CD, SQ, R, TY] = [6, 3.6, 0.36, 0.85, 2.7],
      card = new T.Group(),
      sheet = simSheet(T, CW, CD, 432),
      beam = new T.Mesh(
        new T.CylinderGeometry(R, R, 1, 28, 1, true),
        new T.MeshBasicMaterial({ color: 0xffe27a, transparent: true, opacity: 0.35, side: T.DoubleSide }),
      ),
      bar = simShape(T, new T.BoxGeometry(0.7, 1, 0.7), 0xff8a1f, [4.6, 0, 0]),
      torch = new T.Group(),
      count = life4Name(S, "", [-3.3, 1.2, 0]);
    let slant = 50,
      far = 0,
      last = "slant";
    S.ambient.intensity = 1.4;
    card.add(simAt(sheet.mesh, 0, 0, 0));
    sheet.mesh.rotation.x = -Math.PI / 2;
    torch.add(
      simShape(T, new T.CylinderGeometry(0.34, 0.26, 1, 20), 0x56627a, [0, 0.5, 0]),
      simShape(T, new T.CylinderGeometry(0.46, 0.34, 0.3, 20), 0x333c52, [0, -0.1, 0]),
      new T.Mesh(new T.CircleGeometry(0.4, 20), new T.MeshBasicMaterial({ color: 0xfff3b0 })),
    );
    torch.children[2].rotation.x = Math.PI / 2;
    torch.children[2].position.y = -0.26;
    torch.position.y = TY;
    scene.add(card, beam, bar, torch, simShape(T, new T.BoxGeometry(1.1, 0.12, 0.9), 0x7a869c, [4.6, -1.56, 0]));
    life4Name(S, "Torch", [1.9, TY + 0.4, 0]);
    life4Name(S, "Beam of light", [-1.9, 2.1, 0]);
    life4Name(S, "Card", [-3.4, -2.6, 1]);
    const heat = life4Name(S, "Square's warmth", [4.6, -2.3, 0]);
    n17View(S, [0, 7.5, 11.5], [0.3, 0.5, 0], 7, 18);
    const draw = () => {
      const k = Math.cos((slant * Math.PI) / 180),
        y = -0.2 - far * 1.2,
        [w, h] = [sheet.W, sheet.H],
        px = w / CW,
        cols = Math.round(CW / SQ),
        rows = Math.round(CD / SQ);
      let n = 0;
      sheet.g.fillStyle = "#efe6cf";
      sheet.g.fillRect(0, 0, w, h);
      sheet.g.fillStyle = `rgb(255,${Math.round(225 - 100 * k)},${Math.round(120 - 110 * k)})`;
      for (let i = 0; i < cols; i++)
        for (let j = 0; j < rows; j++) {
          const dx = ((i + 0.5) * SQ - CW / 2) / (R / k),
            dz = ((j + 0.5) * SQ - CD / 2) / R;
          if (dx * dx + dz * dz > 1) continue;
          n++;
          sheet.g.fillRect(i * SQ * px, j * SQ * px, SQ * px, SQ * px);
        }
      sheet.g.strokeStyle = "rgba(60,50,30,.45)";
      sheet.g.lineWidth = 1;
      for (let i = 0; i <= cols; i++)
        sheet.g.beginPath(), sheet.g.moveTo(i * SQ * px, 0), sheet.g.lineTo(i * SQ * px, h), sheet.g.stroke();
      for (let j = 0; j <= rows; j++)
        sheet.g.beginPath(), sheet.g.moveTo(0, j * SQ * px), sheet.g.lineTo(w, j * SQ * px), sheet.g.stroke();
      sheet.done();
      card.position.y = y;
      card.rotation.z = (slant * Math.PI) / 180;
      beam.scale.set(1, TY - y, 1);
      beam.position.y = (TY + y) / 2;
      bar.scale.y = 0.2 + 2.2 * k;
      bar.position.y = -1.5 + bar.scale.y / 2;
      heat.position.y = -1.5 + bar.scale.y + 0.7;
      count.userData.set(`${n} squares lit`);
      S.say(
        last === "far"
          ? "Sunlight comes in side by side, so moving the card away changes nothing. Only the slant changes how many squares the light covers."
          : slant < 8
            ? `Straight on: the light lands on only ${n} squares, so each square gets a lot and warms up most.`
            : `Slanted ${slant}°: the same light now spreads over ${n} squares, so each square gets less and stays cooler.`,
      );
    };
    S.slider("Slant", [0, 70, 50, 1], "°", (v) => ((slant = v), (last = "slant"), draw()));
    S.slider("Card far away", [0, 1, 0, 0.05], "", (v) => ((far = v), (last = "far"), draw()));
    last = "slant";
    draw();
  },
};

// ---- The noon Sun overhead -----------------------------------------------------------------------------------------------
const N17_TOWNS = [
  { name: "Kanyakumari", lat: 8.1, lon: 77.5 },
  { name: "Chennai", lat: 13.1, lon: 80.3 },
  { name: "Delhi", lat: 28.6, lon: 77.2 },
];
// the first day of the year (counting 1 January as 0) when the noon Sun stands straight over a latitude; none for a place the
// Sun never reaches
const n17ZeroDay = (lat) => {
  const x = Math.asin(simClamp(lat / SUN_TILT, -1, 1));
  return Math.abs(lat) > SUN_TILT ? null : Math.round(80 + (x / (2 * Math.PI)) * 365);
};
SIMS["noon-overhead"] = {
  title: "The Sun straight overhead",
  run(S) {
    const { T, scene } = S,
      R = 2.2,
      globe = n17Globe(T, R),
      toSun = [Math.sin(0.7), Math.cos(0.7)],
      ring = new T.Mesh(new T.TorusGeometry(R * 1.01, 0.04, 8, 96), new T.MeshBasicMaterial({ color: 0xffe14f })),
      spot = new T.Mesh(new T.SphereGeometry(0.14, 14, 10), new T.MeshBasicMaterial({ color: 0xffffff })),
      sunBall = new T.Mesh(new T.SphereGeometry(0.7, 24, 16), new T.MeshBasicMaterial({ color: 0xffc83d })),
      dots = N17_TOWNS.map((t) => {
        const d = new T.Mesh(new T.SphereGeometry(0.1, 12, 8), new T.MeshBasicMaterial({ color: 0xff3d6e }));
        d.position.copy(onEarth(T, t.lat, t.lon, R * 1.02));
        globe.add(d);
        return d;
      }),
      sunTag = life4Name(S, "Sun", [0, 0, 0]),
      spotTag = life4Name(S, "Sun overhead", [0, 0, 0]),
      townTag = life4Name(S, "", [0, 0, 0]);
    let day = 172,
      town = 1;
    n17Face(T, globe, 78, [toSun[0], toSun[1]]);
    ring.rotation.x = Math.PI / 2;
    globe.add(ring, spot);
    scene.add(globe, sunBall);
    S.ambient.intensity = 0.35;
    S.sun.intensity = 2.8;
    life4Name(S, "Equator", [-3.5, 0, 0]);
    life4Name(S, "North limit", [-3.5, 1.15, 0]);
    life4Name(S, "South limit", [-3.5, -1.15, 0]);
    n17View(S, [0, 3, 11.5], [0, 0.2, 0], 7, 16);
    const draw = () => {
      globe.updateMatrixWorld(true);
      const dec = sunDecl(day),
        t = N17_TOWNS[town],
        sunAt = new T.Vector3(
          toSun[0] * Math.cos((dec * Math.PI) / 180),
          Math.sin((dec * Math.PI) / 180),
          toSun[1] * Math.cos((dec * Math.PI) / 180),
        );
      ring.position.y = R * Math.sin((dec * Math.PI) / 180);
      ring.scale.set(Math.cos((dec * Math.PI) / 180), Math.cos((dec * Math.PI) / 180), 1);
      spot.position.copy(onEarth(T, dec, 78, R * 1.03));
      S.sun.position.copy(sunAt).multiplyScalar(10);
      sunBall.position.set(5.2, sunAt.y * 6, -2);
      sunTag.position.copy(sunBall.position).add(new T.Vector3(0, -1.1, 0));
      spotTag.position.copy(globe.localToWorld(spot.position.clone())).add(new T.Vector3(1.0, -0.9, 0.6));
      townTag.position.set(-0.5, R + 0.7, 0.5);
      dots.forEach((d, i) => d.scale.setScalar(i === town ? 1.9 : 1));
      const gap = Math.abs(dec - t.lat),
        zero = gap < 1.2;
      townTag.userData.set(zero ? `${t.name}: no shadow!` : `${t.name}: shadow`);
      S.say(
        zero
          ? `Noon, and the Sun is straight over ${t.name}: a stick makes no shadow at all. This happens only twice a year.`
          : t.lat > SUN_TILT
            ? `The Sun never gets straight overhead as far north as ${t.name}. At noon a stick always has a shadow.`
            : `The Sun is ${Math.round(gap)}° away from straight over ${t.name} today, so a stick has a shadow. Slide the date to find the zero-shadow day.`,
      );
    };
    const when = sunDaySlider(S, "Date", day, (v) => ((day = v), draw()));
    S.buttons(
      N17_TOWNS.map((t, i) => [
        t.name,
        () => {
          town = i;
          const z = n17ZeroDay(t.lat);
          when.set(z ?? 172);
        },
      ]),
    );
  },
};

// ---- The path of the year, to scale --------------------------------------------------------------------------------------
const N17_E = 0.0167; // how far from a circle the Earth's path really is
// where the Earth is on its path, as [across, up the page], for a day of the year (the nearest point to the Sun is about 3 January)
const n17Orbit = (day, e, a) => {
  const m = (2 * Math.PI * (day - 3)) / 365.25;
  let big = m;
  for (let i = 0; i < 6; i++) big = m + e * Math.sin(big);
  return [a * (Math.cos(big) - e), a * Math.sqrt(1 - e * e) * Math.sin(big)];
};
SIMS["orbit-true"] = {
  title: "The year's path, to scale",
  run(S) {
    const { T, scene } = S,
      A = 3.4,
      path = new T.LineLoop(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0x8fd3ff })),
      ghost = new T.LineLoop(
        new T.BufferGeometry().setFromPoints(
          Array.from(
            { length: 120 },
            (_, i) => new T.Vector3(A * Math.cos((i / 120) * 6.2832), 0, A * Math.sin((i / 120) * 6.2832)),
          ),
        ),
        new T.LineDashedMaterial({ color: 0x7c88a8, dashSize: 0.18, gapSize: 0.14 }),
      ),
      sunBall = new T.Mesh(new T.SphereGeometry(0.42, 24, 16), new T.MeshBasicMaterial({ color: 0xffc83d })),
      earth = new T.Mesh(new T.SphereGeometry(0.22, 20, 12), simMat(T, 0x3b7fe0, 0.6)),
      near = life4Name(S, "Nearest: 3 Jan", [0, 0, 0]),
      far = life4Name(S, "Farthest: 4 Jul", [0, 0, 0]),
      earthTag = life4Name(S, "Earth", [0, 0, 0]),
      kmTag = life4Name(S, "", [0, 0, 1.75]);
    let day = 60,
      squash = 1;
    ghost.computeLineDistances();
    scene.add(path, ghost, sunBall, earth);
    S.ambient.intensity = 2;
    life4Name(S, "Sun", [0, 0.2, 0.95]);
    n17View(S, [0, 12.5, 4.5], [0, 0, 0], 7, 18);
    const put = (d) => {
      const [x, z] = n17Orbit(d, N17_E * squash, A);
      return new T.Vector3(x, 0, -z);
    };
    const draw = () => {
      const e = N17_E * squash,
        p = put(day),
        km = (Math.hypot(p.x, p.z) / A) * 149.6;
      path.geometry.setFromPoints(Array.from({ length: 160 }, (_, i) => put(3 + (i / 160) * 365.25)));
      earth.position.copy(p);
      earthTag.position.set(p.x, 0.2, p.z + (p.z > 0 ? 0.7 : -0.7));
      near.position.set(A * (1 - e) + 1.7, 0, 0);
      far.position.set(-A * (1 + e) - 1.7, 0, 0);
      kmTag.userData.set(squash === 1 ? `${Math.round(km)} million km away` : "Stretched: not real");
      S.say(
        squash === 1
          ? "The real path is almost a circle. Earth is only 3 in 100 farther from the Sun in July than in January, so distance cannot make seasons."
          : `Stretched ${squash} times, so you can see it. This is not real: the real path is the thin one at 1.`,
      );
    };
    sunDaySlider(S, "Date", day, (v) => ((day = v), draw()));
    S.slider("Stretch it", [1, 20, 1, 1], "×", (v) => ((squash = v), draw()));
  },
};

// ---- The midnight Sun ------------------------------------------------------------------------------------------------------
const N17_SPOTS = [
  { name: "Equator", lat: 0, color: 0x7be07b },
  { name: "Delhi", lat: 28.6, color: 0xff9f1c },
  { name: "Far north", lat: 75, color: 0x4fd8ff },
];
const n17Hours = (h) => (h >= 23.95 ? "24 hours" : h <= 0.05 ? "0 hours" : `${Math.round(h * 10) / 10} hours`);
SIMS["midnight-sun"] = {
  title: "The midnight Sun",
  run(S) {
    const { T, scene } = S,
      R = 2.3,
      globe = n17Globe(T, R),
      sunBall = new T.Mesh(new T.SphereGeometry(0.5, 24, 16), new T.MeshBasicMaterial({ color: 0xffc83d })),
      dots = N17_SPOTS.map((s) => {
        const d = new T.Mesh(new T.SphereGeometry(0.13, 12, 8), new T.MeshBasicMaterial({ color: s.color }));
        d.position.copy(onEarth(T, s.lat, 78, R * 1.02));
        globe.add(d);
        return d;
      }),
      tags = N17_SPOTS.map((s) => life4Name(S, s.name, [0, 0, 0])),
      v = new T.Vector3();
    let day = 172,
      hour = 12,
      spin = false;
    scene.add(globe, sunBall);
    S.ambient.intensity = 0.3;
    S.sun.intensity = 2.8;
    const sunTag = life4Name(S, "Sun", [0, 0, 0]);
    life4Name(S, "Night side", [-3.3, -0.3, 0.8]);
    n17View(S, [0.3, 8.8, 6.6], [0, 0.4, 0], 7, 16);
    const draw = () => {
      const dec = sunDecl(day),
        rad = (dec * Math.PI) / 180;
      n17Face(T, globe, 78, [1, 0], ((hour - 12) * Math.PI) / 12);
      globe.updateMatrixWorld(true);
      S.sun.position.set(Math.cos(rad) * 10, Math.sin(rad) * 10, 0);
      sunBall.position.set(Math.cos(rad) * 4, Math.sin(rad) * 4, 0);
      sunTag.position.copy(sunBall.position).add(v.set(0, 0.3, 1.3));
      const lines = N17_SPOTS.map((s, i) => {
        const hrs = daylight(s.lat, dec),
          at = globe.localToWorld(dots[i].position.clone());
        // a name is hidden while its dot is round the back of the ball
        tags[i].visible = at.dot(v.copy(S.camera.position).sub(at)) > -R * R * 0.2;
        tags[i].position
          .copy(at)
          .multiplyScalar(1.28)
          .add(v.set(0, 0.35, 0));
        tags[i].userData.set(`${s.name}: ${n17Hours(hrs)}`);
        return hrs;
      });
      S.say(
        lines[2] > 23.95
          ? "The far north is in daylight all 24 hours: the midnight Sun. Birds nest there in the long bright summer."
          : lines[2] < 0.05
            ? "The far north is dark all day. Far from the equator, the days swing from none to 24 hours."
            : `Near the equator the day is always about 12 hours. Delhi has ${n17Hours(lines[1])} today; the far north has ${n17Hours(lines[2])}.`,
      );
    };
    sunDaySlider(S, "Date", day, (v) => ((day = v), draw()));
    const clock = sunClockSlider(S, "Time", [0, 24, 12], (v) => ((hour = v), draw()));
    S.toggle("Spin", false, (on) => (spin = on && !S.calm));
    S.frame((dt) => spin && clock.set((hour + dt * 2) % 24));
  },
};

// ---- Over the Himalaya ---------------------------------------------------------------------------------------------------
const N17_KM = 0.5; // how tall one kilometre is in the picture
// the Himalaya from the Indian plains (left) up to Everest and over to the Tibetan plateau (right), as [across, km up]
const N17_RANGE = [
  [-5.2, 0],
  [-3.8, 0.5],
  [-2.8, 2.4],
  [-1.6, 5.3],
  [-0.4, 7.9],
  [0.5, 8.8],
  [1.4, 7.1],
  [2.6, 5],
  [3.6, 4.4],
  [5.2, 4.5],
];
// a goose seen from the side, flying left, with wings that can flap: gives { g, flap(angle) }
const n17Goose = (T) => {
  const g = new T.Group(),
    grey = simMat(T, 0xb9bec8, 0.7),
    wings = [-1, 1].map((side) => {
      const w = new T.Group(),
        blade = new T.Mesh(new T.BoxGeometry(0.5, 0.05, 0.9), grey);
      blade.position.z = side * 0.45;
      w.add(blade);
      g.add(w);
      return { w, side };
    }),
    body = new T.Mesh(new T.SphereGeometry(0.3, 16, 10), grey),
    neck = simRod(T, [-0.25, 0.05, 0], [-0.55, 0.28, 0], 0.07, grey),
    head = new T.Mesh(new T.SphereGeometry(0.11, 12, 8), simMat(T, 0xe8e8ee, 0.7)),
    beak = new T.Mesh(new T.ConeGeometry(0.05, 0.16, 8), simMat(T, 0xf2a22b, 0.6));
  body.scale.set(1.5, 0.7, 0.7);
  head.position.set(-0.58, 0.3, 0);
  beak.position.set(-0.7, 0.28, 0);
  beak.rotation.z = Math.PI / 2;
  g.add(body, neck, head, beak);
  return { g, flap: (a) => wings.forEach(({ w, side }) => (w.rotation.x = side * a)) };
};
SIMS["himalaya-goose"] = {
  title: "Over the Himalaya",
  run(S) {
    const { T, scene } = S,
      shape = new T.Shape([
        ...N17_RANGE.map(([x, km]) => new T.Vector2(x, km * N17_KM)),
        new T.Vector2(5.2, -0.5),
        new T.Vector2(-5.2, -0.5),
      ]),
      cap = new T.Shape(
        [
          [-0.95, 7.1],
          [-0.4, 7.9],
          [0.5, 8.8],
          [1.4, 7.1],
        ].map(([x, km]) => new T.Vector2(x, km * N17_KM)),
      ),
      rock = new T.Mesh(new T.ExtrudeGeometry(shape, { depth: 1, bevelEnabled: false }), simMat(T, 0x8a7a68, 0.9)),
      snow = new T.Mesh(new T.ExtrudeGeometry(cap, { depth: 1.02, bevelEnabled: false }), simMat(T, 0xf2f6ff, 0.8)),
      level = new T.Line(
        new T.BufferGeometry().setFromPoints([new T.Vector3(-5.2, 0, 1.1), new T.Vector3(5.2, 0, 1.1)]),
        new T.LineDashedMaterial({ color: 0xffe14f, dashSize: 0.2, gapSize: 0.14 }),
      ),
      goose = n17Goose(T),
      bits = new T.InstancedMesh(new T.SphereGeometry(0.05, 8, 6), new T.MeshBasicMaterial({ color: 0x9fd8ff }), 150),
      box = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(2, 1.7, 0.7)),
        new T.LineBasicMaterial({ color: 0xcfe3ff }),
      ),
      seed = simRandom(7),
      spots = Array.from({ length: 150 }, () => [seed() - 0.5, seed() - 0.5, seed() - 0.5, seed() * 6.28]),
      m = new T.Matrix4(),
      heightTag = life4Name(S, "", [0, 0, 1.1]),
      gooseTag = life4Name(S, "Goose", [0, 0, 0]),
      airTag = life4Name(S, "", [-3.5, 2.55, 0.5]);
    let km = 7,
      at = 0;
    rock.position.z = -0.5;
    snow.position.z = -0.51;
    level.computeLineDistances();
    box.position.set(-3.5, 3.7, 0.5);
    bits.position.copy(box.position);
    scene.add(rock, snow, level, goose.g, box, bits);
    S.ambient.intensity = 1.5;
    life4Name(S, "India", [-4.1, 0.5, 1.2]);
    life4Name(S, "Everest 8.8 km", [2.9, 3.7, 0.5]);
    life4Name(S, "Tibet", [4.0, 2.6, 1.2]);
    life4Name(S, "Box of air", [-3.5, 4.8, 0.5]);
    n17View(S, [0, 3.5, 14], [0, 2.4, 0], 8, 20);
    const draw = () => {
      const share = Math.exp(-km / 7.6),
        pct = Math.round(share * 100),
        n = Math.round(150 * share);
      level.position.y = km * N17_KM;
      goose.g.position.set(at, km * N17_KM, 1.1);
      goose.g.scale.setScalar(1.3);
      gooseTag.position.set(at, km * N17_KM - 0.6, 1.1);
      heightTag.position.set(4.0, km * N17_KM + 0.45, 1.1);
      heightTag.userData.set(`${Math.round(km * 10) / 10} km up`);
      airTag.userData.set(`${pct}% as much air`);
      for (let i = 0; i < 150; i++) {
        const [x, y, z, ph] = spots[i],
          wob = S.calm ? 0 : 0.03 * Math.sin(performance.now() / 400 + ph);
        bits.setMatrixAt(i, m.makeTranslation(x * 1.8 + wob, i < n ? y * 1.5 : -99, z * 0.6));
      }
      bits.instanceMatrix.needsUpdate = true;
      S.say(
        km < 1.5
          ? "Down here the box is full of air bits: plenty to breathe. Slide the goose up."
          : `At ${Math.round(km * 10) / 10} km the same box holds only ${pct}% as much air, so each breath brings less oxygen.${km > 7 ? " Bar-headed geese fly this high." : ""}`,
      );
    };
    S.slider("Goose height", [0, 10, 7, 0.1], " km", (v) => ((km = v), draw()));
    let flap = 0;
    S.frame((dt, t) => {
      if (S.calm) return;
      at = -1.2 + 3.2 * Math.sin(t * 0.35);
      flap += dt * 9;
      goose.flap(0.5 * Math.sin(flap));
      draw();
    });
  },
};

// ---- The Sun compass --------------------------------------------------------------------------------------------------------
const N17_FOOD = 135; // the way to the food, as a compass bearing (south-east)
const n17Bearing = (deg, r, y = 0) => [r * Math.sin((deg * Math.PI) / 180), y, -r * Math.cos((deg * Math.PI) / 180)];
// where the Sun is as a compass bearing, for an hour of the day: it moves about 15° an hour, from the east at 6 to the west at 18
const n17SunAt = (hour) => 90 + 15 * (hour - 6);
const n17Turn = (deg) => ((((deg + 180) % 360) + 360) % 360) - 180;
SIMS["starling-sun-compass"] = {
  title: "A bird's Sun compass",
  run(S) {
    const { T, scene } = S,
      wall = new T.Mesh(new T.TorusGeometry(2.8, 0.06, 8, 64), simMat(T, 0x9aa7c4, 0.5)),
      floor = simShape(T, new T.CylinderGeometry(2.8, 2.8, 0.06, 48), 0x24365c, [0, -0.05, 0]),
      glass = new T.MeshStandardMaterial({ color: 0x9fd8ff, transparent: true, opacity: 0.5, roughness: 0.3 }),
      sunBall = new T.Mesh(
        new T.SphereGeometry(0.5, 20, 14),
        new T.MeshBasicMaterial({ color: 0xffc83d, transparent: true }),
      ),
      ghost = new T.Mesh(new T.SphereGeometry(0.5, 20, 14), new T.MeshBasicMaterial({ color: 0xff8ad8 })),
      bird = new T.Group(),
      arrow = simArrow(S, 0x4fe0a0, 0.07),
      dish = simShape(T, new T.CylinderGeometry(0.3, 0.3, 0.1, 18), 0xff9f1c, n17Bearing(N17_FOOD, 1.9)),
      sunTag = life4Name(S, "Sun", [0, 0, 0]),
      mirrorTag = life4Name(S, "Sun in mirror", [0, 0, 0]),
      goTag = life4Name(S, "She flies here", [0, 0, 0]);
    let hour = 9,
      shift = 0,
      mirror = false;
    wall.rotation.x = Math.PI / 2;
    for (let i = 0; i < 12; i++) {
      const w = new T.Mesh(new T.BoxGeometry(0.1, 0.9, 0.7), glass);
      w.position.set(...n17Bearing(i * 30, 2.8, 0.4));
      w.rotation.y = (-i * 30 * Math.PI) / 180 + Math.PI / 2;
      scene.add(w);
    }
    const body = new T.Mesh(new T.SphereGeometry(0.3, 16, 10), simMat(T, 0x33384a, 0.6)),
      head = new T.Mesh(new T.SphereGeometry(0.15, 12, 8), simMat(T, 0x33384a, 0.6)),
      beak = new T.Mesh(new T.ConeGeometry(0.05, 0.2, 8), simMat(T, 0xf2c12b, 0.6));
    body.scale.set(0.8, 0.7, 1.4);
    head.position.set(0, 0.08, -0.45);
    beak.position.set(0, 0.06, -0.65);
    beak.rotation.x = -Math.PI / 2;
    bird.add(body, head, beak);
    bird.position.y = 0.25;
    scene.add(wall, floor, sunBall, ghost, bird, dish);
    S.ambient.intensity = 1.8;
    ["North", "East", "South", "West"].forEach((w, i) => life4Name(S, w, n17Bearing(i * 90, 3.9, 0)));
    life4Name(
      S,
      "Food",
      [...n17Bearing(N17_FOOD, 1.9, 0)].map((c, i) => c + [0.9, 0.3, 0.5][i]),
    );
    life4Name(S, "Window", n17Bearing(40, 3.4, 0.5));
    n17View(S, [0, 12.5, 9], [0, 0, 0], 9, 22);
    const draw = () => {
      const sun = n17SunAt(hour),
        seen = sun + (mirror ? 90 : 0),
        think = n17SunAt(hour + shift),
        heading = N17_FOOD + n17Turn(seen - think),
        err = Math.round(Math.abs(n17Turn(heading - N17_FOOD)));
      sunBall.position.set(...n17Bearing(sun, 5, 0.6));
      sunBall.material.opacity = mirror ? 0.3 : 1;
      sunTag.position.set(...n17Bearing(sun, 5, 0.6)).z += 0.95;
      ghost.visible = mirrorTag.visible = mirror;
      ghost.position.set(...n17Bearing(seen, 5, 0.6));
      mirrorTag.position.copy(ghost.position).z += 0.95;
      bird.rotation.y = (-heading * Math.PI) / 180;
      const [dx, , dz] = n17Bearing(heading, 2.3);
      arrow.set(0, 0.5, 0, dx, 0, dz);
      goTag.position.set(...n17Bearing(heading, 3.3, 0.5));
      S.say(
        err < 2
          ? "The Sun moves about 15° each hour, but the bird's body clock knows it, so she still flies straight to the food."
          : `She flies ${err}° off the food. ${mirror && shift ? "The mirror and the wrong clock both fool her." : mirror ? "The mirror makes the Sun look 90° round, so she turns." : `Her body clock is ${Math.abs(shift)} hours ${shift > 0 ? "fast" : "slow"}, so she thinks the Sun is somewhere else.`}`,
      );
    };
    sunClockSlider(S, "Time", [7, 17, 9], (v) => ((hour = v), draw()));
    sunSlider(
      S,
      "Her body clock",
      [-6, 6, 0, 1],
      (v) => `${v > 0 ? "+" : ""}${v} h`,
      (v) => ((shift = v), draw()),
    );
    S.toggle("Mirror", false, (on) => ((mirror = on), draw()));
  },
};

// ---- A needle that dips ----------------------------------------------------------------------------------------------------
// which way Earth's field points at a latitude, as [along the ground to the north, up] (the simplest picture of the field:
// level at the equator, straight down at the north pole)
const n17Field = (lat) => {
  const l = (lat * Math.PI) / 180;
  return [Math.cos(l), -2 * Math.sin(l)];
};
SIMS["dip-angle"] = {
  title: "A needle that dips",
  run(S) {
    const { T, scene } = S,
      R = 2.3,
      earth = new T.Mesh(new T.CircleGeometry(R, 56), new T.MeshBasicMaterial({ color: 0x2f6fb0 })),
      flat = (pts, color) =>
        new T.Line(
          new T.BufferGeometry().setFromPoints(pts.map(([x, y]) => new T.Vector3(x, y, 0.05))),
          new T.LineBasicMaterial({ color }),
        ),
      needle = simArrow(S, 0xff5a5a, 0.09),
      ground = new T.Line(
        new T.BufferGeometry(),
        new T.LineDashedMaterial({ color: 0xffffff, dashSize: 0.14, gapSize: 0.1 }),
      ),
      you = new T.Mesh(new T.SphereGeometry(0.14, 14, 10), new T.MeshBasicMaterial({ color: 0xffe14f })),
      youTag = life4Name(S, "You", [0, 0, 0]),
      needleTag = life4Name(S, "", [0, 0, 0.3]);
    let lat = 28;
    scene.add(earth, ground, you);
    S.ambient.intensity = 1.5;
    // field lines and an arrowhead where each crosses the equator, pointing north
    for (const L of [1.5, 2.1])
      for (const side of [1, -1]) {
        const pts = [],
          top = Math.acos(1 / Math.sqrt(L));
        for (let i = -20; i <= 20; i++) {
          const a = (i / 20) * top * 0.999,
            r = L * R * Math.cos(a) ** 2;
          pts.push([side * r * Math.cos(a), r * Math.sin(a)]);
        }
        const head = new T.Mesh(new T.ConeGeometry(0.1, 0.28, 10), new T.MeshBasicMaterial({ color: 0x9fd8ff }));
        head.position.set(side * L * R, 0, 0.05);
        scene.add(flat(pts, 0x9fd8ff), head);
      }
    life4Name(S, "Earth, cut in half", [-0.9, -0.2, 0.2]);
    life4Name(S, "Magnet lines", [-3.2, 2.7, 0]);
    life4Name(S, "North", [0, R + 0.8, 0]);
    life4Name(S, "South", [0, -R - 0.8, 0]);
    n17View(S, [0, 0.5, 13], [0, 0, 0], 8, 20);
    const draw = () => {
      const l = (lat * Math.PI) / 180,
        p = [R * Math.cos(l), R * Math.sin(l)],
        north = [-Math.sin(l), Math.cos(l)],
        [h, z] = n17Field(lat),
        // the field's direction in the picture: h along north, z along up
        up = [Math.cos(l), Math.sin(l)],
        d = [north[0] * h + up[0] * z, north[1] * h + up[1] * z],
        dip = Math.round((Math.atan2(-z, h) * 180) / Math.PI);
      you.position.set(p[0], p[1], 0.1);
      youTag.position.set(p[0] * 1.3, p[1] * 1.3, 0.3);
      ground.geometry.setFromPoints([
        new T.Vector3(p[0] - north[0] * 0.9, p[1] - north[1] * 0.9, 0.1),
        new T.Vector3(p[0] + north[0] * 0.9, p[1] + north[1] * 0.9, 0.1),
      ]);
      ground.computeLineDistances();
      const len = Math.hypot(...d),
        nd = [(d[0] / len) * 1.7, (d[1] / len) * 1.7];
      needle.set(p[0] - nd[0] / 2, p[1] - nd[1] / 2, 0.2, nd[0], nd[1], 0);
      needleTag.position.set(p[0] + nd[0] * 0.95, p[1] + nd[1] * 0.95, 0.3);
      needleTag.userData.set(
        Math.abs(dip) < 3 ? "Needle: level" : `Needle: ${Math.abs(dip)}° ${dip > 0 ? "down" : "up"}`,
      );
      S.say(
        Math.abs(dip) < 3
          ? "At the equator the needle lies level with the ground. Moving north, it starts to tip."
          : Math.abs(lat) > 80
            ? "Near a pole the needle points almost straight down or up. A bird can feel how steep it is."
            : `A needle free to tip points ${Math.abs(dip)}° ${dip > 0 ? "down" : "up"} here. How steep it is tells a bird how far north she is.`,
      );
    };
    const go = S.slider("Where you stand", [-75, 75, lat, 1], "°", (v) => ((lat = v), draw()));
    S.buttons([
      ["Equator", () => go.set(0)],
      ["Delhi", () => go.set(28)],
      ["South", () => go.set(-50)],
    ]);
  },
};

// ---- Who sets the heart's pace ---------------------------------------------------------------------------------------------
// the shape of one beat on the pulse line, `s` seconds from its tall spike: small bumps, a spike, a dip, a slow bump
const n17Beat = (s) =>
  [
    [-0.18, 0.12, 0.04],
    [-0.03, -0.12, 0.014],
    [0, 1, 0.014],
    [0.035, -0.25, 0.014],
    [0.26, 0.25, 0.06],
  ].reduce((sum, [at, amp, w]) => sum + amp * Math.exp(-(((s - at) / w) ** 2)), 0);
SIMS["heart-pace"] = {
  title: "Who sets the heart's pace",
  run(S) {
    const { T, scene } = S,
      heart = new T.Group(),
      red = simMat(T, 0xc0303a, 0.5),
      patch = simShape(T, new T.SphereGeometry(0.2, 16, 10), 0xffe14f, [-0.6, 0.95, 0.6], { emissive: 0x806000 }),
      graph = simSheet(T, 7.4, 1.8, 600, true),
      brain = simShape(T, new T.SphereGeometry(0.6, 20, 14), 0xe9a6b8, [-3.5, 0.7, 0]),
      gland = simShape(T, new T.SphereGeometry(0.4, 16, 10), 0xffb347, [3.5, 0.7, 0]),
      nerve = new T.Mesh(new T.BufferGeometry(), simMat(T, 0xf4d35e, 0.5)),
      go = simArrow(S, 0xff8a1f, 0.09),
      bpmTag = life4Name(S, "", [2.3, 4.05, 0]);
    let brake = 60,
      effort = 0,
      adrenaline = false,
      phase = 0,
      now = 5,
      bpm = 0,
      beats = [];
    for (const x of [-0.5, 0.5]) {
      const lobe = new T.Mesh(new T.SphereGeometry(0.8, 24, 16), red);
      lobe.position.set(x, 0.35, 0);
      lobe.scale.z = 0.75;
      heart.add(lobe);
    }
    const tip = new T.Mesh(new T.ConeGeometry(1.2, 1.9, 24), red);
    tip.position.set(0, -0.55, 0);
    tip.rotation.z = Math.PI;
    tip.scale.z = 0.62;
    heart.add(tip, patch);
    heart.position.set(0.4, -0.9, 0);
    heart.scale.setScalar(0.85);
    graph.mesh.position.set(0, 3.0, 0);
    scene.add(heart, graph.mesh, brain, gland, nerve, go.g);
    S.ambient.intensity = 1.4;
    life4Name(S, "Heart", [2.2, -1.2, 0.8]);
    life4Name(S, "Brain", [-3.5, 0.0, 0]);
    life4Name(S, "Pacemaker patch", [-2.0, -0.9, 0.9]);
    life4Name(S, "Brake nerve", [-1.9, 1.5, 0]);
    life4Name(S, "Adrenaline", [3.5, 0.0, 0]);
    life4Name(S, "Speed-up", [1.9, 1.35, 0]);
    n17View(S, [0, 1, 11], [0, 1.0, 0], 8, 20);
    const draw = () => {
      const g = graph.g,
        [w, h] = [graph.W, graph.H];
      g.fillStyle = "#0b1730";
      g.fillRect(0, 0, w, h);
      g.strokeStyle = "rgba(120,160,220,.25)";
      g.lineWidth = 1;
      for (let i = 1; i < 5; i++) g.beginPath(), g.moveTo((i * w) / 5, 0), g.lineTo((i * w) / 5, h), g.stroke();
      g.strokeStyle = "#7bffb0";
      g.lineWidth = 3;
      g.beginPath();
      for (let x = 0; x <= w; x += 2) {
        const at = now - 5 + (x / w) * 5,
          y = beats.reduce((sum, b) => (Math.abs(at - b) < 0.6 ? sum + n17Beat(at - b) : sum), 0);
        x ? g.lineTo(x, h * 0.72 - y * h * 0.55) : g.moveTo(x, h * 0.72 - y * h * 0.55);
      }
      g.stroke();
      graph.done();
    };
    // the pace: no brake and no work gives the pacemaker's own pace; the brake slows it at rest, work and adrenaline speed it up
    const pace = () => {
      bpm = Math.min(
        200,
        Math.round(110 - (40 * brake * (100 - effort)) / 10000 + 0.9 * effort + (adrenaline ? 20 : 0)),
      );
      const k = brake / 100;
      simReshape(
        nerve,
        simPipe(
          T,
          [
            [-2.9, 1.1, 0],
            [-2.1, 1.5, 0.3],
            [-1.1, 1.2, 0.5],
            [-0.3, 1.4, 0.65],
          ],
          0.03 + 0.08 * k,
          24,
        ),
      );
      nerve.visible = k > 0.02;
      const push = effort / 100 + (adrenaline ? 0.5 : 0);
      go.set(3.0, 0.6, 0.4, -2.4 * simClamp(push, 0, 1.2) - 0.3 * push, 0.05, 0);
      bpmTag.userData.set(`${bpm} beats a minute`);
      if (S.calm) {
        beats = Array.from({ length: 12 }, (_, i) => now - i * (60 / bpm));
        draw();
      }
      S.say(
        brake < 3 && effort < 3 && !adrenaline
          ? "With no brake, the pacemaker patch sets the heart's own pace. Add brake to slow it, or exercise to speed it up."
          : `The brake nerve slows the pacemaker; exercise and adrenaline speed it up. Real bodies blend both all the time.`,
      );
    };
    S.slider("Brake nerve", [0, 100, brake, 1], "", (v) => ((brake = v), pace()));
    S.slider("Exercise", [0, 100, effort, 1], "", (v) => ((effort = v), pace()));
    S.toggle("Adrenaline", false, (on) => ((adrenaline = on), pace()));
    S.frame((dt) => {
      if (S.calm) return;
      now += dt;
      phase += (dt * bpm) / 60;
      if (phase >= 1) {
        phase -= 1;
        beats.push(now);
        beats = beats.filter((b) => b > now - 6);
      }
      const squeeze = Math.exp(-phase * 7);
      heart.scale.setScalar(1 + 0.1 * squeeze);
      patch.scale.setScalar(1 + 0.8 * Math.exp(-phase * 14));
      draw();
    });
  },
};

// ---- A lump, or tiny air bags ----------------------------------------------------------------------------------------------
SIMS["lung-bags"] = {
  title: "Lump or tiny air bags",
  run(S) {
    const { T, scene } = S,
      SIDE = 1.8,
      pink = simMat(T, 0xf08a96, 0.55),
      lump = new T.Mesh(new T.BoxGeometry(SIDE, SIDE, SIDE), pink),
      bits = new T.InstancedMesh(new T.BoxGeometry(1, 1, 1), pink, 216),
      m = new T.Matrix4(),
      leftBar = simShape(T, new T.BoxGeometry(0.6, 1, 0.6), 0x4fd8ff, [-3.9, 0, 0]),
      rightBar = simShape(T, new T.BoxGeometry(0.6, 1, 0.6), 0x4fd8ff, [3.9, 0, 0]),
      barTag = life4Name(S, "", [3.9, 0, 0]),
      pieceTag = life4Name(S, "", [2.1, -0.5, 0]),
      bunch = new T.Group();
    let n = 3;
    lump.position.set(-2.1, 0.8, 0);
    bits.position.set(2.1, 0.8, 0);
    leftBar.scale.y = 0.5;
    leftBar.position.y = -0.2 + 0.25;
    // a branch of the breathing tubes that ends in a bunch of tiny air bags
    const bag = new T.MeshStandardMaterial({ color: 0xffb3bd, roughness: 0.4, transparent: true, opacity: 0.85 }),
      rand = simRandom(11);
    bunch.add(simRod(T, [0, 1.05, 0], [0, 0.45, 0], 0.07, simMat(T, 0xd9a0a8, 0.6)));
    for (let i = 0; i < 16; i++) {
      const b = new T.Mesh(new T.SphereGeometry(0.2, 14, 10), bag),
        a = rand() * 6.28,
        r = 0.25 + rand() * 0.35;
      b.position.set(Math.cos(a) * r, 0.2 + rand() * 0.5, Math.sin(a) * r);
      bunch.add(b);
    }
    bunch.position.set(0, 2.5, 0);
    bunch.scale.setScalar(1.35);
    scene.add(lump, bits, leftBar, rightBar, bunch);
    S.ambient.intensity = 1.6;
    life4Name(S, "One lump", [-2.1, -0.5, 0]);
    life4Name(S, "Skin: 1×", [-3.9, 0.6, 0]);
    life4Name(S, "A bunch of air bags", [0, 4.1, 0]);
    n17View(S, [0, 2.4, 11], [0, 1.3, 0], 7, 18);
    const draw = () => {
      const piece = SIDE / n,
        pitch = piece * 1.3,
        span = pitch * (n - 1);
      let c = 0;
      for (let i = 0; i < n; i++)
        for (let j = 0; j < n; j++)
          for (let k = 0; k < n; k++)
            bits.setMatrixAt(
              c++,
              m.compose(
                new T.Vector3(i * pitch - span / 2, j * pitch - span / 2, k * pitch - span / 2),
                new T.Quaternion(),
                new T.Vector3(piece, piece, piece),
              ),
            );
      bits.count = c;
      bits.instanceMatrix.needsUpdate = true;
      rightBar.scale.y = 0.5 * n;
      rightBar.position.y = -0.2 + 0.25 * n;
      barTag.position.set(3.9, -0.2 + 0.5 * n + 0.5, 0);
      barTag.userData.set(`Skin: ${n}×`);
      pieceTag.userData.set(n === 1 ? "Same lump, uncut" : `Cut in ${c} pieces`);
      S.say(
        n === 1
          ? "One lump has only a little skin. Cut it into bits and the skin grows, though there is no more lump."
          : `Cut into ${c} bits, the same lump has ${n} times as much skin. Lungs do this with about 500 million tiny air bags.`,
      );
    };
    S.slider("Cut each side in", [1, 6, n, 1], "", (v) => ((n = v), draw()));
  },
};

// ---- The urge to breathe ---------------------------------------------------------------------------------------------------
// how full each gauge is after `s` seconds of holding the breath, as fractions: [oxygen left, carbon dioxide built up]
// (rounded and rough; a run makes carbon dioxide build up twice as fast)
const n17Held = (s, run) => [1 - 0.12 * simClamp(s / 60), simClamp(0.15 + (s * (run ? 2 : 1)) / 70)];
SIMS["breath-urge"] = {
  title: "Why you must breathe",
  run(S) {
    const { T, scene } = S,
      lungMat = simMat(T, 0xf08a96, 0.5),
      lungs = new T.Group(),
      bars = [0x4fd8ff, 0xb8a6ff, 0xff7a59].map((c, i) =>
        simShape(T, new T.BoxGeometry(0.7, 1, 0.7), c, [0.5 + i * 2.2, 0, 0]),
      );
    let held = 12,
      run = false;
    ["Oxygen", "Carbon dioxide", "Urge to breathe"].forEach((t, i) =>
      life4Name(S, t, [0.5 + i * 2.2, 3.1 + (i % 2) * 0.6, 0]),
    );
    for (const x of [-0.55, 0.55]) {
      const lobe = new T.Mesh(new T.SphereGeometry(0.8, 20, 14), lungMat);
      lobe.position.x = x;
      lobe.scale.set(0.85, 1.35, 0.8);
      lungs.add(lobe);
    }
    lungs.add(simRod(T, [0, 1.1, 0], [0, 2.1, 0], 0.12, simMat(T, 0xd9a0a8, 0.6)));
    lungs.position.set(-2.8, 0.4, 0);
    bars.forEach((b) => {
      const frame = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(0.9, 2.75, 0.9)),
        new T.LineBasicMaterial({ color: 0x8fa0c8 }),
      );
      frame.position.set(b.position.x, 1.175, 0);
      scene.add(frame);
    });
    scene.add(lungs, ...bars);
    S.ambient.intensity = 1.6;
    life4Name(S, "Lungs", [-2.8, -1.2, 0.5]);
    life4Name(S, "Windpipe", [-2.8, 3.0, 0]);
    n17View(S, [0, 1.8, 12], [1.2, 1.2, 0], 8, 20);
    const draw = () => {
      const [air, co2] = n17Held(held, run),
        urge = simClamp((co2 - 0.3) / 0.6);
      [air, co2, urge].forEach((v, i) => {
        bars[i].scale.y = 0.15 + 2.6 * v;
        bars[i].position.y = -0.2 + bars[i].scale.y / 2;
      });
      S.say(
        held < 3
          ? "You just breathed in. Slide the time forward and watch what changes in the blood, and what does not."
          : urge < 0.75
            ? `After ${held} seconds the oxygen has hardly dropped, but carbon dioxide is building up.`
            : "The urge is strong now. It comes from carbon dioxide building up, not from running out of oxygen. Breathe when you feel it.",
      );
    };
    S.slider("Seconds held", [0, 60, held, 1], " s", (v) => ((held = v), draw()));
    S.toggle("After a run", false, (on) => ((run = on), draw()));
    S.frame((dt, t) => {
      lungs.scale.setScalar(held < 1 && !S.calm ? 1 + 0.06 * Math.sin(t * 2.2) : 1);
    });
  },
};

// ---- Worlds that lean ---------------------------------------------------------------------------------------------------------
const N17_WORLDS = [
  { name: "Earth", tilt: 23.4, bands: null },
  { name: "Mars", tilt: 25.2, bands: ["#d9653b", "#b84a2a", "#e8896a"] },
  { name: "Jupiter", tilt: 3.1, bands: ["#d8b08c", "#b9825c", "#efd9bd"] },
  { name: "Uranus", tilt: 97.8, bands: ["#9fe0e8", "#7ccad6", "#b9eef2"] },
];
const n17Bands = (T, colors) =>
  simSkin(T, 256, 128, (g) => {
    for (let i = 0; i < 8; i++) {
      g.fillStyle = colors[i % colors.length];
      g.fillRect(0, i * 16, 256, 16);
    }
  });
SIMS["lean-worlds"] = {
  title: "Worlds that lean",
  run(S) {
    const { T, scene } = S,
      ORBIT = 4.6,
      sunBall = new T.Mesh(new T.SphereGeometry(0.8, 28, 16), new T.MeshBasicMaterial({ color: 0xffc83d })),
      lamp = new T.PointLight(0xffffff, 60, 0, 1.6),
      ring = new T.LineLoop(
        new T.BufferGeometry().setFromPoints(
          Array.from(
            { length: 96 },
            (_, i) => new T.Vector3(ORBIT * Math.cos((i / 96) * 6.2832), 0, ORBIT * Math.sin((i / 96) * 6.2832)),
          ),
        ),
        new T.LineBasicMaterial({ color: 0x5b6b95 }),
      ),
      world = new T.Group(),
      lean = new T.Group(),
      ball = new T.Mesh(new T.SphereGeometry(0.75, 32, 20), simMat(T, 0xffffff, 0.8)),
      pin = simRod(T, [0, -1.35, 0], [0, 1.35, 0], 0.03, simMat(T, 0xe8eefc, 0.5)),
      cap = new T.Mesh(new T.SphereGeometry(0.11, 12, 8), new T.MeshBasicMaterial({ color: 0xffe14f })),
      nameTag = life4Name(S, "", [0, 0, 0]),
      endTag = life4Name(S, "North end", [0, 0, 0]),
      earthSkinMap = earthSkin(T),
      skins = N17_WORLDS.map((w) => (w.bands ? n17Bands(T, w.bands) : earthSkinMap));
    let pick = 0,
      year = 50;
    cap.position.y = 1.35;
    lean.add(ball, pin, cap);
    world.add(lean);
    scene.add(sunBall, lamp, ring, world);
    S.sun.intensity = 0;
    S.ambient.intensity = 0.9;
    life4Name(S, "Sun", [0, 0.1, 1.5]);
    n17View(S, [0, 12.5, 9.5], [0, 0, 1.4], 9, 22);
    const draw = () => {
      const w = N17_WORLDS[pick],
        a = (year / 100) * 2 * Math.PI,
        t = (w.tilt * Math.PI) / 180,
        at = new T.Vector3(ORBIT * Math.cos(a), 0, -ORBIT * Math.sin(a)),
        axis = new T.Vector3(Math.sin(t), Math.cos(t), 0),
        toward = axis.dot(at.clone().negate().normalize()) / Math.sin(Math.min(t, Math.PI / 2));
      world.position.copy(at);
      lean.rotation.z = -t;
      ball.material.map = skins[pick];
      ball.material.needsUpdate = true;
      nameTag.position.copy(at).add(new T.Vector3(0, -0.2, 1.7));
      nameTag.userData.set(`${w.name}: leans ${Math.round(w.tilt)}°`);
      endTag.position.copy(at).add(new T.Vector3(axis.x * 1.35, axis.y * 1.35 + 0.8, 0));
      S.say(
        w.tilt < 6
          ? `${w.name} hardly leans, so it has almost no seasons. The Sun hits it about the same way all year.`
          : toward > 0.6
            ? `Now ${w.name}'s north end leans toward the Sun: summer in the north, long days.`
            : toward < -0.6
              ? `Now ${w.name}'s north end leans away from the Sun: winter in the north, short days.`
              : `Neither end leans toward the Sun now: a time between summer and winter.${w.tilt > 60 ? " On Uranus the extremes last for years." : ""}`,
      );
    };
    S.slider("Around the Sun", [0, 100, year, 1], "%", (v) => ((year = v), draw()));
    S.buttons(N17_WORLDS.map((w, i) => [w.name, () => ((pick = i), draw())]));
    S.frame((dt) => {
      if (!S.calm) ball.rotation.y += dt * 1.2;
    });
  },
};

// ---- Stars turn round the Pole Star ------------------------------------------------------------------------------------------
// a star's place on the sky ball, from how far round (hours of right ascension) and how far from the equator (degrees north)
const n17Star = (T, ra, dec, r) => {
  const a = ra * 15 * (Math.PI / 180),
    d = (dec * Math.PI) / 180;
  return new T.Vector3(r * Math.cos(d) * Math.cos(a), r * Math.cos(d) * Math.sin(a), r * Math.sin(d));
};
// the seven stars of the Saptarishi (the Great Bear's tail and back), in order from the pointers: [hours round, degrees north]
const N17_SEVEN = [
  [11.06, 61.75],
  [11.03, 56.38],
  [11.9, 53.69],
  [12.26, 57.03],
  [12.9, 55.96],
  [13.4, 54.93],
  [13.79, 49.31],
];
SIMS["star-turn"] = {
  title: "Stars turn round the Pole Star",
  run(S) {
    const { T, scene } = S,
      R = 3.7,
      sky = new T.Group(),
      turn = new T.Group(),
      rand = simRandom(5),
      seven = N17_SEVEN.map(([ra, dec]) => n17Star(T, ra, dec, R)),
      pole = n17Star(T, 0, 89.26, R),
      dots = new T.Points(
        new T.BufferGeometry().setFromPoints(
          Array.from({ length: 320 }, () => n17Star(T, rand() * 24, 25 + rand() * 65, R * (0.97 + rand() * 0.06))),
        ),
        new T.PointsMaterial({ color: 0xcfd8ff, size: 0.09 }),
      ),
      line = (pts, color) => new T.Line(new T.BufferGeometry().setFromPoints(pts), new T.LineBasicMaterial({ color })),
      sevenTag = life4Name(S, "Saptarishi", [0, 0, 0]);
    let hour = 0,
      spin = false;
    // each of the seven stars draws a circle round the pole as the night goes on
    for (const [, dec] of N17_SEVEN.filter((_, i) => i % 3 === 0)) {
      const ringR = R * Math.cos((dec * Math.PI) / 180);
      sky.add(
        new T.LineLoop(
          new T.BufferGeometry().setFromPoints(
            Array.from(
              { length: 80 },
              (_, i) =>
                new T.Vector3(
                  ringR * Math.cos((i / 80) * 6.2832),
                  ringR * Math.sin((i / 80) * 6.2832),
                  R * Math.sin((dec * Math.PI) / 180),
                ),
            ),
          ),
          new T.LineBasicMaterial({ color: 0x3d4f80 }),
        ),
      );
    }
    turn.add(
      dots,
      line(
        [0, 1, 2, 3, 0, 3, 4, 5, 6].map((i) => seven[i]),
        0xffe14f,
      ),
      line([seven[1], pole], 0x7be07b),
    );
    for (const p of seven)
      turn.add(simShape(T, new T.SphereGeometry(0.11, 12, 8), 0xffe14f, [p.x, p.y, p.z], { emissive: 0xffe14f }));
    turn.add(
      simShape(T, new T.SphereGeometry(0.17, 14, 10), 0x9fe8ff, [pole.x, pole.y, pole.z], { emissive: 0x9fe8ff }),
    );
    sky.add(turn);
    sky.scale.x = -1; // looking from outside would show the sky reversed: this shows it as you see it from the ground
    scene.add(sky);
    S.ambient.intensity = 1.2;
    const poleTag = life4Name(S, "Pole Star", [0, 0.8, 0]),
      pointTag = life4Name(S, "Pointers", [0, 0, 0]);
    life4Name(S, "Star paths", [-3.1, -2.4, 2.5]);
    n17View(S, [0, 0, 15], [0, 0, 0], 9, 24);
    const draw = () => {
      turn.rotation.z = (-hour * 15 * Math.PI) / 180;
      sky.updateMatrixWorld(true);
      const at = (p) => turn.localToWorld(p.clone());
      sevenTag.position.copy(at(seven[5])).add(new T.Vector3(0.9, 0.7, 0.3));
      pointTag.position.copy(at(seven[1].clone().lerp(seven[0], 0.5))).add(new T.Vector3(-1.2, 0.2, 0.3));
      poleTag.position.set(0, -0.7, R + 0.3);
      S.say(
        hour < 0.5
          ? "Stars look like they turn round one star that stays still, the Pole Star, Dhruva. It marks north. Slide the hours to turn the sky."
          : `${Math.round(hour * 15)}° of turning after ${hour} hours: 15° every hour. The Saptarishi circles Dhruva, and Dhruva stays put.`,
      );
    };
    const clock = S.slider("Hours after dusk", [0, 12, 0, 0.25], " h", (v) => ((hour = v), draw()));
    S.toggle("Turn the sky", false, (on) => (spin = on && !S.calm));
    S.frame((dt) => spin && clock.set((hour + dt * 0.6) % 12));
  },
};
