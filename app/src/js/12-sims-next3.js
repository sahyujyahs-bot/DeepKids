/* 3D scenes about stargazing and other worlds, third set: the Moon that follows you, a near star's shift, the planets'
   road, a meteor shower's one point, the Moon's 27 stations, the wandering pole, twinkling, the faint star that comes back
   when you look beside it, the zone where water can be liquid, three rocky worlds, the wind that strips air, small worlds
   cooling first, the twilight ring, and the fingerprints of gases in starlight (lists: app/content/3d_sims/batch08.md).
   Engine: 12-sim-engine.js. Pieces from other files: sp2Ball, sp2Sun, sp2View, sp2Round and sp2Run (12-sims-space2.js);
   spaceDots, spaceGlow, spaceRing, spaceStars and spacePlay (12-sims-space.js); sunSlider (12-sims-sunsky.js); dateName
   and earthSkin (12-sims-seasons.js); life4Name (12-sims-life4.js). */

// ---- Pieces every scene here shares ------------------------------------------------------------------------------------
// a name tag sized for a view `d` away, so that it reads the same near and far
const n3Tag = (S, text, at, d) => life4Name(S, text, at, 0.065 * d);
// a thin line through points (moved later with line.geometry.setFromPoints)
const n3Line = (T, pts, color, opacity = 1) => {
  const line = new T.Line(
    new T.BufferGeometry().setFromPoints(pts),
    new T.LineBasicMaterial({ color, transparent: opacity < 1, opacity }),
  );
  line.frustumCulled = false;
  return line;
};

// ---- Does the Moon follow you? (sky.stargazing) ----------------------------------------------------------------------
const FOLLOW_START = -2; // where the walk starts (the walker goes 4 m along)
// what the walker passes: name, across, how far ahead (m), and how high its name floats
const FOLLOW_THINGS = [
  ["Lamp post", 0, 5, 2.9],
  ["Hut", 7, 20, 3.3],
  ["Hill", -22, 90, 14],
  ["Moon far away", -20, 300, 52],
];
SIMS["moon-follows"] = {
  title: "Does the Moon follow you?",
  run(S) {
    const { T, scene, camera, orbit } = S,
      solid = (geo, color, [x, y, z]) => scene.add(simShape(T, geo, color, [x, y, z])),
      moon = new T.Mesh(new T.SphereGeometry(8, 24, 12), new T.MeshBasicMaterial({ color: 0xf3ecd0 }));
    scene.background = new T.Color(0x1d2b58);
    S.ambient.intensity = 1.6;
    solid(new T.PlaneGeometry(700, 700).rotateX(-Math.PI / 2), 0x2f4a33, [0, 0, 0]);
    solid(new T.CylinderGeometry(0.06, 0.09, 2.3, 10), 0x4a4f5c, [0, 1.15, -5]);
    scene.add(
      simAt(new T.Mesh(new T.SphereGeometry(0.3, 16, 12), new T.MeshBasicMaterial({ color: 0xffe08a })), 0, 2.3, -5),
    );
    solid(new T.BoxGeometry(2.4, 2, 2.4), 0xe0b184, [7, 1, -20]);
    solid(new T.ConeGeometry(2.3, 1.4, 4).rotateY(Math.PI / 4), 0xa6492d, [7, 2.7, -20]);
    solid(new T.ConeGeometry(34, 12, 24), 0x3e5d46, [-22, 6, -90]);
    moon.position.set(-20, 36, -300);
    scene.add(moon, spaceStars(T, 500));
    const tags = FOLLOW_THINGS.map(([name, x, z, up]) => n3Tag(S, name, [x, up, -z], z)),
      angle = (x, [, tx, tz]) => (Math.atan2(tx - x, tz) * 180) / Math.PI;
    let at = FOLLOW_START + 0.5,
      degrees = false;
    camera.position.set(at, 1.6, 0);
    orbit.target.set(at, 1.44, -1);
    orbit.minDistance = orbit.maxDistance = camera.position.distanceTo(orbit.target);
    const show = () => {
      FOLLOW_THINGS.forEach((t, i) => {
        const moved = Math.abs(angle(at, t) - angle(FOLLOW_START, t));
        tags[i].userData.set(degrees ? `${i === 3 ? "Moon" : t[0]} ${+moved.toFixed(moved < 1 ? 1 : 0)}°` : t[0]);
      });
      S.say(
        `You walked ${+(at - FOLLOW_START).toFixed(1)} m. The lamp post slid a lot, the hut less, the hill hardly at all, and the Moon not at all: far things seem to follow you.`,
      );
    };
    S.slider("Walk", [FOLLOW_START, FOLLOW_START + 4, at, 0.05], " m", (v) => {
      // the view moves with the walker and keeps whatever turn the child gave it
      camera.position.x += v - at;
      orbit.target.x += v - at;
      at = v;
      show();
    });
    S.toggle("Show degrees", false, (on) => {
      degrees = on;
      show();
    });
  },
};

// ---- A near star seems to shift (sky.stargazing) ---------------------------------------------------------------------
const SHIFT_ORBIT = 1.3; // how far the Earth goes from the Sun (drawn far too big, so the shift can be seen)
const SHIFT_RING = 8; // how far the faraway stars are drawn
SIMS["star-shift"] = {
  title: "A near star seems to shift",
  run(S) {
    const { T, scene } = S,
      dice = simRandom(9),
      earth = sp2Ball(T, 0.2, 0x3f8cff),
      near = sp2Ball(T, 0.28, 0xfff1b0, true),
      seen = sp2Ball(T, 0.22, 0xff8a3d, true),
      look = n3Line(T, [new T.Vector3(), new T.Vector3()], 0xffd76a),
      trail = spaceDots(T, new Array(75).fill(0), 0.3, 0xff8a3d),
      far = [];
    for (let i = 0; i < 46; i++) {
      const a = (dice() - 0.5) * 1.9,
        r = SHIFT_RING + (dice() - 0.5) * 0.5;
      far.push(r * Math.sin(a), (dice() - 0.5) * 0.5, -r * Math.cos(a));
    }
    trail.frustumCulled = false;
    near.add(spaceGlow(T, 0xffe9a0, 1.5));
    sp2Sun(S, 0.35);
    scene.add(
      earth,
      near,
      seen,
      look,
      trail,
      spaceRing(T, SHIFT_ORBIT, 0x3f8cff, 0.6),
      spaceDots(T, far, 0.35, 0xdfe6ff),
    );
    n3Tag(S, "Sun", [0, 0.5, -0.7], 14);
    n3Tag(S, "Faraway stars", [5.6, 0.5, -6.9], 17);
    n3Tag(S, "Not to scale!", [-4.6, 0.3, -1.2], 14);
    const earthTag = n3Tag(S, "Earth", [0, 0, 0], 14),
      nearTag = n3Tag(S, "Near star", [0, 0, 0], 14),
      seenTag = n3Tag(S, "Seems here", [0, 0, 0], 14);
    sp2View(S, [0, 0, -3.6], [0, 11, 6.5], 7, 26);
    let day = 0,
      dist = 3.8;
    const draw = () => {
      const a = (day / 365) * Math.PI * 2,
        [ex, , ez] = sp2Round(SHIFT_ORBIT, a),
        to = (ex2, ez2) => {
          // where the sight line from the Earth through the near star meets the ring of faraway stars
          const ux = -ex2,
            uz = -dist - ez2,
            len = Math.hypot(ux, uz),
            [dx, dz] = [ux / len, uz / len],
            b = ex2 * dx + ez2 * dz,
            t = -b + Math.sqrt(b * b - (ex2 * ex2 + ez2 * ez2 - SHIFT_RING ** 2));
          return new T.Vector3(ex2 + t * dx, 0, ez2 + t * dz);
        },
        hit = to(ex, ez);
      earth.position.set(ex, 0, ez);
      near.position.set(0, 0, -dist);
      seen.position.copy(hit);
      look.geometry.setFromPoints([earth.position, hit]);
      // the faint orange dots show where the near star seems to be at other times of the year
      for (let i = 0; i < 25; i++) {
        const [x, , z] = sp2Round(SHIFT_ORBIT, (i / 25) * Math.PI * 2);
        to(x, z).toArray(trail.geometry.attributes.position.array, i * 3);
      }
      trail.geometry.attributes.position.needsUpdate = true;
      earthTag.position.set(ex + 0.1, 0.5, ez + 0.7);
      nearTag.position.set(0, 0.6, -dist + 0.9);
      seenTag.position.set(hit.x * 1.08, 0.6, hit.z - 0.9);
      const side = hit.x < -0.8 ? "left of" : hit.x > 0.8 ? "right of" : "in the middle of";
      S.say(
        `${dateName(day)}: the near star seems ${side} the faraway stars (orange dot). Six months later it is on the other side. Real shifts are tiny.`,
      );
    };
    const slider = sunSlider(S, "Time of year", [0, 364, day, 1], dateName, (v) => {
      day = v;
      draw();
    });
    S.slider("How far the star", [2.6, 6, dist, 0.1], "", (v) => {
      dist = v;
      draw();
    });
    sp2Run(S, slider, () => day, 30, 365, true);
  },
};

// ---- The planets' road (sky.stargazing) --------------------------------------------------------------------------------
// each planet: name, how far from the Sun (drawn), days for a lap, where it is on day 0, how its path tilts (degrees) and
// the direction of the tilt, colour
const ROAD_PLANETS = [
  ["Venus", 2.2, 224.7, 1.1, 3.4, 0.7, 0xf0d28a],
  ["Earth", 3.1, 365.25, 4.2, 0, 0, 0x3f8cff],
  ["Mars", 4.6, 687, 2.2, 1.85, 2.1, 0xd9683f],
];
SIMS["planets-road"] = {
  title: "The planets all stay on one road",
  run(S) {
    const { T, scene } = S,
      DEG = Math.PI / 180,
      tilts = ROAD_PLANETS.map(([, , , , tilt, node]) =>
        new T.Quaternion().setFromAxisAngle(new T.Vector3(Math.cos(node), 0, Math.sin(node)), tilt * DEG),
      ),
      balls = ROAD_PLANETS.map(([, , , , , , color], i) => {
        const ball = sp2Ball(T, i === 1 ? 0.2 : 0.17, color),
          ring = spaceRing(T, ROAD_PLANETS[i][1], color, 0.7);
        ring.quaternion.copy(tilts[i]);
        scene.add(ball, ring);
        return ball;
      }),
      tags = ROAD_PLANETS.map(([name]) => n3Tag(S, name, [0, 0, 0], 15)),
      toSun = n3Line(T, [new T.Vector3(), new T.Vector3()], 0xffd76a),
      toVenus = n3Line(T, [new T.Vector3(), new T.Vector3()], 0xffffff, 0.8),
      slab = new T.Mesh(
        new T.CylinderGeometry(5.4, 5.4, 1.6, 64, 1, true),
        new T.MeshBasicMaterial({
          color: 0xffd37a,
          transparent: true,
          opacity: 0.12,
          side: T.DoubleSide,
          depthWrite: false,
        }),
      ),
      flat = new T.Mesh(
        new T.RingGeometry(0.8, 5.4, 64).rotateX(-Math.PI / 2),
        new T.MeshBasicMaterial({
          color: 0xffd37a,
          transparent: true,
          opacity: 0.07,
          side: T.DoubleSide,
          depthWrite: false,
        }),
      );
    sp2Sun(S, 0.5);
    scene.add(toSun, toVenus, slab, flat);
    n3Tag(S, "Sun", [0, -0.95, 0.4], 15);
    n3Tag(S, "The road", [0, 1.5, -5.4], 17);
    let day = 120;
    const draw = () => {
      const at = ROAD_PLANETS.map(([, r, lap, start], i) => {
        const [x, , z] = sp2Round(r, start + (day / lap) * Math.PI * 2),
          p = new T.Vector3(x, 0, z).applyQuaternion(tilts[i]);
        balls[i].position.copy(p);
        tags[i].position.set(p.x, p.y + (i === 1 ? 1.05 : 0.55), p.z + 0.4);
        return p;
      });
      toSun.geometry.setFromPoints([at[1], new T.Vector3()]);
      toVenus.geometry.setFromPoints([at[1], at[0]]);
      const away = (p) => Math.round(new T.Vector3().sub(at[1]).angleTo(p.clone().sub(at[1])) / DEG);
      S.say(
        `Venus is ${away(at[0])}° from the Sun in our sky and never goes past about 47°. Mars can be anywhere. Look from the side: every planet stays in one thin road.`,
      );
    };
    const slider = S.slider("Days passing", [0, 700, day, 1], "", (v) => {
      day = v;
      draw();
    });
    S.buttons([
      ["From above", () => sp2View(S, [0, 0, 0], [0, 12, 4], 5, 24)],
      ["From the side", () => sp2View(S, [0, 0, 0], [0, 0.4, 13], 5, 24)],
    ]);
    sp2View(S, [0, 0, 0], [0, 6.5, 11.5], 5, 24);
    sp2Run(S, slider, () => day, 30, 700, true);
  },
};

// ---- A meteor shower comes from one point (sky.stargazing) ---------------------------------------------------------------
const METEOR_TRACKS = 21;
const METEOR_FROM = -30; // where the tracks start (they run towards +z, towards the child)
const METEOR_LEN = 32;
SIMS["meteor-point"] = {
  title: "A meteor shower comes from one point",
  run(S) {
    const { T, scene, camera, orbit } = S,
      dice = simRandom(21),
      spots = Array.from({ length: METEOR_TRACKS }, () => {
        const a = dice() * 6.2832,
          r = 3.6 * Math.sqrt(dice());
        return [r * Math.cos(a), r * Math.sin(a), dice()];
      }),
      lines = new T.LineSegments(
        new T.BufferGeometry().setFromPoints(
          spots.flatMap(([x, y]) => [new T.Vector3(x, y, METEOR_FROM), new T.Vector3(x, y, METEOR_FROM + METEOR_LEN)]),
        ),
        new T.LineBasicMaterial({ color: 0x6f86c9, transparent: true, opacity: 0.55 }),
      ),
      streaks = new T.InstancedMesh(
        new T.CylinderGeometry(0.07, 0.03, 2.6, 6).rotateX(Math.PI / 2),
        new T.MeshBasicMaterial({ color: 0xffe6b0 }),
        METEOR_TRACKS,
      ),
      radiant = spaceGlow(T, 0xfff0a0, 9),
      tape = new T.Matrix4(),
      radiantTag = n3Tag(S, "Radiant", [0, 4.5, -60], 70),
      sideTag = n3Tag(S, "Side by side", [0, 4.6, -12], 26);
    radiant.position.set(0, 0, -60);
    n3Tag(S, "Meteor tracks", [0, -3.8, -6], 26);
    scene.add(lines, streaks, radiant, spaceStars(T, 150));
    let turn = 35,
      clock = 0.3;
    const place = () => {
      spots.forEach(([x, y, phase], i) => {
        tape.makeTranslation(x, y, METEOR_FROM + ((clock * 0.35 + phase) % 1) * METEOR_LEN);
        streaks.setMatrixAt(i, tape);
      });
      streaks.instanceMatrix.needsUpdate = true;
    };
    const aim = () => {
      const a = (turn * Math.PI) / 180;
      // the view looks at the middle of the tracks from the side (0°) round to straight along them (90°); the picture is
      // lifted a little so the radiant sits in the top part
      camera.position.set(26 * Math.cos(a), 1.5 * Math.cos(a), -14 + 26 * Math.sin(a));
      orbit.target.set(0, -2.2, -14);
      radiant.visible = radiantTag.visible = turn > 55;
      sideTag.visible = turn < 40;
      S.say(
        turn > 75
          ? "Looking straight along the paths, all the tracks seem to spread out from one spot, the radiant. They are really side by side."
          : turn < 30
            ? "From the side, the tracks are really parallel, side by side like railway lines. Turn to look along them."
            : "Turn further: the tracks begin to look as if they spread from one point far away.",
      );
    };
    orbit.minDistance = 12;
    orbit.maxDistance = 40;
    S.slider("Look along the tracks", [0, 90, turn, 1], "°", (v) => {
      turn = v;
      aim();
    });
    place();
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      place();
    });
  },
};

// ---- The Moon's 27 stations (sky.stargazing) -------------------------------------------------------------------------------
// the nakshatras, named by Indian sky-watchers long ago, in the order the Moon meets them
const NAKSHATRAS = [
  "Ashwini",
  "Bharani",
  "Krittika",
  "Rohini",
  "Mrigashira",
  "Ardra",
  "Punarvasu",
  "Pushya",
  "Ashlesha",
  "Magha",
  "Purva Phalguni",
  "Uttara Phalguni",
  "Hasta",
  "Chitra",
  "Swati",
  "Vishakha",
  "Anuradha",
  "Jyeshtha",
  "Mula",
  "Purva Ashadha",
  "Uttara Ashadha",
  "Shravana",
  "Dhanishta",
  "Shatabhisha",
  "Purva Bhadrapada",
  "Uttara Bhadrapada",
  "Revati",
];
const NAKS_LAP = 27.32; // days for the Moon to go once round against the stars
const NAKS_RING = 4.2;
const NAKS_ORBIT = 1.7;
SIMS["moon-stations"] = {
  title: "The Moon's 27 stations",
  run(S) {
    const { T, scene } = S,
      earth = sp2Ball(T, 0.5, 0x3f8cff),
      moon = sp2Ball(T, 0.22, 0xe8e8e0, true),
      mark = sp2Ball(T, 0.16, 0xffc83d, true),
      pointer = n3Line(T, [new T.Vector3(), new T.Vector3()], 0xffd76a),
      dots = [],
      step = Math.PI * 2 * (1 / 27);
    for (let k = 0; k < 27; k++) {
      const [x, , z] = sp2Round(NAKS_RING, (k + 0.5) * step);
      dots.push(x, 0, z);
    }
    mark.add(spaceGlow(T, 0xffc83d, 1.1));
    scene.add(earth, moon, mark, pointer, spaceRing(T, NAKS_ORBIT, 0xaab4d0, 0.5), spaceDots(T, dots, 0.32, 0xbfd0ff));
    n3Tag(S, "Earth", [0, 0.5, 0.75], 14);
    const moonTag = n3Tag(S, "Moon", [0, 0, 0], 14),
      stationTag = n3Tag(S, "", [0, 0, 0], 14);
    n3Tag(S, "27 stations", [-3.7, 0, -3.5], 14);
    S.ambient.intensity = 1.5;
    sp2View(S, [0, 0, 0.2], [0, 12.5, 8.2], 8, 24);
    let day = 5;
    const draw = () => {
      const a = (day / NAKS_LAP) * Math.PI * 2,
        k = Math.min(26, Math.floor(day / (NAKS_LAP / 27))),
        [mx, , mz] = sp2Round(NAKS_ORBIT, a),
        [sx, , sz] = sp2Round(NAKS_RING, (k + 0.5) * step),
        [tx, , tz] = sp2Round(NAKS_RING + 1.3, (k + 0.5) * step);
      moon.position.set(mx, 0, mz);
      mark.position.set(sx, 0, sz);
      pointer.geometry.setFromPoints([earth.position, mark.position]);
      moonTag.position.set(mx * 1.2, 0.5, mz * 1.2 + 0.4);
      stationTag.position.set(tx, 0.4, tz);
      stationTag.userData.set(NAKSHATRAS[k]);
      S.say(
        `Day ${Math.floor(day)}: the Moon is at ${NAKSHATRAS[k]}, station ${k + 1} of 27. Indian sky-watchers named these stations long ago; the Moon rests at a new one each night.`,
      );
    };
    const slider = S.slider("Day of the lap", [0, NAKS_LAP - 0.01, day, 0.05], "", (v) => {
      day = v;
      draw();
    });
    sp2Run(S, slider, () => day, 1.6, NAKS_LAP, true);
  },
};

// ---- The wandering pole (sky.stargazing) ---------------------------------------------------------------------------------
const POLE_LAP = 25772; // years for the Earth's lean to turn once round
const POLE_TILT = (23.44 * Math.PI) / 180;
const POLE_SKY = 9; // how far the sky is drawn
// the stars the pole points near at some time: name, the year it points nearest, how it is written on the picture
const POLE_STARS = [
  ["Thuban", -2700],
  ["Dhruva (Polaris)", 2100],
  ["Alderamin", 7500],
  ["Abhijit (Vega)", 13700],
];
SIMS["wandering-pole"] = {
  title: "The wandering pole",
  run(S) {
    const { T, scene } = S,
      // where the axis points on the sky for a year (Polaris stands at the start of the circle, at angle 0)
      aim = (year) => {
        const a = ((year - 2100) / POLE_LAP) * Math.PI * 2;
        return new T.Vector3(Math.sin(POLE_TILT) * Math.cos(a), Math.cos(POLE_TILT), Math.sin(POLE_TILT) * Math.sin(a));
      },
      tip = (v) => v.clone().multiplyScalar(POLE_SKY),
      spin = new T.Group(),
      globe = new T.Mesh(new T.SphereGeometry(0.8, 32, 20), new T.MeshBasicMaterial({ map: earthSkin(T) })),
      axis = new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 8), new T.MeshBasicMaterial({ color: 0xffc83d })),
      point = sp2Ball(T, 0.2, 0xff8a3d, true),
      way = n3Line(
        T,
        Array.from({ length: 97 }, (_, i) => tip(aim(2100 + (i / 96) * POLE_LAP))),
        0x8aa0d0,
        0.8,
      ),
      up = new T.Vector3(0, 1, 0);
    spin.add(globe);
    point.add(spaceGlow(T, 0xff8a3d, 1.1));
    // faint stars all round, and the bright ones the pole passes
    scene.add(spin, axis, point, way, spaceStars(T, POLE_SKY));
    POLE_STARS.forEach(([name, year]) => {
      const spot = tip(aim(year)),
        glow = spaceGlow(T, 0xfff1c4, 0.9);
      glow.position.copy(spot);
      scene.add(glow);
      // the name sits outside the circle, so it stays clear of the orange point
      n3Tag(S, name, [spot.x * 1.3, spot.y + 0.3, spot.z * 1.3 - 0.2], 18);
    });
    n3Tag(S, "Earth", [0, -1.3, 0], 18);
    n3Tag(S, "Path of the pole", [0, POLE_SKY * Math.cos(POLE_TILT), 0], 18);
    const pointTag = n3Tag(S, "Axis points here", [0, 0, 0], 18);
    sp2View(S, [0, 4.4, 0], [0, 24, 13], 8, 40);
    let year = 2025;
    const draw = () => {
      const ax = aim(year),
        spot = tip(ax),
        near = POLE_STARS.find(([, y]) => Math.abs(y - year) < 700);
      spin.quaternion.setFromUnitVectors(up, ax);
      simLay(T, axis, ax.clone().multiplyScalar(-1.3), spot);
      point.position.copy(spot);
      pointTag.position.set(spot.x * 0.62, spot.y - 0.5, spot.z * 0.62 + 0.3);
      S.say(
        `${near ? `The axis points almost at ${near[0]}.` : "The axis points at empty sky: no bright Pole Star."} Earth wobbles like a slowing top: one wobble takes about 25,800 years.`,
      );
    };
    const slider = sunSlider(
      S,
      "Year",
      [-4000, 16000, year, 50],
      (y) => (y < 0 ? `${-y} BCE` : `${y}`),
      (v) => {
        year = v;
        draw();
      },
    );
    const play = spacePlay(S, false);
    S.frame((dt) => {
      if (S.calm) return;
      globe.rotation.y += dt * 1.2;
      if (play.on) slider.set(year + dt * 1500 > 16000 ? -4000 : year + dt * 1500);
    });
  },
};

// ---- Twinkle or steady (sky.stargazing) ------------------------------------------------------------------------------------
const TWINKLE_DOTS = 40; // a planet is a little disc, drawn as many dots of light
SIMS["twinkle-steady"] = {
  title: "Twinkling star, steady planet",
  run(S) {
    const { T, scene } = S,
      dice = simRandom(4),
      phase = Array.from({ length: TWINKLE_DOTS + 1 }, () => dice() * 6.2832),
      disc = Array.from({ length: TWINKLE_DOTS }, (_, i) => {
        const r = 0.85 * Math.sqrt((i + 0.5) / TWINKLE_DOTS),
          a = i * 2.39996; // dots spread evenly like seeds in a flower
        return [r * Math.cos(a), r * Math.sin(a)];
      }),
      star = spaceDots(T, [0, 0, 0], 2, 0xe6efff),
      planet = spaceDots(T, new Array(TWINKLE_DOTS * 3).fill(0), 0.7, 0xffd9a8),
      airs = Array.from({ length: 5 }, (_, i) => {
        const line = n3Line(
          T,
          Array.from({ length: 40 }, () => new T.Vector3()),
          0xff9a5a,
          0.55,
        );
        line.userData.y = 1.1 - i * 0.35;
        scene.add(line);
        return line;
      }),
      atStar = new T.Vector3(-2.5, 2.7, 0),
      atPlanet = new T.Vector3(2.5, 2.7, 0);
    star.frustumCulled = planet.frustumCulled = false;
    scene.add(star, planet);
    S.camera.position.set(0, 0.7, 11);
    S.orbit.target.set(0, 0.7, 0);
    S.orbit.enableRotate = false;
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 14;
    n3Tag(S, "Star: one dot", [-2.5, 3.9, 0], 11);
    n3Tag(S, "Planet: a disc", [2.5, 3.9, 0], 11);
    n3Tag(S, "Wobbly air", [0, 1.75, 0], 11);
    const verdict = [n3Tag(S, "", [-2.5, 1.65, 0], 11), n3Tag(S, "", [2.5, 1.65, 0], 11)];
    let wobble = 0.5,
      now = 0;
    // a little shake that never repeats quickly: a mix of two waves, different for each dot
    const shake = (i, t, k) => (Math.sin(t * 7.3 + phase[i] * k) + Math.sin(t * 12.1 + phase[i] * 2.3 * k)) / 2;
    const draw = () => {
      const put = (pts, base, dx, dy, k) => pts.geometry.attributes.position.setXYZ(k, base.x + dx, base.y + dy, 0);
      put(star, atStar, wobble * 0.55 * shake(0, now, 1), wobble * 0.55 * shake(0, now, 1.7), 0);
      star.material.opacity = 1 - 0.65 * wobble * (0.5 + 0.5 * shake(0, now * 1.3, 1));
      disc.forEach(([x, y], i) => {
        put(planet, atPlanet, x + wobble * 0.18 * shake(i + 1, now, 1), y + wobble * 0.18 * shake(i + 1, now, 1.7), i);
      });
      for (const a of [star, planet]) a.geometry.attributes.position.needsUpdate = true;
      for (const line of airs)
        line.geometry.setFromPoints(
          Array.from(
            { length: 40 },
            (_, i) =>
              new T.Vector3(
                -5 + (i / 39) * 10,
                line.userData.y + wobble * 0.22 * Math.sin(i * 0.7 + now * 5 + line.userData.y * 9),
                0,
              ),
          ),
        );
      verdict[0].userData.set(wobble > 0.15 ? "Twinkles!" : "Steady");
      verdict[1].userData.set("Steady");
      S.say(
        wobble < 0.1
          ? "Still air: the star and the planet both shine steadily. Slide the wobble up, like the shimmer above a hot tawa."
          : "The wobbling air bends the star's one thin thread of light, so it flickers. The planet's many threads jiggle apart, so it stays steady.",
      );
    };
    S.slider("Wobble of the air", [0, 1, wobble, 0.01], "", (v) => {
      wobble = v;
      draw();
    });
    if (S.calm) S.buttons([["Another moment", () => ((now += 0.37), draw())]]);
    S.frame((dt) => {
      if (S.calm) return;
      now += dt;
      draw();
    });
  },
};

// ---- Look a little to one side (sky.stargazing) ---------------------------------------------------------------------------
const EYE_FIELD = 30; // how many degrees from the middle the picture of the back of the eye reaches
const EYE_SIZE = 2.2; // how big that is drawn
const EYE_CENTRE = [0, 1.9];
// how many of each kind of light-catcher there are at an angle from the middle of the back of the eye (rough shape: the
// cones crowd the middle; the rods are missing in the very middle and most plentiful about 17° out)
const eyeCones = (a) => Math.exp(-a / 3);
const eyeRods = (a) => (a < 1.5 ? 0 : Math.exp(-(((a - 17) / 10) ** 2)));
SIMS["look-beside"] = {
  title: "The faint star that comes back",
  run(S) {
    const { T, scene } = S,
      dice = simRandom(13),
      // dots shared out by the real shape: a spot at angle a is likelier where there are more of them, and the ring
      // round the middle at angle a is wider the further out it is
      scatter = (n, density) => {
        const out = [];
        while (out.length < n) {
          const a = dice() * EYE_FIELD;
          if (dice() * 30 < density(a) * a) out.push([a, dice() * 6.2832]);
        }
        return out;
      },
      cones = scatter(200, eyeCones),
      rods = scatter(380, eyeRods),
      spot = (a, turn) => [
        EYE_CENTRE[0] + (a / EYE_FIELD) * EYE_SIZE * Math.cos(turn),
        EYE_CENTRE[1] + (a / EYE_FIELD) * EYE_SIZE * Math.sin(turn),
      ],
      pos = (list) => list.flatMap(([a, turn]) => [...spot(a, turn), 0]),
      coneColors = cones.flatMap(
        (_, i) =>
          [
            [1, 0.45, 0.45],
            [0.5, 1, 0.55],
            [0.5, 0.65, 1],
          ][i % 3],
      ),
      rodColors = new Array(rods.length * 3).fill(0.7),
      rodDots = spaceDots(T, pos(rods), 0.24, 0xffffff, rodColors),
      glow = spaceGlow(T, 0xffe7a0, 1.1),
      edge = n3Line(
        T,
        Array.from(
          { length: 65 },
          (_, i) =>
            new T.Vector3(
              EYE_CENTRE[0] + Math.cos((i / 64) * 6.2832) * EYE_SIZE * 1.04,
              EYE_CENTRE[1] + Math.sin((i / 64) * 6.2832) * EYE_SIZE * 1.04,
              0,
            ),
        ),
        0xc9726b,
      ),
      middle = n3Line(
        T,
        Array.from(
          { length: 33 },
          (_, i) =>
            new T.Vector3(
              EYE_CENTRE[0] + Math.cos((i / 32) * 6.2832) * 0.16,
              EYE_CENTRE[1] + Math.sin((i / 32) * 6.2832) * 0.16,
              0,
            ),
        ),
        0xffffff,
        0.8,
      ),
      meter = new T.Mesh(new T.PlaneGeometry(1, 0.28), new T.MeshBasicMaterial({ color: 0xffc83d }));
    scene.add(
      new T.Mesh(new T.CircleGeometry(EYE_SIZE * 1.04, 64), new T.MeshBasicMaterial({ color: 0x3a1c24 }))
        .translateX(EYE_CENTRE[0])
        .translateY(EYE_CENTRE[1])
        .translateZ(-0.05),
      spaceDots(T, pos(cones), 0.3, 0xffffff, coneColors),
      rodDots,
      edge,
      middle,
      glow,
      meter,
    );
    S.camera.position.set(0, 0.9, 11.5);
    S.orbit.target.set(0, 0.9, 0);
    S.orbit.enableRotate = false;
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 16;
    n3Tag(S, "Middle: cones", [0, 1.1, 0], 11);
    n3Tag(S, "Rods", [-1.2, 3.4, 0], 11);
    const starTag = n3Tag(S, "Faint star's light", [0, 0, 0], 11),
      seenTag = n3Tag(S, "", [0.1, -1.1, 0], 11);
    meter.position.set(0.1, -0.7, 0);
    let away = 0;
    const draw = () => {
      const [x, y] = spot(away, 0),
        seen = Math.min(1, eyeRods(away) * 1.15);
      glow.position.set(x, y, 0);
      starTag.position.set(x, y + 0.7, 0);
      // the rods the star's light falls on light up gold
      rods.forEach(([a, turn], i) => {
        const [rx, ry] = spot(a, turn),
          lit = Math.hypot(rx - x, ry - y) < 0.26;
        rodColors.splice(i * 3, 3, lit ? 1 : 0.7, lit ? 0.8 : 0.7, lit ? 0.2 : 0.7);
      });
      rodDots.geometry.attributes.color.array.set(rodColors);
      rodDots.geometry.attributes.color.needsUpdate = true;
      meter.scale.x = Math.max(0.02, seen * 3);
      meter.position.x = -1.5 + 0.05 + (seen * 3) / 2;
      seenTag.userData.set(seen > 0.6 ? "Star seen!" : seen > 0.15 ? "Star barely seen" : "Star not seen");
      S.say(
        away < 2
          ? "The star's light lands in the very middle, where there are no rods. A faint star can vanish when you stare straight at it."
          : seen > 0.6
            ? "Now the light lands among many rods, which love dim light (gold dots). The star comes back!"
            : "The light lands where there are fewer rods, so the star fades again. About a fist's width to one side works best.",
      );
    };
    S.slider("Look away from the star", [0, EYE_FIELD, away, 0.5], "°", (v) => {
      away = v;
      draw();
    });
  },
};

// ---- The zone where water can be liquid (sky.other-worlds) -----------------------------------------------------------
const ZONE_AU = 2.4; // how far one Earth-Sun distance is drawn
// each kind of star: name, how bright against the Sun, colour, and how far the view stands back to fit its zone
const ZONE_STARS = [
  ["Red dwarf", 0.04, 0xff6a3d, 5],
  ["Sun-like star", 1, 0xffd54a, 13],
  ["Bright star", 10, 0xbcd4ff, 38],
];
// make a name tag bigger or smaller for a view that has moved back or in (it was made for a view of 1)
const n3Fit = (tag, d) => {
  const k = d / (tag.userData.d || 1);
  tag.scale.multiplyScalar(k);
  tag.userData.tw *= k;
  tag.userData.d = d;
};
SIMS["zone-moves"] = {
  title: "The zone moves with the star",
  run(S) {
    const { T, scene } = S,
      flat = (geo, color, opacity) =>
        scene.add(
          new T.Mesh(
            geo.rotateX(-Math.PI / 2),
            new T.MeshBasicMaterial({ color, transparent: true, opacity, side: T.DoubleSide, depthWrite: false }),
          ),
        ) && scene.children.at(-1),
      cold = flat(new T.RingGeometry(1, 3, 64), 0x3b5a9a, 0.14),
      zone = flat(new T.RingGeometry(1, 2, 64), 0x4fd16b, 0.4),
      hot = flat(new T.CircleGeometry(1, 64), 0xff5a3a, 0.22),
      star = sp2Ball(T, 1, 0xffffff, true),
      planet = sp2Ball(T, 1, 0xffffff, true),
      path = spaceRing(T, 1, 0xcfd6ee, 0.5),
      earthPath = spaceRing(T, ZONE_AU, 0x3f8cff, 0.8);
    star.add(spaceGlow(T, 0xffffff, 5));
    scene.add(star, planet, path, earthPath);
    const tags = {
      star: n3Tag(S, "", [0, 0, 0], 1),
      zone: n3Tag(S, "Water zone", [0, 0, 0], 1),
      earth: n3Tag(S, "Earth's path", [0, 0, 0], 1),
      planet: n3Tag(S, "", [0, 0, 0], 1),
    };
    let kind = 1,
      place = 62;
    const au = (k, p) => 0.5 * (ZONE_STARS[k][1] ** 0.5 * (0.95 + 1.67)) * 10 ** (((p - 50) / 50) * 0.9),
      draw = () => {
        const [name, bright, color, d] = ZONE_STARS[kind],
          root = bright ** 0.5,
          [inner, outer] = [0.95 * root * ZONE_AU, 1.67 * root * ZONE_AU],
          far = au(kind, place) * ZONE_AU,
          verdict = far < inner ? "Too hot" : far > outer ? "Too cold" : "Just right";
        hot.scale.setScalar(inner);
        simReshape(zone, new T.RingGeometry(inner, outer, 64).rotateX(-Math.PI / 2));
        simReshape(cold, new T.RingGeometry(outer, d * 3, 64).rotateX(-Math.PI / 2));
        star.material.color.set(color);
        star.scale.setScalar(0.05 * d);
        star.children[0].material.color.set(color);
        star.children[0].scale.setScalar(0.3 * d);
        path.scale.setScalar(far);
        planet.scale.setScalar(0.035 * d);
        planet.position.set(far * 0.82, 0, -far * 0.57);
        planet.material.color.set(verdict === "Too hot" ? 0xff6a4a : verdict === "Too cold" ? 0x8fb4ff : 0x5fe08a);
        sp2View(S, [0, 0, 0], [0, d * 0.9, d * 0.45], d * 0.3, d * 2.2);
        for (const t of Object.values(tags)) n3Fit(t, d);
        tags.star.userData.set(name);
        tags.star.position.set(0, 0, 0.1 * d);
        tags.zone.position.set(0, 0, -outer - 0.05 * d);
        tags.earth.position.set(-ZONE_AU * 0.85, 0, -ZONE_AU * 0.5);
        earthPath.visible = tags.earth.visible = ZONE_AU < d * 0.5; // far out of the picture for a dim star, a dot for a bright one
        tags.planet.userData.set(verdict);
        tags.planet.position.set(far * 0.82, 0, -far * 0.57 - 0.07 * d);
        S.say(
          `${name}: liquid water is possible from ${+(inner / ZONE_AU).toPrecision(2)}× to ${+(outer / ZONE_AU).toPrecision(2)}× Earth's distance, and this planet is ${verdict.toLowerCase()}. Air and water matter too.`,
        );
      };
    S.buttons(ZONE_STARS.map(([name], k) => [name, () => ((kind = k), draw())]));
    sunSlider(
      S,
      "Planet's distance",
      [0, 100, place, 1],
      (p) => `${+au(kind, p).toPrecision(2)}×`,
      (v) => {
        place = v;
        draw();
      },
    );
  },
};

// ---- Three rocky worlds (sky.other-worlds) -----------------------------------------------------------------------------------
// each world: name, the temperature (kelvin) its ground would have with no heat-trapping gas at all, the colour of its
// ground, and how much gas it really has (0 to 100 on the slider)
const ROCKY_WORLDS = [
  ["Mars", 210, 0xb24a2a, 8],
  ["Earth", 255, 0x4f8a45, 34],
  ["Venus", 232, 0xb07a3a, 96],
];
const ROCKY_HEAT = 6; // arrows of heat leaving the ground
// how thick the heat-trapping air is for a place on the slider: none at 0, then thicker and thicker (rather like Mars at 8,
// Earth at 34 and Venus at 96)
const rockyThick = (p) => (p === 0 ? 0 : 0.05 * 4000 ** (p / 100));
// the ground's temperature in degrees Celsius: a blanket of that thickness keeps the heat in
const rockyGround = (bare, p) => bare * (1 + 0.75 * rockyThick(p)) ** 0.25 - 273;
SIMS["rocky-worlds"] = {
  title: "Three rocky worlds",
  run(S) {
    const { T, scene, camera } = S,
      dice = simRandom(8),
      ground = new T.Mesh(new T.BoxGeometry(10, 0.8, 1), simMat(T, 0x4f8a45, 0.9)),
      blanket = new T.Mesh(
        new T.BoxGeometry(10, 1.6, 1),
        new T.MeshBasicMaterial({ color: 0xb9c6e8, transparent: true, opacity: 0.2, depthWrite: false }),
      ),
      specks = spaceDots(
        T,
        Array.from({ length: 240 }, (_, i) => [(dice() - 0.5) * 9.6, 1.55 + dice() * 1.5, (dice() - 0.5) * 0.4][i % 3]),
        0.2,
        0xe9efff,
      ),
      bar = new T.Mesh(new T.PlaneGeometry(1, 0.34), new T.MeshBasicMaterial({ color: 0xff7a3a })),
      sun = [0, 1].map(() => simArrow(S, 0xffc83d, 0.07)),
      out = Array.from({ length: ROCKY_HEAT }, () => simArrow(S, 0xff8a3d, 0.06)),
      back = Array.from({ length: ROCKY_HEAT }, () => simArrow(S, 0x6fb3ff, 0.06)),
      hold = (x) => (x * 9) / 600; // a temperature as a length along the bar
    ground.position.set(0, -0.4, 0);
    blanket.position.set(0, 2.3, 0);
    specks.geometry.setDrawRange(0, 0);
    bar.position.set(-4.5, 4.7, 0);
    // a thin dark track under the bar, from -100 °C to 500 °C
    const track = new T.Mesh(new T.PlaneGeometry(9, 0.4), new T.MeshBasicMaterial({ color: 0x1d2a4f }));
    track.position.set(0, 4.7, -0.01);
    scene.add(ground, blanket, specks, bar, track);
    camera.position.set(0, 1.5, 11);
    S.orbit.target.set(0, 1.5, 0);
    S.orbit.enableRotate = false;
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 15;
    const mark = (c) => -4.5 + (9 * (c + 100)) / 600; // where a temperature sits along the track
    n3Tag(S, "Freezes", [mark(0), 5.3, 0], 11);
    n3Tag(S, "Boils", [mark(100), 5.3, 0], 11);
    for (const c of [0, 100]) {
      const tick = new T.Mesh(new T.PlaneGeometry(0.05, 0.7), new T.MeshBasicMaterial({ color: 0xffffff }));
      tick.position.set(mark(c), 4.7, 0.01);
      scene.add(tick);
    }
    n3Tag(S, "Sunlight", [-3.7, 3.7, 0], 11);
    n3Tag(S, "Heat leaving", [2.3, 3.7, 0], 11);
    n3Tag(S, "Heat sent back", [3.9, 0.8, 0], 11);
    n3Tag(S, "Heat-trapping gas", [-3.2, 2.3, 0], 11);
    const worldTag = n3Tag(S, "", [0, -0.4, 0], 11),
      degrees = n3Tag(S, "", [0, 5.3, 0], 11);
    let world = 1,
      gas = ROCKY_WORLDS[1][3];
    const draw = () => {
      const [name, bare, color] = ROCKY_WORLDS[world],
        c = rockyGround(bare, gas),
        // the share of the ground's heat that the air catches and sends back down
        share = 1 - Math.exp(-rockyThick(gas)),
        sent = Math.round(ROCKY_HEAT * share);
      ground.material.color.set(color);
      ground.material.emissive.set(0xff3a1a);
      ground.material.emissiveIntensity = simSpan(c, 150, 480);
      blanket.material.opacity = 0.06 + 0.4 * simSpan(gas, 0, 100);
      specks.geometry.setDrawRange(0, Math.round(80 * (gas / 100) ** 0.6));
      worldTag.userData.set(name);
      bar.scale.x = Math.max(0.05, hold(c + 100));
      bar.position.x = -4.5 + bar.scale.x / 2;
      degrees.position.x = simClamp(-4.5 + bar.scale.x, 0.3, 2.9);
      degrees.userData.set(`${Math.round(c)} °C`);
      sun.forEach((a, i) => a.set(-4.3 + i * 1.5, 3.4, 0, 1.2, -3.2, 0));
      out.forEach((a, i) => {
        const x = -1.3 + i * 0.75;
        a.set(x, 0.1, 0, 0, i < ROCKY_HEAT - sent ? 3.2 : 1.35, 0);
      });
      back.forEach((a, i) => {
        const x = -1.3 + (ROCKY_HEAT - 1 - i) * 0.75 + 0.3;
        a.set(x, 1.4, 0, 0, i < sent ? -1.1 : 0, 0);
      });
      const gone = gas - ROCKY_WORLDS[world][3];
      S.say(
        name === "Earth" && Math.abs(gone) < 4
          ? "Earth's gas sends enough heat back to keep the ground near 15 °C. With none it would freeze at −18 °C."
          : gone > 4
            ? `${Math.round(c)} °C: more gas than ${name} really has sends more heat back down, so the ground gets hotter. Venus shows how far this can go.`
            : gone < -4
              ? `${Math.round(c)} °C: less gas than ${name} really has lets heat escape, so the ground is colder.`
              : `${name}'s ground is about ${Math.round(c)} °C. Its air sends ${sent} of ${ROCKY_HEAT} heat arrows back down.`,
      );
    };
    const slider = S.slider("Heat-trapping gas", [0, 100, gas, 1], "", (v) => {
      gas = v;
      draw();
    });
    S.buttons(ROCKY_WORLDS.map(([name, , , real], i) => [name, () => ((world = i), slider.set(real))]));
  },
};

// ---- The wind that strips a planet's air (sky.other-worlds) ------------------------------------------------------------
const WIND_FAST = 3.2; // how fast the wind goes (drawn units a second)
const WIND_GRAINS = 170;
const WIND_AIR = 90; // bits of air that can be blown off and shown
SIMS["wind-strips-air"] = {
  title: "The wind that strips a planet's air",
  run(S) {
    const { T, scene } = S,
      dice = simRandom(31),
      wind = Array.from({ length: WIND_GRAINS }, () => ({
        x: 0,
        z: 0,
        vx: WIND_FAST,
        vz: 0,
        slid: false,
        leak: false,
      })),
      lost = Array.from({ length: WIND_AIR }, () => ({ x: 0, z: 0, vx: 0, vz: 0, life: 0 })),
      windDots = spaceDots(T, new Array(WIND_GRAINS * 3).fill(0), 0.3, 0xffd36a),
      lostDots = spaceDots(T, new Array(WIND_AIR * 3).fill(0), 0.3, 0x7fe3ff),
      world = new T.Mesh(new T.SphereGeometry(1, 32, 16), simMat(T, 0xb06a45, 0.9)),
      shell = new T.Mesh(
        new T.SphereGeometry(1, 32, 16),
        new T.MeshBasicMaterial({ color: 0x7fb8ff, transparent: true, opacity: 0.3, depthWrite: false }),
      ),
      bubble = new T.Mesh(
        new T.SphereGeometry(1, 32, 16),
        new T.MeshBasicMaterial({ color: 0xc58bff, transparent: true, opacity: 0.12, depthWrite: false }),
      ),
      loops = [0.5, 0.72, 0.95].map((k) => {
        const loop = new T.LineLoop(
          new T.BufferGeometry().setFromPoints(
            Array.from({ length: 96 }, (_, i) => {
              const a = (i / 96) * 6.2832;
              return new T.Vector3(Math.cos(a) ** 2 * Math.cos(a), 0, Math.cos(a) ** 2 * Math.sin(a)).multiplyScalar(k);
            }),
          ),
          new T.LineBasicMaterial({ color: 0xc58bff, transparent: true, opacity: 0.7 }),
        );
        scene.add(loop);
        return loop;
      });
    windDots.frustumCulled = lostDots.frustumCulled = false;
    scene.add(windDots, lostDots, world, shell, bubble);
    S.ambient.intensity = 1.6;
    sp2View(S, [1.4, 0, 0], [1.4, 10, 2.6], 6, 20);
    simArrow(S, 0xffd36a, 0.06).set(-5.6, 0, -1.7, 1.8, 0, 0);
    n3Tag(S, "Solar wind", [-4.6, 0, -2.5], 11);
    n3Tag(S, "Air blown away", [4.4, 0, -2.5], 11);
    const worldTag = n3Tag(S, "", [0, 0, 0], 11),
      bubbleTag = n3Tag(S, "Magnetic bubble", [0, 0, 0], 11);
    let size = 1,
      field = 0,
      air = 1;
    const edge = () => size * 1.4, // how far the air reaches
      reach = () => (field > 0.04 ? edge() * (1 + 1.1 * field) : edge()), // how far the magnetic bubble reaches
      start = (g, fresh) => {
        // a grain of wind enters at the left (at the start, anywhere along the way, so the picture is already full)
        g.x = fresh ? -7 : -7 + dice() * 14.5;
        g.z = (dice() - 0.5) * 9;
        g.vx = WIND_FAST;
        g.vz = 0;
        g.slid = false;
        g.leak = dice() < 0.06;
      },
      blow = (g) => {
        const bit = lost.find((l) => l.life <= 0);
        if (bit) Object.assign(bit, { x: g.x, z: g.z, vx: 1.2 + dice() * 1.6, vz: (dice() - 0.5) * 2, life: 2.2 });
        air = Math.max(0, air - 0.0016 / size ** 1.5);
      },
      advance = (dt) => {
        const R = reach(),
          A = edge();
        for (const g of wind) {
          g.x += g.vx * dt;
          g.z += g.vz * dt;
          const r = Math.hypot(g.x, g.z);
          if (field > 0.04 && !g.leak && !g.slid && r < R) {
            // the bubble turns the wind aside: it slides along the bubble until it is past the planet
            const [nx, nz] = [g.x / r, g.z / r];
            [g.x, g.z] = [nx * R, nz * R];
            const turn = nx * nz < 0 || nz === 0 ? 1 : -1;
            [g.vx, g.vz] = [-nz * turn * WIND_FAST, nx * turn * WIND_FAST];
            if (g.vx < 0) [g.vx, g.vz] = [-g.vx, -g.vz];
            if (nx > 0.1) (g.slid = true), (g.vx = WIND_FAST), (g.vz = Math.sign(nz) * WIND_FAST * 0.35);
          } else if (r < A && g.x < A) {
            blow(g);
            start(g, true);
          }
          if (g.x > 7.5) start(g, true);
        }
        for (const l of lost) {
          if (l.life <= 0) continue;
          l.life -= dt;
          l.x += l.vx * dt;
          l.z += l.vz * dt;
        }
        draw();
      },
      draw = () => {
        wind.forEach((g, i) => windDots.geometry.attributes.position.setXYZ(i, g.x, 0, g.z));
        lost.forEach((l, i) => lostDots.geometry.attributes.position.setXYZ(i, l.x, 0, l.life > 0 ? l.z : 99));
        windDots.geometry.attributes.position.needsUpdate = lostDots.geometry.attributes.position.needsUpdate = true;
        const R = reach();
        world.scale.setScalar(size);
        shell.scale.setScalar(edge());
        shell.material.opacity = 0.05 + 0.3 * air;
        bubble.scale.setScalar(R);
        bubble.visible = field > 0.04;
        loops.forEach((l) => {
          l.visible = field > 0.04;
          l.scale.setScalar(R);
        });
        worldTag.position.set(0, 0, size * 0.25);
        worldTag.userData.set(`Air left ${Math.round(air * 100)}%`);
        bubbleTag.visible = field > 0.04;
        bubbleTag.position.set(R * 0.72, 0, R * 0.78 + 0.25);
        S.say(
          field > 0.04
            ? `The magnetic bubble steers the wind round the planet (air left ${Math.round(air * 100)}%). Scientists still argue how much a field matters.`
            : `The wind hits the air and knocks it into space (air left ${Math.round(air * 100)}%). Scientists still argue how much a field matters.`,
        );
      };
    wind.forEach((g) => start(g, false));
    S.slider("Magnetic field", [0, 1, field, 0.01], "", (v) => {
      field = v;
      draw();
    });
    S.slider("Planet size", [0.6, 1.4, size, 0.05], "", (v) => {
      size = v;
      draw();
    });
    S.buttons([["Refill air", () => ((air = 1), draw())]]);
    if (S.calm) S.buttons([["Wind blows on", () => advance(0.6)]]);
    for (let t = 0; t < 60; t++) advance(0.05);
    S.frame((dt) => {
      if (S.calm) return;
      advance(dt);
    });
  },
};

// ---- Small worlds cool first (sky.other-worlds) ----------------------------------------------------------------------------
// each lump: its name as ice, its name as a world, how big, and how slowly it cools (a model: the bigger, the slower)
const COOL_LUMPS = [
  ["Small lump", "Moon-size", 0.65, 1, -4.7],
  ["Middle lump", "Mars-size", 1.25, 2, -2.1],
  ["Big lump", "Earth-size", 2.3, 3.6, 2.3],
];
// the colour of something that glows with heat: f is how much heat is left (1 = a lot)
const coolGlow = (T, f) => {
  const stops = [
      [0, 0x2a2a2e],
      [0.12, 0x5a1a14],
      [0.3, 0xc23a14],
      [0.6, 0xff8a1e],
      [1, 0xfff0b0],
    ],
    i = Math.max(
      1,
      stops.findIndex(([at]) => at >= f),
    );
  return new T.Color(stops[i - 1][1]).lerp(new T.Color(stops[i][1]), simSpan(f, stops[i - 1][0], stops[i][0]));
};
SIMS["small-cools-first"] = {
  title: "Small worlds cool first",
  run(S) {
    const { T, scene, camera } = S,
      bodies = COOL_LUMPS.map(([, , r, , x]) => {
        const lump = new T.Mesh(
            new T.SphereGeometry(1, 32, 20),
            new T.MeshStandardMaterial({ color: 0xcfeaff, roughness: 0.25, transparent: true, opacity: 0.85 }),
          ),
          crust = new T.Mesh(
            new T.SphereGeometry(1, 32, 20),
            new T.MeshStandardMaterial({ color: 0x8a7f78, roughness: 0.95, transparent: true, opacity: 0.5 }),
          ),
          core = new T.Mesh(new T.SphereGeometry(1, 24, 16), new T.MeshBasicMaterial({ color: 0xffd080 })),
          puddle = new T.Mesh(
            new T.CylinderGeometry(1, 1, 0.04, 40),
            new T.MeshBasicMaterial({ color: 0x6fb7e8, transparent: true, opacity: 0.6 }),
          ),
          plate = new T.Mesh(new T.CylinderGeometry(1, 1, 0.08, 40), simMat(T, 0x5b6477, 0.8));
        plate.position.set(x, -0.04, 0);
        plate.scale.set(r * 1.6 + 0.4, 1, r * 1.6 + 0.4);
        puddle.position.set(x, 0.03, 0);
        for (const m of [lump, crust, core]) m.position.set(x, r, 0);
        scene.add(plate, puddle, lump, crust, core);
        return { lump, crust, core, puddle };
      }),
      names = COOL_LUMPS.map(([, , r, , x]) => n3Tag(S, "", [x, 2 * r + 1.25, 0], 11)),
      states = COOL_LUMPS.map(([, , r, , x]) => n3Tag(S, "", [x, 2 * r + 0.5, 0], 11));
    camera.position.set(0, 2.6, 12);
    S.orbit.target.set(0, 1.9, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    S.ambient.intensity = 1.5;
    let time = 0.3,
      worlds = false;
    const draw = () => {
      COOL_LUMPS.forEach(([ice, world, r, slow, x], i) => {
        const { lump, crust, core, puddle } = bodies[i],
          left = Math.max(0, r - 1.3 * time), // melting eats the same depth off every lump, so the small one goes first
          heat = Math.exp((-time * 2.6) / slow);
        lump.visible = !worlds && left > 0.02;
        lump.scale.setScalar(Math.max(0.01, left));
        lump.position.y = left;
        puddle.visible = !worlds;
        puddle.scale.set(left + 0.5 * Math.cbrt(r ** 3 - left ** 3), 1, left + 0.5 * Math.cbrt(r ** 3 - left ** 3));
        crust.visible = core.visible = worlds;
        crust.scale.setScalar(r);
        core.scale.setScalar(r * 0.82);
        core.material.color.copy(coolGlow(T, heat));
        names[i].userData.set(worlds ? world : ice);
        states[i].userData.set(
          worlds
            ? heat > 0.4
              ? "Hot inside"
              : heat > 0.12
                ? "Warm inside"
                : "Cold inside"
            : left <= 0.02
              ? "All melted"
              : left < r * 0.5
                ? "Nearly gone"
                : "Still ice",
        );
      });
      S.say(
        worlds
          ? "Small worlds cool first: little inside, lots of surface. Big ones keep their heat for ages. (A simple model.)"
          : "Same ice, same warmth. The small lump has the most surface for its size, so it melts away first.",
      );
    };
    S.slider("Time passing", [0, 1, time, 0.01], "", (v) => {
      time = v;
      draw();
    });
    S.toggle("Show worlds", false, (on) => {
      worlds = on;
      draw();
    });
  },
};

// ---- A town on the twilight ring (sky.other-worlds) -------------------------------------------------------------------------
const TWILIGHT_R = 2.8; // how big the planet is drawn
const TWILIGHT_STAR = -5.7; // where its star is, to the left
SIMS["twilight-ring"] = {
  title: "A town on the twilight ring",
  run(S) {
    const { T, scene } = S,
      dice = simRandom(17),
      skin = simSkin(T, 256, 128, (g) => {
        g.fillStyle = "#3f78a8";
        g.fillRect(0, 0, 256, 128);
        g.fillStyle = "#8a7d5a";
        for (let i = 0; i < 26; i++) {
          g.beginPath();
          g.ellipse(dice() * 256, 20 + dice() * 88, 8 + dice() * 22, 5 + dice() * 12, dice() * 3, 0, 6.2832);
          g.fill();
        }
      }),
      planet = new T.Mesh(
        new T.SphereGeometry(TWILIGHT_R, 48, 32),
        new T.MeshStandardMaterial({ map: skin, roughness: 0.9 }),
      ),
      ring = new T.Mesh(
        new T.TorusGeometry(TWILIGHT_R + 0.06, 0.07, 8, 64).rotateY(Math.PI / 2),
        new T.MeshBasicMaterial({ color: 0x8fffb0, transparent: true, opacity: 0.85 }),
      ),
      walk = n3Line(
        T,
        Array.from({ length: 61 }, (_, i) => {
          const a = (i / 60) * Math.PI;
          return new T.Vector3(-Math.cos(a), 0, Math.sin(a)).multiplyScalar(TWILIGHT_R + 0.04);
        }),
        0xffffff,
        0.7,
      ),
      town = new T.Mesh(new T.ConeGeometry(0.16, 0.5, 12), new T.MeshBasicMaterial({ color: 0xffb03b })),
      sky = new T.PerspectiveCamera(70, 1, 0.05, 60),
      up = new T.Vector3(0, 1, 0);
    S.ambient.intensity = 0.22;
    sp2Sun(S, 1.2, [TWILIGHT_STAR, 0, 0]);
    scene.add(planet, ring, walk, town);
    S.inset(sky, "Sky from the town", [0.73, 0.5, 0.25]);
    n3Tag(S, "Star", [TWILIGHT_STAR + 0.4, 0.3, 2.3], 13);
    n3Tag(S, "Always day", [-1.6, 2.0, 0.9], 13);
    n3Tag(S, "Always night", [1.7, 2.0, 0.9], 13);
    n3Tag(S, "Twilight ring", [0, 0.3, -TWILIGHT_R - 0.9], 13);
    const townTag = n3Tag(S, "Town", [0, 0, 0], 13);
    sp2View(S, [0.6, 0.3, 0], [0.6, 11, 9.5], 8, 24);
    let away = 70;
    const draw = () => {
      const a = (away * Math.PI) / 180,
        n = new T.Vector3(-Math.cos(a), 0, Math.sin(a)),
        word = away < 55 ? "scorching" : away < 125 ? "mild" : "freezing",
        starWay = away < 30 ? "high above" : away < 80 ? "low in the sky" : away < 100 ? "on the horizon" : "hidden";
      town.position.copy(n).multiplyScalar(TWILIGHT_R + 0.2);
      town.quaternion.setFromUnitVectors(up, n);
      townTag.position.copy(n).multiplyScalar(TWILIGHT_R + 1.0);
      sky.position.copy(n).multiplyScalar(TWILIGHT_R + 0.06);
      sky.up.copy(n);
      sky.lookAt(TWILIGHT_STAR, 0, 0);
      S.say(
        `Here it is ${word}, and the star is ${starWay}. Thick air or oceans could carry heat round the planet and change this.`,
      );
    };
    S.slider("Walk from day to night", [0, 180, away, 1], "°", (v) => {
      away = v;
      draw();
    });
  },
};

// ---- Reading light from a planet's air (sky.other-worlds) ------------------------------------------------------------------
const FINGER_FROM = 400; // the rainbow runs from violet at 400 nm to deep red at 780 nm
const FINGER_TO = 780;
const FINGER_WIDTH = 10.4; // how wide the rainbow is drawn
// each gas: name, the colours of light (nm) it swallows, and how broad each dark stripe is. Drawn plainly in the rainbow we
// can see; astronomers mostly use invisible infrared light, where gases such as water and carbon dioxide have stripes too.
const FINGER_GASES = [
  ["Helium", [447, 502, 668], 2.5, -3.9, 0],
  ["Sodium", [589], 2.5, 0.02, 1],
  ["Hydrogen", [410, 434, 486, 656], 2.5, -2.8, 0],
  ["Methane", [619, 727], 7, 3.8, 0],
  ["Oxygen", [687, 760], 6, 2.7, 1],
];
// the colour of light at a wavelength in nm (a plain rainbow)
const fingerColour = (nm) => {
  const [r, g, b] =
      nm < 440
        ? [(440 - nm) / 60, 0, 1]
        : nm < 490
          ? [0, (nm - 440) / 50, 1]
          : nm < 510
            ? [0, 1, (510 - nm) / 20]
            : nm < 580
              ? [(nm - 510) / 70, 1, 0]
              : nm < 645
                ? [1, (645 - nm) / 65, 0]
                : [1, 0, 0],
    dim = nm < 420 ? 0.35 + (0.65 * (nm - 400)) / 20 : nm > 700 ? 0.35 + (0.65 * (780 - nm)) / 80 : 1;
  return `rgb(${[r, g, b].map((c) => Math.round(255 * c * dim)).join(",")})`;
};
SIMS["gas-fingerprint"] = {
  title: "Reading a planet's air in starlight",
  run(S) {
    const { T, scene, camera } = S,
      strips = [2.2, 0].map((y) => {
        const sheet = simSheet(T, FINGER_WIDTH, 0.8, 760);
        sheet.mesh.position.set(0, y, 0);
        scene.add(sheet.mesh);
        return sheet;
      }),
      stripe = (g, W, H, nm, nmWide, k) => {
        const px = (W / (FINGER_TO - FINGER_FROM)) * (nm - FINGER_FROM);
        g.fillStyle = `rgba(0,0,0,${0.3 + 0.65 * k})`;
        g.fillRect(
          px - Math.max(2, nmWide * (W / (FINGER_TO - FINGER_FROM))) / 2,
          0,
          Math.max(2, nmWide * (W / (FINGER_TO - FINGER_FROM))),
          H,
        );
      },
      on = FINGER_GASES.map(([, , , , start]) => !!start);
    // the diagram: a star, a planet with a thin ring of air, and the way the light goes on to us
    const star = spaceGlow(T, 0xffd76a, 1.6),
      air = new T.Mesh(
        new T.RingGeometry(0.5, 0.65, 40),
        new T.MeshBasicMaterial({ color: 0x7fb8ff, transparent: true, opacity: 0.85, side: T.DoubleSide }),
      ),
      planet = new T.Mesh(new T.CircleGeometry(0.5, 32), new T.MeshBasicMaterial({ color: 0x1a2038 }));
    star.position.set(-4.3, 4.1, 0);
    air.position.set(0, 4.1, 0);
    planet.position.set(0, 4.1, 0.01);
    scene.add(star, air, planet);
    simArrow(S, 0xffd76a, 0.05).set(-3.6, 4.1, 0, 2.7, 0, 0);
    simArrow(S, 0xffd76a, 0.05).set(0.95, 4.1, 0, 2.8, 0, 0);
    n3Tag(S, "Star", [-4.3, 3.35, 0], 10.5);
    n3Tag(S, "Planet's air", [0, 3.3, 0], 10.5);
    n3Tag(S, "To us", [4.2, 3.55, 0], 10.5);
    n3Tag(S, "Starlight", [4.0, 2.2, 0], 10.5);
    n3Tag(S, "After the air", [3.6, 0.0, 0], 10.5);
    const tags = FINGER_GASES.map(([name, , , x], i) => n3Tag(S, name, [x, i === 2 || i === 4 ? 0.8 : 1.45, 0], 10.5));
    camera.position.set(0, 1.1, 10.5);
    S.orbit.target.set(0, 1.1, 0);
    S.orbit.enableRotate = false;
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 14;
    let amount = 0.7;
    const draw = () => {
      strips.forEach(({ g, W, H, done }, row) => {
        for (let x = 0; x < W; x++) {
          g.fillStyle = fingerColour(FINGER_FROM + ((FINGER_TO - FINGER_FROM) * x) / W);
          g.fillRect(x, 0, 1, H);
        }
        if (row === 1)
          FINGER_GASES.forEach(
            ([, lines, wide], i) => on[i] && lines.forEach((nm) => stripe(g, W, H, nm, wide, amount)),
          );
        done();
      });
      tags.forEach((t, i) => (t.visible = on[i]));
      const names = FINGER_GASES.filter((_, i) => on[i]).map(([name]) => name.toLowerCase());
      S.say(
        names.length
          ? `Each gas swallows its own colours: dark stripes in the lower rainbow. Here: ${names.length > 1 ? `${names.slice(0, -1).join(", ")} and ${names.at(-1)}` : names[0]}. (Real searches use invisible infrared light.)`
          : "With no gas in the air, nothing is swallowed and the rainbow stays whole. Switch gases on to see their stripes.",
      );
    };
    FINGER_GASES.forEach(([name], i) =>
      S.toggle(name, on[i], (v) => {
        on[i] = v;
        draw();
      }),
    );
    S.slider("How much gas", [0.1, 1, amount, 0.05], "", (v) => {
      amount = v;
      draw();
    });
  },
};
