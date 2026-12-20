/* 3D scenes about the Earth's long story and the story of life (group "earthlife"; list: app/content/3d_sims/MASTER.md).
   Engine and the way a scene is written: 12-sim-engine.js. Reuses the text panel mechText (12-sims-mechanics.js), the
   materials and placing helpers esMat, esAt and esGlass (12-sims-earthsound.js), the Earth's skin earthSkin and DEG
   (12-sims-seasons.js) and the same-every-start random numbers heatRand (12-sims-heat.js). */
const elfClamp = (x) => Math.min(1, Math.max(0, x));
// a block with a flat front: the outline [[x, y]…] pushed back `deep`, centred on z = 0
const elfSlab = (T, pts, deep, mat) => {
  const m = new T.Mesh(
    new T.ExtrudeGeometry(new T.Shape(pts.map(([x, y]) => new T.Vector2(x, y))), { depth: deep, bevelEnabled: false }),
    mat,
  );
  m.position.z = -deep / 2;
  return m;
};
// a band of rock seen from the side: its front face between the lines upper(x) and lower(x), and its top, `deep` thick
// (left out wherever the two lines meet)
const elfBand = (T, xs, upper, lower, deep) => {
  const pos = [],
    z = deep / 2;
  for (let i = 0; i < xs.length - 1; i++) {
    const [a, b] = [xs[i], xs[i + 1]],
      [ua, ub, la, lb] = [upper[i], upper[i + 1], lower[i], lower[i + 1]];
    if (ua - la < 0.001 && ub - lb < 0.001) continue; // nothing here: the band has no thickness
    pos.push(a, la, z, b, lb, z, b, ub, z, a, la, z, b, ub, z, a, ua, z); // front
    pos.push(a, ua, z, b, ub, z, b, ub, -z, a, ua, z, b, ub, -z, a, ua, -z); // top
  }
  const g = new T.BufferGeometry();
  g.setAttribute("position", new T.Float32BufferAttribute(pos, 3));
  g.computeVertexNormals();
  return g;
};
// puts a new shape on a mesh and frees the old one
const elfReshape = (mesh, geo) => {
  mesh.geometry.dispose();
  mesh.geometry = geo;
};
// a readout panel in the top-left corner, sized to be read on a phone when the camera stands `far` from the middle
const elfPanel = (S, rows, far) => mechText(S, [0, 0, 0], far * 0.0015, rows, true);
// marks the chosen one in a row of buttons
const elfChosen = (buttons, i) => buttons.forEach((b, j) => b.setAttribute("aria-pressed", i === j));

// ---------- landforms: the Himalaya rising ----------
const HIMALAYA_MEET = 50; // million years ago, when India met Asia
const HIMALAYA_ASIA = 1.2; // where Asia's edge stands in the picture
// the squeezed zone between India and Asia, `t` million years ago: its width, how far the folds have grown (0 to 1),
// and the top and bottom of the pile of sea-floor layers at a place u (0 at India's edge, 1 at Asia's)
const himalayaZone = (t) => {
  const wide =
      t > HIMALAYA_MEET ? 3 + ((t - HIMALAYA_MEET) / 20) * 3.5 : 3 - ((HIMALAYA_MEET - t) / HIMALAYA_MEET) * 0.9,
    grown = Math.pow(elfClamp((HIMALAYA_MEET + 2 - t) / (HIMALAYA_MEET + 2)), 0.7),
    hump = (u) => Math.pow(Math.sin(Math.PI * u), 1.2);
  return {
    wide,
    grown,
    top: (u) => -0.5 + grown * 3.5 * hump(u) * (0.8 + 0.2 * Math.sin(5 * Math.PI * u + 1)),
    base: (u) => -1 - grown * 1.1 * hump(u),
  };
};
SIMS["himalaya-rising"] = {
  title: "India meets Asia: the Himalaya rises",
  run(S) {
    const { T, scene, camera } = S,
      DEEP = 2.6,
      N = 56,
      LAYERS = [0x8d6e4a, 0xd9c08a, 0x9a8f80, 0xc9a56b, 0x7d6a58],
      india = elfSlab(
        T,
        [
          [-12, -2.6],
          [-12, 0.3],
          [0, 0.3],
          [0, -2.6],
        ],
        DEEP,
        esMat(T, 0x6f9d57, 0.9),
      ),
      asia = elfSlab(
        T,
        [
          [HIMALAYA_ASIA, 0.6],
          [9, 0.6],
          [9, -2.6],
          [HIMALAYA_ASIA + 1.9, -2.6],
          [HIMALAYA_ASIA, -1],
        ],
        DEEP,
        esMat(T, 0xb89a6a, 0.9),
      ),
      mantle = elfSlab(
        T,
        [
          [-12, -4.4],
          [-12, -1],
          [9, -1],
          [9, -4.4],
        ],
        DEEP - 0.1,
        esMat(T, 0x9c3b1f, 0.8, { emissive: 0x3a0d00 }),
      ),
      // the old sea floor, diving under Asia
      floor = new T.Mesh(new T.BufferGeometry(), esMat(T, 0x3c4350, 0.8)),
      dive = elfSlab(
        T,
        [
          [HIMALAYA_ASIA, -1],
          [HIMALAYA_ASIA + 1.9, -2.6],
          [HIMALAYA_ASIA + 2.9, -3.5],
          [HIMALAYA_ASIA + 2.5, -3.9],
          [HIMALAYA_ASIA - 0.1, -1.5],
        ],
        DEEP + 0.02,
        floor.material,
      ),
      water = new T.Mesh(
        new T.BoxGeometry(1, 0.5, DEEP - 0.04),
        new T.MeshStandardMaterial({ color: 0x2f86d6, transparent: true, opacity: 0.55, roughness: 0.2 }),
      ),
      layers = LAYERS.map((c) => new T.Mesh(new T.BufferGeometry(), esMat(T, c, 0.95))),
      snow = new T.Mesh(new T.BufferGeometry(), esMat(T, 0xffffff, 0.6)),
      shells = [0.3, 0.5, 0.68].map(
        () => new T.Mesh(new T.SphereGeometry(0.12, 12, 8), esMat(T, 0xfff3d6, 0.4, { emissive: 0x554422 })),
      ),
      push = new T.ArrowHelper(new T.Vector3(1, 0, 0), new T.Vector3(0, 0, 0), 1.5, 0xffffff, 0.5, 0.36),
      names = {
        india: S.label("India", [0, 0, 0], 0.7),
        asia: S.label("Asia", [5.2, 1.4, 0], 0.7),
        mid: S.label("sea", [0, 0, 0], 0.6),
        shells: S.label("sea shells", [0, 0, 0], 0.5),
        soft: S.label("hot, soft rock", [-2.5, -3.6, DEEP / 2], 0.5),
      },
      panel = elfPanel(S, 2, 13);
    scene.add(mantle, india, asia, floor, dive, water, snow, push, ...layers, ...shells);
    camera.position.set(-0.8, 2.6, 12.8);
    S.orbit.target.set(-0.8, -0.3, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 22;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    S.orbit.minAzimuthAngle = -0.7;
    S.orbit.maxAzimuthAngle = 0.7;
    let ago = 30,
      clock = ago, // the time while Play runs, moving smoothly between whole millions of years
      playing = false;
    const draw = () => {
      const z = himalayaZone(ago),
        left = HIMALAYA_ASIA - z.wide,
        us = Array.from({ length: N + 1 }, (_, i) => i / N),
        xs = us.map((u) => left + u * z.wide),
        // layer k of the pile at u: between the pile's bottom and top, with small folds of its own
        line = (k) =>
          us.map((u) => {
            const [b, top] = [z.base(u), z.top(u)],
              fold =
                k && k < LAYERS.length ? z.grown * 0.2 * Math.sin(14 * Math.PI * u + k) * Math.sin(Math.PI * u) : 0;
            return b + ((top - b) * k) / LAYERS.length + fold;
          }),
        lines = LAYERS.map((_, k) => line(k)).concat([line(LAYERS.length)]),
        top = lines[LAYERS.length],
        sea = ago > HIMALAYA_MEET,
        peak = Math.max(...top);
      india.position.x = left;
      layers.forEach((m, k) => elfReshape(m, elfBand(T, xs, lines[k + 1], lines[k], DEEP)));
      elfReshape(
        snow,
        elfBand(
          T,
          xs,
          top.map((y) => y + 0.01),
          top.map((y) => Math.min(y + 0.01, Math.max(2.1, y - 0.3))),
          DEEP + 0.02,
        ),
      );
      elfReshape(floor, elfBand(T, [left, HIMALAYA_ASIA], [-1, -1], [-1.5, -1.5], DEEP - 0.04));
      floor.visible = dive.visible = ago > HIMALAYA_MEET - 6;
      water.visible = sea;
      water.scale.x = z.wide;
      water.position.set(left + z.wide / 2, -0.25, 0);
      shells.forEach((m, i) => {
        const u = [0.3, 0.5, 0.68][i],
          k = Math.round(u * N);
        m.position.set(xs[k], lines[3][k] + 0.02, DEEP / 2);
      });
      push.position.set(left - 3.2, -0.9, DEEP / 2 + 0.05);
      names.india.position.set(left - 2.2, 1.1, 0);
      names.mid.userData.set(sea ? "sea" : "Himalaya");
      names.mid.position.set(left + z.wide * 0.5, sea ? 0.6 : peak + 0.7, 0);
      names.shells.position.set(shells[1].position.x + 0.3, shells[1].position.y - 0.55, DEEP / 2);
      panel.set([
        ago ? `${ago} million years ago` : "Today",
        sea ? "A sea lies between" : ago ? "The rock is folding" : "Still rising",
      ]);
      S.say(
        (sea
          ? "India is a separate land, moving north a few centimetres a year. Mud and sea shells settle in layers on the sea floor."
          : ago
            ? "About 50 million years ago India met Asia. India keeps pushing, so the sea-floor layers fold and rise, like a cloth pushed across a table. The shells rise too."
            : "Today the folds are the Himalaya, with sea shells turned to stone high up. India still pushes, so the Himalaya still rises a few millimetres a year.") +
          " Not to scale: heights are drawn too tall, the sea too narrow.",
      );
    };
    let quiet = false;
    const slider = S.slider("Years ago", [0, 70, ago, 1], " million", (v) => {
      ago = v;
      if (!quiet) playing = false;
      draw();
    });
    S.buttons([
      [
        S.calm ? "Step on" : "Play",
        () => {
          if (ago <= 0) slider.set(70);
          else if (S.calm) slider.set(Math.max(0, ago - 5));
          clock = ago;
          playing = !S.calm;
        },
      ],
    ]);
    S.frame((dt) => {
      if (!playing) return;
      clock = Math.max(0, clock - dt * 7);
      if (Math.round(clock) === ago) return;
      quiet = true;
      slider.set(Math.round(clock));
      quiet = false;
      if (ago <= 0) playing = false;
    });
  },
};

// ---------- soil: the soil jar ----------
const SOIL_KINDS = [
  { name: "sand", color: 0xdcb96e, size: 0.085, count: 200, falls: 8 }, // falls: seconds to sink the height of the jar
  { name: "silt", color: 0x8c5c36, size: 0.05, count: 300, falls: 1500 },
  { name: "clay", color: 0xc9805a, size: 0.028, count: 420, falls: 130000 },
];
const SOIL_MIXES = [
  ["Sandy", [0.6, 0.25, 0.15]],
  ["Loam", [0.4, 0.4, 0.2]],
  ["Clayey", [0.2, 0.3, 0.5]],
];
const SOIL_WAITS = [
  [0, "just shaken"],
  [5, "5 seconds"],
  [30, "30 seconds"],
  [300, "5 minutes"],
  [1800, "30 minutes"],
  [10800, "3 hours"],
  [86400, "1 day"],
  [172800, "2 days"],
];
// seconds since the shake at a place x along the Wait slider (between two marks the time grows evenly in multiples)
const soilSeconds = (x) => {
  const i = Math.min(SOIL_WAITS.length - 2, Math.floor(x)),
    [a, b] = [Math.max(1, SOIL_WAITS[i][0]), SOIL_WAITS[i + 1][0]];
  return x <= 0 ? 0 : a * Math.pow(b / a, x - i);
};
SIMS["soil-jar"] = {
  title: "The soil jar: shake and wait",
  run(S) {
    const { T, scene, camera } = S,
      R = 1.5,
      H = 5,
      SOIL = 1.7, // how high the settled soil stands (a third of the jar)
      rnd = heatRand(11),
      water = new T.Mesh(
        new T.CylinderGeometry(R - 0.03, R - 0.03, H - 0.3, 32),
        new T.MeshStandardMaterial({
          color: 0x9a6a3c,
          transparent: true,
          opacity: 0.5,
          roughness: 0.2,
          depthWrite: false,
        }),
      ),
      beds = SOIL_KINDS.map((k) => new T.Mesh(new T.CylinderGeometry(R - 0.04, R - 0.04, 1, 32), esMat(T, k.color, 1))),
      // every grain: where across the jar, how high after the shake, and how fast that grain sinks
      grains = SOIL_KINDS.map((k) =>
        Array.from({ length: k.count }, () => {
          const [a, r] = [rnd() * 6.283, Math.sqrt(rnd()) * (R - 0.15)];
          return { x: Math.cos(a) * r, z: Math.sin(a) * r, up: rnd(), speed: H / (k.falls * (0.5 + rnd())) };
        }),
      ),
      clouds = SOIL_KINDS.map((k) => {
        const m = new T.InstancedMesh(new T.SphereGeometry(k.size, 6, 5), esMat(T, k.color, 0.9), k.count);
        scene.add(m);
        return m;
      }),
      leaves = new T.InstancedMesh(new T.BoxGeometry(0.2, 0.03, 0.12), esMat(T, 0x33240f, 1), 16),
      names = SOIL_KINDS.map((k) => S.label(k.name, [R + 0.9, 0, 0], 0.55)),
      panel = elfPanel(S, 2, 10),
      at = new T.Object3D();
    scene.add(
      esAt(new T.Mesh(new T.CylinderGeometry(R, R, H, 32, 1, true), esGlass(T, 0.2)), 0, H / 2),
      esAt(new T.Mesh(new T.CylinderGeometry(R + 0.05, R + 0.05, 0.25, 32), esMat(T, 0xc9412e, 0.5)), 0, H + 0.12),
      esAt(new T.Mesh(new T.CylinderGeometry(3.2, 3.2, 0.1, 40), esMat(T, 0x7a5a3a, 0.9)), 0, -0.05),
      esAt(water, 0, (H - 0.3) / 2),
      leaves,
      ...beds,
    );
    for (let i = 0; i < 16; i++) {
      const [a, r] = [rnd() * 6.283, Math.sqrt(rnd()) * (R - 0.25)];
      at.position.set(Math.cos(a) * r, H - 0.3, Math.sin(a) * r);
      at.rotation.set(0, rnd() * 3, 0);
      at.updateMatrix();
      leaves.setMatrixAt(i, at.matrix);
    }
    S.label("dead leaves float", [0, H + 0.75, 0], 0.5);
    camera.position.set(0, 3.8, 9.4);
    S.orbit.target.set(0, 2.5, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    let wait = 2, // a place along the Wait slider
      mix = 1,
      running = false,
      quiet = false;
    const draw = () => {
      const secs = soilSeconds(wait),
        shares = SOIL_MIXES[mix][1],
        down = [0, 0, 0]; // the share of each kind that has reached the bottom
      let floor = 0;
      at.rotation.set(0, 0, 0);
      SOIL_KINDS.forEach((k, i) => {
        const n = Math.round(k.count * Math.min(1, shares[i] / 0.6)),
          rest = floor + shares[i] * SOIL * 0.5; // the middle of this kind's layer when all is settled
        let landed = 0;
        grains[i].forEach((g, j) => {
          const y = rest + g.up * (H - 0.5 - rest) - g.speed * secs,
            floats = j < n && y > rest;
          if (j < n && !floats) landed++;
          at.position.set(g.x, y, g.z);
          at.scale.setScalar(floats ? 1 : 0.001);
          at.updateMatrix();
          clouds[i].setMatrixAt(j, at.matrix);
        });
        clouds[i].instanceMatrix.needsUpdate = true;
        down[i] = landed / n;
        const tall = Math.max(0.001, shares[i] * SOIL * down[i]);
        beds[i].scale.y = tall;
        beds[i].position.y = floor + tall / 2;
        beds[i].visible = names[i].visible = down[i] > 0.04;
        names[i].position.y = floor + tall / 2;
        floor += tall;
      });
      const muddy = 1 - (down[1] * shares[1] + down[2] * shares[2]) / (shares[1] + shares[2]);
      water.material.opacity = 0.14 + 0.5 * muddy;
      water.material.color.set(0x9fd0ee).lerp(new T.Color(0x9a6a3c), elfClamp(muddy * 1.4));
      const [, when] = SOIL_WAITS[Math.round(wait)];
      panel.set([
        `${Math.round(wait) === wait ? "After:" : "About:"} ${when}`,
        `Water: ${muddy > 0.5 ? "cloudy" : muddy > 0.08 ? "clearing" : "clear"}`,
      ]);
      S.say(
        (secs < 5
          ? "The jar has just been shaken. Sand, silt and clay grains are all mixed up in the water."
          : down[1] < 0.5
            ? "The big sand grains sink in a few seconds. Silt and tiny clay grains still hang in the water, so the water is cloudy."
            : down[2] < 0.9
              ? "The silt has settled on the sand; that took many minutes. Clay grains are so small that the water holds them up for a day or more."
              : "After a day or two the clay has settled too. Three layers: sand at the bottom, silt in the middle, clay on top.") +
          " Grains are drawn far too big: real clay grains are too small to see.",
      );
    };
    const slider = S.slider("Wait", [0, SOIL_WAITS.length - 1, wait, 1], "", (v) => {
      if (quiet) return;
      wait = v;
      running = false;
      draw();
    });
    const kinds = S.buttons(
      SOIL_MIXES.map(([name], i) => [
        name,
        () => {
          mix = i;
          elfChosen(kinds, i);
          draw();
        },
      ]),
    );
    elfChosen(kinds, mix);
    S.buttons([
      [
        "Shake the jar",
        () => {
          slider.set(0);
          running = !S.calm;
        },
      ],
    ]);
    S.frame((dt) => {
      if (!running) return;
      const was = Math.round(wait);
      wait = Math.min(SOIL_WAITS.length - 1, wait + dt * 0.7);
      if (Math.round(wait) !== was) {
        quiet = true;
        slider.set(Math.round(wait));
        quiet = false;
      }
      if (wait >= SOIL_WAITS.length - 1) running = false;
      draw();
    });
  },
};

// ---------- climate: heat in, heat out ----------
const HEAT_BARE = 255; // kelvin: the Earth's balance temperature with no heat-catching gas (about -18 °C)
const HEAT_NOW = 10; // the place on the slider that stands for today's air
// the share of the ground's heat that the air catches, for a slider value (0.77 gives today's 15 °C in this model)
const heatCaught = (v) => 0.077 * v;
// heat leaving to space (sunlight taken in = 100) from ground at `temp` kelvin: half of what the air catches comes back down
const heatOut = (temp, v) => 100 * (1 - heatCaught(v) / 2) * Math.pow(temp / HEAT_BARE, 4);
const heatBalance = (v) => HEAT_BARE * Math.pow(1 / (1 - heatCaught(v) / 2), 0.25);
SIMS["heat-in-heat-out"] = {
  title: "Heat in, heat out",
  run(S) {
    const { T, scene, camera } = S,
      R = 1.6,
      AIR = 2.25,
      rnd = heatRand(5),
      ball = () => new T.Vector3(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).normalize(),
      gas = new T.InstancedMesh(new T.SphereGeometry(0.07, 8, 6), esMat(T, 0xdfe8f5, 0.4), 130),
      sunDots = new T.InstancedMesh(
        new T.SphereGeometry(0.075, 8, 6),
        new T.MeshBasicMaterial({ color: 0xffd83a }),
        26,
      ),
      heatDots = new T.InstancedMesh(
        new T.SphereGeometry(0.075, 8, 6),
        new T.MeshBasicMaterial({ color: 0xff4a3a }),
        110,
      ),
      rays = Array.from({ length: 26 }, () => {
        const [a, r] = [rnd() * 6.283, Math.sqrt(rnd()) * R * 0.95];
        return { y: Math.cos(a) * r, z: Math.sin(a) * r, x: -6 + rnd() * 4.4 };
      }),
      heat = [], // red dots on their way: { dir, r (how far from the centre), out (1 leaving, -1 coming back), asked }
      mercury = new T.Mesh(new T.CylinderGeometry(0.13, 0.13, 1, 12), new T.MeshBasicMaterial({ color: 0xff4a3a })),
      degrees = S.label("", [3.9, 0, 0], 0.6),
      panel = elfPanel(S, 3, 10.5),
      at = new T.Object3D();
    scene.add(
      new T.Mesh(new T.SphereGeometry(R, 40, 24), new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 })),
      new T.Mesh(
        new T.SphereGeometry(AIR + 0.2, 40, 24),
        new T.MeshStandardMaterial({ color: 0x8fc4ff, transparent: true, opacity: 0.14, depthWrite: false }),
      ),
      esAt(new T.Mesh(new T.CylinderGeometry(0.2, 0.2, 3.3, 12, 1, true), esGlass(T, 0.3)), 3.9, 0),
      esAt(new T.Mesh(new T.SphereGeometry(0.3, 16, 12), mercury.material), 3.9, -1.75),
      mercury,
      gas,
      sunDots,
      heatDots,
    );
    for (let i = 0; i < 130; i++) {
      at.position.copy(ball().multiplyScalar(R + 0.25 + rnd() * (AIR - R - 0.1)));
      at.updateMatrix();
      gas.setMatrixAt(i, at.matrix);
    }
    S.label("sunlight", [-4.3, -1.5, 0], 0.55);
    S.label("heat out", [2.6, 2.7, 0], 0.55);
    S.label("air", [0, -AIR - 0.55, 0], 0.5);
    camera.position.set(0.6, 1, 10.2);
    S.orbit.target.set(0.6, 0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    let amount = HEAT_NOW,
      temp = heatBalance(HEAT_NOW),
      owed = 0; // red dots waiting to leave the ground
    const step = (dt) => {
      temp += (100 - heatOut(temp, amount)) * 0.25 * dt;
      for (const r of rays) if ((r.x += dt * 3) > -Math.sqrt(R * R - r.y * r.y - r.z * r.z)) r.x = -6;
      owed += dt * 9 * Math.pow(temp / 288, 4);
      for (; owed >= 1 && heat.length < 110; owed--) heat.push({ dir: ball(), r: R, out: 1, asked: false });
      for (let i = heat.length - 1; i >= 0; i--) {
        const h = heat[i];
        h.r += h.out * dt * 1.5;
        if (!h.asked && h.r > (R + AIR) / 2) {
          h.asked = true;
          // caught by a gas molecule and sent out again in any direction: half the time back down
          if (rnd() < heatCaught(amount) && rnd() < 0.5) h.out = -1;
        }
        if (h.r > 5.2 || h.r < R) heat.splice(i, 1);
      }
    };
    const draw = () => {
      rays.forEach((r, i) => {
        at.position.set(r.x, r.y, r.z);
        at.updateMatrix();
        sunDots.setMatrixAt(i, at.matrix);
      });
      heat.forEach((h, i) => {
        at.position.copy(h.dir).multiplyScalar(h.r);
        at.updateMatrix();
        heatDots.setMatrixAt(i, at.matrix);
      });
      heatDots.count = heat.length;
      sunDots.instanceMatrix.needsUpdate = heatDots.instanceMatrix.needsUpdate = true;
      const c = temp - 273,
        tall = 0.2 + elfClamp((c + 30) / 70) * 2.9;
      mercury.scale.y = tall;
      mercury.position.set(3.9, -1.6 + tall / 2, 0);
      degrees.position.y = -1.6 + tall + 0.45;
      degrees.userData.set(`${Math.round(c)} °C`);
      panel.set(["Heat in: 100", `Heat out: ${Math.round(heatOut(temp, amount))}`, `Ground: ${Math.round(c)} °C`]);
    };
    S.slider("Gas amount", [0, 12, amount, 1], "", (v) => {
      amount = v;
      gas.count = Math.round(v * 10);
      if (S.calm) {
        temp = heatBalance(v);
        for (let i = 0; i < 160; i++) step(0.05);
      }
      draw();
      const settle = Math.round(heatBalance(v) - 273);
      S.say(
        (v === 0
          ? `No heat-catching gas: all the heat (red) leaves straight to space. The ground settles at about ${settle} °C.`
          : v === HEAT_NOW
            ? `Today's air (10). A few gases catch some of the ground's heat (red) and send some back down. The ground settles at about ${settle} °C, where heat out equals heat in.`
            : `${v > HEAT_NOW ? "More" : "Less"} heat-catching gas than today. The ground ${v > HEAT_NOW ? "heats" : "cools"} until heat out equals heat in again, at about ${settle} °C.`) +
          " The gases make no heat; they slow heat leaving. A simple model, not a forecast. Air drawn too thick.",
      );
    });
    if (!S.calm) for (let i = 0; i < 160; i++) step(0.05);
    draw();
    S.frame((dt) => {
      if (S.calm) return;
      step(dt);
      draw();
    });
  },
};

// ---------- ice ages: three slow wobbles ----------
const WOBBLE_NOW = { tilt: 23.4, swing: 165, stretch: 3.5 }; // today: the lean, where northern summer falls, the oval
const WOBBLE_LAT = 65; // the far-north latitude Milankovitch worked with
// the Earth's distance from the Sun (1 = the average) at an angle `deg` round the path from the nearest point, when the
// farthest point is `stretch` per cent further than the nearest
const wobbleDistance = (deg, stretch) => {
  const e = stretch / 200;
  return (1 - e * e) / (1 + e * Math.cos(deg * DEG));
};
// sunlight on the longest day at 65° north: the usual formula for a whole day's sunlight on level ground
const wobbleSummerSun = ({ tilt, swing, stretch }) => {
  const [lat, dec] = [WOBBLE_LAT * DEG, tilt * DEG],
    half = Math.acos(-Math.tan(lat) * Math.tan(dec)), // half the length of the day, as an angle
    r = wobbleDistance(swing, stretch);
  return (half * Math.sin(lat) * Math.sin(dec) + Math.cos(lat) * Math.cos(dec) * Math.sin(half)) / (r * r);
};
SIMS["three-slow-wobbles"] = {
  title: "Three slow wobbles",
  run(S) {
    const { T, scene, camera } = S,
      A = 5, // half the length of the path in the picture
      OVAL = 8, // how many times more stretched the path is drawn
      LEAN = 4, // how many times bigger a change of tilt is drawn
      now = { ...WOBBLE_NOW },
      sun = new T.Mesh(new T.SphereGeometry(0.55, 24, 16), new T.MeshBasicMaterial({ color: 0xffd23a })),
      path = new T.LineLoop(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffffff })),
      earth = new T.Group(),
      cap = new T.Mesh(new T.BufferGeometry(), esMat(T, 0xffffff, 0.5)),
      beam = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffd23a })),
      names = {
        near: S.label("nearest", [0, 0.5, 0], 0.65),
        far: S.label("farthest", [0, 0.5, 0], 0.65),
        summer: S.label("northern summer", [0, 0, 0], 0.65),
        sun: S.label("Sun", [0, 0, 0], 0.65),
      },
      panel = elfPanel(S, 3, 13.5);
    earth.add(
      new T.Mesh(new T.SphereGeometry(1, 32, 20), new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 })),
      new T.Mesh(new T.CylinderGeometry(0.045, 0.045, 3.2, 8), esMat(T, 0xffffff, 0.5)),
      cap,
    );
    scene.add(sun, path, earth, beam);
    camera.position.set(0, 6.2, 12);
    S.orbit.target.set(0, 0.4, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    S.ambient.intensity = 0.7;
    let last = "swing";
    const base = wobbleSummerSun(WOBBLE_NOW);
    const draw = () => {
      const e = Math.min(0.6, (now.stretch / 200) * OVAL),
        at = (deg) => {
          const r = (A * (1 - e * e)) / (1 + e * Math.cos(deg * DEG));
          return new T.Vector3(A * e + r * Math.cos(deg * DEG), 0, -r * Math.sin(deg * DEG));
        },
        here = at(now.swing),
        sunAt = new T.Vector3(A * e, 0, 0),
        lean = (WOBBLE_NOW.tilt + (now.tilt - WOBBLE_NOW.tilt) * LEAN) * DEG,
        toSun = sunAt.clone().sub(here).normalize(),
        sunlight = wobbleSummerSun(now) / base,
        km = Math.round(149.6 * wobbleDistance(now.swing, now.stretch));
      sun.position.copy(sunAt);
      elfReshape(path, new T.BufferGeometry().setFromPoints(Array.from({ length: 90 }, (_, i) => at(i * 4))));
      elfReshape(beam, new T.BufferGeometry().setFromPoints([sunAt, here]));
      earth.position.copy(here);
      // in northern summer the north end of the axis leans towards the Sun
      earth.quaternion.setFromUnitVectors(
        new T.Vector3(0, 1, 0),
        new T.Vector3(0, Math.cos(lean), 0).addScaledVector(toSun, Math.sin(lean)),
      );
      elfReshape(cap, new T.SphereGeometry(1.02, 24, 8, 0, 6.283, 0, 0.3 + elfClamp((1.08 - sunlight) / 0.25) * 0.75));
      S.sun.position.copy(toSun).multiplyScalar(-10);
      names.near.position.set(A - 0.6, -0.2, 1.5);
      names.far.position.set(-A + 0.6, -0.2, 1.5);
      names.sun.position.set(sunAt.x, 1.1, 0);
      names.summer.position.set(here.x, 2.2, here.z);
      panel.set(["Far-north summer Sun:", `${Math.round(sunlight * 100)}% of today's`, `Sun ${km} million km away`]);
      S.say(
        {
          tilt: "The tilt nods between 22.1° and 24.5° and back in 41,000 years. More tilt leans the far north further to the Sun in summer.",
          swing:
            "The axis swings round once in about 26,000 years, so northern summer slowly moves round the path. Today it falls near the farthest point.",
          stretch:
            "The path stretches to a slight oval and back in about 100,000 years. The rounder the path, the less the swing matters.",
        }[last] +
          (sunlight < 0.98
            ? " Cooler far-north summers: if they last thousands of years, snow stays and ice can grow."
            : sunlight > 1.02
              ? " Hotter far-north summers: more snow melts and ice shrinks."
              : " Far-north summers are about like today's.") +
          " Drawn too big: the oval, the tilt change, the white cap. Seasons come from the tilt, not the distance.",
      );
    };
    const add = (label, key, range, unit) =>
      S.slider(label, range, unit, (v) => {
        now[key] = v;
        last = key;
        draw();
      });
    add("Tilt", "tilt", [22.1, 24.5, now.tilt, 0.1], "°");
    add("Stretch", "stretch", [0, 12, now.stretch, 0.5], "%");
    add("Axis swing", "swing", [0, 360, now.swing, 5], "°");
  },
};

// ---------- how ecosystems change: bare rock to forest ----------
// who comes, in rough order: when the first and last of each kind arrive (years) and how long one takes to grow up,
// on bare rock and where the soil was left. Kinds that have no years do not come.
const SUCCESSION = [
  { name: "lichens", count: 70, rock: [2, 70, 10], soil: null },
  { name: "mosses", count: 60, rock: [40, 160, 10], soil: null },
  { name: "grasses", count: 150, rock: [120, 270, 5], soil: [0, 3, 1] },
  { name: "shrubs", count: 44, rock: [210, 360, 15], soil: [2, 10, 5] },
  { name: "trees", count: 30, rock: [290, 470, 60], soil: [6, 30, 80] },
];
const successionGround = (x, z) => 0.22 * Math.sin(x * 0.9 + 1) + 0.18 * Math.cos(z * 1.2) - z * 0.07;
SIMS["rock-to-forest"] = {
  title: "Bare ground fills with life",
  run(S) {
    const { T, scene, camera } = S,
      [W, D] = [8, 6],
      geo = new T.PlaneGeometry(W, D, 40, 30).rotateX(-Math.PI / 2),
      p = geo.attributes.position,
      ground = new T.Mesh(geo, esMat(T, 0x8a8f96, 1)),
      rock = new T.Mesh(new T.BufferGeometry(), esMat(T, 0x6d7279, 1)),
      soil = new T.Mesh(new T.BufferGeometry(), esMat(T, 0x5b3a1e, 1)),
      green = (c) => esMat(T, c, 0.9),
      kinds = [
        [new T.CircleGeometry(0.2, 9).rotateX(-Math.PI / 2).translate(0, 0.02, 0), green(0xb9c7a0)],
        [new T.SphereGeometry(0.16, 8, 5, 0, 6.283, 0, 1.57), green(0x4f8f3a)],
        [new T.ConeGeometry(0.06, 0.42, 5).translate(0, 0.21, 0), green(0x9bcf55)],
        [new T.SphereGeometry(0.3, 9, 7).translate(0, 0.25, 0), green(0x2f7a3c)],
        [new T.SphereGeometry(0.55, 10, 8).translate(0, 1.5, 0), green(0x1f6a33)],
      ].map(([g, m], i) => new T.InstancedMesh(g, m, SUCCESSION[i].count)),
      trunks = new T.InstancedMesh(
        new T.CylinderGeometry(0.08, 0.11, 1.2, 6).translate(0, 0.6, 0),
        esMat(T, 0x6b4a2b, 1),
        SUCCESSION[4].count,
      ),
      soilName = S.label("soil", [-W / 2 + 0.9, 0, D / 2 + 0.1], 0.5),
      panel = elfPanel(S, 3, 12),
      at = new T.Object3D(),
      xs = Array.from({ length: 41 }, (_, i) => -W / 2 + (i * W) / 40),
      front = xs.map((x) => successionGround(x, D / 2));
    for (let i = 0; i < p.count; i++) p.setY(i, successionGround(p.getX(i), p.getZ(i)));
    geo.computeVertexNormals();
    elfReshape(
      rock,
      elfBand(
        T,
        xs,
        front,
        xs.map(() => -1.3),
        0.02,
      ),
    );
    rock.position.z = soil.position.z = D / 2;
    S.label("rock", [-W / 2 + 2.6, -0.95, D / 2 + 0.1], 0.5);
    scene.add(ground, rock, soil, trunks, ...kinds);
    camera.position.set(0, 4.6, 10.6);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = Math.PI * 0.48;
    let year = 150,
      kept = false, // was the soil left (an old field) or is this bare rock?
      dry = false,
      roll = 1,
      spots = [];
    // where each plant will stand and how early or late that one arrives: chance, new with every roll of the seeds
    const sow = () => {
      const rnd = heatRand(roll * 7919);
      spots = SUCCESSION.map((k) =>
        Array.from({ length: k.count }, () => ({
          x: (rnd() - 0.5) * (W - 0.6),
          z: (rnd() - 0.5) * (D - 0.6),
          when: rnd(),
          size: 0.7 + rnd() * 0.6,
        })),
      );
    };
    const draw = () => {
      const seen = SUCCESSION.map(() => 0),
        deep = kept ? 1 : elfClamp(Math.pow(year / 320, 1.5)); // the soil: 1 = about as thick as a finger
      SUCCESSION.forEach((k, i) => {
        const years = kept ? k.soil : k.rock;
        spots[i].forEach((s, j) => {
          const comes = years && !(dry && i === 4 && j > 3) && !(dry && i === 3 && j % 2),
            grown = comes ? elfClamp((year - (years[0] + s.when * (years[1] - years[0]))) / years[2]) : 0,
            big = grown * s.size * (i === 4 ? 0.45 + 0.55 * elfClamp(year / 200) : 1);
          if (grown > 0.3) seen[i]++;
          at.position.set(s.x, successionGround(s.x, s.z), s.z);
          at.scale.setScalar(Math.max(0.001, big));
          at.updateMatrix();
          kinds[i].setMatrixAt(j, at.matrix);
          if (i === 4) trunks.setMatrixAt(j, at.matrix);
        });
        kinds[i].instanceMatrix.needsUpdate = true;
      });
      trunks.instanceMatrix.needsUpdate = true;
      ground.material.color.set(0x8a8f96).lerp(new T.Color(0x6b4a2b), deep * 0.85);
      elfReshape(
        soil,
        elfBand(
          T,
          xs,
          front,
          front.map((y) => y - 0.04 - deep * 0.4),
          0.04,
        ),
      );
      soilName.visible = deep > 0.15;
      soilName.position.y = front[4] - 0.24;
      const lead = seen.reduce((best, n, i) => (n > SUCCESSION[i].count * 0.25 ? i : best), -1),
        cm = kept ? "left from before" : deep < 0.05 ? "none yet" : `about ${(deep * 1.5).toFixed(1)} cm`;
      panel.set([`Year ${year}`, `Soil: ${cm}`, lead < 0 ? "Bare ground" : `Now: ${SUCCESSION[lead].name}`]);
      S.say(
        (kept
          ? lead < 3
            ? "The soil was left, with seeds and roots waiting in it. Quick plants come with the first rains, and shrubs within a few years."
            : lead === 3
              ? "Shrubs now, a few years on. The same steps that take centuries on rock take years here."
              : "Young forest in ten to twenty years, though an old forest takes centuries."
          : lead < 1
            ? "Bare rock holds no water. Lichens settle first; they loosen grains of rock, and dust catches in them."
            : lead < 3
              ? "Dead lichens and dust make the first thin soil. Mosses root in it, then grasses. A finger of soil can take several hundred years."
              : "Each arrival changed the ground for the next. Shrubs and trees could root only once there was soil.") +
          (dry && lead > 1
            ? " This dry place stays grassland with few trees: a full ecosystem, not a failed forest."
            : lead === 4
              ? " A forest keeps changing; no stage is 'the end'."
              : "") +
          " Who arrives, and when, is partly chance. Soil is drawn too thick.",
      );
    };
    sow();
    S.slider("Years", [0, 500, year, 5], "", (v) => {
      year = v;
      draw();
    });
    S.toggle("Soil was left", kept, (on) => {
      kept = on;
      draw();
    });
    S.toggle("Dry place", dry, (on) => {
      dry = on;
      draw();
    });
    S.buttons([
      [
        "Roll the seeds",
        () => {
          roll++;
          sow();
          draw();
        },
      ],
    ]);
  },
};

// ---------- family tree of life: spin a tree ----------
// a small family tree: a fork is [left, right], a tip is a name. Who forks from whom follows what DNA studies agree on.
const SPIN_TREE = [
  "bacteria",
  [
    ["neem trees", "rice"],
    ["mushrooms", ["butterflies", ["rohu fish", ["crows", ["tigers", "humans"]]]]],
  ],
];
const SPIN_TOP = 4.4; // every tip sits at this height: all are alive today
SIMS["spin-a-tree"] = {
  title: "Spin a family tree",
  run(S) {
    const { T, scene, camera } = S,
      wood = () => esMat(T, 0xd8c9a8, 0.8),
      GOLD = 0xffc93a,
      tips = [],
      forks = [],
      stem = (len) => new T.Mesh(new T.CylinderGeometry(0.06, 0.06, len, 8).translate(0, len / 2, 0), wood()),
      // builds a tip or a fork inside `into`, standing at height y; gives { leaves, node }
      grow = (shape, into, y, up) => {
        const node = { up, stem: null, y };
        if (typeof shape === "string") {
          node.name = shape;
          node.stem = stem(SPIN_TOP - y);
          node.ball = esAt(new T.Mesh(new T.SphereGeometry(0.2, 16, 12), esMat(T, 0x7fd0ff, 0.5)), 0, SPIN_TOP - y);
          node.ball.userData.tip = node;
          node.tag = S.label(shape, [0, 0, 0], 0.42);
          into.add(node.stem, node.ball);
          tips.push(node);
          return { leaves: 1, node };
        }
        const count = (s) => (typeof s === "string" ? 1 : count(s[0]) + count(s[1])),
          [nl, nr] = shape.map(count),
          wide = 1.3 * Math.sqrt(nl + nr),
          xs = [(-wide * nr) / (nl + nr), (wide * nl) / (nl + nr)],
          rise = 0.62,
          bar = new T.Mesh(new T.CylinderGeometry(0.06, 0.06, wide, 8).rotateZ(Math.PI / 2), wood());
        node.spin = new T.Group();
        node.bar = bar;
        node.dot = new T.Mesh(new T.SphereGeometry(0.13, 12, 8), wood());
        bar.position.x = (xs[0] + xs[1]) / 2;
        node.spin.add(bar, node.dot);
        into.add(node.spin);
        forks.push(node);
        shape.forEach((s, i) => {
          const arm = new T.Group(),
            leaf = typeof s === "string",
            kid = grow(s, arm, y + (leaf ? 0 : rise), node);
          arm.position.x = xs[i];
          if (!leaf) arm.add((kid.node.stem = stem(rise)));
          if (!leaf) kid.node.spin.position.y = rise;
          node.spin.add(arm);
        });
        return { leaves: nl + nr, node };
      },
      root = new T.Group(),
      ring = new T.Mesh(
        new T.TorusGeometry(0.3, 0.035, 8, 24).rotateX(Math.PI / 2),
        new T.MeshBasicMaterial({ color: 0xffffff }),
      ),
      glow = new T.Mesh(new T.SphereGeometry(0.24, 16, 12), new T.MeshBasicMaterial({ color: GOLD })),
      v = new T.Vector3();
    grow(SPIN_TREE, root, 0.5, null);
    root.add(stem(0.5));
    forks[0].spin.position.y = 0.5;
    scene.add(root, ring, glow);
    // start as a bush, not a flat page, with the tips spread out so that every name can be read
    forks.forEach((f, i) => (f.spin.rotation.y = [0, 180, 240, 330, 165, 180, 315, 300][i] * DEG));
    camera.position.set(0, 4.4, 9.6);
    S.orbit.target.set(0, 2.9, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    let fork = 3, // the fork the slider swings
      pair = [tips.find((t) => t.name === "mushrooms"), tips.find((t) => t.name === "humans")];
    const line = (n) => (n ? [n, ...line(n.up)] : []), // a tip or fork and every fork below, down to the root
      meet = (a, b) => line(a).find((n) => line(b).includes(n)),
      place = () => {
        root.updateMatrixWorld(true);
        // names of tips that sit side by side on the screen float at three different heights, so each can be read
        tips
          .map((t) => [t, t.ball.getWorldPosition(new T.Vector3())])
          .sort((a, b) => a[1].clone().project(camera).x - b[1].clone().project(camera).x)
          .forEach(([t, at], i) => t.tag.position.copy(at).add(v.set(0, 0.38 + (i % 4) * 0.36, 0)));
        forks[fork].dot.getWorldPosition(ring.position);
        meet(...pair).dot.getWorldPosition(glow.position);
      },
      paint = () => {
        const [a, b] = pair,
          m = meet(a, b),
          path = [...line(a), ...line(b)].filter((n) => !line(m.up).includes(n)),
          // the nearest cousin outside this pair's fork: the other side of the fork just below theirs
          below = m.up && tips.filter((t) => line(t).includes(m.up) && !line(t).includes(m)).map((t) => t.name);
        for (const n of [...tips, ...forks]) {
          const lit = path.includes(n) && n !== m;
          n.stem?.material.color.set(lit ? GOLD : 0xd8c9a8);
          n.ball?.material.color.set(n === a || n === b ? GOLD : 0x7fd0ff);
        }
        place();
        S.say(
          `Follow the gold lines: ${a.name} and ${b.name} meet at the glowing fork, their shared ancestor. ` +
            (below
              ? `${below.join(" and ").replace(/^./, (c) => c.toUpperCase())} join further back: more distant cousins of both. `
              : "That is the first fork here: the most distant cousins in this tree. ") +
            "Swing a fork: neighbours change, meeting points do not. No tip is the top. Heights are not to scale.",
        );
      };
    const slider = S.slider("Swing fork", [0, 360, 330, 5], "°", (deg) => {
      forks[fork].spin.rotation.y = deg * DEG;
      place();
    });
    S.buttons([
      [
        "Next fork",
        () => {
          fork = (fork + 1) % forks.length;
          slider.set(Math.round(((forks[fork].spin.rotation.y / DEG) % 360) / 5) * 5);
        },
      ],
    ]);
    S.frame(place); // the names follow the tips as the child turns the view
    atomTap(
      S,
      () => tips.map((t) => t.ball),
      (hit) => {
        if (!hit || pair.includes(hit.object.userData.tip)) return;
        pair = [pair[1], hit.object.userData.tip];
        paint();
      },
    );
    paint();
  },
};

// ---------- story of life: the time rope ----------
const ROPE_CM = 450; // the rope is 4.5 m long: 1 mm stands for 10 lakh years, so 1 cm is 1 crore years
// what hangs on the rope: [cm from the start, short name, what to say]
const ROPE_EVENTS = [
  [0, "Earth forms", "The Earth forms, about 450 crore years ago."],
  [10, "first oceans", "Oceans of liquid water lie on the young Earth."],
  [100, "first life traces", "The oldest traces of life that most scientists accept: tiny single cells."],
  [210, "oxygen in the air", "Oxygen made by sunlight-catching bacteria starts to build up in the air."],
  [393, "first animals", "The first clear animals: soft, flat beings on the sea floor."],
  [403, "plants on land", "Small flat green plants begin to live on wet ground, with fungi as partners."],
  [412, "forests", "By now there are forests."],
  [437, "flowers", "The oldest clear flower fossils."],
  [443, "big dinosaurs end", "The last dinosaurs other than birds die out, 66 mm from the end."],
  [450, "today", "Today. Our own kind of human fills the last third of a millimetre."],
];
const ROPE_ROW = 5.57; // length of one straight run of the rope in the picture
const ROPE_TURN = 0.65; // radius of each bend
// where the rope lies, `cm` from its start: five runs to and fro, joined by half circles
const ropeAt = (T, cm) => {
  const bend = Math.PI * ROPE_TURN,
    along = (cm / ROPE_CM) * (5 * ROPE_ROW + 4 * bend),
    row = Math.min(4, Math.floor(along / (ROPE_ROW + bend))),
    d = along - row * (ROPE_ROW + bend),
    z = -2.6 + row * 2 * ROPE_TURN,
    way = row % 2 ? -1 : 1;
  if (d <= ROPE_ROW) return new T.Vector3(way * (d - ROPE_ROW / 2), 0.1, z);
  const a = (d - ROPE_ROW) / ROPE_TURN;
  return new T.Vector3(way * (ROPE_ROW / 2 + Math.sin(a) * ROPE_TURN), 0.1, z + ROPE_TURN - Math.cos(a) * ROPE_TURN);
};
SIMS["time-rope"] = {
  title: "The time rope",
  run(S) {
    const { T, scene, camera } = S,
      piece = (from, to, color) =>
        new T.Mesh(
          new T.TubeGeometry(
            new T.CatmullRomCurve3(Array.from({ length: 161 }, (_, i) => ropeAt(T, from + ((to - from) * i) / 160))),
            320,
            0.09,
            8,
          ),
          esMat(T, color, 0.9),
        ),
      bead = new T.Mesh(new T.SphereGeometry(0.2, 16, 12), new T.MeshBasicMaterial({ color: 0xffd23a })),
      pin = new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 1.1, 6), bead.material),
      tag = S.label("", [0, 0, 0], 0.6),
      panel = elfPanel(S, 3, 11.5);
    scene.add(
      esAt(new T.Mesh(new T.BoxGeometry(8.6, 0.1, 7), esMat(T, 0x2b3350, 1)), 0, -0.05),
      piece(0, 100, 0xb9b3a6),
      piece(100, ROPE_CM, 0x45b06a),
      bead,
      pin,
    );
    for (const [cm] of ROPE_EVENTS)
      scene.add(
        esAt(
          new T.Mesh(new T.CylinderGeometry(0.035, 0.035, 0.5, 6), esMat(T, 0xffffff, 0.6)),
          ...ropeAt(T, cm).setY(0.3),
        ),
      );
    S.label(
      "start",
      ropeAt(T, 0)
        .add(new T.Vector3(-0.2, 0.3, -0.7))
        .toArray(),
      0.5,
    );
    S.label(
      "today",
      ropeAt(T, ROPE_CM)
        .add(new T.Vector3(0.2, 0.3, 0.75))
        .toArray(),
      0.5,
    );
    camera.position.set(0, 8.6, 7.4);
    S.orbit.target.set(0, 0, 0.2);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = Math.PI * 0.45;
    let cm = 100,
      asYear = false;
    const draw = () => {
      const here = ropeAt(T, cm),
        ago = ROPE_CM - cm,
        near = ROPE_EVENTS.reduce((a, b) => (Math.abs(b[0] - cm) < Math.abs(a[0] - cm) ? b : a)),
        on = Math.abs(near[0] - cm) <= 3;
      bead.position.copy(here);
      pin.position.copy(here).setY(0.65);
      tag.position.copy(here).setY(1.45);
      tag.userData.set(on ? near[1] : "");
      panel.set([
        `${cm} cm along the rope`,
        asYear ? `If it were 1 year: ${dateName((cm / ROPE_CM) * 364)}` : ago ? `${ago} crore years ago` : "Now",
        on ? near[1] : cm < 100 ? "no trace of life" : cm < 393 ? "single cells" : "many kinds of life",
      ]);
      S.say(
        (on
          ? near[2]
          : cm < 100
            ? "No trace of life has been found from this stretch."
            : cm < 393
              ? "For most of the rope, nearly all living beings are single cells. They invent most of life's chemistry."
              : "Animals, land plants, forests and flowers all fit in the last 60 cm.") +
          " Green rope: life has left traces. 1 mm is 10 lakh years. Dates are rough; the oldest could be off by crores of years.",
      );
    };
    S.slider("Along rope", [0, ROPE_CM, cm, 1], " cm", (v) => {
      cm = v;
      draw();
    });
    S.toggle("As one year", asYear, (on) => {
      asYear = on;
      draw();
    });
  },
};

// ---------- natural selection: be the bird ----------
const MOTH_COUNT = 24;
const MOTH_EATEN = 12; // how many the bird eats before the survivors breed
// a speckled picture for bark or a moth's wings: a base colour with dots of other colours, the same every time
const mothSpeckle = (T, base, dots, n, seed) => {
  const c = document.createElement("canvas"),
    g = c.getContext("2d"),
    rnd = heatRand(seed);
  c.width = c.height = 256;
  g.fillStyle = base;
  g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < n; i++) {
    g.fillStyle = dots[i % dots.length];
    g.beginPath();
    g.ellipse(rnd() * 256, rnd() * 256, 1 + rnd() * 5, 1 + rnd() * 9, 0, 0, 6.283);
    g.fill();
  }
  const map = new T.CanvasTexture(c);
  map.wrapS = map.wrapT = 1000; // repeat
  return map;
};
SIMS["be-the-bird"] = {
  title: "Be the bird",
  run(S) {
    const { T, scene, camera } = S,
      [W, H] = [6.4, 4.6],
      rnd = heatRand(3),
      bark = new T.Mesh(
        new T.PlaneGeometry(W, H),
        new T.MeshBasicMaterial({
          map: mothSpeckle(T, "#cfc9b8", ["#b9b29c", "#dedac9", "#a9a48f", "#c5d0b4"], 900, 1),
        }),
      ),
      wings = new T.ExtrudeGeometry(
        new T.Shape(
          [
            [0, 0.07],
            [0.34, 0.22],
            [0.38, -0.02],
            [0.13, -0.2],
            [0, -0.1],
            [-0.13, -0.2],
            [-0.38, -0.02],
            [-0.34, 0.22],
          ].map(([x, y]) => new T.Vector2(x, y)),
        ),
        { depth: 0.02, bevelEnabled: false },
      ),
      looks = [
        new T.MeshBasicMaterial({ map: mothSpeckle(T, "#cdc7b6", ["#b3ac96", "#e0dccb", "#9c9783"], 500, 2) }), // pale
        new T.MeshBasicMaterial({ map: mothSpeckle(T, "#34312d", ["#45413b", "#26231f"], 500, 4) }), // dark
      ],
      moths = Array.from({ length: MOTH_COUNT }, () => {
        const m = new T.Mesh(wings, looks[0]);
        scene.add(m);
        return m;
      }),
      panel = elfPanel(S, 3, 7.2);
    scene.add(bark);
    camera.position.set(0, 0, 7.2);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 12;
    S.orbit.minAzimuthAngle = -0.5;
    S.orbit.maxAzimuthAngle = 0.5;
    S.orbit.minPolarAngle = Math.PI / 2 - 0.4;
    S.orbit.maxPolarAngle = Math.PI / 2 + 0.4;
    let soot = 70,
      round = 1,
      eaten = 0,
      dark = Array.from({ length: MOTH_COUNT }, (_, i) => i < 6), // who is dark in this generation
      note = "";
    // every moth settles somewhere new on the trunk, not on top of another
    const settle = () => {
      const spots = [];
      moths.forEach((m, i) => {
        let x, y;
        for (let tries = 0; tries < 60; tries++) {
          [x, y] = [(rnd() - 0.5) * (W - 0.9), (rnd() - 0.5) * (H - 0.7)];
          if (y < H / 2 - 1.2 || x > -W / 2 + 2.6) if (spots.every(([a, b]) => Math.hypot(a - x, b - y) > 0.8)) break; // clear of the others and of the panel
        }
        spots.push([x, y]);
        m.position.set(x, y, 0.02);
        m.rotation.z = (rnd() - 0.5) * 2.4;
        m.material = looks[dark[i] ? 1 : 0];
        m.visible = true;
      });
    };
    const draw = () => {
      const left = moths.filter((m) => m.visible),
        darks = left.filter((m) => m.material === looks[1]).length;
      bark.material.color.setScalar(1 - 0.78 * (soot / 100));
      panel.set([
        `Generation ${round}`,
        `Pale ${left.length - darks} · Dark ${darks}`,
        `Eaten: ${eaten} of ${MOTH_EATEN}`,
      ]);
      S.say(
        (eaten >= MOTH_EATEN
          ? "The bird is full. Press Breed: each survivor has young of the survivor's own colour."
          : `You are the bird. Tap ${MOTH_EATEN} moths to eat them. Which ones do you spot first?`) +
          ` ${note} No moth changes colour; the group changes, by who gets eaten. A game: real moths are less simple.`,
      );
    };
    const eat = (m) => {
      if (eaten >= MOTH_EATEN || !m.visible) return;
      m.visible = false;
      eaten++;
    };
    S.slider("Soot on bark", [0, 100, soot, 5], "%", (v) => {
      soot = v;
      draw();
    });
    S.buttons([
      [
        "Bird hunts",
        () => {
          // a bird that hunts by sight: the more a moth stands out from the bark, the sooner that moth is seen
          const shade = 1 - 0.78 * (soot / 100);
          while (eaten < MOTH_EATEN) {
            const left = moths.filter((m) => m.visible),
              seen = left.map((m) => 0.06 + Math.abs((m.material === looks[1] ? 0.22 : 1) - shade));
            let pick = rnd() * seen.reduce((a, b) => a + b, 0),
              i = 0;
            while ((pick -= seen[i]) > 0) i++;
            eat(left[i]);
          }
          draw();
        },
      ],
      [
        "Breed",
        () => {
          if (eaten < MOTH_EATEN) return (note = `Eat ${MOTH_EATEN} first.`), draw();
          const parents = moths.filter((m) => m.visible).map((m) => m.material === looks[1]);
          dark = Array.from({ length: MOTH_COUNT }, (_, i) => parents[i % parents.length]);
          round++;
          eaten = 0;
          const n = dark.filter(Boolean).length;
          note =
            n === 0 || n === MOTH_COUNT
              ? `Every moth is ${n ? "dark" : "pale"} now. A lost colour returns only by a new chance change or newcomers.`
              : round > 2
                ? "Scientists doubted the first moth test, repeated it with care, and found the same."
                : "The dark colour was there before the soot: a chance change in one moth's DNA.";
          settle();
          draw();
        },
      ],
    ]);
    atomTap(
      S,
      () => moths.filter((m) => m.visible),
      (hit) => {
        if (!hit) return;
        eat(hit.object);
        draw();
      },
    );
    note = "Soot from coal smoke darkens the bark.";
    settle();
    draw();
  },
};

// ---------- population change: the lucky tumbler ----------
const TUMBLER_ROUNDS = 10;
const TUMBLER_ISLANDS = [
  ["A", "#ff8a3d"],
  ["B", "#5fd0ff"],
  ["C", "#ff6fae"],
  ["D", "#b6f05a"],
];
// one island's story: how many of its `size` beans are dark after each round. Every round half the beans, picked blind,
// leave no young, and each of the others has one young of the same colour.
const tumblerRun = (size, rnd) => {
  let dark = size / 2;
  const counts = [dark];
  for (let r = 0; r < TUMBLER_ROUNDS; r++) {
    let [darkLeft, left, kept] = [dark, size, 0];
    for (let i = 0; i < size / 2; i++) {
      if (rnd() < darkLeft / left) kept++, darkLeft--;
      left--;
    }
    counts.push((dark = kept * 2));
  }
  return counts;
};
SIMS["lucky-tumbler"] = {
  title: "The lucky tumbler: change by chance",
  run(S) {
    const { T, scene, camera } = S,
      cv = document.createElement("canvas"),
      g = cv.getContext("2d"),
      chart = new T.Mesh(new T.PlaneGeometry(7.6, 3.8), new T.MeshBasicMaterial({ map: new T.CanvasTexture(cv) })),
      MAX = 80,
      beans = [0x3d2414, 0xf4e8c8].map((c) => {
        const m = new T.InstancedMesh(new T.SphereGeometry(1, 10, 8), esMat(T, c, 0.5), MAX * 4);
        scene.add(m);
        return m;
      }),
      panel = elfPanel(S, 2, 10),
      at = new T.Object3D();
    cv.width = 760;
    cv.height = 380;
    scene.add(esAt(chart, 0, 2.9, -1));
    TUMBLER_ISLANDS.forEach(([name], i) => {
      const x = -2.85 + i * 1.9;
      scene.add(esAt(new T.Mesh(new T.CylinderGeometry(0.9, 0.9, 0.12, 32), esMat(T, 0x2f9c8f, 0.9)), x, 0, 1.2));
      S.label(`island ${name}`, [x, 0.2, 2.45], 0.5);
    });
    camera.position.set(0, 4.6, 9.6);
    S.orbit.target.set(0, 2.9, 0.4);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = Math.PI * 0.5;
    let size = 8,
      round = TUMBLER_ROUNDS,
      run = 1,
      runs = [];
    const play = () => {
      const rnd = heatRand(size * 131 + run * 977);
      runs = TUMBLER_ISLANDS.map(() => tumblerRun(size, rnd));
    };
    const draw = () => {
      const [x0, y0, w, h] = [70, 30, 640, 290],
        px = (r) => x0 + (r / TUMBLER_ROUNDS) * w,
        py = (share) => y0 + (1 - share) * h;
      g.fillStyle = "#101a36";
      g.fillRect(0, 0, 760, 380);
      g.strokeStyle = "rgba(255,255,255,.35)";
      g.lineWidth = 2;
      g.strokeRect(x0, y0, w, h);
      g.setLineDash([8, 8]);
      g.beginPath();
      g.moveTo(x0, py(0.5));
      g.lineTo(x0 + w, py(0.5));
      g.stroke();
      g.setLineDash([]);
      g.fillStyle = "#fff";
      g.font = "600 24px sans-serif";
      g.textAlign = "right";
      ["all dark", "half", "all pale"].forEach((t, i) =>
        g.fillText(t === "half" ? t : t.slice(4), x0 - 8, py(1 - i / 2) + 8),
      );
      g.textAlign = "center";
      g.fillText(`round 0 to ${TUMBLER_ROUNDS}: share of dark beans`, x0 + w / 2, y0 + h + 44);
      runs.forEach((counts, i) => {
        g.strokeStyle = g.fillStyle = TUMBLER_ISLANDS[i][1];
        g.lineWidth = 5;
        g.beginPath();
        for (let r = 0; r <= round; r++) g[r ? "lineTo" : "moveTo"](px(r), py(counts[r] / size));
        g.stroke();
        g.textAlign = "left";
        g.fillText(TUMBLER_ISLANDS[i][0], px(round) + 8 + (i % 2) * 18, py(counts[round] / size) + 8);
      });
      chart.material.map.needsUpdate = true;
      // the beans on each island now, laid out like the seeds of a sunflower
      const big = 0.62 / Math.sqrt(size),
        used = [0, 0];
      runs.forEach((counts, i) => {
        for (let j = 0; j < size; j++) {
          const kind = j < counts[round] ? 0 : 1,
            [r, a] = [0.78 * Math.sqrt((j + 0.5) / size), j * 2.39996];
          at.position.set(-2.85 + i * 1.9 + r * Math.cos(a), 0.06 + big * 0.6, 1.2 + r * Math.sin(a));
          at.scale.set(big, big * 0.7, big);
          at.updateMatrix();
          beans[kind].setMatrixAt(used[kind]++, at.matrix);
        }
      });
      beans.forEach((m, k) => {
        m.count = used[k];
        m.instanceMatrix.needsUpdate = true;
      });
      const lost = runs.filter((c) => c[round] === 0 || c[round] === size).length;
      panel.set([`Groups of ${size}`, `Round ${round} of ${TUMBLER_ROUNDS}`]);
      S.say(
        "Each round, half the beans, picked blind, leave no young; the rest each have one young of their own colour. " +
          (lost
            ? `${lost} of 4 islands ${lost > 1 ? "have" : "has"} lost a colour for good. `
            : size <= 16
              ? "In a small group the share swings fast. "
              : "In a big group the share drifts slowly. ") +
          "Chance alone here: real change mixes chance and selection. The colours stand for gene versions.",
      );
    };
    S.slider("Group size", [8, MAX, size, 8], "", (v) => {
      size = v;
      play();
      draw();
    });
    S.slider("Round", [0, TUMBLER_ROUNDS, round, 1], "", (v) => {
      round = v;
      draw();
    });
    S.buttons([
      [
        "New run",
        () => {
          run++;
          play();
          draw();
        },
      ],
    ]);
  },
};

// ---------- fossils: dig down through the layers ----------
// a made-up cliff, top layer first: thickness, colour, where the find sits across the cliff, its name, what to say, and
// its age (ages and places follow the fossils lesson and Indian sites)
const DIG_LAYERS = [
  {
    thick: 0.75,
    color: 0xc9a66b,
    x: 1.6,
    find: "mammal tooth",
    says: "A mammal's tooth, like those dug from the Siwalik hills.",
    age: "about 5 million years",
  },
  {
    thick: 0.14,
    color: 0x3a3f4a,
    x: -1.9,
    find: "thin dark line",
    says: "A thin line of clay with a rare metal, iridium, found all over the world. It dates from the asteroid strike.",
    age: "66 million years",
  },
  {
    thick: 0.75,
    color: 0xb5855a,
    x: -0.9,
    find: "dinosaur eggs, bone",
    says: "Dinosaur eggs and a bone, like those near Balasinor in Gujarat.",
    age: "about 67 million years",
  },
  {
    thick: 0.75,
    color: 0xd8cfb8,
    x: 1.3,
    find: "ammonite shell",
    says: "An ammonite, a sea animal with a coiled shell, like those at Ariyalur in Tamil Nadu. A sea lay here then.",
    age: "about 100 million years",
  },
  {
    thick: 0.75,
    color: 0x5d5a55,
    x: -1.5,
    find: "tongue-shaped leaf",
    says: "A leaf of the tree Glossopteris, common in the coalfields of eastern India.",
    age: "over 250 million years",
  },
  {
    thick: 0.75,
    color: 0xa7745e,
    x: 0.6,
    find: "stromatolites",
    says: "Stromatolites: layers built by mats of microbes, like those at Jhamarkotra in Rajasthan.",
    age: "about 1,800 million years",
  },
];
// the find of layer i, built from simple shapes, standing out a little from the rock wall
const digFind = (T, i) => {
  const g = new T.Group(),
    stone = (c) => esMat(T, c, 0.6, { emissive: c, emissiveIntensity: 0.25 }),
    put = (geo, c, x = 0, y = 0, turn = 0) => {
      const m = esAt(new T.Mesh(geo, stone(c)), x, y, 0.06);
      m.rotation.z = turn;
      g.add(m);
    };
  if (i === 0) {
    put(new T.ConeGeometry(0.17, 0.42, 10), 0xfff6e0, 0, -0.05, Math.PI);
    put(new T.BoxGeometry(0.34, 0.14, 0.2), 0xe8d9b5, 0, 0.2);
  } else if (i === 2) {
    for (const x of [-0.55, -0.2, 0.12])
      put(new T.SphereGeometry(0.17, 12, 10).scale(1, 1.3, 0.8), 0xfff1cf, x, -0.05, x);
    put(new T.CylinderGeometry(0.05, 0.05, 0.9, 8), 0xf3e6c4, 0.95, 0, 1.1);
    put(new T.SphereGeometry(0.1, 10, 8), 0xf3e6c4, 0.95 - 0.4, 0.2);
    put(new T.SphereGeometry(0.1, 10, 8), 0xf3e6c4, 0.95 + 0.4, -0.2);
  } else if (i === 3) {
    const coil = Array.from({ length: 60 }, (_, k) => {
      const a = (k / 59) * 4 * Math.PI;
      return new T.Vector3(Math.cos(a) * (0.03 + 0.022 * a), Math.sin(a) * (0.03 + 0.022 * a), 0);
    });
    put(new T.TubeGeometry(new T.CatmullRomCurve3(coil), 90, 0.05, 8), 0x8a6a45);
  } else if (i === 4) {
    put(new T.SphereGeometry(0.3, 14, 10).scale(0.55, 1, 0.12), 0x1f1c18, 0, 0, 0.9);
    put(new T.CylinderGeometry(0.012, 0.012, 0.56, 6), 0x8f887c, 0, 0, 0.9);
  } else if (i === 5)
    for (const x of [-0.6, 0, 0.6])
      for (const [r, c] of [
        [0.3, 0xe2c7a8],
        [0.22, 0x7a4f3d],
        [0.14, 0xe2c7a8],
      ])
        put(new T.SphereGeometry(r, 14, 8, 0, 6.283, 0, 1.57).scale(1, 1.1, 0.5 + r), c, x, -0.3);
  return g;
};
SIMS["dig-the-layers"] = {
  title: "Dig down through the layers",
  run(S) {
    const { T, scene, camera } = S,
      [W, HALF] = [6.2, 1.5],
      TALL = DIG_LAYERS.reduce((a, l) => a + l.thick, 0),
      cliff = new T.Group(),
      tag = S.label("", [0, 0, 0], 0.55),
      panel = elfPanel(S, 3, 10.6),
      v = new T.Vector3();
    let top = TALL;
    const layers = DIG_LAYERS.map((l, i) => {
      const y = (top -= l.thick) + l.thick / 2,
        mat = esMat(T, l.color, 0.95),
        front = esAt(new T.Mesh(new T.BoxGeometry(W, l.thick, HALF), mat), 0, y, HALF / 2),
        find = digFind(T, i);
      find.position.set(l.x, y, 0);
      cliff.add(esAt(new T.Mesh(new T.BoxGeometry(W, l.thick, HALF), mat), 0, y, -HALF / 2), front, find);
      return { front, find };
    });
    const grass = esAt(new T.Mesh(new T.BoxGeometry(W, 0.1, HALF), esMat(T, 0x5f9d4a, 1)), 0, TALL + 0.05, HALF / 2);
    cliff.add(grass, esAt(new T.Mesh(new T.BoxGeometry(W, 0.1, HALF), grass.material), 0, TALL + 0.05, -HALF / 2));
    cliff.position.y = -TALL / 2; // the cliff turns about its middle
    const turner = new T.Group();
    turner.add(cliff);
    turner.position.y = TALL / 2 + 0.2;
    scene.add(turner);
    camera.position.set(1.5, 4.6, 9.6);
    S.orbit.target.set(0, 2.1, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 17;
    S.orbit.maxPolarAngle = Math.PI * 0.55;
    let dug = 3,
      ages = false,
      tipped = false;
    const draw = () => {
      grass.visible = dug === 0;
      layers.forEach((l, i) => {
        l.front.visible = i >= dug;
        l.find.visible = i < dug;
      });
      turner.rotation.z = tipped ? 2.2 : 0;
      const at = DIG_LAYERS[dug - 1];
      tag.visible = dug > 0;
      if (at) {
        turner.updateMatrixWorld(true);
        tag.position.copy(layers[dug - 1].find.getWorldPosition(v)).add(v.set(0, 0.62, 0.7));
        tag.userData.set(at.find);
      }
      panel.set([
        `Dug ${dug} of ${DIG_LAYERS.length} layers`,
        at ? at.find : "nothing found yet",
        ages && at ? at.age : "",
      ]);
      S.say(
        (at ? at.says : "Each layer was mud, sand or shells that settled on top of the layer before. Slide to dig.") +
          (tipped
            ? " The Earth's folding has tipped this block right over, so here the oldest layer is on top. Scientists then look for other clues."
            : " A deeper layer settled earlier, so a deeper find is usually older.") +
          " A made-up cliff: no one place has all these layers, and real cliffs have gaps.",
      );
    };
    S.slider("Dig down", [0, DIG_LAYERS.length, dug, 1], "", (n) => {
      dug = n;
      draw();
    });
    S.toggle("Show ages", ages, (on) => {
      ages = on;
      draw();
    });
    S.toggle("Tip the block", tipped, (on) => {
      tipped = on;
      draw();
    });
  },
};
