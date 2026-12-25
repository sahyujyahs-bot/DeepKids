/* 3D scenes for the big-idea topics: how we know, zero, chance and counting, space and time, the fate of the universe,
   the very small, and the frontiers of life (list: app/content/3d_sims/MASTER.md, batches 4, 5, 7, 9, 10).
   Engine and the way a scene is written: 12-sim-engine.js. Pieces used from other files: mechText
   (12-sims-mechanics.js), simMat and simPicture (12-sims-00-shared.js), motRoom, motBox and motRod (12-sims-motion.js), nrgCyl, nrgCount and nrgPlay
   (12-sims-energy.js), heatRand (12-sims-heat.js), lifeMat and lifeMesh (12-sims-life.js).
   The helpers `big*` below are shared by the scenes in this file. */

// a dark rounded board to draw on, with a heading: clears the whole canvas of a simPicture first
const bigBoard = (g, w, h, title) => {
  g.clearRect(0, 0, w, h);
  g.fillStyle = "rgba(8,14,32,.88)";
  g.beginPath();
  g.roundRect(2, 2, w - 4, h - 4, 18);
  g.fill();
  g.fillStyle = "#fff";
  g.font = "600 28px sans-serif";
  g.textAlign = "left";
  g.textBaseline = "middle";
  if (title) g.fillText(title, 18, 30);
};
// a bell-shaped chance number round 0 (three random numbers added), about -1.5 to 1.5
const bigWobble = (rand) => rand() + rand() + rand() - 1.5;

/* ---------- How we know ---------- */

// what can be hidden in the dabba, and the clue each gives when the dabba is tilted by `deg` degrees
const DABBA_THINGS = [
  {
    name: "a lemon",
    slips: 3,
    word: "THUD!",
    clue: "THUD: one heavy thing rolled to the low side.",
  },
  {
    name: "two spoons of rice",
    slips: 25,
    word: "shhh…",
    clue: "A long soft SHHH: many tiny things slid down.",
  },
  {
    name: "a ball of cotton",
    slips: 10,
    word: "(no sound)",
    clue: "No sound, and it feels light. Empty, or something soft?",
  },
];
SIMS["mystery-dabba"] = {
  title: "The mystery dabba",
  run(S) {
    const { T, scene, camera } = S,
      W = 3.4,
      H = 1.7,
      floorY = -H / 2 + 0.06,
      dabba = new T.Group(),
      shell = motBox(
        T,
        dabba,
        [W, H, 2],
        new T.MeshStandardMaterial({ color: 0xb9c2cc, roughness: 0.3, metalness: 0.6, transparent: true }),
        [0, 0, 0],
      ),
      lid = motBox(T, dabba, [W + 0.16, 0.16, 2.16], simMat(T, 0x8f99a5, 0.3), [0, H / 2 + 0.08, 0]),
      lemon = lifeMesh(
        T,
        new T.SphereGeometry(0.42, 24, 16),
        simMat(T, 0xf2d21f, 0.6),
        [0, floorY + 0.4, 0],
        [1.2, 1, 1],
      ),
      cotton = new T.Group(),
      rice = new T.InstancedMesh(new T.SphereGeometry(0.07, 8, 6), simMat(T, 0xf4efe2, 0.9), 90),
      rand = heatRand(11),
      grains = [...Array(90)].map(() => [rand() * 2 - 1, rand(), rand() * 1.4 - 0.7]),
      word = S.label("", [0, 4.6, 0], 1),
      names = {
        lid: S.label("Lid", [0, 0, 0], 0.6),
        dabba: S.label("Steel dabba", [0, 0, 0], 0.6),
        thing: S.label("", [0, 0, 0], 0.6),
      },
      m4 = new T.Matrix4(),
      spot = new T.Vector3();
    S.label("Table", [-3.4, 0.35, 1.5], 0.6);
    for (const [x, y, z, r] of [
      [0, 0, 0, 0.4],
      [0.25, 0.12, 0.1, 0.3],
      [-0.25, 0.1, -0.1, 0.32],
      [0, 0.25, -0.15, 0.28],
    ])
      cotton.add(lifeMesh(T, new T.SphereGeometry(r, 16, 12), simMat(T, 0xffffff, 1), [x, y, z]));
    cotton.position.y = floorY + 0.4;
    dabba.add(lemon, cotton, rice);
    dabba.position.y = 2;
    scene.add(dabba);
    motRoom(S, 0x25355c, 0x6b5642);
    camera.position.set(0, 2.6, 10);
    S.orbit.target.set(0, 1.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 14;
    S.orbit.maxPolarAngle = Math.PI * 0.5;
    let kind = 0,
      tilt = 0,
      open = false,
      at = 0, // where the hidden thing is, from -1 (left wall) to 1 (right wall)
      goal = 0;
    const place = () => {
      const reach = W / 2 - 0.62;
      lemon.position.x = cotton.position.x = at * reach;
      lemon.rotation.z = -at * 3;
      grains.forEach(([u, v, z], i) => {
        // a heap in the middle, or pushed up against the low wall
        const x = at * (W / 2 - 0.85) + u * 0.75 * (1 - v) * (1 - 0.35 * Math.abs(at));
        m4.makeTranslation(x, floorY + 0.04 + v * (0.45 + 0.3 * Math.abs(at)), z);
        rice.setMatrixAt(i, m4);
      });
      rice.instanceMatrix.needsUpdate = true;
    };
    // the names ride with the dabba as it tips
    const follow = () => {
      dabba.updateMatrixWorld(true);
      names.lid.position.copy(lid.getWorldPosition(spot)).add(new T.Vector3(0, 0.75, 0));
      names.dabba.position.copy(dabba.localToWorld(spot.set(0, -H / 2 - 0.5, 0))).add(new T.Vector3(0, -0.3, 1.2));
      names.thing.position
        .copy(dabba.localToWorld(spot.set(lemon.position.x, floorY + 0.4, 0)))
        .add(new T.Vector3(0, 0.9, 1.2));
    };
    const tell = () => {
      const thing = DABBA_THINGS[kind],
        moved = Math.abs(tilt) >= thing.slips;
      names.thing.visible = open;
      names.thing.userData.set(["Lemon", "Rice", "Cotton"][kind]);
      shell.material.opacity = open ? 0.2 : 1;
      lid.position.y = H / 2 + (open ? 1.2 : 0.08);
      lid.rotation.z = open ? 0.5 : 0;
      lemon.visible = open && kind === 0;
      rice.visible = open && kind === 1;
      cotton.visible = open && kind === 2;
      word.userData.set(moved ? thing.word : "");
      follow();
      S.say(
        open
          ? `Inside dabba ${kind + 1} is ${thing.name}. Was your guess right? A clue can tell us about what we cannot see.`
          : `Dabba ${kind + 1} is shut. ${moved ? thing.clue : "Nothing moves yet: tilt more."} Guess what is inside.`,
      );
    };
    const tip = (deg) => {
      tilt = deg;
      dabba.rotation.z = (deg * Math.PI) / 180;
      if (Math.abs(deg) >= DABBA_THINGS[kind].slips) goal = deg > 0 ? -1 : 1; // a raised right side sends things left
      if (S.calm) (at = goal), place();
      tell();
    };
    const tiltSlider = S.slider("Tilt the dabba", [-40, 40, 12, 1], "°", tip);
    const pick = (k) => {
      kind = k;
      at = goal = 0;
      if (open) lidSwitch.click(); // shut the lid again
      place();
      tiltSlider.set(0);
    };
    S.buttons([
      ["Dabba 1", () => pick(0)],
      ["Dabba 2", () => pick(1)],
      ["Dabba 3", () => pick(2)],
    ]);
    const lidSwitch = S.toggle("Lift the lid", false, (on) => {
      open = on;
      tell();
    });
    place();
    S.frame((dt) => {
      if (S.calm || at === goal) return;
      const step = dt * (kind === 1 ? 2.5 : 5);
      at = Math.abs(goal - at) <= step ? goal : at + Math.sign(goal - at) * step;
      place();
    });
  },
};

// how long a paper spinner takes to fall about 2 m, in seconds, by the length of its wings in cm. A made-up rule that
// behaves like real spinners (longer wings fall more slowly); the real numbers depend on the paper and the clip.
const spinnerFallTime = (wingCm) => 1.2 + 0.15 * (wingCm - 4);
SIMS["paper-spinner-drops"] = {
  title: "The paper spinner: drop it again and again",
  run(S) {
    const { T, scene, camera } = S,
      paper = new T.MeshStandardMaterial({ color: 0xfff6dc, roughness: 0.9, side: T.DoubleSide }),
      spinner = new T.Group(),
      wings = [-1, 1].map((side) => {
        const hinge = new T.Group(),
          wing = motBox(T, hinge, [1, 0.02, 0.34], paper, [0.5, 0, 0]);
        hinge.position.set(0, 0.5, side * 0.17);
        hinge.rotation.set(0, side > 0 ? 0 : Math.PI, 0.12);
        spinner.add(hinge);
        return wing;
      }),
      board = simPicture(S, [2.6, 3.3, 0], [512, 420], 0.0135),
      rand = heatRand(7),
      drops = { 4: [], 5: [], 6: [], 7: [], 8: [] },
      names = {
        wings: S.label("Wings", [0, 0, 0], 0.8),
        clip: S.label("Paper clip", [0, 0, 0], 0.8),
        fan: S.label("Fan", [-4.3, 1.1, 1.9], 0.8),
      },
      fan = new T.Group(),
      TOP = 4.2;
    motBox(T, spinner, [0.02, 1, 0.68], paper, [0, 0, 0]);
    motBox(T, spinner, [0.06, 0.3, 0.12], simMat(T, 0x8a929c, 0.3), [0, -0.42, 0]); // the paper clip
    motBox(T, fan, [1.6, 0.5, 0.4], simMat(T, 0x8a929c, 0.4), [0, 0.25, 0]);
    for (const a of [0, 2.1, 4.2]) {
      const blade = motBox(T, fan, [0.9, 0.06, 0.28], simMat(T, 0xffd75e, 0.5), [0, 0.7, 0]);
      blade.rotation.y = a;
    }
    fan.position.set(-4.3, 0, 1.9);
    fan.visible = false;
    scene.add(spinner, fan);
    motRoom(S, 0x25355c, 0x5d6b52);
    camera.position.set(0, 2.4, 13.5);
    S.orbit.target.set(0, 0.9, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.5;
    let wing = 6,
      blowing = false,
      falling = 0, // seconds this drop will take; 0 when the spinner is not falling
      fell = 0;
    const average = (list) => list.reduce((a, d) => a + d.t, 0) / list.length;
    const draw = () => {
      const { g } = board,
        px = (t) => 150 + ((t - 0.8) / 1.6) * 340;
      bigBoard(g, 512, 420, "Fall time in s (made-up model)");
      g.font = "600 24px sans-serif";
      g.textAlign = "center";
      for (const t of [1, 1.5, 2]) {
        g.fillStyle = "rgba(255,255,255,.25)";
        g.fillRect(px(t) - 1, 56, 2, 300);
        g.fillStyle = "#fff";
        g.fillText(String(t), px(t), 378);
      }
      Object.entries(drops).forEach(([cm, list], row) => {
        const y = 86 + row * 60;
        g.textAlign = "left";
        g.fillStyle = +cm === wing ? "#ffd75e" : "#fff";
        g.fillText(`${cm} cm wings`, 14, y);
        for (const d of list) {
          g.beginPath();
          g.arc(px(Math.min(2.4, Math.max(0.8, d.t))), y, 9, 0, 7);
          g.fillStyle = d.fan ? "#ff8a66" : "#7fd0ff";
          g.fill();
        }
        if (list.length > 1) {
          g.fillStyle = "#ffd75e";
          g.fillRect(px(average(list)) - 3, y - 22, 6, 44);
        }
      });
      g.textAlign = "left";
      g.font = "600 20px sans-serif";
      g.fillStyle = "#ffd75e";
      g.fillText("▮ average", 18, 404);
      g.fillStyle = "#7fd0ff";
      g.fillText("● one drop", 160, 404);
      g.fillStyle = "#ff8a66";
      g.fillText("● fan was on", 310, 404);
      board.done();
    };
    const tell = () => {
      const list = drops[wing],
        times = list.map((d) => d.t);
      S.say(
        (list.length === 0
          ? `Wings ${wing} cm: no drops yet. Press Drop, then drop again.`
          : list.length === 1
            ? `Wings ${wing} cm: one drop took ${times[0].toFixed(2)} s. Is one drop enough to trust? Drop again.`
            : `Wings ${wing} cm: ${list.length} drops, ${Math.min(...times).toFixed(2)} to ${Math.max(...times).toFixed(2)} s. They wobble, so we use the average: ${average(list).toFixed(2)} s.`) +
          (blowing ? " Fan on: two things change, so it is not fair." : " Only the wings change: a fair test."),
      );
    };
    const record = () => {
      const list = drops[wing];
      list.push({ t: spinnerFallTime(wing) + bigWobble(rand) * (blowing ? 0.45 : 0.14), fan: blowing });
      if (list.length > 8) list.shift();
      draw();
      tell();
      return list[list.length - 1].t;
    };
    const rest = (y) => {
      spinner.position.set(-4.3, y, 0);
      names.wings.position.set(-4.3, y + 1, 0);
      names.clip.position.set(-4.3, y - 0.95, 0);
    };
    for (let i = 0; i < 5; i++) drops[4].push({ t: spinnerFallTime(4) + bigWobble(rand) * 0.14, fan: false });
    names.fan.visible = false;
    S.slider("Wing length", [4, 8, 6, 1], " cm", (v) => {
      wing = v;
      for (const w of wings) (w.scale.x = v * 0.3), (w.position.x = v * 0.15);
      falling = 0;
      rest(TOP);
      draw();
      tell();
    });
    S.buttons([
      [
        "Drop",
        () => {
          if (falling) return;
          const t = record();
          if (S.calm) return rest(0.55);
          falling = t;
          fell = 0;
        },
      ],
      [
        "Drop 5",
        () => {
          for (let i = 0; i < 5; i++) record();
          falling = 0;
          rest(0.55);
        },
      ],
      [
        "Clear",
        () => {
          for (const cm in drops) drops[cm] = [];
          falling = 0;
          rest(TOP);
          draw();
          tell();
        },
      ],
    ]);
    S.toggle("Fan on", false, (on) => {
      blowing = on;
      fan.visible = names.fan.visible = on;
      tell();
    });
    S.frame((dt) => {
      if (!falling) return;
      fell += dt;
      const s = Math.min(1, fell / falling);
      rest(TOP - (TOP - 0.55) * s);
      spinner.rotation.y += dt * 60 * (0.1 + 0.02 * (8 - wing));
      if (s === 1) falling = 0;
    });
  },
};

// the water left in a dripping bottle, in cm above the hole, `min` minutes after starting 12 cm full, when the bottle
// takes `empty` minutes to run out. Water leaves faster under deep water (its speed goes as the square root of the
// depth: Torricelli's rule), which makes the level fall along this curve.
const waterClockLevel = (min, empty) => 12 * Math.max(0, 1 - min / empty) ** 2;
SIMS["water-clock"] = {
  title: "The dripping bottle clock",
  run(S) {
    const { T, scene, camera } = S,
      CM = 0.3, // drawn units for one centimetre
      HOLE_Y = 1.9,
      water = nrgCyl(T, scene, [1.06, 1], lifeMat(T, 0x3d8fe0, 0.75), [0, 0, 0]),
      jet = [...Array(14)].map(() => {
        const m = lifeMesh(T, new T.SphereGeometry(0.07, 10, 8), lifeMat(T, 0x7fc4ff), [0, 0, 0]);
        scene.add(m);
        return m;
      }),
      marks = [...Array(11)].map(() => motBox(T, scene, [0.5, 0.035, 0.02], simMat(T, 0x1c1410), [-0.3, 0, 1.13])),
      waterName = S.label("Water", [-2.5, 0, 0], 0.9);
    nrgCyl(T, scene, [1.12, 4.6], lifeMat(T, 0xcfe6ff, 0.22), [0, 3.9, 0]); // the bottle
    nrgCyl(T, scene, [0.9, 1.6], simMat(T, 0xaab3bd, 0.3), [0, 0.8, 0]); // an upturned steel tumbler to stand on
    motBox(T, scene, [0.56, 12 * CM + 0.3, 0.02], simMat(T, 0xfffbea, 1), [-0.3, HOLE_Y + 6 * CM, 1.12]); // the paper strip
    motBox(T, scene, [7, 0.12, 3], simMat(T, 0x4f6f8f, 0.5), [1.6, 0.06, 0]); // the tray
    motRoom(S, 0x25355c, 0x5b4a3e);
    S.label("Hole", [1.6, HOLE_Y + 0.6, 0], 0.9);
    const jetName = S.label("Water jet", [3.9, HOLE_Y + 0.7, 0], 0.9);
    S.label("Bottle", [-2.6, 6.4, 0], 0.9);
    S.label("Level marks", [3.2, 4.7, 0], 0.9);
    S.label("1 per 2 min", [3.2, 4.1, 0], 0.9);
    S.label("Stand", [-2.1, 0.8, 0], 0.9);
    S.label("Tray", [5, 0.9, 0], 0.9);
    camera.position.set(1, 2.5, 13.4);
    S.orbit.target.set(1, 1.9, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = Math.PI * 0.5;
    let min = 4,
      width = 1;
    const playing = nrgPlay(S, false);
    const show = () => {
      const empty = 20 / width ** 2,
        h = waterClockLevel(min, empty),
        reach = 1.3 * Math.sqrt(h * CM * HOLE_Y), // how far the jet lands: it leaves faster under deeper water
        slot = Math.floor(Math.min(min, empty - 0.01) / 2) * 2,
        fellNow = waterClockLevel(slot, empty) - waterClockLevel(slot + 2, empty),
        fellFirst = 12 - waterClockLevel(2, empty);
      water.scale.y = Math.max(0.001, h * CM + 0.3);
      water.position.y = 1.6 + (h * CM + 0.3) / 2;
      jet.forEach((d, i) => {
        const s = (i + 0.5) / jet.length;
        d.visible = h > 0.02;
        d.position.set(1.12 + reach * s, HOLE_Y - (HOLE_Y - 0.15) * s * s, 0);
      });
      marks.forEach((m, i) => {
        m.visible = i * 2 <= empty;
        m.position.y = HOLE_Y + waterClockLevel(i * 2, empty) * CM;
      });
      waterName.position.y = 1.6 + h * CM + 0.1;
      jetName.visible = h > 0.02;
      S.say(
        h > 0.02
          ? `At ${min.toFixed(1)} min: ${h.toFixed(1)} cm of water above the hole. It fell ${fellFirst.toFixed(1)} cm in the first 2 minutes, but only ${fellNow.toFixed(1)} cm in these 2: deep water pushes harder, so the marks crowd together lower down.`
          : "The bottle is empty. Deep water pushes harder, so it emptied fast at first and slowly later. (A model.)",
      );
    };
    const time = S.slider("Minutes gone", [0, 20, 4, 0.5], "", (v) => {
      min = v;
      show();
    });
    S.slider("Hole width", [1, 1.5, 1, 0.1], "×", (v) => {
      width = v;
      show();
    });
    S.frame((dt) => {
      if (playing() && !S.calm) time.set(min + dt >= 20 ? 0 : min + dt);
    });
  },
};

SIMS["water-drop-lens"] = {
  title: "The water-drop lens",
  run(S) {
    const { T, scene, camera } = S,
      FOIL = 1.5,
      EYE = 4.5,
      dots = document.createElement("canvas"),
      dg = dots.getContext("2d"),
      drop = lifeMesh(T, new T.SphereGeometry(1, 28, 20), lifeMat(T, 0x9fd4ff, 0.7, { roughness: 0.1 }), [0, FOIL, 0]),
      rays = [...Array(4)].map(() => motRod(S, 0.03, new T.MeshBasicMaterial({ color: 0xffd75e }))),
      view = simPicture(S, [4.9, 3.7, 0], [256, 256], 0.0125);
    dots.width = dots.height = 256;
    dg.fillStyle = "#f3efe2";
    dg.fillRect(0, 0, 256, 256);
    dg.fillStyle = "#3a3a44";
    for (let i = 0; i < 32; i++)
      for (let j = 0; j < 32; j++) {
        dg.beginPath();
        dg.arc(i * 8 + 4, j * 8 + 4, 2.4, 0, 7);
        dg.fill();
      }
    const page = new T.Mesh(
      new T.PlaneGeometry(5, 3.2),
      new T.MeshStandardMaterial({ map: new T.CanvasTexture(dots), roughness: 1 }),
    );
    page.rotation.x = -Math.PI / 2;
    page.position.y = 0.02;
    scene.add(page, drop);
    motBox(T, scene, [1.9, 0.04, 1.2], simMat(T, 0xc9ced6, 0.35), [-1.25, FOIL, 0]); // the foil strip, in two halves
    motBox(T, scene, [1.9, 0.04, 1.2], simMat(T, 0xc9ced6, 0.35), [1.25, FOIL, 0]); // with the hole between them
    for (const x of [-1.9, 1.9]) nrgCyl(T, scene, [0.42, FOIL - 0.04], simMat(T, 0xb8923a, 0.4), [x, FOIL / 2, 0]); // coins
    scene.add(lifeMesh(T, new T.SphereGeometry(0.5, 24, 16), simMat(T, 0xffffff, 0.5), [0, EYE + 0.45, 0]));
    scene.add(lifeMesh(T, new T.SphereGeometry(0.24, 20, 12), simMat(T, 0x2a1c12, 0.4), [0, EYE + 0.08, 0]));
    S.label("Eye", [-1.3, EYE + 0.5, 0], 0.8);
    S.label("Water drop", [-2.1, FOIL + 0.75, 0], 0.8);
    S.label("Light ray", [1.5, 3.1, 0], 0.8);
    S.label("Foil with a hole", [3.9, FOIL + 0.4, 0], 0.7);
    S.label("Coin", [-3.4, 0.8, 0], 0.8);
    S.label("Newspaper photo", [3.2, 0.3, -1.5], 0.7);
    S.label("What the eye sees", [4.9, 5.7, 0], 0.8);
    camera.position.set(1.6, 6.3, 11);
    S.orbit.target.set(1.6, 1.4, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    S.slider("Hole size", [1, 3, 1, 0.25], "", (hole) => {
      const r = 0.16 + 0.12 * hole, // a bigger hole holds a wider, flatter drop
        bulge = 1.05 - 0.22 * hole,
        across = Math.round(2 + hole * 3.4), // dots seen across the circle, in this model
        { g } = view,
        step = 232 / across;
      drop.scale.set(r, r * bulge, r);
      // light from one dot of the photo spreads out; the drop bends it, and the rounder the drop, the more it bends
      [-1, 1].forEach((side, i) => {
        const x = side * r * 0.75,
          lean = side * (0.06 + 0.2 * hole);
        rays[i * 2].set(0, 0.03, x, FOIL);
        rays[i * 2 + 1].set(x, FOIL, x + lean * 0.9, EYE - 0.15);
      });
      g.clearRect(0, 0, 256, 256);
      g.save();
      g.beginPath();
      g.arc(128, 128, 120, 0, 7);
      g.clip();
      g.fillStyle = "#f3efe2";
      g.fillRect(0, 0, 256, 256);
      g.fillStyle = "#3a3a44";
      for (let i = -1; i <= across; i++)
        for (let j = -1; j <= across; j++) {
          g.beginPath();
          g.arc(12 + (i + 0.5) * step, 12 + (j + 0.5) * step, step * 0.3, 0, 7);
          g.fill();
        }
      g.restore();
      g.lineWidth = 6;
      g.strokeStyle = "#9fd4ff";
      g.beginPath();
      g.arc(128, 128, 120, 0, 7);
      g.stroke();
      view.done();
      S.say(
        `Hole ${hole < 1.7 ? "A (a pin)" : hole < 2.4 ? "B (a pencil tip)" : "C (a pen tip)"}: about ${across} dots fit across the circle. A rounder drop bends light more, so each dot looks bigger; Leeuwenhoek saw tiny living beings with a lens like this.`,
      );
    });
  },
};

/* ---------- Zero ---------- */

SIMS["katori-abacus"] = {
  title: "The katori abacus: what the 0 holds",
  run(S) {
    const { T, scene, camera } = S,
      NAMES = ["Hundreds", "Tens", "Ones"],
      steel = new T.MeshStandardMaterial({ color: 0xd5dbe2, roughness: 0.45, metalness: 0.35, side: T.DoubleSide }),
      bean = simMat(T, 0x8a2f2a, 0.5),
      bowlShape = [...Array(13)].map((_, i) => {
        const r = (i / 12) * 1.15;
        return new T.Vector2(r, 0.5 * (r / 1.15) ** 2); // a wide, shallow katori, so the beans can be seen
      }),
      digits = [2, 0, 5],
      board = simPicture(S, [0, 3.7, -0.8], [512, 170], 0.0125),
      katoris = NAMES.map((name) => {
        const g = new T.Group(),
          beans = [...Array(9)].map((_, i) => {
            const a = i * 2.4,
              r = i === 0 ? 0 : i < 6 ? 0.5 : 0.28,
              m = lifeMesh(
                T,
                new T.SphereGeometry(0.2, 14, 10),
                bean,
                [Math.cos(a) * r, i < 6 ? 0.17 + r * 0.2 : 0.5, Math.sin(a) * r],
                [1.35, 0.8, 0.9],
              );
            m.rotation.y = a;
            g.add(m);
            return m;
          });
        g.add(new T.Mesh(new T.LatheGeometry(bowlShape, 32), steel));
        scene.add(g);
        return { g, beans, name: S.label(`${name} bowl`, [0, 0, 0], 0.72), digit: S.label("0", [0, 0, 0], 1.5) };
      });
    motRoom(S, 0x25355c, 0x6b5642);
    const beansName = S.label("Beans", [0, 0, 0], 0.72);
    camera.position.set(0, 7.2, 9.4);
    S.orbit.target.set(0, 1, 0.4);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.48;
    let gone = false;
    const show = () => {
      const [h, t, o] = digits,
        written = String(h * 100 + t * 10 + o),
        // a katori to the left of every bean holds no place, so nobody writes a 0 for it
        kept = katoris.map((_, i) => digits[i] > 0 || (!gone && digits.slice(0, i).some((d) => d > 0))),
        used = katoris.filter((_, i) => (gone ? kept[i] : true)),
        read = digits.filter((d, i) => kept[i]).join(""),
        { g } = board;
      beansName.visible = false;
      katoris.forEach((k, i) => {
        const place = used.indexOf(k),
          x = (place - (used.length - 1) / 2) * 2.7;
        k.g.visible = k.name.visible = k.digit.visible = place >= 0;
        k.g.position.set(x, 0, 0);
        k.name.position.set(x, 0.2, 1.75);
        k.digit.position.set(x, 1.8, 0);
        if (place >= 0 && digits[i] > 0 && !beansName.visible)
          (beansName.visible = true), beansName.position.set(x, 0.75, 0.9);
        k.digit.userData.set(String(digits[i]));
        k.beans.forEach((b, j) => (b.visible = j < digits[i]));
      });
      bigBoard(g, 512, 170);
      g.textAlign = "center";
      g.font = "600 30px sans-serif";
      g.fillStyle = "#fff";
      g.fillText(gone ? "Empty katoris taken away. It reads:" : "We write:", 256, 40);
      g.font = "700 84px sans-serif";
      g.fillStyle = gone && read !== written ? "#ff8a66" : "#ffd75e";
      g.fillText(gone ? read || "(nothing)" : written, 256, 112);
      board.done();
      S.say(
        gone
          ? read === written
            ? `No bowl between the digits is empty, so ${written} still reads right. Try 205.`
            : read
              ? `The number was ${written}. Without the empty bowl the digits slide together and read ${read}. Indian mathematicians gave empty its own sign, shunya: our 0.`
              : "The number was 0, and now nothing is written. Zero is a number too: Brahmagupta wrote the rules for it."
          : `${h} hundreds, ${t} tens, ${o} ones: we write ${written}. ${
              /0/.test(written) && written !== "0"
                ? "The 0 says this bowl is empty, and keeps the other digits in place."
                : written === "0"
                  ? "Every bowl is empty: zero is the number for none."
                  : "No bowl is empty here. Make one empty."
            }`,
      );
    };
    NAMES.forEach((name, i) =>
      S.slider(name, [0, 9, digits[i], 1], "", (v) => {
        digits[i] = v;
        show();
      }),
    );
    S.toggle("Take away empty katoris", false, (on) => {
      gone = on;
      show();
    });
  },
};

/* ---------- Chance, and counting the ways ---------- */

// the face of a die as a picture: `n` pips on a pale square
const tossDieFace = (T, n) => {
  const cv = document.createElement("canvas"),
    g = cv.getContext("2d"),
    spots = { 1: [4], 2: [0, 8], 3: [0, 4, 8], 4: [0, 2, 6, 8], 5: [0, 2, 4, 6, 8], 6: [0, 2, 3, 5, 6, 8] }[n];
  cv.width = cv.height = 96;
  g.fillStyle = "#fbf6e6";
  g.fillRect(0, 0, 96, 96);
  g.fillStyle = "#1c1410";
  for (const s of spots) {
    g.beginPath();
    g.arc(22 + (s % 3) * 26, 22 + Math.floor(s / 3) * 26, 9, 0, 7);
    g.fill();
  }
  return new T.MeshStandardMaterial({ map: new T.CanvasTexture(cv), roughness: 0.5 });
};
// what can be tossed: its name, the results it can give, how many ways lead to each result, and how one toss is made
const TOSS_KINDS = [
  { name: "a coin", results: ["Heads", "Tails"], ways: [1, 1], toss: (r) => (r() < 0.5 ? 0 : 1) },
  {
    name: "one die",
    results: ["1", "2", "3", "4", "5", "6"],
    ways: [1, 1, 1, 1, 1, 1],
    toss: (r) => Math.floor(r() * 6),
  },
  {
    name: "two dice, added",
    results: ["2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"],
    ways: [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1],
    toss: (r) => Math.floor(r() * 6) + Math.floor(r() * 6),
  },
];
SIMS["toss-lab"] = {
  title: "The toss lab: one toss, many tosses",
  run(S) {
    const { T, scene, camera } = S,
      MAX = 1000,
      DX = -3.4, // where the table with the coin and dice stands
      board = simPicture(S, [2.2, 4.5, 0], [512, 310], 0.0155),
      names = { coin: S.label("Coin", [DX, 3.5, 0], 0.8), dice: S.label("Die", [DX, 4.2, 0], 0.8) },
      faces = [1, 2, 3, 4, 5, 6].map((n) => tossDieFace(T, n)),
      coinSide = (letter, fill) => {
        const cv = document.createElement("canvas"),
          g = cv.getContext("2d");
        cv.width = cv.height = 96;
        g.fillStyle = fill;
        g.fillRect(0, 0, 96, 96);
        g.fillStyle = "#1c1410";
        g.font = "700 60px sans-serif";
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.fillText(letter, 48, 52);
        return new T.MeshStandardMaterial({ map: new T.CanvasTexture(cv), roughness: 0.4, metalness: 0.3 });
      },
      coin = new T.Mesh(new T.CylinderGeometry(0.62, 0.62, 0.1, 32), [
        simMat(T, 0xb8923a, 0.4),
        coinSide("H", "#f2c84b"),
        coinSide("T", "#c9ced6"),
      ]),
      dice = [-0.9, 0.9].map((x) => motBox(T, scene, [1.3, 1.3, 1.3], faces, [DX + x, 2.76, 0]));
    coin.position.set(DX, 2.2, 0);
    coin.scale.setScalar(1.8);
    coin.rotation.y = Math.PI / 2;
    scene.add(coin);
    motBox(T, scene, [3.4, 2.1, 2], simMat(T, 0x6b5642, 0.8), [DX, 1.05, 0]); // the small table
    S.label("Table", [DX, 0.6, 1.2], 0.8);
    motRoom(S, 0x25355c, 0x2f6b4f);
    camera.position.set(0.2, 4.4, 13.2);
    S.orbit.target.set(0.2, 1.7, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = Math.PI * 0.48;
    let kind = 0,
      n = 10,
      seed = 3,
      list = [];
    const make = () => {
      const rand = heatRand(seed * 97 + kind);
      list = [...Array(MAX)].map(() => TOSS_KINDS[kind].toss(rand));
    };
    // a die showing `top`: the opposite face is 7 - top, and the other four go round the sides
    const showDie = (die, top) => {
      const sides = [1, 2, 3, 4, 5, 6].filter((v) => v !== top && v !== 7 - top);
      die.material = [sides[0], sides[3], top, 7 - top, sides[1], sides[2]].map((v) => faces[v - 1]);
    };
    const show = () => {
      const k = TOSS_KINDS[kind],
        tally = k.results.map(() => 0),
        last = list[n - 1],
        { g } = board,
        ways = k.ways.reduce((a, b) => a + b, 0),
        w = 470 / k.results.length;
      let run = 1,
        longest = 1;
      for (let i = 0; i < n; i++) {
        tally[list[i]]++;
        run = i && list[i] === list[i - 1] ? run + 1 : 1;
        longest = Math.max(longest, run);
      }
      const top = Math.max(...tally, ...k.ways.map((v) => (v / ways) * n)) || 1;
      coin.visible = kind === 0;
      coin.rotation.x = last ? Math.PI : 0;
      dice[0].visible = kind > 0;
      dice[1].visible = kind === 2;
      dice[0].position.x = DX + (kind === 2 ? -0.9 : 0);
      names.coin.visible = kind === 0;
      names.dice.visible = kind > 0;
      names.dice.userData.set(kind === 2 ? "Two dice" : "Die");
      if (kind === 1) showDie(dice[0], last + 1);
      if (kind === 2) {
        // any pair of faces that adds up to this sum (the tally keeps only the sum)
        const a = Math.max(1, last + 2 - 6) + ((n * 7) % (Math.min(6, last + 1) - Math.max(1, last + 2 - 6) + 1));
        showDie(dice[0], a);
        showDie(dice[1], last + 2 - a);
      }
      bigBoard(g, 512, 310, `${nrgCount(n)} ${n === 1 ? "toss" : "tosses"} of ${k.name}`);
      g.textAlign = "center";
      k.results.forEach((name, i) => {
        const h = (tally[i] / top) * 150,
          fair = ((k.ways[i] / ways) * n * 150) / top;
        g.fillStyle = i === last ? "#ffd75e" : "#7fb2ff";
        g.fillRect(22 + i * w + 3, 240 - h, w - 6, h + 2);
        g.fillStyle = "#ff8a66";
        g.fillRect(22 + i * w, 240 - fair - 2, w, 4);
        g.fillStyle = "#fff";
        g.font = `600 ${kind === 2 ? 22 : 28}px sans-serif`;
        g.fillText(name, 22 + i * w + w / 2, 264);
        g.fillText(String(tally[i]), 22 + i * w + w / 2, 226 - Math.max(h, fair));
      });
      g.font = "600 22px sans-serif";
      g.fillStyle = "#ff8a66";
      g.fillText("▬ orange line: what counting the ways predicts", 256, 294);
      board.done();
      const share = (tally[0] / n).toFixed(2);
      S.say(
        kind === 0
          ? `${nrgCount(n)} ${n === 1 ? "toss" : "tosses"}: ${tally[0]} heads, ${tally[1]} tails (share of heads ${share}). ${n < 30 ? "Few tosses jump about." : "Many settle near half."} Longest run: ${longest}. A coin has no memory.`
          : kind === 1
            ? `${nrgCount(n)} rolls: a six came ${tally[5]} ${tally[5] === 1 ? "time" : "times"}. Six faces are equally likely, so about 1 roll in 6. ${n < 30 ? "Few rolls jump about: roll more." : "More rolls bring the bars near the orange lines."}`
            : `${nrgCount(n)} rolls: 7 came ${tally[5]} ${tally[5] === 1 ? "time" : "times"}, 2 came ${tally[0]}. A 7 can be made 6 ways (1+6, 2+5, 3+4 and back), a 2 only 1 way (1+1). More ways, more often.`,
      );
    };
    const count = S.slider("Tosses", [1, MAX, 10, 1], "", (v) => {
      n = v;
      if (list.length) show();
    });
    const pick = (k) => {
      kind = k;
      make();
      show();
    };
    S.buttons([
      ["Coin", () => pick(0)],
      ["Die", () => pick(1)],
      ["Two dice", () => pick(2)],
    ]);
    S.buttons([
      ["Toss 1 more", () => count.set(Math.min(MAX, n + 1))],
      [
        "New tosses",
        () => {
          seed++;
          pick(kind);
        },
      ],
    ]);
    pick(0);
  },
};

// how many ways there are to choose k things from n: the number in place k of row n of the Meru Prastara
const meruWays = (n, k) => {
  let c = 1;
  for (let i = 0; i < k; i++) c = (c * (n - i)) / (i + 1);
  return Math.round(c);
};
SIMS["meru-board"] = {
  title: "The Meru Prastara board",
  run(S) {
    const { T, scene, camera } = S,
      ROWS = 8,
      MAX = 500,
      TOP = 6,
      pegMat = simMat(T, 0x9aa7c4, 0.4),
      pathMat = new T.MeshBasicMaterial({ color: 0xffd75e }),
      pegs = [],
      bins = [...Array(ROWS + 1)].map(() => motBox(T, scene, [1, 1, 0.5], simMat(T, 0x7fb2ff, 0.6), [0, 0, 0])),
      ball = lifeMesh(T, new T.SphereGeometry(0.16, 16, 12), new T.MeshBasicMaterial({ color: 0xffd75e }), [
        0,
        TOP,
        0.2,
      ]),
      numbers = simPicture(S, [0, 3.1, 0.4], [760, 780], 0.0125),
      names = {
        ball: S.label("Ball", [0, TOP, 0.4], 0.8),
        pegs: S.label("Pegs", [0, TOP - 1.5, 0.4], 0.8),
        bins: S.label("Bins", [0, 1.6, 0.4], 0.8),
        paths: S.label("Paths", [0, 0.15, 0.4], 0.8),
        landed: S.label("Balls", [0, -0.5, 0.4], 0.8),
      };
    S.label("Meru Prastara", [-5.6, TOP + 0.5, 0], 0.8);
    S.label("by Halayudha", [-5.6, TOP - 0.2, 0], 0.7);
    for (let r = 0; r < ROWS; r++)
      for (let k = 0; k <= r; k++) pegs.push({ r, k, m: nrgCyl(T, scene, [0.13, 0.5], pegMat, [0, 0, 0], true) });
    scene.add(ball);
    camera.position.set(0, 1.5, 14.6);
    S.orbit.target.set(0, 1, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 22;
    let rows = 4,
      n = 60,
      seed = 5,
      turns = [], // for every ball, the turn it takes at each row: 0 left, 1 right
      triangle = false,
      clock = 0;
    const make = () => {
      const rand = heatRand(seed);
      turns = [...Array(MAX)].map(() => [...Array(ROWS)].map(() => (rand() < 0.5 ? 0 : 1)));
    };
    // the pegs spread out to fill the board when there are few rows
    const dx = () => Math.min(1.4, 9 / (rows + 1)),
      pegAt = (r, k) => [(k - r / 2) * dx(), TOP - 0.8 - r * Math.min(0.8, 4 / rows)];
    // the path of ball i: over the top peg, past one peg in each row, into a bin
    const pathOf = (i) => {
      const pts = [[0, TOP]];
      let k = 0;
      for (let r = 0; r < rows; r++) {
        pts.push(pegAt(r, k));
        k += turns[i][r];
      }
      const [x, y] = pegAt(rows, k);
      pts.push([x, y], [x, 0.5]);
      return pts;
    };
    const show = () => {
      const counts = Array(rows + 1).fill(0),
        { g } = numbers,
        px = (x) => 380 + x / 0.0125,
        py = (y) => 390 - (y - 3.1) / 0.0125,
        last = pathOf(n - 1);
      for (let i = 0; i < n; i++) counts[turns[i].slice(0, rows).reduce((a, b) => a + b, 0)]++;
      const unit = Math.min(0.2, 1 / Math.max(...counts));
      pegs.forEach((p) => {
        const [x, y] = pegAt(p.r, p.k);
        p.m.visible = p.r < rows;
        p.m.position.set(x, y, 0);
        p.m.material = last.some(([lx, ly]) => lx === x && ly === y) ? pathMat : pegMat;
      });
      bins.forEach((b, k) => {
        b.visible = k <= rows;
        b.scale.set(dx() * 0.8, Math.max(0.02, counts[k] * unit), 1);
        b.position.set((k - rows / 2) * dx(), 0.5 + (counts[k] * unit) / 2, 0);
      });
      g.clearRect(0, 0, 760, 780);
      g.textAlign = "center";
      g.textBaseline = "middle";
      g.lineWidth = 6;
      g.strokeStyle = "rgba(5,8,20,.9)";
      const write = (t, x, y, size, fill) => {
        g.font = `700 ${size}px sans-serif`;
        g.fillStyle = fill;
        g.strokeText(t, px(x), py(y));
        g.fillText(t, px(x), py(y));
      };
      if (triangle)
        for (let r = 0; r < rows; r++)
          for (let k = 0; k <= r; k++)
            write(String(meruWays(r, k)), pegAt(r, k)[0], pegAt(r, k)[1] + 0.33, 36, "#ffd75e");
      for (let k = 0; k <= rows; k++) {
        write(String(meruWays(rows, k)), (k - rows / 2) * dx(), 0.15, 44, "#ffd75e");
        write(String(counts[k]), (k - rows / 2) * dx(), -0.5, 40, "#fff");
      }
      numbers.done();
      if (S.calm) ball.position.set(last[last.length - 1][0], 0.5, 0.4); // resting in its bin
      names.ball.position.set(ball.position.x + 1.1, ball.position.y + 0.5, 0.4);
      const edge = -(rows / 2) * dx() - 1.7;
      names.paths.position.x = names.landed.position.x = edge;
      names.pegs.position.set(edge, TOP - 1.9, 0.4);
      names.bins.position.set(edge, 1.3, 0.4);
      S.say(
        `${nrgCount(n)} ${n === 1 ? "ball" : "balls"}, ${rows} ${rows === 1 ? "row" : "rows"}. At each peg a ball goes left or right by chance: more paths to a bin (yellow) means more balls there (white). A model.`,
      );
    };
    S.slider("Rows of pegs", [1, ROWS, 4, 1], "", (v) => {
      rows = v;
      if (turns.length) show();
    });
    S.slider("Balls", [1, MAX, 60, 1], "", (v) => {
      n = v;
      clock = 0;
      if (turns.length) show();
    });
    S.buttons([
      [
        "New balls",
        () => {
          seed++;
          make();
          show();
        },
      ],
    ]);
    S.toggle("Numbers on the pegs", false, (on) => {
      triangle = on;
      if (turns.length) show();
    });
    make();
    show();
    // the last ball dropped runs down its path again and again
    S.frame((dt) => {
      if (S.calm) return;
      const path = pathOf(n - 1),
        legs = path.length - 1;
      clock = (clock + dt * 3.2) % (legs + 2);
      const leg = Math.min(legs - 1, Math.floor(clock)),
        s = Math.min(1, clock - leg),
        [ax, ay] = path[leg],
        [bx, by] = path[leg + 1];
      ball.position.set(ax + (bx - ax) * s, ay + (by - ay) * s + Math.sin(Math.PI * s) * 0.12, 0.4);
      names.ball.position.set(ball.position.x + 1.1, ball.position.y + 0.5, 0.4);
    });
  },
};

/* ---------- Space and time ---------- */

// the paper model of the lesson: satellites on a sheet (in cm across and up), a tick of travel time is 1 cm
const PHONE_SATS = [
  { name: "A", x: 2, y: 2, color: 0xff8a66 },
  { name: "B", x: 26, y: 2, color: 0x7fd0ff },
  { name: "C", x: 14, y: 19, color: 0xb8f07a },
  { name: "D", x: 4, y: 17, color: 0xe6a8ff },
];
SIMS["find-the-phone"] = {
  title: "Find the phone: times into distances",
  run(S) {
    const { T, scene, camera } = S,
      CM = 0.36,
      spot = (x, y) => [(x - 14) * CM, (9.5 - y) * CM], // from the sheet to the scene: up the sheet is away from us
      phone = motBox(T, scene, [0.34, 0.14, 0.56], simMat(T, 0xffd75e, 0.3), [0, 0.08, 0]),
      phoneName = S.label("Phone", [0, 0.9, 0], 0.75),
      rings = PHONE_SATS.map((sat) => {
        const [x, z] = spot(sat.x, sat.y),
          ring = new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({ color: sat.color })),
          box = lifeMesh(T, new T.BoxGeometry(0.34, 0.34, 0.34), simMat(T, sat.color, 0.4), [x, 0.2, z]);
        ring.rotation.x = Math.PI / 2;
        ring.position.set(x, 0.05, z);
        scene.add(ring, box);
        return {
          ring,
          box,
          name: S.label(`Satellite ${sat.name}`, [x, 1, z], 0.7),
          tag: S.label(`${sat.name}'s circle`, [x, 0.3, z], 0.6),
        };
      });
    motBox(T, scene, [29 * CM, 0.04, 21 * CM], simMat(T, 0x22304f, 1), [0, 0, 0]); // the sheet
    S.label("Paper sheet (model)", [0, 0.2, 4.2], 0.7);
    camera.position.set(0, 10.8, 9.4);
    S.orbit.target.set(0, 0, 2.6);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    S.orbit.maxPolarAngle = Math.PI * 0.45;
    let error = 1,
      px = 14,
      four = false;
    const show = () => {
      const [x, z] = spot(px, 7);
      phone.position.set(x, 0.08, z);
      phoneName.position.set(x, 0.9, z);
      rings.forEach((r, i) => {
        const sat = PHONE_SATS[i],
          ticks = Math.hypot(px - sat.x, 7 - sat.y) + error; // the travel time the phone reads, wrong clock and all
        r.ring.visible = r.box.visible = r.name.visible = r.tag.visible = i < 3 || four;
        r.ring.geometry.dispose();
        r.ring.geometry = new T.TorusGeometry(Math.max(0.01, ticks * CM), 0.035, 8, 96);
        // the circle's name sits on its far side, away from the phone
        const [sx, sz] = spot(sat.x, sat.y),
          away = Math.atan2(sz - z, sx - x),
          reach = Math.max(0.01, ticks * CM);
        r.tag.position.set(
          simClamp(sx + Math.cos(away + 1.4) * reach, -6.2, 6.2),
          0.3,
          simClamp(sz + Math.sin(away + 1.4) * reach, -4.3, 3.3),
        );
      });
      S.say(
        (error === 0
          ? "The clock is right: a signal's travel time is a distance, a circle round each satellite. The phone is where the circles meet. India's NavIC works so."
          : `The phone's clock is wrong by ${Math.abs(error)} ${Math.abs(error) === 1 ? "tick" : "ticks"}, so every circle is too ${error > 0 ? "big" : "small"}. They miss each other and the pin is lost.`) +
          (four
            ? " A fourth satellite finds the clock error: only one fix makes all four circles meet."
            : error === 0
              ? " Satellite clocks are corrected for relativity (38 millionths of a second a day), or the pin would drift 11 km a day."
              : ""),
      );
    };
    S.slider("Clock error (ticks)", [-2, 3, 1, 0.5], "", (v) => {
      error = v;
      show();
    });
    S.slider("Move the phone", [6, 22, 14, 0.5], "", (v) => {
      px = v;
      show();
    });
    S.toggle("Fourth satellite", false, (on) => {
      four = on;
      show();
    });
  },
};

SIMS["light-clock"] = {
  title: "The light clock",
  run(S) {
    const { T, scene, camera } = S,
      H = 2.4, // the gap between the mirrors
      Y0 = 1,
      X0 = -3.3, // where the moving clock starts
      STILL = -6.6, // where the still clock stands
      LIGHT = 2.4, // how fast the flash is drawn: the same in both clocks
      mirror = simMat(T, 0xc9d3e6, 0.2),
      beam = new T.MeshBasicMaterial({ color: 0xffd75e }),
      flashes = [0, 1].map(() => {
        const m = lifeMesh(
          T,
          new T.SphereGeometry(0.14, 16, 12),
          new T.MeshBasicMaterial({ color: 0xffffff }),
          [0, 0, 0.1],
        );
        scene.add(m);
        return m;
      }),
      still = motRod(S, 0.035, beam),
      slants = [motRod(S, 0.035, beam), motRod(S, 0.035, beam)],
      ghosts = [0, 1, 2].map(() => {
        const g = new T.Group();
        motBox(T, g, [0.9, 0.1, 0.6], mirror, [0, 0, 0]);
        motBox(T, g, [0.9, 0.1, 0.6], mirror, [0, H, 0]);
        g.position.y = Y0;
        scene.add(g);
        return g;
      }),
      movingName = S.label("Moving clock", [0, Y0 - 0.65, 0], 0.8),
      movingTicks = S.label("", [0, Y0 - 1.35, 0], 0.8),
      pathName = S.label("Light path", [0, Y0 + H + 1.4, 0], 0.8),
      laterName = S.label("Clock, later", [0, Y0 - 0.65, 0], 0.8),
      flashNames = [S.label("Flash", [0, 0, 0], 0.7), S.label("Flash", [0, 0, 0], 0.7)];
    motBox(T, scene, [0.9, 0.1, 0.6], mirror, [STILL, Y0, 0]);
    motBox(T, scene, [0.9, 0.1, 0.6], mirror, [STILL, Y0 + H, 0]);
    still.set(STILL, Y0 + 0.05, STILL, Y0 + H - 0.05);
    S.label("Still clock", [STILL, Y0 + H + 0.7, 0], 0.8);
    S.label("10 ticks", [STILL, Y0 - 0.65, 0], 0.8);
    S.label("Mirror", [X0, Y0 + H + 0.7, 0], 0.8);
    camera.position.set(-0.2, 0.8, 13.6);
    S.orbit.target.set(-0.2, 0.4, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 18;
    let v = 0.6,
      t = 0;
    const stretch = () => 1 / Math.sqrt(1 - v * v); // how many times longer the slanted path is than the straight one
    const flash = () => {
      // the same length of light path is covered in both clocks in the same time
      const far = S.calm ? H * stretch() : t * LIGHT,
        slant = H * stretch(),
        slide = slant * v,
        up = far % (2 * H),
        along = Math.min(far, 2 * slant) / slant; // 0 to 2: up the first slant, down the second
      flashes[0].position.set(STILL, Y0 + (up < H ? up : 2 * H - up), 0.1);
      flashes[1].position.set(X0 + along * slide, Y0 + (along < 1 ? along : 2 - along) * H, 0.1);
      flashNames[0].position.set(STILL + 1, flashes[0].position.y, 0.1);
      flashNames[1].position.set(flashes[1].position.x + 1, flashes[1].position.y, 0.1);
      if (far > 2 * slant + 1) t = 0;
    };
    S.slider("Speed (share of light's speed)", [0, 0.9, 0.6, 0.05], "", (speed) => {
      v = speed;
      t = 0;
      const slide = H * stretch() * v;
      ghosts.forEach((g, i) => (g.position.x = X0 + i * slide));
      slants[0].set(X0, Y0 + 0.05, X0 + slide, Y0 + H - 0.05);
      slants[1].set(X0 + slide, Y0 + H - 0.05, X0 + 2 * slide, Y0 + 0.05);
      movingName.position.x = movingTicks.position.x = X0;
      laterName.position.x = X0 + 2 * slide;
      laterName.visible = v >= 0.5;
      pathName.visible = v >= 0.3;
      pathName.position.x = X0 + slide;
      movingTicks.userData.set(`${(10 / stretch()).toFixed(1)} ticks`);
      flash();
      S.say(
        v === 0
          ? "Both clocks stand still, so they tick together: each flash between the mirrors is one tick. Now make one clock move."
          : `The moving clock's light takes a slanted path, ${stretch().toFixed(2)} times as long, yet light's speed is the same for everyone. So the still clock ticks 10 times while the moving one ticks ${(10 / stretch()).toFixed(1)}. (A thought picture.)`,
      );
    });
    S.frame((dt) => {
      if (S.calm) return;
      t += dt;
      flash();
    });
  },
};

/* ---------- How the universe might end ---------- */

// three ideas of how the push of dark energy might change, and how the size of space would then run from now (0) to
// the far future (1). Only the shapes are meant: all three start growing at the same pace, as the measurements of
// today cannot yet tell them apart. No true numbers are known.
const FUTURES = [
  {
    button: "Push stays",
    name: "stays the same",
    color: "#7fd0ff",
    size: (t) => Math.exp(1.6 * t),
    words:
      "Groups of galaxies drift apart until each is alone; our own group holds together. Today's measurements fit this best.",
  },
  {
    button: "Push grows",
    name: "keeps growing",
    color: "#ff8a66",
    size: (t) => (1 - t / 1.02) ** -1.6,
    words:
      "The groups fly apart faster and faster; in the end even our own group comes apart. Measurements neither call for this nor rule it out.",
  },
  {
    button: "Push fades",
    name: "fades",
    color: "#b8f07a",
    size: (t) => Math.max(0.03, 1 + 1.6 * t - 2.6 * t * t),
    words:
      "Growing slows, stops and turns round: all falls back, hot and dense. A 2024-25 survey hinted the push may weaken (a hint only).",
  },
];
SIMS["three-futures"] = {
  title: "Three futures for the universe",
  run(S) {
    const { T, scene, camera } = S,
      GROUPS = 16,
      EACH = 5,
      BOX = 3.1, // half the width of the window on space
      rand = heatRand(21),
      // where each group starts; the first is our own group, in the middle of the window
      homes = [...Array(GROUPS)].map((_, i) =>
        [rand() * 2 - 1, rand() * 2 - 1, rand() * 2 - 1].map((v) => (i ? v * 1.5 : 0)),
      ),
      offsets = [...Array(GROUPS * EACH)].map(() =>
        [bigWobble(rand), bigWobble(rand), bigWobble(rand)].map((v) => v * 0.22),
      ),
      stars = new T.InstancedMesh(
        new T.SphereGeometry(0.09, 10, 8),
        new T.MeshBasicMaterial({ color: 0xffffff }),
        GROUPS * EACH,
      ),
      graph = simPicture(S, [3.95, 0, 0], [420, 505], 0.015),
      m4 = new T.Matrix4(),
      tint = new T.Color();
    stars.position.x = -3.7;
    scene.add(
      stars,
      lifeMesh(T, new T.BoxGeometry(BOX * 2, BOX * 2, BOX * 2), lifeMat(T, 0x7f9cff, 0.07), [-3.7, 0, 0]),
    );
    S.label("A window on space", [-3.7, BOX + 0.55, 0], 1);
    S.label("Dots = galaxies", [-3.7, -BOX - 0.55, 0], 1);
    S.label("Our group", [-3.7, 0.8, 0], 0.8);
    camera.position.set(0, -1.4, 16);
    S.orbit.target.set(0, -2, 0);
    S.orbit.minDistance = 9;
    S.orbit.maxDistance = 22;
    let idea = 0,
      t = 0.35;
    const playing = nrgPlay(S, false);
    const show = () => {
      const f = FUTURES[idea],
        a = f.size(t),
        loose = idea === 1 ? 1 + Math.max(0, a - 4) * 0.45 : 1, // near a rip, the groups themselves come apart
        { g } = graph,
        px = (x) => 44 + x * 350,
        py = (y) => 400 - (Math.min(y, 8.6) / 8.6) * 330;
      let seen = 0;
      // cold and dim far along the first idea, hot when everything is squeezed together in the third
      tint.set(idea === 2 && a < 0.6 ? 0xffb066 : 0xffffff).multiplyScalar(idea === 0 ? 1 - 0.55 * t : 1);
      stars.material.color.copy(tint);
      homes.forEach((home, i) => {
        const inside = home.every((v) => Math.abs(v * a) < BOX - 0.2);
        if (inside) seen++;
        for (let j = 0; j < EACH; j++) {
          const o = offsets[i * EACH + j],
            s = inside ? 1 : 0; // a group that has left the window is not drawn
          m4.makeScale(s, s, s).setPosition(
            home[0] * a + o[0] * loose,
            home[1] * a + o[1] * loose,
            home[2] * a + o[2] * loose,
          );
          stars.setMatrixAt(i * EACH + j, m4);
        }
      });
      stars.instanceMatrix.needsUpdate = true;
      bigBoard(g, 420, 505, "Size of space");
      g.fillStyle = "rgba(255,255,255,.5)";
      g.fillRect(44, 60, 2, 342);
      g.fillRect(44, 400, 352, 2);
      FUTURES.forEach((other, k) => {
        g.beginPath();
        for (let x = 0; x <= 1.001; x += 0.01) g[x ? "lineTo" : "moveTo"](px(x), py(other.size(x)));
        g.lineWidth = k === idea ? 7 : 3;
        g.strokeStyle = other.color;
        g.globalAlpha = k === idea ? 1 : 0.55;
        g.stroke();
      });
      g.globalAlpha = 1;
      g.fillStyle = "#fff";
      g.beginPath();
      g.arc(px(t), py(a), 11, 0, 7);
      g.fill();
      g.font = "600 24px sans-serif";
      g.fillText("now", 30, 430);
      g.textAlign = "right";
      g.fillText("far future →", 400, 430);
      g.font = "600 20px sans-serif";
      g.fillStyle = "#fff";
      g.fillText("Nobody knows which is right.", 400, 456);
      g.fillText("Shapes only, no true numbers.", 400, 476);
      g.fillText("Thousands of millions of years away.", 400, 496);
      g.textAlign = "left";
      g.font = "600 24px sans-serif";
      FUTURES.forEach((other, k) => {
        g.fillStyle = other.color;
        g.fillText(`▬ ${other.button}`, 62, 90 + k * 30);
      });
      g.fillStyle = "#fff";
      g.fillText("● you are here", 62, 90 + 3 * 30);
      graph.done();
      S.say(`The push of dark energy ${f.name}. ${f.words} In the window: ${seen} of ${GROUPS}.`);
    };
    const time = S.slider("Time (now → far future)", [0, 1, 0.35, 0.01], "", (v) => {
      t = v;
      show();
    });
    S.buttons(
      FUTURES.map((f, k) => [
        f.button,
        () => {
          idea = k;
          show();
        },
      ]),
    );
    S.frame((dt) => {
      if (playing() && !S.calm) time.set(t + dt * 0.08 >= 1 ? 0 : t + dt * 0.08);
    });
  },
};

/* ---------- The very small ---------- */

// what three quarks make, by how many of them are up quarks (the rest are down quarks)
const QUARK_TRIOS = [
  "a Delta particle, which lasts only the tiniest moment",
  "a neutron",
  "a proton",
  "a Delta particle, which lasts only the tiniest moment",
];
SIMS["build-from-quarks"] = {
  title: "Build it from quarks",
  run(S) {
    const { T, scene, camera } = S,
      UP = simMat(T, 0xff8a4d, 0.4),
      DOWN = simMat(T, 0x5aa2ff, 0.4),
      rand = heatRand(31),
      hazeOf = (count, r) => {
        const spots = new Float32Array(count * 3);
        for (let i = 0; i < count; i++) {
          const d = r * rand() ** 0.5,
            a = rand() * 6.283,
            b = Math.acos(rand() * 2 - 1);
          spots.set([d * Math.sin(b) * Math.cos(a), d * Math.sin(b) * Math.sin(a), d * Math.cos(b)], i * 3);
        }
        const geo = new T.BufferGeometry();
        geo.setAttribute("position", new T.BufferAttribute(spots, 3));
        return new T.Points(
          geo,
          new T.PointsMaterial({ color: 0xcfe0ff, size: 0.11, transparent: true, opacity: 0.55, depthWrite: false }),
        );
      },
      haze = hazeOf(520, 2.3),
      pairHaze = hazeOf(160, 1),
      quarks = [0, 1, 2].map((i) => {
        const m = lifeMesh(T, new T.SphereGeometry(0.58, 24, 16), UP, [0, 0, 0]);
        scene.add(m);
        return {
          m,
          home: [Math.cos(i * 2.094 + 0.52) * 1.3, Math.sin(i * 2.094 + 0.52) * 1.3],
          name: S.label("", [0, 0, 0], 0.85),
        };
      }),
      fresh = lifeMesh(T, new T.SphereGeometry(0.58, 24, 16), UP, [0, 0, 0]), // the new quark that takes the empty place
      anti = lifeMesh(T, new T.SphereGeometry(0.58, 24, 16), simMat(T, 0xe8e8f0, 0.4), [0, 0, 0]),
      antiName = S.label("new antiquark", [0, 0, 0], 0.7),
      freshName = S.label("new quark", [0, 0, 0], 0.7),
      bandName = S.label("Gluon band", [0, 0, 0], 0.7),
      band = motRod(S, 0.13, new T.MeshBasicMaterial({ color: 0xcfe0ff, transparent: true, opacity: 0.7 })),
      board = simPicture(S, [1.2, 3.55, 0], [512, 150], 0.0135),
      hazeName = S.label("Gluons (haze)", [-2.6, 2, 0], 0.8);
    S.label("Balls = quarks", [-3.5, -2.2, 0], 0.8);
    S.label("A picture,", [5.2, 2.2, 0], 0.8);
    S.label("not real size", [5.2, 1.6, 0], 0.8);
    scene.add(haze, pairHaze, fresh, anti);
    camera.position.set(1.2, -1, 13.6);
    S.orbit.target.set(1.2, -1, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    let ups = 2,
      pull = 0,
      mass = false;
    const show = () => {
      const snapped = pull >= 0.85,
        kinds = quarks.map((_, i) => i < ups), // true for an up quark
        charge = ups - 1,
        out = quarks[2],
        x = out.home[0] + pull * 4.4,
        { g } = board;
      quarks.forEach((q, i) => {
        q.m.material = kinds[i] ? UP : DOWN;
        q.m.position.set(i === 2 ? x : q.home[0], q.home[1], 0);
        q.name.position.set(q.m.position.x, q.home[1], 0); // the name is written on the ball
        q.name.userData.set(kinds[i] ? "up" : "down");
      });
      // while it holds, the band of gluons is drawn from the middle to the quark being pulled
      band.set(0, 0, snapped || !pull ? 0 : x, snapped || !pull ? 0.001 : out.home[1], -0.1);
      bandName.visible = !snapped && pull > 0.1;
      bandName.position.set(x / 2, out.home[1] / 2 + 0.7, 0);
      hazeName.visible = !snapped;
      fresh.visible = anti.visible = antiName.visible = freshName.visible = pairHaze.visible = snapped;
      fresh.material = kinds[2] ? UP : DOWN;
      fresh.position.set(out.home[0], out.home[1], 0);
      freshName.position.set(out.home[0] + 0.3, out.home[1] - 0.95, 0);
      anti.position.set(x - 1.3, out.home[1], 0);
      antiName.position.set(x - 0.9, out.home[1] - 0.95, 0);
      pairHaze.position.set(x - 0.65, out.home[1], 0);
      bigBoard(g, 512, 150);
      g.textAlign = "center";
      g.font = "700 40px sans-serif";
      g.fillStyle = "#ffd75e";
      g.fillText(
        `${kinds.map((u) => (u ? "+⅔" : "−⅓")).join("  ")}  =  ${charge > 0 ? "+" : charge < 0 ? "−" : ""}${Math.abs(charge)}`,
        256,
        50,
      );
      g.font = "600 28px sans-serif";
      g.fillStyle = "#fff";
      g.fillText(
        mass && (ups === 1 || ups === 2)
          ? "Quarks' own mass: about 1 part in 100"
          : `Electric charge of ${ups === 2 ? "a proton" : ups === 1 ? "a neutron" : "a Delta"}`,
        256,
        108,
      );
      board.done();
      S.say(
        snapped
          ? "Snap! The energy you put in became a new quark and antiquark: two whole particles, and still no quark alone. A lone quark has never been found."
          : pull > 0
            ? "You are pulling one quark away. Gluons (the haze) hold quarks together, and their pull does not weaken with distance."
            : `${ups} up (orange, +⅔ each) and ${3 - ups} down (blue, −⅓ each): the thirds add to ${charge > 0 ? "plus " : charge < 0 ? "minus " : ""}${Math.abs(charge)}. That makes ${QUARK_TRIOS[ups]}.${mass && (ups === 1 || ups === 2) ? " The quarks give only 1 part in 100 of the mass; the rest is energy of their motion and the gluons." : ""}`,
      );
    };
    S.slider("Up quarks (the rest are down)", [0, 3, 2, 1], "", (v) => {
      ups = v;
      show();
    });
    S.slider("Pull one quark away", [0, 1, 0, 0.05], "", (v) => {
      pull = v;
      show();
    });
    S.toggle("Where is the mass?", false, (on) => {
      mass = on;
      show();
    });
    S.frame((dt, now) => {
      if (S.calm) return;
      haze.rotation.set(now * 0.7, now * 0.9, 0);
      pairHaze.rotation.set(now * 0.9, 0, now * 0.7);
      quarks.forEach((q, i) => {
        if (i < 2 || pull === 0) q.m.position.y = q.home[1] + Math.sin(now * 5 + i * 2) * 0.07;
      });
    });
  },
};

SIMS["ramp-or-staircase"] = {
  title: "Ramp or staircase: counted amounts",
  run(S) {
    const { T, scene, camera } = S,
      TALL = 15, // cm: the top of the ramp and of the stairs
      CM = 0.24,
      LONG = 5.2, // how far the ramp and the stairs run sideways
      MAX = 60,
      steps = new T.InstancedMesh(new T.BoxGeometry(1, 1, 1.6), simMat(T, 0xb98a5a, 0.8), MAX),
      rubber = simMat(T, 0xff7aa8, 0.7),
      onRamp = motBox(T, scene, [0.6, 0.32, 0.9], rubber, [0, 0, 0]),
      onStairs = motBox(T, scene, [0.6, 0.32, 0.9], rubber, [0, 0, 0]),
      level = motBox(T, scene, [13.4, 0.03, 0.03], new T.MeshBasicMaterial({ color: 0xffd75e }), [0, 0, 1]),
      slope = Math.atan2(TALL * CM, LONG),
      ramp = motBox(T, scene, [Math.hypot(LONG, TALL * CM), 0.12, 1.6], simMat(T, 0x6d8fc9, 0.8), [
        -3.7,
        (TALL * CM) / 2,
        0,
      ]),
      m4 = new T.Matrix4();
    ramp.rotation.z = slope;
    onRamp.rotation.z = slope;
    scene.add(steps);
    motRoom(S, 0x25355c, 0x5b4a3e);
    S.label("Ramp", [-3.7, TALL * CM + 1.8, 0], 0.85);
    S.label("Staircase", [3.7, TALL * CM + 1.8, 0], 0.85);
    S.label("Real steps are", [0, 0, 2], 0.7);
    S.label("energy, not height", [0, -0.6, 2], 0.7);
    const tryName = S.label("Height you try", [0, 0, 1], 0.7),
      eraserNames = [S.label("Eraser", [0, 0, 1], 0.7), S.label("Eraser", [0, 0, 1], 0.7)];
    camera.position.set(0, 1.4, 14.2);
    S.orbit.target.set(0, 0.3, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 16;
    S.orbit.maxPolarAngle = Math.PI * 0.5;
    let want = 8.3,
      count = 4;
    const show = () => {
      const rise = TALL / count,
        k = Math.min(count, Math.floor(want / rise + 1e-9)), // the step at or below the height tried
        rests = k * rise,
        wide = LONG / count;
      for (let i = 0; i < MAX; i++) {
        const s = i < count ? 1 : 0;
        m4.makeScale(wide * s, (i + 1) * rise * CM * s, s).setPosition(
          1.1 + (i + 0.5) * wide,
          ((i + 1) * rise * CM) / 2,
          0,
        );
        steps.setMatrixAt(i, m4);
      }
      steps.instanceMatrix.needsUpdate = true;
      onRamp.position.set(-6.3 + (want / TALL) * LONG - Math.sin(slope) * 0.22, want * CM + Math.cos(slope) * 0.22, 0);
      onStairs.position.set(k === 0 ? 0.6 : 1.1 + (k - 0.5) * wide, rests * CM + 0.16, 0);
      onStairs.scale.x = Math.min(1, Math.max(0.25, wide / 0.7));
      level.position.y = want * CM + 0.16;
      tryName.position.set(0, want * CM + 1.3, 1);
      eraserNames[0].position.set(onRamp.position.x - 1.5, onRamp.position.y + 0.3, 1);
      eraserNames[1].position.set(onStairs.position.x, onStairs.position.y + 0.55, 1);
      S.say(
        `You try ${want.toFixed(1)} cm. The ramp lets the eraser rest there; the stairs only on a step: ${rests.toFixed(1)} cm, ${k} ${k === 1 ? "step" : "steps"} of ${+rise.toFixed(2)} cm. 'Quantum' means a counted amount like this.${count > 30 ? " Tiny steps look like a ramp." : ""}`,
      );
    };
    S.slider("Height you try", [0, TALL, 8.3, 0.1], " cm", (v) => {
      want = v;
      show();
    });
    S.slider("Steps in the staircase", [4, MAX, 4, 1], "", (v) => {
      count = v;
      show();
    });
  },
};

/* ---------- Frontiers ---------- */

SIMS["pacemaker-beat"] = {
  title: "A pacemaker keeps time",
  run(S) {
    const { T, scene, camera } = S,
      SET = 60, // beats a minute below which this pacemaker steps in
      muscle = simMat(T, 0xb8323a, 0.6),
      heart = new T.Group(),
      timer = lifeMesh(
        T,
        new T.SphereGeometry(0.2, 16, 12),
        new T.MeshBasicMaterial({ color: 0xffd75e }),
        [-0.85, 1.25, 0.75],
      ),
      LIFT = 0.7, // the heart is raised so that the picture sits high
      wire = new T.Mesh(
        new T.TubeGeometry(
          new T.CatmullRomCurve3([
            new T.Vector3(-3.5, 2.8, 0.3),
            new T.Vector3(-2.3, 2.9, 0.5),
            new T.Vector3(-1.2, 2.2, 0.9),
            new T.Vector3(-0.5, 0.9, 1.05),
            new T.Vector3(-0.2, -0.2, 0.95),
          ]),
          40,
          0.05,
          8,
        ),
        new T.MeshBasicMaterial({ color: 0x9fd4ff }),
      ),
      box = motBox(T, scene, [1.3, 0.9, 0.35], simMat(T, 0xc9d3e6, 0.3), [-4.2, 2.8, 0.3]),
      strip = simPicture(S, [0.8, 5, 0], [560, 150], 0.0125),
      wireName = S.label("Wire", [-1.5, 3.6, 0.6], 0.8),
      boxName = S.label("Pacemaker", [-4.6, 3.8, 0.3], 0.8);
    heart.add(
      lifeMesh(T, new T.SphereGeometry(1.25, 28, 20), muscle, [0, 0.1, 0], [1.1, 1.05, 0.9]),
      lifeMesh(T, new T.ConeGeometry(1.2, 2, 28), muscle, [0.15, -1.2, 0], [1, 1, 0.85]),
      lifeMesh(T, new T.SphereGeometry(0.75, 24, 16), simMat(T, 0x8f3b6b, 0.6), [-0.8, 1.05, 0]),
      lifeMesh(T, new T.SphereGeometry(0.7, 24, 16), simMat(T, 0xd0505a, 0.6), [0.8, 1.05, 0]),
      nrgCyl(T, heart, [0.32, 1.3], simMat(T, 0xd0505a, 0.6), [0.1, 1.9, 0]),
      timer,
    );
    heart.children[1].rotation.z = Math.PI;
    heart.position.y = LIFT;
    scene.add(heart, wire);
    S.label("Heart's own timer", [-3.4, 1.7, 0.75], 0.8);
    S.label("Heart", [2.5, 0.3 + LIFT, 0.5], 0.9);
    camera.position.set(-0.3, 0.3, 14.6);
    S.orbit.target.set(-0.3, 0.2, 0);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 18;
    let own = 40, // signals a minute that get through from the heart's own timer
      on = false,
      clock = 0;
    // after every beat both timers start again: the heart's own, and the machine's one second of waiting
    const gap = () => (on ? Math.min(60 / own, 60 / SET) : 60 / own),
      paced = () => on && own < SET;
    const draw = () => {
      const { g } = strip,
        px = (sec) => 30 + (sec / 8) * 500;
      bigBoard(g, 560, 150, paced() ? "8 seconds: pacemaker pulses" : "8 seconds: the heart's own beats");
      g.fillStyle = "rgba(255,255,255,.5)";
      g.fillRect(30, 118, 500, 3);
      for (let sec = 0; sec <= 8.001; sec += gap()) {
        g.fillStyle = paced() ? "#9fd4ff" : "#ffd75e";
        g.fillRect(px(sec) - 4, 56, 8, 62);
      }
      g.fillStyle = "#fff";
      g.fillRect(px(clock % 8) - 1, 50, 3, 76);
      strip.done();
    };
    const show = () => {
      const rate = Math.round(60 / gap());
      wire.visible = box.visible = wireName.visible = boxName.visible = on;
      draw();
      S.say(
        on
          ? paced()
            ? `The pacemaker senses every beat. If the next is over a second late, it sends a tiny pulse down the wire (blue): ${rate} beats a minute.`
            : `The heart's own signal is fast enough (${rate} beats a minute), so the pacemaker only listens.`
          : own < 50
            ? `Only ${own} of the heart's own signals get through each minute: too slow, the person may feel faint. Switch the pacemaker on.`
            : `The heart's own timer, a small patch of cells, signals ${own} times a minute and the muscle squeezes each time. A simple picture.`,
      );
    };
    S.slider("Heart's own signals", [30, 100, 40, 5], " a minute", (v) => {
      own = v;
      show();
    });
    S.toggle("Pacemaker on", false, (v) => {
      on = v;
      show();
    });
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      const since = (clock % 8) % gap(), // seconds since the last beat
        squeeze = Math.max(0, 1 - since / 0.25);
      heart.scale.setScalar(1 - 0.07 * squeeze);
      timer.scale.setScalar(!paced() && squeeze > 0 ? 1.6 : 1);
      wire.material.color.set(paced() && squeeze > 0 ? 0xffffff : 0x9fd4ff);
      draw();
    });
  },
};

// a made-up stretch of 53 DNA letters, cut into ten strips of 8 letters so that each strip ends with the 3 letters
// that begin the next (chosen so that no two strips begin or end alike)
const STRIPS_TEXT = "TGCATTCAGGTAGAGAACGCACGGACCGGAATCCGGCGCTCATGGTACCACAA";
const STRIPS_PILE = [6, 2, 9, 0, 4, 7, 1, 8, 3, 5]; // the order the cut strips lie in before anyone sorts them
SIMS["strips-overlap"] = {
  title: "Ten strips, one page",
  run(S) {
    const { T, scene, camera } = S,
      CELL = 0.26,
      COLORS = { A: 0x6fd08c, T: 0xff7a66, G: 0xffd75e, C: 0x6aa8ff },
      cells = new T.InstancedMesh(new T.BoxGeometry(CELL * 0.9, CELL * 1.5, 0.12), simMat(T, 0xffffff, 0.6), 80),
      m4 = new T.Matrix4(),
      tint = new T.Color(),
      strip = (i) => STRIPS_TEXT.slice(i * 5, i * 5 + 8),
      match = S.label("the same 3 letters", [0, 0, 0], 0.7);
    S.label("A strip: 8 letters", [-5.2, 5.0, 0], 0.7);
    scene.add(cells);
    Object.entries(COLORS).forEach(([letter, color], i) => {
      scene.add(lifeMesh(T, new T.BoxGeometry(0.3, 0.3, 0.12), simMat(T, color, 0.6), [-0.4 + i * 1.6, 5.7, 0]));
      S.label(letter, [0.1 + i * 1.6, 5.7, 0], 0.9);
    });
    S.label("Made-up DNA letters:", [-3.7, 5.7, 0], 0.7);
    const pileName = S.label("Cut strips, shuffled", [0, 0, 0], 0.8);
    camera.position.set(0, 1.4, 13.6);
    S.orbit.target.set(0, 1.1, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 20;
    let joined = 3,
      overlaps = true;
    const show = () => {
      // with overlaps the strips are joined in their true order; without, nothing says which strip comes next
      const order = overlaps ? [...Array(10).keys()] : STRIPS_PILE,
        waiting = STRIPS_PILE.filter((s) => order.indexOf(s) >= joined),
        pileTop = overlaps ? 4.4 - joined * 0.42 - 0.8 : 3.1; // the waiting strips lie just under the joined ones
      order.forEach((s, place) => {
        const pile = waiting.indexOf(s),
          text = overlaps ? strip(s) : STRIPS_TEXT.slice(s * 5, s * 5 + 5) + "   "; // cut clean: 5 letters each, nothing shared
        [...text].forEach((letter, j) => {
          const x =
              pile >= 0
                ? ((pile % 5) - 2) * 2.9 + (j - 3.5) * CELL
                : overlaps
                  ? (place * 5 + j - 26) * CELL
                  : (place * 5.6 + j - 27.5) * CELL,
            y = pile >= 0 ? pileTop - Math.floor(pile / 5) * 0.8 : overlaps ? 4.4 - place * 0.42 : 4.4,
            seen = letter === " " ? 0 : 1;
          m4.makeScale(seen, seen, seen).setPosition(x, y, 0);
          cells.setMatrixAt(s * 8 + j, m4);
          cells.setColorAt(s * 8 + j, tint.set(COLORS[letter] || 0));
        });
      });
      cells.instanceMatrix.needsUpdate = true;
      cells.instanceColor.needsUpdate = true;
      match.visible = overlaps && joined > 1;
      pileName.visible = waiting.length > 0;
      match.position.set((13.5 - 26) * CELL + 1.7, 4.19, 0); // beside the first two strips
      pileName.position.set(0, pileTop + 0.65, 0);
      S.say(
        overlaps
          ? `${joined} of 10 strips joined: each ends with the 3 letters that start the next (same colours), so only one fits. In 2010 a team built a genome of about 10,80,000 letters this way.`
          : `Cut clean, with nothing shared: ${joined} laid in a row, but any strip could follow any other. Ten strips fit in ${nrgCount(3628800)} orders, so overlaps are needed.`,
      );
    };
    S.slider("Strips joined", [1, 10, 3, 1], "", (v) => {
      joined = v;
      show();
    });
    S.toggle("Cut with overlaps", true, (on) => {
      overlaps = on;
      show();
    });
  },
};
