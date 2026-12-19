/* 3D scenes about heat, energy and water in the air (list: app/content/3d_sims/MASTER.md, batches 3, 10).
   Engine and the way a scene is written: 12-sim-engine.js. The helpers `heat*` below are shared by the scenes in this file. */
const heatRand = (seed) => () => (seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296; // the same numbers every start
// blue for cool through to red for hot (temperatures in °C), written into the colour `c`
const heatColor = (c, temp, lo, hi) =>
  c.setHSL(0.62 * (1 - Math.min(1, Math.max(0, (temp - lo) / (hi - lo)))), 0.85, 0.5);
// the control that was added last (a slider row, a switch or a row of buttons), so a scene can hide it while it is not needed
const heatLastControl = (S) => S.gl.domElement.closest(".fxsim").querySelector(".simctl").lastElementChild;
const heatShow = (els, on) => els.forEach((e) => (e.style.display = on ? "" : "none"));
// a flame: two cones, one inside the other; `size` 0 puts it out
const heatFlame = (T, x, y) => {
  const g = new T.Group(),
    outer = new T.Mesh(
      new T.ConeGeometry(0.32, 1, 14),
      new T.MeshBasicMaterial({ color: 0xff7a1a, transparent: true, opacity: 0.85 }),
    ),
    inner = new T.Mesh(new T.ConeGeometry(0.17, 0.6, 14), new T.MeshBasicMaterial({ color: 0xffe27a }));
  outer.position.y = 0.5;
  inner.position.y = 0.3;
  g.add(outer, inner);
  g.position.set(x, y, 0);
  g.userData.size = (s, t) => {
    g.visible = s > 0.02;
    g.scale.set(0.6 + 0.4 * s, s * (1 + 0.08 * Math.sin(t * 17)), 0.6 + 0.4 * s);
  };
  return g;
};

SIMS["heat-moves"] = {
  title: "Three ways heat travels",
  run(S) {
    const { T, scene, camera } = S,
      rnd = heatRand(7),
      col = new T.Color(),
      dummy = new T.Object3D(),
      keep = { cond: [], conv: [], rad: [] },
      views = { cond: [0, 0.4, 0, 11], conv: [0, 2.2, 0, 11.5], rad: [0, 0.6, 0, 11] };
    let mode = "cond",
      heat = 0.6,
      clock = 0,
      tjig = 0;
    S.ambient.intensity = 1.3;
    S.sun.position.set(3, 8, 8);
    S.buttons([
      ["Conduction", () => pick("cond")],
      ["Convection", () => pick("conv")],
      ["Radiation", () => pick("rad")],
    ]);
    S.slider("Heat from the flame", [0, 1, 0.6, 0.05], "", (v) => {
      heat = v;
    });

    /* ---- conduction: a rod of 16 pieces; each piece warms the next ---- */
    const cond = new T.Group(),
      N = 16,
      W = 0.5,
      PER = 6,
      MATERIALS = { Copper: [20, "copper"], Steel: [4, "steel"], Wood: [0.3, "wooden"] },
      temp = new Float32Array(N).fill(20);
    let k = MATERIALS.Steel[0],
      matName = "Steel";
    const pieces = [];
    for (let i = 0; i < N; i++) {
      const m = new T.Mesh(
        new T.BoxGeometry(W * 0.96, 0.7, 0.7),
        new T.MeshStandardMaterial({ color: 0x888888, transparent: true, opacity: 0.5, roughness: 0.4 }),
      );
      m.position.x = (i - (N - 1) / 2) * W;
      pieces.push(m);
      cond.add(m);
    }
    const balls = new T.InstancedMesh(
        new T.SphereGeometry(0.085, 10, 8),
        new T.MeshStandardMaterial({ roughness: 0.5 }),
        N * PER,
      ),
      home = [],
      phase = [];
    for (let i = 0; i < N; i++)
      for (let j = 0; j < PER; j++) {
        home.push([
          pieces[i].position.x + ((j % 2) - 0.5) * 0.24,
          (Math.floor(j / 2) - 1) * 0.2,
          ((j * 7) % 3) * 0.15 - 0.15,
        ]);
        phase.push([rnd() * 6.28, rnd() * 6.28, rnd() * 6.28]);
      }
    const condFlame = heatFlame(T, -(N * W) / 2 - 0.1, -1.55),
      burner = new T.Mesh(new T.CylinderGeometry(0.4, 0.5, 0.35, 16), new T.MeshStandardMaterial({ color: 0x444a55 }));
    burner.position.set(-(N * W) / 2 - 0.1, -1.85, 0);
    cond.add(balls, condFlame, burner);
    const hotName = S.label("", [-2.7, 1.3, 0], 0.7),
      farName = S.label("", [2.7, 1.3, 0], 0.7);
    cond.add(hotName, farName, S.label("Flame", [-4, -2.5, 0], 0.7));
    const TCOND = 300; // the hottest the flame makes the end of the rod
    const advance = (sec) => {
      const steps = Math.ceil(sec / 0.0125),
        dt = sec / (steps || 1),
        src = 20 + (TCOND - 20) * heat;
      for (let s = 0; s < steps; s++) {
        const old = Float32Array.from(temp);
        for (let i = 0; i < N; i++) {
          const l = old[Math.max(i - 1, 0)],
            r = old[Math.min(i + 1, N - 1)];
          temp[i] = old[i] + k * dt * (l - 2 * old[i] + r) - 0.02 * dt * (old[i] - 20);
        }
        temp[0] += 10 * dt * (src - temp[0]);
      }
    };
    const showCond = (t) => {
      for (let i = 0; i < N; i++) {
        heatColor(pieces[i].material.color, temp[i], 20, TCOND);
        for (let j = 0; j < PER; j++) {
          const id = i * PER + j,
            [hx, hy, hz] = home[id],
            [p, q, r] = phase[id],
            a = 0.015 + 0.11 * Math.min(1, (temp[i] - 20) / (TCOND - 20));
          dummy.position.set(
            hx + a * Math.sin(t * 23 + p),
            hy + a * Math.sin(t * 29 + q),
            hz + a * Math.sin(t * 31 + r),
          );
          dummy.updateMatrix();
          balls.setMatrixAt(id, dummy.matrix);
          balls.setColorAt(id, heatColor(col, temp[i], 20, TCOND));
        }
      }
      balls.instanceMatrix.needsUpdate = true;
      balls.instanceColor.needsUpdate = true;
      hotName.userData.set(`Hot end ${Math.round(temp[0])}°C`);
      farName.userData.set(`Far end ${Math.round(temp[N - 1])}°C`);
      condFlame.userData.size(heat, t);
    };
    const wordsCond = () =>
      `A ${MATERIALS[matName][1]} rod, with the flame under its left end. Every little ball is a tiny piece of the rod. Hot ones shake hard and shake their neighbours. The balls stay where they are: only the shaking is passed along, and that is conduction.${matName === "Wood" ? " Wood passes the shaking on very slowly: it is an insulator." : " In a metal, tiny particles called electrons also carry the heat, which is why metals are so good at it."} Blue is cool and red is hot. (Time is sped up about four times. The balls are drawn far fewer and much bigger than real ones.)`;
    const condRow = [];
    S.buttons(
      Object.keys(MATERIALS).map((name) => [
        name,
        () => {
          matName = name;
          k = MATERIALS[name][0];
        },
      ]),
    );
    condRow.push(heatLastControl(S));
    S.buttons([["Cool down", () => temp.fill(20)]]);
    condRow.push(heatLastControl(S));
    S.buttons([["Wait ten seconds", () => advance(10)]]);
    condRow.push(heatLastControl(S));
    keep.cond = condRow;

    /* ---- convection: warm water is lighter, so it rises and a loop forms ---- */
    const conv = new T.Group(),
      NX = 20,
      NY = 14,
      H = 0.35,
      Tw = new Float32Array(NX * NY).fill(25),
      uu = new Float32Array(NX * NY),
      vv = new Float32Array(NX * NY),
      psi = new Float32Array((NX + 1) * (NY + 1)),
      om = new Float32Array((NX + 1) * (NY + 1)),
      NT = 380,
      tx = new Float32Array(NT),
      ty = new Float32Array(NT),
      tz = new Float32Array(NT),
      cell = (i, j) => Math.min(NX - 1, Math.max(0, i)) + NX * Math.min(NY - 1, Math.max(0, j));
    let heater = 3; // first of the four heated places along the bottom
    // a value of the cell grid, read at any point between the middles of cells
    const sample = (a, x, y) => {
      const fx = Math.min(NX - 1.001, Math.max(0, x - 0.5)),
        fy = Math.min(NY - 1.001, Math.max(0, y - 0.5)),
        i = Math.floor(fx),
        j = Math.floor(fy),
        a1 = fx - i,
        b1 = fy - j;
      return (
        a[cell(i, j)] * (1 - a1) * (1 - b1) +
        a[cell(i + 1, j)] * a1 * (1 - b1) +
        a[cell(i, j + 1)] * (1 - a1) * b1 +
        a[cell(i + 1, j + 1)] * a1 * b1
      );
    };
    for (let i = 0; i < NT; i++) {
      tx[i] = rnd() * NX;
      ty[i] = rnd() * NY;
      tz[i] = (rnd() - 0.5) * 1.6;
    }
    const tracers = new T.Points(
        new T.BufferGeometry(),
        new T.PointsMaterial({ size: 0.26, vertexColors: true, sizeAttenuation: true }),
      ),
      tracerPos = new Float32Array(NT * 3),
      tracerCol = new Float32Array(NT * 3);
    tracers.geometry.setAttribute("position", new T.BufferAttribute(tracerPos, 3));
    tracers.geometry.setAttribute("color", new T.BufferAttribute(tracerCol, 3));
    tracers.frustumCulled = false;
    const glass = new T.Mesh(
      new T.BoxGeometry(NX * H, NY * H, 1.9),
      new T.MeshStandardMaterial({ color: 0x9fd0ff, transparent: true, opacity: 0.13, roughness: 0.1 }),
    );
    glass.position.y = (NY * H) / 2;
    glass.add(new T.LineSegments(new T.EdgesGeometry(glass.geometry), new T.LineBasicMaterial({ color: 0xcfe8ff })));
    // the back of the tank is coloured by how warm the water is at each place
    const wall = document.createElement("canvas"),
      wallTex = new T.CanvasTexture(wall),
      back = new T.Mesh(
        new T.PlaneGeometry(NX * H, NY * H),
        new T.MeshBasicMaterial({ map: wallTex, transparent: true, opacity: 0.75 }),
      );
    wall.width = NX;
    wall.height = NY;
    wallTex.colorSpace = T.SRGBColorSpace;
    back.position.z = -0.94;
    glass.add(back);
    const convFlame = heatFlame(T, 0, -1.1),
      hottest = S.label("", [0, NY * H + 0.55, 0], 0.8),
      convBurner = new T.Mesh(
        new T.CylinderGeometry(0.6, 0.7, 0.3, 16),
        new T.MeshStandardMaterial({ color: 0x444a55 }),
      );
    conv.add(S.label("Heater", [0, -1.9, 0], 0.7), glass, tracers, convFlame, convBurner, hottest);
    const heaterX = () => (heater + 2 - NX / 2) * H;
    // one step of the water: the flow comes from where it is warmer on one side than the other (warm water is lighter),
    // then the warmth is carried along by the flow
    const BETA = 0.05;
    const flow = () => {
      for (let j = 1; j < NY; j++)
        for (let i = 1; i < NX; i++)
          om[i + (NX + 1) * j] =
            (BETA * (Tw[cell(i, j - 1)] + Tw[cell(i, j)] - Tw[cell(i - 1, j - 1)] - Tw[cell(i - 1, j)])) / 2;
      for (let sweep = 0; sweep < 60; sweep++)
        for (let j = 1; j < NY; j++)
          for (let i = 1; i < NX; i++) {
            const n = i + (NX + 1) * j;
            psi[n] = (psi[n - 1] + psi[n + 1] + psi[n - NX - 1] + psi[n + NX + 1] + om[n]) / 4;
          }
      for (let j = 0; j < NY; j++)
        for (let i = 0; i < NX; i++) {
          const n = i + (NX + 1) * j;
          uu[i + NX * j] = (psi[n + NX + 1] + psi[n + NX + 2] - psi[n] - psi[n + 1]) / 2;
          vv[i + NX * j] = -(psi[n + 1] + psi[n + NX + 2] - psi[n] - psi[n + NX + 1]) / 2;
        }
    };
    const warm = (sec) => {
      const steps = Math.max(1, Math.ceil(sec / 0.1)),
        dt = sec / steps,
        src = 25 + 70 * heat;
      for (let s = 0; s < steps; s++) {
        flow();
        const old = Float32Array.from(Tw);
        for (let j = 0; j < NY; j++)
          for (let i = 0; i < NX; i++) {
            const c = i + NX * j,
              back = sample(old, i + 0.5 - uu[c] * dt, j + 0.5 - vv[c] * dt),
              lap = old[cell(i - 1, j)] + old[cell(i + 1, j)] + old[cell(i, j - 1)] + old[cell(i, j + 1)] - 4 * old[c];
            Tw[c] = back + 0.08 * dt * lap - 0.03 * dt * (back - 25) - (j === NY - 1 ? 0.25 * dt * (back - 25) : 0);
          }
        for (let i = heater; i < heater + 4; i++) Tw[i] += Math.min(1, 4 * dt) * (src - Tw[i]);
      }
    };
    const paintWater = () => {
      const g = wall.getContext("2d");
      for (let j = 0; j < NY; j++)
        for (let i = 0; i < NX; i++) {
          heatColor(col, Tw[i + NX * j], 25, 95);
          g.fillStyle = `#${col.getHexString()}`;
          g.fillRect(i, NY - 1 - j, 1, 1);
        }
      wallTex.needsUpdate = true;
    };
    const showConv = (dt, t) => {
      paintWater();
      for (let n = 0; n < NT; n++) {
        const u = sample(uu, tx[n], ty[n]),
          v = sample(vv, tx[n], ty[n]);
        tx[n] = Math.min(NX - 0.1, Math.max(0.1, tx[n] + u * dt + (dt > 0 ? (rnd() - 0.5) * 0.02 : 0)));
        ty[n] = Math.min(NY - 0.1, Math.max(0.1, ty[n] + v * dt + (dt > 0 ? (rnd() - 0.5) * 0.02 : 0)));
        tracerPos.set([(tx[n] - NX / 2) * H, ty[n] * H, tz[n]], n * 3);
        heatColor(col, sample(Tw, tx[n], ty[n]), 25, 95);
        tracerCol.set([col.r, col.g, col.b], n * 3);
      }
      tracers.geometry.attributes.position.needsUpdate = true;
      tracers.geometry.attributes.color.needsUpdate = true;
      hottest.userData.set(`Hottest water ${Math.round(Math.max(...Tw))}°C`);
      convFlame.userData.size(heat, t);
    };
    const wordsConv = () =>
      `Each dot is a bit of water. The water over the flame gets warm, and warm water is lighter than cool water, so it is pushed up. Cooler water slides in underneath, gets warm, and rises too. A loop forms: warm water up, cool water down, and the heat is carried along with the water. That is convection. Blue is cool and red is hot. (A flat slice of water, drawn with far fewer, much bigger bits than real.)`;
    const convRow = [];
    S.buttons([
      ["Heat at the left", () => placeHeater(3)],
      ["Heat in the middle", () => placeHeater(8)],
    ]);
    convRow.push(heatLastControl(S));
    S.buttons([["Let it flow a while", () => letFlow(5)]]);
    convRow.push(heatLastControl(S));
    keep.conv = convRow;
    const letFlow = (sec) => {
      for (let i = 0; i < sec * 10; i++) {
        warm(0.1);
        showConv(0.1, 0);
      }
    };
    const placeHeater = (h) => {
      heater = h;
      convFlame.position.x = heaterX();
      convBurner.position.set(heaterX(), -1.45, 0);
    };
    placeHeater(3);

    /* ---- radiation: heat carried by light from the fire, across the air or across nothing ---- */
    const rad = new T.Group(),
      NP = 90,
      px = new Float32Array(NP),
      py = new Float32Array(NP),
      pz = new Float32Array(NP),
      pvx = new Float32Array(NP),
      pvy = new Float32Array(NP),
      pvz = new Float32Array(NP),
      FIRE = -4.2;
    let dist = 1.5, // metres from the fire to the hand
      card = false,
      air = true,
      skin = 33;
    const handX = () => FIRE + dist * 2.4,
      radFlame = heatFlame(T, FIRE, -0.9),
      logs = new T.Mesh(new T.CylinderGeometry(0.14, 0.14, 1, 8), new T.MeshStandardMaterial({ color: 0x5a3a22 })),
      hand = new T.Group(),
      burn = new T.Color(0xe0301a),
      skinBase = new T.Color(0xd9a07a),
      handMat = new T.MeshStandardMaterial({ color: skinBase, roughness: 0.8 });
    logs.rotation.z = Math.PI / 2;
    logs.position.set(FIRE, -0.95, 0);
    const palm = new T.Mesh(new T.BoxGeometry(0.2, 0.9, 0.8), handMat);
    hand.add(palm);
    for (let f = 0; f < 4; f++) {
      const fin = new T.Mesh(new T.BoxGeometry(0.18, 0.55, 0.17), handMat);
      fin.position.set(0, 0.7, -0.3 + f * 0.2);
      hand.add(fin);
    }
    const thumb = new T.Mesh(new T.BoxGeometry(0.18, 0.4, 0.17), handMat);
    thumb.position.set(0, 0.1, 0.55);
    thumb.rotation.x = -0.7;
    hand.add(thumb);
    const cardMesh = new T.Mesh(
        new T.BoxGeometry(0.08, 2.4, 2),
        new T.MeshStandardMaterial({ color: 0xe9e4d6, roughness: 0.9 }),
      ),
      photons = new T.Points(
        new T.BufferGeometry(),
        new T.PointsMaterial({ size: 0.2, color: 0xffb340, transparent: true, opacity: 0.95, depthWrite: false }),
      ),
      photonPos = new Float32Array(NP * 3),
      NA = 70,
      ax = new Float32Array(NA),
      ay = new Float32Array(NA),
      az = new Float32Array(NA),
      airDots = new T.Points(
        new T.BufferGeometry(),
        new T.PointsMaterial({ size: 0.1, color: 0x9aa7bd, transparent: true, opacity: 0.8 }),
      ),
      airPos = new Float32Array(NA * 3),
      ground = new T.Mesh(new T.PlaneGeometry(14, 4), new T.MeshStandardMaterial({ color: 0x3a3f4d, roughness: 1 })),
      handName = S.label("", [0, 1.9, 0], 0.7);
    ground.rotation.x = -Math.PI / 2;
    ground.position.set(0, -1.1, 0);
    photons.geometry.setAttribute("position", new T.BufferAttribute(photonPos, 3));
    photons.frustumCulled = false;
    airDots.geometry.setAttribute("position", new T.BufferAttribute(airPos, 3));
    airDots.frustumCulled = false;
    for (let n = 0; n < NA; n++) {
      ax[n] = FIRE + 0.5 + rnd() * (9 - 0.5);
      ay[n] = -1 + rnd() * 3.2;
      az[n] = (rnd() - 0.5) * 3;
    }
    rad.add(radFlame, logs, hand, cardMesh, photons, airDots, ground, handName, S.label("Fire", [FIRE, -1.9, 0], 0.7));
    const launch = (n) => {
      const a = (rnd() - 0.5) * 1.3,
        b = (rnd() - 0.5) * 1.3;
      px[n] = FIRE + 0.3;
      py[n] = 0.2 + rnd() * 0.3;
      pz[n] = (rnd() - 0.5) * 0.4;
      pvx[n] = 5 * Math.cos(a);
      pvy[n] = 5 * Math.sin(a);
      pvz[n] = 5 * Math.sin(b);
    };
    for (let n = 0; n < NP; n++) {
      launch(n);
      px[n] += rnd() * 9; // already spread along the way at the start
      py[n] += (px[n] - FIRE) * (pvy[n] / pvx[n]);
      pz[n] += (px[n] - FIRE) * (pvz[n] / pvx[n]);
    }
    const lit = () => (card ? 0.04 : 1) * Math.min(1, heat) * (1.5 / Math.max(0.5, dist)) ** 2; // 1 at 1.5 m with the fire full
    const placeHand = () => {
      hand.position.set(handX(), -0.35, 0);
      hand.rotation.y = 0.9;
      hand.scale.setScalar(1.3);
      cardMesh.position.set((FIRE + handX()) / 2, 0.1, 0);
      cardMesh.visible = card;
    };
    const showRad = (dt, t) => {
      const target = Math.min(48, 33 + 7 * lit());
      skin = S.calm ? target : skin + (target - skin) * (1 - Math.exp(-dt / 3));
      handMat.color.copy(col.copy(skinBase).lerp(burn, Math.min(1, (skin - 33) / 15)));
      handName.position.set(handX(), 1.9, 0);
      handName.userData.set(`Hand ${skin.toFixed(1)}°C`);
      radFlame.userData.size(heat, t);
      const stop = card ? (FIRE + handX()) / 2 : handX() - 0.1;
      for (let n = 0; n < NP; n++) {
        if (px[n] > 50) {
          if (rnd() < heat * dt * 30) launch(n);
          continue;
        }
        px[n] += pvx[n] * dt;
        py[n] += pvy[n] * dt;
        pz[n] += pvz[n] * dt;
        const hit = px[n] > stop && px[n] < stop + 0.3,
          miss = px[n] > 5.5 || py[n] < -1.1 || py[n] > 3 || Math.abs(pz[n]) > 1.8;
        if (hit || miss) {
          if (rnd() < Math.min(1, heat * 1.2)) launch(n);
          else px[n] = 99;
        }
        photonPos.set([px[n], py[n], pz[n]], n * 3);
      }
      photons.geometry.attributes.position.needsUpdate = true;
      airDots.visible = air;
      for (let n = 0; n < NA; n++) {
        ax[n] += (rnd() - 0.5) * 0.06;
        ay[n] += (rnd() - 0.5) * 0.06;
        airPos.set([ax[n], Math.min(2.2, Math.max(-1, ay[n])), az[n]], n * 3);
      }
      airDots.geometry.attributes.position.needsUpdate = true;
    };
    const wordsRad = () =>
      `Heat from the fire reaches your hand as light you cannot see, as well as light you can (little orange dots here). It crosses the gap by itself: it does not need air, and it is how the Sun's heat crosses empty space to us. Further away, the same light spreads out over a bigger area, so less of it lands on the hand. A card in the way catches it. (The hand is held beside the fire, not above it, so rising hot air is not the cause. The dots are drawn slow; real light is far faster.)`;
    S.slider("Hand distance", [0.5, 3, 1.5, 0.1], " m", (v) => {
      dist = v;
      placeHand();
    });
    keep.rad.push(heatLastControl(S));
    S.toggle("Card in the way", false, (on) => {
      card = on;
      placeHand();
    });
    keep.rad.push(heatLastControl(S));
    S.toggle("Air between", true, (on) => (air = on));
    keep.rad.push(heatLastControl(S));

    /* ---- the three ways in one scene ---- */
    scene.add(cond, conv, rad);
    const words = () => ({ cond: wordsCond, conv: wordsConv, rad: wordsRad })[mode]();
    const pick = (m) => {
      mode = m;
      cond.visible = m === "cond";
      conv.visible = m === "conv";
      rad.visible = m === "rad";
      heatShow(keep.cond, m === "cond");
      heatShow(keep.conv, m === "conv");
      heatShow(keep.rad, m === "rad");
      const [x, y, z, d] = views[m];
      S.orbit.target.set(x, y, z);
      camera.position.set(x, y + 1.2, z + d);
      S.say(words());
    };
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 20;
    advance(2); // the start is already warming
    warm(10);
    pick("cond");
    let sayAt = 0;
    S.frame((dt, t) => {
      const sim = S.calm ? 0 : dt;
      clock += sim;
      tjig += sim;
      if (mode === "cond") {
        advance(sim * 4);
        showCond(S.calm ? 0 : tjig);
      } else if (mode === "conv") {
        warm(sim * 2);
        showConv(S.calm ? 0 : dt * 2, t);
      } else showRad(S.calm ? 0 : dt, t);
      if (clock > sayAt || S.calm) {
        sayAt = clock + 0.4;
        S.say(words());
      }
    });
  },
};

/* ---- the roller coaster: height energy turns into moving energy and back, and rubbing turns some into heat ---- */
const COASTER_G = 2.45; // pull of the Earth in scene units (one unit is 4 metres, so this is 9.8 m/s² in the scene)
const COASTER_POINTS = [
  [-6.6, 6],
  [-6, 5.2],
  [-4.5, 3.2],
  [-3, 1],
  [-1.8, 0.25],
  [-0.5, 0.5],
  [1, 2],
  [2.4, 3],
  [3.6, 2.4],
  [4.8, 1],
  [5.8, 0.7],
  [6.6, 1.5],
  [7, 4],
  [7.2, 7.5],
];
// the track as a list of points with the distance along it; the ground is the lowest point
const coasterTrack = (T) => {
  const flat = new T.CatmullRomCurve3(COASTER_POINTS.map(([x, y]) => new T.Vector3(x, y, 0))),
    low = Math.min(...flat.getPoints(400).map((p) => p.y)),
    curve = new T.CatmullRomCurve3(COASTER_POINTS.map(([x, y]) => new T.Vector3(x, y - low, 0))),
    pts = curve.getPoints(600),
    dist = [0];
  for (let i = 1; i < pts.length; i++) dist.push(dist[i - 1] + pts[i].distanceTo(pts[i - 1]));
  // the place, and the slope (rise per distance along the track), at distance s along it
  const at = (s) => {
    const c = Math.min(dist.length - 1.001, Math.max(0, (s / dist[dist.length - 1]) * (dist.length - 1)));
    let i = Math.floor(c);
    while (i > 0 && dist[i] > s) i--;
    while (i < dist.length - 2 && dist[i + 1] < s) i++;
    const f = Math.min(1, Math.max(0, (s - dist[i]) / (dist[i + 1] - dist[i]))),
      a = pts[i],
      b = pts[i + 1],
      len = dist[i + 1] - dist[i];
    return { x: a.x + (b.x - a.x) * f, y: a.y + (b.y - a.y) * f, sin: (b.y - a.y) / len, cos: (b.x - a.x) / len };
  };
  return { curve, at, length: dist[dist.length - 1] };
};

SIMS["roller-coaster"] = {
  title: "Roller coaster energy",
  run(S) {
    const { T, scene, camera } = S,
      track = coasterTrack(T),
      CART_MASS = 200, // kg, with riders
      SCALE = 4, // metres in one scene unit
      toKJ = (e) => (CART_MASS * e * SCALE * SCALE) / 1000, // energy for each unit of mass, in scene units, to kilojoules
      ttop = track.at(1).y; // the height the cart can be pulled up to
    let share = 1,
      s = 0,
      v = 0,
      going = false,
      held = true,
      rub = 0.05,
      heatE = 0,
      e0 = 0,
      numbers = false,
      ready = false;
    S.ambient.intensity = 1.2;
    S.sun.position.set(4, 10, 10);

    [-0.3, 0.3].forEach((z) => {
      const m = new T.Mesh(
        new T.TubeGeometry(
          new T.CatmullRomCurve3(track.curve.getPoints(300).map((p) => new T.Vector3(p.x, p.y, z))),
          300,
          0.05,
          6,
        ),
        new T.MeshStandardMaterial({ color: 0xc9ccd6, metalness: 0.6, roughness: 0.4 }),
      );
      scene.add(m);
    });
    const NTIE = 70,
      ties = new T.InstancedMesh(
        new T.BoxGeometry(0.08, 0.08, 0.7),
        new T.MeshStandardMaterial({ color: 0x7a5232 }),
        NTIE,
      ),
      dummy = new T.Object3D();
    for (let i = 0; i < NTIE; i++) {
      const p = track.at((track.length * (i + 0.5)) / NTIE);
      dummy.position.set(p.x, p.y - 0.06, 0);
      dummy.rotation.z = Math.atan2(p.sin, p.cos);
      dummy.updateMatrix();
      ties.setMatrixAt(i, dummy.matrix);
    }
    const ground = new T.Mesh(
      new T.PlaneGeometry(18, 5),
      new T.MeshStandardMaterial({ color: 0x2f4a38, roughness: 1 }),
    );
    ground.rotation.x = -Math.PI / 2;
    ground.position.set(0.3, -0.12, 0);
    scene.add(ties, ground);

    const cart = new T.Group(),
      body = new T.Mesh(
        new T.BoxGeometry(1, 0.35, 0.6),
        new T.MeshStandardMaterial({ color: 0xd8342c, roughness: 0.5 }),
      );
    body.position.y = 0.25;
    cart.add(body);
    for (const [x, c] of [
      [-0.2, 0x2f6fd0],
      [0.22, 0xf0b429],
    ]) {
      const head = new T.Mesh(new T.SphereGeometry(0.17, 12, 10), new T.MeshStandardMaterial({ color: c }));
      head.position.set(x, 0.58, 0);
      cart.add(head);
    }
    scene.add(cart);
    const pole = new T.Mesh(
        new T.CylinderGeometry(0.025, 0.025, 1, 6),
        new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.5 }),
      ),
      cartName = S.label("Cart", [0, 0, 0], 0.7);
    scene.add(pole);

    // the energy bars under the track, each as long as its share of the starting energy
    const BAR = 9,
      ROWS = [
        ["Stored", 0x35b36b, -1.2],
        ["Moving", 0xf08a24, -1.9],
        ["Heat", 0xd8342c, -2.6],
        ["Total", 0x8aa0d0, -3.3],
      ],
      bars = ROWS.map(([name, color, y]) => {
        const m = new T.Mesh(new T.BoxGeometry(1, 0.4, 0.4), new T.MeshStandardMaterial({ color }));
        scene.add(m);
        return { m, y, name, label: S.label(name, [-4.6, y, 0], 0.7) };
      });
    const showEnergy = () => {
      const p = track.at(s),
        parts = [COASTER_G * p.y, (v * v) / 2, heatE];
      parts.push(parts[0] + parts[1] + parts[2]);
      bars.forEach((b, i) => {
        const len = Math.max(0.001, (parts[i] / (e0 || 1)) * BAR);
        b.m.scale.x = len;
        b.m.position.set(-3 + len / 2, b.y, 0);
        b.label.userData.set(numbers ? `${b.name} ${toKJ(parts[i]).toFixed(1)} kJ` : b.name);
      });
    };
    const put = () => {
      const p = track.at(s),
        ang = Math.atan2(p.sin, p.cos);
      cart.position.set(p.x - p.sin * 0.08, p.y + p.cos * 0.08, 0);
      cart.rotation.z = ang;
      pole.scale.y = Math.max(0.001, p.y);
      pole.position.set(p.x, p.y / 2, 0);
      cartName.position.set(p.x, p.y + 1.1, 0);
      showEnergy();
    };
    const hold = () => {
      s = 0.5;
      while (track.at(s).y > share * ttop && s < track.length / 2) s += 0.02;
      v = 0;
      heatE = 0;
      going = false;
      held = true;
      e0 = COASTER_G * track.at(s).y;
      put();
    };
    const run = (sec) => {
      const steps = Math.ceil(sec * 240),
        dt = sec / (steps || 1);
      for (let n = 0; n < steps; n++) {
        let p = track.at(s);
        const a0 = -COASTER_G * p.sin;
        s += v * dt + 0.5 * a0 * dt * dt;
        p = track.at(s);
        v += 0.5 * (a0 - COASTER_G * p.sin) * dt;
        const fr = rub * COASTER_G * p.cos * dt;
        if (Math.abs(v) <= fr) {
          heatE += (v * v) / 2;
          v = 0;
        } else {
          heatE += fr * Math.abs(v);
          v -= Math.sign(v) * fr;
        }
        if (v === 0 && Math.abs(COASTER_G * p.sin) <= rub * COASTER_G * p.cos) going = false;
      }
      put();
    };
    const words = () => {
      const p = track.at(s),
        h = Math.round(p.y * SCALE),
        note = ` (Simplified: the cart slides and does not spin wheels, the air does not push back, and the heat is shared by the track, the wheels and the air.)`;
      if (held)
        return `The cart is held ${h} m up. Up here it holds stored energy, because of its height. Press Let go and watch the bars.${S.calm ? " Then press Roll a little, again and again, to move it." : ""}${note}`;
      if (rub === 0 && heatE <= 0.02 * e0)
        return `No rubbing at all: the stored energy turns into moving energy going down, and back into stored energy going up. Stored + moving always make the same total, so the cart climbs back to the height it started at.${note}`;
      if (!going)
        return `The cart has stopped. All the energy it began with, from your pull up the hill, ended up as heat. The total did not change. It only changed form.${note}`;
      return `Down the hill, stored energy (green) becomes moving energy (orange). Up the next hill it turns back. Rubbing makes heat (red) that does not turn back, so each climb ends a little lower. Look at the Total bar: it stays the same length, because energy is not lost, only changed into other kinds.${note}`;
    };
    S.slider("Pull the cart up", [0.15, 1, 1, 0.01], "", (x) => {
      share = x;
      hold();
    });
    S.slider("Rubbing (friction)", [0, 0.3, 0.05, 0.01], "", (x) => {
      rub = x;
      // a new amount of rubbing starts the ride again from the same height
      if (ready) {
        hold();
        held = S.calm;
        going = !S.calm;
      }
    });
    ready = true;
    S.buttons([
      [
        "Let go",
        () => {
          if (!held) hold();
          held = false;
          going = true;
        },
      ],
      [
        "Roll a little",
        () => {
          if (held) held = false;
          going = true;
          run(0.25);
        },
      ],
      ["Back to the top", () => hold()],
    ]);
    S.toggle("Show numbers", false, (on) => {
      numbers = on;
      if (e0) showEnergy();
    });
    camera.position.set(0.3, 3, 18);
    S.orbit.target.set(0.3, 1.2, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 30;
    going = !S.calm;
    held = S.calm;
    let sayAt = 0;
    S.frame((dt, t) => {
      if (going && !S.calm) run(Math.min(dt, 0.05));
      if (t > sayAt || S.calm) {
        sayAt = t + 0.5;
        S.say(words());
      }
    });
    S.say(words());
  },
};

/* ---- the water cycle: sea, hill, cloud, rain and river ---- */
const waterSmooth = (a, b, x) => {
  const t = Math.min(1, Math.max(0, (x - a) / (b - a)));
  return t * t * (3 - 2 * t);
};
// the height of the land: sea floor on the left, a coast, a plain, and a hill with a ridge near the middle
const waterLand = (x, z) =>
  -0.7 + 1.1 * waterSmooth(-5.5, -2.2, x) + 2.3 * Math.exp(-0.5 * ((x - 3.2) / 1.9) ** 2 - 0.5 * (z / 2.4) ** 2);

SIMS["water-cycle"] = {
  title: "The water cycle",
  run(S) {
    const { T, scene, camera } = S,
      rnd = heatRand(11),
      CLOUD = [2.3, 6, 0.1], // the middle of the cloud
      NV = 230,
      NR = 260,
      NF = 60;
    let heat = 0.6,
      store = 0, // how much water is waiting in the cloud
      runoff = 0, // rain that has landed and is on its way to the river
      showVapour = true,
      acc = [0, 0, 0],
      sayAt = 0;
    S.ambient.intensity = 1.1;
    S.sun.position.set(-6, 9, 4);

    // land and sea
    const geo = new T.PlaneGeometry(18, 9, 90, 45),
      pos = geo.attributes.position,
      colors = new Float32Array(pos.count * 3),
      c = new T.Color();
    for (let i = 0; i < pos.count; i++) {
      const x = pos.getX(i),
        z = -pos.getY(i),
        h = waterLand(x, z);
      pos.setZ(i, h);
      c.set(h < -0.05 ? 0x2b5f74 : h < 0.25 ? 0xd8c690 : h < 1.9 ? 0x5a9a3c : 0x8b8478);
      if (h > 0.25 && h < 1.9) c.offsetHSL(0, 0, -0.1 * (h / 1.9));
      colors.set([c.r, c.g, c.b], i * 3);
    }
    geo.setAttribute("color", new T.BufferAttribute(colors, 3));
    geo.computeVertexNormals();
    const land = new T.Mesh(geo, new T.MeshStandardMaterial({ vertexColors: true, roughness: 1 }));
    land.rotation.x = -Math.PI / 2;
    const sea = new T.Mesh(
      new T.PlaneGeometry(18, 9),
      new T.MeshStandardMaterial({ color: 0x2a86c8, transparent: true, opacity: 0.8, roughness: 0.2 }),
    );
    sea.rotation.x = -Math.PI / 2;
    scene.add(land, sea);
    // the cut edges of the land, so it is a block of ground with sea beside it and not a floating sheet
    const edge = (list) => {
      const g = new T.BufferGeometry(),
        p = [],
        k = [],
        ix = [];
      list.forEach(([x, z], i) => {
        const h = waterLand(x, z);
        p.push(x, Math.max(h, 0), z, x, -1.6, z);
        c.set(h > 0 ? 0x6b4a30 : 0x2a6fa8);
        k.push(c.r, c.g, c.b, c.r * 0.6, c.g * 0.6, c.b * 0.6);
        if (i) ix.push(2 * i - 2, 2 * i - 1, 2 * i, 2 * i - 1, 2 * i + 1, 2 * i);
      });
      g.setAttribute("position", new T.Float32BufferAttribute(p, 3));
      g.setAttribute("color", new T.Float32BufferAttribute(k, 3));
      g.setIndex(ix);
      g.computeVertexNormals();
      scene.add(new T.Mesh(g, new T.MeshStandardMaterial({ vertexColors: true, side: T.DoubleSide, roughness: 1 })));
    };
    const along = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
    edge(along(90, (u) => [-9 + 18 * u, 4.5]));
    edge(along(90, (u) => [-9 + 18 * u, -4.5]));
    edge(along(45, (u) => [-9, -4.5 + 9 * u]));
    edge(along(45, (u) => [9, -4.5 + 9 * u]));

    // coconut palms on the shore
    for (const [x, z] of [
      [-3.1, 2.3],
      [-2.7, 3],
      [-3.3, -2.6],
    ]) {
      const palm = new T.Group(),
        trunk = new T.Mesh(new T.CylinderGeometry(0.05, 0.08, 1.2, 6), new T.MeshStandardMaterial({ color: 0x7a5232 }));
      trunk.position.y = 0.6;
      palm.add(trunk);
      for (let k = 0; k < 6; k++) {
        const leaf = new T.Mesh(new T.ConeGeometry(0.12, 0.7, 4), new T.MeshStandardMaterial({ color: 0x2f8a3a }));
        leaf.position.set(Math.cos(k) * 0.3, 1.2, Math.sin(k) * 0.3);
        leaf.rotation.set(Math.sin(k) * 1.2, 0, -Math.cos(k) * 1.2);
        palm.add(leaf);
      }
      palm.position.set(x, waterLand(x, z), z);
      scene.add(palm);
    }

    // the river, from the hill to the sea
    const riverPts = [];
    for (let x = 2.5; x >= -3.6; x -= 0.25) {
      const z = 0.2 + 0.7 * Math.sin(x * 0.9);
      riverPts.push(new T.Vector3(x, Math.max(waterLand(x, z), 0) + 0.04, z));
    }
    const river = new T.CatmullRomCurve3(riverPts),
      riverMesh = new T.Mesh(
        new T.TubeGeometry(river, 80, 0.09, 6),
        new T.MeshStandardMaterial({ color: 0x3aa0e8, roughness: 0.2 }),
      );
    scene.add(riverMesh);

    // the Sun
    const sunBall = new T.Mesh(new T.SphereGeometry(0.7, 24, 16), new T.MeshBasicMaterial({ color: 0xffc83d })),
      sunGlow = new T.Mesh(
        new T.SphereGeometry(1.1, 24, 16),
        new T.MeshBasicMaterial({ color: 0xffd36b, transparent: true, opacity: 0.35 }),
      );
    sunBall.position.set(-6.5, 7.6, -2);
    sunGlow.position.copy(sunBall.position);
    scene.add(sunBall, sunGlow);

    // the cloud: a cluster of white balls that grows with the water in it
    const cloud = new T.Group(),
      puffs = [];
    for (let i = 0; i < 12; i++) {
      const p = new T.Mesh(
        new T.SphereGeometry(0.55, 14, 10),
        new T.MeshStandardMaterial({ color: 0xf4f6fa, roughness: 1, emissive: 0x555a66 }),
      );
      p.position.set((rnd() - 0.5) * 2.6, (rnd() - 0.3) * 0.5, (rnd() - 0.5) * 1.6);
      p.scale.setScalar(0.7 + rnd() * 0.5);
      puffs.push(p);
      cloud.add(p);
    }
    cloud.position.set(...CLOUD);
    scene.add(cloud);

    // vapour, rain and river water are three sets of small moving things
    const makePoints = (n, size, color, opacity) => {
      const pts = new T.Points(
          new T.BufferGeometry(),
          new T.PointsMaterial({ size, color, transparent: true, opacity, depthWrite: false }),
        ),
        arr = new Float32Array(n * 3).fill(999);
      pts.geometry.setAttribute("position", new T.BufferAttribute(arr, 3));
      pts.frustumCulled = false;
      scene.add(pts);
      return { pts, arr };
    };
    const vap = makePoints(NV, 0.16, 0xe8f2ff, 0.55),
      rain = makePoints(NR, 0.26, 0x8cc8ff, 1),
      flow = makePoints(NF, 0.14, 0x9fd4ff, 1),
      vv = Array.from({ length: NV }, () => ({ on: false, x: 0, y: 0, z: 0, vx: 0, vy: 0 })),
      rr = Array.from({ length: NR }, () => ({ on: false, x: 0, y: 0, z: 0 })),
      ff = Array.from({ length: NF }, () => ({ on: false, t: 0 }));
    const spawnVapour = () => {
      const a = vv.find((q) => !q.on);
      if (!a) return;
      Object.assign(a, {
        on: true,
        x: -8.2 + rnd() * 4,
        y: 0.06,
        z: (rnd() - 0.5) * 7,
        vx: 0.8 + rnd() * 0.5,
        vy: 0.8 + rnd() * 0.5,
      });
    };
    const spawnRain = () => {
      const a = rr.find((q) => !q.on);
      if (!a) return;
      Object.assign(a, {
        on: true,
        x: CLOUD[0] + (rnd() - 0.5) * 3,
        y: CLOUD[1] - 0.5,
        z: CLOUD[2] + (rnd() - 0.5) * 1.6,
      });
      store -= 1;
    };
    const spawnFlow = () => {
      const a = ff.find((q) => !q.on);
      if (!a) return;
      Object.assign(a, { on: true, t: 0 });
      runoff -= 1;
    };
    // one small step of the whole cycle
    const live = (dt) => {
      acc[0] += heat * 20 * dt;
      acc[1] += 0.8 * Math.max(0, store - 6) * dt;
      acc[2] += (runoff > 0 ? 12 : 0) * dt;
      for (; acc[0] >= 1; acc[0]--) spawnVapour();
      for (; acc[1] >= 1 && store > 0; acc[1]--) spawnRain();
      for (; acc[2] >= 1 && runoff > 0; acc[2]--) spawnFlow();
      vv.forEach((q, i) => {
        if (q.on) {
          q.x += (q.vx + Math.sin(q.y * 3 + i) * 0.15) * dt;
          q.y += q.vy * dt;
          if (q.y > CLOUD[1] - 0.5 && q.x > CLOUD[0] - 2.2) {
            q.on = false;
            store += 1;
          } else if (q.x > 9 || q.y > 7) q.on = false;
        }
        vap.arr.set(q.on ? [q.x, q.y, q.z] : [999, 999, 999], i * 3);
      });
      rr.forEach((q, i) => {
        if (q.on) {
          q.y -= 2.2 * dt;
          if (q.y <= Math.max(0, waterLand(q.x, q.z))) {
            q.on = false;
            if (waterLand(q.x, q.z) > 0) runoff += 1;
          }
        }
        rain.arr.set(q.on ? [q.x, q.y, q.z] : [999, 999, 999], i * 3);
      });
      ff.forEach((q, i) => {
        if (q.on) {
          q.t += (0.22 + 0.1 * Math.min(1, runoff / 20)) * dt;
          if (q.t >= 1) q.on = false;
        }
        if (q.on) flow.arr.set(river.getPoint(q.t).toArray(), i * 3);
        else flow.arr.set([999, 999, 999], i * 3);
      });
    };
    const draw = () => {
      cloud.scale.setScalar(Math.min(1.5, 0.35 + store / 45));
      for (const p of [vap, rain, flow]) p.pts.geometry.attributes.position.needsUpdate = true;
      vap.pts.visible = showVapour;
      sunGlow.scale.setScalar(0.8 + heat * 0.7);
    };

    S.label("Sun", [-6.5, 9, -2], 0.7);
    S.label("Sea", [-6.5, 0.7, 2.4], 0.7);
    S.label("1 Evaporation", [-4.6, 2.2, 0], 0.7);
    S.label("2 Condensation", [2.3, 7.7, 0], 0.7);
    S.label("3 Rain", [5.4, 4.6, 1.2], 0.7);
    S.label("4 River", [-0.9, 1.1, 1.7], 0.7);

    const words = () => {
      const first =
        heat < 0.05
          ? "With no Sun, almost no water leaves the sea, the cloud empties and the rain stops."
          : store > 6
            ? "The Sun warms the sea and water goes up as invisible vapour (the pale dots). High up it cools and becomes tiny drops of liquid water, and the drops make the cloud (not vapour!). When the cloud is heavy, rain falls on the hill and runs down the river back to the sea."
            : "The Sun warms the sea and water goes up as invisible vapour (the pale dots). High up it cools and turns into tiny drops that gather into a cloud. Wait for the cloud to grow, then it rains.";
      return `${first} Rain water is fresh: the salt stays in the sea. (The real journey has many more routes: plants, snow, water under the ground. Water waits for days in clouds and for thousands of years in the sea, so it is not one neat circle. Drawn small, and the vapour dots are only for us: the real vapour cannot be seen.)`;
    };
    S.slider("Sunshine (heat)", [0, 1, 0.6, 0.05], "", (v) => {
      heat = v;
    });
    S.toggle("Show the invisible vapour", true, (on) => (showVapour = on));
    S.buttons([
      [
        "Let time pass",
        () => {
          for (let i = 0; i < 100; i++) live(0.05);
          draw();
        },
      ],
    ]);
    camera.position.set(0.5, 6.5, 15.5);
    S.orbit.target.set(0.5, 3.2, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 26;
    for (let i = 0; i < 700; i++) live(0.05); // the cycle is already going at the start
    draw();
    S.say(words());
    S.frame((dt, t) => {
      if (!S.calm) {
        live(dt);
        draw();
      }
      if (t > sayAt || S.calm) {
        sayAt = t + 0.5;
        S.say(words());
      }
    });
  },
};

/* ---- the monsoon: land and sea, the wind that turns round with the seasons, and where the rain falls ---- */
// the land: a rough outline of the Indian subcontinent and the great land to its north, as [longitude, latitude]
const MONSOON_LAND = [
  [62, 34],
  [98, 34],
  [98, 17],
  [96.5, 16.2],
  [94.6, 16],
  [94, 18.5],
  [92.6, 20.6],
  [91.8, 22.4],
  [90.6, 22.1],
  [89.1, 21.8],
  [87.6, 21.4],
  [86.8, 20.2],
  [85.2, 19.4],
  [83.4, 17.8],
  [82.2, 16.6],
  [80.9, 15.7],
  [80.2, 13.4],
  [79.9, 11.2],
  [79.2, 10.3],
  [78.2, 8.9],
  [77.6, 8.1],
  [76.8, 8.6],
  [76.2, 10],
  [75.5, 11.9],
  [74.7, 13.2],
  [74, 15],
  [73.4, 16.8],
  [72.9, 19],
  [72.8, 20.5],
  [72.6, 21.4],
  [72.1, 21.1],
  [70.8, 20.8],
  [69.2, 22.1],
  [68.4, 23.5],
  [67.3, 24.1],
  [66.5, 25.4],
  [63.5, 25.3],
  [62, 25.2],
];
const MONSOON_ISLAND = [
  [79.9, 9.8],
  [80.6, 9.4],
  [81.8, 7.5],
  [81.6, 6.2],
  [80.5, 5.95],
  [79.9, 6.8],
  [79.8, 8.2],
];
const MONSOON_HIMALAYA = [
  [70, 35],
  [73, 34],
  [75.5, 32.5],
  [78, 31],
  [80.5, 30],
  [83, 28.8],
  [86, 27.9],
  [89, 27.6],
  [92, 27.9],
  [95, 28.6],
];
const MONSOON_GHATS = [
  [73.7, 20.5],
  [73.6, 18],
  [74, 16],
  [74.6, 13.5],
  [75.6, 11.5],
  [76.8, 9.5],
  [77.3, 8.3],
];
const MONSOON_LON = [62, 98],
  MONSOON_LAT = [3, 34];
const MONSOON_MONTHS = [
  "January",
  "February",
  "March",
  "April",
  "May",
  "June",
  "July",
  "August",
  "September",
  "October",
  "November",
  "December",
];
const monsoonX = (lon) => (lon - 80) * 0.45,
  monsoonZ = (lat) => -(lat - 18.5) * 0.45;
// the west coast of India: where the coast is at each latitude
const monsoonCoast = (lat) => {
  const c = [
    [8.5, 77],
    [10, 76.3],
    [13, 74.8],
    [15.5, 73.8],
    [19, 72.8],
    [21, 72.7],
  ];
  if (lat <= c[0][0]) return c[0][1];
  for (let i = 1; i < c.length; i++)
    if (lat <= c[i][0]) return c[i - 1][1] + ((c[i][1] - c[i - 1][1]) * (lat - c[i - 1][0])) / (c[i][0] - c[i - 1][0]);
  return c[c.length - 1][1];
};
// how much of the summer wind (south-west) and the winter wind (north-east) is blowing, on a day of the year (0 to 365)
const monsoonWeights = (d) => [
  waterSmooth(145, 170, d) * (1 - waterSmooth(250, 285, d)),
  Math.max(1 - waterSmooth(45, 90, d), waterSmooth(300, 340, d)),
];
// the wind at a place as [east, north], in a made-simple picture: the summer wind swings from south-west to north-west
// (it bends to the right as the Earth turns, and the low pressure over the plains pulls it round)
const monsoonWind = (lon, lat, d) => {
  const [ws, ww] = monsoonWeights(d),
    a =
      ((20 + 55 * waterSmooth(72, 90, lon) + 70 * waterSmooth(17, 27, lat) * waterSmooth(80, 88, lon)) * Math.PI) / 180,
    b = ((220 + 15 * (1 - waterSmooth(8, 18, lat))) * Math.PI) / 180;
  return [ws * Math.cos(a) + 0.6 * ww * Math.cos(b), ws * Math.sin(a) + 0.6 * ww * Math.sin(b)];
};
// the average rain, 0 to 1, at a place and day: spreading north as the monsoon arrives and leaving as it withdraws, wet
// on the sea-facing side of the Western Ghats, dry behind them, wet in the north-east hills, and the north-east wind's
// rain on the south-east coast late in the year
const monsoonRain = (lon, lat, d) => {
  const front =
      d < 150 ? -1 : d < 189 ? 8 + ((d - 150) / 39) * 26 : d < 260 ? 40 : d < 288 ? 40 - ((d - 260) / 28) * 32 : -1,
    coast = monsoonCoast(lat),
    ne = waterSmooth(280, 300, d) * (1 - waterSmooth(350, 375, d));
  let r = 0.03;
  if (lat <= front) {
    r = 0.4;
    if (lon >= coast - 0.3 && lon <= coast + 1.6 && lat >= 8.5 && lat <= 21) r = 1;
    else if (lon > coast + 1.6 && lon < coast + 4.2 && lat >= 11 && lat <= 20) r = 0.12;
    else if (lon >= 89.5 && lon <= 96 && lat >= 23.5 && lat <= 28.5) r = 1;
    else if (lon >= 78 && lon <= 92 && lat >= 26 && lat <= 29.5) r = 0.7;
    else if (lon < 74.5 && lat >= 24 && lat <= 30.5) r = 0.06;
  }
  if (lon >= 78.5 && lon <= 81.5 && lat >= 8.5 && lat <= 14) r = Math.max(r, 0.75 * ne);
  return r;
};
// the warmth of the northern plains and of the sea, in °C, by day of the year
const monsoonTemps = (d) => {
  const land = [14, 17, 24, 31, 35, 34, 30, 29, 28, 26, 20, 15],
    sea = [26, 26.5, 28, 29.5, 30, 29, 28, 27.5, 27.5, 28, 27.5, 26.5],
    m = (((d / 30.4 - 0.5) % 12) + 12) % 12,
    i = Math.floor(m),
    f = m - i;
  return [land, sea].map((a) => a[i] * (1 - f) + a[(i + 1) % 12] * f);
};
const monsoonOnLand = (lon, lat) => {
  let inside = false;
  for (const poly of [MONSOON_LAND, MONSOON_ISLAND])
    for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
      const [x1, y1] = poly[i],
        [x2, y2] = poly[j];
      if (y1 > lat !== y2 > lat && lon < ((x2 - x1) * (lat - y1)) / (y2 - y1) + x1) inside = !inside;
    }
  return inside;
};

SIMS["monsoon"] = {
  title: "The monsoon through the year",
  run(S) {
    const { T, scene, camera } = S,
      rnd = heatRand(5),
      dummy = new T.Object3D(),
      col = new T.Color(),
      W = (MONSOON_LON[1] - MONSOON_LON[0]) * 0.45,
      Hh = (MONSOON_LAT[1] - MONSOON_LAT[0]) * 0.45,
      PXW = 576,
      PXH = Math.round((PXW * Hh) / W),
      px = (lon) => ((lon - MONSOON_LON[0]) / (MONSOON_LON[1] - MONSOON_LON[0])) * PXW,
      py = (lat) => ((MONSOON_LAT[1] - lat) / (MONSOON_LAT[1] - MONSOON_LAT[0])) * PXH,
      GX = 72,
      GY = 62,
      NR = 520;
    let day = 197, // the middle of July
      playing = false,
      sayAt = 0;
    S.ambient.intensity = 1.5;
    S.sun.intensity = 1;

    // the map: sea, land (warmer colour when it is hotter) and the rain laid over it
    const cv = document.createElement("canvas"),
      tex = new T.CanvasTexture(cv),
      rainGrid = new Float32Array(GX * GY),
      small = document.createElement("canvas");
    cv.width = PXW;
    cv.height = PXH;
    small.width = GX;
    small.height = GY;
    tex.colorSpace = T.SRGBColorSpace;
    const map = new T.Mesh(new T.PlaneGeometry(W, Hh), new T.MeshStandardMaterial({ map: tex, roughness: 1 }));
    map.rotation.x = -Math.PI / 2;
    scene.add(map);
    const outline = (g, poly) => {
      g.beginPath();
      poly.forEach(([lon, lat], i) => (i ? g.lineTo(px(lon), py(lat)) : g.moveTo(px(lon), py(lat))));
      g.closePath();
    };
    const paintMap = () => {
      const g = cv.getContext("2d"),
        [landT] = monsoonTemps(day);
      g.fillStyle = "#1f6da8";
      g.fillRect(0, 0, PXW, PXH);
      g.fillStyle = `#${col
        .set(0xcfd29a)
        .lerp(new T.Color(0xe8803a), Math.min(1, Math.max(0, (landT - 14) / 22)))
        .getHexString()}`;
      g.strokeStyle = "#f3ead0";
      g.lineWidth = 3;
      for (const poly of [MONSOON_LAND, MONSOON_ISLAND]) {
        outline(g, poly);
        g.fill();
        g.stroke();
      }
      // the rain, where it falls on land
      const sg = small.getContext("2d"),
        img = sg.createImageData(GX, GY);
      for (let j = 0; j < GY; j++)
        for (let i = 0; i < GX; i++) {
          const lon = MONSOON_LON[0] + ((i + 0.5) / GX) * (MONSOON_LON[1] - MONSOON_LON[0]),
            lat = MONSOON_LAT[1] - ((j + 0.5) / GY) * (MONSOON_LAT[1] - MONSOON_LAT[0]),
            r = monsoonRain(lon, lat, day);
          rainGrid[i + GX * j] = r;
          img.data.set([10, 40, 210, Math.round(r > 0.1 ? 90 + r * 150 : 0)], (i + GX * j) * 4);
        }
      sg.putImageData(img, 0, 0);
      g.save();
      outline(g, MONSOON_LAND);
      g.clip();
      g.imageSmoothingEnabled = true;
      g.drawImage(small, 0, 0, PXW, PXH);
      g.restore();
      tex.needsUpdate = true;
    };

    // mountains: the Himalaya in the north and the Western Ghats along the west coast
    const ridge = (list, n, size, color) => {
      const rock = new T.InstancedMesh(
        new T.ConeGeometry(1, 1.6, 7),
        new T.MeshStandardMaterial({ color, roughness: 1 }),
        n,
      );
      for (let i = 0; i < n; i++) {
        const u = (i / (n - 1)) * (list.length - 1),
          a = list[Math.min(list.length - 2, Math.floor(u))],
          b = list[Math.min(list.length - 1, Math.floor(u) + 1)],
          f = u - Math.floor(u),
          sz = size * (0.7 + rnd() * 0.6);
        dummy.position.set(
          monsoonX(a[0] + (b[0] - a[0]) * f) + (rnd() - 0.5) * 0.2,
          0.8 * sz,
          monsoonZ(a[1] + (b[1] - a[1]) * f) + (rnd() - 0.5) * 0.2,
        );
        dummy.scale.set(sz, sz, sz);
        dummy.updateMatrix();
        rock.setMatrixAt(i, dummy.matrix);
      }
      scene.add(rock);
    };
    ridge(MONSOON_HIMALAYA, 34, 0.42, 0xeef2f6);
    ridge(MONSOON_GHATS, 14, 0.2, 0x3f7d3a);

    // arrows for the wind, on a grid over land and sea
    const spots = [];
    for (let lon = 64; lon <= 96; lon += 4) for (let lat = 5; lat <= 33; lat += 4) spots.push([lon, lat]);
    const arrows = new T.InstancedMesh(
      new T.ConeGeometry(0.1, 0.5, 8),
      new T.MeshStandardMaterial({ roughness: 0.6 }),
      spots.length,
    );
    scene.add(arrows);
    const up = new T.Vector3(0, 1, 0),
      dir = new T.Vector3();
    const showWind = (t) => {
      spots.forEach(([lon, lat], i) => {
        const [e, n] = monsoonWind(lon, lat, day),
          sp = Math.hypot(e, n) * (monsoonOnLand(lon, lat) ? 0.7 : 1),
          [ws, ww] = monsoonWeights(day),
          sway = S.calm ? 0 : Math.sin(t * 2 + i) * 0.12;
        dir.set(e, 0, -n);
        if (sp < 0.03) dir.set(0, 1, 0);
        else dir.normalize();
        dummy.position.set(monsoonX(lon) + dir.x * sway, 0.3, monsoonZ(lat) + dir.z * sway);
        dummy.quaternion.setFromUnitVectors(up, dir);
        dummy.scale.setScalar(sp < 0.03 ? 0.001 : 0.5 + 1.1 * Math.min(1, sp));
        dummy.updateMatrix();
        arrows.setMatrixAt(i, dummy.matrix);
        arrows.setColorAt(i, col.set(ws >= ww ? 0x8fd0ff : 0xf0c878));
      });
      arrows.instanceMatrix.needsUpdate = true;
      arrows.instanceColor.needsUpdate = true;
    };

    // rising and sinking air over the land
    const air = [
      [78, 25],
      [83, 21],
      [76, 18],
    ].map(([lon, lat]) => {
      const a = new T.ArrowHelper(
        new T.Vector3(0, 1, 0),
        new T.Vector3(monsoonX(lon), 0.4, monsoonZ(lat)),
        1,
        0xff5a3c,
        0.3,
        0.2,
      );
      scene.add(a);
      return a;
    });
    const airName = S.label("", [monsoonX(80), 2.3, monsoonZ(22)], 0.6),
      monthName = S.label("", [0, 0.2, monsoonZ(35.4)], 0.8),
      tempName = S.label("", [0, 0.2, monsoonZ(1)], 0.7);
    S.label("Arabian Sea", [monsoonX(67), 0.2, monsoonZ(11)], 0.6);
    S.label("Bay of Bengal", [monsoonX(89), 0.2, monsoonZ(12)], 0.6);
    S.label("Indian Ocean", [monsoonX(80), 0.2, monsoonZ(4.5)], 0.6);
    S.label("Himalaya", [monsoonX(88), 1.4, monsoonZ(30.4)], 0.6);
    S.label("Western Ghats", [monsoonX(68.5), 0.6, monsoonZ(17.5)], 0.6);

    // rain drops falling where the rain is
    const rain = new T.Points(
        new T.BufferGeometry(),
        new T.PointsMaterial({ size: 0.12, color: 0x9fd0ff, transparent: true, opacity: 0.95, depthWrite: false }),
      ),
      drops = new Float32Array(NR * 3).fill(999),
      dy = new Float32Array(NR).fill(-1);
    rain.geometry.setAttribute("position", new T.BufferAttribute(drops, 3));
    rain.frustumCulled = false;
    scene.add(rain);
    const fall = (dt) => {
      for (let n = 0; n < NR; n++) {
        if (dy[n] > 0) dy[n] -= 2.2 * dt;
        if (dy[n] <= 0) {
          dy[n] = -1;
          drops.set([999, 999, 999], n * 3);
          for (let tries = 0; tries < 6; tries++) {
            const i = Math.floor(rnd() * GX),
              j = Math.floor(rnd() * GY);
            if (rnd() < rainGrid[i + GX * j] * 0.9 - 0.08) {
              const lon = MONSOON_LON[0] + ((i + rnd()) / GX) * (MONSOON_LON[1] - MONSOON_LON[0]),
                lat = MONSOON_LAT[1] - ((j + rnd()) / GY) * (MONSOON_LAT[1] - MONSOON_LAT[0]);
              if (monsoonOnLand(lon, lat)) {
                dy[n] = rnd() * 1.8;
                drops.set([monsoonX(lon), dy[n], monsoonZ(lat)], n * 3);
                break;
              }
            }
          }
        } else drops[n * 3 + 1] = dy[n];
      }
      rain.geometry.attributes.position.needsUpdate = true;
    };

    const words = () => {
      const [ws, ww] = monsoonWeights(day),
        [landT, seaT] = monsoonTemps(day),
        month = MONSOON_MONTHS[Math.floor((day / 30.4) % 12)],
        front = day < 150 ? 0 : day < 189 ? 8 + ((day - 150) / 39) * 26 : 99,
        reach = front > 30 ? "all across India" : `as far north as about ${Math.round(front)}° N`;
      let main;
      if (ws > 0.6)
        main = `The wind has turned round. It now blows from the south-west across the warm sea, and bends to the right because the Earth is turning. It carries a lot of water. When it meets the Western Ghats it is pushed up, cools, and the water falls as rain on the sea side. The far side stays much drier. ${day < 189 ? `The rain is spreading north: so far ${reach}.` : "The rain has covered most of the land."} In the north-east it bends west along the Ganga plains.`;
      else if (ww > 0.6)
        main = `The land (${Math.round(landT)}°C) is cooler than the sea (${Math.round(seaT)}°C). Cool, dry air sinks over the land and blows out to sea from the north-east. Most of India is dry now. But on its way over the Bay of Bengal this wind picks up water, so the south-east coast (Tamil Nadu, Chennai) gets rain in October to December.`;
      else if (ws > 0.05)
        main = `The monsoon is leaving. The rain moves south and the winds grow weak. Soon the winds will turn the other way.`;
      else
        main = `The land (${Math.round(landT)}°C) warms faster than the sea (${Math.round(seaT)}°C), so air over the land rises (red arrow). Winds are weak and changing, and it is hot and mostly dry. The wet wind has not come yet. It arrives in June, when the belt of rain moves north.`;
      return `${month}. ${main} Blue arrows are wet wind from the sea, tan arrows are dry wind from the land, and blue patches show rain (darker is heavier). (A simple picture. Left out: swirling winds, wet spells and dry breaks, different dates each year, the part played by the Himalaya, Tibet and the Pacific. Scientists still discuss whether the monsoon is just a giant sea breeze. Many also point to the moving belt of rain.)`;
    };
    const update = () => {
      paintMap();
      const [landT, seaT] = monsoonTemps(day),
        diff = landT - seaT;
      air.forEach((a) => {
        a.setDirection(new T.Vector3(0, diff >= 0 ? 1 : -1, 0));
        a.position.y = diff >= 0 ? 0.4 : 1.7;
        a.setLength(Math.max(0.3, Math.abs(diff) / 7), 0.3, 0.2);
        a.setColor(diff >= 0 ? 0xff5a3c : 0x4a8cff);
      });
      airName.userData.set(diff >= 0 ? "Warm air rises" : "Cool air sinks");
      monthName.userData.set(MONSOON_MONTHS[Math.floor((day / 30.4) % 12)]);
      tempName.userData.set(`Land ${Math.round(landT)}°C · Sea ${Math.round(seaT)}°C`);
      showWind(0);
      S.say(words());
    };

    const slider = S.slider("Time of year", [0, 12, day / 30.4, 0.05], " months from 1 Jan", (v) => {
      day = v * 30.4;
      update();
    });
    S.buttons([
      ["Hot season", () => slider.set(4.5)],
      ["Monsoon", () => slider.set(6.8)],
      ["Winter", () => slider.set(0.7)],
    ]);
    S.buttons([
      [
        "▶ Play the year",
        (bt) => {
          playing = !playing;
          bt.textContent = playing ? "⏸ Pause" : "▶ Play the year";
        },
      ],
    ]);
    camera.position.set(0, 12, 10.5);
    S.orbit.target.set(0, 0, 0.4);
    S.orbit.minDistance = 7;
    S.orbit.maxDistance = 24;
    for (let i = 0; i < 40; i++) fall(0.2);
    S.frame((dt, t) => {
      if (!S.calm) {
        if (playing) slider.set((day / 30.4 + dt * 0.6) % 12);
        fall(dt);
        showWind(t);
      }
      if (t > sayAt) {
        sayAt = t + 1;
        S.say(words());
      }
    });
  },
};
