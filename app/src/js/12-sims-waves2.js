/* 3D scenes, group "waves2": circuits, charge, light, waves, fields, flight, maps, earthquakes and symmetry (list:
   app/content/3d_sims/MASTER.md). Engine and the way a scene is written: 12-sim-engine.js. Reuses the shared pieces
   (12-sims-00-shared.js), the wave drawings (12-sims-waves.js), the text panel mechText (12-sims-mechanics.js) and the
   Earth's skin (12-sims-seasons.js). */

// small balls going round a closed path, to show something flowing in a loop: path(points or null) sets the loop,
// step(part of a lap) moves them on
const w2Flow = (S, count, color, size) => {
  const T = S.T,
    dots = waveDots(T, count, color, size);
  let curve = null,
    at = 0;
  S.scene.add(dots);
  const draw = () => {
    for (let i = 0; i < count; i++) {
      const p = curve && curve.getPointAt((at + i / count) % 1);
      if (p) dots.userData.put(i, p.x, p.y, p.z);
      else dots.userData.put(i, 0, -99, 0, 0.001);
    }
    dots.userData.done();
  };
  return {
    path(pts) {
      curve = pts && new T.CatmullRomCurve3(pts, true, "catmullrom", 0.05);
      draw();
    },
    step(d) {
      at = (at + d) % 1;
      draw();
    },
  };
};
// a thin line through points [[x, y, z], …]
const w2Line = (T, pts, color, loop) =>
  new (loop ? T.LineLoop : T.Line)(
    new T.BufferGeometry().setFromPoints(pts.map((p) => new T.Vector3(...p))),
    new T.LineBasicMaterial({ color }),
  );
// a thing that gives its own light (it looks the same in the dark)
const w2Lit = (T, geo, color, [x, y, z], opacity = 1) =>
  simAt(new T.Mesh(geo, new T.MeshBasicMaterial({ color, transparent: opacity < 1, opacity })), x, y, z);
// a flat picture of one sign or letter that always faces the child
const w2Sign = (T, text, colour) =>
  new T.SpriteMaterial({
    map: simSkin(T, 64, 64, (g) => {
      g.font = "700 56px sans-serif";
      g.textAlign = "center";
      g.textBaseline = "middle";
      g.lineWidth = 8;
      g.strokeStyle = "rgba(5,8,20,.85)";
      g.strokeText(text, 32, 34);
      g.fillStyle = colour;
      g.fillText(text, 32, 34);
    }),
    depthTest: false,
    transparent: true,
  });

// ---------- electricity: one cell, one wire, one bulb ----------
SIMS["one-cell-one-wire"] = {
  title: "One cell, one wire, one bulb",
  run(S) {
    const { T, scene, camera } = S,
      metal = simMat(T, 0xc9ccd4, 0.35, { metalness: 0.5 }),
      brass = simMat(T, 0xd9b45a, 0.35, { metalness: 0.5 }),
      bulb = new T.Group(),
      glass = new T.Mesh(
        new T.SphereGeometry(0.62, 28, 20),
        new T.MeshStandardMaterial({
          color: 0xdff1ff,
          transparent: true,
          opacity: 0.3,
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
      thin = new T.MeshStandardMaterial({ color: 0x8a8f9c, emissive: 0xffc24a, emissiveIntensity: 0 }),
      wireMat = simMat(T, 0x3f7fe0, 0.6),
      wire = new T.Mesh(new T.BufferGeometry(), wireMat),
      flow = w2Flow(S, 26, 0xffe27a, 0.07),
      names = {
        tip: S.label("tip", [0, 0, 0], 0.5),
        side: S.label("metal side", [0, 0, 0], 0.5),
        thin: S.label("thin wire", [0, 0, 0], 0.5),
      },
      panel = mechText(S, [0, 2, 0], 0.011, 1, true),
      v = (x, y, z = 0) => new T.Vector3(x, y, z);
    // the cell, standing on the table
    scene.add(
      simShape(T, new T.CylinderGeometry(0.55, 0.55, 2.3, 28), 0xd9482b, [0, 1.2, 0]),
      simAt(new T.Mesh(new T.CylinderGeometry(0.56, 0.56, 0.5, 28), simMat(T, 0x2b2f3a)), 0, 0.5, 0),
      simAt(new T.Mesh(new T.CylinderGeometry(0.5, 0.5, 0.06, 28), metal), 0, 0.03, 0),
      simAt(new T.Mesh(new T.CylinderGeometry(0.17, 0.17, 0.16, 20), metal), 0, 2.43, 0),
      simShape(T, new T.BoxGeometry(9, 0.2, 5), 0x7a5a3c, [0.6, -0.1, 0]),
      wire,
    );
    S.label("cell", [-1.25, 1.2, 0], 0.55);
    // the bulb: its two metal parts (the tip underneath, the screw case round the side) are joined only by the thin wire
    bulb.add(
      simAt(new T.Mesh(new T.CylinderGeometry(0.1, 0.07, 0.12, 16), metal), 0, 0.06, 0),
      simAt(new T.Mesh(new T.CylinderGeometry(0.22, 0.12, 0.1, 20), simMat(T, 0x1c1d22)), 0, 0.16, 0),
      simAt(new T.Mesh(new T.CylinderGeometry(0.3, 0.3, 0.55, 24), brass), 0, 0.48, 0),
      simAt(glass, 0, 1.3, 0),
      simAt(glow, 0, 1.3, 0),
      simTube(
        T,
        [
          [0, 0.1, 0],
          [-0.03, 0.6, 0],
          [-0.2, 0.9, 0],
          [-0.22, 1.3, 0],
        ],
        0.025,
        metal,
      ),
      simTube(
        T,
        [
          [0.29, 0.6, 0],
          [0.2, 0.78, 0],
          [0.2, 0.9, 0],
          [0.22, 1.3, 0],
        ],
        0.025,
        metal,
      ),
      simTube(
        T,
        [
          [-0.22, 1.3, 0],
          [-0.11, 1.42, 0],
          [0, 1.3, 0],
          [0.11, 1.42, 0],
          [0.22, 1.3, 0],
        ],
        0.03,
        thin,
      ),
    );
    glow.scale.set(2.6, 2.6, 1);
    scene.add(bulb);
    camera.position.set(1.2, 3.2, 8.6);
    S.orbit.target.set(0.5, 1.9, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 14;
    let end = "side",
      lying = false,
      lift = 0;
    const draw = () => {
      bulb.rotation.z = lying ? Math.PI / 2 : 0;
      bulb.position.set(lying ? 0.48 : 0, (lying ? 2.81 : 2.51) + lift * 1.1, 0);
      bulb.updateMatrixWorld(true);
      const at = (x, y) => bulb.localToWorld(v(x, y)),
        touch = lift > 0.03 ? "none" : lying ? "side" : "tip",
        spot = {
          tip: lying ? at(-0.02, 0.02) : at(0.09, 0.07),
          side: lying ? at(0.31, 0.5) : at(0.31, 0.45),
          top: v(0.16, 2.45),
          none: v(2.5, 0.5, 0.5),
        }[end],
        run = [
          v(0.3, 0.04),
          v(1.5, 0.06),
          v(2.05, 1.3),
          end === "none" ? v(2.4, 0.9, 0.3) : spot.clone().add(v(0.75, end === "top" ? 0.5 : 0.35)),
          spot,
        ],
        short = end === "top" || end === touch,
        lit = !short && touch !== "none" && end !== "none";
      simReshape(wire, new T.TubeGeometry(new T.CatmullRomCurve3(run, false, "catmullrom", 0.3), 60, 0.045, 8));
      wireMat.color.set(short ? 0xff5a2a : 0x3f7fe0);
      glass.material.emissiveIntensity = lit ? 0.9 : 0;
      thin.emissiveIntensity = lit ? 3 : 0;
      glow.visible = lit;
      names.tip.position.copy(at(lying ? 0.35 : -0.75, lying ? -0.5 : 0.02));
      names.side.position.copy(at(lying ? -0.75 : -1.25, 0.5));
      names.thin.position.copy(at(0, 2.2));
      // the whole loop when the bulb glows: up through the cell, into one metal part, through the thin wire, out of the
      // other metal part and back along the wire
      flow.path(
        lit && [
          v(0, 0.3),
          v(0, 2.3),
          at(touch === "tip" ? 0 : 0.29, touch === "tip" ? 0.1 : 0.6),
          at(touch === "tip" ? -0.22 : 0.22, 1.3),
          at(touch === "tip" ? 0.22 : -0.22, 1.3),
          at(touch === "tip" ? 0.29 : 0, touch === "tip" ? 0.6 : 0.1),
          ...run.slice().reverse(),
        ],
      );
      panel.set([short ? "Short circuit!" : lit ? "Loop complete: bulb glows" : "Gap in the loop: dark"]);
      S.say(
        short
          ? "Careful! The wire now joins the top of the cell straight to its bottom. The charge skips the bulb's thin wire, so the bulb is dark, and the wire and cell get hot. This is a short circuit: never leave one joined."
          : lit
            ? "The bulb glows. A bulb has two metal parts, the tip and the metal side, joined inside only by the thin wire. The loop runs from the cell, in at one part, through the thin wire, out at the other and back to the cell."
            : touch === "none" && end !== "none"
              ? "The bulb is lifted off the cell. A gap anywhere in the loop stops the flow all the way round, so the bulb is dark."
              : "Dark. Only one of the bulb's two metal parts is joined to the cell, so there is no complete loop through the thin wire. Where must the loose end of the wire go?",
      );
    };
    S.buttons(
      [
        ["To the tip", "tip"],
        ["To the side", "side"],
        ["To the cell top", "top"],
        ["Loose", "none"],
      ].map(([name, to]) => [name, () => ((end = to), draw())]),
    );
    S.toggle("Lay the bulb on its side", false, (on) => ((lying = on), draw()));
    S.slider("Lift the bulb", [0, 1, 0, 0.05], "", (x) => ((lift = x), draw()));
    S.frame((dt) => !S.calm && flow.step(dt * 0.12));
  },
};

// ---------- electricity: the one-way gate (a p-n junction that gives light) ----------
const GATE_OPENS = 1.8; // volts a red LED needs before much current flows (roughly)
SIMS["one-way-gate"] = {
  title: "The one-way gate",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(11),
      soft = (color) => new T.MeshStandardMaterial({ color, transparent: true, opacity: 0.22, depthWrite: false }),
      zone = w2Lit(T, new T.BoxGeometry(1, 1.62, 1.42), 0xfff2c4, [0, 1, 0], 0.3),
      shine = new T.Sprite(
        new T.SpriteMaterial({
          map: simFade(T, [
            [0, "rgba(255,90,70,1)"],
            [0.4, "rgba(255,60,50,.5)"],
            [1, "rgba(255,40,40,0)"],
          ]),
          transparent: true,
          depthWrite: false,
        }),
      ),
      cell = new T.Group(),
      plus = new T.Sprite(w2Sign(T, "+", "#ffd166")),
      minus = new T.Sprite(w2Sign(T, "−", "#9fd0ff")),
      wireMat = simMat(T, 0x9aa3b5, 0.5),
      holeGeo = new T.TorusGeometry(0.11, 0.035, 8, 18),
      ballGeo = new T.SphereGeometry(0.11, 12, 10),
      // each carrier: which side (+1 the n side, −1 the p side), how far from the junction (0 to 1), and where across
      carriers = Array.from({ length: 36 }, (_, i) => {
        const n = i % 2 === 0,
          mesh = n
            ? new T.Mesh(ballGeo, simMat(T, 0x4f8dff, 0.4))
            : new T.Mesh(holeGeo, new T.MeshBasicMaterial({ color: 0xffffff }));
        scene.add(mesh);
        return { mesh, side: n ? 1 : -1, f: (Math.floor(i / 2) + rnd()) / 18, y: 0.4 + rnd() * 1.2, z: rnd() - 0.5 };
      }),
      panel = mechText(S, [0, 1, 0], 0.0125, 2, true);
    scene.add(
      simAt(new T.Mesh(new T.BoxGeometry(3, 1.6, 1.4), soft(0xff8fb0)), -1.5, 1, 0),
      simAt(new T.Mesh(new T.BoxGeometry(3, 1.6, 1.4), soft(0x6fa8ff)), 1.5, 1, 0),
      zone,
      simAt(shine, 0, 1, 0.75),
      simTube(
        T,
        [
          [-3, 1, 0],
          [-3.9, 1, 0],
          [-3.9, -1.1, 0],
          [-0.8, -1.1, 0],
        ],
        0.05,
        wireMat,
        40,
      ),
      simTube(
        T,
        [
          [3, 1, 0],
          [3.9, 1, 0],
          [3.9, -1.1, 0],
          [0.8, -1.1, 0],
        ],
        0.05,
        wireMat,
        40,
      ),
      cell,
    );
    const body = simShape(T, new T.CylinderGeometry(0.34, 0.34, 1.5, 24), 0xd9482b, [0, 0, 0]),
      nub = simShape(T, new T.CylinderGeometry(0.12, 0.12, 0.16, 16), 0xc9ccd4, [0, 0.83, 0]);
    cell.add(body, nub, simAt(plus, 0, 0.6, 0.6), simAt(minus, 0, -0.6, 0.6));
    plus.scale.set(0.6, 0.6, 1);
    minus.scale.set(0.6, 0.6, 1);
    cell.position.set(0, -1.1, 0);
    S.label("p side: holes", [-1.7, 2.2, 0], 0.55);
    S.label("n side: electrons", [1.7, 2.2, 0], 0.55);
    S.label("cell", [0, -1.85, 0], 0.5);
    camera.position.set(0, 1.6, 10.5);
    S.orbit.target.set(0, 0.5, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    let push = 0,
      gap = 0.4,
      flowing = 0;
    const place = () => {
      for (const c of carriers) c.mesh.position.set(c.side * (gap + c.f * (2.9 - gap)), c.y, c.z * 1.1);
    };
    S.slider("Push of the cell", [-3, 3, 2.6, 0.1], " V", (x) => {
      push = x;
      // the empty band at the junction: thin when the cell pushes the gate's way, wide when the cell is turned round
      gap = push >= 0 ? Math.max(0.1, 0.4 - 0.17 * push) : 0.4 + 0.33 * -push;
      flowing = simClamp((push - GATE_OPENS) / (3 - GATE_OPENS));
      zone.scale.x = gap * 2;
      zone.visible = flowing === 0;
      shine.visible = flowing > 0;
      shine.scale.setScalar(1.5 + flowing * 3);
      cell.rotation.z = push < 0 ? -Math.PI / 2 : Math.PI / 2; // the + end (the nub) points to the side it is joined to
      cell.visible = push !== 0;
      place();
      panel.set([
        push > 0 ? "Cell: + end to the p side" : push < 0 ? "Cell turned round" : "No cell",
        flowing ? "Current flows: light!" : "No current",
      ]);
      S.say(
        flowing
          ? "The cell pushes electrons (blue balls) and holes (white rings) towards the junction in the middle. There each electron drops into a hole and gives out light. Current flows. A hole is a missing electron: it acts like a plus charge that moves."
          : push > 0
            ? "The cell pushes the right way, but not yet hard enough to get electrons across the junction. A red light-giving gate (an LED) needs nearly 2 volts."
            : push < 0
              ? "The cell is turned round. It pulls electrons and holes away from the junction, the empty band in the middle grows, and nothing crosses. Current goes one way only. J. C. Bose in Kolkata used a crystal as such a one-way gate to catch radio waves, over 100 years ago."
              : "Silicon with a trace of another element. The n side has spare electrons, the p side has holes. Where they meet, a thin band is left empty. The balls and rings are a model: nobody can see them like this.",
      );
    });
    S.frame((dt) => {
      if (S.calm || !flowing) return;
      for (const c of carriers) {
        c.f -= dt * flowing * 0.5;
        if (c.f < 0) c.f += 1; // they met at the junction; a new one comes in from the wire at the far end
      }
      place();
    });
  },
};

// ---------- electricity: storm, lightning and the wait for thunder ----------
const SOUND_KM_S = 0.343; // how far sound goes in a second, in km (air at about 20 °C)
SIMS["storm-lightning"] = {
  title: "Lightning, then thunder",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(5),
      X0 = -4.6, // where the storm is; one step along the ground is one kilometre
      cloud = new T.Group(),
      charges = new T.Group(),
      signs = { "+": w2Sign(T, "+", "#ffd166"), "−": w2Sign(T, "−", "#9fd0ff") },
      house = new T.Group(),
      bolt = simTube(
        T,
        [0, 1, 2, 3, 4, 5, 6].map((i) => [X0 + (i % 6 ? (rnd() - 0.5) * 0.7 : 0), 3.1 - i * 0.51, 0]),
        0.08,
        new T.MeshBasicMaterial({ color: 0xfff6b0 }),
        60,
      ),
      ring = waveFronts(T, 1, 0xffffff, 0.12),
      thunder = S.label("thunder", [0, 0.5, 0], 0.5),
      panel = mechText(S, [0, 1.5, 0], 0.0125, 3, true);
    for (const [x, y, r] of [
      [-0.9, 0, 0.8],
      [0, 0.25, 1],
      [0.9, 0, 0.8],
      [-0.4, 0.75, 0.75],
      [0.5, 0.8, 0.7],
      [0, -0.3, 0.8],
    ])
      cloud.add(simShape(T, new T.SphereGeometry(r, 20, 14), 0x5b647c, [x, y, 0]));
    cloud.position.set(X0, 4, 0);
    cloud.scale.setScalar(1.3);
    const sign = (s, x, y) => {
      const sp = new T.Sprite(signs[s]);
      sp.scale.set(0.5, 0.5, 1);
      sp.renderOrder = 6;
      charges.add(simAt(sp, x, y, 0.9));
    };
    for (let i = 0; i < 5; i++) {
      sign("+", X0 - 1.2 + i * 0.6, 4.9 + (i % 2) * 0.25);
      sign("−", X0 - 1.3 + i * 0.65, 3.45 + (i % 2) * 0.15);
      sign("+", X0 - 1.1 + i * 0.55, 0.22);
    }
    house.add(
      simShape(T, new T.BoxGeometry(0.6, 0.5, 0.6), 0xe8d3a8, [0, 0.25, 0]),
      simShape(T, new T.ConeGeometry(0.55, 0.4, 4), 0xb5533c, [0, 0.7, 0]),
    );
    house.children[1].rotation.y = Math.PI / 4;
    house.scale.setScalar(1.7);
    const you = S.label("you", [0, 1.95, 0], 0.55);
    ring.position.y = 0.03;
    scene.add(simShape(T, new T.BoxGeometry(13, 0.2, 3.4), 0x4f8a4a, [0, -0.1, 0]), cloud, charges, house, bolt, ring);
    S.label("storm cloud", [X0, 5.95, 0], 0.6);
    camera.position.set(0, 3.6, 13.8);
    S.orbit.target.set(0, 2.6, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 19;
    let km = 2,
      t = 0;
    const draw = () => {
      const heardAt = km / SOUND_KM_S,
        heard = t >= heardAt,
        gone = Math.min(t, heardAt) * SOUND_KM_S;
      bolt.visible = t < 1;
      S.ambient.intensity = t < 0.2 && !S.calm ? 2.6 : 0.9;
      ring.userData.put([[X0, 0, gone, heard ? 0.35 : 1]]);
      thunder.position.set(X0 + gone, 0.55, 0.9);
      panel.set([
        "Flash: seen at once",
        `Counting: ${Math.floor(Math.min(t, heardAt))} s`,
        heard ? `Thunder! ${Math.round(heardAt)} ÷ 3 ≈ ${Math.round(heardAt / 3)} km` : "Thunder not here yet…",
      ]);
      S.say(
        heard
          ? `The thunder took ${Math.round(heardAt)} seconds to reach you. Sound needs about 3 seconds for each kilometre, so the storm is about ${km} km away. If you count less than 30, the storm is close: go indoors, away from trees and open ground.`
          : "In a storm cloud, bits of ice and soft hail knock together. Plus charge gathers at the top and minus at the bottom (just how is not fully known), until a giant spark jumps. You see the flash at once, but thunder is sound, and sound is slow: count the seconds. The cloud and house are drawn far too big.",
      );
    };
    const flash = () => ((t = 0), draw());
    S.slider("The storm is this far", [1, 10, 2, 1], " km", (x) => {
      km = x;
      house.position.x = X0 + km;
      you.position.x = X0 + km;
      flash();
    });
    S.buttons([["⚡ Flash again", flash], ...(S.calm ? [["Count 1 s ▸", () => ((t += 1), draw())]] : [])]);
    S.toggle("Show the charges", true, (on) => (charges.visible = on));
    S.frame((dt) => {
      if (S.calm || t > km / SOUND_KM_S + 0.5) return;
      t += dt;
      draw();
    });
  },
};

// ---------- light: a dive into the dark sea ----------
const SEA_STEP = 50; // metres of sea for each step down the scene
// how deep each colour of sunlight gets before most of it is gone, in clear sea water (rough figures)
const SEA_COLOURS = [
  [0xff3b30, 4],
  [0xff9500, 10],
  [0xffe14a, 20],
  [0x34c759, 40],
  [0x2f7bff, 80],
];
SIMS["dive-dark-sea"] = {
  title: "Dive into the dark sea",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(23),
      sea = new T.Group(),
      skin = (color) => simMat(T, color, 0.6),
      light = 0x7fd4ff,
      spark = (parent, x, y, z, r = 0.05) => parent.add(w2Lit(T, new T.SphereGeometry(r, 8, 6), light, [x, y, z])),
      // a being at a depth: build(group) draws them
      being = (depth, x, name, build) => {
        const g = new T.Group();
        g.position.set(x, -depth / SEA_STEP, 0);
        build(g);
        sea.add(g);
        const tag = S.label(name, [0, 0, 0], 0.5);
        return { g, depth, tag, x };
      },
      fish = (g, color, [sx, sy, sz]) => {
        const bodyMesh = new T.Mesh(new T.SphereGeometry(1, 20, 14), skin(color)),
          tail = new T.Mesh(new T.ConeGeometry(sy * 0.7, sx * 0.6, 4), skin(color));
        bodyMesh.scale.set(sx, sy, sz);
        tail.rotation.z = -Math.PI / 2;
        tail.scale.z = 0.25;
        tail.position.x = -sx * 1.2;
        g.add(
          bodyMesh,
          tail,
          w2Lit(T, new T.SphereGeometry(sy * 0.16, 8, 6), 0x101820, [sx * 0.65, sy * 0.25, sz * 0.9]),
        );
      },
      beings = [
        being(10, -0.4, "sea sparkle", (g) => {
          for (let i = 0; i < 40; i++) spark(g, (rnd() - 0.5) * 4, (rnd() - 0.5) * 1.2, (rnd() - 0.5) * 2, 0.035);
        }),
        being(400, 0.3, "lanternfish", (g) => {
          fish(g, 0x8a93a3, [0.8, 0.3, 0.16]);
          for (let i = 0; i < 6; i++) spark(g, -0.5 + i * 0.2, -0.24 + Math.abs(i - 2.5) * 0.02, 0.15);
        }),
        being(700, -0.2, "hatchetfish", (g) => {
          fish(g, 0xb9c2cf, [0.55, 0.5, 0.1]);
          for (let i = 0; i < 6; i++) spark(g, -0.35 + i * 0.14, -0.5 + Math.abs(i - 2.5) * 0.045, 0.05, 0.04);
        }),
        being(1300, 0.2, "Atolla jellyfish", (g) => {
          g.add(new T.Mesh(new T.SphereGeometry(0.6, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), skin(0xa02a2a)));
          for (let i = 0; i < 12; i++) {
            const a = (i / 12) * Math.PI * 2;
            spark(g, Math.cos(a) * 0.6, 0, Math.sin(a) * 0.6, 0.045);
            g.add(
              w2Line(
                T,
                [
                  [Math.cos(a) * 0.5, 0, Math.sin(a) * 0.5],
                  [Math.cos(a) * 0.65, -0.5, Math.sin(a) * 0.65],
                  [Math.cos(a) * 0.55, -1, Math.sin(a) * 0.55],
                ],
                0x2a1a1c,
              ),
            );
          }
        }),
        being(1900, 0, "anglerfish", (g) => {
          fish(g, 0x4a3a34, [0.7, 0.6, 0.45]);
          g.add(
            simTube(
              T,
              [
                [0.3, 0.55, 0],
                [0.7, 1, 0],
                [1.15, 0.85, 0],
              ],
              0.025,
              skin(0x4a3a34),
            ),
          );
          spark(g, 1.15, 0.8, 0, 0.11);
        }),
      ],
      snow = new Float32Array(900),
      card = new T.Group(),
      chips = SEA_COLOURS.map(([hex], i) => {
        const chip = w2Lit(T, new T.PlaneGeometry(0.36, 0.36), hex, [i * 0.42, 0, 0]);
        card.add(chip);
        return chip;
      }),
      lamp = new T.PointLight(0xffffff, 0, 30, 0.6),
      bg = new T.Color(),
      panel = mechText(S, [0, 0, 0], 0.011, 2, true);
    for (let i = 0; i < 900; i += 3) snow.set([(rnd() - 0.5) * 9, -rnd() * 44 + 2, (rnd() - 0.5) * 4], i);
    const flakes = new T.Points(
        new T.BufferGeometry().setAttribute("position", new T.BufferAttribute(snow, 3)),
        new T.PointsMaterial({ color: 0xcfe6ff, size: 0.05, transparent: true, opacity: 0.6 }),
      ),
      top = simAt(
        new T.Mesh(
          new T.PlaneGeometry(40, 12).rotateX(Math.PI / 2),
          new T.MeshBasicMaterial({ color: 0xd8f1ff, transparent: true, opacity: 0.85 }),
        ),
        0,
        0.1,
        0,
      );
    sea.add(flakes, top);
    // the colour card and the lamp ride with the watcher
    card.add(w2Lit(T, new T.PlaneGeometry(2.3, 0.56), 0x1b2233, [0.84, 0, -0.01]));
    card.position.set(0.55, -2, -6);
    camera.add(card, lamp);
    scene.add(sea, camera);
    scene.background = bg;
    camera.position.set(0, 0, 9);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 12;
    let depth = 0,
      lampOn = false;
    const draw = () => {
      const day = Math.exp(-depth / 160);
      sea.position.y = depth / SEA_STEP;
      bg.setRGB(0.1 * day * day, 0.45 * day * Math.sqrt(day), 0.02 + 0.75 * day);
      S.sun.intensity = 2 * day;
      S.ambient.intensity = 0.03 + 1.1 * day + (lampOn ? 0.5 : 0);
      lamp.intensity = lampOn ? 14 : 0;
      chips.forEach((chip, i) => {
        const left = lampOn ? 1 : Math.exp(-depth / SEA_COLOURS[i][1]);
        chip.material.color.set(SEA_COLOURS[i][0]).lerp(new T.Color(0x05070c), 1 - left);
      });
      for (const b of beings) {
        b.tag.position.set(b.x, (depth - b.depth) / SEA_STEP - 1.35, 0);
        b.tag.visible = Math.abs(depth - b.depth) < 160;
      }
      panel.set([`Depth: ${depth} m`, depth < 200 ? "Sunlit sea" : depth < 1000 ? "Twilight sea" : "Midnight sea"]);
      const near = beings.find((b) => Math.abs(b.depth - depth) <= 100);
      S.say(
        (depth < 200
          ? "Near the top the sea is full of sunlight. Watch the colour card (red, orange, yellow, green, blue): going down, red light is soaked up first and blue goes deepest. "
          : depth < 1000
            ? "Only faint blue light is left, and by about 1,000 m no sunlight at all. "
            : "No sunlight reaches here. Almost every light you see is made by a living being, and most of it is blue, the colour that travels furthest in sea water. ") +
          (near
            ? {
                "sea sparkle":
                  "Sea sparkle are tiny floating beings who flash blue when waves stir them: some nights they light up beaches near Mumbai, Goa and Chennai.",
                lanternfish: "Lanternfish carry rows of small lights along their sides and belly.",
                hatchetfish:
                  "A hatchetfish glows along their belly, so a hunter looking up from below cannot see their dark shape.",
                "Atolla jellyfish":
                  "The Atolla jellyfish is red, and with no red light here red looks black. When attacked they flash a ring of blue.",
                anglerfish:
                  "The anglerfish dangles a lure that glows because glowing bacteria live inside: partners, each helping the other.",
              }[near.tag.userData.text]
            : "Depths for the colours are rough, and the animals are drawn much bigger than the sea is deep."),
      );
    };
    S.slider("Depth", [0, 2000, 700, 50], " m", (x) => ((depth = x), draw()));
    S.toggle("Switch on our lamp", false, (on) => ((lampOn = on), draw()));
    S.frame((dt, t) => {
      if (S.calm) return;
      beings.forEach((b, i) => (b.g.position.x = b.x + Math.sin(t * 0.5 + i * 2) * 0.35));
    });
  },
};

// ---------- light: the coin that appears when water is poured ----------
const CUP_R = 1.5; // the cup's inside radius
const CUP_H = 2.4; // its height
const CUP_COIN = -0.9; // where the coin lies on the bottom (across)
const CUP_EYE = 4; // how far across the eye is
// where on the water's surface light from the coin must cross to reach the eye: the one place where the rule of bending
// holds (1.33 × sine of the angle in water = sine of the angle in air). With no water this is the straight line.
const cupCrossing = (level, eyeY) => {
  let lo = CUP_COIN,
    hi = CUP_EYE;
  for (let i = 0; i < 40; i++) {
    const x = (lo + hi) / 2,
      inWater = (x - CUP_COIN) / Math.hypot(x - CUP_COIN, level),
      inAir = (CUP_EYE - x) / Math.hypot(CUP_EYE - x, eyeY - level);
    if (1.33 * inWater < inAir) lo = x;
    else hi = x;
  }
  return (lo + hi) / 2;
};
SIMS["coin-in-the-cup"] = {
  title: "The coin that appears",
  run(S) {
    const { T, scene, camera } = S,
      half = [Math.PI / 2, Math.PI], // the back half of a round thing, so the cup is seen cut open
      steel = simMat(T, 0xb9c0cc, 0.3, { metalness: 0.6, side: T.DoubleSide }),
      wet = new T.MeshStandardMaterial({
        color: 0x4aa3e8,
        transparent: true,
        opacity: 0.45,
        roughness: 0.15,
        depthWrite: false,
        side: T.DoubleSide,
      }),
      water = new T.Group(),
      gold = simMat(T, 0xe0b040, 0.35, { metalness: 0.5 }),
      coinGeo = new T.CylinderGeometry(0.3, 0.3, 0.07, 24),
      ghost = new T.Mesh(coinGeo, new T.MeshBasicMaterial({ color: 0xffe9a0, transparent: true, opacity: 0.55 })),
      rod = (color, r, opacity = 1) => {
        const m = new T.Mesh(
          new T.CylinderGeometry(r, r, 1, 8),
          new T.MeshBasicMaterial({ color, transparent: opacity < 1, opacity }),
        );
        scene.add(m);
        return m;
      },
      inWater = rod(0xffe14a, 0.035),
      inAir = rod(0xffe14a, 0.035),
      sight = rod(0xffffff, 0.02, 0.6),
      eye = new T.Group(),
      seems = S.label("seems here", [0, 0, 0], 0.55),
      eyeName = S.label("eye", [0, 0, 0], 0.5),
      panel = mechText(S, [0, 1.5, 0], 0.011, 1, true),
      v = (x, y) => new T.Vector3(x, y, 0);
    water.add(
      new T.Mesh(new T.CylinderGeometry(CUP_R - 0.02, CUP_R - 0.02, 1, 32, 1, false, ...half), wet),
      new T.Mesh(new T.PlaneGeometry(CUP_R * 2 - 0.04, 1), wet),
    );
    eye.add(
      simShape(T, new T.SphereGeometry(0.3, 20, 14), 0xffffff, [0, 0, 0]),
      simShape(T, new T.SphereGeometry(0.15, 14, 10), 0x3a2a1a, [-0.2, 0, 0]),
    );
    scene.add(
      new T.Mesh(new T.CylinderGeometry(CUP_R + 0.06, CUP_R + 0.06, CUP_H, 40, 1, true, ...half), steel).translateY(
        CUP_H / 2,
      ),
      new T.Mesh(new T.CylinderGeometry(CUP_R + 0.06, CUP_R + 0.06, 0.1, 40, 1, false, ...half), steel).translateY(
        -0.05,
      ),
      simShape(T, new T.BoxGeometry(11, 0.2, 5), 0x7a5a3c, [1, -0.2, 0]),
      simAt(new T.Mesh(coinGeo, gold), CUP_COIN, 0.04, -0.02),
      water,
      ghost,
      eye,
    );
    S.label("coin", [CUP_COIN, -0.55, 0], 0.5);
    camera.position.set(1.3, 2.9, 9.3);
    S.orbit.target.set(1.3, 2.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 16;
    let level = 0,
      eyeY = 3.6;
    const draw = () => {
      const cross = cupCrossing(level, eyeY),
        slope = (eyeY - level) / (CUP_EYE - cross),
        atEdge = level + (CUP_R - cross) * slope, // how high the light is when it passes the cup's wall
        seen = cross < CUP_R && atEdge >= CUP_H,
        surface = v(cross, level),
        stop = seen
          ? v(CUP_EYE, eyeY)
          : cross < CUP_R
            ? v(CUP_R, atEdge)
            : v(CUP_R, (level * (CUP_R - CUP_COIN)) / (cross - CUP_COIN)),
        seemsAt = v(CUP_COIN, level - slope * (cross - CUP_COIN));
      water.visible = level > 0.01;
      water.scale.y = Math.max(level, 0.01);
      water.position.y = level / 2;
      eye.position.set(CUP_EYE, eyeY, 0);
      eye.rotation.z = Math.atan2(eyeY - level, CUP_EYE - cross);
      eyeName.position.set(CUP_EYE, eyeY + 0.6, 0);
      inWater.visible = cross < CUP_R && level > 0.01;
      if (inWater.visible) simLay(T, inWater, v(CUP_COIN, 0.08), surface);
      simLay(T, inAir, cross < CUP_R ? surface : v(CUP_COIN, 0.08), stop);
      inAir.material.color.set(seen ? 0xffe14a : 0xff6a4a);
      inWater.material.color.set(seen ? 0xffe14a : 0xff6a4a);
      ghost.visible = sight.visible = seems.visible = seen && level > 0.3;
      if (ghost.visible) {
        ghost.position.set(CUP_COIN, seemsAt.y, -0.02);
        simLay(T, sight, seemsAt, surface);
        seems.position.set(CUP_COIN - 0.2, seemsAt.y + 0.5, 0);
      }
      panel.set([seen ? "The eye sees the coin" : "The cup's wall hides the coin"]);
      S.say(
        !seen
          ? "The coin has not moved, but the eye cannot see it: light from the coin that heads for the eye hits the wall of the cup (the red line). Pour in water, or lift the eye."
          : level > 0.3
            ? "Light from the coin bends as it leaves the water, and the bent path just clears the cup's edge. The eye and brain trace light straight back, so the coin seems to sit higher than it is (the pale coin). A heron spearing a fish must aim below where the fish seems to be."
            : "From up here the eye looks straight down over the edge at the coin. Lower the eye until the wall just hides the coin, then pour in water.",
      );
    };
    S.slider("Water", [0, 100, 100, 5], "%", (x) => ((level = (x / 100) * CUP_H * 0.95), draw()));
    S.slider("Eye height", [2.8, 5.4, 3.6, 0.1], "", (x) => ((eyeY = x), draw()));
  },
};

// ---------- light: the 8-minute wait ----------
const SUN_LIGHT_MIN = 8.317; // minutes sunlight takes to reach the Earth (499 seconds)
// the three nearest planets: how far from the Sun (Earth = 1), the angle each is drawn at, colour and drawn size
const SUN_NEAR = [
  ["Mercury", 0.387, 2.3, 0xa9a39a, 0.25],
  ["Venus", 0.723, 4.1, 0xe8d6a8, 0.34],
  ["Earth", 1, -0.9, 0x3f7fe0, 0.36],
];
SIMS["eight-minute-wait"] = {
  title: "The 8-minute wait",
  run(S) {
    const { T, scene, camera } = S,
      AU = 10,
      ring = new T.Mesh(
        new T.TorusGeometry(1, 0.012, 8, 120).rotateX(Math.PI / 2),
        new T.MeshBasicMaterial({ color: 0xfff3a0 }),
      ),
      shell = w2Lit(T, new T.SphereGeometry(1, 40, 24), 0xfff3a0, [0, 0, 0], 0.08),
      planets = SUN_NEAR.map(([name, far, angle, color, size]) => {
        const at = [Math.cos(angle) * far * AU, 0, -Math.sin(angle) * far * AU],
          circle = Array.from({ length: 96 }, (_, i) => [
            Math.cos(i / 15.28) * far * AU,
            0,
            Math.sin(i / 15.28) * far * AU,
          ]);
        scene.add(simShape(T, new T.SphereGeometry(size, 24, 16), color, at), w2Line(T, circle, 0x52608a, true));
        return { name, far, at, tag: S.label(name, [at[0], 0.95, at[2]], 1) };
      }),
      panel = mechText(S, [0.5, 0, 1], 0.021, 2, true);
    shell.material.depthWrite = false;
    scene.add(
      w2Lit(T, new T.SphereGeometry(0.75, 32, 20), 0xffd54a, [0, 0, 0]),
      ring,
      shell,
      simShape(T, new T.SphereGeometry(0.1, 12, 8), 0xcfd3da, [planets[2].at[0] + 0.6, 0.1, planets[2].at[2]]),
    );
    S.label("Sun", [0, 1.4, 0], 1);
    camera.position.set(0.5, 13, 16);
    S.orbit.target.set(0.5, 0, 1);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 26;
    let playing = !S.calm,
      mine = false;
    const time = S.slider("Minutes since the flash", [0, 10, 2, 0.1], " min", (min) => {
      if (!mine) playing = false; // the child moved the slider: stop running by ourselves
      const r = Math.max(0.001, (min / SUN_LIGHT_MIN) * AU),
        whole = Math.floor(min + 1e-6),
        here = min >= SUN_LIGHT_MIN;
      ring.scale.setScalar(r);
      shell.scale.setScalar(r);
      for (const p of planets) p.tag.userData.set(min >= p.far * SUN_LIGHT_MIN ? `${p.name} sees it` : p.name);
      panel.set([
        `Since the flash: ${whole} min ${Math.round((min - whole) * 60)} s`,
        `Light has gone ${+(min * 1.8).toFixed(1)} crore km`,
      ]);
      S.say(
        here
          ? "Only now, 8 minutes and 20 seconds later, can anyone on Earth see the flash. The Sun you see is always the Sun as it was about 8 minutes ago. Light from the Moon takes just over 1 second, and light from the nearest other star about 4 years."
          : "A flash has just burst out on the Sun, but nobody on Earth can know yet: its light is still on the way (the ring), going 3 lakh km every second. The Sun and planets are drawn far too big; the gaps between them are to scale.",
      );
    });
    const set = (min) => {
      mine = true;
      time.set(min);
      mine = false;
    };
    let now = 2;
    S.buttons([["⚡ Flash again", () => ((now = 0), (playing = !S.calm), set(0))]]);
    S.frame((dt) => {
      if (!playing) return;
      now = Math.min(10, now + dt * 0.6);
      set(+now.toFixed(2));
      if (now >= 10) playing = false;
    });
  },
};

// ---------- waves: a grain of puffed rice on a water wave ----------
const TANK_LONG = 9;
const TANK_WAVE = 4.5; // one wavelength
SIMS["grain-on-the-wave"] = {
  title: "Puffed rice on a wave",
  run(S) {
    const { T, scene, camera } = S,
      K = WAVE_TAU / TANK_WAVE,
      NX = 90,
      pos = new Float32Array((NX + 1) * 9),
      idx = [],
      geo = new T.BufferGeometry(),
      bits = waveDots(T, 36, 0xd8efff, 0.075),
      rice = simShape(T, new T.SphereGeometry(0.17, 16, 12), 0xfff4d6, [0, 0, 0]),
      riceName = S.label("puffed rice", [0, 0, 0], 0.5),
      bed = simShape(T, new T.BoxGeometry(TANK_LONG, 1, 2), 0xc9a66b, [0, 0, 0]),
      loops = [0, 1, 2, 3, 4].map(() => {
        const l = new T.LineLoop(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffffff }));
        scene.add(l);
        return l;
      }),
      clock = waveClock(S, 0.3),
      panel = mechText(S, [0, 0, 0], 0.0115, 2, true),
      energy = simArrow(S, 0xffd166, 0.06);
    for (let i = 0; i < NX; i++) {
      const a = i * 3;
      idx.push(a, a + 3, a + 1, a + 1, a + 3, a + 4, a, a + 2, a + 3, a + 2, a + 5, a + 3);
    }
    geo.setAttribute("position", new T.BufferAttribute(pos, 3));
    geo.setIndex(idx);
    rice.scale.set(1.5, 0.8, 1);
    scene.add(
      new T.Mesh(
        geo,
        new T.MeshStandardMaterial({
          color: 0x3f97e0,
          transparent: true,
          opacity: 0.6,
          roughness: 0.2,
          side: T.DoubleSide,
          depthWrite: false,
        }),
      ),
      bits,
      rice,
      bed,
      simAt(
        new T.LineSegments(
          new T.EdgesGeometry(new T.BoxGeometry(TANK_LONG, 5.6, 2)),
          new T.LineBasicMaterial({ color: 0x9fb4d8 }),
        ),
        0,
        -1.8,
        0,
      ),
    );
    energy.set(-1.6, 1.25, 0, 3.2, 0, 0);
    S.label("the wave's energy", [0, 1.8, 0], 0.75);
    camera.position.set(0, 0.6, 11.5);
    S.orbit.target.set(0, -1.4, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 17;
    let amp = 0.35,
      deep = 4,
      phase = 0,
      last = 0;
    // where the bit of water that rests at (x, y) is now: it goes round an oval, flatter and smaller further down
    const bit = (x, y) => {
        const across = Math.cosh(K * (y + deep)) / Math.sinh(K * deep),
          up = Math.sinh(K * (y + deep)) / Math.sinh(K * deep),
          a = K * x - phase;
        return [x - amp * across * Math.sin(a), y + amp * up * Math.cos(a)];
      },
      rest = (j) => (j ? (-(j - 0.5) / 4) * deep * 0.95 : 0), // the grain on top, then four depths
      draw = () => {
        for (let i = 0; i <= NX; i++) {
          const [x, y] = bit(-TANK_LONG / 2 + (i * TANK_LONG) / NX, 0),
            cx = simClamp(x, -TANK_LONG / 2, TANK_LONG / 2);
          pos.set([cx, y, 1, cx, y, -1, cx, -deep, 1], i * 9);
        }
        geo.attributes.position.needsUpdate = true;
        geo.computeVertexNormals();
        for (let i = 0; i < 36; i++) {
          const [x, y] = bit(-4 + (i % 9), rest(1 + Math.floor(i / 9)));
          bits.userData.put(i, x, y, 1.03);
        }
        bits.userData.done();
        const [x, y] = bit(0, 0);
        rice.position.set(x, y + 0.08, 1);
        riceName.position.set(x, y + 0.6, 1);
        panel.set([`Waves gone past: ${Math.floor(phase / WAVE_TAU)}`, "The rice: still in the middle"]);
      },
      shape = () => {
        bed.scale.y = Math.max(0.05, 4.55 - deep);
        bed.position.y = -deep - (4.55 - deep) / 2;
        const keep = phase;
        loops.forEach((l, j) => {
          const pts = [];
          for (let i = 0; i < 40; i++) {
            phase = (i / 40) * WAVE_TAU;
            pts.push(new T.Vector3(...bit(0, rest(j)), 1.04));
          }
          l.geometry.setFromPoints(pts);
        });
        phase = keep;
        draw();
        S.say(
          deep > 1.5
            ? "Waves run across, but the puffed rice only goes round a small circle and comes back: up and forward on the crest, down and back in the dip. Each bit of water (pale dots) does the same, in smaller circles deeper down. A wave carries energy across, not water."
            : "In shallow water the bottom is in the way: the circles are squashed flat, and the wave travels more slowly. The rice still comes back to where it began. A wave carries energy across, not water.",
        );
      };
    S.slider("Wave height", [0.15, 0.5, 0.35, 0.05], "", (x) => ((amp = x), shape()));
    S.slider("Water depth", [0.6, 4, 4, 0.2], "", (x) => ((deep = x), shape()));
    S.buttons([clock.button]);
    S.frame(() => {
      // shallow water waves are slower: the same wave takes longer to pass
      phase += (clock.t - last) * 2.4 * Math.sqrt(Math.tanh(K * deep));
      last = clock.t;
      draw();
    });
  },
};

// ---------- fields: which way is down? ----------
// how hard the Earth pulls on each kilogram at sea level, in newtons, at a latitude in degrees (the 1980 world formula)
const pullAtLatitude = (lat) => {
  const s = Math.sin((lat * Math.PI) / 180) ** 2,
    s2 = Math.sin((2 * lat * Math.PI) / 180) ** 2;
  return 9.780327 * (1 + 0.0053024 * s - 0.0000058 * s2);
};
SIMS["which-way-is-down"] = {
  title: "Which way is down?",
  run(S) {
    const { T, scene, camera } = S,
      R = 3,
      world = new T.Group(),
      thread = simMat(T, 0xf2f2f2, 0.6),
      brassy = simMat(T, 0xe0b040, 0.35, { metalness: 0.5 }),
      plumb = (lat, lon, size) => {
        const g = new T.Group(),
          out = onEarth(T, lat, lon, 1);
        g.add(
          simRod(T, [0, R + 0.25 * size, 0], [0, R + 1.5 * size, 0], 0.02 * size, thread),
          simAt(
            new T.Mesh(new T.ConeGeometry(0.13 * size, 0.34 * size, 16).rotateX(Math.PI), brassy),
            0,
            R + 0.25 * size,
            0,
          ),
          simShape(T, new T.BoxGeometry(0.5 * size, 0.06 * size, 0.06 * size), 0x8a5a2b, [0, R + 1.5 * size, 0]),
        );
        g.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), out);
        world.add(g);
        return g;
      },
      mine = plumb(0, 78, 1),
      pull = simArrow(S, 0xff5a4a, 0.07),
      name = S.label("down", [0, 0, 0], 0.8),
      panel = mechText(S, [0, 0, 0], 0.011, 2, true);
    world.add(
      new T.Mesh(new T.SphereGeometry(R, 64, 40), new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 })),
      pull.g,
    );
    for (const [lat, lon] of [
      [62, -100],
      [-33, 146],
      [-28, 25],
      [-8, -60],
      [50, 10],
      [38, 138],
      [-80, 0],
    ])
      plumb(lat, lon, 0.8);
    scene.add(world);
    camera.position.copy(onEarth(T, 10, 13, 10.8));
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    let lat = 13,
      bulge = false;
    const draw = () => {
      const out = onEarth(T, lat, 78, 1),
        g = pullAtLatitude(lat),
        long = 0.8 + ((g - 9.78) / 0.052) * 0.7, // the change in the pull, drawn far too big
        side = lat >= 0 ? "north" : "south",
        place = { 13: " (Chennai)", 28: " (Delhi)", 8: " (Kanyakumari)", 0: " (the equator)" }[lat] || "";
      world.scale.set(bulge ? 1.045 : 1, bulge ? 0.978 : 1, bulge ? 1.045 : 1);
      mine.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), out);
      // the arrow stands beside the thread (a little to the east of it), its tip at the ground
      const east = new T.Vector3(0, 1, 0).cross(onEarth(T, 0, 78, 1)).multiplyScalar(-0.45),
        from = out
          .clone()
          .multiplyScalar(R + 0.1 + long)
          .add(east);
      pull.set(from.x, from.y, from.z, -out.x * long, -out.y * long, -out.z * long);
      name.position.copy(out.multiplyScalar(R + 2.2));
      panel.set([
        Math.abs(lat) === 90 ? `The ${side} pole` : lat ? `${Math.abs(lat)}° ${side}${place}` : "The equator",
        `Pull on 1 kg: ${g.toFixed(2)} newtons`,
      ]);
      S.say(
        bulge
          ? "The spinning Earth bulges a little at the equator (drawn about 20 times too big). There you stand further from the centre, and you are swung round fastest: both make the pull a little weaker. A real plumb line points very nearly, not exactly, at the centre."
          : "A plumb line is a weight on a thread: it shows which way is down. Everywhere on the Earth, down is towards the Earth's centre, so nobody is upside down. The pull (red arrow) is a little stronger near the poles: only about half of one part in a hundred, drawn much bigger here.",
      );
    };
    S.slider("Where you stand", [-90, 90, 13, 1], "°", (x) => ((lat = x), draw()));
    S.toggle("Show the Earth's bulge", false, (on) => ((bulge = on), draw()));
  },
};

// ---------- flight: a cheel soars on a thermal ----------
const SOAR_M = 20; // metres for each step in the scene
const SOAR_SPEED = 10; // the bird's gliding speed, metres a second (a round figure for the model)
// how fast the warm air rises at a distance from the middle of the thermal (strongest in the middle, gone by about 70 m)
const soarLift = (strength, far) => strength * Math.exp(-((far / 35) ** 2));
// how far over the bird must tip to fly a circle of this size, and how fast they sink through the air when tipped that far
const soarBank = (circle) => Math.atan((SOAR_SPEED * SOAR_SPEED) / (9.8 * circle));
const soarSink = (circle) => 0.8 / Math.cos(soarBank(circle)) ** 1.5;
SIMS["soar-on-thermal"] = {
  title: "Soaring on rising air",
  run(S) {
    const { T, scene, camera } = S,
      rnd = simRandom(31),
      TOP = 12,
      dark = simMat(T, 0x5a3d28, 0.8, { side: T.DoubleSide }),
      bird = new T.Group(),
      wing = (side) => {
        const g = new T.BufferGeometry().setFromPoints(
          [
            [0.22, 0, 0],
            [-0.2, 0, 0],
            [-0.12, 0.1, side * 0.95],
            [0.22, 0, 0],
            [-0.12, 0.1, side * 0.95],
            [0.12, 0.1, side * 0.9],
          ].map((p) => new T.Vector3(...p)),
        );
        g.computeVertexNormals();
        return new T.Mesh(g, dark);
      },
      tail = new T.Mesh(new T.ConeGeometry(0.2, 0.42, 3), dark),
      air = waveDots(T, 70, 0xffb46a, 0.06),
      puffs = Array.from({ length: 70 }, () => ({ far: Math.sqrt(rnd()) * 60, turn: rnd() * 7, up: rnd() * TOP })),
      drop = new T.Line(
        new T.BufferGeometry().setFromPoints([new T.Vector3(), new T.Vector3(0, -1, 0)]),
        new T.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.5 }),
      ),
      name = S.label("cheel (black kite)", [0, 0, 0], 1.1),
      clock = waveClock(S, 2),
      panel = mechText(S, [0, 5, 0], 0.022, 2, true);
    tail.rotation.z = -Math.PI / 2;
    tail.scale.z = 0.12;
    tail.position.x = -0.55;
    bird.add(
      simAt(new T.Mesh(new T.SphereGeometry(1, 16, 10), dark), 0, 0, 0),
      wing(1),
      wing(-1),
      tail,
      simShape(T, new T.ConeGeometry(0.05, 0.14, 8).rotateZ(-Math.PI / 2), 0xe0b040, [0.5, 0, 0]),
    );
    bird.children[0].scale.set(0.42, 0.1, 0.11);
    bird.scale.setScalar(3.2);
    bird.rotation.order = "YXZ";
    scene.add(
      simShape(T, new T.BoxGeometry(16, 0.2, 16), 0x7fa05a, [0, -0.1, 0]),
      simShape(T, new T.CylinderGeometry(2.2, 2.2, 0.04, 40), 0x4a4640, [0, 0.02, 0]),
      simAt(
        new T.Mesh(
          new T.CylinderGeometry(2.6, 1.9, TOP, 32, 1, true),
          new T.MeshBasicMaterial({
            color: 0xffb46a,
            transparent: true,
            opacity: 0.1,
            side: T.DoubleSide,
            depthWrite: false,
          }),
        ),
        0,
        TOP / 2,
        0,
      ),
      air,
      bird,
      drop,
    );
    S.label("hot dark ground", [0, 0.6, 3], 1);
    S.label("warm air rising", [0, 12.7, 0], 1);
    camera.position.set(0, 8, 17.5);
    S.orbit.target.set(0, 6.2, 0);
    S.orbit.minDistance = 10;
    S.orbit.maxDistance = 30;
    let strength = 3,
      circle = 20,
      high = 90,
      round = 0,
      last = 0;
    const draw = () => {
        const climb = soarLift(strength, circle) - soarSink(circle),
          r = circle / SOAR_M,
          y = high / SOAR_M;
        bird.position.set(Math.cos(round) * r, y, Math.sin(round) * r);
        bird.rotation.set(soarBank(circle), -round - Math.PI / 2, 0);
        drop.position.copy(bird.position);
        drop.scale.y = y;
        name.position.set(bird.position.x, y + 1.3, bird.position.z);
        puffs.forEach((p, i) => {
          const f = p.far / SOAR_M;
          air.userData.put(i, Math.cos(p.turn) * f, p.up, Math.sin(p.turn) * f, soarLift(1, p.far) > 0.05 ? 1 : 0.001);
        });
        air.userData.done();
        panel.set([
          `Height: ${Math.round(high / 5) * 5} m`,
          climb > 0.05 ? "Climbing ▲" : climb < -0.05 ? "Sinking ▼" : "Staying level",
        ]);
        return climb;
      },
      tell = () => {
        const climb = draw();
        S.say(
          strength === 0
            ? "No warm air is rising now, as on a cloudy day or in the early morning. The cheel can only glide slowly down, or flap. Thermals are not always there to be found."
            : climb > 0.05
              ? "The Sun heats the dark ground, the ground warms the air above, and the warm air rises: a thermal. The cheel circles inside with wings held still. The air goes up faster than the bird sinks through it, so the bird climbs without flapping. (The bird is drawn far too big.)"
              : circle > 30
                ? "This circle is too wide: most of it lies outside the rising air, so the cheel sinks. Try a tighter circle."
                : "A tight circle keeps the cheel in the strongest air, but the wings must tip over steeply, and steeply tipped wings sink faster. Here the air does not rise fast enough to make up for it.",
        );
      };
    S.slider("Rising air", [0, 4, 3, 0.5], "", (x) => ((strength = x), tell()));
    S.slider("Circle size", [10, 70, 20, 5], " m", (x) => ((circle = x), tell()));
    S.buttons([clock.button]);
    S.frame(() => {
      const dt = clock.t - last;
      last = clock.t;
      if (!dt) return;
      round += (dt * SOAR_SPEED) / circle;
      // the climb is shown four times faster than life, so a minute's climb takes a quarter of a minute
      high = simClamp(high + (soarLift(strength, circle) - soarSink(circle)) * dt * 4, 15, 225);
      for (const p of puffs) p.up = (p.up + (dt * 4 * soarLift(strength, p.far)) / SOAR_M) % TOP;
      draw();
    });
  },
};

// ---------- maps: a room seen from above ----------
SIMS["birds-eye-room"] = {
  title: "A room from above",
  run(S) {
    const { T, scene, camera } = S,
      things = new T.Group(),
      wall = simMat(T, 0xe9dcc3, 0.9),
      box = (w, h, d, color, x, z, y = 0) =>
        things.add(simShape(T, new T.BoxGeometry(w, h, d), color, [x, y + h / 2, z])),
      round = (r, h, color, x, z, y = 0) =>
        things.add(simShape(T, new T.CylinderGeometry(r, r, h, 32), color, [x, y + h / 2, z])),
      floor = new T.Mesh(
        new T.PlaneGeometry(6, 5).rotateX(-Math.PI / 2),
        new T.MeshStandardMaterial({
          roughness: 0.9,
          map: simSkin(T, 600, 500, (g) => {
            g.fillStyle = "#d9c7a3";
            g.fillRect(0, 0, 600, 500);
            g.strokeStyle = "#a08c68";
            g.lineWidth = 4;
            for (let i = 0; i <= 6; i++) g.strokeRect(i * 100, 0, 0, 500);
            for (let j = 0; j <= 5; j++) g.strokeRect(0, j * 100, 600, 0);
          }),
        }),
      ),
      north = simArrow(S, 0xd9482b, 0.06),
      names = [
        ["bed", -1.9, 0.9, -1.7],
        ["table", 0.9, 1.35, -0.4],
        ["cupboard", 2.2, 2.5, -2.2],
        ["water pot", -2.4, 1.1, 1.8],
        ["door", 3, 2.3, 0.9],
        ["mat", -0.3, 0.35, 1.3],
      ].map(([text, x, y, z]) => ({ y, tag: S.label(text, [x, y, z], 0.55) })),
      panel = mechText(S, [0, 0.5, 0], 0.012, 3, true);
    // three walls and a low step at the front (so we can see in), with a gap for the door
    for (const [w, h, d, x, z] of [
      [6.2, 2.4, 0.1, 0, -2.55],
      [0.1, 2.4, 5, -3.05, 0],
      [0.1, 2.4, 2.8, 3.05, -1.1],
      [0.1, 2.4, 1, 3.05, 2],
      [6.2, 0.12, 0.1, 0, 2.55],
    ])
      things.add(simAt(new T.Mesh(new T.BoxGeometry(w, h, d), wall), x, h / 2, z));
    box(2.1, 0.5, 1.2, 0x4f7fc9, -1.9, -1.8);
    box(0.5, 0.14, 0.9, 0xf4f1ea, -2.6, -1.8, 0.5);
    round(0.65, 0.08, 0x9a6a3c, 0.9, -0.4, 0.7);
    round(0.08, 0.7, 0x7a5230, 0.9, -0.4);
    round(0.12, 0.25, 0xc9ccd4, 1.1, -0.3, 0.78);
    box(1.1, 2, 0.55, 0x8a5a2b, 2.2, -2.2);
    box(1.5, 0.03, 0.9, 0xc94f4f, -0.3, 1.3);
    things.add(simShape(T, new T.SphereGeometry(0.38, 24, 16), 0xb5653c, [-2.4, 0.38, 1.8]));
    scene.add(floor, things);
    north.set(-2.5, 0.06, 0.6, 0, 0, -1.1);
    S.label("N", [-2.5, 0.3, -0.8], 0.6);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 18;
    let up = 0.2,
      flat = 0;
    const draw = () => {
      const tilt = (12 + up * 77.9) * (Math.PI / 180),
        above = up > 0.85;
      things.scale.y = 1 - flat * 0.97;
      for (const n of names) n.tag.position.y = n.y * things.scale.y + 0.15;
      S.orbit.target.set(0, 0.7 * (1 - up), 0);
      camera.position.set(0, S.orbit.target.y + Math.sin(tilt) * 10.5, Math.cos(tilt) * 10.5);
      panel.set(
        above
          ? ["Seen from above:", "bed = a rectangle", "table, pot = circles"]
          : [flat > 0.5 ? "A flat map, from the side" : "Seen from the side"],
      );
      S.say(
        above && flat > 0.5
          ? "Now the room is squashed flat, like a drawing on paper: this is a map. A map is a view from above, made smaller, with an arrow for north and a key that says what each shape stands for."
          : above
            ? "From straight above, the bed is a rectangle, the round table and the water pot are circles, and the door is a gap in the wall. You can no longer tell how tall anything is. Count the floor tiles to find how far apart things are."
            : flat > 0.5
              ? "Seen from the side, flat things almost vanish. A map only makes sense when you look down on it: fly up."
              : "This is how a room looks from the doorway: you see the sides of things and how tall they are. A bird overhead sees a different picture. Fly up to look straight down.",
      );
    };
    S.slider("Fly up", [0, 100, 20, 5], "%", (x) => ((up = x / 100), draw()));
    S.slider("Squash flat", [0, 100, 0, 5], "%", (x) => ((flat = x / 100), draw()));
  },
};

// ---------- earthquakes: the sticking fault ----------
const FAULT_CREEP = 0.04; // metres a year the two plates move past each other in this model
// the slips of one made-up fault over 400 years: the stuck rocks give way whenever the stored bend passes a limit that is
// different every time, so the jumps come at no steady beat (the same list every time the scene opens)
const faultSlips = () => {
  const rnd = simRandom(3),
    list = [];
  let stored = 0,
    total = 0,
    limit = 0.4 + 6 * rnd() ** 2.2;
  for (let year = 1; year <= 400; year++) {
    stored += FAULT_CREEP;
    if (stored < limit) continue;
    const slip = stored * (0.6 + 0.4 * rnd());
    stored -= slip;
    total += slip;
    list.push({ year, slip, total });
    limit = 0.4 + 6 * rnd() ** 2.2;
  }
  return list;
};
SIMS["sticking-fault"] = {
  title: "The sticking fault",
  run(S) {
    const { T, scene, camera } = S,
      slips = faultSlips(),
      M = 0.25, // scene steps for each metre the land moves (drawn far too big beside the size of the land)
      geo = new T.PlaneGeometry(10, 6, 60, 12).rotateX(-Math.PI / 2),
      flat = geo.attributes.position.array.slice(),
      land = new T.Mesh(
        geo,
        new T.MeshStandardMaterial({
          roughness: 0.95,
          side: T.DoubleSide,
          map: simSkin(T, 512, 512, (g) => {
            // fields in rows that run straight across the fault, and one road
            for (let i = 0; i < 16; i++) {
              g.fillStyle = i === 7 ? "#6b6b6b" : i % 2 ? "#8fb35c" : "#b9c96a";
              g.fillRect(0, i * 32, 512, 32);
            }
            g.fillStyle = "#fff";
            for (let x = 0; x < 512; x += 40) g.fillRect(x, 238, 22, 4);
          }),
        }),
      ),
      rings = waveFronts(T, 3, 0xffffff, 0.1),
      pushes = [simArrow(S, 0xffd166, 0.08), simArrow(S, 0xffd166, 0.08)],
      panel = mechText(S, [0, 0, 0], 0.014, 3, true);
    scene.add(
      land,
      simShape(T, new T.BoxGeometry(4.96, 2.2, 6), 0x8a6a4a, [-2.52, -1.13, 0]),
      simShape(T, new T.BoxGeometry(4.96, 2.2, 6), 0x9a7650, [2.52, -1.13, 0]),
      simShape(T, new T.BoxGeometry(0.08, 2.2, 6), 0x2a2018, [0, -1.13, 0]),
      w2Lit(T, new T.SphereGeometry(0.16, 16, 12), 0xff5a4a, [0, -1.3, 3.02]),
      simAt(
        new T.Mesh(
          new T.TorusGeometry(0.22, 0.04, 8, 24).rotateX(Math.PI / 2),
          new T.MeshBasicMaterial({ color: 0xff5a4a }),
        ),
        0,
        0.05,
        2.85,
      ),
      rings,
    );
    rings.position.y = 0.06;
    pushes[0].set(-4.2, 0.25, 1.2, 0, 0, -2.2);
    pushes[1].set(4.2, 0.25, -1.2, 0, 0, 2.2);
    S.label("focus", [0.75, -1.3, 3.05], 0.5);
    S.label("epicentre", [1.1, 0.45, 2.9], 0.5);
    S.label("fault", [0, 0.6, -3], 0.75);
    camera.position.set(4.5, 7, 9.5);
    S.orbit.target.set(0, -0.4, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 20;
    let playing = !S.calm,
      mine = false,
      now = 250,
      since = 99; // seconds since the last slip was seen
    const years = S.slider("Years gone by", [0, 400, 250, 1], "", (year) => {
      if (!mine) playing = false; // the child moved the slider: stop running by ourselves
      const past = slips.filter((s) => s.year <= year),
        latest = past[past.length - 1],
        slipped = latest ? latest.total : 0,
        stored = year * FAULT_CREEP - slipped,
        p = geo.attributes.position;
      // far from the fault the land moves steadily; near it the land is held back and bends (the stored part), and only
      // the part that has slipped shows as a clean break
      for (let i = 0; i < p.count; i++) {
        const x = flat[i * 3];
        p.setZ(i, flat[i * 3 + 2] + M * (Math.sign(x) * (slipped / 2) + (stored / Math.PI) * Math.atan(x / 0.7)));
      }
      p.needsUpdate = true;
      if (latest && latest.year === year) since = 0;
      panel.set([
        `Year ${year}`,
        `Bend stored: ${stored.toFixed(1)} m`,
        `Slips: ${past.filter((s) => s.slip < 1.5).length} small, ${past.filter((s) => s.slip >= 1.5).length} big`,
      ]);
      S.say(
        latest && year - latest.year < 6
          ? `Slip! In year ${latest.year} the stuck rocks jumped ${latest.slip.toFixed(1)} m in a few seconds, and the bent land sprang back straight on each side. That is an earthquake. The slip begins at the focus, deep down; the epicentre is the place on the surface right above.`
          : "Two plates creep past each other a few centimetres a year, but at the fault the rocks are stuck. So the land bends (see the road) and stores energy like a pulled rubber band, until it slips. Can you tell which year the next slip will come? Nobody can, and real faults are far more complicated than this model.",
      );
    });
    const set = (year) => {
      mine = true;
      years.set(year);
      mine = false;
    };
    S.buttons([
      [
        "▶ Let the years run",
        () => {
          if (now >= 400) now = 0;
          if (S.calm) set((now = Math.min(400, now + 5)));
          else playing = true;
        },
      ],
    ]);
    S.frame((dt) => {
      since += dt;
      // waves spreading from the epicentre for a few seconds after a slip
      rings.userData.put(
        S.calm || since > 3
          ? []
          : [0, 1, 2].map((i) => [0, 2.85, Math.max(0.01, (since - i * 0.4) * 3), 1 - since / 3]),
      );
      if (!playing) return;
      now = Math.min(400, now + dt * 6);
      if (Math.floor(now) !== years.year) set((years.year = Math.floor(now)));
      if (now >= 400) playing = false;
    });
  },
};

// ---------- symmetry: fold or turn ----------
// each shape is drawn by how far its edge is from the middle in every direction (angle a, from the right, anticlockwise)
const FOLD_SHAPES = [
  { name: "Flower", color: 0xe84a7a, folds: 5, turns: 5, edge: (a) => 1.25 + 0.55 * Math.cos(5 * (a - Math.PI / 2)) },
  {
    name: "Kolam",
    color: 0xf5f0e6,
    folds: 4,
    turns: 4,
    edge: (a) => 1.3 + 0.4 * Math.cos(4 * a) + 0.25 * Math.cos(8 * a),
  },
  { name: "Pinwheel", color: 0x4fb0e8, folds: 0, turns: 4, edge: (a) => 0.6 + 1.2 * (((a * 2) / Math.PI + 4) % 1) },
  {
    name: "Leaf",
    color: 0x4f9d4f,
    folds: 1,
    turns: 1,
    // a real leaf: one side has a small bite, so the halves only nearly match
    edge: (a) =>
      1.05 +
      0.55 * Math.cos(a - Math.PI / 2) +
      0.25 * Math.cos(2 * a - Math.PI) -
      0.16 * Math.exp(-(((a - 0.5) / 0.18) ** 2)),
  },
];
// the flat shape between two angles, as a fan of thin triangles from the middle
const foldFan = (T, edge, from, to) => {
  const pts = [];
  for (let i = 0; i < 120; i++) {
    const a = from + ((to - from) * i) / 120,
      b = from + ((to - from) * (i + 1)) / 120;
    pts.push(new T.Vector3(), new T.Vector3(Math.cos(a) * edge(a), Math.sin(a) * edge(a), 0));
    pts.push(new T.Vector3(Math.cos(b) * edge(b), Math.sin(b) * edge(b), 0));
  }
  const g = new T.BufferGeometry().setFromPoints(pts);
  g.computeVertexNormals();
  return g;
};
SIMS["fold-or-turn"] = {
  title: "Fold or turn",
  run(S) {
    const { T, scene, camera } = S,
      paper = (color, opacity = 1) =>
        new T.MeshBasicMaterial({
          color,
          side: T.DoubleSide,
          transparent: opacity < 1,
          opacity,
          depthWrite: opacity === 1,
        }),
      left = new T.Mesh(new T.BufferGeometry(), paper(0xffffff)),
      right = new T.Mesh(new T.BufferGeometry(), paper(0xffffff)),
      hinge = new T.Group(),
      copy = new T.Mesh(new T.BufferGeometry(), paper(0xffffff, 0.45)),
      mark = w2Lit(T, new T.SphereGeometry(0.09, 12, 8), 0x1b2233, [0, 0, 0]),
      lines = new T.Group(),
      panel = mechText(S, [0, 0, 0], 0.0105, 2, true);
    hinge.add(right);
    copy.add(mark);
    copy.position.z = 0.12;
    lines.position.z = 0.05;
    scene.add(left, hinge, copy, lines);
    camera.position.set(0, 0, 7.4);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 12;
    let shape = FOLD_SHAPES[0],
      turn = 36,
      fold = 0,
      answer = false;
    const draw = () => {
      const fits = turn % (360 / shape.turns) === 0,
        folded = fold > 0.02,
        nth = Math.round(turn / (360 / shape.turns));
      hinge.rotation.y = -fold * Math.PI;
      right.material.color.set(folded ? 0xffd98a : shape.color);
      copy.visible = !folded && turn > 0;
      copy.rotation.z = (turn * Math.PI) / 180;
      copy.material.color.set(fits ? 0x7dffb0 : 0xffffff);
      lines.visible = answer;
      panel.set([
        folded ? (fold > 0.97 ? "Folded in half" : "Folding…") : fits ? "The copy fits!" : "The copy does not fit",
        ...(answer ? [`Fold lines: ${shape.folds}. Turn fits: ${shape.turns}`] : []),
      ]);
      S.say(
        folded
          ? shape.folds === 0
            ? "Folded down the middle, the two halves do not match: bits stick out. A pinwheel has no fold line anywhere. Yet it fits itself when turned. A shape can have turning symmetry with no folding symmetry at all."
            : shape.name === "Leaf"
              ? "Folded down the middle, the two halves nearly match, but not quite: one side has a small bite. Living things are only ever nearly the same on both sides."
              : `Folded down the middle, one half lands exactly on the other. The fold is a line of symmetry. A ${shape.name.toLowerCase()} like this has ${shape.folds} such lines: can you find them all?`
          : fits && turn > 0
            ? shape.turns === 1
              ? "The leaf fits itself only after one whole turn, back where it started. That does not count: a leaf has no turning symmetry."
              : `It fits! That is fit number ${nth} of ${shape.turns} in one whole turn, so this ${shape.name.toLowerCase()} has turning symmetry of order ${shape.turns}.`
            : "Symmetry is a move that leaves a shape looking the same. Two moves to try: turn the pale copy until it fits exactly on the shape, and fold the shape in half to see if the halves match.",
      );
    };
    const pick = (to) => {
      shape = to;
      left.material.color.set(shape.color);
      simReshape(left, foldFan(T, shape.edge, Math.PI / 2, Math.PI * 1.5));
      simReshape(right, foldFan(T, shape.edge, -Math.PI / 2, Math.PI / 2));
      simReshape(copy, foldFan(T, shape.edge, 0, Math.PI * 2));
      mark.position.set(0, shape.edge(Math.PI / 2) - 0.25, 0.02);
      lines.clear();
      for (let i = 0; i < shape.folds; i++) {
        const a = Math.PI / 2 + (i * Math.PI) / shape.folds;
        lines.add(
          w2Line(
            T,
            [
              [Math.cos(a) * 2, Math.sin(a) * 2, 0],
              [-Math.cos(a) * 2, -Math.sin(a) * 2, 0],
            ],
            0x1b2233,
          ),
        );
      }
      draw();
    };
    S.buttons(FOLD_SHAPES.map((sh) => [sh.name, () => pick(sh)]));
    pick(shape);
    S.slider("Turn the copy", [0, 360, 36, 2], "°", (x) => ((turn = x), draw()));
    S.slider("Fold in half", [0, 100, 0, 5], "%", (x) => ((fold = x / 100), draw()));
    S.toggle("Show the answer", false, (on) => ((answer = on), draw()));
  },
};
