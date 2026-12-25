/* 3D scenes for rocks, lands, city nature, groundwater, other worlds, senses, minds without brains, infinity, cause and
   effect, frames, cloth, light signals and the bee dance (list: app/content/3d_sims/MASTER.md).
   Engine and the way a scene is written: 12-sim-engine.js */
const w2Box = (T, size, color, at, opacity) => lifeMesh(T, new T.BoxGeometry(...size), lifeMat(T, color, opacity), at);
// a round bar that can be laid between two points: w2Bar(T, radius, colour), then simLay(T, bar, from, to)
const w2Bar = (T, r, color) => new T.Mesh(new T.CylinderGeometry(r, r, 1, 10), lifeMat(T, color));

SIMS["cooling-crystals"] = {
  title: "Slow cooling, big crystals",
  run(S) {
    const { T, scene, camera } = S,
      N = 96,
      cv = document.createElement("canvas"),
      g = cv.getContext("2d"),
      tex = new T.CanvasTexture(cv),
      side = lifeMat(T, 0x55504c),
      MINERALS = [
        [233, 228, 220], // quartz, glassy grey-white
        [226, 165, 154], // feldspar, pink
        [43, 43, 48], // mica, black
      ];
    cv.width = cv.height = N;
    scene.add(
      new T.Mesh(new T.BoxGeometry(6, 1.2, 6), [side, side, new T.MeshBasicMaterial({ map: tex }), side, side, side]),
    );
    camera.position.set(0, 10, 9.4);
    S.orbit.target.set(0, 0, 2.6);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    const melt = S.label("melted rock", [0, 1.2, 0], 0.9);
    S.label("rock slab", [-1.7, 0.9, 3.7], 0.8);
    S.label("white: quartz", [-3.5, 0.8, -3.8], 0.7);
    S.label("pink: feldspar", [0, 0.8, -3.8], 0.7);
    S.label("black: mica", [3.5, 0.8, -3.8], 0.7);
    const edges = S.label("crystal edge", [1.7, 0.9, 3.7], 0.8);
    let slow = 4,
      time = 55,
      playing = false;
    const draw = () => {
      const rnd = simRandom(7),
        n = [700, 115, 40, 19, 11][slow - 1],
        seeds = Array.from({ length: n }, () => [rnd() * N, rnd() * N, Math.floor(rnd() * 3)]),
        reach = time >= 100 ? 1e9 : (time / 100) * 1.7 * (N / Math.sqrt(n)), // how far each crystal has grown
        img = g.createImageData(N, N),
        hot = 1 - time / 100;
      for (let y = 0; y < N; y++)
        for (let x = 0; x < N; x++) {
          let d1 = 1e9,
            d2 = 1e9,
            kind = 0;
          for (const [sx, sy, k] of seeds) {
            const d = Math.hypot(sx - x, sy - y);
            if (d < d1) (d2 = d1), (d1 = d), (kind = k);
            else if (d < d2) d2 = d;
          }
          const edge = d2 - d1 < 0.9 && n < 300 ? 0.72 : 1, // a darker line where two crystals meet
            c = d1 < reach ? MINERALS[kind].map((v) => v * edge) : [150 + 105 * hot, 50 + 90 * hot, 30 + 10 * hot];
          img.data.set([...c, 255], (y * N + x) * 4);
        }
      g.putImageData(img, 0, 0);
      tex.needsUpdate = true;
      melt.visible = time < 60;
      edges.visible = time >= 60 && slow >= 3;
      const size =
        slow >= 4
          ? "big crystals, like granite"
          : slow >= 3
            ? "middle-sized crystals"
            : "tiny crystals, like the dark basalt of the Deccan";
      S.say(
        time < 100
          ? `Crystals start at many spots and grow until they touch. ${slow >= 4 ? "Slow cooling underground gives each a long time." : slow <= 2 ? "Fast cooling, like lava in air, leaves little time." : "Look at how many there are."}`
          : `All solid: ${size}. Slow cooling makes few, big crystals; fast makes many tiny ones. (Real granite and basalt differ in minerals too.)`,
      );
    };
    S.slider("Cooling: 1 fast, 5 slow", [1, 5, 4, 1], "", (v) => {
      slow = v;
      draw();
    });
    const clock = S.slider("How far cooled", [0, 100, 55, 1], "%", (v) => {
      time = v;
      draw();
    });
    S.buttons([
      [
        "▶ Cool it",
        () => {
          if (S.calm) return clock.set(100);
          clock.set(0);
          playing = true;
        },
      ],
    ]);
    S.frame((dt) => {
      if (!playing) return;
      clock.set(Math.min(100, time + dt * 18));
      playing = time < 100;
    });
  },
};

SIMS["wet-side-dry-side"] = {
  title: "Wet side, dry side of a hill",
  run(S) {
    const { T, scene, camera } = S,
      X0 = -7,
      STEP = 0.25,
      COLS = 56,
      land = new T.Mesh(new T.BufferGeometry(), lifeMat(T, 0x7a6a4f)),
      clouds = Array.from({ length: COLS }, () =>
        lifeMesh(T, new T.SphereGeometry(1, 12, 8), lifeMat(T, 0xf4f6fa), [0, 0, 0]),
      ),
      trees = Array.from({ length: 17 }, (_, i) =>
        lifeMesh(T, new T.ConeGeometry(0.16, 0.5, 8), lifeMat(T, 0x2f8f4a), [-4 + i * 0.66, 0, 0.9]),
      ),
      rainGeo = new T.BufferGeometry(),
      rain = new T.LineSegments(rainGeo, new T.LineBasicMaterial({ color: 0x7fc4ff })),
      bars = [-1.5, 4].map((x) =>
        lifeMesh(T, new T.CylinderGeometry(0.22, 0.22, 1, 16), lifeMat(T, 0x3f8fe0), [x, 0, 1.7]),
      ),
      names = [S.label("sea side rain", [-1.5, 0, 1.7], 0.8), S.label("far side rain", [4, 0, 1.7], 0.8)],
      cloudName = S.label("rain cloud", [0, 0, 0], 0.8),
      peak = S.label("Western Ghats", [0, 3, 0], 0.9);
    let hill = 2.5,
      wet = 0.9,
      drops = [];
    const ground = (x) =>
      x < -4.5 ? 0 : 0.15 + hill * (x < 0 ? Math.exp(-((x / 1.2) ** 2)) : 0.4 + 0.6 * Math.exp(-((x / 1.2) ** 2)));
    scene.add(land, rain, ...clouds, ...trees, ...bars, w2Box(T, [2.6, 0.5, 3], 0x2f6fd0, [-5.75, -0.27, 0]));
    for (const y of [0.6, 1.2, 1.8])
      scene.add(new T.ArrowHelper(new T.Vector3(1, 0, 0), new T.Vector3(-7, y, 0), 1.6, 0xffffff, 0.4, 0.22));
    S.label("wet sea wind", [-5.2, 2.4, 0], 0.8);
    S.label("sea", [-5.9, 0.7, 1.5], 0.8);
    S.label("trees", [-3.3, -0.1, 1.4], 0.8);
    camera.position.set(0, 2.6, 14);
    S.orbit.target.set(0, -0.7, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 22;
    const build = () => {
      const shape = new T.Shape();
      shape.moveTo(X0, -0.5);
      for (let i = 0; i <= COLS; i++) shape.lineTo(X0 + i * STEP, ground(X0 + i * STEP));
      shape.lineTo(-X0, -0.5);
      land.geometry.dispose();
      land.geometry = new T.ExtrudeGeometry(shape, { depth: 3, bevelEnabled: false }).translate(0, 0, -1.5);
      // the air carries water; the higher the air is pushed, the less water it can hold, and the extra falls as rain
      let water = wet;
      const fall = [];
      for (let i = 0; i < COLS; i++) {
        const x = X0 + i * STEP,
          h = ground(x),
          hold = 1 - 0.14 * h,
          r = x < -4.5 ? 0 : Math.max(0, water - hold) + 0.012 * water;
        water -= r;
        fall.push(r);
        clouds[i].visible = r > 0.005;
        clouds[i].position.set(x, h + 1.3 + (i % 3) * 0.12, ((i * 7) % 5) * 0.3 - 0.6);
        clouds[i].scale.setScalar(Math.min(0.6, 0.1 + r * 9));
      }
      const at = (x) => fall[Math.round((x - X0) / STEP)] || 0,
        mean = (a, b) => {
          let s = 0;
          for (let x = a; x < b; x += STEP) s += at(x);
          return s / ((b - a) / STEP);
        },
        sides = [mean(-2.5, 0), mean(2.5, 5)];
      trees.forEach((t) => {
        const r = at(t.position.x),
          k = 0.35 + Math.min(1.6, r * 45);
        t.scale.setScalar(k);
        t.position.y = ground(t.position.x) + 0.25 * k;
        t.material.color.set(r > 0.02 ? 0x2f8f4a : 0x8aa64a);
      });
      bars.forEach((b, i) => {
        const h = 0.05 + sides[i] * 55;
        b.scale.y = h;
        b.position.y = ground(b.position.x) + h / 2;
        names[i].position.y = ground(b.position.x) + h + 0.45;
      });
      peak.position.set(1.3, ground(1.3) * 0.5, 0);
      peak.visible = hill > 0.6;
      const wettest = fall.indexOf(Math.max(...fall)),
        raining = fall[wettest] > 0.005;
      cloudName.visible = raining;
      cloudName.position.set(X0 + wettest * STEP, ground(X0 + wettest * STEP) + 2.3, 0);
      drops = [];
      fall.forEach((r, i) => {
        for (let k = 0; k < Math.round(r * 220); k++)
          drops.push([X0 + i * STEP + ((k * 37) % 10) * 0.025, ground(X0 + i * STEP), ((k * 53) % 20) * 0.1 - 1, k]);
      });
      rainGeo.setAttribute("position", new T.Float32BufferAttribute(new Float32Array(drops.length * 6), 3));
      wetRain(0);
      const times = sides[1] > 0.0005 ? sides[0] / sides[1] : 99;
      S.say(
        hill < 0.6
          ? "Flat land: the wet wind drops a little rain everywhere. Raise the hills!"
          : times < 1.5
            ? "This wind is too dry to shed extra rain as it climbs. Both sides get about the same."
            : "Wind pushed up the hill gets cold and drops its rain on the sea side. The far side stays dry: a rain shadow. Blue bars: a year's rain. (A model; Mangaluru gets about 300 cm, Bengaluru 100 cm.)",
      );
    };
    // rain streaks from the cloud down to the ground; t moves them
    function wetRain(t) {
      const p = rainGeo.attributes.position;
      drops.forEach(([x, h, z, k], i) => {
        const y = h + 1.2 - ((k * 0.37 + t * 1.5) % 1.2);
        p.setXYZ(i * 2, x, y, z);
        p.setXYZ(i * 2 + 1, x + 0.03, Math.max(h, y - 0.16), z);
      });
      p.needsUpdate = true;
    }
    S.slider("Height of the hills", [0, 3, 2.5, 0.1], "", (v) => {
      hill = v;
      build();
    });
    S.slider("How wet the wind is", [0.4, 1, 0.9, 0.05], "", (v) => {
      wet = v;
      build();
    });
    S.frame((dt, t) => S.calm || wetRain(t));
  },
};

SIMS["shade-road"] = {
  title: "Sun road, shade road",
  run(S) {
    const { T, scene, camera } = S,
      road = w2Box(T, [14, 0.1, 2.2], 0x6f737c, [0, 0.05, 0]),
      soil = w2Box(T, [16, 0.1, 10], 0xb89a6a, [0, -0.02, 0]),
      sunBall = lifeMesh(T, new T.SphereGeometry(0.5, 20, 12), new T.MeshBasicMaterial({ color: 0xffd23d }), [0, 0, 0]),
      sunName = S.label("Sun", [0, 0, 0], 1.2),
      shadeName = S.label("tree shade", [0, 0.3, 0], 1.2),
      trees = [-5, -3, -1, 1, 3, 5].map((x) => {
        const t = new T.Group();
        t.add(
          lifeMesh(T, new T.CylinderGeometry(0.14, 0.18, 2, 8), lifeMat(T, 0x6b4a2b), [0, 1, 0]),
          lifeMesh(T, new T.SphereGeometry(1.15, 16, 12), lifeMat(T, 0x2f8f4a), [0, 2.7, 0]),
        );
        t.position.set(x, 0, 2);
        return t;
      });
    S.gl.shadowMap.enabled = true;
    S.sun.castShadow = true;
    S.sun.shadow.mapSize.set(1024, 1024);
    Object.assign(S.sun.shadow.camera, { left: -10, right: 10, top: 10, bottom: -10, near: 1, far: 50 });
    S.sun.shadow.bias = -0.0008;
    S.ambient.intensity = 0.45;
    road.receiveShadow = soil.receiveShadow = true;
    scene.add(road, soil, sunBall, ...trees);
    [-5, -1.5, 2, 5.2].forEach((x, i) => {
      const house = w2Box(T, [2.4, 1.6 + (i % 2) * 0.8, 2], [0xe6cfa8, 0xc9d6e8, 0xe8b8a0, 0xd8e0b8][i], [x, 0.8, -3]);
      house.position.y = house.geometry.parameters.height / 2;
      house.castShadow = house.receiveShadow = true;
      scene.add(house);
    });
    trees.forEach((t) => t.children.forEach((m) => (m.castShadow = true)));
    const treesName = S.label("neem trees", [3.4, 0.4, 4.2], 1.2);
    S.label("road", [0.6, 0.3, -0.9], 1.2);
    S.label("houses", [-1.5, 3.2, -3], 1.2);
    S.label("ground", [-5.8, 0.2, 4.2], 1.2);
    camera.position.set(0, 18, 8.8);
    S.orbit.target.set(0, 0, 3.4);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 24;
    let hour = 10,
      count = 3;
    const put = () => {
      const a = (Math.PI * (hour - 6)) / 12,
        dir = new T.Vector3(Math.cos(a), Math.sin(a), 0.35).normalize(); // rises in the east (right), a little to the south
      S.sun.position.copy(dir).multiplyScalar(25);
      S.sun.intensity = 0.8 + 1.6 * Math.sin(a);
      sunBall.position.copy(dir).multiplyScalar(7);
      sunName.position.copy(sunBall.position).add(new T.Vector3(0, 0.9, 0));
      trees.forEach((t, i) => (t.visible = [2, 3, 1, 4, 0, 5].indexOf(i) < count));
      // the shadow of the first tree's leaves: from the leaves, follow the light's way down to the ground
      const lean = (2.7 * 0.8) / Math.max(dir.y, 0.2);
      shadeName.visible = treesName.visible = count > 0;
      shadeName.position.set(Math.max(-6, Math.min(6, trees[2].position.x - dir.x * lean)), 0.3, 2 - dir.z * lean);
      // how much of the road is in a tree's shadow: from points on the road, look towards the Sun
      let shaded = 0,
        all = 0;
      for (let x = -6.5; x <= 6.5; x += 0.5)
        for (let z = -1; z <= 1; z += 0.5) {
          all++;
          const p = new T.Vector3(x, 0.1, z);
          if (
            trees.some((t) => {
              if (!t.visible) return false;
              const c = new T.Vector3(t.position.x, 2.7, 2).sub(p),
                along = c.dot(dir);
              return along > 0 && c.lengthSq() - along * along < 1.15 * 1.15;
            })
          )
            shaded++;
        }
      const part = Math.round((shaded / all) * 10),
        when = hour < 9 ? "Morning: long shadows" : hour > 15 ? "Evening: long shadows" : "Near noon: short shadows";
      S.say(
        count === 0
          ? `${when}, but no trees: the whole road sits in the sun and heats up.`
          : `${when}. About ${part} in 10 parts of the road ${part === 1 ? "is" : "are"} in tree shade. Shaded road can be 10 °C or more cooler. Trees also cool the air with water.`,
      );
    };
    S.slider("Time of day", [7, 17, 10, 0.25], " h", (v) => {
      hour = v;
      put();
    });
    S.slider("Trees by the road", [0, 6, 3, 1], "", (v) => {
      count = v;
      put();
    });
  },
};

SIMS["borewell-bank"] = {
  title: "Groundwater is a bank account",
  run(S) {
    const { T, scene, camera } = S,
      TOP = -1.1, // the top of the water-holding layer
      FLOOR = -4,
      WELL = -3.2, // how deep the borewell goes
      water = w2Box(T, [10, 1, 2.1], 0x2f7fe0, [0, 0, 0], 0.8),
      pit = w2Box(T, [1, 1.1, 1], 0x9a9a9a, [-3, -0.55, 0.6]),
      paving = w2Box(T, [10, 0.12, 2], 0x4a4d55, [0, 0.06, 0]),
      table = S.label("water table", [6.5, 0, 1.2], 0.7),
      pumpName = S.label("pumped out", [4, 2.6, 1.2], 0.7),
      soaks = [-4.2, -3, -1.8, -0.6, 3.4, 4.4].map(
        (x) => new T.ArrowHelper(new T.Vector3(0, -1, 0), new T.Vector3(x, -0.1, 1.15), 0.9, 0x7fd0ff, 0.3, 0.2),
      ),
      up = new T.ArrowHelper(new T.Vector3(0, 1, 0), new T.Vector3(2.75, 0.2, 1.15), 1, 0xffd23d, 0.35, 0.25),
      pipe = lifeMesh(T, new T.CylinderGeometry(0.09, 0.09, -WELL, 10), lifeMat(T, 0xd8dde6), [2.3, WELL / 2, 1.1]);
    scene.add(
      water,
      pit,
      paving,
      pipe,
      up,
      ...soaks,
      w2Box(T, [10, 1.1, 2], 0x8a5a36, [0, -0.55, 0]),
      w2Box(T, [10, 2.9, 2], 0xd9c188, [0, -2.55, 0]),
      w2Box(T, [10, 0.6, 2], 0x5a5a62, [0, -4.3, 0]),
      w2Box(T, [2.2, 2.4, 1.6], 0xe6cfa8, [1, 1.2, 0]),
    );
    S.label("house", [1, 2.8, 0], 0.7);
    S.label("soil", [-6.4, -0.5, 1.2], 0.7);
    S.label("sand, gravel", [-6.4, -2.5, 1.2], 0.7);
    S.label("hard rock", [-6.4, -4.3, 1.2], 0.7);
    S.label("borewell", [3.7, -1.7, 1.2], 0.7);
    S.label("rain soaks in", [-2.4, 0.8, 1.2], 0.7);
    const pitName = S.label("rain pit", [-3.2, 1.9, 1.2], 0.7),
      pavingName = S.label("paving", [-4.6, 0.9, 1.2], 0.7);
    camera.position.set(0, -1.2, 15);
    S.orbit.target.set(0, -2.8, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 22;
    let pump = 6,
      years = 10,
      hasPit = false,
      paved = false;
    const put = () => {
      const soak = (paved ? 1.5 : 4) + (hasPit ? 3 : 0),
        want = -2.6 + (soak - pump) * 0.012 * years,
        // a borewell cannot pump below its own bottom, so the level stops falling there
        level = Math.min(TOP, Math.max(want, soak < pump ? WELL - 0.15 : FLOOR)),
        dry = level < WELL;
      water.scale.y = level - FLOOR;
      water.position.y = (level + FLOOR) / 2;
      table.position.y = level + 0.35;
      pumpName.position.y = 0.6 + pump * 0.22 + 0.4;
      pumpName.visible = pump > 0;
      pavingName.visible = paved;
      pit.visible = pitName.visible = hasPit;
      paving.visible = paved;
      soaks.forEach((a, i) => (a.visible = i < Math.round((soak / 7) * 6) && (i !== 1 || hasPit || !paved)));
      up.setLength(0.3 + pump * 0.22, 0.35, 0.25);
      up.setColor(dry ? 0x777777 : 0xffd23d);
      const flow =
        soak > pump
          ? "More soaks in than is pumped out: the water table rises."
          : soak < pump
            ? "More is pumped out than soaks in: the water table falls."
            : "Soaking in equals pumping: the water table stays put.";
      S.say(
        `${flow} After ${years} years: ${dry ? "the borewell is dry." : level >= TOP ? "the ground is full of water." : "the borewell still reaches water."} ${paved && !hasPit ? "Paving sends rain to drains. " : ""}${hasPit ? "The pit lets rain soak in. " : ""}(A model.)`,
      );
    };
    S.slider("Water pumped out", [0, 10, 6, 1], "", (v) => {
      pump = v;
      put();
    });
    S.slider("Years", [0, 30, 10, 1], "", (v) => {
      years = v;
      put();
    });
    S.toggle("Rain pit", false, (on) => {
      hasPit = on;
      put();
    });
    S.toggle("Ground paved over", false, (on) => {
      paved = on;
      put();
    });
  },
};

SIMS["just-right-water"] = {
  title: "Just right for water",
  run(S) {
    const { T, scene, camera } = S,
      K = 2.1, // scene units for one Earth-to-Sun distance
      star = lifeMesh(T, new T.SphereGeometry(1, 24, 16), new T.MeshBasicMaterial({ color: 0xffd25a }), [0, 0, 0]),
      band = new T.Mesh(
        new T.BufferGeometry(),
        new T.MeshBasicMaterial({ color: 0x35c46a, transparent: true, opacity: 0.35, side: T.DoubleSide }),
      ),
      path = new T.Mesh(
        new T.BufferGeometry(),
        new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.6, side: T.DoubleSide }),
      ),
      planet = lifeMesh(T, new T.SphereGeometry(0.4, 24, 16), lifeMat(T, 0x2f7fd6), [0, 0, 0]),
      air = lifeMesh(T, new T.SphereGeometry(0.4, 24, 16), lifeMat(T, 0xcfe6ff, 0.3), [0, 0, 0]),
      planetName = S.label("planet", [0, 0, 0], 0.8),
      stateName = S.label("", [0, 0, 0], 0.8),
      airName = S.label("air", [0, 0, 0], 0.8),
      orbitName = S.label("orbit", [0, 0, 0], 0.8),
      bandName = S.label("water zone", [0, 0.3, 0], 1),
      AIRS = ["Hardly any air", "Air like Earth's", "Thick air"];
    S.ambient.intensity = 1.4;
    S.sun.intensity = 0;
    const lamp = new T.PointLight(0xffffff, 2.5, 0, 0); // the star lights the planet the same at any distance, so the planet is easy to see
    scene.add(star, band, path, planet, air, lamp);
    S.label("star", [0, 1, 0], 0.8);
    camera.position.set(0, 9.5, 7.4);
    S.orbit.target.set(0, 0, 1.9);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 26;
    let bright = 1,
      far = 1,
      thick = 1,
      turn = 0.6;
    const ring = (mesh, a, b) => {
      mesh.geometry.dispose();
      mesh.geometry = new T.RingGeometry(a, b, 96).rotateX(-Math.PI / 2);
    };
    const put = () => {
      const heat = bright / far ** 2, // sunlight landing on the planet, with Earth's as 1
        state =
          thick === 0
            ? "bare"
            : heat > (thick === 2 ? 0.75 : 1.1)
              ? "hot"
              : heat < (thick === 2 ? 0.3 : 0.7)
                ? "ice"
                : "wet";
      star.scale.setScalar(0.45 + 0.3 * Math.sqrt(bright));
      star.material.color.set(bright < 0.5 ? 0xff7a45 : bright < 1.3 ? 0xffd25a : 0xfff1d6);
      ring(band, Math.sqrt(bright / 1.1) * K, Math.sqrt(bright / 0.3) * K);
      ring(path, far * K - 0.02, far * K + 0.02);
      bandName.position.set(0, 0.3, -Math.sqrt(bright / 0.3) * K - 0.6);
      orbitName.position.set(-Math.cos(turn) * far * K, 0.1, -Math.sin(turn) * far * K);
      orbitName.visible = far > 0.9;
      planet.position.set(Math.cos(turn) * far * K, 0, Math.sin(turn) * far * K);
      planet.material.color.set({ bare: 0x9a8f86, hot: 0xd9702e, ice: 0xe8f2fa, wet: 0x2f7fd6 }[state]);
      air.position.copy(planet.position);
      air.visible = thick > 0;
      air.scale.setScalar(thick === 2 ? 1.45 : 1.18);
      air.material.opacity = thick === 2 ? 0.45 : 0.22;
      // the three names of the planet stand in a column to its right
      planetName.position.copy(planet.position).add(new T.Vector3(1.3, 0.1, -0.8));
      stateName.position.copy(planet.position).add(new T.Vector3(1.3, 0.1, 0));
      stateName.userData.set({ bare: "no liquid", hot: "too hot", ice: "too cold", wet: "just right" }[state]);
      airName.position.copy(planet.position).add(new T.Vector3(1.3, 0.1, 0.8));
      airName.visible = thick > 0;
      S.say(
        `${AIRS[thick]}: ${
          {
            bare: "water cannot stay liquid on the ground, as on Mars.",
            hot: `oceans would turn to steam.${thick === 2 ? " Venus is hotter than closer Mercury." : ""}`,
            ice: "any water is ice.",
            wet: "water can stay liquid.",
          }[state]
        } Green band: where water can be liquid. (A model, not to scale.)`,
      );
    };
    const brightS = S.slider("Star's brightness (Sun = 1)", [0.2, 2, 1, 0.05], "", (v) => {
      bright = v;
      put();
    });
    const farS = S.slider("Distance (Earth's = 1)", [0.3, 2.5, 1, 0.01], "", (v) => {
      far = v;
      put();
    });
    const world = (d, a) => () => {
      thick = a;
      brightS.set(1);
      farS.set(d);
    };
    S.buttons([
      ["Like Earth", world(1, 1)],
      ["Like Venus", world(0.72, 2)],
      ["Like Mars", world(1.52, 0)],
    ]);
    S.buttons(
      ["Thin air", "Some air", "Thick air"].map((name, i) => [
        name,
        () => {
          thick = i;
          put();
        },
      ]),
    );
    S.frame((dt) => {
      if (S.calm) return;
      turn += (dt * 0.5) / far ** 1.5; // a far planet goes round more slowly
      put();
    });
  },
};

SIMS["where-is-the-sound"] = {
  title: "Where is the sound?",
  run(S) {
    const { T, scene, camera } = S,
      skin = lifeMat(T, 0xc98f62),
      ears = [-1, 1].map((s) =>
        lifeMesh(T, new T.SphereGeometry(0.28, 16, 12), lifeMat(T, 0xc98f62), [s * 1.05, 0, 0]),
      ),
      hand = w2Box(T, [0.25, 0.9, 1.1], 0x8a5a36, [1.5, 0, 0]),
      horn = lifeMesh(T, new T.SphereGeometry(0.4, 16, 12), lifeMat(T, 0xffd23d), [0, 0, 0]),
      hornName = S.label("speaker", [0, 0, 0], 0.9),
      waveName = S.label("slowed waves", [0, 0, 0], 0.9),
      tags = [S.label("", [-2.2, 0.5, 0.7], 0.9), S.label("", [2.2, 0.5, 0.7], 0.9)],
      handName = S.label("hand", [1.9, 0.5, 1.6], 0.9),
      waves = Array.from({ length: 5 }, () => {
        const m = new T.Mesh(
          new T.RingGeometry(0.97, 1, 96).rotateX(-Math.PI / 2),
          new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, side: T.DoubleSide }),
        );
        m.position.y = -0.3;
        return m;
      });
    scene.add(
      lifeMesh(T, new T.SphereGeometry(1, 32, 20), skin, [0, 0, 0], [1, 0.8, 1.15]),
      lifeMesh(T, new T.ConeGeometry(0.2, 0.5, 12), skin, [0, 0, -1.3], [1, 1, 1]),
      hand,
      horn,
      ...ears,
      ...waves,
    );
    S.label("nose", [0, 0.6, -1.9], 0.9);
    S.label("head", [0, 0.6, 0.2], 0.9);
    S.label("left ear", [-2.3, 0.5, -0.4], 0.9);
    S.label("right ear", [2.3, 0.5, -0.4], 0.9);
    camera.position.set(0, 16, 2.21);
    S.orbit.target.set(0, 0, 2.2);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 24;
    let angle = 60,
      covered = false;
    const rings = (t) =>
      waves.forEach((w, k) => {
        const r = S.calm ? 1.5 + k * 1.5 : (t * 1.4 + k * 1.5) % 7.5;
        w.position.x = horn.position.x;
        w.position.z = horn.position.z;
        w.scale.set(r, 1, r);
        w.material.opacity = 0.8 * (1 - r / 7.5);
      });
    const put = () => {
      const a = (angle * Math.PI) / 180;
      horn.position.set(4.5 * Math.sin(a), 0, -4.5 * Math.cos(a));
      hornName.position.copy(horn.position).add(new T.Vector3(0, 0.6, 0).addScaledVector(horn.position, 0.22));
      waveName.position.copy(horn.position).lerp(new T.Vector3(0, 0.6, 0), 0.5);
      const [dl, dr] = ears.map((e) => e.position.distanceTo(horn.position)),
        // one unit here is about 9 cm (half a head); sound goes about 343 m a second in air
        gap = ((Math.abs(dl - dr) * 0.09) / 343) * 1000,
        same = gap < 0.03,
        first = dl < dr ? 0 : 1;
      ears.forEach((e, i) => e.material.color.set(!same && i === first ? 0xffd23d : 0xc98f62));
      tags.forEach((tag, i) => tag.userData.set(same ? "same time" : i === first ? "first" : "later"));
      hand.visible = handName.visible = covered;
      rings(0);
      S.say(
        (same
          ? "The sound reaches both ears together. Straight ahead or straight behind? With no gap to compare, it is hard to tell."
          : `The ${first ? "right" : "left"} ear hears it first, the other about ${gap.toFixed(1)} thousandths of a second later. The brain uses this gap to find the direction.`) +
          (covered ? " The hand makes pointing harder." : ""),
      );
    };
    S.slider("Where the sound is", [-180, 180, 60, 5], "°", (v) => {
      angle = v;
      put();
    });
    S.toggle("Cover the right ear", false, (on) => {
      covered = on;
      put();
    });
    S.frame((dt, t) => S.calm || rings(t));
  },
};

SIMS["bumps-or-dents"] = {
  title: "Bumps or dents?",
  run(S) {
    const { T, scene, camera } = S,
      SPOTS = [
        [-2.5, -1.4, 1],
        [0, -1.4, -1],
        [2.5, -1.4, 1],
        [-2.5, 1.4, -1],
        [0, 1.4, 1],
        [2.5, 1.4, -1],
      ], // x, z, and +1 for a bump or -1 for a dent
      geo = new T.PlaneGeometry(8.4, 6, 126, 90).rotateX(-Math.PI / 2),
      p = geo.attributes.position,
      lampBall = lifeMesh(
        T,
        new T.SphereGeometry(0.3, 16, 12),
        new T.MeshBasicMaterial({ color: 0xffd23d }),
        [0, 0, 0],
      ),
      lampName = S.label("lamp", [0, 0, 0], 1),
      names = SPOTS.map(([x, z, up]) => S.label(up > 0 ? "bump" : "dent", [x, 0.7, z], 1));
    S.label("grey plate", [-3, 0.3, -3.6], 1);
    for (let i = 0; i < p.count; i++) {
      let y = 0;
      for (const [x, z, up] of SPOTS) {
        const d = Math.hypot(p.getX(i) - x, p.getZ(i) - z);
        if (d < 1) y += up * 0.45 * Math.cos((d * Math.PI) / 2) ** 2;
      }
      p.setY(i, y);
    }
    geo.computeVertexNormals();
    scene.add(new T.Mesh(geo, new T.MeshStandardMaterial({ color: 0xb9b9b9, roughness: 0.95 })), lampBall);
    S.ambient.intensity = 0.45;
    S.sun.intensity = 2.6;
    S.orbit.target.set(0, 0, 1.8);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    let from = 0,
      named = false,
      tilted = false;
    const view = () => camera.position.set(0, tilted ? 6.2 : 14, tilted ? 15.3 : 1.81);
    const put = () => {
      const a = (from * Math.PI) / 180,
        below = Math.abs(from) > 120,
        above = Math.abs(from) < 60;
      S.sun.position.set(8 * Math.sin(a), 3.5, -8 * Math.cos(a));
      lampBall.position.set(4.6 * Math.sin(a), 0.4, -3.4 * Math.cos(a));
      lampName.position.copy(lampBall.position).add(new T.Vector3(0, 0.5, 0.5));
      names.forEach((n) => (n.visible = named));
      S.say(
        (above
          ? "Light from the top, where the brain expects it: the three that look like bumps are bumps."
          : below
            ? "Light from the bottom: bumps now look like dents, and dents like bumps. The brain still guesses light comes from above."
            : "Light from the side: harder to tell bumps from dents.") +
          " Same plate, only the light moved. Tilt to check.",
      );
    };
    view();
    S.slider("Light comes from", [-180, 180, 0, 5], "°", (v) => {
      from = v;
      put();
    });
    S.buttons([
      [
        "Tilt the view",
        (bt) => {
          tilted = !tilted;
          bt.textContent = tilted ? "Look from above" : "Tilt the view";
          view();
        },
      ],
    ]);
    S.toggle("Name them", false, (on) => {
      named = on;
      put();
    });
  },
};

SIMS["run-and-tumble"] = {
  title: "Run and tumble",
  run(S) {
    const { T, scene, camera } = S,
      COUNT = 14,
      rnd = simRandom(11),
      cv = document.createElement("canvas"),
      g = cv.getContext("2d"),
      sugar = new T.Mesh(
        new T.CircleGeometry(3.4, 48).rotateX(-Math.PI / 2),
        new T.MeshBasicMaterial({ map: new T.CanvasTexture(cv), transparent: true }),
      ),
      sugarName = S.label("sugar", [0, 0.6, 0], 1.1),
      score = S.label("", [0, 0.6, -4.2], 1.1),
      whiteName = S.label("the white one", [0, 0.6, 0], 1.1),
      pathName = S.label("its path", [0, 0.2, 0], 1.1),
      beeName = S.label("bacteria", [0, 0.6, 0], 1.1),
      trailGeo = new T.BufferGeometry(),
      TRAIL = 400,
      swimmers = Array.from({ length: COUNT }, (_, i) => {
        const body = new T.Group();
        body.add(
          lifeMesh(
            T,
            new T.CapsuleGeometry(0.1, 0.3, 4, 10).rotateZ(Math.PI / 2),
            lifeMat(T, i ? 0x7fd6a0 : 0xffffff),
            [0, 0, 0],
          ),
          lifeMesh(
            T,
            new T.CylinderGeometry(0.02, 0.02, 0.6, 6).rotateZ(Math.PI / 2),
            lifeMat(T, 0xcfe6d8),
            [-0.5, 0, 0],
          ),
        );
        scene.add(body);
        return { body, x: (rnd() - 0.5) * 7, z: (rnd() - 0.5) * 7, way: rnd() * 6.28, memory: 0 };
      });
    cv.width = cv.height = 128;
    const glow = g.createRadialGradient(64, 64, 2, 64, 64, 64);
    glow.addColorStop(0, "rgba(255,210,61,.95)");
    glow.addColorStop(1, "rgba(255,210,61,0)");
    g.fillStyle = glow;
    g.fillRect(0, 0, 128, 128);
    trailGeo.setAttribute("position", new T.Float32BufferAttribute(new Float32Array(TRAIL * 3), 3));
    scene.add(
      sugar,
      new T.Line(trailGeo, new T.LineBasicMaterial({ color: 0xffffff })),
      lifeMesh(T, new T.CircleGeometry(5, 48).rotateX(-Math.PI / 2), lifeMat(T, 0x1d3a5c), [0, -0.05, 0]),
    );
    S.label("water drop", [-4.2, 0.2, -2.6], 1.1);
    camera.position.set(0, 16, 5.5);
    S.orbit.target.set(0, 0, 2);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 24;
    let shown = 3, // the bacterium that carries the name "bacteria"; a far one, so the name stays clear of the sugar
      food = 2.5,
      sensing = true,
      trail = [];
    const taste = (b) => Math.exp(-((b.x - food) ** 2 + b.z ** 2) / 9);
    // one small step of time for every bacterium: swim straight, and now and then tumble to a new, random direction
    const step = (dt) => {
      for (const b of swimmers) {
        b.x += Math.cos(b.way) * 1.5 * dt;
        b.z += Math.sin(b.way) * 1.5 * dt;
        const now = taste(b),
          // sensing: put off the tumble while the sugar is getting stronger than a moment ago, tumble sooner if weaker
          rate = sensing ? (now > b.memory ? 0.25 : 3) : 1;
        b.memory += (now - b.memory) * Math.min(1, dt / 0.5);
        if (Math.hypot(b.x, b.z) > 4.8 || rnd() < rate * dt) {
          b.way = rnd() * 6.28;
          const far = Math.hypot(b.x, b.z);
          if (far > 4.8) (b.x *= 4.8 / far), (b.z *= 4.8 / far);
        }
      }
      trail.push(swimmers[0].x, 0.05, swimmers[0].z);
      if (trail.length > TRAIL * 3) trail = trail.slice(3);
    };
    const show = () => {
      for (const b of swimmers) {
        b.body.position.set(b.x, 0.1, b.z);
        b.body.rotation.y = -b.way;
      }
      trailGeo.attributes.position.array.set(trail);
      trailGeo.attributes.position.needsUpdate = true;
      trailGeo.setDrawRange(0, trail.length / 3);
      sugar.position.set(food, 0, 0);
      sugarName.position.set(food, 0.6, 3);
      // the two bacterium names stand on the sides facing away from each other
      if (Math.hypot(swimmers[shown].x - food, swimmers[shown].z) < 2.6)
        shown = Math.max(
          1,
          swimmers.findIndex((b, i) => i && Math.hypot(b.x - food, b.z) > 3.2),
        );
      const [w, o] = [swimmers[0], swimmers[shown]],
        gap = Math.hypot(o.x - w.x, o.z - w.z) || 1,
        [ax, az] = [(o.x - w.x) / gap, (o.z - w.z) / gap];
      whiteName.position.set(w.x - ax * 1.1, 0.6, w.z - az * 1.1 - 0.3);
      beeName.position.set(o.x + ax * 1.1, 0.6, o.z + az * 1.1 + 0.3);
      if (trail.length > 150) pathName.position.set(trail[0], 0.2, trail[2] + 0.6);
      score.userData.set(`${swimmers.filter((b) => Math.hypot(b.x - food, b.z) < 1.7).length}/${COUNT} at sugar`);
    };
    const jump = (seconds) => {
      for (let i = 0; i < seconds * 30; i++) step(1 / 30);
      show();
    };
    S.slider("Move the sugar", [-3, 3, 2.5, 0.1], "", (v) => {
      food = v;
      show();
    });
    S.toggle("Sensing", true, (on) => {
      sensing = on;
      S.say(
        on
          ? "Bacteria run straight, then tumble to a new way. They cannot see sugar: when it gets stronger they put off tumbling. Is that deciding? People still argue. (Drawn far bigger than life.)"
          : "Sensing is off: they tumble just as often whatever they taste, so they wander everywhere and gather nowhere.",
      );
    });
    S.buttons([["Jump ahead", () => jump(4)]]);
    jump(9);
    S.frame((dt) => {
      if (S.calm) return;
      step(dt);
      show();
    });
  },
};

SIMS["halving-strip"] = {
  title: "The halving strip",
  run(S) {
    const { T, scene, camera } = S,
      LONG = 8,
      MAX = 12,
      pieces = Array.from({ length: MAX }, (_, k) => {
        const w = LONG / 2 ** (k + 1);
        return w2Box(T, [w, 0.7, 0.2], k % 2 ? 0xffb347 : 0x4fa3e0, [-LONG / 2 + LONG - 2 * w + w / 2, 0, 0]);
      }),
      rest = w2Box(T, [1, 0.7, 0.2], 0xffffff, [0, 0, 0], 0.3),
      restName = S.label("left over", [0, -1.5, 0], 0.7),
      tiny = S.label("tiny pieces", [3.7, 1.3, 0.3], 0.7),
      names = [0, 1, 2, 3].map((k) =>
        S.label(`1/${2 ** (k + 1)}`, [pieces[k].position.x, k % 2 ? 0.7 : -0.7, 0.3], 0.7),
      );
    scene.add(...pieces, rest, w2Box(T, [LONG, 0.7, 0.2], 0x9a7ad6, [0, 2, 0]));
    S.label("one whole strip", [0, 2, 0.3], 0.7);
    camera.position.set(0, -1.15, 9.5);
    S.orbit.target.set(0, -1.15, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 20;
    S.slider("Cuts", [0, MAX, 3, 1], "", (n) => {
      const left = LONG / 2 ** n;
      pieces.forEach((p, k) => (p.visible = k < n));
      names.forEach((l, k) => (l.visible = k < n));
      tiny.visible = n > 4;
      rest.scale.x = left;
      rest.position.x = LONG / 2 - left / 2;
      restName.position.x = Math.min(3.2, rest.position.x);
      S.say(
        n === 0
          ? "One whole strip, and a second one to cut. Cut it in half and lay one half down."
          : `${n} ${n === 1 ? "cut" : "cuts"}: ${n === 1 ? "1/2" : `${n < 4 ? "1/2 + 1/4" + (n === 3 ? " + 1/8" : "") : "1/2 + 1/4 + 1/8 + …"} = ${2 ** n - 1}/${2 ** n}`} laid down, 1/${2 ** n} left over. Cut for ever and the pieces add up to exactly 1.`,
      );
    });
  },
};

SIMS["domino-line"] = {
  title: "The domino line",
  run(S) {
    const { T, scene, camera } = S,
      COUNT = 8,
      TALL = 1,
      THICK = 0.15,
      FALL = 0.45, // seconds for one domino to go down
      dominoes = Array.from({ length: COUNT }, (_, i) => {
        const hinge = new T.Group(); // turns about the bottom edge on the side it falls towards
        hinge.add(w2Box(T, [THICK, TALL, 0.6], i ? 0xf2efe6 : 0xffd23d, [-THICK / 2, TALL / 2, 0]));
        scene.add(hinge);
        return hinge;
      }),
      bell = lifeMesh(T, new T.SphereGeometry(0.22, 16, 12), lifeMat(T, 0xc9a227), [0, 0.3, 0]),
      ding = S.label("Ding!", [0, 1.8, 0], 0.9),
      names = {
        first: S.label("first domino", [0, 1.6, 0], 0.7),
        rest: S.label("dominoes", [0, 0.55, 0.6], 0.7),
        gap: S.label("gap", [0, -0.45, 0.5], 0.7),
        bell: S.label("bell", [0, 0.95, 0], 0.7),
        table: S.label("table", [0, -0.45, 0.5], 0.7),
      },
      ground = w2Box(T, [1, 0.1, 1.6], 0x5a6b8a, [0, -0.05, 0]);
    scene.add(bell, ground);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 30;
    let gap = 0.6,
      missing = false,
      pushedAt = S.calm ? null : -0.8, // the first push comes by itself after a moment
      now = 0,
      plan = [];
    // which dominoes fall, when each one starts, and where each comes to rest
    const lay = () => {
      const pitch = gap + THICK,
        line = dominoes.map((d, i) => ({ d, x: (i - (COUNT - 1) / 2) * pitch, there: !(missing && i === 4) })),
        there = line.filter((o) => o.there);
      let start = 0,
        going = true;
      plan = there.map((o, k) => {
        const next = there[k + 1],
          room = next ? next.x - o.x - THICK : TALL * 0.8, // the bell hangs just within reach of the last one
          hits = room < TALL,
          one = {
            ...o,
            start,
            falls: going,
            end: going ? (hits && next ? Math.PI / 2 - Math.asin(THICK / (room + THICK)) : Math.PI / 2) : 0,
          };
        if (going && hits) start += FALL * Math.sqrt(Math.asin(room / TALL) / one.end);
        going = going && hits;
        return one;
      });
      line.forEach((o) => {
        o.d.position.x = o.x + THICK / 2;
        o.d.visible = o.there;
      });
      const span = (COUNT - 1) * pitch + 2.4;
      bell.position.x = line[COUNT - 1].x + THICK / 2 + TALL * 0.8 + 0.22;
      ding.position.x = names.bell.position.x = bell.position.x;
      ground.scale.x = span + 1.5;
      names.first.position.x = line[0].x;
      names.rest.position.x = line[5].x;
      names.gap.position.x = (line[0].x + line[1].x) / 2;
      names.gap.visible = !missing;
      names.table.position.x = -span / 2 - 0.2;
      camera.position.set(0, 0.2 + span * 0.17, 2.5 + span * 0.97);
      S.orbit.target.set(0, -1.2, 0);
      draw();
    };
    const draw = () => {
      const t = pushedAt === null ? -1 : now - pushedAt,
        fallen = plan.filter((o) => o.falls),
        all = fallen.length === plan.length,
        over = t > (fallen.at(-1)?.start || 0) + FALL;
      for (const o of plan)
        o.d.rotation.z = -(o.falls && t > o.start ? o.end * Math.min(1, ((t - o.start) / FALL) ** 2) : 0);
      const rang = all && over;
      ding.visible = rang;
      bell.material.color.set(rang ? 0xffe066 : 0xc9a227);
      S.say(
        t < 0
          ? "Push the yellow domino: your push is the cause. What will the effect be at the far end?"
          : !over
            ? "Each falling domino pushes the next: the effect of one push becomes the cause of the next fall."
            : all
              ? "Every domino fell and the bell rang: one small push caused a whole chain, each fall causing the next."
              : `The chain stopped after domino ${fallen.length}: the gap there is wider than a domino is tall. No push, no fall.`,
      );
    };
    S.slider("Gap (a domino is 1 tall)", [0.2, 1.4, 0.6, 0.05], "", (v) => {
      gap = v;
      pushedAt = pushedAt < 0 ? pushedAt : null;
      lay();
    });
    S.toggle("Take one out", false, (on) => {
      missing = on;
      pushedAt = pushedAt < 0 ? pushedAt : null;
      lay();
    });
    S.buttons([
      [
        "Push",
        () => {
          pushedAt = S.calm ? now - 99 : now;
          draw();
        },
      ],
      [
        "Stand them up",
        () => {
          pushedAt = null;
          draw();
        },
      ],
    ]);
    S.frame((dt) => {
      now += dt;
      if (pushedAt !== null) draw();
    });
  },
};

SIMS["push-the-frame"] = {
  title: "Push the frame",
  run(S) {
    const { T, scene, camera } = S,
      V = (x, y) => new T.Vector3(x, y, 0),
      LONG = 2.4,
      A = V(-3.4, 0),
      B = V(-1, 0),
      tri = [V(1, 0), V(3.4, 0), V(2.2, 2.08)],
      bars = Array.from({ length: 7 }, () => w2Bar(T, 0.09, 0xd9a05b)),
      brace = w2Bar(T, 0.09, 0xe0503c),
      pins = Array.from({ length: 7 }, () =>
        lifeMesh(T, new T.SphereGeometry(0.16, 12, 10), lifeMat(T, 0x555b66), [0, 0, 0]),
      ),
      braceName = S.label("brace", [0, 0, 0.3], 0.7),
      pushNames = [S.label("push", [0, 0, 0.3], 0.7), S.label("push", [0, 0, 0.3], 0.7)],
      pushes = [0, 1].map(() => new T.ArrowHelper(new T.Vector3(1, 0, 0), new T.Vector3(), 1, 0xffd23d, 0.35, 0.25));
    scene.add(...bars, brace, ...pins, ...pushes, w2Box(T, [9, 0.2, 2], 0x5a6b8a, [0, -0.2, 0]));
    S.label("square", [-2.2, 3.2, 0.3], 0.75);
    S.label("triangle", [2.2, 3.2, 0.3], 0.75);
    S.label("stick", [2.2, -0.7, 0.3], 0.75);
    S.label("corner pin", [-4.3, -0.7, 0.3], 0.75);
    S.label("board", [0, -0.7, 0.3], 0.75);
    camera.position.set(0, 0.7, 10.5);
    S.orbit.target.set(0, -0.35, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 20;
    let push = 4,
      braced = false;
    const put = () => {
      // the corners are hinges: the bars keep their lengths, only the angles at the corners can change
      const lean = (braced ? 0.004 : 0.1) * push,
        up = V(Math.sin(lean) * LONG, Math.cos(lean) * LONG),
        D = A.clone().add(up),
        C = B.clone().add(up),
        ends = [
          [A, B],
          [B, C],
          [C, D],
          [D, A],
          [tri[0], tri[1]],
          [tri[1], tri[2]],
          [tri[2], tri[0]],
        ];
      bars.forEach((b, i) => simLay(T, b, ...ends[i]));
      [A, B, C, D, ...tri].forEach((p, i) => pins[i].position.copy(p));
      brace.visible = braceName.visible = braced;
      simLay(T, brace, A, C);
      braceName.position.set(-2.2, 1.2, 0.3);
      [D, tri[2]].forEach((p, i) => {
        const long = 0.3 + push * 0.13;
        pushes[i].position.set(p.x - long - 0.2, p.y, 0);
        pushes[i].setLength(long, 0.3, 0.22);
        pushes[i].visible = pushNames[i].visible = push > 0;
        pushNames[i].position.set(p.x - long - 0.95, p.y, 0.3);
      });
      S.say(
        push === 0
          ? "Two frames of sticks joined at the corners by pins. Push them sideways."
          : braced
            ? "The brace turns the square into two triangles, and it stands firm. Look for braces in bamboo scaffolding, roof frames and electricity towers."
            : "Same push on both: the square leans into a diamond as its corners change angle. A triangle cannot: three fixed sides allow one shape. (Loose pins; real buildings have stiff joints.)",
      );
    };
    S.slider("Push", [0, 10, 4, 1], "", (v) => {
      push = v;
      put();
    });
    S.toggle("Add a brace", false, (on) => {
      braced = on;
      put();
    });
  },
};

SIMS["weave-a-cloth"] = {
  title: "Weave a cloth",
  run(S) {
    const { T, scene, camera } = S,
      WARPS = 8,
      PITCH = 0.8,
      LIFT = 0.13,
      cloth = new T.Group(),
      loom = new T.Group(),
      at = (i) => (i - (WARPS - 1) / 2) * PITCH,
      warpName = S.label("warp: blue", [0, 0.5, 0], 0.9),
      weftName = S.label("weft: red", [0, 0.5, 0], 0.9),
      barName = S.label("loom bar", [0, 0.4, -4.4], 0.9);
    for (const z of [-3.6, 3.6]) loom.add(w2Box(T, [7.4, 0.25, 0.25], 0x8a5a36, [0, -0.1, z]));
    cloth.matrixAutoUpdate = false;
    scene.add(cloth, loom);
    camera.position.set(0, 9.5, 9.7);
    S.orbit.target.set(0, 0, 2.2);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 22;
    let rows = 5,
      twill = false,
      slant = 0,
      weftAt = new T.Vector3();
    // is the weft above the warp where row j crosses warp i?
    const over = (i, j) => (twill ? (((i - j) % 4) + 4) % 4 < 2 : (i + j) % 2 === 0);
    const build = () => {
      cloth.children.forEach((m) => m.geometry.dispose());
      cloth.clear();
      for (let i = 0; i < WARPS; i++) {
        const pts = [[at(i), 0, -3.6]];
        for (let j = 0; j < rows; j++) pts.push([at(i), over(i, j) ? -LIFT : LIFT, at(j)]);
        pts.push([at(i), 0, at(rows - 1) + 0.6], [at(i), 0, 3.6]);
        cloth.add(simTube(T, pts, 0.11, lifeMat(T, 0x2e4a9e)));
      }
      // one weft thread goes across, turns back at the edge, and comes across again
      const weft = [];
      for (let j = 0; j < rows; j++) {
        const row = [[at(-1) + 0.2, 0, at(j)]];
        for (let i = 0; i < WARPS; i++) row.push([at(i), over(i, j) ? LIFT : -LIFT, at(j)]);
        row.push([at(WARPS) - 0.2, 0, at(j)]);
        weft.push(...(j % 2 ? row.reverse() : row));
      }
      cloth.add(simTube(T, weft, 0.11, lifeMat(T, 0xd9532f)));
      weftAt = new T.Vector3(at(WARPS) + 0.1, 0.5, at(rows - 1));
      pull();
    };
    function pull() {
      // pulled corner to corner, the little squares between threads turn into diamonds; no thread gets longer
      const a = (slant * 2.4 * Math.PI) / 180;
      cloth.matrix.set(Math.cos(a), 0, Math.sin(a), 0, 0, 1, 0, 0, Math.sin(a), 0, Math.cos(a), 0, 0, 0, 0, 1);
      loom.visible = barName.visible = slant === 0;
      // the names ride on the cloth as it is pulled
      warpName.position.set(at(0) - 0.3, 0.5, -2.9).applyMatrix4(cloth.matrix);
      weftName.position.copy(weftAt).applyMatrix4(cloth.matrix);
      S.say(
        slant > 0
          ? "Pulled on the slant, the cloth stretches a lot: the threads swing like scissors and none gets longer. Pulled along the threads, woven cloth hardly stretches."
          : twill
            ? "Twill: red weft over two blue warp threads, under two, each row stepping one along. That makes slanting lines, as on jeans. (One of many patterns; drawn very loose.)"
            : "Plain weave: red weft over one blue warp thread, under the next; the next row does the opposite. The weft turns back at each edge. (Drawn very loose.)",
      );
    }
    S.slider("Rows woven", [1, 8, 5, 1], "", (v) => {
      rows = v;
      build();
    });
    S.slider("Pull on the slant", [0, 10, 0, 1], "", (v) => {
      slant = v;
      pull();
    });
    S.buttons(
      ["Plain weave", "Twill"].map((name, i) => [
        name,
        () => {
          twill = !!i;
          build();
        },
      ]),
    );
  },
};

SIMS["over-the-curve"] = {
  title: "A signal over the curve of the Earth",
  run(S) {
    const { T, scene, camera } = S,
      R = 10,
      towers = [w2Bar(T, 0.12, 0xd8dde6), w2Bar(T, 0.12, 0xd8dde6)],
      lamp = lifeMesh(T, new T.SphereGeometry(0.3, 16, 12), new T.MeshBasicMaterial({ color: 0xffd23d }), [0, 0, 0]),
      eye = lifeMesh(T, new T.SphereGeometry(0.26, 16, 12), lifeMat(T, 0xffffff), [0, 0, 0]),
      beamGeo = new T.BufferGeometry(),
      beam = new T.Line(beamGeo, new T.LineBasicMaterial({ color: 0xffd23d })),
      lampName = S.label("lamp", [0, 0, 0], 1.2),
      eyeName = S.label("watcher", [0, 0, 0], 1.2),
      towerNames = [S.label("tower", [0, 0, 0], 1.2), S.label("tower", [0, 0, 0], 1.2)],
      beamName = S.label("light beam", [0, 0, 0], 1.2),
      verdict = S.label("", [0, 5.3, 0], 1.5);
    S.label("curved Earth", [0, -3.4, 0], 1.2);
    beamGeo.setAttribute("position", new T.Float32BufferAttribute(new Float32Array(6), 3));
    scene.add(
      ...towers,
      lamp,
      eye,
      beam,
      lifeMesh(T, new T.CircleGeometry(R, 160), new T.MeshBasicMaterial({ color: 0x2f6fb0 }), [0, -R, 0]),
    );
    camera.position.set(0, -1.4, 17.5);
    S.orbit.target.set(0, -2.2, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 40;
    const high = [0.8, 0.8];
    let apart = 60;
    // a point `h` above the ground, `deg` degrees round the Earth from the top
    const spot = (deg, h) => {
      const a = (deg * Math.PI) / 180;
      return new T.Vector3(Math.sin(a) * (R + h), Math.cos(a) * (R + h) - R, 0);
    };
    const put = () => {
      const tops = [spot(-apart / 2, high[0]), spot(apart / 2, high[1])],
        centre = new T.Vector3(0, -R, 0),
        along = tops[1].clone().sub(tops[0]),
        // the nearest the straight line comes to the centre of the Earth: less than R means the ground is in the way
        k = Math.max(0, Math.min(1, centre.clone().sub(tops[0]).dot(along) / along.lengthSq())),
        clear = tops[0].clone().addScaledVector(along, k).distanceTo(centre) >= R;
      let end = tops[1];
      if (!clear) {
        // where the light meets the ground: the first point of the line that is R from the centre
        const f = tops[0].clone().sub(centre),
          b = f.dot(along) / along.lengthSq(),
          c = (f.lengthSq() - R * R) / along.lengthSq();
        end = tops[0].clone().addScaledVector(along, -b - Math.sqrt(Math.max(0, b * b - c)));
      }
      towers.forEach((t, i) => simLay(T, t, spot((i ? 1 : -1) * (apart / 2), -0.05), tops[i]));
      lamp.position.copy(tops[0]);
      eye.position.copy(tops[1]);
      lampName.position.copy(tops[0]).add(new T.Vector3(-1.5, 0.5, 0));
      eyeName.position.copy(tops[1]).add(new T.Vector3(1.7, 0.5, 0));
      towerNames.forEach((n, i) => {
        n.position.copy(spot((i ? 1 : -1) * (apart / 2), -1.2));
        n.visible = high[i] > 0.5;
      });
      beamName.position
        .copy(clear ? tops[0].clone().add(tops[1]).multiplyScalar(0.5) : end)
        .add(new T.Vector3(clear ? 0 : 1.2, clear ? -1.1 : 1.1, 0));
      beamGeo.attributes.position.array.set([...tops[0].toArray(), ...end.toArray()]);
      beamGeo.attributes.position.needsUpdate = true;
      beam.material.color.set(clear ? 0xffd23d : 0xff6b4a);
      verdict.userData.set(clear ? "can see the lamp" : "hidden by the curve");
      S.say(
        `${clear ? "The straight line clears the ground: the signal gets through." : "The Earth curves up in the way: the light hits the ground first."} Height helps (hilltop fires, lighthouses). (Curve drawn far too strong; from a beach the sea ends about 4 km away.)`,
      );
    };
    S.slider("Lamp height", [0, 3, 0.8, 0.1], "", (v) => {
      high[0] = v;
      put();
    });
    S.slider("Watcher height", [0, 3, 0.8, 0.1], "", (v) => {
      high[1] = v;
      put();
    });
    S.slider("How far apart", [20, 80, 60, 1], "", (v) => {
      apart = v;
      put();
    });
  },
};

SIMS["bee-dance"] = {
  title: "The bee's dance is a map",
  run(S) {
    const { T, scene, camera } = S,
      cv = document.createElement("canvas"),
      g = cv.getContext("2d"),
      HIVE = [0, 0.3],
      MID = [0, 3], // the middle of the dance, on the comb
      bee = new T.Group(),
      danceGeo = new T.BufferGeometry(),
      toFlowers = w2Bar(T, 0.04, 0xffffff),
      flowers = new T.Group(),
      flowerName = S.label("flowers", [0, 0, 0], 0.95),
      beeName = S.label("bee", [0, 0, -2.2], 0.95),
      danceName = S.label("dance path", [0, 0, -2.2], 0.95),
      runName = S.label("waggle run", [0, 0, -2.2], 0.95),
      flightName = S.label("flight path", [0, 0, 0], 0.95),
      run = new T.ArrowHelper(new T.Vector3(0, 1, 0), new T.Vector3(), 1, 0xffd23d, 0.35, 0.3);
    cv.width = cv.height = 256;
    g.fillStyle = "#c98a1e";
    g.fillRect(0, 0, 256, 256);
    g.strokeStyle = "#7a4d0c";
    g.lineWidth = 3;
    for (let row = 0; row < 12; row++)
      for (let col = 0; col < 10; col++) {
        g.beginPath();
        for (let k = 0; k <= 6; k++)
          g.lineTo(
            col * 30 + (row % 2) * 15 + 17 * Math.cos((k * Math.PI) / 3 + Math.PI / 6),
            row * 26 + 17 * Math.sin((k * Math.PI) / 3 + Math.PI / 6),
          );
        g.stroke();
      }
    bee.add(
      lifeMesh(T, new T.SphereGeometry(0.2, 12, 10), lifeMat(T, 0xf2b01e), [-0.2, 0, 0], [1.5, 0.8, 0.8]),
      lifeMesh(T, new T.SphereGeometry(0.15, 12, 10), lifeMat(T, 0x5a3a1a), [0.2, 0, 0]),
      lifeMesh(T, new T.SphereGeometry(0.1, 12, 10), lifeMat(T, 0x22180c), [0.42, 0, 0]),
      w2Box(T, [0.06, 0.34, 0.34], 0x22180c, [-0.2, 0, 0]),
      w2Box(T, [0.5, 0.2, 0.02], 0xffffff, [-0.1, 0.22, 0.14], 0.5),
      w2Box(T, [0.5, 0.2, 0.02], 0xffffff, [-0.1, -0.22, 0.14], 0.5),
    );
    for (const [x, z] of [
      [0, 0],
      [0.22, 0.1],
      [-0.15, 0.2],
      [0.05, -0.22],
    ])
      flowers.add(lifeMesh(T, new T.SphereGeometry(0.12, 10, 8), lifeMat(T, 0xff7ab8), [x, 0.12, z]));
    danceGeo.setAttribute("position", new T.Float32BufferAttribute(new Float32Array(130 * 3), 3));
    bee.scale.setScalar(1.4);
    scene.add(
      bee,
      run,
      flowers,
      toFlowers,
      new T.Line(danceGeo, new T.LineBasicMaterial({ color: 0xffffff })),
      lifeMesh(
        T,
        new T.PlaneGeometry(6.4, 5.2),
        new T.MeshBasicMaterial({ map: new T.CanvasTexture(cv) }),
        [0, 3, -2.6],
      ),
      lifeMesh(T, new T.PlaneGeometry(6.4, 5.6).rotateX(-Math.PI / 2), lifeMat(T, 0x4f9a4a), [0, 0, 0.2]),
      w2Box(T, [0.45, 0.4, 0.45], 0xb07a3a, [HIVE[0], 0.2, HIVE[1]]),
      lifeMesh(T, new T.SphereGeometry(0.28, 16, 12), new T.MeshBasicMaterial({ color: 0xffd23d }), [0, 0.3, -2.2]),
      new T.ArrowHelper(new T.Vector3(0, 1, 0), new T.Vector3(-2.7, 1.2, -2.5), 3.4, 0xffffff, 0.4, 0.25),
      new T.ArrowHelper(new T.Vector3(0, 0, -1), new T.Vector3(...[HIVE[0], 0.06, HIVE[1]]), 2.1, 0xffd23d, 0.3, 0.2),
    );
    S.label("up", [-2.7, 5.1, -2.5], 0.95);
    S.label("honeycomb", [1.8, 6, -2.5], 0.95);
    const sunWay = S.label("to the Sun", [-1.8, 0.3, -1], 0.95);
    S.label("Sun", [0, 1, -2.1], 0.95);
    const hiveName = S.label("hive", [0, 0.3, HIVE[1] + 0.6], 0.95);
    S.label("grass", [2.6, 0.2, -1.5], 0.95);
    camera.position.set(0, 8.5, 13.4);
    S.orbit.target.set(0, 0.8, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 22;
    let angle = 40,
      km = 1.5,
      path = [];
    const put = () => {
      const a = (angle * Math.PI) / 180,
        dir = [Math.sin(a), Math.cos(a)], // on the comb: to the right, and up
        long = 1 + km * 0.8,
        r = long / 2,
        side = [dir[1], -dir[0]],
        pt = (along, across) => [
          MID[0] + dir[0] * along + side[0] * across,
          MID[1] + dir[1] * along + side[1] * across,
        ];
      // the dance: a straight waggle run, a half circle back on one side, the run again, a half circle on the other side
      path = [];
      for (const turn of [1, -1]) {
        for (let k = 0; k <= 32; k++) path.push([...pt(-r + (long * k) / 32, 0), true]);
        for (let k = 1; k < 32; k++) {
          const b = (Math.PI * k) / 32;
          path.push([...pt(r * Math.cos(b), turn * r * Math.sin(b)), false]);
        }
      }
      danceGeo.attributes.position.array.set(path.flatMap(([x, y]) => [x, y, -2.55]));
      danceGeo.attributes.position.needsUpdate = true;
      danceGeo.setDrawRange(0, path.length);
      run.position.set(...pt(-r, 0), -2.5);
      run.setDirection(new T.Vector3(dir[0], dir[1], 0));
      run.setLength(long + 0.35, 0.35, 0.3);
      const far = 0.3 + km * 0.72,
        patch = new T.Vector3(HIVE[0] + Math.sin(a) * far, 0.06, HIVE[1] - Math.cos(a) * far);
      flowers.position.copy(patch);
      // on the ground, the names stand on the side of the line facing away from each other
      const out = patch.x >= 0 ? 1 : -1;
      flowerName.position.copy(patch).add(new T.Vector3(out * 1.5, 1.4, 0));
      sunWay.position.x = -out * 1.8;
      flightName.position.set(HIVE[0] + patch.x * 0.5 + out * 1.3, 0.4, (HIVE[1] + patch.z) / 2 + 0.5);
      hiveName.position.x = -out * 1.6;
      flightName.visible = km > 0.9;
      danceName.position.set(...pt(0, r + 0.7), -2.2);
      runName.position.set(...pt(-r - 1.2, 0), -2.2);
      simLay(T, toFlowers, new T.Vector3(HIVE[0], 0.06, HIVE[1]), patch);
      const turnWords =
        Math.abs(angle) < 3
          ? "straight up: fly towards the Sun"
          : Math.abs(angle) > 177
            ? "straight down: fly away from the Sun"
            : `${Math.abs(angle)}° ${angle > 0 ? "right" : "left"} of up: fly ${Math.abs(angle)}° ${angle > 0 ? "right" : "left"} of the Sun`;
      S.say(
        `The waggle run points ${turnWords}. About ${km.toFixed(1)} seconds of waggling means about ${km.toFixed(1)} km. (Found by Karl von Frisch; her sisters feel the dance in the dark. Sun not to scale.)`,
      );
      walk(0.12);
    };
    // put the bee a part of the way (0 to 1) round her dance
    function walk(part) {
      const i = Math.floor(part * path.length) % path.length,
        [x, y, run] = path[i],
        [nx, ny] = path[(i + 1) % path.length],
        way = Math.atan2(ny - y, nx - x),
        wag = run && !S.calm ? Math.sin(part * path.length * 2.2) * 0.07 : 0;
      bee.position.set(x - Math.sin(way) * wag, y + Math.cos(way) * wag, -2.38);
      beeName.position.set(bee.position.x, bee.position.y + 0.7, -2.2);
      bee.rotation.z = way + wag * 3;
    }
    S.slider("Flowers: angle from the Sun", [-180, 180, 40, 5], "°", (v) => {
      angle = v;
      put();
    });
    S.slider("How far the flowers are", [0.3, 2.5, 1.5, 0.1], " km", (v) => {
      km = v;
      put();
    });
    S.frame((dt, t) => S.calm || walk((t * 0.16) % 1));
  },
};
