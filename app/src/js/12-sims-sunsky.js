/* 3D scenes about the Sun and the sky above us: its path and shadows through the day and year, the Sun seen from the
   ground and from space, noon and clock time across India, the Pole Star, the Saptarishi from the side, the cut-open
   Sun, and a torch, a toy and a wall (list: app/content/3d_sims/MASTER.md, batches 3, 6, 8 and 9). Engine:
   12-sim-engine.js. The Earth's skin (earthSkin), where a place sits on it (onEarth), daylight and dateName come from
   12-sims-seasons.js; earthClock from 12-sims-earth.js.
   On the ground the scenes use one frame: x points east, y up, z south (north is -z). */

// ---- Shared pieces -----------------------------------------------------------------------------------------------
const SUN_PLACES = [
  { name: "Srinagar", lat: 34.1, lon: 74.8 },
  { name: "Delhi", lat: 28.6, lon: 77.2 },
  { name: "Chennai", lat: 13.1, lon: 80.3 },
  { name: "Kanyakumari", lat: 8.1, lon: 77.5 },
];
const SUN_TILT = 23.44; // how far the Earth leans, in degrees
const SUN_COMPASS = ["north", "north-east", "east", "south-east", "south", "south-west", "west", "north-west"];
// how far north of the equator the Sun is over on a day of the year (0 = 1 January)
const sunDecl = (day) => SUN_TILT * Math.sin(((day - 80) / 365) * 2 * Math.PI);
// the way to a star or the Sun, as [east, up, south], from the latitude, how far north of the equator it is (dec), and
// the hours since it was highest in the sky (hrs; negative before)
const skyDir = (lat, dec, hrs) => {
  const [l, d, h] = [lat * DEG, dec * DEG, hrs * 15 * DEG],
    north = Math.sin(d) * Math.cos(l) - Math.cos(d) * Math.cos(h) * Math.sin(l);
  return [-Math.cos(d) * Math.sin(h), Math.sin(l) * Math.sin(d) + Math.cos(l) * Math.cos(d) * Math.cos(h), -north];
};
// the compass word for a direction on the ground (the way a star or the Sun lies)
const sunBearing = ([x, , z]) => SUN_COMPASS[(Math.round(Math.atan2(x, -z) / (Math.PI / 4)) + 8) % 8];
const sunOpposite = (word) => SUN_COMPASS[(SUN_COMPASS.indexOf(word) + 4) % 8];
const sunHeightWord = (alt) => (alt < 25 ? "low" : alt < 55 ? "halfway up" : "high");
// the colour of the sky behind the picture for the sine of the Sun's height: night, a glow at the edge, then blue
const sunSky = (T, s) => {
  const mix = (a, b, t) => new T.Color(a).lerp(new T.Color(b), Math.max(0, Math.min(1, t)));
  return (s < 0 ? mix(0x070b1f, 0xd9743a, (s + 0.18) / 0.18) : mix(0xd9743a, 0x78b9ee, s / 0.3)).getStyle();
};
// a slider whose number is shown the way you choose (the engine's slider shows only plain numbers)
const sunSlider = (S, label, range, text, fn) => {
  const ctl = S.gl.domElement.closest(".fxsim").querySelector(".simctl");
  let out;
  return S.slider(label, range, "", (v) => {
    out ??= ctl.lastElementChild.querySelector("b");
    out.textContent = text(v);
    fn(v);
  });
};
const sunDaySlider = (S, label, start, fn) => sunSlider(S, label, [0, 364, start, 1], dateName, fn);
const sunClockSlider = (S, label, [lo, hi, start], fn) => sunSlider(S, label, [lo, hi, start, 0.05], earthClock, fn);
// turn a globe drawn with earthSkin so that the place (lat, lon) is on top and north points to -z, as on the ground
const earthPlaceOnTop = (T, globe, lat, lon) => {
  const n = onEarth(T, Math.min(lat, 89.5), lon, 1).normalize(),
    north = new T.Vector3(0, 1, 0).addScaledVector(n, -n.y).normalize(),
    east = north.clone().cross(n);
  globe.quaternion.setFromRotationMatrix(
    new T.Matrix4().set(east.x, east.y, east.z, 0, n.x, n.y, n.z, 0, -north.x, -north.y, -north.z, 0, 0, 0, 0, 1),
  );
};
// the ground you stand on, with a stick, optionally a house, the Sun's marker and its path across the sky. put() sets
// the Sun for a latitude, a day and a time, and gives back how high it is and how long the stick's shadow is.
const SUN_AWAY = 5.4; // how far the Sun's marker is drawn from the stick
function sunGround(S, { house, stickH }) {
  const { T, scene } = S,
    mat = (color, o = {}) => new T.MeshStandardMaterial({ color, roughness: 1, ...o }),
    shadowed = (mesh) => ((mesh.castShadow = mesh.receiveShadow = true), mesh),
    arc = (pts, color, opacity) =>
      new T.Line(
        new T.BufferGeometry().setFromPoints(pts),
        new T.LineBasicMaterial({ color, transparent: true, opacity }),
      ),
    ground = new T.Mesh(new T.CircleGeometry(6.2, 64), mat(0x6c8f4e)),
    stick = shadowed(new T.Mesh(new T.CylinderGeometry(0.05, 0.05, stickH, 12), mat(0xb5532e))),
    knob = shadowed(new T.Mesh(new T.SphereGeometry(0.1, 12, 8), mat(0xb5532e))),
    sunBall = new T.Mesh(new T.SphereGeometry(0.35, 24, 12), new T.MeshBasicMaterial({ color: 0xffc83d })),
    glow = new T.Mesh(
      new T.SphereGeometry(0.6, 24, 12),
      new T.MeshBasicMaterial({ color: 0xffc83d, transparent: true, opacity: 0.25 }),
    ),
    trail = arc([], 0xffc83d, 0.95),
    half = (f) => Array.from({ length: 49 }, (_, i) => f((i / 48) * Math.PI)),
    compass = [
      ["North", 0, -1],
      ["South", 0, 1],
      ["East", 1, 0],
      ["West", -1, 0],
    ].map(([name, x, z]) => S.label(name, [x * 5.9, 0.3, z * 5.9], 0.45)),
    names = {
      sun: life4Name(S, "Sun", [0, 0, 0], 0.45),
      stick: life4Name(S, "stick", [0, stickH + 0.6, 0], 0.45),
      shadow: life4Name(S, "shadow", [0, 0.4, 0], 0.45),
      path: life4Name(S, "Sun's path", [0, 0, 0], 0.45),
      sky: life4Name(S, "white arcs: the sky", [0, SUN_AWAY + 0.9, 0], 0.4),
    };
  S.gl.shadowMap.enabled = true;
  S.sun.castShadow = true;
  S.sun.shadow.mapSize.set(2048, 2048);
  Object.assign(S.sun.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8, near: 1, far: 40 });
  S.sun.shadow.bias = -0.0005;
  ground.rotation.x = -Math.PI / 2;
  ground.receiveShadow = true;
  stick.position.y = stickH / 2;
  knob.position.y = stickH;
  trail.frustumCulled = false; // its points change after the first drawing
  sunBall.add(glow);
  scene.add(
    ground,
    stick,
    knob,
    sunBall,
    trail,
    // the sky's two main half-circles: south to north over the top, and east to west
    arc(
      half((a) => new T.Vector3(0, Math.sin(a) * SUN_AWAY, -Math.cos(a) * SUN_AWAY)),
      0xffffff,
      0.45,
    ),
    arc(
      half((a) => new T.Vector3(Math.cos(a) * SUN_AWAY, Math.sin(a) * SUN_AWAY, 0)),
      0xffffff,
      0.45,
    ),
  );
  if (house) {
    const home = new T.Group(),
      walls = shadowed(new T.Mesh(new T.BoxGeometry(1.7, 1.1, 1.3), mat(0xe9d9b8))),
      roof = shadowed(new T.Mesh(new T.ConeGeometry(1.45, 0.7, 4), mat(0xb4523a)));
    walls.position.y = 0.55;
    roof.position.y = 1.45;
    roof.rotation.y = Math.PI / 4;
    home.add(walls, roof);
    home.position.set(2.6, 0, 1.2);
    scene.add(home);
    life4Name(S, "house", [4, 1.9, 2.3], 0.45);
  }
  return {
    compass,
    trail,
    names,
    // the Sun at a latitude, a day's lean (dec) and a time (hours after noon): its height, and the shadow's length in
    // sticks (Infinity when it is down), and where the shadow's tip lies
    put(lat, dec, hrs) {
      const [x, y, z] = skyDir(lat, dec, hrs),
        up = y > 0,
        len = y > 0.005 ? Math.sqrt(1 - y * y) / y : Infinity;
      sunBall.position.set(x * SUN_AWAY, y * SUN_AWAY, z * SUN_AWAY);
      sunBall.visible = y > -0.02;
      S.sun.position.set(x * 14, y * 14, z * 14);
      S.sun.intensity = up ? 2.6 * Math.min(1, y * 5) : 0;
      S.ambient.intensity = 0.3 + 0.8 * Math.max(0, Math.min(1, y * 4));
      S.gl.domElement.parentNode.style.background = sunSky(T, y);
      names.sun.visible = sunBall.visible;
      names.sun.position.set(x * SUN_AWAY, y * SUN_AWAY + 0.8, z * SUN_AWAY);
      names.shadow.visible = y > 0.05;
      if (y > 0.05) {
        const k = Math.min(0.5, 4.2 / (Math.hypot(x, z) / y) / stickH);
        names.shadow.position.set((-x / y) * stickH * k, 0.4, (-z / y) * stickH * k);
      }
      return { dir: [x, y, z], alt: Math.asin(y) / DEG, len, tip: [(-x / y) * stickH, 0, (-z / y) * stickH] };
    },
    // draw the Sun's whole path for a day: from where it comes up to where it goes down
    path(lat, dec) {
      const hl = daylight(lat, dec) / 2;
      trail.geometry.dispose();
      const along = Array.from({ length: 61 }, (_, i) => {
        const [x, y, z] = skyDir(lat, dec, -hl + (2 * hl * i) / 60);
        return new T.Vector3(x * SUN_AWAY, Math.max(y, 0) * SUN_AWAY, z * SUN_AWAY);
      });
      trail.geometry = new T.BufferGeometry().setFromPoints(along);
      names.path.position.copy(along[3]).y += 0.6;
    },
  };
}
// a Play and Pause button; playing() says whether it is running (never when the child asked for less motion)
const sunPlay = (S, label) => {
  let on = false;
  return {
    button: [
      `▶ ${label}`,
      (bt) => {
        on = !on;
        bt.textContent = on ? "⏸ Pause" : `▶ ${label}`;
      },
    ],
    playing: () => on && !S.calm,
  };
};

// ---- The Sun's path and a shadow ---------------------------------------------------------------------------------
SIMS["sun-path-shadow"] = {
  title: "The Sun's path and a shadow",
  run(S) {
    const g = sunGround(S, { house: true, stickH: 1.8 }),
      play = sunPlay(S, "Play the day");
    let place = SUN_PLACES[1],
      day = 354,
      hrs = 9;
    const sync = () => {
        const dec = sunDecl(day),
          r = g.put(place.lat, dec, hrs - 12),
          sky = sunBearing(r.dir);
        g.path(place.lat, dec);
        const lead = `${place.name}, ${dateName(day)}, ${earthClock(hrs)}: `;
        S.say(
          r.alt <= 0
            ? `${lead}the Sun is under the ground, because the Earth has turned away. No Sun, no shadow.`
            : `${lead}the Sun is ${sunHeightWord(r.alt)} in the ${sky}, so the shadow is ${r.len > 1.5 ? "long" : r.len > 0.7 ? "medium" : "short"} and points ${sunOpposite(sky)}. The Earth is turning, not the Sun. Never look at the Sun.`,
        );
      },
      time = sunClockSlider(S, "Time by the Sun", [4.5, 19.5, hrs], (v) => ((hrs = v), sync()));
    S.buttons(SUN_PLACES.map((p) => [p.name, () => ((place = p), sync())]));
    S.buttons(
      [
        ["21 Dec", 354],
        ["21 Mar", 79],
        ["21 Jun", 171],
      ].map(([name, d]) => [name, () => ((day = d), sync())]),
    );
    S.toggle("Show the Sun's path", true, (on) => (g.trail.visible = g.names.path.visible = on));
    S.toggle("Show north, south, east, west", true, (on) => g.compass.forEach((l) => (l.visible = on)));
    S.buttons([play.button]);
    S.orbit.target.set(0, 2.4, 0);
    S.camera.position.set(6, 8.2, 15.5);
    S.camera.fov = 34;
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 22;
    S.orbit.maxPolarAngle = Math.PI / 2 - 0.03;
    life4Lift(S);
    S.frame((dt) => play.playing() && time.set(hrs + dt * 1.2 > 19.5 ? 4.5 : hrs + dt * 1.2));
  },
};

// ---- The Sun's height and the shadow's length --------------------------------------------------------------------
const SUN_STICK = 2; // the stick in this scene is 2 units tall, so a shadow's length is a number of sticks
SIMS["sun-height-shadow"] = {
  title: "The Sun's height and the shadow's length",
  run(S) {
    const { T, scene } = S,
      g = sunGround(S, { house: false, stickH: SUN_STICK }),
      home = new T.Vector3(0, -60, 0), // a small lit Earth, hidden far below the ground, for the corner view
      globe = new T.Mesh(
        new T.SphereGeometry(1.2, 48, 32),
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 1 }),
      ),
      ray = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffc83d })),
      tri = new T.LineLoop(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffffff })),
      rim = new T.Mesh(
        new T.RingGeometry(0.55, 0.6, 48),
        new T.MeshBasicMaterial({ color: 0xffffff, side: T.DoubleSide }),
      ),
      you = new T.Mesh(new T.SphereGeometry(0.1, 12, 8), new T.MeshBasicMaterial({ color: 0xff3b6b })),
      angle = life4Name(S, "", [0, 0, 0], 0.45),
      rayName = life4Name(S, "Sun's ray", [0, 0, 0], 0.4),
      side = new T.PerspectiveCamera(32, 1, 0.1, 100);
    let lat = 28.6,
      day = 354,
      hrs = 12,
      numbers = false,
      showTri = true;
    globe.position.copy(home);
    rim.rotation.x = -Math.PI / 2;
    rim.position.set(0, 1.2, 0).add(home);
    you.position.copy(rim.position);
    scene.add(globe, ray, tri, rim, you);
    side.position.set(8, -59.4, 0);
    side.lookAt(home.x, home.y + 0.2, home.z);
    S.inset(side, "You are the red dot", [0.7, 0.52, 0.26]);
    const pts = (...p) => p.map((v) => new T.Vector3(...v)),
      redraw = () => {
        const dec = sunDecl(day),
          r = g.put(lat, dec, hrs - 12),
          sky = sunBearing(r.dir),
          close = r.alt > 3 && r.len < 14,
          top = [0, SUN_STICK, 0],
          sunAt = r.dir.map((v) => v * SUN_AWAY);
        g.path(lat, dec);
        // the little Earth turned so that you are on top, lit by the very same Sun
        earthPlaceOnTop(T, globe, lat, 77);
        ray.visible = tri.visible = angle.visible = rayName.visible = showTri && close;
        if (close) {
          ray.geometry.dispose();
          ray.geometry = new T.BufferGeometry().setFromPoints(pts(sunAt, r.tip));
          tri.geometry.dispose();
          tri.geometry = new T.BufferGeometry().setFromPoints(pts(top, [0, 0, 0], r.tip));
          angle.position.set(r.tip[0], 1.3, r.tip[2]);
          rayName.position.set((sunAt[0] + r.tip[0]) / 2, (sunAt[1] + r.tip[1]) / 2 + 0.5, (sunAt[2] + r.tip[2]) / 2);
          angle.userData.set(r.alt > 88.5 ? "Sun straight overhead" : `Sun height ${Math.round(r.alt)}°`);
        }
        const place = `${dateName(day)}, ${earthClock(hrs)}, ${lat.toFixed(1)}° N: `,
          why = "High Sun, short shadow. The Earth's lean changes the Sun's height. Never look at the Sun.";
        S.say(
          r.alt <= 0
            ? `${place}the Sun is under the ground, so no shadow.`
            : r.alt > 88.5
              ? `${place}the Sun is straight overhead: almost no shadow, a Zero Shadow Day! Only between the Tropics. ${why}`
              : `${place}the Sun is ${Math.round(r.alt)}° high in the ${sky}; the shadow points ${sunOpposite(sky)}${numbers ? ` and is ${r.len > 30 ? "very long" : r.len.toFixed(1) + " sticks long"}` : ""}. ${why}`,
        );
      },
      latS = sunSlider(
        S,
        "Latitude",
        [5, 38, lat, 0.1],
        (v) => `${v.toFixed(1)}° N`,
        (v) => ((lat = v), redraw()),
      ),
      dayS = sunDaySlider(S, "Day of the year", day, (v) => ((day = v), redraw()));
    sunClockSlider(S, "Time by the Sun", [4.5, 19.5, hrs], (v) => ((hrs = v), redraw()));
    S.buttons(SUN_PLACES.map((p) => [p.name, () => latS.set(p.lat)]));
    S.buttons([
      [
        "Zero Shadow Day",
        () => {
          latS.set(13.1);
          dayS.set(114);
        },
      ],
    ]);
    S.toggle("Show the triangle", true, (on) => ((showTri = on), redraw()));
    S.toggle("Show numbers", false, (on) => ((numbers = on), redraw()));
    S.orbit.target.set(0, 2.4, 0);
    S.camera.position.set(6, 8.2, 15.5);
    S.camera.fov = 34;
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 22;
    S.orbit.maxPolarAngle = Math.PI / 2 - 0.03;
    life4Lift(S);
  },
};

// ---- Is the Sun moving, or is the Earth? -------------------------------------------------------------------------
// the arrow round the north pole that shows which way the Earth turns (anticlockwise seen from above)
const sunSpinArrow = (T, r, y) => {
  const arrow = new T.Group(),
    mat = new T.MeshBasicMaterial({ color: 0x7be07b }),
    end = 1.5 * Math.PI,
    head = new T.Mesh(new T.ConeGeometry(0.1, 0.25, 12), mat),
    ring = new T.Mesh(new T.TorusGeometry(r, 0.025, 8, 48, end), mat);
  ring.rotation.x = -Math.PI / 2;
  head.position.set(r * Math.cos(end), 0, -r * Math.sin(end));
  head.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), new T.Vector3(-Math.sin(end), 0, -Math.cos(end)));
  arrow.add(ring, head);
  arrow.position.y = y;
  return arrow;
};
SIMS["spin-or-sun"] = {
  title: "Is the Sun moving, or is the Earth?",
  run(S) {
    const { T, scene, camera } = S,
      R = 2,
      place = SUN_PLACES[1],
      up = new T.Vector3(0, 1, 0),
      mat = (color) => new T.MeshBasicMaterial({ color }),
      onLayer = (obj, n) => obj.traverse((o) => o.layers.set(n)), // layer 2 is seen only in the ground view
      globe = new T.Group(),
      kid = new T.Group(),
      ground = new T.Group(),
      groundMat = mat(0x4f7a3a),
      dome = new T.Mesh(new T.SphereGeometry(40, 24, 16), new T.MeshBasicMaterial({ side: T.BackSide })),
      farSun = new T.Mesh(new T.SphereGeometry(2.4, 24, 12), mat(0xffc83d)),
      look = new T.PerspectiveCamera(100, 1, 0.1, 100),
      sunBall = new T.Mesh(new T.SphereGeometry(0.45, 24, 12), mat(0xffc83d)),
      pole = new T.Line(
        new T.BufferGeometry().setFromPoints([new T.Vector3(0, -R * 1.3, 0), new T.Vector3(0, R * 1.3, 0)]),
        new T.LineBasicMaterial({ color: 0xcfd8ff, transparent: true, opacity: 0.6 }),
      );
    S.sun.position.set(10, 0, 0);
    S.sun.intensity = 2.8;
    S.ambient.intensity = 0.25;
    globe.add(
      new T.Mesh(new T.SphereGeometry(R, 64, 40), new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 1 })),
    );
    kid.add(
      simAt(new T.Mesh(new T.ConeGeometry(0.1, 0.34, 12), new T.MeshStandardMaterial({ color: 0xff3b6b })), 0, 0.17, 0),
      simAt(new T.Mesh(new T.SphereGeometry(0.09, 12, 8), new T.MeshStandardMaterial({ color: 0xffd9a8 })), 0, 0.4, 0),
    );
    kid.position.copy(onEarth(T, place.lat, place.lon, R));
    kid.quaternion.setFromUnitVectors(up, kid.position.clone().normalize());
    globe.add(kid);
    sunBall.position.set(4.6, 0.8, 0);
    // what you see standing on the ground in Delhi: flat ground, a stick, a sky that changes colour, and a far Sun
    dome.rotation.x = Math.PI;
    const disc = new T.Mesh(new T.CircleGeometry(6, 48), groundMat);
    disc.rotation.x = -Math.PI / 2;
    ground.add(disc, dome);
    // a tree to the east, a tree to the west and a house to the south, so you can tell which way you look
    for (const [x, z] of [
      [4, 0],
      [-4, 0],
    ])
      ground.add(
        simAt(new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 0.9, 8), mat(0x7a4a2a)), x, 0.45, z),
        simAt(new T.Mesh(new T.SphereGeometry(0.7, 16, 12), mat(0x2f7a3a)), x, 1.3, z),
      );
    ground.add(
      simAt(new T.Mesh(new T.BoxGeometry(1.6, 1, 1.2), mat(0xe9d9b8)), 0, 0.5, 4.5),
      simAt(new T.Mesh(new T.ConeGeometry(1.2, 0.6, 4), mat(0xb4523a)), 0, 1.3, 4.5),
    );
    onLayer(ground, 2);
    farSun.layers.set(2);
    look.layers.set(2);
    scene.add(globe, sunBall, pole, sunSpinArrow(T, 1.0, R * 1.35), ground, farSun);
    for (const z of [-0.8, 0, 0.8])
      scene.add(
        new T.ArrowHelper(new T.Vector3(-1, 0, 0), new T.Vector3(4.0, 0.8 + z * 0.4, z), 1, 0xffc83d, 0.3, 0.17),
      );
    life4Name(S, "Sun, far away", [4.3, 1.9, 0], 0.55);
    life4Name(S, "sunlight", [3.4, -0.2, 0], 0.5);
    life4Name(S, "Earth turns this way", [0, R * 1.35 + 0.8, 0], 0.5);
    life4Name(S, "Earth", [1.4, -2.5, 0.5], 0.6);
    life4Name(S, "axis", [0, -R * 1.3 - 0.5, 0], 0.5);
    const you = life4Name(S, `${place.name} (you)`, [0, 0, 0], 0.45);
    S.inset(look, `Your view in ${place.name}`, [0.01, 0.55, 0.26]);
    S.orbit.target.set(0.9, -0.4, 0);
    camera.position.set(3.7, 2.6, 12.8);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 16;
    life4Lift(S);

    let hrs = 8,
      yaw = -90; // which way you look: 0 south, -90 east, 90 west (degrees)
    const play = sunPlay(S, "Spin"),
      update = () => {
        globe.rotation.y = (-place.lon + (hrs - 12) * 15) * DEG;
        globe.updateMatrixWorld(true);
        const pos = kid.getWorldPosition(new T.Vector3()),
          n = pos.clone().normalize(),
          north = up.clone().addScaledVector(n, -n.y).normalize(),
          east = north.clone().cross(n),
          south = north.clone().negate(),
          s = n.x, // the Sun lies along +x, so this is the sine of its height above your horizon
          [pitch, turn] = [20 * DEG, yaw * DEG],
          way = south
            .clone()
            .multiplyScalar(Math.cos(turn))
            .addScaledVector(east, -Math.sin(turn))
            .multiplyScalar(Math.cos(pitch))
            .addScaledVector(n, Math.sin(pitch));
        ground.position.copy(pos);
        ground.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(east, n, south));
        groundMat.color.setHex(0x4f7a3a).multiplyScalar(0.2 + 0.8 * Math.max(0, Math.min(1, s * 4 + 0.3)));
        dome.material.color.set(sunSky(T, s));
        farSun.position.copy(pos).add(new T.Vector3(30, 0, 0));
        farSun.visible = s > -0.02;
        look.up.copy(n);
        look.position.copy(pos).addScaledVector(n, 0.45);
        look.lookAt(look.position.clone().add(way));
        you.position.copy(pos).addScaledVector(n, 0.75);
        you.visible = n.dot(camera.position.clone().normalize()) > 0.2;
        const alt = Math.asin(s) / DEG,
          clock = `In ${place.name} it is ${earthClock(hrs)}`,
          end = "From space the Sun stays still; the Earth turns, west to east. (Not to scale.)";
        S.say(
          alt <= 0
            ? `${clock}: night. The Earth has turned ${place.name} away from the Sun. ${end}`
            : `${clock}: the Sun looks ${sunHeightWord(alt)} in the ${sunBearing([east.x, 0, south.x])} and seems to cross the sky. ${end}`,
        );
      },
      time = sunClockSlider(S, "Time in Delhi", [0, 24, hrs], (v) => ((hrs = v), update()));
    S.buttons(
      [
        ["Look east", -90],
        ["Look south", 0],
        ["Look west", 90],
      ].map(([name, y]) => [name, () => ((yaw = y), update())]),
    );
    S.buttons([play.button]);
    S.frame((dt) => play.playing() && time.set((hrs + dt * 1.5) % 24));
  },
};

// ---- Noon travels west ---------------------------------------------------------------------------------------------
const SUN_IST_LON = 82.5; // the line of longitude that Indian clocks follow
const SUN_NOON_CITIES = [
  { name: "Dwarka", lat: 22.2, lon: 69, color: 0x7be07b },
  { name: "Dibrugarh", lat: 27.5, lon: 94.9, color: 0x4fd8ff },
];
SIMS["noon-travels-west"] = {
  title: "Noon travels west",
  run(S) {
    const { T, scene, camera } = S,
      R = 2,
      globe = new T.Group(),
      pins = SUN_NOON_CITIES.map((c) => {
        const pin = new T.Mesh(new T.SphereGeometry(0.07, 12, 8), new T.MeshBasicMaterial({ color: c.color }));
        pin.position.copy(onEarth(T, c.lat, c.lon, R * 1.01));
        globe.add(pin);
        return { pin, label: S.label("", [0, 0, 0], 0.85) };
      }),
      clockLine = new T.Line(
        new T.BufferGeometry().setFromPoints(
          Array.from({ length: 31 }, (_, i) => onEarth(T, -10 + (i * 55) / 30, SUN_IST_LON, R * 1.012)),
        ),
        new T.LineBasicMaterial({ color: 0xff5fa2 }),
      ),
      noonLine = new T.Line(
        new T.BufferGeometry().setFromPoints(
          Array.from({ length: 41 }, (_, i) => {
            const a = ((-85 + (i * 170) / 40) * Math.PI) / 180;
            return new T.Vector3(R * 1.012 * Math.cos(a), R * 1.012 * Math.sin(a), 0);
          }),
        ),
        new T.LineBasicMaterial({ color: 0xffc83d }),
      ),
      sunBall = new T.Mesh(new T.SphereGeometry(0.4, 24, 12), new T.MeshBasicMaterial({ color: 0xffc83d }));
    S.sun.position.set(10, 0, 0);
    S.sun.intensity = 2.8;
    S.ambient.intensity = 0.22;
    globe.add(
      new T.Mesh(new T.SphereGeometry(R, 64, 40), new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 1 })),
      clockLine,
    );
    sunBall.position.set(5, 0.5, 0);
    scene.add(globe, noonLine, sunBall);
    for (const z of [-0.8, 0, 0.8])
      scene.add(
        new T.ArrowHelper(new T.Vector3(-1, 0, 0), new T.Vector3(4.4, 0.5 + z * 0.4, z), 1, 0xffc83d, 0.3, 0.17),
      );
    life4Name(S, "Sun, far away", [4.7, 1.6, 0], 0.55);
    life4Name(S, "yellow arrows: sunlight", [3.6, -1.1, 0.6], 0.5);
    life4Name(S, "yellow arc: noon line", [1.5, 2.5, 0], 0.5);
    life4Name(S, "Earth", [-2.3, 0.2, 1.6], 0.6);
    const istName = life4Name(S, "pink: 82.5° E, India's clock", [0, 0, 0], 0.5);
    S.orbit.target.set(1.2, 0, 0);
    camera.position.set(3, 9.4, 5.4);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 14;
    life4Lift(S);

    let ist = 12;
    const play = sunPlay(S, "Turn the Earth"),
      sunTime = (c) => ist + (c.lon - SUN_IST_LON) / 15,
      update = () => {
        globe.rotation.y = (-SUN_IST_LON + (ist - 12) * 15) * DEG;
        globe.updateMatrixWorld(true);
        const eye = camera.position.clone().normalize(),
          across = new T.Vector3().setFromMatrixColumn(camera.matrixWorld, 0);
        SUN_NOON_CITIES.forEach((c, i) => {
          const { pin, label } = pins[i],
            n = pin.getWorldPosition(new T.Vector3()).normalize();
          label.userData.set(`${c.name} ${earthClock(sunTime(c))}`);
          // each name is moved to its own side of the picture, so the two do not cover each other
          label.position
            .copy(n)
            .multiplyScalar(R * 1.1)
            .addScaledVector(across, i ? 1.1 : -1.1);
          label.visible = n.dot(eye) > 0.25;
        });
        istName.position.copy(onEarth(T, -8, SUN_IST_LON, R * 1.12)).applyMatrix4(globe.matrixWorld);
        istName.visible = clockLine.visible && istName.position.clone().normalize().dot(eye) > 0.25;
        S.say(
          `Every clock in India says ${earthClock(ist)}. By the Sun it is ${earthClock(sunTime(SUN_NOON_CITIES[0]))} in Dwarka but ${earthClock(sunTime(SUN_NOON_CITIES[1]))} in Dibrugarh: noon travels west, 4 minutes for each degree. (Not to scale.)`,
        );
      },
      time = sunClockSlider(S, "Indian clock (IST)", [0, 24, ist], (v) => ((ist = v), update()));
    S.toggle("Show the line Indian clocks follow", true, (on) => (clockLine.visible = on));
    S.buttons([play.button]);
    S.frame((dt) => (play.playing() ? time.set((ist + dt * 1.5) % 24) : update()));
  },
};

// ---- The Pole Star and your latitude -------------------------------------------------------------------------------
// the bright stars, as [name, right ascension in hours, declination in degrees]; they are put in groups below
const SKY_POLE = ["Dhruva", 2.53, 89.26];
const SKY_SAPTA = [
  ["Kratu", 11.06, 61.75],
  ["Pulaha", 11.03, 56.38],
  ["Pulastya", 11.9, 53.69],
  ["Atri", 12.26, 57.03],
  ["Angira", 12.9, 55.96],
  ["Vasishtha", 13.4, 54.93],
  ["Marichi", 13.79, 49.31],
];
const SKY_CASS = [
  ["Caph", 0.15, 59.15],
  ["Schedar", 0.68, 56.54],
  ["Gamma", 0.95, 60.72],
  ["Ruchbah", 1.43, 60.24],
  ["Segin", 1.91, 63.67],
];
const SKY_ORION = [
  ["Betelgeuse", 5.92, 7.41],
  ["Bellatrix", 5.42, 6.35],
  ["Mintaka", 5.53, -0.3],
  ["Alnilam", 5.6, -1.2],
  ["Alnitak", 5.68, -1.94],
  ["Saiph", 5.8, -9.67],
  ["Rigel", 5.24, -8.2],
];
// which stars are joined by a line: numbers count along the list [Dhruva, Saptarishi, Cassiopeia, Orion, Sirius]
const SKY_LINES = [
  [1, 2, 2, 3, 3, 4, 4, 1, 4, 5, 5, 6, 6, 7], // the Saptarishi: the bowl, then the handle
  [8, 9, 9, 10, 10, 11, 11, 12], // Cassiopeia
  [13, 14, 13, 17, 14, 15, 15, 16, 16, 17, 17, 18, 15, 19], // Orion: shoulders, belt, legs
];
SIMS["pole-star-height"] = {
  title: "The Pole Star and your latitude",
  run(S) {
    const { T, scene, camera } = S,
      DOME = 10,
      home = new T.Vector3(0, -60, 0), // a small Earth, hidden far below the ground, for the corner view
      named = [SKY_POLE, ...SKY_SAPTA, ...SKY_CASS, ...SKY_ORION, ["Sirius", 6.75, -16.72]],
      sirius = named.length - 1,
      // faint stars: the same every time, from a simple repeating "random" number
      faint = (() => {
        let seed = 7;
        const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
        return Array.from({ length: 260 }, () => ["", rnd() * 24, (Math.asin(rnd() * 2 - 1) * 180) / Math.PI]);
      })(),
      dots = (list, size, color) => {
        const pts = new T.Points(
          new T.BufferGeometry().setAttribute("position", new T.Float32BufferAttribute(list.length * 3, 3)),
          new T.PointsMaterial({
            size,
            color,
            map: simFade(
              T,
              [
                [0, "rgba(255,255,255,1)"],
                [0.35, "rgba(255,255,255,.85)"],
                [1, "rgba(255,255,255,0)"],
              ],
              32,
            ),
            transparent: true,
            depthWrite: false,
            sizeAttenuation: false,
            blending: T.AdditiveBlending,
          }),
        );
        pts.frustumCulled = false;
        scene.add(pts);
        return pts;
      },
      bright = dots(named, 11, 0xfff1c4),
      dim = dots(faint, 4, 0xaab8e0),
      lines = new T.LineSegments(
        new T.BufferGeometry().setAttribute("position", new T.Float32BufferAttribute(SKY_LINES.flat().length * 3, 3)),
        new T.LineBasicMaterial({ color: 0x9fb4e0, transparent: true, opacity: 0.55 }),
      ),
      pointers = new T.LineSegments(
        new T.BufferGeometry().setAttribute("position", new T.Float32BufferAttribute(4 * 3, 3)),
        new T.LineBasicMaterial({ color: 0xffc83d }),
      ),
      trails = new T.LineSegments(
        new T.BufferGeometry(),
        new T.LineBasicMaterial({ color: 0x7fa0ff, transparent: true, opacity: 0.55 }),
      ),
      ground = new T.Mesh(new T.CircleGeometry(DOME + 3, 64), new T.MeshBasicMaterial({ color: 0x16241c })),
      globe = new T.Mesh(new T.SphereGeometry(1.2, 48, 32), new T.MeshBasicMaterial({ map: earthSkin(T) })),
      rim = new T.Mesh(
        new T.RingGeometry(0.75, 0.8, 48),
        new T.MeshBasicMaterial({ color: 0xffffff, side: T.DoubleSide }),
      ),
      you = new T.Mesh(new T.SphereGeometry(0.1, 12, 8), new T.MeshBasicMaterial({ color: 0xff3b6b })),
      toStar = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffc83d })),
      axis = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffffff })),
      side = new T.PerspectiveCamera(34, 1, 0.1, 100),
      names = [
        ["Pole Star", 0],
        ["Saptarishi", 4],
        ["Cassiopeia", 9],
        ["Orion", 16],
        ["Sirius", sirius],
      ].map(([text, i]) => ({ i, label: S.label(text, [0, 0, 0], 0.8) })),
      pointerName = S.label("pointer stars", [0, 0, 0], 0.6);
    let lat = 28.6,
      hrs = 0,
      trailsOn = false,
      focus = true; // turn your head to the Pole Star the next time the picture is drawn
    S.sun.intensity = 0;
    S.ambient.intensity = 1;
    ground.rotation.x = -Math.PI / 2;
    ground.position.y = 0;
    const compass = [
      ["North", 0, -1],
      ["South", 0, 1],
      ["East", 1, 0],
      ["West", -1, 0],
    ].map(([name, x, z]) => S.label(name, [x * 9.4, 0.6, z * 9.4], 0.6));
    globe.position.copy(home);
    rim.rotation.x = -Math.PI / 2;
    rim.position.set(0, 1.2, 0).add(home);
    you.position.copy(rim.position);
    side.position.set(8, home.y + 0.6, 0);
    side.lookAt(home.x, home.y + 0.3, home.z);
    scene.add(
      ground,
      lines,
      pointers,
      trails,
      globe,
      rim,
      you,
      toStar,
      axis,
      new T.LineLoop(
        new T.BufferGeometry().setFromPoints(
          Array.from(
            { length: 96 },
            (_, i) => new T.Vector3(Math.cos(i / 15.28) * DOME, 0.03, Math.sin(i / 15.28) * DOME),
          ),
        ),
        new T.LineBasicMaterial({ color: 0x6f90b8 }),
      ),
    );
    S.inset(side, "Earth side view: axis → Dhruva", [0.01, 0.58, 0.26]);
    // you stand at the middle of the ground and turn your head: dragging looks around, and does not move you
    camera.fov = 78;
    camera.position.set(0, 0.15, 0);
    S.orbit.enableZoom = false;
    S.orbit.rotateSpeed = -0.35;
    const dirOf = ([, ra, dec]) => skyDir(lat, dec, 8 + hrs - ra),
      at3 = (d, r = DOME - 0.2) => d.map((v) => v * r),
      setPoints = (obj, flat) => {
        const a = obj.geometry.attributes.position;
        a.array.set(flat);
        a.needsUpdate = true;
      },
      drawTrails = () => {
        const out = [];
        for (const star of named.filter((_, i) => i < 13 || i === 16 || i === sirius))
          for (let i = 0; i < 48; i++) {
            const a = at3(skyDir(lat, star[2], (i / 48) * 24)),
              b = at3(skyDir(lat, star[2], ((i + 1) / 48) * 24));
            if (a[1] > 0 && b[1] > 0) out.push(...a, ...b);
          }
        trails.geometry.dispose();
        trails.geometry = new T.BufferGeometry().setAttribute("position", new T.Float32BufferAttribute(out, 3));
      },
      update = () => {
        const where = named.map(dirOf);
        setPoints(
          bright,
          where.flatMap((d) => at3(d)),
        );
        setPoints(
          dim,
          faint.flatMap((f) => at3(dirOf(f))),
        );
        setPoints(
          lines,
          SKY_LINES.flat().flatMap((k) => at3(where[k])),
        );
        // the two pointer stars, Pulaha and Kratu, point to Dhruva
        setPoints(pointers, [...at3(where[2]), ...at3(where[1]), ...at3(where[1]), ...at3(where[0])]);
        names.forEach(({ i, label }) => {
          const [x, y, z] = at3(where[i], DOME - 0.6);
          label.position.set(x, y + 0.5, z);
          label.userData.up = y > 0.3;
        });
        // the small Earth: you on top, the Earth's axis pointing up towards the Pole Star
        earthPlaceOnTop(T, globe, lat, 77);
        const lean = new T.Vector3(0, Math.sin(lat * DEG), -Math.cos(lat * DEG));
        axis.geometry.dispose();
        axis.geometry = new T.BufferGeometry().setFromPoints([
          home.clone().addScaledVector(lean, -2),
          home.clone().addScaledVector(lean, 2.6),
        ]);
        toStar.geometry.dispose();
        toStar.geometry = new T.BufferGeometry().setFromPoints([
          rim.position,
          rim.position.clone().addScaledVector(lean, 2.2),
        ]);
        const [px, pole, pz] = where[0];
        if (focus) {
          // look a little below the Pole Star, so that it stays clear of the text panel
          const flat = Math.hypot(px, pz) || 1,
            tilt = Math.max(-1.2, Math.asin(pole) - 12 * DEG);
          S.orbit.target.set(
            (px / flat) * Math.cos(tilt) * 0.001,
            0.15 + Math.sin(tilt) * 0.001,
            (pz / flat) * Math.cos(tilt) * 0.001,
          );
          focus = false;
        }
        const [mx, my, mz] = [1, 2, 3].map((k) => (at3(where[1])[k - 1] + at3(where[2])[k - 1]) / 2);
        pointerName.position.set(mx, my + 0.6, mz);
        pointerName.userData.up = my > 0.3;
        S.say(
          `Latitude ${lat.toFixed(1)}° N, ${earthClock(20 + hrs)}: Dhruva, the Pole Star, is ${Math.round(Math.asin(pole) / DEG)}° above the north horizon, about your latitude. ${lat < 3 ? "(On the equator it sits on the horizon.) " : ""}The sky seems to circle Dhruva, which hardly moves. Drag to look around.`,
        );
      },
      latS = sunSlider(
        S,
        "Latitude",
        [0, 89, lat, 0.1],
        (v) => `${v.toFixed(1)}° N`,
        (v) => ((lat = v), (focus = true), update(), drawTrails()),
      ),
      play = sunPlay(S, "Turn the sky"),
      timeS = sunSlider(
        S,
        "Night passes",
        [0, 12, hrs, 0.05],
        (v) => `${v.toFixed(1)} h`,
        (v) => ((hrs = v), update()),
      );
    S.buttons(SUN_PLACES.map((p) => [p.name, () => latS.set(p.lat)]));
    S.buttons([["Look at the Pole Star", () => ((focus = true), update())]]);
    S.toggle("Show star paths", trailsOn, (on) => (trails.visible = on));
    S.toggle("Join the stars", true, (on) => ((lines.visible = on), (pointers.visible = on)));
    S.buttons([play.button]);
    S.frame((dt) => {
      if (play.playing()) timeS.set((hrs + dt * 1.2) % 12);
      // a name is shown only while its star is above the horizon and in front of you (not pulled in from the side)
      const gaze = camera.getWorldDirection(new T.Vector3()),
        ahead = (label, cone) => label.position.clone().normalize().dot(gaze) > cone;
      for (const { label } of names) label.visible = label.userData.up && ahead(label, 0.75);
      pointerName.visible = pointerName.userData.up && lines.visible && ahead(pointerName, 0.75);
      for (const label of compass) label.visible = ahead(label, 0.6);
    });
    drawTrails();
  },
};

// ---- The Saptarishi from the side ---------------------------------------------------------------------------------
const SKY_SAPTA_LY = [123, 79, 84, 81, 83, 83, 104]; // how far each of the seven is, in light-years (measured by Gaia and Hipparcos)
SIMS["saptarishi-side"] = {
  title: "The Saptarishi from the side",
  run(S) {
    const { T, scene, camera } = S,
      field = new T.Group(), // the stars placed by where they lie in the sky and how far they are; turned so north is up
      spot = ([, ra, dec], i) => {
        const d = SKY_SAPTA_LY[i] / 20,
          [a, b] = [ra * 15 * DEG, dec * DEG];
        return new T.Vector3(d * Math.cos(b) * Math.cos(a), d * Math.cos(b) * Math.sin(a), d * Math.sin(b));
      },
      where = SKY_SAPTA.map(spot),
      pairs = [1, 2, 2, 3, 3, 4, 4, 1, 4, 5, 5, 6, 6, 7].map((k) => where[k - 1]),
      lines = new T.LineSegments(
        new T.BufferGeometry().setFromPoints(pairs),
        new T.LineBasicMaterial({ color: 0x9fb4e0, transparent: true, opacity: 0.8 }),
      ),
      toEarth = new T.LineSegments(
        new T.BufferGeometry().setFromPoints(where.flatMap((p) => [new T.Vector3(), p])),
        new T.LineBasicMaterial({ color: 0xffc83d, transparent: true, opacity: 0.5 }),
      ),
      earth = new T.Mesh(new T.SphereGeometry(0.2, 24, 16), new T.MeshBasicMaterial({ map: earthSkin(T) }));
    for (const p of where)
      field.add(
        simAt(
          new T.Mesh(new T.SphereGeometry(0.09, 16, 12), new T.MeshBasicMaterial({ color: 0xffd27a })),
          p.x,
          p.y,
          p.z,
        ),
      );
    field.add(lines, toEarth);
    field.rotation.x = -Math.PI / 2; // (x, y, z) -> (x, z, -y): the sky's north pole is up
    earth.visible = false;
    scene.add(field, earth);
    const flat = SKY_SAPTA.map((_, i) => where[i].clone().applyEuler(field.rotation)),
      mid = flat.reduce((m, p) => m.add(p), new T.Vector3()).multiplyScalar(1 / 7),
      back = mid.clone().negate(), // from the middle of the seven to Earth
      across = back
        .clone()
        .cross(new T.Vector3(0, 1, 0))
        .normalize(),
      // each name sits a little above or below its star, so that names close together do not cover each other
      lift = [0.38, 0.38, -0.38, 0.75, -0.38, 0.38, -0.38],
      names = SKY_SAPTA.map(([name], i) =>
        S.label(
          name,
          flat[i]
            .clone()
            .add(new T.Vector3(0, lift[i], 0))
            .toArray(),
          0.27,
        ),
      ),
      farName = S.label("yellow lines: how far", [0, 0, 0], 0.3),
      earthName = S.label("Earth (you)", [0, 0.5, 0], 0.3);
    for (const n of [...names, farName, earthName]) (n.userData.s0 = n.scale.clone()), (n.userData.tw0 = n.userData.tw);
    S.ambient.intensity = 1;
    S.sun.intensity = 0;
    camera.fov = 38;
    S.orbit.minDistance = 1.5;
    S.orbit.maxDistance = 20;
    // the viewpoint goes round the seven stars on a circle that starts at Earth
    const fly = (deg) => {
      const turn = deg * DEG,
        // the eye goes round, and backs away as it goes so that the seven and the Earth both stay in the picture
        eye = back
          .clone()
          .multiplyScalar(Math.cos(turn))
          .addScaledVector(across.clone().cross(back), Math.sin(turn))
          .multiplyScalar(1 + 2.8 * Math.sin(turn));
      // the view sits a little low, so that the stars stay clear of the text panel; names grow with the distance
      const k = Math.pow(eye.length() / back.length(), 0.7);
      const low = (0.1 + 0.11 * Math.sin(turn)) * eye.length();
      camera.position.copy(mid).add(eye).y -= low;
      S.orbit.target.copy(mid).y -= low;
      [...names, farName, earthName].forEach((n) => {
        n.scale.copy(n.userData.s0).multiplyScalar(k);
        n.userData.tw = n.userData.tw0 * k;
      });
      names.forEach((n, i) => (n.position.y = flat[i].y + lift[i] * k));
      farName.position.copy(mid).multiplyScalar(0.5).y += 0.5 * k;
      earthName.position.y = 0.5 * k;
      earth.visible = earthName.visible = deg > 6;
      S.say(
        deg < 6
          ? "From Earth the seven stars look like a ladle on one flat sky. Fly round them with the slider."
          : `The stars are at very different distances: Kratu is ${SKY_SAPTA_LY[0]} light-years away, Marichi ${SKY_SAPTA_LY[6]}, the other five 79 to 84. They look like neighbours only from Earth. (Stars drawn far too big.)`,
      );
    };
    const flyS = sunSlider(S, "Fly round", [0, 90, 0, 1], (v) => `${v}°`, fly);
    S.buttons([
      ["From Earth", () => flyS.set(0)],
      ["From the side", () => flyS.set(90)],
    ]);
    S.toggle("Join the stars", true, (on) => (lines.visible = on));
    S.toggle("Show how far", false, (on) => (toEarth.visible = farName.visible = on));
    farName.visible = false;
    S.toggle("Show names", true, (on) => names.forEach((n) => (n.visible = on)));
  },
};

// ---- The cut-open Sun ----------------------------------------------------------------------------------------------
const SUN_LAYERS = [
  {
    name: "Core",
    text: "The core is the very middle. It is squeezed and so hot that hydrogen joins to make helium, and that gives the Sun its energy.",
    num: "About 15 million °C (1.5 crore degrees).",
  },
  {
    name: "Radiative zone",
    text: "Energy goes outwards here as light, bumping from atom to atom. It takes thousands of years to cross this zone.",
    num: "From a quarter to seven tenths of the way out. About 2 million °C at its outer edge.",
  },
  {
    name: "Convection zone",
    text: "Hot gas rises, cools and sinks again, like boiling soup. The tops of these bubbles give the Sun its grainy look.",
    num: "The outer third of the way to the surface: 2 million °C at the bottom, 5,500 °C at the top.",
  },
  {
    name: "Surface",
    text: "There is no solid ground: the surface is where the gas gets thin enough for light to escape. Dark patches are sunspots, cooler places.",
    num: "About 5,500 °C. Sunspots are about 3,800 °C.",
  },
  {
    name: "Corona",
    text: "The Sun's outer air: thin, and hotter than the surface. We see it as a glow in a total eclipse (use eclipse glasses, never your eyes).",
    num: "More than a million °C.",
  },
];
// a pattern of grainy cells and a few dark spots for the Sun's surface
const sunGrain = (T) => {
  const c = document.createElement("canvas"),
    g = c.getContext("2d");
  let seed = 11;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  c.width = 512;
  c.height = 256;
  g.fillStyle = "#ffcf55";
  g.fillRect(0, 0, 512, 256);
  for (let i = 0; i < 1600; i++) {
    g.fillStyle = rnd() < 0.5 ? "rgba(255,244,170,.45)" : "rgba(230,130,20,.35)";
    g.beginPath();
    g.arc(rnd() * 512, rnd() * 256, 3 + rnd() * 6, 0, 7);
    g.fill();
  }
  g.fillStyle = "rgba(90,40,10,.8)";
  for (const [x, y, r] of [
    [120, 120, 11],
    [150, 132, 7],
    [350, 90, 9],
  ]) {
    g.beginPath();
    g.ellipse(x, y, r * 1.3, r, 0, 0, 7);
    g.fill();
  }
  return new T.CanvasTexture(c);
};
// the cut face: the layers as rings out from the middle (a ring is one share of the Sun's radius, which is 1)
const sunFaceTexture = (T) => {
  const c = document.createElement("canvas"),
    g = c.getContext("2d"),
    k = 512 / 2 / 1.3, // pixels for one share of the Sun's radius
    disc = (r, fill) => {
      g.fillStyle = fill;
      g.beginPath();
      g.arc(256, 256, r * k, 0, 7);
      g.fill();
    };
  c.width = c.height = 512;
  const glow = g.createRadialGradient(256, 256, 1.07 * k, 256, 256, 1.3 * k);
  glow.addColorStop(0, "rgba(255,255,255,.75)");
  glow.addColorStop(1, "rgba(255,255,255,0)");
  disc(1.3, glow);
  disc(1.07, "#ff5e88");
  disc(1.03, "#fff1a0");
  disc(1, "#ff7a1a");
  disc(0.7, "#ffbf45");
  disc(0.25, "#fff6c8");
  g.lineWidth = 3;
  g.strokeStyle = "rgba(120,60,0,.75)";
  // the radiative zone: light zigzagging outwards
  for (const a of [0.5, 1.4, 2.3, 3.2, 4.1, 5.0, 5.9]) {
    g.beginPath();
    g.moveTo(256 + Math.cos(a) * 0.28 * k, 256 + Math.sin(a) * 0.28 * k);
    for (let j = 1; j <= 6; j++)
      g.lineTo(
        256 + Math.cos(a + (j % 2 ? 0.14 : -0.14)) * (0.28 + j * 0.07) * k,
        256 + Math.sin(a + (j % 2 ? 0.14 : -0.14)) * (0.28 + j * 0.07) * k,
      );
    g.stroke();
  }
  // the convection zone: loops of rising and sinking gas
  g.strokeStyle = "rgba(255,240,170,.95)";
  for (const a of [0.2, 0.9, 1.6, 2.3, 3.0, 3.7, 4.4, 5.1, 5.8]) {
    g.beginPath();
    g.ellipse(256 + Math.cos(a) * 0.85 * k, 256 + Math.sin(a) * 0.85 * k, 0.07 * k, 0.11 * k, a, 0, 7);
    g.stroke();
  }
  return new T.CanvasTexture(c);
};
SIMS["cut-open-sun"] = {
  title: "The cut-open Sun",
  run(S) {
    const { T, scene } = S,
      shell = new T.Mesh(
        new T.SphereGeometry(1, 64, 48),
        new T.MeshBasicMaterial({ map: sunGrain(T), transparent: true }),
      ),
      faceMat = new T.MeshBasicMaterial({ map: sunFaceTexture(T), transparent: true, side: T.DoubleSide }),
      faces = [0, 1].map(() => {
        const face = new T.Mesh(new T.CircleGeometry(1.3, 64, -Math.PI / 2, Math.PI), faceMat);
        scene.add(face);
        return face;
      }),
      haze = new T.Sprite(
        new T.SpriteMaterial({
          map: simFade(
            T,
            [
              [0.3, "rgba(255,200,80,.9)"],
              [1, "rgba(255,160,40,0)"],
            ],
            256,
          ),
          transparent: true,
          opacity: 0.55,
          depthWrite: false,
          blending: T.AdditiveBlending,
        }),
      ),
      // for "Where is the edge?": thin layers of fog that fade out, instead of a sharp skin
      fog = Array.from({ length: 8 }, (_, i) => {
        const f = new T.Mesh(
          new T.SphereGeometry(1.02 + i * 0.05, 48, 32),
          new T.MeshBasicMaterial({ color: 0xffd060, transparent: true, opacity: 0.13 - i * 0.015, depthWrite: false }),
        );
        f.visible = false;
        scene.add(f);
        return f;
      }),
      // where each name sits on the cut face on the right: how far along the face and how high
      // (each name a little higher than the one inside it, a label's height apart, so no two names touch)
      spots = [
        [0.06, -0.5],
        [0.3, -0.15],
        [0.55, 0.2],
        [0.98, 0.55],
        [1.2, 0.9],
      ],
      names = SUN_LAYERS.map((l) => S.label(l.name, [0, 0, 0], 0.32)),
      whole = S.label("the Sun: a ball of gas", [0, 1.4, 0], 0.5),
      fuzz = S.label("fuzzy edge: no hard skin", [1.5, 0.6, 0], 0.5);
    let open = 100,
      pick = -1,
      numbers = false,
      edge = false;
    haze.scale.set(4.4, 4.4, 1);
    scene.add(shell, haze);
    S.orbit.minDistance = 3;
    S.orbit.maxDistance = 9;
    S.orbit.target.set(0, -0.8, 0);
    S.camera.position.set(-3.4, 1, 4.2);
    S.camera.fov = 40;
    const show = () => {
        const cut = edge ? 0 : open, // looking at the fuzzy edge, the Sun is whole
          half = (cut / 2) * DEG;
        shell.geometry.dispose();
        shell.geometry = new T.SphereGeometry(1, 64, 48, Math.PI / 2 + half, 2 * Math.PI - 2 * half);
        faces.forEach((f, i) => {
          f.visible = cut > 0;
          f.rotation.y = Math.PI + Math.PI / 2 + (i ? -half : half); // the two cut faces, each along its edge of the cut
        });
        names.forEach((n, i) => {
          const [along, up] = spots[i];
          n.position.set(
            Math.sin(half) * along + 0.08 * Math.cos(half),
            up,
            Math.cos(half) * along - 0.08 * Math.sin(half),
          );
          n.visible = cut > 8;
          n.scale.set(i === pick ? 3 : 2.56, i === pick ? 0.38 : 0.32, 1);
        });
        whole.visible = cut <= 8 && !edge;
        fuzz.visible = edge;
        shell.material.opacity = edge ? 0.25 : 1;
        fog.forEach((f) => (f.visible = edge));
        const l = SUN_LAYERS[pick];
        S.say(
          edge
            ? "There is no hard edge: the Sun is gas all the way out. The “surface” is where it gets thin enough for light to escape. (Fog drawn on purpose.)"
            : l
              ? `${l.name}: ${l.text}${numbers ? ` ${l.num}` : ""}`
              : `The Sun is a star: a huge ball of gas, not a fire. Deep inside, hydrogen joins to make helium. Tap a layer to read about it. (Not to scale. Never look at the Sun.)`,
        );
      },
      slice = S.slider("Cut it open", [0, 120, open, 1], "°", (v) => ((open = v), show()));
    S.buttons(
      SUN_LAYERS.slice(0, 3).map((l, i) => [l.name.replace(" zone", ""), () => ((pick = i), (edge = false), show())]),
    );
    S.buttons(SUN_LAYERS.slice(3).map((l, i) => [l.name, () => ((pick = i + 3), (edge = false), show())]));
    S.toggle("Where is the edge?", false, (on) => ((edge = on), show()));
    S.toggle("Show numbers", false, (on) => ((numbers = on), show()));
    S.buttons([["Whole Sun", () => slice.set(0)]]);
  },
};

// ---- Toy, torch and wall ---------------------------------------------------------------------------------------------
// card shapes for the toy, as corners [across, up] round the middle of the card
const SUN_SHAPES = {
  Star: Array.from({ length: 10 }, (_, i) => {
    const r = i % 2 ? 0.3 : 0.72,
      a = Math.PI / 2 + (i * Math.PI) / 5;
    return [r * Math.cos(a), r * Math.sin(a)];
  }),
  House: [
    [-0.6, -0.5],
    [0.6, -0.5],
    [0.6, 0.15],
    [0, 0.7],
    [-0.6, 0.15],
  ],
  Fish: [
    [0.7, 0],
    [0.35, 0.3],
    [0, 0.38],
    [-0.3, 0.25],
    [-0.7, 0.42],
    [-0.52, 0],
    [-0.7, -0.42],
    [-0.3, -0.25],
    [0, -0.38],
    [0.35, -0.3],
  ],
};
const sunInside = (poly, [x, y]) =>
  poly.reduce((inside, [x1, y1], i) => {
    const [x2, y2] = poly[(i + 1) % poly.length];
    return y1 > y !== y2 > y && x < ((x2 - x1) * (y - y1)) / (y2 - y1) + x1 ? !inside : inside;
  }, false);
const SUN_WALL = 4.5; // where the wall is
const SUN_TORCH_AT = -5; // where the torch is, and (in "far away" mode) how far back the Sun is
SIMS["toy-torch-wall"] = {
  title: "Toy, torch and wall",
  run(S) {
    const { T, scene } = S,
      LAMPS = [
        [0, 0],
        [0.9, 1.3],
      ], // each torch's height and sideways place, away from the middle
      mat = (color) => new T.MeshStandardMaterial({ color, roughness: 1 }),
      toy = new T.Mesh(new T.BufferGeometry(), mat(0xff9f1c)),
      post = new T.Mesh(new T.CylinderGeometry(0.04, 0.04, 1, 8), mat(0x7a4a2a)),
      lampGroups = LAMPS.map(() => {
        const g = new T.Group(),
          bulb = new T.Mesh(new T.SphereGeometry(1, 24, 16), new T.MeshBasicMaterial({ color: 0xfff2b0 })),
          body = new T.Mesh(new T.CylinderGeometry(0.28, 0.2, 0.9, 16), mat(0x444a5a));
        body.rotation.z = Math.PI / 2;
        body.position.x = -0.55;
        g.add(bulb, body);
        scene.add(g);
        return { g, bulb };
      }),
      // many tiny shadows, one for each spot on the torch's face: where they all overlap it is dark, and where only
      // some do it is a half-shadow. That is why a big torch gives a fuzzy edge.
      SPOTS = [
        [0, 0],
        ...Array.from({ length: 12 }, (_, i) => [
          Math.cos(i * 0.5236) * (i % 2 ? 0.55 : 1),
          Math.sin(i * 0.5236) * (i % 2 ? 0.55 : 1),
        ]),
      ],
      shadows = LAMPS.map(() =>
        SPOTS.map(() => {
          const m = new T.Mesh(
            new T.BufferGeometry(),
            new T.MeshBasicMaterial({ color: 0x0e1020, transparent: true, opacity: 0.085, depthWrite: false }),
          );
          m.rotation.y = -Math.PI / 2;
          scene.add(m);
          return m;
        }),
      ),
      rays = LAMPS.map(
        () =>
          new T.LineSegments(
            new T.BufferGeometry(),
            new T.LineBasicMaterial({ color: 0xffd860, transparent: true, opacity: 0.35 }),
          ),
      ),
      floor = new T.Mesh(new T.BoxGeometry(14, 0.2, 9), mat(0x9aa7b8)),
      wall = new T.Mesh(new T.BoxGeometry(0.2, 5.5, 9), new T.MeshBasicMaterial({ color: 0xf4ead6 }));
    let x = -1.4,
      size = 0.25,
      second = false,
      showRays = true,
      far = false,
      shape = "Star";
    S.sun.intensity = 0.6;
    S.sun.position.set(-4, 8, 6);
    S.ambient.intensity = 1.3;
    floor.position.set(-1, -0.1, 0);
    wall.position.set(SUN_WALL + 0.1, 2.75, 0);
    post.scale.y = 1;
    scene.add(floor, wall, toy, post, ...rays);
    const torchName = life4Name(S, "torch", [SUN_TORCH_AT, 2.5, 0], 0.6),
      toyName = life4Name(S, "toy (a card)", [0, 3.0, 0], 0.6),
      names = {
        shadow: life4Name(S, "shadow", [SUN_WALL - 0.4, 1.5, 0], 0.6),
        rays: life4Name(S, "yellow lines: light", [-3.4, 0.9, 1.8], 0.5),
        second: life4Name(S, "second torch", [SUN_TORCH_AT, 3.3, 1.3], 0.55),
      };
    life4Name(S, "wall", [SUN_WALL - 0.2, 4.9, -2.6], 0.6);
    life4Name(S, "floor", [3, 0.15, 3.8], 0.6);
    S.orbit.target.set(0.5, 1.5, 0);
    S.camera.position.set(-12.6, 4.6, 6.9);
    S.camera.fov = 45;
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 22;
    S.orbit.maxPolarAngle = Math.PI / 2 - 0.03;
    life4Lift(S);
    const draw = () => {
      const poly = SUN_SHAPES[shape],
        outline = new T.Shape(poly.map(([a, b]) => new T.Vector2(a, b))),
        geom = new T.ExtrudeGeometry(outline, { depth: 0.06, bevelEnabled: false }),
        flat = new T.ExtrudeGeometry(outline, { depth: 0.01, bevelEnabled: false }),
        lampX = far ? -400 : SUN_TORCH_AT,
        lit = LAMPS.map((_, k) => k === 0 || second),
        // a torch sized `size` close by, or the real Sun far away (it looks about half a degree wide)
        radius = far ? 1.85 : size,
        scale = (SUN_WALL - lampX) / (x - lampX);
      toy.geometry.dispose();
      toy.geometry = geom;
      toy.rotation.y = -Math.PI / 2;
      toy.position.set(x + 0.03, 1.5, 0);
      post.scale.y = 0.95;
      post.position.set(x, 0.475, 0);
      toyName.position.set(x, 2.8, 0);
      torchName.userData.set(far ? "Sun, far away" : "torch");
      names.rays.visible = showRays;
      names.rays.position.x = ((far ? x - 3 : lampX) + x) / 2;
      names.second.visible = second && !far;
      LAMPS.forEach(([up, side], k) => {
        const { g, bulb } = lampGroups[k],
          ly = 1.5 + up,
          rs = LAMPS.length && rays[k];
        g.visible = lit[k] && !far;
        g.position.set(lampX, ly, side);
        bulb.scale.setScalar(Math.max(size, 0.08));
        shadows[k].forEach((m, i) => {
          const [sy, sz] = SPOTS[i],
            y0 = ly + sy * radius,
            z0 = side + sz * radius;
          m.visible = lit[k];
          m.geometry.dispose();
          m.geometry = flat;
          m.scale.set(scale, scale, 1);
          m.position.set(SUN_WALL - 0.005, y0 * (1 - scale) + scale * 1.5, z0 * (1 - scale));
        });
        // light rays through a grid of points on the toy's card: stopped by the card, or going on to the wall
        const pts = [];
        for (let a = -0.8; a <= 0.81; a += 0.4)
          for (let b = -0.8; b <= 0.81; b += 0.4) {
            const from = far ? [x - 3, 1.5 + b, a + side] : [lampX, ly, side],
              hit = [x, 1.5 + b, a],
              blocked = sunInside(poly, [a, b]),
              end = blocked
                ? hit
                : [
                    SUN_WALL,
                    from[1] + ((hit[1] - from[1]) * (SUN_WALL - from[0])) / (hit[0] - from[0]),
                    from[2] + ((hit[2] - from[2]) * (SUN_WALL - from[0])) / (hit[0] - from[0]),
                  ];
            pts.push(...from, ...end);
          }
        rs.geometry.dispose();
        rs.geometry = new T.BufferGeometry().setAttribute("position", new T.Float32BufferAttribute(pts, 3));
        rs.visible = showRays && lit[k];
      });
      const near = (x + 3.2) / 6.4;
      S.say(
        `A shadow is where the toy blocks the light. ${
          far
            ? "Sunlight comes from so far that the shadow is the toy's size, wherever it stands."
            : near < 0.4
              ? "The toy is near the torch, so its shadow is big."
              : near > 0.7
                ? "The toy is near the wall, so its shadow is about its own size."
                : "Slide the toy nearer the torch and the shadow grows."
        } ${second ? "Two torches, two shadows. " : ""}${!far && size > 0.45 ? "A big torch gives fuzzy edges." : ""}`,
      );
    };
    sunSlider(
      S,
      "Toy: torch to wall",
      [-3.2, 3.2, x, 0.05],
      (v) => `${Math.round(((v + 3.2) / 6.4) * 100)}%`,
      (v) => ((x = v), draw()),
    );
    sunSlider(
      S,
      "Torch size",
      [0.03, 0.8, size, 0.01],
      (v) => (v < 0.15 ? "tiny" : v < 0.45 ? "medium" : "big"),
      (v) => ((size = v), draw()),
    );
    S.buttons(Object.keys(SUN_SHAPES).map((name) => [name, () => ((shape = name), draw())]));
    S.toggle("Second torch", false, (on) => ((second = on), draw()));
    S.toggle("Show light rays", true, (on) => ((showRays = on), draw()));
    S.toggle("Sunlight (far away)", false, (on) => ((far = on), draw()));
  },
};
