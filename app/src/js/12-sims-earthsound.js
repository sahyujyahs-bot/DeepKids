/* 3D scenes about sound, matter, Earth and weather (group "earthsound"; list: app/content/3d_sims/MASTER.md).
   Engine and the way a scene is written: 12-sim-engine.js. Reuses the wave pieces (12-sims-waves.js), the particle box
   (12-sims-matter.js) and the text panel mechText (12-sims-mechanics.js). */
// glass: a see-through, slightly blue surface
const esGlass = (T, opacity = 0.18) =>
  new T.MeshStandardMaterial({
    color: 0xbfe0ff,
    transparent: true,
    opacity,
    roughness: 0.1,
    side: T.DoubleSide,
    depthWrite: false,
  });

// ---------- sound: a watch ticking in a jar ----------
SIMS["sound-jar"] = {
  title: "A ticking watch in a jar",
  run(S) {
    const { T, scene, camera } = S,
      N = 150,
      SEATS = 3;
    let amount = 1, // share of the air still in the jar
      target = 1,
      auto = false; // true while the pump buttons move the slider
    const jar = new T.Mesh(new T.CylinderGeometry(1.7, 1.7, 3.4, 40, 1, true), esGlass(T)),
      lid = new T.Mesh(new T.CylinderGeometry(1.85, 1.85, 0.2, 40), simMat(T, 0x9aa7bd, 0.4)),
      base = new T.Mesh(new T.CylinderGeometry(2, 2, 0.3, 40), simMat(T, 0x6c7a94, 0.6)),
      pipe = new T.Mesh(new T.CylinderGeometry(0.1, 0.1, 2.6, 12).rotateZ(Math.PI / 2), simMat(T, 0xc9ced8, 0.3)),
      pump = new T.Mesh(new T.BoxGeometry(1.1, 0.9, 0.9), simMat(T, 0xd1553a, 0.5)),
      stand = new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 0.8, 10), simMat(T, 0x888888)),
      watch = new T.Mesh(new T.CylinderGeometry(0.45, 0.45, 0.14, 32).rotateX(Math.PI / 2), simMat(T, 0xf2c14e, 0.3)),
      face = new T.Mesh(new T.CircleGeometry(0.36, 32), new T.MeshBasicMaterial({ color: 0xfff6dc })),
      hand = new T.Mesh(new T.BoxGeometry(0.04, 0.3, 0.02), new T.MeshBasicMaterial({ color: 0x222222 })),
      dots = waveDots(T, N, 0x9fd0ff, 0.06),
      rings = [0, 1, 2].map(
        () =>
          new T.Mesh(
            new T.RingGeometry(0.96, 1, 48, 1, -1, 2),
            new T.MeshBasicMaterial({ color: 0xffd166, transparent: true, side: T.DoubleSide, depthWrite: false }),
          ),
      ),
      meter = new T.Mesh(new T.BoxGeometry(0.5, 1, 0.5), simMat(T, 0x58d68d, 0.5)),
      meterBox = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(0.5, 2.4, 0.5)),
        new T.LineBasicMaterial({ color: 0xa9c0f0 }),
      );
    base.position.y = -1.85;
    lid.position.y = 1.8;
    jar.position.y = 0;
    pipe.position.set(3.3, -1.9, 0);
    pump.position.set(4.7, -1.9, 0);
    stand.position.y = -1.3;
    watch.position.y = -0.7;
    face.position.set(0, -0.7, 0.08);
    hand.position.set(0, -0.62, 0.1);
    meter.position.set(6.4, 0, 0);
    meterBox.position.set(6.4, 0.2, 0);
    rings.forEach((r) => r.position.set(0, -0.7, 0));
    scene.add(jar, lid, base, pipe, pump, stand, watch, face, hand, dots, meter, meterBox, ...rings);
    life4Name(S, "ticking watch", [0, 0.2, 0.9], 0.6);
    life4Name(S, "glass jar", [-1.2, -2.5, 1.9], 0.6);
    life4Name(S, "pipe", [3.2, -1.3, 0.3], 0.6);
    life4Name(S, "pump", [4.7, -1.2, 0.3], 0.6);
    life4Name(S, "blue dots: air", [-0.2, 2.5, 0], 0.6);
    life4Name(S, "gold arcs: sound", [3.4, 0.4, 0.5], 0.6);
    life4Name(S, "green bar: heard", [6.2, 2.2, 0], 0.6);
    camera.position.set(2.2, 1.2, 12.5);
    S.orbit.target.set(2.4, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    // heard loudness: thinner air carries less; a little still comes through the stand and the glass, so it never reaches zero
    const heard = () => 0.04 + 0.96 * amount ** 1.5;
    const tell = () => {
      const pct = Math.round(amount * 100);
      S.say(
        pct > 85
          ? "The watch shakes the air, and the air carries the tick to you. Pump the air out and watch the green bar."
          : pct > 8
            ? `Air left: ${pct}%. Fewer bits of air pass the shaking on, so the tick is fainter: ${Math.round(heard() * 100)}% as loud.`
            : "Almost no air, so almost no sound. Space has no air, so it is silent. (A little still comes through the stand.)",
      );
    };
    const sync = () => {
      const shown = Math.round(amount * N);
      for (let i = 0; i < N; i++) {
        const a = i * 2.399,
          r = 1.5 * Math.sqrt(((i * 0.618) % 1) + 0.02) * 0.96,
          x = Math.cos(a) * Math.min(r, 1.5),
          y = -1.5 + (((i * 0.7548) % 1) * 3.1 + (i < shown ? 0 : 99));
        dots.userData.put(i, x, y, Math.sin(a) * Math.min(r, 1.5) * 0.9);
      }
      dots.userData.done();
    };
    const buttons = S.buttons([
      ["Pump air out", () => (target = Math.max(0, target - (S.calm ? 0.25 : 1)))],
      ["Let air in", () => (target = Math.min(1, target + (S.calm ? 0.25 : 1)))],
    ]);
    buttons.forEach((b) => (b.style.minHeight = "44px"));
    const slide = S.slider("Air in the jar", [0, 100, 100, 5], "%", (v) => {
      if (!auto) amount = target = v / 100;
      sync();
      tell();
    });
    S.frame((dt, t) => {
      if (Math.abs(target - amount) > 0.001) {
        amount = S.calm ? target : amount + Math.sign(target - amount) * Math.min(Math.abs(target - amount), dt * 0.3);
        if (Math.abs(target - amount) < 0.002) amount = target;
        auto = true;
        slide.set(Math.round(amount * 100));
        auto = false;
      }
      const loud = heard(),
        beat = S.calm ? 0.5 : (t * 1.2) % 1;
      rings.forEach((r, i) => {
        const k = (beat + i / SEATS) % 1;
        r.scale.setScalar(2.2 + k * 2.6);
        r.material.opacity = loud * (1 - k) * 0.85;
        r.rotation.z = 0;
      });
      hand.rotation.z = S.calm ? 0 : -((t * 6) % (2 * Math.PI));
      meter.scale.y = Math.max(0.06, loud * 2.4);
      meter.position.y = -1 + (loud * 2.4) / 2;
      // the air bits jiggle in place; fewer of them are in the jar when the air is thin
      if (!S.calm) {
        const shown = Math.round(amount * N);
        for (let i = 0; i < shown; i++) {
          const a = i * 2.399,
            r = Math.min(1.5 * Math.sqrt(((i * 0.618) % 1) + 0.02) * 0.96, 1.5);
          dots.userData.put(
            i,
            Math.cos(a) * r + Math.sin(t * 5 + i) * 0.05,
            -1.5 + ((i * 0.7548) % 1) * 3.1 + Math.cos(t * 4 + i * 2) * 0.05,
            Math.sin(a) * r * 0.9,
          );
        }
        dots.userData.done();
      }
    });
  },
};

// ---------- sound: a clap and its echo ----------
SIMS["sound-echo"] = {
  title: "Clap and echo: how far is the wall?",
  run(S) {
    const { T, scene, camera } = S,
      SPEED = 343, // metres each second in air at about 20 °C
      SLOW = 3, // the picture runs this many times slower than life
      PER = 0.04, // drawn units for each metre
      X0 = -4.5;
    let dist = 85,
      t = -1, // real seconds since the clap (-1 = no clap yet)
      sums = false;
    S.gl.localClippingEnabled = true;
    const wallX = () => X0 + dist * PER,
      keep = new T.Plane(new T.Vector3(-1, 0, 0), 0),
      ground = new T.Plane(new T.Vector3(0, 1, 0), 0),
      ringMat = () =>
        new T.MeshBasicMaterial({
          color: 0xffd166,
          side: T.DoubleSide,
          transparent: true,
          clippingPlanes: [keep, ground],
        }),
      out = new T.Mesh(new T.RingGeometry(0.97, 1, 64), ringMat()),
      back = new T.Mesh(new T.RingGeometry(0.97, 1, 64), ringMat()),
      floor = new T.Mesh(new T.BoxGeometry(14, 0.2, 3), simMat(T, 0x5b7a4a, 0.9)),
      wall = new T.Mesh(new T.BoxGeometry(0.5, 2.4, 3), simMat(T, 0xc0794a, 0.9)),
      kid = new T.Group(),
      wallName = life4Name(S, "fort wall", [0, 1.3, 1.8], 0.6),
      goName = life4Name(S, "sound going", [0, 0, 0], 0.6),
      backName = life4Name(S, "echo coming back", [0, 0, 0], 0.6);
    floor.position.set(0, -0.1, 0);
    kid.add(
      simAt(new T.Mesh(new T.CylinderGeometry(0.22, 0.28, 0.9, 12), simMat(T, 0x3a7bd5)), 0, 0.45),
      simAt(new T.Mesh(new T.SphereGeometry(0.24, 16, 12), simMat(T, 0xb07a52)), 0, 1.15),
    );
    kid.position.set(X0, 0, 0);
    scene.add(floor, wall, kid, out, back);
    life4Name(S, "you clap", [X0, 2, 0], 0.6);
    life4Name(S, "ground", [X0 + 2.2, -0.45, 1.6], 0.5);
    camera.position.set(0, 2.5, 14);
    S.orbit.target.set(0, 1, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 22;
    life4Lift(S);
    const echoAt = () => (2 * dist) / SPEED;
    let said = "";
    const tell = () => {
      const e = echoAt(),
        text =
          t < 0
            ? `The wall is ${dist} m away. Tap Clap: the sound runs to the wall and bounces back.`
            : t < e
              ? `Timer: ${Math.max(t, 0).toFixed(1)} s. The sound runs to the wall (slowed ${SLOW} times here). Sound goes ${SPEED} m each second.`
              : `The echo came back after ${e.toFixed(2)} s. ${
                  dist < 17 ? "Too soon: it blends into your clap." : "You hear the clap, then the echo."
                }`;
      if (sums && t >= 0)
        S.say(
          (said = `${text} Sum: 2 × ${dist} m ÷ ${e.toFixed(2)} s = ${Math.round((2 * dist) / e)} m/s. A stopwatch is late by 0.2 s: time many claps.`),
        );
      else if (text !== said) S.say((said = text));
    };
    const place = () => {
      wall.position.set(wallX() + 0.25, 1.2, 0);
      wallName.position.set(wallX() + 0.25, 1.3, 1.8);
      keep.constant = wallX();
      t = Math.min(t, 99);
    };
    S.slider("Wall distance", [10, 170, 85, 5], " m", (v) => {
      dist = v;
      place();
      tell();
    });
    S.buttons([
      ["👏 Clap", () => (t = 0)],
      ...(S.calm ? [["Step ▸", () => (t = Math.min(2, Math.max(0, t) + 0.1))]] : []),
    ]);
    S.toggle("Show the sums", false, (on) => {
      sums = on;
      tell();
    });
    t = S.calm ? echoAt() * 0.5 : 0;
    S.frame((dt) => {
      if (t >= 0 && !S.calm) t += dt / SLOW;
      const r = SPEED * Math.max(t, 0) * PER,
        d = dist * PER;
      out.visible = t >= 0 && r > 0.05 && r < d + 0.05;
      out.position.set(X0, 0, 0);
      out.scale.setScalar(Math.max(r, 0.01));
      out.material.opacity = Math.max(0.15, 1 - r / (d * 2));
      // after the bounce, the sound looks as if it comes from a clap the same distance behind the wall
      const rb = r - d;
      back.visible = t >= 0 && rb > 0 && rb < 2 * d + 0.05;
      goName.visible = out.visible;
      const goY = Math.min(r * 0.71, 3);
      goName.position.set(X0 + Math.sqrt(Math.max(0, r * r - goY * goY)), goY + 0.5, 0);
      backName.visible = back.visible && r < 9;
      backName.position.set(X0 + 2 * d - Math.sqrt(Math.max(0, r * r - goY * goY)), goY + 0.5, 0);
      back.position.set(X0 + 2 * d, 0, 0);
      back.scale.setScalar(Math.max(r, 0.01));
      back.material.opacity = out.material.opacity;
      if (back.visible && r > 2 * d) back.visible = false;
      tell();
    });
    place();
    tell();
  },
};

// ---------- sound: what is shaking? ----------
SIMS["sound-what-shakes"] = {
  title: "What is shaking when you hear a sound?",
  run(S) {
    const { T, scene, camera } = S,
      parts = {};
    let which = "fork",
      slow = 100;
    const grey = simMat(T, 0xc9ced8, 0.3),
      gold = simMat(T, 0xffa63d, 0.5),
      // a tuning fork: a stem and two prongs that bend in and out
      fork = new T.Group(),
      prongs = [-1, 1].map((s) => {
        const p = new T.Group(),
          bar = new T.Mesh(new T.BoxGeometry(0.28, 3, 0.28), gold);
        bar.position.y = 1.5;
        p.add(bar);
        p.position.set(s * 0.32, 0, 0);
        fork.add(p);
        return p;
      }),
      // a tanpura string between two bridges, and its gourd
      string = new T.Group(),
      line = waveCurve(T, 80, 0xffa63d, 0.09),
      // a tabla skin: a round skin on a drum, rising and falling in the middle
      tabla = new T.Group(),
      skinGeo = new T.PlaneGeometry(3, 3, 36, 36),
      skin = new T.Mesh(skinGeo, simMat(T, 0xf0e2c0, 0.8, { side: T.DoubleSide })),
      // a bansuri: the air inside the tube is what shakes
      flute = new T.Group(),
      air = waveDots(T, 70, 0x9fd0ff, 0.07),
      name = life4Name(S, "Bansuri (bamboo flute)", [0, 3.4, 0], 0.5);
    fork.add(simAt(new T.Mesh(new T.CylinderGeometry(0.14, 0.14, 1.4, 12), grey), 0, -0.7));
    // flatten the square grid into a disc, so it can be a drum skin
    const flat = [];
    for (let i = 0; i < skinGeo.attributes.position.count; i++) {
      const x = skinGeo.attributes.position.getX(i),
        y = skinGeo.attributes.position.getY(i),
        len = Math.hypot(x, y),
        k = len ? Math.max(Math.abs(x), Math.abs(y)) / len : 1;
      skinGeo.attributes.position.setXY(i, x * k, y * k);
      flat.push([x * k, y * k]);
    }
    tabla.add(
      skin,
      simAt(
        new T.Mesh(new T.CylinderGeometry(1.55, 1.2, 1.6, 36, 1, true).rotateX(Math.PI / 2), simMat(T, 0x8a4b22, 0.7)),
        0,
        0,
        -0.85,
      ),
    );
    tabla.rotation.x = -0.9;

    line.userData.put(-3, 3, () => 0);
    string.add(
      line,
      simAt(new T.Mesh(new T.BoxGeometry(0.2, 0.7, 0.3), grey), -3, -0.3),
      simAt(new T.Mesh(new T.BoxGeometry(0.2, 0.7, 0.3), grey), 3, -0.3),
      simAt(new T.Mesh(new T.SphereGeometry(1.2, 24, 16), simMat(T, 0xb8672e, 0.6)), 0, -1.9, -0.4),
    );
    flute.add(new T.Mesh(new T.CylinderGeometry(0.6, 0.6, 6.5, 24, 1, true).rotateZ(Math.PI / 2), esGlass(T, 0.3)));
    Object.assign(parts, { fork, string, tabla, flute });
    scene.add(fork, string, tabla, flute, air);
    fork.position.y = -1.7;
    string.position.y = 0.5;
    tabla.position.y = 0.3;
    flute.position.y = 0.3;
    // the names on the parts of each one
    const tags = {
      fork: [
        ["prongs: they shake", [2.4, 0.6, 0.3]],
        ["handle", [1.1, -2.2, 0.3]],
      ],
      string: [
        ["string: it shakes", [0, 1.5, 0.3]],
        ["bridge", [-3.1, 1.0, 0.3]],
        ["bridge", [3.1, 1.0, 0.3]],
        ["gourd: the body", [0, -1.4, 0.9]],
      ],
      tabla: [
        ["skin: it shakes", [2.6, 0.9, 0.6]],
        ["drum body", [0, -1.7, 0.6]],
      ],
      flute: [
        ["bamboo tube", [0, 1.4, 0.3]],
        ["blue dots: air", [0, -0.8, 0.5]],
      ],
    };
    for (const k in tags) tags[k] = tags[k].map(([t, at]) => life4Name(S, t, at, 0.6));
    camera.position.set(0, 1.2, 10.5);
    S.orbit.target.set(0, 0.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    // each one: its name, how many times a second it really shakes (about), and what shakes
    const INFO = {
      fork: ["Tuning fork", 440, "the two prongs shake"],
      string: ["Tanpura string", 130, "the string shakes"],
      tabla: ["Tabla skin", 150, "the skin shakes"],
      flute: ["Bansuri (bamboo flute)", 500, "the air inside shakes"],
    };
    const show = () => {
      for (const k in parts) parts[k].visible = k === which;
      air.visible = which === "flute";
      for (const k in tags) tags[k].forEach((tag) => (tag.visible = k === which));
      name.userData.set(INFO[which][0]);
      S.say(
        `${INFO[which][0]}: ${INFO[which][2]}. Really about ${INFO[which][1]} shakes a second. Here it is slowed ${slow} times and drawn bigger. Every sound starts with shaking.`,
      );
    };
    const tabs = S.buttons([
      ["Fork", () => ((which = "fork"), show())],
      ["String", () => ((which = "string"), show())],
      ["Tabla", () => ((which = "tabla"), show())],
      ["Flute", () => ((which = "flute"), show())],
    ]);
    tabs.forEach((b) => (b.style.minHeight = "44px"));
    S.slider("Slow motion: slowed", [20, 400, 100, 10], " times", (v) => {
      slow = v;
      show();
    });
    let phase = 0;
    S.frame((dt) => {
      if (!S.calm) phase += (dt * 2 * Math.PI * INFO[which][1]) / slow;
      const s = Math.sin(phase);
      prongs[0].rotation.z = -0.1 * s;
      prongs[1].rotation.z = 0.1 * s;
      if (which === "string") line.userData.put(-3, 3, (x, u) => 0.45 * Math.sin(Math.PI * u) * s);
      if (which === "tabla") {
        const p = skinGeo.attributes.position;
        for (let i = 0; i < p.count; i++) p.setZ(i, 0.6 * s * (1 - (flat[i][0] ** 2 + flat[i][1] ** 2) / 2.25));
        p.needsUpdate = true;
        skinGeo.computeVertexNormals();
      }
      if (which === "flute")
        for (let i = 0; i < 70; i++) {
          const x = -3 + ((i * 0.618) % 1) * 6,
            row = i % 5;
          air.userData.put(
            i,
            x + 0.45 * Math.cos((Math.PI * (x + 3)) / 6) * s,
            flute.position.y + (row - 2) * 0.17,
            ((i * 0.37) % 1) * 0.5 - 0.25,
          );
        }
      air.userData.done();
    });
    show();
  },
};

// ---------- materials: bands and gaps ----------
const BAND_STUFF = {
  copper: {
    name: "Copper (metal)",
    gap: 0,
  },
  silicon: {
    name: "Silicon (semiconductor)",
    gap: 1.1,
  },
  diamond: {
    name: "Diamond (insulator)",
    gap: 5.5,
  },
};
const BAND_UP = 0.8; // drawn height of one electron-volt of gap
const bandLightWords = (e) => {
  const nm = 1240 / e;
  return nm > 700 ? "infrared, which we cannot see" : nm < 380 ? "ultraviolet, which we cannot see" : "visible light";
};
SIMS["band-gaps"] = {
  title: "Bands and gaps: who lets electricity through?",
  run(S) {
    const { T, scene, camera } = S,
      W = 3, // half the width of the bands
      FULL = 1.6, // height of a band
      SEATS = 24,
      CAR = 30;
    let mat = "silicon",
      photonE = 2.2,
      gapNow = BAND_STUFF.silicon.gap;
    const lower = new T.Mesh(
        new T.BoxGeometry(2 * W, FULL, 1.4),
        simMat(T, 0x3b5fa8, 0.7, { transparent: true, opacity: 0.45 }),
      ),
      upper = new T.Mesh(
        new T.BoxGeometry(2 * W, FULL, 1.4),
        simMat(T, 0x8a5fd0, 0.7, { transparent: true, opacity: 0.3 }),
      ),
      seats = new T.InstancedMesh(new T.SphereGeometry(0.17, 12, 8), simMat(T, 0x58d6ff, 0.4), SEATS),
      free = new T.InstancedMesh(
        new T.SphereGeometry(0.2, 12, 8),
        simMat(T, 0xffd166, 0.4, { emissive: 0x553300 }),
        CAR,
      ),
      photon = new T.Mesh(new T.SphereGeometry(0.22, 12, 8), new T.MeshBasicMaterial({ color: 0xffffff })),
      bulb = new T.Mesh(
        new T.SphereGeometry(0.6, 20, 14),
        simMat(T, 0xffffff, 0.3, { emissive: 0xffc83d, emissiveIntensity: 0 }),
      ),
      wire = new T.Mesh(new T.BoxGeometry(2.2, 0.06, 0.06), simMat(T, 0xb08a4a, 0.4)),
      gapName = life4Name(S, "", [0, 0, 0], 0.7),
      upName = life4Name(S, "empty band: free to move", [0, 0, 0], 0.7),
      lowName = life4Name(S, "full band: stuck in place", [0, 0, 0], 0.7),
      stuckName = life4Name(S, "blue dots: stuck electrons", [0, 0, 0], 0.7),
      goldName = life4Name(S, "gold: free electrons", [0, 0, 0], 0.7),
      lightName = life4Name(S, "white dot: light", [0, 0, 0], 0.7),
      m4 = new T.Matrix4(),
      cars = []; // electrons that have been lifted across: { x, y, vx, seat }
    lower.position.set(0, FULL / 2, 0);
    wire.position.set(W + 1.3, 0, 0);
    scene.add(lower, upper, seats, free, photon, bulb, wire);
    life4Name(S, "wire", [W + 1.3, 0.55, 0], 0.6);
    life4Name(S, "bulb", [W + 3.1, 1.15, 0], 0.6);
    seats.frustumCulled = free.frustumCulled = false;
    const seatAt = (i) => [-W + 0.3 + (i % 12) * ((2 * W - 0.6) / 11), 0.3 + Math.floor(i / 12) * 0.55];
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 28;
    const hole = new Set();
    const layout = () => {
      const gap = BAND_STUFF[mat].gap,
        metal = mat === "copper",
        top = metal ? FULL * 2 : FULL * 2 + gap * BAND_UP;
      gapNow = gap;
      // a metal is one wide band, filled to about two thirds; the others have two bands with a gap between
      lower.scale.y = metal ? 2 : 1;
      lower.position.y = metal ? FULL : FULL / 2;
      upper.visible = !metal;
      upper.position.y = FULL + gap * BAND_UP + FULL / 2;
      gapName.userData.set(metal ? "no gap" : `gap: ${gap} eV`);
      gapName.position.set(0, metal ? FULL * 2 + 0.6 : FULL + (gap * BAND_UP) / 2, 0.9);
      upName.visible = !metal;
      upName.position.set(0, top + 0.45, 0);
      lowName.userData.set(metal ? "one wide band, part full" : "full band: stuck in place");
      goldName.position.set(W + 2, metal ? 2.9 : FULL + gap * BAND_UP + 0.4, 0);
      // the view: the bands sit in the top two thirds of the picture, clear of the text panel
      const d = Math.max(12.5, (top + 1.75) / 0.458),
        ty = top + 1 - 0.414 * d; // the top of the picture is just above the bands' name
      lowName.position.set(0, -0.45, 0);
      stuckName.position.set(0, -0.45 - 0.08 * d, 0.3);
      S.orbit.target.set(1, ty, 0);
      camera.position.set(0, ty + 0.9, d);
      wxTagSize(S, d);
      hole.clear();
      cars.length = 0;
      for (let i = 0; i < SEATS; i++) {
        const [x, y] = seatAt(i);
        seats.setMatrixAt(i, m4.makeTranslation(x, metal ? y * 1.6 : y, 0));
      }
      seats.instanceMatrix.needsUpdate = true;
      if (metal)
        for (let i = 0; i < 12; i++) cars.push({ x: -W + (i * 2 * W) / 12, y: 2.4 + (i % 3) * 0.3, vx: 1.3, seat: -1 });
      tell();
    };
    const tell = () => {
      const lifts = photonE >= gapNow && mat !== "copper";
      S.say(
        mat === "copper"
          ? `${BAND_STUFF[mat].name}: no gap. Its electrons already move freely, so the bulb glows. (Electrons drawn far too big.)`
          : `${BAND_STUFF[mat].name}: gap ${gapNow} eV. Light of ${photonE.toFixed(1)} eV is ${bandLightWords(photonE)}. ${
              lifts
                ? "It lifts electrons across the gap, so the bulb glows."
                : "It cannot lift an electron across: no current, and the light passes through."
            } (Electrons drawn far too big.)`,
      );
    };
    S.buttons([
      ["Copper", () => ((mat = "copper"), layout())],
      ["Silicon", () => ((mat = "silicon"), layout())],
      ["Diamond", () => ((mat = "diamond"), layout())],
    ]).forEach((b) => (b.style.minHeight = "44px"));
    S.slider("Energy in each light packet", [0.5, 6, 2.2, 0.1], " eV", (v) => {
      photonE = v;
      const nm = 1240 / v;
      photon.material.color.set(nm > 700 ? 0x9a3030 : nm < 380 ? 0xc9a6ff : 0xffe9a0);
      if (gapNow !== undefined) tell();
    });
    // a light packet lifts one electron from near the top of the full band into the empty band
    let px = -9,
      pick = 0;
    const lift = () => {
      const k = [...Array(SEATS).keys()].filter((i) => !hole.has(i) && seatAt(i)[1] > 0.5)[pick++ % 6];
      if (mat !== "copper" && photonE >= BAND_STUFF[mat].gap && cars.length < CAR - 1 && k !== undefined)
        hole.add(k), cars.push({ x: seatAt(k)[0], y: seatAt(k)[1], vx: 0, seat: k, rise: 0 });
    };
    if (S.calm) S.buttons([["Send light ▸", lift]]);
    S.frame((dt) => {
      const metal = mat === "copper",
        gap = BAND_STUFF[mat].gap,
        topY = FULL + gap * BAND_UP;
      if (!S.calm) {
        // a light packet runs in from the left at the height of the gap; it either lifts an electron or goes through
        px += dt * 5;
        if (px > -W - 0.2 && px - dt * 5 <= -W - 0.2 && !metal && photonE >= gap) lift();
        if (px > W + 4) px = -9 - Math.random() * 2;
      }
      photon.position.set(px, metal ? FULL : FULL + (gap * BAND_UP) / 2, 0);
      photon.visible = !metal && (photonE < gap ? true : px < -W);
      lightName.visible = photon.visible;
      goldName.visible = cars.length > 0;
      lightName.position.set(px, photon.position.y - (0.9 * camera.position.distanceTo(S.orbit.target)) / 10.5, 0);
      for (let i = cars.length - 1; i >= 0; i--) {
        const c = cars[i];
        if (c.seat >= 0 && c.rise < 1) {
          c.rise = Math.min(1, c.rise + (S.calm ? 1 : dt * 1.4));
          c.y = seatAt(c.seat)[1] + (topY + 0.4 - seatAt(c.seat)[1]) * c.rise;
          if (c.rise === 1) c.vx = 1.4;
        } else if (!S.calm) c.x += c.vx * dt;
        if (c.x > W + 0.2) {
          if (c.seat >= 0) hole.delete(c.seat);
          if (metal) c.x = -W;
          else cars.splice(i, 1);
        }
      }
      for (let i = 0; i < CAR; i++)
        free.setMatrixAt(i, cars[i] ? m4.makeTranslation(cars[i].x, cars[i].y, 0) : m4.makeTranslation(0, -99, 0));
      free.instanceMatrix.needsUpdate = true;
      // the places that were left empty (holes): the seat is hidden
      for (let i = 0; i < SEATS; i++) {
        const [x, y] = seatAt(i);
        seats.setMatrixAt(i, m4.makeTranslation(x, hole.has(i) ? -99 : metal ? y * 1.6 : y, 0));
      }
      seats.instanceMatrix.needsUpdate = true;
      bulb.position.set(W + 3.1, 0, 0);
      bulb.material.emissiveIntensity = Math.min(
        1.5,
        cars.filter((c) => c.x > -W && (c.seat < 0 || c.rise >= 1)).length / 6,
      );
    });
    layout();
  },
};

// ---------- order and chaos: mixing two kinds of particles ----------
SIMS["entropy-mix"] = {
  title: "Why mixing happens by itself",
  run(S) {
    const { T, scene, camera } = S,
      RED = 0xff6b5a,
      BLUE = 0x58b7ff,
      box = particleBox(S, {
        size: [8, 5, 4],
        d: 0.5,
        types: [{ n: 200, color: RED }],
        temp: 1,
        attract: 0,
        rate: 4,
        seed: 3,
      }),
      divider = new T.Mesh(
        new T.BoxGeometry(0.08, 5, 4),
        new T.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: 0.35, roughness: 0.3 }),
      ),
      red = [];
    let up = false, // the divider has been lifted
      counting = false;
    box.group.position.set(-4, 0, -2);
    divider.position.set(0, 2.5, 0);
    scene.add(divider);
    // the first half of the box (by where they start) is painted red, the other half blue; a divider keeps them apart
    const mid = box.lim[0] / 2;
    for (let i = 0; i < box.n; i++) {
      red.push(box.pos[i * 3] < mid);
      box.paint(i, red[i] ? RED : BLUE);
    }
    const nRed = red.filter(Boolean).length;
    life4Name(S, "red particles", [-3.5, 5.6, 0], 0.6);
    life4Name(S, "blue particles", [3.5, 5.6, 0], 0.6);
    const dividerName = life4Name(S, "divider", [0, 5.6, 0], 0.6);
    camera.position.set(0, 5.2, 16);
    S.orbit.target.set(0, 2.5, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 22;
    life4Lift(S);
    let said = "";
    const tell = (share) => {
      const pct = Math.round(share * 20) * 5,
        text = counting
          ? "Counting: with 10 particles the sorted start comes back by chance 1 time in 252. With our 200, 1 in 10 followed by 58 zeros. Mixed has far more ways."
          : !up
            ? "Red particles on the left, blue on the right, kept apart by a divider. Lift it and watch."
            : share > 0.45
              ? `Mixed: ${pct}% of the red is on the right. Nothing pushed them: mixed has far more ways to be than sorted.`
              : `Mixing: ${pct}% of the red is on the right (fully mixed is about 50%). No particle is trying to mix; they just fly and bump.`;
      if (text !== said) S.say((said = text));
    };
    S.buttons([
      [
        "Lift the divider",
        () => {
          up = true;
          divider.visible = dividerName.visible = false;
          if (S.calm) box.moment();
        },
      ],
      ...(S.calm ? [["Let them move ▸", () => box.moment()]] : []),
    ]).forEach((b) => (b.style.minHeight = "44px"));
    S.slider("Speed of the particles (heat)", [0.3, 2.5, 1, 0.1], "", (v) => box.heat(v));
    S.toggle("Show the counting", false, (on) => {
      counting = on;
      tell(0);
    });
    S.frame(() => {
      let redRight = 0;
      for (let i = 0; i < box.n; i++) {
        if (!up) {
          const x = box.pos[i * 3];
          if (red[i] && x > mid - 0.5) (box.pos[i * 3] = mid - 0.5), (box.vel[i * 3] = -Math.abs(box.vel[i * 3]));
          if (!red[i] && x < mid + 0.5) (box.pos[i * 3] = mid + 0.5), (box.vel[i * 3] = Math.abs(box.vel[i * 3]));
        }
        if (red[i] && box.pos[i * 3] > mid) redRight++;
      }
      const share = redRight / nRed;
      tell(share);
    });
  },
};

// ---------- order and chaos: two double pendulums that start almost the same ----------
// the two angles and speeds of a double pendulum (two equal rods and bobs), one step by the Runge-Kutta way
const DP_G = 9.81;
const dpSlope = ([a, b, w, v]) => {
  const d = a - b,
    k = 3 - Math.cos(2 * d); // 2m1+m2 - m2 cos(2d), with both bobs the same
  return [
    w,
    v,
    (-DP_G * 3 * Math.sin(a) - DP_G * Math.sin(a - 2 * b) - 2 * Math.sin(d) * (v * v + w * w * Math.cos(d))) / k,
    (2 * Math.sin(d) * (2 * w * w + 2 * DP_G * Math.cos(a) + v * v * Math.cos(d))) / k,
  ];
};
const dpStep = (s, h) => {
  const add = (x, y, f) => x.map((q, i) => q + y[i] * f),
    k1 = dpSlope(s),
    k2 = dpSlope(add(s, k1, h / 2)),
    k3 = dpSlope(add(s, k2, h / 2)),
    k4 = dpSlope(add(s, k3, h));
  return s.map((q, i) => q + (h / 6) * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
};
SIMS["double-pendulum-twins"] = {
  title: "Two pendulums, one tiny difference",
  run(S) {
    const { T, scene, camera } = S,
      L = 1.9, // drawn length of each rod
      PIVOT = 3.6,
      TRAIL = 500,
      STEP = 1 / 240,
      twins = [0xffa63d, 0x58b7ff].map((color, k) => {
        const rods = [0, 1].map(() => new T.Mesh(new T.CylinderGeometry(0.04, 0.04, 1, 8), simMat(T, color, 0.5))),
          bobs = [0, 1].map(() => new T.Mesh(new T.SphereGeometry(0.2, 18, 12), simMat(T, color, 0.4))),
          trail = new T.Line(
            new T.BufferGeometry(),
            new T.LineBasicMaterial({ color, transparent: true, opacity: 0.7 }),
          ),
          pts = new Float32Array(TRAIL * 3);
        trail.geometry.setAttribute("position", new T.BufferAttribute(pts, 3));
        trail.frustumCulled = false;
        scene.add(...rods, ...bobs, trail);
        rods.concat(bobs).forEach((m) => (m.position.z = k * 0.05));
        return { rods, bobs, trail, pts, s: null };
      }),
      names = [life4Name(S, "orange pendulum", [0, 0, 0], 0.58), life4Name(S, "blue pendulum", [0, 0, 0], 0.58)],
      apart = life4Name(S, "apart: 0.0 rods", [-2.7, 4.6, 0], 0.62),
      peg = new T.Mesh(new T.SphereGeometry(0.12, 12, 8), simMat(T, 0xdddddd));
    let diff = 0.1; // degrees between the two at the start
    peg.position.set(0, PIVOT, 0);
    scene.add(peg);
    life4Name(S, "pivot", [0.8, PIVOT + 0.2, 0], 0.58);
    life4Name(S, "thin lines: paths", [2.7, 4.6, 0], 0.58);
    camera.position.set(0, 1.3, 11);
    S.orbit.target.set(0, 1.3, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 22;
    const rad = Math.PI / 180,
      place = (tw) => {
        const [a, b] = tw.s,
          x1 = L * Math.sin(a),
          y1 = PIVOT - L * Math.cos(a),
          x2 = x1 + L * Math.sin(b),
          y2 = y1 - L * Math.cos(b);
        [
          [0, PIVOT, x1, y1],
          [x1, y1, x2, y2],
        ].forEach(([ax, ay, bx, by], i) => {
          const r = tw.rods[i];
          r.position.x = (ax + bx) / 2;
          r.position.y = (ay + by) / 2;
          r.scale.y = Math.hypot(bx - ax, by - ay);
          r.rotation.z = Math.atan2(ax - bx, by - ay);
          tw.bobs[i].position.x = i ? x2 : x1;
          tw.bobs[i].position.y = i ? y2 : y1;
        });
        tw.pts.copyWithin(0, 3);
        tw.pts.set([x2, y2, tw.bobs[1].position.z], (TRAIL - 1) * 3);
        tw.trail.geometry.attributes.position.needsUpdate = true;
        return [x2, y2];
      },
      reset = () => {
        twins.forEach((tw, k) => {
          tw.s = [(120 + (k ? diff : 0)) * rad, -10 * rad, 0, 0];
          const [x, y] = [
            L * Math.sin(tw.s[0]) + L * Math.sin(tw.s[1]),
            PIVOT - L * Math.cos(tw.s[0]) - L * Math.cos(tw.s[1]),
          ];
          for (let i = 0; i < TRAIL; i++) tw.pts.set([x, y, k * 0.05], i * 3);
          place(tw);
        });
      },
      advance = (secs) => {
        for (let t = 0; t < secs; t += STEP) twins.forEach((tw) => (tw.s = dpStep(tw.s, STEP)));
        const ends = twins.map(place),
          gap = Math.hypot(ends[0][0] - ends[1][0], ends[0][1] - ends[1][1]) / L;
        names.forEach((n, k) => n.position.set(ends[k][0] + (k ? 1.3 : -1.3), ends[k][1] + 0.55, 0.4));
        apart.userData.set(`apart: ${gap.toFixed(1)} rods`);
        return Math.abs(twins[0].s[0] - twins[1].s[0]) / rad;
      };
    S.slider("Tiny difference at the start", [0, 2, 0.1, 0.05], "°", (v) => {
      diff = v;
      reset();
      advance(0);
      S.say(
        v
          ? `Two double pendulums start ${v}° apart. Same rules, nothing random: they swing together, then split. A tiny difference grows, like in weather.`
          : "Both start exactly the same, so they stay together. Real pendulums can never start exactly the same.",
      );
    });
    S.buttons([
      ["Release again", () => (reset(), advance(0))],
      ...(S.calm ? [["Step ▸", () => advance(0.4)]] : []),
    ]).forEach((b) => (b.style.minHeight = "44px"));
    advance(0);
    S.frame((dt) => {
      if (!S.calm) advance(Math.min(dt, 0.05));
    });
  },
};

// ---------- states: water that boils while it is only warm ----------
// the push of water's own vapour in kPa at t °C (the Antoine fit, good from 1 to 100 °C), and the heat it boils at under a given push
const vapourPush = (t) => 10 ** (8.07131 - 1730.63 / (233.426 + t)) * 0.133322;
const boilsAt = (kPa) => 1730.63 / (8.07131 - Math.log10(kPa / 0.133322)) - 233.426;
SIMS["cold-boil"] = {
  title: "Boiling water that is not hot",
  run(S) {
    const { T, scene, camera } = S,
      N = 80;
    let temp = 75,
      air = 34;
    const jar = new T.Mesh(new T.CylinderGeometry(2.6, 2.6, 5.4, 40, 1, true), esGlass(T, 0.13)),
      lid = new T.Mesh(new T.CylinderGeometry(2.7, 2.7, 0.2, 40), simMat(T, 0x9aa7bd, 0.4)),
      base = new T.Mesh(new T.CylinderGeometry(2.9, 2.9, 0.3, 40), simMat(T, 0x6c7a94, 0.6)),
      water = new T.Mesh(
        new T.CylinderGeometry(1.7, 1.7, 2.5, 32),
        new T.MeshStandardMaterial({ color: 0x4da6ff, transparent: true, opacity: 0.55, roughness: 0.2 }),
      ),
      cup = new T.Mesh(new T.CylinderGeometry(1.8, 1.8, 2.7, 32, 1, true), esGlass(T, 0.3)),
      bubbles = waveDots(T, N, 0xffffff, 0.11),
      push = (color) => new T.Mesh(new T.BoxGeometry(0.7, 1, 0.7), simMat(T, color, 0.5)),
      airBar = push(0x9aa7bd),
      vapBar = push(0x58b7ff),
      bubbleName = life4Name(S, "white dots: bubbles", [0, 1.7, 1.9], 0.6);
    jar.position.y = 1.4;
    lid.position.y = 4.2;
    base.position.y = -1.4;
    water.position.y = -0.05;
    cup.position.y = 0;
    scene.add(jar, lid, base, water, cup, bubbles, airBar, vapBar);
    airBar.position.set(-5.4, 0, 0);
    vapBar.position.set(5.4, 0, 0);
    life4Name(S, "grey: air pushes down", [-5.0, 3.1, 0], 0.6);
    life4Name(S, "blue: water pushes up", [5.0, 3.1, 0], 0.6);
    life4Name(S, "glass jar", [0, 4.9, 0], 0.6);
    life4Name(S, "water in a cup", [0, -2.2, 0.5], 0.6);
    camera.position.set(0, 2.8, 15);
    S.orbit.target.set(0, 1.4, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 24;
    life4Lift(S);
    const tell = () => {
      const boil = boilsAt(air),
        going = vapourPush(temp) >= air;
      S.say(
        `${going ? "Boiling!" : "Not boiling."} Water boils when its push up (blue) reaches the air's push down (grey). With ${Math.round(air)} kPa of air it boils at ${boil.toFixed(0)} °C; this water is ${temp} °C.`,
      );
    };
    const sliders = [
      S.slider("Water temperature", [20, 100, 75, 1], " °C", (v) => {
        temp = v;
        tell();
      }),
      S.slider("Air pressure", [2, 101, 34, 1], " kPa", (v) => {
        air = v;
        tell();
      }),
    ];
    S.buttons([
      ["Sea level", () => sliders[1].set(101)],
      ["Leh", () => sliders[1].set(65)],
      ["Everest", () => sliders[1].set(34)],
    ]).forEach((b) => (b.style.minHeight = "44px"));
    S.frame((dt, t) => {
      const vap = vapourPush(temp),
        going = vap >= air;
      airBar.scale.y = Math.max(0.05, (air / 101.3) * 3.2);
      airBar.position.y = airBar.scale.y / 2 - 0.8;
      vapBar.scale.y = Math.max(0.05, (Math.min(vap, 101.3) / 101.3) * 3.2);
      vapBar.position.y = vapBar.scale.y / 2 - 0.8;
      for (let i = 0; i < N; i++) {
        const k = going ? ((S.calm ? 0.3 : t) * 0.8 + i * 0.137) % 1 : 2,
          a = i * 2.399,
          r = 1.5 * Math.sqrt((i * 0.618) % 1);
        bubbles.userData.put(i, Math.cos(a) * r, going ? -1.2 + k * 2.4 : -99, Math.sin(a) * r, 0.5 + k);
      }
      bubbles.userData.done();
      bubbleName.visible = going;
    });
    tell();
  },
};

// ---------- maps: contour lines on a hill ----------
const HILL_SIDE = 8; // drawn width of the hill's square, in scene units (400 m in life)
const HILL_UP = 0.05; // scene units for each metre of height: 2.5 times taller than the ground scale
const HILL_STEP = 10; // metres between contour lines
// the hill's height in metres: steep on the east side, gentle on the west, with a small second hill
const hillHeight = (x, z) =>
  80 * Math.exp(-((x < 0 ? (x * x) / 5.76 : x * x) + (z * z) / 3.24) / 2) +
  35 * Math.exp(-((x + 2.5) ** 2 + (z - 1.8) ** 2) / 1.62);
// the lines where the ground crosses each level (marching squares): flat list of segment end points [x, y, z, x, y, z, …]
const contourSegments = (n, levels) => {
  const v = (i, j) => hillHeight(-HILL_SIDE / 2 + (i * HILL_SIDE) / n, -HILL_SIDE / 2 + (j * HILL_SIDE) / n),
    out = [];
  for (const lv of levels)
    for (let i = 0; i < n; i++)
      for (let j = 0; j < n; j++) {
        const c = [
            [i, j],
            [i + 1, j],
            [i + 1, j + 1],
            [i, j + 1],
          ],
          h = c.map(([a, b]) => v(a, b)),
          hits = [];
        for (let k = 0; k < 4; k++) {
          const a = h[k],
            b = h[(k + 1) % 4];
          if (a < lv !== b < lv) {
            const f = (lv - a) / (b - a),
              [p, q] = c[k],
              [r, s] = c[(k + 1) % 4];
            hits.push([
              -HILL_SIDE / 2 + ((p + (r - p) * f) * HILL_SIDE) / n,
              -HILL_SIDE / 2 + ((q + (s - q) * f) * HILL_SIDE) / n,
            ]);
          }
        }
        for (let k = 0; k + 1 < hits.length; k += 2)
          out.push(hits[k][0], lv * HILL_UP + 0.03, hits[k][1], hits[k + 1][0], lv * HILL_UP + 0.03, hits[k + 1][1]);
      }
  return out;
};
SIMS["contour-hill"] = {
  title: "A hill and its contour lines",
  run(S) {
    const { T, scene, camera } = S,
      N = 64,
      levels = Array.from({ length: 8 }, (_, i) => (i + 1) * HILL_STEP),
      geo = new T.PlaneGeometry(HILL_SIDE, HILL_SIDE, N, N).rotateX(-Math.PI / 2),
      p = geo.attributes.position,
      col = new Float32Array(p.count * 3),
      low = new T.Color(0x4f9d4f),
      high = new T.Color(0xc2a468),
      c = new T.Color();
    for (let i = 0; i < p.count; i++) {
      const h = hillHeight(p.getX(i), p.getZ(i));
      p.setY(i, h * HILL_UP);
      c.lerpColors(low, high, Math.min(1, h / 80));
      col.set([c.r, c.g, c.b], i * 3);
    }
    geo.setAttribute("color", new T.BufferAttribute(col, 3));
    geo.computeVertexNormals();
    const land = new T.Mesh(geo, new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 })),
      lineGeo = new T.BufferGeometry(),
      lines = new T.LineSegments(lineGeo, new T.LineBasicMaterial({ color: 0x3b2410 })),
      sea = new T.Mesh(
        new T.BoxGeometry(HILL_SIDE + 0.4, 1, HILL_SIDE + 0.4),
        new T.MeshStandardMaterial({
          color: 0x2f86d6,
          transparent: true,
          opacity: 0.6,
          roughness: 0.2,
          depthWrite: false,
        }),
      ),
      top = new T.PerspectiveCamera(30, 1, 0.1, 100);
    lineGeo.setAttribute("position", new T.BufferAttribute(new Float32Array(contourSegments(N, levels)), 3));
    top.position.set(0, 24, 0);
    top.up.set(0, 0, -1);
    top.lookAt(0, 0, 0);
    scene.add(land, lines, sea);
    S.inset(top, "Map from above", [0.02, 0.53, 0.3]); // top left, clear of the text panel
    life4Name(S, "steep side", [2.8, 1.3, 0.4], 0.55);
    life4Name(S, "gentle side", [-3.5, 1.3, -0.2], 0.55);
    life4Name(S, "hill: drawn 2.5 times too tall", [0.4, 5.2, 0], 0.55);
    life4Name(S, "brown lines: same height", [0, 0.3, 4.9], 0.55);
    life4Name(S, "blue: water", [4.6, 0.7, 4.3], 0.55);
    camera.position.set(-1, 9, 16);
    S.orbit.target.set(-2.2, 0.8, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 24;
    life4Lift(S);
    let level = 25;
    S.slider("Water level", [0, 80, 25, 5], " m", (v) => {
      level = v;
      sea.scale.y = Math.max(0.001, level * HILL_UP);
      sea.position.y = (level * HILL_UP) / 2;
      S.say(
        `Water is ${level} m up. Each brown line joins places at the same height (a line every ${HILL_STEP} m); the water's edge is one. Lines close together: steep. Far apart: gentle.`,
      );
    });
    S.toggle("Show the lines", true, (on) => (lines.visible = on));
  },
};

// ---------- water: a lake in winter ----------
const LAKE_LAYERS = 6;
const LAKE_DEEP = 5; // drawn depth of the lake
// the temperature (°C) of each layer, top first, after w weeks of cold, and how thick the ice is (0 to 1 of its full size).
// A simple picture: the lake cools all through to 4 °C (cold water sinks), then the top cools below 4 °C and stays on top
const lakeTemps = (w) => {
  const cooling = Math.min(1, w / 3),
    top = Math.min(1, Math.max(0, (w - 3) / 3));
  return Array.from({ length: LAKE_LAYERS }, (_, i) =>
    w <= 3 ? 15 - 11 * cooling : 4 * (1 - top * (1 - i / (LAKE_LAYERS - 1))),
  );
};
SIMS["lake-in-winter"] = {
  title: "A lake in winter",
  run(S) {
    const { T, scene, camera } = S,
      W = 6,
      layers = Array.from(
        { length: LAKE_LAYERS },
        () =>
          new T.Mesh(
            new T.BoxGeometry(W, 1, 2),
            new T.MeshStandardMaterial({ roughness: 0.3, transparent: true, opacity: 0.7 }),
          ),
      ),
      ice = new T.Mesh(
        new T.BoxGeometry(W, 1, 2),
        new T.MeshStandardMaterial({ color: 0xeaf6ff, roughness: 0.15, transparent: true, opacity: 0.92 }),
      ),
      names = layers.map(() => life4Name(S, "", [0, 0, 1.2], 0.5)),
      iceName = life4Name(S, "ice", [0, 0, 1.2], 0.55),
      fishName = life4Name(S, "fish", [0, 0, 1], 0.55),
      fish = [0, 1, 2].map(() => {
        const f = new T.Group();
        f.add(
          new T.Mesh(
            new T.SphereGeometry(0.2, 12, 8).scale(1.6, 0.8, 0.6),
            simMat(T, 0xff8a3d, 0.5, { emissive: 0x883300 }),
          ),
          simAt(
            new T.Mesh(
              new T.ConeGeometry(0.15, 0.3, 8).rotateZ(-Math.PI / 2),
              simMat(T, 0xff8a3d, 0.5, { emissive: 0x883300 }),
            ),
            -0.4,
            0,
          ),
        );
        f.scale.setScalar(1.6);
        scene.add(f);
        return f;
      }),
      frame = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(W, LAKE_DEEP, 2)),
        new T.LineBasicMaterial({ color: 0xa9c0f0 }),
      ),
      cold = new T.Color(0xd5f3ff),
      warm = new T.Color(0x1d5fb0),
      mix = new T.Color();
    let weeks = 7,
      sinks = false,
      floor = 0, // the lowest and highest water, set each time it is drawn
      roof = 0;
    frame.position.y = LAKE_DEEP / 2;
    scene.add(...layers, ice, frame);
    life4Name(S, "°C in each layer", [W / 2 + 0.5, LAKE_DEEP + 0.9, 1], 0.55);
    life4Name(S, "cold air: −8 °C", [-1.5, LAKE_DEEP + 1.0, 1], 0.55);
    life4Name(S, "water: darker blue is warmer", [-W / 2 - 1.5, LAKE_DEEP / 2, 1], 0.55);
    life4Name(S, "lake bottom", [-W / 2 - 0.9, 0.2, 1], 0.55);
    camera.position.set(0.5, 3.6, 12.8);
    S.orbit.target.set(0, 3.5, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 24;
    life4Lift(S);
    const draw = () => {
      const temps = lakeTemps(weeks),
        iceT = Math.min(1, Math.max(0, (weeks - 6) / 4)) * 1.5,
        h = (LAKE_DEEP - iceT) / LAKE_LAYERS,
        water = sinks ? iceT : 0; // the water starts above any ice that sank to the bottom
      floor = water;
      roof = LAKE_DEEP - (sinks ? 0 : iceT);
      layers.forEach((l, i) => {
        const t = temps[i];
        l.scale.y = h;
        l.position.y = roof - h * (i + 0.5);
        l.material.color.copy(mix.lerpColors(cold, warm, Math.min(1, t / 15) ** 0.6));
        names[i].position.set(W / 2 + 0.5, l.position.y, 1);
        names[i].userData.set(`${t.toFixed(t < 4 && t > 0 ? 1 : 0)} °C`);
      });
      ice.visible = iceName.visible = iceT > 0.01;
      ice.scale.y = Math.max(iceT, 0.01);
      ice.position.y = sinks ? iceT / 2 : LAKE_DEEP - iceT / 2;
      iceName.position.set(-W / 2 - 0.55, ice.position.y, 1);
      S.say(
        weeks < 3
          ? "Autumn turns to winter. Cold water is heavier and sinks, so the whole lake cools together."
          : weeks < 6
            ? "The lake is near 4 °C, where water is heaviest. Colder water is lighter and stays on top; the 4 °C water settles at the bottom."
            : sinks
              ? "Pretend ice is heavier than water: it sinks and piles up, and the lake could freeze solid. Fish would have no home."
              : "Ice floats: it takes up about 9% more room than water, so it is lighter. Under the ice lid, fish live on in 0 to 4 °C water. (Drawn simply.)",
      );
    };
    S.slider("Weeks of winter cold", [0, 10, 7, 0.1], " weeks", (v) => ((weeks = v), draw()));
    S.toggle("Pretend ice sinks", false, (on) => ((sinks = on), draw()));
    S.frame((dt, t) => {
      fish.forEach((f, k) => {
        const s = S.calm ? 0.5 : t * 0.4 + k * 2.1,
          deep = Math.max(0.5, (roof - floor) * 0.18);
        f.position.set(Math.sin(s) * 2, floor + 0.35 + (k % 2) * 0.25 + deep * 0, 0.2 * (k - 1));
        f.rotation.y = Math.cos(s) > 0 ? 0 : Math.PI;
        f.visible = roof - floor > 0.8;
      });
      fishName.visible = fish[0].visible;
      fishName.position.set(fish[0].position.x, fish[0].position.y + 0.7, 1);
    });
    draw();
  },
};

// ---------- water: rain from a roof into a tank ----------
SIMS["rooftop-rain"] = {
  title: "Catching the rain from a roof",
  run(S) {
    const { T, scene, camera } = S,
      DROPS = 90,
      TANK = 5000, // litres the tank holds
      CATCH = 0.8, // the share of the rain that reaches the tank (some splashes and soaks away)
      FLUSH = 1, // the first millimetre of rain washes the dust off the roof
      PER_DAY = 60; // litres a family of four drinks and cooks with each day (about 15 each)
    let area = 100,
      rain = 30,
      washOn = true,
      shown = 0; // how full the tank looks now
    const wall = new T.Mesh(new T.BoxGeometry(3.4, 2.2, 2.4), simMat(T, 0xe8d9b8, 0.9)),
      roof = new T.Mesh(new T.BoxGeometry(4, 0.16, 3), simMat(T, 0xb4553a, 0.8)),
      pipe = new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 2.2, 10), simMat(T, 0x888888, 0.4)),
      pipe2 = new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 6.3, 10).rotateZ(Math.PI / 2), simMat(T, 0x888888, 0.4)),
      tank = new T.Mesh(new T.CylinderGeometry(1, 1, 3, 32, 1, true), esGlass(T, 0.25)),
      fill = new T.Mesh(
        new T.CylinderGeometry(0.95, 0.95, 1, 32),
        new T.MeshStandardMaterial({ color: 0x3d93e0, roughness: 0.2 }),
      ),
      lid = new T.Mesh(new T.CylinderGeometry(1.05, 1.05, 0.12, 32), simMat(T, 0x777777)),
      ground = new T.Mesh(new T.BoxGeometry(14, 0.2, 5), simMat(T, 0x5b7a4a, 0.9)),
      drops = waveDots(T, DROPS, 0x9fd0ff, 0.075);
    ground.position.y = -0.1;
    wall.position.set(-2.8, 1.1, 0);
    roof.position.set(-2.8, 2.3, 0);
    roof.rotation.z = 0.12;
    pipe.position.set(-4.5, 1.1, 1.25);
    pipe2.position.set(-1.35, 0.1, 1.25);
    tank.position.set(2.8, 1.5, 0);
    lid.position.set(2.8, 3, 0);
    scene.add(ground, wall, roof, pipe, pipe2, tank, fill, lid, drops);
    life4Name(S, "roof", [-2.8, 3.1, 0], 0.6);
    life4Name(S, "wall", [-2.6, 1.4, 1.3], 0.6);
    life4Name(S, "downpipe", [-5.3, 0.3, 1.3], 0.6);
    life4Name(S, "pipe to tank", [-0.2, 0.7, 1.3], 0.6);
    life4Name(S, "tank: 5,000 litres", [2.8, 3.6, 0], 0.6);
    life4Name(S, "water in tank", [2.8, 1.4, 1.2], 0.5);
    life4Name(S, "blue dots: rain", [-4.9, 4.9, 0.6], 0.6);
    life4Name(S, "not to scale", [0, -0.6, 1.5], 0.5);
    camera.position.set(0, 3.2, 16);
    S.orbit.target.set(0, 2.4, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 24;
    life4Lift(S);
    const litres = () => Math.max(0, (rain - (washOn ? FLUSH : 0)) * area * CATCH);
    const tell = () => {
      const l = litres(),
        days = Math.floor(Math.min(l, TANK) / PER_DAY);
      S.say(
        `1 mm of rain on 1 m² of roof = 1 litre. About ${Math.round(Math.min(l, TANK)).toLocaleString("en-IN")} litres reach the tank: ${days} days of water for four people.${
          l > TANK ? " Tank full: extra goes to a recharge pit." : ""
        }${washOn ? " (First wash thrown away.)" : ""}`,
      );
    };
    S.slider("Roof size", [20, 200, 100, 10], " m²", (v) => ((area = v), tell()));
    S.slider("Rain that fell", [0, 100, 30, 5], " mm", (v) => ((rain = v), tell()));
    S.toggle("Throw away the first wash", true, (on) => ((washOn = on), tell()));
    S.frame((dt, t) => {
      const target = Math.min(litres(), TANK) / TANK;
      shown = S.calm ? target : shown + (target - shown) * Math.min(1, dt * 1.5);
      const h = Math.max(0.01, shown * 2.7);
      fill.scale.y = h;
      fill.position.set(2.8, 0.05 + h / 2, 0);
      const on = rain > 0 ? Math.round((DROPS * Math.min(rain, 60)) / 60) : 0;
      for (let i = 0; i < DROPS; i++) {
        const k = S.calm ? (i * 0.137) % 1 : (t * 0.9 + i * 0.137) % 1;
        drops.userData.put(i, -6 + ((i * 0.618) % 1) * 7, i < on ? 6 - k * 6 : -99, ((i * 0.37) % 1) * 2 - 1.2);
      }
      drops.userData.done();
    });
  },
};
