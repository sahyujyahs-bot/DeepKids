/* 3D scenes about the Big Bang, black holes, and dark matter and dark energy (list: app/content/3d_sims/batch09.md).
   Engine and the way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, n18View, n18Dots and
   n18Disc (12-sims-next18.js), n30Tag, n30Retag, n30Box and n30Ball (12-sims-next30.js), n13Numbers and n13Line
   (12-sims-next13.js), n24Chips (12-sims-next24.js), n11Flat (12-sims-next11.js). Everything here that is not a scene
   starts with n31. The scenes are drawn flat, facing the child, in a space 10 wide and 5 tall. */

// a thin line in the scene that can be drawn again: gives { line, set(points) }
const n31Line = (S, color, loop) => {
  const thin = n13Line(S.T, color, loop);
  S.scene.add(thin.line);
  return thin;
};
// the points of a circle round [x, y], flat in the picture
const n31Round = (T, [x, y], r, count = 48) =>
  Array.from({ length: count }, (_, i) => {
    const turn = (i / count) * Math.PI * 2;
    return new T.Vector3(x + r * Math.cos(turn), y + r * Math.sin(turn), 0);
  });
// a number written the Indian way (1,00,000)
const n31Count = (n) => n.toLocaleString("en-IN");
// a board to draw on, put in the scene
const n31Board = (S, [w, h], px, [x, y]) => {
  const board = simSheet(S.T, w, h, px, true);
  board.mesh.position.set(x, y, 0);
  S.scene.add(board.mesh);
  return board;
};

/* ---------- the Big Bang ---------- */
const N31_BAND_RATE = 0.2; // each second the band grows by this share of its first length
const N31_BAND_GAP = 2; // centimetres between two marks before the stretch (one step of the scene)
SIMS["band-clock-marks"] = {
  title: "The stretching band clock",
  run(S) {
    const band = n30Box(S, [1, 0.3, 0.2], 0xd9a066, [0, 0, 0]),
      marks = [0, 1, 2, 3].map(() => n30Ball(S, 0.22, 0x2f6fd0, [0, 0, 0.1])),
      arrows = marks.map(() => simArrow(S, 0xffe066, 0.06)),
      tags = marks.map(() => n30Tag(S, "00.0 cm, 0.0 cm/s", [0, 0, 0])),
      sum = n30Tag(S, "Distance ÷ speed = 00.0 s, every mark", [0, -1.9, 0]);
    let home = 0,
      t = 5;
    n30Tag(S, "Yellow arrow: speed", [0, -1.3, 0]);
    n18View(S);
    const draw = () => {
      const grown = 1 + N31_BAND_RATE * t,
        x = (i) => -3.7 + 2.46 * home + (i - home) * grown * 0.82,
        ago = +(grown / N31_BAND_RATE).toFixed(1);
      let row = 0;
      band.position.x = (x(0) + x(3)) / 2;
      band.scale.x = x(3) - x(0) + 0.45;
      marks.forEach((mark, i) => {
        const steps = Math.abs(i - home),
          speed = steps * N31_BAND_GAP * N31_BAND_RATE;
        mark.position.x = x(i);
        mark.material.color.set(steps ? 0x2f6fd0 : 0xe8663d);
        arrows[i].set(x(i), -0.6, 0, Math.sign(i - home) * speed * 0.9, 0, 0);
        n30Retag(tags[i], steps ? `${(steps * N31_BAND_GAP * grown).toFixed(1)} cm, ${speed.toFixed(1)} cm/s` : "Home");
        tags[i].position.set(x(i), steps ? 0.65 + 0.55 * row++ : -0.65, 0);
      });
      n30Retag(sum, `Distance ÷ speed = ${ago} s, every mark`);
      S.say(
        `Far marks move away faster, yet distance ÷ speed is ${ago} seconds for every mark: that long ago they were together. Space stretches like this, but has no ends and no middle.`,
      );
    };
    S.slider("Stretching for", [0, 10, t, 0.5], " s", (v) => ((t = v), draw()));
    n24Chips(S, ["Home: 1st", "2nd", "3rd", "4th"], home, (i) => ((home = i), draw()));
  },
};

const N31_STEPS = [
  {
    name: "The very first instant",
    when: "Time zero?",
    say: "Nobody knows what happened at the very first instant, or whether anything came before. The story that can be tested starts a tiny moment later.",
    who: "Georges Lemaître, a priest and physicist, was the first to work back to a tightly packed start, between 1927 and 1931.",
  },
  {
    name: "The first 3 minutes",
    when: "3 minutes",
    say: "All of space is hotter than the middle of a star. Protons and neutrons join: by weight, about 3 parts stay hydrogen and 1 part becomes helium.",
    who: "Ralph Alpher and George Gamow worked this out in 1948. Chushiro Hayashi put the sum right in 1950.",
  },
  {
    name: "The glowing fog",
    when: "Up to 3,80,000 years",
    say: "Space is a glowing fog of loose electrons and centres of atoms. Light cannot go far before an electron knocks it aside.",
    who: "Ralph Alpher and Robert Herman said in 1948 that a glow from this hot fog should still fill the sky.",
  },
  {
    name: "The fog clears",
    when: "3,80,000 years",
    say: "Space has cooled, so electrons join the centres to make atoms. The fog clears and light runs free: that light is still arriving today.",
    who: "Arno Penzias and Robert Wilson picked up this old light in 1965, as a hiss in a radio aerial that would not go away.",
  },
  {
    name: "The first stars",
    when: "10 to 20 crore years",
    say: "Gravity pulls the gas into clumps until the first stars light up. Inside stars, new atoms such as carbon and oxygen are made.",
    who: "The James Webb telescope has seen a galaxy from less than 30 crore years after the start.",
  },
  {
    name: "The Sun and the Earth",
    when: "920 crore years",
    say: "The Sun and the Earth form from gas and dust that older stars left behind. That was about 460 crore years ago.",
    who: "Clair Patterson measured the age of the Earth in 1956, from lead in meteorites.",
  },
  {
    name: "Today",
    when: "1,380 crore years",
    say: "Today space is still stretching, and galaxies fill it. On this strip, all of human history would be thinner than a pencil dot.",
    who: "The age comes from many teams measuring the oldest light, most exactly with the Planck telescope (2013 to 2018).",
  },
];
SIMS["universe-timeline-strip"] = {
  title: "1,380 crore years on one strip",
  run(S) {
    const { T } = S,
      rnd = n13Numbers(31, 400),
      red = n18Dots(S, 0xff6b5e, 0.11, 60),
      blue = n18Dots(S, 0x4fa3ff, 0.11, 10),
      green = n18Dots(S, 0x7de0d0, 0.07, 40),
      gold = n18Dots(S, 0xffe08a, 0.07, 130),
      fog = n18Disc(S, 0xff9a3c, 0.45),
      sun = n30Ball(S, 0.75, 0xffc233, [-1.2, 0.6, 0]),
      earth = n30Ball(S, 0.2, 0x3d8bff, [1.8, 0.6, 0]),
      rays = [0, 1, 2].map(() => simArrow(S, 0xffe066, 0.05)),
      bumps = n31Line(S, 0xffe066),
      marker = n30Ball(S, 0.2, 0xffe066, [0, -1.45, 0.1]),
      title = n30Tag(S, "The very first instant", [0, 2.3, 0]),
      when = n30Tag(S, "Up to 3,80,000 years", [0, -0.95, 0]),
      // the name tags of each step: [step, words, x, y]
      tags = [
        [0, "?", 0, 0.9],
        [0, "Nobody knows", 0, 0.1],
        [1, "Helium centre", -2.6, 1.75],
        [1, "Hydrogen centre", 2.2, 1.75],
        [1, "Red: proton", -2.6, -0.35],
        [1, "Blue: neutron", 2.2, -0.35],
        [2, "Glowing fog", -2.6, 1.75],
        [2, "Light is knocked about", 1.7, -0.35],
        [2, "Green: loose electron", -1.9, -0.35],
        [3, "Atom", -3.2, 1.75],
        [3, "Light runs free", 1.8, 1.75],
        [4, "First stars", 0, 1.75],
        [5, "Sun", -1.2, 1.7],
        [5, "Earth", 1.8, 1.2],
        [5, "Not to scale", 0, -0.35],
        [6, "Galaxies", -2.4, 1.75],
        [6, "We are in one", 2.4, 1.75],
      ].map(([step, words, x, y]) => ({ step, tag: n30Tag(S, words, [x, y, 0]) })),
      // places spread over the picture: [across, up]
      spot = (i) => [-4 + rnd[i] * 8, -0.1 + rnd[i + 150] * 1.5],
      spots = (count, from = 0) => Array.from({ length: count }, (_, i) => spot(i + from));
    let step = 3,
      people = false;
    tags[0].tag.scale.multiplyScalar(2.2);
    fog.scale.set(4.3, 1.1, 1);
    fog.position.set(0, 0.65, -0.2);
    n30Box(S, [9, 0.1, 0.1], 0x8892b0, [0, -1.45, 0]);
    n30Tag(S, "Start", [-4.4, -1.95, 0]);
    n30Tag(S, "Today", [4.4, -1.95, 0]);
    n30Tag(S, "Strip not to scale", [0, -1.95, 0]);
    n18View(S);
    const draw = () => {
      const at = N31_STEPS[step];
      tags.forEach((one) => (one.tag.visible = one.step === step));
      fog.visible = step === 2;
      sun.visible = earth.visible = step === 5;
      bumps.line.visible = step === 2;
      rays.forEach((ray, i) => ray.set(-1 + i * 0.6, 0.1 + i * 0.5, 0, step === 3 ? 2.6 : 0, step === 3 ? 0.5 : 0, 0));
      marker.position.x = -4.5 + step * 1.5;
      when.position.x = marker.position.x;
      n30Retag(title, at.name);
      n30Retag(when, at.when);
      // helium centres are two protons and two neutrons held together
      const helium = [-3.2, -1.1, 1.3, 3.1].flatMap((x, i) => [
        [x - 0.1, 0.9 + (i % 2) * 0.4, 0],
        [x + 0.1, 0.72 + (i % 2) * 0.4, 0],
      ]);
      red.put(
        step === 1
          ? [...spots(48).map(([x, y]) => [x, y, -0.3]), ...helium]
          : step === 2 || step === 3
            ? spots(30).map(([x, y]) => [x, y, 0])
            : [],
      );
      blue.put(step === 1 ? helium.map(([x, y], i) => [x + (i % 2 ? -0.2 : 0.2), y, 0.05]) : []);
      green.put(
        step === 2
          ? spots(30, 60).map(([x, y]) => [x, y, 0])
          : step === 3
            ? spots(30).map(([x, y]) => [x + 0.16, y + 0.05, 0])
            : [],
      );
      bumps.set(
        Array.from({ length: 14 }, (_, i) => new T.Vector3(-3.6 + rnd[i + 300] * 2.6, 0.1 + rnd[i + 330] * 1.2, 0.1)),
      );
      gold.put(
        step === 4
          ? spots(7, 100).map(([x, y], i) => [x, y, 0, 1.6 + rnd[i] * 2])
          : step === 6
            ? [-3, -0.9, 1.2, 3.2].flatMap((x, g) =>
                Array.from({ length: 30 }, (_, j) => {
                  const turn = (j >> 1) * 0.45 + (j % 2) * Math.PI + g,
                    far = 0.06 + (j >> 1) * 0.045;
                  return [x + far * Math.cos(turn), 0.75 + (g % 2) * 0.3 + far * 0.6 * Math.sin(turn), 0, 0.8];
                }),
              )
            : [],
      );
      S.say(people ? at.who : at.say);
    };
    S.slider("Step", [0, 6, step, 1], "", (v) => ((step = v), draw()));
    S.toggle("Who found out", false, (on) => ((people = on), draw()));
  },
};

const N31_KM_S = 215; // how fast space carries a galaxy away, in km a second for each crore light-years (today's figure)
const N31_OLD_RULER = 7; // how many times too near the 1929 ruler put the galaxies
SIMS["red-shift-ruler"] = {
  title: "Red shift and the wrong ruler",
  run(S) {
    const bars = n31Board(S, [7.6, 0.95], 760, [0, 1.4]),
      graph = n31Board(S, [4.6, 2.5], 460, [-2.5, -1.0]),
      ruler = n30Tag(S, "Ruler: corrected", [2.7, 0.05, 0]),
      farTag = n30Tag(S, "Distance: 000 crore ly", [2.7, -0.5, 0]),
      speedTag = n30Tag(S, "Moving away: 00,000 km/s", [2.7, -1.05, 0]),
      ageTag = n30Tag(S, "Age: 1,380 crore years", [2.7, -1.6, 0]),
      others = [15, 30, 45, 65, 80, 95].map((far, i) => [far, far * [1.1, 0.92, 1.05, 0.97, 1.03, 0.99][i]]);
    let far = 50,
      old = false,
      people = false;
    n30Tag(S, "Top: a lamp on Earth", [-2.6, 2.25, 0]);
    n30Tag(S, "Below: a far galaxy", [2.5, 2.25, 0]);
    n30Tag(S, "Shift drawn bigger", [0, 0.6, 0]);
    n30Tag(S, "Earth: 460 crore years", [2.7, -2.15, 0]);
    n18View(S);
    const draw = () => {
      const { g, W, H } = bars,
        shrink = old ? N31_OLD_RULER : 1,
        speed = far * N31_KM_S,
        rainbow = g.createLinearGradient(0, 0, W, 0);
      [
        [0, "#6a3fd0"],
        [0.2, "#2f6fd0"],
        [0.42, "#2fae5a"],
        [0.6, "#e8d23d"],
        [0.78, "#f08a2a"],
        [1, "#d0302f"],
      ].forEach(([at, colour]) => rainbow.addColorStop(at, colour));
      g.fillStyle = "#10142a";
      g.fillRect(0, 0, W, H);
      g.fillStyle = rainbow;
      g.fillRect(0, H * 0.34, W, H * 0.66);
      for (const at of [0.12, 0.27, 0.33, 0.5]) {
        g.fillStyle = "#fff";
        g.fillRect(at * W - 3, 4, 6, H * 0.3 - 8);
        g.fillStyle = "#05070f";
        g.fillRect((at + far * 0.0035) * W - 4, H * 0.34, 8, H * 0.66);
      }
      bars.done();
      const c = graph.g,
        [left, floor, wide, tall] = [56, graph.H - 46, graph.W - 76, graph.H - 70],
        x = (crore) => left + (crore / shrink / 110) * wide,
        y = (score) => floor - (score / 110) * tall;
      c.clearRect(0, 0, graph.W, graph.H);
      c.fillStyle = "rgba(16,20,42,.85)";
      c.fillRect(0, 0, graph.W, graph.H);
      c.strokeStyle = c.fillStyle = "#fff";
      c.lineWidth = 3;
      c.beginPath();
      c.moveTo(left, 12);
      c.lineTo(left, floor);
      c.lineTo(graph.W - 10, floor);
      c.stroke();
      c.font = "600 30px sans-serif";
      c.fillText("Distance →", left + 90, graph.H - 12);
      c.save();
      c.translate(36, floor - 20);
      c.rotate(-Math.PI / 2);
      c.fillText("Red shift →", 0, 0);
      c.restore();
      c.strokeStyle = "#ffe066";
      c.beginPath();
      c.moveTo(x(0), y(0));
      c.lineTo(x(110), y(110));
      c.stroke();
      for (const [crore, score] of others) {
        c.beginPath();
        c.arc(x(crore), y(score), 7, 0, 7);
        c.fill();
      }
      c.fillStyle = "#ff7a3d";
      c.beginPath();
      c.arc(x(far), y(far), 13, 0, 7);
      c.fill();
      graph.done();
      n30Retag(ruler, old ? "Ruler: 1929, wrong" : "Ruler: corrected");
      n30Retag(farTag, `Distance: ${Math.round(far / shrink)} crore ly`);
      n30Retag(speedTag, `Moving away: ${n31Count(speed)} km/s`);
      n30Retag(ageTag, old ? "Age: 200 crore years" : "Age: 1,380 crore years");
      S.say(
        people
          ? "Henrietta Leavitt found the ruler stars, Vesto Slipher measured the shifts and Cecilia Payne read the dark lines. Georges Lemaître (1927) and Edwin Hubble (1929) found the straight line."
          : old
            ? "With the 1929 ruler every galaxy seemed 7 times too near, so the universe came out younger than the Earth's rocks. The ruler was wrong, not the idea."
            : `This galaxy's light was stretched towards red while space grew. You can also say the galaxy moves away at ${n31Count(speed)} km a second: two pictures of one shift.`,
      );
    };
    S.slider("Galaxy", [10, 100, far, 5], " crore ly", (v) => ((far = v), draw()));
    S.toggle("1929 ruler", false, (on) => ((old = on), draw()));
    S.toggle("Who found out", false, (on) => ((people = on), draw()));
  },
};

SIMS["oldest-light-sky"] = {
  title: "The oldest light, all round the sky",
  run(S) {
    const { T, scene } = S,
      [W, H] = [256, 128],
      rnd = n13Numbers(77, 1100),
      // warm and cool patches of many sizes, scattered evenly over the ball: [x, y, z, strength, sharpness]
      patches = Array.from({ length: 260 }, (_, i) => {
        const up = rnd[i] * 2 - 1,
          turn = rnd[i + 270] * Math.PI * 2,
          out = Math.sqrt(1 - up * up);
        return [out * Math.cos(turn), up, out * Math.sin(turn), rnd[i + 540] - 0.5, 120 + rnd[i + 810] * 700];
      }),
      field = new Float32Array(W * H),
      canvas = document.createElement("canvas"),
      g = canvas.getContext("2d"),
      skin = simMap(T, canvas, true),
      ball = new T.Mesh(new T.SphereGeometry(1.75, 48, 32), new T.MeshBasicMaterial({ map: skin })),
      gainTag = n30Tag(S, "Made 1,00,000 times stronger", [0, 2.35, 0]),
      warm = n30Tag(S, "Red: a touch warmer", [-2.9, -1.7, 0]),
      cool = n30Tag(S, "Blue: a touch cooler", [2.9, -1.7, 0]);
    let most = 0;
    canvas.width = W;
    canvas.height = H;
    const dots = g.createImageData(W, H);
    for (let j = 0; j < H; j++)
      for (let i = 0; i < W; i++) {
        const turn = (i / W) * Math.PI * 2,
          down = (j / H) * Math.PI,
          [x, y, z] = [Math.sin(down) * Math.cos(turn), Math.cos(down), Math.sin(down) * Math.sin(turn)];
        let sum = 0;
        for (const [px, py, pz, strong, sharp] of patches)
          sum += strong * Math.exp(sharp * (x * px + y * py + z * pz - 1));
        field[j * W + i] = sum;
        most = Math.max(most, Math.abs(sum));
      }
    ball.position.y = 0.3;
    scene.add(ball);
    n30Tag(S, "We are inside, looking out", [0, -2.2, 0]);
    n18View(S);
    const draw = (zeros) => {
      const gain = 10 ** zeros,
        show = gain / 1e5; // the real differences are about 1 part in 1 lakh
      for (let i = 0; i < W * H; i++) {
        const k = simClamp((field[i] / most) * show * 1.6, -1, 1),
          to = k > 0 ? [214, 48, 40] : [40, 80, 214];
        [226, 205, 150].forEach((base, c) => (dots.data[i * 4 + c] = simMix(base, to[c], Math.abs(k))));
        dots.data[i * 4 + 3] = 255;
      }
      g.putImageData(dots, 0, 0);
      skin.needsUpdate = true;
      warm.visible = cool.visible = zeros >= 4;
      n30Retag(gainTag, zeros ? `Made ${n31Count(gain)} times stronger` : "As even as it really is");
      S.say(
        zeros < 4
          ? "The oldest light comes from every direction, almost exactly the same everywhere. All of space was once hot and evenly filled."
          : "Made much stronger, tiny warm and cool patches show: differences of 1 part in a lakh. The slightly thicker spots grew into galaxies; the colours are made up.",
      );
    };
    S.slider("Stronger by (zeros)", [0, 5, 5, 1], "", draw);
    S.frame((dt) => {
      if (!S.calm) ball.rotation.y += dt * 0.12;
    });
  },
};

SIMS["helium-bean-sum"] = {
  title: "The helium sum",
  run(S) {
    const red = n18Dots(S, 0xff6b5e, 0.2, 16),
      blue = n18Dots(S, 0x4fa3ff, 0.2, 8),
      share = n30Tag(S, "Helium: 00 of 16 by weight = 100%", [0, 2.3, 0]),
      heliumTag = n30Tag(S, "Helium centres", [-2.0, 0.4, 0]),
      loneTag = n30Tag(S, "Hydrogen centres", [0, -1.45, 0]);
    n30Tag(S, "Red: proton", [3.4, 1.45, 0]);
    n30Tag(S, "Blue: neutron", [3.4, 0.9, 0]);
    n30Tag(S, "Old gas in the sky: about 25%", [0, -2.05, 0]);
    n18View(S);
    S.slider("Neutrons in 16", [0, 8, 2, 2], "", (neutrons) => {
      const bundles = neutrons / 2,
        lone = 16 - 2 * neutrons,
        percent = Math.round((neutrons * 2 * 100) / 16),
        at = (b) => -3.9 + b * 1.25;
      // each helium centre: two protons and two neutrons in a tight square
      red.put([
        ...Array.from({ length: bundles }, (_, b) => [
          [at(b) - 0.2, 1.4, 0],
          [at(b) + 0.2, 1.0, 0],
        ]).flat(),
        ...Array.from({ length: lone }, (_, i) => [-3.5 + (i % 8) * 1.0, -0.25 - (i >> 3) * 0.6, 0]),
      ]);
      blue.put(
        Array.from({ length: bundles }, (_, b) => [
          [at(b) + 0.2, 1.4, 0],
          [at(b) - 0.2, 1.0, 0],
        ]).flat(),
      );
      heliumTag.visible = bundles > 0;
      loneTag.visible = lone > 0;
      n30Retag(share, `Helium: ${neutrons * 2} of 16 by weight = ${percent}%`);
      S.say(
        neutrons === 2
          ? "With 2 neutrons in every 16 particles, a quarter of the weight becomes helium. Astronomers measure just that in the oldest gas: a clue from the first minutes."
          : neutrons
            ? `With ${neutrons} neutrons, helium would be ${percent}% of the weight. The oldest gas shows about 25%, so the first minutes did not go like this.`
            : "With no neutrons, no helium can form: every proton stays a hydrogen centre. The oldest gas shows about 25% helium, so there were neutrons.",
      );
    });
  },
};

SIMS["fog-clears-light"] = {
  title: "When the fog cleared",
  run(S) {
    const rnd = n13Numbers(5, 300),
      centres = n18Dots(S, 0xff6b5e, 0.13, 24),
      electrons = n18Dots(S, 0x7de0d0, 0.08, 24),
      light = n18Dots(S, 0xffe066, 0.045, 520),
      state = n30Tag(S, "Fog: light cannot cross", [0, 2.35, 0]),
      looseTag = n30Tag(S, "Loose electron", [0, 0, 0]),
      atomTag = n30Tag(S, "Atom", [0, 0, 0]),
      // where each centre sits, and how its loose electron is placed beside it
      home = (i) => [-3.9 + (i % 6) * 1.55 + rnd[i] * 0.5, -0.9 + Math.floor(i / 6) * 0.85 + rnd[i + 30] * 0.4];
    let heat = 4500,
      clock = 0;
    n30Tag(S, "Light", [-4.2, 0.95, 0]);
    n30Tag(S, "Red: centre of an atom", [-2.3, -1.9, 0]);
    n30Tag(S, "Green: electron", [2.7, -1.9, 0]);
    n18View(S);
    const draw = () => {
      const loose = simEase(heat, 2800, 3800),
        free = (i) => rnd[i + 60] < loose,
        firstFree = [...Array(24).keys()].find(free),
        firstAtom = [...Array(24).keys()].find((i) => !free(i)),
        path = [];
      centres.put([...Array(24).keys()].map((i) => [...home(i), 0]));
      electrons.put(
        [...Array(24).keys()].map((i) => {
          const [x, y] = home(i),
            shake = free(i) ? 0.12 : 0;
          return free(i)
            ? [
                x + 0.3 + rnd[i + 90] * 0.6 + shake * Math.sin(clock * 5 + i),
                y + 0.45 * (rnd[i + 120] - 0.5) + shake * Math.cos(clock * 4 + i * 2),
                0,
              ]
            : [x + 0.17, y + 0.06, 0];
        }),
      );
      // the light goes straight until a loose electron knocks it another way; the fewer are loose, the farther it goes
      let [x, y, turn, across] = [-4.6, 0.5, 0, false];
      for (let n = 0; n < 45 && !across; n++) {
        const reach = loose > 0.03 ? (0.45 / loose) * (0.5 + rnd[n + 150]) : 20,
          [dx, dy] = [Math.cos(turn), Math.sin(turn)];
        for (let far = 0; far < reach && !across; far += 0.11) {
          x += dx * 0.11;
          y = simClamp(y + dy * 0.11, -1.3, 2.0);
          x = Math.max(x, -4.6);
          across = x > 4.6;
          if (path.length < 520) path.push([x, y, 0.1]);
        }
        turn = (rnd[n + 200] - 0.5) * Math.PI * 2;
      }
      light.put(path);
      looseTag.visible = firstFree !== undefined;
      atomTag.visible = firstAtom !== undefined;
      if (looseTag.visible) looseTag.position.set(home(firstFree)[0] + 0.5, home(firstFree)[1] + 0.42, 0);
      if (atomTag.visible) atomTag.position.set(home(firstAtom)[0], home(firstAtom)[1] - 0.4, 0);
      n30Retag(state, across ? "Clear: light gets across" : loose < 1 ? "Thinning fog" : "Fog: light cannot cross");
      S.say(
        loose >= 1
          ? `At ${n31Count(heat)} degrees the electrons are loose, and light is knocked from one to the next. Space is a glowing fog, like milk stirred into water.`
          : loose > 0
            ? "As space cools, electrons join the centres to make atoms. Atoms let light pass, so the light gets farther before the next knock."
            : "Below about 3,000 degrees every electron is held in an atom. Light runs straight across: the fog has cleared, 3,80,000 years after the start.",
      );
    };
    S.slider("How hot", [2000, 6000, heat, 100], " K", (v) => ((heat = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt;
      draw();
    });
  },
};

SIMS["steady-or-bang"] = {
  title: "Two ideas: Big Bang or Steady State",
  run(S) {
    const { T } = S,
      rnd = n13Numbers(11, 1800),
      [HALF_W, HALF_H] = [2.05, 1.3],
      old = [-2.45, 2.45].map(() => n18Dots(S, 0xffe08a, 0.09, 60)),
      fresh = n18Dots(S, 0x6fe08a, 0.11, 30),
      counts = [-2.45, 2.45].map((x) => n30Tag(S, "00 galaxies here", [x, -1.35, 0]));
    let grown = 1.5,
      test = false;
    [-2.45, 2.45].forEach((x) =>
      n31Line(S, 0x8892b0, true).set(
        [
          [-1, -1],
          [1, -1],
          [1, 1],
          [-1, 1],
        ].map(([u, v]) => new T.Vector3(x + u * (HALF_W + 0.1), 0.4 + v * (HALF_H + 0.1), 0)),
      ),
    );
    n30Tag(S, "Big Bang idea", [-2.45, 2.25, 0]);
    n30Tag(S, "Steady State idea", [2.45, 2.25, 0]);
    n30Tag(S, "Green: new galaxy", [2.45, -1.9, 0]);
    n30Tag(S, "No new ones", [-2.45, -1.9, 0]);
    n18View(S);
    // the galaxies that are inside the window when space has grown `by` times, as [number, across, up]
    const inside = (by, count) =>
      [...Array(count).keys()]
        .map((i) => [i, (rnd[i] * 2 - 1) * HALF_W * by, (rnd[i + 600] * 2 - 1) * HALF_H * by])
        .filter(([, x, y]) => Math.abs(x) < HALF_W && Math.abs(y) < HALF_H);
    // Steady State: of those, the 28 that were made first, so that the window is always as full as before
    const steady = (by) =>
      inside(by, 600)
        .sort((a, b) => rnd[a[0] + 1200] - rnd[b[0] + 1200])
        .slice(0, 28);
    const draw = () => {
      // each window shows the same patch of sky while space grows. Left: 28 galaxies, there from the start. Right: as
      // galaxies drift out of the window, new ones are made in the gaps
      const before = steady(Math.max(1, grown - 0.3)).map(([i]) => i),
        seen = [inside(grown, 28).map(([, x, y]) => [x - 2.45, y + 0.4, 0]), []],
        born = [];
      for (const [i, x, y] of steady(grown)) (before.includes(i) ? seen[1] : born).push([x + 2.45, y + 0.4, 0]);
      old.forEach((dots, i) => dots.put(seen[i]));
      fresh.put(born);
      n30Retag(counts[0], seen[0].length === 1 ? "1 galaxy here" : `${seen[0].length} galaxies here`);
      n30Retag(counts[1], `${seen[1].length + born.length} galaxies here`);
      S.say(
        test
          ? "Far galaxies look younger, and a glow from a hot start fills the sky: two points for the Big Bang. Jayant Narlikar and Fred Hoyle kept testing rival ideas, as good science needs."
          : "Both ideas say space stretches. Big Bang idea: galaxies thin out, so long ago all was packed and hot. Steady State idea: new matter appears, and nothing ever changes.",
      );
    };
    S.slider("Space has grown", [1, 4, grown, 0.05], " times", (v) => ((grown = v), draw()));
    S.toggle("The test", false, (on) => ((test = on), draw()));
  },
};

/* ---------- black holes ---------- */
// [name, escape speed in km a second, how far the middle is from the surface in km, colour]
const N31_WORLDS = [
  ["The Moon", 2.4, 1737, 0xb8b8b0],
  ["The Earth", 11.2, 6371, 0x3d8bff],
  ["Jupiter", 60, 69911, 0xd9a066],
  ["The Sun", 618, 696000, 0xffc233],
  ["Black hole", 300000, 0, 0x05070f],
];
const N31_THROWS = [
  ["A cricket ball", 0.04],
  ["A bullet", 1],
  ["3 km a second", 3],
  ["A satellite's speed", 8],
  ["Voyager 1's speed", 17],
  ["70 km a second", 70],
  ["700 km a second", 700],
  ["Light", 300000],
];
SIMS["escape-speed-throw"] = {
  title: "Can it escape?",
  run(S) {
    const { T } = S,
      [X, FLOOR] = [0.9, -1.2],
      world = n30Ball(S, 2.4, 0x3d8bff, [X, FLOOR - 2.4, 0]),
      rim = n31Line(S, 0xffffff, true),
      ball = n30Ball(S, 0.16, 0xff7a3d, [X, FLOOR, 0.2]),
      path = n31Line(S, 0xffe066),
      worldTag = n30Tag(S, "The Earth", [X, FLOOR - 0.45, 0]),
      needs = n30Tag(S, "To escape: 3,00,000 km/s", [-2.6, 2.3, 0]),
      thrown = n30Tag(S, "Thrown at: 3,00,000 km/s", [-2.6, 1.75, 0]),
      who = n30Tag(S, "A satellite's speed", [-2.6, 1.2, 0]),
      result = n30Tag(S, "Climbs 00,00,000 km, falls back", [0, 0, 0]);
    let place = 1,
      pick = 3,
      clock = 0.5,
      top = 1,
      away = false;
    rim.set(n31Round(T, [X, FLOOR - 2.4], 2.5));
    n30Tag(S, "One throw, no engine, no air", [X, -2.2, 0]);
    n18View(S);
    const move = () => {
      const u = S.calm ? 0.5 : clock % 1;
      ball.position.y = FLOOR + 0.16 + (away ? u * 3.9 : top * 4 * u * (1 - u));
    };
    const draw = () => {
      const [name, escape, radius, colour] = N31_WORLDS[place],
        [what, speed] = N31_THROWS[pick],
        part = (speed / escape) ** 2,
        hole = !radius,
        climb = hole ? 0 : (radius * part) / (1 - part); // how high it gets above the ground, in km
      away = !hole && speed > escape;
      // the height is squeezed to fit: a climb of many world-widths still ends inside the picture
      top = hole ? 0 : Math.max(0.3, 3.4 * (1 - Math.exp((-climb / radius) * 1.5)));
      world.material.color.set(colour);
      path.set([new T.Vector3(X, FLOOR, 0.2), new T.Vector3(X, FLOOR + (away ? 3.9 : top) + 0.16, 0.2)]);
      n30Retag(worldTag, name);
      n30Retag(needs, `To escape: ${n31Count(escape)} km/s`);
      n30Retag(thrown, `Thrown at: ${n31Count(speed)} km/s`);
      n30Retag(who, what);
      n30Retag(
        result,
        hole
          ? "Cannot get out"
          : away
            ? "Gets away for ever"
            : `Climbs ${climb < 1 ? Math.round(climb * 1000) + " m" : n31Count(Math.round(climb)) + " km"}, falls back`,
      );
      result.position.set(X + 2.3, FLOOR + (away ? 2.6 : top) + 0.55, 0.2);
      move();
      S.say(
        hole
          ? "At a black hole's edge the escape speed is the speed of light, so nothing gets out, not even light. From far away, a black hole pulls just like a star of the same mass."
          : away
            ? `${what} beats the escape speed of ${name.replace("The", "the")}. Gravity pulls back all the way, but never brings it back.`
            : `${what} is slower than the escape speed, so gravity stops it and brings it back. The heights are squeezed to fit the picture.`,
      );
    };
    n24Chips(
      S,
      N31_WORLDS.map(([name]) => name.replace("The ", "")),
      place,
      (i) => ((place = i), draw()),
    );
    S.slider("Throw", [0, 7, pick, 1], "", (v) => ((pick = v), draw()));
    S.frame((dt) => {
      if (S.calm) return;
      clock += dt * 0.35;
      move();
    });
  },
};

const N31_LIMIT = 1.4; // Suns: the heaviest white dwarf
const N31_UNSURE = [2, 3]; // Suns: somewhere here is the heaviest neutron star; the exact figure is not known
SIMS["three-star-endings"] = {
  title: "Three endings of a star",
  run(S) {
    const { T } = S,
      Y = 0.75,
      at = (mass) => -4.5 + ((mass - 0.5) / 4.5) * 9,
      core = n30Ball(S, 1, 0xdfe9ff, [0, Y, 0]),
      edge = n31Line(S, 0xffffff, true),
      squeeze = [0, 1, 2, 3].map(() => simArrow(S, 0xffffff, 0.06)),
      push = [0, 1, 2, 3].map(() => simArrow(S, 0x7de0d0, 0.06)),
      kind = n30Tag(S, "White dwarf", [0, 2.35, 0]),
      size = n30Tag(S, "About as big as the Earth", [0, -0.8, 0]),
      pushTag = n30Tag(S, "Green: electrons push", [3.1, Y, 0]),
      marker = n30Ball(S, 0.2, 0xffe066, [0, -1.8, 0.2]);
    // the strip of masses: white dwarfs, neutron stars, the stretch nobody is sure of, black holes
    [
      [0.5, N31_LIMIT, 0xdfe9ff],
      [N31_LIMIT, N31_UNSURE[0], 0xb388eb],
      [N31_UNSURE[0], N31_UNSURE[1], 0x8892b0],
      [N31_UNSURE[1], 5, 0x3a4066],
    ].forEach(([from, to, colour]) =>
      n30Box(S, [at(to) - at(from) - 0.04, 0.22, 0.1], colour, [(at(from) + at(to)) / 2, -1.8, 0]),
    );
    n30Tag(S, "White: gravity", [-3.3, Y, 0]);
    n30Tag(S, "1.4: Chandrasekhar's limit", [-2.3, -1.4, 0]);
    n30Tag(S, "Nobody knows exactly", [at(2.5) + 0.9, -2.25, 0]);
    n30Tag(S, "Sizes not to scale", [-3.1, -2.25, 0]);
    n18View(S);
    S.slider("Core weighs", [0.5, 5, 1.2, 0.1], " Suns", (mass) => {
      const dwarf = mass <= N31_LIMIT,
        hole = mass >= N31_UNSURE[1],
        unsure = !dwarf && !hole && mass >= N31_UNSURE[0],
        // a heavier white dwarf is smaller; a black hole's edge is 3 km out for each Sun of mass
        r = dwarf ? (0.5 / mass) ** (1 / 3) : hole ? 0.13 * mass : 0.3;
      core.scale.setScalar(r);
      core.material.color.set(dwarf ? 0xdfe9ff : hole ? 0x05070f : 0xb388eb);
      edge.set(n31Round(T, [0, Y], r + 0.02));
      edge.line.position.z = r;
      edge.line.visible = hole;
      [0, 1, 2, 3].forEach((i) => {
        const [dx, dy] = [Math.cos([30, 150, 210, 330][i] * DEG), Math.sin([30, 150, 210, 330][i] * DEG)];
        squeeze[i].set(dx * (r + 1.45), Y + dy * (r + 1.45), 0, -dx * 0.6, -dy * 0.6, 0);
        push[i].set(dx * (r + 0.06), Y + dy * (r + 0.06), 0, dx * 0.5, dy * 0.5, 0);
        push[i].g.visible = !hole;
      });
      pushTag.visible = !hole;
      marker.position.x = at(mass);
      n30Retag(
        kind,
        dwarf ? "White dwarf" : hole ? "Black hole" : unsure ? "Neutron star or black hole?" : "Neutron star",
      );
      n30Retag(
        size,
        dwarf
          ? "About as big as the Earth"
          : hole
            ? `Edge: ${Math.round(mass * 3)} km from the middle`
            : "About 20 km across",
      );
      n30Retag(pushTag, dwarf ? "Green: electrons push" : "Green: neutrons push");
      S.say(
        dwarf
          ? `A core of ${mass} Suns ends as a white dwarf, held up by crowded electrons. Chandrasekhar found the 1.4 line in 1930, aged 19; so did Edmund Stoner and Wilhelm Anderson.`
          : unsure
            ? "Somewhere between about 2 and 3 Suns even crowded neutrons cannot hold a core up. Nobody knows the exact line: the rule is not neat."
            : hole
              ? "Nothing can hold this core up: it falls inside its own edge, a black hole. Amal Kumar Raychaudhuri's equation (Kolkata, 1955) helped to show that such a fall cannot stop."
              : "Past 1.4 Suns the electrons give way, and the core falls in until neutrons crowd together. Eddington, a famous astronomer, called this absurd; Chandrasekhar was right.",
      );
    });
  },
};

// the path of light past a black hole, in steps of the edge's radius: it starts far to the left, `aim` above the line
// through the middle, going right. Gives the points [x, y], whether it was caught, and how far it was turned (degrees)
const n31LightPath = (aim) => {
  const pts = [];
  let [x, y, vx, vy] = [-9.5, aim, 1, 0],
    caught = false;
  for (let n = 0; n < 4000 && !caught && Math.abs(x) < 9.6 && Math.abs(y) < 6; n++) {
    const r = Math.hypot(x, y),
      pull = (-1.5 * aim * aim) / r ** 5; // the bending of light in Einstein's gravity, for an edge of radius 1
    vx += pull * x * 0.01;
    vy += pull * y * 0.01;
    x += vx * 0.01;
    y += vy * 0.01;
    caught = r < 1;
    if (n % 8 === 0) pts.push([x, y]);
  }
  return { pts, caught, turned: Math.round(Math.abs(Math.atan2(vy, vx)) / DEG) };
};
const N31_HOLES = [
  ["The Earth's mass", "9 mm out: a marble"],
  ["1 Sun", "3 km out: a short walk"],
  ["10 Suns", "30 km out: a big city"],
  ["Our galaxy's middle", "1.2 crore km out"],
  ["Galaxy M87's middle", "1,900 crore km out"],
];
SIMS["black-hole-shadow"] = {
  title: "Light near a black hole",
  run(S) {
    const { T } = S,
      [X, Y, STEP] = [0.6, 0.35, 0.5],
      place = ([x, y]) => new T.Vector3(X + x * STEP, Y + y * STEP, 0),
      hole = n18Disc(S, 0x000000, 1),
      ray = n18Dots(S, 0xff7a3d, 0.06, 520),
      end = n30Tag(S, "Orange ray: turned 000°", [-2.6, -1.65, 0]),
      massTag = n30Tag(S, "Mass: Our galaxy's middle", [-2.5, -2.2, 0]),
      edgeTag = n30Tag(S, "Edge: 1,900 crore km out", [2.6, -2.2, 0]);
    let aim = 2.8;
    hole.scale.setScalar(STEP);
    hole.position.set(X, Y, 0);
    n31Line(S, 0xffffff, true).set(n31Round(T, [X, Y], STEP));
    n31Line(S, 0x7de0d0, true).set(n31Round(T, [X, Y], STEP * Math.sqrt(6.75)));
    for (const far of [1.2, 2.2, 3.0, 3.6])
      for (const side of [1, -1]) n31Line(S, 0xb9a85a).set(n31LightPath(far * side).pts.map(place));
    n30Tag(S, "Edge", [X, Y - 0.82, 0]);
    n30Tag(S, "Green ring: shadow", [X, Y + 1.6, 0]);
    n30Tag(S, "Light rays", [-3.9, Y + 2.0, 0]);
    n18View(S);
    const draw = () => {
      const { pts, caught, turned } = n31LightPath(aim);
      ray.put(pts.map(([x, y]) => [X + x * STEP, Y + y * STEP, 0.1]));
      n30Retag(end, caught ? "Orange ray: caught" : `Orange ray: turned ${turned}°`);
      S.say(
        caught
          ? "The orange ray is aimed inside the green ring, so it ends inside the edge. No light reaches us from there: a dark shadow, 2.6 times as wide as the edge."
          : `Outside the green ring, the ray is bent by ${turned}° and gets away. Such bent light makes the bright ring in the 2019 picture, built from eight telescopes' data. A model.`,
      );
    };
    S.slider("Aim (edge = 1)", [0.2, 3.6, aim, 0.1], "", (v) => ((aim = v), draw()));
    S.slider("Mass", [0, 4, 2, 1], "", (i) => {
      n30Retag(massTag, `Mass: ${N31_HOLES[i][0]}`);
      n30Retag(edgeTag, `Edge: ${N31_HOLES[i][1]}`);
    });
  },
};

const N31_STAR = 20; // Suns: the mass of the star that can be seen (about that of the star in Cygnus X-1)
SIMS["unseen-partner-star"] = {
  title: "Find the unseen partner",
  run(S) {
    const { T } = S,
      [Y, APART, FLAT] = [0.5, 4.2, 0.42],
      star = n30Ball(S, 0.3, 0x9fc4ff, [0, Y, 0]),
      partner = n18Disc(S, 0x000000, 1),
      rim = n31Line(S, 0xffffff, true),
      track = n31Line(S, 0xffe066, true),
      starTag = n30Tag(S, "Star we can see", [0, 0, 0]),
      partnerTag = n30Tag(S, "Black hole", [0, 0, 0]),
      speedTag = n30Tag(S, "Star's speed: 000 km/s", [-2.6, -1.6, 0]),
      lapTag = n30Tag(S, "One lap: 00.0 days", [2.6, -1.6, 0]),
      massTag = n30Tag(S, "Hidden mass: 00 Suns", [-2.6, -2.15, 0]);
    let hidden = 10,
      shown = false,
      lap = 0.12,
      clock = 0;
    partner.scale.setScalar(0.22);
    rim.set(n31Round(T, [0, 0], 0.22));
    n30Ball(S, 0.07, 0xffffff, [0, Y, 0]);
    n30Tag(S, "Middle", [0, Y - 0.35, 0]);
    n30Tag(S, "Model, not to scale", [2.6, -2.15, 0]);
    n18View(S);
    const draw = () => {
      const both = N31_STAR + hidden,
        out = (APART * hidden) / both, // how far the star is from the middle; the partner is on the other side
        turn = (lap + clock) * Math.PI * 2,
        [dx, dy] = [Math.cos(turn), Math.sin(turn) * FLAT],
        days = 5.6 * Math.sqrt(40 / both);
      star.position.set(dx * out, Y + dy * out, 0);
      partner.position.set(-dx * (APART - out), Y - dy * (APART - out), 0);
      rim.line.position.copy(partner.position);
      partner.visible = rim.line.visible = partnerTag.visible = shown && hidden > 0;
      track.set(n31Round(T, [0, 0], 1).map((p) => p.set(p.x * out, Y + p.y * out * FLAT, 0)));
      starTag.position.set(star.position.x, star.position.y + 0.6, 0);
      partnerTag.position.set(partner.position.x, partner.position.y + (partner.position.y < Y ? 0.5 : -0.5), 0);
      n30Retag(speedTag, `Star's speed: ${Math.round((47 * hidden) / Math.sqrt(both))} km/s`);
      n30Retag(lapTag, hidden ? `One lap: ${days.toFixed(1)} days` : "No laps at all");
      n30Retag(massTag, `Hidden mass: ${hidden} Suns`);
      S.say(
        !hidden
          ? "With nothing beside the star, the star does not swing at all."
          : `The star swings round a point in empty space, so something unseen pulls. The size and speed of the swing give its mass: ${hidden} Suns. Cygnus X-1 was found like this in 1971.`,
      );
    };
    S.slider("Hidden mass", [0, 30, hidden, 1], " Suns", (v) => ((hidden = v), draw()));
    S.slider("Turn", [0, 1, lap, 0.02], " lap", (v) => ((lap = v), draw()));
    S.toggle("Show partner", false, (on) => ((shown = on), draw()));
    S.frame((dt) => {
      if (S.calm || !hidden) return;
      clock += (dt * 0.12 * Math.sqrt(N31_STAR + hidden)) / Math.sqrt(40);
      draw();
    });
  },
};

/* ---------- dark matter and dark energy ---------- */
const N31_TENT_AT = 10; // centimetres from the pencil to the hidden stack
const N31_ROUNDS = [3, 5, 2]; // the coins hidden in each round
SIMS["hidden-coins-seesaw"] = {
  title: "The hidden coins see-saw",
  run(S) {
    const { T, scene } = S,
      [PIVOT, CM] = [-0.7, 0.3],
      beam = new T.Group(),
      gold = simMat(T, 0xe2b93b, 0.4),
      coin = () => new T.Mesh(new T.CylinderGeometry(0.34, 0.34, 0.11, 24), gold),
      mine = Array.from({ length: 8 }, (_, i) => simAt(coin(), 0, 0.14 + i * 0.12, 0)),
      theirs = Array.from({ length: 5 }, (_, i) => simAt(coin(), -N31_TENT_AT * CM, 0.14 + i * 0.12, 0)),
      tent = simShape(T, new T.ConeGeometry(0.62, 0.95, 4), 0xf2efe6, [-N31_TENT_AT * CM, 0.55, 0]),
      tentTag = n30Tag(S, "? coins, 10 cm out", [0, 0, 0]),
      mineTag = n30Tag(S, "0 coins, 00 cm out", [0, 0, 0]),
      result = n30Tag(S, "Balanced: 0 × 00 ÷ 10 = 0 hidden", [0, 2.3, 0]);
    let round = 0,
      coins = 2,
      out = 10,
      lifted = false;
    beam.add(simShape(T, new T.BoxGeometry(9, 0.14, 0.9), 0xd9a066, [0, 0, 0]), tent, ...mine, ...theirs);
    beam.position.y = PIVOT;
    scene.add(beam, simShape(T, new T.ConeGeometry(0.5, 0.8, 3), 0x8892b0, [0, PIVOT - 0.48, 0]));
    tent.rotation.y = Math.PI / 4;
    n30Tag(S, "Pencil", [0, PIVOT - 1.15, 0]);
    n18View(S);
    const draw = () => {
      const hidden = N31_ROUNDS[round],
        turn = coins * out - hidden * N31_TENT_AT, // how much harder your side turns the ruler than the hidden side
        lean = simClamp(-turn / 60, -0.2, 0.2),
        on = (cm, up) => [cm * CM * Math.cos(lean) - up * Math.sin(lean), PIVOT + cm * CM * Math.sin(lean) + up, 0];
      beam.rotation.z = lean;
      mine.forEach((one, i) => {
        one.visible = i < coins;
        one.position.x = out * CM;
      });
      theirs.forEach((one, i) => (one.visible = lifted && i < hidden));
      tent.visible = !lifted;
      n30Retag(tentTag, lifted ? `${hidden} coins, 10 cm out` : "? coins, 10 cm out");
      n30Retag(mineTag, `${coins} coins, ${out} cm out`);
      tentTag.position.set(...on(-N31_TENT_AT, 1.45));
      mineTag.position.set(...on(out, 0.55 + coins * 0.12));
      n30Retag(
        result,
        turn
          ? turn > 0
            ? "Tips to your side"
            : "Tips to the hidden side"
          : `Balanced: ${coins} × ${out} ÷ 10 = ${hidden} hidden`,
      );
      S.say(
        turn
          ? "The see-saw tips, so the two sides do not match yet. Change your coins or how far out they sit until the ruler lies level."
          : `Level! Your coins × their distance equals the hidden coins × 10 cm, so ${hidden} are hidden. Dark matter is weighed the same way: by its pull, never seen.`,
      );
    };
    n24Chips(S, ["Round 1", "Round 2", "Round 3"], round, (i) => ((round = i), draw()));
    S.slider("Your coins", [1, 8, coins, 1], "", (v) => ((coins = v), draw()));
    S.slider("How far out", [2, 14, out, 1], " cm", (v) => ((out = v), draw()));
    S.toggle("Lift the tent", false, (on) => ((lifted = on), draw()));
  },
};

SIMS["bullet-cluster-pull"] = {
  title: "Two clusters crash: where is the pull?",
  run(S) {
    const rnd = n13Numbers(23, 200),
      stars = n18Dots(S, 0xffe08a, 0.08, 60),
      gas = [0, 1].map(() => n18Disc(S, 0xff5fa2, 0.6)),
      pull = [0, 1].map(() => n18Disc(S, 0x3d8bff, 0.38)),
      starTag = n30Tag(S, "Galaxies", [0, 0, 0]),
      gasTag = n30Tag(S, "Pink: hot gas", [0, 0, 0]),
      pullTag = n30Tag(S, "Blue: where the pull is", [0, 0, 0]);
    let t = 0.8,
      showGas = true,
      showPull = true;
    n30Tag(S, "Measured: gas, galaxies, pull", [-2.2, -2.0, 0]);
    n30Tag(S, "Not known: what pulls", [2.9, -2.0, 0]);
    n18View(S);
    const draw = () => {
      // the galaxies and the pull pass straight through; the two gas clouds hit each other and fall behind
      const mid = [1, -1].map((side) => side * simMix(-3.3, 2.9, t)),
        cloud = [1, -1].map(
          (side) => side * (t < 0.42 ? simMix(-3.3, 2.9, t) : simMix(-0.7, 0.75, simSpan(t, 0.42, 1))),
        );
      stars.put(
        Array.from({ length: 60 }, (_, i) => [
          mid[i % 2] + (rnd[i] - 0.5) * 2.0,
          0.6 + (rnd[i + 60] - 0.5) * 1.9,
          0.1,
          0.7 + rnd[i + 120],
        ]),
      );
      gas.forEach((one, i) => {
        one.visible = showGas;
        one.position.set(cloud[i], 0.6, -0.1);
        one.scale.set(t < 0.42 ? 1.0 : 0.75, 0.95, 1);
      });
      pull.forEach((one, i) => {
        one.visible = showPull;
        one.position.set(mid[i], 0.6, -0.2);
        one.scale.setScalar(1.45);
      });
      starTag.position.set(mid[0], 2.3, 0);
      gasTag.visible = showGas;
      gasTag.position.set(cloud[1], -0.75, 0);
      pullTag.visible = showPull;
      pullTag.position.set(mid[1], -1.35, 0);
      S.say(
        t < 0.42
          ? "Fritz Zwicky (clusters, 1933) and Vera Rubin (galaxies, 1970s) found pulls far too strong for what we see. Here two clusters fall together; blue maps the pull, from bent light."
          : "The galaxies passed through, but the gas clouds hit and fell behind. The pull stayed with the galaxies: something unseen passed through too, or gravity works differently. Still argued.",
      );
    };
    S.slider("Time", [0, 1, t, 0.02], "", (v) => ((t = v), draw()));
    S.toggle("Gas", true, (on) => ((showGas = on), draw()));
    S.toggle("Pull map", true, (on) => ((showPull = on), draw()));
  },
};

// the three parts of the universe today, out of 100: atoms, dark matter, dark energy
const N31_SHARES = [5, 27, 68];
SIMS["universe-budget-100"] = {
  title: "The universe as 100 squares",
  run(S) {
    const { T } = S,
      paints = [0xffd23d, 0x3d8bff, 0x9b5fe0].map((colour) => n11Flat(T, colour)),
      cells = Array.from({ length: 100 }, (_, i) => {
        const cell = new T.Mesh(new T.PlaneGeometry(0.36, 0.36), paints[0]);
        cell.position.set(-4.1 + (i % 10) * 0.42, 2.25 - Math.floor(i / 10) * 0.42, 0);
        S.scene.add(cell);
        return cell;
      }),
      tags = [
        n30Tag(S, "Yellow: atoms, 00", [2.6, 1.7, 0]),
        n30Tag(S, "Blue: dark matter, 00", [2.6, 0.9, 0]),
        n30Tag(S, "Purple: dark energy, 00", [2.6, 0.1, 0]),
      ],
      sizeTag = n30Tag(S, "Space: 0.00 times today's size", [2.6, -1.0, 0]);
    n30Tag(S, "Stars, air, you", [2.6, 1.3, 0]);
    n30Tag(S, "Nobody knows what", [2.6, 0.5, 0]);
    n30Tag(S, "Nobody knows what", [2.6, -0.3, 0]);
    n18View(S);
    S.slider("Size of space", [0.2, 2, 1, 0.05], " × today", (grown) => {
      // matter thins out as space grows; in the simplest idea, dark energy stays the same in every bit of space
      const thin = grown ** -3,
        all = (N31_SHARES[0] + N31_SHARES[1]) * thin + N31_SHARES[2],
        atoms = Math.round((N31_SHARES[0] * thin * 100) / all),
        dark = Math.round((N31_SHARES[1] * thin * 100) / all),
        parts = [atoms, dark, 100 - atoms - dark];
      cells.forEach((cell, i) => (cell.material = paints[i < atoms ? 0 : i < atoms + dark ? 1 : 2]));
      ["Yellow: atoms", "Blue: dark matter", "Purple: dark energy"].forEach((name, i) =>
        n30Retag(tags[i], `${name}, ${parts[i]}`),
      );
      n30Retag(sizeTag, `Space: ${grown.toFixed(2)} times today's size`);
      S.say(
        grown < 0.95
          ? "When space was smaller, matter was packed closer and made up most of the 100. This is worked out, on the idea that dark energy stays the same in every bit of space."
          : grown > 1.05
            ? "As space grows, matter thins out. If dark energy does not thin (one idea, still being tested), its share keeps growing and the stretching speeds up."
            : "Today only 5 parts in 100 are atoms: every star, planet and living being. The pull of dark matter and the push of dark energy are measured, but what they are, nobody knows.",
      );
    });
  },
};
