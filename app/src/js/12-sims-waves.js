/* 3D scenes about waves (list: app/content/3d_sims/MASTER.md, batches 6 and 9). Engine and the way a scene is written:
   12-sim-engine.js. The first part of this file is the wave engine: small sums and drawings written to be used again by
   the later scenes about sound, water ripples, light as a wave, standing waves and quantum waves.

   THE SUMS (no drawing; lengths in scene units, time in seconds, angles in radians)
     waveTravel(amp, wavelength, freq, x, t, phase)  a wave moving along +x: its value at place x and time t
     wavePhasor(sources, wavelength, x, z)           rings from points [{ x, z, amp }] added at one spot, as a "phasor"
                                                     [re, im]: how big the shake there is and how late it runs
     waveDriven(len, wavelength, loss, x)            a string shaken at x = 0 and tied at x = len, once it has settled:
                                                     { out, back } phasors of the wave going out and the wave bouncing back
     wavePhasorAt(p, angle)                          a phasor's value when the source is at `angle` of its shake (2π × freq × t)
     wavePhasorSize(p)                               the biggest value a phasor ever reaches (its amplitude)
     waveRingsFrom(speed, every, t, path, maxR)      the rings [x, z, radius] sent out every `every` seconds by a source
                                                     that was at path(time) = [x, z] when each ring left
     waveDoppler(mach, cos)                          how many times higher the pitch heard is (cos of the angle between
                                                     the way the source moves and the line from the source to the listener)
     waveMachAngle(mach)                             half-angle of the cone behind a source faster than its waves
     waveColour(nm)                                  the colour [r, g, b] of light of a wavelength in nanometres (rough)
   THE DRAWINGS (each gives back a three.js object to add to the scene; call its userData.put to redraw it)
     waveCurve(T, n, color, width, opacity)          a thick line of n points in the x-y plane (a string, a graph):
                                                     put(x0, x1, (x, u) => y)
     waveDots(T, count, color, size)                 many small balls (bits of air, grains): put(i, x, y, z, scale), then done()
     waveSheet(T, w, d, nx, nz)                      a flat grid on the ground (a ripple tank) or stood up (a screen), lifted
                                                     and coloured by height: put((x, z, i) => height from -1 to 1, low, high, lift)
     waveFronts(T, max, color, width)                flat rings on the ground (wavefronts): put([[x, z, radius, how solid 0-1], …])
   TIME AND SOUND
     waveClock(S, step)                              the scene's time { t, on, button }: runs by itself, or (for a child who
                                                     asked for less motion) moves only when the "Step" button is tapped
     waveBeep(tones, seconds)                        a short, quiet sound after a tap: tones [{ freq (a number, or a list of
                                                     numbers to slide through), vol 0-1 }]; it stops by itself */
const WAVE_TAU = 2 * Math.PI;
const WAVE_GAIN = 0.07; // the loudest waveBeep can be (1 would be the phone's full volume)
const WAVE_LONGEST_BEEP = 2.5; // seconds

const waveTravel = (amp, wavelength, freq, x, t, phase = 0) =>
  amp * Math.sin(WAVE_TAU * (freq * t - x / wavelength) + phase);
// each ring gets weaker as it spreads (its energy is shared round a longer circle): 1 ÷ √(distance), kept finite near the point
const wavePhasor = (sources, wavelength, x, z) => {
  let re = 0,
    im = 0;
  for (const s of sources) {
    const r = Math.hypot(x - s.x, z - s.z),
      a = s.amp / Math.sqrt(1 + r),
      ph = (WAVE_TAU * r) / wavelength;
    re += a * Math.cos(ph);
    im -= a * Math.sin(ph);
  }
  return [re, im];
};
const wavePhasorAt = ([re, im], angle) => re * Math.cos(angle) - im * Math.sin(angle);
const wavePhasorSize = ([re, im]) => Math.hypot(re, im);
// The exact settled answer for a string whose end at x = 0 is moved up and down by 1 and whose end at x = len is held:
// y = sin(k(len − x)) ÷ sin(k·len), with k = 2π ÷ wavelength − i·loss (the loss is what stops the swing growing for ever).
// It splits into a wave going out and a wave coming back. When a whole number of half-waves fits, sin(k·len) is nearly
// zero and both are huge: resonance.
const waveDriven = (len, wavelength, loss, x) => {
  const k = WAVE_TAU / wavelength,
    sr = Math.sin(k * len) * Math.cosh(loss * len),
    si = -Math.cos(k * len) * Math.sinh(loss * len),
    den = 2 * (sr * sr + si * si),
    q = [-si / den, -sr / den], // 1 ÷ (2i·sin(k·len))
    u = len - x,
    c = Math.cos(k * u),
    s = Math.sin(k * u),
    grow = Math.exp(loss * u);
  return {
    out: [(q[0] * c - q[1] * s) * grow, (q[0] * s + q[1] * c) * grow],
    back: [-(q[0] * c + q[1] * s) / grow, -(q[1] * c - q[0] * s) / grow],
  };
};
const waveRingsFrom = (speed, every, t, path, maxR) => {
  const rings = [];
  for (let j = Math.floor(t / every); j >= 0 && speed * (t - j * every) < maxR; j--)
    rings.push([...path(j * every), speed * (t - j * every)]);
  return rings;
};
const waveDoppler = (mach, cos) => 1 / (1 - mach * cos);
const waveMachAngle = (mach) => Math.asin(1 / mach);
const waveColour = (nm) =>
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
            : [1, 0, 0];

const waveCurve = (T, n, color, width = 0.07, opacity = 1) => {
  const pos = new Float32Array(n * 6),
    ys = new Float32Array(n),
    idx = [],
    geo = new T.BufferGeometry();
  for (let i = 0; i < n - 1; i++) idx.push(2 * i, 2 * i + 1, 2 * i + 2, 2 * i + 1, 2 * i + 3, 2 * i + 2);
  geo.setAttribute("position", new T.BufferAttribute(pos, 3));
  geo.setIndex(idx);
  const mesh = new T.Mesh(
    geo,
    new T.MeshBasicMaterial({
      color,
      side: T.DoubleSide,
      transparent: opacity < 1,
      opacity,
      depthWrite: opacity === 1,
    }),
  );
  mesh.frustumCulled = false;
  mesh.userData.put = (x0, x1, yOf) => {
    const dx = (x1 - x0) / (n - 1);
    for (let i = 0; i < n; i++) ys[i] = yOf(x0 + i * dx, i / (n - 1));
    for (let i = 0; i < n; i++) {
      // the line keeps its thickness on steep parts: the two edges sit either side of it, square to its slope
      const dy = ys[Math.min(n - 1, i + 1)] - ys[Math.max(0, i - 1)],
        run = (Math.min(n - 1, i + 1) - Math.max(0, i - 1)) * dx,
        h = width / 2 / Math.hypot(run, dy);
      pos.set([x0 + i * dx - dy * h, ys[i] + run * h, 0, x0 + i * dx + dy * h, ys[i] - run * h, 0], i * 6);
    }
    geo.attributes.position.needsUpdate = true;
  };
  return mesh;
};
const waveDots = (T, count, color, size) => {
  const mesh = new T.InstancedMesh(
      new T.SphereGeometry(size, 10, 8),
      new T.MeshStandardMaterial({ color, roughness: 0.6 }),
      count,
    ),
    m = new T.Matrix4();
  mesh.frustumCulled = false;
  mesh.userData.put = (i, x, y, z, scale = 1) =>
    mesh.setMatrixAt(i, m.makeScale(scale, scale, scale).setPosition(x, y, z));
  mesh.userData.done = () => (mesh.instanceMatrix.needsUpdate = true);
  return mesh;
};
const waveSheet = (T, w, d, nx, nz) => {
  const geo = new T.PlaneGeometry(w, d, nx, nz).rotateX(-Math.PI / 2),
    pos = geo.attributes.position,
    col = new Float32Array(pos.count * 3),
    flat = Float32Array.from(pos.array);
  geo.setAttribute("color", new T.BufferAttribute(col, 3));
  const mesh = new T.Mesh(geo, new T.MeshBasicMaterial({ vertexColors: true, side: T.DoubleSide }));
  mesh.userData.put = (heightOf, low, high, lift = 0) => {
    for (let i = 0; i < pos.count; i++) {
      const h = Math.max(-1, Math.min(1, heightOf(flat[i * 3], flat[i * 3 + 2], i))),
        v = (h + 1) / 2;
      pos.array[i * 3 + 1] = h * lift;
      for (let c = 0; c < 3; c++) col[i * 3 + c] = low[c] + (high[c] - low[c]) * v;
    }
    pos.needsUpdate = true;
    geo.attributes.color.needsUpdate = true;
  };
  return mesh;
};
const waveFronts = (T, max, color, width = 0.06) => {
  const SEG = 72,
    pos = new Float32Array(max * (SEG + 1) * 6),
    col = new Float32Array(max * (SEG + 1) * 8),
    idx = [],
    geo = new T.BufferGeometry(),
    c = new T.Color(color);
  for (let r = 0; r < max; r++)
    for (let i = 0; i < SEG; i++) {
      const a = (r * (SEG + 1) + i) * 2;
      idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2);
    }
  geo.setAttribute("position", new T.BufferAttribute(pos, 3));
  geo.setAttribute("color", new T.BufferAttribute(col, 4));
  geo.setIndex(idx);
  const mesh = new T.Mesh(
    geo,
    new T.MeshBasicMaterial({ vertexColors: true, transparent: true, side: T.DoubleSide, depthWrite: false }),
  );
  mesh.frustumCulled = false;
  mesh.userData.put = (rings) => {
    rings.slice(0, max).forEach(([x, z, r, solid], k) => {
      for (let i = 0; i <= SEG; i++) {
        const a = (i / SEG) * WAVE_TAU,
          at = k * (SEG + 1) + i,
          r0 = Math.max(0, r - width / 2);
        pos.set([x + Math.cos(a) * r0, 0, z + Math.sin(a) * r0], at * 6);
        pos.set([x + Math.cos(a) * (r + width / 2), 0, z + Math.sin(a) * (r + width / 2)], at * 6 + 3);
        col.set([c.r, c.g, c.b, solid, c.r, c.g, c.b, solid], at * 8);
      }
    });
    geo.setDrawRange(0, Math.min(rings.length, max) * SEG * 6);
    geo.attributes.position.needsUpdate = true;
    geo.attributes.color.needsUpdate = true;
  };
  return mesh;
};

const waveClock = (S, step) => {
  const clock = { t: 0, on: !S.calm };
  clock.button = S.calm
    ? ["Step ▸", () => (clock.t += step)]
    : [
        "⏸ Pause",
        (bt) => {
          clock.on = !clock.on;
          bt.textContent = clock.on ? "⏸ Pause" : "▶ Play";
        },
      ];
  S.frame((dt) => {
    if (clock.on) clock.t += dt;
  });
  return clock;
};
// Only ever called from a tap. Quiet (never above WAVE_GAIN), fades in and out so there is no click, stops by itself, and
// a second tap while it plays does nothing (so sounds cannot pile up). Gives false when the family has sounds switched off.
let waveBeepUntil = 0;
function waveBeep(tones, seconds) {
  if (!soundOn) return false;
  seconds = Math.min(seconds, WAVE_LONGEST_BEEP);
  try {
    audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
    if (audioCtx.state === "suspended") audioCtx.resume();
    const t0 = audioCtx.currentTime + 0.02,
      out = audioCtx.createGain();
    if (t0 < waveBeepUntil) return true;
    waveBeepUntil = t0 + seconds;
    out.gain.setValueAtTime(0, t0);
    out.gain.linearRampToValueAtTime(WAVE_GAIN, t0 + 0.06);
    out.gain.setValueAtTime(WAVE_GAIN, t0 + seconds - 0.12);
    out.gain.linearRampToValueAtTime(0, t0 + seconds);
    out.connect(audioCtx.destination);
    for (const { freq, vol = 1 } of tones) {
      const osc = audioCtx.createOscillator(),
        part = audioCtx.createGain();
      if (Array.isArray(freq)) osc.frequency.setValueCurveAtTime(Float32Array.from(freq), t0, seconds);
      else osc.frequency.value = freq;
      part.gain.value = Math.min(1, vol) / tones.length;
      osc.connect(part).connect(out);
      osc.start(t0);
      osc.stop(t0 + seconds + 0.05);
    }
  } catch (e) {}
  return true;
}
const WAVE_NO_SOUND = " (Sounds are switched off in the app, so the 🔊 button is quiet.)";

SIMS["sound-push-wave"] = {
  title: "How sound moves through air",
  run(S) {
    const { T, scene, camera } = S,
      SPEED = 2.4, // how fast the squeezes move across the picture; the same for every pitch, as in real air
      SLOW = 275, // the picture runs this many times slower than life
      LEFT = -5,
      LEN = 10,
      N = 700;
    let hz = 220,
      loud = 6,
      graphOn = false,
      note = "";
    // bits of air spread evenly through a long box (an even spread shows the squeezes best)
    const rest = Array.from({ length: N }, (_, i) => [
        LEFT + 0.15 + ((i * 0.8191725) % 1) * (LEN - 0.15),
        ((i * 0.6710436) % 1) * 2 - 1,
        ((i * 0.5497005) % 1) * 1.2 - 0.6,
      ]),
      dots = waveDots(T, N, 0x9fd0ff, 0.065),
      mine = new T.Mesh(new T.SphereGeometry(0.15, 20, 12), new T.MeshStandardMaterial({ color: 0xff9d2e })),
      skin = new T.Mesh(
        new T.CylinderGeometry(1.2, 1.2, 0.07, 40).rotateZ(Math.PI / 2),
        new T.MeshStandardMaterial({ color: 0xf1e3c4, roughness: 0.8 }),
      ),
      drum = new T.Mesh(
        new T.CylinderGeometry(0.95, 1.2, 1.3, 40, 1, true).rotateZ(Math.PI / 2),
        new T.MeshStandardMaterial({ color: 0x8a4b22, roughness: 0.7, side: T.DoubleSide }),
      ),
      graph = new T.Group(),
      curve = waveCurve(T, 200, 0xffd166, 0.08),
      level = waveCurve(T, 2, 0xffffff, 0.03, 0.4);
    drum.position.set(LEFT - 0.72, 0, 0);
    graph.position.y = -2.9;
    level.userData.put(LEFT, LEFT + LEN, () => 0);
    graph.add(curve, level);
    scene.add(dots, mine, skin, drum, graph);
    S.label("drum skin", [LEFT - 0.5, 1.75, 0], 0.7);
    S.label("orange dot: one bit of air", [-1.4, 2.6, 0], 1.0);
    S.label("blue dots: air", [4.3, 2.6, 0], 0.65);
    S.label("to your ear →", [LEFT + LEN - 0.9, -2.05, 0], 0.7);
    const squeezed = S.label("squeezed", [0, 1.55, 0], 0.55),
      stretched = S.label("stretched", [0, -1.5, 0], 0.55),
      graphName = S.label("how squeezed the air is", [0, -3.8, 0], 1.2);
    camera.position.set(-0.6, 0.4, 14.5);
    S.orbit.target.set(-0.6, -0.5, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const tell = () => {
      const metres = 343 / hz;
      S.say(
        `Pitch ${hz} hertz: the drum skin shakes ${hz} times a second and pushes squeezes along the air. Watch the orange dot: it only shakes in place. The wave travels; the air does not.${graphOn ? ` Squeezes are about ${metres < 1 ? Math.round(metres * 100) + " cm" : metres.toFixed(1) + " m"} apart.` : ""} (Slowed ${SLOW} times.)${note}`,
      );
    };
    S.slider("Pitch", [110, 440, 220, 10], " Hz", (v) => {
      hz = v;
      tell();
    });
    S.slider("Loudness", [1, 10, 6, 1], "", (v) => {
      loud = v;
      tell();
    });
    const clock = waveClock(S, 0.15);
    S.buttons([
      clock.button,
      [
        "🔊 Hear it",
        () => {
          note = waveBeep([{ freq: hz, vol: loud / 10 }], 1) ? "" : WAVE_NO_SOUND;
          tell();
        },
      ],
    ]);
    S.toggle("Show the squeeze as a graph", false, (on) => {
      graphOn = graph.visible = graphName.visible = on;
      tell();
    });
    S.frame(() => {
      const f = hz / SLOW,
        lam = SPEED / f,
        amp = loud * 0.022,
        shift = (x) => waveTravel(amp, lam, f, x - LEFT, clock.t),
        // a squeeze is where the air ahead has moved back and the air behind has moved forward
        squeezeAt = 2 + ((((SPEED * clock.t - 2) % lam) + lam) % lam),
        stretchAt = squeezeAt + lam / 2 > LEN - 0.4 ? squeezeAt - lam / 2 : squeezeAt + lam / 2;
      rest.forEach(([x, y, z], i) => dots.userData.put(i, x + shift(x), y, z));
      dots.userData.done();
      mine.position.set(shift(0), 0, 0.75);
      skin.position.x = LEFT - 0.04 + shift(LEFT);
      squeezed.position.x = LEFT + squeezeAt;
      stretched.position.x = LEFT + stretchAt;
      if (graphOn)
        curve.userData.put(LEFT, LEFT + LEN, (x) => waveTravel(loud * 0.055, lam, f, x - LEFT, clock.t, Math.PI / 2));
    });
  },
};

SIMS["beats-two-notes"] = {
  title: "Two notes that swell and fade",
  run(S) {
    const { T, scene, camera } = S,
      X0 = -3.2,
      X1 = 5.2, // the strip from X0 to X1 is one second
      AMP = 0.42;
    let f1 = 24,
      f2 = 27,
      note = "";
    const one = waveCurve(T, 700, 0x6cc4ff, 0.05),
      two = waveCurve(T, 700, 0xff8fb8, 0.05),
      sum = waveCurve(T, 700, 0xffd166, 0.06),
      top = waveCurve(T, 160, 0xffffff, 0.04, 0.45),
      bottom = waveCurve(T, 160, 0xffffff, 0.04, 0.45),
      bar = () => new T.Mesh(new T.BoxGeometry(0.03, 5.1, 0.01), new T.MeshBasicMaterial({ color: 0xffffff })),
      inStep = bar(),
      outStep = bar();
    one.position.y = 2.2;
    two.position.y = 1.0;
    for (const m of [sum, top, bottom]) m.position.y = -1.3;
    inStep.position.y = outStep.position.y = 0.2;
    scene.add(one, two, sum, top, bottom, inStep, outStep);
    S.label("blue: note 1", [X0 - 2.3, 2.2, 0], 0.55);
    S.label("pink: note 2", [X0 - 2.3, 1.0, 0], 0.55);
    S.label("yellow: added", [X0 - 2.3, -1.3, 0], 0.55);
    S.label("white: swell", [X1 - 0.6, -0.1, 0], 0.55);
    S.label("← one second →", [1, -3.5, 0], 0.7);
    const inName = S.label("in step: big", [0, 3.25, 0], 0.65),
      outName = S.label("out of step: cancel", [0, -2.85, 0], 1);
    camera.position.set(0.2, 0, 14);
    S.orbit.target.set(0.2, 0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const tell = () => {
      const gap = Math.abs(f1 - f2);
      S.say(
        (gap
          ? `Note 1 shakes ${f1} times a second, note 2 shakes ${f2}. Added (yellow), they swell and fade ${gap} ${gap === 1 ? "time" : "times"} a second: these are beats. Drawn slow so you can count.`
          : `Both notes shake ${f1} times a second, so they stay in step: one steady, bigger wave and no beats.`) +
          ` 🔊 plays 440 and ${440 + f2 - f1} hertz.${note}`,
      );
    };
    S.slider("Note 1", [20, 30, 24, 0.5], "", (v) => {
      f1 = v;
      tell();
    });
    S.slider("Note 2", [20, 30, 27, 0.5], "", (v) => {
      f2 = v;
      tell();
    });
    const clock = waveClock(S, 0.5);
    S.buttons([
      clock.button,
      [
        "🔊 Hear it",
        () => {
          note = waveBeep([{ freq: 440 }, { freq: 440 + f2 - f1 }], 2.5) ? "" : WAVE_NO_SOUND;
          tell();
        },
      ],
    ]);
    S.frame(() => {
      const start = clock.t * 0.08, // the strip slides slowly through time
        when = (x) => start + (x - X0) / (X1 - X0),
        gap = Math.abs(f1 - f2),
        // the size of the sum goes as cos(π × gap × time): biggest when gap × time is a whole number
        swell = (x) => 2 * AMP * Math.abs(Math.cos(Math.PI * gap * when(x))),
        place = (mark, name, part) => {
          const time = (Math.ceil((start + 0.12) * gap - part) + part) / gap;
          mark.visible = name.visible = gap > 0 && time < start + 0.88;
          mark.position.x = name.position.x = X0 + (time - start) * (X1 - X0);
        };
      one.userData.put(X0, X1, (x) => waveTravel(AMP, 1, f1, 0, when(x)));
      two.userData.put(X0, X1, (x) => waveTravel(AMP, 1, f2, 0, when(x)));
      sum.userData.put(X0, X1, (x) => waveTravel(AMP, 1, f1, 0, when(x)) + waveTravel(AMP, 1, f2, 0, when(x)));
      top.userData.put(X0, X1, swell);
      bottom.userData.put(X0, X1, (x) => -swell(x));
      place(inStep, inName, 0);
      place(outStep, outName, 0.5);
    });
  },
};

SIMS["standing-wave-string"] = {
  title: "Find the notes that fit a rope",
  run(S) {
    const { T, scene, camera } = S,
      X0 = -4,
      LEN = 8,
      LOWEST = 2, // shakes a second for one loop
      HAND = 0.09, // how far the hand moves
      LOSS = 0.015, // per unit of rope: a little of each wave is lost to the air and to warming the rope
      SLOW = 4,
      N = 160;
    let freq = 4,
      parts = [];
    const out = waveCurve(T, N, 0x6cc4ff, 0.05),
      back = waveCurve(T, N, 0xff8fb8, 0.05),
      rope = waveCurve(T, N, 0xffd166, 0.09),
      top = waveCurve(T, N, 0xffffff, 0.035, 0.4),
      bottom = waveCurve(T, N, 0xffffff, 0.035, 0.4),
      hand = new T.Mesh(new T.SphereGeometry(0.22, 20, 12), new T.MeshStandardMaterial({ color: 0xe8a77c })),
      post = new T.Mesh(new T.BoxGeometry(0.25, 2.6, 0.25), new T.MeshStandardMaterial({ color: 0x8a6a4a })),
      still = waveDots(T, 6, 0xff5a5a, 0.13);
    out.position.y = 2.5;
    back.position.y = 1.2;
    for (const m of [rope, top, bottom, hand, still]) m.position.y = -1.2;
    post.position.set(X0 + LEN + 0.12, -1.2, 0);
    scene.add(out, back, rope, top, bottom, hand, post, still);
    S.label("blue: wave going out →", [0, 3.3, 0], 1.0);
    S.label("← pink: bouncing back", [0, 2.0, 0], 1.0);
    S.label("yellow: the rope", [2.8, -3.1, 0], 0.8);
    S.label("white lines: biggest swing", [-2.2, -3.1, 0], 1.0);
    S.label("hand", [X0 - 0.2, -0.5, 0], 0.6);
    S.label("tied end", [X0 + LEN, 0.9, 0], 0.5);
    const nodeName = S.label("still point (node)", [0, -2.2, 0], 0.8),
      bigName = S.label("biggest swing (antinode)", [0, -0.1, 0], 1.2);
    camera.position.set(0, 0.3, 14);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    const clock = waveClock(S, SLOW / 16);
    S.slider("Shakes a second", [1, 9, 4, 0.05], "", (v) => {
      freq = v;
      const lam = (2 * LEN * LOWEST) / freq, // one loop is half a wavelength, and the lowest note has one loop
        loops = Math.round(freq / LOWEST),
        fits = loops > 0 && Math.abs(freq / LOWEST - loops) < 0.06,
        near = !fits && loops > 0 && Math.abs(freq / LOWEST - loops) < 0.2;
      parts = Array.from({ length: N }, (_, i) => waveDriven(LEN, lam, LOSS, (i / (N - 1)) * LEN));
      // the still points sit every half wavelength, counted back from the tied end
      for (let m = 0; m < 6; m++) still.userData.put(m, X0 + LEN - (m * lam) / 2, 0, 0, m * lam < 2 * LEN ? 1 : 0);
      still.userData.done();
      nodeName.visible = lam < 2 * LEN;
      nodeName.position.x = X0 + LEN - lam / 2;
      bigName.visible = lam < 4 * LEN;
      bigName.position.x = X0 + LEN - lam / 4;
      bigName.position.y = -1.2 + Math.max(0.75, HAND * wavePhasorSize(sumAt(lam / 4)) + 0.35);
      S.say(
        (fits
          ? `${loops} ${loops === 1 ? "loop fits" : "loops fit"} the rope, so each bounce meets the next shake in step and the swing builds up. Red dots stay still (nodes).`
          : near
            ? `Nearly: the rope is starting to swing. Move a little until the loops fit exactly.`
            : `No whole number of loops fits, so the bounced wave is out of step and the rope hardly moves.`) +
          ` It swings big at ${LOWEST}, ${LOWEST * 2}, ${LOWEST * 3}, ${LOWEST * 4} shakes a second (harmonics), as a veena string does. Slowed ${SLOW} times.`,
      );
    });
    function sumAt(fromTiedEnd) {
      const p = waveDriven(LEN, (2 * LEN * LOWEST) / freq, LOSS, LEN - fromTiedEnd);
      return [p.out[0] + p.back[0], p.out[1] + p.back[1]];
    }
    S.buttons([clock.button]);
    S.frame(() => {
      const angle = (WAVE_TAU * freq * clock.t) / SLOW,
        at = (u) => parts[Math.round(u * (N - 1))],
        both = (u) => [at(u).out[0] + at(u).back[0], at(u).out[1] + at(u).back[1]];
      out.userData.put(X0, X0 + LEN, (x, u) => HAND * wavePhasorAt(at(u).out, angle));
      back.userData.put(X0, X0 + LEN, (x, u) => HAND * wavePhasorAt(at(u).back, angle));
      rope.userData.put(X0, X0 + LEN, (x, u) => HAND * wavePhasorAt(both(u), angle));
      top.userData.put(X0, X0 + LEN, (x, u) => HAND * wavePhasorSize(both(u)));
      bottom.userData.put(X0, X0 + LEN, (x, u) => -HAND * wavePhasorSize(both(u)));
      hand.position.set(X0, -1.2 + HAND * Math.cos(angle), 0);
    });
  },
};

SIMS["siren-rings"] = {
  title: "A siren that moves",
  run(S) {
    const { T, scene, camera } = S,
      SPEED = 2, // of the rings across the picture
      EVERY = 0.25, // seconds between rings
      MAX_R = 7.5,
      SIREN = 700, // hertz
      EDGE = 6.5,
      YOU = [2.6, 1.7];
    let mach = 0.5,
      numbers = false,
      note = "",
      startX = 0,
      boomAt = -1;
    const mat = (color) => new T.MeshStandardMaterial({ color, roughness: 0.7 }),
      ground = new T.Mesh(new T.PlaneGeometry(40, 24).rotateX(-Math.PI / 2), mat(0x1c3324)),
      road = new T.Mesh(new T.PlaneGeometry(40, 1.1).rotateX(-Math.PI / 2), mat(0x3a3d46)),
      fronts = waveFronts(T, 32, 0x9fd8ff, 0.07),
      van = new T.Group(),
      jet = new T.Group(),
      you = new T.Group(),
      edges = [1, -1].map(
        () => new T.Mesh(new T.BoxGeometry(1, 0.05, 0.1), new T.MeshBasicMaterial({ color: 0xffd166 })),
      );
    ground.position.y = -0.03;
    road.position.y = -0.015;
    fronts.position.y = 0.02;
    const box = (group, size, at, color) => {
      const m = new T.Mesh(new T.BoxGeometry(...size), mat(color));
      m.position.set(...at);
      group.add(m);
    };
    box(van, [0.95, 0.42, 0.46], [0, 0.3, 0], 0xffffff);
    box(van, [0.97, 0.1, 0.48], [0, 0.26, 0], 0xe23b3b);
    box(van, [0.16, 0.12, 0.2], [0.1, 0.57, 0], 0x3b7cff);
    const nose = new T.Mesh(new T.ConeGeometry(0.16, 1.3, 16).rotateZ(-Math.PI / 2), mat(0xd8dde6));
    nose.position.y = 0.3;
    jet.add(nose);
    box(jet, [0.4, 0.04, 1.1], [-0.3, 0.3, 0], 0xd8dde6);
    box(jet, [0.2, 0.3, 0.04], [-0.55, 0.42, 0], 0xd8dde6);
    box(you, [0.22, 0.5, 0.22], [0, 0.25, 0], 0xff9d2e);
    box(you, [0.2, 0.2, 0.2], [0, 0.62, 0], 0xe8a77c);
    you.position.set(YOU[0], 0, YOU[1]);
    you.scale.setScalar(1.5);
    van.scale.setScalar(1.3);
    jet.scale.setScalar(1.6);
    scene.add(ground, road, fronts, van, jet, you, ...edges);
    S.label("blue rings: sound", [-5, 0.1, 2.6], 0.8);
    S.label("road", [-6.5, 0.1, 0.2], 0.5);
    const name = S.label("ambulance", [0, 1.5, 0], 0.6),
      ahead = S.label("", [0, 0.1, -3.2], 0.9),
      behind = S.label("", [0, 0.1, -4.4], 0.9),
      heard = S.label("", [YOU[0], 0.1, YOU[1] + 0.9], 0.9),
      shock = S.label("cone edge: shock wave", [0, 0.1, 2.2], 1);
    camera.position.set(0, 13, 9.5);
    S.orbit.target.set(0, 0, 0.2);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 22;
    S.orbit.maxPolarAngle = Math.PI * 0.45;
    life4Lift(S);
    const clock = waveClock(S, EVERY);
    const tell = () => {
      const kmh = Math.round(mach * 343 * 3.6),
        front = Math.round(SIREN * waveDoppler(mach, 1)),
        rear = Math.round(SIREN * waveDoppler(mach, -1)),
        angle = Math.round((waveMachAngle(mach) * 180) / Math.PI);
      S.say(
        (mach === 0
          ? `The siren stands still. Each ring is a squeeze of air spreading out evenly, so everyone hears the same note.`
          : mach < 1
            ? `The siren's note never changes, but it moves on between rings: bunched in front (higher note), spread out behind (lower).${numbers ? ` At ${kmh} km an hour, ${SIREN} hertz is heard as ${front} in front, ${rear} behind.` : ""}`
            : mach === 1
              ? `The siren moves as fast as its sound, so no ring gets ahead: they pile up at the nose in one wall of squeezed air.`
              : `The jet outruns its rings: their edges line up into a cone, a shock wave. Everyone it sweeps over hears a boom.${numbers ? ` At ${mach} times sound speed (${kmh} km an hour) the cone's edge is ${angle}° from the path.` : ""}`) +
          ` Flat rings stand for balls of sound; not to scale.` +
          note,
      );
    };
    const speed = S.slider("Speed (sound = 1)", [0, 2, 0.5, 0.02], "", (v) => {
      mach = v;
      // start on the left (further left when faster), and open on a picture that is already well under way
      startX = -Math.min(5, mach * 8);
      clock.t = mach ? Math.min(4, -startX / (mach * SPEED)) : 4;
      boomAt = -1;
      note = "";
      van.visible = mach <= 1;
      jet.visible = !van.visible;
      name.userData.set(van.visible ? "ambulance" : "jet");
      shock.visible = edges[0].visible = edges[1].visible = mach > 1;
      tell();
    });
    S.buttons([
      ["Ambulance", () => speed.set(0.06)],
      ["Sound speed", () => speed.set(1)],
      ["Jet", () => speed.set(1.5)],
    ]);
    S.buttons([
      clock.button,
      [
        "🔊 Hear it pass",
        () => {
          // the note a listener 4 metres from the road hears while the siren goes from 60 metres before to 60 after
          const glide = Array.from({ length: 60 }, (_, i) => {
            const x = -60 + i * (120 / 59);
            return 600 * waveDoppler(mach, -x / Math.hypot(x, 4));
          });
          note =
            mach > 0.5
              ? " (The 🔊 button works up to speed 0.5. Faster than that, the note in front is too shrill to play.)"
              : waveBeep([{ freq: glide }], 2.2)
                ? ""
                : WAVE_NO_SOUND;
          tell();
        },
      ],
    ]);
    S.toggle("Show numbers", false, (on) => {
      numbers = on;
      tell();
    });
    S.frame(() => {
      if (startX + mach * SPEED * clock.t > EDGE) {
        clock.t = 0;
        boomAt = -1;
      }
      const t = clock.t,
        x = startX + mach * SPEED * t,
        rings = waveRingsFrom(SPEED, EVERY, t, (at) => [startX + mach * SPEED * at, 0], MAX_R),
        // the newest ring that has reached the listener tells what they hear now
        got = rings.find(([rx, rz, r]) => Math.hypot(YOU[0] - rx, YOU[1] - rz) <= r),
        pitch = got && waveDoppler(mach, (YOU[0] - got[0]) / Math.hypot(YOU[0] - got[0], YOU[1] - got[1]));
      fronts.userData.put(rings.map(([rx, rz, r]) => [rx, rz, r, 0.9 * (1 - r / MAX_R) + 0.1]));
      van.position.x = jet.position.x = name.position.x = x;
      ahead.position.x = x + 1.2;
      behind.position.x = x - 1.2;
      ahead.userData.set(
        mach === 0 ? "same spacing as behind" : mach < 1 ? "bunched up: higher note" : "no sound here yet",
      );
      behind.userData.set(mach === 0 ? "same spacing as in front" : "spread out: lower note");
      if (mach > 1 && got && boomAt < 0) boomAt = t;
      heard.userData.set(
        !got
          ? "you: no sound yet"
          : mach > 1
            ? t - boomAt < 0.7
              ? "you: BOOM!"
              : "you: the jet's roar, late"
            : pitch > 1.02
              ? "you hear a higher note"
              : pitch < 0.98
                ? "you hear a lower note"
                : "you hear its own note",
      );
      if (mach > 1) {
        // the cone's edges touch every ring; they run back from the nose as far as the oldest ring drawn
        const mu = waveMachAngle(mach),
          far = rings[rings.length - 1],
          len = Math.sqrt(Math.max(0.0001, (x - far[0]) ** 2 - far[2] ** 2));
        edges.forEach((e, i) => {
          const side = i ? -1 : 1;
          e.scale.x = len;
          e.rotation.y = side * mu;
          e.position.set(x - (Math.cos(mu) * len) / 2, 0.05, (side * Math.sin(mu) * len) / 2);
        });
        shock.position.set(x - Math.cos(mu) * len * 0.55, 0.1, Math.sin(mu) * len * 0.55 + 0.8);
      }
    });
  },
};

SIMS["two-point-ripples"] = {
  title: "Two ripples that cross",
  run(S) {
    const { T, scene, camera } = S,
      SIZE = 8,
      GRID = 130,
      NEAR = 3.5, // where the two points sit
      FAR = -SIZE / 2, // where the screen stands
      DARK = [0.02, 0.04, 0.1];
    let gap = 2,
      nm = 550,
      both = true,
      calmLines = false,
      field = [],
      tint = [0, 1, 0];
    const tank = waveSheet(T, SIZE, SIZE, GRID, GRID),
      screen = waveSheet(T, SIZE, 1.3, 200, 1),
      dot = () => new T.Mesh(new T.SphereGeometry(0.16, 20, 12), new T.MeshBasicMaterial({ color: 0xffffff })),
      points = [dot(), dot()];
    // the screen is a sheet stood on its edge at the far end; its own "z" runs up the screen
    screen.rotation.x = Math.PI / 2;
    screen.position.set(0, 0.75, FAR);
    scene.add(tank, screen, ...points);
    S.label("screen", [-SIZE / 2 + 0.7, 1.4, FAR], 0.6);
    const names = [S.label("point 1", [0, 0.3, NEAR + 0.9], 0.5), S.label("point 2", [0, 0.3, NEAR + 0.9], 0.5)],
      bright = S.label("bright: in step", [0, 0.25, FAR + 0.9], 0.6),
      dark = S.label("dark: cancel", [0, 2.4, FAR], 0.6);
    S.label("water ripples", [-2.6, 0.3, 0.3], 0.8);
    const calmName = S.label("dark lines: calm water", [2.4, 0.3, -1.3], 1.2);
    camera.position.set(0, 10, 12.5);
    S.orbit.target.set(0, 0, -0.4);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 22;
    S.orbit.maxPolarAngle = Math.PI * 0.47;
    life4Lift(S);
    const clock = waveClock(S, 0.1);
    const set = () => {
      const lam = nm / 900, // the wavelength as drawn, in scene units
        sources = [-1, 1].slice(0, both ? 2 : 1).map((side) => ({ x: (side * gap) / 2, z: NEAR, amp: 1 })),
        strength = (x) => wavePhasorSize(wavePhasor(sources, lam, x, FAR)) ** 2,
        most = strength(0);
      tint = waveColour(nm);
      field = [];
      tank.userData.put(
        (x, z, i) => {
          field[i] = wavePhasor(sources, lam, x, z);
          return 0;
        },
        DARK,
        tint,
      );
      // how bright the screen is: the size of the shake there, squared (that is how the energy goes)
      screen.userData.put((x) => (2 * strength(x)) / most - 1, DARK, tint);
      points.forEach((p, i) => {
        p.visible = names[i].visible = i < sources.length;
        p.position.set(((i ? 1 : -1) * gap) / 2, 0.16, NEAR);
        names[i].position.x = ((i ? 1 : -1) * Math.max(gap, 1.9)) / 2;
      });
      // the first dark band: walk along the screen from the middle until the brightness stops falling
      let x = 0;
      while (x < SIZE / 2 && strength(x + 0.02) < strength(x)) x += 0.02;
      bright.visible = both;
      dark.visible = both && x < SIZE / 2 - 0.3;
      dark.position.x = x;
      const apart = both && x < SIZE / 2 ? `about ${(2 * x).toFixed(1)} apart` : "too far apart to fit on the screen";
      S.say(
        (both
          ? `Two points tap the water in step: crest on crest rises, crest on trough cancels. The screen shows bright and dark bands, ${apart}. Thomas Young used this in 1801 to show light is a wave.`
          : `One point alone: rings spread evenly and the screen is lit smoothly. Bands need two waves that can add and cancel.`) +
          ` (Water stands in for light; real light waves are far smaller.)`,
      );
    };
    S.slider("Gap", [1, 3, 2, 0.1], "", (v) => {
      gap = v;
      set();
    });
    S.slider("Wavelength", [420, 680, 550, 10], " nm", (v) => {
      nm = v;
      set();
    });
    S.buttons([clock.button]);
    S.toggle("Second point", true, (on) => {
      both = on;
      set();
    });
    calmName.visible = false;
    S.toggle("Show the calm lines", false, (on) => {
      calmLines = calmName.visible = on;
    });
    S.frame(() => {
      const angle = WAVE_TAU * 0.6 * clock.t;
      tank.userData.put(
        calmLines ? (x, z, i) => wavePhasorSize(field[i]) * 1.6 - 1 : (x, z, i) => wavePhasorAt(field[i], angle) * 1.1,
        DARK,
        tint,
        calmLines ? 0 : 0.1,
      );
    });
  },
};
