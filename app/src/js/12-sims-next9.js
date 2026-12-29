/* 3D scenes, group "next9": rockets, telescopes, moons and planets weighing each other, GPS rings, the solar system's sizes
   and distances, planets cut open and tipped, the great loops of wind, kites, windmills, an ice-corner loop and hot air
   (topics sky.exploring-space, sky.solar-system, weather.wind-and-air). Engine: 12-sim-engine.js. Reuses simMat and friends
   (12-sims-00-shared.js), life4Name and life4Lift (12-sims-life4.js), earthSkin and onEarth (12-sims-seasons.js). */

// a slider for time that also runs by itself unless the child asked for less motion: fn(time, change) gets the time and how
// much it moved since last time (a drag can go backwards)
const n9Clock = (S, name, max, rate, unit, fn, start = 0) => {
  let last = start,
    push = null;
  const slider = S.slider(name, [0, max, start, max / 200], unit, (v) => {
    fn(v, push ?? v - last);
    last = v;
  });
  S.frame((dt) => {
    if (S.calm) return;
    push = dt * (typeof rate === "function" ? rate() : rate);
    slider.set((last + push) % max);
    push = null;
  });
  return slider;
};

// ---- A rocket in stages ------------------------------------------------------------------------------------------------
const N9_EXHAUST = 3.4; // km each second that the burning fuel is thrown out at
const N9_NEEDED = 9.4; // km each second to stay up: 7.8 sideways, and the rest lost to air and steering
const N9_COLOURS = [0xe8663d, 0x4fb0c6, 0xb388eb];
// stage sizes (each a quarter of the one below it) and the speed each adds, from the rocket rule: speed added = exhaust speed
// × ln(weight before burning ÷ weight after); 3 per cent of the take-off weight is the satellite
const n9Stages = (n, fuel) => {
  const w = Array.from({ length: n }, (_, i) => 4 ** (n - 1 - i)),
    mass = w.map((x) => (x / w.reduce((a, b) => a + b)) * 0.97),
    dv = [];
  let above = 0.03;
  for (let i = n - 1; i >= 0; i--) {
    dv[i] = N9_EXHAUST * Math.log((mass[i] + above) / (mass[i] * (1 - fuel) + above));
    above += mass[i];
  }
  return { mass, dv, total: dv.reduce((a, b) => a + b) };
};
// a stack of up to three stages with a nose; set(mass, fuel) fits it to the plan and gives the middle height of each stage
const n9Stack = (T) => {
  const g = new T.Group(),
    unit = new T.CylinderGeometry(1, 1, 1, 16),
    segs = N9_COLOURS.map((c) => {
      const body = new T.Mesh(unit, simMat(T, c, 0.5, { transparent: true, opacity: 0.55 })),
        tank = new T.Mesh(unit, new T.MeshBasicMaterial({ color: 0xffb347 }));
      g.add(body, tank);
      return { body, tank };
    }),
    nose = new T.Mesh(new T.ConeGeometry(0.3, 0.45, 16), simMat(T, 0xf2f2f2, 0.4));
  g.add(nose);
  return {
    g,
    segs,
    nose,
    set(mass, fuel) {
      let y = 0;
      const mids = mass.map((m, i) => {
        const h = 0.7 + (2.2 * m) / 0.97,
          { body, tank } = segs[i];
        body.scale.set(0.3, h, 0.3);
        body.position.y = y + h / 2;
        tank.scale.set(0.25, h * fuel, 0.25);
        tank.position.y = y + (h * fuel) / 2;
        y += h;
        return y - h / 2;
      });
      segs.forEach((s, i) => (s.body.visible = s.tank.visible = i < mass.length));
      nose.position.y = y + 0.225;
      return { mids, top: y + 0.45 };
    },
  };
};
SIMS["rocket-stages"] = {
  title: "A rocket in stages",
  run(S) {
    const { T, scene, camera } = S,
      C = new T.Vector3(1, -17.8, 0),
      R = 16,
      ORBIT = 3.2,
      PHI0 = -0.125,
      SPAN = 0.47,
      at = (phi, h) => new T.Vector3(Math.sin(phi), Math.cos(phi), 0).multiplyScalar(R + h).add(C),
      earth = simAt(new T.Mesh(new T.SphereGeometry(R, 64, 32), simMat(T, 0x2f6fb5, 0.9)), C.x, C.y, 0),
      air = simAt(
        new T.Mesh(
          new T.SphereGeometry(R + 0.4, 64, 32),
          new T.MeshBasicMaterial({ color: 0x6fb8ff, transparent: true, opacity: 0.22, depthWrite: false }),
        ),
        C.x,
        C.y,
        0,
      ),
      big = n9Stack(T),
      small = n9Stack(T),
      barMat = new T.MeshBasicMaterial({ color: 0xf2c94c }),
      bar = new T.Mesh(new T.BoxGeometry(0.8, 1, 0.8), barMat),
      line = new T.Mesh(new T.BoxGeometry(1.2, 0.06, 0.1), new T.MeshBasicMaterial({ color: 0xffffff })),
      trail = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffffff })),
      dropped = [0, 1].map((i) =>
        simAt(new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 0.35, 10), simMat(T, N9_COLOURS[i], 0.5)), 0, -99, 0),
      ),
      tags = {
        stage: [1, 2, 3].map((n) => life4Name(S, `Stage ${n} fuel`, [0, 0, 0.5])),
        sat: life4Name(S, "Satellite", [0, 0, 0.5]),
        top: life4Name(S, "Top speed", [0, 0, 0]),
        need: life4Name(S, "Needed", [0, 0, 0]),
        speed: life4Name(S, "", [0, 0, 0]),
        empty: [0, 1].map(() => life4Name(S, "Empty stage", [0, -99, 0])),
        end: life4Name(S, "", [0, 0, 0]),
        sketch: life4Name(S, "A sketch, not to scale", [3.5, -3.6, 0]),
      },
      bottom = -3.15,
      barBase = -2.1;
    let count = 3,
      fuel = 0.88,
      fly = 0.6,
      plan = n9Stages(count, fuel);
    S.sun.position.set(-4, 8, 8);
    big.g.position.set(-5.8, bottom, 0);
    big.g.scale.setScalar(1.1);
    bar.position.set(-2.6, barBase, 0);
    line.position.set(-2.6, barBase + N9_NEEDED * 0.38, 0);
    small.g.scale.setScalar(0.45);
    scene.add(earth, air, big.g, small.g, bar, line, trail, ...dropped);
    camera.position.set(0.5, 0.2, 13);
    S.orbit.target.set(0.5, 0.2, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
    S.orbit.enablePan = false;
    life4Lift(S);
    const route = (s, reaches) =>
      reaches
        ? [PHI0 + SPAN * s, ORBIT * simEase(s, 0, 0.5)]
        : [
            PHI0 + SPAN * 0.9 * Math.min(1, plan.total / N9_NEEDED) * s,
            ORBIT * 1.1 * Math.min(1, plan.total / N9_NEEDED) * Math.sin(Math.PI * s),
          ];
    const draw = () => {
      plan = n9Stages(count, fuel);
      const reaches = plan.total >= N9_NEEDED,
        { mids, top } = big.set(plan.mass, fuel),
        pts = Array.from({ length: 61 }, (_, i) => at(...route(i / 60, reaches)));
      small.set(plan.mass, fuel);
      trail.geometry.setFromPoints(pts);
      bar.scale.y = plan.total * 0.38;
      bar.position.y = barBase + bar.scale.y / 2;
      barMat.color.set(reaches ? 0x6fd36f : 0xf2c94c);
      tags.stage.forEach((t, i) => {
        t.visible = i < count;
        if (i < count) t.position.set(-5.8, bottom + mids[i] * 1.1, 0.5);
      });
      tags.sat.position.set(-5.8, bottom + top * 1.1 + 0.5, 0.5);
      tags.top.position.set(-2.6, barBase + bar.scale.y + 0.6, 0.6);
      tags.need.position.set(-0.6, barBase + N9_NEEDED * 0.38, 0);
      // the flying rocket on its path, turned along the way it is going, and the empty stages falling away
      const here = at(...route(fly, reaches)),
        ahead = at(...route(Math.min(1, fly + 0.02), reaches)).sub(at(...route(Math.max(0, fly - 0.02), reaches)));
      small.g.position.copy(here);
      small.g.rotation.z = Math.atan2(ahead.y, ahead.x) - Math.PI / 2;
      let burnt = 0;
      plan.dv.forEach((d, i) => {
        burnt += d;
        const gone = i < count - 1 && fly > burnt / plan.total;
        small.segs[i].body.visible = small.segs[i].tank.visible = !gone && i < count;
        if (i < 2) {
          const since = fly - burnt / plan.total,
            from = at(...route(burnt / plan.total, reaches)),
            down = from
              .clone()
              .sub(C)
              .normalize()
              .multiplyScalar(-since * since * 18);
          dropped[i].visible = tags.empty[i].visible = gone && i < count - 1;
          dropped[i].position
            .copy(from)
            .add(down)
            .add(new T.Vector3(since * 4, 0, 0));
          dropped[i].position.z = 0.1;
          tags.empty[i].position.copy(dropped[i].position).add(new T.Vector3(0, 0.9, 0));
          if (dropped[i].position.distanceTo(C) < R) dropped[i].visible = tags.empty[i].visible = false;
        }
      });
      tags.speed.userData.set(`${(plan.total * fly).toFixed(1)} km/s`);
      tags.speed.position.copy(here).add(new T.Vector3(0, 1.4, 0.3));
      tags.end.userData.set(reaches ? "In orbit" : "Falls back");
      tags.end.position.copy(at(...route(0.88, reaches))).add(new T.Vector3(0, reaches ? 1.0 : 1.4, 0));
      S.say(
        `${count} stage${count > 1 ? "s reach" : " reaches"} ${plan.total.toFixed(1)} km/s. ` +
          (reaches
            ? "That is enough to stay up. Empty stages drop off, so the rest gets lighter."
            : "Not enough: it falls back. More fuel or more stages adds speed."),
      );
    };
    S.slider("Fuel in each stage", [0.6, 0.95, 0.88, 0.01], "", (v) => ((fuel = v), draw()));
    S.buttons([1, 2, 3].map((n) => [`${n} stage${n > 1 ? "s" : ""}`, () => ((count = n), draw())]));
    n9Clock(S, "Flight", 1, 0.08, "", (v) => ((fly = v), draw()), 0.6);
  },
};

// ---- A telescope: wide mirrors gather light and see fine detail ----------------------------------------------------------
SIMS["telescope-width"] = {
  title: "A wide mirror sees more",
  run(S) {
    const { T, scene, camera } = S,
      profile = Array.from({ length: 13 }, (_, i) => new T.Vector2(i / 12, (i / 12) ** 2 * 0.38)),
      dish = new T.Mesh(
        new T.LatheGeometry(profile, 40),
        simMat(T, 0xc9d2de, 0.25, { metalness: 0.6, side: T.DoubleSide }),
      ),
      cover = new T.Mesh(new T.CircleGeometry(1, 24, 0, Math.PI), simMat(T, 0xd1603d, 0.8, { side: T.DoubleSide })),
      rays = Array.from({ length: 16 }, () => {
        const l = new T.Mesh(new T.BoxGeometry(0.05, 3.15, 0.05), new T.MeshBasicMaterial({ color: 0xfff1a8 }));
        scene.add(l);
        return l;
      }),
      stars = [-0.2, 0.2].map((x) =>
        simAt(
          new T.Mesh(new T.SphereGeometry(0.14, 12, 8), new T.MeshBasicMaterial({ color: 0xfff1a8 })),
          -3.4 + x,
          3.3,
          0,
        ),
      ),
      view = simSheet(T, 4.2, 3.2, 128),
      names = {
        stars: life4Name(S, "Two stars", [-3.4, 3.95, 0]),
        mirror: life4Name(S, "Mirror", [-3.4, -1.5, 0.6]),
        cover: life4Name(S, "Cover", [-3.4, 0, 0.8]),
        view: life4Name(S, "What you see", [3.3, 2.6, 0]),
        light: life4Name(S, "Starlight", [-0.4, 2.2, 0]),
      };
    let width = 2.2,
      halfCovered = false,
      radio = false;
    dish.position.set(-3.4, -0.6, 0);
    cover.rotation.x = -Math.PI / 2;
    view.mesh.position.set(3.3, 0.8, 0);
    S.ambient.intensity = 1.4;
    scene.add(dish, cover, ...stars, view.mesh);
    camera.position.set(0, 0.8, 13);
    S.orbit.target.set(0, 0.8, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const draw = () => {
      const blur = Math.min(46, (12 / width) * (radio ? 4 : 1)),
        light = width * width * (halfCovered ? 0.5 : 1),
        peak = Math.min(1, 0.12 * light),
        { g, W, H } = view,
        r = width * 0.8,
        n = 4 + Math.round(width * 3.4);
      g.fillStyle = "#050814";
      g.fillRect(0, 0, W, H);
      for (const dx of [-14, 14]) {
        const glow = g.createRadialGradient(W / 2 + dx, H / 2, 0, W / 2 + dx, H / 2, blur * 2.2);
        glow.addColorStop(0, `rgba(255,244,190,${peak})`);
        glow.addColorStop(1, "rgba(255,244,190,0)");
        g.fillStyle = glow;
        g.fillRect(0, 0, W, H);
      }
      view.done();
      dish.scale.set(r, 1, r);
      cover.scale.set(r, r, 1);
      cover.position.set(-3.4, -0.6 + 0.38 + 0.06, 0);
      cover.visible = halfCovered;
      names.cover.visible = halfCovered;
      names.cover.position.set(-3.4 + r * 0.55, 1.0, 0.8);
      rays.forEach((ray, i) => {
        const x = -3.4 + ((i / (n - 1)) * 2 - 1) * r * 0.9;
        ray.visible = i < n && !(halfCovered && x > -3.4);
        ray.position.set(x, 1.425, 0);
      });
      S.say(
        radio
          ? "Radio waves are far longer, so even a wide dish blurs the stars. GMRT near Pune joins 30 dishes spread over 25 km."
          : `${width < 1.1 ? "A narrow mirror gathers little light and the stars blur together." : "A wide mirror gathers more light and shows the two stars apart."}${halfCovered ? " Half covered: the same picture, only dimmer." : ""}`,
      );
    };
    S.slider("Mirror width", [0.5, 3, 2.2, 0.05], "", (v) => ((width = v), draw()));
    S.toggle("Cover half", false, (on) => ((halfCovered = on), draw()));
    S.toggle("Radio waves", false, (on) => ((radio = on), draw()));
  },
};

// ---- A moon's lap weighs its planet -----------------------------------------------------------------------------------
const N9_MOON_DAYS = 27.3; // our Moon's lap, at its real distance round the Earth's weight
SIMS["moon-weighs-planet"] = {
  title: "A moon's lap weighs its planet",
  run(S) {
    const { T, scene, camera } = S,
      planet = new T.Mesh(new T.SphereGeometry(1, 32, 20), simMat(T, 0x3f7fe0, 0.8)),
      moon = new T.Mesh(new T.SphereGeometry(0.22, 20, 14), simMat(T, 0xe8e8e8, 0.9)),
      ring = new T.LineLoop(
        new T.BufferGeometry().setFromPoints(
          Array.from(
            { length: 96 },
            (_, i) => new T.Vector3(Math.cos((i / 96) * 6.2832), 0, Math.sin((i / 96) * 6.2832)),
          ),
        ),
        new T.LineBasicMaterial({ color: 0x8aa0d0, transparent: true, opacity: 0.6 }),
      ),
      flag = simAt(
        new T.Mesh(new T.ConeGeometry(0.12, 0.4, 8), new T.MeshBasicMaterial({ color: 0xf2c94c })),
        0,
        0.2,
        0,
      ),
      pull = simArrow(S, 0xf2c94c, 0.06),
      names = {
        planet: life4Name(S, "Planet", [0, 0, 0]),
        moon: life4Name(S, "Moon", [0, 0, 0]),
        pull: life4Name(S, "Pull", [0, 0, 0]),
        lap: life4Name(S, "", [0, 0, 0]),
        flag: life4Name(S, "Start", [0, 0, 0]),
      };
    let weight = 1,
      far = 1,
      day = 0;
    S.sun.position.set(-5, 8, 6);
    scene.add(planet, moon, ring, flag);
    camera.position.set(0, 6.5, 9.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    const draw = () => {
      const lap = N9_MOON_DAYS * Math.sqrt(far ** 3 / weight),
        radius = 2.9 * far,
        a = (day / lap) * 2 * Math.PI,
        spot = new T.Vector3(Math.cos(a) * radius, 0, Math.sin(a) * radius),
        size = 0.55 + 0.3 * Math.cbrt(weight);
      planet.scale.setScalar(size);
      ring.scale.setScalar(radius);
      flag.position.set(radius, 0.2, 0);
      moon.position.copy(spot);
      const dir = spot.clone().negate().normalize(),
        len = Math.min(2, (1.4 * weight) / (far * far));
      pull.set(spot.x + dir.x * 0.3, 0, spot.z + dir.z * 0.3, dir.x * len, 0, dir.z * len);
      names.planet.position.set(0, size + 0.7, 0);
      names.moon.position.set(spot.x, 0.7, spot.z);
      names.pull.position.set(spot.x + dir.x * (0.3 + len / 2), -0.5, spot.z + dir.z * (0.3 + len / 2) + 0.7);
      names.flag.position.set(radius + 0.5, 0.9, 0);
      names.lap.position.set(0, -size - 0.6, 0);
      names.lap.userData.set(`One lap: ${Math.round(lap)} days`);
      S.say(
        `${weight > 1.2 ? "A heavier planet pulls harder, so the Moon goes round faster." : weight < 0.8 ? "A lighter planet pulls less, so the Moon goes round slower." : "Like our Earth and Moon."} Time one lap and you can weigh the planet.`,
      );
    };
    S.slider("Planet weight", [0.5, 5, 1, 0.1], "×", (v) => ((weight = v), draw()));
    S.slider("Moon distance", [0.5, 1.5, 1, 0.05], "×", (v) => ((far = v), draw()));
    n9Clock(S, "Day", 60, 4.5, "", (v) => ((day = v), draw()), 8);
  },
};

// ---- Far from the Sun means a long year -------------------------------------------------------------------------------
const N9_RACERS = [
  ["Mars", 1.52],
  ["Jupiter", 5.2],
  ["Neptune", 30],
];
SIMS["far-is-slow"] = {
  title: "Far from the Sun, a long year",
  run(S) {
    const { T, scene, camera } = S,
      sun = new T.Mesh(new T.SphereGeometry(0.5, 24, 16), new T.MeshBasicMaterial({ color: 0xffc83d })),
      ball = (color, r) => new T.Mesh(new T.SphereGeometry(r, 20, 14), simMat(T, color, 0.8)),
      earth = ball(0x3f7fe0, 0.2),
      other = ball(0xd9a77a, 0.3),
      ringOf = (r, color) => {
        const l = new T.LineLoop(
          new T.BufferGeometry().setFromPoints(
            Array.from(
              { length: 96 },
              (_, i) => new T.Vector3(Math.cos((i / 96) * 6.2832), 0, Math.sin((i / 96) * 6.2832)),
            ),
          ),
          new T.LineBasicMaterial({ color, transparent: true, opacity: 0.6 }),
        );
        scene.add(l);
        return l;
      },
      earthRing = ringOf(1.7, 0x6fa8ff),
      otherRing = ringOf(1, 0xe8b678),
      names = {
        sun: life4Name(S, "Sun", [0, 0.9, 0]),
        earth: life4Name(S, "", [0, 0, 0]),
        other: life4Name(S, "", [0, 0, 0]),
        squeeze: life4Name(S, "Distances squeezed", [-5, 0, 3.5]),
      };
    let dist = 5.2,
      years = 0;
    S.sun.intensity = 0;
    S.ambient.intensity = 1.3;
    scene.add(sun, earth, other);
    earthRing.scale.setScalar(1.7);
    camera.position.set(0, 9.5, 9);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const draw = () => {
      const year = dist ** 1.5,
        radius = 1.7 * dist ** 0.3,
        ea = years * 2 * Math.PI,
        oa = (years / year) * 2 * Math.PI;
      other.scale.setScalar(0.6 + 0.4 * Math.min(1, dist / 5));
      otherRing.scale.setScalar(radius);
      earth.position.set(Math.cos(ea) * 1.7, 0, Math.sin(ea) * 1.7);
      other.position.set(Math.cos(oa) * radius, 0, Math.sin(oa) * radius);
      names.earth.userData.set(`Earth ${years.toFixed(1)} laps`);
      names.other.userData.set(`Planet ${(years / year).toFixed(1)} laps`);
      names.earth.position
        .copy(earth.position)
        .addScaledVector(earth.position.clone().normalize(), 1.0)
        .add(new T.Vector3(0, 0.3, 0));
      names.other.position
        .copy(other.position)
        .addScaledVector(other.position.clone().normalize(), 1.2)
        .add(new T.Vector3(0, 0.3, 0));
      S.say(
        `That year is ${year < 10 ? year.toFixed(1) : Math.round(year)} Earth years long. Farther planets have a longer road and are pulled less, so they go slower.`,
      );
    };
    const slider = S.slider("Distance from Sun", [0.4, 30, 5.2, 0.1], "×", (v) => ((dist = v), draw()));
    S.buttons(N9_RACERS.map(([name, d]) => [name, () => slider.set(d)]));
    n9Clock(S, "Years", 12, 0.7, "", (v) => ((years = v), draw()), 1);
  },
};

// ---- Three rings find you (GPS and NavIC) -----------------------------------------------------------------------------
// where each satellite is above the ground [north, east], and the colour of its ring
const N9_SATS = [
  [32, 62, 0xff7b54],
  [28, 104, 0x5bd1d7],
  [-2, 80, 0xb388eb],
  [18, 42, 0xf2c94c],
];
SIMS["three-rings-gps"] = {
  title: "Three rings find you",
  run(S) {
    const { T, scene, camera } = S,
      R = 3,
      globe = new T.Mesh(new T.SphereGeometry(R, 64, 48), simMat(T, 0xffffff, 1, { map: earthSkin(T) })),
      phone = new T.Mesh(new T.SphereGeometry(0.1, 14, 10), new T.MeshBasicMaterial({ color: 0xffffff })),
      sats = N9_SATS.map(([lat, lon, color]) => {
        const body = new T.Mesh(new T.SphereGeometry(0.2, 4, 2), new T.MeshBasicMaterial({ color })),
          ring = new T.LineLoop(
            new T.BufferGeometry().setFromPoints(Array.from({ length: 160 }, () => new T.Vector3())),
            new T.LineBasicMaterial({ color }),
          ),
          beam = new T.Mesh(new T.CylinderGeometry(0.018, 0.018, 1, 6), new T.MeshBasicMaterial({ color })),
          dir = onEarth(T, lat, lon, 1);
        body.position.copy(dir).multiplyScalar(R * 1.55);
        scene.add(body, ring, beam);
        return { body, ring, beam, dir, on: true, color };
      }),
      tags = sats.map((s, i) => life4Name(S, `Sat ${i + 1}`, [0, 0, 0])),
      ringTags = sats.map((s, i) => life4Name(S, `Ring ${i + 1}`, [0, 0, 0])),
      youTag = life4Name(S, "You", [0, 0, 0]),
      up = new T.Vector3(),
      view = new T.Vector3(),
      a = new T.Vector3(),
      b = new T.Vector3();
    let lat = 21,
      lon = 79;
    S.sun.position.set(6, 6, 10);
    S.ambient.intensity = 1.1;
    scene.add(globe, phone);
    camera.position.copy(onEarth(T, 22, 78, 11.5));
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const draw = () => {
      const you = onEarth(T, lat, lon, R * 1.012);
      phone.position.copy(you);
      let count = 0;
      for (const s of sats) {
        const angle = Math.acos(simClamp(s.dir.dot(you.clone().normalize()), -1, 1));
        // the ring: every place that is the same distance from this satellite as you are
        a.crossVectors(s.dir, Math.abs(s.dir.y) > 0.9 ? new T.Vector3(1, 0, 0) : new T.Vector3(0, 1, 0)).normalize();
        b.crossVectors(s.dir, a);
        const pos = s.ring.geometry.attributes.position;
        for (let i = 0; i < 160; i++) {
          const t = (i / 160) * 2 * Math.PI;
          pos.setXYZ(
            i,
            ...a
              .clone()
              .multiplyScalar(Math.cos(t))
              .addScaledVector(b, Math.sin(t))
              .multiplyScalar(Math.sin(angle))
              .addScaledVector(s.dir, Math.cos(angle))
              .multiplyScalar(R * 1.012)
              .toArray(),
          );
        }
        pos.needsUpdate = true;
        s.ring.visible = s.beam.visible = s.on;
        simLay(T, s.beam, s.body.position, you);
        count += s.on ? 1 : 0;
      }
      S.say(
        [
          "Switch a satellite on. It draws a ring of places that are the same distance from it.",
          "One ring: you could be anywhere on it.",
          "Two rings cross in two places. Your phone is at one of them.",
          "Three rings meet in one spot: that is you. India's NavIC and GPS both work like this.",
          "The fourth satellite lets the phone fix its clock too. Satellites are drawn close, not to scale.",
        ][count],
      );
    };
    S.slider("North or south", [8, 35, 21, 0.5], "°", (v) => ((lat = v), draw()));
    S.slider("East or west", [68, 97, 79, 0.5], "°", (v) => ((lon = v), draw()));
    sats.forEach((s, i) => S.toggle(`Sat ${i + 1}`, i < 3, (on) => ((s.on = on), draw())));
    // names stay with their satellite and ring, and the ones on the far side of the Earth are hidden
    S.frame(() => {
      view.copy(camera.position).normalize();
      up.set(0, 1, 0).applyQuaternion(camera.quaternion);
      const near = (p) => p.clone().normalize().dot(view) > 0.2;
      youTag.position.copy(phone.position).addScaledVector(up, 0.55);
      youTag.visible = near(phone.position);
      sats.forEach((s, i) => {
        tags[i].visible = s.on;
        tags[i].position.copy(s.body.position).addScaledVector(up, 0.55);
        const pos = s.ring.geometry.attributes.position;
        let best = -9,
          at = 0;
        for (let k = 0; k < 160; k += 4) {
          a.fromBufferAttribute(pos, k);
          const score = a.distanceTo(phone.position);
          if (near(a) && score > best) (best = score), (at = k);
        }
        ringTags[i].visible = s.on && best > -9;
        a.fromBufferAttribute(pos, at);
        ringTags[i].position.copy(a).addScaledVector(up, -0.45);
      });
    });
  },
};

// ---- Size or distance: a picture cannot have both true ---------------------------------------------------------------
// each planet: name, how many Earths wide it is across, how far from the Sun in Earth distances, colour
const N9_WORLDS = [
  ["Mercury", 0.38, 0.387, 0xa8a29a],
  ["Venus", 0.95, 0.723, 0xe3c07a],
  ["Earth", 1, 1, 0x3f7fe0],
  ["Mars", 0.53, 1.524, 0xd1603d],
  ["Jupiter", 11.2, 5.203, 0xd9a77a],
  ["Saturn", 9.45, 9.537, 0xe8d29a],
  ["Uranus", 4, 19.19, 0x8fd6d9],
  ["Neptune", 3.88, 30.07, 0x4a6fe0],
];
SIMS["size-or-distance"] = {
  title: "True sizes or true distances",
  run(S) {
    const { T, scene, camera } = S,
      sun = new T.Mesh(new T.SphereGeometry(1, 48, 32), new T.MeshBasicMaterial({ color: 0xffc83d })),
      globes = N9_WORLDS.map(([, , , color]) => {
        const g = new T.Mesh(new T.SphereGeometry(1, 28, 18), new T.MeshBasicMaterial({ color }));
        scene.add(g);
        return g;
      }),
      leaders = N9_WORLDS.map(() => {
        const l = new T.Mesh(new T.BoxGeometry(0.025, 1, 0.025), new T.MeshBasicMaterial({ color: 0xaab4d0 }));
        scene.add(l);
        return l;
      }),
      names = N9_WORLDS.map(([name]) => life4Name(S, name, [0, 0, 0])),
      sunName = life4Name(S, "Sun", [0, 0, 0]),
      note = life4Name(S, "", [0, 0, 0]);
    let sizes = true,
      count = 8;
    S.sun.intensity = 0;
    S.ambient.intensity = 1;
    scene.add(sun);
    camera.position.set(0, 0, 13);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const draw = () => {
      const k = 0.1, // in true sizes, a world's radius in the picture is half its width in Earths × k × 2
        placed = [];
      let x = -2.4;
      placed.push([sizes ? -5 : -6.5, sizes ? 2.2 : -0.9]);
      sun.position.set(sizes ? -14 : -6.5, 0, 0);
      sun.scale.setScalar(sizes ? 109 * k : 0.3);
      N9_WORLDS.forEach(([, wide, away], i) => {
        const on = i < count,
          r = sizes ? wide * k : 0.12;
        let px;
        if (sizes) {
          x += i ? N9_WORLDS[i - 1][1] * k + r + 0.3 : 0;
          px = x;
        } else px = -6.5 + (away / N9_WORLDS[count - 1][2]) * 13;
        // a name goes above its planet, or below it; when one is in the way it moves along to a free place on a slanted line
        const slots = [0, 1, 2, 3, 4].flatMap((n) => [
            [n * 1.1, 0.9 + r + n * 0.7],
            [n * 1.1, -0.9 - r - n * 0.7],
          ]),
          [dx, dy] = slots.find(
            ([sx, sy]) => !placed.some(([lx, ly]) => Math.abs(lx - px - sx) < 2.6 && Math.abs(ly - sy) < 0.7),
          ),
          at = new T.Vector3(px + dx, dy, 0.2);
        if (on) placed.push([at.x, at.y]);
        globes[i].visible = leaders[i].visible = names[i].visible = on;
        globes[i].position.set(px, 0, 0);
        globes[i].scale.setScalar(r);
        simLay(
          T,
          leaders[i],
          new T.Vector3(px, r, 0),
          at
            .clone()
            .setY(at.y - 0.35)
            .setZ(0),
        );
        names[i].position.copy(at);
      });
      sunName.position.set(sizes ? -5 : -6.5, sizes ? 2.2 : -0.9, 0.2);
      sunName.userData.set(sizes ? "Sun, 109 Earths wide" : "Sun");
      note.position.set(0, -2.2, 0.2);
      note.userData.set(sizes ? "Distances squashed" : "Dots far too big");
      S.say(
        sizes
          ? "Sizes are true. Distances are squashed: really each planet is far, far away. Earth is a speck beside Jupiter."
          : "Distances are true. The dots are far too big: real planets would be too small to see. Light takes 8 minutes from the Sun to Earth.",
      );
    };
    S.slider("Planets shown", [3, 8, 8, 1], "", (v) => ((count = v), draw()));
    S.buttons([
      ["True sizes", () => ((sizes = true), draw())],
      ["True distances", () => ((sizes = false), draw())],
    ]);
  },
};

// ---- Planets cut open ---------------------------------------------------------------------------------------------------
// layers from the outside in: name, how far in it goes (share of the planet's radius), colour
const N9_INSIDES = [
  {
    name: "Earth",
    wide: "1 Earth",
    says: "Earth is rocky and heavy for its size: 5.5 times water. A thin crust, thick hot rock, a liquid and a solid iron core.",
    layers: [
      ["Crust", 0.95, 0x6b8e4e],
      ["Hot rock", 0.55, 0xd9692e],
      ["Liquid iron", 0.19, 0xf2a33a],
      ["Solid iron", 0, 0xfff0a0],
    ],
  },
  {
    name: "Mars",
    wide: "half an Earth",
    says: "Mars is rocky too, but lighter than Earth: 3.9 times water. It has a small iron core and a thick crust.",
    layers: [
      ["Crust", 0.9, 0xb5502f],
      ["Hot rock", 0.5, 0xd9692e],
      ["Iron core", 0, 0xf2c94c],
    ],
  },
  {
    name: "Jupiter",
    wide: "11 Earths",
    says: "Jupiter is a giant: gas and liquid hydrogen, only 1.3 times water. There is no ground; it thickens slowly with depth.",
    layers: [
      ["Gas and cloud", 0.9, 0xd9a77a],
      ["Liquid hydrogen", 0.5, 0xb07a4e],
      ["Metal-like liquid", 0.2, 0x8d5a3a],
      ["Core, maybe", 0, 0xf2e6c8],
    ],
  },
  {
    name: "Saturn",
    wide: "9 Earths",
    says: "Saturn is so light, 0.7 times water, that a bath big enough would float it. It is mostly hydrogen, with no ground.",
    layers: [
      ["Gas and cloud", 0.88, 0xe8d29a],
      ["Liquid hydrogen", 0.5, 0xc9a96a],
      ["Metal-like liquid", 0.22, 0xa07f4a],
      ["Core, maybe", 0, 0xf2e6c8],
    ],
  },
];
SIMS["cut-open-planets"] = {
  title: "Rocky and giant planets, cut open",
  run(S) {
    const { T, scene, camera } = S,
      R = 2.3,
      cut = [new T.Plane(), new T.Plane()],
      group = new T.Group(),
      face = [0, 1].map(() => new T.Group()),
      leaders = Array.from({ length: 4 }, () => {
        const l = new T.Mesh(new T.BoxGeometry(0.025, 1, 0.025), new T.MeshBasicMaterial({ color: 0xaab4d0 }));
        scene.add(l);
        return l;
      }),
      names = Array.from({ length: 4 }, () => life4Name(S, "", [0, 0, 0])),
      title = life4Name(S, "", [0, R + 0.7, 0]);
    let pick = 0,
      open = 70;
    S.gl.localClippingEnabled = true;
    S.sun.position.set(4, 6, 8);
    scene.add(group, ...face);
    camera.position.set(4.5, 3.2, 10);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    // everything inside the wedge in front is cut away: a piece is cut only where it is on the cut side of both planes
    const clipped = (color) =>
      simMat(T, color, 0.8, { clippingPlanes: cut, clipIntersection: true, side: T.FrontSide });
    const build = () => {
      for (const g of [group, ...face])
        for (const o of g.children.splice(0)) o.geometry.dispose(), o.material.dispose();
      const { layers } = N9_INSIDES[pick];
      layers.forEach(([, , color], i) => {
        const outer = i ? layers[i - 1][1] : 1,
          inner = layers[i][1];
        group.add(new T.Mesh(new T.SphereGeometry(outer * R, 48, 32), clipped(color)));
        face.forEach((f) =>
          f.add(
            new T.Mesh(
              new T.RingGeometry(inner * R, outer * R, 48, 1, -Math.PI / 2, Math.PI),
              simMat(T, color, 0.9, { side: T.DoubleSide }),
            ),
          ),
        );
      });
      title.userData.set(`${N9_INSIDES[pick].name}: ${N9_INSIDES[pick].wide} wide`);
      names.forEach((n, i) => n.userData.set(layers[i]?.[0] ?? ""));
    };
    const draw = () => {
      const half = (open / 2) * (Math.PI / 180),
        t = Math.tan(half),
        { layers } = N9_INSIDES[pick];
      cut[0].normal.set(1, 0, -t);
      cut[1].normal.set(-1, 0, -t);
      face[0].rotation.y = half - Math.PI / 2;
      face[1].rotation.y = -half - Math.PI / 2;
      face.forEach((f) => (f.visible = open > 3));
      layers.forEach(([, inner], i) => {
        const outer = i ? layers[i - 1][1] : 1,
          mid = ((inner + outer) / 2) * R,
          at = new T.Vector3(Math.sin(half) * mid, 0, Math.cos(half) * mid),
          y = 1.55 - i * 1.05;
        names[i].visible = leaders[i].visible = open > 12;
        names[i].position.set(R + 1.5, y, 0.6);
        const from = at.clone(),
          to = new T.Vector3(R + 0.55, y, 0.6);
        simLay(T, leaders[i], from, to);
      });
      for (let i = layers.length; i < 4; i++) names[i].visible = leaders[i].visible = false;
      S.say(`${N9_INSIDES[pick].says} Gas giants have no sharp edges. All drawn the same size.`);
    };
    S.slider("Cut open", [0, 100, 70, 1], "°", (v) => ((open = v), draw()));
    S.buttons(
      N9_INSIDES.map(({ name }, i) => [
        name,
        () => {
          pick = i;
          build();
          draw();
        },
      ]),
    );
    build();
    draw();
  },
};

// ---- Tipped planets ----------------------------------------------------------------------------------------------------
// name, how far its spin axis leans from straight up (degrees), how long one spin takes (hours), colour and what to say
const N9_TIPS = [
  { name: "Earth", tilt: 23.4, hours: 24, color: 0x3f7fe0, says: "Earth leans 23°. That lean gives us our seasons." },
  {
    name: "Mars",
    tilt: 25.2,
    hours: 24.6,
    color: 0xd1603d,
    says: "Mars leans 25° and spins like Earth, so it has seasons too.",
  },
  {
    name: "Jupiter",
    tilt: 3.1,
    hours: 9.9,
    color: 0xd9a77a,
    says: "Jupiter stands almost upright and spins in 10 hours. It has no real seasons.",
  },
  {
    name: "Venus",
    tilt: 177.4,
    hours: 5832,
    color: 0xe3c07a,
    says: "Venus is upside down, so it spins backwards, very slowly: one day lasts 243 Earth days, longer than its year.",
  },
  {
    name: "Uranus",
    tilt: 97.8,
    hours: 17.2,
    color: 0x8fd6d9,
    says: "Uranus is tipped on its side and rolls round the Sun. Each pole gets 42 years of sunlight, then 42 of dark.",
  },
];
SIMS["tipped-planets"] = {
  title: "Planets that lean and spin",
  run(S) {
    const { T, scene, camera } = S,
      R = 1.3,
      tilt = new T.Group(),
      ball = new T.Mesh(new T.SphereGeometry(R, 48, 32), simMat(T, 0xffffff, 0.9)),
      axis = simRod(T, [0, -R * 1.35, 0], [0, R * 1.35, 0], 0.035, new T.MeshBasicMaterial({ color: 0xf2c94c })),
      pole = new T.Mesh(new T.ConeGeometry(0.14, 0.4, 12), new T.MeshBasicMaterial({ color: 0xf2c94c })),
      spot = new T.Mesh(new T.SphereGeometry(0.15, 12, 8), new T.MeshBasicMaterial({ color: 0xffffff })),
      straight = simRod(T, [0, -R * 1.35, 0], [0, R * 1.35, 0], 0.012, new T.MeshBasicMaterial({ color: 0x9aa7c7 })),
      light = simArrow(S, 0xfff1a8, 0.07),
      world = new T.Vector3(),
      names = {
        planet: life4Name(S, "", [-3.3, 2.4, 0]),
        pole: life4Name(S, "North pole", [0, 0, 0]),
        up: life4Name(S, "Straight up", [0, 0, 0]),
        axis: life4Name(S, "Spin line", [0, 0, 0]),
        spot: life4Name(S, "Spot", [0, 0, 0]),
        sun: life4Name(S, "Sunlight", [-5.2, 0.8, 0]),
      };
    let pick = 0,
      turn = 0.1;
    S.sun.position.set(-8, 1, 5);
    S.ambient.intensity = 0.55;
    scene.add(tilt, straight, light.g);
    tilt.add(ball, axis, pole);
    ball.add(spot);
    spot.position.set(0, 0, R);
    pole.position.set(0, R * 1.35 + 0.2, 0);
    light.set(-6.4, 0, 0, 2.2, 0, 0);
    camera.position.set(0, 1.2, 10.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    const draw = () => {
      const w = N9_TIPS[pick];
      ball.material.map = pick === 0 ? (ball.userData.earth ||= earthSkin(T)) : null;
      ball.material.color.set(pick === 0 ? 0xffffff : w.color);
      ball.material.needsUpdate = true;
      tilt.rotation.z = -w.tilt * DEG;
      ball.rotation.y = turn * 2 * Math.PI;
      const out = new T.Vector3(-Math.sin(w.tilt * DEG), Math.cos(w.tilt * DEG), 0);
      names.pole.position.copy(out).multiplyScalar(R * 1.35 + 0.9);
      names.axis.position.copy(out).multiplyScalar(-(R * 1.35 + 0.6));
      names.up.position.set(2.4, R * 1.2, 0);
      names.planet.userData.set(`${w.name}: leans ${Math.round(w.tilt)}°`);
      spot.getWorldPosition(world);
      names.spot.position.copy(world).add(new T.Vector3(0, 0.45, 0.2));
      names.spot.visible = world.z > -0.5;
      S.say(`${w.says} One spin: ${w.hours < 100 ? `${w.hours} hours` : "243 Earth days"}.`);
    };
    S.buttons(N9_TIPS.map(({ name }, i) => [name, () => ((pick = i), draw())]));
    n9Clock(S, "Spin", 1, 0.09, "", (v) => ((turn = v), draw()), 0.1);
  },
};

// ---- The great loops of air round the globe ----------------------------------------------------------------------------
// where the belt of rain sits (north or south of the equator, in degrees) in each month, over India's side of the world
const n9BeltLat = (month) => 7 + 13 * Math.cos(((month - 7) * Math.PI) / 6);
SIMS["rain-belt-loop"] = {
  title: "The great loops and the rain belt",
  run(S) {
    const { T, scene, camera } = S,
      R = 2.6,
      LON = 80,
      globe = new T.Mesh(new T.SphereGeometry(R, 64, 48), simMat(T, 0xffffff, 1, { map: earthSkin(T) })),
      belt = new T.Mesh(new T.TorusGeometry(1, 0.05, 8, 96), new T.MeshBasicMaterial({ color: 0x6fb8ff })),
      loops = [1, -1].map(() => ({ line: new T.Mesh(new T.BufferGeometry(), simMat(T, 0xffffff)), curve: null })),
      dots = waveDots(T, 44, 0xfff1a8, 0.1),
      names = {
        belt: life4Name(S, "Rain belt", [0, 0, 0]),
        rise: life4Name(S, "Rising air", [0, 0, 0]),
        sink: [0, 1].map(() => life4Name(S, "Sinking air", [0, 0, 0])),
        trade: life4Name(S, "Trade wind", [0, 0, 0]),
      },
      at = (lat, h) => onEarth(T, lat, LON, R + h),
      anchors = new Map(),
      leaders = Array.from({ length: 4 }, () => {
        const l = new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 5), new T.MeshBasicMaterial({ color: 0xaab4d0 }));
        scene.add(l);
        return l;
      }),
      right = new T.Vector3(),
      up = new T.Vector3();
    let month = 7,
      phase = 0;
    S.sun.position.set(5, 5, 9);
    scene.add(globe, belt, dots, ...loops.map((l) => l.line));
    camera.position.copy(onEarth(T, 12, 150, 12.5));
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    const draw = () => {
      const lat = n9BeltLat(month),
        india = month >= 6 && month <= 9;
      belt.scale.set(R * Math.cos(lat * DEG) * 1.01, R * Math.cos(lat * DEG) * 1.01, 3);
      belt.position.set(0, R * Math.sin(lat * DEG) * 1.01, 0);
      belt.rotation.x = Math.PI / 2;
      loops.forEach((l, k) => {
        const sink = k ? -28 : 28,
          pts = [
            at(lat, 0.05),
            at(lat, 0.6),
            at(lat, 1.5),
            at((lat + sink) / 2, 1.7),
            at(sink, 1.5),
            at(sink, 0.6),
            at(sink, 0.05),
            at((lat + sink) / 2, 0.05),
          ];
        l.curve = new T.CatmullRomCurve3(pts, true, "catmullrom", 0.3);
        l.line.geometry.dispose();
        l.line.geometry = new T.TubeGeometry(l.curve, 80, 0.05, 6, true);
        anchors.set(names.sink[k], [at(sink, 0.9), -2.1, k ? -0.5 : 0.9]);
      });
      anchors.set(names.belt, [onEarth(T, lat, 118, R + 0.3), 0.3, 0.5]);
      anchors.set(names.rise, [at(lat, 0.5), -2.1, 0.1]);
      anchors.set(names.trade, [at((lat - 28) / 2, 0.05), -2.1, -0.3]);
      S.say(
        `${MONTH_NAMES[month - 1]}: the rain belt is ${Math.abs(Math.round(lat))}° ${lat >= 0 ? "north" : "south"}. ${india ? "It is over India: the monsoon rains." : "India is dry now."} A simple picture.`,
      );
    };
    const drawDots = () => {
      loops.forEach((l, k) =>
        Array.from({ length: 22 }, (_, i) => {
          const p = l.curve.getPointAt((((i / 22 + phase) % 1) + 1) % 1);
          dots.userData.put(k * 22 + i, p.x, p.y, p.z);
        }),
      );
      dots.userData.done();
    };
    S.slider("Month", [1, 12, 7, 1], "", (v) => {
      month = v;
      draw();
      drawDots();
    });
    // each name sits beside the thing it names, a little to the side on the screen
    S.frame(() => {
      right.set(1, 0, 0).applyQuaternion(camera.quaternion);
      up.set(0, 1, 0).applyQuaternion(camera.quaternion);
      let n = 0;
      anchors.forEach(([at, ox, oy], tag) => {
        tag.position.copy(at).addScaledVector(right, ox).addScaledVector(up, oy);
        if (tag !== names.belt) simLay(T, leaders[n++], at, tag.position.clone().addScaledVector(right, 0.9));
      });
    });
    n9Clock(S, "Air moves", 1, 0.06, "", (v, dv) => ((phase += dv), drawDots()), 0);
  },
};

// ---- How a kite flies --------------------------------------------------------------------------------------------------
SIMS["kite-lift"] = {
  title: "How a kite flies",
  run(S) {
    const { T, scene, camera } = S,
      GROUND = -2.5,
      HAND = new T.Vector3(-4, -1.7, 0),
      LENGTH = 4.4,
      kite = new T.Mesh(new T.BoxGeometry(2.2, 0.06, 1.5), simMat(T, 0xe8663d, 0.6)),
      string = new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 1, 6), new T.MeshBasicMaterial({ color: 0xffffff })),
      grass = simAt(new T.Mesh(new T.BoxGeometry(16, 0.3, 3), simMat(T, 0x3f8f4a, 0.9)), 0, GROUND - 0.15, 0),
      child = simAt(
        new T.Mesh(new T.CapsuleGeometry(0.25, 0.8, 4, 10), simMat(T, 0xf2c94c, 0.7)),
        HAND.x - 0.2,
        GROUND + 0.65,
        0,
      ),
      dots = waveDots(T, 90, 0xcfe8ff, 0.055),
      arrows = [0x6fd36f, 0xff9a3d, 0xc8c8c8, 0x6aa8ff].map((c) => simArrow(S, c, 0.05)),
      names = ["Lift", "Wind push", "Weight", "String pull"].map((n) => life4Name(S, n, [0, 0, 0])),
      down = life4Name(S, "Air pushed down", [0, 0, 0]),
      rows = [-1.2, -0.4, 0.4, 1.2, 2, 2.8];
    let speed = 14,
      angle = 28,
      flow = 0,
      lift = 0,
      kp = new T.Vector3();
    life4Name(S, "Wind", [-5.2, 1.2, 0]);
    life4Name(S, "Cotton thread", [1.2, -3.1, 0.5]);
    life4Name(S, "You", [HAND.x - 0.2, GROUND + 1.8, 0]);
    S.sun.position.set(-3, 6, 8);
    scene.add(kite, string, grass, child, dots, ...arrows.map((a) => a.g));
    camera.position.set(0.5, 0.6, 12);
    S.orbit.target.set(0.5, 0.3, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    const drawDots = () => {
      rows.forEach((y0, r) =>
        Array.from({ length: 15 }, (_, i) => {
          const x = ((((i * 0.9 + flow + r * 0.37) % 13.5) + 13.5) % 13.5) - 6.8,
            near = Math.exp(-(((y0 - kp.y) / 1.5) ** 2)),
            dy =
              -lift * 0.7 * simSpan(x - kp.x, 0, 2.5) * near +
              (x < kp.x ? lift * 0.15 * near * simSpan(x, kp.x - 3, kp.x) : 0);
          dots.userData.put(r * 15 + i, x, y0 + dy, -0.3);
        }),
      );
      dots.userData.done();
    };
    const draw = () => {
      const a = angle * DEG,
        q = (speed / 14) ** 2,
        liftForce = 1.5 * q * Math.sin(2 * a),
        push = 1.1 * q * Math.sin(a) ** 2 + 0.05 * q,
        net = new T.Vector3(push, liftForce - 1, 0),
        aloft = net.y > 0.04;
      lift = Math.max(0, liftForce) / 1.5;
      kp = HAND.clone().addScaledVector(net.clone().normalize(), LENGTH);
      if (!aloft || kp.y < GROUND + 0.5) {
        kp.y = GROUND + 0.5;
        kp.x = HAND.x + Math.sqrt(Math.max(0.01, LENGTH ** 2 - (kp.y - HAND.y) ** 2));
      }
      kite.position.copy(kp);
      kite.rotation.z = -a;
      simLay(T, string, HAND, kp);
      const to = HAND.clone()
          .sub(kp)
          .normalize()
          .multiplyScalar(Math.hypot(net.x, net.y) * 1.2),
        tips = [
          [0, liftForce * 1.2],
          [push * 1.2, 0],
          [0, -1.2],
          [to.x, to.y],
        ];
      arrows.forEach((ar, i) => ar.set(kp.x, kp.y, 0.3, tips[i][0], tips[i][1], 0));
      tips.forEach(([dx, dy], i) => {
        names[i].visible = Math.hypot(dx, dy) > 0.1;
        names[i].position.set(
          kp.x + dx * 1.05 + (i === 1 ? 0.9 : i === 3 ? -0.6 : 0),
          kp.y + dy * 1.05 + (dy > 0 ? 0.5 : -0.5),
          0.3,
        );
      });
      down.position.set(kp.x + 3.6, kp.y - 1.2 - lift, 0);
      down.visible = lift > 0.2;
      drawDots();
      S.say(
        aloft
          ? "Air hits the tilted kite and is pushed down, so the kite is pushed up. Use cotton thread, never sharp manja."
          : "Not enough wind or tilt: the lift is smaller than the weight. Try more wind.",
      );
    };
    S.slider("Wind", [0, 30, 14, 1], " km/h", (v) => ((speed = v), draw()));
    S.slider("Kite tilt", [0, 60, 28, 1], "°", (v) => ((angle = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      flow += dt * speed * 0.12;
      drawDots();
    });
  },
};

// ---- A windmill lifts a load -------------------------------------------------------------------------------------------
SIMS["windmill-lift"] = {
  title: "A windmill lifts a load",
  run(S) {
    const { T, scene, camera } = S,
      TOP = 0.9,
      FLOOR = -2.4,
      steel = simMat(T, 0xdfe6ee, 0.5),
      rotor = new T.Group(),
      tower = simAt(new T.Mesh(new T.CylinderGeometry(0.22, 0.4, TOP - FLOOR, 16), steel), 0, (TOP + FLOOR) / 2, 0),
      hub = simAt(new T.Mesh(new T.SphereGeometry(0.28, 16, 12), simMat(T, 0xc9d2de, 0.4)), 0, TOP, 0.35),
      drum = simAt(
        new T.Mesh(new T.CylinderGeometry(0.28, 0.28, 0.7, 16), simMat(T, 0xb08a5a, 0.8)),
        1.1,
        TOP - 0.2,
        0,
      ),
      shaft = simRod(T, [0, TOP, 0], [1.1, TOP - 0.2, 0], 0.07, steel),
      rope = new T.Mesh(new T.CylinderGeometry(0.025, 0.025, 1, 6), new T.MeshBasicMaterial({ color: 0xf2e6c8 })),
      crate = new T.Mesh(new T.BoxGeometry(0.8, 0.8, 0.8), simMat(T, 0xb5502f, 0.8)),
      ground = simAt(new T.Mesh(new T.BoxGeometry(16, 0.3, 4), simMat(T, 0x8a7a4a, 0.9)), 0, FLOOR - 0.15, 0),
      arrows = [-1.6, 0, 1.6].map((y) => {
        const a = simArrow(S, 0xcfe8ff, 0.05);
        a.set(-1.8 + y * 0.3, TOP + y * 0.7, 4.2, 0, 0, -2.6);
        return a;
      }),
      names = {
        wind: life4Name(S, "Wind", [-3.6, TOP + 1.9, 3.4]),
        blades: life4Name(S, "Blades", [-1.7, TOP + 1.55, 0.6]),
        drum: life4Name(S, "Rope drum", [3.0, TOP - 0.2, 0]),
        load: life4Name(S, "Load", [0, 0, 0]),
      };
    let wind = 14,
      blades = 3,
      heavy = false,
      time = 0,
      built = 0;
    S.sun.position.set(-3, 6, 8);
    rotor.position.set(0, TOP, 0.4);
    scene.add(tower, hub, drum, shaft, rope, crate, ground, rotor, ...arrows.map((a) => a.g));
    camera.position.set(6, 1.4, 8.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    const draw = () => {
      if (built !== blades) {
        for (const arm of rotor.children.splice(0)) arm.traverse((o) => (o.geometry?.dispose(), o.material?.dispose()));
        for (let i = 0; i < blades; i++) {
          const arm = new T.Group(),
            blade = simAt(new T.Mesh(new T.BoxGeometry(0.26, 1.6, 0.05), simMat(T, 0xf2f2f2, 0.5)), 0, 0.95, 0);
          arm.add(blade);
          arm.rotation.z = (i / blades) * 2 * Math.PI;
          rotor.add(arm);
        }
        built = blades;
      }
      const power = (wind / 14) ** 3 * (0.35 + 0.22 * blades),
        weight = heavy ? 3 : 1,
        climb = (0.9 * power) / weight,
        turn = (wind / 14) * 2.2 * (heavy ? 0.7 : 1),
        height = (climb * time) % (TOP - FLOOR - 1.2);
      rotor.rotation.z = -turn * time;
      crate.scale.setScalar(heavy ? 1.3 : 0.8);
      crate.position.set(1.1, FLOOR + 0.4 * crate.scale.x + height, 0.4);
      simLay(T, rope, new T.Vector3(1.1, TOP - 0.2, 0.4), crate.position);
      names.load.position.set(2.4, crate.position.y, 0.4);
      names.load.userData.set(heavy ? "Heavy load" : "Light load");
      S.say(
        wind < 1
          ? "No wind, so nothing turns. Move the Wind slider."
          : `Wind turns the blades and the blades wind the rope. ${heavy ? "A heavy load rises slowly." : "A light load rises quickly."} Twice the wind gives eight times the power.`,
      );
    };
    S.slider("Wind", [0, 30, 14, 1], " km/h", (v) => ((wind = v), draw()));
    S.slider("Blades", [2, 8, 3, 1], "", (v) => ((blades = v), draw()));
    S.buttons([
      ["Light load", () => ((heavy = false), draw())],
      ["Heavy load", () => ((heavy = true), draw())],
    ]);
    n9Clock(S, "Time", 30, 1, " s", (v) => ((time = v), draw()), 4);
  },
};

// ---- The loop that ice starts in a tank --------------------------------------------------------------------------------
const N9_TANK = { w: 2.5, h: 1.25 }; // half the width and height of the loop the dye dots follow
// where a dye dot is on the loop: down the left side, along the bottom, up the right side, back along the top
const n9LoopAt = (u, wobble) => {
  const { w, h } = N9_TANK,
    k = ((u % 1) + 1) % 1,
    side = Math.floor(k * 4),
    f = k * 4 - side,
    [x, y] = [
      [-w, h - f * 2 * h],
      [-w + f * 2 * w, -h],
      [w, -h + f * 2 * h],
      [w - f * 2 * w, h],
    ][side];
  return [x + (side % 2 ? 0 : wobble * (side === 0 ? 1 : -1)), y + (side % 2 ? wobble * (side === 1 ? 1 : -1) : 0)];
};
SIMS["ice-corner-loop"] = {
  title: "Ice in a corner starts a loop",
  run(S) {
    const { T, scene, camera } = S,
      COUNT = 110,
      rnd = simRandom(11),
      spread = Array.from({ length: COUNT }, () => [rnd(), (rnd() - 0.5) * 0.7, (rnd() - 0.5) * 0.7]),
      tank = new T.Mesh(
        new T.BoxGeometry(6.4, 3.4, 1.3),
        new T.MeshStandardMaterial({ color: 0x9fd0ff, transparent: true, opacity: 0.16, roughness: 0.1 }),
      ),
      edges = new T.LineSegments(new T.EdgesGeometry(tank.geometry), new T.LineBasicMaterial({ color: 0xcfe8ff })),
      ice = simAt(
        new T.Mesh(
          new T.BoxGeometry(1, 1, 0.9),
          new T.MeshStandardMaterial({ color: 0xe8f6ff, transparent: true, opacity: 0.85 }),
        ),
        -2.6,
        1.1,
        0,
      ),
      warm = simAt(
        new T.Mesh(new T.BoxGeometry(0.9, 0.5, 0.9), new T.MeshBasicMaterial({ color: 0xff6a3d })),
        2.55,
        -1.3,
        0,
      ),
      dye = new T.InstancedMesh(new T.SphereGeometry(0.09, 8, 6), new T.MeshBasicMaterial({ color: 0xffffff }), COUNT),
      m = new T.Matrix4(),
      cold = new T.Color(0x4da3ff),
      hot = new T.Color(0xff8a3d),
      mid = new T.Color(0xdff2ff),
      shade = new T.Color(),
      names = {
        ice: life4Name(S, "Ice", [-2.6, 2.0, 0.6]),
        warm: life4Name(S, "Warm pad", [2.55, -2.2, 0.6]),
        sinks: life4Name(S, "Cold sinks", [-3.6, -0.1, 0.8]),
        rises: life4Name(S, "Warm rises", [3.6, -0.1, 0.8]),
        dye: life4Name(S, "Dye dots", [0, 0, 0.8]),
      };
    let iceAmount = 0.7,
      heatAmount = 0,
      turn = 0;
    S.sun.position.set(3, 6, 8);
    dye.frustumCulled = false;
    scene.add(tank, edges, ice, warm, dye);
    camera.position.set(0, 0.5, 11.5);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    const paint = () => {
      spread.forEach(([u, dx, dz], i) => {
        const [x, y] = n9LoopAt(u + turn, dx),
          chill =
            iceAmount * Math.exp(-(((x + 2.5) ** 2 + (y - 1.1) ** 2) / 4)) -
            heatAmount * Math.exp(-(((x - 2.5) ** 2 + (y + 1.2) ** 2) / 4));
        dye.setMatrixAt(i, m.makeTranslation(x, y, dz));
        shade.copy(mid).lerp(chill > 0 ? cold : hot, simClamp(Math.abs(chill) * 1.6));
        dye.setColorAt(i, shade);
      });
      dye.instanceMatrix.needsUpdate = dye.instanceColor.needsUpdate = true;
      names.dye.position.set(...n9LoopAt(0.62 + turn, 0), 0.9);
    };
    const draw = () => {
      ice.scale.setScalar(0.3 + 0.7 * iceAmount);
      ice.visible = iceAmount > 0.02;
      warm.material.color.setHex(heatAmount > 0.02 ? 0xff6a3d : 0x5a5f6b);
      names.ice.visible = ice.visible;
      names.sinks.visible = iceAmount > 0.02;
      names.rises.visible = heatAmount > 0.02 || iceAmount > 0.02;
      S.say(
        iceAmount < 0.02 && heatAmount < 0.02
          ? "No ice and no warmth, so the water just sits still. Add some ice."
          : iceAmount >= 0.02 && heatAmount < 0.02
            ? "Cold water is heavier, so it sinks by the ice and pushes the rest round. The dye dots show the loop."
            : heatAmount >= 0.02 && iceAmount < 0.02
              ? "Warm water is lighter, so it rises, and the rest of the water goes round."
              : "Ice and warmth together push the water round faster.",
      );
      paint();
    };
    S.slider("Ice", [0, 1, 0.7, 0.05], "", (v) => ((iceAmount = v), draw()));
    S.slider("Warmth", [0, 1, 0, 0.05], "", (v) => ((heatAmount = v), draw()));
    n9Clock(
      S,
      "Time",
      40,
      1,
      " s",
      (v, dv) => {
        turn += dv * 0.1 * (iceAmount + heatAmount);
        paint();
      },
      0,
    );
    draw();
  },
};

// ---- Hot air is lighter ------------------------------------------------------------------------------------------------
SIMS["hot-air-lift"] = {
  title: "Hot air is lighter: a balloon rises",
  run(S) {
    const { T, scene, camera } = S,
      COOL = 20,
      FLOOR = -2.4,
      rnd = simRandom(5),
      spots = Array.from({ length: 64 }, () => [rnd() - 0.5, rnd() - 0.5, rnd() - 0.5]),
      box = (x) => {
        const m = new T.LineSegments(
          new T.EdgesGeometry(new T.BoxGeometry(2.2, 2.2, 2.2)),
          new T.LineBasicMaterial({ color: 0xcfe8ff }),
        );
        m.position.set(x, 0.2, 0);
        scene.add(m);
        return m;
      },
      cool = waveDots(T, 64, 0x6fb8ff, 0.07),
      warm = waveDots(T, 64, 0xff8a3d, 0.07),
      envelope = new T.Mesh(new T.SphereGeometry(1.05, 32, 20), simMat(T, 0xe8663d, 0.6)),
      basket = new T.Mesh(new T.BoxGeometry(0.5, 0.4, 0.5), simMat(T, 0xb08a5a, 0.8)),
      flame = new T.Mesh(new T.ConeGeometry(0.14, 0.4, 10), new T.MeshBasicMaterial({ color: 0xffd23d })),
      ground = simAt(new T.Mesh(new T.BoxGeometry(16, 0.3, 4), simMat(T, 0x3f8f4a, 0.9)), 0, FLOOR - 0.15, 0),
      up = simArrow(S, 0x6fd36f, 0.06),
      downArrow = simArrow(S, 0xc8c8c8, 0.06),
      names = {
        cool: life4Name(S, "Cool air", [-4.6, 1.7, 0]),
        warm: life4Name(S, "Warm air", [-1.6, 1.7, 0]),
        balloon: life4Name(S, "Balloon", [0, 0, 0]),
        up: life4Name(S, "Push up", [0, 0, 0]),
        down: life4Name(S, "Weight", [0, 0, 0]),
        flame: life4Name(S, "Flame", [0, 0, 0]),
      };
    let heat = 90,
      time = 0;
    S.sun.position.set(-3, 6, 8);
    box(-4.6);
    box(-1.6);
    cool.position.set(-4.6, 0.2, 0);
    warm.position.set(-1.6, 0.2, 0);
    scene.add(cool, warm, envelope, basket, flame, ground);
    camera.position.set(0, 0.6, 12);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    const draw = () => {
      const kelvin = 273 + heat,
        crowd = (273 + COOL) / kelvin,
        push = 1 - crowd,
        weight = 0.15,
        rise = push > weight ? (push - weight) * 40 : 0,
        top = 1.6,
        height = Math.min(top, rise * time),
        at = new T.Vector3(3.6, FLOOR + 1.9 + height, 0);
      // the bits of air jiggle, the warm ones harder
      const jig = (i, k) => 0.07 * k * Math.sin(time * (3 + (i % 5)) + i * 2.1);
      spots.forEach(([x, y, z], i) => {
        cool.userData.put(i, x * 2 + jig(i, 1), y * 2 + jig(i + 1, 1), z * 2);
        warm.userData.put(
          i,
          x * 2 + jig(i, 1 / crowd),
          y * 2 + jig(i + 1, 1 / crowd),
          z * 2,
          i < Math.round(64 * crowd) ? 1 : 0.0001,
        );
      });
      cool.userData.done();
      warm.userData.done();
      envelope.material.color.setHex(heat > 60 ? 0xe8663d : 0xb9b3a8);
      envelope.position.copy(at);
      basket.position.set(at.x, at.y - 1.5, 0);
      flame.position.set(at.x, at.y - 1.05, 0);
      flame.scale.setScalar(heat > 25 ? 0.4 + (heat - 20) / 60 : 0.01);
      up.set(at.x + 1.3, at.y, 0.9, 0, push * 8, 0);
      downArrow.set(at.x - 1.3, at.y + 0.5, 0.9, 0, -weight * 8, 0);
      names.balloon.position.set(at.x, at.y + 1.55, 0);
      names.up.position.set(at.x + 2.1, at.y + 0.6, 0.9);
      names.down.position.set(at.x - 2.1, at.y - 0.6, 0.9);
      names.flame.position.set(at.x + 1.1, at.y - 1.3, 0.5);
      S.say(
        push > weight
          ? "Warm air has less in the same room, so it is lighter. The cool air around pushes the balloon up."
          : "Not warm enough yet: the push up is smaller than the weight. Turn up the flame.",
      );
    };
    S.slider("Heat the air", [20, 120, 90, 1], " °C", (v) => ((heat = v), draw()));
    n9Clock(S, "Time", 20, 1, " s", (v) => ((time = v), draw()), 2);
  },
};
