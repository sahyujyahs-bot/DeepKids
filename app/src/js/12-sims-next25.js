/* 3D scenes about the Sun, the stars and how people learned about the sky (lists: app/content/3d_sims/batch08.md and 09).
   Engine and the way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, life4Name
   (12-sims-life4.js), n18View and n18Dots (12-sims-next18.js), n24Rod and n24Chips (12-sims-next24.js). Every scene is
   drawn flat, facing the child, in a space 10 wide and 5 tall. */

// a name tag just in front of the drawing
const n25Tag = (S, text, x, y, h = 0.5) => life4Name(S, text, [x, y, 0.4], h);
// a flat patch of one colour facing the child (a disc of light, a sheet of paper, a shadow)
const n25Flat = (S, geo, color, [x, y, z = 0], opacity = 1) => {
  const patch = new S.T.Mesh(
    geo,
    new S.T.MeshBasicMaterial({ color, transparent: true, opacity, depthWrite: false, side: S.T.DoubleSide }),
  );
  patch.position.set(x, y, z);
  S.scene.add(patch);
  return patch;
};
// changes the words of a name tag and keeps its letters the same size (the tag grows for long words)
const n25Words = (tag, text) => {
  tag.scale.multiplyScalar(Math.max(1, text.length / 12.5) / Math.max(1, tag.userData.text.length / 12.5));
  tag.userData.set(text);
};
// a Play button that runs a slider from its start to `end` (or jumps there for a child who asked for less motion)
const n25Play = (S, slider, end, speed) => {
  let at = null;
  S.buttons([["Play", () => (S.calm ? slider.set(end) : (at = 0))]]);
  S.frame((dt) => {
    if (at === null) return;
    at = Math.min(end, at + dt * speed);
    slider.set(at);
    if (at >= end) at = null;
  });
};
// a big number written the Indian way: 1.2 lakh, 16,600
const n25Count = (n) => (n >= 100000 ? `${+(n / 100000).toFixed(1)} lakh` : n.toLocaleString("en-IN"));

/* ---------- our Sun ---------- */
const N25_LENS_FOCUS = 10; // centimetres from this lens to the place where its rays meet
const N25_LENS_WIDE = 6; // how wide the lens is, in centimetres
SIMS["lens-sun-dot"] = {
  title: "The lens and the Sun dot",
  run(S) {
    const { T, scene } = S,
      CM = 0.24,
      PAPER = -1.9,
      LX = -1.9,
      TOP = [3.1, 0.25],
      lens = simShape(T, new T.SphereGeometry(1, 28, 16), 0x9fd8ff, [LX, 0, 0], { transparent: true, opacity: 0.75 }),
      paper = simShape(T, new T.BoxGeometry(3.3, 0.12, 1), 0x1c1c1c, [LX, PAPER - 0.06, 0]),
      sheet = n25Flat(S, new T.PlaneGeometry(2.5, 2.5), 0x1c1c1c, [TOP[0], TOP[1], 0]),
      dot = n25Flat(S, new T.CircleGeometry(1, 40), 0xfff3b0, [TOP[0], TOP[1], 0.05]),
      glow = n25Flat(S, new T.CircleGeometry(1, 24), 0xfff3b0, [LX, PAPER + 0.03, 0.55]),
      rays = Array.from({ length: 7 }, () => [n24Rod(S, 0xffd54a, 0.03), n24Rod(S, 0xffd54a, 0.03)]),
      smoke = n18Dots(S, 0xb8bcc4, 0.08, 6),
      lensTag = n25Tag(S, "Lens", 0, 0),
      heatTag = n25Tag(S, "36 mm: just warm", TOP[0], TOP[1] - 1.6);
    let high = 7,
      black = true,
      smoking = false,
      puff = 0;
    lens.scale.set((N25_LENS_WIDE * CM) / 2, 0.16, 0.5);
    scene.add(lens, paper);
    // plain sunlight beside the lens, falling straight on the paper
    [-1.4, 1.4].forEach((x) => scene.add(simRod(T, [LX + x, 2.45, 0], [LX + x, PAPER, 0], 0.02, simMat(T, 0xffd54a))));
    n25Tag(S, "Sunlight", LX - 2.3, 2.1);
    n25Tag(S, "Paper", LX - 2.1, PAPER + 0.35);
    n25Tag(S, "From above", TOP[0], TOP[1] + 1.55);
    n25Tag(S, "Never look at the Sun", 2.6, 2.4, 0.4);
    n18View(S);
    const puffs = () =>
      smoke.put(
        smoking
          ? Array.from({ length: 6 }, (_, i) => {
              const up = (i + puff) % 6;
              return [LX + 0.14 * Math.sin(i * 1.7 + up), PAPER + 0.25 + up * 0.28, 0.6, 0.6 + up * 0.15];
            })
          : [],
      );
    const draw = () => {
      const y = PAPER + high * CM,
        spot = Math.max(0.1, N25_LENS_WIDE * Math.abs(1 - high / N25_LENS_FOCUS)),
        gathered = (N25_LENS_WIDE / spot) ** 2,
        heat = (black ? 0.95 : 0.2) * gathered,
        mm = Math.round(spot * 10),
        feel = heat > 100 ? "smokes" : heat > 30 ? "very hot" : heat > 3 ? "hot" : "just warm";
      smoking = heat > 100;
      lens.position.y = y;
      lensTag.position.set(LX + 1.3, y + 0.3, 0.4);
      rays.forEach(([above, below], i) => {
        const x = ((i - 3) / 3) * (N25_LENS_WIDE / 2 - 0.25);
        above([LX + x * CM, 2.45, 0], [LX + x * CM, y, 0]);
        below([LX + x * CM, y, 0], [LX + x * (1 - high / N25_LENS_FOCUS) * CM, PAPER, 0]);
      });
      [paper, sheet].forEach((p) => p.material.color.set(black ? 0x1c1c1c : 0xf4f1e8));
      [dot, glow].forEach((d) => d.material.color.set(black ? 0xfff3b0 : 0xffb300));
      dot.scale.setScalar(Math.max(0.05, spot * CM));
      dot.material.opacity = simClamp(0.3 + gathered / 40);
      glow.scale.set(Math.max(0.04, (spot * CM) / 2), 0.06, 1);
      n25Words(heatTag, `${mm} mm: ${feel}`);
      puffs();
      S.say(
        smoking
          ? `The lens gathers its sunlight into a dot ${mm} mm wide, and the ${black ? "black" : "white"} paper smokes. Never aim a lens at skin or eyes, and never look at the Sun.`
          : `The sunlight is spread over ${mm} mm, so the paper is ${feel}. ${black ? "Slide the lens until the dot is tiny." : "White paper sends most of the light back, so it heats slowly."} A model: real times differ.`,
      );
    };
    S.slider("Lens height", [2, 16, high, 0.5], " cm", (v) => ((high = v), draw()));
    S.toggle("Black paper", black, (on) => ((black = on), draw()));
    S.frame((dt) => {
      if (S.calm || !smoking) return;
      puff = (puff + dt * 2) % 6;
      puffs();
    });
  },
};

// a walk of random steps from the middle of a ball of gas until the walker is `edge` away: each place as [across, up]
const n25Walk = (seed, step, edge) => {
  const rnd = simRandom(seed),
    way = [[0, 0]];
  let x = 0,
    y = 0;
  while (way.length <= 1200 && Math.hypot(x, y) < edge) {
    const a = rnd() * Math.PI * 2;
    x += step * Math.cos(a);
    y += step * Math.sin(a);
    way.push([x, y]);
  }
  return way;
};
const N25_GAS_STEPS = [0.8, 0.5, 0.33, 0.24, 0.18]; // how far the light gets between bumps, from thin gas to thick
SIMS["photon-coin-walk"] = {
  title: "Light's random walk out of the Sun",
  run(S) {
    const { T, scene } = S,
      C = [-1.4, 0.15],
      R = 2.2,
      rnd = simRandom(5),
      atoms = n18Dots(S, 0xa8521c, 0.04, 200),
      trail = n18Dots(S, 0xffffff, 0.05, 1202),
      light = simShape(T, new T.SphereGeometry(0.14, 20, 14), 0xffff66, [0, 0, 0.2], { emissive: 0xffe000 }),
      straight = simArrow(S, 0x7fe0ff, 0.05),
      lightTag = n25Tag(S, "Light", 0, 0),
      stepsTag = n25Tag(S, "Out in 000 steps", 3.4, 1.5),
      straightTag = n25Tag(S, "Straight: 00 steps", 3.2, -1.9),
      // where the atoms of the gas sit, the same every time
      spots = Array.from({ length: 200 }, () => {
        const a = rnd() * Math.PI * 2,
          r = R * Math.sqrt(rnd());
        return [C[0] + r * Math.cos(a), C[1] + r * Math.sin(a), 0.05];
      });
    let steps = 40,
      gas = 4,
      seed = 7;
    scene.add(light);
    n25Flat(S, new T.CircleGeometry(R, 64), 0xff8a3c, [C[0], C[1], 0], 0.4);
    n25Tag(S, "Hot gas", C[0] - 1.2, C[1] + 1.55);
    n25Tag(S, "Start", C[0], C[1] - 0.35, 0.48);
    n18View(S);
    const draw = () => {
      const step = N25_GAS_STEPS[gas - 1],
        way = n25Walk(seed, step, R),
        n = Math.min(steps, way.length - 1),
        [x, y] = way[n],
        out = Math.hypot(x, y) >= R,
        direct = Math.ceil(R / step);
      atoms.put(spots.slice(0, gas * 40));
      trail.put(way.slice(0, n + 1).map(([wx, wy]) => [C[0] + wx, C[1] + wy, 0.1]));
      light.position.set(C[0] + x, C[1] + y, 0.2);
      lightTag.position.set(C[0] + x, C[1] + y + 0.42, 0.4);
      straight.set(C[0], C[1], 0.15, R * 0.5, -R * 0.866, 0);
      n25Words(stepsTag, out ? `Out in ${n} steps` : `Steps: ${n}`);
      n25Words(straightTag, `Straight: ${direct} steps`);
      S.say(
        out
          ? `Out after ${n} steps, though the edge is only ${direct} steps away. The real Sun is far thicker: light needs about a lakh years to get out.`
          : `${n} steps taken, but the light is only ${Math.round(Math.hypot(x, y) / step)} steps from the start, because each bump sends the light a new way. Thicker gas gives shorter steps.`,
      );
    };
    const walked = S.slider("Steps", [0, 400, steps, 1], "", (v) => ((steps = v), draw()));
    S.slider("Gas thickness", [1, 5, gas, 1], "", (v) => ((gas = v), draw()));
    S.buttons([["New walk", () => ((seed += 13), draw())]]);
    n25Play(S, walked, 400, 30);
  },
};

SIMS["protons-join"] = {
  title: "Protons join in the Sun's core",
  run(S) {
    const C = [-1.3, 0.1],
      N = 14,
      rnd = simRandom(11),
      // each proton: where she is in the box (-1 to 1 each way) and which way she flies
      P = Array.from({ length: N }, () => {
        const a = rnd() * Math.PI * 2;
        return { u: rnd() * 2 - 1, v: rnd() * 2 - 1, du: Math.cos(a), dv: Math.sin(a) };
      }),
      pairs = [],
      flashes = [],
      protons = n18Dots(S, 0xff5a4f, 0.16, N),
      joined = n18Dots(S, 0xb388eb, 0.16, 12),
      lights = n18Dots(S, 0xffee58, 0.1, 6),
      walls = [0, 1, 2, 3].map(() => n24Rod(S, 0x9aa7b8, 0.04)),
      protonTag = n25Tag(S, "Proton", 0, 0, 0.5),
      pairTag = n25Tag(S, "Joined pair", 0, 0, 0.5),
      lightTag = n25Tag(S, "Light", 0, 0, 0.5),
      coreTag = n25Tag(S, "Sun's core (model)", C[0], 2.3),
      bumpTag = n25Tag(S, "Bumps: 000", 3.75, 1.2),
      joinTag = n25Tag(S, "Joins: 00", 3.75, 0.6);
    let heat = 0.6,
      squeeze = 0.3,
      tunnel = true,
      bumps = 0,
      joins = 0;
    n25Tag(S, "Really: far rarer", 3.75, -0.6, 0.48);
    n18View(S);
    const size = () => [3.3 * simMix(1, 0.5, squeeze), 1.9 * simMix(1, 0.5, squeeze)];
    const bounce = (p) => {
      if (Math.abs(p.u) > 1) (p.du = -Math.sign(p.u) * Math.abs(p.du)), (p.u = Math.sign(p.u));
      if (Math.abs(p.v) > 1) (p.dv = -Math.sign(p.v) * Math.abs(p.dv)), (p.v = Math.sign(p.v));
    };
    const step = (dt) => {
      const [w, h] = size(),
        speed = 0.5 + 2.6 * heat;
      P.forEach((p) => {
        p.u += (p.du * speed * dt) / w;
        p.v += (p.dv * speed * dt) / h;
        bounce(p);
      });
      pairs.forEach((q) => {
        q.u += (q.du * 0.4 * dt) / w;
        q.v += (q.dv * 0.4 * dt) / h;
        bounce(q);
      });
      flashes.forEach((f) => (f.age += dt));
      for (let i = 0; i < N; i++)
        for (let j = i + 1; j < N; j++) {
          const a = P[i],
            b = P[j],
            dx = (a.u - b.u) * w,
            dy = (a.v - b.v) * h,
            d = Math.hypot(dx, dy);
          if (d > 0.42 || !d || dx * (a.du - b.du) + dy * (a.dv - b.dv) >= 0) continue;
          bumps++;
          if (tunnel && rnd() < 0.004 + 0.06 * heat * heat) {
            // a rare join: the pair drifts on, a flash of light flies off, and two fresh protons come in at the walls
            joins++;
            pairs.push({ u: (a.u + b.u) / 2, v: (a.v + b.v) / 2, du: a.du, dv: a.dv });
            if (pairs.length > 6) pairs.shift();
            flashes.push({ u: (a.u + b.u) / 2, v: (a.v + b.v) / 2, a: rnd() * Math.PI * 2, age: 0 });
            if (flashes.length > 6) flashes.shift();
            [a, b].forEach((p) => ((p.u = rnd() < 0.5 ? -1 : 1), (p.v = rnd() * 2 - 1)));
          } else {
            // the push between two protons sends them apart again
            a.du = dx / d;
            a.dv = dy / d;
            b.du = -dx / d;
            b.dv = -dy / d;
          }
        }
    };
    const draw = () => {
      const [w, h] = size(),
        at = (p) => [C[0] + p.u * w, C[1] + p.v * h],
        lit = flashes
          .filter((f) => f.age < 1.2)
          .map((f) => {
            const [x, y] = at(f);
            return [x + Math.cos(f.a) * 3 * f.age, y + Math.sin(f.a) * 3 * f.age, 0.2];
          });
      protons.mat.color.setHSL(0.01 + 0.11 * heat, 1, 0.45 + 0.2 * heat);
      protons.put(P.map((p) => [...at(p), 0]));
      joined.put(
        pairs.flatMap((q) => {
          const [x, y] = at(q);
          return [
            [x - 0.13, y, 0],
            [x + 0.13, y, 0],
          ];
        }),
      );
      lights.put(lit);
      [
        [-w, -h, w, -h],
        [w, -h, w, h],
        [w, h, -w, h],
        [-w, h, -w, -h],
      ].forEach(([x1, y1, x2, y2], i) => walls[i]([C[0] + x1, C[1] + y1, 0], [C[0] + x2, C[1] + y2, 0]));
      coreTag.position.y = C[1] + h + 0.35;
      protonTag.position.set(at(P[0])[0], at(P[0])[1] + 0.4, 0.4);
      pairTag.visible = pairs.length > 0;
      if (pairs.length) pairTag.position.set(at(pairs.at(-1))[0], at(pairs.at(-1))[1] - 0.4, 0.4);
      lightTag.visible = lit.length > 0;
      if (lit.length) lightTag.position.set(lit.at(-1)[0], lit.at(-1)[1] + 0.35, 0.4);
      n25Words(bumpTag, `Bumps: ${bumps}`);
      n25Words(joinTag, `Joins: ${joins}`);
      S.say(
        tunnel
          ? `Protons push each other away, so joining is rare: ${joins} joins in ${bumps} bumps. More heat and more squeeze give more joins. This is one of several steps to helium.`
          : "Without the rare chance called tunnelling, the push between protons always wins. No protons join, and the Sun could not shine.",
      );
    };
    for (let i = 0; i < 240; i++) step(1 / 30);
    S.slider("Heat", [0, 1, heat, 0.05], "", (v) => ((heat = v), draw()));
    S.slider("Squeeze", [0, 1, squeeze, 0.05], "", (v) => ((squeeze = v), draw()));
    S.toggle("Tunnelling", tunnel, (on) => ((tunnel = on), draw()));
    S.buttons([
      [
        "Skip ahead",
        () => {
          for (let i = 0; i < 60; i++) step(1 / 30);
          draw();
        },
      ],
    ]);
    S.frame((dt) => {
      if (S.calm) return;
      step(dt);
      draw();
    });
  },
};

// how long after a flare, in words
const n25After = (mins) =>
  mins < 60
    ? `${mins} minutes`
    : mins < 2880
      ? `${Math.floor(mins / 60)} h ${mins % 60} min`
      : `${Math.floor(mins / 1440)} days ${Math.floor(mins / 60) % 24} h`;
const N25_FLARE_LIGHT = 8; // minutes for the flare's light to reach the Earth
const N25_FLARE_BITS = 40; // minutes for the fastest charged particles in this model (really minutes to hours)
SIMS["sun-storm-race"] = {
  title: "A Sun storm arrives in three parts",
  run(S) {
    const { T, scene } = S,
      X0 = -3.2,
      X1 = 4.2,
      MID = 0.3,
      light = simShape(T, new T.SphereGeometry(0.13, 16, 12), 0xffee58, [0, 0, 0.1], { emissive: 0xffd000 }),
      bits = n18Dots(S, 0xff7ab8, 0.07, 3),
      cloud = simShape(T, new T.SphereGeometry(1, 24, 16), 0xff9a3c, [0, 0, 0], { transparent: true, opacity: 0.6 }),
      aurora = new T.Mesh(new T.TorusGeometry(0.36, 0.05, 10, 32), new T.MeshBasicMaterial({ color: 0x6dffa8 })),
      lightTag = n25Tag(S, "Light, X-rays", 0, 0, 0.5),
      bitsTag = n25Tag(S, "Fast bits", 0, 0, 0.5),
      cloudTag = n25Tag(S, "Gas cloud: 20 h", 0, 0, 0.5),
      timeTag = n25Tag(S, "After 5 minutes", -1.2, 2.3, 0.55),
      notes = ["Radio fades", "Satellites hit", "Aurora glows"].map((t, i) => n25Tag(S, t, 3.7, 2.3 - i * 0.45, 0.48));
    let mins = 5,
      hours = 0,
      trip = 20;
    aurora.position.set(X1, MID, 0.1);
    scene.add(
      light,
      cloud,
      aurora,
      simShape(T, new T.SphereGeometry(0.24, 24, 16), 0x3b8fd6, [X1, MID, 0]),
      simShape(T, new T.BoxGeometry(0.16, 0.16, 0.16), 0xd9dde5, [3.2, -1.1, 0]),
    );
    n25Flat(S, new T.CircleGeometry(1.5, 48), 0xffb347, [-4.8, MID, 0]);
    n25Tag(S, "Sun", -4.25, MID);
    n25Tag(S, "Earth", X1, MID - 0.6, 0.5);
    n25Tag(S, "Aditya-L1", 3.2, -1.5, 0.48);
    n25Tag(S, "Not to scale", -2.6, -1.9, 0.48);
    n18View(S);
    // where a thing is when it has gone the share k of the way, on its own lane
    const place = (lane, k) => [simMix(X0, X1, k), simMix(lane, MID + (lane - MID) * 0.2, k)];
    const draw = () => {
      const t = mins + hours * 60,
        kl = simClamp(t / N25_FLARE_LIGHT),
        kb = simClamp(t / N25_FLARE_BITS),
        kc = simClamp(t / (trip * 60)),
        [lx, ly] = place(1.2, kl),
        [bx, by] = place(MID, kb),
        [cx, cy] = place(-0.6, kc);
      light.position.set(lx, ly, 0.1);
      light.visible = lightTag.visible = kl < 1;
      lightTag.position.set(lx, ly + 0.38, 0.4);
      bits.put(kb < 1 ? [0, 1, 2].map((i) => [bx - i * 0.2, by + (i - 1) * 0.1, 0.1]) : []);
      bitsTag.visible = kb < 1;
      bitsTag.position.set(bx, by + 0.4, 0.4);
      cloud.position.set(cx, cy, 0);
      cloud.scale.set(0.3 + 0.35 * kc, 0.2 + 0.3 * kc, 0.3);
      cloudTag.position.set(Math.min(cx, 3.4), cy - 0.6 - 0.3 * kc, 0.4);
      n25Words(cloudTag, `Gas cloud: ${trip} h`);
      aurora.visible = kc >= 1;
      [kl, kb, kc].forEach((k, i) => (notes[i].visible = k >= 1));
      n25Words(timeTag, `After ${n25After(t)}`);
      S.say(
        kc >= 1
          ? "Last comes the gas cloud. It shakes the Earth's magnetic field: aurora glow near the poles, and power lines can be disturbed."
          : kb >= 1
            ? `The fast charged bits are here and can harm satellites. The gas cloud is slower: this one needs ${trip} hours, and Aditya-L1 will measure it before it reaches us.`
            : kl >= 1
              ? "The flare's light and X-rays are here after 8 minutes, and can cut some radio signals. The fast bits and the gas cloud are still on the way."
              : "A flare on the Sun. Its light and X-rays race ahead and need 8 minutes; the fast bits and the gas cloud follow more slowly.",
      );
    };
    S.slider("Minutes", [0, 60, mins, 1], "", (v) => ((mins = v), draw()));
    const clock = S.slider("Hours", [0, 96, hours, 1], "", (v) => ((hours = v), draw()));
    S.slider("Cloud's trip", [15, 96, trip, 1], " h", (v) => ((trip = v), draw()));
    n25Play(S, clock, 96, 8);
  },
};

/* ---------- stars and galaxies ---------- */
SIMS["spreading-torch-cards"] = {
  title: "The spreading torch",
  run(S) {
    const { T, scene } = S,
      TX = -4.5,
      TY = 0.9,
      CM = 0.035,
      F = [3.2, 0.6],
      cone = new T.Mesh(
        new T.BufferGeometry().setAttribute("position", new T.Float32BufferAttribute(new Float32Array(9), 3)),
        new T.MeshBasicMaterial({ color: 0xffe27a, transparent: true, opacity: 0.45, side: T.DoubleSide }),
      ),
      wall = n24Rod(S, 0xd9dde5, 0.06),
      floor = n24Rod(S, 0x8a93a3, 0.025),
      torch = simShape(T, new T.BoxGeometry(0.5, 0.26, 0.26), 0x4a5568, [TX - 0.25, TY, 0]),
      patch = n25Flat(S, new T.CircleGeometry(0.5, 48), 0xffe27a, [F[0], F[1], 0.05]),
      wallTag = n25Tag(S, "Wall", 0, 0),
      farTag = n25Tag(S, "100 cm", 0, 0),
      spreadTag = n25Tag(S, "Spread: 4 squares", F[0], F[1] - 1.85, 0.5),
      brightTag = n25Tag(S, "Brightness: 25%", F[0], F[1] - 2.3, 0.5);
    let far = 100,
      small = false;
    cone.frustumCulled = false;
    scene.add(cone, torch);
    n25Flat(S, new T.PlaneGeometry(3, 3), 0x27304a, [F[0], F[1], 0]);
    // the squares on the wall: one square is the patch of light at 50 cm
    [-1.5, -0.5, 0.5, 1.5].forEach((d) =>
      scene.add(
        simRod(T, [F[0] + d, F[1] - 1.5, 0.02], [F[0] + d, F[1] + 1.5, 0.02], 0.012, simMat(T, 0x8a93a3)),
        simRod(T, [F[0] - 1.5, F[1] + d, 0.02], [F[0] + 1.5, F[1] + d, 0.02], 0.012, simMat(T, 0x8a93a3)),
      ),
    );
    const torchTag = n25Tag(S, "Small torch", TX + 0.3, TY - 0.5);
    n25Tag(S, "Light", TX + 1.3, TY + 0.75, 0.5);
    n25Tag(S, "Wall, from front", F[0], F[1] + 1.8, 0.5);
    n18View(S);
    const draw = () => {
      const x = TX + far * CM,
        half = far * CM * 0.19,
        squares = (far / 50) ** 2,
        bright = (small ? 25 : 100) / squares,
        pos = cone.geometry.attributes.position;
      pos.setXYZ(0, TX, TY, 0);
      pos.setXYZ(1, x, TY + half, 0);
      pos.setXYZ(2, x, TY - half, 0);
      pos.needsUpdate = true;
      cone.material.opacity = small ? 0.22 : 0.45;
      torch.scale.setScalar(small ? 0.6 : 1);
      n25Words(torchTag, small ? "Small torch" : "Torch");
      wall([x, TY - 1.15, 0], [x, TY + 1.15, 0]);
      floor([TX, TY - 1.15, 0], [x, TY - 1.15, 0]);
      wallTag.position.set(x, TY + 1.45, 0.4);
      farTag.position.set((TX + x) / 2 + 0.3, TY - 1.5, 0.4);
      n25Words(farTag, `${far} cm`);
      patch.scale.setScalar(far / 50);
      patch.material.opacity = 0.15 + 0.85 * Math.pow(bright / 100, 0.6);
      n25Words(spreadTag, `Spread: ${+squares.toFixed(1)} square${squares === 1 ? "" : "s"}`);
      n25Words(brightTag, `Brightness: ${+bright.toFixed(bright < 10 ? 1 : 0)}%`);
      S.say(
        small && far === 50
          ? "The small torch at 50 cm lights the wall just as brightly as the big torch at 100 cm. So brightness alone cannot tell you how far away a star is."
          : `At ${far} cm the light is spread over ${+squares.toFixed(1)} square${squares === 1 ? "" : "s"}, so each square gets less. Twice as far means four times the squares: a quarter as bright.`,
      );
    };
    S.slider("Distance", [50, 150, far, 10], " cm", (v) => ((far = v), draw()));
    S.toggle("Small torch", small, (on) => ((small = on), draw()));
  },
};

// 16 real stars: name, the name in the Indian sky (if used in the lesson), surface temperature in °C, true brightness in
// Suns, width in Suns, and group (0 main band, 1 giants, 2 white dwarfs). Temperatures and brightness as in the Star Lineup
// experiment of sci.sky.stars-and-galaxies.L5; widths rounded from published measurements
const N25_STARS = [
  ["Sirius B", "", 24900, 0.025, 0.008, 2],
  ["Rigel", "", 11800, 120000, 79, 1],
  ["Sirius A", "", 9700, 25, 1.7, 0],
  ["Vega", "", 9300, 47, 2.4, 0],
  ["Altair", "", 7300, 11, 1.8, 0],
  ["Procyon B", "", 7500, 0.0005, 0.012, 2],
  ["Canopus", "Agastya", 7100, 16600, 71, 1],
  ["Procyon A", "", 6300, 7, 2, 0],
  ["The Sun", "", 5500, 1, 1, 0],
  ["Alpha Centauri A", "", 5500, 1.5, 1.2, 0],
  ["Epsilon Eridani", "", 4800, 0.33, 0.74, 0],
  ["Arcturus", "Swati", 4000, 170, 25, 1],
  ["Aldebaran", "Rohini", 3600, 440, 45, 1],
  ["Betelgeuse", "Ardra", 3500, 100000, 760, 1],
  ["Barnard's Star", "", 3100, 0.0035, 0.19, 0],
  ["Proxima Centauri", "", 2600, 0.0017, 0.15, 0],
];
// the colour a star of this surface temperature shows
const n25StarColour = (temp) =>
  temp >= 10000 ? 0x9fc4ff : temp >= 7000 ? 0xe4ecff : temp >= 5000 ? 0xfff2b0 : temp >= 3800 ? 0xffb35c : 0xff6a3c;
SIMS["star-lineup-chart"] = {
  title: "The star line-up",
  run(S) {
    const { T, scene } = S,
      X0 = -4.7,
      Y0 = -1.9,
      W = 5.7,
      H = 4.0,
      BX = 3.2,
      // where a star goes on the chart: hot on the left, bright at the top
      spot = ([, , temp, bright]) => [
        X0 + 0.25 + ((W - 0.5) * (Math.log10(30000) - Math.log10(temp))) / (Math.log10(30000) - Math.log10(2300)),
        Y0 + 0.2 + ((H - 0.4) * (Math.log10(bright) + 3.6)) / 9,
      ],
      ring = new T.Mesh(new T.TorusGeometry(0.2, 0.03, 8, 28), new T.MeshBasicMaterial({ color: 0xffffff })),
      big = n25Flat(S, new T.CircleGeometry(1, 64), 0xffffff, [BX, 0.95, 0]),
      little = n25Flat(S, new T.CircleGeometry(1, 48), 0xffffff, [BX, 0, 0.05]),
      band = n25Flat(S, new T.PlaneGeometry(3.9, 0.7), 0x7fe0ff, [X0 + 3.85, Y0 + 1.4, 0.01], 0.22),
      nameTag = n25Tag(S, "Proxima Centauri", 0, 0, 0.5),
      bigTag = n25Tag(S, "Alpha Centauri A", BX, 2.3, 0.5),
      littleTag = n25Tag(S, "Alpha Centauri A", BX, 0, 0.5),
      wideTag = n25Tag(S, "760 Suns wide", BX, 0.95, 0.5),
      groupTags = [
        n25Tag(S, "Main band", X0 + 4.75, Y0 + 1.8, 0.48),
        n25Tag(S, "Giants", X0 + 3.1, Y0 + 3.8, 0.48),
        n25Tag(S, "White dwarfs", X0 + 1.7, Y0 + 0.6, 0.48),
      ];
    let chosen = 13,
      groups = true;
    band.rotation.z = -0.56;
    scene.add(ring);
    n25Flat(S, new T.PlaneGeometry(W, H), 0x141a33, [X0 + W / 2, Y0 + H / 2, -0.05]);
    N25_STARS.forEach((star) =>
      n25Flat(S, new T.CircleGeometry(0.11, 20), n25StarColour(star[2]), [...spot(star), 0.03]),
    );
    n25Tag(S, "Hot", X0 + 0.45, Y0 - 0.3, 0.48);
    n25Tag(S, "Cool", X0 + W - 0.5, Y0 - 0.3, 0.48);
    n25Tag(S, "Bright", X0 + 0.65, Y0 + H - 0.25, 0.48);
    n25Tag(S, "Dim", X0 + 0.45, Y0 + 0.25, 0.48);
    n18View(S);
    const draw = () => {
      const star = N25_STARS[chosen],
        [name, indian, temp, bright, wide, group] = star,
        [x, y] = spot(star),
        sunBig = wide < 1,
        small = Math.max(0.03, sunBig ? wide : 1 / wide),
        light =
          bright >= 1
            ? `as bright as ${n25Count(bright)} Suns`
            : `1/${n25Count(Math.round(1 / bright))} as bright as the Sun`;
      ring.position.set(x, y, 0.05);
      nameTag.position.set(simClamp(x, X0 + 1, X0 + W - 1), y + (y > Y0 + H - 0.6 ? -0.4 : 0.4), 0.4);
      n25Words(nameTag, name);
      big.material.color.set(sunBig ? 0xfff2b0 : n25StarColour(temp));
      little.material.color.set(sunBig ? n25StarColour(temp) : 0xfff2b0);
      little.scale.setScalar(small);
      little.position.y = -0.25 - small;
      little.visible = littleTag.visible = wide !== 1;
      n25Words(bigTag, sunBig ? "The Sun" : name);
      n25Words(littleTag, sunBig ? name : "The Sun");
      littleTag.position.y = -0.6 - 2 * small;
      n25Words(
        wideTag,
        wide === 1
          ? "Our own star"
          : wide > 1
            ? `${wide} Suns wide`
            : wide >= 0.1
              ? `${wide} Sun wide`
              : `1/${Math.round(1 / wide)} Sun wide`,
      );
      band.visible = groups;
      groupTags.forEach((tag) => (tag.visible = groups));
      S.say(
        `${name}${indian ? ` (${indian})` : ""}: ${n25Count(temp)} °C, ${light}. ` +
          [
            "On the main band, where most stars sit: the hotter a star there, the brighter.",
            temp > 6000
              ? "Far brighter than band stars of this colour, so the star must be huge: a giant."
              : "Cool, yet very bright, so the star must be huge: a giant.",
            "Hot, yet very dim, so the star must be tiny: a white dwarf, about as wide as the Earth.",
          ][group],
      );
    };
    S.slider("Star", [1, 16, chosen + 1, 1], "", (v) => ((chosen = v - 1), draw()));
    S.toggle("Groups", groups, (on) => ((groups = on), draw()));
  },
};

// the seven bright stars of Orion: name, where in the sky (hours east, degrees north), how far in light-years (rough),
// colour and size in the picture. The three belt stars are Alnitak, Alnilam and Mintaka
const N25_ORION = [
  ["Betelgeuse", 5.919, 7.41, 550, 0xff8a4a, 0.17],
  ["Bellatrix", 5.419, 6.35, 250, 0xbcd4ff, 0.12],
  ["Alnitak", 5.679, -1.94, 1260, 0xbcd4ff, 0.12],
  ["Alnilam", 5.604, -1.2, 1300, 0xbcd4ff, 0.12],
  ["Mintaka", 5.533, -0.3, 1200, 0xbcd4ff, 0.11],
  ["Saiph", 5.796, -9.67, 650, 0xbcd4ff, 0.12],
  ["Rigel", 5.242, -8.2, 860, 0xcfe0ff, 0.17],
];
const N25_ORION_LINES = [
  [0, 1],
  [0, 2],
  [1, 4],
  [2, 3],
  [3, 4],
  [2, 5],
  [4, 6],
  [5, 6],
];
SIMS["orion-side-view"] = {
  title: "Orion from the side",
  run(S) {
    const { T, scene } = S,
      DEEP = 0.0055, // one light-year of depth in the picture: 4 times shorter than across, so that the stars fit
      stars = N25_ORION.map(([, , , , color, r]) => n25Flat(S, new T.CircleGeometry(r, 24), color, [0, 0, 0.1])),
      lines = N25_ORION_LINES.map(() => n24Rod(S, 0x8a93a3, 0.018)),
      tags = [
        n25Tag(S, "Betelgeuse", 0, 0, 0.48),
        n25Tag(S, "Bellatrix", 0, 0, 0.48),
        null,
        n25Tag(S, "Belt", 0, 0, 0.48),
        null,
        n25Tag(S, "Saiph", 0, 0, 0.48),
        n25Tag(S, "Rigel", 0, 0, 0.48),
      ],
      earth = simShape(T, new T.SphereGeometry(0.13, 20, 14), 0x3b8fd6, [0, 0.2, 0]),
      earthTag = n25Tag(S, "Earth", 0, 0, 0.48),
      ruler = [500, 1000].map((ly) => [ly, n25Tag(S, `${n25Count(ly)} light-years`, 0, 0.75, 0.4)]),
      sight = n24Rod(S, 0x3b8fd6, 0.012);
    let turn = 0,
      joined = true;
    scene.add(earth);
    n18View(S);
    const draw = () => {
      const a = (turn * Math.PI) / 180,
        deep = (ly) => (ly - 800) * DEEP * Math.sin(a),
        at = N25_ORION.map(([, east, north, ly]) => [
          -(east - 5.58) * 15 * Math.cos((north * Math.PI) / 180) * 0.3 * Math.cos(a) + deep(ly),
          north * 0.25 + 0.25,
        ]);
      stars.forEach((star, i) => star.position.set(at[i][0], at[i][1], 0.1));
      tags.forEach((tag, i) =>
        tag?.position.set(
          at[i][0] + ([-0.7, 0.7][i] ?? 0) * (at[0][0] < at[1][0] ? 1 : -1),
          at[i][1] + (at[i][1] > 0.5 ? 0.38 : -0.38),
          0.4,
        ),
      );
      lines.forEach((lay, i) => {
        const [p, q] = N25_ORION_LINES[i];
        lay(joined ? [...at[p], 0] : [0, 9, 0], joined ? [...at[q], 0] : [0, 9.1, 0]);
      });
      earth.visible = earthTag.visible = turn >= 20;
      earth.position.x = deep(0);
      earthTag.position.set(deep(0), -0.2, 0.4);
      sight(turn >= 60 ? [deep(0), 0.25, 0] : [0, 9, 0], turn >= 60 ? [deep(1300), 0.25, 0] : [0, 9.1, 0]);
      ruler.forEach(([ly, tag]) => {
        tag.visible = turn >= 60;
        tag.position.x = deep(ly);
      });
      S.say(
        turn < 20
          ? "From the Earth these seven stars make one picture: a deer, Mriga, in India; a hunter to the Greeks. Slide to walk round to the side."
          : turn < 60
            ? "As you walk round, the near stars slide one way and the far stars the other. The picture pulls apart."
            : "From the side the picture is gone: Bellatrix is about 250 light-years from us, the belt about 1,200. Depth is drawn 4 times shorter to fit.",
      );
    };
    S.slider("Walk round", [0, 90, turn, 5], "°", (v) => ((turn = v), draw()));
    S.toggle("Lines", joined, (on) => ((joined = on), draw()));
  },
};

/* ---------- how people learned about the sky ---------- */
SIMS["kepler-equal-areas"] = {
  title: "Kepler's ellipse: equal slices",
  run(S) {
    const { T, scene } = S,
      CX = -1.1,
      CY = 0.15,
      A = 2.3,
      SEG = 10,
      // a mesh of flat triangles that is drawn again when the path changes
      fan = (count, color, opacity) => {
        const mesh = new T.Mesh(
          new T.BufferGeometry().setAttribute(
            "position",
            new T.Float32BufferAttribute(new Float32Array(count * SEG * 9), 3),
          ),
          new T.MeshBasicMaterial({ color, transparent: true, opacity, depthWrite: false, side: T.DoubleSide }),
        );
        mesh.frustumCulled = false;
        scene.add(mesh);
        return mesh;
      },
      even = fan(6, 0x4fb0c6, 0.55),
      odd = fan(6, 0xb388eb, 0.55),
      now = fan(1, 0xffffff, 0.75),
      sun = simShape(T, new T.SphereGeometry(0.22, 24, 16), 0xffc93c, [0, CY, 0.2], { emissive: 0xffa000 }),
      planet = simShape(T, new T.SphereGeometry(0.14, 20, 14), 0x3b8fd6, [0, 0, 0.2]),
      sunTag = n25Tag(S, "Sun", 0, CY - 0.5, 0.5),
      planetTag = n25Tag(S, "Planet", 0, 0, 0.5),
      fastTag = n25Tag(S, "Fast here", CX + A + 0.75, CY + 0.9, 0.48),
      slowTag = n25Tag(S, "Slow here", CX - A + 0.1, CY + 1.75, 0.48);
    let month = 1.5,
      stretch = 0.5,
      shape = null;
    scene.add(sun, planet);
    now.position.z = 0.02;
    n25Tag(S, "1 slice = 1 month", 3.5, 2.2, 0.48);
    n25Tag(S, "Same area each", 3.5, 1.75, 0.48);
    n18View(S);
    // where the planet is, `t` months after passing closest to the Sun (Kepler's equation, solved by trying again)
    const at = (t) => {
      const M = (Math.PI * 2 * t) / 12;
      let E = M;
      for (let i = 0; i < 8; i++) E -= (E - stretch * Math.sin(E) - M) / (1 - stretch * Math.cos(E));
      return [CX + A * Math.cos(E), CY + A * Math.sqrt(1 - stretch * stretch) * Math.sin(E)];
    };
    const fill = (mesh, slices) => {
      const pos = mesh.geometry.attributes.position;
      let n = 0;
      slices.forEach((k) => {
        for (let s = 0; s < SEG; s++) {
          pos.setXYZ(n++, CX + A * stretch, CY, 0);
          pos.setXYZ(n++, ...at(k + s / SEG), 0);
          pos.setXYZ(n++, ...at(k + (s + 1) / SEG), 0);
        }
      });
      pos.needsUpdate = true;
    };
    const draw = () => {
      const [x, y] = at(month);
      if (shape !== stretch) {
        shape = stretch;
        fill(even, [0, 2, 4, 6, 8, 10]);
        fill(odd, [1, 3, 5, 7, 9, 11]);
      }
      fill(now, [Math.min(11, Math.floor(month))]);
      sun.position.x = CX + A * stretch;
      sunTag.position.x = CX + A * stretch;
      planet.position.set(x, y, 0.2);
      planetTag.position.set(x, y + 0.4, 0.4);
      fastTag.visible = slowTag.visible = stretch > 0.12;
      S.say(
        stretch > 0.12
          ? "Each coloured slice is one month, and all have the same area. Near the Sun a slice is short and wide, so the planet moves fast there; far away, slowly."
          : "Almost a circle, like the real paths of the Earth and Mars: only the off-centre Sun shows it. Kepler found the ellipse in Tycho Brahe's careful readings of Mars.",
      );
    };
    const months = S.slider("Month", [0, 12, month, 0.1], "", (v) => ((month = v), draw()));
    const stretched = S.slider("Stretch", [0, 0.7, stretch, 0.01], "", (v) => ((stretch = v), draw()));
    n24Chips(S, ["Earth", "Mars", "Stretched"], 2, (i) => stretched.set([0.02, 0.09, 0.5][i]));
    n25Play(S, months, 12, 2);
  },
};

// places north of Bengaluru, by how many kilometres north they lie (their latitude, less Bengaluru's 13°, times 111 km)
const N25_NORTH = [
  [490, "Hyderabad"],
  [900, "Nagpur"],
  [1140, "Bhopal"],
  [1730, "Delhi"],
  [2340, "Srinagar"],
];
SIMS["two-city-shadows"] = {
  title: "Two sticks measure the Earth",
  run(S) {
    const { T, scene } = S,
      C = [-3.7, -0.9],
      R = 3.2,
      L = 0.75,
      round = n25Flat(S, new T.CircleGeometry(R, 96), 0x2f7d6b, [C[0], C[1], 0]),
      flat = n25Flat(S, new T.PlaneGeometry(1.2, 4.6), 0x2f7d6b, [C[0] + R - 0.6, 0.1, 0]),
      stick = n24Rod(S, 0xf4f1e8, 0.045),
      shadow = n24Rod(S, 0x10131c, 0.05),
      ray = n24Rod(S, 0xffd54a, 0.022),
      spokes = [n24Rod(S, 0xffffff, 0.015), n24Rod(S, 0xffffff, 0.015)],
      cityTag = n25Tag(S, "A far city", 0, 0, 0.5),
      shadowTag = n25Tag(S, "Shadow", 0, 0, 0.48),
      angleTags = [n25Tag(S, "9°", 0, 0, 0.48), n25Tag(S, "9°", 0, 0, 0.48)],
      middleTag = n25Tag(S, "Earth's middle", C[0] + 1.0, C[1] - 0.4, 0.48),
      farTag = n25Tag(S, "1,000 km north", 2.9, 2.3, 0.5);
    let km = 1730,
      curved = true;
    scene.add(simRod(T, [C[0] + R, C[1], 0.1], [C[0] + R + L, C[1], 0.1], 0.045, simMat(T, 0xf4f1e8)));
    // the Sun is so far away that its rays arrive side by side
    [-1.9, -0.9, -0.2, 0.5, 1.2].forEach((y) =>
      scene.add(simRod(T, [4.9, y, 0.05], [C[0] + R + 0.05, y, 0.05], 0.022, simMat(T, 0xffd54a))),
    );
    n25Tag(S, "Sun's rays", 3.7, 1.6, 0.5);
    n25Tag(S, "Bengaluru", C[0] + R + 0.75, C[1] - 0.4, 0.5);
    n25Tag(S, "No shadow", C[0] + R + 2.6, C[1] - 0.4, 0.48);
    n25Tag(S, "Sticks drawn huge", 2.9, -2.2, 0.48);
    n18View(S);
    const draw = () => {
      const deg = km / 111.2,
        a = curved ? (deg * Math.PI) / 180 : 0,
        // the foot of the far stick, and the way the stick points
        foot = curved ? [C[0] + R * Math.cos(a), C[1] + R * Math.sin(a)] : [C[0] + R, C[1] + (R * deg * Math.PI) / 180],
        tip = [foot[0] + L * Math.cos(a), foot[1] + L * Math.sin(a)],
        end = [foot[0] - L * Math.tan(a) * Math.sin(a), foot[1] + L * Math.tan(a) * Math.cos(a)],
        town = N25_NORTH.find(([north]) => Math.abs(north - km) <= 60),
        share = Math.round(360 / deg);
      round.visible = curved;
      flat.visible = !curved;
      stick([...foot, 0.1], [...tip, 0.1]);
      shadow(curved ? [...foot, 0.12] : [0, 9, 0], curved ? [...end, 0.12] : [0, 9.1, 0]);
      ray([4.9, tip[1], 0.05], [...(curved ? end : foot), 0.05]);
      spokes[0](curved ? [C[0], C[1], 0.05] : [0, 9, 0], curved ? [C[0] + R, C[1], 0.05] : [0, 9.1, 0]);
      spokes[1](curved ? [C[0], C[1], 0.05] : [0, 9, 0], curved ? [...foot, 0.05] : [0, 9.1, 0]);
      n25Words(cityTag, town ? town[1] : "A far city");
      cityTag.position.set(foot[0] - 0.75, foot[1] + 0.35, 0.4);
      shadowTag.visible = middleTag.visible = curved;
      shadowTag.position.set(end[0] + 0.35, end[1] + 0.5, 0.4);
      angleTags.forEach((tag) => ((tag.visible = curved), n25Words(tag, `${+deg.toFixed(1)}°`)));
      angleTags[0].position.set(C[0] + 1.2 * Math.cos(a / 2), C[1] + 1.2 * Math.sin(a / 2), 0.4);
      angleTags[1].position.set(tip[0] + 0.75, tip[1] + 0.3, 0.4);
      n25Words(farTag, `${n25Count(km)} km north`);
      S.say(
        curved
          ? `Bengaluru: no shadow at noon. But ${n25Count(km)} km north the stick leans ${+deg.toFixed(1)}° from the rays: 1/${share} of a circle. So the Earth is about ${share} × ${n25Count(km)} km round: near 40,000 km.`
          : "On a flat Earth under a far Sun, both sticks would have no shadow. The shadows differ, so the ground must curve. Eratosthenes measured the Earth this way in Egypt.",
      );
    };
    S.slider("City north by", [400, 2400, km, 10], " km", (v) => ((km = v), draw()));
    S.toggle("Round Earth", curved, (on) => ((curved = on), draw()));
  },
};

SIMS["aryabhata-boat"] = {
  title: "Aryabhata's boat: who is moving?",
  run(S) {
    const { T, scene } = S,
      E = [-2.8, 0.45],
      RING = 1.65,
      RIVER = 2.65,
      turning = new T.Group(),
      sky = new T.Group(),
      boat = new T.Group(),
      trees = [0, 1, 2, 3, 4].map(() => new T.Group()),
      youTag = n25Tag(S, "You", 0, 0, 0.48),
      starTag = n25Tag(S, "A star", 0, 0, 0.48),
      boatTag = n25Tag(S, "Boat", 0, 0, 0.48),
      skyTag = n25Tag(S, "Earth turns east", E[0], -1.75, 0.48),
      riverTag = n25Tag(S, "Trees slide back", RIVER, -1.75, 0.48);
    let time = 0.35,
      riding = false;
    // the Earth seen from above the north pole, with a patch of land and the place where you stand
    turning.add(
      simShape(T, new T.CylinderGeometry(0.75, 0.75, 0.1, 48).rotateX(Math.PI / 2), 0x3b8fd6, [0, 0, 0]),
      simShape(T, new T.SphereGeometry(0.22, 16, 12), 0x4caf50, [0.1, 0.4, 0.05]),
      simShape(T, new T.SphereGeometry(0.1, 16, 12), 0xff5a4f, [0, 0.75, 0.1]),
    );
    turning.position.set(E[0], E[1], 0);
    for (let i = 0; i < 8; i++) {
      const a = (i * Math.PI) / 4 + 1.75;
      sky.add(
        simShape(T, new T.SphereGeometry(i ? 0.09 : 0.14, 12, 8), i ? 0xffffff : 0xffb35c, [
          RING * Math.cos(a),
          RING * Math.sin(a),
          0,
        ]),
      );
    }
    sky.position.set(E[0], E[1], 0);
    boat.add(
      simShape(T, new T.BoxGeometry(0.9, 0.2, 0.3), 0x8a5a2b, [0, 0, 0]),
      simShape(T, new T.CapsuleGeometry(0.09, 0.2, 4, 10), 0xff5a4f, [0, 0.3, 0]),
    );
    trees.forEach((tree) =>
      tree.add(
        simShape(T, new T.CylinderGeometry(0.05, 0.05, 0.4, 8), 0x6b4a2f, [0, 0.2, 0]),
        simShape(T, new T.ConeGeometry(0.3, 0.75, 14), 0x2f8f4f, [0, 0.75, 0]),
      ),
    );
    scene.add(turning, sky, boat, ...trees);
    n25Flat(S, new T.PlaneGeometry(4.5, 1.1), 0x2b6cb0, [RIVER, -0.65, -0.05]);
    n25Flat(S, new T.PlaneGeometry(4.5, 0.35), 0x3f7d3a, [RIVER, 0.08, -0.05]);
    n25Tag(S, "Earth", E[0], E[1] - 0.25, 0.48);
    n25Tag(S, "Trees", RIVER, 1.75, 0.48);
    n25Tag(S, "Aryabhata, 499 CE", RIVER, 2.3, 0.5);
    n18View(S);
    const draw = () => {
      const spin = (time * Math.PI) / 2,
        you = Math.PI / 2 + (riding ? 0 : spin),
        star = 1.75 - (riding ? spin : 0),
        bx = riding ? RIVER : 1.1 + 3 * time;
      turning.rotation.z = riding ? 0 : spin;
      sky.rotation.z = riding ? -spin : 0;
      youTag.position.set(E[0] + 1.05 * Math.cos(you), E[1] + 1.05 * Math.sin(you), 0.4);
      starTag.position.set(E[0] + (RING + 0.35) * Math.cos(star), E[1] + (RING + 0.35) * Math.sin(star), 0.4);
      boat.position.set(bx, -0.6, 0.1);
      boatTag.position.set(bx, -1.05, 0.4);
      trees.forEach((tree, i) => {
        const x = 1.0 + i * 1.2 - (riding ? 3 * time - 1.5 : 0);
        tree.visible = x > 0.6 && x < 4.75;
        tree.position.set(x, 0.25, 0);
      });
      n25Words(skyTag, riding ? "Stars slide west" : "Earth turns east");
      n25Words(riverTag, riding ? "Trees slide back" : "Boat moves");
      S.say(
        riding
          ? "Riding along, you seem to be still: the trees slide backwards, and the stars slide west. Aryabhata wrote in 499 that the stars only seem to move, because the Earth turns."
          : time > 0.85
            ? "Brahmagupta doubted it in 628: nobody feels the Earth turn. But a steady turn cannot be felt, just as a smooth boat ride cannot."
            : "Seen from outside: the boat moves and the trees stand still; the Earth turns east and the stars stand still. Now press Ride along.",
      );
    };
    const clock = S.slider("Time", [0, 1, time, 0.01], "", (v) => ((time = v), draw()));
    S.toggle("Ride along", riding, (on) => ((riding = on), draw()));
    n25Play(S, clock, 1, 0.25);
  },
};

SIMS["wang-zhenyi-eclipse"] = {
  title: "Wang Zhenyi's lamp, table and mirror",
  run(S) {
    const { T, scene } = S,
      LAMP = [-4.2, 0.3],
      E = [0.4, 0.3],
      TABLE = 0.55,
      PATH = 1.95,
      mirror = n25Flat(S, new T.CircleGeometry(0.27, 32), 0xf5f1d8, [0, 0, 0.1]),
      night = n25Flat(S, new T.CircleGeometry(0.27, 24, -Math.PI / 2, Math.PI), 0x4a4f63, [0, 0, 0.12]),
      spot = n25Flat(S, new T.CircleGeometry(0.14, 20), 0x10131c, [E[0] - TABLE + 0.16, E[1], 0.12], 0.9),
      mirrorTag = n25Tag(S, "Mirror = Moon", 0, 0, 0.48),
      stateTag = n25Tag(S, "Moon eclipse", -2.2, 2.3, 0.5);
    let place = 40,
      lift = 0;
    n25Flat(S, new T.CircleGeometry(0.45, 32), 0xffd54a, [LAMP[0], LAMP[1], 0]);
    n25Flat(S, new T.CircleGeometry(TABLE, 48), 0x3b8fd6, [E[0], E[1], 0.05]);
    n25Flat(S, new T.PlaneGeometry(4.5, TABLE * 2), 0x10131c, [E[0] + 2.25, E[1], 0], 0.55);
    // rays from the lamp: two that just pass the table's edges, and two that go by
    [
      [E[0], E[1] + TABLE],
      [E[0], E[1] - TABLE],
      [4.9, E[1] + 2.1],
      [4.9, E[1] - 2.1],
    ].forEach((to) => scene.add(simRod(T, [...LAMP, 0], [...to, 0], 0.018, simMat(T, 0xffd54a))));
    n25Tag(S, "Lamp = Sun", LAMP[0] + 0.5, LAMP[1] + 0.85, 0.48);
    n25Tag(S, "Table = Earth", E[0], E[1] - 0.9, 0.48);
    n25Tag(S, "Table's shadow", 3.6, E[1] - 0.9, 0.48);
    n18View(S);
    const draw = () => {
      const a = (place * Math.PI) / 180,
        x = E[0] + PATH * Math.cos(a),
        y = E[1] + PATH * Math.sin(a),
        level = lift < 0.35,
        behind = Math.cos(a) > 0 && Math.abs(Math.sin(a)) * PATH < TABLE - 0.1,
        between = Math.cos(a) < 0 && Math.abs(Math.sin(a)) * PATH < 0.3,
        dark = behind && level;
      [mirror, night].forEach((m) => (m.position.set(x, y, m.position.z), m.scale.setScalar(1 + 0.6 * lift)));
      mirror.material.color.set(dark ? 0x7a3b2e : 0xf5f1d8);
      night.rotation.z = Math.atan2(y - LAMP[1], x - LAMP[0]);
      night.visible = !dark;
      spot.visible = between && level;
      mirrorTag.position.set(x, y + 0.5 + 0.2 * lift, 0.4);
      n25Words(mirrorTag, level ? "Mirror = Moon" : "Mirror, lifted");
      stateTag.visible = (behind || between) && level;
      n25Words(stateTag, behind ? "Moon eclipse" : "Sun eclipse");
      S.say(
        behind
          ? level
            ? "The mirror is in the table's shadow and goes dark: an eclipse of the Moon. Wang Zhenyi showed this in China in the 1700s with a lamp, a round table and a mirror."
            : "Lifted, the mirror passes above the table's shadow and stays bright. The real Moon's path is tilted, so in most months the shadow misses."
          : between
            ? level
              ? "The mirror is between the lamp and the table, and its small shadow falls on the table: an eclipse of the Sun for the people under it."
              : "Lifted, the mirror's shadow passes above the table. In most months the Moon's shadow misses the Earth this way."
            : "The lamp always lights half of the mirror. Slide the mirror behind the table, or in front of the lamp. Sizes and gaps are not to scale.",
      );
    };
    S.slider("Mirror place", [0, 360, place, 5], "°", (v) => ((place = v), draw()));
    S.slider("Lift mirror", [0, 1, lift, 0.1], "", (v) => ((lift = v), draw()));
  },
};

const N25_GHATI = 24; // minutes for the old Indian bowl to fill and sink: a sixtieth of a day and night
SIMS["sinking-cup-clock"] = {
  title: "The sinking bowl clock",
  run(S) {
    const { T, scene } = S,
      BX = -2.3,
      LEVEL = 0.5,
      DAY = [3.1, 0.45],
      sides = [0, 1, 2].map(() => n24Rod(S, 0xc8763a, 0.06)),
      inside = n25Flat(S, new T.PlaneGeometry(1.5, 1), 0x7fc4f0, [BX, 0, 0.06], 0.9),
      jet = n18Dots(S, 0xd8f0ff, 0.05, 4),
      marks = n18Dots(S, 0xffd54a, 0.035, 220),
      bowlTag = n25Tag(S, "Copper bowl", 0, 0, 0.48),
      holeTag = n25Tag(S, "Hole", 0, 0, 0.48),
      timeTag = n25Tag(S, "Sank at 24 min", BX, 2.0, 0.5),
      dayTag = n25Tag(S, "1 day = 60 sinkings", DAY[0], DAY[1] + 1.85, 0.48),
      eachTag = n25Tag(S, "24 min each", DAY[0], DAY[1], 0.48);
    let time = 10,
      hole = 1;
    // the pot, cut open, and the water in it
    [
      [-4.4, 1.2, -4.4, -2.0],
      [-4.4, -2.0, -0.2, -2.0],
      [-0.2, -2.0, -0.2, 1.2],
    ].forEach(([x1, y1, x2, y2]) => scene.add(simRod(T, [x1, y1, 0], [x2, y2, 0], 0.07, simMat(T, 0xb08d57))));
    n25Flat(S, new T.PlaneGeometry(4.1, LEVEL + 2), 0x2b6cb0, [BX, (LEVEL - 2) / 2, 0], 0.75);
    scene.add(
      simAt(
        new T.Mesh(new T.TorusGeometry(1.3, 0.03, 8, 64), new T.MeshBasicMaterial({ color: 0x8a93a3 })),
        DAY[0],
        DAY[1],
      ),
    );
    n25Tag(S, "Water", -3.75, -1.6, 0.48);
    n25Tag(S, "Pot", -4.4, 1.55, 0.48);
    n18View(S);
    const draw = () => {
      const sink = N25_GHATI / (hole * hole),
        full = simClamp(time / sink),
        // how far the bowl's floor is below the water: deeper as she fills, then down to the pot's floor
        base = time < sink ? LEVEL - 0.15 - 0.85 * full : simMix(LEVEL - 1, -1.9, simClamp((time - sink) / 2)),
        a = [BX - 0.8, base + 1, 0.1],
        b = [BX - 0.8, base, 0.1],
        c = [BX + 0.8, base, 0.1],
        d = [BX + 0.8, base + 1, 0.1],
        turns = Math.round(1440 / sink);
      sides[0](a, b);
      sides[1](b, c);
      sides[2](c, d);
      inside.visible = full > 0.02;
      inside.scale.y = Math.max(0.02, full);
      inside.position.y = base + full / 2;
      jet.put(full < 1 ? [0, 1, 2, 3].map((i) => [BX, base + 0.12 + i * 0.1, 0.15, hole * (1 - i * 0.2)]) : []);
      bowlTag.position.set(BX + 1.3, base + 1.3, 0.4);
      holeTag.position.set(BX, base - 0.3, 0.4);
      n25Words(timeTag, full < 1 ? `${time} min` : `Sank at ${Math.round(sink)} min`);
      marks.put(
        Array.from({ length: Math.min(220, turns) }, (_, i) => {
          const at = (i / turns) * Math.PI * 2;
          return [DAY[0] + 1.3 * Math.sin(at), DAY[1] + 1.3 * Math.cos(at), 0.05, turns > 120 ? 0.6 : 1];
        }),
      );
      n25Words(dayTag, `1 day = ${turns} sinkings`);
      n25Words(eachTag, `${Math.round(sink)} min each`);
      S.say(
        full < 1
          ? `Water comes in through the tiny hole, so the bowl sits lower and lower: ${Math.round(full * 100)}% full after ${time} minutes. A bigger hole fills the bowl faster.`
          : hole === 1
            ? "The bowl filled and sank after 24 minutes: one ghati, or nazhigai. Indian sky-watchers floated the bowl again 60 times in a day and a night."
            : `With this hole the bowl sinks after ${Math.round(sink)} minutes, so a day holds ${turns} sinkings, not 60. The hole had to be made just right.`,
      );
    };
    const clock = S.slider("Time", [0, 30, time, 0.5], " min", (v) => ((time = v), draw()));
    S.slider("Hole size", [0.7, 2, hole, 0.1], "×", (v) => ((hole = v), draw()));
    n25Play(S, clock, 30, 3);
  },
};
