/* 3D scenes about the Earth and the solar system: the planets going round, day and night, the layers inside the Earth,
   and the plates (list: app/content/3d_sims/MASTER.md, batches 2 and 8). Engine: 12-sim-engine.js. The Earth's skin
   (earthSkin) and where a place sits on it (onEarth) come from 12-sims-seasons.js. */

// ---- The planets go round the Sun -------------------------------------------------------------------------------------
// a: distance from the Sun in Earth distances; yr: length of the year in Earth years; size: how big it is drawn (not true)
const ORRERY_PLANETS = [
  {
    name: "Mercury",
    a: 0.387,
    yr: 0.241,
    lap: "88 days",
    color: 0xa8a29a,
    size: 0.1,
    fact: "The smallest planet, and the closest to the Sun. It has almost no air, so its days are scorching and its nights freezing.",
  },
  {
    name: "Venus",
    a: 0.723,
    yr: 0.615,
    lap: "225 days",
    color: 0xe3c07a,
    size: 0.16,
    fact: "Hotter than Mercury, because its thick air holds the heat in. It spins so slowly that one Venus day is longer than its year.",
  },
  {
    name: "Earth",
    a: 1,
    yr: 1,
    lap: "one year",
    color: 0x3f7fe0,
    size: 0.17,
    fact: "Our home. The only place we know so far where living beings are found, with water as liquid on its surface.",
  },
  {
    name: "Mars",
    a: 1.524,
    yr: 1.881,
    lap: "687 days",
    color: 0xd1603d,
    size: 0.12,
    fact: "A cold, dusty, rocky world. India's Mangalyaan reached Mars in 2014, on the very first try.",
  },
  {
    name: "Jupiter",
    a: 5.203,
    yr: 11.86,
    lap: "12 years",
    color: 0xd9a77a,
    size: 0.38,
    fact: "The biggest planet, a ball of gas with no ground to stand on. Its Great Red Spot is a storm bigger than the Earth.",
  },
  {
    name: "Saturn",
    a: 9.537,
    yr: 29.46,
    lap: "29 years",
    color: 0xe8d29a,
    size: 0.32,
    fact: "Famous for its rings of ice and rock. It is made of such light stuff that it would float in a big enough bath of water.",
  },
  {
    name: "Uranus",
    a: 19.19,
    yr: 84.0,
    lap: "84 years",
    color: 0x8fd6d9,
    size: 0.24,
    fact: "An icy giant that rolls round the Sun tipped on its side. William Herschel found it in 1781.",
  },
  {
    name: "Neptune",
    a: 30.07,
    yr: 164.8,
    lap: "165 years",
    color: 0x4a6fe0,
    size: 0.24,
    fact: "The farthest planet. It was found in 1846 by working out where it must be, before anyone saw it.",
  },
];
const ORRERY_YEARS = 165; // one lap of Neptune, the longest on the picture
// how far from the Sun a planet is drawn: m = 0 spaced evenly to fit the screen, m = 1 at its real distance
const orreryRadius = (i, m) => (0.9 + i * 0.78) * (1 - m) + ORRERY_PLANETS[i].a * 0.21 * m;
const orreryAgeLine = (p, age) => {
  const a = age / p.yr;
  return a < 1
    ? `At your age you would not have had a first birthday on ${p.name} yet!`
    : `At your age you would be ${a < 10 ? a.toFixed(1) : Math.round(a)} years old on ${p.name}.`;
};
SIMS["orrery"] = {
  title: "The planets go round the Sun",
  run(S) {
    const { T, scene, camera } = S,
      N = ORRERY_PLANETS.length,
      start = ORRERY_PLANETS.map((_, i) => i * 1.1 + 0.4);
    S.sun.intensity = 0;
    S.ambient.intensity = 0.5;
    scene.add(new T.PointLight(0xffffff, 5, 0, 0));
    const sunBall = new T.Group();
    sunBall.add(
      new T.Mesh(new T.SphereGeometry(0.45, 32, 16), new T.MeshBasicMaterial({ color: 0xffc83d })),
      new T.Mesh(
        new T.SphereGeometry(0.62, 32, 16),
        new T.MeshBasicMaterial({ color: 0xffa020, transparent: true, opacity: 0.28, depthWrite: false }),
      ),
    );
    const starPts = [];
    for (let i = 0; i < 260; i++) {
      const u = Math.random() * 2 - 1,
        a = Math.random() * 6.283,
        s = Math.sqrt(1 - u * u);
      starPts.push(new T.Vector3(Math.cos(a) * s, u, Math.sin(a) * s).multiplyScalar(45));
    }
    scene.add(
      sunBall,
      new T.Points(
        new T.BufferGeometry().setFromPoints(starPts),
        new T.PointsMaterial({ color: 0xffffff, size: 0.18, sizeAttenuation: true }),
      ),
    );
    const circle = [];
    for (let i = 0; i < 128; i++)
      circle.push(new T.Vector3(Math.cos((i / 128) * 6.2832), 0, Math.sin((i / 128) * 6.2832)));
    const ringGeo = new T.BufferGeometry().setFromPoints(circle),
      hitMat = new T.MeshBasicMaterial({ transparent: true, opacity: 0, depthWrite: false }),
      pick = ORRERY_PLANETS.map((p, i) => {
        const body = new T.Group(),
          ball = new T.Mesh(
            new T.SphereGeometry(p.size, 24, 16),
            new T.MeshStandardMaterial({ color: p.color, roughness: 0.9 }),
          ),
          hit = new T.Mesh(new T.SphereGeometry(0.4, 8, 6), hitMat),
          orbit = new T.LineLoop(
            ringGeo,
            new T.LineBasicMaterial({ color: 0x8aa0d0, transparent: true, opacity: 0.45 }),
          ),
          label = S.label(p.name, [0, 0, 0], 0.5);
        hit.userData.i = i;
        body.add(ball, hit);
        if (p.name === "Saturn") {
          const rings = new T.Mesh(
            new T.RingGeometry(p.size * 1.35, p.size * 2.1, 40),
            new T.MeshBasicMaterial({ color: 0xcdb98a, side: T.DoubleSide, transparent: true, opacity: 0.85 }),
          );
          rings.rotation.x = -Math.PI / 2 + 0.45;
          body.add(rings);
        }
        scene.add(body, orbit);
        return { body, orbit, label, hit };
      }),
      mark = new T.Mesh(
        new T.RingGeometry(0.85, 1, 32),
        new T.MeshBasicMaterial({ color: 0xffffff, side: T.DoubleSide, depthTest: false, transparent: true }),
      );
    mark.rotation.x = -Math.PI / 2;
    mark.renderOrder = 9;
    mark.visible = false;
    scene.add(mark);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 24;
    camera.position.set(0, 10, 8.5);

    let years = 0,
      speed = 0.5,
      play = !S.calm,
      real = false,
      numbers = false,
      age = 8,
      sel = -1,
      m = 0;
    const lerp = (a, b, k) => a + (b - a) * k,
      say = () => {
        const p = ORRERY_PLANETS[sel],
          scale = real
            ? "Real distances: see how empty space is! The planets are still drawn far too big. At this scale the Earth would be too small to see. A picture cannot show true sizes and true distances together."
            : "Not to scale: the planets are drawn far too big, and the spaces between their paths far too small, so they fit on your screen. Real orbits are very slightly oval, drawn round here.";
        let t = `${years.toFixed(1)} Earth years have passed. `;
        if (p) {
          t += `${p.name}: ${p.fact} ${years / p.yr < 0.1 ? "It has hardly begun its first lap." : `It has gone round the Sun ${(years / p.yr).toFixed(1)} times so far.`} One lap, its year, takes ${p.lap}. ${orreryAgeLine(p, age)}`;
          if (numbers)
            t += ` It is ${p.a} times as far from the Sun as the Earth is, and sunlight takes ${(p.a * 8.3).toFixed(0)} minutes to get there.`;
        } else {
          t += `Mercury, nearest the Sun, whizzes round in 88 days. Neptune, the farthest, takes 165 years. The farther from the Sun, the longer the year. Tap a planet to meet it.`;
        }
        S.say(`${t} ${scale}`);
      },
      place = () => {
        for (let i = 0; i < N; i++) {
          const r = orreryRadius(i, m),
            a = start[i] + (6.2832 * years) / ORRERY_PLANETS[i].yr,
            { body, orbit, label } = pick[i],
            near = m < 0.5 || r > 2.5 || i === sel;
          body.position.set(Math.cos(a) * r, 0, -Math.sin(a) * r);
          orbit.scale.setScalar(r);
          orbit.material.opacity = i === sel ? 0.95 : 0.45;
          label.position.set(body.position.x, 0.55, body.position.z);
          label.visible = near;
        }
        sunBall.scale.setScalar(lerp(1, 0.16, m));
      },
      choose = (i) => {
        sel = i;
        mark.visible = i >= 0;
        if (i >= 0) {
          pick[i].body.add(mark);
          mark.scale.setScalar(ORRERY_PLANETS[i].size * 1.7 + 0.08);
        }
        place();
        say();
      };
    S.buttons([
      [
        play ? "⏸ Pause" : "▶ Play",
        (bt) => {
          play = !play;
          bt.textContent = play ? "⏸ Pause" : "▶ Play";
        },
      ],
    ]);
    const yearsS = S.slider("Years gone by", [0, ORRERY_YEARS, 0, 0.1], "", (v) => {
      years = v;
      place();
      say();
    });
    S.slider("Speed (years each second)", [0.05, 10, speed, 0.05], "", (v) => (speed = v));
    S.buttons(ORRERY_PLANETS.map((p, i) => [p.name, () => choose(i)]));
    S.toggle("Real distances", false, (on) => {
      real = on;
      if (S.calm) m = on ? 1 : 0;
      place();
      say();
    });
    S.toggle("Show numbers", false, (on) => {
      numbers = on;
      say();
    });
    S.slider("Your age in Earth years", [5, 12, age, 1], "", (v) => {
      age = v;
      say();
    });
    // a tap (not a drag) on a planet picks it
    const cv = S.gl.domElement,
      ray = new T.Raycaster(),
      ndc = new T.Vector2();
    let down = null;
    cv.addEventListener("pointerdown", (e) => (down = [e.clientX, e.clientY]));
    cv.addEventListener("pointerup", (e) => {
      if (!down || Math.hypot(e.clientX - down[0], e.clientY - down[1]) > 6) return;
      const r = cv.getBoundingClientRect();
      ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
      ray.setFromCamera(ndc, camera);
      const hit = ray.intersectObjects(pick.map((q) => q.hit))[0];
      if (hit) choose(hit.object.userData.i);
    });
    S.frame((dt) => {
      if (play && !S.calm) yearsS.set((years + dt * speed) % ORRERY_YEARS);
      const goal = real ? 1 : 0;
      if (m !== goal && !S.calm) {
        m += Math.sign(goal - m) * Math.min(Math.abs(goal - m), dt * 1.2);
        place();
      }
    });
    choose(2);
  },
};

// ---- Day and night on a turning Earth ---------------------------------------------------------------------------------
// tz: hours ahead of Greenwich on the clock (daylight saving left out)
const EARTH_CITIES = [
  { name: "Delhi", lat: 28.6, lon: 77.2, tz: 5.5, color: 0xff9f1c },
  { name: "Chennai", lat: 13.1, lon: 80.3, tz: 5.5, color: 0xff5fa2 },
  { name: "Nairobi", lat: -1.3, lon: 36.8, tz: 3, color: 0x7be07b },
  { name: "London", lat: 51.5, lon: -0.1, tz: 0, color: 0xc9a0ff },
  { name: "Sydney", lat: -33.9, lon: 151.2, tz: 10, color: 0x4fd8ff },
  { name: "New York", lat: 40.7, lon: -74, tz: -5, color: 0xffe14f },
];
const earthClock = (h) => {
  const mins = Math.round((((h % 24) + 24) % 24) * 60) % 1440,
    hh = Math.floor(mins / 60);
  return `${hh % 12 || 12}:${String(mins % 60).padStart(2, "0")} ${hh < 12 ? "am" : "pm"}`;
};
// day, twilight or night from how high the Sun is (sine of its height above the horizon)
const earthSunState = (sinH) => (sinH > 0 ? "day" : sinH > -0.1 ? "twilight" : "night");
SIMS["earth-spin"] = {
  title: "Spin the Earth under the Sun",
  run(S) {
    const { T, scene, camera } = S,
      R = 2,
      up = new T.Vector3(0, 1, 0);
    S.sun.position.set(10, 0, 0);
    S.sun.intensity = 2.8;
    S.ambient.intensity = 0.2;
    const globe = new T.Group(),
      skin = new T.Mesh(
        new T.SphereGeometry(R, 64, 40),
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 1 }),
      ),
      sunBall = new T.Mesh(new T.SphereGeometry(0.32, 24, 12), new T.MeshBasicMaterial({ color: 0xffc83d })),
      axis = new T.Line(
        new T.BufferGeometry().setFromPoints([new T.Vector3(0, -R * 1.25, 0), new T.Vector3(0, R * 1.25, 0)]),
        new T.LineBasicMaterial({ color: 0xcfd8ff, transparent: true, opacity: 0.6 }),
      ),
      pins = EARTH_CITIES.map((c) => {
        const pin = new T.Mesh(new T.SphereGeometry(0.07, 12, 8), new T.MeshBasicMaterial({ color: c.color })),
          spot = onEarth(T, c.lat, c.lon, R * 1.01);
        pin.position.copy(spot);
        globe.add(pin);
        return { pin, spot, label: S.label(c.name, [0, 0, 0], 0.4) };
      });
    globe.add(skin);
    sunBall.position.set(3.5, 0.8, 0);
    for (const z of [-0.9, 0, 0.9])
      scene.add(
        new T.ArrowHelper(new T.Vector3(-1, 0, 0), new T.Vector3(3.2, 0.8 + z * 0.5, z), 1, 0xffc83d, 0.3, 0.17),
      );
    scene.add(globe, sunBall, axis);
    S.label("Sun, far away", [3.1, 1.7, 0], 0.4);
    S.label("North Pole", [0, R * 1.25 + 0.3, 0], 0.4);
    camera.position.set(3, 3.2, 5.8);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;

    let utc = 4,
      speed = 1,
      play = !S.calm,
      sel = 0;
    const spots = () =>
        EARTH_CITIES.map((c, i) => {
          const n = pins[i].spot.clone().normalize().applyAxisAngle(up, globe.rotation.y);
          return { n, sinH: n.x };
        }),
      say = () => {
        const c = EARTH_CITIES[sel],
          here = spots()[sel],
          st = earthSunState(here.sinH),
          words = {
            day: "It is day: the Sun is up and lights it.",
            twilight: "It is twilight: the Sun is just below the edge, and the sky still glows.",
            night: "It is night: this place has turned away from the Sun.",
          },
          all = spots()
            .map((s, i) => `${EARTH_CITIES[i].name} ${earthClock(utc + EARTH_CITIES[i].tz)} (${earthSunState(s.sinH)})`)
            .join(", ");
        S.say(
          `${c.name}, ${earthClock(utc + c.tz)}: ${words[st]} At this very moment: ${all}. The Earth turns from west to east, so the Sun seems to rise in the east first. The Sun does not move: the Earth turns. (Today the Sun is over the equator, so day and night are about equal everywhere. Clocks ignore daylight saving. The real Sun is much bigger and much farther away than drawn.)`,
        );
      },
      // turn the Earth to the time, and show only the names on the side facing us
      pose = () => {
        globe.rotation.y = ((utc - 12) / 24) * 2 * Math.PI;
        const eye = camera.position.clone().normalize();
        spots().forEach(({ n }, i) => {
          const { pin, label } = pins[i];
          pin.scale.setScalar(i === sel ? 1.8 : 1);
          label.position.copy(n.clone().multiplyScalar(R * 1.16));
          label.visible = n.dot(eye) > 0.3;
        });
      };
    const timeS = S.slider("Time in London (24-hour clock)", [0, 24, utc, 0.05], "h", (v) => {
      utc = v;
      pose();
      say();
    });
    S.buttons([
      [
        play ? "⏸ Pause" : "▶ Spin",
        (bt) => {
          play = !play;
          bt.textContent = play ? "⏸ Pause" : "▶ Spin";
        },
      ],
    ]);
    S.slider("Spin speed (hours each second)", [0.2, 4, speed, 0.1], "", (v) => (speed = v));
    S.buttons(
      EARTH_CITIES.map((c, i) => [
        c.name,
        () => {
          sel = i;
          pose();
          say();
        },
      ]),
    );
    S.frame((dt) => {
      if (play && !S.calm) timeS.set((utc + dt * speed) % 24);
      else pose();
    });
  },
};

// ---- Inside the Earth -------------------------------------------------------------------------------------------------
const EARTH_RADIUS_KM = 6371;
const EARTH_CRUST_KM = 35; // average under land; under the sea it is about 7
const EARTH_MANTLE_BASE = 2891; // how deep the mantle ends
const EARTH_CORE_BASE = 5150; // how deep the liquid outer core ends
const EARTH_HOLE_KM = 12; // the deepest hole ever drilled, Kola, Russia
// rough temperature at a depth (km), by joining known points
const earthTemp = (d) => {
  const pts = [
    [0, 15],
    [EARTH_CRUST_KM, 600],
    [100, 1300],
    [EARTH_MANTLE_BASE, 3700],
    [EARTH_CORE_BASE, 5000],
    [EARTH_RADIUS_KM, 5400],
  ];
  for (let i = 1; i < pts.length; i++)
    if (d <= pts[i][0]) {
      const [d0, t0] = pts[i - 1],
        [d1, t1] = pts[i];
      return t0 + ((t1 - t0) * (d - d0)) / (d1 - d0);
    }
  return 5400;
};
const earthLayerAt = (d) =>
  d < EARTH_CRUST_KM
    ? "You are in the crust: the thin outer skin of hard rock that we live on. Under the sea it is only about 7 km thick, under big mountains up to about 70 km. (Drawn here at 35 km, the usual thickness under land.)"
    : d < EARTH_MANTLE_BASE
      ? "You are in the mantle: hot rock, about 2,900 km thick, most of the Earth. It is solid, yet over millions of years it flows very slowly, like very stiff dough. Its hard top joins the crust to make the plates that move."
      : d < EARTH_CORE_BASE
        ? "You are in the outer core: liquid iron and nickel, about 2,300 km thick. The metal moving about makes the Earth's magnetic field, which turns a compass needle."
        : "You are in the inner core: a ball of solid iron and nickel, smaller than the Moon. It is squeezed so hard that it stays solid even though it is nearly as hot as the surface of the Sun.";
SIMS["earth-layers"] = {
  title: "Inside the Earth",
  run(S) {
    const { T, scene, camera } = S,
      R = 3,
      k = R / EARTH_RADIUS_KM,
      mats = {},
      mat = (c) => (mats[c] ||= new T.MeshStandardMaterial({ color: c, roughness: 0.8, side: T.DoubleSide })),
      // the quarter of the Earth that is cut away is the one with x and z both above 0
      skin = new T.Mesh(
        new T.SphereGeometry(R, 64, 40, Math.PI, Math.PI * 1.5),
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 1 }),
      ),
      faces = new T.Group(),
      hole = new T.Mesh(new T.CylinderGeometry(0.025, 0.025, 1, 8), new T.MeshBasicMaterial({ color: 0xffe14f })),
      probe = new T.Mesh(new T.SphereGeometry(0.08, 16, 10), new T.MeshBasicMaterial({ color: 0xffe14f })),
      kola = new T.Mesh(new T.SphereGeometry(0.045, 12, 8), new T.MeshBasicMaterial({ color: 0xff4040 })),
      ang = (15 * Math.PI) / 180,
      at = (km, deg) => [Math.cos((deg * Math.PI) / 180) * km * k, Math.sin((deg * Math.PI) / 180) * km * k, 0.04];
    scene.add(skin, faces, hole, probe, kola);
    kola.position.set(Math.cos(ang) * R, Math.sin(ang) * R, 0.03);
    S.sun.position.set(5, 6, 9);
    S.sun.intensity = 2;
    S.ambient.intensity = 0.9;
    S.label("Crust", at(EARTH_RADIUS_KM * 1.1, 40), 0.42);
    S.label("Mantle", at(4900, -42), 0.45);
    S.label("Outer core", at(2300, 62), 0.45);
    S.label("Inner core", [0.05, -0.1, 0.05], 0.4);
    S.label("Deepest hole: 12 km", at(EARTH_RADIUS_KM * 1.2, -8), 0.38);
    camera.position.set(4.3, 2.5, 6.6);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;

    let pct = 8,
      thick = false;
    const build = () => {
        faces.children.forEach((f) => f.geometry.dispose());
        faces.clear();
        const crust = EARTH_CRUST_KM * (thick ? 20 : 1),
          list = [
            [EARTH_RADIUS_KM - crust, EARTH_RADIUS_KM, 0x6e4a2a],
            [EARTH_RADIUS_KM - EARTH_MANTLE_BASE, EARTH_RADIUS_KM - crust, 0xd9622f],
            [EARTH_RADIUS_KM - EARTH_CORE_BASE, EARTH_RADIUS_KM - EARTH_MANTLE_BASE, 0xf2a93b],
            [0, EARTH_RADIUS_KM - EARTH_CORE_BASE, 0xfff0a8],
          ];
        for (const [r0, r1, c] of list)
          for (const turn of [0, -Math.PI / 2]) {
            const f = new T.Mesh(new T.RingGeometry(r0 * k, r1 * k, 72, 1, -Math.PI / 2, Math.PI), mat(c));
            f.rotation.y = turn;
            faces.add(f);
          }
      },
      say = () => {
        const d = (pct / 100) * EARTH_RADIUS_KM,
          t = Math.round(earthTemp(d) / 100) * 100;
        S.say(
          `${earthLayerAt(d)} Depth ${Math.round(d).toLocaleString()} km, about ${Math.round(EARTH_RADIUS_KM - d).toLocaleString()} km still to go to the centre. About ${t.toLocaleString()}°C here. Nobody has been here, or dug here: the deepest hole ever drilled is 12 km (Kola, Russia) and it did not even get through the crust. We know the layers from how earthquake waves travel through the Earth. The colours are labels, not what the layers look like.${thick ? " The crust is drawn 20 times too thick, so you can see it." : ""}`,
        );
      },
      dig = (v) => {
        pct = v;
        const r = EARTH_RADIUS_KM * (1 - v / 100),
          len = EARTH_RADIUS_KM * (v / 100) * k + 1e-4;
        probe.position.set(Math.cos(ang) * r * k, Math.sin(ang) * r * k, 0.04);
        hole.scale.y = len;
        hole.position.set(Math.cos(ang) * (R - len / 2), Math.sin(ang) * (R - len / 2), 0.04);
        hole.rotation.z = ang - Math.PI / 2;
        say();
      };
    build();
    const slider = S.slider("How far down (% of the way to the centre)", [0, 100, pct, 0.01], "%", dig);
    S.buttons([
      ["Deepest hole", () => slider.set((EARTH_HOLE_KM / EARTH_RADIUS_KM) * 100)],
      ["Crust", () => slider.set((20 / EARTH_RADIUS_KM) * 100)],
      ["Mantle", () => slider.set(30)],
      ["Outer core", () => slider.set(60)],
      ["Centre", () => slider.set(100)],
    ]);
    S.toggle("Make the crust look thicker (not true)", false, (on) => {
      thick = on;
      build();
      say();
    });
  },
};

// ---- Plates meeting, parting and sliding ------------------------------------------------------------------------------
const PLATE_D = 2.4; // how deep (front to back) the slice of ground is drawn
const PLATE_PUSH = 2.4; // how far apart the two blocks drift in the whole sliding story
const PLATE_SLIPS = [0.5, 0.3, 0.8, 0.2, 0.5]; // how much strain builds before each jolt: uneven, so no jolt can be predicted
const PLATE_STRAIN_MAX = 0.8;
const plateStep = (x) => {
  const c = Math.max(0, Math.min(1, x));
  return c * c * (3 - 2 * c);
};
const plateBump = (x, w) => Math.exp(-((x / w) * (x / w)));
// a band between two curves, as a closed list of corners
const plateBand = (top, bot, x0, x1, n = 56) => {
  const up = [],
    down = [];
  for (let i = 0; i <= n; i++) {
    const x = x0 + ((x1 - x0) * i) / n;
    up.push([x, top(x)]);
    down.push([x, bot(x)]);
  }
  return up.concat(down.reverse());
};
// a band from `o1` to `o2` either side of a bending line (up is positive); gives its upper edge and its corners
const plateAlong = (path, o1, o2) => {
  const up = [],
    down = [];
  path.forEach(([x, y], i) => {
    const [ax, ay] = path[Math.max(0, i - 1)],
      [bx, by] = path[Math.min(path.length - 1, i + 1)],
      len = Math.hypot(bx - ax, by - ay) || 1,
      nx = -(by - ay) / len,
      ny = (bx - ax) / len;
    up.push([x + nx * o1, y + ny * o1]);
    down.push([x + nx * o2, y + ny * o2]);
  });
  return { up, poly: up.concat(down.reverse()) };
};
// when (0 to 1 of the story) the sliding blocks jolt, and how far they have slipped by time t
const plateJolts = () => PLATE_SLIPS.map((_, i) => PLATE_SLIPS.slice(0, i + 1).reduce((a, b) => a + b, 0) / PLATE_PUSH);
const plateSlipped = (t) => plateJolts().reduce((s, j) => (j <= t ? j * PLATE_PUSH : s), 0);
const PLATE_MODES = [
  {
    name: "India meets Asia",
    quakes: [0.45, 0.68, 0.9],
    focus: [0, -0.5],
    note: "Two continents are pushed together. Neither is heavy enough to sink, so the rock crumples upward into mountains, with a deep root below. This is how the Himalaya rose, as India (the Indian plate) moved north into Asia. India still moves about 5 cm a year, and the Himalaya still rise a few millimetres a year. Nepal's big earthquake of 2015 came from this squeeze: the rock sticks, then jerks.",
  },
  {
    name: "Sea meets land",
    quakes: [0.4, 0.62, 0.85],
    focus: [1, -0.9],
    note: "Heavy sea floor meets lighter land and slides down under it into the hot mantle, leaving a deep trench. Rock melts down there, and the melt rises to feed volcanoes. India's Andaman Islands sit along such a line, with Barren Island, India's only active volcano. The great 2004 tsunami began when this sea floor jerked.",
  },
  {
    name: "Pull apart",
    quakes: [0.3, 0.6],
    focus: [0, -0.5],
    note: "The ground is stretched until it splits. The middle sinks into a rift valley, hot rock rises, and new ground is made. Water can flood in and make a new sea. Africa's Rift Valley is doing this now, and the Red Sea is a young ocean. India itself broke away from Africa and Madagascar this way, long ago.",
  },
  {
    name: "Slide past",
    quakes: [],
    focus: [0, 0.05],
    note: "Two blocks grind past each other, seen from above. The edge sticks, the road bends and strain builds (it turns red), then the rock slips with a jolt: an earthquake. The jolts come at uneven times, so we cannot say exactly when. The western edge of the Indian plate, in Pakistan and Afghanistan, is a sliding edge like this.",
  },
];
SIMS["plate-boundaries"] = {
  title: "Plates that squeeze, part and slide",
  run(S) {
    const { T, scene, camera } = S,
      mats = {},
      mat = (c) => (mats[c] ||= new T.MeshStandardMaterial({ color: c, roughness: 0.85 })),
      world = new T.Group(),
      glow = new T.MeshStandardMaterial({ color: 0xff5a1f, emissive: 0xff3b10, emissiveIntensity: 1.2 }),
      water = new T.MeshStandardMaterial({ color: 0x3a8fd6, transparent: true, opacity: 0.5, depthWrite: false }),
      ring = new T.Mesh(
        new T.RingGeometry(0.85, 1, 48),
        new T.MeshBasicMaterial({ color: 0xff4040, transparent: true, side: T.DoubleSide, depthTest: false }),
      ),
      cols = 48,
      rows = 14,
      tiles = new T.InstancedMesh(
        new T.BoxGeometry(0.19, 0.18, 0.44),
        new T.MeshStandardMaterial({ roughness: 0.9 }),
        cols * rows,
      ),
      road = new T.InstancedMesh(
        new T.BoxGeometry(0.17, 0.06, 0.24),
        new T.MeshStandardMaterial({ color: 0x2b2b33 }),
        cols,
      ),
      dummy = new T.Object3D(),
      tint = new T.Color(),
      hot = new T.Color(0xff5030),
      sparks = Array.from({ length: 24 }, () => ({ x: 0, y: -9, vx: 0, vy: 0 })),
      sparkPos = new T.BufferAttribute(new Float32Array(sparks.length * 3), 3),
      sparkMesh = new T.Points(new T.BufferGeometry(), new T.PointsMaterial({ color: 0xff7a1f, size: 0.09 })),
      labels = [0, 1, 2].map(() => S.label("", [0, 0, 0], 0.45)),
      arrows = [0, 1].map(() => new T.ArrowHelper(new T.Vector3(1, 0, 0), new T.Vector3(), 1, 0xffc83d, 0.3, 0.2));
    S.sun.position.set(3, 6, 9);
    S.sun.intensity = 2.2;
    S.ambient.intensity = 0.8;
    sparkMesh.geometry.setAttribute("position", sparkPos);
    sparkMesh.frustumCulled = false;
    ring.renderOrder = 8;
    ring.visible = false;
    scene.add(world, ring, tiles, road, sparkMesh, ...arrows);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 20;

    let mode = 0,
      t = 0,
      play = false,
      shake = 0,
      quake = "";
    const poly = (pts, color, z = 0) => {
        const m = new T.Mesh(
          new T.ExtrudeGeometry(new T.Shape(pts.map(([x, y]) => new T.Vector2(x, y))), {
            depth: PLATE_D,
            bevelEnabled: false,
          }),
          typeof color === "number" ? mat(color) : color,
        );
        m.position.z = -PLATE_D / 2 + z;
        world.add(m);
      },
      // a volcano cone of height h standing at (x, y); gives the top of it
      cone = (x, y, h, z = 0) => {
        const c = new T.Mesh(new T.ConeGeometry(0.5, Math.max(h, 0.001), 20), mat(0x6b5a4c)),
          tip = new T.Mesh(new T.SphereGeometry(0.1, 10, 8), glow);
        c.position.set(x, y + h / 2, z);
        tip.position.set(x, y + h + 0.04, z);
        tip.visible = h > 0.1;
        world.add(c, tip);
        return [x, y + h];
      },
      sparkle = (x, y) => {
        const p = sparks.find((q) => q.y < -8);
        if (p) Object.assign(p, { x, y, vx: (Math.random() - 0.5) * 1.2, vy: 1.6 + Math.random() * 1.4 });
      },
      name = (i, text, x, y, z = 0.2) => {
        labels[i].userData.set(text);
        labels[i].position.set(x, y, z);
        labels[i].visible = text !== "";
      },
      push = (i, [x, y, z], [dx, dy, dz]) => {
        arrows[i].visible = true;
        arrows[i].position.set(x, y, z);
        arrows[i].setDirection(new T.Vector3(dx, dy, dz));
        arrows[i].setLength(1.1, 0.3, 0.2);
      },
      flag = (x, y) => {
        const pole = new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 0.7, 6), mat(0xeeeeee)),
          cloth = new T.Mesh(new T.BoxGeometry(0.34, 0.2, 0.02), mat(0xff9f1c));
        pole.position.set(x, y + 0.35, 0.3);
        cloth.position.set(x + 0.17, y + 0.6, 0.3);
        world.add(pole, cloth);
      },
      clearWorld = () => {
        world.children.forEach((c) => c.geometry?.dispose());
        world.clear();
        labels.forEach((l) => (l.visible = false));
        arrows.forEach((a) => (a.visible = false));
      },
      drawSqueeze = () => {
        const c = plateStep((t - 0.25) / 0.75),
          gap = Math.max(0, 2.4 * (1 - t / 0.25)),
          plateau = (x) => 0.5 * plateStep((x - 0.4) / 1.6),
          top = (x) => 0.4 + c * (1.5 * plateBump(x, 1.1) + plateau(x)),
          bot = (x) => -0.7 - c * (2 * plateBump(x, 1.8) + plateau(x));
        for (const [x0, x1] of [
          [-5, -gap / 2],
          [gap / 2, 5],
        ]) {
          poly(
            plateBand((x) => top(x) - 0.07, bot, x0, x1),
            0xb08a5a,
          );
          poly(
            plateBand(top, (x) => top(x) - 0.07, x0, x1),
            0x5f9a4a,
          );
        }
        poly(
          plateBand(bot, (x) => bot(x) - 0.7, -5, 5),
          0x8a4b2c,
        );
        poly(
          plateBand(
            (x) => bot(x) - 0.7,
            () => -3.2,
            -5,
            5,
          ),
          0xd9622f,
        );
        if (gap > 0.02) {
          poly(
            plateBand(
              () => -0.3,
              () => -0.7,
              -gap / 2,
              gap / 2,
              4,
            ),
            0x7a7468,
          );
          poly(
            plateBand(
              () => 0,
              () => -0.3,
              -gap / 2,
              gap / 2,
              4,
            ),
            water,
            0.001,
          );
        }
        const fx = -3.8 + 1.6 * Math.min(1, t / 0.25) + 0.2 * t;
        flag(fx, top(fx));
        flag(3.8, top(3.8));
        name(0, "India (plate)", -3.3, 2.1);
        name(1, "Asia", 3.5, 2.1);
        name(2, c > 0.4 ? "Himalaya" : "", 0, top(0) + 0.6);
        push(0, [-4.4, 1.5, 0.3], [1, 0, 0]);
      },
      drawSubduct = () => {
        const xb = -1.8,
          xt = -0.3,
          reach = 1.6 + 4.4 * t,
          step = 0.12,
          path = [];
        let x = -5,
          y = -0.15;
        for (let s = 0; s <= xb + 5 + reach; s += step) {
          path.push([x, y]);
          const dip = Math.min(0.7, 0.8 * Math.max(0, x - xb));
          x += step * Math.cos(dip);
          y -= step * Math.sin(dip);
        }
        const crust = plateAlong(path, 0, -0.14),
          lith = plateAlong(path, -0.14, -0.6),
          topAt = (px) => {
            const u = crust.up;
            for (let i = 1; i < u.length; i++)
              if (px <= u[i][0])
                return u[i - 1][1] + ((u[i][1] - u[i - 1][1]) * (px - u[i - 1][0])) / (u[i][0] - u[i - 1][0]);
            return -9;
          },
          contBot = (px) => Math.max(topAt(px), -1.1),
          contTop = (px) =>
            0.15 + 0.3 * plateStep((px - xt) / 1.5) + 0.5 * plateStep((t - 0.3) / 0.5) * plateBump(px - 2.6, 0.8);
        poly(
          plateBand(
            (px) => (px < xt ? topAt(px) : contBot(px)) - 0.03,
            () => -3.2,
            -5,
            5,
            80,
          ),
          0xd9622f,
          -0.03,
        );
        poly(crust.poly, 0x4a5560);
        poly(lith.poly, 0x2f6a86);
        poly(
          plateBand((px) => contTop(px) - 0.07, contBot, xt, 5, 60),
          0xb08a5a,
        );
        poly(
          plateBand(contTop, (px) => contTop(px) - 0.07, xt, 5, 60),
          0x5f9a4a,
        );
        poly(
          plateBand(
            () => 0,
            (px) => Math.min(0, topAt(px)),
            -5,
            xt,
            40,
          ),
          water,
          0.001,
        );
        const h = 0.75 * plateStep((t - 0.3) / 0.4),
          v = cone(2.6, contTop(2.6), h);
        cone(3.5, contTop(3.5), h * 0.7, -0.5);
        for (let i = 0; i < 6; i++) {
          const f = (i + 1) / 7,
            m = new T.Mesh(new T.SphereGeometry(0.07, 8, 6), glow);
          m.position.set(0.9 + f * 1.7, -1.7 + f * 1.9, 0.05);
          m.visible = t > 0.3;
          world.add(m);
        }
        name(0, "Sea floor (sinks)", -3.2, 0.7);
        name(1, "Land", 3.8, 1.5);
        name(2, t > 0.35 ? "Volcanoes" : "", 2.8, v[1] + 0.7);
        push(0, [-4.5, 0.6, 0.3], [1, 0, 0]);
        if (t > 0.55 && !S.calm) sparkle(v[0], v[1] + 0.1);
      },
      drawRift = () => {
        const w = 3.4 * t,
          sink = 0.45 - 1.3 * plateStep(t / 0.5),
          topC = (px) => {
            const a = Math.abs(px) - w / 2;
            return a < 0
              ? sink + 0.35 * plateStep(t / 0.5) * (1 - Math.abs(px) / (w / 2 + 1e-6))
              : sink + (0.45 - sink) * plateStep(a / 1.2);
          },
          botC = (px) =>
            topC(px) - (Math.abs(px) < w / 2 ? 0.25 : 0.25 + 1.1 * plateStep((Math.abs(px) - w / 2) / 2.2)),
          lithThick = (px) => 0.6 * plateStep((Math.abs(px) - w / 2) / 1.5),
          magma = new T.Mesh(new T.SphereGeometry(1, 20, 12), glow);
        poly(
          plateBand((px) => topC(px) - 0.07, botC, -5, 5, 80),
          0xb08a5a,
        );
        poly(
          plateBand(topC, (px) => topC(px) - 0.07, -5, 5, 80),
          0x5f9a4a,
        );
        poly(
          plateBand(botC, (px) => botC(px) - lithThick(px), -5, 5, 80),
          0x8a4b2c,
        );
        poly(
          plateBand(
            (px) => botC(px) - lithThick(px),
            () => -3.2,
            -5,
            5,
            80,
          ),
          0xd9622f,
        );
        poly(
          plateBand(
            () => 0,
            (px) => Math.min(0, topC(px)),
            -5,
            5,
            80,
          ),
          water,
          0.001,
        );
        magma.scale.set(0.3 + 0.35 * w, 0.2 + 0.5 * t, 0.3);
        magma.position.set(0, botC(0) - 0.25, PLATE_D / 2 + 0.01);
        world.add(magma);
        const v = cone(0, topC(0), 0.45 * plateStep(t / 0.3));
        name(0, "Land", -3.6, 1.4);
        name(1, "Land", 3.6, 1.4);
        name(2, t > 0.3 ? "New sea floor" : "Rift valley", 0, 1.1);
        push(0, [-2.2, 1, 0.3], [-1, 0, 0]);
        push(1, [2.2, 1, 0.3], [1, 0, 0]);
        if (t > 0.3 && !S.calm) sparkle(v[0], v[1] + 0.1);
      },
      // two blocks of ground sliding past, seen from above; strain is what the road and the ground near the fault store
      drawSlide = () => {
        const far = PLATE_PUSH * t,
          deficit = far - plateSlipped(t),
          reach = 1.1,
          shift = (px) => (px === 0 ? 0 : Math.sign(px) * (far / 2 - (deficit / 2) * Math.exp(-Math.abs(px) / reach)));
        let i = 0;
        for (let c = 0; c < cols; c++) {
          const px = -4.5 + (c + 0.5) * (9 / cols),
            near = Math.exp(-Math.abs(px) / reach) * Math.min(1, deficit / PLATE_STRAIN_MAX);
          for (let r = 0; r < rows; r++) {
            dummy.position.set(px, 0, (r - rows / 2 + 0.5) * 0.46 + shift(px) + shake * (Math.random() - 0.5) * 0.12);
            dummy.updateMatrix();
            tiles.setMatrixAt(i, dummy.matrix);
            tint.set((c + r) % 2 ? 0x6f9a4a : 0x5a8a3f).lerp(hot, near * 0.8);
            tiles.setColorAt(i++, tint);
          }
          dummy.position.set(px, 0.13, shift(px));
          dummy.updateMatrix();
          road.setMatrixAt(c, dummy.matrix);
        }
        for (const m of [tiles, road]) m.instanceMatrix.needsUpdate = true;
        tiles.instanceColor.needsUpdate = true;
        name(0, `Strain stored: ${Math.round(Math.min(1, deficit / PLATE_STRAIN_MAX) * 100)}%`, 0, 0.9, 0);
        name(1, "West block", -3.2, 0.9, -3.4);
        name(2, "East block", 3.2, 0.9, 3.4);
        push(0, [-3.2, 0.3, -2.2], [0, 0, -1]);
        push(1, [3.2, 0.3, 2.2], [0, 0, 1]);
      },
      redraw = () => {
        clearWorld();
        tiles.visible = road.visible = mode === 3;
        sparkMesh.visible = mode !== 3;
        [drawSqueeze, drawSubduct, drawRift, drawSlide][mode]();
      },
      say = () => {
        const pace =
          mode === 3
            ? "Real blocks creep only a few centimetres a year; the picture speeds that up a lot."
            : "Real plates move about as fast as a fingernail grows, around 5 cm a year. Millions of years are squeezed into seconds here, and mountains and layers are drawn taller and thicker than true.";
        S.say(
          `${PLATE_MODES[mode].name}. ${quake ? quake + " " : ""}${PLATE_MODES[mode].note} ${pace} A model: real ground is far more complicated.`,
        );
      },
      view = () => {
        const side = mode !== 3;
        camera.position.set(0, side ? 0.5 : 9, side ? 9.8 : 5.5);
        S.orbit.target.set(0, side ? -0.8 : 0, 0);
        S.orbit.update();
      },
      // an earthquake when the story passes a jolt going forwards: a red ring at the place it starts, and a shake
      jolt = (from, to) => {
        const list = mode === 3 ? plateJolts() : PLATE_MODES[mode].quakes;
        if (!list.some((q) => from < q && q <= to)) return;
        quake = "Earthquake! The rock was stuck, then slipped and shook.";
        ring.position.set(...PLATE_MODES[mode].focus, 0.1);
        ring.rotation.x = mode === 3 ? -Math.PI / 2 : 0;
        ring.scale.setScalar(S.calm ? 1.2 : 0.2);
        ring.material.opacity = 1;
        ring.visible = true;
        shake = S.calm ? 0 : 1;
      };
    const timeS = S.slider("Time passing (story of millions of years)", [0, 100, 40, 0.5], "%", (v) => {
      const was = t;
      t = v / 100;
      if (S.calm) {
        quake = "";
        ring.visible = false;
      }
      jolt(was, t);
      redraw();
      say();
    });
    S.buttons([
      [
        "▶ Play",
        (bt) => {
          play = !play;
          bt.textContent = play ? "⏸ Pause" : "▶ Play";
        },
      ],
    ]);
    const btns = S.buttons(
      PLATE_MODES.map((p, i) => [
        p.name,
        () => {
          mode = i;
          quake = "";
          shake = 0;
          ring.visible = false;
          btns.forEach((b, j) => b.setAttribute("aria-pressed", j === i));
          view();
          timeS.set(0);
        },
      ]),
    );
    btns[0].setAttribute("aria-pressed", true);
    view();
    S.frame((dt) => {
      if (play && !S.calm) timeS.set(t >= 1 ? 0 : Math.min(100, t * 100 + dt * 7));
      if (ring.visible && !S.calm) {
        ring.scale.addScalar(dt * 3);
        ring.material.opacity = Math.max(0, 1 - ring.scale.x / 3);
        if (ring.scale.x > 3) ring.visible = false;
      }
      if (shake > 0) {
        shake = Math.max(0, shake - dt * 0.8);
        world.position.set((Math.random() - 0.5) * shake * 0.12, (Math.random() - 0.5) * shake * 0.12, 0);
        if (mode === 3) redraw();
        if (shake === 0) {
          world.position.set(0, 0, 0);
          quake = "";
          say();
        }
      }
      let k = 0;
      for (const p of sparks) {
        if (p.y > -8) {
          p.vy -= dt * 4;
          p.x += p.vx * dt;
          p.y += p.vy * dt;
          if (p.vy < -2) p.y = -9;
        }
        sparkPos.array.set([p.x, p.y, 0.1], k);
        k += 3;
      }
      sparkPos.needsUpdate = true;
    });
  },
};
