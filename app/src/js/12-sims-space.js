/* 3D scenes about stars, galaxies, black holes, the expanding universe, comets and the birth of the solar system
   (list: app/content/3d_sims/MASTER.md, batches 8 and 9). Engine: 12-sim-engine.js. DEG comes from 12-sims-seasons.js
   and the planets' distances, years and colours (ORRERY_PLANETS) from 12-sims-earth.js. */

// ---- Pieces every scene here shares ------------------------------------------------------------------------------------
// a dice that gives the same throws every time, so a scene looks the same each time it starts
const spaceDice = (seed) => () => ((seed = (seed * 1664525 + 1013904223) >>> 0), seed / 4294967296);
// a throw that is mostly near 0 and seldom far from it (spread about 0.58)
const spaceBell = (dice) => dice() + dice() + dice() + dice() - 2;
// a round picture that fades from the middle outwards: stops are [how far out 0 to 1, colour]
const SPACE_SOFT = [
  [0, "rgba(255,255,255,1)"],
  [0.3, "rgba(255,255,255,.55)"],
  [1, "rgba(255,255,255,0)"],
];
const SPACE_RIM = [
  [0, "rgba(255,255,255,0)"],
  [0.5, "rgba(120,160,255,.0)"],
  [0.62, "rgba(150,185,255,.75)"],
  [1, "rgba(120,160,255,0)"],
];
// a thin glowing shell of gas, seen as a ring
const SPACE_SHELL = [
  [0, "rgba(255,255,255,.1)"],
  [0.6, "rgba(255,255,255,.14)"],
  [0.82, "rgba(255,255,255,.8)"],
  [1, "rgba(255,255,255,0)"],
];
// a soft glow that always faces the child
const spaceGlow = (T, color, size, stops = SPACE_SOFT) => {
  const sp = new T.Sprite(
    new T.SpriteMaterial({
      map: simFade(T, stops),
      color,
      blending: T.AdditiveBlending,
      depthWrite: false,
      transparent: true,
    }),
  );
  sp.scale.setScalar(size);
  return sp;
};
// many small soft dots: pos is a flat list of x, y, z; col (optional) a flat list of red, green, blue for each dot
const spaceDots = (T, pos, size, color, col) => {
  const geo = new T.BufferGeometry();
  geo.setAttribute("position", new T.BufferAttribute(new Float32Array(pos), 3));
  if (col) geo.setAttribute("color", new T.BufferAttribute(new Float32Array(col), 3));
  return new T.Points(
    geo,
    new T.PointsMaterial({
      map: simFade(T, SPACE_SOFT),
      size,
      color,
      vertexColors: !!col,
      blending: T.AdditiveBlending,
      depthWrite: false,
      transparent: true,
    }),
  );
};
// far stars all round, so that black things can be seen against them
const spaceStars = (T, far) => {
  const dice = spaceDice(7),
    pos = [];
  for (let i = 0; i < 320; i++) {
    const u = dice() * 2 - 1,
      a = dice() * 6.2832,
      s = Math.sqrt(1 - u * u);
    pos.push(Math.cos(a) * s * far, u * far, Math.sin(a) * s * far);
  }
  return spaceDots(T, pos, far * 0.012, 0xdfe6ff);
};
// a thin flat circle of radius r, lying level
const spaceRing = (T, r, color, opacity) => {
  const pts = [];
  for (let i = 0; i < 128; i++)
    pts.push(new T.Vector3(Math.cos((i / 128) * 6.2832) * r, 0, Math.sin((i / 128) * 6.2832) * r));
  return new T.LineLoop(
    new T.BufferGeometry().setFromPoints(pts),
    new T.LineBasicMaterial({ color, transparent: true, opacity }),
  );
};
// the value at x on a line drawn through the points of a table [[x, value], …]; a value may be a number or a list
const spaceAt = (table, x) => {
  let i = 1;
  while (i < table.length - 1 && table[i][0] < x) i++;
  const [x0, a] = table[i - 1],
    [x1, b] = table[i],
    k = Math.max(0, Math.min(1, (x - x0) / (x1 - x0))),
    mix = (p, q) => p + (q - p) * k;
  return Array.isArray(a) ? a.map((p, j) => mix(p, b[j])) : mix(a, b);
};
// a Play and Pause button; gives { on }, which the scene reads every frame
const spacePlay = (S, on) => {
  const st = { on: on && !S.calm },
    words = () => (st.on ? "⏸ Pause" : "▶ Play");
  S.buttons([
    [
      words(),
      (bt) => {
        st.on = !st.on;
        bt.textContent = words();
      },
    ],
  ]);
  return st;
};
// a long stretch of years in Indian counting: lakh (1,00,000) and crore (1,00,00,000)
const spaceYears = (y) =>
  y >= 1e7
    ? `${(+(y / 1e7).toPrecision(2)).toLocaleString("en-IN")} crore years`
    : `${+(y / 1e5).toPrecision(2)} lakh years`;

// moves the view so that what it looks at sits in the top two thirds of the picture, clear of the text panel
const spaceRaise = (S) => {
  const { camera, orbit, T } = S;
  camera.lookAt(orbit.target);
  const up = new T.Vector3(0, 1, 0)
    .applyQuaternion(camera.quaternion)
    .multiplyScalar(-0.145 * camera.position.distanceTo(orbit.target));
  camera.position.add(up);
  orbit.target.add(up);
};

// ---- A star's life ------------------------------------------------------------------------------------------------------
// mass in Suns against: the surface temperature (kelvin) of a steady star, and how long it shines steadily (years, as
// a power of ten). Rounded from the usual tables; real stars of one mass differ a little.
const STAR_TEMP = [
  [0.1, 2800],
  [0.2, 3200],
  [0.5, 3800],
  [1, 5800],
  [2, 9000],
  [5, 15000],
  [10, 22000],
  [20, 31000],
  [30, 36000],
];
const STAR_LIFE = [
  [0.1, 12.8],
  [0.2, 12],
  [0.5, 11],
  [1, 10],
  [2, 9.1],
  [5, 8],
  [10, 7.4],
  [20, 6.95],
  [30, 6.8],
];
// the colour a glowing body shows at a temperature (kelvin)
const STAR_COLOUR = [
  [2500, [1, 0.22, 0.1]],
  [3500, [1, 0.38, 0.18]],
  [5000, [1, 0.8, 0.5]],
  [5800, [1, 0.93, 0.72]],
  [8000, [1, 1, 1]],
  [12000, [0.78, 0.86, 1]],
  [30000, [0.58, 0.7, 1]],
];
const starColourName = (k) =>
  k < 4000 ? "red, the coolest" : k < 5200 ? "orange" : k < 7000 ? "yellow-white" : k < 11000 ? "white" : "blue-white";
// how a star of this mass ends (the lines between them are not sharp in life)
const starEnding = (m) => (m < 0.5 ? "small" : m < 8 ? "dwarf" : m < 20 ? "neutron" : "hole");
// which part of its life a star is in at `life` per cent of the story, and how far through that part (0 to 1)
const starStage = (life, m) => {
  const part = (a, b) => (life - a) / (b - a);
  if (life < 12) return ["cloud", part(0, 12)];
  if (life < 65 || starEnding(m) === "small") return ["steady", part(12, 65)];
  if (life < 82) return ["giant", part(65, 82)];
  if (life < 90) return ["end", part(82, 90)];
  return ["left", part(90, 100)];
};
const starSay = (stage, m, numbers, arrows) => {
  const kelvin = spaceAt(STAR_TEMP, m),
    lasts = spaceYears(10 ** spaceAt(STAR_LIFE, m)),
    heavy = m >= 8,
    end = starEnding(m);
  if (stage === "cloud")
    return "A cold cloud of gas and dust. Gravity pulls a clump together, and the squeeze heats its middle until a star lights up.";
  if (stage === "steady")
    return (
      `A steady star, ${m === 1 ? "the Sun's mass" : `${m} times the Sun's mass`}. Its colour shows its heat: ${starColourName(kelvin)}. It shines for about ${lasts}; heavier stars burn out sooner.` +
      (end === "small" ? " No star this small has ended yet." : "") +
      (arrows ? " Gravity pulls in, hot gas pushes out: they balance." : "") +
      (numbers ? ` Surface: about ${(Math.round((kelvin - 273) / 100) * 100).toLocaleString("en-IN")} °C.` : "")
    );
  if (stage === "giant")
    return (
      `The fuel in the middle has run out. The star swells into a red ${heavy ? "supergiant" : "giant"}: its outside spreads, cools and turns red.` +
      (arrows ? " The balance is breaking." : "") +
      (numbers ? ` A real one is about ${heavy ? "a thousand" : "a hundred"} times as wide as the Sun.` : "")
    );
  if (stage === "end")
    return heavy
      ? "Supernova! The middle falls in and the rest is blasted out. Atoms made in the star fly into space: many in your body began this way."
      : "The giant puffs its outer layers away as a glowing shell. Only the bare, hot middle is left.";
  if (end === "dwarf")
    return "A white dwarf: a dead star as small as the Earth. In 1930 Subrahmanyan Chandrasekhar, aged 19, found that one heavier than about 1.4 Suns cannot hold itself up.";
  if (end === "neutron")
    return "The middle was heavier than 1.4 Suns, the limit Subrahmanyan Chandrasekhar found in 1930. So it was crushed into a neutron star as wide as a city.";
  return "The middle was too heavy for anything to hold up: a black hole, which no light can leave. Chandrasekhar's sums of 1930 first showed that gravity can win.";
};
SIMS["star-life"] = {
  title: "A star's life",
  run(S) {
    const { T, scene, camera } = S,
      dice = spaceDice(11),
      cloudPos = [],
      burstPos = [];
    for (let i = 0; i < 700; i++) {
      cloudPos.push(spaceBell(dice) * 3.4, spaceBell(dice) * 2.4, spaceBell(dice) * 2.6);
      const u = dice() * 2 - 1,
        a = dice() * 6.2832,
        s = Math.sqrt(1 - u * u),
        r = 0.6 + dice() * 0.4;
      burstPos.push(Math.cos(a) * s * r, u * r, Math.sin(a) * s * r);
    }
    const cloud = spaceDots(T, cloudPos, 0.22, 0x9fb4e8),
      burst = spaceDots(T, burstPos, 0.2, 0xffd9a0),
      star = new T.Mesh(new T.SphereGeometry(1, 48, 24), new T.MeshBasicMaterial({ color: 0xffffff })),
      glow = spaceGlow(T, 0xffffff, 1),
      shell = spaceGlow(T, 0x6fe0cf, 1, SPACE_SHELL),
      hole = new T.Mesh(new T.SphereGeometry(0.13, 24, 12), new T.MeshBasicMaterial({ color: 0x000000 })),
      rim = spaceGlow(T, 0xffffff, 0.62, SPACE_RIM),
      name = life4Name(S, "", [0, 3.4, 0], 0.8),
      pushes = new T.Group(),
      pullIn = [],
      pushOut = [],
      pullName = life4Name(S, "Gravity pulls in", [0, 0, 0], 0.62),
      pushName = life4Name(S, "Hot gas pushes out", [0, 0, 0], 0.62);
    for (let i = 0; i < 4; i++) {
      const a = (i * 90 + 20) * DEG,
        b = a + 45 * DEG,
        inDir = new T.Vector3(Math.cos(a), Math.sin(a), 0),
        outDir = new T.Vector3(Math.cos(b), Math.sin(b), 0);
      pullIn.push(new T.ArrowHelper(inDir.clone().negate(), inDir, 0.9, 0x6aa8ff, 0.3, 0.22));
      pushOut.push(new T.ArrowHelper(outDir, outDir, 0.9, 0xffa040, 0.3, 0.22));
    }
    pushes.add(...pullIn, ...pushOut);
    scene.add(spaceStars(T, 40), cloud, burst, star, glow, shell, hole, rim, pushes);
    S.sun.intensity = 0;
    life4Name(S, "Not to scale", [-4.6, 4.1, 0], 0.55);
    camera.position.set(0, 0.5, 9.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 20;
    life4Lift(S);
    let mass = 1,
      life = 35,
      numbers = false,
      arrows = false;
    const draw = () => {
      const [stage, k] = starStage(life, mass),
        end = starEnding(mass),
        kelvin = spaceAt(STAR_TEMP, mass),
        steadyR = 0.6 * mass ** 0.33,
        giant = stage === "giant" ? k : 0,
        shown = stage === "steady" || stage === "giant" || stage === "cloud",
        heavy = mass >= 8,
        left = stage === "left" || (stage === "end" && !heavy),
        // the star's size: growing out of the cloud, steady, then swelling
        r = stage === "cloud" ? steadyR * k * k : steadyR + ((heavy ? 2.5 : 2.1) - steadyR) * giant,
        colour = spaceAt(STAR_COLOUR, kelvin + (3000 - kelvin) * Math.min(1, giant * 2.5));
      cloud.visible = stage === "cloud";
      cloud.scale.setScalar(1 - 0.8 * k);
      cloud.material.opacity = 0.9 - 0.6 * k;
      star.visible = shown && r > 0.02;
      star.scale.setScalar(Math.max(r, 0.02));
      star.material.color.setRGB(...colour, T.SRGBColorSpace);
      glow.visible = star.visible || stage === "end" || (left && end !== "hole");
      glow.material.color.setRGB(
        ...(shown ? colour : end === "neutron" && left ? [0.7, 0.8, 1] : [1, 1, 1]),
        T.SRGBColorSpace,
      );
      glow.material.opacity = stage === "end" && heavy ? 1 - k * 0.7 : 0.8;
      glow.scale.setScalar(
        shown ? r * 4.2 : stage === "end" && heavy ? 3 + 9 * Math.sin(k * 3.1416) : end === "neutron" ? 0.5 : 0.8,
      );
      // the puffed-off shell of a Sun-like star, and the blast of a heavy one, keep spreading and fading
      shell.visible = !shown && !heavy;
      shell.scale.setScalar(stage === "end" ? 4 + 2.4 * k : 6.4 + k);
      shell.material.opacity = stage === "end" ? 0.9 - 0.3 * k : 0.6 - 0.35 * k;
      burst.visible = !shown && heavy;
      burst.scale.setScalar(stage === "end" ? 0.5 + 3.2 * k : 3.7 + 1.2 * k);
      burst.material.opacity = stage === "end" ? 1 : 0.6 - 0.35 * k;
      hole.visible = rim.visible = stage === "left" && end === "hole";
      pushes.visible = pullName.visible = pushName.visible = arrows && (stage === "steady" || stage === "giant");
      pullIn.forEach((ar, i) => {
        const a = (i * 90 + 20) * DEG;
        ar.position.set(Math.cos(a) * (r + 1), Math.sin(a) * (r + 1), 0);
        const b = a + 45 * DEG;
        pushOut[i].position.set(Math.cos(b) * (r + 0.08), Math.sin(b) * (r + 0.08), 0);
      });
      pullName.position.set(-(r + 1.5), r + 1.35, 0);
      pushName.position.set(r + 1.5, -(r + 1.35), 0);
      name.userData.set(
        stage === "cloud"
          ? "Gas cloud"
          : stage === "steady"
            ? "Steady star"
            : stage === "giant"
              ? heavy
                ? "Red supergiant"
                : "Red giant"
              : stage === "end"
                ? heavy
                  ? "Supernova"
                  : "Glowing shell"
                : end === "dwarf"
                  ? "White dwarf"
                  : end === "neutron"
                    ? "Neutron star"
                    : "Black hole",
      );
      S.say(starSay(stage, mass, numbers, arrows));
    };
    const massS = S.slider("Mass (Suns)", [0.2, 30, mass, 0.1], "", (v) => {
      mass = v;
      draw();
    });
    S.buttons([
      ["Small: 0.2", () => massS.set(0.2)],
      ["Sun: 1", () => massS.set(1)],
      ["Sirius: 2", () => massS.set(2)],
      ["Heavy: 20", () => massS.set(20)],
    ]);
    const lifeS = S.slider("Its life", [0, 100, life, 0.5], "%", (v) => {
      life = v;
      draw();
    });
    const play = spacePlay(S, false);
    S.toggle("Show the two pushes", false, (on) => {
      arrows = on;
      draw();
    });
    S.toggle("Show numbers", false, (on) => {
      numbers = on;
      draw();
    });
    S.frame((dt) => {
      if (play.on && !S.calm) lifeS.set((life + dt * 5) % 100);
    });
  },
};

// ---- Galaxies -----------------------------------------------------------------------------------------------------------
// The dots of a galaxy 5 units from middle to edge, lying flat: kind is "spiral", "barred", "elliptical" or "irregular".
// Old stars are yellow, young ones blue-white, and star nurseries pink. Gives [positions, colours] for spaceDots.
const galaxyStars = (kind, n, arms, seed) => {
  const dice = spaceDice(seed),
    pos = [],
    col = [],
    OLD = [1, 0.7, 0.34],
    YOUNG = [0.42, 0.6, 1],
    PINK = [1, 0.45, 0.6],
    put = (x, y, z, c, dim = 1) => {
      const b = (0.55 + 0.45 * dice()) * dim;
      pos.push(x, y, z);
      col.push(...c.map((v) => (v * b) ** 2.2)); // the colours above are as the eye sees them; the dots want them as light
    };
  if (kind === "elliptical") {
    for (let i = 0; i < n; i++) {
      const squeeze = dice() < 0.5 ? 0.45 : 1; // more stars near the middle
      put(spaceBell(dice) * 3 * squeeze, spaceBell(dice) * 1.9 * squeeze, spaceBell(dice) * 2.2 * squeeze, OLD);
    }
    return [pos, col];
  }
  if (kind === "irregular") {
    const clumps = [];
    for (let i = 0; i < 6; i++)
      clumps.push([spaceBell(dice) * 2.6, spaceBell(dice) * 0.9, spaceBell(dice) * 2.2, 0.6 + dice() * 1.3]);
    for (let i = 0; i < n; i++) {
      const [x, y, z, s] = clumps[Math.floor(dice() * 6)];
      put(x + spaceBell(dice) * s, y + spaceBell(dice) * s * 0.5, z + spaceBell(dice) * s, dice() < 0.2 ? PINK : YOUNG);
    }
    return [pos, col];
  }
  const bar = kind === "barred",
    armStart = bar ? 1.3 : 0.5;
  for (let i = 0; i < n; i++) {
    if (dice() < 0.22) {
      // the old stars of the middle: a ball, or a bar across it
      if (bar) put(spaceBell(dice) * 2, spaceBell(dice) * 0.4, spaceBell(dice) * 0.55, OLD);
      else put(spaceBell(dice) * 0.95, spaceBell(dice) * 0.65, spaceBell(dice) * 0.95, OLD);
      continue;
    }
    const r = armStart - 1.4 * Math.log(1 - 0.9 * dice()),
      inArm = dice() < 0.72,
      a = inArm
        ? (Math.floor(dice() * arms) * 6.2832) / arms + 2.5 * Math.log(r / armStart) + spaceBell(dice) * 0.42
        : dice() * 6.2832;
    put(
      Math.cos(a) * r,
      spaceBell(dice) * 0.07,
      -Math.sin(a) * r,
      inArm ? (dice() < 0.12 ? PINK : YOUNG) : OLD,
      inArm ? 1 : 0.6,
    );
  }
  return [pos, col];
};
const MILKY_LAP = 23; // crore years for the Sun to go once round the middle of the galaxy
const MILKY_SUN = 2.6; // the Sun is 26,000 light-years from the middle; one unit of the picture is 10,000 light-years
SIMS["milky-way"] = {
  title: "Our galaxy, from outside and from inside",
  run(S) {
    const { T, scene, camera } = S,
      [starPos, starCol] = galaxyStars("barred", 7000, 4, 3),
      stars = spaceDots(T, starPos, 0.13, 0xffffff, starCol),
      sun = new T.Group(),
      sunName = life4Name(S, "Our Sun", [0, 0, 0], 1),
      middle = life4Name(S, "Centre", [0, 1.1, 0], 0.9),
      bandName = life4Name(S, "Milky Way band", [0, 0.3, 0], 0.6),
      barName = life4Name(S, "Bar of stars", [3.1, 0.5, 0.2], 0.85),
      armName = life4Name(S, "Spiral arm", [-4.6, 0.6, -0.3], 0.85);
    const mark = new T.Mesh(
      new T.RingGeometry(0.2, 0.27, 32),
      new T.MeshBasicMaterial({ color: 0xffe36a, side: T.DoubleSide, depthTest: false, transparent: true }),
    );
    mark.rotation.x = -Math.PI / 2;
    sun.add(new T.Mesh(new T.SphereGeometry(0.07, 16, 8), new T.MeshBasicMaterial({ color: 0xffe36a })), mark);
    const bulge = spaceGlow(T, 0xffd9a0, 1.5);
    scene.add(stars, sun, bulge);
    S.sun.intensity = 0;
    let crore = 0,
      inside = false;
    const sunSpot = () => {
      const a = (crore / MILKY_LAP) * 6.2832 + 0.9;
      return new T.Vector3(Math.cos(a) * MILKY_SUN, 0, -Math.sin(a) * MILKY_SUN);
    };
    const put = () => {
      const p = sunSpot();
      sun.position.copy(p);
      sunName.position.set(p.x, 0.75, p.z + 0.9);
      // from the Sun the band is named beside the centre, along the disc
      bandName.position.set((-p.z / MILKY_SUN) * 2.2, 0.3, (p.x / MILKY_SUN) * 2.2);
      if (inside) {
        // stand at the Sun's place, looking to the middle of the galaxy; dragging looks round
        S.orbit.target.copy(p);
        camera.position.copy(p).multiplyScalar(1.008).setY(0.003);
      }
      S.say(
        inside
          ? "You stand at the Sun, inside the disc. Far stars along it blur into a pale band: the Milky Way of our sky. The bright centre lies towards Jyeshtha and Mula. Drag to look round."
          : `Our galaxy as a map: a flat disc with a bar and curling arms. The Sun, halfway out, goes once round in 23 crore years${crore ? ` (${+(crore / MILKY_LAP).toFixed(2)} of a lap gone)` : ""}. Worked out from inside: nobody has seen it from outside. Only the Sun is moved here.`,
      );
    };
    S.slider("Crore years on", [0, 30, 0, 0.5], "", (v) => {
      crore = v;
      put();
    });
    S.toggle("Look from the Sun", false, (on) => {
      inside = on;
      sun.visible = sunName.visible = barName.visible = armName.visible = !on;
      bandName.visible = on;
      middle.position.set(0, on ? 0.55 : 0.6, on ? 0 : 1.4);
      middle.scale.set(on ? 2.4 : 7.2, on ? 0.3 : 0.9, 1);
      bulge.scale.setScalar(on ? 0.9 : 1.5);
      // from inside, every star is a dot of one size, as in the sky; on the map, near dots are drawn bigger
      Object.assign(stars.material, { sizeAttenuation: !on, size: on ? 2 : 0.13, needsUpdate: true });
      camera.fov = on ? 75 : 45;
      camera.updateProjectionMatrix();
      S.orbit.minDistance = on ? 0.02 : 4;
      S.orbit.maxDistance = on ? 0.03 : 30;
      if (!on) {
        S.orbit.target.set(0, 0, 0);
        camera.position.set(0, 9.5, 9.5);
        spaceRaise(S);
      }
      put();
    });
  },
};

const GALAXY_KINDS = [
  {
    kind: "spiral",
    name: "Spiral",
    say: "A spiral galaxy: a flat, turning disc with curling arms. New stars are born in the blue arms; old stars fill the yellow middle. Andromeda is one.",
  },
  {
    kind: "barred",
    name: "Barred spiral",
    say: "A barred spiral: the arms start from the two ends of a bar of stars across the middle. Our own Milky Way is one.",
  },
  {
    kind: "elliptical",
    name: "Elliptical",
    say: "An elliptical galaxy: a smooth egg of mostly old, yellow-red stars, with no disc and no arms. The giant galaxy M87 is one.",
  },
  {
    kind: "irregular",
    name: "Irregular",
    say: "An irregular galaxy: no clear shape, often small and busy making new stars. The Large Magellanic Cloud, near ours, is often counted as one.",
  },
];
// the mystery galaxies, in the order they come: [which kind, tilt in degrees]
const GALAXY_MYSTERY = [
  [1, 75],
  [2, 40],
  [0, 90],
  [3, 20],
  [0, 55],
  [1, 10],
];
SIMS["galaxy-shapes"] = {
  title: "Tilt a galaxy",
  run(S) {
    const { T, scene, camera } = S,
      turn = new T.Group(),
      name = life4Name(S, "", [0, 4.6, 0], 1),
      seenName = life4Name(S, "", [5.4, 3, 0], 0.65);
    scene.add(turn, spaceStars(T, 60));
    S.sun.intensity = 0;
    life4Name(S, "Yellow = old", [-5.6, 4.6, 0], 0.65);
    life4Name(S, "Blue = young", [-5.6, 3.6, 0], 0.65);
    life4Name(S, "Pink = nurseries", [-5.6, 2.6, 0], 0.65);
    life4Name(S, "Dot: crores of stars", [5.4, 4.2, 0], 0.6);
    camera.position.set(0, 0, 17.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 8;
    S.orbit.maxDistance = 34;
    life4Lift(S);
    let kind = 0,
      tilt = 35,
      mystery = -1, // which mystery galaxy is being guessed; -1 when its name is showing
      asked = -1,
      guess = "",
      more = false,
      dots = null;
    const say = () => {
      const g = GALAXY_KINDS[kind];
      name.userData.set(mystery < 0 ? g.name : "Mystery galaxy");
      seenName.userData.set(tilt < 15 ? "Seen from above" : tilt > 75 ? "Seen edge-on" : "Seen tilted");
      S.say(
        mystery >= 0
          ? `${guess || "A mystery galaxy."} Which shape is it? Tap its name. You may tilt it to check: astronomers cannot!`
          : `${guess}${g.say}${more ? " Edwin Hubble sorted galaxies by shape in 1926; volunteers still do, on Galaxy Zoo. It is not a life story: a galaxy does not turn from one shape into the next." : ""}`,
      );
    };
    const build = () => {
      if (dots) {
        turn.remove(dots);
        dots.geometry.dispose();
        dots.material.map.dispose();
        dots.material.dispose();
      }
      const [pos, col] = galaxyStars(GALAXY_KINDS[kind].kind, 5000, 2, 5 + kind);
      dots = spaceDots(T, pos, 0.24, 0xffffff, col);
      turn.add(dots);
    };
    const tiltS = S.slider("Tilt", [0, 90, tilt, 1], "°", (v) => {
      tilt = v;
      turn.rotation.x = (90 - v) * DEG;
      say();
    });
    S.buttons([
      ...GALAXY_KINDS.map((g, i) => [
        g.name,
        () => {
          if (mystery >= 0 && i !== kind) {
            guess = `Not ${g.name.toLowerCase()} this time. Look again.`;
            return say();
          }
          guess = mystery >= 0 ? "Yes! " : "";
          mystery = -1;
          if (kind !== i) {
            kind = i;
            build();
          }
          say();
        },
      ]),
      [
        "❓ Mystery",
        () => {
          asked = (asked + 1) % GALAXY_MYSTERY.length;
          mystery = asked;
          guess = "";
          kind = GALAXY_MYSTERY[asked][0];
          build();
          tiltS.set(GALAXY_MYSTERY[asked][1]);
        },
      ],
    ]);
    S.toggle("Tell me more", false, (on) => {
      more = on;
      say();
    });
    build();
    say();
    S.frame((dt) => {
      if (!S.calm) dots.rotation.y += dt * 0.05;
    });
  },
};

// ---- Black holes --------------------------------------------------------------------------------------------------------
const SUN_KM = 1392000; // how wide the Sun is
const HOLE_KM = 6; // how wide the Sun would be as a black hole: 3 km from the middle to the edge for each Sun of mass
SIMS["black-hole-swap"] = {
  title: "Squeeze the Sun into a black hole",
  run(S) {
    const { T, scene, camera } = S,
      AU = 3.2, // the Earth's distance in the picture; the four paths are at their true distances from one another
      lamp = new T.PointLight(0xffffff, 6, 0, 0),
      ball = new T.Mesh(new T.SphereGeometry(1, 40, 20), new T.MeshBasicMaterial({ color: 0xffc83d })),
      glow = spaceGlow(T, 0xffb040, 1),
      rim = spaceGlow(T, 0xffffff, 0.6, SPACE_RIM),
      middle = life4Name(S, "Sun", [0, 1.1, 0], 0.8),
      pull = new T.ArrowHelper(new T.Vector3(1, 0, 0), new T.Vector3(), 1.1, 0x6aa8ff, 0.32, 0.24),
      pullName = life4Name(S, "The Sun's pull", [0, 0, 0], 0.6),
      planets = ORRERY_PLANETS.slice(0, 4).map((p, i) => {
        const body = new T.Mesh(
          new T.SphereGeometry(p.size * 1.25, 24, 12),
          new T.MeshStandardMaterial({ color: p.color, roughness: 0.9 }),
        );
        scene.add(body, spaceRing(T, p.a * AU, 0x8aa0d0, 0.45));
        return { ...p, body, start: i * 1.7 + 0.3, label: life4Name(S, p.name, [0, 0, 0], 0.55) };
      });
    scene.add(spaceStars(T, 45), lamp, ball, glow, rim, pull);
    S.sun.intensity = 0;
    life4Name(S, "Planet paths", [3.6, 0, -3.4], 0.55);
    life4Name(S, "Not to scale", [-4.6, 0, -4.4], 0.5);
    camera.position.set(0, 11.5, 7.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 26;
    life4Lift(S);
    let squeeze = 0,
      years = 0,
      arrow = false;
    const draw = () => {
      const k = squeeze / 100,
        black = k === 1,
        km = SUN_KM * (HOLE_KM / SUN_KM) ** k,
        r = 0.55 * (0.07 / 0.55) ** k,
        wide =
          km >= 1e5 ? `${+(km / 1e5).toPrecision(2)} lakh km` : `${(+km.toPrecision(2)).toLocaleString("en-IN")} km`;
      ball.scale.setScalar(r);
      ball.material.color.set(black ? 0x000000 : 0xffc83d);
      glow.visible = !black;
      glow.scale.setScalar(r * 3.6);
      rim.visible = black;
      lamp.intensity = black ? 0 : 6;
      S.ambient.intensity = black ? 0.3 : 0.5;
      middle.userData.set(black ? "Black hole" : "Sun");
      middle.position.y = r + 1.1;
      for (const [i, p] of planets.entries()) {
        const a = p.start + (6.2832 * years) / p.yr;
        p.body.position.set(Math.cos(a) * p.a * AU, 0, -Math.sin(a) * p.a * AU);
        p.label.position.set(p.body.position.x, 0.5, p.body.position.z + (i % 2 ? -0.5 : 0.5));
      }
      const earth = planets[2].body.position;
      pull.visible = pullName.visible = arrow;
      pull.position.copy(earth);
      pull.setDirection(earth.clone().negate().normalize());
      pullName.userData.set(black ? "The same pull" : "The Sun's pull");
      pullName.position.set(earth.x * 0.72, 1.2, earth.z * 0.72);
      S.say(
        black
          ? "At 6 km wide the Sun would be a black hole: no light could leave it. Yet the Earth goes round just as before! A black hole does not suck things in from far away. (The real Sun is too light for this.)"
          : k
            ? `The Sun is squeezed to ${wide} wide. All its matter is still there, so it pulls the Earth just as hard as before.`
            : `The Sun is ${wide} wide. Its pull holds the planets on their paths. Squeeze it, and watch the Earth.`,
      );
    };
    S.slider("Squeeze the Sun", [0, 100, 0, 1], "%", (v) => {
      squeeze = v;
      draw();
    });
    const yearS = S.slider("Years gone by", [0, 4, 0, 0.01], "", (v) => {
      years = v;
      draw();
    });
    const play = spacePlay(S, true);
    S.toggle("Show the pull on Earth", false, (on) => {
      arrow = on;
      draw();
    });
    S.frame((dt) => {
      if (play.on && !S.calm) yearS.set((years + dt * 0.25) % 4);
    });
  },
};

// A probe near a black hole that does not spin. Lengths are counted in edges (the distance from the middle to the event
// horizon) and the pull is the Paczyński–Wiita one, GM / (r − 1)²: simple sums that copy two true things from
// Einstein's: nothing steady circles closer than 3 edges, and what crosses the edge does not come out.
const HOLE_GM = 0.5;
const HOLE_FAR = 30; // a probe this far out and still leaving has got away
const holeCircleSpeed = (r) => Math.sqrt(HOLE_GM * r) / (r - 1);
// the path of a probe set going sideways at `pct` per cent of the speed for a circle, from r0 edges out, with the
// smallest nudge inwards: gives the points [x, z] at even steps of time and how it ends ("in", "away" or "round")
const holePath = (r0, pct) => {
  const v0 = (holeCircleSpeed(r0) * pct) / 100,
    s = [r0, 0, -0.002 * holeCircleSpeed(r0), v0],
    pts = [[r0, 0]],
    pullAt = ([x, z, vx, vz]) => {
      const r = Math.hypot(x, z),
        g = -HOLE_GM / ((r - 1) * (r - 1) * r);
      return [vx, vz, g * x, g * z];
    },
    add = (a, b, k) => a.map((v, i) => v + b[i] * k);
  for (let n = 0; n < 2400; n++) {
    let left = 0.3;
    while (left > 1e-9) {
      const r = Math.hypot(s[0], s[1]);
      if (r < 1.03) return { pts, ends: "in" };
      if (r > HOLE_FAR) return { pts, ends: "away" };
      // smaller steps of time close to the edge, where the pull changes fast (Runge–Kutta, 4 looks ahead)
      const h = Math.min(left, 0.04 * (r - 1) ** 1.5),
        k1 = pullAt(s),
        k2 = pullAt(add(s, k1, h / 2)),
        k3 = pullAt(add(s, k2, h / 2)),
        k4 = pullAt(add(s, k3, h));
      for (let i = 0; i < 4; i++) s[i] += (h / 6) * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]);
      left -= h;
    }
    pts.push([s[0], s[1]]);
  }
  return { pts, ends: "round" };
};
// how far the curved-sheet model dips at r edges from the middle (the true shape of a flat slice through the space
// round a black hole, called Flamm's paraboloid, drawn at half depth)
const holeDip = (r) => Math.sqrt(Math.max(r, 1) - 1) - Math.sqrt(11);
SIMS["black-hole-orbit"] = {
  title: "Round a black hole",
  run(S) {
    const { T, scene, camera } = S,
      hole = new T.Mesh(new T.SphereGeometry(1, 40, 20), new T.MeshBasicMaterial({ color: 0x000000 })),
      floor = new T.Mesh(new T.CircleGeometry(1, 48), new T.MeshBasicMaterial({ color: 0x000000, side: T.DoubleSide })),
      haze = spaceGlow(T, 0x5f86ff, 4.4),
      edge = spaceRing(T, 1.02, 0xffffff, 0.95),
      last = spaceRing(T, 3, 0xffa040, 0.7),
      holeName = life4Name(S, "Black hole", [0, 0, 0], 0.62),
      edgeName = life4Name(S, "Edge: horizon", [0, 0, 0], 0.55),
      lastName = life4Name(S, "Last orbit", [0, 0, 0], 0.55),
      pathName = life4Name(S, "Probe's path", [0, 0, 0], 0.55),
      probe = new T.Mesh(new T.SphereGeometry(0.26, 16, 8), new T.MeshBasicMaterial({ color: 0x7dffb0 })),
      probeName = life4Name(S, "Probe", [0, 0, 0], 0.6),
      sheetName = life4Name(S, "Curved sheet", [-8, 0, 6], 0.6),
      line = new T.Line(
        new T.BufferGeometry(),
        new T.LineBasicMaterial({ color: 0x7dffb0, transparent: true, opacity: 0.7 }),
      ),
      sheetPts = [];
    line.geometry.setAttribute("position", new T.BufferAttribute(new Float32Array(2401 * 3), 3));
    line.frustumCulled = false;
    // the curved sheet: rings and spokes
    for (const r of [1, 1.5, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
      for (let i = 0; i < 48; i++)
        for (const a of [i, i + 1])
          sheetPts.push(new T.Vector3(Math.cos((a / 48) * 6.2832) * r, holeDip(r), Math.sin((a / 48) * 6.2832) * r));
    for (let i = 0; i < 16; i++)
      for (let r = 1; r < 12; r += 0.5)
        for (const q of [r, r + 0.5])
          sheetPts.push(new T.Vector3(Math.cos((i / 16) * 6.2832) * q, holeDip(q), Math.sin((i / 16) * 6.2832) * q));
    const sheet = new T.LineSegments(
      new T.BufferGeometry().setFromPoints(sheetPts),
      new T.LineBasicMaterial({ color: 0x6f8fd8, transparent: true, opacity: 0.4 }),
    );
    floor.rotation.x = -Math.PI / 2;
    scene.add(spaceStars(T, 70), haze, hole, floor, edge, last, probe, line, sheet);
    S.sun.intensity = 0;
    life4Name(S, "Simple model", [-7, 0, -8], 0.6);
    camera.position.set(0, 10, 10.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 45;
    life4Lift(S);
    let far = 6,
      pct = 100,
      along = 0,
      alongS = null, // the slider for how far along its path the probe is (made after the two it depends on)
      curved = false,
      numbers = false,
      path = holePath(far, pct);
    const dip = (r) => (curved ? holeDip(r) : 0),
      say = () => {
        const gone = path.ends === "in" && along >= 99.5,
          words =
            path.ends === "in"
              ? gone
                ? "The probe has crossed the edge, the event horizon. Nothing that crosses can come back, not even light."
                : pct === 100
                  ? "Closer than 3 edges no circle is steady: the smallest nudge sends the probe in."
                  : "Too slow: the path dips too close and ends at the edge."
              : path.ends === "away"
                ? "Too fast for the pull to hold: the probe flies away. Outside the edge, anything fast enough can leave."
                : `The probe goes round and round. A black hole does not suck things in from afar: it pulls like any star of its mass.${pct === 100 ? "" : " The path turns like flower petals."}`;
        S.say(
          `${words}${curved ? " The sheet is only a model: real space bends every way, and time too." : ""}${numbers ? ` For a 10-Sun hole the edge is 30 km out, so the probe started ${far * 30} km out.` : ""}`,
        );
      },
      move = () => {
        const i = Math.min(path.pts.length - 1, Math.round((along / 100) * (path.pts.length - 1))),
          [x, z] = path.pts[i],
          y = dip(Math.hypot(x, z));
        probe.position.set(x, y, z);
        probe.visible = probeName.visible = !(path.ends === "in" && along >= 99.5) && Math.hypot(x, z) < 14;
        probeName.position.set(x, y + 0.9, z);
        const mid = path.pts[Math.floor(path.pts.length * 0.3)];
        pathName.position.set(mid[0], dip(Math.hypot(...mid)) + 0.7, mid[1]);
        pathName.visible = path.pts.length > 12 && Math.hypot(...mid) < 14;
        say();
      },
      draw = () => {
        const at = line.geometry.attributes.position;
        path.pts.forEach(([x, z], i) => at.setXYZ(i, x, dip(Math.hypot(x, z)), z));
        at.needsUpdate = true;
        line.geometry.setDrawRange(0, path.pts.length);
        sheet.visible = floor.visible = curved;
        hole.visible = haze.visible = !curved;
        sheetName.visible = curved;
        edge.position.y = floor.position.y = dip(1);
        last.position.y = dip(3);
        sheetName.position.set(-7, dip(7), 4);
        holeName.position.set(0, dip(1) + 0.1, 0);
        edgeName.position.set(0, dip(1) + 0.1, -1.9);
        lastName.position.set(0, dip(3), 3.7);
        move();
      },
      launch = () => {
        path = holePath(far, pct);
        along = 0;
        alongS?.set(0);
        draw();
      };
    S.slider("Start distance", [2.5, 8, far, 0.5], " edges", (v) => {
      far = v;
      launch();
    });
    S.slider("Sideways speed", [0, 120, pct, 5], "%", (v) => {
      pct = v;
      launch();
    });
    alongS = S.slider("Along the path", [0, 100, 0, 0.1], "%", (v) => {
      along = v;
      move();
    });
    const play = spacePlay(S, true);
    S.toggle("Curved sheet model", false, (on) => {
      curved = on;
      draw();
    });
    S.toggle("Show numbers", false, (on) => {
      numbers = on;
      say();
    });
    let rest = 0;
    S.frame((dt) => {
      if (!play.on || S.calm) return;
      // long paths are walked at one pace; at its end the probe waits a moment, then sets off again
      if (along >= 100) {
        rest += dt;
        if (rest > 2) {
          rest = 0;
          alongS.set(0);
        }
      } else alongS.set(Math.min(100, along + dt * Math.min(4000 / path.pts.length, 33))); // even a short fall takes 3 seconds
    });
  },
};

// ---- Space stretching ---------------------------------------------------------------------------------------------------
const AGE_NOW = 1380; // crore years since the hot, packed beginning
const WEB_BOX = 4.6; // half the width of the window of space that is drawn
const WEB_STEP = 2.2; // the gap between neighbour galaxies today, standing for 100 crore light-years
const WEB_MOST = 15; // the most galaxies drawn each side of home, along a line
// where galaxy (i, j, k) of the endless pattern sits, in steps of the pattern: a little off its even place, always the
// same for the same galaxy
const webSpot = (i, j, k) => {
  const dice = spaceDice(((i * 73856093) ^ (j * 19349663) ^ (k * 83492791)) >>> 0);
  dice();
  return [i + (dice() - 0.5) * 0.56, j + (dice() - 0.5) * 0.56, k + (dice() - 0.5) * 0.56];
};
// the galaxies you stand on in turn (the first is the Milky Way)
const WEB_HOMES = [
  [0, 0, 0],
  [1, 0, 0],
  [-1, 1, 0],
  [0, -1, 1],
];
SIMS["expanding-space"] = {
  title: "Space is stretching",
  run(S) {
    const { T, scene, camera } = S,
      most = (2 * WEB_MOST + 1) ** 3,
      dots = spaceDots(T, new Array(most * 3).fill(0), 0.5, 0xcfdcff),
      home = spaceGlow(T, 0xffe36a, 1),
      milky = spaceGlow(T, 0x7dffb0, 0.9),
      homeName = life4Name(S, "You are here", [0, -0.85, 0], 0.85),
      milkyName = life4Name(S, "Milky Way", [0, 0, 0], 0.85),
      box = new T.LineSegments(
        new T.EdgesGeometry(new T.BoxGeometry(2 * WEB_BOX, 2 * WEB_BOX, 2 * WEB_BOX)),
        new T.LineBasicMaterial({ color: 0x8aa0d0, transparent: true, opacity: 0.35 }),
      ),
      // two galaxies to measure, one and two steps from home, with arrows for how fast they move off
      marks = ["A", "B"].map((n, i) => ({
        step: i + 1,
        arrow: new T.ArrowHelper(new T.Vector3(1, 0, 0), new T.Vector3(), 1, 0xffa040, 0.3, 0.22),
        name: life4Name(S, `Galaxy ${n}`, [0, 0, 0], 0.8),
      })),
      arrowName = life4Name(S, "Arrow = speed", [0, WEB_BOX + 1.9, 0], 0.7);
    dots.frustumCulled = false;
    scene.add(dots, home, milky, box, ...marks.map((m) => m.arrow));
    S.sun.intensity = 0;
    life4Name(S, "Dots: galaxies", [-5.4, WEB_BOX + 1, 0], 0.7);
    life4Name(S, "Your window", [5.4, WEB_BOX + 1, 0], 0.7);
    life4Name(S, "A simple model", [0, -WEB_BOX - 1, 0], 0.6);
    camera.position.set(13, 8, 19);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 30;
    life4Lift(S);
    let age = AGE_NOW,
      at = 0, // which of WEB_HOMES you stand on
      speeds = false;
    const draw = () => {
      const a = age / AGE_NOW, // how stretched space is, with today as 1
        gap = WEB_STEP * a,
        [hi, hj, hk] = WEB_HOMES[at],
        [hx, hy, hz] = webSpot(hi, hj, hk),
        n = Math.min(WEB_MOST, Math.ceil(WEB_BOX / gap + 0.3)),
        pos = dots.geometry.attributes.position,
        // where a galaxy is drawn, with home in the middle of the window
        spot = (i, j, k) => {
          const [x, y, z] = webSpot(i, j, k);
          return [(x - hx) * gap, (y - hy) * gap, (z - hz) * gap];
        };
      let count = 0;
      for (let i = -n; i <= n; i++)
        for (let j = -n; j <= n; j++)
          for (let k = -n; k <= n; k++) {
            const p = spot(hi + i, hj + j, hk + k);
            if (Math.max(Math.abs(p[0]), Math.abs(p[1]), Math.abs(p[2])) <= WEB_BOX) pos.setXYZ(count++, ...p);
          }
      pos.needsUpdate = true;
      dots.geometry.setDrawRange(0, count);
      dots.material.opacity = Math.min(1, 0.2 + a); // fainter when crowded, so the dots can still be told apart
      const m = spot(0, 0, 0),
        seen = at > 0 && Math.max(...m.map(Math.abs)) <= WEB_BOX;
      milky.visible = milkyName.visible = seen;
      arrowName.visible = speeds;
      milky.position.set(...m);
      milkyName.position.set(m[0], m[1] + 0.7, m[2]);
      homeName.userData.set(at ? "You are here" : "Milky Way: home");
      const facts = marks.map((mk) => {
        const p = new T.Vector3(...spot(hi + mk.step, hj, hk)),
          d = p.length(),
          lightYears = (d / WEB_STEP) * 100; // crore light-years
        mk.arrow.visible = mk.name.visible = speeds && d < WEB_BOX * 1.6;
        mk.arrow.position.copy(p);
        mk.arrow.setDirection(p.clone().normalize());
        // the arrow is as long as the galaxy's speed: distance ÷ age
        mk.arrow.setLength(Math.max(0.35, (d / a) * 0.32), 0.3, 0.22);
        mk.name.position.set(p.x, p.y + 0.75, p.z);
        return [Math.round(lightYears), Math.round(((lightYears / age) * 299792) / 100) * 100];
      });
      S.say(
        (age < 300
          ? `${age} crore years after the beginning. Everything was packed closer and hotter, everywhere at once. The very first instant: nobody knows.`
          : `The universe is ${age.toLocaleString("en-IN")} crore years old here. Space itself stretches, so every galaxy moves away from ${at ? "this one too" : "ours"}. There is no middle or edge: the box is only your window.`) +
          (speeds
            ? ` A: ${facts[0][0]} crore light-years, ${facts[0][1].toLocaleString("en-IN")} km a second. B: ${facts[1][0]} crore light-years, ${facts[1][1].toLocaleString("en-IN")} km a second: farther, so faster.`
            : " The gaps grow, not the galaxies."),
      );
    };
    const ageS = S.slider("Age of universe", [200, AGE_NOW, age, 10], " crore y", (v) => {
      age = v;
      draw();
    });
    const play = spacePlay(S, false);
    S.buttons([
      [
        "Stand on another galaxy",
        () => {
          at = (at + 1) % WEB_HOMES.length;
          draw();
        },
      ],
    ]);
    S.toggle("Show speeds", false, (on) => {
      speeds = on;
      draw();
    });
    S.frame((dt) => {
      if (play.on && !S.calm) ageS.set(age >= AGE_NOW ? 200 : Math.min(AGE_NOW, age + dt * 120));
    });
  },
};

// ---- A comet's tails ----------------------------------------------------------------------------------------------------
const COMET_A = 3.5; // half the long width of the comet's path, in Earth–Sun distances; one lap then takes 6.5 years
const COMET_ICE = 3.2; // nearer the Sun than this (in Earth–Sun distances), the comet's ice turns to gas
// where the comet is at part `lap` (0 to 1, nearest the Sun at 0.5) of its lap, on a path stretched by e (0 a circle,
// nearly 1 very long). Kepler's rule: it sweeps equal areas in equal times, so it is fastest near the Sun.
// Gives [x, z, which way it is moving x, z].
const cometSpot = (lap, e) => {
  const M = 6.2832 * (lap - 0.5);
  let E = M;
  for (let i = 0; i < 30; i++) E -= (E - e * Math.sin(E) - M) / (1 - e * Math.cos(E));
  const b = Math.sqrt(1 - e * e),
    v = Math.hypot(Math.sin(E), b * Math.cos(E));
  return [COMET_A * (Math.cos(E) - e), -COMET_A * b * Math.sin(E), -Math.sin(E) / v, (-b * Math.cos(E)) / v];
};
SIMS["comet-tail"] = {
  title: "A comet's two tails",
  run(S) {
    const { T, scene, camera } = S,
      dice = spaceDice(23),
      GAS = 220,
      DUST = 340,
      // each speck of a tail: how far along the tail it is (0 to 1) and how far off to each side
      specks = Array.from({ length: GAS + DUST }, () => [dice() ** 0.7, spaceBell(dice), spaceBell(dice)]),
      gas = spaceDots(T, new Array(GAS * 3).fill(0), 0.22, 0x86b8ff),
      dust = spaceDots(T, new Array(DUST * 3).fill(0), 0.22, 0xfff0c8),
      lump = new T.Mesh(
        new T.SphereGeometry(0.11, 12, 8),
        new T.MeshStandardMaterial({ color: 0x8a8378, roughness: 1 }),
      ),
      coma = spaceGlow(T, 0xcfe6ff, 1),
      going = new T.ArrowHelper(new T.Vector3(1, 0, 0), new T.Vector3(), 1.2, 0x7dffb0, 0.34, 0.24),
      path = new T.LineLoop(
        new T.BufferGeometry(),
        new T.LineBasicMaterial({ color: 0xcfd8f0, transparent: true, opacity: 0.6 }),
      ),
      cometName = life4Name(S, "Comet", [0, 0, 0], 0.7),
      gasName = life4Name(S, "Gas tail", [0, 0, 0], 0.6),
      dustName = life4Name(S, "Dust tail", [0, 0, 0], 0.6),
      goesName = life4Name(S, "Where it goes", [0, 0, 0], 0.55),
      pathName = life4Name(S, "Comet's path", [0, 0, 0], 0.55),
      [earth, jupiter] = [ORRERY_PLANETS[2], ORRERY_PLANETS[4]];
    path.geometry.setAttribute("position", new T.BufferAttribute(new Float32Array(200 * 3), 3));
    path.frustumCulled = gas.frustumCulled = dust.frustumCulled = false;
    scene.add(
      spaceStars(T, 60),
      new T.PointLight(0xffffff, 8, 0, 0),
      new T.Mesh(new T.SphereGeometry(0.3, 32, 16), new T.MeshBasicMaterial({ color: 0xffc83d })),
      spaceGlow(T, 0xffb040, 1.4),
      spaceRing(T, earth.a, earth.color, 0.8),
      spaceRing(T, jupiter.a, jupiter.color, 0.6),
      gas,
      dust,
      lump,
      coma,
      going,
      path,
    );
    S.sun.intensity = 0;
    life4Name(S, "Sun", [0, 0, -0.75], 0.7);
    life4Name(S, "Earth's path", [-1.1, 0, 1.1], 0.5);
    life4Name(S, "Jupiter's path", [3.4, 0, -3.9], 0.5);
    life4Name(S, "Not to scale", [-6, 0, -4], 0.55);
    S.orbit.target.set(-0.6, 0, 0);
    camera.position.set(-0.6, 13, 8.5);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 30;
    life4Lift(S);
    let lap = 0.47,
      e = 0.8,
      more = false,
      arrow = true;
    const draw = () => {
      const [x, z, vx, vz] = cometSpot(lap, e),
        r = Math.hypot(x, z),
        [ax, az] = [x / r, z / r], // the way that points away from the Sun
        warm = Math.max(0, Math.min(1, (COMET_ICE - r) / (COMET_ICE - 0.6))),
        len = 0.5 + 3.4 * warm,
        gasAt = gas.geometry.attributes.position,
        dustAt = dust.geometry.attributes.position;
      specks.forEach(([s, p, q], i) => {
        if (i < GAS)
          // the gas tail: straight away from the Sun, narrow
          gasAt.setXYZ(
            i,
            x + ax * s * len - az * p * 0.09 * s * len,
            q * 0.09 * s * len,
            z + az * s * len + ax * p * 0.09 * s * len,
          );
        else {
          // the dust tail: away from the Sun too, but the dust lags behind on the comet's path, so the tail curves; wider
          const d = len * 0.8,
            lag = s * s * d * 0.75;
          dustAt.setXYZ(
            i - GAS,
            x + ax * s * d - vx * lag - az * p * 0.22 * s * d,
            q * 0.16 * s * d,
            z + az * s * d - vz * lag + ax * p * 0.22 * s * d,
          );
        }
      });
      gasAt.needsUpdate = dustAt.needsUpdate = true;
      gas.visible = dust.visible = coma.visible = warm > 0;
      gas.material.opacity = dust.material.opacity = 0.35 + 0.65 * warm;
      coma.scale.setScalar(0.5 + 1.1 * warm);
      coma.position.set(x, 0, z);
      lump.position.set(x, 0, z);
      going.visible = arrow;
      going.position.set(x, 0.02, z);
      going.setDirection(new T.Vector3(vx, 0, vz));
      goesName.visible = arrow;
      goesName.position.set(x + vx * 1.9, 0.3, z + vz * 1.9);
      cometName.visible = r > 1.3; // near the Sun the tails name it, and the word would hide the Sun
      cometName.position.set(x - ax * 0.75, 0.2, z - az * 0.75);
      gasName.visible = dustName.visible = warm > 0.35;
      gasName.position.set(x + ax * (len + 0.5), 0.3, z + az * (len + 0.5));
      dustName.position.set(x + ax * len * 0.55 - vx * len * 0.75, 0.3, z + az * len * 0.55 - vz * len * 0.75);
      const speed = 29.8 * Math.sqrt(2 / r - 1 / COMET_A);
      S.say(
        `The comet is ${r.toFixed(1)} times as far from the Sun as the Earth is${more ? `, moving at ${Math.round(speed)} km a second` : ""}. ${
          warm > 0
            ? `The Sun's warmth turns its ice to gas, which carries dust away. Both tails point away from the Sun, even when the comet is leaving.${more ? " The Sun's wind blows the gas tail straight; sunlight pushes the dust more gently, so that tail curves." : ""}`
            : "Out here it is a dark, frozen lump of ice, dust and rock with no tail."
        }${more ? " It moves fastest near the Sun, and one lap takes about six and a half years." : ""}`,
      );
    };
    const shape = () => {
      const at = path.geometry.attributes.position;
      for (let i = 0; i < 200; i++) {
        const E = (i / 200) * 6.2832;
        at.setXYZ(i, COMET_A * (Math.cos(E) - e), 0, -COMET_A * Math.sqrt(1 - e * e) * Math.sin(E));
      }
      at.needsUpdate = true;
      pathName.position.set(-COMET_A * e, 0, -COMET_A * Math.sqrt(1 - e * e));
      draw();
    };
    const lapS = S.slider("Time on its path", [0, 100, lap * 100, 0.1], "%", (v) => {
      lap = v / 100;
      draw();
    });
    const play = spacePlay(S, true);
    S.slider("Stretch the path", [0.3, 0.9, e, 0.05], "", (v) => {
      e = v;
      shape();
    });
    S.toggle("Arrow: the way it moves", true, (on) => {
      arrow = on;
      draw();
    });
    S.toggle("Tell me more", false, (on) => {
      more = on;
      draw();
    });
    S.frame((dt) => {
      if (play.on && !S.calm) lapS.set((lap * 100 + dt * 5) % 100);
    });
  },
};

// ---- The cloud that spun faster -----------------------------------------------------------------------------------------
const CLOUD_R = 3.6; // how far out the cloud reaches at the start
SIMS["spinning-cloud"] = {
  title: "The cloud that spun faster",
  run(S) {
    const { T, scene, camera } = S,
      dice = spaceDice(31),
      N = 1800,
      // each speck: how far out it is (0 to 1), how far round, how far up or down (−1 to 1), and how far it has turned
      specks = Array.from({ length: N }, () => {
        const out = 0.12 + 0.88 * dice() ** 0.6;
        return [out, dice() * 6.2832, (dice() * 2 - 1) * Math.sqrt(1 - out * out * 0.6), 0];
      }),
      cloud = spaceDots(T, new Array(N * 3).fill(0), 0.16, 0xbfd0ff),
      heart = spaceGlow(T, 0xffc060, 1),
      heartName = life4Name(S, "Cloud's middle", [0, 1.3, 0], 0.75),
      spin = new T.ArrowHelper(new T.Vector3(0, 1, 0), new T.Vector3(0, -3.2, 0), 6.4, 0x7dffb0, 0.4, 0.26),
      paths = new T.Group();
    for (const r of [0.6, 0.95, 1.3, 1.65]) paths.add(spaceRing(T, r, 0xff8a3d, 1));
    cloud.frustumCulled = false;
    scene.add(spaceStars(T, 60), cloud, heart, spin, paths);
    life4Name(S, "Spin line", [1.2, 3.5, 0], 0.65);
    life4Name(S, "Gas and dust", [-4.4, 1.4, 0], 0.65);
    life4Name(S, "Sped up a lot", [-4.8, 4.6, 0], 0.55);
    const pathsName = life4Name(S, "Planet paths", [2.4, 0.2, 0.8], 0.55);
    S.sun.intensity = 0;
    camera.position.set(0, 4.5, 12.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 4;
    S.orbit.maxDistance = 26;
    life4Lift(S);
    let shrink = 30,
      rings = false;
    // how wide the cloud is now, as a part of its first width
    const width = () => 1 - 0.5 * (shrink / 100),
      draw = () => {
        const k = shrink / 100,
          w = width(),
          flat = (1 - k) ** 1.6 * 0.96 + 0.04, // along the spin line nothing holds the cloud out, so it falls in most
          at = cloud.geometry.attributes.position;
        specks.forEach(([out, round, up, turned], i) =>
          at.setXYZ(
            i,
            Math.cos(round + turned) * out * CLOUD_R * w,
            up * CLOUD_R * flat,
            -Math.sin(round + turned) * out * CLOUD_R * w,
          ),
        );
        at.needsUpdate = true;
        heart.scale.setScalar(0.4 + 1.5 * k);
        heart.material.opacity = 0.15 + 0.85 * k;
        heartName.userData.set(k > 0.75 ? "The young Sun" : "Cloud's middle");
        paths.visible = pathsName.visible = rings;
        const faster = 1 / (w * w);
        S.say(
          (k < 0.15
            ? "A huge, cold cloud of gas and dust, turning very slowly. Its own gravity pulls it inwards."
            : k < 0.75
              ? "As the cloud shrinks it spins faster, like a skater pulling in her arms. Gas falls in along the spin line but not sideways, so it goes flat."
              : "A flat, spinning disc with a hot middle where the Sun lights up. The planets grew in this disc, so they all go round the same way, nearly in one plane.") +
            (faster < 1.05
              ? ""
              : ` Now ${+(1 / w).toFixed(1)} times narrower, it turns ${+faster.toFixed(1)} times as fast.`) +
            (rings
              ? " Orange rings: the planets' paths today. A puzzle still studied: the Sun holds nearly all the matter, yet spins slowly."
              : ""),
        );
      };
    S.slider("Shrink the cloud", [0, 100, shrink, 1], "%", (v) => {
      shrink = v;
      draw();
    });
    const play = spacePlay(S, true);
    S.toggle("Planets' paths today", false, (on) => {
      rings = on;
      draw();
    });
    S.frame((dt) => {
      if (!play.on || S.calm) return;
      // each speck keeps its own turning: pulled to a third of the distance, it goes round nine times as fast
      const w = width();
      for (const s of specks) s[3] += (dt * 0.15) / (w * w * Math.max(s[0], 0.3) ** 1.5);
      draw();
    });
  },
};
