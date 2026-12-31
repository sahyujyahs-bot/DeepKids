/* 3D scenes about how sound travels, where sounds come from and how we hear (group "next32"; topics sound.sound-moves,
   sound.sources-of-sound, sound.hearing). Engine and the way a scene is written: 12-sim-engine.js. Reuses the shared pieces
   (12-sims-00-shared.js), the wave drawings and waveBeep (12-sims-waves.js) and the name tags life4Name / life4Lift
   (12-sims-life4.js). Every name here starts with n32. A sound button is quiet, off until the child switches it on, and
   silent for a child who asked for less motion. */

// the camera and the view's centre; the picture is moved up so it sits clear of the text panel (call after the name tags)
const n32Aim = (S, cam, tgt, [near, far] = [5, 22]) => {
  S.camera.position.set(...cam);
  S.orbit.target.set(...tgt);
  S.orbit.minDistance = near;
  S.orbit.maxDistance = far;
  life4Lift(S);
};
// a short quiet note, only when the child asked for sound and has not asked for less motion
const n32Beep = (S, on, hz, secs = 1.2) => on && !S.calm && waveBeep([{ freq: simClamp(hz, 120, 2200) }], secs);
// the sound switch (off at the start); gives a function that says whether it is on
const n32SoundSwitch = (S) => {
  let on = false;
  if (!S.calm) S.toggle("Sound", false, (v) => (on = v));
  return () => on;
};
// a little person: a body and a head, standing on the ground
const n32Person = (T, color) => {
  const g = new T.Group();
  g.add(
    simAt(new T.Mesh(new T.CylinderGeometry(0.2, 0.26, 0.6, 14), simMat(T, color, 0.6)), 0, 0.3, 0),
    simAt(new T.Mesh(new T.SphereGeometry(0.2, 16, 12), simMat(T, 0xc98f62, 0.6)), 0, 0.78, 0),
  );
  return g;
};
// a flat ground disc
const n32Ground = (T, scene, r, color = 0x2a3a52) =>
  scene.add(simAt(new T.Mesh(new T.CircleGeometry(r, 48).rotateX(-Math.PI / 2), simMat(T, color, 0.9)), 0, -0.01, 0));
// a smooth one-hump push: 0 before and after, 1 in the middle (u from 0 to 1)
const n32Hump = (u) => (u > 0 && u < 1 ? Math.sin(Math.PI * u) ** 2 : 0);

SIMS["n32-spread-out"] = {
  title: "Sound spreads out",
  run(S) {
    const { T, scene } = S,
      MAXR = 3.7,
      bellPost = simAt(new T.Mesh(new T.CylinderGeometry(0.05, 0.05, 0.9, 8), simMat(T, 0x888888)), 0, 0.45, 0),
      bell = simAt(new T.Mesh(new T.SphereGeometry(0.3, 20, 14), simMat(T, 0xf2c14e, 0.3)), 0, 1.0, 0),
      cone = simAt(
        new T.Mesh(
          new T.ConeGeometry(0.75, 1.5, 28, 1, true).rotateZ(Math.PI / 2),
          simMat(T, 0xe8d9b0, 0.8, { side: T.DoubleSide }),
        ),
        0.6,
        1.0,
        0,
      ),
      mine = new T.MeshBasicMaterial({ color: 0xffd166, transparent: true, side: T.DoubleSide, depthWrite: false }),
      full = Array.from({ length: 5 }, () => {
        const r = new T.Mesh(new T.RingGeometry(0.97, 1, 64).rotateX(-Math.PI / 2), mine.clone());
        r.position.y = 0.03;
        return r;
      }),
      arcs = Array.from({ length: 5 }, () => {
        const r = new T.Mesh(new T.RingGeometry(0.93, 1, 40, 1, -0.6, 1.2).rotateX(-Math.PI / 2), mine.clone());
        r.position.y = 0.04;
        return r;
      }),
      folk = [
        ["Asha", 0xd1553a, [2, 0, 0]],
        ["Ravi", 0x3d8fd1, [-2.5, 0, 0.3]],
        ["Meera", 0x58a55c, [-1.2, 0, -2.2]],
      ].map(([name, color, [x, y, z]]) => {
        const p = n32Person(T, color),
          bar = simAt(new T.Mesh(new T.BoxGeometry(0.25, 1, 0.25), simMat(T, 0xffd166, 0.4)), 0, 0, 0),
          tag = life4Name(S, name, [x, 2.3, z], 0.6);
        p.position.set(x, y, z);
        scene.add(p, bar);
        return { name, p, bar, tag };
      });
    let cone_on = false,
      dist = 2,
      time = 0.5;
    n32Ground(T, scene, 4.6);
    scene.add(bellPost, bell, cone, ...full, ...arcs);
    life4Name(S, "bell", [0, 1.8, 0.1], 0.6);
    const coneTag = life4Name(S, "paper cone", [1.2, 1.9, 0], 0.6);
    const word = (v) => (v > 0.5 ? "loud" : v > 0.12 ? "soft" : "faint");
    const loud = (d, angle) => (cone_on ? 0.4 + 2.6 * Math.max(0, Math.cos(angle)) ** 2 : 1) / Math.max(1, d * d);
    const draw = () => {
      folk[0].p.position.x = dist;
      const said = folk.map((f, i) => {
        const { x, z } = f.p.position,
          d = Math.hypot(x, z),
          l = loud(d, Math.atan2(z, x));
        f.bar.scale.y = 0.05 + Math.min(2.2, l * 1.8);
        f.bar.position.set(x + 0.45, f.bar.scale.y / 2, z);
        f.tag.position.set(x, 1.45, z);
        f.tag.userData.set(`${f.name}: ${word(l)}`);
        return i === 0 ? word(l) : "";
      });
      full.forEach((r, k) => {
        const rad = ((time * 1.1 + k) % 5) * (MAXR / 5) + 0.15;
        r.scale.setScalar(rad);
        r.material.opacity = (cone_on ? 0.15 : 0.7) * (1 - rad / (MAXR + 0.3));
      });
      arcs.forEach((r, k) => {
        const rad = ((time * 1.1 + k) % 5) * (MAXR / 5) + 0.15;
        r.scale.setScalar(rad);
        r.visible = cone_on;
        r.material.opacity = 0.9 * (1 - rad / (MAXR + 0.3));
      });
      cone.visible = coneTag.visible = cone_on;
      S.say(
        cone_on
          ? "The cone sends more sound one way. Asha, in front, hears more. Ravi, behind it, hears less."
          : `Sound spreads to every side and gets fainter. Asha is ${dist} steps away: ${said[0]}. The tall bars show loudness.`,
      );
    };
    const clock = waveClock(S, 0.4);
    S.frame(() => {
      time = clock.t + 0.5;
      draw();
    });
    S.slider("Asha's distance", [1, 3.5, 2, 0.5], " steps", (v) => ((dist = v), draw()));
    S.toggle("Paper cone", false, (v) => ((cone_on = v), draw()));
    S.buttons([clock.button]);
    n32Aim(S, [0, 6.6, 7.6], [0, 0.2, 0.2], [4, 16]);
  },
};

SIMS["n32-be-the-air"] = {
  title: "Be the air",
  run(S) {
    const { T, scene } = S,
      N = 22,
      GAP = 0.38,
      X0 = -((N - 1) * GAP) / 2,
      LOOK = 10, // the red one that stays home
      balls = waveDots(T, N, 0xa9d6ff, 0.12),
      springs = new T.LineSegments(
        new T.BufferGeometry().setAttribute("position", new T.BufferAttribute(new Float32Array((N - 1) * 6), 3)),
        new T.LineBasicMaterial({ color: 0x8aa0c0 }),
      ),
      red = simAt(new T.Mesh(new T.SphereGeometry(0.2, 14, 10), simMat(T, 0xe8452a, 0.4)), 0, 0.5, 0),
      home = simAt(
        new T.Mesh(new T.TorusGeometry(0.25, 0.02, 6, 24).rotateX(Math.PI / 2), simMat(T, 0xffffff)),
        0,
        0.5,
        0,
      ),
      drum = simAt(new T.Mesh(new T.BoxGeometry(0.35, 1.2, 1.2), simMat(T, 0xd1553a, 0.5)), X0 - 0.6, 0.5, 0),
      ear = simAt(new T.Mesh(new T.SphereGeometry(0.35, 16, 12), simMat(T, 0xc98f62, 0.6)), -X0 + 0.7, 0.5, 0),
      names = ["Air", "Water", "Steel"];
    let speed = 1,
      t = 0,
      playing = false;
    home.position.x = X0 + LOOK * GAP;
    scene.add(balls, springs, red, home, drum, ear);
    const stopwatch = life4Name(S, "", [-X0 + 0.5, 1.9, 0], 0.6);
    life4Name(S, "drum", [X0 - 0.6, 1.5, 0], 0.6);
    life4Name(S, "ear", [-X0 + 0.7, 1.1, 0], 0.5);
    life4Name(S, "this one stays", [X0 + LOOK * GAP, -0.6, 0], 0.55);
    const medium = life4Name(S, "", [0, 2.2, 0], 0.75);
    const c = () => 2.2 * speed;
    const draw = () => {
      const pos = springs.geometry.attributes.position,
        xs = Array.from({ length: N }, (_, i) => X0 + i * GAP + 0.3 * n32Hump((t - i / c()) * (c() / 6)));
      xs.forEach((x, i) => {
        // where the bits are squeezed together they are drawn bigger
        const squeeze = i < N - 1 ? Math.max(0, 1 - (xs[i + 1] - x) / GAP) : 0;
        balls.userData.put(i, x, 0.5, 0, 1 + 2.2 * squeeze);
        if (i === LOOK) red.position.x = x;
        if (i) pos.setXYZ((i - 1) * 2, xs[i - 1], 0.5, 0), pos.setXYZ((i - 1) * 2 + 1, x, 0.5, 0);
      });
      drum.position.x = xs[0] - 0.6;
      balls.userData.done();
      pos.needsUpdate = true;
      const arrive = (N - 1) / c(),
        near = speed < 2.5 ? 0 : speed < 9 ? 1 : 2;
      medium.userData.set(names[near]);
      stopwatch.userData.set(t >= arrive ? `heard at ${arrive.toFixed(1)} s` : "…");
      S.say(
        `The drum pushes the first bit, and the push is handed on. Watch the red one: it only jiggles. In ${names[near].toLowerCase()} the push reaches the ear in ${arrive.toFixed(1)} s. Not to scale.`,
      );
    };
    const clockSlider = S.slider("Time", [0, 10, 0, 0.05], " s", (v) => ((t = v), draw()));
    const stiff = S.slider("Stiffer", [1, 17, 1, 0.5], "×", (v) => ((speed = v), draw()));
    S.buttons([
      ["Hit drum", () => ((playing = !S.calm), clockSlider.set(0))],
      ["Air", () => stiff.set(1)],
      ["Water", () => stiff.set(4.3)],
      ["Steel", () => stiff.set(17)],
    ]);
    S.frame((dt) => {
      if (!playing) return;
      if (t >= 10) playing = false;
      else clockSlider.set(Math.min(10, t + dt));
    });
    playing = !S.calm;
    if (S.calm) clockSlider.set(3);
    n32Aim(S, [0, 3, 10.5], [0, 0.4, 0], [6, 18]);
  },
};

SIMS["n32-flash-thunder"] = {
  title: "Flash and thunder",
  run(S) {
    const { T, scene } = S,
      KM = 1.1, // one kilometre drawn this long
      YOU = 3.8,
      cloud = new T.Group(),
      bolt = simAt(
        new T.Mesh(new T.CylinderGeometry(0.06, 0.06, 2.6, 6), new T.MeshBasicMaterial({ color: 0xfff3a0 })),
        0,
        1.3,
        0,
      ),
      ring = simAt(
        new T.Mesh(
          new T.RingGeometry(0.9, 1, 64).rotateX(-Math.PI / 2),
          new T.MeshBasicMaterial({ color: 0xffd166, transparent: true, side: T.DoubleSide, depthWrite: false }),
        ),
        0,
        0.05,
        0,
      ),
      hut = new T.Group();
    let dist = 3,
      count = 0,
      playing = false;
    [-0.5, 0.2, 0.7].forEach((x, i) => {
      cloud.add(simAt(new T.Mesh(new T.SphereGeometry(0.8 - i * 0.1, 16, 12), simMat(T, 0x58637a, 0.9)), x, 0, 0));
    });
    hut.add(
      simAt(new T.Mesh(new T.BoxGeometry(0.8, 0.5, 0.8), simMat(T, 0xc9a77c, 0.9)), 0, 0.25, 0),
      simAt(new T.Mesh(new T.ConeGeometry(0.7, 0.5, 4).rotateY(Math.PI / 4), simMat(T, 0x9a5a36, 0.9)), 0, 0.75, 0),
    );
    hut.position.set(YOU, 0, 0);
    n32Ground(T, scene, 8);
    scene.add(cloud, bolt, ring, hut);
    for (let k = 1; k <= 6; k++)
      scene.add(
        simAt(new T.Mesh(new T.BoxGeometry(0.06, 0.3, 0.06), simMat(T, 0xffffff, 0.5)), YOU - k * KM, 0.15, 1.2),
      );
    life4Name(S, "you", [YOU, 1.5, 0], 0.65);
    const flashName = life4Name(S, "flash", [0, 3.5, 0], 0.65),
      cloudName = life4Name(S, "storm", [0, 2.8, 0], 0.65),
      gapName = life4Name(S, "", [0, 0.5, 0.6], 0.65),
      countName = life4Name(S, "", [YOU, 2.2, 0], 0.7);
    const draw = () => {
      const x = YOU - dist * KM,
        arrive = dist * 3,
        reach = (count / 3) * KM;
      cloud.position.set(x, 3, 0);
      bolt.position.x = x;
      bolt.visible = count < 0.6;
      ring.position.x = x;
      ring.scale.setScalar(Math.max(0.01, reach));
      ring.material.opacity = count > arrive ? 0 : 0.8;
      flashName.position.set(x, 4.3, 0);
      flashName.visible = bolt.visible;
      cloudName.position.set(x, 3.9, 0);
      gapName.position.set((x + YOU) / 2, 0.6, 0.8);
      gapName.userData.set(`${dist} km`);
      countName.userData.set(count >= arrive ? "BOOM!" : `count ${Math.floor(count)}`);
      S.say(
        count < 0.6
          ? `Flash! Light is so fast it seems at once. Now count slowly: 1, 2, 3…`
          : count >= arrive
            ? `Thunder after ${arrive} counts. Storm ÷ 3 ≈ ${dist} km. (Light takes a moment too, but far too little to notice.)`
            : `The sound is still travelling to you. About 3 counts for each kilometre.`,
      );
    };
    const cs = S.slider("Count", [0, 20, 0, 0.1], "", (v) => ((count = v), draw()));
    S.slider("Storm distance", [1, 6, 3, 1], " km", (v) => ((dist = v), draw()));
    S.buttons([["Lightning!", () => ((playing = !S.calm), cs.set(0))]]);
    S.frame((dt) => {
      if (!playing) return;
      if (count >= 20) playing = false;
      else cs.set(Math.min(20, count + dt));
    });
    playing = !S.calm;
    n32Aim(S, [-1.5, 4.5, 11], [-0.5, 1.4, 0], [6, 20]);
  },
};

SIMS["n32-string-phone"] = {
  title: "String telephone",
  run(S) {
    const { T, scene } = S,
      X0 = -3.4,
      X1 = 3.4,
      string = waveCurve(T, 90, 0xf5e6c8, 0.07),
      cupMat = simMat(T, 0xd1553a, 0.5),
      cups = [X0, X1].map((x) =>
        simAt(
          new T.Mesh(new T.CylinderGeometry(0.5, 0.35, 0.7, 20).rotateZ(Math.PI / 2), cupMat),
          x + (x < 0 ? -0.3 : 0.3),
          0.9,
          0,
        ),
      ),
      finger = simAt(new T.Mesh(new T.CylinderGeometry(0.1, 0.1, 0.9, 10), simMat(T, 0xc98f62, 0.6)), 0, 1.0, 0);
    let tight = 0.8,
      touch = false;
    scene.add(string, ...cups, finger);
    life4Name(S, "cup", [X0 - 0.3, 1.8, 0], 0.55);
    life4Name(S, "string", [-1.8, 2.2, 0], 0.55);
    const ear = life4Name(S, "ear", [X1 + 0.3, 1.8, 0], 0.55),
      fingerName = life4Name(S, "finger", [0, 2.4, 0], 0.55),
      heard = life4Name(S, "", [X1 + 0.3, 2.6, 0], 0.6);
    life4Name(S, "your voice", [X0 - 0.3, -0.6, 0], 0.55);
    const clock = waveClock(S, 0.25);
    const wavelet = (x, p) => {
      const u = (x - p) / 2.2;
      return n32Hump(u) * Math.sin(2 * Math.PI * u);
    };
    const reach = () => Math.exp(-((1 - tight) ** 2) * 1.3 * (X1 - X0)) * (touch ? 0.04 : 1);
    const draw = () => {
      const speed = 1.5 + 4.5 * tight,
        sag = (1 - tight) * 1.5,
        decay = (1 - tight) ** 2 * 1.3,
        p = (clock.t * speed) % 6;
      string.userData.put(X0, X1, (x, u) => {
        const down = 0.9 - sag * 4 * u * (1 - u);
        const w = wavelet(x, X0 - 2.2 + p) + wavelet(x, X0 + 3.8 + p);
        const a = 0.45 * Math.exp(-decay * (x - X0)) * (touch && x > 0 ? 0.04 : 1);
        return down + a * w;
      });
      finger.visible = fingerName.visible = touch;
      finger.position.y = 0.9 - sag * 1 + 0.45;
      fingerName.position.y = finger.position.y + 0.9;
      const r = reach();
      heard.userData.set(r > 0.4 ? "clear" : r > 0.06 ? "faint" : "nothing");
      ear.userData.set("ear");
      S.say(
        touch
          ? "A finger on the string stops the wiggles. Nothing gets to the ear."
          : tight > 0.6
            ? "A tight string carries the wiggles from cup to cup. Drawn much bigger than real."
            : "A loose string droops and the wiggles fade away. Pull it tight.",
      );
    };
    S.frame(draw);
    S.slider("Tightness", [0, 1, 0.8, 0.05], "", (v) => ((tight = v), draw()));
    S.toggle("Finger", false, (v) => ((touch = v), draw()));
    S.buttons([clock.button]);
    n32Aim(S, [0, 2.4, 10], [0.3, 0.4, 0], [6, 18]);
  },
};

SIMS["n32-tap-or-blow"] = {
  title: "Tap or blow a bottle",
  run(S) {
    const { T, scene } = S,
      BODY = 3.2,
      NECK = 1,
      glassMat = new T.MeshStandardMaterial({
        color: 0xbfe0ff,
        transparent: true,
        opacity: 0.25,
        roughness: 0.1,
        side: T.DoubleSide,
        depthWrite: false,
        emissive: 0x000000,
      }),
      bottle = new T.Mesh(
        new T.LatheGeometry(
          [
            [0, 0],
            [0.95, 0],
            [0.95, BODY],
            [0.4, BODY + 0.4],
            [0.35, BODY + NECK],
          ].map(([r, y]) => new T.Vector2(r, y)),
          32,
        ),
        glassMat,
      ),
      water = new T.Mesh(
        new T.CylinderGeometry(0.88, 0.88, 1, 32),
        simMat(T, 0x3d8fd1, 0.3, { transparent: true, opacity: 0.7, emissive: 0x000000 }),
      ),
      air = new T.Mesh(
        new T.CylinderGeometry(0.34, 0.34, 1, 20),
        new T.MeshBasicMaterial({ color: 0x9fe8ff, transparent: true, opacity: 0.5, depthWrite: false }),
      ),
      rail = simAt(new T.Mesh(new T.BoxGeometry(0.06, 3.6, 0.06), simMat(T, 0x8aa0c0)), 3.4, 1.6, 0),
      dots = [0xffd166, 0x58d6e8].map((color) =>
        simAt(new T.Mesh(new T.SphereGeometry(0.2, 14, 10), simMat(T, color, 0.4)), 3.4, 0, 0),
      ),
      mouth = simAt(
        new T.Mesh(new T.ConeGeometry(0.25, 1, 12).rotateZ(-Math.PI / 2), simMat(T, 0xffffff, 0.5)),
        -1.4,
        BODY + NECK,
        0,
      );
    let level = 0.35,
      mode = "blow";
    scene.add(bottle, water, air, rail, ...dots, mouth);
    const part = life4Name(S, "", [-2.2, 1.6, 0], 0.6),
      beam = life4Name(S, "", [0, 0, 0], 0.5);
    life4Name(S, "high", [3.4, 3.9, 0], 0.55);
    life4Name(S, "low", [3.4, -0.5, 0], 0.55);
    const tapTag = life4Name(S, "tap", [4.4, 0, 0], 0.5),
      blowTag = life4Name(S, "blow", [4.4, 0, 0], 0.5);
    const sound = n32SoundSwitch(S);
    const tapHz = () => 1400 - 800 * level,
      blowHz = () => 343 / (4 * ((1 - level) * BODY + NECK) * 0.06);
    const rise = (hz) => ((Math.log(hz) - Math.log(250)) / (Math.log(1800) - Math.log(250))) * 4 - 0.4;
    const draw = (t = 0) => {
      const h = level * BODY,
        wob = S.calm ? 0.5 : Math.sin(t * 20);
      water.scale.y = Math.max(0.01, h);
      water.position.y = h / 2;
      air.scale.y = BODY - h + NECK;
      air.position.y = h + (BODY - h + NECK) / 2;
      glassMat.emissive.setHex(mode === "tap" ? 0x665500 : 0);
      water.material.emissive.setHex(mode === "tap" ? 0x332a00 : 0);
      bottle.scale.set(1 + (mode === "tap" ? 0.025 * wob : 0), 1, 1 + (mode === "tap" ? 0.025 * wob : 0));
      air.material.opacity = mode === "blow" ? 0.65 + 0.3 * wob : 0.15;
      mouth.visible = mode === "blow";
      dots[0].position.y = rise(tapHz());
      dots[1].position.y = rise(blowHz());
      tapTag.position.y = dots[0].position.y;
      blowTag.position.y = dots[1].position.y + 0.55;
      part.userData.set(mode === "tap" ? "glass and water shake" : "air inside shakes");
      part.position.set(mode === "tap" ? -2.4 : -2.4, mode === "tap" ? h * 0.5 : h + (BODY - h + NECK) * 0.5, 0);
      beam.visible = false;
      S.say(
        mode === "tap"
          ? "Tap: the glass and the water shake. More water is heavier, so the note goes lower."
          : "Blow: the air inside shakes. More water leaves less air to shake, so the note goes higher.",
      );
    };
    S.frame((dt, t) => (S.calm ? 0 : draw(t)));
    S.slider("Water", [0, 90, 35, 5], "%", (v) => ((level = v / 100), draw()));
    S.buttons([
      ["Tap", () => ((mode = "tap"), n32Beep(S, sound(), tapHz()), draw())],
      ["Blow", () => ((mode = "blow"), n32Beep(S, sound(), blowHz()), draw())],
    ]);
    n32Aim(S, [0, 2.6, 12], [0.8, 1.7, 0], [6, 20]);
  },
};

// the shape of plate shaking in a way, as [across, along]: zero where the plate stays still, so sand gathers there
const n32Modes = [
  [1, 2, 200],
  [1, 3, 400],
  [2, 3, 520],
  [1, 4, 680],
  [2, 4, 800],
  [3, 4, 1000],
];
const n32Plate = ([n, m], x, y) =>
  Math.cos(n * Math.PI * x) * Math.cos(m * Math.PI * y) - Math.cos(m * Math.PI * x) * Math.cos(n * Math.PI * y);

SIMS["n32-chladni"] = {
  title: "Sand on a singing plate",
  run(S) {
    const { T, scene } = S,
      N = 1800,
      SIDE = 5,
      rnd = simRandom(7),
      grains = waveDots(T, N, 0xf2d7a0, 0.045),
      plate = new T.Mesh(
        new T.BoxGeometry(SIDE + 0.3, 0.12, SIDE + 0.3),
        simMat(T, 0x6c7a94, 0.5, { emissive: 0x000000 }),
      ),
      bow = simAt(new T.Mesh(new T.CylinderGeometry(0.06, 0.06, 3, 8), simMat(T, 0xc98f62, 0.6)), 0, 0.5, 0),
      xy = new Float32Array(N * 2);
    let hz = 520,
      amp = 1,
      mode = n32Modes[2];
    for (let i = 0; i < N * 2; i++) xy[i] = rnd();
    scene.add(
      plate,
      grains,
      simAt(new T.Mesh(new T.CylinderGeometry(0.15, 0.2, 0.5, 12), simMat(T, 0x888888)), 0, -0.3, 0),
    );
    bow.position.set(SIDE / 2 + 0.4, 0.4, 0.6);
    bow.rotation.z = 0.35;
    scene.add(bow);
    life4Name(S, "plate", [-3.2, 0.3, SIDE / 2 + 0.5], 0.6);
    life4Name(S, "sand", [3.4, 0.5, -3.0], 0.6);
    life4Name(S, "bow", [SIDE / 2 + 1.2, 1.1, 0.6], 0.55);
    const state = life4Name(S, "", [-3, 0.9, -3.2], 0.7);
    const put = () => {
      for (let i = 0; i < N; i++) grains.userData.put(i, (xy[i * 2] - 0.5) * SIDE, 0.1, (xy[i * 2 + 1] - 0.5) * SIDE);
      grains.userData.done();
    };
    // sand is thrown about where the plate moves, and rests where it does not
    const shake = (rounds) => {
      for (let r = 0; r < rounds; r++)
        for (let i = 0; i < N; i++) {
          const x = xy[i * 2],
            y = xy[i * 2 + 1];
          if (Math.abs(n32Plate(mode, x, y)) * amp > rnd() * 0.07) {
            xy[i * 2] = simClamp(x + (rnd() - 0.5) * 0.08);
            xy[i * 2 + 1] = simClamp(y + (rnd() - 0.5) * 0.08);
          }
        }
    };
    const tune = (v) => {
      hz = v;
      const best = n32Modes.reduce((a, m) => (Math.abs(m[2] - hz) < Math.abs(a[2] - hz) ? m : a));
      amp = 1 / (1 + ((hz - best[2]) / 14) ** 2);
      if (amp > 0.3) {
        mode = best;
        shake(400);
        put();
      }
      plate.material.emissive.setRGB(0.25 * amp, 0.2 * amp, 0.05 * amp);
      state.userData.set(amp > 0.3 ? "pattern!" : "no pattern");
      S.say(
        amp > 0.3
          ? "At this note the plate shakes in a pattern. Sand is thrown off the shaking parts and rests on the still lines."
          : "At this note the plate hardly shakes. Slide to find a note that makes a pattern. Try 200, 400, 520.",
      );
    };
    S.frame(() => {
      if (S.calm || amp < 0.3) return;
      shake(1);
      put();
    });
    S.slider("Note", [100, 1100, 520, 5], " Hz", tune);
    S.buttons([
      [
        "Scatter sand",
        () => {
          for (let i = 0; i < N * 2; i++) xy[i] = rnd();
          put();
          tune(hz);
        },
      ],
    ]);
    n32Aim(S, [0, 9, 6.5], [0, 0, 0], [5, 18]);
  },
};

// how a struck or plucked thing shakes at time t: the swing is big at first and dies away, and a child who asked for less
// motion gets one still moment of it. `rate` is how fast it is drawn (slowed down far below the real speed)
const n32Ring = (S, t, rate) => {
  if (S.calm) return { env: 0.9, swing: Math.cos(0.6) };
  const since = t % 3.4;
  return { env: Math.exp(-since / 1.3), swing: Math.cos(2 * Math.PI * rate * since) };
};

SIMS["n32-instruments"] = {
  title: "What shakes in Indian instruments",
  run(S) {
    const { T, scene } = S,
      woodMat = simMat(T, 0xb5763a, 0.6),
      veena = new T.Group(),
      tabla = new T.Group(),
      bansuri = new T.Group(),
      still = waveCurve(T, 4, 0xf5e6c8, 0.04),
      shaking = waveCurve(T, 60, 0xffd166, 0.07),
      fret = simAt(new T.Mesh(new T.BoxGeometry(0.12, 0.3, 0.5), simMat(T, 0xe8452a, 0.5)), 0, 0.25, 0),
      steps = [6, 5, 4, 3, 2, 1].map((k, i) =>
        simAt(
          new T.Mesh(
            new T.CylinderGeometry(k * 0.19, k * 0.19, 0.05, 36),
            simMat(T, k <= 3 ? 0x1c1c1c : 0xe3d3b0, 0.7),
          ),
          0,
          0.9 + i * 0.002,
          0,
        ),
      ),
      holes = Array.from({ length: 6 }, (_, k) =>
        simAt(
          new T.Mesh(new T.CylinderGeometry(0.11, 0.11, 0.1, 14), simMat(T, 0x2b1a0e, 0.8)),
          -0.9 + k * 0.85,
          0.18,
          0.28,
        ),
      ),
      glow = simAt(
        new T.Mesh(new T.TorusGeometry(0.17, 0.04, 8, 20), new T.MeshBasicMaterial({ color: 0xffd166 })),
        0,
        0.18,
        0.3,
      ),
      air = waveDots(T, 40, 0x9fe8ff, 0.07),
      X0 = -3.6,
      X1 = 3.9;
    let kind = 0,
      v = 0.3,
      time = 0;
    veena.add(
      simAt(new T.Mesh(new T.BoxGeometry(8.4, 0.2, 0.5), woodMat), 0.3, 0, 0),
      simAt(new T.Mesh(new T.SphereGeometry(0.95, 24, 16), woodMat), -4.1, -0.4, 0),
      still,
      shaking,
      fret,
    );
    tabla.add(
      simAt(new T.Mesh(new T.CylinderGeometry(1.2, 1.5, 1.5, 36, 1, true), woodMat), 0, 0.1, 0),
      simAt(new T.Mesh(new T.CylinderGeometry(1.3, 1.3, 0.1, 36), simMat(T, 0xc9a77c, 0.7)), 0, 0.85, 0),
      ...steps,
    );
    bansuri.add(
      simAt(
        new T.Mesh(new T.CylinderGeometry(0.3, 0.3, 8.2, 20).rotateZ(Math.PI / 2), simMat(T, 0xd9b45a, 0.6)),
        0,
        0,
        0,
      ),
      simAt(new T.Mesh(new T.CylinderGeometry(0.14, 0.14, 0.1, 14), simMat(T, 0x2b1a0e, 0.8)), -3.3, 0.3, 0),
      ...holes,
      glow,
      air,
    );
    tabla.scale.setScalar(1.4);
    scene.add(veena, tabla, bansuri);
    const tags = {
      veena: [
        life4Name(S, "string", [0, 1.3, 0], 0.55),
        life4Name(S, "fret", [0, -0.7, 0], 0.55),
        life4Name(S, "gourd", [-4.1, -1.9, 0], 0.55),
      ],
      tabla: [
        life4Name(S, "skin", [-2.6, 1.9, 0], 0.55),
        life4Name(S, "black spot", [1.6, 2.4, 0], 0.55),
        life4Name(S, "drum body", [0, -1.9, 0], 0.55),
      ],
      bansuri: [
        life4Name(S, "blow here", [-3.3, 1.2, 0], 0.55),
        life4Name(S, "air shakes", [0, -1.0, 0], 0.55),
        life4Name(S, "air leaves", [0, 1.2, 0], 0.55),
        life4Name(S, "holes", [2.8, -1.0, 0.3], 0.55),
      ],
    };
    const name = life4Name(S, "", [0, 3.2, 0], 0.8);
    const draw = () => {
      const { env, swing } = n32Ring(S, time, 1.5 + 3 * v);
      veena.visible = kind === 0;
      tabla.visible = kind === 1;
      bansuri.visible = kind === 2;
      Object.values(tags).forEach((list, i) => list.forEach((tag) => (tag.visible = i === kind)));
      name.userData.set(["Veena", "Tabla", "Bansuri"][kind]);
      if (kind === 0) {
        const px = X0 + v * 0.65 * (X1 - X0);
        fret.position.x = px;
        still.userData.put(X0, px, () => 0.3);
        shaking.userData.put(px, X1, (x, u) => 0.3 + 0.35 * env * swing * Math.sin(Math.PI * u));
        tags.veena[0].position.set((px + X1) / 2, 1.3, 0);
        tags.veena[1].position.set(px, -0.7, 0);
        S.say("Veena: the string shakes. Pressing at a fret leaves a shorter piece to shake, so the note is higher.");
      } else if (kind === 1) {
        steps.forEach((d, i) => {
          const r = (6 - i) * 0.19;
          d.position.y = 0.92 + 0.28 * env * swing * (1 - (r / 1.15) ** 2) + i * 0.003;
        });
        S.say(
          "Tabla: the skin shakes. The black spot makes it ring clearly, as C. V. Raman found. A tighter skin gives a higher note.",
        );
      } else {
        const covered = 6 - Math.round(v * 6),
          x0 = -3.3,
          x1 = covered < 6 ? holes[covered].position.x : 4.1,
          L = x1 - x0;
        for (let i = 0; i < 40; i++) {
          const u = (i + 0.5) / 40;
          air.userData.put(
            i,
            x0 + u * L + 0.3 * env * swing * Math.cos(Math.PI * u),
            0.05 * ((i % 5) - 2),
            0.02 * (i % 3),
          );
        }
        air.userData.done();
        glow.visible = covered < 6;
        glow.position.x = x1;
        tags.bansuri[2].position.x = covered < 6 ? x1 : 3.9;
        tags.bansuri[1].position.x = (x0 + x1) / 2;
        S.say(
          "Bansuri: the air inside shakes. Lifting a finger lets the air out sooner, so less air shakes and the note is higher.",
        );
      }
    };
    S.frame((dt, t) => ((time = t), S.calm || draw()));
    S.slider("Change the note", [0, 1, 0.3, 0.05], "", (x) => ((v = x), draw()));
    S.buttons([
      ["Veena", () => ((kind = 0), draw())],
      ["Tabla", () => ((kind = 1), draw())],
      ["Bansuri", () => ((kind = 2), draw())],
    ]);
    n32Aim(S, [0, 3.5, 11.5], [0, 0.6, 0], [6, 18]);
  },
};

SIMS["n32-twang-ruler"] = {
  title: "The twanging ruler",
  run(S) {
    const { T, scene } = S,
      CM = 0.2,
      ruler = waveCurve(T, 40, 0xf2c14e, 0.14),
      flat = simAt(new T.Mesh(new T.BoxGeometry(3.2, 0.08, 0.7), simMat(T, 0xf2c14e, 0.5)), -1.6, 0.04, 0),
      table = simAt(new T.Mesh(new T.BoxGeometry(4, 0.4, 2.2), simMat(T, 0x8a5a36, 0.8)), -2, -0.2, 0),
      hand = simAt(new T.Mesh(new T.BoxGeometry(0.9, 0.5, 0.9), simMat(T, 0xc98f62, 0.6)), -0.5, 0.3, 0);
    let len = 14,
      time = 0;
    scene.add(ruler, flat, table, hand);
    life4Name(S, "ruler", [-2.6, 0.9, 0], 0.6);
    life4Name(S, "hand holds", [-0.5, 1.1, 0], 0.6);
    life4Name(S, "table", [-2.6, -0.9, 0], 0.6);
    const rate = life4Name(S, "", [1.8, 2.7, 0], 0.7),
      hear = life4Name(S, "", [1.8, -1.4, 0], 0.7);
    const draw = () => {
      const f = 4000 / (len * len),
        { env, swing } = n32Ring(S, time, 1 + f / 30),
        L = len * CM;
      ruler.userData.put(0, L, (x) => 0.08 + 0.9 * env * swing * (x / L) ** 2);
      rate.userData.set(`${Math.round(f)} per second`);
      hear.userData.set(f < 20 ? "too slow" : f < 80 ? "low buzz" : "high buzz");
      S.say(
        f < 20
          ? "A long ruler shakes slowly. You can see it, but it is too slow to hear. Slowed down here."
          : "A short ruler shakes fast, so the note is higher. Slowed down here; the real shake is much faster.",
      );
    };
    S.frame((dt, t) => ((time = t), S.calm || draw()));
    S.slider("Ruler sticking out", [6, 24, 14, 1], " cm", (v) => ((len = v), draw()));
    S.buttons([["Flick", () => ((time = 0), draw())]]);
    n32Aim(S, [0, 1.8, 10.5], [0.3, 0.6, 0], [5, 16]);
  },
};

SIMS["n32-voice-box"] = {
  title: "Your voice: a buzz in the throat",
  run(S) {
    const { T, scene } = S,
      skin = simMat(T, 0xc98f62, 0.7, { transparent: true, opacity: 0.28, side: T.DoubleSide, depthWrite: false }),
      pipe = simAt(new T.Mesh(new T.CylinderGeometry(0.8, 0.8, 2.4, 24, 1, true), skin), 0, -1.2, 0),
      mouth = simAt(new T.Mesh(new T.SphereGeometry(1, 28, 18), skin), 0, 1.7, 0),
      neck = simAt(new T.Mesh(new T.BoxGeometry(2.4, 2.8, 1.8), skin), 0, -1.0, 0),
      foldMat = simMat(T, 0xd1553a, 0.5),
      folds = [-1, 1].map(() => new T.Mesh(new T.BoxGeometry(0.55, 0.2, 0.7), foldMat)),
      puffs = waveDots(T, 14, 0xbfe8ff, 0.12),
      hand = simAt(new T.Mesh(new T.BoxGeometry(1.1, 1.0, 0.25), simMat(T, 0xb07a52, 0.6)), 0, -1.3, 1.2),
      buzz = [0, 1, 2].map(() =>
        simAt(
          new T.Mesh(
            new T.TorusGeometry(1, 0.025, 6, 32),
            new T.MeshBasicMaterial({ color: 0xffd166, transparent: true }),
          ),
          0,
          -1.3,
          1.35,
        ),
      );
    let tight = 0.4,
      handOn = true,
      time = 0;
    mouth.scale.set(1.6, 1.0, 1.1);
    scene.add(pipe, mouth, neck, ...folds, puffs, hand, ...buzz);
    life4Name(S, "windpipe", [-1.9, -1.5, 0], 0.55);
    life4Name(S, "mouth", [0, 2.9, 0], 0.55);
    life4Name(S, "voice folds", [2.2, 0.0, 0], 0.55);
    life4Name(S, "air from lungs", [0, -3.1, 0], 0.55);
    const handName = life4Name(S, "hand", [1.6, -1.8, 1.2], 0.55),
      rate = life4Name(S, "", [2.2, 1.0, 0], 0.55);
    const draw = () => {
      const r = 1.4 + 3 * tight,
        open = (te) => (S.calm ? 0.7 : 0.5 + 0.5 * Math.cos(2 * Math.PI * r * te)),
        gap = 0.08 + 0.5 * open(time);
      folds.forEach((f, i) => f.position.set((i ? 1 : -1) * (gap / 2 + 0.275), 0, 0));
      for (let i = 0; i < 14; i++) {
        const y = S.calm ? (i / 14) * 3.2 + 0.2 : ((time * 1.3 + i / 14) % 1) * 3.2 + 0.2,
          k = open(time - y / 1.6);
        puffs.userData.put(i, ((i % 3) - 1) * 0.18, y, 0, 0.3 + 0.9 * k);
      }
      puffs.userData.done();
      hand.visible = handName.visible = handOn;
      buzz.forEach((b, i) => {
        b.visible = handOn;
        const k = S.calm ? 0.3 + 0.3 * i : (time * r * 0.4 + i / 3) % 1;
        b.scale.setScalar(0.4 + 0.6 * k);
        b.material.opacity = 1 - k;
      });
      rate.userData.set(`${Math.round(80 + tight * 320)} per second`);
      S.say(
        "Air from your lungs pushes the two folds apart again and again. Each puff is a shake. Tighter folds shake faster: a higher voice. Slowed down.",
      );
    };
    S.frame((dt, t) => ((time = t), S.calm || draw()));
    S.slider("Tighter folds", [0, 1, 0.4, 0.05], "", (v) => ((tight = v), draw()));
    S.toggle("Hand on throat", true, (on) => ((handOn = on), draw()));
    n32Aim(S, [0, 1.2, 12.5], [0, 0.2, 0], [6, 20]);
  },
};

SIMS["n32-cup-ear"] = {
  title: "Catching sound with an ear",
  run(S) {
    const { T, scene } = S,
      RAYS = 9,
      R = 4.2,
      EAR = new T.Vector3(1.05, 0.5, 0.1),
      skinMat = simMat(T, 0xc98f62, 0.7),
      head = simAt(new T.Mesh(new T.SphereGeometry(1, 28, 18), skinMat), 0, 0.5, 0),
      nose = simAt(new T.Mesh(new T.ConeGeometry(0.2, 0.45, 12).rotateX(-Math.PI / 2), skinMat), 0, 0.5, -1.3),
      flap = new T.Mesh(new T.ConeGeometry(1, 1, 20), simMat(T, 0xc98f62, 0.7)),
      speaker = simAt(new T.Mesh(new T.ConeGeometry(0.4, 0.6, 16), simMat(T, 0xffd166, 0.4)), 0, 0.5, 0),
      rayMat = [0xffd166, 0xffd166].map(
        (c, i) => new T.MeshBasicMaterial({ color: c, transparent: true, opacity: i ? 0.2 : 1 }),
      ),
      rays = Array.from({ length: RAYS }, () => new T.Mesh(new T.CylinderGeometry(0.045, 0.045, 1, 6), rayMat[1])),
      meter = simAt(new T.Mesh(new T.BoxGeometry(0.5, 1, 0.5), simMat(T, 0x58d68d, 0.5)), -3.4, 0, 1.6),
      a = new T.Vector3(),
      b = new T.Vector3(),
      up = new T.Vector3(0, 1, 0);
    head.scale.set(1, 0.8, 1.15);
    flap.quaternion.identity();
    scene.add(head, nose, flap, speaker, meter, ...rays);
    let angle = 25,
      who = 0; // 0 a person, 1 a cupped hand, 2 a cat
    life4Name(S, "front", [0, 0.9, -2.3], 0.55);
    life4Name(S, "head", [0, 1.3, 0.2], 0.55);
    const soundName = life4Name(S, "sound", [0, 1.0, 0], 0.55),
      earName = life4Name(S, "", [1.9, 1.0, 0.4], 0.55),
      caughtName = life4Name(S, "", [-3.4, 1.0, 1.6], 0.55);
    const draw = () => {
      const al = (angle * Math.PI) / 180,
        s = new T.Vector3(Math.sin(al), 0, -Math.cos(al)),
        p = new T.Vector3(Math.cos(al), 0, Math.sin(al)),
        n = [new T.Vector3(1, 0, 0), new T.Vector3(0.8, 0, -0.6), s][who],
        size = [0.8, 1.5, 1.5][who],
        width = size * (0.25 + 0.75 * Math.max(0, n.dot(s))),
        reach = R - EAR.dot(s),
        off = EAR.dot(p);
      speaker.position.set(R * s.x, 0.5, R * s.z);
      speaker.quaternion.setFromUnitVectors(up, s.clone().negate());
      rays.forEach((ray, k) => {
        const o = (k - (RAYS - 1) / 2) * 0.32,
          caught = Math.abs(o - off) < width / 2;
        a.copy(s).multiplyScalar(R).addScaledVector(p, o).setY(0.5);
        b.copy(a).addScaledVector(s, -(caught ? reach : R - 1.7));
        simLay(T, ray, a, b);
        ray.material = rayMat[caught ? 0 : 1];
      });
      flap.scale.set([0.3, 0.75, 0.5][who], [0.35, 0.5, 0.85][who], [0.3, 0.75, 0.5][who]);
      flap.position.copy(EAR).addScaledVector(n, 0.2 + [0.1, 0.25, 0.4][who]);
      flap.quaternion.setFromUnitVectors(up, n);
      flap.material.color.setHex([0xc98f62, 0xb07a52, 0x9a9a9a][who]);
      meter.scale.y = 0.05 + (width / 1.5) * 1.6;
      meter.position.y = meter.scale.y / 2;
      earName.userData.set(["ear flap", "cupped hand", "cat ear"][who]);
      earName.position.set(EAR.x + 1.5, 1.1, EAR.z + 1.0);
      soundName.position.set(R * s.x * 1.1, 1.1, R * s.z * 1.1 - 0.4);
      caughtName.userData.set(width < 0.4 ? "little" : width < 1 ? "some" : "lots");
      S.say(
        who === 0
          ? "Sound from the front mostly slides past a person's ear flap. Bright lines are the sound the ear catches."
          : who === 1
            ? "A cupped hand makes a bigger scoop, so more sound is caught."
            : "A cat turns her ear to face the sound, and catches a lot.",
      );
    };
    S.slider("Where the sound is", [0, 90, 25, 5], "°", (v) => ((angle = v), draw()));
    S.buttons([
      ["Person", () => ((who = 0), draw())],
      ["Cupped hand", () => ((who = 1), draw())],
      ["Cat", () => ((who = 2), draw())],
    ]);
    n32Aim(S, [0, 12, 3.8], [0.6, 0, -1.5], [6, 20]);
  },
};

// how high and low each can hear, about, in vibrations a second
const N32_HEARD = [
  ["Elephant", 17, 10000, 0xa0a0a8],
  ["Person", 20, 20000, 0xe08a5a],
  ["Dog", 67, 45000, 0xc9a56a],
  ["Bat", 2000, 110000, 0x8a6ad1],
  ["Dolphin", 150, 150000, 0x4fb0c6],
];
SIMS["n32-hearing-ranges"] = {
  title: "Who can hear which pitch?",
  run(S) {
    const { T, scene } = S,
      X = (hz) => ((Math.log10(hz) - 1) / 4.3) * 8.4 - 4.2,
      bars = N32_HEARD.map(([, lo, hi, color], i) => {
        const bar = simAt(
          new T.Mesh(new T.BoxGeometry(1, 0.34, 0.2), simMat(T, color, 0.5, { emissive: 0x000000 })),
          (X(lo) + X(hi)) / 2,
          2.1 - i * 0.7,
          0,
        );
        bar.scale.x = X(hi) - X(lo);
        return bar;
      }),
      marker = new T.Mesh(new T.BoxGeometry(0.06, 3.6, 0.06), new T.MeshBasicMaterial({ color: 0xffffff })),
      tags = N32_HEARD.map(([name], i) => life4Name(S, name, [0, 2.4 - i * 0.7, 0.3], 0.5)),
      hz = life4Name(S, "", [0, 3.7, 0], 0.7);
    marker.position.y = 0.7;
    scene.add(marker, ...bars);
    life4Name(S, "low", [-3.6, -1.9, 0], 0.55);
    life4Name(S, "high", [3.6, -1.9, 0], 0.55);
    [100, 1000, 10000, 100000].forEach((f) => life4Name(S, `${f.toLocaleString("en-US")}`, [X(f), -1.3, 0], 0.4));
    const draw = (v) => {
      const f = 10 * 10 ** ((v / 100) * 4.3),
        who = [];
      marker.position.x = X(f);
      hz.position.x = simClamp(X(f), -3, 3);
      hz.userData.set(f < 1000 ? `${Math.round(f)} Hz` : `${Math.round(f / 1000)} kHz`);
      bars.forEach((bar, i) => {
        const hears = f >= N32_HEARD[i][1] && f <= N32_HEARD[i][2];
        bar.material.emissive.setHex(hears ? 0x555555 : 0);
        bar.material.opacity = 1;
        bar.material.transparent = !hears;
        bar.material.opacity = hears ? 1 : 0.35;
        if (hears) who.push(N32_HEARD[i][0]);
        tags[i].position.x = Math.max(X(N32_HEARD[i][1]) + 0.9, -3.4);
      });
      S.say(
        `Heard by: ${who.join(", ") || "none of these"}. Each ear fits its animal's life; none is better. Ranges are about.`,
      );
    };
    S.slider("Pitch", [0, 100, 38, 1], "", draw);
    n32Aim(S, [0, 1.2, 12], [0, 1.0, 0], [6, 20]);
  },
};

SIMS["n32-balance-tubes"] = {
  title: "Balance tubes in the ear",
  run(S) {
    const { T, scene } = S,
      N = 28,
      RING = 1.7,
      head = new T.Group(),
      glass = simMat(T, 0xc98f62, 0.7, { transparent: true, opacity: 0.22, side: T.DoubleSide, depthWrite: false }),
      dots = waveDots(T, N, 0x4fb0c6, 0.13),
      flap = new T.Group(),
      hair = new T.Mesh(new T.CylinderGeometry(0.09, 0.09, 0.9, 8).translate(0, 0.45, 0), simMat(T, 0xffd166, 0.4)),
      meter = simAt(new T.Mesh(new T.BoxGeometry(1, 0.25, 0.25), simMat(T, 0xe8452a, 0.5)), 0, -2.9, 1.4),
      clock = waveClock(S, 0.4);
    let turn = 0.5,
      headAngle = 0,
      fluidAngle = 0,
      fluidSpeed = 0,
      last = 0,
      bend = 0;
    head.add(
      simAt(new T.Mesh(new T.SphereGeometry(2.3, 28, 18), glass), 0, 0, 0),
      simAt(new T.Mesh(new T.ConeGeometry(0.35, 0.7, 14).rotateX(-Math.PI / 2), simMat(T, 0xc98f62, 0.7)), 0, 0, -2.6),
      simAt(new T.Mesh(new T.TorusGeometry(RING, 0.17, 10, 48).rotateX(Math.PI / 2), glass), 0, 0, 0),
      flap,
      dots,
    );
    head.children[0].scale.set(1, 0.55, 1.05);
    flap.position.set(RING, 0, 0);
    flap.add(hair);
    scene.add(head, meter);
    life4Name(S, "fluid tube", [0, 0.4, 0], 0.55);
    const noseName = life4Name(S, "nose", [0, 0.3, -3.6], 0.55),
      flapName = life4Name(S, "hair flap", [3.2, 0.4, 0.8], 0.55);
    life4Name(S, "hairs bend", [0, -3.4, 1.4], 0.5);
    const advance = (dt) => {
      const speed = turn * 1.6;
      for (let t = 0; t < dt; t += 0.02) {
        fluidSpeed += ((speed - fluidSpeed) / 1.2) * 0.02;
        fluidAngle += fluidSpeed * 0.02;
        headAngle += speed * 0.02;
      }
      bend = simClamp((speed - fluidSpeed) / 1.6, -1, 1);
    };
    const draw = () => {
      head.rotation.y = -headAngle;
      for (let i = 0; i < N; i++) {
        const ang = fluidAngle - headAngle + (i / N) * 2 * Math.PI;
        dots.userData.put(i, Math.cos(ang) * RING, 0, Math.sin(ang) * RING, i % 7 === 0 ? 1.6 : 0.8);
      }
      dots.userData.done();
      hair.rotation.x = -bend * 1.1;
      noseName.position.set(3.6 * Math.sin(headAngle), 0.3, -3.6 * Math.cos(headAngle));
      flapName.position.set(2.8 * Math.cos(headAngle), 0.9, 2.8 * Math.sin(headAngle));
      meter.scale.x = 0.05 + Math.abs(bend) * 2;
      meter.position.x = (bend * meter.scale.x) / 2;
      S.say(
        Math.abs(bend) < 0.1
          ? "The head and the fluid move together, so the hairs stand straight."
          : turn * bend > 0
            ? "The head turns faster than the fluid, so the flap bends the hairs."
            : "The head has stopped but the fluid still moves. The hairs bend the other way: that is dizzy.",
      );
    };
    S.frame(() => {
      advance(clock.t - last);
      last = clock.t;
      draw();
    });
    const speed = S.slider("Turn speed", [0, 1, 0.5, 0.05], "", (v) => (turn = v));
    S.buttons([["Stop!", () => speed.set(0)], clock.button]);
    advance(1.2);
    draw();
    n32Aim(S, [0, 9.5, 5.5], [0, 0, 0.3], [5, 16]);
  },
};

SIMS["n32-ear-pop"] = {
  title: "Why ears pop",
  run(S) {
    const { T, scene } = S,
      N = 44,
      rnd = simRandom(11),
      room = (x0, x1) =>
        Array.from({ length: N }, () => [x0 + rnd() * (x1 - x0), (rnd() - 0.5) * 1.7, (rnd() - 0.5) * 0.4]),
      outside = room(-4.3, -0.4),
      inside = room(0.4, 3.2),
      out = waveDots(T, N, 0x9fd0ff, 0.09),
      inn = waveDots(T, N, 0xffb27a, 0.09),
      wall = simMat(T, 0xc98f62, 0.7, { transparent: true, opacity: 0.4 }),
      drum = new T.Mesh(new T.SphereGeometry(1, 20, 14), simMat(T, 0xf2e6c8, 0.6, { transparent: true, opacity: 0.9 })),
      door = new T.Group();
    let height = 1,
      pOut = 1,
      pIn = 1,
      opening = 0;
    drum.scale.set(0.05, 0.95, 0.5);
    drum.position.x = 0;
    door.position.set(1.9, -1.05, 0);
    door.add(simAt(new T.Mesh(new T.BoxGeometry(0.8, 0.08, 0.4), simMat(T, 0xe8452a, 0.5)), 0.4, 0, 0));
    const bar = (w, h, x, y) => simAt(new T.Mesh(new T.BoxGeometry(w, h, 0.5), wall), x, y, 0);
    scene.add(
      out,
      inn,
      drum,
      door,
      bar(4.2, 0.1, -2.25, 0.95),
      bar(4.2, 0.1, -2.25, -0.95),
      bar(2.9, 0.1, 1.85, 1.05),
      bar(1.5, 0.1, 1.15, -1.05),
      bar(0.7, 0.1, 3.05, -1.05),
      bar(0.1, 2.2, 3.4, 0),
      bar(0.1, 2.1, 1.9, -2.1),
      bar(0.1, 2.1, 2.7, -2.1),
    );
    life4Name(S, "outside air", [-3.2, 1.7, 0], 0.55);
    life4Name(S, "ear drum", [-0.9, -1.7, 0], 0.55);
    life4Name(S, "middle ear", [2.0, 1.8, 0], 0.55);
    const gate = life4Name(S, "", [3.9, -1.6, 0], 0.55);
    life4Name(S, "tube to throat", [2.3, -3.5, 0], 0.55);
    const draw = (t = 0) => {
      pOut = Math.exp(-height / 8.4); // air gets thinner high up (height in km)
      const shown = (list, mesh, p) =>
        list.forEach(([x, y, z], i) => {
          const keep = i < Math.round(N * simClamp(p * 0.95)) ? 1 : 0.001,
            wob = S.calm ? 0 : 0.06 * Math.sin(t * 6 + i * 2.1);
          mesh.userData.put(i, x + wob, y + 0.5 * wob, z, keep);
        });
      shown(outside, out, pOut);
      shown(inside, inn, pIn);
      out.userData.done();
      inn.userData.done();
      drum.position.x = simClamp((pIn - pOut) * 2.5, -1, 1);
      door.rotation.z = -opening * 1.2;
      gate.userData.set(opening > 0.1 ? "tube open" : "tube shut");
      const diff = pIn - pOut;
      S.say(
        Math.abs(diff) < 0.02
          ? "The air is the same on both sides of the ear drum, so it sits flat. Never poke anything into an ear."
          : diff > 0
            ? "Air outside is thinner, so the drum bulges out. Swallow: the tube opens and the air evens out."
            : "Air outside is thicker, so the drum is pushed in. Swallow: the tube opens and the air evens out.",
      );
    };
    S.frame((dt, t) => {
      if (opening > 0) {
        opening = Math.max(0, opening - dt * 1.2);
        pIn += (pOut - pIn) * Math.min(1, dt * 5);
      }
      draw(t);
    });
    S.slider("Height above sea", [0, 6, 2.5, 0.1], " km", (v) => ((height = v), draw()));
    S.buttons([
      [
        "Swallow",
        () => {
          pIn = S.calm ? pOut : pIn;
          opening = S.calm ? 0 : 1;
          draw();
        },
      ],
    ]);
    pOut = Math.exp(-height / 8.4);
    pIn = 1;
    draw();
    n32Aim(S, [0, 1.2, 11.5], [0, -0.5, 0], [6, 20]);
  },
};

SIMS["n32-feel-music"] = {
  title: "Feel the beat",
  run(S) {
    const { T, scene } = S,
      steps = [5, 4, 3, 2, 1].map((k, i) =>
        simAt(
          new T.Mesh(
            new T.CylinderGeometry(k * 0.22, k * 0.22, 0.05, 32),
            simMat(T, k <= 2 ? 0x1c1c1c : 0xe3d3b0, 0.7),
          ),
          0,
          1.0 + i * 0.002,
          0,
        ),
      ),
      body = simAt(
        new T.Mesh(new T.CylinderGeometry(1.05, 1.3, 1.4, 32, 1, true), simMat(T, 0xb5763a, 0.6)),
        0,
        0.3,
        0,
      ),
      balloon = simAt(
        new T.Mesh(new T.SphereGeometry(0.9, 24, 16), simMat(T, 0xe8452a, 0.3, { transparent: true, opacity: 0.8 })),
        3.4,
        1.0,
        0,
      ),
      hand = simAt(new T.Mesh(new T.BoxGeometry(0.9, 0.18, 0.7), simMat(T, 0xc98f62, 0.6)), 0, 1.5, 0),
      floor = simAt(new T.Mesh(new T.CylinderGeometry(6, 6, 0.1, 40), simMat(T, 0x3a4a66, 0.8)), 0, -0.45, 0),
      rings = [0, 1, 2].map(() =>
        simAt(
          new T.Mesh(
            new T.RingGeometry(0.93, 1, 48).rotateX(-Math.PI / 2),
            new T.MeshBasicMaterial({ color: 0xffd166, transparent: true, side: T.DoubleSide, depthWrite: false }),
          ),
          0,
          -0.38,
          0,
        ),
      ),
      buzz = simAt(
        new T.Mesh(
          new T.TorusGeometry(0.55, 0.03, 6, 28).rotateX(Math.PI / 2),
          new T.MeshBasicMaterial({ color: 0xffd166, transparent: true }),
        ),
        0,
        1.35,
        0,
      );
    let rate = 1.5,
      handOn = true,
      time = 0;
    scene.add(floor, body, ...steps, balloon, hand, buzz, ...rings);
    life4Name(S, "drum", [-1.9, 1.4, 0], 0.55);
    const balloonName = life4Name(S, "balloon", [3.4, 2.4, 0], 0.55),
      handName = life4Name(S, "hand", [0, 2.5, 0], 0.55);
    life4Name(S, "floor", [-3.4, -0.8, 1.6], 0.55);
    const draw = () => {
      const beat = S.calm ? 0.8 : (time * rate) % 1,
        env = Math.exp(-beat * 4),
        wob = S.calm ? 0.5 : Math.sin(time * rate * 30) * env;
      steps.forEach(
        (d, i) => (d.position.y = 1.0 + 0.22 * env * (0.5 + 0.5 * wob) * (1 - ((5 - i) * 0.22) ** 2 / 1.4) + i * 0.003),
      );
      balloon.scale.setScalar(1 + 0.06 * wob);
      hand.visible = handName.visible = handOn;
      hand.position.y = 1.4 + 0.1 * env;
      buzz.visible = handOn;
      buzz.scale.setScalar(0.6 + beat * 0.8);
      buzz.material.opacity = env;
      rings.forEach((r, i) => {
        const k = S.calm ? Math.min(0.95, 0.15 + (0.45 * i) / rate) : (beat + i * 0.33) % 1;
        r.scale.setScalar(1.3 + k * 4.4);
        r.material.opacity = (1 - k) * 0.6 * (S.calm ? 1 : env + 0.15);
      });
      balloonName.visible = true;
      S.say(
        "A drum beat shakes the drum skin, the balloon and the floor. You can feel sound with your hands and feet as well as hear it.",
      );
    };
    S.frame((dt, t) => ((time = t), S.calm || draw()));
    S.slider("Beats a second", [0.5, 3, 1.5, 0.25], "", (v) => ((rate = v), draw()));
    S.toggle("Hand", true, (on) => ((handOn = on), draw()));
    n32Aim(S, [0, 4.8, 10.5], [1.2, 0.6, 0], [6, 18]);
  },
};
