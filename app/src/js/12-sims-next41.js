/* 3D scenes about shadows, how we see and living light (topics light.shadows, light.how-we-see, light.living-light; lists:
   app/content/3d_sims/batch06.md). Engine: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js; life4Name and life4Lift
   (12-sims-life4.js) size the name tags and keep the picture in the top part. Every name here starts with n41. */

// where the view stands and looks, and how far it may be turned or zoomed; call it after the name tags are made
const n41View = (S, cam, target, lo, hi) => {
  S.camera.position.set(...cam);
  S.orbit.target.set(...target);
  S.orbit.minDistance = lo;
  S.orbit.maxDistance = hi;
  life4Lift(S);
};
// a thin straight line (a ray, a guide) that can be moved: gives { line, set([x, y, z], [x, y, z]) }
const n41Line = (S, color, opacity = 1) => {
  const T = S.T,
    pos = new T.BufferAttribute(new Float32Array(6), 3),
    geo = new T.BufferGeometry().setAttribute("position", pos),
    line = new T.Line(geo, new T.LineBasicMaterial({ color, transparent: true, opacity }));
  line.frustumCulled = false;
  S.scene.add(line);
  return {
    line,
    set(a, b) {
      pos.setXYZ(0, ...a);
      pos.setXYZ(1, ...b);
      pos.needsUpdate = true;
    },
  };
};
// a curve (an angle's arc) that can be moved: gives { line, set(centre, u, v, r, from, to) }, points on centre + r(u cos a + v sin a)
const n41Arc = (S, color) => {
  const T = S.T,
    pos = new T.BufferAttribute(new Float32Array(3 * 25), 3),
    line = new T.Line(new T.BufferGeometry().setAttribute("position", pos), new T.LineBasicMaterial({ color }));
  line.frustumCulled = false;
  S.scene.add(line);
  return {
    line,
    set(c, u, v, r, a0, a1) {
      for (let i = 0; i < 25; i++) {
        const a = a0 + ((a1 - a0) * i) / 24;
        pos.setXYZ(
          i,
          c.x + r * (u.x * Math.cos(a) + v.x * Math.sin(a)),
          c.y + r * (u.y * Math.cos(a) + v.y * Math.sin(a)),
          c.z + r * (u.z * Math.cos(a) + v.z * Math.sin(a)),
        );
      }
      pos.needsUpdate = true;
    },
  };
};
// a glowing ball of light (a lamp, a firefly): gives { g, ball, halo }, g is moved, halo size is its glow
const n41Glow = (S, color, r, halo = 4) => {
  const T = S.T,
    g = new T.Group(),
    c = new T.Color(color),
    ball = new T.Mesh(new T.SphereGeometry(r, 16, 12), new T.MeshBasicMaterial({ color: c })),
    rgb = `${(c.r * 255) | 0},${(c.g * 255) | 0},${(c.b * 255) | 0}`,
    sp = new T.Sprite(
      new T.SpriteMaterial({
        map: simFade(T, [
          [0, `rgba(${rgb},.9)`],
          [0.35, `rgba(${rgb},.35)`],
          [1, `rgba(${rgb},0)`],
        ]),
        transparent: true,
        depthWrite: false,
        blending: T.AdditiveBlending,
      }),
    );
  sp.scale.setScalar(r * halo);
  g.add(ball, sp);
  S.scene.add(g);
  return { g, ball, halo: sp };
};

// a leather peacock puppet drawn on a 128 × 160 canvas: the coloured one, with holes where the light shows through
const n41Peacock = (g) => {
  g.clearRect(0, 0, 128, 160);
  const cols = ["#d9382b", "#f2a431", "#1d9a8f", "#2f6bd1", "#8e44ad", "#1d9a8f", "#f2a431", "#d9382b"];
  for (let i = 0; i < 8; i++) {
    const a = (-165 + i * 18) * (Math.PI / 180);
    g.save();
    g.translate(64, 112);
    g.rotate(a);
    g.fillStyle = cols[i];
    g.beginPath();
    g.ellipse(46, 0, 40, 9, 0, 0, Math.PI * 2);
    g.fill();
    g.restore();
  }
  g.fillStyle = "#2f6bd1";
  g.beginPath();
  g.ellipse(64, 122, 26, 18, 0, 0, Math.PI * 2);
  g.fill();
  g.strokeStyle = "#2f6bd1";
  g.lineWidth = 9;
  g.lineCap = "round";
  g.beginPath();
  g.moveTo(80, 115);
  g.quadraticCurveTo(100, 100, 92, 78);
  g.stroke();
  g.lineWidth = 4;
  g.beginPath();
  g.moveTo(54, 138);
  g.lineTo(52, 158);
  g.moveTo(70, 138);
  g.lineTo(72, 158);
  g.stroke();
  g.fillStyle = "#2f6bd1";
  g.beginPath();
  g.arc(92, 74, 8, 0, Math.PI * 2);
  g.moveTo(98, 72);
  g.lineTo(110, 78);
  g.lineTo(98, 78);
  g.fill();
  g.lineWidth = 2;
  for (let i = 0; i < 3; i++) {
    g.beginPath();
    g.moveTo(90 + i * 3, 68);
    g.lineTo(86 + i * 6, 56);
    g.stroke();
  }
  // holes: the "eyes" of the feathers and a ring on the body
  g.globalCompositeOperation = "destination-out";
  for (let i = 0; i < 8; i++) {
    const a = (-165 + i * 18) * (Math.PI / 180);
    g.beginPath();
    g.arc(64 + Math.cos(a) * 62, 112 + Math.sin(a) * 62, 4.5, 0, Math.PI * 2);
    g.fill();
  }
  g.beginPath();
  g.arc(64, 122, 6, 0, Math.PI * 2);
  g.arc(93, 73, 2, 0, Math.PI * 2);
  g.fill();
  g.globalCompositeOperation = "source-over";
};

SIMS["puppet-screen"] = {
  title: "Shadow puppets: lamp, puppet, screen",
  run(S) {
    const { T, scene } = S,
      LZ = 4, // the lamp and the cloth screen stand on a line; the puppet moves along it
      SZ = -4,
      Y = 1.7,
      LX = -1.6, // the lamp stands to one side, so the shadow falls to the other and does not hide behind the puppet
      SX = 1.2, // the middle of the screen
      PH = 1.6, // puppet height in the scene
      pup = simSheet(T, PH * 0.8, PH, 128, true),
      shadow = simSheet(T, 6.4, 4.6, 320, true),
      src = document.createElement("canvas"),
      layer = document.createElement("canvas"),
      lamp = n41Glow(S, 0xffd36b, 0.28, 6),
      rays = [n41Line(S, 0xffe08a, 0.8), n41Line(S, 0xffe08a, 0.8)],
      post = new T.Group();
    let pz = 0,
      lampR = 0.25,
      showRays = true;
    src.width = 128;
    src.height = 160;
    layer.width = shadow.W;
    layer.height = shadow.H;
    n41Peacock(src.getContext("2d"));
    pup.g.drawImage(src, 0, 0);
    pup.done();
    shadow.mesh.position.set(SX, Y, SZ);
    post.add(pup.mesh, simRod(T, [0, -1.0, 0], [0, -PH / 2 + 0.1, 0], 0.03, simMat(T, 0x6b4a2a)));
    lamp.g.position.set(LX, Y, LZ);
    scene.add(
      shadow.mesh,
      post,
      lamp.g,
      simRod(T, [LX, -0.6, LZ], [LX, Y - 0.3, LZ], 0.07, simMat(T, 0x5b5560)),
      simShape(T, new T.BoxGeometry(9, 0.1, 11), 0x1b2033, [0.5, -0.65, 1.5]),
    );
    const names = {
      lamp: life4Name(S, "Lamp", [LX, Y + 0.8, LZ]),
      pup: life4Name(S, "Puppet", [0, 0, 0]),
      shadow: life4Name(S, "Shadow", [0, 0, SZ + 0.05]),
      screen: life4Name(S, "Cloth screen", [SX, Y + 2.5, SZ]),
    };
    const draw = () => {
      const k = (LZ - SZ) / (LZ - pz),
        soft = (lampR * 2 * (pz - SZ)) / (LZ - pz),
        sx = LX + (0 - LX) * k, // where the shadow's middle lands, across
        cx = shadow.W / 2 + ((sx - SX) * shadow.W) / 6.4,
        cy = shadow.H / 2,
        ppu = shadow.W / 6.4,
        lg = layer.getContext("2d"),
        N = 14,
        w = PH * 0.8 * k * ppu,
        h = PH * k * ppu;
      lg.clearRect(0, 0, layer.width, layer.height);
      lg.globalAlpha = Math.min(1, 1.6 / N + 0.08);
      for (let i = 0; i < N; i++) {
        const a = i * 2.4,
          rr = (Math.sqrt((i + 0.5) / N) * soft * ppu) / 2;
        lg.drawImage(src, cx - w / 2 + Math.cos(a) * rr, cy - h / 2 + Math.sin(a) * rr, w, h);
      }
      lg.globalAlpha = 1;
      lg.globalCompositeOperation = "source-in";
      lg.fillStyle = "#1a1210";
      lg.fillRect(0, 0, layer.width, layer.height);
      lg.globalCompositeOperation = "source-over";
      shadow.g.fillStyle = "#f6e7c3";
      shadow.g.fillRect(0, 0, shadow.W, shadow.H);
      shadow.g.drawImage(layer, 0, 0);
      shadow.done();
      post.position.set(0, Y, pz);
      names.pup.position.set(-0.9, Y + PH / 2 + 0.25, pz);
      names.shadow.position.set(sx, Y - (PH * k) / 2 - 0.35, SZ + 0.05);
      lamp.ball.scale.setScalar((lampR * 0.7) / 0.28);
      lamp.halo.scale.setScalar(lampR * 3 + 0.7);
      rays.forEach((r, i) => {
        r.line.visible = showRays;
        r.set([LX, Y, LZ], [sx, Y + (i ? -1 : 1) * (PH / 2) * k, SZ]);
      });
      S.say(
        `${k > 1.5 ? "Nearer the lamp, the shadow grows much bigger." : "Nearer the screen, the shadow is the puppet's size."} ${
          soft > 0.45 ? "A big lamp and a gap give a fuzzy edge." : "A small lamp gives a sharp edge."
        } Tholu bommalata (Andhra) and togalu gombeyaata (Karnataka) use this.`,
      );
    };
    S.slider("Puppet to screen", [0.8, 4.8, 4, 0.05], "", (v) => ((pz = SZ + v), draw()));
    S.slider("Lamp size", [0.05, 0.9, 0.25, 0.01], "", (v) => ((lampR = v), draw()));
    S.toggle("Light lines", true, (on) => ((showRays = on), draw()));
    n41View(S, [3.5, 4, 13.5], [0.5, 1.5, -1], 6, 24);
  },
};

SIMS["shadow-tall-as-me"] = {
  title: "My shadow through the day",
  run(S) {
    const { T, scene } = S,
      H = 1.6, // my height in the scene
      ground = simShape(T, new T.CylinderGeometry(9.5, 9.5, 0.1, 48), 0x3f6b45, [0, -0.05, 0]),
      body = simShape(T, new T.CapsuleGeometry(0.3, 0.9, 6, 12), 0x3a7bd5, [0, 0.75, 0]),
      head = simShape(T, new T.SphereGeometry(0.3, 16, 12), 0xe0a070, [0, 1.3, 0]),
      dark = new T.MeshBasicMaterial({ color: 0x101a14, transparent: true, opacity: 0.8 }),
      strip = new T.Mesh(new T.BoxGeometry(1, 0.02, 0.5), dark),
      tip = new T.Mesh(new T.CylinderGeometry(0.3, 0.3, 0.02, 20), dark),
      sunBall = n41Glow(S, 0xffd24a, 0.35, 4),
      ray = n41Line(S, 0xffe08a, 0.9),
      arc = n41Arc(S, 0xffffff),
      up = new T.Vector3(0, 1, 0),
      names = {
        me: life4Name(S, "Me", [0, 2.15, 0]),
        shadow: life4Name(S, "My shadow", [0, 0.25, 0]),
        sun: life4Name(S, "Sun", [0, 0, 0]),
        stare: life4Name(S, "never stare", [0, 0, 0], 0.5),
        angle: life4Name(S, "", [0, 0, 0], 0.55),
        east: life4Name(S, "East", [6.4, 0.2, 1.2]),
        west: life4Name(S, "West", [-6.4, 0.2, 1.2]),
      },
      hand = simRod(T, [0.55, 0, 0], [0.55, H, 0], 0.02, simMat(T, 0xffffff));
    scene.add(ground, body, head, strip, tip, hand);
    const draw = (t) => {
      // the Sun crosses the sky from east to west in a flat arc (a model: the real path leans a little to the south)
      const e = (78 * Math.cos(((t - 12) * 15 * Math.PI) / 180) * Math.PI) / 180,
        side = t < 12 ? 1 : -1,
        len = H / Math.tan(e),
        end = new T.Vector3(-side * len, 0, 0),
        topHead = new T.Vector3(0, H, 0),
        sunAt = topHead.clone().add(new T.Vector3(side * Math.cos(e), Math.sin(e), 0).multiplyScalar(2.3)),
        hh = Math.floor(t),
        mm = Math.round((t - hh) * 60) % 60,
        clock = `${hh > 12 ? hh - 12 : hh}:${String(mm).padStart(2, "0")} ${hh < 12 ? "am" : "pm"}`;
      strip.scale.x = Math.max(0.01, len - 0.3);
      strip.position.set(end.x * 0.5 - (end.x / len) * 0.15, 0.02, end.z * 0.5 - (end.z / len) * 0.15);
      strip.rotation.y = Math.atan2(-end.z, end.x);
      tip.position.set(end.x, 0.02, end.z);
      sunBall.g.position.copy(sunAt);
      ray.set(sunAt.toArray(), end.toArray());
      // the angle's arc, in the upright plane that holds the shadow and the Sun's rays
      const toMe = new T.Vector3(side, 0, 0);
      arc.set(end, toMe, up, 1.0, 0, e);
      names.angle.userData.set(`${Math.round((e * 180) / Math.PI)}°`);
      names.angle.position
        .copy(end)
        .addScaledVector(toMe, 1.5 * Math.cos(e / 2))
        .addScaledVector(up, 0.3 + 1.5 * Math.sin(e / 2));
      names.shadow.position.set(end.x * 0.5, 0.3, 0.55);
      names.sun.position.copy(sunAt).add(new T.Vector3(0, 0.8, 0));
      names.stare.position.copy(sunAt).add(new T.Vector3(0, -0.7, 0));
      names.me.userData.set(`Me · ${clock}`);
      const r = len / H;
      S.say(
        `Sun ${Math.round((e * 180) / Math.PI)}° high: my shadow is ${
          r > 0.95 && r < 1.05 ? "as long as I am tall" : `${r.toFixed(1)} times my height`
        }. Low Sun, long shadow; high Sun, short.`,
      );
    };
    const slider = S.slider("Time of day", [7, 17, 9, 0.05], "h", draw);
    S.buttons([
      ["Shadow = me", () => slider.set(8.35)],
      ["Noon", () => slider.set(12)],
    ]);
    n41View(S, [0, 5.6, 9.6], [0, 1.9, 0], 6, 20);
  },
};

// the places of the sundial scene: name, latitude in degrees north
const N41_PLACES = [
  ["Chennai", 13],
  ["Jaipur", 27],
  ["Leh", 34],
];
// minutes by which a sundial runs ahead of an even clock on a day of the year (negative: behind); the "equation of time"
const n41EqTime = (day) => {
  const b = ((day - 81) * 2 * Math.PI) / 365;
  return 9.87 * Math.sin(2 * b) - 7.53 * Math.cos(b) - 1.5 * Math.sin(b);
};

SIMS["sundial-tilt"] = {
  title: "A sundial that keeps even time",
  run(S) {
    const { T, scene } = S,
      R = 3.2,
      rad = Math.PI / 180,
      plate = simSheet(T, R * 2, R * 2, 512, true),
      gnomon = new T.Mesh(new T.BufferGeometry(), simMat(T, 0x8a5a2b, 0.6, { side: T.DoubleSide })),
      strip = new T.Mesh(new T.BoxGeometry(1, 0.03, 0.12), new T.MeshBasicMaterial({ color: 0x8b1a1a })),
      star = n41Glow(S, 0xfff3b0, 0.18, 7),
      aim = n41Line(S, 0xfff3b0, 0.6),
      up = new T.Vector3(0, 1, 0),
      names = {
        gnomon: life4Name(S, "Stick", [0.9, 0, -0.5]),
        shadow: life4Name(S, "Shadow", [0, 0.3, 0]),
        star: life4Name(S, "Pole Star", [0, 0, 0]),
        noon: life4Name(S, "Noon line", [0.9, 0.05, -R + 0.3], 0.5),
        clock: life4Name(S, "", [0, 0.2, R * 0.55], 0.55),
      };
    let place = 0,
      tilt = 30,
      hour = 10,
      day = 80;
    plate.mesh.rotation.x = -Math.PI / 2;
    plate.mesh.position.y = 0.01;
    scene.add(
      plate.mesh,
      gnomon,
      strip,
      aim.line,
      simShape(T, new T.CylinderGeometry(R + 0.25, R + 0.3, 0.2, 40), 0x3b4660, [0, -0.1, 0]),
    );
    const paint = () => {
      const g = plate.g,
        L = N41_PLACES[place][1],
        c = plate.W / 2;
      g.clearRect(0, 0, plate.W, plate.H);
      g.fillStyle = "#f3e6c8";
      g.beginPath();
      g.arc(c, c, c, 0, Math.PI * 2);
      g.fill();
      g.textAlign = "center";
      g.textBaseline = "middle";
      for (let h = 6; h <= 18; h++) {
        const H = (h - 12) * 15 * rad,
          th = Math.atan2(Math.sin(L * rad) * Math.sin(H), Math.cos(H)),
          ux = Math.sin(th),
          uy = -Math.cos(th);
        g.strokeStyle = h === 12 ? "#b3261e" : "#4a3a28";
        g.lineWidth = h === 12 ? 6 : 4;
        g.beginPath();
        g.moveTo(c - ux * c * 0.8, c - uy * c * 0.8); // the line runs on through the middle: in summer the shadow falls on that side
        g.lineTo(c + ux * c * 0.8, c + uy * c * 0.8);
        g.stroke();
        g.fillStyle = "#2a2018";
        g.font = "bold 34px sans-serif";
        g.fillText(String(h > 12 ? h - 12 : h), c + ux * c * 0.9, c + uy * c * 0.9);
      }
      plate.done();
    };
    const draw = () => {
      const L = N41_PLACES[place][1] * rad,
        t = tilt * rad,
        B = ((day - 81) * 2 * Math.PI) / 365,
        decl = 23.44 * rad * Math.sin(B),
        H = (hour - 12) * 15 * rad,
        east = -Math.cos(decl) * Math.sin(H),
        north = Math.sin(decl) * Math.cos(L) - Math.cos(decl) * Math.cos(H) * Math.sin(L),
        high = Math.sin(decl) * Math.sin(L) + Math.cos(decl) * Math.cos(H) * Math.cos(L),
        sun = new T.Vector3(east, high, -north),
        style = new T.Vector3(0, Math.sin(t), -Math.cos(t)),
        Lc = 2.6 * Math.cos(t),
        Ls = 2.6 * Math.sin(t),
        eq = n41EqTime(day);
      gnomon.geometry.dispose();
      gnomon.geometry = new T.BufferGeometry().setFromPoints([
        new T.Vector3(0, 0, 0),
        new T.Vector3(0, 0, -Lc),
        new T.Vector3(0, Ls, -Lc),
      ]);
      gnomon.geometry.computeVertexNormals();
      names.gnomon.position.set(0.75, Ls + 0.35, -Lc);
      star.g.position
        .copy(style)
        .multiplyScalar(6.2)
        .add(new T.Vector3(0, 0.3, 0));
      names.star.position.copy(star.g.position).add(new T.Vector3(-1.0, 0.6, 0));
      aim.set([0, Ls, -Lc], star.g.position.toArray());
      names.clock.userData.set(
        Math.abs(eq) < 1.5
          ? "Dial and clock agree today"
          : `Dial ${Math.round(Math.abs(eq))} min ${eq > 0 ? "ahead of" : "behind"} clock`,
      );
      strip.visible = names.shadow.visible = high > 0.02;
      if (strip.visible) {
        const g = new T.Vector3().crossVectors(style, sun).cross(up).normalize();
        if (g.x * sun.x + g.z * sun.z > 0) g.negate();
        strip.scale.x = R * 0.95;
        strip.position.set(g.x * R * 0.475, 0.03, g.z * R * 0.475);
        strip.rotation.y = Math.atan2(-g.z, g.x);
        names.shadow.position.set(g.x * R * 0.7, 0.45, g.z * R * 0.7);
      }
      const placeName = N41_PLACES[place][0],
        lat = N41_PLACES[place][1];
      S.say(
        Math.abs(tilt - lat) < 1
          ? `A stick tilted ${lat}° like ${placeName}'s latitude: the shadow keeps to the hour lines, any day of the year.`
          : `Tilted ${Math.round(tilt)}°, the stick is too ${tilt < lat ? "flat" : "steep"} for ${placeName} (${lat}°): the shadow wanders off the lines. Aim at the Pole Star.`,
      );
    };
    S.slider("Stick tilt", [0, 60, 30, 0.5], "°", (v) => ((tilt = v), draw()));
    S.slider("Time on dial", [6.5, 17.5, 10, 0.05], "h", (v) => ((hour = v), draw()));
    S.slider("Day of year", [1, 365, 80, 1], "", (v) => ((day = v), draw()));
    S.buttons(N41_PLACES.map(([n, l], i) => [`${n} ${l}°`, () => ((place = i), paint(), draw())]));
    paint();
    n41View(S, [3.6, 5.4, 5.4], [0, 0.3, -0.7], 4.5, 16);
  },
};

// a room with only a lamp lighting it: the engine's own lights are turned right down
const n41DarkRoom = (S, floorColor = 0x161b30, light = 0.25) => {
  S.ambient.intensity = light;
  S.sun.intensity = 0.15;
  const floor = simShape(S.T, new S.T.BoxGeometry(14, 0.2, 7), floorColor, [0, -0.1, 0]);
  S.scene.add(floor);
  return floor;
};

SIMS["light-path-eye"] = {
  title: "How the light gets to your eye",
  run(S) {
    const { T, scene } = S,
      LX = -5.2,
      EX = 5.4,
      Y = 1.1,
      lamp = n41Glow(S, 0xffe07a, 0.38, 5),
      mango = new T.Mesh(new T.SphereGeometry(0.62, 24, 18), new T.MeshBasicMaterial({ color: 0xf2b134 })),
      hand = simShape(T, new T.BoxGeometry(0.12, 2.1, 1.4), 0xc98a5e, [0, Y, 0]),
      eye = new T.Group(),
      toMango = [0, 1, 2].map(() => simArrow(S, 0xffd23a, 0.06)),
      toEye = [simArrow(S, 0xff8a2a, 0.06)],
      around = Array.from({ length: 6 }, () => simArrow(S, 0xb86a24, 0.04)),
      old = [simArrow(S, 0x5fb4ff, 0.06), simArrow(S, 0x5fb4ff, 0.06)],
      names = {
        lamp: life4Name(S, "Lamp", [LX, Y + 1.0, 0]),
        mango: life4Name(S, "Mango", [0, Y + 1.0, 0]),
        eye: life4Name(S, "Eye", [EX, Y - 1.0, 0]),
        hand: life4Name(S, "Hand", [0, Y + 1.5, 0]),
        yellow: life4Name(S, "Light from lamp", [0, 0, 0], 0.5),
        orange: life4Name(S, "Bounced light", [0, 0, 0], 0.5),
        blue: life4Name(S, "Eye rays?", [0, 0, 0], 0.5),
      };
    let mx = 0,
      lampOn = true,
      blocked = false,
      oldIdea = false;
    n41DarkRoom(S);
    eye.add(
      simShape(T, new T.SphereGeometry(0.6, 20, 16), 0xf4efe6, [0, 0, 0]),
      simShape(T, new T.CircleGeometry(0.3, 20), 0x7a4a2a, [-0.585, 0, 0], {}),
      simShape(T, new T.CircleGeometry(0.15, 16), 0x080808, [-0.592, 0, 0]),
    );
    eye.children.slice(1).forEach((m) => (m.rotation.y = -Math.PI / 2));
    eye.position.set(EX, Y, 0);
    eye.rotation.y = 0.7; // turned a little towards you so you can see it is an eye
    lamp.g.position.set(LX, Y, 0);
    scene.add(mango, hand, eye, simRod(T, [LX, 0, 0], [LX, Y - 0.35, 0], 0.07, simMat(T, 0x555566)));
    const draw = () => {
      const lit = lampOn && !blocked,
        hx = (LX + mx) / 2;
      mango.position.set(mx, Y, 0);
      mango.material.color.set(lit ? 0xf2b134 : 0x14121a);
      lamp.ball.material.color.set(lampOn ? 0xffe07a : 0x4a4638);
      lamp.halo.visible = lampOn;
      hand.visible = names.hand.visible = blocked;
      hand.position.x = hx;
      names.hand.position.x = hx;
      toMango.forEach((a, i) => {
        const dy = (i - 1) * 0.3,
          x1 = blocked ? hx - 0.1 : mx - 0.6;
        a.set(LX + 0.55, Y + dy, 0, x1 - LX - 0.55, blocked ? 0 : -dy * 0.4, 0);
        a.g.visible = a.g.visible && lampOn;
      });
      toEye[0].set(mx + 0.65, Y, 0, EX - 0.75 - mx - 0.65, 0, 0);
      toEye[0].g.visible = lit;
      around.forEach((a, i) => {
        const ang = ((i + 0.5) / 6) * Math.PI * 2;
        if (Math.abs(Math.cos(ang)) > 0.97) return a.set(0, 0, 0, 0, 0, 0);
        a.set(mx + Math.cos(ang) * 0.7, Y + Math.sin(ang) * 0.7, 0, Math.cos(ang) * 0.8, Math.sin(ang) * 0.8, 0);
        a.g.visible = lit && Math.sin(ang) !== 0;
      });
      old.forEach((a, i) => {
        const dy = (i ? -1 : 1) * 0.28;
        a.set(EX - 0.8, Y + dy, 0, mx + 0.7 - EX + 0.8, -dy * 0.5, 0);
        a.g.visible = oldIdea;
      });
      names.mango.position.x = mx;
      names.yellow.visible = lampOn && (!blocked || hx - LX > 2.4);
      names.yellow.position.set(LX + (blocked ? hx - LX : mx - LX) / 2 + 0.3, Y - 0.85, 0);
      names.orange.visible = lit;
      names.orange.position.set((mx + EX) / 2, Y + 0.6, 0);
      names.blue.visible = oldIdea;
      names.blue.position.set((mx + EX) / 2, Y - 0.85, 0);
      names.eye.userData.set(lit ? "Eye sees it" : "Sees dark");
      S.say(
        oldIdea
          ? "Old idea: the eye sends out rays to touch things. But then we could see in the dark, and we cannot. Light must come into the eye."
          : !lampOn
            ? "No lamp, so no light to bounce. The eye sees nothing. Switch the lamp on."
            : blocked
              ? "The hand stops the light. The mango stays dark, so the eye cannot see it."
              : "Light goes from the lamp to the mango and bounces into the eye: that is how we see. Arrows show only a few of its paths.",
      );
    };
    S.slider("Mango place", [-2.6, 3, 0, 0.05], "", (v) => ((mx = v), draw()));
    S.toggle("Lamp on", true, (on) => ((lampOn = on), draw()));
    S.toggle("Hand in the way", false, (on) => ((blocked = on), draw()));
    S.toggle("Old idea", false, (on) => ((oldIdea = on), draw()));
    n41View(S, [0.5, 3.4, 12.6], [0, 0.9, 0], 7, 20);
  },
};

SIMS["pinhole-candle"] = {
  title: "A picture through a tiny hole",
  run(S) {
    const { T, scene } = S,
      CARD = 0,
      SCREEN = 3.2,
      YH = 1.0, // the hole's height
      card = [0, 1].map(() => simShape(T, new T.BoxGeometry(0.12, 1, 2.2), 0x4a4a58, [CARD, 0, 0])),
      screen = simShape(T, new T.BoxGeometry(0.1, 3.2, 2.4), 0xeee6d2, [SCREEN, 0.9, 0]),
      candle = new T.Group(),
      ghost = new T.Group(),
      flame = n41Glow(S, 0xffc23a, 0.2, 3),
      rays = [n41Line(S, 0xffe08a, 0.9), n41Line(S, 0xffe08a, 0.9)],
      pic = simPicture(S, [1.5, 4.5, 0], [220, 130], 0.016),
      names = {
        candle: life4Name(S, "Candle", [0, 2.3, 0]),
        card: life4Name(S, "Card with a hole", [CARD, 2.55, 0], 0.6),
        screen: life4Name(S, "Screen", [SCREEN, 2.75, 0]),
        pic: life4Name(S, "Picture on the screen", [1.5, 5.7, 0], 0.55),
      };
    let hole = 0.25,
      d1 = 4;
    n41DarkRoom(S, 0x14182a, 1);
    const makeCandle = (g, c) => {
      g.add(
        simShape(T, new T.CylinderGeometry(0.22, 0.22, 1.2, 14), c, [0, 0.6, 0]),
        simShape(T, new T.ConeGeometry(0.1, 0.38, 12), 0xffc23a, [0, 1.38, 0], { emissive: 0xffa010 }),
      );
    };
    makeCandle(candle, 0xf3ead6);
    makeCandle(ghost, 0xf3ead6);
    ghost.children.forEach(
      (m) => (m.material.transparent = true),
      (m) => (m.material.opacity = 0.9),
    );
    scene.add(...card, screen, candle, ghost);
    const draw = () => {
      const k = (SCREEN - CARD) / d1,
        top = YH + hole / 2,
        bot = YH - hole / 2;
      candle.position.set(-d1, 0, 0);
      flame.g.position.set(-d1, 1.38, 0);
      names.candle.position.x = -d1;
      card[0].scale.y = 2.4 - top;
      card[0].position.y = top + (2.4 - top) / 2;
      card[1].scale.y = bot + 0.2;
      card[1].position.y = -0.2 + (bot + 0.2) / 2;
      // the picture is turned upside down and made smaller or bigger by k; its base sits at the height the ray from the foot gives
      ghost.scale.set(1, -k, 1);
      ghost.position.set(SCREEN - 0.1, YH + YH * k * 1, 0.5);
      rays.forEach((r, i) => {
        const y0 = i ? 0 : 1.57;
        r.set([-d1, y0, 0], [SCREEN - 0.05, YH + (YH - y0) * k, 0]);
      });
      const g = pic.g,
        blur = hole * (1 + k) * 26,
        n = 12,
        a = Math.min(1, Math.pow(hole / 0.45, 1.3)) * 0.9 + 0.1;
      g.fillStyle = "#efe6cc";
      g.fillRect(0, 0, 220, 130);
      g.save();
      g.globalAlpha = Math.min(1, (a * 2.2) / n + 0.04);
      for (let i = 0; i < n; i++) {
        const ang = i * 2.4,
          rr = Math.sqrt((i + 0.5) / n) * blur,
          cx = 110 + Math.cos(ang) * rr,
          cy = 65 + Math.sin(ang) * rr,
          s = 66 * k;
        g.fillStyle = "#8a6a2c";
        g.fillRect(cx - 0.22 * s, cy - 0.6 * s, 0.44 * s * 1.1, 1.2 * s); // the body, upside down: the flame is at the bottom
        g.fillStyle = "#e08a10";
        g.beginPath();
        g.moveTo(cx - 0.12 * s, cy + 0.6 * s);
        g.lineTo(cx + 0.12 * s, cy + 0.6 * s);
        g.lineTo(cx, cy + 0.6 * s + 0.4 * s);
        g.fill();
      }
      g.restore();
      pic.done();
      S.say(
        `${hole < 0.15 ? "A small hole: a sharp picture, but a dim one." : hole > 0.4 ? "A big hole: a bright picture, but a blurry one." : "A middle hole: fairly bright and fairly sharp."} Straight rays cross at the hole, so the picture is upside down.`,
      );
    };
    S.slider("Hole size", [0.04, 0.7, 0.25, 0.01], "", (v) => ((hole = v), draw()));
    S.slider("Candle distance", [2.5, 6.5, 4, 0.05], "", (v) => ((d1 = v), draw()));
    n41View(S, [-0.5, 3.6, 14.5], [-0.5, 2.5, 0], 7, 22);
  },
};

SIMS["two-eyes-depth"] = {
  title: "Two eyes, two pictures",
  run(S) {
    const { T, scene } = S,
      HZ = 2.4, // the eyes' place front to back
      FAR = -3.4,
      PW = 4.5,
      PHT = 2.0,
      head = simShape(T, new T.CylinderGeometry(1.1, 1.1, 0.3, 32), 0xc98a5e, [0, 0, HZ + 0.5]),
      nose = simShape(T, new T.ConeGeometry(0.22, 0.5, 4), 0xb5774c, [0, 0.1, HZ - 0.55]),
      eyes = [0, 1].map(() => simShape(T, new T.SphereGeometry(0.28, 16, 12), 0xf4efe6, [0, 0.3, HZ])),
      pupils = [0, 1].map(() => simShape(T, new T.SphereGeometry(0.13, 12, 10), 0x15110d, [0, 0.35, HZ - 0.2])),
      near = simShape(T, new T.CylinderGeometry(0.2, 0.2, 0.9, 16), 0xe0453a, [0, 0.45, 0]),
      far = simShape(T, new T.CylinderGeometry(0.2, 0.2, 0.9, 16), 0x3a7bd5, [0, 0.45, FAR]),
      panes = [0, 1].map(() => simSheet(T, PW, PHT, 296, true)),
      sight = [0, 1].map(() => [n41Line(S, 0xff9a90, 0.8), n41Line(S, 0x8fc0ff, 0.8)]),
      names = {
        left: life4Name(S, "Left eye", [0, 0, 0], 0.55),
        right: life4Name(S, "Right eye", [0, 0, 0], 0.55),
        near: life4Name(S, "Near pencil", [1.3, 0.9, 0], 0.6),
        far: life4Name(S, "Far pencil", [1.3, 0.9, FAR], 0.6),
        pl: life4Name(S, "Left eye's picture", [-2.35, 2.75, -5.4], 0.6),
        pr: life4Name(S, "Right eye's picture", [2.35, 2.75, -5.4], 0.6),
        shift: life4Name(S, "", [0, 3.4, -5.4], 0.8),
      };
    let gap = 1.2,
      dn = 2.2,
      use = 0; // 0 both eyes, 1 left only, 2 right only
    scene.add(head, nose, ...eyes, ...pupils, near, far);
    panes.forEach((p, i) => {
      p.mesh.position.set(i ? 2.35 : -2.35, 1.3, -5.4);
      scene.add(p.mesh);
    });
    const angleOf = (ex, x, z) => Math.atan2(x - ex, HZ - z);
    const draw = () => {
      const nz = HZ - dn,
        ang = [-1, 1].map((s) => [angleOf((s * gap) / 2, 0, nz), angleOf((s * gap) / 2, 0, FAR)]);
      near.position.z = nz;
      names.near.position.z = nz;
      eyes.forEach((e, i) => {
        const x = (i ? 1 : -1) * (gap / 2);
        e.position.x = x;
        pupils[i].position.x = x;
        names[i ? "right" : "left"].position.set(x + (i ? 1 : -1) * 1.0, 0.6, HZ + 0.4);
      });
      sight.forEach((pair, i) => {
        const x = (i ? 1 : -1) * (gap / 2),
          open = use === 0 || use === i + 1;
        pair.forEach((l, j) => {
          l.line.visible = open;
          l.set([x, 0.4, HZ - 0.3], [0, 0.4, j ? FAR : nz]);
        });
      });
      panes.forEach((p, i) => {
        const g = p.g,
          open = use === 0 || use === i + 1,
          at = (a) => p.W / 2 + (a / 0.62) * (p.W / 2);
        g.fillStyle = open ? "#e8f1fb" : "#262a36";
        g.fillRect(0, 0, p.W, p.H);
        if (open) {
          g.fillStyle = "#7da86a";
          g.fillRect(0, p.H * 0.72, p.W, p.H * 0.28);
          g.fillStyle = "#3a7bd5";
          g.fillRect(at(ang[i][1]) - 9, p.H * 0.32, 18, p.H * 0.6);
          g.fillStyle = "#e0453a";
          g.fillRect(at(ang[i][0]) - 15, p.H * 0.12, 30, p.H * 0.8);
          g.fillStyle = "#222";
          g.fillRect(at(ang[i][1]) - 1, 0, 2, p.H * 0.1);
        } else {
          g.fillStyle = "#8a90a4";
          g.font = "bold 30px sans-serif";
          g.textAlign = "center";
          g.fillText("eye closed", p.W / 2, p.H / 2 + 10);
        }
        p.done();
      });
      const shift = Math.abs(ang[0][0] - ang[1][0]) - Math.abs(ang[0][1] - ang[1][1]);
      names.shift.userData.set(use === 0 ? `Jump ${Math.round((shift * 180) / Math.PI)}°` : "One picture");
      S.say(
        use === 0
          ? "Each eye sees the pencils in a different place. The near pencil jumps more: the brain reads that jump as depth."
          : "With one eye, size and overlap still help you judge distance, but there is no jump between two pictures.",
      );
    };
    S.slider("Near pencil", [1.0, 3.6, 2.2, 0.05], "", (v) => ((dn = v), draw()));
    S.slider("Eye gap", [0.3, 2.2, 1.2, 0.05], "", (v) => ((gap = v), draw()));
    S.buttons(
      ["Both eyes", "Left only", "Right only"].map((n, i) => [
        n,
        () => {
          use = i;
          draw();
        },
      ]),
    );
    n41View(S, [0, 6.2, 9.2], [0, 0.9, -2], 7, 18);
  },
};

SIMS["blind-spot-eye"] = {
  title: "The spot where the eye cannot see",
  run(S) {
    const { T, scene } = S,
      rad = Math.PI / 180,
      R = 2,
      C = [1.5, -0.2], // the middle of the eyeball
      N = [C[0] - 1.5, C[1]], // the lens, where the rays cross
      D = 4.3, // how far the cross and the dot are from the lens
      BLIND = 15, // the blind spot sees things this many degrees off to the ear side
      ring = new T.Mesh(new T.TorusGeometry(R, 0.06, 8, 56), simMat(T, 0xcfd6e8)),
      retina = new T.Mesh(new T.TorusGeometry(R, 0.11, 8, 30, 130 * rad), simMat(T, 0xe8873a)),
      lens = simShape(T, new T.SphereGeometry(0.5, 20, 14), 0x9fd3ff, [N[0], N[1], 0], {
        transparent: true,
        opacity: 0.75,
      }),
      blind = simShape(T, new T.CircleGeometry(0.2, 16), 0x1a1020, [0, 0, 0.12]),
      nerve = new T.Mesh(new T.CylinderGeometry(0.1, 0.1, 1, 10), simMat(T, 0xf2d24a)),
      cross = new T.Group(),
      dot = simShape(T, new T.SphereGeometry(0.2, 16, 12), 0xe0453a, [0, 0, 0], {}),
      pic = simPicture(S, [-3.1, 3.0, 0], [240, 96], 0.017),
      rays = [
        n41Line(S, 0xffe08a, 0.9),
        n41Line(S, 0xffe08a, 0.9),
        n41Line(S, 0xffe08a, 0.9),
        n41Line(S, 0xffe08a, 0.9),
      ],
      names = {
        cross: life4Name(S, "Cross", [N[0] - D, C[1] - 0.8, 0]),
        dot: life4Name(S, "Dot", [0, 0, 0]),
        lens: life4Name(S, "Lens", [N[0], C[1] + 1.0, 0]),
        sharp: life4Name(S, "Sharp spot", [C[0] + R + 0.95, C[1] + 0.35, 0], 0.55),
        blind: life4Name(S, "Blind spot", [0, 0, 0], 0.6),
        nerve: life4Name(S, "To the brain", [0, 0, 0], 0.55),
        retina: life4Name(S, "Retina", [C[0] + 2.0, C[1] + 1.8, 0], 0.55),
        pic: life4Name(S, "What you see", [-3.1, 3.52, 0], 0.5),
        eye: life4Name(S, "Right eye, from above", [C[0] + 0.3, C[1] + 2.75, 0], 0.6),
      };
    let deg = 28;
    ring.position.set(...C, 0);
    retina.position.set(...C, 0);
    retina.rotation.z = -65 * rad;
    scene.add(ring, retina, lens, blind, nerve, cross, dot);
    cross.add(
      simShape(T, new T.BoxGeometry(0.7, 0.12, 0.12), 0xffffff, [0, 0, 0], {}),
      simShape(T, new T.BoxGeometry(0.12, 0.7, 0.12), 0xffffff, [0, 0, 0], {}),
    );
    cross.position.set(N[0] - D, N[1], 0);
    // where a ray from an object `a` degrees off to the ear side lands on the retina (it crosses at the lens)
    const land = (a) => {
      const dx = Math.cos(a * rad),
        dy = -Math.sin(a * rad),
        px = N[0] - C[0],
        py = N[1] - C[1],
        b = px * dx + py * dy,
        t = -b + Math.sqrt(b * b - (px * px + py * py - R * R));
      return [N[0] + dx * t, N[1] + dy * t];
    };
    const [bx, by] = land(BLIND),
      out = new T.Vector3(bx - C[0], by - C[1], 0).normalize();
    blind.position.set(bx, by, 0.12);
    nerve.position.set(bx + out.x * 0.55, by + out.y * 0.55, 0);
    nerve.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), out);
    names.blind.position.set(bx + 1.1, by + 0.25, 0);
    names.nerve.position.set(bx + 1.1, by - 0.35, 0);
    const draw = () => {
      const hidden = Math.abs(deg - BLIND) < 2.6,
        dp = [N[0] - Math.cos(deg * rad) * D, N[1] + Math.sin(deg * rad) * D],
        [lx, ly] = land(deg),
        [fx, fy] = land(0);
      dot.position.set(dp[0], dp[1], 0);
      dot.material.color.set(hidden ? 0x7a2a26 : 0xe0453a);
      names.dot.position.set(dp[0] + 0.1, dp[1] - 0.6, 0);
      names.dot.userData.set(hidden ? "Dot (unseen!)" : "Dot");
      rays[0].set([cross.position.x, cross.position.y, 0], [N[0], N[1], 0]);
      rays[1].set([N[0], N[1], 0], [fx, fy, 0]);
      rays[2].set([dp[0], dp[1], 0], [N[0], N[1], 0]);
      rays[3].set([N[0], N[1], 0], [lx, ly, 0]);

      const g = pic.g;
      g.fillStyle = "#e9e3d2";
      g.fillRect(0, 0, 240, 96);
      g.fillStyle = "#111";
      g.fillRect(32, 46, 28, 4);
      g.fillRect(44, 34, 4, 28);
      if (!hidden) {
        g.fillStyle = "#e0453a";
        g.beginPath();
        g.arc(46 + deg * 5.2, 48, 7, 0, Math.PI * 2);
        g.fill();
      }
      pic.done();
      S.say(
        hidden
          ? "The dot's picture falls on the blind spot, where the nerve leaves. No light-catching cells there, so the dot vanishes. The brain fills the gap."
          : "Slide the dot until it lands on the blind spot. Everyone has one in each eye; the brain fills it in, so we never notice.",
      );
    };
    S.slider("Dot's place", [4, 36, 28, 0.2], "°", (v) => ((deg = v), draw()));
    n41View(S, [0, 0.4, 11.2], [0.1, 0.9, 0], 7, 18);
  },
};

SIMS["rods-cones-night"] = {
  title: "Why colours fade at night",
  run(S) {
    const { T, scene } = S,
      real = [0xd62d20, 0x3f9a3c, 0xf5b800, 0x2f6bd1],
      mats = real.map(() => new T.MeshBasicMaterial({ color: 0xffffff })),
      shapes = [
        [new T.CapsuleGeometry(0.22, 0.9, 6, 12), [0, 0.5, 0], [1, 1, 1]],
        [new T.SphereGeometry(0.62, 16, 12), [0, 0.28, 0], [1, 0.12, 0.7]],
        [new T.SphereGeometry(0.5, 16, 12), [0, 0.3, 0], [1.1, 0.55, 1.1]],
        [new T.CylinderGeometry(0.5, 0.36, 0.7, 20), [0, 0.35, 0], [1, 1, 1]],
      ],
      pane = simSheet(T, 4.4, 3.0, 352, true);
    let light = 0.7,
      mins = 0;
    life4Name(S, "Chilli", [-5.0, 1.45, 0], 0.55);
    life4Name(S, "Leaf", [-3.6, 0.9, 0], 0.55);
    life4Name(S, "Marigold", [-2.2, 1.2, 0], 0.55);
    life4Name(S, "Cup", [-0.8, 1.3, 0], 0.55);
    life4Name(S, "Cones", [1.5, -0.35, 0], 0.55);
    life4Name(S, "Rods", [3.9, -0.35, 0], 0.55);
    life4Name(S, "Back of the eye", [2.5, 2.85, 0], 0.6);
    S.ambient.intensity = 0.2;
    S.sun.intensity = 0;
    scene.add(simShape(T, new T.BoxGeometry(5.6, 0.12, 2.2), 0x6b5236, [-3.0, -0.06, 0]));
    shapes.forEach(([geo, at, sc], i) => {
      const m = new T.Mesh(geo, mats[i]);
      m.position.set(-5.0 + i * 1.4, at[1], 0);
      m.scale.set(...sc);
      if (i === 0) m.rotation.z = 1.2;
      scene.add(m);
    });
    pane.mesh.position.set(2.5, 1.1, 0);
    scene.add(pane.mesh);
    const mix = (a, b, k) => a.clone().lerp(b, k);
    const draw = () => {
      const gain = 1 + 20 * (1 - Math.exp(-mins / 7)),
        eff = Math.min(1, light * gain),
        bright = Math.pow(simEase(eff, 0, 0.55), 0.6),
        colour = simEase(light, 0.12, 0.5),
        rodOn = simEase(eff, 0.01, 0.25) * (1 - 0.75 * simEase(light, 0.55, 0.9)),
        grey = new T.Color(0.55, 0.62, 0.7);
      mats.forEach((m, i) =>
        m.color.copy(mix(grey, new T.Color(real[i]), colour)).multiplyScalar(0.12 + 0.88 * bright),
      );
      const g = pane.g;
      g.fillStyle = "#10131f";
      g.fillRect(0, 0, pane.W, pane.H);
      // cones in a block on the left, rods in a block on the right
      const cone = ["#e04848", "#4cbf4c", "#4a7be0"];
      for (let r = 0; r < 4; r++)
        for (let c = 0; c < 4; c++) {
          const x = 36 + c * 52 + (r % 2) * 26,
            y = 40 + r * 56;
          g.fillStyle = "rgba(60,64,80,1)";
          g.beginPath();
          g.arc(x, y, 19, 0, Math.PI * 2);
          g.fill();
          g.globalAlpha = 0.15 + 0.85 * colour;
          g.fillStyle = cone[(r + c) % 3];
          g.beginPath();
          g.arc(x, y, 19, 0, Math.PI * 2);
          g.fill();
          g.globalAlpha = 1;
        }
      for (let r = 0; r < 6; r++)
        for (let c = 0; c < 4; c++) {
          const x = 236 + c * 28 + (r % 2) * 14,
            y = 30 + r * 38;
          g.fillStyle = "rgba(60,64,80,1)";
          g.beginPath();
          g.arc(x, y, 9, 0, Math.PI * 2);
          g.fill();
          g.globalAlpha = 0.12 + 0.88 * rodOn;
          g.fillStyle = "#f2f2f2";
          g.beginPath();
          g.arc(x, y, 9, 0, Math.PI * 2);
          g.fill();
          g.globalAlpha = 1;
        }
      pane.done();
      S.say(
        colour > 0.7
          ? "Bright light: cones work, so you see colours. Rods are not needed."
          : bright < 0.2
            ? "Very dark: almost no light even for rods. Wait in the dark and they become more sensitive."
            : colour < 0.2
              ? "Dim light: only rods work, so things look grey. More time in the dark helps rods see more."
              : "Less light: cones go quiet, so colours fade, and rods begin to take over.",
      );
    };
    S.slider("Light", [0.02, 1, 0.7, 0.01], "", (v) => ((light = v), draw()));
    S.slider("Minutes in dark", [0, 30, 0, 1], "", (v) => ((mins = v), draw()));
    n41View(S, [-0.6, 2.4, 10.8], [-0.6, 0.9, 0], 7, 18);
  },
};

// animals' eyes for the pupil scene: name, the iris colour, the pupil shape, and a line on how the pupil suits their life
const N41_PUPILS = [
  ["Person", "#7a4a22", "round", "A round pupil shrinks in bright light and opens wide in the dark, evenly all round."],
  [
    "Cat",
    "#c9d64a",
    "slit",
    "A slit shuts to a thin line in sun and opens wide in the dark: good for a hunter at dusk and night.",
  ],
  [
    "Goat",
    "#e0a030",
    "bar",
    "A bar-shaped pupil gives a wide view of the ground around her. Her eyes turn to keep it level when she bends to graze.",
  ],
];
// one pupil of the scene above, open by `o` (0 closed down, 1 wide open), drawn at (cx, cy) on a canvas
const n41Pupil = (g, shape, o, cx, cy) => {
  g.fillStyle = "#0b0a0c";
  g.beginPath();
  if (shape === "round") g.arc(cx, cy, 12 + 34 * o, 0, Math.PI * 2);
  else if (shape === "slit") g.ellipse(cx, cy, 3 + 56 * Math.pow(o, 1.3), 62, 0, 0, Math.PI * 2);
  else {
    const h = 6 + 32 * o,
      w = 60,
      r = Math.min(h, 14);
    g.moveTo(cx - w + r, cy - h);
    g.arcTo(cx + w, cy - h, cx + w, cy + h, r);
    g.arcTo(cx + w, cy + h, cx - w, cy + h, r);
    g.arcTo(cx - w, cy + h, cx - w, cy - h, r);
    g.arcTo(cx - w, cy - h, cx + w, cy - h, r);
  }
  g.fill();
};

SIMS["pupil-shapes"] = {
  title: "Pupils of many shapes",
  run(S) {
    const { T, scene } = S,
      pane = simSheet(T, 4.4, 3.0, 352, true),
      names = {
        pupil: life4Name(S, "Pupil", [0, 1.3, 0], 0.5),
        iris: life4Name(S, "Iris", [0, 0.55, 0], 0.5),
        title: life4Name(S, "", [0, 3.1, 0], 0.7),
        dark: life4Name(S, "Dark", [-1.9, -0.25, 0], 0.45),
        bright: life4Name(S, "Bright", [1.9, -0.25, 0], 0.45),
      };
    let who = 0,
      light = 0.3;
    pane.mesh.position.set(0, 1.3, 0);
    scene.add(pane.mesh);
    const draw = () => {
      const [name, iris, shape, line] = N41_PUPILS[who],
        g = pane.g,
        o = 1 - light;
      g.fillStyle = "#2a2f45";
      g.fillRect(0, 0, pane.W, pane.H);
      g.fillStyle = "#f3eee6";
      g.beginPath();
      g.ellipse(176, 120, 150, 100, 0, 0, Math.PI * 2);
      g.fill();
      const grad = g.createRadialGradient(176, 120, 20, 176, 120, 78);
      grad.addColorStop(0, iris);
      grad.addColorStop(1, "#3a2a18");
      g.fillStyle = grad;
      g.beginPath();
      g.arc(176, 120, 78, 0, Math.PI * 2);
      g.fill();
      n41Pupil(g, shape, o, 176, 120);
      g.fillStyle = "rgba(255,255,255,.85)";
      g.beginPath();
      g.arc(150, 94, 8, 0, Math.PI * 2);
      g.fill();
      pane.done();
      names.title.userData.set(`${name}'s eye`);
      S.say(line);
    };
    S.slider("Light", [0, 1, 0.3, 0.01], "", (v) => ((light = v), draw()));
    S.buttons(N41_PUPILS.map(([n], i) => [n, () => ((who = i), draw())]));
    n41View(S, [0, 1.6, 7.2], [0, 1.3, 0], 5, 14);
  },
};

SIMS["belly-lights-fish"] = {
  title: "Belly lights: the vanishing fish",
  run(S) {
    const { T, scene } = S,
      body = simShape(T, new T.SphereGeometry(1, 20, 14), 0x4a5a78, [0, 0, 0]),
      tail = simShape(T, new T.ConeGeometry(0.5, 0.9, 4), 0x4a5a78, [1.7, 0, 0]),
      fish = new T.Group(),
      bulbs = Array.from({ length: 9 }, (_, i) => {
        const m = new T.Mesh(new T.SphereGeometry(0.085, 10, 8), new T.MeshBasicMaterial({ color: 0x9fe8ff }));
        m.position.set(-1.05 + i * 0.26, -0.52 + Math.abs(i - 4) * -0.03, 0.12);
        return m;
      }),
      top = n41Glow(S, 0xbfe6ff, 0.3, 14),
      hunter = new T.Group(),
      pane = simPicture(S, [3.2, 2.2, 0], [220, 190], 0.016),
      names = {
        top: life4Name(S, "Light from above", [0, 5.0, 0], 0.6),
        fish: life4Name(S, "Fish", [-2.4, 3.2, 0], 0.6),
        lights: life4Name(S, "Belly lights", [-2.4, 1.55, 0], 0.55),
        hunter: life4Name(S, "Hunter", [-2.4, -0.7, 0], 0.6),
        pane: life4Name(S, "Hunter's view", [3.2, 4.0, 0], 0.6),
        verdict: life4Name(S, "", [3.2, 0.45, 0], 0.65),
        model: life4Name(S, "A model", [3.2, -0.3, 0], 0.5),
      };
    let depth = 400,
      lamp = 20;
    body.scale.set(1.5, 0.52, 0.4);
    tail.rotation.z = -Math.PI / 2;
    tail.scale.set(1, 1, 0.5);
    fish.add(body, tail, ...bulbs);
    fish.position.set(-2.4, 2.4, 0);
    hunter.add(
      simShape(T, new T.SphereGeometry(0.6, 16, 12), 0x8a4a3a, [0, 0, 0]),
      simShape(T, new T.SphereGeometry(0.16, 10, 8), 0xffffff, [0.0, 0.3, 0.45]),
    );
    hunter.children[0].scale.set(1.5, 0.7, 0.6);
    hunter.position.set(-2.4, 0.1, 0);
    top.g.position.set(-2.4, 5.0, -1);
    scene.add(fish, hunter);
    const draw = () => {
      const bg = Math.min(1, 0.5 * Math.exp(-(depth - 200) / 180)),
        lights = 0.7 * Math.pow(lamp / 100, 2),
        belly = 0.12 * bg + lights,
        c = Math.abs(belly - bg) / bg,
        shade = (v) => {
          const k = Math.min(1, v);
          return `rgb(${Math.round(8 + 60 * k)},${Math.round(20 + 150 * k)},${Math.round(40 + 200 * k)})`;
        },
        g = pane.g;
      top.halo.scale.setScalar(2 + 7 * bg);
      top.halo.material.opacity = 0.25 + 0.75 * Math.sqrt(bg);
      bulbs.forEach((b) =>
        b.material.color.setRGB(
          0.15 + 0.45 * Math.min(1, lights * 1.4),
          0.2 + 0.8 * Math.min(1, lights * 1.4),
          0.25 + 0.75 * Math.min(1, lights * 1.4),
        ),
      );
      g.fillStyle = "#050914";
      g.fillRect(0, 0, 220, 190);
      g.fillStyle = shade(bg);
      g.beginPath();
      g.arc(110, 95, 90, 0, Math.PI * 2);
      g.fill();
      g.fillStyle = shade(belly);
      g.beginPath();
      g.ellipse(110, 95, 62, 28, 0, 0, Math.PI * 2);
      g.moveTo(166, 95);
      g.lineTo(200, 75);
      g.lineTo(200, 115);
      g.fill();
      pane.done();
      const hidden = c < 0.18;
      names.verdict.userData.set(hidden ? "Fish vanished!" : belly > bg ? "A glowing fish!" : "A dark fish!");
      S.say(
        hidden
          ? "Her belly lights match the light from above, so the hunter sees only water. Real fish do this by themselves."
          : belly > bg
            ? "Too bright: her belly is brighter than the water, so the hunter spots her. Turn the lights down."
            : "Too dim: her belly is a dark shape against the light from above. Turn the lights up, or go deeper.",
      );
    };
    S.slider("Belly lights", [0, 100, 20, 1], "%", (v) => ((lamp = v), draw()));
    S.slider("Depth", [100, 800, 400, 10], " m", (v) => ((depth = v), draw()));
    n41View(S, [0.4, 2.4, 11.5], [0.4, 2.2, 0], 7, 18);
  },
};

SIMS["anglerfish-lure"] = {
  title: "The anglerfish and her lantern",
  run(S) {
    const { T, scene } = S,
      skin = simMat(T, 0x4a3a34, 0.8),
      body = new T.Mesh(new T.SphereGeometry(1, 24, 18), skin),
      jaw = new T.Mesh(new T.SphereGeometry(1, 20, 12), skin),
      tail = new T.Mesh(new T.ConeGeometry(0.7, 1.6, 6), skin),
      eye = simShape(T, new T.SphereGeometry(0.2, 12, 10), 0xe8e0c8, [-1.35, 0.45, 0.8]),
      stalk = simTube(
        T,
        [
          [-0.7, 1.05, 0],
          [-1.1, 1.9, 0],
          [-2.0, 2.35, 0],
          [-2.9, 1.85, 0],
        ],
        0.05,
        simMat(T, 0x6b5a50, 0.8),
      ),
      lure = n41Glow(S, 0x9fffd8, 0.3, 4.5),
      prey = new T.Group(),
      names = {
        lure: life4Name(S, "Lure", [-2.9, 2.75, 0], 0.6),
        bact: life4Name(S, "Glow bacteria", [-4.3, 2.55, 0], 0.5),
        jaw: life4Name(S, "Jaws", [-2.1, -1.5, 0], 0.55),
        teeth: life4Name(S, "Sharp teeth", [-0.2, -2.0, 0], 0.5),
        eye: life4Name(S, "Eye", [-1.75, 1.35, 0], 0.5),
        body: life4Name(S, "Body", [0.9, 0.1, 0], 0.6),
        prey: life4Name(S, "Little fish", [0, 0, 0], 0.55),
      };
    let lampOn = true,
      near = 0.2;
    body.scale.set(1.8, 1.4, 1.2);
    jaw.scale.set(1.35, 0.4, 0.95);
    jaw.position.set(-1.0, -1.0, 0);
    jaw.rotation.z = -0.08;
    tail.rotation.z = -Math.PI / 2;
    tail.position.set(2.4, 0, 0);
    scene.add(body, jaw, tail, eye, stalk);
    for (let i = 0; i < 9; i++) {
      const up = i < 5;
      scene.add(
        simShape(
          T,
          new T.ConeGeometry(0.07, 0.4, 6),
          0xf2f0e6,
          up ? [-2.0 + i * 0.3, -0.62, 0.42] : [-1.9 + (i - 5) * 0.34, -0.72, 0.5],
          {},
        ),
      );
      scene.children[scene.children.length - 1].rotation.x = up ? Math.PI : 0;
    }
    prey.add(
      simShape(T, new T.SphereGeometry(0.28, 12, 10), 0xd9a066, [0, 0, 0]),
      simShape(T, new T.ConeGeometry(0.16, 0.34, 4), 0xd9a066, [0.34, 0, 0]),
    );
    prey.children[0].scale.set(1.5, 0.9, 0.6);
    prey.children[1].rotation.z = -Math.PI / 2;
    scene.add(prey);
    const draw = () => {
      const x = -6.6 + near * 3.0,
        y = 1.0 + near * 0.7 + (lampOn ? 0 : 0.5 * (1 - near));
      prey.position.set(x, y, 0.3);
      lure.g.position.set(-2.9, 1.75, 0);
      lure.ball.material.color.set(lampOn ? 0x9fffd8 : 0x3a4a44);
      lure.halo.visible = lampOn;
      names.prey.position.set(x, y + 0.65, 0);
      S.say(
        !lampOn
          ? "The lure is dark, so the little fish does not see it. She waits in the dark."
          : near > 0.85
            ? "Snap! The little fish swam up to the glow. Glowing bacteria that live in her lure make the light."
            : "Her lure glows in the dark sea. A little fish swims towards the light. She is about as long as a hand.",
      );
    };
    S.slider("Little fish comes", [0, 1, 0.2, 0.01], "", (v) => ((near = v), draw()));
    S.toggle("Lure light", true, (on) => ((lampOn = on), draw()));
    n41View(S, [-1.5, 0.4, 11.5], [-1.9, 0.5, 0], 7, 18);
  },
};

SIMS["bacteria-crowd-glow"] = {
  title: "Bacteria that glow as a crowd",
  run(S) {
    const { T, scene } = S,
      MAX = 300,
      GAS = 360,
      rnd = simRandom(11),
      CX = -1.5,
      glass = new T.Mesh(
        new T.CylinderGeometry(2.1, 1.9, 3.1, 32, 1, true),
        new T.MeshBasicMaterial({ color: 0x9ec8ff, transparent: true, opacity: 0.22, side: T.DoubleSide }),
      ),
      water = new T.Mesh(
        new T.CylinderGeometry(2.0, 1.86, 2.9, 32),
        new T.MeshBasicMaterial({ color: 0x1b3558, transparent: true, opacity: 0.6 }),
      ),
      squid = new T.Group(),
      cells = new T.InstancedMesh(new T.SphereGeometry(0.075, 7, 5), new T.MeshBasicMaterial({ color: 0xffffff }), MAX),
      base = Array.from({ length: MAX }, () => {
        const a = rnd() * Math.PI * 2,
          r = Math.sqrt(rnd()) * 1.7;
        return [CX + Math.cos(a) * r, 0.25 + rnd() * 2.5, Math.sin(a) * r * 0.7];
      }),
      gasBase = Array.from({ length: GAS }, () => {
        const a = rnd() * Math.PI * 2,
          r = Math.sqrt(rnd()) * 1.8;
        return [CX + Math.cos(a) * r, 0.2 + rnd() * 2.6, Math.sin(a) * r * 0.7, rnd() * 6.28];
      }),
      gasGeo = new T.BufferGeometry(),
      gas = new T.Points(gasGeo, new T.PointsMaterial({ color: 0xffd23a, size: 0.12, sizeAttenuation: true })),
      meter = simSheet(T, 1.1, 3.0, 110, true),
      m4 = new T.Matrix4(),
      dim = new T.Color(0x5a5a64),
      lit = new T.Color(0x7dffe9),
      col = new T.Color(),
      names = {
        flask: life4Name(S, "Flask of water", [CX, 3.4, 0], 0.55),
        cells: life4Name(S, "Bacteria", [CX - 2.5, 1.2, 0], 0.55),
        gas: life4Name(S, "Signal (yellow)", [CX + 0.2, -0.4, 0], 0.5),
        state: life4Name(S, "", [CX, 4.0, 0], 0.75),
        level: life4Name(S, "Signal level", [3.6, 3.55, 0], 0.5),
        line: life4Name(S, "Switch-on", [3.6, 0, 0], 0.5),
        squid: life4Name(S, "Squid", [CX - 3.0, 3.2, 0], 0.6),
      };
    let n = 40,
      conc = 0,
      glow = 0,
      inSquid = false;
    const level = (num) => Math.min(1, num / 260),
      THRESH = 0.5;
    glass.position.set(CX, 1.55, 0);
    water.position.set(CX, 1.55, 0);
    gasGeo.setAttribute("position", new T.BufferAttribute(new Float32Array(GAS * 3), 3));
    gas.frustumCulled = false;
    cells.frustumCulled = false;
    scene.add(water, glass, cells, gas, meter.mesh, squid);
    base.forEach((b, i) => cells.setMatrixAt(i, m4.setPosition(...b)));
    meter.mesh.position.set(3.6, 1.6, 0);
    // a squid drawn round the flask when the crowd is in her light organ
    squid.add(
      simShape(T, new T.SphereGeometry(1, 24, 16), 0xd98a8a, [CX, 1.6, -0.9], { transparent: true, opacity: 0.55 }),
      simShape(T, new T.SphereGeometry(0.2, 10, 8), 0xffffff, [CX - 2.6, 2.6, 0.4]),
      simShape(T, new T.SphereGeometry(0.2, 10, 8), 0xffffff, [CX - 2.6, 1.0, 0.4]),
    );
    squid.children[0].scale.set(3.3, 2.5, 1.4);
    for (let i = 0; i < 6; i++) {
      const arm = simShape(T, new T.CylinderGeometry(0.1, 0.17, 1.8, 8), 0xd98a8a, [CX - 3.5, 0.2 + i * 0.5, -0.2]);
      arm.rotation.z = Math.PI / 2;
      squid.add(arm);
    }
    squid.visible = false;
    const paint = () => {
      const g = meter.g;
      g.fillStyle = "#10131f";
      g.fillRect(0, 0, meter.W, meter.H);
      g.fillStyle = "#ffd23a";
      g.fillRect(14, meter.H * (1 - conc) - 4, meter.W - 28, meter.H * conc + 4);
      g.fillStyle = "#fff";
      g.fillRect(4, meter.H * (1 - THRESH) - 2, meter.W - 8, 4);
      g.strokeStyle = "#fff";
      g.lineWidth = 3;
      g.strokeRect(12, 2, meter.W - 24, meter.H - 4);
      meter.done();
    };
    const paintAll = () => {
      cells.count = n;
      for (let i = 0; i < n; i++) cells.setColorAt(i, col.copy(dim).lerp(lit, glow));
      cells.instanceColor.needsUpdate = true;
      cells.instanceMatrix.needsUpdate = true;
      gasGeo.setDrawRange(0, Math.round(conc * GAS));
      names.line.position.y = 1.6 - 1.5 + 3.0 * THRESH + 0.1;
      names.state.userData.set(glow > 0.6 ? "All glowing!" : glow > 0.05 ? "Switching on…" : "Dark");
      paint();
    };
    const target = () => level(n);
    const say = () =>
      S.say(
        inSquid
          ? "In the squid's light organ the crowd is thick, so the bacteria glow. It hides her shadow from hunters below."
          : `${target() > THRESH ? "A crowd: the signal builds past a level and every bacterium switches on together." : "Few bacteria: the signal stays thin, so none of them glow."} They do not count: the signal level flips a switch.`,
      );
    const slider = S.slider("Bacteria in the water", [10, MAX, 40, 5], "", (v) => {
      n = Math.round(v);
      if (S.calm) {
        conc = target();
        glow = conc > THRESH ? 1 : 0;
      }
      say();
      paintAll();
    });
    S.toggle("In a squid", false, (on) => {
      inSquid = on;
      squid.visible = names.squid.visible = on;
      glass.visible = water.visible = names.flask.visible = !on;
      if (on) slider.set(MAX - 20);
      else say();
    });
    S.frame((dt, t) => {
      if (!S.calm) {
        conc += (target() - conc) * Math.min(1, dt * 1.2);
        glow += ((conc > THRESH ? 1 : 0) - glow) * Math.min(1, dt * 2.5);
        paintAll();
      }
      const p = gasGeo.attributes.position;
      for (let i = 0; i < GAS; i++) {
        const [x, y, z, ph] = gasBase[i],
          w = S.calm ? 0 : 1;
        p.setXYZ(
          i,
          x + Math.sin(t * 0.9 + ph) * 0.18 * w,
          y + Math.cos(t * 0.7 + ph * 2) * 0.18 * w,
          z + Math.sin(t * 0.8 + ph * 3) * 0.12 * w,
        );
      }
      p.needsUpdate = true;
    });
    if (S.calm) {
      conc = target();
      glow = conc > THRESH ? 1 : 0;
      paintAll();
    }
    n41View(S, [0.6, 2.4, 12.4], [0.6, 1.5, 0], 7, 20);
  },
};

SIMS["glow-mushrooms"] = {
  title: "Mushrooms that glow in the dark",
  run(S) {
    const { T, scene } = S,
      rnd = simRandom(5),
      sky = new T.Mesh(new T.PlaneGeometry(40, 20), new T.MeshBasicMaterial({ color: 0x8fc8ff })),
      ground = simShape(T, new T.BoxGeometry(16, 0.3, 7), 0x4a3a28, [0, -0.15, 0]),
      log = simShape(T, new T.CylinderGeometry(0.42, 0.42, 7, 14), 0x7a5a38, [0, 0.4, 0]),
      stemMat = new T.MeshBasicMaterial({ color: 0xffffff }),
      capMat = new T.MeshBasicMaterial({ color: 0xffffff }),
      halos = [],
      beetles = Array.from({ length: 7 }, () => {
        const m = simShape(T, new T.SphereGeometry(0.1, 8, 6), 0xc07a3a, [0, 0, 0], {});
        m.scale.set(1.4, 0.8, 1);
        scene.add(m);
        return m;
      }),
      names = {
        mush: life4Name(S, "Glowing mushrooms", [0, 2.35, 0], 0.6),
        log: life4Name(S, "Bamboo litter", [0, -0.55, 0.9], 0.55),
        beetle: life4Name(S, "Beetle", [0, 0, 0], 0.5),
      },
      day = new T.Color(0x8fc8ff),
      night = new T.Color(0x03060f),
      pale = new T.Color(0xe8dcc0),
      green = new T.Color(0x7dffb4),
      spots = Array.from({ length: 16 }, (_, i) => [
        -3 + (i / 15) * 6 + (rnd() - 0.5) * 0.2,
        0.7 + rnd() * 0.15,
        (rnd() - 0.5) * 0.5,
        0.35 + rnd() * 0.45,
      ]);
    let dark = 0.9,
      bugs = false;
    sky.position.set(0, 3, -4);
    log.rotation.z = Math.PI / 2;
    scene.add(sky, ground, log);
    spots.forEach(([x, y, z, h]) => {
      const stem = new T.Mesh(new T.CylinderGeometry(0.03, 0.04, h, 6), stemMat),
        cap = new T.Mesh(new T.SphereGeometry(0.15, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), capMat),
        halo = new T.Sprite(
          new T.SpriteMaterial({
            map: simFade(T, [
              [0, "rgba(125,255,180,.9)"],
              [0.4, "rgba(125,255,180,.3)"],
              [1, "rgba(125,255,180,0)"],
            ]),
            transparent: true,
            depthWrite: false,
            blending: T.AdditiveBlending,
          }),
        );
      stem.position.set(x, y + h / 2, z);
      cap.position.set(x, y + h, z);
      halo.position.set(x, y + h, z);
      halos.push(halo);
      scene.add(stem, cap, halo);
    });
    const place = (t) => {
      beetles.forEach((b, i) => {
        const [sx, sy, sz] = spots[(i * 2 + 1) % spots.length],
          a = (S.calm ? 0 : t * 0.8) + i * 1.9;
        b.visible = bugs && dark > 0.5;
        b.position.set(
          sx + Math.cos(a) * 0.6,
          sy + 0.8 + Math.sin(a * 1.3) * 0.25 + (i % 3) * 0.2,
          sz + 0.4 + Math.sin(a) * 0.4,
        );
      });
      const b0 = beetles[0];
      names.beetle.visible = b0.visible;
      names.beetle.position.set(b0.position.x, b0.position.y + 0.5, 0);
    };
    const draw = () => {
      const glow = simEase(dark, 0.35, 0.85);
      sky.material.color.copy(day).lerp(night, Math.min(1, dark * 1.15));
      S.ambient.intensity = 1.1 - 0.9 * dark;
      S.sun.intensity = 2 - 1.8 * dark;
      stemMat.color
        .copy(pale)
        .lerp(green, glow)
        .multiplyScalar(1 - 0.55 * dark * (1 - glow));
      capMat.color
        .copy(pale)
        .lerp(green, glow)
        .multiplyScalar(1 - 0.55 * dark * (1 - glow));
      halos.forEach((h) => (h.material.opacity = glow));
      halos.forEach((h) => h.scale.setScalar(0.35 + 0.9 * glow));
      names.mush.userData.set(glow > 0.5 ? "Glowing mushrooms" : "Small pale mushrooms");
      S.say(
        bugs && dark > 0.5
          ? "Scientists think the glow may call beetles and other insects that carry the mushrooms' spores. They are still testing this."
          : glow > 0.5
            ? "In the dark these mushrooms glow green. They grow on bamboo litter in the rain forest of Meghalaya."
            : "In daylight you cannot see their glow. They look like small pale mushrooms. Slide towards night.",
      );
      place(0);
    };
    S.slider("Night", [0, 1, 0.9, 0.01], "", (v) => ((dark = v), draw()));
    S.toggle("Beetles visit", false, (on) => ((bugs = on), draw()));
    S.frame((dt, t) => !S.calm && place(t));
    n41View(S, [0, 1.8, 8.6], [0, 0.9, 0], 5, 14);
  },
};

// the flash codes of three kinds of firefly (flashes in a row and the pause between them, in seconds) for the code scene
const N41_CODES = [
  ["Kind A", 2, 0.3],
  ["Kind B", 3, 0.8],
  ["Kind C", 1, 0],
];
const N41_FLASH = 0.3; // how long one flash lasts, in seconds
// seconds from the start of a cycle at which each flash of a code begins
const n41Starts = (n, gap) => Array.from({ length: n }, (_, i) => i * (N41_FLASH + gap));

SIMS["firefly-code"] = {
  title: "Firefly flash codes",
  run(S) {
    const { T, scene } = S,
      pane = simSheet(T, 5.4, 2.4, 432, true),
      male = n41Glow(S, 0xd8ff5a, 0.16, 6),
      females = N41_CODES.map(() => n41Glow(S, 0x7dff8a, 0.14, 5)),
      names = {
        his: life4Name(S, "His flashes", [-2.0, 4.8, 0], 0.4),
        a: life4Name(S, "Kind A", [-2.0, 4.2, 0], 0.4),
        b: life4Name(S, "Kind B", [-2.0, 3.6, 0], 0.4),
        c: life4Name(S, "Kind C", [-2.0, 3.0, 0], 0.4),
        she: life4Name(S, "She answers!", [0, 0, 0], 0.6),
        male: life4Name(S, "Flying male", [0, 0, 0], 0.55),
      };
    let count = 2,
      gap = 0.3;
    S.ambient.intensity = 0.3;
    S.sun.intensity = 0.1;
    scene.add(simShape(T, new T.BoxGeometry(11, 0.3, 4), 0x14301e, [0, -0.15, 0]), pane.mesh);
    pane.mesh.position.set(0, 3.9, 0);
    for (let i = 0; i < 3; i++) {
      const blade = simShape(T, new T.ConeGeometry(0.08, 1.1, 5), 0x2c6b3a, [-2.7 + i * 2.7, 0.55, 0]);
      scene.add(blade);
      females[i].g.position.set(-2.7 + i * 2.7, 1.2, 0);
    }
    const cycle = () => count * N41_FLASH + (count - 1) * gap + 1.4,
      matches = (c) => c[1] === count && (count === 1 || Math.abs(c[2] - gap) < 0.16),
      // is a code flashing at time t (seconds into its cycle)?
      on = (n, g, t) => n41Starts(n, g).some((s) => t >= s && t < s + N41_FLASH),
      strip = (g, row, n, gp, cyc, colour) => {
        const y = 12 + row * 48,
          x0 = 100;
        g.fillStyle = "#1b2038";
        g.fillRect(x0, y, 324, 36);
        g.fillStyle = colour;
        for (let k = 0; k * cyc < 4; k++)
          for (const s of n41Starts(n, gp)) {
            const t = k * cyc + s;
            if (t < 4) g.fillRect(x0 + t * 81, y + 3, Math.min(N41_FLASH, 4 - t) * 81, 30);
          }
      };
    const drawPane = (t) => {
      const g = pane.g,
        cyc = cycle();
      g.fillStyle = "#0b0f1c";
      g.fillRect(0, 0, pane.W, pane.H);
      strip(g, 0, count, gap, cyc, "#d8ff5a");
      N41_CODES.forEach(([, n, gp], i) => strip(g, i + 1, n, gp, cycleOf(n, gp), "#7dff8a"));
      g.fillStyle = "#fff";
      g.fillRect(100 + ((t % 4) / 4) * 324 - 1, 4, 2, pane.H - 8);
      pane.done();
    };
    const cycleOf = (n, gp) => n * N41_FLASH + (n - 1) * gp + 1.4;
    const refresh = (t) => {
      const cyc = cycle(),
        local = t % cyc,
        starts = n41Starts(count, gap),
        answerAt = starts[count - 1] + N41_FLASH + 0.4;
      male.g.position.set(S.calm ? 0 : Math.sin(t * 0.35) * 3.4, 2.1 + (S.calm ? 0 : Math.sin(t * 0.8) * 0.25), 0.4);
      const lit = S.calm ? 1 : on(count, gap, local) ? 1 : 0;
      male.ball.material.color.setRGB(0.25 + 0.6 * lit, 0.3 + 0.7 * lit, 0.1 + 0.2 * lit);
      male.halo.material.opacity = lit;
      let any = false;
      females.forEach((f, i) => {
        const hit = matches(N41_CODES[i]),
          answering = hit && (S.calm || (local >= answerAt && local < answerAt + 0.5));
        any = any || hit;
        f.ball.material.color.setRGB(
          0.15 + (answering ? 0.35 : 0),
          0.3 + (answering ? 0.7 : 0),
          0.18 + (answering ? 0.3 : 0),
        );
        f.halo.material.opacity = answering ? 1 : 0;
        if (hit) names.she.position.set(f.g.position.x, 0.2, 0);
      });
      names.she.visible = any && (S.calm || (local >= answerAt && local < answerAt + 0.5));
      names.male.position.set(male.g.position.x, male.g.position.y + 0.55, 0);
      drawPane(t);
    };
    const say = () => {
      const hit = N41_CODES.find(matches);
      S.say(
        hit
          ? `${hit[0]} answers: he flashed her kind's code. Each kind of firefly has its own code of flashes and pauses.`
          : "No answer. Each kind of firefly has its own code of flashes and pauses. Match one of the three codes.",
      );
    };
    S.slider("Flashes in a row", [1, 4, 2, 1], "", (v) => ((count = v), say(), refresh(0)));
    S.slider("Pause between", [0.1, 1.2, 0.3, 0.05], " s", (v) => ((gap = v), say(), refresh(0)));
    let clock = 0;
    S.frame((dt) => {
      if (!S.calm) refresh((clock += dt));
    });
    n41View(S, [0, 3.6, 10.2], [0, 3.3, 0], 6, 16);
  },
};

SIMS["sparkling-sea"] = {
  title: "The sparkling sea",
  run(S) {
    const { T, scene } = S,
      COUNT = 1400,
      rnd = simRandom(23),
      spots = Array.from({ length: COUNT }, () => [
        (rnd() - 0.5) * 11,
        -rnd() * 2.2 - 0.12,
        (rnd() - 0.5) * 5,
        rnd() * 6.28,
      ]),
      geo = new T.BufferGeometry(),
      pos = new T.BufferAttribute(new Float32Array(COUNT * 3), 3),
      colors = new T.BufferAttribute(new Float32Array(COUNT * 3), 3),
      points = new T.Points(
        geo,
        new T.PointsMaterial({
          size: 0.4,
          vertexColors: true,
          sizeAttenuation: true,
          map: simFade(T, [
            [0, "rgba(255,255,255,1)"],
            [0.3, "rgba(255,255,255,.5)"],
            [1, "rgba(255,255,255,0)"],
          ]),
          transparent: true,
          depthWrite: false,
          alphaTest: 0.02,
        }),
      ),
      surface = new T.Mesh(
        new T.PlaneGeometry(12, 6, 36, 16),
        new T.MeshStandardMaterial({
          color: 0x1d4f8a,
          transparent: true,
          opacity: 0.45,
          depthWrite: false,
          roughness: 0.3,
          side: T.DoubleSide,
        }),
      ),
      fish = new T.Group(),
      names = {
        sea: life4Name(S, "Sea surface", [-4.2, 0.4, 2.6], 0.5),
        cells: life4Name(S, "Tiny glowing cells", [3.4, -2.75, 1.5], 0.55),
        fish: life4Name(S, "Fish", [0, 0, 0], 0.55),
        trail: life4Name(S, "Glowing trail", [0, 0, 0], 0.5),
      };
    let push = 0.5,
      fishOn = false;
    S.ambient.intensity = 0.5;
    S.sun.intensity = 0.4;
    geo.setAttribute("position", pos);
    geo.setAttribute("color", colors);
    points.frustumCulled = false;
    surface.rotation.x = -Math.PI / 2;
    fish.add(
      simShape(T, new T.SphereGeometry(0.4, 12, 10), 0xc8d4e8, [0, 0, 0]),
      simShape(T, new T.ConeGeometry(0.22, 0.5, 4), 0xc8d4e8, [-0.5, 0, 0]),
    );
    fish.children[0].scale.set(1.6, 0.7, 0.6);
    fish.children[1].rotation.z = Math.PI / 2;
    const deep = simShape(T, new T.BoxGeometry(12, 2.5, 6), 0x0b2a52, [0, -1.37, 0], {
      transparent: true,
      opacity: 0.6,
      depthWrite: false,
    });
    deep.renderOrder = -1;
    points.renderOrder = 2;
    surface.renderOrder = 3;
    scene.add(points, surface, fish, deep);
    const update = (t) => {
      const fx = fishOn ? (S.calm ? 1.2 : ((t * 1.1) % 14) - 7) : 99,
        fy = -1.2,
        amp = 0.04 + 0.28 * push,
        sp = surface.geometry.attributes.position;
      for (let i = 0; i < sp.count; i++) {
        const x = sp.getX(i),
          y = sp.getY(i);
        sp.setZ(i, amp * Math.sin(x * 1.3 + (S.calm ? 0 : t * 2) + y * 0.8));
      }
      sp.needsUpdate = true;
      fish.visible = names.fish.visible = names.trail.visible = fishOn;
      fish.position.set(fx, fy, 0.2);
      names.fish.position.set(fx + 0.3, fy + 0.8, 0.2);
      names.trail.position.set(fx - 2.1, fy - 0.9, 0.2);
      for (let i = 0; i < COUNT; i++) {
        const [x, y, z, ph] = spots[i],
          wobble = S.calm ? 0.5 : 0.5 + 0.5 * Math.sin(t * 3 + ph * 4),
          base = Math.min(1, push * 1.6 * Math.pow(wobble, 2) * (0.35 + 0.65 * ((ph * 7) % 1))),
          behind = fx - x,
          trail =
            fishOn && behind > -0.3 && behind < 4 && Math.abs(z - 0.2) < 1.2 && Math.abs(y - fy) < 0.9
              ? Math.max(0, 1 - behind / 4)
              : 0,
          g = Math.min(1, base + trail);
        pos.setXYZ(i, x, y, z);
        colors.setXYZ(i, 0.06 + 0.6 * g, 0.12 + 0.88 * g, 0.24 + 0.76 * g);
      }
      pos.needsUpdate = colors.needsUpdate = true;
    };
    const say = () =>
      S.say(
        fishOn
          ? "A fish swimming through leaves a glowing trail, as the cells are jostled. Big hunters can spot the fish by it."
          : push < 0.2
            ? "Calm water: the tiny cells stay dark. Each one is a single living cell."
            : "Waves jostle the tiny cells and each flashes blue. Some beaches near Chennai and Kerala sparkle like this at night.",
      );
    S.slider("Waves", [0, 1, 0.5, 0.01], "", (v) => ((push = v), say(), update(0)));
    S.toggle("A fish swims by", false, (on) => ((fishOn = on), say(), update(0)));
    let clock = 0;
    S.frame((dt) => {
      if (!S.calm) update((clock += dt));
    });
    n41View(S, [0, 4.6, 8.8], [0, -0.9, 0], 6, 16);
  },
};
