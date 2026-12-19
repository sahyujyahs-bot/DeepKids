/* 3D scenes: why we have seasons, and Newton's mountain (list: app/content/3d_sims/MASTER.md). Engine: 12-sim-engine.js */
const DEG = Math.PI / 180;
const MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
// rough outlines of the land, as [longitude, latitude] corners, drawn on the Earth's skin
const LAND = [
  [
    [-10, 36],
    [-9, 43],
    [0, 50],
    [10, 55],
    [30, 70],
    [60, 70],
    [100, 77],
    [140, 72],
    [170, 67],
    [160, 58],
    [140, 50],
    [130, 35],
    [122, 30],
    [120, 22],
    [108, 20],
    [105, 10],
    [100, 2],
    [98, 15],
    [92, 22],
    [88, 22],
    [80, 15],
    [77, 8],
    [72, 20],
    [67, 25],
    [57, 25],
    [52, 28],
    [48, 30],
    [56, 22],
    [45, 13],
    [35, 30],
    [28, 37],
    [10, 38],
    [-5, 36],
  ],
  [
    [-17, 15],
    [-10, 30],
    [10, 36],
    [32, 31],
    [43, 12],
    [51, 12],
    [40, -5],
    [40, -15],
    [35, -25],
    [20, -35],
    [12, -18],
    [9, 0],
    [-8, 5],
  ],
  [
    [-165, 65],
    [-140, 70],
    [-100, 72],
    [-60, 60],
    [-55, 48],
    [-70, 42],
    [-80, 25],
    [-97, 18],
    [-85, 10],
    [-105, 20],
    [-125, 40],
    [-135, 58],
  ],
  [
    [-80, 8],
    [-60, 10],
    [-35, -5],
    [-40, -22],
    [-58, -38],
    [-68, -55],
    [-75, -45],
    [-72, -20],
    [-80, -5],
  ],
  [
    [114, -22],
    [130, -12],
    [142, -11],
    [153, -27],
    [147, -38],
    [135, -35],
    [115, -34],
  ],
  [
    [-55, 60],
    [-20, 70],
    [-30, 83],
    [-60, 80],
  ],
  [
    [-180, -70],
    [180, -70],
    [180, -90],
    [-180, -90],
  ],
];
// the picture on the Earth's skin: sea, simple land, and the equator and the two tropics as lines
const earthSkin = (T) => {
  const c = document.createElement("canvas"),
    g = c.getContext("2d"),
    [w, h] = [1024, 512],
    xy = ([lon, lat]) => [((lon + 180) / 360) * w, ((90 - lat) / 180) * h];
  c.width = w;
  c.height = h;
  g.fillStyle = "#2a62b8";
  g.fillRect(0, 0, w, h);
  g.fillStyle = "#4f9a52";
  for (const poly of LAND) {
    g.beginPath();
    poly.forEach((p, i) => (i ? g.lineTo(...xy(p)) : g.moveTo(...xy(p))));
    g.closePath();
    g.fill();
  }
  g.strokeStyle = "rgba(255,255,255,.75)";
  g.lineWidth = 3;
  for (const lat of [0, 23.5, -23.5]) {
    g.setLineDash(lat ? [10, 8] : []);
    g.beginPath();
    g.moveTo(0, xy([0, lat])[1]);
    g.lineTo(w, xy([0, lat])[1]);
    g.stroke();
  }
  return new T.CanvasTexture(c);
};
// where a place sits on a ball of radius r whose skin is drawn by earthSkin
const onEarth = (T, lat, lon, r) => {
  const phi = ((lon + 180) / 360) * 2 * Math.PI,
    th = (90 - lat) * DEG;
  return new T.Vector3(-r * Math.cos(phi) * Math.sin(th), r * Math.cos(th), r * Math.sin(phi) * Math.sin(th));
};
const dateName = (d) => {
  const day = new Date(2023, 0, 1 + Math.round(d));
  return `${day.getDate()} ${MONTH_NAMES[day.getMonth()]}`;
};

// ---- Why we have seasons ---------------------------------------------------------------------------------------------
const SEASON_ORBIT = 7; // size of the orbit in the picture
const SEASON_DEC = 354; // day of the year (counting 1 January as 0) of the December solstice, when the orbit angle is 0
const SEASON_CITIES = [
  { name: "Delhi", lat: 28.6, lon: 77.2, color: 0xff9f1c },
  { name: "Sydney", lat: -33.9, lon: 151.2, color: 0xff5fa2 },
];
// hours of daylight at a latitude when the Sun is `dec` degrees north of the equator (0 and 24 at the poles' extremes)
const daylight = (lat, dec) =>
  (24 / Math.PI) * Math.acos(Math.max(-1, Math.min(1, -Math.tan(lat * DEG) * Math.tan(dec * DEG))));
const seasonLine = (dec, tilt) => {
  if (tilt < 1)
    return "There is no lean, so neither end of the Earth ever leans toward the Sun. Every day of the year is the same: no seasons at all.";
  if (dec > 8)
    return "The north end leans toward the Sun. The north has summer: long days and high Sun in Delhi. Sydney, in the south, has winter at the same time.";
  if (dec < -8)
    return "The south end leans toward the Sun. The south has summer: long days and high Sun in Sydney. Delhi, in the north, has winter at the same time.";
  return "Neither end leans toward the Sun right now, so day and night are about equal everywhere (an equinox). Spring is coming to one half and autumn to the other.";
};
SIMS["seasons"] = {
  title: "Why we have seasons",
  run(S) {
    const { T, scene, camera } = S,
      a = SEASON_ORBIT;
    let day = 182, // start on 1 July: the north leans toward the Sun
      tilt = 23.5,
      ecc = 0.0167,
      play = !S.calm,
      numbers = false;
    S.sun.intensity = 0;
    S.ambient.intensity = 0.28;
    const lamp = new T.PointLight(0xffffff, 6, 0, 0);
    scene.add(lamp);
    const sunBall = new T.Mesh(new T.SphereGeometry(1.3, 32, 16), new T.MeshBasicMaterial({ color: 0xffc83d }));
    scene.add(sunBall);
    // the Earth's place for a point in the year: the angle goes once round, the distance follows the orbit's shape
    const spot = (d, e) => {
      const th = ((d - SEASON_DEC) / 365.25) * 2 * Math.PI,
        r = (a * (1 - e * e)) / ((1 + e) * (1 + e * Math.cos(th - 0.22)));
      return new T.Vector3(r * Math.cos(th), 0, -r * Math.sin(th));
    };
    const ring = new T.Line(
      new T.BufferGeometry(),
      new T.LineBasicMaterial({ color: 0x8aa0d0, transparent: true, opacity: 0.6 }),
    );
    const drawRing = () => {
      const pts = [];
      for (let i = 0; i <= 120; i++) pts.push(spot(SEASON_DEC + (i / 120) * 365.25, ecc));
      ring.geometry.setFromPoints(pts);
    };
    scene.add(ring);
    // a leaning ball: a group tipped by the tilt (it never turns with the year), a spinning globe inside, and an axis line
    const lean = (size, opacity) => {
      const g = new T.Group(),
        globe = new T.Mesh(
          new T.SphereGeometry(size, 40, 24),
          opacity
            ? new T.MeshBasicMaterial({ color: 0x9ab8e8, transparent: true, opacity })
            : new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 }),
        ),
        axis = new T.Line(
          new T.BufferGeometry().setFromPoints([new T.Vector3(0, -size * 1.5, 0), new T.Vector3(0, size * 1.5, 0)]),
          new T.LineBasicMaterial({ color: opacity ? 0x9ab8e8 : 0xffffff }),
        );
      g.add(globe, axis);
      scene.add(g);
      return { g, globe };
    };
    const earth = lean(1.2, 0),
      ghosts = [0, 90, 182, 274].map((d) => ({ d: SEASON_DEC + d, ...lean(0.75, 0.3) })),
      ghostNames = ghosts.map((gh) => S.label(dateName(gh.d % 365), [0, 0, 0], 0.7));
    const northPole = S.label("N", [0, 0, 0], 0.7),
      earthName = S.label("Earth", [0, 0, 0], 0.9);
    S.label("Sun", [0, -1.9, 0], 1);
    // the two cities: a dot on the globe, a name, an arrow straight up from the ground and an arrow toward the Sun
    const cities = SEASON_CITIES.map((c) => {
      const dot = new T.Mesh(new T.SphereGeometry(0.07, 12, 8), new T.MeshBasicMaterial({ color: c.color })),
        up = new T.ArrowHelper(new T.Vector3(0, 1, 0), new T.Vector3(), 0.7, 0xffffff, 0.16, 0.1),
        ray = new T.ArrowHelper(new T.Vector3(0, 1, 0), new T.Vector3(), 1.1, 0xffc83d, 0.2, 0.12);
      dot.position.copy(onEarth(T, c.lat, c.lon, 1.2));
      earth.globe.add(dot);
      scene.add(up, ray);
      return { ...c, dot, up, ray, tag: S.label(c.name, [0, 0, 0], 0.7) };
    });
    // the Sun's own view of the Earth, in a corner
    const sunView = new T.PerspectiveCamera(30, 1, 0.1, 100);
    S.inset(sunView, "Seen from the Sun", [0.76, 0.56, 0.22]);
    S.orbit.target.set(0, 0, 0);
    camera.position.set(0, 6.5, 15);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 32;

    const put = () => {
      const p = spot(day, ecc),
        t = tilt * DEG,
        toSun = p.clone().negate().normalize(),
        axisDir = new T.Vector3(Math.sin(t), Math.cos(t), 0),
        dec = Math.asin(Math.max(-1, Math.min(1, axisDir.dot(toSun)))) / DEG;
      earth.g.position.copy(p);
      earth.g.rotation.z = -t;
      earthName.position.copy(p).add(new T.Vector3(0, -2.5, 0));
      northPole.position.copy(p).addScaledVector(axisDir, 2);
      sunView.position.copy(p).multiplyScalar(0.3);
      sunView.lookAt(p);
      ghosts.forEach((gh, i) => {
        const gp = spot(gh.d, ecc);
        gh.g.position.copy(gp);
        gh.g.rotation.z = -t;
        ghostNames[i].position.copy(gp).add(new T.Vector3(0, -1.1, 0));
        gh.g.visible = ghostNames[i].visible = gp.distanceTo(p) > 2;
      });
      let facts = "";
      for (const c of cities) {
        const noon = 90 - Math.abs(c.lat - dec);
        facts += ` ${c.name}: the Sun is ${Math.round(noon)}° up at noon and the day lasts ${daylight(c.lat, dec).toFixed(1)} hours.`;
      }
      const dist = ecc > 0.1;
      S.say(
        `${dateName(day)}. ${seasonLine(dec, tilt)}${numbers ? facts : ""} ${
          dist
            ? "Distance is not the cause. Here the orbit is stretched a lot as a test. Being nearer the Sun warms the whole Earth at once, so it could never give summer to one half and winter to the other at the same time."
            : "Distance is not the cause. The real orbit is almost a circle, and the Earth is nearest the Sun in early January, just when the north is coldest."
        } Not to scale: the real Sun is far bigger and far farther away.`,
      );
      return { p, toSun };
    };
    drawRing();
    let now = put();
    const sync = () => {
      now = put();
      drawRing();
    };
    const dayS = S.slider("Day of the year", [0, 365, day, 1], "", (v) => {
      day = v;
      sync();
    });
    S.buttons([
      [
        play ? "⏸ Pause" : "▶ Play the year",
        (bt) => {
          play = !play;
          bt.textContent = play ? "⏸ Pause" : "▶ Play the year";
        },
      ],
      ["21 June", () => dayS.set(171)],
      ["21 Dec", () => dayS.set(SEASON_DEC)],
    ]);
    const leanS = S.slider("Lean (tilt) of the Earth", [0, 90, tilt, 0.5], "°", (v) => {
      tilt = v;
      sync();
    });
    S.buttons([
      ["No lean", () => leanS.set(0)],
      ["Real lean 23.5°", () => leanS.set(23.5)],
    ]);
    S.toggle("Stretch the orbit (a test of distance)", false, (on) => {
      ecc = on ? 0.45 : 0.0167;
      sync();
    });
    S.toggle("Show numbers (older children)", false, (on) => {
      numbers = on;
      sync();
    });
    S.frame((dt) => {
      if (play && !S.calm) {
        day = (day + dt * 22) % 365;
        dayS.set(day);
      }
      if (!S.calm) earth.globe.rotation.y += dt * 1.2;
      for (const c of cities) {
        const world = c.dot.getWorldPosition(new T.Vector3()),
          upDir = world.clone().sub(now.p).normalize(),
          lit = upDir.dot(now.toSun) > 0.05;
        c.tag.position.copy(world).addScaledVector(upDir, 0.55);
        c.tag.visible = c.up.visible = c.ray.visible = lit;
        c.up.position.copy(world);
        c.up.setDirection(upDir);
        c.ray.position.copy(world);
        c.ray.setDirection(now.toSun);
      }
    });
  },
};

// ---- Newton's mountain -----------------------------------------------------------------------------------------------
const EARTH_KM = 6371; // from the middle of the Earth to its surface
const EARTH_GM = 398600; // how hard the Earth pulls, in km³ per second²
const KM_TO_PICTURE = 4 / EARTH_KM; // the picture is to scale: the Earth is 4 units from middle to surface
const SPEED_UP = 400; // each real second of watching is this many seconds of the ball's flight
const TRAIL_POINTS = 6000;
// what a ball thrown level from height h km at speed v km/s will do: the words, and the time of one lap if it goes round
const flightKind = (h, v) => {
  const r0 = EARTH_KM + h,
    circle = Math.sqrt(EARTH_GM / r0),
    x = (v * v) / (circle * circle),
    lap = (2 * Math.PI * Math.sqrt(Math.pow(r0 / (2 - x), 3) / EARTH_GM)) / 60;
  if (x >= 2)
    return {
      kind: "leaves",
      circle,
      text: "It never comes back. This is at least the escape speed, so it leaves the Earth for ever.",
    };
  if (Math.abs(v - circle) < 0.01 * circle)
    return {
      kind: "circle",
      circle,
      lap,
      text: "It goes round in a circle and keeps falling round the Earth. This is an orbit.",
    };
  if (v < circle && (r0 * x) / (2 - x) <= EARTH_KM)
    return {
      kind: "falls",
      circle,
      text: "Too slow. It curves a little, but the ground gets in the way and it falls back to Earth.",
    };
  return {
    kind: "oval",
    circle,
    lap,
    text: "It goes round the Earth in an oval (an ellipse) and never lands. It is an orbit too. A thing in an oval orbit speeds up when it comes close and slows down when it is far.",
  };
};
SIMS["newtons-mountain"] = {
  title: "Newton's mountain",
  run(S) {
    const { T, scene, camera } = S;
    let h = 800,
      v = 5,
      numbers = false,
      shot = null,
      trails = [];
    S.sun.position.set(8, 6, 12);
    S.ambient.intensity = 0.55;
    const earth = new T.Mesh(
      new T.SphereGeometry(4, 64, 40),
      new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 }),
    );
    // turn the Earth so that the Himalaya (about 28° north, 85° east) is at the top, under the cannon
    earth.quaternion.setFromUnitVectors(onEarth(T, 28, 85, 1).normalize(), new T.Vector3(0, 1, 0));
    const mountain = new T.Mesh(
        new T.ConeGeometry(0.45, 1, 24),
        new T.MeshStandardMaterial({ color: 0xb59a78, roughness: 1 }),
      ),
      cannon = new T.Mesh(
        new T.CylinderGeometry(0.06, 0.09, 0.4, 12),
        new T.MeshStandardMaterial({ color: 0x333a4a, roughness: 0.5 }),
      ),
      ball = new T.Mesh(new T.SphereGeometry(0.1, 16, 12), new T.MeshBasicMaterial({ color: 0xffc83d })),
      topName = S.label("Mountain top", [0, 0, 0], 0.9);
    cannon.rotation.z = -Math.PI / 2;
    scene.add(earth, mountain, cannon, ball);
    S.label("Earth", [0, -1, 4.2], 1);
    S.orbit.target.set(0, -1.5, 0);
    camera.position.set(0, -1.5, 21);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 45;

    const setMountain = () => {
      const top = (EARTH_KM + h) * KM_TO_PICTURE;
      mountain.scale.y = h * KM_TO_PICTURE;
      mountain.position.set(0, 4 + (h * KM_TO_PICTURE) / 2 - 0.05, 0);
      cannon.position.set(0.2, top + 0.05, 0);
      topName.position.set(-1.9, top + 0.5, 0);
    };
    // the line under the picture: what this throw does, then how it ended
    const tell = () => {
      const k = shot.kind;
      S.say(
        `${k.text}${shot.note ? ` ${shot.note}` : ""}${numbers ? ` The speed for a circle here is ${k.circle.toFixed(1)} km every second.${k.lap ? ` One lap takes about ${Math.round(k.lap)} minutes.` : ""}` : ""} The ball is always falling toward the Earth. Sideways speed makes the ground curve away as fast as the ball falls. Not real: no mountain is this tall, so it is imagined to stand above the air, and nothing slows the ball. The mountain and Earth are to scale, but time is sped up about 400 times and the Earth does not spin here.`,
      );
    };
    const dropTrail = (t) => {
      scene.remove(t.line);
      t.geo.dispose();
      t.mat.dispose();
    };
    // a new throw from the mountain top; `keep` leaves the last path on screen, faint, to compare with
    const launch = (keep) => {
      if (shot) {
        if (keep) {
          shot.mat.opacity = 0.3;
          trails.push(shot);
          if (trails.length > 6) dropTrail(trails.shift());
        } else dropTrail(shot);
      }
      const r0 = EARTH_KM + h,
        geo = new T.BufferGeometry().setAttribute(
          "position",
          new T.BufferAttribute(new Float32Array(TRAIL_POINTS * 3), 3),
        ),
        mat = new T.LineBasicMaterial({ color: 0xffd25a, transparent: true, opacity: 1 }),
        line = new T.Group();
      // three lines side by side, so the path is easy to see on a small screen
      for (const [dx, dy] of [
        [0, 0],
        [0.025, 0],
        [0, 0.025],
      ]) {
        const l = new T.Line(geo, mat);
        l.position.set(dx, dy, 0);
        l.frustumCulled = false;
        line.add(l);
      }
      scene.add(line);
      shot = { x: 0, y: r0, vx: v, vy: 0, t: 0, n: 0, line, geo, mat, going: true, note: "" };
      mark(shot);
      shot.kind = flightKind(h, v);
      tell();
    };
    // put the ball where the flight has got to, and add a point to its path
    function mark(s) {
      ball.position.set(s.x * KM_TO_PICTURE, s.y * KM_TO_PICTURE, 0);
      if (s.n < TRAIL_POINTS) {
        s.geo.attributes.position.setXYZ(s.n++, ball.position.x, ball.position.y, 0);
        s.geo.attributes.position.needsUpdate = true;
        s.geo.setDrawRange(0, s.n);
      }
    }
    setMountain();
    S.slider("Mountain height", [200, 2000, h, 50], " km", (m) => {
      h = m;
      setMountain();
      if (shot) launch(false);
    });
    const speedS = S.slider("Launch speed", [0, 12, v, 0.1], " km/s", (m) => {
      v = m;
      launch(false);
    });
    const preset = (f) => () => {
      const circle = Math.sqrt(EARTH_GM / (EARTH_KM + h));
      speedS.set(Math.round(f(circle) * 10) / 10);
    };
    S.buttons([
      ["🔥 Fire again", () => launch(true)],
      ["Falls back", preset((c) => c * 0.6)],
      ["Circle", preset((c) => c)],
    ]);
    S.buttons([
      ["Oval", preset((c) => c * 1.15)],
      ["Escapes", preset((c) => c * Math.SQRT2 * 1.05)],
    ]);
    S.toggle("Show numbers (older children)", false, (on) => {
      numbers = on;
      if (shot) launch(false);
    });
    S.frame((dt) => {
      if (!shot?.going) return;
      const s = shot;
      let left = Math.min(dt, 0.05) * SPEED_UP;
      while (left > 0 && s.going) {
        // one second of flight, kick-drift-kick (the Earth's pull is the only force)
        const pull = () => {
          const r = Math.hypot(s.x, s.y),
            k = -EARTH_GM / (r * r * r);
          return [s.x * k, s.y * k];
        };
        let [ax, ay] = pull();
        s.vx += ax * 0.5;
        s.vy += ay * 0.5;
        s.x += s.vx;
        s.y += s.vy;
        [ax, ay] = pull();
        s.vx += ax * 0.5;
        s.vy += ay * 0.5;
        s.t += 1;
        left -= 1;
        const r = Math.hypot(s.x, s.y);
        if (r <= EARTH_KM) {
          s.x *= EARTH_KM / r;
          s.y *= EARTH_KM / r;
          s.going = false;
          s.note = `It landed after ${Math.round(s.t / 60)} minutes of flight; the path stops where it hit the ground.`;
          tell();
        } else if (r * KM_TO_PICTURE > 30) {
          s.going = false;
          s.note = "It has gone far away and is not coming back.";
          tell();
        }
        if (s.t % 6 === 0 || !s.going) mark(s);
      }
    });
  },
};
