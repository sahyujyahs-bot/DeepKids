/* 3D scenes about the Moon, the Sun and the turning Earth, set "next12": a lit Moon, tides, moonrise, Earth seen from the
   Moon, eclipses, a swinging pendulum, the speed of places, the day's extra turn, days on other planets, near and far lamps,
   a stick with no shadow, the Jaipur sundial, and the lines of a globe (lists: app/content/3d_sims/batch02.md, 03 and 08).
   Engine: 12-sim-engine.js. Pieces from other files: DEG, earthSkin, onEarth (12-sims-seasons.js); moonSpot, MOON_MONTH
   (12-sims-sky.js); sunDecl, skyDir (12-sims-sunsky.js); sp2Ball, sp2Round, sp2Run (12-sims-space2.js); spaceStars, spaceGlow,
   spaceRing, spacePlay (12-sims-space.js); life4Name, life4Lift (12-sims-life4.js); earthClock (12-sims-earth.js). */

// ---- Pieces the scenes here share --------------------------------------------------------------------------------------
// the Moon's skin: grey with darker seas, and a height picture of craters (a ring of high ground round a low floor) and a few
// mountains, so a low light throws shadows
const n12MoonSkins = (T) => {
  const dice = simRandom(11),
    [W, H] = [1024, 512],
    map = simSkin(T, W, H, (g) => {
      g.fillStyle = "#c6c6ca";
      g.fillRect(0, 0, W, H);
      g.fillStyle = "rgba(120,122,130,.55)";
      for (const [x, y, r] of [
        [700, 170, 90],
        [800, 140, 60],
        [880, 230, 70],
        [740, 290, 50],
        [830, 330, 40],
        [200, 250, 60],
      ]) {
        g.beginPath();
        g.arc(x, y, r, 0, 7);
        g.fill();
      }
    }),
    bump = simSkin(T, W, H, (g) => {
      g.fillStyle = "#808080";
      g.fillRect(0, 0, W, H);
      for (let i = 0; i < 260; i++) {
        const [x, y, r] = [dice() * W, 40 + dice() * (H - 80), 4 + dice() ** 2.5 * 36],
          ring = g.createRadialGradient(x, y, 0, x, y, r);
        ring.addColorStop(0, "#303030");
        ring.addColorStop(0.65, "#606060");
        ring.addColorStop(0.88, "#e0e0e0");
        ring.addColorStop(1, "#808080");
        g.fillStyle = ring;
        g.beginPath();
        g.arc(x, y, r, 0, 7);
        g.fill();
      }
    });
  return { map, bump };
};
// the Moon, lit by the stage's light; its craters show when the light is low
const n12Moon = (T, r) => {
  const { map, bump } = n12MoonSkins(T);
  return new T.Mesh(new T.SphereGeometry(r, 64, 40), simMat(T, 0xffffff, 0.95, { map, bumpMap: bump, bumpScale: 3 }));
};
// the Earth as the Moon's sky sees it: lit from `light` (a direction), whatever way the camera looks, with only a faint glow on its night side
const n12Lit = (T, r, light) => {
  const tex = earthSkin(T);
  return new T.Mesh(
    new T.SphereGeometry(r, 48, 32),
    new T.ShaderMaterial({
      uniforms: { map: { value: tex }, light: { value: light } },
      vertexShader:
        "varying vec3 n; varying vec2 u; void main(){ n = normalize(mat3(modelMatrix) * normal); u = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
      fragmentShader:
        "uniform sampler2D map; uniform vec3 light; varying vec3 n; varying vec2 u; void main(){ float k = max(dot(n, normalize(light)), 0.0); gl_FragColor = vec4(texture2D(map, u).rgb * (0.05 + 1.1 * k), 1.0); }",
    }),
  );
};
// a thick line or arrow in the scene's own colours, from a to b
const n12Arrow = (T, a, b, color, head = 0.3) => {
  const d = new T.Vector3(...b).sub(new T.Vector3(...a));
  return new T.ArrowHelper(d.clone().normalize(), new T.Vector3(...a), d.length(), color, head, head * 0.6);
};
// the name of a phase for a day of the Moon's month (0 = New Moon)
const n12PhaseName = (day) => {
  const f = day / MOON_MONTH;
  return f < 0.03 || f > 0.97
    ? "New Moon"
    : f < 0.22
      ? "Thin crescent"
      : f < 0.28
        ? "Half Moon (growing)"
        : f < 0.47
          ? "Moon almost full"
          : f < 0.53
            ? "Full Moon"
            : f < 0.72
              ? "Moon shrinking"
              : f < 0.78
                ? "Half Moon (shrinking)"
                : "Old crescent";
};

// ---- Light a dough Moon (sky.moon-phases) ----------------------------------------------------------------------------------
SIMS["dough-moon"] = {
  title: "Light a dough Moon",
  run(S) {
    const { T, scene, camera } = S,
      R = 1.7,
      moon = n12Moon(T, R),
      line = spaceRing(T, R * 1.01, 0xffd25a, 0.95),
      glow = n12Arrow(T, [0, 0, 0], [0, 0, 1], 0xffc83d),
      names = {
        moon: life4Name(S, "Moon", [0, R + 0.9, 0]),
        sun: life4Name(S, "Sunlight", [0, 0, 0]),
        edge: life4Name(S, "day-night line", [0, 0, 0]),
        dark: life4Name(S, "dark side", [0, 0, 0]),
      };
    S.sun.intensity = 3.2;
    S.ambient.intensity = 0.07;
    scene.add(moon, line, glow);
    camera.position.set(0, 0.6, 12);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    const set = (deg) => {
      const a = deg * DEG,
        L = new T.Vector3(Math.sin(a), 0, Math.cos(a));
      S.sun.position.copy(L).multiplyScalar(20);
      line.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), L);
      const lift = new T.Vector3(0, 1.7 * simClamp(1 - Math.abs(deg) / 50), 0); // light from the front is drawn above the Moon, not over it
      glow.position.copy(L).multiplyScalar(4.4).add(lift);
      glow.setDirection(L.clone().negate());
      glow.setLength(1.3, 0.4, 0.25);
      names.sun.position
        .copy(L)
        .multiplyScalar(4.1)
        .add(lift)
        .add(new T.Vector3(0, 0.8, 0));
      names.edge.position.set(0, -R * 1.3, 0);
      names.dark.position.set(-L.x * R * 1.2, R * 0.95, Math.max(-L.z, 0) * R * 0.5);
      names.edge.visible = Math.abs(deg) < 88;
      names.dark.visible = Math.abs(deg) > 12;
      const low = Math.abs(deg) > 55,
        none = Math.abs(deg) < 14;
      S.say(
        none
          ? "Light from straight in front: no shadows at all. The craters and mountains look flat."
          : low
            ? "Light from the side: long shadows near the day-night line show every crater and mountain. Chandrayaan-3 landed at lunar dawn, when the Sun was low."
            : "Light from a bit to the side: short shadows. Move the light more to the side to make the craters stand out.",
      );
    };
    const sl = S.slider("Sunlight from", [-90, 90, 70, 1], "°", set);
    S.buttons([
      ["Side light", () => sl.set(80)],
      ["Front light", () => sl.set(0)],
    ]);
  },
};

// ---- Tides and the Moon (sky.moon-phases) ----------------------------------------------------------------------------------
SIMS["moon-tides"] = {
  title: "Tides and the Moon",
  run(S) {
    const { T, scene, camera } = S,
      [E, R] = [1.05, 3.9], // the Earth's size, and how far the Moon is drawn from it
      water = new T.Group(),
      sea = new T.Mesh(
        new T.SphereGeometry(1.28, 48, 32),
        new T.MeshStandardMaterial({
          color: 0x2f9ae8,
          emissive: 0x0b3f6e,
          transparent: true,
          opacity: 0.72,
          roughness: 0.3,
        }),
      ),
      earth = new T.Mesh(new T.SphereGeometry(E, 48, 32), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) })),
      pin = simShape(T, new T.SphereGeometry(0.11, 12, 8), 0xff3b30, [E * 1.02, 0, 0]),
      moon = sp2Ball(T, 0.4, 0xd8d8dc),
      name = (text, size = 0.62) => life4Name(S, text, [0, 0, 0], size),
      tags = {
        moon: name("Moon"),
        earth: name("Earth"),
        you: name("You", 0.7),
        sun: S.label("Sunlight", [-5, 0, 1.3], 0.7),
        high: [name("high tide"), name("high tide")],
        low: [name("low tide", 0.55), name("low tide", 0.55)],
      };
    S.sun.position.set(-10, 2, 0);
    S.sun.intensity = 2.6;
    S.ambient.intensity = 0.25;
    water.add(sea);
    earth.add(pin);
    scene.add(water, earth, moon, spaceRing(T, R, 0x8aa0d0, 0.5), spaceStars(T, 40));
    for (const z of [-2.4, 0, 2.4]) scene.add(n12Arrow(T, [-6.4, 0, z], [-4.9, 0, z], 0xffc83d, 0.4));
    camera.position.set(0, 18.5, 4);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 12;
    S.orbit.maxDistance = 28;
    life4Lift(S);
    let day = 0,
      hour = 6;
    const draw = () => {
      const a = (day / MOON_MONTH) * 2 * Math.PI,
        [mx, mz] = [-Math.cos(a) * R, Math.sin(a) * R],
        thetaM = Math.PI - a, // the way the Moon lies, seen from above; the Sun lies at 180°
        ax = Math.cos(2 * thetaM) + 0.46,
        az = Math.sin(2 * thetaM),
        pull = Math.hypot(ax, az), // 1.46 when Sun and Moon line up, 0.54 when they are at right angles
        theta = 0.5 * Math.atan2(az, ax),
        along = 1.28 * (1 + 0.17 * pull),
        rho = (hour / 24) * 2 * Math.PI,
        near = Math.abs(Math.cos(rho + theta)),
        tide = near > 0.8 ? "high tide" : near < 0.4 ? "low tide" : "the tide coming in or going out",
        dir = [Math.cos(theta), Math.sin(theta)];
      moon.position.set(mx, 0, mz);
      water.rotation.y = -theta;
      sea.scale.set(1 + 0.17 * pull, 1, 1);
      earth.rotation.y = rho;
      tags.moon.position.set(mx, 1.1, mz - 0.45);
      tags.earth.position.set(0, E * 0.9, 0.2);
      tags.you.position.set(Math.cos(rho) * (E + 0.55), -0.1, -Math.sin(rho) * (E + 0.55));
      for (const [i, k] of [1, -1].entries()) {
        tags.high[i].position.set(k * dir[0] * (along + 0.95), 0.9, k * dir[1] * (along + 0.95));
        tags.low[i].position.set(-k * dir[1] * (1.28 + 1.2), 0.9, k * dir[0] * (1.28 + 1.2));
      }
      S.say(
        `${n12PhaseName(day)}: ${pull > 1.3 ? "Sun and Moon pull in one line: biggest (spring) tides." : pull < 0.75 ? "Sun and Moon pull from the side: smallest (neap) tides." : "Sun and Moon pull a little sideways: middle-sized tides."} You are at ${tide}. Bulges drawn far too big.`,
      );
    };
    const dayS = S.slider("Day of the Moon", [0, 29.5, 0, 0.1], "", (v) => ((day = v), draw()));
    S.slider("Hour of the day", [0, 24, 6, 0.1], "", (v) => ((hour = v), draw()));
    S.buttons([
      ["New Moon", () => dayS.set(0)],
      ["Half Moon", () => dayS.set(7.4)],
      ["Full Moon", () => dayS.set(14.8)],
    ]);
  },
};

// ---- Moonrise comes later (sky.moon-phases) --------------------------------------------------------------------------------
const N12_SKY = 7; // how far away the Sun and Moon are drawn, on a dome round the child
SIMS["moonrise-later"] = {
  title: "Moonrise comes later",
  run(S) {
    const { T, scene, camera } = S,
      lat = 23,
      ground = new T.Mesh(new T.CircleGeometry(9, 64), simMat(T, 0x58784a, 1)),
      sunBall = new T.Mesh(new T.SphereGeometry(0.5, 24, 12), new T.MeshBasicMaterial({ color: 0xffc83d })),
      moon = n12Moon(T, 0.5),
      eye = new T.PerspectiveCamera(13, 1, 0.1, 100),
      path = new T.Line(
        new T.BufferGeometry().setFromPoints(
          Array.from({ length: 49 }, (_, i) => new T.Vector3(...skyDir(lat, 0, -6 + i / 4).map((v) => v * N12_SKY))),
        ),
        new T.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.6 }),
      ),
      tags = {
        sun: life4Name(S, "Sunlight", [0, 0, 0], 0.62),
        moon: life4Name(S, "Moon", [0, 0, 0], 0.62),
        rise: life4Name(S, "Moonrise 12:00 pm", [0, 0, 0], 0.55),
        east: life4Name(S, "East", [N12_SKY + 0.9, 0.3, 0], 0.6),
        west: life4Name(S, "West", [-N12_SKY - 0.9, 0.3, 0], 0.6),
        path: life4Name(
          S,
          "path across the sky",
          [0, N12_SKY * Math.cos(lat * DEG) + 0.9, -N12_SKY * Math.sin(lat * DEG)],
          0.55,
        ),
      };
    ground.rotation.x = -Math.PI / 2;
    ground.layers.set(1); // the small view from the child's eye looks past the ground, so a Moon below the horizon still shows
    scene.add(ground, sunBall, moon, path);
    S.ambient.intensity = 0.3;
    S.sun.intensity = 2.6;
    camera.position.set(0, 4.5, 19);
    S.orbit.target.set(0, 3.4, 0);
    S.orbit.minDistance = 10;
    S.orbit.maxDistance = 28;
    life4Lift(S);
    S.inset(eye, "The Moon you see", [0.03, 0.57, 0.22]);
    let age = 4,
      time = 18;
    const clock = (h) => earthClock(h),
      draw = () => {
        const sunAt = skyDir(lat, 0, time - 12).map((v) => v * N12_SKY),
          moonAt = skyDir(lat, 0, time - 12 - (24 * age) / MOON_MONTH).map((v) => v * N12_SKY),
          rise = (6 + (24 * age) / MOON_MONTH) % 24,
          sunUp = sunAt[1] / N12_SKY;
        sunBall.position.set(...sunAt);
        moon.position.set(...moonAt);
        S.sun.position.set(...sunAt).multiplyScalar(3);
        S.sun.intensity = 2.6;
        scene.background = new T.Color(sunSky(T, sunUp));
        eye.position.set(0, 0.05, 0);
        eye.lookAt(moon.position);
        eye.up.set(0, 1, 0);
        sunBall.visible = sunAt[1] > -0.3;
        moon.visible = moonAt[1] > -0.3;
        tags.sun.visible = sunAt[1] > 0;
        tags.moon.visible = moonAt[1] > 0;
        tags.sun.position.set(sunAt[0], sunAt[1] + 0.95, sunAt[2]);
        tags.moon.position.set(moonAt[0], moonAt[1] + 0.95, moonAt[2]);
        tags.rise.position.set(N12_SKY - 1.5, 2.2, 0);
        tags.rise.userData.set(`Moonrise ${clock(rise)}`);
        S.say(
          `The Moon is ${age} days old. It rises at ${clock(rise)} and sets at ${clock(rise + 12)}. Each day it rises about 50 minutes later.`,
        );
      };
    sunClockSlider(S, "Time of day", [0, 24, 18], (v) => ((time = v), draw()));
    const ageS = S.slider("Moon's age (days)", [0, 29, 4, 1], "", (v) => ((age = v), draw()));
    S.buttons([["Next day", () => ageS.set((age + 1) % 30)]]);
  },
};

// ---- Earth from the Moon (sky.moon-phases) ---------------------------------------------------------------------------------
// where you stand, as degrees round the Moon from the point that faces Earth
const N12_SPOTS = [
  ["Near side", 35],
  ["Edge", 83],
  ["Far side", 180],
];
SIMS["earth-from-moon"] = {
  title: "Earth from the Moon",
  run(S) {
    const { T, scene, camera } = S,
      D = 7.5, // how far away the Earth and Sun are drawn
      light = new T.Vector3(),
      earth = n12Lit(T, 1.6, light),
      sun = new T.Mesh(new T.SphereGeometry(0.7, 24, 12), new T.MeshBasicMaterial({ color: 0xffc83d })),
      ground = new T.Mesh(new T.CircleGeometry(40, 64), simMat(T, 0x8d8d92, 1)),
      lander = new T.Group(),
      tags = {
        earth: life4Name(S, "Earth", [0, 0, 0], 0.65),
        sun: life4Name(S, "Sun", [0, 0, 0], 0.65),
        you: life4Name(S, "Lander", [0, 2.3, 0], 0.65),
      };
    lander.add(
      simShape(T, new T.BoxGeometry(0.9, 0.5, 0.9), 0xd9b45a, [0, 0.55, 0]),
      ...[
        [-0.4, -0.4],
        [0.4, -0.4],
        [-0.4, 0.4],
        [0.4, 0.4],
      ].map(([x, z]) => simRod(T, [x, 0, z], [x * 1.4, 0.35, z * 1.4], 0.04, simMat(T, 0xb8b8bd))),
    );
    lander.scale.setScalar(1.6);
    ground.rotation.x = -Math.PI / 2;
    ground.position.y = -0.02;
    sun.add(spaceGlow(T, 0xffb040, 4));
    scene.add(ground, lander, earth, sun, spaceStars(T, 60));
    scene.background = new T.Color(0x000004);
    S.ambient.intensity = 0.12;
    camera.position.set(0, 4.5, 18);
    S.orbit.target.set(0, 3.5, 0);
    S.orbit.minDistance = 10;
    S.orbit.maxDistance = 30;
    life4Lift(S);
    let day = 0,
      phi = N12_SPOTS[0][1];
    const draw = () => {
      const f = phi * DEG,
        psi = Math.PI - (day / MOON_MONTH) * 2 * Math.PI,
        e = new T.Vector3(-Math.sin(f), Math.cos(f), 0),
        s = new T.Vector3(Math.sin(psi - f), Math.cos(psi - f), 0),
        along = s.dot(e),
        q = s.clone().addScaledVector(e, -along),
        sinA = Math.sqrt(Math.max(0, 1 - along * along));
      if (q.length() < 1e-3) q.set(-e.y, e.x, 0);
      light
        .copy(q.normalize())
        .multiplyScalar(sinA)
        .add(new T.Vector3(0, 0, -along)); // lit from the Sun's side, and towards us when Earth is full
      earth.position.copy(e).multiplyScalar(D);
      earth.visible = tags.earth.visible = e.y > 0.02;
      tags.earth.position.set(earth.position.x, earth.position.y + 2.3, 0);
      sun.position.copy(s).multiplyScalar(D);
      sun.visible = tags.sun.visible = s.y > -0.02;
      tags.sun.position.set(sun.position.x, sun.position.y + 1.4, 0);
      S.sun.position.copy(s).multiplyScalar(20);
      S.sun.intensity = s.y > 0.02 ? 2.4 : 0;
      const lit = (1 - along) / 2,
        word =
          lit > 0.92
            ? "full"
            : lit > 0.62
              ? "mostly lit"
              : lit > 0.38
                ? "half lit"
                : lit > 0.08
                  ? "a thin crescent"
                  : "dark";
      S.say(
        phi > 120
          ? "On the far side the Earth never rises: it is always below your horizon. Only the Sun and the stars cross the sky."
          : `Earth hangs in the same place all month, but its shape changes, as the Moon's does for us. Today it is ${word}.`,
      );
    };
    S.slider("Day of the Moon's month", [0, 29.5, 0, 0.1], "", (v) => ((day = v), draw()));
    S.buttons(N12_SPOTS.map(([label, deg]) => [label, () => ((phi = deg), draw())]));
  },
};

// ---- Foucault's pendulum (day-night-seasons.day-and-night) -----------------------------------------------------------------
// the places on the Earth the scenes about its turning offer: name and latitude
const N12_PLACES = [
  ["Equator", 0],
  ["Chennai", 13.1],
  ["Delhi", 28.6],
  ["Pole", 90],
];
SIMS["foucault-swing"] = {
  title: "Foucault's pendulum",
  run(S) {
    const { T, scene, camera } = S,
      pivot = new T.Vector3(0, 4.3, 0),
      floor = new T.Group(),
      wood = simMat(T, 0x8a6a45, 0.9),
      string = new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 1, 6), simMat(T, 0xdddddd)),
      bob = new T.Mesh(new T.SphereGeometry(0.34, 24, 16), simMat(T, 0xd9b45a, 0.3, { metalness: 0.5 })),
      swing = simAt(
        new T.Mesh(new T.BoxGeometry(6.4, 0.04, 0.12), new T.MeshBasicMaterial({ color: 0xffc83d })),
        0,
        0.12,
        0,
      ),
      old = Array.from({ length: 25 }, () => {
        const line = new T.Mesh(new T.BoxGeometry(6.2, 0.02, 0.05), new T.MeshBasicMaterial({ color: 0xf3e3c0 }));
        line.position.y = 0.1;
        floor.add(line);
        return line;
      }),
      north = new T.Group(),
      tags = {
        bob: life4Name(S, "heavy ball", [0, 0, 0], 0.6),
        swing: life4Name(S, "swing line", [3.9, 0.35, 0], 0.6),
        north: life4Name(S, "north on the floor", [0, 0, 0], 0.55),
        old: life4Name(S, "old swing lines", [0, 0, 0], 0.55),
        top: life4Name(S, "fixed support", [2.4, pivot.y + 0.5, 0], 0.55),
      };
    floor.add(simAt(new T.Mesh(new T.CylinderGeometry(3.3, 3.3, 0.14, 64), wood), 0, -0.07, 0));
    north.add(
      simShape(T, new T.BoxGeometry(0.16, 0.05, 1.5), 0xe5483b, [0, 0.12, -1.3]),
      simShape(T, new T.ConeGeometry(0.3, 0.6, 12), 0xe5483b, [0, 0.12, -2.35]),
    );
    north.children[1].rotation.x = -Math.PI / 2;
    floor.add(north);
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * 2 * Math.PI;
      floor.add(
        simShape(T, new T.CylinderGeometry(0.1, 0.1, 0.2, 10), i % 3 ? 0xcfd2da : 0x2c7be5, [
          Math.cos(a) * 3.05,
          0.1,
          Math.sin(a) * 3.05,
        ]),
      );
    }
    scene.add(
      floor,
      swing,
      string,
      bob,
      simShape(T, new T.BoxGeometry(2.6, 0.18, 0.4), 0x555a66, [0.7, pivot.y + 0.1, 0]),
      simShape(T, new T.CylinderGeometry(0.1, 0.1, pivot.y, 10), 0x555a66, [-0.6, pivot.y / 2, 0]),
    );
    camera.position.set(0, 6.4, 10.5);
    S.orbit.target.set(0, 1.9, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    let lat = 28.6,
      hrs = 8,
      phase = 0.7,
      turn = 0;
    const up = new T.Vector3(0, 1, 0),
      place = () => {
        // the floor turns anticlockwise as seen from above (the Earth turns west to east); the swing line stays put in space
        const rate = 15 * Math.sin(lat * DEG);
        turn = rate * hrs;
        floor.rotation.y = turn * DEG;
        old.forEach((line, k) => {
          line.visible = k < hrs && k > 0;
          line.rotation.y = -rate * k * DEG;
        });
        tags.north.position.set(0, 0.5, -2.7).applyAxisAngle(up, turn * DEG);
        tags.old.visible = hrs > 2.5 && lat > 3;
        tags.old.position.set(-3.1, 0.5, 0).applyAxisAngle(up, (turn - rate * 2) * DEG);
        S.say(
          lat < 1
            ? "At the equator the swing line does not turn against the floor: the floor does not twist as the Earth turns."
            : `In ${hrs} hours the floor has turned ${Math.round(turn)}° under the swing line, because the Earth is turning. Real swings are quick and this turn is slow.`,
        );
      },
      drawBob = () => {
        const a = S.calm ? 0.22 : 0.3 * Math.cos(phase),
          at = new T.Vector3(Math.sin(a) * 3.8, -Math.cos(a) * 3.8, 0).add(pivot);
        bob.position.copy(at);
        simLay(T, string, pivot, at);
        tags.bob.position.set(at.x + (at.x > 0 ? 1.6 : -1.6), at.y + 0.2, 0);
      };
    S.slider("Hours passed", [0, 24, hrs, 0.1], "", (v) => ((hrs = v), place()));
    const latS = S.slider("Latitude", [0, 90, lat, 0.1], "°", (v) => ((lat = v), place()));
    S.buttons(N12_PLACES.map(([name, deg]) => [name, () => latS.set(deg)]));
    S.frame((dt) => {
      phase += dt * 3.2;
      drawBob();
    });
    drawBob();
  },
};

// ---- The orange Earth: faster at the equator (day-night-seasons.day-and-night) ------------------------------------------------
SIMS["orange-earth"] = {
  title: "Faster at the equator",
  run(S) {
    const { T, scene, camera } = S,
      R = 2,
      globe = new T.Mesh(new T.SphereGeometry(R, 64, 40), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) })),
      dot = simShape(T, new T.SphereGeometry(0.1, 12, 8), 0xff3b30, [0, 0, 0]),
      circle = spaceRing(T, 1, 0xffd25a, 1),
      belt = spaceRing(T, R * 1.004, 0xffffff, 0.55),
      arrow = simArrow(S, 0xff8a1f, 0.06),
      tags = {
        you: life4Name(S, "You", [0, 0, 0], 0.62),
        speed: life4Name(S, "speed", [0, 0, 0], 0.6),
        ring: life4Name(S, "your circle", [0, 0, 0], 0.55),
        equator: life4Name(S, "equator", [R * 1.3, 0, R * 0.6], 0.55),
        pole: life4Name(S, "North Pole", [0, R + 0.6, 0], 0.55),
      };
    S.sun.position.set(6, 6, 8);
    S.ambient.intensity = 0.6;
    scene.add(globe, circle, belt);
    camera.position.set(0, 3.6, 11.5);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    let lat = 28.6,
      hour = 0,
      name = "Delhi";
    const draw = () => {
      const f = lat * DEG,
        r = R * Math.cos(f),
        spot = onEarth(T, lat, -90, R * 1.01),
        km = 40075 * Math.cos(f),
        speed = km / 24;
      globe.rotation.y = (hour / 24) * 2 * Math.PI;
      const p = spot.clone().applyAxisAngle(new T.Vector3(0, 1, 0), globe.rotation.y);
      dot.position.copy(p);
      circle.scale.set(Math.max(r, 0.001), 1, Math.max(r, 0.001));
      circle.position.y = R * Math.sin(f);
      arrow.set(p.x, p.y, p.z, (p.z * 2.2) / R, 0, (-p.x * 2.2) / R);
      tags.you.position.set(p.x * 1.1 - 0.5, p.y + 0.55, p.z * 1.1);
      tags.speed.visible = lat < 85;
      tags.speed.position.set(p.x + (p.z * 2.6) / R, p.y - 0.5, p.z - (p.x * 2.6) / R);
      tags.ring.visible = lat > 12 && lat < 80;
      tags.ring.position.set(-r - 0.2, R * Math.sin(f) + 0.45, 0.2);
      S.say(
        `${name}: a circle ${Math.round(km).toLocaleString("en-IN")} km round, once in 24 hours. That is ${Math.round(speed).toLocaleString("en-IN")} km an hour! ${lat > 85 ? "At the Pole you only turn on the spot." : "Nearer the Pole the circle is smaller, so the speed is less."}`,
      );
    };
    scene.add(dot);
    const latS = S.slider("Latitude", [0, 90, lat, 0.1], "°", (v) => {
      lat = v;
      name = `${+v.toFixed(1)}° north`;
      draw();
    });
    const hourS = S.slider("Hour", [0, 24, 0, 0.1], "", (v) => ((hour = v), draw()));
    S.buttons([
      ["Equator", () => (latS.set(0), (name = "Equator"), draw())],
      ["Kanyakumari", () => (latS.set(8.1), (name = "Kanyakumari"), draw())],
      ["Delhi", () => (latS.set(28.6), (name = "Delhi"), draw())],
      ["Pole", () => (latS.set(90), (name = "North Pole"), draw())],
    ]);
    sp2Run(S, hourS, () => hour, 1.5, 24, true);
    name = "Delhi";
    draw();
  },
};

// ---- Spin day and Sun day (day-night-seasons.day-and-night) ----------------------------------------------------------------
const N12_STEP = 25; // degrees the Earth moves round the Sun in one spin: drawn about 25 times too big (really a little under 1°)
SIMS["spin-sun-day"] = {
  title: "Spin day and Sun day",
  run(S) {
    const { T, scene, camera } = S,
      R = 4.5,
      earth = new T.Mesh(new T.SphereGeometry(0.75, 40, 24), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) })),
      flag = new T.Group(),
      star = n12Arrow(T, [0, 0, 0], [-1.9, 0, 0], 0x8ad0ff, 0.3),
      sunLine = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffc83d })),
      tags = {
        sun: life4Name(S, "Sun", [0, 1.7, 0], 0.65),
        earth: life4Name(S, "Earth", [0, 0, 0], 0.65),
        flag: life4Name(S, "flag", [0, 0, 0], 0.6),
        star: life4Name(S, "same far star", [0, 0, 0], 0.55),
        note: life4Name(S, "move drawn 25 times too big", [-3.4, 0, -4.4], 0.5),
      };
    sp2Sun(S, 1.2);
    S.ambient.intensity = 0.25;
    flag.add(
      simShape(T, new T.CylinderGeometry(0.04, 0.04, 0.8, 8), 0xffffff, [0.75 + 0.4, 0, 0]),
      simShape(T, new T.ConeGeometry(0.2, 0.5, 14), 0xe5483b, [0.75 + 0.95, 0, 0]),
    );
    flag.children.forEach((c) => (c.rotation.z = -Math.PI / 2));
    earth.add(flag);
    scene.add(earth, star, sunLine, spaceRing(T, R, 0x8aa0d0, 0.5), spaceStars(T, 40));
    camera.position.set(0, 10.5, 6);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    let spins = 0;
    const draw = () => {
      const th = spins * N12_STEP * DEG,
        [x, , z] = sp2Round(R, th),
        facing = Math.PI + spins * 2 * Math.PI; // the flag starts pointing at the Sun
      earth.position.set(x, 0, z);
      earth.rotation.y = facing;
      star.position.set(x, 0, z);
      sunLine.geometry.dispose();
      sunLine.geometry = new T.BufferGeometry().setFromPoints([new T.Vector3(x, 0, z), new T.Vector3(0, 0, 0)]);
      tags.earth.position.set(x, 1.3, z + 0.2);
      tags.flag.position.set(x + Math.cos(facing) * 2.2, 0.8, z - Math.sin(facing) * 2.2 - 0.5);
      tags.star.position.set(x - 2.3, 0.2, z + 0.9);
      const noon = Math.abs(spins - 1 / (1 - N12_STEP / 360)) < 0.02 || spins < 0.02,
        spun = Math.abs(spins - 1) < 0.02;
      S.say(
        noon
          ? "Noon: the flag points straight at the Sun. To get here again the Earth spun a little MORE than once."
          : spun
            ? "One full spin: the flag points at the same far star again, but not yet at the Sun. The Earth has moved on."
            : `The Earth has spun ${+spins.toFixed(2)} times. Drag on until the flag points at the Sun again.`,
      );
    };
    const sl = S.slider("Spins of the Earth", [0, 2.2, 0, 0.005], "", (v) => ((spins = v), draw()));
    S.buttons([
      ["One spin", () => sl.set(1)],
      ["Noon again", () => sl.set(1 / (1 - N12_STEP / 360))],
      ["Start", () => sl.set(0)],
    ]);
  },
};

// ---- A day on each planet (day-night-seasons.day-and-night) ------------------------------------------------------------------
// name, how big it is drawn, where it sits, hours for one turn (Venus is negative: it turns backwards), the day in words, and its skin
const N12_PLANETS = [
  { name: "Earth", r: 1, at: [-2.9, 2.3], hours: 23.93, day: "24 hours", skin: (T) => earthSkin(T) },
  {
    name: "Mars",
    r: 0.6,
    at: [2.9, 2.3],
    hours: 24.62,
    day: "24.6 hours",
    skin: (T) =>
      simSkin(T, 256, 128, (g) => {
        g.fillStyle = "#c4623a";
        g.fillRect(0, 0, 256, 128);
        g.fillStyle = "#8a3f26";
        for (const [x, y, r] of [
          [60, 60, 20],
          [130, 70, 26],
          [200, 50, 16],
          [100, 100, 12],
        ]) {
          g.beginPath();
          g.arc(x, y, r, 0, 7);
          g.fill();
        }
        g.fillStyle = "#f2ece4";
        g.fillRect(0, 0, 256, 8);
        g.fillRect(0, 120, 256, 8);
      }),
  },
  {
    name: "Venus",
    r: 0.95,
    at: [-2.9, -1.3],
    hours: -5832.5,
    day: "243 days, backwards",
    skin: (T) =>
      simSkin(T, 256, 128, (g) => {
        g.fillStyle = "#e8d6a0";
        g.fillRect(0, 0, 256, 128);
        g.strokeStyle = "rgba(255,250,230,.7)";
        g.lineWidth = 6;
        for (let y = 10; y < 128; y += 18) {
          g.beginPath();
          g.moveTo(0, y);
          g.bezierCurveTo(70, y - 8, 150, y + 8, 256, y);
          g.stroke();
        }
      }),
  },
  {
    name: "Jupiter",
    r: 1.5,
    at: [2.9, -1.3],
    hours: 9.93,
    day: "10 hours",
    skin: (T) =>
      simSkin(T, 256, 128, (g) => {
        const bands = ["#d9b98c", "#b9835a", "#e9d8b8", "#a8683f", "#dcc6a0", "#b9835a", "#e9d8b8", "#c99a6c"];
        bands.forEach((c, i) => {
          g.fillStyle = c;
          g.fillRect(0, (i * 128) / 8, 256, 128 / 8 + 1);
        });
        g.fillStyle = "#b5472f";
        g.beginPath();
        g.ellipse(150, 84, 20, 11, 0, 0, 7);
        g.fill();
      }),
  },
];
SIMS["planet-days"] = {
  title: "A day on each planet",
  run(S) {
    const { T, scene, camera } = S,
      balls = N12_PLANETS.map((p) => {
        const ball = new T.Mesh(new T.SphereGeometry(p.r, 40, 24), simMat(T, 0xffffff, 0.9, { map: p.skin(T) })),
          mark = simShape(T, new T.SphereGeometry(p.r * 0.14, 12, 8), 0xff2d55, [p.r, 0, 0]);
        ball.add(mark);
        ball.position.set(p.at[0], p.at[1], 0);
        scene.add(ball);
        life4Name(S, `${p.name}: ${p.day}`, [p.at[0], p.at[1] - p.r - 0.6, 0], 0.6);
        return ball;
      });
    S.sun.position.set(4, 6, 10);
    S.ambient.intensity = 0.55;
    camera.position.set(0, 0.5, 15);
    S.orbit.target.set(0, 0.5, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 22;
    life4Lift(S);
    let hours = 12;
    const turns = (p) => hours / p.hours,
      count = (n) => (Math.abs(n) < 0.05 ? "hardly at all" : `${+Math.abs(n).toFixed(1)} turns`),
      draw = () => {
        balls.forEach((ball, i) => (ball.rotation.y = -Math.PI / 2 + turns(N12_PLANETS[i]) * 2 * Math.PI));
        S.say(
          `After ${Math.round(hours)} hours: Jupiter has turned ${count(turns(N12_PLANETS[3]))}, Earth ${count(turns(N12_PLANETS[0]))}, Venus ${count(turns(N12_PLANETS[2]))}. Venus turns backwards. Sizes are not to scale.`,
        );
      },
      sl = S.slider("Hours passed", [0, 48, hours, 0.1], "", (v) => ((hours = v), draw()));
    sp2Run(S, sl, () => hours, 1, 48, true);
  },
};

// ---- Near lamp, far lamp (sky.sun-moon-stars) ---------------------------------------------------------------------------------
SIMS["near-far-lamp"] = {
  title: "Near lamp, far lamp",
  run(S) {
    const { T, scene, camera } = S,
      NEAR = 4, // the near lamp is this far from you, and half a unit across
      lamp = (color) => {
        const g = new T.Group();
        g.add(
          new T.Mesh(new T.SphereGeometry(1, 32, 16), new T.MeshBasicMaterial({ color })),
          spaceGlow(T, color, 4.2),
        );
        scene.add(g);
        return g;
      },
      near = lamp(0xffd45a),
      far = lamp(0xff9d5a),
      eye = new T.PerspectiveCamera(46, 1, 0.1, 200),
      tags = {
        near: life4Name(S, "near lamp", [0, 0, 0], 0.7),
        far: life4Name(S, "far lamp", [0, 0, 0], 0.7),
        you: life4Name(S, "You", [0, 1.1, 0], 0.7),
      },
      way = (a) => new T.Vector3(Math.sin(a * DEG), 0, -Math.cos(a * DEG)),
      lane = simShape(T, new T.BoxGeometry(1.2, 0.04, 24), 0x2b3350, [0, -0.7, -10.5]);
    lane.layers.set(1); // the child's own view looks past the floor
    scene.add(simShape(T, new T.SphereGeometry(0.35, 16, 12), 0xe5483b, [0, 0, 0]), lane);
    S.ambient.intensity = 1;
    near.scale.setScalar(0.5);
    near.position.copy(way(-9).multiplyScalar(NEAR));
    S.inset(eye, "What you see", [0.02, 0.56, 0.27]);
    camera.position.set(24, 7, -9);
    S.orbit.target.set(0, 1.6, -9);
    S.orbit.minDistance = 12;
    S.orbit.maxDistance = 40;
    life4Lift(S);
    let dist = 12,
      size = 1;
    const draw = () => {
      far.position.copy(way(9).multiplyScalar(dist));
      far.scale.setScalar(0.5 * size);
      eye.position.set(0, 0, 0);
      eye.lookAt(0, 0, -1);
      tags.near.position.copy(near.position).add(new T.Vector3(0.6, 1.2, 0));
      tags.far.position.copy(far.position).add(new T.Vector3(-0.6, 0.5 * size + 1.1, 0));
      const look = (size / dist) * NEAR; // how big the far lamp looks, compared with the near one
      S.say(
        Math.abs(look - 1) < 0.1
          ? "Both lamps look the same size! The far one is really bigger, but much farther away. The Sun and Moon trick us just like this."
          : look < 1
            ? `The far lamp looks ${+(1 / look).toFixed(1)} times smaller than the near one, though the lamps are alike. Make it bigger, or bring it nearer.`
            : `The far lamp looks ${+look.toFixed(1)} times bigger than the near one.`,
      );
    };
    S.slider("Far lamp: how far", [4, 20, dist, 0.1], "", (v) => ((dist = v), draw()));
    S.slider("Far lamp: how big", [1, 8, size, 0.05], "×", (v) => ((size = v), draw()));
  },
};

// ---- Eclipse maker (sky.moon-phases) ------------------------------------------------------------------------------------------
const N12_TILT = 30; // the Moon's path is tilted 5° in life; drawn six times too big so the Moon clearly misses the shadow
const N12_UMBRA = 3.1; // how far the Moon's dark shadow reaches (the Moon is drawn near, so this is not to scale)
const N12_EARTH_UMBRA = 11; // how far Earth's dark shadow reaches
SIMS["eclipse-maker"] = {
  title: "Eclipse maker",
  run(S) {
    const { T, scene, camera } = S,
      shade = (geo, opacity) =>
        new T.Mesh(
          geo,
          new T.MeshBasicMaterial({
            color: 0x000000,
            transparent: true,
            opacity,
            depthWrite: false,
            side: T.DoubleSide,
          }),
        ),
      cone = (r0, len, grow) => {
        // a shadow lying along +x: it narrows to a point (grow < 0) or widens (grow > 0)
        const m = shade(
          new T.CylinderGeometry(Math.max(r0 + grow * len, 0.001), r0, len, 28, 1, true),
          grow < 0 ? 0.5 : 0.1,
        );
        m.rotation.z = -Math.PI / 2;
        return m;
      },
      umbraM = cone(0.3, N12_UMBRA, -0.3 / N12_UMBRA),
      penumbraM = cone(0.3, 8, 0.1),
      umbraE = cone(1, N12_EARTH_UMBRA, -1 / N12_EARTH_UMBRA),
      penumbraE = cone(1, 9, 0.1),
      earth = new T.Mesh(new T.SphereGeometry(1, 48, 32), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) })),
      moon = new T.Mesh(new T.SphereGeometry(0.3, 32, 16), simMat(T, 0xd8d8dc, 0.9)),
      ring = new T.LineLoop(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0x8aa0d0 })),
      node = [0, 1].map(
        () => new T.Mesh(new T.SphereGeometry(0.1, 12, 8), new T.MeshBasicMaterial({ color: 0xff8a3d })),
      ),
      tags = {
        earth: life4Name(S, "Earth", [0, 1.4, 0], 0.6),
        moon: life4Name(S, "Moon", [0, 0, 0], 0.6),
        rahu: life4Name(S, "Rahu", [0, 0, 0], 0.6),
        ketu: life4Name(S, "Ketu", [0, 0, 0], 0.6),
        shadow: life4Name(S, "dark shadow", [0, 0, 0], 0.55),
        sun: S.label("Sunlight", [-5.2, 0, -3.2], 0.65),
        note: life4Name(S, "tilt drawn 6 times too big", [2.6, 0, 4.4], 0.42),
      };
    S.sun.position.set(-12, 0, 0);
    S.ambient.intensity = 0.25;
    for (const z of [-2.2, 0, 2.2]) scene.add(n12Arrow(T, [-6.3, 0, z], [-4.9, 0, z], 0xffc83d, 0.4));
    scene.add(earth, moon, ring, umbraM, penumbraM, umbraE, penumbraE, ...node, spaceStars(T, 40));
    umbraE.position.x = N12_EARTH_UMBRA / 2;
    penumbraE.position.x = 4.5;
    camera.position.set(1.5, 8.4, 8.4);
    S.orbit.target.set(1.2, 0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    let day = 0,
      year = 0,
      R = 3.7;
    const draw = () => {
      const nu = (year / 173.3) * 180,
        [x, y, z] = moonSpot(day, R, N12_TILT, nu),
        k = [Math.cos(nu * DEG) * R, Math.sin(nu * DEG) * R],
        away = Math.hypot(y, z); // how far the Moon is from the line joining the Sun and Earth
      moon.position.set(x, y, z);
      ring.geometry.dispose();
      ring.geometry = new T.BufferGeometry().setFromPoints(
        Array.from({ length: 120 }, (_, i) => new T.Vector3(...moonSpot((i / 120) * MOON_MONTH, R, N12_TILT, nu))),
      );
      node[0].position.set(k[0], 0, k[1]);
      node[1].position.set(-k[0], 0, -k[1]);
      tags.rahu.position.set(k[0] * 1.3, -0.5, k[1] * 1.3);
      tags.ketu.position.set(-k[0] * 1.3, -0.5, -k[1] * 1.3);
      tags.moon.position.set(x * 1.25, y + 0.75, z * 1.25);
      umbraM.position.set(x + N12_UMBRA / 2, y, z);
      penumbraM.position.set(x + 4, y, z);
      const newMoon = Math.min(day, MOON_MONTH - day) < 1.1,
        fullMoon = Math.abs(day - MOON_MONTH / 2) < 1.1,
        reach = 1 - Math.max(x, 0) / N12_EARTH_UMBRA, // Earth's dark shadow narrows as it goes
        inside = Math.max(0, (reach - away - 0.3) / 0.6), // 1 when the Moon sits wholly in Earth's dark shadow
        partly = Math.max(0, simClamp((reach + 0.3 - away) / 0.6));
      tags.shadow.position.set(x + N12_UMBRA * 0.75, y + 0.45, z);
      tags.shadow.visible = x < 0;
      moon.material.color.set(
        fullMoon && x > 0
          ? new T.Color(0xd8d8dc).lerp(new T.Color(0xa23a22), simClamp(inside + partly * 0.3))
          : 0xd8d8dc,
      );
      let words;
      if (newMoon) {
        const reaches = R - 1 <= N12_UMBRA;
        words =
          away < 0.85
            ? reaches
              ? "New Moon: its dark shadow touches Earth. People there see a total solar eclipse. Never look at the Sun."
              : "New Moon: its shadow tip falls short of Earth, so people see a ring of Sun (a ring eclipse). Never look at the Sun."
            : away < 1.75
              ? "New Moon: only the pale shadow touches Earth: a partial eclipse. Never look at the Sun."
              : "New Moon, but its shadow passes above or below Earth. No eclipse this month.";
      } else if (fullMoon) {
        words =
          away < 0.35
            ? "Full Moon: it is inside Earth's dark shadow and turns red. A total lunar eclipse, safe to watch."
            : away < 0.95
              ? "Full Moon: part of it is in Earth's dark shadow. A partial lunar eclipse."
              : away < 1.8
                ? "Full Moon: only Earth's pale shadow dims it a little. Hard to see."
                : "Full Moon, but it passes above or below Earth's shadow. No eclipse this month.";
      } else {
        words =
          "An eclipse needs a New Moon (Sun eclipse) or a Full Moon (Moon eclipse). Move the day to one of those.";
      }
      S.say(words);
    };
    const dayS = S.slider("Day of the Moon's month", [0, 29.5, day, 0.05], "", (v) => ((day = v), draw()));
    const yearS = S.slider("Time of year", [0, 365, year, 1], "", (v) => ((year = v), draw()));
    S.slider("Moon: near or far", [3.2, 4.9, R, 0.05], "", (v) => ((R = v), draw()));
    S.buttons([
      ["New Moon", () => dayS.set(0)],
      ["Full Moon", () => dayS.set(MOON_MONTH / 2)],
    ]);
    S.buttons([
      ["Eclipse time", () => yearS.set(0)],
      ["Other time", () => yearS.set(87)],
    ]);
  },
};

// ---- Jantar Mantar, Jaipur: the giant sundial (day-night-seasons.sun-appears-to-move) ------------------------------------------
const N12_JAIPUR = 26.9; // Jaipur's latitude
// a curved scale: a band round the line `axis` through `centre`, from straight down (the noon end) to level on `side` (-1 west, +1 east)
const n12Band = (T, centre, axis, side, r, width, color) => {
  const down = new T.Vector3(0, -Math.cos(N12_JAIPUR * DEG), -Math.sin(N12_JAIPUR * DEG)),
    across = new T.Vector3(side, 0, 0),
    pos = [],
    idx = [];
  for (let i = 0; i <= 30; i++) {
    const a = (i / 30) * (Math.PI / 2),
      p = centre
        .clone()
        .addScaledVector(down, Math.cos(a) * r)
        .addScaledVector(across, Math.sin(a) * r);
    pos.push(
      ...p
        .clone()
        .addScaledVector(axis, -width / 2)
        .toArray(),
      ...p
        .clone()
        .addScaledVector(axis, width / 2)
        .toArray(),
    );
    if (i < 30) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2);
  }
  const geo = new T.BufferGeometry();
  geo.setAttribute("position", new T.Float32BufferAttribute(pos, 3));
  geo.setIndex(idx);
  geo.computeVertexNormals();
  return new T.Mesh(geo, new T.MeshStandardMaterial({ color, roughness: 0.9, side: T.DoubleSide }));
};
SIMS["jantar-mantar"] = {
  title: "Jaipur's giant sundial",
  run(S) {
    const { T, scene, camera } = S,
      A = new T.Vector3(0, Math.sin(N12_JAIPUR * DEG), -Math.cos(N12_JAIPUR * DEG)), // the way the Earth's axis points
      foot = new T.Vector3(0, 0, 2.6),
      top = foot.clone().addScaledVector(A, 5.4),
      centre = foot.clone().addScaledVector(A, 4.3),
      stone = simMat(T, 0xc9ab7c, 0.95),
      tri = new T.Shape([new T.Vector2(2.6, 0), new T.Vector2(top.z, top.y), new T.Vector2(top.z, 0)]),
      wall = new T.Mesh(new T.ExtrudeGeometry(tri, { depth: 0.36, bevelEnabled: false }), stone),
      ground = new T.Mesh(new T.CircleGeometry(8, 48), simMat(T, 0xb89a68, 1)),
      ray = n12Arrow(T, [0, 0, 0], [0, 0, 1], 0xffc83d, 0.35),
      bands = [-1, 1].map((side) => n12Band(T, centre, A, side, 1.9, 0.9, 0xfaf0d8)),
      edge = new T.Mesh(new T.SphereGeometry(0.09, 12, 8), new T.MeshBasicMaterial({ color: 0xe5483b })),
      ticks = new T.LineSegments(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0x4a3a28 })),
      tags = {
        sun: life4Name(S, "Sunlight", [0, 0, 0], 0.5),
        wall: life4Name(S, "stone wall", [0.4, top.y + 0.5, top.z + 0.2], 0.58),
        edge: life4Name(S, "shadow edge", [0, 0, 0], 0.55),
        scale: life4Name(S, "hour scale", [0, 0, 0], 0.55),
        noon: life4Name(S, "noon end", [0, 0, 0], 0.5),
      },
      down = new T.Vector3(0, -Math.cos(N12_JAIPUR * DEG), -Math.sin(N12_JAIPUR * DEG)),
      onBand = (side, deg, r) =>
        centre
          .clone()
          .addScaledVector(down, Math.cos(deg * DEG) * r)
          .addScaledVector(new T.Vector3(side, 0, 0), Math.sin(deg * DEG) * r);
    wall.position.x = -0.18;
    wall.castShadow = wall.receiveShadow = true;
    ground.rotation.x = -Math.PI / 2;
    ground.receiveShadow = true;
    S.gl.shadowMap.enabled = true;
    S.sun.castShadow = true;
    S.sun.shadow.mapSize.set(2048, 2048);
    Object.assign(S.sun.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8, near: 1, far: 50 });
    S.sun.shadow.bias = -0.0008;
    bands.forEach((b) => (b.receiveShadow = true));
    // an hour mark every 15° (one hour of the Sun's turning), drawn along each scale's inner edge
    const lines = [];
    for (const side of [-1, 1])
      for (let h = 0; h <= 6; h++)
        lines.push(
          ...onBand(side, h * 15, 1.9)
            .addScaledVector(A, -0.45)
            .toArray(),
          ...onBand(side, h * 15, 1.9)
            .addScaledVector(A, 0.45)
            .toArray(),
        );
    ticks.geometry.setAttribute("position", new T.Float32BufferAttribute(lines, 3));
    scene.add(wall, ground, ray, ...bands, edge, ticks);
    camera.position.set(4.2, 6, 11.5);
    S.orbit.target.set(0, 1.6, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    let hrs = 9.5,
      day = 79;
    const draw = () => {
      const [x, y, z] = skyDir(N12_JAIPUR, sunDecl(day), hrs - 12),
        up = y > 0.02,
        H = (hrs - 12) * 15, // the Sun's hour angle: 15° for each hour from noon
        side = H < 0 ? -1 : 1; // before noon the shadow falls on the west scale, after noon on the east one
      ray.visible = tags.sun.visible = up;
      ray.position.set(x * 6.4, y * 6.4, z * 6.4);
      ray.setDirection(new T.Vector3(-x, -y, -z));
      ray.setLength(3.4, 0.5, 0.3);
      tags.sun.position.set(x * 7, y * 7 + 0.6, z * 7);
      S.sun.position.set(x * 20, y * 20, z * 20);
      S.sun.intensity = up ? 2.6 : 0;
      S.ambient.intensity = up ? 0.6 : 0.15;
      S.gl.domElement.parentNode.style.background = sunSky(T, y);
      edge.visible = tags.edge.visible = up && Math.abs(H) < 89;
      edge.position.copy(onBand(side, Math.abs(H), 1.9));
      tags.edge.position.copy(onBand(side, Math.abs(H), 2.55));
      tags.scale.position.copy(onBand(1, 62, 2.7));
      tags.noon.position.copy(onBand(1, 0, 2.5)).add(new T.Vector3(0.6, -0.1, 0));
      S.say(
        up
          ? `${earthClock(hrs)} by the Sun: the shadow edge reads this hour on the ${side < 0 ? "west" : "east"} scale. Built by Maharaja Jai Singh II; the real one is right to a few seconds. Never look at the Sun.`
          : "The Sun is down, so there is no shadow. Move the time to daytime.",
      );
    };
    sunClockSlider(S, "Time by the Sun", [7, 17, hrs], (v) => ((hrs = v), draw()));
    sunDaySlider(S, "Date", day, (v) => ((day = v), draw()));
  },
};

// ---- A globe with lines on it: addresses, and the zero line (day-night-seasons.time-zones) ------------------------------------
// a globe of radius R on its own: north is up, the grid lines every 30°, and `turn(lon)` brings a longitude to the front. Gives
// { globe, put(tag, lat, lon, lift) which hangs a name on a place and hides it round the back, turn }
const n12Globe = (S, R) => {
  const { T, scene } = S,
    globe = new T.Group(),
    up = new T.Vector3(0, 1, 0),
    path = (f) => Array.from({ length: 73 }, (_, i) => f(i / 72)),
    line = (pts, color, opacity = 0.55) => {
      const l = new T.Line(
        new T.BufferGeometry().setFromPoints(pts),
        new T.LineBasicMaterial({ color, transparent: true, opacity }),
      );
      globe.add(l);
      return l;
    };
  globe.add(new T.Mesh(new T.SphereGeometry(R, 64, 40), simMat(T, 0xffffff, 0.9, { map: earthSkin(T) })));
  for (const lat of [-60, -30, 30, 60])
    line(
      path((t) => onEarth(T, lat, -180 + t * 360, R * 1.003)),
      0xffffff,
      0.35,
    );
  for (let lon = -150; lon <= 180; lon += 30)
    line(
      path((t) => onEarth(T, -90 + t * 180, lon, R * 1.003)),
      0xffffff,
      0.35,
    );
  scene.add(globe);
  return {
    globe,
    turn: (lon) => (globe.rotation.y = -(lon + 90) * DEG),
    // the place on the globe as it sits now; `lift` moves it out from the skin
    where: (lat, lon, lift = 1) => onEarth(T, lat, lon, R * lift).applyAxisAngle(up, globe.rotation.y),
    put(tag, lat, lon, lift = 1.18) {
      const p = this.where(lat, lon, lift);
      tag.position.copy(p);
      tag.visible = p.z > 0.25 * R;
    },
  };
};
const n12Dir = (v, plus, minus) => `${+Math.abs(v).toFixed(1)}° ${v >= 0 ? plus : minus}`;
SIMS["find-address"] = {
  title: "Find the address on the globe",
  run(S) {
    const { T, camera } = S,
      R = 2.2,
      g = n12Globe(S, R),
      pin = new T.Group(),
      latRing = new T.LineLoop(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xff9f1c })),
      lonArc = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0x4fd8ff })),
      tags = {
        pin: life4Name(S, "your pin", [0, 0, 0], 0.62),
        lat: life4Name(S, "latitude line", [0, 0, 0], 0.55),
        lon: life4Name(S, "longitude line", [0, 0, 0], 0.55),
        equator: life4Name(S, "equator", [0, 0, 0], 0.55),
        zero: life4Name(S, "0° line", [0, 0, 0], 0.55),
      };
    pin.add(
      simShape(T, new T.SphereGeometry(0.1, 14, 10), 0xff3b30, [0, 0.38, 0]),
      simShape(T, new T.ConeGeometry(0.08, 0.38, 10), 0xff3b30, [0, 0.19, 0]),
    );
    pin.children[1].rotation.x = Math.PI;
    g.globe.add(pin, latRing, lonArc);
    camera.position.set(0, 2.2, 9.6);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    S.orbit.enableRotate = true;
    life4Lift(S);
    let lat = 28.6,
      lon = 77.2;
    const draw = () => {
      g.turn(lon);
      const here = onEarth(T, lat, lon, R),
        out = here.clone().normalize();
      pin.position.copy(here);
      pin.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), out);
      latRing.geometry.dispose();
      latRing.geometry = new T.BufferGeometry().setFromPoints(
        Array.from({ length: 73 }, (_, i) => onEarth(T, lat, -180 + (i / 72) * 360, R * 1.01)),
      );
      lonArc.geometry.dispose();
      lonArc.geometry = new T.BufferGeometry().setFromPoints(
        Array.from({ length: 61 }, (_, i) => onEarth(T, -90 + (i / 60) * 180, lon, R * 1.01)),
      );
      g.put(tags.pin, lat, lon, 1.4);
      g.put(tags.lat, lat, lon + 48, 1.22);
      g.put(tags.lon, Math.max(-50, Math.min(50, lat > 0 ? lat - 35 : lat + 35)), lon, 1.2);
      g.put(tags.equator, 0, lon + 55, 1.15);
      g.put(tags.zero, -20, 0, 1.15);
      S.say(
        `Your pin is at ${n12Dir(lat, "N", "S")} and ${n12Dir(lon, "E", "W")}. Latitude counts away from the equator, longitude away from the 0° line. Two numbers fix any place.`,
      );
    };
    const latS = sunSlider(
        S,
        "Latitude",
        [-60, 60, lat, 0.1],
        (v) => n12Dir(v, "N", "S"),
        (v) => ((lat = v), draw()),
      ),
      lonS = sunSlider(
        S,
        "Longitude",
        [-180, 180, lon, 0.1],
        (v) => n12Dir(v, "E", "W"),
        (v) => ((lon = v), draw()),
      );
    S.buttons(
      [
        ["Delhi", 28.6, 77.2],
        ["Mumbai", 19.1, 72.9],
        ["Chennai", 13.1, 80.3],
        ["Kolkata", 22.6, 88.4],
      ].map(([name, la, lo]) => [name, () => (latS.set(la), lonS.set(lo))]),
    );
  },
};

// the zero line can be put anywhere: three lines people have used
const N12_ZEROS = [
  ["Greenwich", 0],
  ["Ujjain", 75.8],
  ["Paris", 2.35],
];
const N12_CITIES = [
  ["Delhi", 28.6, 77.2],
  ["Kolkata", 22.6, 88.4],
  ["London", 51.5, -0.1],
  ["New York", 40.7, -74],
];
SIMS["zero-line"] = {
  title: "Choose the zero line",
  run(S) {
    const { T, camera } = S,
      R = 2.2,
      g = n12Globe(S, R),
      zero = new T.Mesh(
        new T.BufferGeometry(),
        simMat(T, 0xffd25a, 0.4, { emissive: 0xffa000, emissiveIntensity: 0.6 }),
      ),
      belt = new T.LineLoop(
        new T.BufferGeometry().setFromPoints(
          Array.from({ length: 73 }, (_, i) => onEarth(T, 0, -180 + (i / 72) * 360, R * 1.012)),
        ),
        new T.LineBasicMaterial({ color: 0xff5fa2 }),
      ),
      spots = N12_CITIES.map(() => simShape(T, new T.SphereGeometry(0.075, 12, 8), 0xff3b30, [0, 0, 0])),
      tags = {
        zero: life4Name(S, "zero line", [0, 0, 0], 0.62),
        equator: life4Name(S, "equator: stays put", [0, 0, 0], 0.55),
        cities: N12_CITIES.map(([name]) => life4Name(S, `${name} 77.2° E`, [0, 0, 0], 0.55)),
      };
    g.globe.add(zero, belt, ...spots);
    spots.forEach((spot, i) => spot.position.copy(onEarth(T, N12_CITIES[i][1], N12_CITIES[i][2], R * 1.01)));
    camera.position.set(0, 2.2, 9.6);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    life4Lift(S);
    let pick = 0,
      view = 40;
    const draw = () => {
      const [name, base] = N12_ZEROS[pick];
      g.turn(view);
      simReshape(
        zero,
        simPipe(
          T,
          Array.from({ length: 41 }, (_, i) => onEarth(T, -90 + (i / 40) * 180, base, R * 1.012).toArray()),
          0.022,
          80,
        ),
      );
      g.put(tags.zero, -45, base, 1.2);
      g.put(tags.equator, -4, view + 62, 1.2);
      N12_CITIES.forEach(([city, la, lo], i) => {
        // longitude counts from the zero line, and goes east or west up to 180
        const num = ((((lo - base + 180) % 360) + 360) % 360) - 180;
        tags.cities[i].userData.set(`${city} ${n12Dir(num, "E", "W")}`);
        g.put(tags.cities[i], la + (city === "Kolkata" ? -9 : 9), lo, 1.2);
      });
      const delhi = +(77.2 - base).toFixed(1);
      S.say(
        `Longitude counts from the zero line people picked. Delhi is ${delhi}° east of the ${name} line. The equator cannot be picked: the Earth's spin fixes it.`,
      );
    };
    S.buttons(N12_ZEROS.map(([name], i) => [name, () => ((pick = i), draw())]));
    S.slider("Turn the globe", [-180, 180, view, 1], "°", (v) => ((view = v), draw()));
  },
};

// ---- Design a clock for a wide country (day-night-seasons.time-zones) ---------------------------------------------------------
// the cities: name and longitude (degrees east); how many clocks there are decides how far each clock is ahead of Greenwich
const N12_WIDE = [
  ["Dibrugarh", 95],
  ["Delhi", 77.2],
  ["Mumbai", 72.8],
  ["Dwarka", 69.1],
];
const n12Zone = (lon, clocks) => (clocks > 1 && lon >= 88 ? 6 : clocks > 2 && lon < 71 ? 5 : 5.5);
// the clock time (in hours) of sunrise on a day when day and night are equal: the Sun is highest at 12 by the Sun, and the
// clock is ahead of the Sun by 4 minutes for each degree its zone's line lies east of the place
const n12Rise = (lon, clocks) => 12 + (n12Zone(lon, clocks) * 15 - lon) / 15 - 6;
SIMS["wide-country-clock"] = {
  title: "A clock for a wide country",
  run(S) {
    const [W, H] = [680, 350],
      pic = simPicture(S, [0, -0.4, 0], [W, H], 0.0135, false, true),
      { g } = pic,
      [x0, x1, hLo, hHi] = [150, 650, 4, 20],
      at = (h) => x0 + ((h - hLo) / (hHi - hLo)) * (x1 - x0);
    S.camera.position.set(0, 0, 11);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 14;
    S.orbit.enableRotate = false;
    life4Lift(S);
    let clocks = 1,
      now = 8;
    const draw = () => {
      g.fillStyle = "rgba(10,16,40,.92)";
      g.fillRect(0, 0, W, H);
      g.textBaseline = "middle";
      g.textAlign = "center";
      g.font = "600 21px sans-serif";
      for (let h = 6; h <= 18; h += 3) {
        g.fillStyle = "rgba(255,255,255,.22)";
        g.fillRect(at(h), 28, 2, 232);
        g.fillStyle = "#9fb0e8";
        g.fillText(`${h % 12 || 12} ${h < 12 ? "am" : "pm"}`, at(h), 272);
      }
      const rows = N12_WIDE.map(([name, lon], i) => {
        const rise = n12Rise(lon, clocks),
          y = 58 + i * 56;
        g.textAlign = "left";
        g.font = "600 24px sans-serif";
        g.fillStyle = "#e8ecff";
        g.fillText(name, 14, y);
        g.fillStyle = now >= rise && now <= rise + 12 ? "#ffc83d" : "#7d6a2a";
        g.fillRect(at(rise), y - 19, at(rise + 12) - at(rise), 38);
        g.fillStyle = "#1a1a1a";
        g.font = "600 21px sans-serif";
        g.fillText(earthClock(rise), at(rise) + 8, y);
        return rise;
      });
      g.fillStyle = "#8ad0ff";
      g.fillRect(at(8) - 1, 28, 2, 232);
      g.textAlign = "center";
      g.font = "600 20px sans-serif";
      g.fillText("school 8:00", at(8), 14);
      g.fillStyle = "#ff8a8a";
      g.fillRect(at(now) - 2, 28, 4, 232);
      g.fillText(`now ${earthClock(now)}`, at(now), 298);
      g.fillStyle = "#cfd8ff";
      g.textAlign = "left";
      g.font = "500 20px sans-serif";
      g.fillText(
        `${clocks} ${clocks === 1 ? "clock" : "clocks"} for the country. Yellow bar = the Sun is up.`,
        14,
        330,
      );
      pic.done();
      const gap = rows[3] - rows[0];
      S.say(
        `${clocks === 1 ? "One clock" : `${clocks} clocks`}: the Sun rises at ${earthClock(rows[0])} in Dibrugarh and ${earthClock(rows[3])} in Dwarka, ${+gap.toFixed(1)} hours apart. ${clocks === 1 ? "One time is simple for trains and phones." : "Closer to the Sun, but more times to juggle."}`,
      );
    };
    S.slider("Number of clocks", [1, 3, clocks, 1], "", (v) => ((clocks = v), draw()));
    sunClockSlider(S, "Clock time", [4, 20, now], (v) => ((now = v), draw()));
  },
};
