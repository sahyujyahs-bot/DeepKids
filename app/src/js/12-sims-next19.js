/* 3D scenes about what light is, reflection and refraction (list: app/content/3d_sims/batch06.md). Engine and the way a
   scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, life4Name and life4Lift (12-sims-life4.js), and
   the ray bench of 12-sims-light.js (rayBeam, rayDash, rayReflect, rayRefract, rayTrace). Most scenes are drawn flat, facing
   the child, in a space 10 wide and 5 tall, which n19View puts in the top two thirds of the picture. Light is drawn as rays
   (thin straight lines): a good model for mirrors and lenses, though light is also a wave and comes in packets. */

// looks straight at the middle of the scene from `far` away, lifted clear of the text panel (call it after the name tags
// are made, so that they are sized for the view)
const n19View = (S, far = 10.5) => {
  S.camera.position.set(0, 0, far);
  S.orbit.target.set(0, 0, 0);
  S.orbit.minDistance = far * 0.5;
  S.orbit.maxDistance = far * 1.7;
  life4Lift(S);
};
// a flat patch behind the rays (water, sky, a dark bench): its middle [x, y], its size [w, h]
const n19Patch = (S, color, [x, y], [w, h], opacity = 1, z = -0.3) => {
  const patch = new S.T.Mesh(
    new S.T.PlaneGeometry(1, 1),
    new S.T.MeshBasicMaterial({ color, transparent: true, opacity, depthWrite: false }),
  );
  patch.position.set(x, y, z);
  patch.scale.set(w, h, 1);
  S.scene.add(patch);
  return patch;
};
// the dark bench the rays of a scene lie on
const n19Bench = (S) => n19Patch(S, 0x0b1226, [0, 0], [10, 5.3], 0.85, -0.5);
// a ball; one that glows by itself (a star, a spot of light) when `glow`
const n19Ball = (S, color, r, [x, y, z = 0], glow) => {
  const ball = new S.T.Mesh(
    new S.T.SphereGeometry(r, 24, 16),
    glow ? new S.T.MeshBasicMaterial({ color }) : simMat(S.T, color, 0.6),
  );
  ball.position.set(x, y, z);
  S.scene.add(ball);
  return ball;
};
// an eye (a white ball with a dark middle): eye.look(x, y, dx, dy) puts it at a place, looking along a direction
const n19Eye = (S) => {
  const g = new S.T.Group(),
    pupil = new S.T.Mesh(new S.T.SphereGeometry(0.13, 12, 10), new S.T.MeshBasicMaterial({ color: 0x202838 }));
  pupil.position.x = 0.2;
  g.add(new S.T.Mesh(new S.T.SphereGeometry(0.27, 20, 14), simMat(S.T, 0xf4f4f4, 0.5)), pupil);
  S.scene.add(g);
  return {
    look(x, y, dx, dy) {
      g.position.set(x, y, 0);
      g.rotation.z = Math.atan2(dy, dx);
    },
  };
};
// the point `far` along a ray from p in direction d
const n19Along = (p, d, far) => [p[0] + d[0] * far, p[1] + d[1] * far];

/* ---------- what is light? ---------- */
SIMS["romer-late-moon"] = {
  title: "Rømer's late moon",
  run(S) {
    const { T, scene } = S,
      sunX = -3.7,
      r = 1.15, // the Earth's path; Jupiter's is 5.2 times as wide, as in the sky
      jx = sunX + 5.2 * r,
      earth = n19Ball(S, 0x4f9bff, 0.2, [0, 0, 0]),
      light = rayBeam(S, 0xffe680, { arrows: true }),
      path = new T.Mesh(new T.RingGeometry(r - 0.025, r + 0.025, 64), new T.MeshBasicMaterial({ color: 0x8a93a8 }));
    n19Ball(S, 0xffc93c, 0.4, [sunX, 0, 0], true);
    n19Ball(S, 0xd9a066, 0.36, [jx, 0, 0]);
    n19Ball(S, 0xffe08a, 0.11, [jx + 0.62, 0.42, 0], true);
    n19Patch(S, 0x000000, [jx + 0.75, 0], [1.3, 0.72], 0.75);
    path.position.set(sunX, 0, -0.1);
    scene.add(path);
    const earthTag = life4Name(S, "Earth", [0, 0, 0.3], 0.6),
      lightTag = life4Name(S, "Light: 35 min", [0, 0, 0.3], 0.6),
      late = life4Name(S, "Io seen 17 min late", [-0.4, 2.2, 0.3], 0.8);
    life4Name(S, "Sun", [sunX, 0, 0.5], 0.6);
    life4Name(S, "Earth's path", [sunX, -1.6, 0.3], 0.55);
    life4Name(S, "Jupiter", [jx - 0.8, -0.6, 0.3], 0.6);
    life4Name(S, "Io", [jx + 0.62, 0.85, 0.3], 0.6);
    life4Name(S, "Shadow", [jx + 0.9, -0.7, 0.3], 0.55);
    life4Name(S, "Sizes not to scale", [-0.4, -2.3, 0.3], 0.55);
    n19View(S);
    S.slider("Months on", [0, 6.5, 4, 0.5], "", (v) => {
      // the Earth goes from the near side of its path to the far side in about six and a half months (Jupiter, which
      // takes 12 years to go round, is held still)
      const a = (v / 6.5) * Math.PI,
        ex = sunX + r * Math.cos(a),
        ey = r * Math.sin(a),
        far = Math.hypot(jx - ex, ey) / r, // in Sun-to-Earth distances, which light crosses in 8.3 minutes
        wait = Math.round((far - 4.2) * 8.32);
      earth.position.set(ex, ey, 0);
      earthTag.position.set(ex + 0.1, ey + (Math.sin(a) > 0.25 ? 0.5 : -0.5), 0.3);
      light.set([
        [jx + 0.62, 0.42],
        [ex, ey],
      ]);
      lightTag.position.set((jx + ex) / 2, (0.42 + ey) / 2 + 0.45, 0.3);
      lightTag.userData.set(`Light: ${Math.round(far * 8.32)} min`);
      late.userData.set(wait < 1 ? "Io seen on time" : `Io seen ${wait} min late`);
      S.say(
        wait < 2
          ? "Earth is nearest Jupiter. We see the moon Io slip out of Jupiter's shadow right on time, as Ole Rømer timed it in 1676."
          : wait < 14
            ? `Earth is moving away. Io's light now has farther to go, so we see Io come out ${wait} minutes late.`
            : "Io is not late: the light is. It needs about 17 more minutes to cross Earth's path. Light is very fast, but not instant.",
      );
    });
  },
};

// far things, nearest first: name, colour, size drawn, how old their light is, and what to say
const N19_FAR = [
  [
    "Moon",
    0xd9d9d9,
    0.15,
    "1.3 seconds",
    "Moonlight is sunlight that bounced off the Moon. It reaches you 1.3 seconds later.",
  ],
  [
    "Sun",
    0xffc93c,
    0.24,
    "8 minutes",
    "Sunlight on your skin left the Sun 8 minutes ago. Never look straight at the Sun.",
  ],
  [
    "Jupiter",
    0xd9a066,
    0.2,
    "40 minutes",
    "Light from Jupiter takes about 40 minutes: less when Earth is near, more when far.",
  ],
  ["Neptune", 0x5b8cff, 0.17, "4 hours", "Neptune's light left about 4 hours ago, perhaps while you ate breakfast."],
  [
    "Proxima",
    0xff7a5c,
    0.13,
    "4 years",
    "Proxima is the nearest star after the Sun. Its light is 4 years old: how old were you then?",
  ],
  [
    "Sirius",
    0xcfe3ff,
    0.17,
    "9 years",
    "Sirius is the brightest star of the night. You see it as it was almost 9 years ago.",
  ],
  [
    "Pole Star",
    0xfff2b0,
    0.17,
    "400 years",
    "This light left about 400 years ago, around when the Taj Mahal was built. Measurements of the distance still differ.",
  ],
  [
    "Andromeda",
    0xc9b3ff,
    0.25,
    "25 lakh years",
    "This galaxy's light left 25 lakh years ago, before there were people. Looking far away is looking back in time.",
  ],
];
SIMS["old-starlight"] = {
  title: "How old is this light?",
  run(S) {
    const { T, scene } = S,
      home = [-4.3, -1.5],
      spots = N19_FAR.map((_, i) => [-3.2 + i * 1.07, 0.5]),
      beam = rayBeam(S, 0xffe680, { width: 0.05 }),
      pulse = n19Ball(S, 0xfff6c0, 0.14, [0, 0, 0.1], true),
      ring = new T.Mesh(new T.TorusGeometry(0.36, 0.03, 8, 40), new T.MeshBasicMaterial({ color: 0xffffff }));
    let pick = 1,
      trip = 0.6;
    scene.add(ring);
    n19Ball(S, 0x4f9bff, 0.26, [...home, 0]);
    N19_FAR.forEach(([name, color, size], i) => {
      n19Ball(S, color, size, [...spots[i], 0], true);
      life4Name(S, name, [spots[i][0], i % 2 ? 1.75 : 1.1, 0.3], 0.55);
    });
    const pulseTag = life4Name(S, "Arrives now", [0, 0, 0.3], 0.55),
      age = life4Name(S, "Left 25 lakh years ago", [1.2, -1.75, 0.3], 0.8);
    life4Name(S, "Earth", [home[0], home[1] - 0.6, 0.3], 0.6);
    life4Name(S, "Not to scale", [3.6, -0.6, 0.3], 0.55);
    n19View(S);
    const draw = () => {
      const [, , , old, words] = N19_FAR[pick],
        from = spots[pick],
        x = simMix(from[0], home[0], trip),
        y = simMix(from[1], home[1], trip);
      ring.position.set(from[0], from[1], 0);
      beam.set([from, home], 0.7);
      pulse.position.set(x, y, 0.1);
      pulseTag.position.set(trip > 0.85 ? x + 1.5 : x - 0.2, trip > 0.85 ? y + 0.1 : y - 0.45, 0.3);
      pulseTag.userData.set(trip >= 1 ? "Arrives now" : "Light");
      age.userData.set(`Left ${old} ago`);
      S.say(words);
    };
    S.slider("How far", [0, 7, pick, 1], "", (v) => ((pick = v), draw()));
    S.slider("Light's trip", [0, 100, 60, 5], "%", (v) => ((trip = v / 100), draw()));
  },
};

SIMS["sail-on-sunlight"] = {
  title: "Sailing on sunlight",
  run(S) {
    const { T, scene } = S,
      sail = simShape(T, new T.BoxGeometry(0.07, 1, 1), 0xdfe8ff, [0, 0, 0], { metalness: 0.7, roughness: 0.2 }),
      craft = simShape(T, new T.BoxGeometry(0.3, 0.3, 0.3), 0xffb347, [0, 0, 0]),
      sunlight = rayBeam(S, 0xffe680, { arrows: true }),
      bounced = rayBeam(S, 0xffe680, { width: 0.04 }),
      push = simArrow(S, 0xffffff, 0.09),
      sailTag = life4Name(S, "IKAROS-size sail", [0, 0, 0.6], 0.6),
      pushTag = life4Name(S, "Push: 7 rice grains", [0, 0, 0.6], 0.6),
      speed = life4Name(S, "Gained: 3013 km/h", [-0.8, 2.3, 0.3], 0.8);
    let side = 14,
      days = 100;
    scene.add(sail, craft);
    n19Ball(S, 0xffc93c, 0.55, [-4.5, 0, 0], true);
    life4Name(S, "Sun", [-4.5, 0, 0.6], 0.6);
    life4Name(S, "Sunlight", [-3.1, 1.25, 0.3], 0.6);
    life4Name(S, "Sun's pull left out", [-2.9, -2.25, 0.3], 0.55);
    n19View(S);
    const draw = () => {
      // sunlight at the Earth's distance pushes a perfect mirror with 9 millionths of a newton on each square metre;
      // the craft is 300 kg, like IKAROS (Japan, 2010), whose sail was 14 m on a side
      const force = 9.08e-6 * side * side,
        grains = Math.max(1, Math.round(force / 2.45e-4)),
        kmh = Math.round((force / 300) * days * 86400 * 3.6),
        h = 0.6 + side * 0.045,
        x = -1.6 + 5 * Math.sqrt((side * side * days * days) / (1600 * 40000)),
        rows = [-0.35, 0, 0.35].map((k) => k * h);
      sail.position.x = x;
      sail.scale.set(1, h, h);
      craft.position.x = x + 0.32;
      sunlight.segs(
        rows.map((y) => [
          [-3.9, y * 0.4],
          [x - 0.05, y],
        ]),
      );
      bounced.segs(
        rows.map((y) => [
          [x - 0.05, y],
          [x - 1.2, y * 1.5 + 0.25],
        ]),
        0.45,
      );
      push.set(x + 0.55, 0, 0, 0.5 + side * 0.02, 0, 0);
      sailTag.position.set(x, Math.min(h / 2 + 0.5, 1.5), 0.6);
      sailTag.userData.set(side === 14 ? "IKAROS-size sail" : "Mirror sail");
      pushTag.position.set(x + 0.4, -h / 2 - 0.4, 0.6);
      pushTag.userData.set(`Push: ${grains} rice grain${grains > 1 ? "s" : ""}`);
      speed.userData.set(`Gained: ${kmh} km/h`);
      S.say(
        days === 0
          ? "Day 0: sunlight has only just begun to push the sail. Slide the days on."
          : `Sunlight bounces off the mirror sail and pushes as hard as ${grains} rice grain${grains > 1 ? "s weigh" : " weighs"}. The push never stops: after ${days} days the craft has gained ${kmh} km/h.`,
      );
    };
    S.slider("Sail side", [6, 40, side, 2], " m", (v) => ((side = v), draw()));
    S.slider("Days", [0, 200, days, 10], "", (v) => ((days = v), draw()));
  },
};

/* ---------- reflection ---------- */
SIMS["rough-or-smooth"] = {
  title: "Smooth or rough?",
  run(S) {
    const base = -0.9,
      bump = (x) => 0.6 * Math.sin(2.2 * x + 1) + 0.4 * Math.sin(5.1 * x + 2),
      slope = (x) => 1.32 * Math.cos(2.2 * x + 1) + 2.04 * Math.cos(5.1 * x + 2),
      surface = rayBeam(S, 0x9aa3b8, { width: 0.1 }),
      rayIn = rayBeam(S, 0xffe680, { arrows: true }),
      rayOut = rayBeam(S, 0xffa94d, { arrows: true }),
      normals = rayBeam(S, 0xb8c4e8, { width: 0.035 }),
      water = n19Patch(S, 0x3a8fd9, [0, base], [9.6, 0.42], 0.55, -0.1),
      inTag = life4Name(S, "Light in", [0, 0, 0.3], 0.6),
      outTag = life4Name(S, "Light out", [0, 0, 0.3], 0.6),
      normalTag = life4Name(S, "Normal", [0, 0, 0.3], 0.5),
      waterTag = life4Name(S, "Water", [-4, base - 0.5, 0.3], 0.55),
      shine = life4Name(S, "Dull: no shine", [0, 2.3, 0.3], 0.8);
    let bumps = 6,
      tilt = 30,
      wet = false;
    n19Bench(S);
    life4Name(S, "Surface, close up", [2.9, base - 0.75, 0.3], 0.55);
    n19View(S);
    const draw = () => {
      const A = bumps * 0.013,
        a = (tilt * Math.PI) / 180,
        d = [Math.sin(a), -Math.cos(a)],
        top = (x) => (wet ? base + 0.21 : base + A * bump(x)),
        ins = [],
        outs = [],
        marks = [];
      surface.set(Array.from({ length: 97 }, (_, i) => [-4.8 + i * 0.1, base + A * bump(-4.8 + i * 0.1)]));
      water.visible = waterTag.visible = wet;
      for (let i = 0; i < 6; i++) {
        // walk down the ray until it meets the surface, then bounce off the way that spot faces
        const from = n19Along([-2.6 + i * 1.05, base], d, -2.7);
        let p = from;
        while (p[1] > top(p[0])) p = n19Along(p, d, 0.01);
        const m = wet ? 0 : A * slope(p[0]),
          n = [-m / Math.hypot(m, 1), 1 / Math.hypot(m, 1)],
          out = rayReflect(d, n);
        ins.push([from, p]);
        outs.push([p, n19Along(p, out, 1.9)]);
        marks.push(...rayDash(p, n19Along(p, n, 0.7), 0.09, 0.07));
      }
      rayIn.segs(ins);
      rayOut.segs(outs, wet ? 0.65 : 1);
      normals.segs(marks, 0.9);
      inTag.position.set(ins[0][0][0] - 0.2, ins[0][0][1] + 0.35, 0.3);
      outTag.position.set(Math.min(4, outs[5][1][0] + 0.8), outs[5][1][1] - 0.1, 0.3);
      normalTag.position.set(ins[0][1][0] - 0.85, ins[0][1][1] + 0.4, 0.3);
      shine.userData.set(wet || bumps === 0 ? "Mirror shine" : bumps < 4 ? "Soft shine" : "Dull: no shine");
      S.say(
        wet
          ? "Water fills the dents and makes a flat top. Some light bounces off it all one way, which is why a wet road glares at night."
          : bumps === 0
            ? "A smooth surface sends every ray off the same way, so it shines like a mirror. Smooth means bumps far smaller than a wave of light."
            : "Each ray still obeys the rule: angle in equals angle out. But the bumps face different ways, so the light scatters and the surface looks dull.",
      );
    };
    S.slider("Bumps", [0, 10, bumps, 1], "", (v) => ((bumps = v), draw()));
    S.slider("Light angle", [10, 45, tilt, 5], "°", (v) => ((tilt = v), draw()));
    S.toggle("Wet it", wet, (on) => ((wet = on), draw()));
  },
};

SIMS["periscope-two-turns"] = {
  title: "A periscope: two turns",
  run(S) {
    const { T, scene } = S,
      eyeAt = [-3.7, -1.3],
      kiteAt = [3.6, 1.5],
      glass = simMat(T, 0xcfe3ff, 0.15, { metalness: 0.6 }),
      mirrors = [1.5, -1.3].map((y) => ({
        y,
        mesh: simAt(new T.Mesh(new T.BoxGeometry(1.3, 0.09, 0.6), glass), -0.6, y),
      })),
      beam = rayBeam(S, 0xffe680, { arrows: true }),
      eye = n19Eye(S),
      kite = simShape(T, new T.BoxGeometry(0.55, 0.55, 0.05), 0xff5c8a, [...kiteAt, 0]),
      tilts = [45, 45],
      sees = life4Name(S, "Eye sees the kite", [-2.5, 2.35, 0.3], 0.75);
    kite.rotation.z = Math.PI / 4;
    scene.add(
      kite,
      ...mirrors.map((m) => m.mesh),
      simShape(T, new T.BoxGeometry(0.45, 3.1, 0.5), 0xb5673b, [1.6, -0.95, 0]),
      simShape(T, new T.BoxGeometry(0.06, 1.9, 0.5), 0x8a93a8, [-1.12, 0.1, 0]),
      simShape(T, new T.BoxGeometry(0.06, 1.9, 0.5), 0x8a93a8, [-0.08, 0.1, 0]),
    );
    n19Bench(S);
    eye.look(...eyeAt, 1, 0);
    life4Name(S, "Eye", [eyeAt[0], eyeAt[1] - 0.6, 0.3], 0.6);
    life4Name(S, "Kite", [kiteAt[0], kiteAt[1] - 0.65, 0.3], 0.6);
    life4Name(S, "Wall", [1.6, -2.0, 0.6], 0.6);
    life4Name(S, "Top mirror", [-2.3, 1.2, 0.3], 0.55);
    life4Name(S, "Low mirror", [-0.6, -2.05, 0.3], 0.55);
    life4Name(S, "Light", [1.2, 1.9, 0.3], 0.55);
    life4Name(S, "Tube", [-1.6, 0.2, 0.3], 0.5);
    n19View(S);
    const draw = () => {
      const lines = mirrors.map(({ y, mesh }, i) => {
        const a = (tilts[i] * Math.PI) / 180,
          u = [0.65 * Math.cos(a), 0.65 * Math.sin(a)];
        mesh.rotation.z = a;
        return { a: [-0.6 - u[0], y - u[1]], b: [-0.6 + u[0], y + u[1]] };
      });
      const tr = rayTrace([kiteAt[0] - 0.4, kiteAt[1]], [-1, 0], lines, 3.1),
        last = tr.hits[tr.hits.length - 1],
        // how far the last stretch of the beam passes from the eye
        miss = last ? Math.abs((eyeAt[0] - last.at[0]) * last.dout[1] - (eyeAt[1] - last.at[1]) * last.dout[0]) : 9,
        seen = tr.hits.length === 2 && last.dout[0] < 0 && miss < 0.3;
      beam.set(tr.pts);
      sees.userData.set(seen ? "Eye sees the kite" : "Beam misses eye");
      S.say(
        !seen
          ? "The beam misses the eye. Lean both mirrors the same way, at 45°, and the two turns bring the light out level."
          : tilts[0] === 45
            ? "Light from the kite turns twice, once at each mirror, and comes out level again lower down. So the eye sees over the wall."
            : "The two mirrors lean the same way, so the second turn undoes the first. The beam still reaches the eye.",
      );
    };
    S.slider("Top mirror", [25, 65, 45, 1], "°", (v) => ((tilts[0] = v), draw()));
    S.slider("Low mirror", [25, 65, 45, 1], "°", (v) => ((tilts[1] = v), draw()));
  },
};

SIMS["katori-mirror"] = {
  title: "A katori mirror: gather or spread",
  run(S) {
    const vx = 1.6,
      heights = [-1.2, -0.8, -0.4, 0, 0.4, 0.8, 1.2],
      bowl = rayBeam(S, 0xcfe3ff, { width: 0.13 }),
      rayIn = rayBeam(S, 0xffe680, { arrows: true }),
      rayOut = rayBeam(S, 0xffa94d, { width: 0.06 }),
      back = rayBeam(S, 0x9fb4ff, { width: 0.035 }),
      spot = n19Ball(S, 0xffffff, 0.12, [0, 0, 0.1], true),
      spotTag = life4Name(S, "Seems to start", [0, 0, 0.3], 0.6),
      bowlTag = life4Name(S, "Katori: inside", [vx + 0.6, 2.0, 0.3], 0.6),
      does = life4Name(S, "Gathers light", [-2.2, 2.3, 0.3], 0.8);
    let R = 3.4,
      outside = false;
    n19Bench(S);
    life4Name(S, "Light in", [-3.9, 1.55, 0.3], 0.6);
    life4Name(S, "Light out", [-3.9, -1.75, 0.3], 0.6);
    n19View(S);
    const draw = () => {
      // the mirror is part of a circle of radius R: its middle is to the left for the inside of the bowl, to the right
      // for the bulging back
      const cx = outside ? vx + R : vx - R,
        at = (y) => [cx + (outside ? -1 : 1) * Math.sqrt(R * R - y * y), y],
        focus = [outside ? vx + R / 2 : vx - R / 2, 0],
        outs = [],
        dashes = [];
      bowl.set(Array.from({ length: 31 }, (_, i) => at(-1.5 + i * 0.1)));
      for (const y of heights) {
        const p = at(y),
          n = [((outside ? 1 : -1) * (p[0] - cx)) / R, ((outside ? 1 : -1) * p[1]) / R],
          out = rayReflect([1, 0], n);
        outs.push([p, n19Along(p, out, outside ? 2.6 : Math.min(R * 0.5 + 1.3, (p[0] + 4.7) / -out[0]))]);
        if (outside) dashes.push(...rayDash(p, focus, 0.12, 0.1));
      }
      rayIn.segs(heights.map((y) => [[-4.8, y], at(y)]));
      rayOut.segs(outs);
      back.segs(dashes, 0.8);
      spot.position.set(focus[0], focus[1], 0.1);
      spotTag.position.set(focus[0], outside ? -0.5 : -1.75, 0.3);
      spotTag.userData.set(outside ? "Seems to start" : "Focus");
      bowlTag.userData.set(outside ? "Katori: back" : "Katori: inside");
      does.userData.set(outside ? "Spreads light" : "Gathers light");
      S.say(
        outside
          ? "The bulging back spreads the rays. They seem to come from a spot behind the mirror, so a shop's corner mirror shows a wide, small view."
          : "The inside of a steel katori turns the rays in to meet near one spot, the focus. A deeper curve brings it closer. Edge rays miss a little: a real blur.",
      );
    };
    S.slider("Curve", [1, 10, 6, 1], "", (v) => ((R = 5.3 - 0.31 * v), draw()));
    S.toggle("Back of katori", outside, (on) => ((outside = on), draw()));
  },
};

// a child made of a few shapes, facing along x, with one red hand on the side nearest the viewer; `ghost` is the pale
// picture in a mirror
const n19Child = (S, ghost) => {
  const { T } = S,
    g = new T.Group(),
    paint = (color) => simMat(T, color, 0.6, { transparent: ghost, opacity: ghost ? 0.45 : 1, side: T.DoubleSide }),
    part = (geo, color, x, y, z) => g.add(simAt(new T.Mesh(geo, paint(color)), x, y, z)),
    nose = new T.Mesh(new T.ConeGeometry(0.09, 0.3, 12), paint(0xa86a32));
  part(new T.CapsuleGeometry(0.3, 0.6, 6, 14), 0x4f9bff, 0, 0, 0);
  part(new T.SphereGeometry(0.3, 20, 14), 0xc68642, 0, 0.95, 0);
  part(new T.SphereGeometry(0.16, 14, 10), 0xff4d4d, 0.15, 0.3, 0.48);
  part(new T.SphereGeometry(0.16, 14, 10), 0xc68642, 0.15, 0.3, -0.48);
  nose.rotation.z = -Math.PI / 2;
  g.add(simAt(nose, 0.38, 0.95, 0));
  if (ghost) g.scale.x = -1; // a mirror turns front and back round, and nothing else
  S.scene.add(g);
  return g;
};
SIMS["mirror-front-back"] = {
  title: "What a mirror really swaps",
  run(S) {
    const { T, scene, camera, orbit } = S,
      you = n19Child(S, false),
      picture = n19Child(S, true),
      facing = [simArrow(S, 0xffe27a, 0.06), simArrow(S, 0xffe27a, 0.06)],
      yellow = new T.MeshBasicMaterial({ color: 0xffe680 }),
      pale = new T.MeshBasicMaterial({ color: 0x9fb4ff, transparent: true, opacity: 0.6 }),
      rods = [yellow, yellow, pale].map((mat) => new T.Mesh(new T.CylinderGeometry(0.035, 0.035, 1, 8), mat)),
      floor = simShape(T, new T.BoxGeometry(1, 0.05, 1.6), 0x2a3350, [0, -0.72, 0]),
      tags = {
        you: life4Name(S, "You", [0, 0, 0], 0.65),
        picture: life4Name(S, "Picture", [0, 0, 0], 0.65),
        hand1: life4Name(S, "Red hand", [0, 0, 0], 0.55),
        hand2: life4Name(S, "Red hand", [0, 0, 0], 0.55),
        face1: life4Name(S, "Facing", [0, 0, 0], 0.5),
        face2: life4Name(S, "Facing", [0, 0, 0], 0.5),
        far1: life4Name(S, "2.25 steps", [0, 0, 0], 0.55),
        far2: life4Name(S, "2.25 steps", [0, 0, 0], 0.55),
        light: life4Name(S, "Light", [0, 0, 0], 0.5),
      };
    let d = 2.5,
      rays = false;
    scene.add(
      ...rods,
      floor,
      simShape(T, new T.BoxGeometry(0.08, 2.7, 2.4), 0xcfe3ff, [0, 0.6, 0], {
        transparent: true,
        opacity: 0.45,
        metalness: 0.5,
        roughness: 0.2,
      }),
    );
    life4Name(S, "Mirror", [0, 2.25, 0], 0.65);
    camera.position.set(0, 1.6, 10.5);
    orbit.target.set(0, 0.5, 0);
    orbit.minDistance = 6;
    orbit.maxDistance = 16;
    life4Lift(S);
    const draw = () => {
      const hand = new T.Vector3(-d + 0.15, 0.3, 0.48),
        eye = new T.Vector3(-d + 0.25, 1.0, 0.25),
        // the light meets the mirror where the straight line from the hand to the eye's picture crosses it
        k = (d - 0.15) / (2 * d - 0.4),
        meet = new T.Vector3(0, 0.3 + 0.7 * k, 0.48 - 0.23 * k);
      you.position.x = -d;
      picture.position.x = d;
      floor.scale.x = 2 * d + 1.2;
      facing[0].set(-d + 0.6, 0.95, 0, 0.6, 0, 0);
      facing[1].set(d - 0.6, 0.95, 0, -0.6, 0, 0);
      tags.you.position.set(-d, 1.75, 0);
      tags.picture.position.set(d, 1.75, 0);
      tags.hand1.position.set(-d - 0.2, -0.2, 0.7);
      tags.hand2.position.set(d + 0.2, -0.2, 0.7);
      tags.face1.position.set(-d + 0.95, 1.4, 0);
      tags.face2.position.set(d - 0.95, 1.4, 0);
      tags.far1.position.set(-d / 2, -1.1, 0.8);
      tags.far2.position.set(d / 2, -1.1, 0.8);
      tags.far1.userData.set(`${d} steps`);
      tags.far2.userData.set(`${d} steps`);
      tags.light.position.set(-d / 2, 0.15, 0.6);
      rods.forEach((rod) => (rod.visible = rays));
      tags.light.visible = rays;
      simLay(T, rods[0], hand, meet);
      simLay(T, rods[1], meet, eye);
      simLay(T, rods[2], meet, new T.Vector3(d - 0.15, 0.3, 0.48));
      S.say(
        rays
          ? "Light from the red hand bounces off the mirror into your eye. Your eye follows it straight back, so the picture seems as far behind the mirror as you are in front."
          : "Your red hand and its picture are on the same side. Only your nose is turned round: a mirror swaps front and back, not left and right.",
      );
    };
    S.slider("Step back", [2, 3.5, d, 0.25], " steps", (v) => ((d = v), draw()));
    S.toggle("Show light", rays, (on) => ((rays = on), draw()));
  },
};

/* ---------- refraction ---------- */
SIMS["bent-pencil"] = {
  title: "The pencil that looks bent",
  run(S) {
    const floorY = -2.1,
      eyeY = 2.2,
      top = [-1.3, 2.1],
      tip = [0.9, -1.95],
      pencil = rayBeam(S, 0xffb347, { width: 0.15 }),
      hidden = rayBeam(S, 0xffb347, { width: 0.07 }),
      seen = rayBeam(S, 0xffb347, { width: 0.15 }),
      light = rayBeam(S, 0xffe680, { arrows: true }),
      back = rayBeam(S, 0x9fb4ff, { width: 0.035 }),
      water = n19Patch(S, 0x3a8fd9, [0, 0], [3.2, 1], 0.5),
      eye = n19Eye(S),
      eyeTag = life4Name(S, "Eye", [0, 0, 0.3], 0.6),
      liquidTag = life4Name(S, "Water", [-0.9, -1.7, 0.3], 0.6),
      realTag = life4Name(S, "Real tip", [tip[0] + 1.55, tip[1] - 0.1, 0.3], 0.55),
      seenTag = life4Name(S, "Seen tip", [0, 0, 0.3], 0.55),
      lightTag = life4Name(S, "Light", [0, 0, 0.3], 0.55),
      looks = life4Name(S, "Looks straight", [-3.3, 2.2, 0.3], 0.8);
    let depth = 2.6,
      eyeX = 2.2,
      oil = false;
    n19Bench(S);
    rayBeam(S, 0xcfe3ff, { width: 0.07 }).set([
      [-1.6, 1.6],
      [-1.6, floorY],
      [1.6, floorY],
      [1.6, 1.6],
    ]);
    life4Name(S, "Glass", [-2.3, -1.2, 0.3], 0.6);
    n19View(S);
    const draw = () => {
      const n = oil ? 1.47 : 1.33,
        level = floorY + depth,
        wet = depth > 0.3,
        // where the pencil crosses the surface
        k = (top[1] - level) / (top[1] - tip[1]),
        cross = [simMix(top[0], tip[0], k), level],
        // where light from a spot under the surface leaves it to reach the eye (Snell's law, found by halving)
        leaves = (q) => {
          let lo = Math.min(q[0], eyeX),
            hi = Math.max(q[0], eyeX);
          for (let i = 0; i < 30; i++) {
            const x = (lo + hi) / 2,
              under = (x - q[0]) / Math.hypot(x - q[0], level - q[1]),
              over = (eyeX - x) / Math.hypot(eyeX - x, eyeY - level);
            if (n * under > over) hi = x;
            else lo = x;
          }
          return [(lo + hi) / 2, level];
        },
        // where that spot seems to be: straight back along the light that reached the eye, above the real spot
        seems = (q) => {
          const p = leaves(q);
          return Math.abs(eyeX - q[0]) < 0.05
            ? [q[0], level - (level - q[1]) / n]
            : [q[0], level + ((q[0] - p[0]) * (level - eyeY)) / (p[0] - eyeX)];
        },
        out = leaves(tip),
        ghost = wet ? seems(tip) : tip;
      water.visible = liquidTag.visible = wet;
      water.position.y = (floorY + level) / 2;
      water.scale.y = Math.max(depth, 0.01);
      water.material.color.setHex(oil ? 0xe0b83a : 0x3a8fd9);
      liquidTag.userData.set(oil ? "Oil" : "Water");
      pencil.set([top, wet ? cross : tip]);
      hidden.segs(wet ? rayDash(cross, tip, 0.14, 0.12) : null, 0.6);
      seen.set(
        wet
          ? Array.from({ length: 9 }, (_, i) => seems([simMix(cross[0], tip[0], i / 8), simMix(level, tip[1], i / 8)]))
          : null,
      );
      light.set(wet ? [tip, out, [eyeX, eyeY]] : [tip, [eyeX, eyeY]]);
      back.segs(wet ? rayDash(out, ghost, 0.12, 0.1) : null, 0.8);
      eye.look(eyeX, eyeY + 0.2, out[0] - eyeX, level - eyeY);
      eyeTag.position.set(eyeX + 0.75, eyeY + 0.2, 0.3);
      realTag.visible = seenTag.visible = wet;
      seenTag.position.set(ghost[0] - 1.3, ghost[1] + 0.1, 0.3);
      lightTag.position.set((out[0] + eyeX) / 2 + 0.75, (level + eyeY) / 2, 0.3);
      looks.userData.set(wet ? "Looks bent" : "Looks straight");
      S.say(
        wet
          ? `Light from the tip bends as it leaves the ${oil ? "oil" : "water"}. The eye follows it straight back, so the tip seems higher. The pencil is not bent: the light's path is.`
          : "Hardly any water: light from the tip goes straight to the eye, and the pencil looks straight. Pour some water in.",
      );
    };
    S.slider("Water", [0, 3.2, depth, 0.2], "", (v) => ((depth = v), draw()));
    S.slider("Move the eye", [-1, 3.6, eyeX, 0.2], "", (v) => ((eyeX = v), draw()));
    S.toggle("Oil", oil, (on) => ((oil = on), draw()));
  },
};

// what a lens can be made of here: name, and how strongly it bends light (1 for air)
const N19_GLASSES = [
  ["Water", 1.33],
  ["Glass", 1.5],
  ["Diamond", 2.42],
];
SIMS["make-a-lens"] = {
  title: "Make a lens",
  run(S) {
    const x0 = -2.2,
      half = 1.3,
      heights = [-1, -0.65, -0.3, 0.3, 0.65, 1],
      outline = rayBeam(S, 0x9fe8ff, { width: 0.07 }),
      rays = rayBeam(S, 0xffe680, { arrows: true }),
      back = rayBeam(S, 0x9fb4ff, { width: 0.035 }),
      spot = n19Ball(S, 0xffffff, 0.12, [0, 0, 0.1], true),
      spotTag = life4Name(S, "Seems to start", [0, 0, 0.3], 0.6),
      lensTag = life4Name(S, "Diamond lens", [x0, 1.85, 0.3], 0.6),
      does = life4Name(S, "Bulging: gathers", [1.6, 2.3, 0.3], 0.8);
    let R = 2.9,
      glass = N19_GLASSES[1],
      hollow = false;
    n19Bench(S);
    life4Name(S, "Light in", [-4.1, 1.45, 0.3], 0.6);
    n19View(S);
    const draw = () => {
      // each face is part of a circle of radius R. A bulging lens is fat in the middle; a hollow one is thin there
      const sag = R - Math.sqrt(R * R - half * half),
        c1 = hollow ? x0 - 0.1 - R : x0 - sag + R,
        c2 = hollow ? x0 + 0.1 + R : x0 + sag - R,
        face1 = (y) => [c1 + (hollow ? 1 : -1) * Math.sqrt(R * R - y * y), y],
        face2 = (y) => [c2 + (hollow ? -1 : 1) * Math.sqrt(R * R - y * y), y],
        steps = Array.from({ length: 27 }, (_, i) => -half + i * 0.1),
        // the normal at p on a circle whose middle is at [cx, 0], turned to face back against a ray going along d
        normal = (p, cx, d) => {
          const n = [(p[0] - cx) / R, p[1] / R];
          return rayDot(n, d) > 0 ? [-n[0], -n[1]] : n;
        },
        // follows one ray through both faces: its corners, and the way it leaves
        through = (y) => {
          const p1 = face1(y),
            d1 = rayRefract([1, 0], normal(p1, c1, [1, 0]), 1, glass[1]),
            q = [p1[0] - c2, p1[1]],
            b = rayDot(q, d1),
            root = Math.sqrt(Math.max(0, b * b - rayDot(q, q) + R * R)),
            p2 = n19Along(p1, d1, hollow ? -b - root : -b + root),
            d2 = rayRefract(d1, normal(p2, c2, d1), glass[1], 1);
          return { pts: [[-4.8, y], p1, p2], p2, d2 };
        },
        // where a ray near the middle crosses the middle line (in front of a hollow lens, by tracing it back)
        near = through(0.3),
        focus = near.p2[0] - (near.p2[1] * near.d2[0]) / near.d2[1],
        segs = [],
        dashes = [];
      outline.set([...steps.map(face1), ...steps.map(face2).reverse(), face1(-half)]);
      for (const y of heights) {
        const { pts, p2, d2 } = through(y);
        if (d2) pts.push(n19Along(p2, d2, (4.8 - p2[0]) / d2[0]));
        segs.push(...pts.slice(1).map((p, i) => [pts[i], p]));
        if (hollow && d2) dashes.push(...rayDash(p2, [focus, 0], 0.12, 0.1));
      }
      rays.segs(segs);
      back.segs(dashes, 0.8);
      spot.visible = focus < 4.7 && focus > -4.7;
      spot.position.set(focus, 0, 0.1);
      spotTag.position.set(simClamp(focus, -3.7, 3.9), hollow ? -1.75 : -0.5, 0.3);
      spotTag.userData.set(hollow ? "Seems to start" : spot.visible ? "Focus" : "Focus: far off");
      lensTag.userData.set(`${glass[0]} lens`);
      does.userData.set(hollow ? "Hollow: spreads" : "Bulging: gathers");
      S.say(
        hollow
          ? "A hollow lens, thin in the middle, spreads the rays. They seem to start from a spot in front of the lens."
          : glass[0] === "Glass"
            ? "A bulging lens bends the rays in to meet at a focus. More bulge brings the focus nearer. Edge rays cross a little early: a real blur."
            : `Light slows ${glass[0] === "Water" ? "less in water than in glass, so a water lens bends it less and the focus is farther" : "most in diamond, so a diamond lens bends it most and the focus is very near"}.`,
      );
    };
    S.slider("Bulge", [1, 10, 6, 1], "", (v) => ((R = 6.5 - 0.48 * v), draw()));
    const picks = S.buttons(
      N19_GLASSES.map((g) => [
        g[0],
        () => {
          glass = g;
          picks.forEach((b, i) => b.classList.toggle("soft", N19_GLASSES[i] !== glass));
          draw();
        },
      ]),
    );
    picks[1].classList.remove("soft");
    S.toggle("Hollow lens", hollow, (on) => ((hollow = on), draw()));
  },
};

SIMS["two-lens-telescope"] = {
  title: "A telescope from two lenses",
  run(S) {
    const { T, scene } = S,
      front = -3.6,
      f1 = 3,
      slant = -0.07, // light from the top of a far thing comes in sloping down a little
      glassy = { transparent: true, opacity: 0.6, roughness: 0.1 },
      eyeLens = simShape(T, new T.SphereGeometry(1, 24, 16), 0x9fe8ff, [0, 0, 0], glassy),
      frontLens = simShape(T, new T.SphereGeometry(1, 24, 16), 0x9fe8ff, [front, 0, 0], glassy),
      rays = rayBeam(S, 0xffe680, { width: 0.05 }),
      eye = n19Eye(S),
      eyeLensTag = life4Name(S, "Eye lens", [0, 0, 0.3], 0.6),
      eyeTag = life4Name(S, "Eye", [0, 0, 0.3], 0.6),
      bigger = life4Name(S, "3.3 times bigger", [1.4, 2.3, 0.3], 0.8);
    let f2 = 1,
      off = 0;
    n19Bench(S);
    frontLens.scale.set(0.13, 1.3, 0.4);
    scene.add(eyeLens, frontLens);
    rayBeam(S, 0x8a93a8, { width: 0.03 }).segs(rayDash([-4.8, 0], [4.8, 0], 0.15, 0.15), 0.7);
    n19Ball(S, 0xffffff, 0.09, [front + f1, f1 * slant, 0.1], true);
    life4Name(S, "Far light", [-4.2, 1.5, 0.3], 0.6);
    life4Name(S, "Front lens", [front + 0.2, -1.7, 0.3], 0.6);
    life4Name(S, "Tiny picture", [front + f1, -0.75, 0.3], 0.55);
    n19View(S);
    const draw = () => {
      // thin lenses: a ray that meets a lens at height h has its slope changed by h divided by the focal length
      const at = front + f1 + f2 + off,
        end = Math.min(4.1, at + 2.3),
        sharp = Math.abs(off) < 0.03,
        times = +(f1 / f2).toFixed(1),
        // the ray through the middle of the front lens: where it is at the eye
        mid = slant * (at - front),
        eyeY = mid + (slant - mid / f2) * (end - at);
      rays.segs(
        [0.9, 0, -0.9].flatMap((h) => {
          const s1 = slant - h / f1,
            y2 = h + s1 * (at - front),
            s2 = s1 - y2 / f2;
          return [
            [
              [-4.8, h - slant * (front + 4.8)],
              [front, h],
            ],
            [
              [front, h],
              [at, y2],
            ],
            [
              [at, y2],
              [end, y2 + s2 * (end - at)],
            ],
          ];
        }),
      );
      eyeLens.position.x = at;
      eyeLens.scale.set(0.1 + 0.09 / f2, 0.75, 0.4);
      eye.look(end + 0.3, eyeY, -1, 0);
      eyeLensTag.position.set(at, 1.2, 0.3);
      eyeTag.position.set(end + 0.3, eyeY - 0.6, 0.3);
      bigger.userData.set(sharp ? `${times} times bigger` : "Blurry");
      S.say(
        sharp
          ? `The front lens makes a tiny upside-down picture. The eye lens magnifies it: the far thing looks ${times} times bigger, upside down. Nobody is sure who first built one.`
          : "The eye lens is at the wrong distance, so the rays do not leave side by side and the view is blurry. Slide it back.",
      );
    };
    S.slider("Eye lens focus", [0.5, 1.5, f2, 0.1], "", (v) => ((f2 = v), draw()));
    S.slider("Slide eye lens", [-0.5, 0.5, off, 0.05], "", (v) => ((off = v), draw()));
  },
};

SIMS["shimmer-road"] = {
  title: "The shimmering road",
  run(S) {
    const road = -1.6,
      thick = 0.3, // how high the hot air reaches
      eyeX = -4.2,
      ray = rayBeam(S, 0xffe680, { width: 0.06, arrows: true }),
      back = rayBeam(S, 0x9fb4ff, { width: 0.035 }),
      hot = [0, 1, 2].map((i) => n19Patch(S, 0xff8a3c, [0, road + 0.12 + i * 0.24], [10, 0.24], 0, -0.2)),
      puddle = n19Patch(S, 0x9fd8ff, [0, road + 0.03], [1.1, 0.1], 0.95, 0.05),
      eye = n19Eye(S),
      eyeTag = life4Name(S, "Eye", [0, 0, 0.3], 0.6),
      rayTag = life4Name(S, "Light from sky", [3.3, 0, 0.3], 0.55),
      puddleTag = life4Name(S, "Looks like water", [0, road - 0.75, 0.3], 0.55),
      hotTag = life4Name(S, "Hot air", [3.9, road + 0.3, 0.3], 0.55);
    let heat = 50,
      up = 1;
    n19Patch(S, 0x4f9bd9, [0, 0.45], [10, 4.1], 0.45, -0.5);
    n19Patch(S, 0x3a3f4b, [0, road - 0.25], [10, 0.5], 1, -0.1);
    life4Name(S, "Sky", [-1, 2.1, 0.3], 0.6);
    life4Name(S, "Cooler air", [3.7, 1.5, 0.3], 0.55);
    life4Name(S, "Road", [-3.9, road - 0.3, 0.3], 0.55);
    life4Name(S, "Bend drawn big", [-3.4, 2.1, 0.3], 0.55);
    n19View(S);
    const draw = () => {
      // light curves away from the hot, thin air by the road, more sharply the nearer it is. Followed here from the eye
      // back to the sky, along the steepest line that still turns before the road
      const k = ((heat - 25) / 40) * 0.25,
        eyeY = road + up,
        dip = 0.93 * Math.sqrt(2 * k * thick * (1 - Math.exp(-up / thick))),
        pts = [[eyeX, eyeY]],
        spot = dip > 0.01 ? eyeX + up / dip : 99;
      let y = eyeY,
        s = -dip;
      for (let x = eyeX; x < 4.75 && y < 2.4; x += 0.05) {
        s += k * Math.exp(-(y - road) / thick) * 0.05;
        y += s * 0.05;
        pts.push([x + 0.05, y]);
      }
      const seen = spot < 4.3;
      ray.set(pts.reverse());
      hot.forEach((band, i) => (band.material.opacity = ((heat - 25) / 40) * (0.5 - i * 0.15)));
      hotTag.visible = heat > 25;
      back.segs(seen ? rayDash([eyeX, eyeY], [spot, road], 0.14, 0.12) : null, 0.8);
      puddle.visible = puddleTag.visible = seen;
      puddle.position.x = puddleTag.position.x = Math.min(spot, 4.3);
      eye.look(eyeX, eyeY, 1, -dip);
      eyeTag.position.set(eyeX, eyeY + 0.6, 0.3);
      rayTag.position.y = Math.max(pts[0][1] + 0.45, road + 1.2);
      S.say(
        heat === 25
          ? "The road is cool, so the air is even and light goes straight. No shimmer: you just see the road."
          : seen
            ? "Light moves faster in the hot air near the road, so skylight curves gently up to your eye. You see a patch of sky on the road: it looks like water."
            : "The light bends only a little, so the shimmer is far down the road, off this picture. Make the road hotter or bring the eye lower.",
      );
    };
    S.slider("Road heat", [25, 65, heat, 1], "°C", (v) => ((heat = v), draw()));
    S.slider("Eye height", [0.5, 2, up, 0.1], "", (v) => ((up = v), draw()));
  },
};

SIMS["gravity-lens"] = {
  title: "Gravity's lens",
  run(S) {
    const { T, scene } = S,
      home = [-4.6, 0],
      lensX = -2.2,
      starX = 0.2,
      skyAt = [3.35, 0],
      star = n19Ball(S, 0x9fd0ff, 0.14, [starX, 0, 0], true),
      galaxy = n19Ball(S, 0xffe9a8, 0.3, [lensX, 0, 0], true),
      paths = rayBeam(S, 0xffe680, { width: 0.05, arrows: true }),
      back = rayBeam(S, 0x9fb4ff, { width: 0.035 }),
      arcs = [rayBeam(S, 0x9fd0ff, { width: 0.11 }), rayBeam(S, 0x9fd0ff, { width: 0.11 })],
      starTag = life4Name(S, "Far star", [0, 0, 0.3], 0.55),
      seemsTag = life4Name(S, "Seems here", [0, 0, 0.3], 0.5),
      shape = life4Name(S, "Two arcs", [skyAt[0], -1.95, 0.3], 0.7),
      sky = new T.Mesh(new T.CircleGeometry(1.45, 48), new T.MeshBasicMaterial({ color: 0x05070f }));
    let beta = 0.5,
      ring = 0.68;
    galaxy.scale.set(1, 0.6, 0.6);
    sky.position.set(...skyAt, -0.2);
    scene.add(sky);
    n19Bench(S);
    n19Ball(S, 0x4f9bff, 0.2, [...home, 0]);
    n19Ball(S, 0xffe9a8, 0.14, [...skyAt, 0], true).scale.set(1, 0.6, 0.6);
    life4Name(S, "Earth", [home[0] + 0.1, -0.6, 0.3], 0.55);
    life4Name(S, "Heavy galaxy", [lensX, -2.2, 0.3], 0.55);
    life4Name(S, "Bent light", [-3.9, 1.15, 0.3], 0.55);
    life4Name(S, "Seen from Earth", [skyAt[0], 1.85, 0.3], 0.6);
    life4Name(S, "Sketch, not to scale", [-1.8, 2.3, 0.3], 0.5);
    n19View(S);
    const draw = () => {
      // a heavy thing in the way gives two pictures of the star, on a line through it, at these two angles
      // (the rule for a single heavy lump); the pictures are stretched sideways, into a ring when all are in line
      const root = Math.sqrt(beta * beta + 4 * ring * ring),
        angles = [(beta + root) / 2, (beta - root) / 2],
        at = [starX, beta * 1.1],
        inLine = Math.abs(beta) < 0.16,
        wide = inLine ? Math.PI / 2 : Math.asin(Math.min(1, 0.16 / Math.abs(beta))) * 1.6 + 0.12;
      star.position.set(...at, 0);
      starTag.position.set(starX + 0.8, at[1] - 0.35, 0.3);
      seemsTag.position.set(starX + 0.75, angles[0] * 1.1 + 0.1, 0.3);
      paths.segs(
        angles.flatMap((a) => [
          [at, [lensX, a * 0.55]],
          [[lensX, a * 0.55], home],
        ]),
      );
      back.segs(
        angles.flatMap((a) => rayDash([lensX, a * 0.55], [starX, a * 1.1], 0.12, 0.1)),
        0.8,
      );
      arcs.forEach((arc, i) => {
        const far = Math.abs(angles[i]) * 0.75,
          mid = angles[i] > 0 ? Math.PI / 2 : -Math.PI / 2;
        arc.set(
          Array.from({ length: 25 }, (_, j) => {
            const turn = mid - wide + (j / 24) * 2 * wide;
            return [skyAt[0] + far * Math.cos(turn), far * Math.sin(turn)];
          }),
          i ? 0.75 : 1,
        );
      });
      shape.userData.set(inLine ? "A ring!" : "Two arcs");
      S.say(
        inLine
          ? "Star, galaxy and Earth are in one line, so the light comes round every side of the galaxy. From Earth the one star is smeared into a ring."
          : "The heavy galaxy bends space, so the star's light curves round it by two paths. Earth sees two stretched pictures of one star. Glass bends light for a different reason.",
      );
    };
    S.slider("Move the star", [-1.2, 1.2, beta, 0.1], "", (v) => ((beta = v), draw()));
    S.slider("Galaxy mass", [1, 10, 5, 1], "", (v) => ((ring = 0.35 + 0.065 * v), draw()));
  },
};

SIMS["fish-window"] = {
  title: "The fish's round window",
  run(S) {
    const { T, scene } = S,
      top = 1.1,
      edge = (rayCritical(1.33, 1) * Math.PI) / 180, // 49° from straight up: past this, light cannot cross
      fish = new T.Group(),
      tail = new T.Mesh(new T.ConeGeometry(0.2, 0.35, 12), simMat(T, 0xff8a3c, 0.6)),
      body = new T.Mesh(new T.SphereGeometry(1, 20, 14), simMat(T, 0xff8a3c, 0.6)),
      opening = rayBeam(S, 0xffffff, { width: 0.1 }),
      cone = rayBeam(S, 0xb8c4e8, { width: 0.035 }),
      sight = rayBeam(S, 0xffe680, { arrows: true }),
      fishTag = life4Name(S, "Fish", [0, 0, 0.3], 0.6),
      sightTag = life4Name(S, "Light to her eye", [0, 0, 0.3], 0.55),
      sees = life4Name(S, "Sees: mirror", [-3.1, 2.15, 0.3], 0.8);
    let deep = 1.6,
      look = 30;
    body.scale.set(0.42, 0.24, 0.18);
    tail.rotation.z = -Math.PI / 2;
    tail.position.x = -0.5;
    fish.add(body, tail);
    scene.add(fish);
    n19Patch(S, 0x4f9bd9, [0, (top + 2.5) / 2], [10, 2.5 - top], 0.4, -0.5);
    n19Patch(S, 0x1d4e7a, [0, (top - 2.6) / 2], [10, top + 2.6], 0.9, -0.5);
    n19Patch(S, 0x7a6a4a, [0, -2.45], [10, 0.3], 1, -0.4);
    life4Name(S, "Her window", [0, top + 0.4, 0.3], 0.6);
    life4Name(S, "Air", [4.2, top + 0.4, 0.3], 0.6);
    life4Name(S, "Water", [4.1, top - 0.45, 0.3], 0.6);
    life4Name(S, "Pond floor", [-3.6, -2.1, 0.3], 0.55);
    n19View(S);
    const draw = () => {
      const y = top - deep,
        half = deep * Math.tan(edge),
        a = (look * Math.PI) / 180,
        way = [Math.sin(a), Math.cos(a)],
        reach = Math.min(deep / way[1], 4.7 / way[0]), // to the surface, or to the side of the picture
        p = n19Along([0, y], way, reach),
        atTop = p[1] > top - 0.01,
        out = atTop && rayRefract(way, [0, -1], 1.33, 1),
        // the light comes the other way: from the sky, or up from the floor and off the underside of the surface
        from = out
          ? n19Along(p, out, 1.4)
          : atTop
            ? n19Along(p, [way[0], -way[1]], Math.min(2.6, (4.75 - p[0]) / way[0]))
            : p;
      fish.position.set(0, y, 0);
      fishTag.position.set(-0.3, y - 0.5, 0.3);
      opening.set([
        [-half, top],
        [half, top],
      ]);
      cone.segs([...rayDash([0, y], [-half, top], 0.12, 0.1), ...rayDash([0, y], [half, top], 0.12, 0.1)], 0.8);
      sight.set(atTop ? [from, p, [0, y]] : [p, [0, y]]);
      sightTag.position.set(
        Math.min(out ? p[0] / 2 + 1.5 : from[0], 3.2),
        out ? (y + top) / 2 - 0.1 : from[1] - 0.4,
        0.3,
      );
      sees.userData.set(out ? (look > 44 ? "Sees: shore" : "Sees: sky") : "Sees: mirror");
      S.say(
        out
          ? "Light from the whole sky, down to the shore, bends as it enters the water. All of it reaches the fish through one round window, about 97° wide at any depth."
          : "Past 49° from straight up, no light from the air can reach her this way. Outside her window the surface is a mirror, showing her the pond floor.",
      );
    };
    S.slider("Fish depth", [0.6, 2.6, deep, 0.2], "", (v) => ((deep = v), draw()));
    S.slider("She looks", [0, 70, look, 1], "°", (v) => ((look = v), draw()));
  },
};
