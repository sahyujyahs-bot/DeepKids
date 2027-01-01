/* 3D scenes, group "next38": circuits, current and resistance, and energy transfers (lists: app/content/3d_sims/batch03.md).
   Engine and the way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, waveDots (12-sims-waves.js),
   life4Name and life4Lift (12-sims-life4.js: name tags sized for the view, and the picture kept in the top two thirds).
   Every name here starts with n38. */

// a path to walk along, through points [[x, y, z], …]: at(u) for u from 0 to 1. `closed` true joins the end to the start,
// "line" is an open path that wraps round (for dots), false stops at its ends. Gives one shared vector, so use it at once
const n38Walk = (T, pts, closed = true) => {
  const v = pts.map((p) => new T.Vector3(p[0], p[1], p[2] || 0)),
    n = closed === true ? v.length : v.length - 1,
    len = Array.from({ length: n }, (_, i) => v[i].distanceTo(v[(i + 1) % v.length])),
    total = len.reduce((a, b) => a + b, 0),
    out = new T.Vector3();
  return {
    total,
    at(u) {
      let d = (closed ? ((u % 1) + 1) % 1 : simClamp(u)) * total,
        i = 0;
      while (i < n - 1 && d > len[i]) d -= len[i++];
      return out.lerpVectors(v[i], v[(i + 1) % v.length], len[i] ? d / len[i] : 0);
    },
  };
};
// small dots spread along a path: draw(phase, shake, t) puts them back, `phase` slides them along (one lap is 1) and `shake`
// makes each buzz about its place
const n38Flow = (S, count, color, size) => {
  const dots = waveDots(S.T, count, color, size);
  S.scene.add(dots);
  return {
    dots,
    draw(walk, phase, shake = 0, t = 0) {
      for (let i = 0; i < count; i++) {
        const p = walk.at(phase + i / count),
          k = i * 12.9898;
        dots.userData.put(
          i,
          p.x + shake * Math.sin(t * 7 + k),
          p.y + shake * Math.sin(t * 6 + k * 1.7),
          p.z + 0.12 + shake * Math.sin(t * 5 + k * 2.3),
        );
      }
      dots.userData.done();
    },
  };
};
// a wire of round rods: wire.userData.lay(points, closed) lays it again (not called `set`: life4Lift resizes anything with
// userData.set as a name tag)
const n38Wire = (S, color = 0xb8bcc8, r = 0.07) => {
  const { T } = S,
    mat = simMat(T, color, 0.4, { metalness: 0.5 }),
    g = new T.Group();
  S.scene.add(g);
  g.userData.lay = (pts, closed = true) => {
    g.children.forEach((o) => o.geometry.dispose());
    g.clear();
    const n = closed ? pts.length : pts.length - 1;
    for (let i = 0; i < n; i++) g.add(simRod(T, pts[i], pts[(i + 1) % pts.length], r, mat));
    pts.forEach((p) => g.add(simAt(new T.Mesh(new T.SphereGeometry(r, 10, 8), mat), p[0], p[1], p[2] || 0)));
  };
  return g;
};
// a bulb with a glass globe and a thin wire: set(level) with 1 as its normal glow, more is brighter, 0 is dark
const n38Bulb = (S, [x, y], size = 1) => {
  const { T } = S,
    g = new T.Group(),
    glass = new T.Mesh(
      new T.SphereGeometry(0.6, 24, 18),
      new T.MeshStandardMaterial({
        color: 0xdff1ff,
        transparent: true,
        opacity: 0.35,
        roughness: 0.1,
        depthWrite: false,
        emissive: 0xffd76a,
        emissiveIntensity: 0,
      }),
    ),
    glow = new T.Sprite(
      new T.SpriteMaterial({
        map: simFade(T, [
          [0, "rgba(255,236,150,1)"],
          [0.35, "rgba(255,210,90,.55)"],
          [1, "rgba(255,200,80,0)"],
        ]),
        transparent: true,
        depthWrite: false,
      }),
    ),
    thin = simTube(
      T,
      [
        [-0.55, 0, 0],
        [-0.33, 0.2, 0],
        [-0.11, -0.2, 0],
        [0.11, 0.2, 0],
        [0.33, -0.2, 0],
        [0.55, 0, 0],
      ],
      0.035,
      new T.MeshStandardMaterial({ color: 0x8a8f9c, emissive: 0xffc24a, emissiveIntensity: 0 }),
    );
  g.add(glass, glow, thin);
  g.scale.setScalar(size);
  g.position.set(x, y, 0);
  S.scene.add(g);
  return {
    g,
    set(level) {
      const k = Math.min(Math.pow(Math.max(level, 0), 0.6), 1.5);
      glass.material.emissiveIntensity = k * 0.7;
      thin.material.emissiveIntensity = k * 3;
      glow.visible = k > 0.02;
      glow.material.opacity = Math.min(1, k);
      glow.scale.set(0.8 + 1.8 * k, 0.8 + 1.8 * k, 1);
    },
  };
};
// a cell lying on its side, its + end (the bump) to the right; flip(true) turns it round
const n38Cell = (S, [x, y]) => {
  const { T } = S,
    g = new T.Group(),
    silver = simMat(T, 0xd8dbe2, 0.3, { metalness: 0.6 });
  g.add(
    simShape(T, new T.CylinderGeometry(0.42, 0.42, 1.5, 24).rotateZ(Math.PI / 2), 0xd9482b, [0, 0, 0]),
    simShape(T, new T.CylinderGeometry(0.43, 0.43, 0.3, 24).rotateZ(Math.PI / 2), 0x2b2f3a, [-0.6, 0, 0]),
    simAt(new T.Mesh(new T.CylinderGeometry(0.17, 0.17, 0.24, 16).rotateZ(Math.PI / 2), silver), 0.87, 0, 0),
  );
  g.position.set(x, y, 0);
  S.scene.add(g);
  return { g, flip: (on) => (g.rotation.y = on ? Math.PI : 0) };
};
// a button that plays a slider along by itself, to its end and no further (left out for a child who asked for less motion)
const n38Play = (S, slider, from, to, perSecond) => {
  const state = { on: false, at: from },
    [bt] = S.buttons([
      [
        "Play",
        (b) => {
          state.on = !state.on;
          b.textContent = state.on ? "Stop" : "Play";
          if (state.on && state.at >= to) state.at = from;
        },
      ],
    ]);
  if (S.calm) bt.style.display = "none";
  S.frame((dt) => {
    if (!state.on) return;
    state.at = Math.min(to, state.at + dt * perSecond);
    slider.set(state.at);
    if (state.at >= to) (state.on = false), (bt.textContent = "Play");
  });
  return (v) => (state.at = v);
};
// the view: the loop sits in the top two thirds, names sized for the distance
const n38View = (S, dist, height = 0.6) => {
  S.camera.position.set(0, height, dist);
  S.orbit.target.set(0, 0, 0);
  S.orbit.minDistance = dist * 0.6;
  S.orbit.maxDistance = dist * 1.25;
  life4Lift(S);
};
// words with a number in them: 0.3 → "0.30"
const n38Num = (v, digits = 2) => (+v).toFixed(digits);

// ---------- electricity: cells and bulbs ----------
SIMS["cells-bulbs-count"] = {
  title: "Batteries and bulbs: how bright?",
  run(S) {
    const { T } = S,
      loop = [
        [-4.6, 1.35],
        [4.6, 1.35],
        [4.6, -1.35],
        [-4.6, -1.35],
      ],
      walk = n38Walk(T, loop),
      wire = n38Wire(S),
      flow = n38Flow(S, 42, 0xffe27a, 0.12),
      cellX = [-3.2, -1.45, 0.3],
      cells = cellX.map((x) => n38Cell(S, [x, 1.35])),
      bulbs = [n38Bulb(S, [0, -1.35]), n38Bulb(S, [1.7, -1.35])],
      names = cellX.map((x, i) => life4Name(S, `battery ${i + 1}`, [x, 2.45], 0.6)),
      plus = cellX.map((x) => S.label("+", [x + 1.1, 1.95, 0], 0.7)),
      minus = cellX.map((x) => S.label("−", [x - 1.0, 0.7, 0], 0.7)),
      bulbNames = [life4Name(S, "bulb", [0, -0.45], 0.6), life4Name(S, "bulb 2", [1.7, -0.45], 0.6)],
      volts = life4Name(S, "", [-1.4, 0.2], 0.6),
      amps = life4Name(S, "", [2.3, 0.2], 0.6);
    wire.userData.lay(loop);
    flow.dots.material.emissive = new T.Color(0x886600);
    let n = 2,
      nb = 1,
      flips = [false, false, false],
      phase = 0,
      speed = 0;
    const turn = S.buttons(cellX.map((_, i) => [`Swap ends ${i + 1}`, () => ((flips[i] = !flips[i]), draw())])),
      draw = () => {
        const net = flips.slice(0, n).reduce((a, f) => a + (f ? -1 : 1), 0),
          push = net * 1.5,
          amp = Math.abs(push) / (10 * nb),
          level = (amp / 0.3) ** 2,
          x = nb === 1 ? [0] : [-1.7, 1.7];
        cells.forEach((c, i) => ((c.g.visible = i < n), c.flip(flips[i])));
        names.forEach((t, i) => (t.visible = i < n));
        plus.forEach((t, i) => ((t.visible = i < n), (t.position.x = cellX[i] + (flips[i] ? -1.1 : 1.1))));
        minus.forEach((t, i) => ((t.visible = i < n), (t.position.x = cellX[i] + (flips[i] ? 1.0 : -1.0))));
        turn.forEach((b, i) => (b.disabled = i >= n));
        bulbs.forEach((b, i) => {
          b.g.visible = i < nb;
          b.g.position.x = x[i] ?? 0;
          bulbNames[i].visible = i < nb;
          bulbNames[i].position.x = x[i] ?? 0;
          b.set(level);
        });
        bulbNames[0].userData.set(nb === 1 ? "bulb" : "bulb 1");
        speed = Math.sign(net) * amp;
        flow.draw(walk, phase);
        volts.userData.set(net === 0 ? "0 volts: pushes cancel" : `${n38Num(Math.abs(push), 1)} volts of push`);
        amps.userData.set(`${n38Num(amp)} amps of flow`);
        S.say(
          net === 0
            ? "The batteries push against each other, so the push is 0 volts. Nothing flows and the bulb stays dark."
            : `${n38Num(Math.abs(push), 1)} volts push ${n38Num(amp)} amps through ${nb === 1 ? "the bulb" : "both bulbs"}. ${level > 2 ? "Too bright: a small bulb could burn out!" : level > 0.9 ? "It glows well." : "It glows dimly."} The dots are a picture of the flow.`,
        );
      };
    S.slider("Batteries in a row", [1, 3, 2, 1], "", (v) => ((n = v), draw()));
    S.slider("Bulbs in a row", [1, 2, 1, 1], "", (v) => ((nb = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      phase += dt * speed * 0.35;
      flow.draw(walk, phase);
    });
    n38View(S, 12.5);
  },
};

// ---------- electricity: what moves in the wire ----------
SIMS["wire-crawl"] = {
  title: "The switch: light at once, charges crawl",
  run(S) {
    const { T, scene } = S,
      loop = [
        [-4.6, 1.35],
        [4.6, 1.35],
        [4.6, -1.35],
        [-4.6, -1.35],
      ],
      walk = n38Walk(T, loop),
      wire = n38Wire(S),
      flow = n38Flow(S, 72, 0x5ac8fa, 0.095),
      bulb = n38Bulb(S, [0, -1.35]),
      lever = new T.Group(),
      pin = simMat(T, 0xd9b45a, 0.4, { metalness: 0.5 }),
      one = new T.Mesh(new T.SphereGeometry(0.17, 14, 10), new T.MeshBasicMaterial({ color: 0xffd23f })),
      cur = simArrow(S, 0xffe27a, 0.06),
      elec = simArrow(S, 0x5ac8fa, 0.06),
      tags = {
        cell: life4Name(S, "cell", [-2.6, 2.35], 0.6),
        plus: S.label("+", [-1.55, 1.95, 0], 0.7),
        bulb: life4Name(S, "bulb", [0, -0.45], 0.6),
        sw: life4Name(S, "switch", [2.7, 0.65], 0.6),
        cur: life4Name(S, "current arrow", [0.2, 2.35], 0.6),
        elec: life4Name(S, "electrons go this way", [0.2, 0.15], 0.6),
        one: life4Name(S, "one electron", [0, 0], 0.55),
        real: life4Name(S, "", [0, -2.45], 0.75),
      };
    wire.userData.lay(loop);
    n38Cell(S, [-2.6, 1.35]);
    lever.add(simRod(T, [0, 0, 0], [1, 0, 0], 0.06, pin));
    lever.position.set(2.2, 1.35, 0);
    scene.add(
      lever,
      one,
      simAt(new T.Mesh(new T.SphereGeometry(0.13, 12, 8), pin), 2.2, 1.35, 0),
      simAt(new T.Mesh(new T.SphereGeometry(0.13, 12, 8), pin), 3.2, 1.35, 0),
    );
    let closed = true,
      push = 1,
      phase = 0.4,
      since = 8,
      speed = 0;
    const draw = (t = 0) => {
      const lit = closed ? push : 0;
      lever.rotation.z = closed ? 0 : 0.95;
      bulb.set(lit * 1.1);
      speed = closed ? push * 0.012 : 0;
      cur.set(-1, 2.0, 0, closed ? 2.4 : 0, 0, 0);
      elec.set(1.2, 0.75, 0, closed ? -2.4 : 0, 0, 0);
      tags.cur.visible = tags.elec.visible = closed;
      flow.draw(walk, phase, 0.11, t);
      const gap = flow.dots.userData;
      if (!closed)
        for (let i = 0; i < 72; i++) {
          const p = walk.at(phase + i / 72);
          if (p.y > 1 && p.x > 2.2 && p.x < 3.2) gap.put(i, 0, -99, 0, 0.001);
        }
      gap.done();
      const p = walk.at(phase);
      one.position.set(p.x, p.y, 0.05);
      tags.one.position.set(p.x, p.y + (p.y > 0 ? 0.65 : -0.65), 0);
      tags.real.userData.set(closed ? `Real wire: ${n38Num(0.02 * push * since, 1)} mm in ${Math.round(since)} s` : "");
      S.say(
        closed
          ? "The switch is closed and the bulb lit at once. Each electron only crawls along, but all of them start together."
          : "The switch is open. The electrons still buzz about, but they do not flow, and the bulb is dark.",
      );
    };
    S.toggle("Switch closed", true, (on) => {
      closed = on;
      since = on && S.calm ? 8 : 0;
      draw();
    });
    S.slider("Push of the batteries", [1, 3, 1, 1], "", (v) => ((push = v), draw()));
    S.frame((dt, t) => {
      if (S.calm) return;
      phase -= dt * speed;
      since += closed ? dt : 0;
      draw(t);
    });
    n38View(S, 12.5);
  },
};

// ---------- electricity: a circuit and its drawing ----------
// a circuit seen two ways: the real loop above (its wires can be bent about) and its drawing below, with one gold dot to trace
// both with. The loop runs along the top (cell, switch), down, and back along the bottom (bulbs)
SIMS["circuit-twins"] = {
  title: "A circuit and its drawing",
  run(S) {
    const { T, scene } = S,
      W = 3.8,
      TOP = 2.2,
      BOT = 0.2,
      corners = [
        [-W, TOP],
        [W, TOP],
        [W, BOT],
        [-W, BOT],
      ],
      clean = n38Walk(T, corners),
      wire = n38Wire(S),
      bulbs = [n38Bulb(S, [0, BOT], 0.8), n38Bulb(S, [1.3, BOT], 0.8)],
      lever = new T.Group(),
      pin = simMat(T, 0xd9b45a, 0.4, { metalness: 0.5 }),
      mark = new T.Mesh(new T.SphereGeometry(0.2, 14, 10), new T.MeshBasicMaterial({ color: 0xffd23f })),
      sheet = simSheet(T, 8.6, 3, 640, true),
      sheetPx = 640 / 8.6,
      tags = {
        cell: life4Name(S, "cell", [-1.9, 1.3], 0.55),
        sw: life4Name(S, "switch", [1.9, 1.3], 0.55),
        bulb: life4Name(S, "bulb", [0, 0.85], 0.55),
        real: life4Name(S, "the real thing", [-5.9, 1.2], 0.55),
        draw: life4Name(S, "its drawing", [-5.9, -1.9], 0.55),
        here: life4Name(S, "", [0, 0], 0.55),
      };
    // wires: an envelope keeps the bends away from the parts
    const total = clean.total,
      partsU = () => [(W - 1.9) / total, (W + 1.9) / total, ...(two ? [0.627, 0.694] : [0.694])],
      calm = (u) => {
        const near = Math.min(...partsU().map((c) => Math.min(Math.abs(u - c), 1 - Math.abs(u - c))));
        return simClamp((near - 0.05) / 0.04);
      },
      bent = (u) => {
        const p = clean.at(u).clone(),
          e = calm(u) * (messy ? 1 : 0);
        return p.add(new T.Vector3(0, 0.3 * Math.sin(u * 37) * e, 0.9 * Math.sin(u * 23 + 1) * e));
      };
    n38Cell(S, [-1.9, TOP]);
    lever.add(simRod(T, [0, 0, 0], [1, 0, 0], 0.06, pin));
    lever.position.set(1.4, TOP, 0);
    scene.add(
      lever,
      mark,
      sheet.mesh,
      simAt(new T.Mesh(new T.SphereGeometry(0.13, 12, 8), pin), 1.4, TOP, 0),
      simAt(new T.Mesh(new T.SphereGeometry(0.13, 12, 8), pin), 2.4, TOP, 0),
    );
    sheet.mesh.position.set(0, -1.9, 0);
    let closed = true,
      two = false,
      messy = false,
      at = 0.1;
    const px = (x) => 320 + x * sheetPx,
      py = (y) => sheet.H / 2 - (y - (TOP + BOT) / 2) * sheetPx,
      // the drawing: straight lines, a symbol for each part
      paint = () => {
        const g = sheet.g,
          y1 = py(TOP),
          y2 = py(BOT);
        g.clearRect(0, 0, sheet.W, sheet.H);
        g.lineCap = "round";
        g.lineWidth = 5;
        g.strokeStyle = "#e6ebf5";
        g.fillStyle = "#e6ebf5";
        g.font = "600 34px sans-serif";
        g.textAlign = "center";
        const line = (xa, ya, xb, yb) => (
            g.beginPath(), g.moveTo(px(xa), py(ya)), g.lineTo(px(xb), py(yb)), g.stroke()
          ),
          bulbX = two ? [0, 1.3] : [0];
        // top: cell at -1.9 (long line is +), switch at 1.4 to 2.4
        line(-W, TOP, -2.15, TOP);
        line(-1.65, TOP, 1.4, TOP);
        g.lineWidth = 8;
        g.beginPath();
        g.moveTo(px(-2.15), y1 - 12);
        g.lineTo(px(-2.15), y1 + 12);
        g.stroke();
        g.lineWidth = 5;
        g.beginPath();
        g.moveTo(px(-1.65), y1 - 24);
        g.lineTo(px(-1.65), y1 + 24);
        g.stroke();
        g.beginPath();
        g.arc(px(1.4), y1, 5, 0, 7);
        g.arc(px(2.4), y1, 5, 0, 7);
        g.fill();
        g.beginPath();
        g.moveTo(px(1.4), y1);
        g.lineTo(px(closed ? 2.4 : 2.25), closed ? y1 : y1 - 34);
        g.stroke();
        line(2.4, TOP, W, TOP);
        line(W, TOP, W, BOT);
        line(-W, TOP, -W, BOT);
        // bottom: bulbs drawn as a circle with a cross
        const xs = [-W, ...bulbX.flatMap((x) => [x - 0.34, x + 0.34]), W].sort((a, b) => a - b);
        for (let i = 0; i < xs.length; i += 2) line(xs[i], BOT, xs[i + 1], BOT);
        bulbX.forEach((x) => {
          g.beginPath();
          g.arc(px(x), y2, 0.34 * sheetPx, 0, 7);
          g.stroke();
          const r = 0.34 * sheetPx * 0.7;
          g.beginPath();
          g.moveTo(px(x) - r, y2 - r);
          g.lineTo(px(x) + r, y2 + r);
          g.moveTo(px(x) - r, y2 + r);
          g.lineTo(px(x) + r, y2 - r);
          g.stroke();
        });
        g.fillText("cell", px(-1.9), y1 + 64);
        g.fillText("switch", px(1.9), y1 + 64);
        g.fillText(two ? "bulbs" : "bulb", px(two ? 0.65 : 0), y2 - 52);
        // the gold dot on the drawing: the same part of the loop as on the real one
        const q = clean.at(at);
        g.fillStyle = "#ffd23f";
        g.beginPath();
        g.arc(px(q.x), py(q.y), 12, 0, 7);
        g.fill();
        sheet.done();
      },
      draw = () => {
        const u = partsU();
        wire.userData.lay(Array.from({ length: 90 }, (_, i) => bent(i / 90).toArray()));
        lever.rotation.z = closed ? 0 : 0.95;
        bulbs[1].g.visible = two;
        bulbs.forEach((b) => b.set(closed ? (two ? 0.5 : 1) : 0));
        tags.bulb.userData.set(two ? "bulbs" : "bulb");
        tags.bulb.position.x = two ? 0.65 : 0;
        mark.position.copy(bent(at));
        const name = u
          .map((c, i) => [Math.min(Math.abs(at - c), 1 - Math.abs(at - c)), ["cell", "switch", "bulb", "bulb"][i]])
          .sort((a, b) => a[0] - b[0])[0];
        tags.here.userData.set(name[0] < 0.045 ? `now at: ${name[1]}` : "now: along a wire");
        tags.here.position.set(5.5, 1.2, 0);
        paint();
        S.say(
          (closed
            ? "Slide to follow the loop on both pictures. "
            : "The switch is open: both pictures have a gap, so the loop is broken. ") +
            (messy
              ? "The wires are bent about, but the drawing is the same."
              : "The drawing keeps only what is joined to what."),
        );
      };
    S.slider("Follow the loop", [0, 1, 0.1, 0.01], "", (v) => ((at = v), draw()));
    S.toggle("Switch closed", true, (on) => ((closed = on), draw()));
    S.toggle("Two bulbs", false, (on) => ((two = on), draw()));
    S.toggle("Bend the wires", false, (on) => ((messy = on), draw()));
    n38View(S, 13);
  },
};

// ---------- electricity: pictures that help, and where they go wrong ----------
SIMS["water-rope-loops"] = {
  title: "Water loop and rope loop: right and wrong",
  run(S) {
    const { T, scene } = S,
      loop = [
        [-4.4, 1.5],
        [4.4, 1.5],
        [4.4, -1.5],
        [-4.4, -1.5],
      ],
      walk = n38Walk(T, loop),
      water = new T.Group(),
      rope = new T.Group(),
      pipeMat = simMat(T, 0x7fc4ff, 0.2, { transparent: true, opacity: 0.3, depthWrite: false }),
      ropeMat = simMat(T, 0x9a6b3c, 0.8),
      wf = n38Flow(S, 36, 0x2f8fff, 0.14),
      rf = n38Flow(S, 30, 0xf2c94c, 0.1),
      wheel = new T.Group(),
      handWheel = new T.Group(),
      block = simShape(T, new T.BoxGeometry(1.1, 0.6, 0.7), 0x8a8f9c, [0, -1.5, 0]),
      tag = (text, x, y) => life4Name(S, text, [x, y, 0], 0.6),
      info = {
        water: {
          good: ["Right: all at once", "Right: same flow"],
          bad: ["Wrong: pipes leak", "Wrong: not water"],
          say: "The pump pushes and all the water moves together, like the charges in a wire.",
        },
        rope: {
          good: ["Right: all at once", "Right: warms up"],
          bad: ["Wrong: no hands", "Wrong: no branches"],
          say: "The hand wheel pulls and the whole rope loop moves at once, rubbing the rough block.",
        },
      },
      good = [tag("", -2.1, 2.7), tag("", 2.4, 2.7)],
      bad = [tag("", -2.1, -2.7), tag("", 2.4, -2.7)],
      names = {
        water: [tag("pump (the battery)", -2.4, 0.3), tag("paddle (the bulb)", 0, -0.55)],
        rope: [tag("hand wheel (the battery)", -2.4, 0.3), tag("rough block (the bulb)", 0, -0.55)],
      };
    for (let i = 0; i < 4; i++) {
      const a = loop[i],
        b = loop[(i + 1) % 4];
      water.add(
        simRod(T, [...a, 0], [...b, 0], 0.34, pipeMat),
        simAt(new T.Mesh(new T.SphereGeometry(0.34, 12, 8), pipeMat), ...a),
      );
      rope.add(
        simRod(T, [...a, 0], [...b, 0], 0.06, ropeMat),
        simAt(new T.Mesh(new T.SphereGeometry(0.06, 8, 6), ropeMat), ...a),
      );
    }
    water.add(simShape(T, new T.BoxGeometry(0.9, 1.4, 0.9), 0xe8663d, [-4.4, 0, 0]));
    for (let i = 0; i < 4; i++) wheel.add(simShape(T, new T.BoxGeometry(0.85, 0.16, 0.5), 0xf2c94c, [0, 0, 0]));
    wheel.children.forEach((b, i) => (b.rotation.z = (i * Math.PI) / 4));
    wheel.position.set(0, -1.5, 0);
    water.add(wheel);
    handWheel.add(simShape(T, new T.CylinderGeometry(0.8, 0.8, 0.25, 24).rotateX(Math.PI / 2), 0xe8663d, [0, 0, 0]));
    handWheel.add(simShape(T, new T.SphereGeometry(0.16, 10, 8), 0x2b2f3a, [0.55, 0, 0.2]));
    handWheel.position.set(-4.4, 0, 0);
    rope.add(handWheel, block);
    scene.add(water, rope);
    let model = "water",
      push = 1,
      phase = 0,
      showBad = true;
    const draw = () => {
      const m = info[model];
      water.visible = model === "water";
      rope.visible = model === "rope";
      wf.dots.visible = model === "water";
      rf.dots.visible = model === "rope";
      block.material.color.setRGB(0.55 + 0.4 * (push / 2), 0.56 - 0.3 * (push / 2), 0.61 - 0.4 * (push / 2));
      good.forEach((t, i) => t.userData.set(m.good[i]));
      bad.forEach((t, i) => (t.userData.set(m.bad[i]), (t.visible = showBad)));
      Object.entries(names).forEach(([k, list]) => list.forEach((t) => (t.visible = k === model)));
      (model === "water" ? wf : rf).draw(walk, phase);
      S.say(`${m.say} ${showBad ? "Read what each picture gets wrong too." : ""}`);
    };
    S.buttons([
      ["Water loop", () => ((model = "water"), draw())],
      ["Rope loop", () => ((model = "rope"), draw())],
    ]);
    S.slider("Push", [0, 2, 1, 0.1], "", (v) => ((push = v), draw()));
    S.toggle("Show what is wrong", true, (on) => ((showBad = on), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      phase += dt * push * 0.05;
      wheel.rotation.z -= dt * push * 1.6;
      handWheel.rotation.z -= dt * push * 1.6;
      draw();
    });
    n38View(S, 13);
  },
};

// ---------- electricity: the fork test ----------
SIMS["fork-test-three"] = {
  title: "The fork test: current splits and joins",
  run(S) {
    const { T, scene } = S,
      X = [0.4, 2.9, 5.4],
      TOP = 1.6,
      BOT = -1.6,
      LEFT = -5.4,
      cell = n38Cell(S, [-3.8, TOP]),
      bulbA = n38Bulb(S, [-1.4, TOP], 0.9),
      branch = X.map((x) => n38Bulb(S, [x, 0], 0.9)),
      holder = X.map((x) => simShape(T, new T.CylinderGeometry(0.2, 0.2, 0.3, 12), 0x555b6b, [x, 0, 0])),
      top = n38Wire(S),
      bottom = n38Wire(S),
      rail = n38Wire(S),
      drops = X.map(() => n38Wire(S)),
      letters = ["B", "C", "D"],
      amps = X.map((x) => life4Name(S, "", [x, -0.95], 0.5)),
      names = X.map((x, i) => life4Name(S, `bulb ${letters[i]}`, [x, 0.9], 0.5)),
      main = life4Name(S, "", [-1.4, 2.65], 0.55),
      sum = life4Name(S, "", [0, -2.75], 0.55),
      active = [true, true, false],
      sec = [],
      addSec = (pts, flowOf, show = () => true) => {
        const w = n38Walk(T, pts, "line");
        sec.push({
          w,
          flow: n38Flow(S, Math.max(2, Math.round(w.total / 0.7)), 0xffe27a, 0.12),
          flowOf,
          show,
          phase: 0,
        });
      };
    let cells = 2,
      total = 0,
      each = 0;
    const after = (k) => active.filter((on, i) => on && i > k).length,
      last = () => (active[2] ? 2 : 1);
    life4Name(S, "bulb A", [-1.4, 0.95], 0.5);
    cell.flip(false);
    scene.add(...holder);
    addSec(
      [
        [-3.05, TOP],
        [X[0], TOP],
      ],
      () => total,
    );
    addSec(
      [
        [X[0], TOP],
        [X[1], TOP],
      ],
      () => each * after(0),
    );
    addSec(
      [
        [X[1], TOP],
        [X[2], TOP],
      ],
      () => each * after(1),
      () => active[2],
    );
    X.forEach((x, k) =>
      addSec(
        [
          [x, TOP],
          [x, BOT],
        ],
        () => (active[k] ? each : 0),
        () => k < 2 || active[2],
      ),
    );
    addSec(
      [
        [X[1], BOT],
        [X[0], BOT],
      ],
      () => each * after(0),
    );
    addSec(
      [
        [X[2], BOT],
        [X[1], BOT],
      ],
      () => each * after(1),
      () => active[2],
    );
    addSec(
      [
        [X[0], BOT],
        [LEFT, BOT],
        [LEFT, TOP],
        [-4.55, TOP],
      ],
      () => total,
    );
    const draw = () => {
      const n = active.filter(Boolean).length,
        push = cells * 1.5;
      total = n ? push / (5 + 5 / n) : 0;
      each = n ? total / n : 0;
      bulbA.set((total * total * 5) / 0.8);
      branch.forEach((b, i) => {
        b.g.visible = active[i];
        b.set(((each * each * 5) / 0.8) * (active[i] ? 1 : 0));
      });
      holder.forEach((h, i) => (h.visible = !active[i]));
      const lastX = X[last()];
      top.userData.lay(
        [
          [LEFT, TOP],
          [lastX, TOP],
        ],
        false,
      );
      bottom.userData.lay(
        [
          [LEFT, BOT],
          [lastX, BOT],
        ],
        false,
      );
      rail.userData.lay(
        [
          [LEFT, BOT],
          [LEFT, TOP],
        ],
        false,
      );
      drops.forEach(
        (d, i) => (
          (d.visible = i < 2 || active[2]),
          d.userData.lay(
            [
              [X[i], TOP],
              [X[i], BOT],
            ],
            false,
          )
        ),
      );
      names.forEach((t, i) => (t.visible = amps[i].visible = i < 2 || active[2] || false));
      amps.forEach((t, i) => t.userData.set(active[i] ? `${n38Num(each)} amps` : "no flow"));
      main.userData.set(`main: ${n38Num(total)} amps`);
      sum.userData.set(
        n
          ? `${n38Num(total)} = ${active
              .map((on, i) => on && n38Num(each))
              .filter(Boolean)
              .join(" + ")}`
          : "no way round: 0 amps",
      );
      sec.forEach((s) => {
        s.flow.dots.visible = s.show() && s.flowOf() > 0.001;
        s.flow.draw(s.w, s.phase);
      });
      S.say(
        n === 0
          ? "Every branch is open, so the flow has no way round. Screw a bulb in."
          : `The flow splits at the fork and joins again: the branch amps add up to the main amps. ${n === 1 ? "One branch takes all of it." : "More branches let more flow leave the batteries, so bulb A glows brighter."}`,
      );
    };
    S.toggle("Bulb B screwed in", true, (on) => ((active[0] = on), draw()));
    S.toggle("Bulb C screwed in", true, (on) => ((active[1] = on), draw()));
    S.toggle("Add branch D", false, (on) => ((active[2] = on), draw()));
    S.slider("Batteries in the row", [1, 3, 2, 1], "", (v) => ((cells = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      sec.forEach((s) => {
        s.phase += (dt * s.flowOf() * 2.7) / s.w.total;
        if (s.flow.dots.visible) s.flow.draw(s.w, s.phase);
      });
    });
    n38View(S, 14.5);
  },
};

// ---------- electricity: who obeys Ohm's law? ----------
// current (amps) for a push of v volts, one made-up but honest-shaped curve for each thing: the wire and salty water stay on
// a straight line, a hot bulb filament and an LED curve away
const N38_PARTS = [
  { id: "wire", name: "copper wire", color: "#ffd23f", amps: (v) => 0.15 * v },
  { id: "bulb", name: "bulb", color: "#ff8a5c", amps: (v) => 0.21 * Math.pow(v, 0.6) },
  {
    id: "led",
    name: "LED",
    color: "#7ee081",
    amps: (v) => 0.0625 * Math.log(1 + Math.exp((v - 1.8) / 0.25)),
    tag: [5.4, 0],
  },
  { id: "salt", name: "salty water", color: "#5ac8fa", amps: (v) => 0.07 * v },
];
SIMS["who-obeys-ohm"] = {
  title: "Who obeys Ohm's law?",
  run(S) {
    const { T, scene } = S,
      GW = 8,
      GH = 4.6,
      YMAX = 1.3,
      VMAX = 6,
      sheet = simSheet(T, 10.4, 6, 832, true),
      px = 832 / 10.4,
      gx = (v) => 1.3 * px + (v / VMAX) * GW * px,
      gy = (a) => 5.2 * px - (a / YMAX) * GH * px,
      tags = N38_PARTS.map((p) => life4Name(S, p.name, [0, 0, 0], 0.5)),
      on = [true, true, true, true];
    let volts = 3,
      focus = 0;
    scene.add(sheet.mesh);
    sheet.mesh.position.set(0.2, 0.2, 0);
    life4Name(S, "push (volts)", [0.4, -2.65, 0], 0.5);
    life4Name(S, "flow (amps)", [-4.9, 3.0, 0], 0.5);
    const worldY = (a) => 0.2 + (sheet.H / 2 - gy(Math.min(a, YMAX))) / px,
      draw = () => {
        const g = sheet.g;
        g.clearRect(0, 0, sheet.W, sheet.H);
        g.fillStyle = "rgba(8,14,32,.55)";
        g.fillRect(gx(0), gy(YMAX), GW * px, GH * px);
        g.strokeStyle = "rgba(230,235,245,.35)";
        g.fillStyle = "#e6ebf5";
        g.font = "600 28px sans-serif";
        g.textAlign = "center";
        g.lineWidth = 2;
        for (let v = 0; v <= VMAX; v += 2) {
          g.beginPath();
          g.moveTo(gx(v), gy(0));
          g.lineTo(gx(v), gy(YMAX));
          g.stroke();
          g.fillText(v, gx(v), gy(0) + 32);
        }
        g.textAlign = "right";
        for (let a = 0; a <= 1; a += 0.5) {
          g.beginPath();
          g.moveTo(gx(0), gy(a));
          g.lineTo(gx(VMAX), gy(a));
          g.stroke();
          g.fillText(a, gx(0) - 8, gy(a) + 10);
        }
        N38_PARTS.forEach((p, i) => {
          if (!on[i]) return;
          g.strokeStyle = p.color;
          g.lineWidth = i === focus ? 9 : 5;
          g.beginPath();
          for (let k = 0; k <= 60; k++) {
            const v = (k / 60) * VMAX;
            k ? g.lineTo(gx(v), gy(Math.min(p.amps(v), YMAX))) : g.moveTo(gx(v), gy(p.amps(v)));
          }
          g.stroke();
          g.fillStyle = p.color;
          g.beginPath();
          g.arc(gx(volts), gy(Math.min(p.amps(volts), YMAX)), 13, 0, 7);
          g.fill();
        });
        g.strokeStyle = "#fff";
        g.lineWidth = 2;
        g.setLineDash([8, 8]);
        g.beginPath();
        g.moveTo(gx(volts), gy(0));
        g.lineTo(gx(volts), gy(YMAX));
        g.stroke();
        g.setLineDash([]);
        sheet.done();
        // each name sits at the right-hand end of its line (those close in height are pushed apart)
        let floor = 99;
        N38_PARTS.map((p, i) => [i, worldY(p.amps(VMAX))])
          .sort((x, y) => y[1] - x[1])
          .forEach(([i, y]) => {
            floor = Math.min(y, floor - 0.6);
            tags[i].visible = on[i];
            tags[i].position.set(5.5, floor, 0);
          });
        const p = N38_PARTS[focus],
          a = p.amps(volts),
          straight = p.id === "wire" || p.id === "salt";
        S.say(
          `${p.name[0].toUpperCase() + p.name.slice(1)} at ${volts} volts: ${n38Num(a)} amps. ${straight ? "Its line is straight: twice the push gives twice the flow. It follows Ohm's law." : p.id === "led" ? "Nothing flows until about 2 volts, then it climbs. A bent line: not Ohm's law." : "Its line bends because the hot thin wire resists more. Not Ohm's law."}`,
        );
      };
    S.slider("Push", [0, 6, 3, 0.1], " V", (v) => ((volts = v), draw()));
    S.buttons(N38_PARTS.map((p, i) => [p.name, () => ((focus = i), (on[i] = true), draw())]));
    S.toggle("Show all four", true, (all) => {
      on.fill(all);
      on[focus] = true;
      draw();
    });
    n38View(S, 13);
  },
};

// ---------- electricity: two doors, one queue ----------
SIMS["cups-more-doors"] = {
  title: "Cups: more doors, faster flow",
  run(S) {
    const { T, scene } = S,
      R = 1.2,
      H = 2.4,
      BASE = 0.4,
      HOLE = 0.65,
      TABLE = -1.2,
      CX = [-4.4, 0, 4.4],
      glass = new T.MeshStandardMaterial({
        color: 0xdff1ff,
        transparent: true,
        opacity: 0.2,
        roughness: 0.1,
        side: T.DoubleSide,
        depthWrite: false,
      }),
      water = CX.map((x) =>
        simShape(T, new T.CylinderGeometry(R * 0.97, R * 0.97, 1, 24), 0x2f8fff, [x, BASE, 0], {
          transparent: true,
          opacity: 0.7,
        }),
      ),
      drops = new T.InstancedMesh(new T.SphereGeometry(0.1, 8, 6), simMat(T, 0x5ab0ff, 0.3), 30),
      m = new T.Matrix4(),
      holeAngles = [[0], [-0.5, 0.5], [-0.7, 0, 0.7]],
      left = CX.map((x) => life4Name(S, "", [x, -1.85, 0], 0.5));
    drops.frustumCulled = false;
    CX.forEach((x, i) => life4Name(S, `${i + 1} hole${i ? "s" : ""}`, [x, 3.0, 0], 0.55));
    CX.forEach((x, i) => {
      scene.add(
        simAt(new T.Mesh(new T.CylinderGeometry(R, R * 0.92, H, 28, 1, true), glass), x, BASE + H / 2, 0),
        simShape(T, new T.CylinderGeometry(R * 0.92, R * 0.92, 0.1, 28), 0x9fb4d0, [x, BASE - 0.05, 0]),
      );
      holeAngles[i].forEach((a) =>
        scene.add(
          simShape(T, new T.CircleGeometry(0.11, 12), 0x0b1226, [
            x + R * Math.sin(a) * 0.99,
            HOLE,
            R * Math.cos(a) * 0.99,
          ]),
        ),
      );
    });
    scene.add(...water, drops, simShape(T, new T.BoxGeometry(13, 0.2, 3.4), 0x4a3b2e, [0, TABLE - 0.1, 0.4]));
    life4Name(S, "water jet", [-2.2, 0.2, 0], 0.5);
    life4Name(S, "A wire is not a pipe", [0, -2.75, 0], 0.45);
    let time = 1.5,
      size = 1,
      clock = 0;
    const levelOf = (n) => Math.pow(Math.max(0, 1 - (0.1 * n * size * time) / 1), 2),
      draw = () => {
        const lv = [1, 2, 3].map(levelOf);
        CX.forEach((x, i) => {
          const h = Math.max(0.001, lv[i] * (H - 0.25));
          water[i].scale.y = h;
          water[i].position.y = BASE + h / 2;
          water[i].visible = lv[i] > 0.002;
          left[i].userData.set(
            lv[i] > 0.002 ? `${Math.round(lv[i] * 100)}% left` : `empty after ${n38Num(10 / ((i + 1) * size), 1)} s`,
          );
        });
        let k = 0;
        CX.forEach((x, i) =>
          holeAngles[i].forEach((a) => {
            const v = 0.5 + 1.6 * Math.sqrt(lv[i]) * size;
            for (let d = 0; d < 5; d++, k++) {
              const tau = ((d / 5 + clock * 1.6) % 1) * 0.62;
              m.makeScale(1, 1, 1).setPosition(
                x + R * Math.sin(a) + Math.sin(a) * v * tau,
                lv[i] > 0.002 ? HOLE - 4.5 * tau * tau : -99,
                R * Math.cos(a) + Math.cos(a) * v * tau,
              );
              drops.setMatrixAt(k, m);
            }
          }),
        );
        for (; k < 30; k++) drops.setMatrixAt(k, m.makeScale(0.001, 0.001, 0.001).setPosition(0, -99, 0));
        drops.instanceMatrix.needsUpdate = true;
        S.say(
          `After ${n38Num(time, 1)} seconds: ${lv.map((l, i) => `${i + 1} hole${i ? "s" : ""} ${Math.round(l * 100)}% left`).join(", ")}. More ways out, faster flow: like more branches in a circuit.`,
        );
      };
    const slide = S.slider("Time passed", [0, 12, 1.5, 0.1], " s", (v) => ((time = v), draw())),
      sync = n38Play(S, slide, 0, 12, 1.5);
    S.slider("Hole size", [0.6, 1.6, 1, 0.1], "", (v) => ((size = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      sync(time);
      draw();
    });
    n38View(S, 13, 3.5);
  },
};

// ---------- energy: chains for a torch, a kettle and a marble ----------
// each chain: three steps in a row (name, colour), then the two places the energy ends up (name, share, colour), and a
// sentence for each stage
const N38_CHAINS = [
  {
    name: "Torch",
    steps: [
      ["Battery: stored", 0x9b6bff],
      ["Wires: electrical", 0xffd23f],
      ["Bulb: changes it", 0xff9f43],
    ],
    ends: [
      ["Light", 0.08, 0xfff3a0],
      ["Warmth", 0.92, 0xff6b3d],
    ],
    says: [
      "The battery holds stored energy. Nothing moves yet.",
      "The wires pass it on as electrical energy.",
      "The bulb changes it into two kinds of energy.",
      "A plain bulb gives a little light and a lot of warmth. It all adds up: none is lost.",
    ],
  },
  {
    name: "Kettle",
    steps: [
      ["Plug: electrical", 0xffd23f],
      ["Coil: changes it", 0xff9f43],
      ["Water: warming", 0x5ab0ff],
    ],
    ends: [
      ["Hot water", 0.85, 0xff6b3d],
      ["Warm air", 0.15, 0xc9ccd4],
    ],
    says: [
      "The plug brings electrical energy to the kettle.",
      "The coil changes it into heat.",
      "The hot coil heats the water.",
      "Most of the heat goes into the water, and some warms the kettle and the air. It all adds up.",
    ],
  },
  {
    name: "Marble",
    steps: [
      ["Up high: stored", 0x9b6bff],
      ["Rolling: movement", 0x4ac26b],
      ["Hits the floor", 0xc9ccd4],
    ],
    ends: [
      ["Sound", 0.1, 0x5ab0ff],
      ["Warmth", 0.9, 0xff6b3d],
    ],
    says: [
      "A marble held up high has stored energy.",
      "Rolling down, the stored energy becomes movement energy.",
      "The marble hits the floor and stops.",
      "Its movement became a little sound and mostly warmth, in the floor and the marble. It all adds up.",
    ],
  },
];
SIMS["energy-chain-three"] = {
  title: "Energy chains: torch, kettle, marble",
  run(S) {
    const { T, scene } = S,
      X = [-5.2, -2.2, 0.8],
      SPLIT = new T.Vector3(2.9, 0, 0),
      OUT = [new T.Vector3(5.2, 1.2, 0), new T.Vector3(5.2, -1.2, 0)],
      boxes = X.map((x) => simShape(T, new T.BoxGeometry(1.7, 1.2, 0.8), 0xffffff, [x, 0, 0])),
      endBoxes = OUT.map((o) => simShape(T, new T.BoxGeometry(1.1, 0.8, 0.6), 0xffffff, [o.x + 0.3, o.y, 0])),
      rods = Array.from({ length: 5 }, () => new T.Mesh(new T.CylinderGeometry(1, 1, 1, 10), simMat(T, 0xc9ccd4, 0.5))),
      packets = [0, 1].map(
        () => new T.Mesh(new T.SphereGeometry(1, 16, 12), new T.MeshBasicMaterial({ color: 0xffe27a })),
      ),
      stepTags = X.map((x) => life4Name(S, "", [x, 1.25, 0], 0.5)),
      endTags = OUT.map((o) => life4Name(S, "", [o.x + 0.3, o.y + (o.y > 0 ? 0.8 : -0.8), 0], 0.5)),
      mover = life4Name(S, "energy", [0, 0, 0], 0.5),
      a = new T.Vector3(),
      b = new T.Vector3();
    scene.add(...boxes, ...endBoxes, ...rods, ...packets);
    life4Name(S, "All of it is still there", [0, -2.5, 0], 0.5);
    let which = 0,
      at = 0,
      numbers = false;
    const draw = () => {
      const c = N38_CHAINS[which],
        main = Math.min(at / 0.6, 1),
        split = Math.max(0, (at - 0.6) / 0.4),
        packX = -5.2 + main * (SPLIT.x + 5.2),
        stage = at < 0.12 ? 0 : at < 0.4 ? 1 : at < 0.62 ? 2 : 3;
      boxes.forEach((bx, i) => {
        bx.material.color.set(c.steps[i][1]);
        bx.material.emissive.set(c.steps[i][1]);
        bx.material.emissiveIntensity = Math.abs(packX - X[i]) < 0.9 && split === 0 ? 0.9 : 0.05;
        stepTags[i].userData.set(c.steps[i][0]);
      });
      endBoxes.forEach((bx, i) => {
        bx.material.color.set(c.ends[i][2]);
        bx.scale.set(0.7 + c.ends[i][1] * 0.7, 0.5 + c.ends[i][1] * 0.8, 1);
        endTags[i].userData.set(numbers ? `${c.ends[i][0]} (${Math.round(c.ends[i][1] * 100)}%)` : c.ends[i][0]);
      });
      // the arrows: wide as the share of the energy they carry
      [
        [new T.Vector3(X[0] + 0.85, 0, 0), new T.Vector3(X[1] - 0.85, 0, 0), 1],
        [new T.Vector3(X[1] + 0.85, 0, 0), new T.Vector3(X[2] - 0.85, 0, 0), 1],
        [new T.Vector3(X[2] + 0.85, 0, 0), SPLIT, 1],
      ].forEach(([p, q, w], i) => (simLay(T, rods[i], p, q), (rods[i].scale.x = rods[i].scale.z = 0.14 * w)));
      OUT.forEach((o, i) => {
        simLay(T, rods[3 + i], SPLIT, o);
        rods[3 + i].scale.x = rods[3 + i].scale.z = Math.max(0.03, 0.14 * c.ends[i][1]);
      });
      const first = packets[0],
        second = packets[1];
      first.visible = true;
      second.visible = split > 0;
      if (split === 0) {
        first.position.set(packX, 0, 0.3);
        first.scale.setScalar(0.32);
      } else {
        a.lerpVectors(SPLIT, OUT[0], split);
        b.lerpVectors(SPLIT, OUT[1], split);
        first.position.copy(a).setZ(0.3);
        second.position.copy(b).setZ(0.3);
        first.scale.setScalar(0.12 + 0.2 * Math.sqrt(c.ends[0][1]));
        second.scale.setScalar(0.12 + 0.2 * Math.sqrt(c.ends[1][1]));
      }
      mover.position.set(first.position.x, first.position.y + 0.7, 0);
      mover.visible = split === 0;
      S.say(c.says[stage]);
    };
    S.buttons(N38_CHAINS.map((c, i) => [c.name, () => ((which = i), draw())]));
    const slide = S.slider("Follow the energy", [0, 1, 0.1, 0.01], "", (v) => ((at = v), draw())),
      sync = n38Play(S, slide, 0, 1, 0.12);
    S.toggle("Show shares (%)", false, (on) => ((numbers = on), draw()));
    S.frame(() => sync(at));
    n38View(S, 13);
  },
};

// ---------- energy: the marble relay ----------
SIMS["marble-relay-row"] = {
  title: "The marble relay: the share passed on",
  run(S) {
    const { T, scene } = S,
      XS = [-5.4, -3.4, -1.5, 0.4, 2.3, 4.2],
      STOP = [-4.7, -2.8, -0.9, 1, 2.9, 6],
      colors = [0xe8663d, 0x4fb0c6, 0xf2c94c, 0x8bc34a, 0xb388eb, 0xff8fb1],
      marbles = XS.map((x, i) => {
        const g = new T.Group();
        g.add(
          simShape(T, new T.SphereGeometry(0.65, 20, 14), colors[i], [0, 0, 0], { roughness: 0.2 }),
          simShape(T, new T.SphereGeometry(0.18, 10, 8), 0x2b2f3a, [0, 0.6, 0.12]),
        );
        g.position.set(x, 0, 0);
        return g;
      }),
      energy = life4Name(S, "", [0, 1.3, 0], 0.75),
      bucket = life4Name(S, "", [0, -1.9, 0], 0.8),
      state = { loss: 0.2, at: 0.35 };
    scene.add(...marbles, simShape(T, new T.BoxGeometry(14, 0.3, 1.2), 0x6a5a4a, [0, -0.8, 0]));
    life4Name(S, "first marble", [-5.2, 1.3, 0], 0.55);
    // the time each marble starts to roll, and how fast it goes
    const plan = () => {
      const keep = Math.sqrt(1 - state.loss);
      let t = 0;
      return XS.map((x, i) => {
        const v = 3 * Math.pow(keep, i),
          run = (STOP[i] - x) / v,
          row = { from: t, run, v, e: Math.round(100 * Math.pow(1 - state.loss, i)) };
        t += run;
        return row;
      });
    };
    const draw = () => {
      const rows = plan(),
        end = rows[5].from + rows[5].run,
        tt = state.at * end;
      let live = -1;
      marbles.forEach((m, i) => {
        const r = rows[i],
          k = simClamp((tt - r.from) / r.run),
          x = XS[i] + (STOP[i] - XS[i]) * k;
        m.position.x = x;
        m.rotation.z = -(x - XS[i]) / 0.65;
        if (tt >= r.from && (k < 1 || i === 5)) live = i;
      });
      const r = rows[Math.max(live, 0)];
      energy.visible = true;
      energy.position.x = marbles[Math.max(live, 0)].position.x;
      energy.userData.set(`energy ${r.e}`);
      bucket.userData.set(`warmth, sound: ${100 - r.e}`);
      S.say(
        state.loss === 0
          ? `Marble ${Math.max(live, 0) + 1} carries all 100 of the energy: each hit passes it on whole.`
          : `Marble ${Math.max(live, 0) + 1} carries ${r.e} of the first marble's 100. Each hit sent some to warmth and sound: ${100 - r.e} so far.`,
      );
    };
    const slide = S.slider("Roll along", [0, 1, 0.35, 0.01], "", (v) => ((state.at = v), draw())),
      sync = n38Play(S, slide, 0, 1, 0.25);
    S.slider("Lost at each hit", [0, 50, 20, 5], "%", (v) => ((state.loss = v / 100), draw()));
    S.frame(() => sync(state.at));
    n38View(S, 13);
  },
};

// ---------- energy: efficiencies multiply ----------
// a flat four-cornered shape through points [[x, y], …] (the three.js build has no ShapeGeometry)
const n38Poly = (T, pts) =>
  new T.BufferGeometry()
    .setAttribute(
      "position",
      new T.Float32BufferAttribute(
        pts.flatMap((p) => [p[0], p[1], 0]),
        3,
      ),
    )
    .setIndex([0, 1, 2, 0, 2, 3]);
SIMS["efficiency-links"] = {
  title: "Link by link: efficiencies multiply",
  run(S) {
    const { T, scene } = S,
      TOP = 1.9,
      X = [-5.6, -2.8, 0, 2.8],
      SCALE = 0.028,
      flat = (color, z) =>
        simAt(new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({ color, side: T.DoubleSide })), 0, 0, z),
      stages = X.map(() => flat(0xffb347, 0)),
      joins = [0, 1, 2].map(() => flat(0xf0a030, -0.01)),
      drops = [0, 1, 2].map(() => flat(0xe8663d, -0.02)),
      stageTags = X.map((x) => life4Name(S, "", [x + 0.9, TOP + 0.55, 0], 0.5)),
      dropTags = [0, 1, 2].map((i) => life4Name(S, "", [X[i] + 2.6, -2.45, 0], 0.5)),
      keep = [0.35, 0.9, 0.25];
    scene.add(...stages, ...joins, ...drops);
    const draw = () => {
      const e = [100];
      keep.forEach((k, i) => e.push(e[i] * k));
      X.forEach((x, i) => {
        simReshape(
          stages[i],
          n38Poly(T, [
            [x, TOP],
            [x + 1.8, TOP],
            [x + 1.8, TOP - e[i] * SCALE],
            [x, TOP - e[i] * SCALE],
          ]),
        );
        stageTags[i].userData.set(
          ["Coal: 100", "After station", "After wires", "Light"][i] + (i ? `: ${n38Num(e[i], e[i] < 10 ? 1 : 0)}` : ""),
        );
        stageTags[i].position.y = TOP + 0.55;
        if (i === 3) return;
        const a = x + 1.8,
          b = X[i + 1],
          hy = TOP - e[i] * SCALE,
          hn = TOP - e[i + 1] * SCALE;
        simReshape(
          joins[i],
          n38Poly(T, [
            [a, TOP],
            [b, TOP],
            [b, hn],
            [a, hy],
          ]),
        );
        simReshape(
          drops[i],
          n38Poly(T, [
            [a, hy],
            [b, hn],
            [b + 0.5, hn - 1.5],
            [a + 0.5, hy - 1.5],
          ]),
        );
        dropTags[i].userData.set(`heat lost: ${n38Num(e[i] - e[i + 1], e[i] - e[i + 1] < 10 ? 1 : 0)}`);
        dropTags[i].position.set(a + 1.0, Math.min(hn - 1.9, -1.2), 0);
      });
      S.say(
        `${n38Num(keep[0] * 100, 0)}% × ${n38Num(keep[1] * 100, 0)}% × ${n38Num(keep[2] * 100, 0)}% leaves ${n38Num(e[3], 1)} of the 100 as light. Make any one link better and the end gets better.`,
      );
    };
    S.slider("Power station keeps", [10, 60, 35, 1], "%", (v) => ((keep[0] = v / 100), draw()));
    S.slider("Wires keep", [60, 100, 90, 1], "%", (v) => ((keep[1] = v / 100), draw()));
    S.slider("Bulb keeps as light", [5, 90, 25, 1], "%", (v) => ((keep[2] = v / 100), draw()));
    life4Name(S, "Example numbers", [0, -3.0, 0], 0.45);
    n38View(S, 13);
  },
};

// ---------- energy: why things stop (friction makes warmth) ----------
SIMS["rub-warm-zoom"] = {
  title: "Rubbing warms: zoom into two surfaces",
  run(S) {
    const { T, scene } = S,
      FLOOR = -1,
      see = { transparent: true, opacity: 0.4, depthWrite: false },
      m = new T.Matrix4(),
      cold = new T.Color(0x6fa8dc),
      hot = new T.Color(0xff6b3d),
      floorTeeth = new T.InstancedMesh(new T.ConeGeometry(0.33, 1, 12), simMat(T, 0x8a8f9c, 0.6), 15),
      topTeeth = new T.InstancedMesh(new T.ConeGeometry(0.33, 1, 12).rotateX(Math.PI), simMat(T, 0xa7adbb, 0.6), 12),
      atomMat = simMat(T, 0x6fa8dc, 0.4),
      atoms = new T.InstancedMesh(new T.SphereGeometry(0.19, 10, 8), atomMat, 66),
      block = simShape(T, new T.BoxGeometry(9, 1.3, 1.2), 0xa7adbb, [0, 0, 0], see),
      ground = simShape(T, new T.BoxGeometry(10.4, 1.3, 1.2), 0x8a8f9c, [0, FLOOR - 0.65, 0], see),
      fill = new T.Mesh(new T.BoxGeometry(0.34, 1, 0.3), new T.MeshBasicMaterial({ color: 0x6fa8dc })),
      push = simArrow(S, 0xffe27a, 0.07),
      tags = {
        block: life4Name(S, "moving block", [0, 2.3, 0], 0.55),
        ground: life4Name(S, "floor", [-4.4, -2.8, 0], 0.55),
        bumps: life4Name(S, "rough bumps", [3.9, -0.1, 0], 0.5),
        atoms: life4Name(S, "atoms (not to scale)", [0.8, -2.8, 0], 0.5),
        therm: life4Name(S, "warmth", [6.2, 2.5, 0], 0.5),
        push: life4Name(S, "rub this way", [-2.4, 2.6, 0], 0.5),
      };
    floorTeeth.frustumCulled = atoms.frustumCulled = topTeeth.frustumCulled = false;
    scene.add(
      block,
      ground,
      floorTeeth,
      topTeeth,
      atoms,
      simShape(T, new T.BoxGeometry(0.7, 3.1, 0.4), 0xd7deea, [6.2, 0.6, -0.05]),
      simAt(fill, 6.2, -0.8, 0.1),
    );
    let rough = 0.6,
      secs = 6,
      clock = 0;
    const draw = () => {
      const h = 0.1 + 0.6 * rough,
        heat = 1 - Math.exp(-secs * rough * 0.22),
        under = FLOOR + 1.4 * h,
        slide = S.calm ? 0.35 : 0.9 * Math.sin(clock * 3),
        jig = 0.01 + 0.12 * heat;
      for (let i = 0; i < 15; i++)
        floorTeeth.setMatrixAt(i, m.makeScale(1, h, 1).setPosition(-4.9 + i * 0.7, FLOOR + h / 2, 0));
      for (let i = 0; i < 12; i++)
        topTeeth.setMatrixAt(i, m.makeScale(1, h, 1).setPosition(-3.55 + slide + i * 0.7, under - h / 2, 0));
      block.position.set(slide, under + 0.65, 0);
      let k = 0;
      const at = (x, y, i) => {
        atoms.setMatrixAt(
          k++,
          m
            .makeScale(1, 1, 1)
            .setPosition(
              x + jig * Math.sin(clock * 9 + i * 2.1),
              y + jig * Math.sin(clock * 8 + i * 1.3),
              jig * Math.sin(clock * 7 + i * 3.7),
            ),
        );
      };
      for (let i = 0; i < 15; i++)
        [FLOOR - 0.3, FLOOR - 0.75, FLOOR - 1.1]
          .slice(0, 2)
          .forEach((y, r) => at(-4.9 + i * 0.7 + r * 0.35, y, i + r * 15));
      for (let i = 0; i < 12; i++)
        [under + 0.3, under + 0.75, under + 1.1]
          .slice(0, 2)
          .forEach((y, r) => at(-3.9 + slide + i * 0.7 + r * 0.35, y, i + r * 12 + 40));
      for (; k < 66; k++) atoms.setMatrixAt(k, m.makeScale(0.001, 0.001, 0.001));
      [floorTeeth, topTeeth, atoms].forEach((o) => (o.instanceMatrix.needsUpdate = true));
      const col = cold.clone().lerp(hot, heat);
      atomMat.color.copy(col);
      fill.material.color.copy(col);
      fill.scale.y = 0.3 + 2.2 * heat;
      fill.position.y = -0.85 + (0.3 + 2.2 * heat) / 2;
      push.set(-1.2, under + 1.7, 0, 2.4, 0, 0);
      tags.block.position.y = under + 2.2;
      S.say(
        heat < 0.25
          ? "Smooth or short rubbing: the bumps catch little, so the surfaces stay cool."
          : "The bumps catch and shake the atoms in both surfaces. Movement energy becomes warmth, so both get warmer.",
      );
    };
    S.slider("Roughness", [0.1, 1, 0.6, 0.05], "", (v) => ((rough = v), draw()));
    const time = S.slider("Rubbing for", [0, 20, 6, 0.5], " s", (v) => ((secs = v), draw())),
      sync = n38Play(S, time, 0, 20, 2.5);
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      sync(secs);
      draw();
    });
    n38View(S, 14);
  },
};

// ---------- electricity: a dimmer dial ----------
SIMS["dimmer-dial"] = {
  title: "A dimmer: more wire, less flow",
  run(S) {
    const { T, scene } = S,
      L0 = -4.4,
      L1 = 2.0,
      COIL_Y = -1.5,
      cell = n38Cell(S, [-2.5, 1.7]),
      bulb = n38Bulb(S, [5, 0], 1),
      wire = n38Wire(S),
      contact = n38Wire(S, 0xd9b45a, 0.09),
      left = n38Wire(S),
      used = new T.Mesh(
        new T.BufferGeometry(),
        new T.MeshStandardMaterial({
          color: 0xd98a3d,
          roughness: 0.4,
          metalness: 0.5,
          emissive: 0xff5a14,
          emissiveIntensity: 0,
        }),
      ),
      spare = new T.Mesh(new T.BufferGeometry(), simMat(T, 0x6b6f7a, 0.5, { metalness: 0.4 })),
      flow = n38Flow(S, 36, 0xffe27a, 0.12),
      knob = simShape(T, new T.SphereGeometry(0.2, 14, 10), 0xd9b45a, [0, -1.85, 0]),
      tags = {
        cell: life4Name(S, "cell", [-2.5, 2.7, 0], 0.55),
        bulb: life4Name(S, "bulb", [3.6, 0.1, 0], 0.55),
        coil: life4Name(S, "coil of thin wire", [0.2, -0.45, 0], 0.5),
        contact: life4Name(S, "sliding contact", [0, -3.1, 0], 0.5),
        used: life4Name(S, "flow goes here", [0, 0, 0], 0.5),
        amps: life4Name(S, "", [0.5, 0.75, 0], 0.55),
      };
    cell.flip(false);
    scene.add(used, spare, knob);
    left.userData.lay(
      [
        [-5, 1.7],
        [-5, COIL_Y],
        [L0, COIL_Y],
      ],
      false,
    );
    let frac = 0.3,
      phase = 0,
      speed = 0,
      walk = null;
    const helix = (a, b) => {
        const turns = Math.max(2, Math.round(((b - a) / (L1 - L0)) * 16)),
          n = turns * 9;
        return simPipe(
          T,
          Array.from({ length: n + 1 }, (_, i) => {
            const x = a + ((b - a) * i) / n,
              th = (i / 9) * Math.PI * 2;
            return [x, COIL_Y + 0.35 * Math.sin(th), 0.35 * Math.cos(th)];
          }),
          0.05,
          n,
        );
      },
      draw = () => {
        const xc = L0 + frac * (L1 - L0),
          rc = 30 * frac,
          amp = 3 / (10 + rc),
          heat = Math.min(1, (amp * amp * rc) / 0.15);
        simReshape(used, helix(L0, Math.max(xc, L0 + 0.05)));
        simReshape(spare, helix(Math.min(xc, L1 - 0.05), L1));
        used.material.emissiveIntensity = heat;
        knob.position.x = xc;
        contact.userData.lay(
          [
            [xc, -2.5],
            [xc, -1.85],
          ],
          false,
        );
        wire.userData.lay(
          [
            [-5, 1.7],
            [5, 1.7],
            [5, -2.5],
            [xc, -2.5],
          ],
          false,
        );
        walk = n38Walk(
          T,
          [
            [-1.75, 1.7],
            [5, 1.7],
            [5, -2.5],
            [xc, -2.5],
            [xc, COIL_Y],
            [L0, COIL_Y],
            [-5, COIL_Y],
            [-5, 1.7],
            [-3.25, 1.7],
          ],
          "line",
        );
        speed = amp;
        flow.draw(walk, phase);
        bulb.set((amp / 0.3) ** 2);
        tags.contact.position.x = xc;
        tags.used.position.set(Math.max((L0 + xc) / 2, -3.6), -0.95, 0);
        tags.used.visible = frac > 0.12;
        tags.amps.userData.set(`${n38Num(amp)} amps flow`);
        S.say(
          frac < 0.2
            ? "The flow goes through only a little of the coil, so there is little to push against. The bulb is bright."
            : "The flow must go through more of the long thin coil. More wire to push through, so less flow, and the bulb dims.",
        );
      };
    S.slider("Coil in the loop", [0, 100, 30, 1], "%", (v) => ((frac = v / 100), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      phase += (dt * speed * 3) / walk.total;
      flow.draw(walk, phase);
    });
    n38View(S, 13.5);
  },
};

// ---------- electricity: the flow is not used up ----------
SIMS["same-all-round"] = {
  title: "The flow is not used up",
  run(S) {
    const { T, scene } = S,
      loop = [
        [-4.6, 1.4],
        [4.6, 1.4],
        [4.6, -1.4],
        [-4.6, -1.4],
      ],
      walk = n38Walk(T, loop),
      wire = n38Wire(S),
      flow = n38Flow(S, 40, 0xffe27a, 0.12),
      cell = n38Cell(S, [-2.7, 1.4]),
      bulbs = [n38Bulb(S, [-0.8, -1.4]), n38Bulb(S, [1.6, -1.4])],
      spots = [
        [3.0, 1.4],
        [4.6, 0],
        [-4.6, 0],
      ],
      meters = spots.map(([x, y]) => {
        const disc = simShape(T, new T.CylinderGeometry(0.5, 0.5, 0.2, 24).rotateX(Math.PI / 2), 0x2b2f3a, [
          x,
          y,
          0.05,
        ]);
        scene.add(disc);
        return {
          read: life4Name(S, "", [x, y > 0 ? y + 0.95 : -0.85, 0], 0.5),
          letter: S.label("A", [x, y, 0.3], 0.55),
        };
      }),
      give = simArrow(S, 0xffe27a, 0.1),
      take = simArrow(S, 0xff9f43, 0.1),
      tags = {
        cell: life4Name(S, "cell", [-2.7, 2.4, 0], 0.55),
        give: life4Name(S, "energy given", [-2.7, -0.2, 0], 0.5),
        take: life4Name(S, "light and warmth out", [0.4, 0.55, 0], 0.5),
        meter: life4Name(S, "A = a flow meter (ammeter)", [-1.6, 2.4, 0], 0.5),
      };
    wire.userData.lay(loop);
    cell.flip(false);
    let cells = 2,
      nb = 1,
      phase = 0,
      speed = 0;
    const draw = () => {
      const push = cells * 1.5,
        amp = push / (10 * nb),
        power = push * amp;
      bulbs.forEach((b, i) => {
        b.g.visible = i < nb;
        b.g.position.x = nb === 1 ? 0.4 : [-0.8, 1.6][i];
        b.set((amp / 0.3) ** 2);
      });
      meters.forEach((m) => m.read.userData.set(`${n38Num(amp)} amps`));
      const len = Math.min(1.6, 0.3 + 0.9 * power);
      give.set(-3.4, 0.95, 0, 0, -len, 0);
      take.set(0.4, -0.95, 0, 0, len, 0);
      tags.take.position.x = 0.4;
      speed = amp;
      flow.draw(walk, phase);
      S.say(
        `Every meter reads ${n38Num(amp)} amps: the bulb does not use up the flow. The battery gives energy and the bulb passes it out as light and warmth.`,
      );
    };
    S.slider("Batteries in a row", [1, 3, 2, 1], "", (v) => ((cells = v), draw()));
    S.slider("Bulbs in a row", [1, 2, 1, 1], "", (v) => ((nb = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      phase += dt * speed * 0.3;
      flow.draw(walk, phase);
    });
    n38View(S, 13);
  },
};

// ---------- electricity: where do the meters go? ----------
SIMS["meter-places"] = {
  title: "Where do the meters go?",
  run(S) {
    const { T, scene } = S,
      loop = [
        [-4.6, 1.2],
        [4.6, 1.2],
        [4.6, -1.2],
        [-4.6, -1.2],
      ],
      walk = n38Walk(T, loop),
      wire = n38Wire(S),
      leadsA = n38Wire(S, 0xe8663d, 0.05),
      leadsV = n38Wire(S, 0x4fb0c6, 0.05),
      flow = n38Flow(S, 40, 0xffe27a, 0.12),
      cell = n38Cell(S, [-2.4, 1.2]),
      bulb = n38Bulb(S, [0, -1.2]),
      discA = simShape(T, new T.CylinderGeometry(0.55, 0.55, 0.2, 24).rotateX(Math.PI / 2), 0xe8663d, [0, 0, 0.05]),
      discV = simShape(T, new T.CylinderGeometry(0.55, 0.55, 0.2, 24).rotateX(Math.PI / 2), 0x4fb0c6, [0, 0, 0.05]),
      letterA = S.label("A", [0, 0, 0.35], 0.6),
      letterV = S.label("V", [0, 0, 0.35], 0.6),
      readA = life4Name(S, "", [0, 0, 0], 0.5),
      readV = life4Name(S, "", [0, 0, 0], 0.5),
      A_LINE = [4.6, 0],
      A_ACROSS = [1.9, -2.6],
      V_LINE = [-4.6, 0],
      V_ACROSS = [-1.9, -2.6];
    wire.userData.lay(loop);
    cell.flip(false);
    life4Name(S, "cell", [-2.4, 2.2, 0], 0.5);
    life4Name(S, "bulb", [0, -0.35, 0], 0.5);
    scene.add(discA, discV);
    let aAcross = false,
      vLine = false,
      cells = 2,
      phase = 0,
      speed = 0;
    const put = (disc, letter, read, [x, y], text) => {
        disc.position.set(x, y, 0.05);
        letter.position.set(x, y, 0.35);
        read.position.set(x, y + (y < -2 ? -0.95 : y === 0 ? (x > 0 ? 0.95 : 0.95) : 0), 0);
        read.userData.set(text);
      },
      leads = (wireObj, [x, y]) =>
        wireObj.userData.lay(
          [
            [-0.6, -1.2],
            [x - 0.25, y + 0.5],
            [x + 0.25, y + 0.5],
            [0.6, -1.2],
          ],
          false,
        ),
      draw = () => {
        const short = aAcross && !vLine,
          amp = vLine ? 0 : short ? cells * 0.45 : cells * 0.15,
          volts = short ? 0 : cells * 1.5;
        bulb.set(vLine || short ? 0 : (amp / 0.3) ** 2);
        speed = amp;
        put(
          discA,
          letterA,
          readA,
          aAcross ? A_ACROSS : A_LINE,
          vLine ? "0.00 amps" : short ? "huge flow!" : `${n38Num(amp)} amps`,
        );
        put(discV, letterV, readV, vLine ? V_LINE : V_ACROSS, `${n38Num(volts, 1)} volts`);
        leadsA.visible = aAcross;
        if (aAcross) leads(leadsA, A_ACROSS);
        leadsV.visible = !vLine;
        if (!vLine) leads(leadsV, V_ACROSS);
        flow.draw(walk, phase);
        S.say(
          vLine
            ? "The voltmeter is in the line: it almost lets nothing through, so the flow stops and the bulb goes dark. It still reads the battery's push."
            : short
              ? "The ammeter lets everything through, so across the bulb it is a shortcut: the bulb goes dark and the flow is huge. A real meter could be damaged."
              : "The ammeter sits in the line and counts the flow. The voltmeter sits across the bulb and reads its push.",
        );
      };
    S.buttons([
      ["Ammeter in line", () => ((aAcross = false), draw())],
      ["Ammeter across bulb", () => ((aAcross = true), draw())],
    ]);
    S.buttons([
      ["Voltmeter across bulb", () => ((vLine = false), draw())],
      ["Voltmeter in line", () => ((vLine = true), draw())],
    ]);
    S.slider("Batteries in a row", [1, 3, 2, 1], "", (v) => ((cells = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      phase += dt * speed * 0.3;
      flow.draw(walk, phase);
    });
    n38View(S, 13.5);
  },
};

// ---------- electricity: which way round? ----------
SIMS["cell-round-parts"] = {
  title: "Swap the battery's ends: bulb, LED, motor",
  run(S) {
    const { T, scene } = S,
      loop = [
        [-4.6, 1.3],
        [4.6, 1.3],
        [4.6, -1.3],
        [-4.6, -1.3],
      ],
      walk = n38Walk(T, loop),
      wire = n38Wire(S),
      flow = n38Flow(S, 40, 0xffe27a, 0.12),
      cell = n38Cell(S, [-2.5, 1.3]),
      bulb = n38Bulb(S, [0, -1.3]),
      led = new T.Group(),
      ledGlass = new T.Mesh(
        new T.SphereGeometry(0.42, 18, 12),
        new T.MeshStandardMaterial({
          color: 0x3fd86b,
          emissive: 0x3fd86b,
          emissiveIntensity: 0,
          transparent: true,
          opacity: 0.85,
        }),
      ),
      ledGlow = new T.Sprite(
        new T.SpriteMaterial({
          map: simFade(T, [
            [0, "rgba(120,255,160,1)"],
            [1, "rgba(80,255,140,0)"],
          ]),
          transparent: true,
          depthWrite: false,
        }),
      ),
      motor = new T.Group(),
      fan = new T.Group(),
      plus = S.label("+", [-1.4, 1.95, 0], 0.7),
      minus = S.label("−", [-3.5, 1.95, 0], 0.7),
      names = {
        cell: life4Name(S, "cell", [-2.5, 2.7, 0], 0.55),
        part: life4Name(S, "", [0, 0.55, 0], 0.55),
        leg: life4Name(S, "long gold leg", [1.5, -1.95, 0], 0.5),
        dots: life4Name(S, "dots show the flow", [2.4, 0.2, 0], 0.5),
      };
    wire.userData.lay(loop);
    led.add(
      ledGlass,
      ledGlow,
      simShape(T, new T.CylinderGeometry(0.45, 0.45, 0.14, 18), 0xdfe6f2, [0, -0.38, 0]),
      simRod(T, [0.18, -0.4, 0.2], [0.85, -0.4, 0.2], 0.06, simMat(T, 0xffd23f, 0.3)),
      simRod(T, [-0.18, -0.4, 0.2], [-0.4, -0.4, 0.2], 0.06, simMat(T, 0x9aa0ad, 0.3)),
    );
    led.position.set(0, -0.66, 0);
    led.scale.setScalar(1.6);
    ledGlow.scale.set(2.6, 2.6, 1);
    motor.add(simShape(T, new T.CylinderGeometry(0.62, 0.62, 0.5, 24).rotateX(Math.PI / 2), 0x4a5568, [0, 0, 0]), fan);
    for (let i = 0; i < 3; i++) {
      const blade = simShape(T, new T.BoxGeometry(0.2, 0.85, 0.06), 0xf2c94c, [0, 0.5, 0.38]);
      blade.geometry.translate(0, 0, 0);
      const arm = new T.Group();
      arm.add(blade);
      arm.rotation.z = (i * Math.PI * 2) / 3;
      fan.add(arm);
    }
    motor.position.set(0, -1.3, 0);
    scene.add(led, motor);
    cell.flip(false);
    let part = "bulb",
      round = false,
      pull = 2,
      phase = 0,
      speed = 0,
      angle = 0;
    const draw = () => {
      const dir = round ? -1 : 1,
        ok = part !== "led" || dir > 0,
        amp = ok ? pull * 0.15 : 0;
      speed = amp * dir;
      bulb.g.visible = part === "bulb";
      led.visible = part === "led";
      motor.visible = part === "motor";
      bulb.set(part === "bulb" ? (amp / 0.3) ** 2 : 0);
      ledGlass.material.emissiveIntensity = part === "led" && ok ? 1.3 : 0.05;
      ledGlow.visible = part === "led" && ok;
      names.leg.visible = part === "led";
      names.part.userData.set(part);
      plus.position.x = round ? -3.5 : -1.4;
      minus.position.x = round ? -1.4 : -3.5;
      cell.flip(round);
      flow.draw(walk, phase);
      S.say(
        part === "bulb"
          ? "A plain bulb lights just the same either way: the flow only goes in the opposite direction."
          : part === "led"
            ? ok
              ? "The flow enters the LED by its long leg, so it lights."
              : "The flow arrives the wrong way and the LED lets nothing through, so it stays dark."
            : round
              ? "The flow goes the other way, so the motor spins the other way."
              : "The flow goes round and the motor spins. Swap the battery's ends and watch it change.",
      );
    };
    S.buttons([
      ["Bulb", () => ((part = "bulb"), draw())],
      ["LED", () => ((part = "led"), draw())],
      ["Motor", () => ((part = "motor"), draw())],
    ]);
    S.toggle("Battery's ends swapped", false, (on) => ((round = on), draw()));
    S.slider("Batteries in a row", [1, 3, 2, 1], "", (v) => ((pull = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      phase += dt * speed * 0.3;
      angle -= dt * speed * 14;
      fan.rotation.z = angle;
      flow.draw(walk, phase);
    });
    fan.rotation.z = 0.4;
    n38View(S, 13);
  },
};
