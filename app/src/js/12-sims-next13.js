/* 3D scenes, group "next13": volcanoes and earthquakes, maps and directions, and orbits (lists: app/content/3d_sims/
   batch05.md, batch07.md and batch08.md). Engine and the way a scene is written: 12-sim-engine.js. Pieces from other files:
   the shared pieces (12-sims-00-shared.js), name tags life4Name and life4Lift (12-sims-life4.js), instanced balls waveDots
   (12-sims-waves.js), elfChosen (12-sims-earthlife.js), LAND, earthSkin, onEarth and DEG (12-sims-seasons.js), n12Globe
   (12-sims-next12.js), sunSlider and sunClockSlider (12-sims-sunsky.js), earthClock (12-sims-earth.js). */

// where the child looks from and at, then the lift that keeps the action clear of the text panel (call it after the name
// tags are made, because it also sizes them)
const n13Look = (S, from, at, lo, hi) => {
  S.camera.position.set(...from);
  S.orbit.target.set(...at);
  S.orbit.minDistance = lo;
  S.orbit.maxDistance = hi;
  life4Lift(S);
};
// a flat cut-out standing upright, from corners [[across, up], …], `deep` thick, its middle at z = 0
const n13Slab = (T, pts, color, deep) =>
  new T.Mesh(
    new T.ExtrudeGeometry(new T.Shape(pts.map(([x, y]) => new T.Vector2(x, y))), {
      depth: deep,
      bevelEnabled: false,
    }).translate(0, 0, -deep / 2),
    simMat(T, color, 0.9),
  );
// "lon,lat lon,lat …" as a list of [lon, lat]
const n13Path = (text) => text.split(" ").map((p) => p.split(",").map(Number));
// name tags on a globe that sits at the middle of the scene: one on the far side is hidden (a tag with userData.off stays
// hidden)
const n13Front = (S, tags) =>
  S.frame(() =>
    tags.forEach(
      (tag) =>
        (tag.visible =
          !tag.userData.off &&
          tag.position.dot(S.camera.position) > 0.3 * tag.position.length() * S.camera.position.length()),
    ),
  );
// the same made-up numbers every time, as a list
const n13Numbers = (seed, count) => {
  const rnd = simRandom(seed);
  return Array.from({ length: count }, rnd);
};
// a line of points that can be drawn again: gives the line and set(points)
const n13Line = (T, color, loop) => {
  const line = new (loop ? T.LineLoop : T.Line)(new T.BufferGeometry(), new T.LineBasicMaterial({ color }));
  line.frustumCulled = false;
  return {
    line,
    set(pts) {
      line.geometry.dispose();
      line.geometry = new T.BufferGeometry().setFromPoints(pts);
    },
  };
};

// ---------- volcanoes: runny or sticky magma ----------
SIMS["runny-sticky-magma"] = {
  title: "Runny or sticky magma",
  run(S) {
    const { T, scene } = S,
      magma = new T.MeshBasicMaterial({ color: 0xff8a2a }),
      chamber = simAt(new T.Mesh(new T.CircleGeometry(1, 40), magma), 0, -1.95, 0.32),
      pipe = simAt(new T.Mesh(new T.PlaneGeometry(0.5, 4.2), magma), 0, 0.5, 0.32),
      bubbles = waveDots(T, 36, 0xffffff, 0.09),
      spray = waveDots(T, 40, 0xffffff, 0.16),
      flows = [-1, 1].map(() => new T.Mesh(new T.CylinderGeometry(0.11, 0.11, 1, 10), magma)),
      dome = simAt(new T.Mesh(new T.SphereGeometry(0.6, 20, 12), magma), 0, 2.6, 0),
      gauge = simShape(T, new T.BoxGeometry(0.4, 1, 0.2), 0xff5a4a, [4.3, 0, 0.5]),
      rnd = n13Numbers(11, 40),
      tags = {
        out: life4Name(S, "ash and rock", [0, 5.6, 0], 0.62),
        lava: life4Name(S, "lava", [-3.2, 1.6, 0.4], 0.62),
        squeeze: life4Name(S, "gas squeeze", [3.9, 0.6, 0.5], 0.55),
      },
      a = new T.Vector3(),
      b = new T.Vector3();
    chamber.scale.set(1.9, 0.8, 1);
    scene.add(
      simShape(T, new T.BoxGeometry(10, 3, 0.6), 0x8a6a4a, [0, -1.5, 0]),
      n13Slab(
        T,
        [
          [-4.4, 0],
          [-0.6, 2.6],
          [0.6, 2.6],
          [4.4, 0],
        ],
        0x6b5a4a,
        0.6,
      ),
      chamber,
      pipe,
      bubbles,
      spray,
      dome,
      gauge,
      ...flows,
    );
    life4Name(S, "magma", [1.3, -1.7, 0.5], 0.62);
    life4Name(S, "gas bubbles", [-1.9, 0.7, 0.5], 0.55);
    life4Name(S, "vent", [1.1, 1.7, 0.5], 0.55);
    life4Name(S, "rock", [-3.8, -1.2, 0.5], 0.55);
    n13Look(S, [0, 2.2, 15.5], [0, 1.2, 0], 8, 24);
    let sticky = 0.85,
      gas = 0.8,
      clock = 0;
    // how hard the trapped gas squeezes (0 to 1), how big the blast is, and how high a fountain of runny lava plays
    const state = () => {
      const squeeze = sticky * gas,
        blast = sticky > 0.5 ? simSpan(squeeze, 0.3, 0.9) : 0;
      return { squeeze, blast, fountain: sticky <= 0.5 ? simSpan(gas, 0.5, 1) : 0 };
    };
    const place = () => {
      const { blast, fountain } = state(),
        rise = 0.05 + 0.45 * (1 - sticky) ** 2;
      for (let i = 0; i < 36; i++) {
        const p = (i / 36 + rnd[i] + clock * rise) % 1,
          y = -2.5 + p * 5.1;
        if (i > 5 + gas * 30) bubbles.userData.put(i, 0, -99, 0, 0.001);
        else bubbles.userData.put(i, (rnd[i] - 0.5) * (y < -1.5 ? 2.6 : 0.3), y, 0.4, 0.5 + p * (0.5 + 1.5 * sticky));
      }
      bubbles.userData.done();
      for (let i = 0; i < 40; i++) {
        const p = (i / 40 + clock * 0.25) % 1,
          side = rnd[i] - 0.5;
        if (blast)
          spray.userData.put(i, side * (0.6 + 3.2 * p) * (0.5 + blast), 2.7 + (0.9 + 1.2 * blast) * p, 0, 0.6 + p);
        else if (fountain)
          spray.userData.put(i, side * 1.8 * p, 2.7 + (0.5 + 0.7 * fountain) * 4 * p * (1 - p), 0, 0.5);
        else spray.userData.put(i, 0, -99, 0, 0.001);
      }
      spray.userData.done();
    };
    const draw = () => {
      const { squeeze, blast, fountain } = state(),
        run = 0.15 + 0.85 * (1 - sticky),
        tall = 0.2 + 2.6 * squeeze;
      // runny magma is hotter and brighter, sticky magma cooler and darker
      magma.color.setHSL(0.04 + 0.06 * (1 - sticky), 1, 0.42 + 0.14 * (1 - sticky));
      spray.material.color.set(blast ? 0x9a9a9a : 0xffb347);
      flows.forEach((flow, i) => {
        const dir = i ? 1 : -1;
        flow.visible = !blast;
        simLay(T, flow, a.set(dir * 0.6, 2.62, 0.36), b.set(dir * (0.6 + 3.8 * run), 2.66 - 2.6 * run, 0.36));
      });
      dome.visible = sticky > 0.6 && !blast;
      dome.scale.set(1, 0.4 + 0.5 * sticky, 0.5);
      gauge.scale.y = tall;
      gauge.position.y = -2.9 + tall / 2;
      tags.squeeze.position.y = -2.9 + tall + 0.45;
      tags.lava.visible = !blast;
      tags.lava.position.set(-(1.2 + 3.8 * run), 3.1 - 2.6 * run, 0.4);
      tags.out.visible = !!(blast || fountain || dome.visible);
      tags.out.userData.set(blast ? "ash and rock" : fountain ? "lava fountain" : "lava dome");
      tags.out.position.y = blast ? 3.7 + 1.1 * blast : fountain ? 3.9 + 0.6 * fountain : 3.6;
      place();
      S.say(
        blast
          ? "Sticky magma (cooler, with more silica) traps the gas. The squeeze builds until it blasts rock and ash high, as at Krakatau in 1883. A simple model."
          : dome.visible
            ? "Sticky magma with little gas oozes out slowly and piles up as a dome over the vent. A simple model."
            : fountain
              ? "Runny magma lets a lot of gas rush out, and the gas throws up a fountain of lava, as in Hawaii. A simple model."
              : "Runny magma: the gas bubbles slip out easily, so lava pours out and runs far. The Deccan's lava floods were like this. A simple model.",
      );
    };
    S.slider("Sticky", [0, 100, 85, 5], "%", (v) => ((sticky = v / 100), draw()));
    S.slider("Gas", [0, 100, 80, 5], "%", (v) => ((gas = v / 100), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      place();
    });
  },
};

// ---------- volcanoes and earthquakes: India's journey ----------
// the Indian land as it lies today, [lon, lat] corners: coast in the south, the Himalaya's line in the north (a land
// mass, with no country's border on it)
const N13_INDIA = n13Path("68,24 72,34 80,30 92,27 92,22 88,22 80,15 77,8 72,20");
const N13_DECCAN = n13Path("73,21 77,23 80,20 78,17 74,16");
// the rest of Gondwana round the Indian land, as one rough round patch (its true outline is not drawn)
const N13_GONDWANA = Array.from({ length: 16 }, (_, i) => {
  const lat = 22 + 24 * Math.sin(i * 0.3927);
  return [79 + (24 * Math.cos(i * 0.3927)) / Math.cos((lat * Math.PI) / 180), lat]; // DEG is not made yet
});
const N13_PEAKS = n13Path("73,33.5 76,32 79,30.5 83,29.2 87,28.2 91,27.3");
// where the middle of the Indian land was: [million years ago, lat, lon, how far it was turned in degrees]. A best
// estimate, rounded from published reconstructions
const N13_ROUTE = n13Path("180,-45,42,-50 130,-44,45,-45 88,-32,52,-35 66,-18,60,-25 50,10,72,-10 0,22,79,0");
const n13Route = (ago) => {
  const i = Math.max(
      1,
      N13_ROUTE.findIndex((r) => r[0] <= ago),
    ),
    [from, to] = [N13_ROUTE[i - 1], N13_ROUTE[i]],
    k = (from[0] - ago) / (from[0] - to[0]);
  return [1, 2, 3].map((n) => simMix(from[n], to[n], k));
};
// a place of the Indian land ([lon, lat] today) where it was when the land's middle was at `spot` ([lat, lon, turn])
const n13Carried = (T, [lon, lat], [midLat, midLon, turn], r) => {
  const mid = onEarth(T, midLat, midLon, 1),
    north = onEarth(T, midLat + 1, midLon, 1)
      .sub(mid)
      .normalize(),
    east = onEarth(T, midLat, midLon + 1, 1)
      .sub(mid)
      .normalize(),
    e = (lon - 79) * DEG * Math.cos(lat * DEG),
    n = (lat - 22) * DEG,
    [c, s] = [Math.cos(turn * DEG), Math.sin(turn * DEG)];
  return mid
    .addScaledVector(east, e * c - n * s)
    .addScaledVector(north, e * s + n * c)
    .normalize()
    .multiplyScalar(r);
};
// a patch of land on the globe, as a fan of triangles round its first corner
const n13Patch = (T, corners, color) => {
  const geo = new T.BufferGeometry();
  geo.setAttribute("position", new T.BufferAttribute(new Float32Array(corners * 3), 3));
  geo.setIndex(Array.from({ length: corners - 1 }, (_, i) => [0, 1 + ((i + 1) % (corners - 1)), 1 + i]).flat());
  const mesh = new T.Mesh(geo, new T.MeshBasicMaterial({ color, side: T.DoubleSide }));
  mesh.frustumCulled = false;
  return mesh;
};
const n13PatchSet = (patch, pts) => {
  pts.forEach((p, i) => patch.geometry.attributes.position.setXYZ(i, p.x, p.y, p.z));
  patch.geometry.attributes.position.needsUpdate = true;
};
SIMS["ride-indian-plate"] = {
  title: "Ride the Indian plate",
  run(S) {
    const { T, scene } = S,
      R = 2.2,
      cv = document.createElement("canvas"),
      g = cv.getContext("2d"),
      skin = new T.CanvasTexture(cv),
      xy = ([lon, lat]) => [((lon + 180) / 360) * 1024, ((90 - lat) / 180) * 512],
      india = n13Patch(T, N13_INDIA.length + 1, 0xe0a63c),
      deccan = n13Patch(T, N13_DECCAN.length + 1, 0x8c2f1c),
      gondwana = n13Patch(T, N13_GONDWANA.length + 1, 0x5a9a58),
      peaks = waveDots(T, N13_PEAKS.length, 0xffffff, 0.07),
      pins = waveDots(T, 3, 0xff3b30, 0.06),
      tags = {
        india: life4Name(S, "Indian land", [0, 0, 0], 0.5),
        gondwana: life4Name(S, "Gondwana", [0, 0, 0], 0.5),
        deccan: life4Name(S, "Deccan lava", [0, 0, 0], 0.42),
        himalaya: life4Name(S, "Himalaya", [0, 0, 0], 0.55),
        asia: life4Name(S, "Asia", [0, 0, 0], 0.62),
        africa: life4Name(S, "Africa", [0, 0, 0], 0.62),
        island: life4Name(S, "Madagascar", [0, 0, 0], 0.45),
        bhuj: life4Name(S, "Bhuj 2001", [0, 0, 0], 0.45),
        barren: life4Name(S, "Barren Island", [0, 0, 0], 0.45),
        wave: life4Name(S, "2004 quake", [0, 0, 0], 0.45),
      };
    cv.width = 1024;
    cv.height = 512;
    scene.add(new T.Mesh(new T.SphereGeometry(R, 64, 40), simMat(T, 0xffffff, 0.9, { map: skin })), india, deccan);
    scene.add(peaks, pins, gondwana);
    tags.asia.position.copy(onEarth(T, 47, 92, R * 1.12));
    tags.africa.position.copy(onEarth(T, 4, 30, R * 1.12));
    tags.island.position.copy(onEarth(T, -24, 31, R * 1.12));
    tags.bhuj.position.copy(onEarth(T, 24, 60, R * 1.14));
    tags.barren.position.copy(onEarth(T, 15, 104, R * 1.14));
    tags.wave.position.copy(onEarth(T, -3, 100, R * 1.14));
    [
      [23.4, 70.2],
      [12.3, 93.9],
      [3.3, 95.9],
    ].forEach(([lat, lon], i) => pins.userData.put(i, ...onEarth(T, lat, lon, R * 1.06).toArray()));
    pins.userData.done();
    const eye = onEarth(T, -9, 66, 8.8);
    n13Look(S, eye.toArray(), [0, 0, 0], 5, 16);
    n13Front(S, Object.values(tags));
    let pushed = -1;
    // the sea and the land, with Asia's soft southern edge `push` degrees further south than today (before India squeezed
    // it north). Only that edge and the Indian land are moved; the other lands are drawn where they are today
    const paint = (push) => {
      if (push === pushed) return;
      pushed = push;
      g.fillStyle = "#2a62b8";
      g.fillRect(0, 0, 1024, 512);
      g.fillStyle = "#5a9a58";
      const asia = LAND[0]
        .filter(([lon, lat]) => !(lon > 70 && lon < 90 && lat > 5 && lat < 23))
        .flatMap((p) =>
          p[0] === 92 && p[1] === 22
            ? [p, [92 - push / 2, 27 - push], [80 - push / 2, 30 - push], [72 - push / 2, 34 - push]]
            : [p],
        );
      for (const poly of [asia, ...LAND.slice(1), n13Path("44,-16 50,-13 50,-22 45,-25 43,-21")]) {
        g.beginPath();
        poly.forEach((p, i) => (i ? g.lineTo(...xy(p)) : g.moveTo(...xy(p))));
        g.closePath();
        g.fill();
      }
      skin.needsUpdate = true;
    };
    const draw = (ago) => {
      const spot = n13Route(ago),
        grown = simSpan(ago, 52, 0),
        today = ago < 1;
      paint(Math.round(Math.min(ago, 50) * 0.48) / 2);
      n13PatchSet(
        india,
        [[79, 22], ...N13_INDIA].map((p) => n13Carried(T, p, spot, R * 1.045)),
      );
      n13PatchSet(
        deccan,
        [[76.5, 19.5], ...N13_DECCAN].map((p) => n13Carried(T, p, spot, R * 1.053)),
      );
      deccan.visible = ago <= 66;
      n13PatchSet(
        gondwana,
        [[79, 22], ...N13_GONDWANA].map((p) => n13Carried(T, p, spot, R * 1.035)),
      );
      gondwana.visible = ago > 130;
      tags.gondwana.position.copy(n13Carried(T, [79, 40], spot, R * 1.14));
      tags.gondwana.userData.off = ago <= 130;
      N13_PEAKS.forEach((p, i) =>
        peaks.userData.put(i, ...n13Carried(T, p, spot, R * 1.06).toArray(), grown ? 0.5 + grown : 0.001),
      );
      peaks.userData.done();
      pins.visible = today;
      tags.india.position.copy(n13Carried(T, today ? [76, 0] : [99, 12], spot, R * 1.16));
      tags.deccan.position.copy(n13Carried(T, [60, 17], spot, R * 1.14));
      tags.himalaya.position.copy(n13Carried(T, [97, 33], spot, R * 1.14));
      tags.deccan.userData.off = ago > 66 || today;
      tags.himalaya.userData.off = !grown;
      tags.island.userData.off = ago < 60 || ago > 130;
      tags.bhuj.userData.off = tags.barren.userData.off = tags.wave.userData.off = !today;
      S.say(
        ago > 130
          ? `${ago} million years ago the Indian land is part of Gondwana, far in the south. Gondwana is a rough patch here, and India's place a best estimate from old rocks.`
          : ago > 88
            ? `${ago} million years ago Gondwana has cracked apart. The Indian land still travels with Madagascar. A best estimate.`
            : ago > 66
              ? `${ago} million years ago the Indian land has left Madagascar and races north at more than 15 cm a year, three times today's speed.`
              : ago > 52
                ? `${ago} million years ago floods of runny lava have covered the west: the Deccan Traps. The land still races north across the sea.`
                : today
                  ? "Today the plate still moves north-east about 5 cm a year. The Himalaya still rise, and the push brings earthquakes. Barren Island is India's one active volcano."
                  : `${ago} million years ago India has met Asia (most say 50 to 55 million years ago, some 35). The rock between crumples up into the Himalaya.`,
      );
    };
    const time = sunSlider(
      S,
      "Million years ago",
      [0, 180, 114, 1],
      (v) => String(180 - v),
      (v) => draw(180 - v),
    );
    S.buttons(
      [
        ["Gondwana", 180],
        ["Deccan", 66],
        ["Meets Asia", 50],
        ["Today", 0],
      ].map(([name, ago]) => [name, () => time.set(180 - ago)]),
    );
  },
};

// ---------- volcanoes and earthquakes: dots that make lines ----------
// the belts where plates meet, as [lon, lat] paths (drawn roughly, from the well-known plate map), with how many quake
// dots each gets and whether its quakes can be very big (where one plate dives or two lands collide)
const N13_BELTS = [
  [150, 1, "-74,-48 -72,-30 -71,-18 -79,-5 -80,2 -86,11 -98,16 -106,20 -116,32 -125,41 -128,50 -138,58 -150,60"],
  [150, 1, "-150,60 -165,54 -180,51 -195,52 -200,56 -205,50 -215,42 -218,35 -216,25 -214,14 -233,10 -235,2 -220,-4"],
  [80, 1, "-220,-4 -205,-7 -193,-15 -188,-21 -178,-17 -174,-20 -177,-30 -182,-38 -188,-45"],
  [90, 1, "96,3 101,-4 106,-8 115,-9.5 124,-9 130,-6"],
  [
    130,
    1,
    "96,3 93,10 94,20 96,27 88,28 80,30 74,34 70,36 62,28 56,27 50,31 45,36 40,39 33,38 27,37 21,39 14,42 8,37 -5,36",
  ],
  [50, 0, "-18,66 -30,55 -29,45 -42,30 -45,15 -30,2 -15,-2 -13,-20 -15,-40 0,-54"],
  [40, 0, "0,-54 25,-52 45,-40 58,-30 70,-26 68,-8 60,4 57,12 50,13 43,12"],
  [20, 0, "42,12 39,8 36,2 35,-6 34,-14"],
  [30, 0, "70,-26 78,-38 96,-47 120,-50 145,-58 165,-62"],
  [30, 0, "-108,22 -104,8 -103,-5 -112,-25 -112,-42 -130,-55 -165,-62 -195,-62"],
].map(([dots, big, path]) => ({ dots, big, path: n13Path(path) }));
// real earthquakes that lie far from any plate edge: [lat, lon]
const N13_INSIDE = n13Path("18.1,76.6 17.4,73.8 23.4,70.2 36.6,-89.6 39.6,118.2 -19.8,134");
// real volcanoes: [lat, lon]. The last seven stand over hot spots, away from the plate edges
const N13_VOLCANOES = n13Path(
  "-0.7,-78.4 -39.4,-71.9 -16.3,-70.9 19,-98.6 14.5,-90.9 46.2,-122.2 46.9,-121.8 60.5,-152.7 54.8,-164 56,160.6 35.4,138.7 31.6,130.7 13.3,123.7 15.1,120.4 -7.5,110.4 -6.1,105.4 3.2,98.4 -8.2,118 12.3,93.9 -4.3,152.2 -19.5,169.4 -39.3,175.6 -20.5,-175.4 -77.5,167.2 37.7,15 40.8,14.4 36.4,25.4 64,-19.7 63.6,-19.6 -37.1,-12.3 38.5,-28.4 -1.5,29.2 -2.8,35.9 13.6,40.7 16.7,-62.2 14.8,-61.2 19.4,-155.3 19.5,-155.6 -21.2,55.7 44.4,-110.7 28.3,-16.6 4.2,9.2 -0.4,-91.5",
);
// the quake dots: [lat, lon, size] drawn along the belts (a sketch of where quakes happen, not a list of real ones),
// many small and few large, and the real ones inside plates
const n13Quakes = () => {
  const rnd = simRandom(29),
    list = N13_INSIDE.map(([lat, lon]) => [lat, lon, 6.3]);
  for (const { dots, big, path } of N13_BELTS)
    for (let i = 0; i < dots; i++) {
      const at = rnd() * (path.length - 1),
        n = Math.floor(at),
        k = at - n,
        wide = (rnd() + rnd() + rnd() - 1.5) * (big ? 5 : 2.5);
      list.push([
        simMix(path[n][1], path[n + 1][1], k) + wide,
        simMix(path[n][0], path[n + 1][0], k) + (rnd() - 0.5) * 3,
        5 + Math.min(big ? 4.2 : 1.6, -Math.log10(rnd() + 1e-4) * (big ? 1 : 0.6)),
      ]);
    }
  return list;
};
const N13_REGIONS = [
  [
    "India",
    80,
    "India has many quakes along the Himalaya, where its plate pushes into Asia, but almost no volcanoes: Barren Island is the only active one.",
  ],
  [
    "Pacific",
    150,
    "The rim of the Pacific is the Ring of Fire: most of the world's quakes, and about three in four of the active volcanoes on land.",
  ],
  [
    "Hawaii",
    -155,
    "Hawaii breaks the rule: volcanoes in the middle of a plate, over a hot spot deep below. A few quakes break the rule too.",
  ],
  [
    "Americas",
    -85,
    "Along the west of the Americas a sea plate dives under the land, so quakes and volcanoes make one long line.",
  ],
  [
    "Atlantic",
    -25,
    "Down the middle of the Atlantic two plates pull apart. Small quakes mark the long ridge, and Iceland sits right on it.",
  ],
  [
    "Africa",
    30,
    "East Africa is slowly splitting along the Rift Valley, with volcanoes beside it. Further north, Africa pushes into Europe.",
  ],
];
SIMS["quake-dots-lines"] = {
  title: "Dots that make lines",
  run(S) {
    const { T } = S,
      R = 2.2,
      g = n12Globe(S, R),
      list = n13Quakes().map(([lat, lon, size]) => [onEarth(T, lat, lon, R * 1.008).toArray(), size]),
      quakes = waveDots(T, list.length, 0xffe14d, 1),
      volcanoes = waveDots(T, N13_VOLCANOES.length, 0xff4a3a, 0.05),
      edges = new T.Group(),
      tags = [
        [life4Name(S, "Ring of Fire", [0, 0, 0], 0.55), 38, 152],
        [life4Name(S, "Himalaya", [0, 0, 0], 0.5), 37, 84],
        [life4Name(S, "Deccan: old lava", [0, 0, 0], 0.45), 13, 74],
        [life4Name(S, "Hawaii: hot spot", [0, 0, 0], 0.5), 12, -155],
        [life4Name(S, "Iceland", [0, 0, 0], 0.5), 70, -19],
        [life4Name(S, "ridge under sea", [0, 0, 0], 0.5), -8, -14],
        [life4Name(S, "Rift Valley", [0, 0, 0], 0.5), -6, 40],
      ];
    N13_VOLCANOES.forEach(([lat, lon], i) => volcanoes.userData.put(i, ...onEarth(T, lat, lon, R * 1.012).toArray()));
    volcanoes.userData.done();
    for (const { path } of N13_BELTS) {
      const edge = n13Line(T, 0x6fe0ff);
      edge.set(path.map(([lon, lat]) => onEarth(T, lat, lon, R * 1.006)));
      edges.add(edge.line);
    }
    g.globe.add(quakes, volcanoes, edges);
    life4Name(S, "yellow = quake", [-4.1, 1.5, 0], 0.5);
    life4Name(S, "red = volcano", [-4.1, 1.0, 0], 0.5);
    const edgeKey = life4Name(S, "blue = plate edge", [-4.0, 0.5, 0], 0.45),
      sample = life4Name(S, "sample, not live", [4.0, 1.5, 0], 0.45);
    n13Look(S, [0, 1.6, 9.8], [0, 0, 0], 6, 16);
    let lon = 80,
      least = 5,
      chips = [];
    const draw = () => {
      const region = N13_REGIONS.reduce((best, r) =>
        Math.abs(((lon - r[1] + 540) % 360) - 180) < Math.abs(((lon - best[1] + 540) % 360) - 180) ? r : best,
      );
      g.turn(lon);
      list.forEach(([at, size], i) => quakes.userData.put(i, ...at, size < least ? 0.001 : 0.02 + 0.016 * (size - 5)));
      quakes.userData.done();
      tags.forEach(([tag, lat, at]) => g.put(tag, lat, at, 1.1));
      sample.visible = quakes.visible;
      elfChosen(chips, N13_REGIONS.indexOf(region));
      S.say(
        least > 5
          ? `Only quakes of size ${least} and up. Each step up in size has about ten times fewer quakes; the biggest lie where plates dive or collide.`
          : region[2],
      );
    };
    const turn = S.slider("Turn the globe", [-180, 180, lon, 5], "°", (v) => ((lon = v), draw())),
      size = S.slider("Quake size from", [5, 8, 5, 0.5], "", (v) => ((least = v), draw()));
    chips = S.buttons(N13_REGIONS.map(([name, at]) => [name, () => (size.set(5), turn.set(at))]));
    S.toggle("Quakes", true, (on) => ((quakes.visible = on), draw()));
    S.toggle("Volcanoes", true, (on) => (volcanoes.visible = on));
    S.toggle("Plate edges", false, (on) => (edges.visible = edgeKey.visible = on));
  },
};

// ---------- earthquakes: every building has its own beat ----------
const N13_TOWERS = [2, 5, 10, 20]; // floors; the rough rule is a tenth of a second of sway time for each floor
const N13_DAMPING = 0.08; // how quickly a tower's swaying dies away (a round figure for the model)
// how far the top of a tower sways (for a ground that moves 1 each way) and how far behind the ground it lags, when the
// tower's own sway time is `own` and the ground shakes once every `beat` seconds
const n13Sway = (own, beat) => {
  const r = own / beat,
    drag = 2 * N13_DAMPING * r;
  return { reach: (r * r) / Math.hypot(1 - r * r, drag), lag: Math.atan2(drag, 1 - r * r) };
};
SIMS["shake-towers"] = {
  title: "Every building has its own beat",
  run(S) {
    const { T, scene } = S,
      FLOOR = 0.2,
      ground = simShape(T, new T.BoxGeometry(10, 0.3, 2), 0x8a6a4a, [0, -0.15, 0]),
      towers = N13_TOWERS.map((floors, j) => {
        const mat = simMat(T, 0xcfd8e6, 0.6),
          x = -3.75 + j * 2.5;
        return {
          floors,
          x,
          mat,
          boxes: Array.from({ length: floors }, (_, i) => {
            const box = new T.Mesh(new T.BoxGeometry(1.1, FLOOR * 0.86, 1.1), mat);
            box.position.set(x, (i + 0.5) * FLOOR, 0);
            scene.add(box);
            return box;
          }),
          tag: life4Name(S, `${floors} floors`, [x, floors * FLOOR + 0.4, 0], 0.5),
        };
      }),
      most = life4Name(S, "sways most", [0, 0, 0], 0.55),
      calm = new T.Color(0xcfd8e6),
      hot = new T.Color(0xff4a3a);
    scene.add(ground);
    life4Name(S, "ground shakes", [0, -0.75, 1], 0.55);
    n13Look(S, [0, 2.8, 12.5], [0, 2.1, 0], 7, 20);
    let beat = 1,
      strength = 6,
      braced = false,
      lead = 2, // which tower sways most
      clock = 0;
    const own = (tower) => (braced && tower.floors === 10 ? 0.6 : tower.floors * 0.1);
    const place = () => {
      const phase = (clock * 2 * Math.PI) / (beat * 3), // drawn three times slower than life, so the eye can follow
        push = 0.02 * strength,
        base = S.calm ? 0 : push * Math.sin(phase);
      ground.position.x = base;
      for (const tower of towers) {
        const { reach, lag } = n13Sway(own(tower), beat),
          tall = tower.floors * FLOOR,
          top = Math.min(push * reach, 0.3 * tall) * (S.calm ? 1 : Math.sin(phase - lag));
        tower.boxes.forEach((box, i) => (box.position.x = tower.x + base + top * ((i + 1) / tower.floors) ** 1.5));
        tower.tag.position.x = tower.x + base + top;
      }
      most.position.x = towers[lead].tag.position.x;
    };
    const draw = () => {
      const reaches = towers.map((tower) => n13Sway(own(tower), beat).reach),
        best = reaches.indexOf(Math.max(...reaches)),
        tower = towers[best];
      towers.forEach((t, j) =>
        t.mat.color.copy(calm).lerp(hot, simClamp((0.02 * strength * reaches[j]) / (0.3 * t.floors * FLOOR))),
      );
      towers[2].tag.userData.set(braced ? "10, stiff walls" : "10 floors");
      most.visible = reaches[best] > 2;
      lead = best;
      most.position.y = tower.tag.position.y + 0.55;
      place();
      S.say(
        reaches[best] > 2
          ? `Ground beat: ${beat} s. The ${tower.floors}-floor tower's own sway time is about ${+own(tower).toFixed(1)} s, so every push adds to the last and it sways most. Real buildings are not this simple.`
          : `No tower's own beat matches a ground beat of ${beat} s, so none sways much. Short is not always safe: a quick beat catches short buildings.`,
      );
    };
    S.slider("Ground beat", [0.2, 2.5, 1, 0.05], " s", (v) => ((beat = v), draw()));
    S.slider("Strength", [1, 10, 6, 1], "", (v) => ((strength = v), draw()));
    S.toggle("Stiff walls on 10", false, (on) => ((braced = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      place();
    });
  },
};

// ---------- earthquakes: sand that turns liquid ----------
SIMS["liquid-sand"] = {
  title: "Sand that turns liquid",
  run(S) {
    const { T, scene } = S,
      COLS = 14,
      ROWS = 8,
      land = new T.Group(),
      grains = waveDots(T, COLS * ROWS, 0xe3bf78, 0.115),
      water = simAt(
        new T.Mesh(
          new T.PlaneGeometry(4.2, 1),
          new T.MeshBasicMaterial({ color: 0x4fa8ff, transparent: true, opacity: 0.85 }),
        ),
        -2.5,
        0,
        0.27,
      ),
      puddle = simShape(T, new T.BoxGeometry(4.2, 0.08, 0.6), 0x3f8fe0, [-2.5, 0.04, 0.1]),
      house = (x) => {
        const home = new T.Group(),
          roof = simShape(T, new T.ConeGeometry(0.95, 0.5, 4), 0xc0503a, [0, 1.05, 0]);
        roof.rotation.y = Math.PI / 4;
        home.add(simShape(T, new T.BoxGeometry(1.3, 0.8, 0.9), 0xf2e2c0, [0, 0.4, 0]), roof);
        home.position.x = x;
        land.add(home);
        return home;
      },
      onSand = house(-1.9),
      rnd = n13Numbers(5, COLS * ROWS),
      tags = {
        sinks: life4Name(S, "sinks and tips", [-1.9, 2.0, 0], 0.55),
        up: life4Name(S, "puddle", [-5.5, 0.15, 0.5], 0.5),
        water: life4Name(S, "water", [-5.5, 0, 0.5], 0.5),
      };
    house(2.5);
    land.add(
      simShape(T, new T.BoxGeometry(4.2, 2.6, 0.5), 0x7a5c3a, [-2.5, -1.3, 0]),
      simShape(T, new T.BoxGeometry(4.2, 2.6, 0.5), 0x8d8f96, [2.5, -1.3, 0]),
      grains,
      water,
      puddle,
    );
    scene.add(land);
    life4Name(S, "loose sand", [-3.8, 0.5, 0.5], 0.55);
    life4Name(S, "solid rock", [2.5, -1.3, 0.5], 0.55);
    life4Name(S, "only shakes", [2.5, 2.0, 0], 0.55);
    n13Look(S, [0, 1.2, 12.5], [0, -0.3, 0], 7, 20);
    let shake = 7,
      wet = 80,
      sunk = 0,
      clock = 1;
    // how far the wet grains have lost their grip on one another (0 to 1)
    const loose = () => simSpan(shake, 3, 8) * simSpan(wet, 50, 95);
    const place = () => {
      const free = loose(),
        level = -2.6 + (wet / 100) * 2.6,
        jolt = S.calm ? 0 : shake * 0.006;
      land.position.x = jolt * Math.sin(clock * 26);
      for (let i = 0; i < COLS * ROWS; i++) {
        const x = -4.45 + 0.3 * (i % COLS),
          y = -0.2 - 0.3 * Math.floor(i / COLS),
          adrift = y < level ? free : 0;
        grains.userData.put(
          i,
          x + adrift * 0.07 * Math.sin(clock * 5 + rnd[i] * 40),
          y + adrift * 0.07 * Math.cos(clock * 4 + rnd[i] * 70),
          0.42,
        );
      }
      grains.userData.done();
      onSand.position.y = -0.95 * sunk;
      onSand.rotation.z = 0.28 * sunk;
      tags.sinks.position.set(-1.9, 2.0 - 0.95 * sunk, 0);
    };
    const draw = () => {
      const free = loose();
      if (S.calm) sunk = Math.max(sunk, free);
      water.scale.y = Math.max(0.01, (wet / 100) * 2.6);
      water.position.y = -2.6 + water.scale.y / 2;
      tags.water.position.y = Math.min(-0.55, -2.6 + water.scale.y);
      tags.water.visible = wet > 4;
      puddle.visible = tags.up.visible = free > 0.15;
      tags.sinks.visible = sunk > 0.1 || free > 0.1;
      place();
      S.say(
        free > 0.1
          ? "Shaking jostles the water-filled grains apart. For a moment the water carries the load: the sand flows, water comes up, and the house sinks. On rock the house only shakes."
          : sunk > 0.1
            ? "The sand is firm again, but the house stays sunk and tipped, as blocks of flats did in Niigata, Japan, in 1964."
            : wet < 50 && shake > 3
              ? "Dry sand: the grains keep pressing on one another and hold the house up. Only loose sand full of water turns liquid."
              : "Gentle shaking: the grains still touch and carry the house. Try strong shaking with sand full of water.",
      );
    };
    S.slider("Shaking", [0, 10, shake, 1], "", (v) => ((shake = v), draw()));
    S.slider("Water in sand", [0, 100, wet, 5], "%", (v) => ((wet = v), draw()));
    S.buttons([["New house", () => ((sunk = 0), draw())]]);
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      const before = sunk > 0.1;
      sunk = Math.min(1, Math.max(sunk, Math.min(loose(), sunk + dt * 0.25)));
      if (before !== sunk > 0.1) draw();
      else place();
    });
  },
};

// ---------- maps and directions: the Sun compass ----------
const N13_WINDS = ["north", "north-east", "east", "south-east", "south", "south-west", "west", "north-west"];
const n13Wind = (deg) => N13_WINDS[Math.round((((deg % 360) + 360) % 360) / 45) % 8];
// the Sun's tilt north (+) or south (−) of the sky's middle line on three days of the year
const N13_SUN_DAYS = [
  ["March", 0],
  ["June", 23.4],
  ["December", -23.4],
];
// where the Sun stands for a place 20° north of the equator (the middle of India): [east, up, north], each from −1 to 1
const n13SunAt = (hour, tilt) => {
  const lat = 20 * DEG,
    dec = tilt * DEG,
    turn = (hour - 12) * 15 * DEG;
  return [
    -Math.cos(dec) * Math.sin(turn),
    Math.sin(lat) * Math.sin(dec) + Math.cos(lat) * Math.cos(dec) * Math.cos(turn),
    Math.cos(lat) * Math.sin(dec) - Math.sin(lat) * Math.cos(dec) * Math.cos(turn),
  ];
};
SIMS["sun-compass"] = {
  title: "The Sun compass",
  run(S) {
    const { T, scene } = S,
      FAR = 4.6,
      child = new T.Group(),
      sun = new T.Mesh(new T.SphereGeometry(0.4, 24, 16), new T.MeshBasicMaterial({ color: 0xffd23f })),
      path = n13Line(T, 0xffd23f),
      shadow = simAt(
        new T.Mesh(
          new T.PlaneGeometry(0.5, 1).rotateX(-Math.PI / 2).translate(0, 0, -0.5),
          new T.MeshBasicMaterial({ color: 0x1c2a1c, transparent: true, opacity: 0.55 }),
        ),
        0,
        0.02,
        0,
      ),
      arm = (side, color) => {
        const limb = simShape(T, new T.CapsuleGeometry(0.1, 0.9, 4, 10), color, [side * 0.75, 1.25, 0]);
        limb.rotation.z = Math.PI / 2;
        return limb;
      },
      tags = {
        sun: life4Name(S, "Sun", [0, 0, 0], 0.62),
        rise: life4Name(S, "sunrise", [0, 0, 0], 0.5),
        right: life4Name(S, "right hand", [0, 0, 0], 0.5),
        left: life4Name(S, "left hand", [0, 0, 0], 0.5),
        front: life4Name(S, "front", [0, 0, 0], 0.5),
      },
      spot = new T.Vector3();
    child.add(
      simShape(T, new T.CapsuleGeometry(0.3, 0.9, 4, 12), 0x7a4fd0, [0, 0.85, 0]),
      simShape(T, new T.SphereGeometry(0.3, 20, 14), 0xc98d5e, [0, 1.85, 0]),
      simShape(T, new T.ConeGeometry(0.09, 0.3, 10).rotateX(-Math.PI / 2), 0xc98d5e, [0, 1.85, -0.35]),
      arm(1, 0xff5a4a),
      arm(-1, 0x4fb0ff),
    );
    scene.add(
      simShape(T, new T.CylinderGeometry(FAR, FAR, 0.3, 48), 0x6aa35a, [0, -0.15, 0]),
      child,
      sun,
      path.line,
      shadow,
    );
    [
      ["N", 0, -1],
      ["E", 1, 0],
      ["S", 0, 1],
      ["W", -1, 0],
    ].forEach(([name, x, z]) => life4Name(S, name, [x * (FAR + 0.4), 0.35, z * (FAR + 0.4)], 0.9));
    n13Look(S, [0, 7, 12.5], [0, 1.6, 0], 7, 20);
    let hour = 7,
      facing = 0,
      day = 0,
      chips = [];
    const draw = () => {
      const tilt = N13_SUN_DAYS[day][1],
        [east, up, north] = n13SunAt(hour, tilt),
        a = facing * DEG,
        hand = (side, ahead, y) => spot.set(side, y, -ahead).applyAxisAngle(child.up, -a),
        month = N13_SUN_DAYS[day][0];
      sun.position.set(east * FAR, up * FAR, -north * FAR);
      sun.visible = tags.sun.visible = shadow.visible = up > 0;
      S.sun.position.copy(sun.position);
      tags.sun.position.set(east * FAR, up * FAR + 0.75, -north * FAR);
      path.set(
        Array.from({ length: 49 }, (_, i) => n13SunAt(5 + i * 0.29, tilt))
          .filter((p) => p[1] > 0)
          .map(([e, u, n]) => new T.Vector3(e * FAR, u * FAR, -n * FAR)),
      );
      // the Sun rises where its path meets the ground: due east in March, to the north of east in June
      tags.rise.position.set(Math.cos(tilt * DEG * 1.07) * FAR, 1.45, -Math.sin(tilt * DEG * 1.07) * FAR);
      child.rotation.y = -a;
      shadow.rotation.y = Math.atan2(east, -north);
      shadow.scale.z = Math.min(4, 1.9 / Math.max(0.05, Math.tan(Math.asin(up))));
      tags.right.position.copy(hand(1.6, 0, 1.2));
      tags.left.position.copy(hand(-1.6, 0, 2.3));
      tags.front.position.copy(hand(0, 1.9, 0.3));
      elfChosen(chips, day);
      S.say(
        `The child faces ${n13Wind(facing)}, so ${n13Wind(facing + 90)} is at the right hand. N, E, S and W stay put when the child turns. ` +
          (up <= 0
            ? "The Sun is not up."
            : tilt
              ? `In ${month} the Sun rises ${tilt > 0 ? "north" : "south"} of east.`
              : hour < 9
                ? "Near 21 March the morning Sun shows east exactly."
                : `At ${earthClock(hour)} the Sun is ${up > 0.9 ? "high overhead" : `in the ${n13Wind(Math.atan2(east, north) / DEG)}`}.`),
      );
    };
    sunClockSlider(S, "Time of day", [6, 18, hour], (v) => ((hour = v), draw()));
    S.slider("Turn the child", [0, 345, 0, 15], "°", (v) => ((facing = v), draw()));
    chips = S.buttons(N13_SUN_DAYS.map(([name], i) => [name, () => ((day = i), draw())]));
    draw();
  },
};

// ---------- maps and directions: the hidden hills box ----------
// how high the hidden land is at a place in the box: two wide hills and one thin peak
const n13Hills = (x, z) =>
  1.3 * Math.exp(-((x + 1.5) ** 2 + (z + 0.3) ** 2) / 1.6) +
  0.9 * Math.exp(-((x - 1.7) ** 2 + (z - 0.7) ** 2) / 1.0) +
  1.7 * Math.exp(-((x - 0.3) ** 2 + (z + 1.14) ** 2) / 0.05);
// the colour of a height on our map: green low, brown higher, white highest
const n13Tint = (h) =>
  h < 0.25 ? "#5aa860" : h < 0.6 ? "#b9c96a" : h < 0.95 ? "#d9a441" : h < 1.4 ? "#a8683a" : "#ffffff";
SIMS["hidden-hills-box"] = {
  title: "The hidden hills box",
  run(S) {
    const { T, scene } = S,
      LID = 2.2,
      LONG = 2.5, // each stick's length
      hills = new T.Mesh(new T.PlaneGeometry(6, 4, 90, 60).rotateX(-Math.PI / 2), simMat(T, 0x6f9a55, 0.95)),
      map = simSheet(T, 6, 4, 384, true),
      front = simShape(T, new T.BoxGeometry(6.2, LID, 0.1), 0xa9773f, [0, LID / 2, 2.05]),
      sticks = new T.InstancedMesh(new T.CylinderGeometry(0.05, 0.05, LONG, 8), simMat(T, 0xf2d98a, 0.6), 70),
      m4 = new T.Matrix4(),
      tags = {
        box: life4Name(S, "closed box", [0, 1.0, 2.2], 0.6),
        map: life4Name(S, "our map", [-3.9, 2.9, 0], 0.55),
        high: life4Name(S, "tall stick: high", [0, 0, 0], 0.5),
        low: life4Name(S, "short: low", [0, 0, 0], 0.5),
        hid: life4Name(S, "hidden hills", [-1.5, 1.75, 2.1], 0.55),
        peak: life4Name(S, "thin peak", [1.5, 1.2, 2.1], 0.5),
      },
      pos = hills.geometry.attributes.position;
    for (let i = 0; i < pos.count; i++) pos.setY(i, n13Hills(pos.getX(i), pos.getZ(i)));
    hills.geometry.computeVertexNormals();
    map.mesh.rotation.x = -Math.PI / 2;
    map.mesh.position.y = LID + 0.01;
    map.mesh.material.depthWrite = false;
    scene.add(
      hills,
      map.mesh,
      front,
      sticks,
      simShape(T, new T.BoxGeometry(6.2, 0.1, 4.2), 0x8a5f33, [0, -0.05, 0]),
      simShape(T, new T.BoxGeometry(6.2, LID, 0.1), 0x9a6c3a, [0, LID / 2, -2.05]),
      simShape(T, new T.BoxGeometry(0.1, LID, 4.2), 0x96683a, [-3.05, LID / 2, 0]),
      simShape(T, new T.BoxGeometry(0.1, LID, 4.2), 0x96683a, [3.05, LID / 2, 0]),
    );
    n13Look(S, [0, 7.2, 10.8], [0, 2.2, 0], 7, 20);
    let across = 4,
      open = false;
    const draw = () => {
      const deep = Math.max(2, Math.round((across * 2) / 3)),
        cells = [];
      for (let j = 0; j < deep; j++)
        for (let i = 0; i < across; i++) {
          const x = -3 + (6 * (i + 0.5)) / across,
            z = -2 + (4 * (j + 0.5)) / deep;
          cells.push({ i, j, x, z, h: n13Hills(x, z) });
        }
      const found = cells.some((c) => Math.hypot(c.x - 0.3, c.z + 1.14) < 0.2),
        high = cells.reduce((a, c) => (c.h > a.h ? c : a)),
        low = cells.reduce((a, c) => (c.h < a.h ? c : a));
      // our map: one tile for each hole, coloured by how high its stick stands
      map.g.clearRect(0, 0, map.W, map.H);
      for (const c of cells) {
        map.g.fillStyle = n13Tint(c.h);
        map.g.fillRect((c.i * map.W) / across, (c.j * map.H) / deep, map.W / across + 1, map.H / deep + 1);
        map.g.fillStyle = "#1c1408";
        map.g.beginPath();
        map.g.arc(((c.i + 0.5) * map.W) / across, ((c.j + 0.5) * map.H) / deep, 5, 0, 7);
        map.g.fill();
      }
      map.done();
      cells.forEach((c, n) => sticks.setMatrixAt(n, m4.makeTranslation(c.x, c.h + LONG / 2, c.z)));
      sticks.count = cells.length;
      sticks.instanceMatrix.needsUpdate = true;
      map.mesh.material.opacity = open ? 0.3 : 1;
      front.visible = tags.box.visible = !open;
      hills.visible = tags.hid.visible = tags.peak.visible = open;
      tags.peak.userData.set(found ? "peak: found" : "peak: missed!");
      tags.high.position.set(high.x, high.h + LONG + 0.4, high.z);
      tags.low.position.set(low.x + (low.x > 0 ? -0.2 : 0.2), low.h + LONG + 0.4, low.z);
      S.say(
        open
          ? found
            ? "With this many holes a stick lands on the thin peak, so the map shows it. More measurements make a truer map, though smaller things may still hide."
            : "The sticks stood either side of the thin peak, so our map does not show it. Every map made by measuring has gaps like this."
          : `Each of the ${cells.length} sticks goes down a hole until it rests on the hidden ground. A taller stick means higher ground, and the lid is coloured to match: our map.`,
      );
    };
    S.slider("Holes in a row", [2, 10, across, 1], "", (v) => ((across = v), draw()));
    S.toggle("Open the box", false, (on) => ((open = on), draw()));
  },
};

// ---------- maps and directions: flatten the globe ----------
const N13_MAPS = [
  {
    name: "Mercator",
    wide: 6.2,
    up: (lat) => Math.log(Math.tan(Math.PI / 4 + (lat * DEG) / 2)),
    says: "Mercator's map (1569) keeps every compass direction a straight line, for sailors. The price: lands near the poles are stretched, so Greenland looks as big as Africa.",
  },
  {
    name: "Equal size",
    wide: 8,
    up: (lat) => 2 * Math.sin(lat * DEG),
    says: "James Gall's map (1855), which Arno Peters brought back in 1973, keeps every size true but pulls the shapes long. No map is wrong: each keeps one thing true.",
  },
];
SIMS["flatten-the-globe"] = {
  title: "Flatten the globe",
  run(S) {
    const { T, scene } = S,
      R = 2.3,
      TOP = 80, // the maps are cut at 80° north and south (Mercator's map would be endlessly tall)
      geo = new T.PlaneGeometry(1, 1, 96, 48),
      pos = geo.attributes.position,
      uv = geo.attributes.uv,
      skin = new T.Mesh(geo, new T.MeshBasicMaterial({ map: earthSkin(T), side: T.DoubleSide })),
      // where a place sits when the skin is `flat` (0 a globe, 1 a map)
      place = (lon, lat, flat, map) => {
        const [a, b] = [lon * DEG, lat * DEG],
          unit = map.wide / (2 * Math.PI);
        return new T.Vector3(
          simMix(R * Math.cos(b) * Math.sin(a), a * unit, flat),
          simMix(R * Math.sin(b), map.up(lat) * unit, flat),
          simMix(R * Math.cos(b) * Math.cos(a), 0, flat),
        );
      },
      tags = [
        [life4Name(S, "Greenland", [0, 0, 0], 0.55), -40, 73, 0.45],
        [life4Name(S, "Africa", [0, 0, 0], 0.55), 20, 8, 0],
        [life4Name(S, "equator", [0, 0, 0], 0.45), -100, 0, 0.3],
        [life4Name(S, "India", [0, 0, 0], 0.5), 79, 22, 0.35],
      ];
    for (let i = 0; i < uv.count; i++) uv.setY(i, 0.5 + (uv.getY(i) - 0.5) * (TOP / 90));
    skin.frustumCulled = false;
    scene.add(skin);
    n13Look(S, [0, 0.6, 11.5], [0, 0, 0], 7, 20);
    let flat = 1,
      kind = 0,
      chips = [];
    const draw = () => {
      const map = N13_MAPS[kind];
      for (let i = 0; i < pos.count; i++) {
        const lon = -180 + 360 * uv.getX(i),
          lat = -90 + 180 * uv.getY(i),
          p = place(lon, lat, flat, map);
        pos.setXYZ(i, p.x, p.y, p.z);
      }
      pos.needsUpdate = true;
      tags.forEach(([tag, lon, lat, lift]) => {
        tag.position.copy(place(lon, lat, flat, map));
        tag.position.y += lift;
        tag.position.z += 0.2;
        tag.visible = flat > 0.6 || Math.abs(lon) < 75;
      });
      elfChosen(chips, kind);
      S.say(
        flat < 0.1
          ? "On the globe every size and shape is true: Africa is about 14 times as big as Greenland. Slide to peel the skin flat."
          : flat < 0.9
            ? "A ball's skin cannot lie flat without stretching or squashing somewhere. Each map chooses where."
            : map.says,
      );
    };
    S.slider("Flatten", [0, 1, flat, 0.02], "", (v) => ((flat = v), draw()));
    chips = S.buttons(N13_MAPS.map(({ name }, i) => [name, () => ((kind = i), draw())]));
    draw();
  },
};

// ---------- orbits: whirl a pouch on a thread ----------
const N13_POUCH_KG = 0.4; // a pouch of rice
SIMS["whirl-pouch"] = {
  title: "Whirl a pouch on a thread",
  run(S) {
    const { T, scene } = S,
      M = 2.3, // scene steps for each metre of thread
      pouch = simShape(T, new T.SphereGeometry(0.3, 20, 14), 0xe8663d, [0, 0, 0]),
      thread = new T.Mesh(new T.CylinderGeometry(0.025, 0.025, 1, 8), simMat(T, 0xffffff, 0.5)),
      ring = n13Line(T, 0x8fa3c8, true),
      track = n13Line(T, 0xffe14d),
      pull = simArrow(S, 0xff5a4a, 0.07),
      speed = simArrow(S, 0x7be07b, 0.07),
      tags = {
        pouch: life4Name(S, "pouch", [0, 0, 0], 0.55),
        pull: life4Name(S, "pull", [0, 0, 0], 0.55),
        speed: life4Name(S, "speed", [0, 0, 0], 0.55),
        lap: life4Name(S, "", [0, 2.6, -3.4], 0.62),
        straight: life4Name(S, "straight on", [0, 0, 0], 0.55),
      },
      hand = new T.Vector3(0, 0, 0),
      at = new T.Vector3();
    scene.add(
      pouch,
      thread,
      ring.line,
      track.line,
      simShape(T, new T.SphereGeometry(0.22, 16, 12), 0xc98d5e, [0, 0, 0]),
    );
    life4Name(S, "hand", [0, 1.05, 0], 0.5);
    n13Look(S, [0, 7.3, 7.7], [0, 0.2, 0], 6, 20);
    let force = 4,
      long = 1,
      angle = 0.6,
      free = -1; // how far the pouch has flown since the thread was let go (−1: still held)
    const lapTime = () => 2 * Math.PI * Math.sqrt((N13_POUCH_KG * long) / force);
    const place = () => {
      const r = long * M,
        [c, s] = [Math.cos(angle), Math.sin(angle)],
        held = free < 0,
        fast = Math.sqrt((force * long) / N13_POUCH_KG) * 0.45; // the speed arrow's length
      // the pouch goes round anticlockwise seen from above; let go, it keeps the direction it had
      at.set(r * c + (held ? 0 : free * s), 0, -r * s + (held ? 0 : free * c));
      pouch.position.copy(at);
      thread.visible = pull.g.visible = tags.pull.visible = held;
      if (held) {
        simLay(T, thread, hand, at);
        pull.set(at.x, 0, at.z, -c * force * 0.1, 0, s * force * 0.1);
        tags.pull.position.set(at.x * 0.5, 0.45, at.z * 0.5);
        tags.pull.visible = long > 0.65;
      }
      speed.set(at.x, 0, at.z, s * fast, 0, c * fast);
      tags.speed.position.set(at.x + s * (fast + 0.5), 0.45, at.z + c * (fast + 0.5));
      tags.pouch.position.set(at.x + (held ? c * 0.95 : -1.3), 0.3, at.z - (held ? s * 0.95 : 0));
      track.set(held ? [] : [new T.Vector3(r * c, 0, -r * s), at.clone()]);
      tags.straight.visible = !held;
      tags.straight.position.set(r * c + free * s * 0.5, 0.5, -r * s + free * c * 0.5);
    };
    const draw = () => {
      ring.set(
        Array.from({ length: 72 }, (_, i) =>
          new T.Vector3(Math.cos(i / 11.46), 0, Math.sin(i / 11.46)).multiplyScalar(long * M),
        ),
      );
      tags.lap.userData.set(`one lap: ${lapTime().toFixed(1)} s`);
      place();
      S.say(
        free >= 0
          ? "Let go: with no pull, the pouch flies straight on along the line it was moving. It does not fly outwards from the hand."
          : `One lap takes ${lapTime().toFixed(1)} s. A stronger pull, or a shorter thread, makes the lap quicker. In a real orbit no thread pulls: gravity does.`,
      );
    };
    S.slider("Pull", [1, 10, force, 0.5], " N", (v) => ((force = v), draw()));
    S.slider("Thread", [0.3, 1.5, long, 0.1], " m", (v) => ((long = v), draw()));
    S.buttons([
      ["Let go", () => ((free = S.calm ? 3 : 0), draw())],
      ["Whirl again", () => ((free = -1), draw())],
    ]);
    S.frame((dt) => {
      if (S.calm) return;
      if (free < 0) angle += (2 * Math.PI * dt) / lapTime();
      else free = Math.min(3.4, free + dt * Math.sqrt((force * long) / N13_POUCH_KG) * M);
      place();
    });
  },
};

// ---------- orbits: two bodies round a shared balance point ----------
const N13_MOONS = [
  ["real Moon", 1 / 81.3],
  ["20 times less", 1 / 20],
  ["5 times less", 1 / 5],
  ["half", 1 / 2],
  ["same as Earth", 1],
];
SIMS["balance-point-orbit"] = {
  title: "Round a shared balance point",
  run(S) {
    const { T, scene } = S,
      GAP = 3.9,
      earth = simShape(T, new T.SphereGeometry(0.6, 32, 20), 0x3f7fd9, [0, 0, 0]),
      moon = simShape(T, new T.SphereGeometry(1, 24, 16), 0xb9b9c2, [0, 0, 0]),
      bar = new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 1, 6), new T.MeshBasicMaterial({ color: 0x8fa3c8 })),
      paths = [n13Line(T, 0x7fb0ff, true), n13Line(T, 0xd8d8e0, true)],
      tags = {
        earth: life4Name(S, "Earth", [0, 0, 0], 0.55),
        moon: life4Name(S, "Moon", [0, 0, 0], 0.55),
        point: life4Name(S, "balance point", [0, 0, 0], 0.55),
      },
      a = new T.Vector3(),
      b = new T.Vector3();
    scene.add(earth, moon, bar, paths[0].line, paths[1].line);
    scene.add(new T.Mesh(new T.SphereGeometry(0.09, 12, 8), new T.MeshBasicMaterial({ color: 0xffe14d })));
    n13Look(S, [0, 9.6, 8], [0, 0, 0], 6, 20);
    let pick = 0,
      oval = 0.05,
      angle = 0.7,
      last = "mass";
    // the line from the Earth to the Moon when the Moon has gone `turn` round: an oval with the balance point at one focus
    const reach = (turn) => (GAP * (1 - oval * oval)) / (1 + oval * Math.cos(turn));
    const place = () => {
      const m = N13_MOONS[pick][1],
        r = reach(angle),
        [c, s] = [Math.cos(angle), -Math.sin(angle)];
      a.set((-c * r * m) / (1 + m), 0, (-s * r * m) / (1 + m));
      b.set((c * r) / (1 + m), 0, (s * r) / (1 + m));
      earth.position.copy(a);
      moon.position.copy(b);
      simLay(T, bar, a, b);
      tags.earth.position.set(a.x, 0.95, a.z);
      tags.moon.position.set(b.x, 0.45 + moon.scale.y, b.z);
    };
    const draw = () => {
      const [name, m] = N13_MOONS[pick],
        lap = (share) =>
          Array.from({ length: 96 }, (_, i) => {
            const turn = (i / 96) * 2 * Math.PI;
            return new T.Vector3(Math.cos(turn), 0, -Math.sin(turn)).multiplyScalar(reach(turn) * share);
          });
      moon.scale.setScalar(Math.max(0.16, 0.6 * Math.cbrt(m)));
      paths[0].set(lap(-m / (1 + m)));
      paths[1].set(lap(1 / (1 + m)));
      tags.point.position.set(0, -0.3, 1.6);
      place();
      S.say(
        last === "oval" && oval > 0.12
          ? "The paths are ovals, with the balance point at one focus of each. The Moon moves faster when the two are close, and slower when far."
          : pick === 0
            ? "Both go round the balance point. With the real Moon it lies inside the Earth, about 4,700 km from the centre, so the Earth only wobbles. Sizes and gap are not to scale."
            : `A Moon with ${name === "same as Earth" ? "the same mass as the Earth" : `${name} mass than the Earth`} pulls the balance point out towards itself. Now the Earth swings round a wide circle too.`,
      );
    };
    sunSlider(
      S,
      "Moon's mass",
      [0, 4, pick, 1],
      (v) => N13_MOONS[v][0],
      (v) => ((pick = v), (last = "mass"), draw()),
    );
    S.slider("How oval", [0, 0.6, oval, 0.05], "", (v) => ((oval = v), (last = "oval"), draw()));
    if (S.calm) S.buttons([["Step ▸", () => ((angle += 0.4), place())]]);
    S.frame((dt) => {
      if (S.calm) return;
      angle += dt * 0.6 * (GAP / reach(angle)) ** 2;
      place();
    });
  },
};

// ---------- orbits: astronauts float because they fall ----------
const N13_EARTH_KM = 6371;
const n13Gravity = (km) => 9.8 * (N13_EARTH_KM / (N13_EARTH_KM + km)) ** 2; // newtons on each kilogram, `km` above the ground
SIMS["float-in-orbit"] = {
  title: "Falling together",
  run(S) {
    const { T, scene } = S,
      wall = (w, h, d, at, color) => simShape(T, new T.BoxGeometry(w, h, d), color, at),
      person = new T.Group(),
      spring = new T.Mesh(new T.CylinderGeometry(0.04, 0.04, 1, 8), simMat(T, 0xd0d0d0, 0.4)),
      dial = simShape(T, new T.BoxGeometry(0.5, 0.36, 0.2), 0xfff3c4, [0, 0, 0]),
      bag = simShape(T, new T.SphereGeometry(0.3, 20, 14), 0x4caf50, [0, 0, 0]),
      pulls = [0, 1, 2].map(() => simArrow(S, 0xff9f1c, 0.06)),
      floor = simArrow(S, 0x7be07b, 0.06),
      globe = new T.Mesh(new T.SphereGeometry(1, 32, 20), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) })),
      dot = new T.Mesh(new T.SphereGeometry(0.07, 12, 8), new T.MeshBasicMaterial({ color: 0xffe14d })),
      ring = n13Line(T, 0xffe14d, true),
      HOME = [-4.9, 3.1, 0], // the small Earth that shows where the cabin is
      tags = {
        scale: life4Name(S, "", [0, 0, 0], 0.55),
        floor: life4Name(S, "floor pushes up", [-2.1, 0.45, 1.2], 0.5),
        here: life4Name(S, "cabin is here", [HOME[0], HOME[1] + 1.55, 0], 0.5),
        how: life4Name(S, "", [HOME[0], HOME[1] - 1.45, 0], 0.5),
      },
      top = new T.Vector3(1, 3, 0),
      end = new T.Vector3();
    person.add(
      simShape(T, new T.CapsuleGeometry(0.3, 0.8, 4, 12), 0xf4f4f4, [0, 0, 0]),
      simShape(T, new T.SphereGeometry(0.27, 20, 14), 0xf4f4f4, [0, 0.95, 0]),
      simShape(T, new T.SphereGeometry(0.2, 16, 12), 0x26334d, [0, 0.95, 0.13]),
    );
    globe.position.set(...HOME);
    ring.line.position.set(...HOME);
    scene.add(
      wall(4.2, 0.12, 2, [0, -0.06, 0], 0x7c8aa5),
      wall(4.2, 0.12, 2, [0, 3.06, 0], 0x7c8aa5),
      wall(0.12, 3.24, 2, [-2.16, 1.5, 0], 0x93a1bb),
      wall(0.12, 3.24, 2, [2.16, 1.5, 0], 0x93a1bb),
      wall(4.2, 3, 0.1, [0, 1.5, -1], 0xb8c4da),
      person,
      spring,
      dial,
      bag,
      globe,
      dot,
      ring.line,
    );
    life4Name(S, "orange: gravity", [3.4, 0.7, 0], 0.5);
    life4Name(S, "astronaut", [-0.8, 3.45, 0], 0.5);
    n13Look(S, [-0.9, 2.5, 10.8], [-0.9, 2.0, 0], 7, 20);
    let km = 400,
      orbit = true,
      clock = 0;
    const place = () => {
      const g = n13Gravity(km),
        long = 1.25 * (g / 9.8),
        bob = S.calm ? 0 : Math.sin(clock * 0.7) * 0.12,
        who = orbit ? [-0.6 + bob, 1.55 + bob * 0.6, 0] : [-0.8, 0.7, 0],
        load = orbit ? [1.45, 1.75 - bob, 0] : [1, 3 - (0.6 + 0.9 * (g / 9.8)) - 0.75, 0],
        turn = orbit ? 1.2 + (S.calm ? 0 : clock * 0.5) : Math.PI / 2,
        far = 1 + km / N13_EARTH_KM;
      person.position.set(...who);
      person.rotation.z = orbit ? 0.5 + bob : 0;
      bag.position.set(...load);
      dial.position.set(orbit ? 1.15 : 1, orbit ? 2.3 : load[1] + 0.5, 0);
      simLay(T, spring, top, end.copy(dial.position).setY(dial.position.y + 0.18));
      pulls[0].set(who[0], who[1], 0.5, 0, -long, 0);
      pulls[1].set(load[0], load[1], 0.5, 0, -long, 0);
      pulls[2].set(3.1, 2.3, 0, 0, -long, 0);
      floor.set(-1.35, 0.05, 0.5, 0, orbit ? 0 : long, 0);
      tags.scale.position.set(0.85, 2.72, 0.3);
      // the cabin on the small Earth, at its true height: on a tower at the top, or going round
      dot.position.set(HOME[0] + far * Math.cos(turn), HOME[1] + far * Math.sin(turn), 0);
      ring.line.visible = orbit;
    };
    const draw = () => {
      const g = n13Gravity(km),
        newtons = g.toFixed(1);
      ring.set(
        Array.from({ length: 64 }, (_, i) =>
          new T.Vector3(Math.cos(i / 10.19), Math.sin(i / 10.19), 0).multiplyScalar(1 + km / N13_EARTH_KM),
        ),
      );
      tags.scale.userData.set(`scale: ${orbit ? 0 : newtons} N`);
      tags.floor.visible = !orbit;
      tags.how.userData.set(orbit ? "going round" : "on a tall tower");
      place();
      S.say(
        orbit
          ? `Gravity still pulls ${newtons} N on each kilogram, ${Math.round((g / 9.8) * 100)}% of its pull on the ground. But cabin, astronaut and bag fall together, so the scale reads 0.` +
              (km < 160 ? " (This low the air would stop a real cabin.)" : "")
          : `On a ${km} km tower (a thought test) gravity pulls ${newtons} N on each kilogram. The floor pushes back, so the astronaut stands and the 1 kg bag stretches the scale.`,
      );
    };
    S.slider("Height", [0, 400, km, 20], " km", (v) => ((km = v), draw()));
    S.toggle("In orbit", true, (on) => ((orbit = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      place();
    });
  },
};

// ---------- orbits: an orbit for each job ----------
// `tilt` is how far the orbit leans from the equator, `mins` the time for one lap, `zoom` how big the Earth is drawn
const N13_ORBITS = [
  {
    name: "Low",
    tag: "space station",
    km: 400,
    tilt: 51.6,
    mins: 92.6,
    zoom: 2,
    says: (laps) =>
      `The space station, 400 km up, laps the Earth in 92 minutes: ${laps} laps so far. Close in means fast. Heights are true; the satellite is drawn far too big.`,
  },
  {
    name: "Over the poles",
    tag: "mapping satellite",
    km: 800,
    tilt: 90,
    mins: 101,
    zoom: 2,
    says: () =>
      "A mapping satellite such as India's Cartosat or Oceansat passes near both poles while the Earth turns below. Strip by strip the satellite sees every place.",
  },
  {
    name: "Far",
    tag: "INSAT-3DS",
    km: 35786,
    tilt: 0,
    mins: 1440,
    zoom: 0.8,
    says: () =>
      "INSAT-3DS, 35,786 km up, takes a day for one lap, just as the Earth takes a day to turn. So the satellite stays above India and watches our weather all day.",
  },
];
SIMS["orbit-for-each-job"] = {
  title: "An orbit for each job",
  run(S) {
    const { T, scene } = S,
      world = new T.Group(),
      earth = new T.Mesh(new T.SphereGeometry(1, 48, 32), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) })),
      craft = new T.Group(),
      lap = n13Line(T, 0xffffff, true),
      track = new T.Points(
        new T.BufferGeometry(),
        new T.PointsMaterial({ color: 0xffe14d, size: 3.5, sizeAttenuation: false }),
      ),
      tags = {
        craft: life4Name(S, "", [0, 0, 0], 0.55),
        india: life4Name(S, "India", [0, 0, 0], 0.5),
        track: life4Name(S, "yellow = seen", [-4.3, 1.4, 0], 0.5),
      },
      up = new T.Vector3(0, 1, 0),
      start = onEarth(T, 0, 82, 1).applyAxisAngle(up, Math.PI),
      spot = new T.Vector3();
    craft.add(
      simShape(T, new T.BoxGeometry(0.22, 0.22, 0.22), 0xf2c94c, [0, 0, 0]),
      simShape(T, new T.BoxGeometry(0.8, 0.04, 0.2), 0x3f7fd9, [0, 0, 0]),
    );
    track.frustumCulled = false;
    earth.add(track);
    world.add(earth, craft, lap.line);
    scene.add(world);
    n13Look(S, [0, 4.4, 10.2], [0, 0, 0], 6, 18);
    n13Front(S, [tags.india]);
    let pick = 1,
      hours = 3,
      chips = [];
    // where the satellite is after `mins` minutes (the Earth's middle is 0, its surface 1 away)
    const whereAt = (orbit, mins) => {
      const axis = up.clone().applyAxisAngle(start, -orbit.tilt * DEG);
      return start
        .clone()
        .applyAxisAngle(axis, (mins / orbit.mins) * 2 * Math.PI)
        .multiplyScalar(1 + orbit.km / N13_EARTH_KM);
    };
    const spin = (mins) => Math.PI + (mins / 1440) * 2 * Math.PI;
    const draw = () => {
      const orbit = N13_ORBITS[pick],
        mins = hours * 60,
        seen = [];
      world.scale.setScalar(orbit.zoom);
      earth.rotation.y = spin(mins);
      craft.position.copy(whereAt(orbit, mins));
      craft.scale.setScalar(1 / orbit.zoom);
      lap.set(Array.from({ length: 96 }, (_, i) => whereAt(orbit, (i / 96) * orbit.mins)));
      // the ground right under the satellite, minute by minute, marked on the turning Earth
      for (let m = 0; m <= mins; m += 1)
        seen.push(whereAt(orbit, m).normalize().multiplyScalar(1.012).applyAxisAngle(up, -spin(m)));
      track.geometry.dispose();
      track.geometry = new T.BufferGeometry().setFromPoints(seen);
      tags.craft.userData.set(orbit.tag);
      tags.craft.position.copy(craft.position).multiplyScalar(orbit.zoom);
      tags.craft.position.y += 0.6;
      tags.india.position
        .copy(spot.copy(onEarth(T, 22, 79, 1.1)).applyAxisAngle(up, earth.rotation.y))
        .multiplyScalar(orbit.zoom);
      elfChosen(chips, pick);
      S.say(orbit.says(Math.floor(mins / orbit.mins)));
    };
    S.slider("Hours gone", [0, 24, hours, 0.25], " h", (v) => ((hours = v), draw()));
    chips = S.buttons(N13_ORBITS.map(({ name }, i) => [name, () => ((pick = i), draw())]));
    draw();
  },
};

// ---------- orbits: how high is space? ----------
const N13_HEIGHTS = [
  [8.8, "Everest 9 km"],
  [11, "plane 11 km"],
  [35, "balloon 35 km"],
  [100, "space: 100 km"],
  [400, "station 400 km"],
  [35786, "INSAT 35,786 km"],
  [384400, "Moon"],
];
// a height in round figures a child can read
const n13Round = (km) => {
  const step = 10 ** Math.max(0, Math.floor(Math.log10(km)) - 1);
  return Math.round(km / step) * step;
};
SIMS["how-high-is-space"] = {
  title: "How high is space?",
  run(S) {
    const { T, scene } = S,
      SPAN = 4.4, // how far up the picture the rocket is drawn
      ground = new T.Mesh(new T.BufferGeometry(), simMat(T, 0x2f6fc4, 0.9)),
      air = new T.Mesh(
        new T.BufferGeometry(),
        new T.MeshBasicMaterial({ color: 0x9fd4ff, transparent: true, opacity: 0.28, depthWrite: false }),
      ),
      moon = simShape(T, new T.SphereGeometry(1, 20, 14), 0xd8d8e0, [0, 0, 0]),
      ticks = N13_HEIGHTS.map(() => simShape(T, new T.BoxGeometry(0.7, 0.05, 0.05), 0xffe14d, [0, 0, 0])),
      names = N13_HEIGHTS.map(([, name]) => life4Name(S, name, [0, 0, 0], 0.5)),
      rocket = new T.Group(),
      tags = {
        you: life4Name(S, "", [-2.2, SPAN, 0], 0.62),
        air: life4Name(S, "air", [-3.4, 0, 0], 0.5),
        earth: life4Name(S, "Earth", [-1.6, 0, 0], 0.55),
      };
    rocket.add(
      simShape(T, new T.CylinderGeometry(0.14, 0.14, 0.5, 14), 0xf4f4f4, [0, 0, 0]),
      simShape(T, new T.ConeGeometry(0.14, 0.3, 14), 0xff5a4a, [0, 0.4, 0]),
    );
    rocket.position.y = SPAN;
    scene.add(ground, air, moon, rocket, simShape(T, new T.BoxGeometry(0.04, SPAN, 0.04), 0xffffff, [0, SPAN / 2, 0]));
    n13Look(S, [0, 2.4, 11], [0, 2.3, 0], 7, 18);
    // the top of a ball of radius r whose highest point is at the bottom of the picture: only the part in view is made,
    // so that even a huge ball is drawn smooth
    const cap = (mesh, r) => {
      mesh.geometry.dispose();
      mesh.geometry = new T.SphereGeometry(r, 72, 36, 0, 2 * Math.PI, 0, r > 9 ? Math.asin(9 / r) : Math.PI);
      mesh.position.y = -r;
    };
    const draw = (power) => {
      const km = power > 5.58 ? 384400 : n13Round(10 ** power),
        unit = SPAN / km, // scene steps for each km: everything but the rocket is drawn to this one scale
        thick = 100 * unit;
      let shown = 4.95;
      cap(ground, N13_EARTH_KM * unit);
      cap(air, N13_EARTH_KM * unit + thick);
      air.position.y = -N13_EARTH_KM * unit;
      moon.scale.setScalar(1737 * unit);
      moon.position.y = 384400 * unit;
      moon.visible = moon.position.y < 6;
      // the names, from the top down; one that would sit on another, or on the rocket's own, is left out
      for (let i = N13_HEIGHTS.length - 1; i >= 0; i--) {
        const y = N13_HEIGHTS[i][0] * unit,
          fits = y > 0.3 && y < shown;
        names[i].visible = ticks[i].visible = fits;
        names[i].position.set(2.6, y, 0);
        ticks[i].position.y = y;
        if (fits) shown = y - 0.45;
      }
      tags.you.userData.set(km === 384400 ? "you: at the Moon" : `you: ${km.toLocaleString("en-IN")} km`);
      tags.air.visible = thick > 0.5 && thick < 6;
      tags.air.position.y = Math.min(thick / 2, 2.2);
      tags.earth.visible = N13_EARTH_KM * unit < 3;
      tags.earth.position.y = -0.45;
      S.say(
        (km < 20
          ? "Planes fly about 11 km up, a little above Everest. The ground still looks flat."
          : km < 90
            ? "The air thins out bit by bit. Most of the air is below you now."
            : km < 300
              ? "About 100 km up is where many people say space begins. There is no sharp edge."
              : km < 3000
                ? "The space station is only about 400 km up. On a 13 cm plate for the Earth, it would be 4 mm above the rim."
                : km < 100000
                  ? "Weather satellites such as INSAT sit 35,786 km up: nearly three Earths away."
                  : "The Moon is about 3,84,400 km away. Thirty Earths in a row would just fit in the gap.") +
          " All to scale, except the rocket.",
      );
    };
    sunSlider(
      S,
      "Height",
      [1, 5.585, 2.6, 0.005],
      (v) => `${(v > 5.58 ? 384400 : n13Round(10 ** v)).toLocaleString("en-IN")} km`,
      draw,
    );
  },
};
