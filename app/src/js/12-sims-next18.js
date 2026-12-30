/* 3D scenes about the monsoon and the oceans, cells dividing, and cells (list: app/content/3d_sims/batch10.md). Engine and
   the way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, life4Name and life4Lift
   (12-sims-life4.js), elfChosen (12-sims-earthlife.js). Every scene is drawn flat, facing the child, in a space 10 wide and
   5 tall, which n18View puts in the top two thirds of the picture. */

// looks straight at the middle of the scene from `far` away, lifted clear of the text panel (call it after the name tags
// are made, so that they are sized for the view)
const n18View = (S, far = 10.5) => {
  S.camera.position.set(0, 0, far);
  S.orbit.target.set(0, 0, 0);
  S.orbit.minDistance = far * 0.5;
  S.orbit.maxDistance = far * 1.7;
  life4Lift(S);
};
// many small balls drawn as one: gives { put, mat }; put([[x, y, z, size], …]) shows that many (size 1 when left out)
const n18Dots = (S, color, r, max) => {
  const { T } = S,
    mat = simMat(T, color, 0.5),
    mesh = new T.InstancedMesh(new T.SphereGeometry(r, 12, 8), mat, max),
    m = new T.Matrix4();
  mesh.frustumCulled = false;
  S.scene.add(mesh);
  const put = (pts) => {
    pts.forEach(([x, y, z, s = 1], i) => mesh.setMatrixAt(i, m.makeScale(s, s, s).setPosition(x, y, z)));
    mesh.count = pts.length;
    mesh.instanceMatrix.needsUpdate = true;
  };
  put([]);
  return { put, mat };
};
// a flat round patch facing the child (a cell seen from above, a patch of warm sea)
const n18Disc = (S, color, opacity) => {
  const disc = new S.T.Mesh(
    new S.T.CircleGeometry(1, 40),
    new S.T.MeshBasicMaterial({ color, transparent: true, opacity, depthWrite: false }),
  );
  S.scene.add(disc);
  return disc;
};
// a frame of four rods round a box w × h with its middle at [x, y]: a cell wall seen from the front
const n18Frame = (S, [x, y], [w, h], r, color) => {
  const mat = simMat(S.T, color, 0.6),
    c = [
      [x - w / 2, y - h / 2, 0],
      [x + w / 2, y - h / 2, 0],
      [x + w / 2, y + h / 2, 0],
      [x - w / 2, y + h / 2, 0],
    ];
  c.forEach((p, i) =>
    S.scene.add(simRod(S.T, p, c[(i + 1) % 4], r, mat), simShape(S.T, new S.T.SphereGeometry(r), color, p)),
  );
};

/* ---------- the monsoon and the oceans ---------- */
// rough coasts, as [east, north] in degrees, drawn by hand for these scenes: southern Asia, Arabia, the Horn of Africa,
// Sumatra and Sri Lanka. Land only: no borders between countries
const N18_LANDS = [
  [
    [48, 30],
    [50.5, 29],
    [52, 27.5],
    [54.5, 26.6],
    [56.3, 27.1],
    [57.5, 25.6],
    [61, 25.2],
    [64, 25.3],
    [66.5, 25.2],
    [67.5, 23.9],
    [68.6, 23.3],
    [69, 22.3],
    [70.5, 20.8],
    [72.2, 21.2],
    [72.8, 19],
    [73.3, 16.5],
    [74.3, 14.5],
    [74.9, 12.8],
    [75.8, 11],
    [76.3, 9.5],
    [77, 8.3],
    [77.55, 8.08],
    [78.2, 8.9],
    [79.1, 9.3],
    [79.8, 10.3],
    [79.9, 12],
    [80.3, 13.2],
    [80.1, 15.3],
    [81, 16.2],
    [82.3, 16.7],
    [83.5, 17.8],
    [85, 19.3],
    [86.7, 20.2],
    [87, 21.4],
    [88.2, 21.7],
    [89.5, 21.9],
    [90.5, 22.3],
    [91.8, 22.3],
    [92.3, 20.8],
    [93.8, 19],
    [94.4, 17],
    [94.3, 16],
    [95.3, 15.8],
    [97, 16.8],
    [97.7, 15],
    [98.2, 12],
    [98.5, 8],
    [100.3, 6.5],
    [101.5, 2.5],
    [103.5, 1.3],
    [106, 1.3],
    [106, 40],
    [48, 40],
  ],
  [
    [34.5, 40],
    [34.5, 30],
    [35, 28],
    [37, 25],
    [39, 21.5],
    [41, 18.5],
    [42.8, 15],
    [43.5, 12.7],
    [45, 12.8],
    [49, 14.5],
    [52.5, 16.5],
    [55.5, 17.5],
    [57.7, 19],
    [58.7, 20.5],
    [59.8, 22.5],
    [58.7, 23.6],
    [56.6, 24.5],
    [56.3, 26],
    [54.5, 24.3],
    [52, 24.2],
    [51, 25.5],
    [50, 26.5],
    [48.5, 28.5],
    [48, 30],
    [48, 40],
  ],
  [
    [33, 28],
    [35.5, 24],
    [37.3, 20.5],
    [38.6, 18],
    [39.7, 15.5],
    [42.5, 12.5],
    [43.3, 11.6],
    [44.5, 10.5],
    [47, 11.2],
    [49.5, 11.5],
    [51.2, 11.9],
    [51.1, 10.4],
    [50, 8],
    [48, 5],
    [46, 2.5],
    [43.5, 0],
    [41.5, -2],
    [40, -4.5],
    [39.3, -7],
    [39.5, -10],
    [30, -10],
    [30, 30],
  ],
  [
    [95.3, 5.6],
    [97.5, 5.2],
    [100.5, 2],
    [103.5, -1],
    [106, -3.5],
    [105.8, -5.9],
    [104, -5.5],
    [102, -3.8],
    [100.3, -1],
    [98.7, 1.7],
    [97, 3.5],
  ],
  [
    [79.9, 9.6],
    [80.9, 9.2],
    [81.8, 7.5],
    [81.3, 6.2],
    [80.3, 6],
    [79.8, 7.5],
  ],
];
// is the place [x, y] inside the outline?
const n18Inside = (outline, x, y) => {
  let inside = false;
  for (let i = 0, j = outline.length - 1; i < outline.length; j = i++) {
    const [xi, yi] = outline[i],
      [xj, yj] = outline[j];
    if (yi > y !== yj > y && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) inside = !inside;
  }
  return inside;
};
// a flat map of the piece of the world between [west, east, south, north], `unit` wide for each degree, with its middle at
// [x, y]. Gives at(east, north): where that place is in the scene
const n18Map = (S, [west, east, south, north], unit, [x, y]) => {
  const { T, scene } = S,
    at = (lon, lat) => [x + (lon - (west + east) / 2) * unit, y + (lat - (south + north) / 2) * unit];
  scene.add(
    simAt(
      new T.Mesh(
        new T.PlaneGeometry((east - west) * unit, (north - south) * unit),
        new T.MeshBasicMaterial({ color: 0x1d5c8c }),
      ),
      x,
      y,
      -0.02,
    ),
  );
  N18_LANDS.forEach((land) => {
    // the part of the land that is on the map
    const pts = land
        .map(([lon, lat]) => new T.Vector2(...at(simClamp(lon, west, east), simClamp(lat, south, north))))
        .filter((p, i, all) => !i || p.distanceTo(all[i - 1]) > 1e-6),
      xs = pts.map((p) => p.x),
      ys = pts.map((p) => p.y);
    if ((Math.max(...xs) - Math.min(...xs)) * (Math.max(...ys) - Math.min(...ys)) < 0.01) return;
    scene.add(
      new T.Mesh(
        new T.ExtrudeGeometry(new T.Shape(pts), { depth: 0.04, bevelEnabled: false }),
        simMat(T, 0xb9a36b, 0.9),
      ),
    );
  });
  return at;
};
// how far north the Himalaya stands at each place from west to east (the wet wind does not cross it)
const n18Himalaya = (lon) => (lon < 88 ? 36 - (lon - 72) * 0.55 : 27.2 + (lon - 88) * 0.2);
// the usual day the summer rain reaches a place, counted from 20 May: the sooner of the branch that climbs the west coast
// and the branch that crosses the Bay of Bengal and turns west along the Ganga plain. Fitted to the usual dates in the
// lesson (Kerala 1 June, Mumbai 10 June, Delhi the end of June, the whole country by 8 July)
const n18Onset = (lon, lat) =>
  Math.min(
    11 +
      Math.min(lat - 9, 12) +
      Math.max(0, lat - 21) * 2.2 +
      Math.max(0, lon - 75) * 0.6 +
      Math.max(0, 76 - lon) * Math.max(0, lat - 22) * 0.35,
    20 + (88.4 - lon) * (lon < 88.4 ? 1.5 : 1.4) + Math.abs(lat - 25) * 0.8,
  );
const n18Date = (day) => (day < 12 ? `${20 + day} May` : day < 42 ? `${day - 11} June` : `${day - 41} July`);
// places to watch: name, east, north, and where the name sits from the dot
const N18_PLACES = [
  ["Kerala", 76.4, 9.6, -0.6, -0.42],
  ["Mumbai", 72.9, 19.1, -1.0, 0.05],
  ["Kolkata", 88.4, 22.6, 0.75, 0.42],
  ["Delhi", 77.2, 28.6, 0.3, 0.42],
  ["Thar", 71, 27, -0.75, 0.25],
];
SIMS["monsoon-march"] = {
  title: "The monsoon marches north",
  run(S) {
    const at = n18Map(S, [62, 96, 6, 33], 0.2, [1.2, 0]),
      land = [],
      rain = n18Dots(S, 0x7cc8ff, 0.07, 900),
      arrows = [simArrow(S, 0xffe27a, 0.08), simArrow(S, 0x9df5b0, 0.08), simArrow(S, 0x9df5b0, 0.08)],
      date = S.label("", [-3.75, 2.2, 0], 1.0),
      tags = N18_PLACES.map(([name, lon, lat, dx, dy]) => {
        const [x, y] = at(lon, lat);
        return life4Name(S, `${name} 00 June`, [x + dx, y + dy, 0.2], 0.6);
      });
    let dates = false,
      day = 24;
    for (let lon = 62.5; lon < 96; lon += 0.75)
      for (let lat = 6.5; lat < 33; lat += 0.75)
        if (n18Inside(N18_LANDS[0], lon, lat) && lat < n18Himalaya(lon))
          land.push([...at(lon, lat), 0.08, 1, n18Onset(lon, lat)]);
    S.scene.add(
      simTube(
        S.T,
        [72, 76, 80, 84, 88, 92, 96].map((lon) => [...at(lon, n18Himalaya(lon)), 0.1]),
        0.09,
        simMat(S.T, 0xffffff, 0.8),
      ),
    );
    n18Dots(S, 0xffd54a, 0.1, 5).put(N18_PLACES.map(([, lon, lat]) => [...at(lon, lat), 0.14]));
    life4Name(S, "Himalaya", [...at(91, 31.6), 0.2], 0.6);
    life4Name(S, "Arabian branch", [...at(67.2, 15.2), 0.2], 0.6);
    life4Name(S, "Bay branch", [...at(91.6, 11.4), 0.2], 0.6);
    life4Name(S, "A usual year", [-3.75, 1.45, 0], 0.6);
    life4Name(S, "Blue: rain", [-3.75, 0.75, 0], 0.6);
    n18View(S);
    const draw = () => {
      const [ax, ay] = at(64.5, 8.5),
        [bx, by] = at(87.5, 9),
        [cx, cy] = at(87.5, 25.4),
        a = simSpan(day, 2, 14),
        b = simSpan(day, 0, 14),
        c = simSpan(day, 20, 34);
      rain.put(land.filter((p) => p[4] <= day));
      arrows[0].set(ax, ay, 0.15, 1.6 * a, 0.8 * a, 0);
      arrows[1].set(bx, by, 0.15, 0.6 * b, 2.1 * b, 0);
      arrows[2].set(cx, cy, 0.15, -1.6 * c, 0.46 * c, 0);
      date.userData.set(n18Date(day));
      N18_PLACES.forEach(([name, lon, lat], i) =>
        tags[i].userData.set(dates ? `${name} ${n18Date(Math.round(n18Onset(lon, lat)))}` : name),
      );
      S.say(
        day < 12
          ? "Late May: the wet wind is still crossing the sea. Slide on. The rain usually reaches Kerala about 1 June."
          : day < 21
            ? "India's tip splits the wind in two. One branch climbs the west coast; the other crosses the Bay of Bengal."
            : day < 40
              ? "The Bay branch meets the Himalaya and turns west up the Ganga plain. The other branch moves north and inland."
              : day < 49
                ? "Delhi usually gets the rain about the end of June. The dry Thar, far in the west, is last."
                : "By about 8 July the rain covers the country. These are usual dates: a real year can be weeks early or late.",
      );
    };
    S.slider("Days from 20 May", [0, 52, day, 1], "", (v) => ((day = v), draw()));
    S.toggle("Show dates", false, (on) => ((dates = on), draw()));
  },
};

const N18_MONTHS = "January,February,March,April,May,June,July,August,September,October,November,December".split(",");
// the currents drawn: name, where the arrow starts in summer [east, north], how far it reaches [east, north], and where
// the name sits [east, north]
const N18_CURRENTS = [
  ["Somali Current", 47.5, 0.5, 5, 8, 61, 2.2],
  ["Monsoon Current", 72, 3.8, 14, 0, 81, 1],
  ["Coast current", 71.3, 17.5, 2.6, -7.5, 63.5, 11.8],
];
SIMS["ocean-turns-round"] = {
  title: "An ocean whose currents turn round",
  run(S) {
    const UNIT = 0.14,
      at = n18Map(S, [40, 100, -6, 30], UNIT, [0, -0.25]),
      flows = N18_CURRENTS.map(() => simArrow(S, 0x7ef0e0, 0.07)),
      wind = simArrow(S, 0xffffff, 0.09),
      windTag = life4Name(S, "Wind", [0, 0, 0.3], 0.6),
      month = S.label("", [0, 2.62, 0], 0.95),
      cold = [
        [52.6, 9.6],
        [75, 9.2],
      ].map(([lon, lat]) => simAt(n18Disc(S, 0x8dffb0, 0.75), ...at(lon, lat), 0.07)),
      coldTag = life4Name(S, "Cold rich water", [...at(63.5, 6.4), 0.3], 0.6),
      fishes = n18Dots(S, 0xffd54a, 0.06, 16),
      ends = [
        [62, -3],
        [94, -3],
      ].map(([lon, lat]) => ({
        disc: simAt(n18Disc(S, 0xffffff, 0.6), ...at(lon, lat), 0.06),
        tag: life4Name(S, "Warmer", [...at(lon, lat), 0.3], 0.6),
      }));
    let m = 7,
      rise = false,
      swing = 0,
      chips = [];
    N18_CURRENTS.forEach(([name, , , , , lon, lat]) => life4Name(S, name, [...at(lon, lat), 0.3], 0.6));
    life4Name(S, "Africa", [...at(44, 7.5), 0.3], 0.6);
    life4Name(S, "Arabia", [...at(47.5, 22), 0.3], 0.6);
    life4Name(S, "India", [...at(78.5, 22.5), 0.3], 0.6);
    ends.forEach((e) => e.disc.scale.setScalar(0.55));
    n18View(S);
    const draw = () => {
      // how strongly the summer wind blows: 1 in July, -1 in January (the winter wind), 0 while the wind turns round
      const s = -Math.cos(((m - 1) * Math.PI) / 6),
        k = Math.abs(s),
        up = rise ? Math.max(0, s) : 0;
      N18_CURRENTS.forEach(([, lon, lat, dLon, dLat], i) => {
        const [x, y] = s < 0 ? at(lon + dLon, lat + dLat) : at(lon, lat);
        flows[i].set(x, y, 0.15, Math.sign(s) * dLon * UNIT * k, Math.sign(s) * dLat * UNIT * k, 0);
      });
      const [wx, wy] = s < 0 ? at(63.5, 19.2) : at(57.5, 14.5);
      wind.set(wx, wy, 0.2, Math.sign(s) * 6 * UNIT * k, Math.sign(s) * 4.7 * UNIT * k, 0);
      windTag.position.set(...at(57.5, 19.6), 0.3);
      month.userData.set(N18_MONTHS[m - 1]);
      cold.forEach((disc) => ((disc.visible = up > 0.2), disc.scale.setScalar(0.2 + 0.3 * up)));
      coldTag.visible = up > 0.2;
      fishes.put(
        up > 0.2
          ? Array.from({ length: Math.round(up * 16) }, (_, i) => {
              const [x, y] = at(...(i % 2 ? [52.6, 9.6] : [75, 9.2]));
              return [x + Math.cos(i * 2.4) * 0.3, y + Math.sin(i * 2.4) * 0.3, 0.14];
            })
          : [],
      );
      ends.forEach((e, i) => {
        const warm = (swing === 1) === (i === 0);
        e.disc.visible = e.tag.visible = swing > 0;
        e.disc.material.color.set(warm ? 0xff7a4a : 0x6fa8ff);
        e.tag.userData.set(warm ? "Warmer" : "Cooler");
      });
      elfChosen(chips, swing);
      S.say(
        swing === 1
          ? "West warmer, east cooler: more air rises over the west, and India often gets more rain. Scientists argue whether this see-saw swings by itself."
          : swing === 2
            ? "East warmer, west cooler: this tends to weaken India's rain. The see-saw usually grows from June and fades by the end of the year."
            : rise
              ? up > 0.2
                ? "The summer wind pushes surface water away from these coasts. Cold, rich water rises, tiny plants bloom, and sardines and mackerel come to feed."
                : "No cold water is rising now. Slide to the summer months."
              : s > 0.5
                ? "Summer: the wind blows from the south-west and drags the sea with it. The Somali Current races north."
                : s < -0.5
                  ? "Winter: the wind has turned round, so the currents have turned too. Few oceans flip like this."
                  : "The wind is turning round, and the currents slow and turn after it. Real currents are patchier than these arrows.",
      );
    };
    S.slider("Month", [1, 12, m, 1], "", (v) => ((m = v), draw()));
    S.toggle("Cold water", false, (on) => ((rise = on), draw()));
    chips = S.buttons(["Usual", "West warm", "East warm"].map((name, i) => [name, () => ((swing = i), draw())]));
    draw();
  },
};

// a band of water seen from the side, 9 wide, whose top and bottom can be reshaped: gives set(top, bottom), each a
// function of how far along (0 to 1) that says how high
const n18Band = (S, color) => {
  const { T } = S,
    N = 60,
    mesh = new T.Mesh(new T.PlaneGeometry(9, 1, N, 1), new T.MeshBasicMaterial({ color, side: T.DoubleSide })),
    pos = mesh.geometry.attributes.position;
  mesh.frustumCulled = false;
  S.scene.add(mesh);
  return (top, bottom) => {
    for (let i = 0; i <= N; i++) {
      pos.setY(i, top(i / N));
      pos.setY(N + 1 + i, bottom(i / N));
    }
    pos.needsUpdate = true;
  };
};
SIMS["bump-under-sea"] = {
  title: "Time a bump: a tray and the Pacific",
  run(S) {
    const { T, scene } = S,
      FLOOR = -1.7,
      cold = n18Band(S, 0x2f7fc4),
      warm = n18Band(S, 0xf08a4b),
      clock = S.label("", [-3, 2.45, 0], 0.8),
      count = S.label("", [2.4, 2.45, 0], 0.8),
      bumpTag = life4Name(S, "Bump", [0, 0, 0.2]),
      upper = life4Name(S, "Warm water", [-2.6, 0, 0.2]),
      lower = life4Name(S, "Cold water", [0, -1.0, 0.2]),
      size = life4Name(S, "Pacific: 15,000 km", [0, -2.2, 0.2], 0.6),
      west = life4Name(S, "Indonesia", [-3.85, -2.2, 0.2], 0.6),
      east = life4Name(S, "Peru", [4.1, -2.2, 0.2], 0.6),
      grey = simMat(T, 0x9aa7b8, 0.6);
    let depth = 2,
      tick = 30,
      ocean = false,
      running = false,
      time = null;
    scene.add(
      simRod(T, [-4.6, FLOOR, 0], [-4.6, 1.75, 0], 0.08, grey),
      simRod(T, [4.6, FLOOR, 0], [4.6, 1.75, 0], 0.08, grey),
      simRod(T, [-4.6, FLOOR - 0.08, 0], [4.6, FLOOR - 0.08, 0], 0.08, grey),
    );
    n18View(S);
    const draw = () => {
      // the tray: 40 cm long, a bump runs at the square root of (g × depth) and bounces off the ends. The Pacific: the
      // bulge runs east once, along the bottom of the warm layer (50 m thick for each step of the slider)
      const speed = ocean ? Math.sqrt(0.04 * 50 * depth) : Math.sqrt((9.8 * depth) / 100),
        gone = ocean ? (speed * 86.4 * tick) / 15000 : (speed * tick) / 15 / 0.4,
        where = ocean ? Math.min(1, gone) : gone % 2 < 1 ? gone % 2 : 2 - (gone % 2),
        hump = (u) => Math.exp(-(((u - where) / 0.06) ** 2)),
        thick = depth * 0.38,
        surface = (u) => (ocean ? 1.5 + 0.05 * hump(u) : FLOOR + depth * 0.55 + 0.4 * hump(u)),
        join = (u) => (ocean ? 1.5 - thick - 0.45 * hump(u) : surface(u));
      cold(join, () => FLOOR);
      warm(surface, join);
      bumpTag.position.set(-4.5 + 9 * where, ocean ? join(where) - 0.4 : surface(where) + 0.5, 0.2);
      bumpTag.userData.set(ocean ? "Bulge" : "Bump");
      upper.visible = west.visible = east.visible = ocean;
      upper.position.y = 1.5 - thick / 2;
      lower.userData.set(ocean ? "Cold water" : "Water");
      lower.position.y = ocean ? -0.9 : FLOOR + depth * 0.27;
      size.userData.set(ocean ? "Pacific: 15,000 km" : "Tray: 40 cm long");
      clock.userData.set(ocean ? `Day ${Math.round(tick)}` : `Time: ${(tick / 15).toFixed(1)} s`);
      count.userData.set(
        ocean
          ? gone >= 1
            ? "Reached Peru"
            : `${Math.round(gone * 100)}% across`
          : `Round trips: ${Math.floor(gone / 2)}`,
      );
      S.say(
        ocean
          ? `A bulge of warm water creeps east under the sea at jogging speed: about ${Math.round(15000 / (speed * 86.4))} days to Peru. It often begins an El Niño. Depths are drawn far too tall.`
          : `Water ${depth} cm deep: the bump runs about ${Math.round(speed * 100)} cm each second. Is a bump faster in deep water or in shallow?`,
      );
    };
    S.slider("Depth", [1, 4, depth, 0.5], "", (v) => ((depth = v), draw()));
    time = S.slider("Time", [0, 120, tick, 1], "", (v) => ((tick = v), draw()));
    S.toggle("The Pacific", false, (on) => ((ocean = on), draw()));
    S.buttons([["Push a bump", () => ((running = !S.calm), time.set(0))]]);
    S.frame((dt) => {
      if (!running) return;
      time.set(Math.min(120, tick + dt * 15));
      if (tick >= 120) running = false;
    });
  },
};

SIMS["land-sea-bowls"] = {
  title: "Sand and water under the same Sun",
  run(S) {
    const { T, scene } = S,
      sun = simShape(T, new T.SphereGeometry(0.34, 24, 16), 0xffd54a, [0, 0, -0.5], {
        emissive: 0xffb300,
        emissiveIntensity: 0.9,
      }),
      sunTag = life4Name(S, "Sun", [0, 0, 0]),
      red = simMat(T, 0xe5484d, 0.4),
      // a bowl with a thermometer standing in it; gives the red column and the name tag
      bowls = [
        [-2.4, 0xd9b77a, "Sand: 00°C"],
        [2.4, 0x3b8fd6, "Water: 00°C"],
      ].map(([x, color, name]) => {
        const column = new T.Mesh(new T.CylinderGeometry(0.09, 0.09, 1, 12), red);
        scene.add(
          simShape(T, new T.CylinderGeometry(1.5, 1.1, 0.8, 32), color, [x, -2.1, 0]),
          simShape(T, new T.CylinderGeometry(0.15, 0.15, 2.1, 12), 0xffffff, [x, -0.65, 0], {
            transparent: true,
            opacity: 0.3,
          }),
          simShape(T, new T.SphereGeometry(0.2, 16, 12), 0xe5484d, [x, -1.7, 0]),
          column,
        );
        return { x, column, tag: life4Name(S, name, [x * 1.62, -0.7, 0.3]) };
      }),
      rising = simArrow(S, 0xffb38a, 0.08),
      risingTag = life4Name(S, "Warm air rises", [0, 0, 0.3], 0.6),
      wind = simArrow(S, 0xffffff, 0.09),
      windTag = life4Name(S, "Wind", [0, -0.95, 0.3]);
    scene.add(sun);
    n18View(S);
    S.slider("Hour of the day", [6, 24, 13, 0.5], "", (h) => {
      // sand warms and cools fast; water hardly changes (the lesson: sand about 48°C at noon, the sea about 30°C)
      const sand = h < 20 ? 24 + 24 * Math.sin((Math.PI * (h - 6)) / 14) ** 1.3 : 24 - (h - 20) * 0.25,
        water = 28 + 1.5 * Math.sin((Math.PI * (h - 8)) / 16),
        gap = sand - water,
        hot = bowls[gap > 0 ? 0 : 1],
        pull = simClamp(Math.abs(gap) / 20),
        angle = (Math.PI * (h - 6)) / 12,
        lift = pull > 0.1 ? 0.5 + 1.3 * pull : 0;
      sun.visible = sunTag.visible = h < 18.2;
      sun.position.set(-4.2 * Math.cos(angle), 1.8 + 0.6 * Math.sin(angle), -0.5);
      sunTag.position.set(sun.position.x + (sun.position.x > 3 ? -0.85 : 0.85), sun.position.y, 0);
      S.sun.intensity = h < 18.2 ? 2 : 0.5;
      [sand, water].forEach((temp, i) => {
        const tall = ((temp - 20) / 30) * 2;
        bowls[i].column.scale.y = tall;
        bowls[i].column.position.set(bowls[i].x, -1.7 + tall / 2, 0);
        bowls[i].tag.userData.set(`${i ? "Water" : "Sand"}: ${Math.round(temp)}°C`);
      });
      rising.set(hot.x * 0.5, -1.0, 0, 0, lift, 0);
      risingTag.visible = lift > 0;
      risingTag.position.set(hot.x * 0.42, -0.65 + lift, 0.3);
      wind.set(-hot.x * 0.36, -1.45, 0, lift ? Math.sign(hot.x) * (0.5 + 1.2 * pull) : 0, 0, 0);
      windTag.visible = lift > 0;
      S.say(
        !lift
          ? "Sand and water are almost equally warm now, so the air between them is still. Slide the hour."
          : gap > 0
            ? "The same sunshine falls on both, but sand heats about five times as fast. Warm air rises over the sand, and wind blows in from the water."
            : "Night: the sand has cooled fast and the water is now warmer, so the wind turns round. India's land and sea swap like this over a year. Scientists differ on how much of the monsoon that explains.",
      );
    });
  },
};

/* ---------- cells divide ---------- */
// where the four chromosomes of the little cell sit before they line up: [across, up, turn]
const N18_LOOSE = [
  [-0.55, 0.45, 0.5],
  [0.55, 0.5, -0.4],
  [-0.45, -0.55, -0.9],
  [0.6, -0.4, 0.8],
];
SIMS["two-dances"] = {
  title: "Two dances: mitosis and meiosis",
  run(S) {
    const { T, scene } = S,
      Y = 0.1,
      mats = [simMat(T, 0xff6b6b, 0.45), simMat(T, 0x5aa9ff, 0.45)],
      // eight strands on each side: two pairs (one long, one short), one of each pair from the mother and one from the
      // father, each strand with her copy. A strand is a rod with a round tip, which can be given the other colour
      strands = [0, 1].map(() =>
        Array.from({ length: 8 }, (_, k) => {
          const long = k < 4 ? 0.95 : 0.6,
            g = new T.Group(),
            tip = simAt(new T.Mesh(new T.SphereGeometry(0.125, 12, 10), mats[(k >> 1) & 1]), 0, long / 2, 0);
          g.add(new T.Mesh(new T.CapsuleGeometry(0.09, long, 6, 10), mats[(k >> 1) & 1]), tip);
          scene.add(g);
          return { g, tip };
        }),
      ),
      cells = [0, 1].map(() => Array.from({ length: 4 }, () => n18Disc(S, 0x35618f, 0.6))),
      counts = [
        life4Name(S, "Partners pair up", [-3, -2.35, 0.3], 0.6),
        life4Name(S, "Partners pair up", [3, -2.35, 0.3], 0.6),
      ];
    let step = 2,
      swap = false,
      flip = false;
    life4Name(S, "Mitosis", [-3, 2.45, 0.3]);
    life4Name(S, "Meiosis", [3, 2.45, 0.3]);
    life4Name(S, "Red: mother's", [0, 2.5, 0.3], 0.55);
    life4Name(S, "Blue: father's", [0, 1.85, 0.3], 0.55);
    n18View(S);
    const draw = () => {
      [0, 1].forEach((side) => {
        const C = side ? 3 : -3,
          // the cells: one, then two side by side, then (meiosis only) four
          n = step < 3 ? 1 : side && step === 4 ? 4 : 2,
          r = [0, 1.5, 0.98, 0, 0.88][n];
        cells[side].forEach((disc, i) => {
          disc.visible = i < n;
          disc.scale.setScalar(r);
          disc.position.set(C + (n > 1 ? (i % 2 ? 1.03 : -1.03) : 0), Y + (n === 4 ? (i < 2 ? 0.95 : -0.95) : 0), -0.1);
        });
        strands[side].forEach(({ g, tip }, k) => {
          const pair = k >> 2,
            dad = (k >> 1) & 1,
            copy = k & 1,
            which = pair * 2 + dad, // which of the four chromosomes
            [ox, oy, turn] = N18_LOOSE[which],
            // in meiosis the partners stand side by side; which partner stands on the left can flip for the short pair
            left = pair && flip ? dad === 1 : dad === 0,
            cross = copy ? -0.3 : 0.3;
          let x = C + ox,
            y = Y + oy,
            rot = turn,
            size = 1;
          if (step === 1) rot = cross;
          if (step === 2 && !side) (x = C), (y = Y + (1.5 - which) * 0.7), (rot = cross), (size = 0.55);
          if (step === 2 && side)
            (x = C + (left ? -0.33 : 0.33)), (y = Y + (pair ? -0.55 : 0.55)), (rot = cross), (size = 0.75);
          if (step > 2 && !side) (x = C + (copy ? 1.03 : -1.03) + ox * 0.6), (y = Y + oy * 0.6), (size = 0.6);
          if (step === 3 && side)
            (x = C + (left ? -1.03 : 1.03)), (y = Y + (pair ? -0.4 : 0.4)), (rot = cross), (size = 0.7);
          if (step === 4 && side)
            (x = C + (left ? -1.03 : 1.03) + (pair ? 0.25 : -0.2)),
              (y = Y + (copy ? -0.95 : 0.95) + (pair ? -0.1 : 0.1)),
              (rot = pair ? -0.5 : 0.4),
              (size = 0.6);
          g.visible = step > 0 || !copy;
          g.position.set(x, y, copy * 0.05);
          g.rotation.z = rot;
          g.scale.setScalar(size);
          // partners that have swapped tips: one strand of each has a tip of the other colour
          tip.material = mats[side && swap && step > 1 && copy ? 1 - dad : dad];
        });
      });
      counts[0].userData.set(
        ["1 cell: 4", "4, each doubled", "Lined up singly", "2 cells: 4 each", "2 cells: 4 each"][step],
      );
      counts[1].userData.set(
        ["1 cell: 4", "4, each doubled", "Partners pair up", "2 cells: 2 doubled", "4 cells: 2 each"][step],
      );
      S.say(
        [
          "Two cells start the same: 2 pairs of chromosomes, one of each pair from the mother and one from the father. Human cells have 23 pairs.",
          "Both cells copy every chromosome. Each copy stays joined to her twin, in an X.",
          "Mitosis lines the Xs up one by one. In meiosis each X stands beside her partner: that is the big difference.",
          "Mitosis pulls the twins apart: two cells with the full set, and she is done. Meiosis pulls the partners apart first.",
          "Meiosis divides once more: four cells with half the set, for egg or sperm cells. Real division is messier than this.",
        ][step] + (swap && step > 1 ? " The partners swapped tips, so each cell is a new mix." : ""),
      );
    };
    S.slider("Step", [0, 4, step, 1], "", (v) => ((step = v), draw()));
    S.toggle("Swap tips", false, (on) => ((swap = on), draw()));
    S.buttons([["Flip a pair", () => ((flip = !flip), draw())]]);
  },
};

// how many cells, in words a child can say (Indian commas up to a million)
const n18Count = (n) =>
  n <= 20
    ? (2 ** n).toLocaleString("en-IN")
    : `${Math.round(2 ** n / 1000 ** Math.floor(n / 10))} ${["", "", "million", "billion", "trillion"][Math.floor(n / 10)]}`;
SIMS["fold-and-count"] = {
  title: "Count the doublings: one cell to trillions",
  run(S) {
    const dots = n18Dots(S, 0xffffff, 0.5, 512),
      rounds = S.label("", [-2.7, 2.45, 0], 0.8),
      total = life4Name(S, "Cells: 35 trillion", [2.5, 2.45, 0], 0.6),
      each = life4Name(S, "1 dot = 1 thousand", [0, -2.3, 0], 0.6);
    let n = 3,
      slider = null;
    n18View(S);
    const draw = () => {
      // up to 512 dots; after every ten doublings one dot stands for about a thousand times as many cells
      const big = Math.floor(n / 10),
        k = n % 10,
        cols = 2 ** Math.ceil(k / 2),
        rows = 2 ** Math.floor(k / 2),
        gap = Math.min(8.4 / cols, 3.3 / rows, 1.3);
      dots.mat.color.set([0xff8fa3, 0xffb454, 0xffe066, 0x7ed99a, 0x6fd3ff][big]);
      dots.put(
        Array.from({ length: 2 ** k }, (_, i) => [
          ((i % cols) - (cols - 1) / 2) * gap,
          0.15 + ((rows - 1) / 2 - Math.floor(i / cols)) * gap,
          0,
          gap * 0.8,
        ]),
      );
      rounds.userData.set(`Doublings: ${n}`);
      total.userData.set(`Cells: ${n18Count(n)}`);
      each.userData.set(`1 dot = 1 ${["cell", "thousand", "million", "billion", "trillion"][big]}`);
      S.say(
        n === 0
          ? "One fertilised egg cell. She divides for the first time after about a day. Slide, or press Double."
          : n < 10
            ? `${n} doublings: every cell has split in two, ${n} times over. Ten doublings make more than a thousand.`
            : n < 44
              ? `Too many to draw, so each dot now stands for ${["", "about a thousand", "about a million", "about a billion", "about a trillion"][big]} cells. Keep doubling.`
              : n === 44
                ? "About 18 trillion cells: close to a child of ten. Scientists estimate this from samples; nobody can count them."
                : "About 35 trillion: a grown-up. A real body needs many more divisions than 45, because cells also die and are replaced.",
      );
    };
    slider = S.slider("Doublings", [0, 45, n, 1], "", (v) => ((n = v), draw()));
    S.buttons([["Double", () => slider.set(Math.min(45, n + 1))]]);
  },
};

SIMS["root-tip-marks"] = {
  title: "Where does a root grow?",
  run(S) {
    const { T, scene } = S,
      CM = 0.8, // how long a centimetre is drawn
      TOP = 1.35,
      MARKS = [0.15, 0.45, 0.75, 1.05, 1.35, 1.65], // ink marks: centimetres from the tip on the first day
      cream = simMat(T, 0xf3ead2, 0.6),
      ink = simMat(T, 0x1b2a55, 0.5),
      // a root hanging from a moong seed, with ink marks; the second one has her tip cut off
      roots = [-1.7, 1.7].map((x, cut) => {
        const rod = new T.Mesh(new T.CylinderGeometry(0.2, 0.2, 1, 16), cream),
          tip = new T.Mesh(new T.SphereGeometry(0.2, 16, 12), cut ? cream : simMat(T, 0xffd54a, 0.5)),
          marks = MARKS.map(() => new T.Mesh(new T.CylinderGeometry(0.215, 0.215, 0.07, 16), ink));
        scene.add(rod, tip, ...marks, simShape(T, new T.SphereGeometry(0.42, 20, 14), 0x7fae4e, [x, TOP + 0.25, 0]));
        tip.scale.y = cut ? 0.3 : 1.2;
        return { x, cut, rod, tip, marks, tag: life4Name(S, "Tip cut: 0.0 cm", [x, 2.6, 0.3], 0.6) };
      }),
      tipTag = life4Name(S, "Growing tip", [-3.7, 0, 0.3], 0.6),
      inkTag = life4Name(S, "Ink marks", [-3.6, 0.9, 0.3], 0.6),
      stopTag = life4Name(S, "No tip", [3.3, 0, 0.3], 0.6),
      a = new T.Vector3(),
      b = new T.Vector3();
    // a ruler between the two roots, a tick at each centimetre
    scene.add(simRod(T, [0, TOP, 0], [0, TOP - 5.2 * CM, 0], 0.03, simMat(T, 0xffffff)));
    for (let cm = 0; cm <= 5; cm++)
      scene.add(simRod(T, [-0.18, TOP - cm * CM, 0], [0.18, TOP - cm * CM, 0], 0.03, simMat(T, 0xffffff)));
    life4Name(S, "1 cm", [0.62, TOP - CM / 2, 0.3], 0.55);
    life4Name(S, "Moong seed", [-3.75, TOP + 0.25, 0.3], 0.6);
    n18View(S);
    S.slider("Days", [0, 3, 1.5, 0.1], "", (days) => {
      roots.forEach(({ x, cut, rod, tip, marks, tag }) => {
        // a whole root grows a centimetre a day, all of it in the last half centimetre; a root without her tip stops
        const grown = cut ? 0 : days,
          long = (cut ? 1.7 : 2) + grown;
        simLay(T, rod, a.set(x, TOP, 0), b.set(x, TOP - long * CM, 0));
        tip.position.set(x, TOP - long * CM, 0);
        marks.forEach((mark, i) => {
          const back = MARKS[i], // how far behind the tip the mark began
            moved = back < 0.6 ? grown * (1 - back / 0.6) ** 1.5 : 0;
          mark.visible = !(cut && back < 0.3);
          mark.position.set(x, TOP - (2 - back + moved) * CM, 0);
        });
        tag.userData.set(`${cut ? "Tip cut" : "Whole"}: ${long.toFixed(1)} cm`);
        if (!cut) tipTag.position.y = Math.max(-2.5, TOP - long * CM);
        if (!cut) inkTag.position.y = TOP - 1.1 * CM;
        if (cut) stopTag.position.y = TOP - long * CM;
      });
      S.say(
        days < 0.3
          ? "Two moong roots with ink marks 3 mm apart. One has had her tip cut off. Slide the days."
          : "Only the marks beside the tip move apart: cells divide at the very tip and stretch just behind it. The root without her tip has usually stopped.",
      );
    });
  },
};

SIMS["paddle-to-hand"] = {
  title: "From a paddle to a hand",
  run(S) {
    const { T, scene } = S,
      PALM = [0, -1.6],
      // the five fingers: the way each points (from straight up, in degrees) and how far the tip is from the palm's middle
      RAYS = [
        [-62, 2.3],
        [-25, 3.2],
        [-4, 3.5],
        [17, 3.2],
        [40, 2.6],
      ],
      rnd = simRandom(7),
      skin = simMat(T, 0xf0a987, 0.6),
      fingers = RAYS.map(() => new T.Mesh(new T.CapsuleGeometry(0.2, 1, 6, 12), skin)),
      palm = simShape(T, new T.SphereGeometry(1.25, 28, 18), 0xf0a987, [PALM[0], PALM[1], 0]),
      // the cells between the fingers: where each is, and the day she dies (the outer ones first)
      between = [],
      alive = n18Dots(S, 0xf7c1a8, 0.11, 300),
      dying = n18Dots(S, 0x8d99ae, 0.11, 300),
      week = S.label("", [-3.7, 2.4, 0], 0.9),
      left = S.label("", [3.6, 2.4, 0], 0.7),
      dyingTag = life4Name(S, "Dying on time", [3.2, 0.5, 0.3], 0.6),
      a = new T.Vector3(),
      b = new T.Vector3(),
      at = (deg, far) => [
        PALM[0] + far * Math.sin((deg * Math.PI) / 180),
        PALM[1] + far * Math.cos((deg * Math.PI) / 180),
      ];
    let day = 46,
      duck = false;
    for (let gap = 0; gap < 4; gap++)
      for (let i = 0; i < 70; i++) {
        const reach = Math.min(RAYS[gap][1], RAYS[gap + 1][1]) * 0.97,
          far = 1.15 + (reach - 1.15) * Math.sqrt(rnd()),
          deg = simMix(RAYS[gap][0], RAYS[gap + 1][0], 0.08 + 0.84 * rnd());
        between.push([...at(deg, far), -0.05, 38 + (1 - (far - 1.15) / (reach - 1.15)) * 13 + rnd() * 3]);
      }
    palm.scale.set(1, 0.9, 0.35);
    scene.add(...fingers, palm);
    life4Name(S, "Palm", [PALM[0], PALM[1] - 0.2, 0.5]);
    life4Name(S, "Finger", [...at(-4, 4.05), 0.5], 0.6);
    life4Name(S, "Cells between", [-3.2, 0.3, 0.3], 0.6);
    n18View(S);
    const draw = () => {
      const grown = simMix(0.82, 1, simSpan(day, 35, 60)),
        fate = between.map(([x, y, z, dies]) => [x, y, z, duck ? 99 : dies]),
        live = fate.filter((c) => day < c[3] - 2),
        going = fate.filter((c) => day >= c[3] - 2 && day < c[3]);
      RAYS.forEach(([deg, far], i) =>
        simLay(T, fingers[i], a.set(...at(deg, 0.9), 0), b.set(...at(deg, far * grown), 0)),
      );
      alive.put(live.map(([x, y, z]) => [x, y, z]));
      dying.put(going.map(([x, y, z, dies]) => [x, y, z, 0.35 + 0.3 * (dies - day)]));
      week.userData.set(`Week ${Math.floor(day / 7) + 1}`);
      left.userData.set(`Between: ${live.length + going.length}`);
      dyingTag.visible = going.length > 0;
      S.say(
        duck
          ? "A duck embryo blocks the signal, so the cells between her toes stay alive. She keeps her web for swimming."
          : live.length > 270
            ? "Week 6: your hand was a flat paddle, with finger bones forming inside. A model: a real paddle has many thousands of cells."
            : live.length + going.length > 0
              ? "The cells between the fingers get a signal and take themselves apart, outer ones first. Cleaner cells swallow the pieces, so nothing gets sore."
              : "Week 8: the fingers are free. They were shaped by cells dying on time, not by growing apart.",
      );
    };
    S.slider("Day", [35, 55.5, day, 0.5], "", (v) => ((day = v), draw()));
    S.toggle("Duck's foot", false, (on) => ((duck = on), draw()));
  },
};

// kinds of cell and about how many days one lasts (the lesson: gut lining 3 to 5 days, a taste cell about 10, outer skin
// about a month, a red blood cell about 4 months, most nerve cells of the thinking brain a lifetime)
const N18_LIVES = [
  ["Gut lining", 4, 0xff9f6b],
  ["Taste cells", 10, 0xf78fb3],
  ["Outer skin", 30, 0xf2c94c],
  ["Red blood", 120, 0xe5484d],
  ["Brain nerves", 0, 0xb388eb],
];
SIMS["cells-last"] = {
  title: "The replacement race: how long cells last",
  run(S) {
    const { T, scene } = S,
      PER = 10,
      dull = new T.Color(0x39415c),
      rows = N18_LIVES.map(([name, , color], r) => {
        const y = 2.25 - r * 1.08;
        return {
          fresh: new T.Color(color),
          tag: life4Name(S, `${name}: 000 times`, [-2.5, y, 0.3], 0.58),
          dots: Array.from({ length: PER }, (_, i) => {
            const dot = simShape(T, new T.SphereGeometry(0.2, 16, 12), color, [0.55 + i * 0.47, y, 0]);
            scene.add(dot);
            return dot;
          }),
        };
      });
    n18View(S);
    S.slider("Days gone by", [0, 120, 20, 1], "", (t) => {
      const times = N18_LIVES.map(([, life]) => (life ? Math.floor(t / life) : 0));
      rows.forEach(({ fresh, tag, dots }, r) => {
        const [name, life] = N18_LIVES[r];
        dots.forEach((dot, i) => {
          // the cells of a row are of all ages; a new one is bright and big, and fades as she grows old
          const age = life ? ((t + (i * life) / PER) % life) / life : 0.5;
          dot.material.color.copy(fresh).lerp(dull, age * 0.85);
          dot.scale.setScalar(age < 0.12 ? 1.25 : 1);
        });
        tag.userData.set(life ? `${name}: ${times[r]} time${times[r] === 1 ? "" : "s"}` : `${name}: never`);
      });
      S.say(
        t < 4
          ? "Each row is one kind of cell in you. Bright means new; dull means old. Slide the days and see which rows are rebuilt fastest."
          : `In ${t} days your gut lining is rebuilt about ${times[0]} times, because food scrapes it all day. Most nerve cells in the thinking brain are never replaced: they are as old as you.`,
      );
    });
  },
};

SIMS["double-trouble"] = {
  title: "Double trouble: why eggs and sperm get half",
  run(S) {
    const mum = n18Dots(S, 0xff6b6b, 0.1, 740),
      dad = n18Dots(S, 0x5aa9ff, 0.1, 740),
      // the cells: egg, sperm, and the new cell they make: [across, up, how big]
      CELLS = [
        [-3.6, 1.25, 1.05],
        [-3.6, -1.25, 1.05],
        [1.6, 0, 2.2],
      ],
      discs = CELLS.map(([x, y, r]) => {
        const disc = simAt(n18Disc(S, 0x35618f, 0.6), x, y, -0.1);
        disc.scale.setScalar(r);
        return disc;
      }),
      tags = [
        life4Name(S, "Egg: 000", [-3.6, 2.55, 0.3], 0.6),
        life4Name(S, "Sperm: 000", [-3.6, -2.55, 0.3], 0.6),
        life4Name(S, "Generation 4: 736", [1.6, 2.55, 0.3], 0.6),
        life4Name(S, "Too many to live", [1.6, -2.55, 0.3], 0.6),
      ],
      arrows = [simArrow(S, 0xffffff, 0.06), simArrow(S, 0xffffff, 0.06)],
      // n dots packed in a round cell, like the seeds of a sunflower; `skip` leaves a place for the other colour
      pack = ([x, y, r], n, from, step) =>
        Array.from({ length: Math.ceil((n - from) / step) }, (_, j) => {
          const i = from + j * step,
            far = r * 0.88 * Math.sqrt((i + 0.5) / n);
          return [
            x + far * Math.cos(i * 2.39996),
            y + far * Math.sin(i * 2.39996),
            0,
            Math.min(1, (r * 6.2) / Math.sqrt(n)),
          ];
        });
    let gen = 2,
      halve = false;
    arrows[0].set(-2.45, 1.0, 0, 1.7, -0.45, 0);
    arrows[1].set(-2.45, -1.0, 0, 1.7, 0.45, 0);
    n18View(S);
    const draw = () => {
      // without halving, each parent's sex cell carries the parent's whole set, and the set doubles every generation
      const half = halve ? 23 : 46 * 2 ** (gen - 1),
        all = half * 2;
      mum.put([...pack(CELLS[0], half, 0, 1), ...pack(CELLS[2], all, 0, 2)]);
      dad.put([...pack(CELLS[1], half, 0, 1), ...pack(CELLS[2], all, 1, 2)]);
      discs[2].material.color.set(all > 46 ? 0x7a3340 : 0x35618f);
      tags[0].userData.set(`Egg: ${half}`);
      tags[1].userData.set(`Sperm: ${half}`);
      tags[2].userData.set(`Generation ${gen}: ${all}`);
      tags[3].userData.set(all > 46 ? "Too many to live" : "The full set: 46");
      S.say(
        halve
          ? "Meiosis halves first: 23 in the egg cell, 23 in the sperm cell, so 46 again in every generation. A real egg cell is far bigger than a sperm cell."
          : gen === 1
            ? "Nobody halved: an egg cell with 46 chromosomes joins a sperm cell with 46. The new cell has 92, and a human embryo with 92 does not live."
            : `With no halving, generation ${gen} would have ${all} in every cell. Human cells cannot live like that, though bread wheat lives with six sets. Try "Halve first".`,
      );
    };
    S.slider("Generation", [1, 4, gen, 1], "", (v) => ((gen = v), draw()));
    S.toggle("Halve first", false, (on) => ((halve = on), draw()));
  },
};

/* ---------- cells ---------- */
// the size ladder of the lesson, each step ten times smaller: name, how big, and what to say
const N18_LADDER = [
  ["You: 1 metre", "You are about 1 metre tall. Each step down the ladder is 10 times smaller. Next is your hand."],
  ["Hand: 10 cm", "A hand, about 10 cm. Ten hands reach about as tall as you. Next: a big black ant."],
  ["Ant: 1 cm", "A big black ant, about 1 cm. About ten ants fit along your hand. Next: a mustard seed."],
  [
    "Mustard seed: 1 mm",
    "A mustard seed, about 1 mm across. Your eyes still see her well. Next: one cell of an onion.",
  ],
  [
    "Onion cell: 0.1 mm",
    "One onion cell, a tenth of a millimetre: about the smallest speck eyes can see. About ten fit across a mustard seed.",
  ],
  [
    "Blood cell: 0.01 mm",
    "A red blood cell, about a hundredth of a millimetre. From here on you need a lens to see anything.",
  ],
  [
    "Bacterium: 0.001 mm",
    "A bacterium, a thousandth of a millimetre: one cell who is a whole living being. A million in a row would be as tall as you.",
  ],
];
// the seven things of the ladder, each made about 1 across (they are shrunk to their true sizes in the scene)
const n18LadderThings = (T) => {
  const skin = simMat(T, 0xf0a987, 0.6),
    black = simMat(T, 0x1c1c24, 0.4),
    part = (geo, mat, [x, y, z], [sx, sy, sz] = [1, 1, 1], turn = 0) => {
      const m = simAt(new T.Mesh(geo, mat), x, y, z);
      m.scale.set(sx, sy, sz);
      m.rotation.z = turn;
      return m;
    },
    ball = (r) => new T.SphereGeometry(r, 20, 14),
    pill = (r, long) => new T.CapsuleGeometry(r, long, 6, 12),
    group = (...parts) => new T.Group().add(...parts);
  return [
    group(
      part(ball(0.13), skin, [0, 0.36, 0]),
      part(pill(0.12, 0.26), simMat(T, 0x4fb0c6, 0.6), [0, 0.07, 0]),
      part(pill(0.05, 0.3), skin, [-0.19, 0.06, 0], [1, 1, 1], -0.25),
      part(pill(0.05, 0.3), skin, [0.19, 0.06, 0], [1, 1, 1], 0.25),
      part(pill(0.06, 0.3), simMat(T, 0x34497a, 0.6), [-0.07, -0.3, 0]),
      part(pill(0.06, 0.3), simMat(T, 0x34497a, 0.6), [0.07, -0.3, 0]),
    ),
    group(
      part(new T.BoxGeometry(0.5, 0.46, 0.14), skin, [0, -0.22, 0]),
      ...[-0.19, -0.065, 0.06, 0.19].map((x, i) => part(pill(0.055, [0.26, 0.36, 0.4, 0.34][i]), skin, [x, 0.2, 0])),
      part(pill(0.06, 0.24), skin, [-0.36, -0.12, 0], [1, 1, 1], 0.7),
    ),
    group(
      part(ball(0.11), black, [0.31, 0, 0]),
      part(ball(0.1), black, [0.08, 0, 0], [1.3, 0.9, 0.9]),
      part(ball(0.17), black, [-0.27, 0, 0], [1.2, 0.85, 0.85]),
      ...[-0.06, 0.06, 0.18].flatMap((x) => [
        part(pill(0.015, 0.34), black, [x, 0.16, 0], [1, 1, 1], (0.06 - x) * 4),
        part(pill(0.015, 0.34), black, [x, -0.16, 0], [1, 1, 1], (x - 0.06) * 4),
      ]),
    ),
    group(part(ball(0.5), simMat(T, 0x6b3a1e, 0.5), [0, 0, 0])),
    group(
      part(new T.BoxGeometry(1, 0.42, 0.3), simMat(T, 0xe9d6f2, 0.5, { transparent: true, opacity: 0.55 }), [0, 0, 0]),
      part(new T.BoxGeometry(1.04, 0.04, 0.32), simMat(T, 0x9b6bb8, 0.5), [0, 0.22, 0]),
      part(new T.BoxGeometry(1.04, 0.04, 0.32), simMat(T, 0x9b6bb8, 0.5), [0, -0.22, 0]),
      part(new T.BoxGeometry(0.04, 0.44, 0.32), simMat(T, 0x9b6bb8, 0.5), [0.5, 0, 0]),
      part(new T.BoxGeometry(0.04, 0.44, 0.32), simMat(T, 0x9b6bb8, 0.5), [-0.5, 0, 0]),
      part(ball(0.08), simMat(T, 0x6a3d8f, 0.5), [0.2, 0.03, 0.1]),
    ),
    group(
      part(ball(0.5), simMat(T, 0xe5484d, 0.5), [0, 0, 0], [1, 1, 0.3]),
      part(ball(0.26), simMat(T, 0xb3202a, 0.5), [0, 0, 0.09], [1, 1, 0.3]),
    ),
    group(part(pill(0.2, 0.55), simMat(T, 0x7ed99a, 0.5), [0, 0, 0], [1, 1, 1], 1.2)),
  ];
};
SIMS["you-to-a-cell"] = {
  title: "The size ladder: from you to a cell",
  run(S) {
    const { T, scene } = S,
      BIG = 2.7, // how big the thing on the step is drawn
      world = new T.Group(),
      // each thing sits to the lower right of the one before, and a little nearer the child
      spots = N18_LADDER.map((_, i) => {
        let x = 0,
          y = 0,
          z = 0;
        for (let j = 0; j < i; j++) (x += 0.6 * 10 ** -j), (y -= 0.22 * 10 ** -j), (z += 0.55 * 10 ** -j);
        return new T.Vector3(x, y, z);
      }),
      things = n18LadderThings(T).map((thing, i) => {
        thing.position.copy(spots[i]);
        thing.scale.setScalar(10 ** -i);
        world.add(thing);
        return thing;
      }),
      tags = N18_LADDER.map(([name]) => life4Name(S, name, [0, 0, 1], 0.6)),
      eyes = life4Name(S, "Eyes just see", [0, -2.4, 1], 0.6),
      focus = new T.Vector3();
    let slider = null,
      at = 0;
    scene.add(world);
    n18View(S);
    const draw = () => {
      const i = Math.min(5, Math.floor(at)),
        zoom = BIG * 10 ** at,
        near = Math.round(at);
      // the view slides from one thing to the next as it grows
      focus.lerpVectors(spots[i], spots[i + 1], (10 ** (at - i) - 1) / 9);
      world.scale.setScalar(zoom);
      world.position.copy(focus).multiplyScalar(-zoom);
      things.forEach((thing, j) => {
        const size = BIG * 10 ** (at - j), // how big it is drawn now
          small = 1 - simSpan(size, 0.8, 2); // a small thing has its name beside it, a big one above
        thing.visible = size > 0.06 && size < 12;
        tags[j].visible = size > 0.22 && size < 4.6;
        tags[j].position.set(
          simClamp((spots[j].x - focus.x) * zoom + 1.3 * small, -3.6, 3.6),
          Math.min(2.5, (spots[j].y - focus.y) * zoom + simMix(size * 0.55 + 0.35, -0.5, small)),
          1,
        );
      });
      eyes.userData.set(near < 4 ? "Eyes see this" : near === 4 ? "Eyes just see" : "Needs a lens");
      S.say(N18_LADDER[near][1]);
    };
    slider = S.slider("Steps down", [0, 6, at, 0.05], "", (v) => ((at = v), draw()));
    S.buttons([
      ["Step down", () => slider.set(Math.min(6, Math.floor(at + 0.001) + 1))],
      ["Step up", () => slider.set(Math.max(0, Math.ceil(at - 0.001) - 1))],
    ]);
  },
};

SIMS["potato-in-salt"] = {
  title: "A potato cell in salt water",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(5),
      skin = simShape(T, new T.SphereGeometry(1, 32, 20), 0xf5e3a1, [0, 0, 0], { transparent: true, opacity: 0.8 }),
      inside = n18Dots(S, 0xff9f43, 0.09, 14),
      salt = n18Dots(S, 0xffffff, 0.08, 60),
      // places for the dissolved stuff inside (as parts of the cell's size) and for salt in the water outside
      spots = Array.from({ length: 14 }, (_, i) => [0.8 * Math.sqrt((i + 0.5) / 14), i * 2.39996]),
      grains = Array.from({ length: 60 }, () => {
        const x = (rnd() - 0.5) * 9.6,
          y = (rnd() - 0.5) * 5;
        return Math.abs(x) < 2.45 && Math.abs(y) < 1.85 ? [x < 0 ? x - 2.3 : x + 2.3, y, 0] : [x, y, 0];
      }),
      inArrow = simArrow(S, 0x7fd0ff, 0.09),
      outArrow = simArrow(S, 0x7fd0ff, 0.09),
      skinTag = life4Name(S, "Cell skin", [0, 0, 0.6], 0.6),
      saltTag = life4Name(S, "Salt", [3.9, 2.3, 0.3], 0.6),
      state = life4Name(S, "Cell: firm", [0, -2.45, 0.3]);
    scene.add(skin, simShape(T, new T.BoxGeometry(9.8, 5.4, 0.1), 0x1d4e7a, [0, 0, -0.6]));
    n18Frame(S, [0, 0], [4.4, 3.2], 0.1, 0xc9b27c);
    life4Name(S, "Cell wall", [-1.2, 1.95, 0.3], 0.6);
    life4Name(S, "Water in", [-3.6, 0.95, 0.3], 0.6);
    life4Name(S, "Water out", [3.6, 0.95, 0.3], 0.6);
    life4Name(S, "Dissolved stuff", [0, 0.15, 0.6], 0.55);
    n18View(S);
    S.slider("Salt in the water", [0, 10, 0, 0.5], "", (v) => {
      // the cell holds about as much dissolved stuff as water with 3 of salt. Water crosses the skin both ways all the
      // time; more ends up on the side with more dissolved stuff
      const net = simClamp((3 - v) / 3, -1, 1),
        full = v <= 3 ? 1 : simClamp(1 - (v - 3) * 0.085, 0.45, 1),
        k = Math.sqrt(full);
      skin.scale.set(2.08 * k, 1.5 * k, 0.5);
      inside.put(spots.map(([far, turn]) => [2.08 * k * far * Math.cos(turn), 1.5 * k * far * Math.sin(turn), 0.5]));
      salt.put(grains.slice(0, Math.round(v * 6)));
      inArrow.set(-4.6, 0.3, 0, 1.0 + 0.6 * net, 0, 0);
      outArrow.set(2.5, 0.3, 0, 1.0 - 0.6 * net, 0, 0);
      skinTag.position.set(0, -1.5 * k + 0.3, 0.6);
      saltTag.visible = v > 0;
      state.userData.set(v < 2.5 ? "Cell: firm" : v <= 4 ? "Cell: soft" : "Cell: limp");
      S.say(
        v < 2.5
          ? "Plain water: more is dissolved inside the cell than outside. Water crosses her skin both ways, but more ends up inside, so she is firm."
          : v <= 4
            ? "Now the water outside holds about as much dissolved stuff as the cell. As much water goes in as comes out."
            : "Salty water: more water leaves than enters. The cell skin shrinks away from the wall and the potato goes limp. Salt does not suck.",
      );
    });
  },
};

SIMS["limp-to-crisp"] = {
  title: "Limp to crisp: why a plant stands up",
  run(S) {
    const { T, scene } = S,
      green = simMat(T, 0x5fae4a, 0.6),
      stem = Array.from({ length: 8 }, () => new T.Mesh(new T.CapsuleGeometry(0.1, 1, 6, 10), green)),
      leaves = [3, 5, 7].map(() => new T.Mesh(new T.SphereGeometry(0.5, 20, 12), simMat(T, 0x7bcf63, 0.6))),
      bag = simShape(T, new T.SphereGeometry(1, 32, 20), 0x5bb8e8, [2.4, 0, 0], { transparent: true, opacity: 0.8 }),
      pushes = [
        [1, 0],
        [-1, 0],
        [0, 1],
        [0, -1],
      ].map((way) => ({ way, arrow: simArrow(S, 0xffffff, 0.07) })),
      pushTag = life4Name(S, "Push", [4.35, 0.45, 0.6], 0.6),
      bagTag = life4Name(S, "Vacuole", [2.4, 0, 0.6]),
      a = new T.Vector3(),
      b = new T.Vector3();
    scene.add(
      ...stem,
      ...leaves,
      bag,
      simShape(T, new T.CylinderGeometry(0.55, 0.42, 0.7, 24), 0xb5673b, [-2.1, -2.15, 0]),
    );
    n18Frame(S, [2.4, 0], [3.3, 2.7], 0.09, 0x8fd16a);
    life4Name(S, "Cell wall", [2.4, -1.75, 0.3], 0.6);
    life4Name(S, "Close up: one cell", [2.4, 2.5, 0.3], 0.6);
    life4Name(S, "Coriander", [-2.1, 2.6, 0.3], 0.6);
    n18View(S);
    S.slider("Water in the plant", [0, 100, 35, 5], "%", (v) => {
      const w = v / 100,
        bend = (1 - w) ** 1.5 * 0.3, // how much each piece of stem leans beyond the last
        k = 0.5 + 0.5 * w,
        push = simClamp((w - 0.7) / 0.3);
      let x = -2.1,
        y = -1.8,
        lean = 0;
      stem.forEach((piece, i) => {
        lean += bend;
        const nx = x - 0.48 * Math.sin(lean),
          ny = y + 0.48 * Math.cos(lean),
          leaf = leaves[(i - 3) / 2];
        simLay(T, piece, a.set(x, y, 0), b.set(nx, ny, 0));
        if (leaf) {
          // a leaf on each side in turn; a limp leaf hangs
          const side = i % 4 === 3 ? 1 : -1,
            droop = lean + side * (1.15 + (1 - w) * 0.9);
          leaf.position.set(nx - 0.5 * Math.sin(droop), ny + 0.5 * Math.cos(droop), 0);
          leaf.rotation.z = droop;
          leaf.scale.set(0.42, 1, 0.14);
        }
        x = nx;
        y = ny;
      });
      bag.scale.set(1.5 * k, 1.2 * k, 0.5);
      pushes.forEach(({ way: [px, py], arrow }) =>
        arrow.set(2.4 + px * 1.05, py * 0.8, 0.6, px * push * 0.55, py * push * 0.5, 0),
      );
      pushTag.visible = push > 0.2;
      bagTag.userData.set(w < 0.4 ? "Vacuole: shrunk" : "Vacuole: full");
      S.say(
        w < 0.4
          ? "Little water: each cell's water bag, the vacuole, has shrunk away from the wall. The cells go soft and the plant wilts."
          : w < 0.75
            ? "Water is coming back. The vacuoles swell and begin to press on the stiff cell walls."
            : "Full vacuoles push on the walls, like a balloon filling a shoebox. Firm cells hold the plant up; she has no bones.",
      );
    });
  },
};

// the same "random" number every time for a place on a grid, from 0 to 1
const n18Hash = (i, j) => {
  const v = Math.sin(i * 127.1 + j * 311.7) * 43758.5453;
  return v - Math.floor(v);
};
SIMS["onion-and-cheek"] = {
  title: "Under the lens: onion skin and cheek cells",
  run(S) {
    const sheet = simSheet(S.T, 5.2, 5.2, 512, true),
      { g, W } = sheet,
      title = life4Name(S, "Onion skin", [-4.1, 2.2, 0.3], 0.62),
      power = S.label("", [-4.1, 1.45, 0], 0.9),
      line = life4Name(S, "Line: 0.1 mm", [0, -1.3, 0.3], 0.6),
      wallTag = life4Name(S, "Cell wall", [0.2, 1.15, 0.3], 0.6),
      coreTag = life4Name(S, "Nucleus", [0.95, -0.3, 0.3], 0.6),
      oneTag = life4Name(S, "One cell", [-1.1, 0.35, 0.3], 0.6);
    let cheek = false,
      mag = 1;
    S.scene.add(sheet.mesh);
    life4Name(S, "Stained to show", [4.2, 2.2, 0.3], 0.5);
    n18View(S);
    const draw = () => {
      // the round view is 10 mm across at ×1. An onion cell is about 0.1 mm wide and 0.35 mm long; a cheek cell is about
      // 0.055 mm across, soft and without a wall
      const px = 50 * mag, // dots for a millimetre
        wide = cheek ? 0.09 * px : 0.1 * px,
        long = cheek ? wide : 0.35 * px,
        clear = simSpan(wide, 5, 16),
        bar = px > 250 ? 0.1 : 1;
      g.clearRect(0, 0, W, W);
      g.save();
      g.beginPath();
      g.arc(W / 2, W / 2, W / 2 - 6, 0, 7);
      g.clip();
      g.fillStyle = cheek ? "#f2f6ff" : "#ead9f1";
      g.fillRect(0, 0, W, W);
      if (clear > 0) {
        g.globalAlpha = clear;
        for (let j = Math.floor(-W / 2 / wide) - 1; j <= W / 2 / wide + 1; j++)
          for (let i = Math.floor(-W / 2 / long) - 1; i <= W / 2 / long + 1; i++) {
            // onion: bricks in rows, every other row moved half a brick. Cheek: loose blobs, some places empty
            // (the cheek cell in the middle of the view stays there, so that the name tags point at her)
            const loose = cheek && (i || j) ? 0.5 : 0,
              x = W / 2 + (i + (cheek ? (n18Hash(i, j) - 0.5) * loose : (j % 2 ? 0.5 : 0) - 0.35)) * long,
              y = W / 2 + (j + (cheek ? (n18Hash(j, i) - 0.5) * loose : -0.5)) * wide;
            if (cheek) {
              if (loose && n18Hash(i + 9, j) < 0.35) continue;
              g.fillStyle = "#9fc4f2";
              g.beginPath();
              g.ellipse(x, y, wide * (0.3 + 0.08 * n18Hash(i, j + 5)), wide * 0.27, n18Hash(j, i + 3) * 3, 0, 7);
              g.fill();
              g.fillStyle = "#2f5fae";
              g.beginPath();
              g.arc(x, y, wide * 0.07, 0, 7);
              g.fill();
            } else {
              g.strokeStyle = "#7d4f9c";
              g.lineWidth = Math.max(1, wide * 0.06);
              g.strokeRect(x, y, long, wide);
              g.fillStyle = "#6a3d8f";
              g.beginPath();
              g.arc(x + long * (0.3 + 0.4 * n18Hash(i, j)), y + wide * 0.5, wide * 0.13, 0, 7);
              g.fill();
            }
          }
        g.globalAlpha = 1;
      }
      g.restore();
      g.lineWidth = 12;
      g.strokeStyle = "#3a4466";
      g.beginPath();
      g.arc(W / 2, W / 2, W / 2 - 6, 0, 7);
      g.stroke();
      g.fillStyle = "#101a36";
      g.fillRect(W / 2 - (bar * px) / 2, W - 92, bar * px, 10);
      sheet.done();
      title.userData.set(cheek ? "Cheek smear" : "Onion skin");
      power.userData.set(`×${Math.round(mag)}`);
      line.userData.set(`Line: ${bar} mm`);
      wallTag.visible = !cheek && mag > 14;
      wallTag.position.y = (wide / 2 / W) * 5.2 + 0.25;
      coreTag.visible = oneTag.visible = mag > 14;
      S.say(
        clear < 0.3
          ? cheek
            ? "A smear from inside your cheek looks like nothing at all. Slide to magnify."
            : "A piece of onion skin as your eyes see it: smooth. Slide to magnify."
          : mag <= 14
            ? cheek
              ? "Specks appear, scattered loosely. Each speck is one of your own cells."
              : "Lines appear: the skin is a wall of tiny bricks, and each brick is one cell."
            : cheek
              ? "Cheek cells: soft, floppy shapes with no wall, each with a nucleus. They are about half as wide as an onion cell."
              : "Onion cells: a stiff wall round each one, and a nucleus inside. About ten fit side by side across a mustard seed.",
      );
    };
    S.slider("Magnify", [0, 1.6, 0.9, 0.05], "", (v) => ((mag = 10 ** v), draw()));
    S.toggle("Cheek cells", false, (on) => ((cheek = on), draw()));
  },
};
