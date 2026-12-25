/* 3D scenes about colour, light as a wave, magnets in materials, magnets and electricity, and the Earth as a magnet
   (list: app/content/3d_sims/batch06.md). Engine and the way a scene is written: 12-sim-engine.js.
   Pieces borrowed from other scene files: the ray maths and beams (12-sims-light.js), waveClock and waveColour
   (12-sims-waves.js), the field helpers mag* (12-sims-magnets.js), earthSkin and onEarth (12-sims-seasons.js). */

// a colour given as [red, green, blue] from 0 to 1, as it looks on a screen
const colourSrgb = (T, [r, g, b]) => new T.Color().setRGB(r, g, b, T.SRGBColorSpace);
// the name of a colour mix, from which of the three lights it holds (bits: red 4, green 2, blue 1)
const COLOUR_LIGHT_NAMES = [
  "nearly black",
  "blue",
  "green",
  "blue-green (cyan)",
  "red",
  "pink-purple (magenta)",
  "yellow",
  "white",
];
const colourLightName = ([r, g, b]) => {
  const m = Math.max(r, g, b);
  return COLOUR_LIGHT_NAMES[m < 0.18 ? 0 : (r / m > 0.55 ? 4 : 0) | (g / m > 0.55 ? 2 : 0) | (b / m > 0.55 ? 1 : 0)];
};
// the name of a paint colour, from its hue and how light it is
const colourPaintName = ([r, g, b]) => {
  const hi = Math.max(r, g, b),
    lo = Math.min(r, g, b),
    l = (hi + lo) / 2,
    d = hi - lo;
  if (hi < 0.2) return "nearly black";
  const dark = l < 0.3 ? "dark " : l > 0.75 ? "light " : "";
  if (d < 0.12) return l > 0.8 ? "white" : l < 0.3 ? "nearly black" : "grey";
  let h = hi === r ? ((g - b) / d + 6) % 6 : hi === g ? (b - r) / d + 2 : (r - g) / d + 4;
  h *= 60;
  const name =
    h < 15 || h >= 345
      ? "red"
      : h < 40
        ? "orange"
        : h < 70
          ? "yellow"
          : h < 165
            ? "green"
            : h < 200
              ? "blue-green"
              : h < 255
                ? "blue"
                : h < 290
                  ? "purple"
                  : "pink-purple";
  return (name === "orange" && l < 0.4 ? "brown" : dark + name).trim();
};
// the words that name an on-screen button as the one now chosen
const colourPick = (buttons, k) =>
  buttons.forEach((b, i) => (b.textContent = (i === k ? "● " : "") + b.textContent.replace(/^● /, "")));

const TORCHES = [
  { name: "Red", rgb: [1, 0, 0], hex: 0xff3a30, aim: [-0.85, -0.5] },
  { name: "Green", rgb: [0, 1, 0], hex: 0x30e060, aim: [0.85, -0.5] },
  { name: "Blue", rgb: [0, 0, 1], hex: 0x3a6dff, aim: [0, 0.95] },
];
const WALLS = [
  ["White", [0.95, 0.95, 0.95]],
  ["Red paper", [0.85, 0.08, 0.08]],
  ["Green paper", [0.08, 0.7, 0.12]],
  ["Blue paper", [0.08, 0.12, 0.85]],
];
SIMS["colour-torches"] = {
  title: "Torches on a wall",
  run(S) {
    const { T, scene, camera } = S;
    S.gl.shadowMap.enabled = true;
    S.sun.visible = false;
    S.ambient.intensity = 0.07;
    camera.position.set(0, 4.6, 14.5);
    S.orbit.target.set(0, 2.3, 1.5);
    Object.assign(S.orbit, {
      minDistance: 8,
      maxDistance: 20,
      minAzimuthAngle: -0.8,
      maxAzimuthAngle: 0.8,
      maxPolarAngle: 1.75,
    });
    const wallMat = new T.MeshStandardMaterial({ roughness: 1 }),
      wall = new T.Mesh(new T.PlaneGeometry(10.5, 5.4), wallMat),
      floor = new T.Mesh(new T.PlaneGeometry(10.5, 9), new T.MeshStandardMaterial({ color: 0x1d1f2b, roughness: 1 }));
    wall.position.set(0, 2.8, 0);
    wall.receiveShadow = true;
    floor.rotation.x = -Math.PI / 2;
    floor.position.set(0, 0, 4.5);
    scene.add(wall, floor);
    // the pencil, standing in front of the wall
    const pencil = new T.Group(),
      wood = new T.MeshStandardMaterial({ color: 0xf1e7cf, roughness: 0.8 }),
      shaft = new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 2.6, 16), wood),
      tip = new T.Mesh(new T.ConeGeometry(0.12, 0.4, 16), wood);
    shaft.position.y = 1.3;
    tip.position.y = 2.8;
    shaft.castShadow = tip.castShadow = true;
    pencil.add(shaft, tip);
    scene.add(pencil);
    // three torches and the light each one throws (a spot light of that colour; lights add up on the wall)
    const lights = TORCHES.map((t, i) => {
      const x = [-2.4, 2.4, 0][i],
        lamp = new T.SpotLight(new T.Color(...t.rgb), 3, 0, 0.45, 0.5, 0),
        body = new T.Group(),
        tube = new T.Mesh(new T.CylinderGeometry(0.2, 0.26, 1, 16), new T.MeshStandardMaterial({ color: 0x9aa3b8 })),
        glow = new T.Mesh(new T.CircleGeometry(0.2, 16), new T.MeshBasicMaterial({ color: t.hex }));
      lamp.position.set(x, 1.1, 4.8);
      lamp.castShadow = true;
      lamp.shadow.mapSize.set(1024, 1024);
      lamp.shadow.camera.near = 1;
      lamp.shadow.camera.far = 16;
      lamp.shadow.bias = -0.0004;
      lamp.shadow.radius = 3;
      scene.add(lamp, lamp.target);
      tube.rotation.x = Math.PI / 2;
      glow.position.z = -0.52;
      glow.rotation.y = Math.PI;
      body.add(tube, glow);
      body.position.set(x, 1.1, 5.3);
      body.rotation.y = 0;
      scene.add(body);
      chemName(S, `${t.name} torch`, [x, 0.3, 5.3], 0.38);
      return lamp;
    });
    // what the eye's three kinds of colour sensor get from the lit spot
    const panel = new T.Group(),
      bars = TORCHES.map((t, i) => {
        const b = new T.Mesh(new T.BoxGeometry(0.4, 1, 0.1), new T.MeshBasicMaterial({ color: t.hex }));
        b.position.x = (i - 1) * 0.6;
        return b;
      }),
      back = new T.Mesh(new T.PlaneGeometry(2.3, 2.1), new T.MeshBasicMaterial({ color: 0x0a0d18 }));
    back.position.z = 0.02;
    panel.add(back, ...bars);
    panel.position.set(3.7, 1.5, 0.06);
    chemName(S, "Eye sensors", [3.7, 2.85, 0.2], 0.38);
    chemName(S, "red · green · blue", [3.7, 0.2, 0.2], 0.38);
    scene.add(panel);
    const wallTag = chemName(S, "Wall: Green paper", [-3.3, 5.0, 0.1], 0.38),
      pencilTag = chemName(S, "Pencil", [0, 3.4, 2.2], 0.38);
    chemName(S, "Pencil shadows", [0, 0.5, 0.1], 0.38);
    chemName(S, "Light spots", [0, 4.9, 0.1], 0.38);
    let spread = 1.3,
      wallK = 0;
    const lit = [true, true, false],
      aim = () => {
        lights.forEach((l, i) =>
          l.target.position.set(TORCHES[i].aim[0] * spread, 2.5 + TORCHES[i].aim[1] * spread, 0),
        );
      },
      tell = () => {
        const albedo = WALLS[wallK][1],
          on = TORCHES.filter((t, i) => lit[i]),
          seen = [0, 1, 2].map((c) =>
            Math.min(
              1,
              on.reduce((s, t) => s + t.rgb[c] * albedo[c] * 0.95, 0),
            ),
          );
        bars.forEach((b, i) => {
          b.scale.y = Math.max(0.04, seen[i] * 1.2);
          b.position.y = -0.6 + b.scale.y / 2;
        });
        const names = on.map((t) => t.name.toLowerCase()),
          one = on.length === 1,
          first = !on.length
            ? "All the torches are off, so the wall is dark: no light, no colour."
            : `Where ${names.join(" and ")} light ${one ? "falls" : "meet"} on the ${WALLS[wallK][0].toLowerCase()}, the wall looks ${colourLightName(seen)}.`,
          has = (n) => names.includes(n),
          yellow = has("red") && has("green") && !has("blue") && !wallK,
          why =
            wallK && on.length
              ? "Coloured paper sends back only its own colour, so other lights look dark on it."
              : on.length === 3
                ? "Red, green and blue light together make white."
                : yellow
                  ? "No yellow light here: your eye's red and green sensors both fire, and your brain says yellow."
                  : on.length === 2
                    ? "Lights add up, so two together make a new, brighter colour."
                    : on.length
                      ? "One torch, one colour."
                      : "Switch a torch on.",
          shadows = on.length > 1 && !yellow && !wallK ? " Pencil shadows take the other torches' colours." : "";
        chemRename(wallTag, `Wall: ${WALLS[wallK][0]}`);
        S.say(`${first} ${why}${shadows}`);
      },
      walls = S.buttons(
        WALLS.map(([name], k) => [
          name,
          () => {
            wallK = k;
            wallMat.color.setRGB(...WALLS[k][1], T.SRGBColorSpace);
            colourPick(walls, k);
            tell();
          },
        ]),
      );
    TORCHES.forEach((t, i) =>
      S.toggle(`${t.name} torch`, lit[i], (on) => {
        lit[i] = on;
        lights[i].visible = on;
        tell();
      }),
    );
    S.slider("Spread the torches", [0, 2.4, 1.3, 0.1], "", (v) => {
      spread = v;
      aim();
    });
    S.slider("Move the pencil back", [0.6, 4.2, 2.2, 0.1], "", (v) => {
      pencil.position.set(0, 0, v);
      pencilTag.position.z = v;
    });
    walls[0].click();
    life4Lift(S);
  },
};

// paints: how much of each colour of light a paint sends back (1 = all of it, 0 = none); a mix sends back what every
// paint in it sends back, and a thicker or longer-mixed layer soaks up more
const PAINT_SETS = [
  {
    pots: [
      ["Red", [0.9, 0.1, 0.2]],
      ["Yellow", [0.98, 0.85, 0.1]],
      ["Blue", [0.2, 0.3, 0.9]],
    ],
    start: [0, 2, 2],
    note: "Paint does not make light: it soaks some colours out of white light and sends back the rest.",
  },
  {
    pots: [
      ["Cyan", [0.08, 0.72, 0.92]],
      ["Magenta", [0.85, 0.1, 0.55]],
      ["Yellow", [0.98, 0.9, 0.08]],
    ],
    start: [2, 0, 2],
    note: "Printers use these. Cyan soaks up red light, magenta green, yellow blue.",
  },
];
const paintMix = (set, drops, thick) => {
  const total = drops.reduce((a, b) => a + b, 0),
    kinds = drops.filter((d) => d).length,
    dim = 0.97 * 0.85 ** Math.max(0, kinds - 1);
  return [0, 1, 2].map((c) =>
    total ? dim * set.pots.reduce((m, [, rgb], i) => m * rgb[c] ** ((thick * drops[i]) / total), 1) : 0.97,
  );
};
SIMS["colour-paint"] = {
  title: "Paint pots",
  run(S) {
    const { T, scene, camera } = S;
    camera.position.set(0, 8.2, 10);
    S.orbit.target.set(0, 0.8, -0.4);
    Object.assign(S.orbit, { minDistance: 7, maxDistance: 18, maxPolarAngle: 1.45 });
    S.sun.position.set(3, 9, 5);
    const table = new T.Mesh(
        new T.BoxGeometry(11, 0.3, 7),
        new T.MeshStandardMaterial({ color: 0x3b2f2a, roughness: 0.9 }),
      ),
      dish = new T.Mesh(
        new T.CylinderGeometry(1.7, 1.5, 0.3, 40),
        new T.MeshStandardMaterial({ color: 0xf2f2f2, roughness: 0.4 }),
      ),
      liquid = new T.Mesh(new T.CircleGeometry(1.45, 40), new T.MeshBasicMaterial({ color: 0xffffff })),
      spoon = new T.Group(),
      handle = new T.Mesh(new T.BoxGeometry(1.5, 0.07, 0.1), new T.MeshStandardMaterial({ color: 0xc8a165 })),
      bowl = new T.Mesh(new T.CircleGeometry(0.22, 16), new T.MeshStandardMaterial({ color: 0xc8a165 }));
    table.position.y = -0.15;
    dish.position.set(0, 0.15, 0.9);
    liquid.rotation.x = -Math.PI / 2;
    liquid.position.set(0, 0.31, 0.9);
    handle.position.x = 0.7;
    bowl.rotation.x = -Math.PI / 2;
    bowl.position.x = -0.1;
    spoon.add(handle, bowl);
    spoon.position.set(0, 0.45, 0.9);
    spoon.visible = false;
    scene.add(table, dish, liquid, spoon);
    // the three pots at the back
    const pots = [-2.8, 0, 2.8].map((x) => {
        const pot = new T.Mesh(
            new T.CylinderGeometry(0.7, 0.58, 1, 24),
            new T.MeshStandardMaterial({ roughness: 0.5 }),
          ),
          lip = new T.Mesh(new T.TorusGeometry(0.7, 0.07, 8, 24), new T.MeshStandardMaterial({ color: 0xe9e9ef }));
        pot.position.set(x, 0.5, -2.2);
        lip.rotation.x = Math.PI / 2;
        lip.position.set(x, 1, -2.2);
        scene.add(pot, lip);
        return { pot, label: chemName(S, "Yellow", [x, 1.9, -2.2], 0.55) };
      }),
      // the way light goes: white light in, some colours soaked up, the rest sent to the eye
      path = new T.Group(),
      into = new T.ArrowHelper(
        new T.Vector3(1, -0.65, 0).normalize(),
        new T.Vector3(-3.7, 3.2, 0.9),
        4.4,
        0xffffff,
        0.45,
        0.3,
      ),
      back = [0xff4a4a, 0x40e070, 0x5a8bff].map((c, i) => {
        const a = new T.ArrowHelper(
          new T.Vector3(0.75, 0.55, 0),
          new T.Vector3(0.6, 0.6, 0.9 + (i - 1) * 0.5),
          3,
          c,
          0.35,
          0.25,
        );
        path.add(a);
        return a;
      }),
      eye = new T.Mesh(new T.SphereGeometry(0.4, 20, 14), new T.MeshStandardMaterial({ color: 0xffffff }));
    eye.position.set(3, 2.7, 0.9);
    path.add(into, eye);
    scene.add(path);
    const pathTags = [
        chemName(S, "White light", [-2.9, 3.9, 0.9], 0.45),
        chemName(S, "Your eye", [3, 3.5, 0.9], 0.45),
        chemName(S, "Colours sent back", [2.2, 1.0, 1.4], 0.45),
      ],
      spoonTag = chemName(S, "Spoon", [0, 1.3, 0.9], 0.5),
      dropTag = chemName(S, "Paint drop", [0, 0, 0], 0.5);
    chemName(S, "Mixing dish", [-2.9, 0.6, 2.4], 0.4);
    spoonTag.visible = dropTag.visible = false;
    // a falling drop
    const drops = [];
    let set = 0,
      thick = 1,
      stir = 0,
      showPath = false;
    const n = [0, 0, 0],
      paint = () => {
        const rgb = paintMix(PAINT_SETS[set], n, thick);
        liquid.material.color.setRGB(...rgb, T.SRGBColorSpace);
        liquid.scale.setScalar(0.35 + 0.65 * Math.min(1, n.reduce((a, b) => a + b, 0) / 6));
        back.forEach((a, i) => {
          const len = 0.2 + 3.4 * rgb[i];
          a.setLength(len, Math.min(0.35, len * 0.6), 0.25);
        });
        return rgb;
      },
      tell = () => {
        const rgb = paint(),
          used = PAINT_SETS[set].pots.filter((p, i) => n[i]).map(([name]) => name),
          soaked = ["red", "green", "blue"].filter((c, i) => rgb[i] < 0.35),
          kept = ["red", "green", "blue"].filter((c, i) => rgb[i] >= 0.35),
          mixed = used.length > 1,
          first = !used.length
            ? "The dish is clean. Tap a button to add a drop."
            : used.length === 3
              ? `All three together make ${colourPaintName(rgb)}, a dark muddy colour.`
              : mixed
                ? `${used.join(" and ")} make ${colourPaintName(rgb)}, darker than the paints you began with.`
                : `${used[0]} paint on its own looks ${colourPaintName(rgb)}.`,
          second = showPath
            ? `It soaks up ${soaked.join(" and ") || "only a little"} light and sends back ${kept.join(" and ") || "almost nothing"}.`
            : PAINT_SETS[set].note;
        S.say(`${first} ${second}`);
      };
    S.frame((dt) => {
      for (let k = drops.length - 1; k >= 0; k--) {
        const d = drops[k];
        d.t += dt / 0.45;
        d.mesh.position.set(d.x * (1 - d.t), 1.6 - 1.2 * d.t * d.t - 0.1, -2.2 + 3.1 * d.t);
        dropTag.position.set(d.mesh.position.x, d.mesh.position.y + 0.6, d.mesh.position.z);
        if (d.t >= 1) {
          scene.remove(d.mesh);
          drops.splice(k, 1);
          n[d.i]++;
          tell();
        }
      }
      dropTag.visible = drops.length > 0;
      if (stir > 0) {
        stir -= dt;
        spoon.rotation.y += dt * 5;
        spoon.visible = spoonTag.visible = stir > 0;
      }
    });
    const tabs = S.buttons(
        PAINT_SETS.map((s, k) => [
          k ? "Printer inks" : "School paints",
          () => {
            set = k;
            n.splice(0, 3, ...PAINT_SETS[k].start);
            colourPick(tabs, k);
            pots.forEach((p, i) => {
              const [name, rgb] = PAINT_SETS[k].pots[i];
              p.pot.material.color.setRGB(...rgb, T.SRGBColorSpace);
              chemRename(p.label, name);
              adds[i].textContent = `+ ${name}`;
            });
            tell();
          },
        ]),
      ),
      adds = S.buttons(
        [0, 1, 2].map((i) => [
          "+",
          () => {
            const [, rgb] = PAINT_SETS[set].pots[i];
            if (S.calm) return n[i]++, tell();
            const mesh = new T.Mesh(
              new T.SphereGeometry(0.16, 12, 10),
              new T.MeshBasicMaterial({ color: colourSrgb(T, rgb) }),
            );
            scene.add(mesh);
            drops.push({ mesh, i, t: 0, x: [-2.8, 0, 2.8][i] });
          },
        ]),
      );
    S.buttons([
      [
        "Clean dish",
        () => {
          n.fill(0);
          tell();
        },
      ],
      [
        "Try to unmix",
        () => {
          stir = S.calm ? 0 : 1.6;
          tell();
          S.say("Stirred the other way: still the same colour. Mixed paint cannot be unmixed. Use fresh paint.");
        },
      ],
    ]);
    S.toggle("What the paint does to light", false, (on) => {
      showPath = on;
      path.visible = on;
      pathTags.forEach((t) => (t.visible = on));
      tell();
    });
    S.slider("How thick the paint is", [0.5, 2, 1, 0.1], "", (v) => {
      thick = v;
      tell();
    });
    tabs[0].click();
    life4Lift(S);
  },
};

// how much glass or water bends light of wavelength nm (Cauchy's rule: n = A + B / nm²): shorter waves bend more
const colourBend = (water, nm) => (water ? 1.3245 + 2800 / (nm * nm) : 1.5 + 4000 / (nm * nm));
const COLOUR_WAVES = Array.from({ length: 25 }, (_, k) => 400 + k * 12.5); // violet to red, in nanometres
SIMS["colour-prism"] = {
  title: "Sunlight and a prism",
  run(S) {
    const { T, scene } = S,
      C = [-1.4, 1.9],
      SIDE = 2.8,
      SCREEN = 4.3,
      R = SIDE / Math.sqrt(3);
    rayBench(S, [0, 0.2], 13.5);
    // the prism: a glass triangle, turned by the child
    const corner = (a) => [R * Math.cos(a), R * Math.sin(a)],
      shape = new T.Shape(),
      angles = [90, 210, 330].map((a) => (a * Math.PI) / 180);
    angles.forEach((a, i) => (i ? shape.lineTo(...corner(a)) : shape.moveTo(...corner(a))));
    shape.closePath();
    const body = new T.Mesh(
        new T.ExtrudeGeometry(shape, { depth: 0.5, bevelEnabled: false }),
        new T.MeshStandardMaterial({ color: 0x9fd4ff, transparent: true, opacity: 0.4, roughness: 0.1 }),
      ),
      edge = new T.LineSegments(new T.EdgesGeometry(body.geometry), new T.LineBasicMaterial({ color: 0xdff2ff })),
      prism = new T.Group(),
      screen = new T.Mesh(new T.BoxGeometry(0.15, 6.4, 0.3), new T.MeshStandardMaterial({ color: 0xdfe4f2 })),
      white = rayBeam(S, 0xffffff, { width: 0.08 }),
      beams = COLOUR_WAVES.map((nm) => rayBeam(S, colourSrgb(T, waveColour(nm)), { width: 0.05 })),
      spots = COLOUR_WAVES.map((nm) => {
        const m = new T.Mesh(
          new T.BoxGeometry(0.1, 0.16, 0.34),
          new T.MeshBasicMaterial({ color: colourSrgb(T, waveColour(nm)) }),
        );
        m.position.x = SCREEN - 0.02;
        scene.add(m);
        return m;
      });
    body.material.depthWrite = false;
    body.position.z = -0.25;
    edge.position.z = -0.25;
    prism.add(body, edge);
    prism.position.set(C[0], C[1], 0);
    screen.position.set(SCREEN + 0.12, 0, -0.1);
    scene.add(prism, screen);
    const start = [-5, 1.95],
      violet = chemName(S, "violet", [SCREEN - 0.9, 0, 0.3], 0.55),
      red = chemName(S, "red", [SCREEN - 0.9, 0, 0.3], 0.55),
      prismTag = chemName(S, "Glass prism", [C[0], 0.45, 0.3], 0.55);
    chemName(S, "White sunlight", [-3.9, 2.7, 0.3], 0.55);
    chemName(S, "Screen", [SCREEN + 0.12, 3.7, 0.3], 0.55);
    let turn = 0,
      spread = 3,
      water = false;
    const draw = () => {
      const a = (turn * Math.PI) / 180,
        tri = angles.map((t) => corner(t + a).map((c, k) => c + C[k])),
        edges = tri.map((p, i) => [p, tri[(i + 1) % 3]]),
        first = (p, d) =>
          edges.reduce((best, [u, v], k) => {
            const h = rayHit(p, d, u, v);
            return h && (!best || h.t < best.t) ? { ...h, k, u, v } : best;
          }, null),
        outward = ({ u, v }) => {
          const l = Math.hypot(v[0] - u[0], v[1] - u[1]);
          return [(v[1] - u[1]) / l, -(v[0] - u[0]) / l];
        },
        mid = colourBend(water, 550);
      prism.rotation.z = a;
      let any = false,
        bend = false;
      const ends = [];
      COLOUR_WAVES.forEach((nm, i) => {
        const n = mid + spread * (colourBend(water, nm) - mid),
          d0 = [1, 0],
          h1 = first(start, d0);
        let pts = [start],
          out = null;
        if (h1) {
          const p1 = [start[0] + h1.t, start[1]],
            d1 = rayRefract(d0, outward(h1), 1, n);
          pts.push(p1);
          const h2 = first([p1[0] + d1[0] * 1e-4, p1[1] + d1[1] * 1e-4], d1);
          if (h2) {
            const p2 = [p1[0] + d1[0] * (h2.t + 1e-4), p1[1] + d1[1] * (h2.t + 1e-4)],
              no = outward(h2),
              d2 = rayRefract(d1, [-no[0], -no[1]], n, 1);
            pts.push(p2);
            if (d2) {
              const t = d2[0] > 0.05 ? (SCREEN - p2[0]) / d2[0] : 3;
              out = [p2[0] + d2[0] * t, p2[1] + d2[1] * t];
              pts.push(out);
              ends.push([nm, out]);
            } else bend = true;
          }
        } else pts.push([SCREEN, start[1]]);
        beams[i].set(pts, 0.9);
        spots[i].visible = !!out && out[0] >= SCREEN - 0.05 && Math.abs(out[1]) < 3.3;
        if (spots[i].visible) (spots[i].position.y = out[1]), (any = true);
        if (!h1) spots[i].visible = false;
      });
      const h0 = first(start, [1, 0]);
      white.set([start, h0 ? [start[0] + h0.t, start[1]] : [SCREEN, start[1]]], 1);
      const [lo, hi] = [ends[0], ends[ends.length - 1]];
      violet.visible = red.visible = !!lo && any;
      if (lo && any)
        (violet.position.y = lo[1][1] + (lo[1][1] > hi[1][1] ? 0.5 : -0.5)),
          (red.position.y = hi[1][1] + (lo[1][1] > hi[1][1] ? -0.5 : 0.5));
      return { any, bend, bigger: lo && hi ? Math.abs(lo[1][1] - hi[1][1]) : 0 };
    };
    const tell = () => {
      const state = draw();
      chemRename(prismTag, water ? "Water prism" : "Glass prism");
      S.say(
        state.any
          ? `Sunlight is all the colours mixed. ${water ? "Water" : "Glass"} bends violet most and red least, so they spread. ${spread === 1 ? "This is as in real " + (water ? "water." : "glass.") : "Spread turned up " + spread + " times: real " + (water ? "water" : "glass") + " spreads less."}`
          : "At this angle the light cannot leave the second side. It bounces back inside, as in a diamond. Turn the prism back.",
      );
    };
    S.slider("Turn the prism", [-45, 15, -18, 1], "°", (v) => ((turn = v), tell()));
    S.slider("How much it spreads the colours", [1, 6, 3, 0.5], "×", (v) => ((spread = v), tell()));
    S.toggle("Water instead of glass", false, (on) => ((water = on), tell()));
    life4Lift(S);
  },
};

// a ray of sunlight (going right, at height b above the middle of a round raindrop of radius 1) that goes in, bounces
// `bounces` times off the back inside, and comes out: the corners of its path and the direction it leaves in
const dropRay = (b, n, bounces) => {
  let p = [-Math.sqrt(1 - b * b), b],
    d = rayRefract([1, 0], p, 1, n);
  const pts = [[-3.2, b], p];
  for (let k = 0; k <= bounces; k++) {
    const t = -2 * rayDot(p, d);
    p = [p[0] + d[0] * t, p[1] + d[1] * t];
    pts.push(p);
    if (k < bounces) d = rayReflect(d, p);
  }
  d = rayRefract(d, [-p[0], -p[1]], n, 1);
  return d && { pts, d };
};
// the angle (in degrees) between that leaving direction and the way straight away from the Sun, and the same ray with the
// path drawn so that the light goes down to the viewer. The rainbow ray of a colour is the one where this angle stops growing
// (one bounce) or stops shrinking (two bounces): rays near it pile up and make the bright colour.
const dropAngle = (r) => (Math.atan2(Math.abs(r.d[1]), -r.d[0]) * 180) / Math.PI;
const dropRainbow = (nm, bounces) => {
  const n = colourBend(true, nm);
  let best = null;
  for (let b = 0.3; b < 0.999; b += 0.001) {
    const r = dropRay(b, n, bounces);
    if (!r) continue;
    const a = dropAngle(r);
    if (!best || (bounces === 1 ? a > best.a : a < best.a)) best = { a, r };
  }
  const flip = best.r.d[1] > 0 ? -1 : 1; // draw it mirrored so the light always leaves going down
  return { a: best.a, pts: best.r.pts.map(([x, y]) => [x, y * flip]), d: [best.r.d[0], best.r.d[1] * flip] };
};
const RAIN_WAVES = [400, 430, 470, 510, 560, 600, 650, 700];
const rainColourName = (nm) =>
  nm < 430 ? "violet" : nm < 480 ? "blue" : nm < 540 ? "green" : nm < 585 ? "yellow" : nm < 625 ? "orange" : "red";
SIMS["colour-rainbow"] = {
  title: "A rainbow in a raindrop",
  run(S) {
    const { T, scene } = S,
      DC = [1.6, 1.3],
      RD = 1.7,
      rays = [1, 2].map((k) => RAIN_WAVES.map((nm) => dropRainbow(nm, k)));
    rayBench(S, [0, 0.4], 17);
    S.orbit.maxDistance = 22;
    const world = ([x, y]) => [DC[0] + RD * x, DC[1] + RD * y],
      drop = new T.Mesh(
        new T.CircleGeometry(RD, 48),
        new T.MeshStandardMaterial({ color: 0x7fc4ff, transparent: true, opacity: 0.35, roughness: 0.1 }),
      ),
      rim = new T.Mesh(new T.RingGeometry(RD - 0.04, RD, 48), new T.MeshBasicMaterial({ color: 0xcfeaff })),
      beams = RAIN_WAVES.map((nm) => rayBeam(S, colourSrgb(T, waveColour(nm)), { width: 0.045 })),
      sunBeam = rayBeam(S, 0xffffff, { width: 0.08 }),
      line = rayBeam(S, 0x9fb2d8, { width: 0.03 }),
      arc = rayBeam(S, 0xf2c14e, { width: 0.05 }),
      eye = new T.Group(),
      swatch = new T.Mesh(new T.CircleGeometry(0.42, 24), new T.MeshBasicMaterial({ color: 0x777777 })),
      angleName = chemName(S, "Angle 41.9°", [0, 0, 0.3], 0.45),
      seeName = chemName(S, "You see: yellow", [0, 0, 0.3], 0.45),
      eyeName = chemName(S, "Eye (drawn close)", [0, 0, 0.3], 0.45),
      rayName = chemName(S, "Coloured rays", [0, 0, 0.3], 0.45);
    drop.position.set(DC[0], DC[1], -0.1);
    rim.position.set(DC[0], DC[1], -0.05);
    drop.material.depthWrite = false;
    const white = new T.Mesh(new T.CircleGeometry(0.4, 24), new T.MeshBasicMaterial({ color: 0xffffff })),
      pupil = new T.Mesh(new T.CircleGeometry(0.17, 16), new T.MeshBasicMaterial({ color: 0x151a2c }));
    white.scale.x = 1.3;
    pupil.position.set(-0.12, 0, 0.02);
    eye.add(white, pupil);
    eye.position.z = 0.15;
    scene.add(drop, rim, eye, swatch);
    const sun = new T.Mesh(new T.CircleGeometry(0.5, 24), new T.MeshBasicMaterial({ color: 0xffc83d }));
    sun.position.set(-4.7, DC[1] + RD * 0.86, 0.1);
    const sunName = chemName(S, "Sun", [-4.7, DC[1] + RD * 0.86 + 0.9, 0.3], 0.45),
      beamName = chemName(S, "Sunlight", [-2.2, 0, 0.3], 0.45);
    scene.add(sun);
    chemName(S, "Raindrop", [DC[0], DC[1] + RD + 0.6, 0.3], 0.45);
    chemName(S, "Away from Sun", [DC[0] - 3.6, DC[1] + 0.4, 0.3], 0.4);
    let bounces = 1,
      look = 41.9,
      numbers = false;
    const tell = () => {
      const set = rays[bounces - 1],
        low = Math.min(set[0].a, set[7].a),
        high = Math.max(set[0].a, set[7].a),
        al = (look * Math.PI) / 180,
        dir = [-Math.cos(al), -Math.sin(al)],
        // which colour leaves at this angle: between two of the rays we drew
        f = set.findIndex(
          (r, i) => i < 7 && look >= Math.min(r.a, set[i + 1].a) && look <= Math.max(r.a, set[i + 1].a),
        ),
        near = set.reduce((m, r, i) => (Math.abs(r.a - look) < Math.abs(set[m].a - look) ? i : m), 0),
        nm =
          f < 0
            ? 0
            : RAIN_WAVES[f] + ((RAIN_WAVES[f + 1] - RAIN_WAVES[f]) * (look - set[f].a)) / (set[f + 1].a - set[f].a),
        inside = bounces === 1 ? look < low : look > high,
        exit = world(set[near].pts[set[near].pts.length - 1]),
        eyeAt = [exit[0] + dir[0] * 3.4, exit[1] + dir[1] * 3.4];
      sunBeam.set(set[3].pts.slice(0, 2).map(world), 1);
      sun.position.y = world(set[3].pts[0])[1];
      sunName.position.y = sun.position.y + 0.9;
      beamName.position.y = sun.position.y + 0.5;
      beams.forEach((bm, i) => {
        const r = set[i],
          pts = r.pts.map(world),
          end = pts[pts.length - 1];
        bm.set([...pts, [end[0] + r.d[0] * 7, end[1] + r.d[1] * 7]], f >= 0 && (i === f || i === f + 1) ? 1 : 0.45);
      });
      eye.position.set(eyeAt[0], eyeAt[1], 0.15);
      eye.rotation.z = Math.atan2(dir[1], dir[0]) + Math.PI;
      swatch.position.set(eyeAt[0] + 1.05, eyeAt[1] + 0.15, 0.2);
      swatch.material.color.setRGB(
        ...(f >= 0 ? waveColour(nm) : inside ? [0.85, 0.88, 0.95] : [0.08, 0.1, 0.16]),
        T.SRGBColorSpace,
      );
      seeName.position.set(eyeAt[0] + 1.7, eyeAt[1] - 0.5, 0.3);
      eyeName.position.set(eyeAt[0] - 1.9, eyeAt[1] - 0.5, 0.3);
      rayName.position.set((exit[0] + eyeAt[0]) / 2 + 1.7, (exit[1] + eyeAt[1]) / 2 + 0.5, 0.3);
      chemRename(seeName, `You see: ${f >= 0 ? rainColourName(nm) : inside ? "pale light" : "nothing"}`);
      // the line straight away from the Sun, and the angle between it and where the viewer looks
      line.segs(rayDash(DC, [DC[0] - 6.2, DC[1]]), 0.8);
      const a = rayArc(DC, [-1, 0], dir, 2.3, 1);
      arc.set(a.pts, 1);
      angleName.position.set(a.name[0] - 1.2, a.name[1] - 0.1, 0.3);
      chemRename(angleName, numbers ? `Angle ${look}°` : "Angle you look");
      S.say(
        `${f >= 0 ? `Looking at a raindrop this high in the sky, you see ${rainColourName(nm)} light.` : inside ? "From a raindrop here you see only pale light, all colours mixed." : "From a raindrop here no coloured light comes to you."} ${bounces === 1 ? "Light bounces once off the back, so red leaves higher in the sky than violet." : "With two bounces violet is higher than red: the fainter second rainbow."} Your rainbow moves with you.`,
      );
    };
    const lookAt = S.slider("Where you look in the sky", [36, 58, 41.9, 0.1], "°", (v) => ((look = v), tell()));
    const modes = S.buttons(
      [1, 2].map((k) => [
        k === 1 ? "One bounce" : "Two bounces",
        () => {
          bounces = k;
          colourPick(modes, k - 1);
          lookAt.set(k === 1 ? 41.9 : 51.5);
        },
      ]),
    );
    S.toggle("Show the angle", false, (on) => ((numbers = on), tell()));
    modes[0].click();
    life4Lift(S);
  },
};

// kinds of wave: the length each is drawn with (all drawn about the same size so that they fit), and what they are
const LIGHT_KINDS = [
  ["Radio", 5.6, "Radio waves are metres long (a radio station's can be about 3 metres)."],
  ["Microwave", 4.2, "These waves are a few centimetres long. A microwave oven uses waves about 12 centimetres long."],
  ["Red light", 2.8, "Red light has waves about 0.0007 millimetres long."],
  ["Violet light", 1.8, "Violet light has shorter waves, about 0.0004 millimetres long."],
  ["X-ray", 1.0, "X-ray waves are far shorter still: about a ten-billionth of a metre."],
];
const LIGHT_WHO = [
  "James Clerk Maxwell worked out in the 1860s that fields can ripple through space at the speed of light, and said light is such a ripple.",
  "Heinrich Hertz made radio waves in his laboratory in the 1880s, and showed they bounce and bend like light.",
  "Jagadish Chandra Bose, in Kolkata around 1895, made very short radio waves and showed they act like light too.",
];
SIMS["light-wave-fields"] = {
  title: "Light is a wave of fields",
  run(S) {
    const { T, scene, camera } = S,
      N = 84,
      LEN = 11,
      SPEED = 3,
      clock = waveClock(S, 0.2),
      shake = [{ from: -1e9, to: null }],
      shaft = [new Float32Array(N * 6), new Float32Array(N * 6)],
      heads = [magArrowheads(T, N, 0.24, 0xffb23d), magArrowheads(T, N, 0.24, 0x59b6ff)],
      lines = shaft.map((pos, k) => {
        const g = new T.BufferGeometry();
        g.setAttribute("position", new T.BufferAttribute(pos, 3));
        const l = new T.LineSegments(g, new T.LineBasicMaterial({ color: k ? 0x59b6ff : 0xffb23d }));
        l.frustumCulled = false;
        return l;
      }),
      axis = new T.Mesh(new T.CylinderGeometry(0.025, 0.025, LEN, 6), new T.MeshBasicMaterial({ color: 0x8a93b8 })),
      charge = new T.Mesh(new T.SphereGeometry(0.28, 20, 14), new T.MeshStandardMaterial({ color: 0xff5a5a }));
    camera.position.set(4.6, 3.4, 12.6);
    S.orbit.target.set(5.2, 0, 0);
    Object.assign(S.orbit, { minDistance: 6, maxDistance: 20 });
    axis.rotation.z = Math.PI / 2;
    axis.position.x = LEN / 2;
    charge.position.x = -0.2;
    scene.add(axis, charge, ...heads.map((h) => h.mesh), ...lines);
    chemName(S, "Orange: electric field", [3.2, 2.5, 0], 0.55);
    chemName(S, "Blue: magnetic field", [7.4, -2.0, 2], 0.55);
    chemName(S, "Wave goes →", [9.6, 0.5, 0], 0.55);
    chemName(S, "Shaken charge", [0.2, -1.3, 0], 0.55);
    let wavelength = 2.8,
      mixed = false,
      who = 0;
    const on = (te) => shake.some((s) => te >= s.from && (s.to === null || te <= s.to)),
      // the angle the shaking runs at, wandering along the wave: unpolarised light is shaken every which way
      tilt = (u) => (mixed ? 3 * Math.sin(0.9 * u) + 2 * Math.sin(2.3 * u + 1) : 0),
      draw = () => {
        const t = clock.t,
          w = (2 * Math.PI) / wavelength;
        for (let i = 0; i < N; i++) {
          const x = 0.2 + (i / (N - 1)) * (LEN - 0.2),
            te = t - x / SPEED,
            amp = on(te) ? Math.sin(w * (x - SPEED * t)) : 0,
            psi = tilt(x - SPEED * t),
            e = [0, Math.cos(psi) * amp * 1.5, Math.sin(psi) * amp * 1.5],
            b = [0, -Math.sin(psi) * amp * 1.5, Math.cos(psi) * amp * 1.5];
          [e, b].forEach((f, k) => {
            shaft[k].set([x, 0, 0, x, f[1], f[2]], i * 6);
            const l = Math.hypot(f[1], f[2]);
            heads[k].put(i, l < 0.12 ? [x, -300, 0] : [x, f[1], f[2]], l < 0.12 ? [0, 1, 0] : [0, f[1] / l, f[2] / l]);
          });
        }
        shaft.forEach((_, k) => (lines[k].geometry.attributes.position.needsUpdate = true));
        heads.forEach((h) => h.done());
        const jig = on(t) ? 0.45 * Math.sin(w * -SPEED * t) : 0;
        charge.position.y = jig;
      },
      kind = () => LIGHT_KINDS.reduce((m, k) => (Math.abs(k[1] - wavelength) < Math.abs(m[1] - wavelength) ? k : m)),
      tell = (extra) => {
        const k = kind();
        S.say(
          extra ||
            `${Math.abs(k[1] - wavelength) < 0.45 ? k[2] : "This wave is between two of the kinds on the buttons."} All waves go at the speed of light, with no air needed. Arrows show field strength; nothing flies along them. Drawn about the same size, not to scale.`,
        );
      };
    S.frame(draw);
    const slider = S.slider("How long each wave is", [0.8, 6, wavelength, 0.1], "", (x) => {
      wavelength = x;
      tell();
    });
    S.buttons([
      ...LIGHT_KINDS.map(([name, len]) => [name, () => slider.set(len)]),
      [
        clock.button[0],
        (bt) => {
          clock.button[1](bt);
          draw();
        },
      ],
    ]);
    S.toggle("Shake the charge", true, (yes) => {
      const open = shake[shake.length - 1];
      if (yes && open.to !== null) shake.push({ from: clock.t, to: null });
      if (!yes && open.to === null) open.to = clock.t;
    });
    S.toggle("Shaken every which way (unpolarised)", false, (yes) => {
      mixed = yes;
      draw();
    });
    S.buttons([["Who found this out?", () => tell(LIGHT_WHO[who++ % LIGHT_WHO.length])]]);
    draw();
    life4Lift(S);
  },
};

// inside a nail: patches (domains) of many atoms, each patch drawn as one arrow; the red head is the patch's north end.
// A patch turns into line with the magnet's field once the field is stronger than the patch's own hold (hold × hc).
const DOMAIN_COLS = 6;
const DOMAIN_ROWS = 4;
const CURIE = 770; // °C: above this iron stops being magnetic
const DOMAIN_MATERIALS = [
  { name: "Soft iron", slab: 0x8c93a3, hc: 0.12, relax: 0.9, domains: true },
  { name: "Hard steel", slab: 0x5f7188, hc: 0.5, relax: 0, domains: true },
  {
    name: "Aluminium",
    slab: 0xcfd4dc,
    why: "Aluminium has no patches that can line up. A magnet pulls it only extremely faintly, far too little to feel.",
  },
  {
    name: "Wood",
    slab: 0x9a6b3f,
    why: "Wood has no patches that can line up. A strong magnet pushes it away only very faintly, too little to feel.",
  },
];
const domainRnd = (i, k = 0) => {
  const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453;
  return x - Math.floor(x);
};
const domainWrap = (a) => Math.atan2(Math.sin(a), Math.cos(a));
SIMS["magnet-domains"] = {
  title: "The patches inside a nail",
  run(S) {
    const { T, scene, camera } = S,
      COUNT = DOMAIN_COLS * DOMAIN_ROWS,
      CX = 1.5;
    camera.position.set(-0.9, 9.8, 7.9);
    S.orbit.target.set(-0.9, 0, 0);
    Object.assign(S.orbit, { minDistance: 6, maxDistance: 14, maxPolarAngle: 1.4 });
    S.ambient.intensity = 1.4;
    const slab = new T.Mesh(new T.BoxGeometry(5.5, 0.3, 4.3), new T.MeshStandardMaterial({ roughness: 0.7 })),
      base = new T.Color(),
      hotColour = new T.Color(1, 0.35, 0.05),
      tiles = new T.Group(),
      arrows = [],
      phi = [],
      home = [],
      hold = [];
    slab.position.set(CX, 0, 0);
    scene.add(slab, tiles);
    for (let i = 0; i < COUNT; i++) {
      const x = CX + ((i % DOMAIN_COLS) - (DOMAIN_COLS - 1) / 2) * 0.88,
        z = (Math.floor(i / DOMAIN_COLS) - (DOMAIN_ROWS - 1) / 2) * 0.88,
        tile = new T.Mesh(
          new T.PlaneGeometry(0.84, 0.84),
          new T.MeshStandardMaterial({
            color: (i + Math.floor(i / DOMAIN_COLS)) % 2 ? 0x2a3350 : 0x35406a,
            roughness: 1,
          }),
        ),
        arrow = new T.Group(),
        shaft = new T.Mesh(new T.CylinderGeometry(0.05, 0.05, 0.5, 8), new T.MeshStandardMaterial({ color: 0xe8ecf5 })),
        head = new T.Mesh(new T.ConeGeometry(0.14, 0.34, 12), new T.MeshStandardMaterial({ color: 0xff4b3e }));
      tile.rotation.x = -Math.PI / 2;
      tile.position.set(x, 0.16, z);
      shaft.rotation.z = Math.PI / 2;
      head.rotation.z = -Math.PI / 2;
      head.position.x = 0.42;
      shaft.position.x = 0.0;
      arrow.add(shaft, head);
      arrow.position.set(x, 0.32, z);
      tiles.add(tile, arrow);
      arrows.push(arrow);
      home.push(domainRnd(i) * 2 * Math.PI);
      phi.push(home[i]);
      hold.push(0.3 + 1.4 * domainRnd(i, 5));
    }
    // the magnet, whole or cut in two; the end that points north-seeking is the red N end, facing the nail
    const bar = (len) => {
        const g = new T.Group(),
          half = (x, colour) => {
            const m = new T.Mesh(
              new T.BoxGeometry(len / 2, 0.5, 0.7),
              new T.MeshStandardMaterial({ color: colour, roughness: 0.5 }),
            );
            m.position.x = x;
            g.add(m);
          };
        half(len / 4, 0xd8413a);
        half(-len / 4, 0x2f6fd0);
        g.add(S.label("N", [len / 4, 0.7, 0], 0.9), S.label("S", [-len / 4, 0.7, 0], 0.9));
        g.position.y = 0.45;
        return g;
      },
      whole = bar(2.4),
      pieces = [bar(1.1), bar(1.1)],
      title = chemName(S, "Inside soft iron, cut open", [CX, 0.8, -2.85], 0.42),
      magnetTag = chemName(S, "Two magnets", [0, -0.7, 0.7], 0.5),
      meter = new T.Mesh(new T.BoxGeometry(1, 0.2, 0.3), new T.MeshBasicMaterial({ color: 0xffd23d })),
      meterBack = new T.Mesh(new T.BoxGeometry(4, 0.1, 0.4), new T.MeshBasicMaterial({ color: 0x2a3350 }));
    meterBack.position.set(CX, 0.2, 2.75);
    scene.add(whole, ...pieces, meterBack, meter);
    chemName(S, "How magnetic", [CX, 0.4, 3.4], 0.5);
    chemName(S, "Arrow: one patch", [CX - 1.7, 0.8, -3.7], 0.42);
    chemName(S, "Red tip: north end", [CX + 1.9, 0.8, -3.7], 0.42);
    let mat = 0,
      field = 0.12,
      temp = 20,
      cut = false,
      net = 0;
    const m = () => DOMAIN_MATERIALS[mat],
      settle = (dt, t) => {
        const mm = m();
        for (let i = 0; i < COUNT; i++) {
          if (!mm.domains) continue;
          if (temp > CURIE) {
            phi[i] = home[i] = domainRnd(i, S.calm ? Math.round(temp) : Math.floor(t * 5)) * 2 * Math.PI;
            continue;
          }
          const pulled = field >= hold[i] * mm.hc && field > 0.01,
            goal = pulled ? 0 : home[i],
            rate = pulled ? 6 : mm.relax;
          if (pulled || mm.relax) phi[i] += domainWrap(goal - phi[i]) * Math.min(1, dt * rate);
          if (!pulled && !mm.relax) home[i] = phi[i];
        }
        const sx = phi.reduce((a, p) => a + Math.cos(p), 0) / COUNT,
          sy = phi.reduce((a, p) => a + Math.sin(p), 0) / COUNT;
        net = mm.domains ? Math.hypot(sx, sy) : 0;
      },
      show = (t) => {
        const mm = m(),
          wob = S.calm || temp > CURIE ? 0 : (temp / CURIE) * 0.5;
        arrows.forEach((a, i) => {
          a.visible = !!mm.domains;
          a.rotation.y = -(phi[i] + wob * Math.sin(t * 9 + i * 1.7));
        });
        base.setHex(mm.slab);
        slab.material.color.copy(base).lerp(hotColour, Math.min(1, temp / 1000));
        meter.scale.x = Math.max(0.02, net * 3.8);
        meter.position.set(CX - 1.9 + meter.scale.x / 2, 0.3, 2.75);
        const x = -3.4 + 1.6 * field;
        whole.visible = !cut;
        whole.position.x = x;
        magnetTag.position.x = x;
        chemRename(magnetTag, cut ? "Two magnets" : "Magnet");
        pieces.forEach((p, k) => ((p.visible = cut), (p.position.x = x + (k ? 0.95 : -0.95))));
      },
      tell = () => {
        const mm = m(),
          pct = Math.round(net * 100),
          state = !mm.domains
            ? mm.why
            : temp > CURIE
              ? `Hotter than about ${CURIE} °C, iron stops being magnetic: heat shakes the patches into a jumble, and they stay jumbled when it cools.`
              : net < 0.15
                ? `The patches point every which way, so their pulls cancel. This ${mm.name.toLowerCase()} is not a magnet.`
                : net < 0.92
                  ? `The patches are ${pct}% lined up with the magnet, so the nail is a magnet too.`
                  : "All patches line up: pushing harder cannot make it more magnetic.",
          keeps =
            !mm.domains || temp > CURIE
              ? ""
              : mm.hc > 0.3
                ? " Hard steel keeps its lining-up for years."
                : " Soft iron forgets when the magnet goes away.";
        S.say(`${state}${keeps}${cut ? " Cut a magnet in two: two magnets, each with N and S." : ""}`);
      },
      again = () => {
        for (let k = 0; k < (S.calm ? 12 : 0); k++) settle(1, 0);
        show(0);
        tell();
      };
    let last = "";
    S.frame((dt, t) => {
      settle(dt, t);
      show(t);
      const key = `${Math.round(net * 20)}${temp > CURIE}`;
      if (key !== last) {
        last = key;
        tell();
      }
    });
    const mats = S.buttons(
      DOMAIN_MATERIALS.map((d, k) => [
        d.name,
        () => {
          mat = k;
          colourPick(mats, k);
          chemRename(title, `Inside ${d.name.toLowerCase()}, cut open`);
          again();
        },
      ]),
    );
    S.slider("Bring the magnet close", [0, 1, field, 0.01], "", (v) => ((field = v), again()));
    S.slider("Heat it", [20, 900, temp, 10], " °C", (v) => ((temp = v), again()));
    S.buttons([
      [
        "Hammer it",
        () => {
          for (let i = 0; i < COUNT; i++) if (Math.random() < 0.6) phi[i] = home[i] = Math.random() * 2 * Math.PI;
          again();
        },
      ],
    ]);
    S.toggle("Cut the magnet in two", false, (on) => ((cut = on), again()));
    mats[0].click();
    life4Lift(S);
  },
};

// a bar magnet and a coil on one line (the x axis). The flux through the coil is worked out from the two poles of the
// magnet, each softened a little because the magnet has width: flux = g(x of N pole) − g(x of S pole) with
// g(X) = −X / √(X² + c²), X measured from the middle of the coil. Faraday: the push on the current is −turns × (change of flux).
const COIL_RADIUS = 1;
const COIL_HALF = 0.7; // half the coil's length
const MAGNET_LEN = 1.8;
const COIL_SOFT = COIL_RADIUS * COIL_RADIUS + 0.09;
const coilFluxChange = (rel) => {
  const slope = (X) => -COIL_SOFT / Math.pow(X * X + COIL_SOFT, 1.5);
  return slope(rel + MAGNET_LEN / 2) - slope(rel - MAGNET_LEN / 2);
};
SIMS["magnet-coil"] = {
  title: "A magnet and a coil",
  run(S) {
    const { T, scene, camera } = S,
      up = new T.Vector3(0, 1, 0);
    camera.position.set(0, 3.5, 11.6);
    S.orbit.target.set(0, 1.6, -1);
    Object.assign(S.orbit, { minDistance: 8, maxDistance: 20, maxPolarAngle: 1.5 });
    S.ambient.intensity = 1.3;
    const floor = new T.Mesh(new T.PlaneGeometry(18, 9), new T.MeshStandardMaterial({ color: 0x1b2238, roughness: 1 })),
      magnet = new T.Group(),
      half = (x, colour) => {
        const b = new T.Mesh(
          new T.BoxGeometry(MAGNET_LEN / 2, 0.55, 0.55),
          new T.MeshStandardMaterial({ color: colour, roughness: 0.5 }),
        );
        b.position.x = x;
        magnet.add(b);
      },
      coil = new T.Group(),
      copper = new T.MeshStandardMaterial({ color: 0xd9822b, metalness: 0.5, roughness: 0.4 }),
      wires = [0, 1].map(() => {
        const w = new T.Mesh(new T.CylinderGeometry(0.035, 0.035, 1, 6), copper);
        scene.add(w);
        return w;
      });
    floor.rotation.x = -Math.PI / 2;
    floor.position.set(0, -0.6, -0.5);
    half(MAGNET_LEN / 4, 0xd8413a);
    half(-MAGNET_LEN / 4, 0x2f6fd0);
    const tags = [
      chemName(S, "N", [0, 0.8, 0], 0.5),
      chemName(S, "S", [0, 0.8, 0], 0.5),
      chemName(S, "Bar magnet", [0, -0.85, 0.8], 0.36),
      chemName(S, "Field lines", [0, 0.3, 0.9], 0.36),
      chemName(S, "Coil of wire", [0, -1.55, 0.8], 0.36),
    ];
    chemName(S, "Wires", [1.3, 1.3, -1.7], 0.36);
    scene.add(floor, magnet, coil);
    // the lines that draw the magnet's field, traced once and carried with the magnet
    const own = magPoles([
        [MAGNET_LEN / 2, 0, 0, 1],
        [-MAGNET_LEN / 2, 0, 0, -1],
      ]),
      out = (x, y, z) =>
        Math.abs(x) > 3.6 || Math.abs(z) > 2.6 || (Math.abs(x) < MAGNET_LEN / 2 && Math.hypot(y, z) < 0.3),
      sheet = [0.55, 0.95, 1.5].map((z) => magTrace(own, [0, 0, z], 0.1, out)).flatMap((l) => [l, magMirror(l)]),
      flat = magDraw(T, sheet, 0xdfe8ff, 0.025, 1.4),
      fieldLines = flat.children[0].material;
    fieldLines.transparent = true;
    for (const a of [0, 60, 120]) {
      const g = flat.clone();
      g.rotation.x = (a * Math.PI) / 180;
      magnet.add(g);
    }
    // the meter and the lamp, on one box at the back
    const box = new T.Mesh(new T.BoxGeometry(3.6, 1.7, 0.8), new T.MeshStandardMaterial({ color: 0x3a4263 })),
      dial = new T.Mesh(new T.CircleGeometry(0.62, 32), new T.MeshBasicMaterial({ color: 0xf4f1e6 })),
      needle = new T.Group(),
      stick = new T.Mesh(new T.BoxGeometry(0.05, 0.55, 0.02), new T.MeshBasicMaterial({ color: 0xc0392b })),
      bulb = new T.Mesh(
        new T.SphereGeometry(0.4, 20, 14),
        new T.MeshStandardMaterial({ color: 0x555555, emissive: 0xffd23d, emissiveIntensity: 0 }),
      ),
      cap = new T.Mesh(new T.CylinderGeometry(0.2, 0.25, 0.3, 14), new T.MeshStandardMaterial({ color: 0x8a93a8 }));
    box.position.set(-0.9, 2.5, -2.6);
    dial.position.set(-1.75, 2.6, -2.19);
    stick.position.y = 0.27;
    needle.add(stick);
    needle.position.set(-1.75, 2.37, -2.17);
    bulb.position.set(0, 3.95, -2.6);
    cap.position.set(0, 3.45, -2.6);
    scene.add(box, dial, needle, bulb, cap);
    for (const k of [-0.85, 0, 0.85]) {
      const tick = new T.Mesh(new T.BoxGeometry(0.03, 0.12, 0.01), new T.MeshBasicMaterial({ color: 0x222222 }));
      tick.position.set(-1.75 + k * 0.55, 3.03 - Math.abs(k) * 0.13, -2.19);
      tick.rotation.z = -k * 0.9;
      scene.add(tick);
    }
    chemName(S, "Meter", [-1.75, 3.55, -2.1], 0.4);
    chemName(S, "Lamp", [0, 4.65, -2.6], 0.4);
    const graph = waveCurve(T, 90, 0xffd23d, 0.07),
      graphBack = new T.Mesh(new T.PlaneGeometry(3.2, 1.5), new T.MeshBasicMaterial({ color: 0x0a0d18 })),
      graphName = chemName(S, "Meter over time", [3.2, 3.6, -2.5], 0.4),
      history = new Array(90).fill(0);
    graphBack.position.set(3.2, 2.7, -2.55);
    graph.position.set(3.2, 2.7, -2.5);
    scene.add(graphBack, graph);
    let rel = -1.4,
      turns = 6,
      strength = 1,
      coilMoves = false,
      anim = null,
      driven = false,
      velocity = 0,
      reading = 0,
      lastSay = "",
      since = 0;
    const dragSpot = [0, 0, 0],
      place = () => {
        const xm = coilMoves ? 0 : rel,
          xc = coilMoves ? -rel : 0;
        magnet.position.x = xm;
        coil.position.x = xc;
        [xm + MAGNET_LEN / 4, xm - MAGNET_LEN / 4, xm, xm - 2.3, xc].forEach((x, k) => (tags[k].position.x = x));
        dragSpot[0] = coilMoves ? xc : xm;
        [-COIL_HALF, COIL_HALF].forEach((dx, k) => {
          const a = new T.Vector3(xc + dx, 0, -COIL_RADIUS),
            b = new T.Vector3(dx > 0 ? -0.2 : -1.6, 1.7, -2.2),
            d = b.clone().sub(a);
          wires[k].position.copy(a).add(b).multiplyScalar(0.5);
          wires[k].scale.y = d.length();
          wires[k].quaternion.setFromUnitVectors(up, d.normalize());
        });
      },
      winding = () => {
        coil.children.filter((c) => c.userData.wire).forEach((c) => (coil.remove(c), c.geometry.dispose()));
        const per = 18,
          pts = [];
        for (let k = 0; k <= turns * per; k++) {
          const a = (k / per) * 2 * Math.PI;
          pts.push(
            new T.Vector3(
              -COIL_HALF + (2 * COIL_HALF * k) / (turns * per),
              COIL_RADIUS * Math.sin(a),
              -COIL_RADIUS * Math.cos(a),
            ),
          );
        }
        const wire = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), turns * per * 2, 0.06, 6), copper);
        wire.userData.wire = true;
        coil.add(wire);
      },
      says = (text) => {
        if (text !== lastSay) S.say((lastSay = text));
      },
      tell = () => {
        const moving = Math.abs(velocity) > 0.12,
          nearer = rel * velocity < 0,
          who = coilMoves ? "coil" : "magnet";
        says(
          !moving
            ? `Nothing is moving, so the meter stays at zero, even with the magnet inside. Push the ${who} in and out. A still magnet makes no current, however strong.`
            : nearer
              ? `The ${who} moves in, so the field through the coil changes: the meter swings and the lamp may glow. Faster, more turns or a stronger magnet swing it more.`
              : `Moving apart: the meter swings the other way. It makes no difference whether the magnet or the coil moves.`,
        );
      };
    S.frame((dt, t) => {
      const before = rel;
      if (anim) {
        anim.t0 ??= t;
        const k = Math.min(1, (t - anim.t0) / anim.dur);
        driven = true;
        slider.set(anim.from + (anim.to - anim.from) * k);
        driven = false;
        if (k >= 1) anim = null;
      }
      velocity += ((rel - before) / Math.max(dt, 1e-3) - velocity) * Math.min(1, dt * 14);
      if (Math.abs(rel - before) < 1e-6 && !anim) velocity *= 0.5;
      const emf = -turns * strength * coilFluxChange(rel) * velocity * 0.07;
      reading = Math.max(-1, Math.min(1, emf));
      needle.rotation.z = -reading * 0.95;
      bulb.material.emissiveIntensity = Math.max(0, Math.min(1.6, (Math.abs(emf) - 0.1) * 2.2));
      since += dt;
      if (since > 0.04) {
        since = 0;
        history.push(reading);
        history.shift();
        graph.userData.put(-1.5, 1.5, (x, u) => history[Math.round(u * 89)] * 0.6);
      }
      tell();
    });
    const slider = S.slider("Push through the coil", [-3.6, 3.6, rel, 0.05], "", (v) => {
      if (!driven) anim = null;
      rel = v;
      place();
    });
    simDrag(S, {
      table: true,
      where: () => [dragSpot[0], dragSpot[2]],
      reach: 1.4,
      move: (x) => slider.set(simClamp(coilMoves ? -x : x, -3.6, 3.6)),
    });
    const run = (from, to, speed) => {
      driven = true;
      slider.set(from);
      driven = false;
      anim = { from, to, dur: Math.abs(to - from) / speed, t0: null };
    };
    S.buttons([
      ["Push in slowly", () => run(-3.4, 0, 1.4)],
      ["Push in fast", () => run(-3.4, 0, 5.5)],
      ["Pull out", () => run(rel, -3.5, 2.5)],
      ["Hold still", () => (anim = null)],
    ]);
    S.toggle("Move the coil instead of the magnet", false, (on) => {
      coilMoves = on;
      place();
    });
    S.slider("Turns of wire", [2, 20, turns, 2], "", (v) => ((turns = v), winding()));
    S.slider("Strength of the magnet", [1, 3, strength, 0.5], "×", (v) => {
      strength = v;
      fieldLines.opacity = 0.2 + 0.4 * v;
    });
    S.toggle("Show a graph of the meter", false, (on) => {
      graph.visible = graphBack.visible = graphName.visible = on;
    });
    place();
    life4Lift(S);
    if (!S.calm) run(-3.2, 0, 1.3);
  },
};

// the Earth as a magnet: a simple model, a bar magnet at the middle tilted about 9° from the spin axis. Its field at a
// spot p (in Earth radii from the middle) is [3(m·p̂)p̂ − m] / |p|³, where m points from the Arctic pole of the model
// towards the Antarctic one (so the field comes out of the ground in the south and goes back in in the north).
const EARTH_POLE = [80.8, -72.8]; // where the model's axis comes out in the Arctic (latitude, longitude)
const EARTH_PLACES = [
  ["Chennai", 13.1, 80.3],
  ["Delhi", 28.6, 77.2],
  ["the Equator", 0, 80],
  ["the Arctic", 80, -75],
  ["Antarctica", -75, 110],
];
const earthFieldOf = (m) => (x, y, z) => {
  const r = Math.hypot(x, y, z),
    d = (3 * (m[0] * x + m[1] * y + m[2] * z)) / (r * r);
  return [(d * x - m[0]) / r ** 3, (d * y - m[1]) / r ** 3, (d * z - m[2]) / r ** 3];
};
SIMS["earth-compass"] = {
  title: "The Earth is a magnet",
  run(S) {
    const { T, scene, camera } = S,
      R = 2.3,
      DEG_TO_RAD = Math.PI / 180,
      pole = onEarth(T, EARTH_POLE[0], EARTH_POLE[1], 1),
      m = [-pole.x, -pole.y, -pole.z],
      // the field at a spot in the scene (in the scene the Earth has radius R)
      field = (x, y, z) => earthFieldOf(m)(x / R, y / R, z / R),
      globe = new T.Mesh(
        new T.SphereGeometry(R, 64, 40),
        new T.MeshStandardMaterial({ map: earthSkin(T), roughness: 0.9 }),
      ),
      loops = new T.Group();
    camera.position.copy(onEarth(T, 20, 62, 10));
    Object.assign(S.orbit, { minDistance: 6, maxDistance: 18 });
    S.sun.position.set(6, 5, 9);
    scene.add(globe, loops);
    // field loops: round the axis of the model, at a few distances out
    const across = new T.Vector3(0, 0, 1).cross(pole).normalize(),
      around = pole.clone().cross(across),
      out = (x, y, z) => Math.hypot(x, y, z) < R * 1.005 || Math.hypot(x, y, z) > R * 9,
      lines = [];
    for (const far of [1.4, 1.9, 2.6])
      for (let k = 0; k < 6; k++) {
        const a = (k * Math.PI) / 3,
          at = across
            .clone()
            .multiplyScalar(Math.cos(a))
            .add(around.clone().multiplyScalar(Math.sin(a)))
            .multiplyScalar(far * R);
        lines.push(magTrace(field, at.toArray(), 0.13, out, 800));
      }
    loops.add(magDraw(T, lines, 0xcfe0ff, 0.018, 2.2));
    // the probe: a ground disc, a needle that can turn every way (it follows the field, down as well as along)
    const spot = [0, 0, 0],
      needle = magNeedles(T, [spot], 1.5),
      ground = new T.Mesh(
        new T.CircleGeometry(0.75, 32),
        new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.35, side: T.DoubleSide }),
      ),
      north = new T.Mesh(new T.ConeGeometry(0.1, 0.3, 10), new T.MeshBasicMaterial({ color: 0xffffff })),
      name = chemName(S, "Needle: the Equator", [0, 0, 0], 0.38),
      groundTag = chemName(S, "Ground", [0, 0, 0], 0.38),
      northTag = chemName(S, "Points north", [0, 0, 0], 0.38),
      geoTag = chemName(S, "True north", [1.2, R + 0.4, 0], 0.38),
      magTag = chemName(S, "Magnetic S pole", [0, 0, 0], 0.38),
      loopTag = chemName(
        S,
        "Field loops",
        across
          .clone()
          .multiplyScalar(-1.4 * R)
          .toArray(),
        0.38,
      ),
      geoPole = new T.Group(),
      magPole = new T.Group();
    scene.add(needle.group, ground, north);
    geoPole.add(new T.Mesh(new T.ConeGeometry(0.12, 0.4, 10), new T.MeshBasicMaterial({ color: 0xffffff })));
    geoPole.position.set(0, R + 0.2, 0);
    magPole.add(new T.Mesh(new T.SphereGeometry(0.14, 12, 10), new T.MeshBasicMaterial({ color: 0xff7a3d })));
    magPole.position.copy(pole).multiplyScalar(R + 0.2);
    magTag.position.copy(magPole.position).add(new T.Vector3(-1.2, 0.5, 0));
    scene.add(geoPole, magPole);
    let lat = 13.1,
      lon = 80.3,
      where = "Chennai",
      jumping = false,
      showNorth = false,
      showNumbers = false;
    const normal = new T.Vector3(),
      toward = (la, lo) => onEarth(T, la, lo, 1),
      update = () => {
        const n = toward(lat, lon),
          up = n.clone(),
          east = toward(lat, lon + 0.5)
            .sub(toward(lat, lon - 0.5))
            .normalize(),
          nor = toward(lat + 0.5, lon)
            .sub(toward(lat - 0.5, lon))
            .normalize(),
          b = field(...n.clone().multiplyScalar(R).toArray()),
          h = Math.hypot(b[0] * nor.x + b[1] * nor.y + b[2] * nor.z, b[0] * east.x + b[1] * east.y + b[2] * east.z),
          dip = (Math.atan2(-(b[0] * up.x + b[1] * up.y + b[2] * up.z), h) * 180) / Math.PI,
          bn = b[0] * nor.x + b[1] * nor.y + b[2] * nor.z,
          be = b[0] * east.x + b[1] * east.y + b[2] * east.z,
          dec = (Math.atan2(be, bn) * 180) / Math.PI,
          size = Math.hypot(...b);
        normal.copy(n);
        spot.splice(
          0,
          3,
          ...n
            .clone()
            .multiplyScalar(R + 0.6)
            .toArray(),
        );
        needle.aim(field);
        ground.position.copy(n).multiplyScalar(R + 0.03);
        ground.quaternion.setFromUnitVectors(new T.Vector3(0, 0, 1), n);
        north.position
          .copy(n)
          .multiplyScalar(R + 0.05)
          .addScaledVector(new T.Vector3(0, 1, 0).sub(n.clone().multiplyScalar(n.y)).normalize(), 0.55);
        north.quaternion.setFromUnitVectors(
          new T.Vector3(0, 1, 0),
          new T.Vector3(0, 1, 0).sub(n.clone().multiplyScalar(n.y)).normalize(),
        );
        north.visible = showNorth;
        name.position.copy(n).multiplyScalar(R + 1.9);
        chemRename(name, `Needle: ${where || "here"}`);
        groundTag.position.copy(ground.position).addScaledVector(east, 1.1);
        northTag.position.copy(north.position).addScaledVector(n, 0.5);
        northTag.visible = geoTag.visible = magTag.visible = geoPole.visible = magPole.visible = showNorth;
        const flat = Math.abs(dip) < 4,
          steep = Math.abs(dip) > 80,
          words = flat
            ? "lies almost flat"
            : steep
              ? `stands almost straight ${dip > 0 ? "down into" : "up out of"} the ground`
              : `tilts ${Math.round(Math.abs(dip))}° ${dip > 0 ? "down into" : "up out of"} the ground`;
        S.say(
          `At ${where || "this spot"} the free needle ${words}. ${steep ? "A flat compass would hardly know which way to point." : "A flat compass points near north."}${showNorth ? " The Arctic magnetic pole is about 9° from true north here; by a magnet's rules it is a south pole." : ""}${showNumbers ? ` Model: about ${Math.round(size * 31)} µT, dip ${Math.round(dip)}°, compass ${Math.abs(Math.round(dec))}° ${dec >= 0 ? "east" : "west"} of north.` : ""} The loops are a drawing; the real field is bumpy.`,
        );
      },
      latS = S.slider(
        "Go north or south",
        [-89, 89, lat, 1],
        "°",
        (v) => ((lat = v), (where = jumping ? where : ""), update()),
      ),
      lonS = S.slider(
        "Go east or west",
        [-180, 180, lon, 1],
        "°",
        (v) => ((lon = v), (where = jumping ? where : ""), update()),
      ),
      goTo = (la, lo, w) => {
        jumping = true;
        const far = camera.position.distanceTo(S.orbit.target);
        camera.position.copy(toward(Math.max(-55, Math.min(55, la)), lo).multiplyScalar(far));
        // look at the globe, then lift the view as at the start, so it sits clear of the text
        S.orbit.target.set(0, 0, 0);
        camera.lookAt(0, 0, 0);
        const lift = new T.Vector3(0, 1, 0).applyQuaternion(camera.quaternion).multiplyScalar(-0.145 * far);
        camera.position.add(lift);
        S.orbit.target.add(lift);
        where = w;
        latS.set(la);
        lonS.set(lo);
        jumping = false;
      };
    S.buttons(EARTH_PLACES.map(([w, la, lo]) => [w.replace("the ", ""), () => goTo(la, lo, w)]));
    S.toggle("Show the field loops", true, (on) => (loops.visible = loopTag.visible = on));
    S.toggle("Show true north and the magnetic pole", false, (on) => ((showNorth = on), update()));
    S.toggle("Show the numbers", false, (on) => ((showNumbers = on), update()));
    // drag the probe over the globe (a touch near it takes hold; the view turns when the touch is anywhere else)
    const cv = S.gl.domElement,
      ray = new T.Raycaster(),
      ball = new T.Sphere(new T.Vector3(), R),
      hit = new T.Vector3();
    let held = false;
    const touch = (e) => {
      const r = cv.getBoundingClientRect();
      ray.setFromCamera(
        new T.Vector2(((e.clientX - r.left) / r.width) * 2 - 1, 1 - ((e.clientY - r.top) / r.height) * 2),
        camera,
      );
      return ray.ray.intersectSphere(ball, hit);
    };
    cv.addEventListener(
      "pointerdown",
      (e) => {
        if (!touch(e) || hit.clone().normalize().dot(normal) < Math.cos(26 * DEG_TO_RAD)) return;
        held = true;
        S.orbit.enabled = false;
        cv.setPointerCapture(e.pointerId);
      },
      true,
    );
    cv.addEventListener("pointermove", (e) => {
      if (!held || !touch(e)) return;
      const p = hit.clone().normalize();
      latS.set(Math.max(-89, Math.min(89, 90 - (Math.acos(p.y) * 180) / Math.PI)));
      lonS.set((((Math.atan2(p.z, -p.x) * 180) / Math.PI + 360) % 360) - 180);
    });
    const drop = () => {
      held = false;
      S.orbit.enabled = true;
    };
    cv.addEventListener("pointerup", drop);
    cv.addEventListener("pointercancel", drop);
    where = "Chennai";
    update();
    life4Lift(S);
  },
};
