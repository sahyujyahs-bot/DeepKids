/* 3D scenes about switches, making a circuit, short circuits and storing charge (list: app/content/3d_sims/batch03.md:
   electricity.switches, electricity.circuits, electricity.storing-charge). They use the circuit builder of
   12-sims-electric.js (circuitSolve, circuitDraw, circuitTable). Engine: 12-sim-engine.js. */

const SWITCH_MAINS = "Wall sockets are for electricians only.";

// a table and a camera looking down at it from the front
const switchBench = (S, w, d, eye = [0, 5.4, 5.7], high = 0.75) => {
  circuitTable(S, w, d);
  S.orbit.target.set(0, high, 0);
  S.camera.position.set(eye[0] * 1.15, high + (eye[1] - high) * 1.15, eye[2] * 1.15);
  Object.assign(S.orbit, { minDistance: 3, maxDistance: 24, maxPolarAngle: 1.45 });
};
// the names every circuit needs: the wire, and the blue dots on the move (and the yellow arrows, when they are shown)
const switchNames = (S, wire, dots, arrows) => {
  life4Name(S, "Wire", wire, 0.6);
  life4Name(S, "Blue dots: charge", dots, 0.6);
  if (S.calm) life4Name(S, "Yellow arrows: current", arrows, 0.6);
};
const switchWire = (parts, a, b, path) => parts.push({ kind: "wire", a, b, path });
// one torch cell of 1.5 volts, its − end at the start of the path
const switchCell = (parts, a, b, path) => parts.push({ kind: "cell", a, b, volts: 1.5, ohms: 0.05, path });
// a small bulb made to be fully bright on the push it is given (1.5 volts for each cell in the battery)
const switchBulb = (parts, a, b, path, out = false, volts = 1.5) =>
  parts.push({ kind: "bulb", a, b, ohms: 5 * (volts / 1.5) ** 2, rated: 0.45, out, path });
const switchLit = (bench, parts) =>
  parts.some((p, i) => p.kind === "bulb" && circuitBrightness(p, bench.amps[i]) > 0.15);

SIMS["switch-build"] = {
  title: "Build a paper clip switch",
  run(S) {
    const parts = [];
    let press = 100,
      loose = false,
      wobble = 0;
    switchBench(S, 5.6, 4.6);
    switchCell(parts, "minus", "plus", [
      [-0.5, 1.5],
      [0.5, 1.5],
    ]);
    switchWire(parts, "plus", "bl", [
      [0.5, 1.5],
      [2.3, 1.5],
      [2.3, -1],
      [1.7, -1],
    ]);
    switchBulb(parts, "bl", "br", [
      [1.7, -1],
      [0.5, -1],
    ]);
    switchWire(parts, "br", "sa", [
      [0.5, -1],
      [0, -1],
    ]);
    const sw = {
      kind: "switch",
      a: "sa",
      b: "sb",
      open: false,
      path: [
        [0, -1],
        [-1.2, -1],
      ],
    };
    parts.push(sw);
    switchWire(parts, "sb", "minus", [
      [-1.2, -1],
      [-2.3, -1],
      [-2.3, 1.5],
      [-0.5, 1.5],
    ]);
    const bench = circuitDraw(S, parts);
    bench.arrows(S.calm);
    life4Name(S, "Battery", [0, 0.1, 2.2], 0.7);
    life4Name(S, "Bulb", [1.1, 1.7, -1], 0.7);
    life4Name(S, "Moving clip", [-0.6, 1.0, -1], 0.6);
    life4Name(S, "Card: no current", [-0.6, 0.1, -0.2], 0.55);
    life4Name(S, "Pin", [0.2, 0.55, -1], 0.6);
    life4Name(S, "Pin", [-1.4, 0.55, -1], 0.6);
    switchNames(S, [2.3, 0.4, 0.2], [-2.3, 0.4, 1.0], [-2.3, 0.9, 1.6]);
    const show = () => {
      const down = press >= 50;
      sw.open = !down;
      bench.update();
      S.say(
        !down
          ? "The clip is lifted off the pin, so there is a gap. Charge cannot go round and the bulb is dark."
          : loose
            ? `The pin is loose, so the clip touches it only now and then and the bulb flickers.${S.calm ? " (Flicker is off because you asked for less motion.)" : ""}`
            : "The clip touches both pins, so the loop is complete and the bulb lights. A switch is a gap that you can close.",
      );
    };
    S.slider("Press the clip", [0, 100, 100, 1], "", (v) => {
      press = v;
      show();
    });
    S.toggle("Loose pin", false, (v) => {
      loose = v;
      show();
    });
    S.frame((dt) => {
      if (!S.calm) bench.step(dt);
      if (loose && press >= 50 && !S.calm && (wobble -= dt) <= 0) {
        wobble = 0.05 + Math.random() * 0.15;
        sw.open = Math.random() < 0.5;
        bench.update();
      }
    });
    life4Lift(S);
  },
};

SIMS["two-switches-one-bulb"] = {
  title: "Two switches, one bulb",
  run(S) {
    const names = [life4Name(S, "", [0, 0, 0], 0.7), life4Name(S, "", [0, 0, 0], 0.7)],
      bulbName = life4Name(S, "Bulb", [0, 0, 0], 0.7),
      board = mechText(S, [-2.7, 3.6, -2.2], 0.0075, 5, true),
      sw = [{ open: false }, { open: false }];
    let side = false,
      shown = false,
      bench = null,
      ready = false;
    switchBench(S, 5.6, 4.6, [0, 6.2, 6], 1.7);
    const home = S.orbit.target.clone();
    life4Name(S, "Battery", [0, 0.1, 2.2], 0.7);
    switchNames(S, [2.35, 0.4, 0.2], [-2.35, 0.4, 0.2], [-2.35, 0.9, 1.0]);
    const bar = (a, b, x0, x1, z, k) => ({
      kind: "switch",
      a,
      b,
      open: sw[k].open,
      path: [
        [x0, z],
        [x1, z],
      ],
    });
    const build = () => {
      if (!ready) return;
      bench?.remove();
      const parts = [];
      switchCell(parts, "minus", "plus", [
        [-0.5, 1.5],
        [0.5, 1.5],
      ]);
      if (side) {
        // side by side: each switch has its own path from the + end to the bulb
        switchWire(parts, "plus", "j", [
          [0.5, 1.5],
          [2.35, 1.5],
          [2.35, -0.5],
          [1.9, -0.5],
        ]);
        switchWire(parts, "j", "k", [
          [2.35, -0.5],
          [2.35, -1.7],
          [1.9, -1.7],
        ]);
        parts.push(bar("j", "m2", 1.9, 0.9, -0.5, 1), bar("k", "m1", 1.9, 0.9, -1.7, 0));
        switchWire(parts, "m1", "m", [
          [0.9, -1.7],
          [0.2, -1.7],
          [0.2, -1.1],
        ]);
        switchWire(parts, "m2", "m", [
          [0.9, -0.5],
          [0.2, -0.5],
          [0.2, -1.1],
        ]);
        switchWire(parts, "m", "bl", [
          [0.2, -1.1],
          [-0.1, -1.1],
        ]);
        switchBulb(parts, "bl", "br", [
          [-0.1, -1.1],
          [-1.2, -1.1],
        ]);
        switchWire(parts, "br", "minus", [
          [-1.2, -1.1],
          [-2.35, -1.1],
          [-2.35, 1.5],
          [-0.5, 1.5],
        ]);
      } else {
        // in a row: one path through both switches and the bulb
        switchWire(parts, "plus", "s1a", [
          [0.5, 1.5],
          [2.35, 1.5],
          [2.35, -1.2],
          [1.9, -1.2],
        ]);
        parts.push(bar("s1a", "s1b", 1.9, 0.9, -1.2, 0));
        switchWire(parts, "s1b", "s2a", [
          [0.9, -1.2],
          [0.6, -1.2],
        ]);
        parts.push(bar("s2a", "s2b", 0.6, -0.4, -1.2, 1));
        switchWire(parts, "s2b", "bl", [
          [-0.4, -1.2],
          [-0.6, -1.2],
        ]);
        switchBulb(parts, "bl", "br", [
          [-0.6, -1.2],
          [-1.7, -1.2],
        ]);
        switchWire(parts, "br", "minus", [
          [-1.7, -1.2],
          [-2.35, -1.2],
          [-2.35, 1.5],
          [-0.5, 1.5],
        ]);
      }
      bench = circuitDraw(S, parts);
      bench.arrows(S.calm);
      const lit = switchLit(bench, parts);
      names[0].userData.set("Switch 1");
      names[1].userData.set("Switch 2");
      names[0].position.set(1.4, 0.95, side ? -1.7 : -1.2);
      names[1].position.set(side ? 1.4 : 0.1, 0.1, side ? -0.2 : -0.6);
      bulbName.position.set(side ? -0.65 : -1.15, 1.7, side ? -1.1 : -1.2);
      const now = (k) => (sw[k].open ? "open" : "closed"),
        row = (a, b) => `${a ? "closed" : "open"}, ${b ? "closed" : "open"}`;
      board.sp.visible = shown;
      board.set(
        side
          ? [
              "Side by side: ONE is enough",
              ...[
                [0, 0],
                [1, 0],
                [0, 1],
                [1, 1],
              ].map(
                ([a, b]) =>
                  `${a === +!sw[0].open && b === +!sw[1].open ? "▶ " : ""}${row(a, b)}: ${a || b ? "lit" : "dark"}`,
              ),
            ]
          : [
              "In a row: BOTH are needed",
              ...[
                [0, 0],
                [1, 0],
                [0, 1],
                [1, 1],
              ].map(
                ([a, b]) =>
                  `${a === +!sw[0].open && b === +!sw[1].open ? "▶ " : ""}${row(a, b)}: ${a && b ? "lit" : "dark"}`,
              ),
            ],
      );
      S.say(
        side
          ? `Switch 1 is ${now(0)}, switch 2 is ${now(1)}. Side by side, each switch is its own path, so one closed is enough. ${lit ? "The bulb is lit." : "Both paths have a gap."}`
          : `Switch 1 is ${now(0)}, switch 2 is ${now(1)}. In a row there is one path, so both must be closed. ${lit ? "The bulb is lit." : "A gap anywhere stops the loop."}`,
      );
    };
    S.toggle("Switch 1 closed", true, (v) => {
      sw[0].open = !v;
      build();
    });
    S.toggle("Switch 2 closed", true, (v) => {
      sw[1].open = !v;
      build();
    });
    S.toggle("Side by side", false, (v) => {
      side = v;
      build();
    });
    S.toggle("Show the rule", false, (v) => {
      shown = v;
      build();
    });
    const eye = S.camera.position.clone();
    life4Lift(S);
    const lifted = S.orbit.target.clone().sub(home);
    S.slider("Look from", [0, 1, 0, 0.01], "", (v) =>
      S.camera.position.set(eye.x + v * 5.75, eye.y - v * 1.6, eye.z - v * 0.8).add(lifted),
    );
    ready = true;
    build();
    S.frame((dt) => S.calm || bench.step(dt));
  },
};

SIMS["staircase-switches"] = {
  title: "The staircase puzzle",
  run(S) {
    const state = [0, 0], // which path each two-way switch touches: 0 the back path A, 1 the front path B
      parts = [],
      levers = [];
    let bench = null;
    switchBench(S, 5.8, 4.8, [0, 6.8, 5.2]);
    const hinge = (n, x) =>
      [0, 1].forEach((k) => {
        const p = {
          kind: "switch",
          a: `c${n}`,
          b: `${"ud"[k]}${n}`,
          open: false,
          path: [
            [x, 0],
            [x + (n === 1 ? 1 : -1), k ? 0.8 : -0.8],
          ],
        };
        levers.push([n - 1, k, p]);
        parts.push(p);
      });
    hinge(1, -1.9);
    hinge(2, 1.9);
    switchWire(parts, "u2", "u1", [
      [0.9, -0.8],
      [-0.9, -0.8],
    ]);
    switchWire(parts, "d2", "d1", [
      [0.9, 0.8],
      [-0.9, 0.8],
    ]);
    switchWire(parts, "c1", "bl", [
      [-1.9, 0],
      [-2.5, 0],
      [-2.5, -1.9],
      [-1.6, -1.9],
    ]);
    switchBulb(parts, "bl", "br", [
      [-1.6, -1.9],
      [-0.4, -1.9],
    ]);
    switchWire(parts, "br", "minus", [
      [-0.4, -1.9],
      [1.2, -1.9],
    ]);
    switchCell(parts, "minus", "plus", [
      [1.2, -1.9],
      [2.2, -1.9],
    ]);
    switchWire(parts, "plus", "c2", [
      [2.2, -1.9],
      [2.5, -1.9],
      [2.5, 0],
      [1.9, 0],
    ]);
    bench = circuitDraw(S, parts);
    bench.arrows(S.calm);
    life4Name(S, "Downstairs switch", [-1.9, 0.1, 1.3], 0.6);
    life4Name(S, "Upstairs switch", [1.9, 0.1, 1.3], 0.6);
    life4Name(S, "Battery", [1.7, 0.6, -1.9], 0.6);
    switchNames(S, [-2.5, 0.4, -0.9], [2.5, 0.4, -0.9], [0, 1.0, 1.7]);
    life4Name(S, "Path A", [0, 0.5, -0.8], 0.6);
    life4Name(S, "Path B", [0, 0.5, 0.8], 0.6);
    life4Name(S, "Bulb", [-1, 1.7, -1.9], 0.7);
    const draw = () => {
      levers.forEach(([n, k, p]) => (p.open = state[n] !== k));
      bench.update();
      const lit = switchLit(bench, parts),
        same = state[0] === state[1];
      S.say(
        `${same ? "Both switches touch the same path, so the loop is complete" : "The switches touch different paths, so there is a gap"}: the light is ${lit ? "on" : "off"}. Flip either switch and it changes. ${SWITCH_MAINS}`,
      );
    };
    const down = S.slider("Downstairs: A=0 B=1", [0, 1, 0, 1], "", (v) => ((state[0] = v), draw())),
      up = S.slider("Upstairs: A=0 B=1", [0, 1, 0, 1], "", (v) => ((state[1] = v), draw()));
    S.buttons([
      ["Flip downstairs", () => down.set(1 - state[0])],
      ["Flip upstairs", () => up.set(1 - state[1])],
    ]);
    S.frame((dt) => S.calm || bench.step(dt));
    life4Lift(S);
  },
};

// the circuit as people draw it: a cell, a bulb and wires, with a gap where the picture has one
const switchSketch = (g, v, lit) => {
  const TOP = 84,
    BOT = 184,
    MID = 134,
    line = (...pts) => {
      g.beginPath();
      pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y)));
      g.stroke();
    },
    note = (text, x, y, align = "center") => {
      g.textAlign = align;
      g.fillText(text, x, y);
    },
    wavy = [
      [50, TOP],
      [110, TOP],
      [145, TOP - 20],
      [180, TOP + 20],
      [215, TOP - 20],
      [250, TOP],
      [350, TOP],
    ];
  g.clearRect(0, 0, 400, 230);
  g.fillStyle = "rgba(8,14,32,.9)";
  g.beginPath();
  g.roundRect(2, 2, 396, 226, 20);
  g.fill();
  g.strokeStyle = g.fillStyle = "#fff";
  g.lineWidth = 5;
  g.lineJoin = "round";
  g.font = "700 28px sans-serif";
  note("Circuit diagram", 200, 34);
  g.font = "600 24px sans-serif";
  // the top wire, with a gap in it when the picture has one, and the bottom wire
  if (v === 1) {
    line([50, TOP], [150, TOP]);
    line([250, TOP], [350, TOP]);
    note("gap", 200, TOP - 10);
  } else
    line(
      ...(v === 5
        ? wavy
        : [
            [50, TOP],
            [350, TOP],
          ]),
    );
  if (v === 3) {
    line([50, BOT], [140, BOT]);
    note("no wire", 250, BOT - 10);
  } else line([50, BOT], [350, BOT]);
  line([50, TOP], [50, MID - 12]);
  line([50, MID + 12], [50, BOT]);
  line([350, TOP], [350, MID - 24]);
  line([350, MID + 24], [350, BOT]);
  // the cell: the long line is the + end, the short thick line the − end
  const plusTop = v !== 4,
    longAt = plusTop ? MID - 12 : MID + 12;
  line([30, longAt], [70, longAt]);
  g.lineWidth = 11;
  line([40, 2 * MID - longAt], [60, 2 * MID - longAt]);
  g.lineWidth = 5;
  note(plusTop ? "+" : "−", 82, MID - 14, "left");
  note(plusTop ? "−" : "+", 82, MID + 30, "left");
  note("cell", 106, MID + 8, "left");
  // the bulb: a circle with a cross, filled when it is lit, dashed when it is unscrewed
  if (lit) {
    g.fillStyle = "#ffd23d";
    g.beginPath();
    g.arc(350, MID, 24, 0, 7);
    g.fill();
  }
  g.setLineDash(v === 2 ? [6, 6] : []);
  g.beginPath();
  g.arc(350, MID, 24, 0, 7);
  g.stroke();
  g.setLineDash([]);
  line([333, MID - 17], [367, MID + 17]);
  line([367, MID - 17], [333, MID + 17]);
  g.fillStyle = "#fff";
  note("bulb", 310, MID + 5, "right");
  g.font = "600 22px sans-serif";
  g.fillStyle = "#b9c6e6";
  note(CIRCUIT_FAULTS[v], 200, 216);
};

const CIRCUIT_FAULTS = [
  "A complete ring",
  "A gap in a wire",
  "The bulb is unscrewed",
  "Only one wire",
  "The battery's ends are swapped",
  "Wavy wires",
];

SIMS["circuit-faults"] = {
  title: "Why does the bulb not light?",
  run(S) {
    const board = simPicture(S, [-2.3, 4.6, -2.3], [400, 230], 0.0115, true, true);
    let bench = null,
      fault = 0;
    switchBench(S, 5.6, 4.6, [0, 7.6, 7.2], 2.5);
    life4Name(S, "Battery", [0, 0.1, 2.2], 0.7);
    life4Name(S, "Bulb", [0, 1.7, -1.2], 0.7);
    const gapName = life4Name(S, "Gap", [-1.7, 0.9, 0.55], 0.7);
    switchNames(S, [2.2, 0.4, 0.2], [-2.3, 0.4, -0.5], [-2.3, 0.9, 0.9]);
    const build = () => {
      bench?.remove();
      const parts = [],
        back = fault === 4; // the cell the other way round: its + end is on the left
      switchCell(
        parts,
        "minus",
        "plus",
        back
          ? [
              [0.5, 1.5],
              [-0.5, 1.5],
            ]
          : [
              [-0.5, 1.5],
              [0.5, 1.5],
            ],
      );
      switchWire(
        parts,
        back ? "minus" : "plus",
        "bl",
        fault === 5
          ? [
              [0.5, 1.5],
              [1.3, 1.5],
              [1.3, 0.7],
              [2.2, 0.7],
              [2.2, -0.2],
              [1.3, -0.2],
              [1.3, -1.2],
              [0.6, -1.2],
            ]
          : [
              [0.5, 1.5],
              [2.2, 1.5],
              [2.2, -1.2],
              [0.6, -1.2],
            ],
      );
      switchBulb(
        parts,
        "bl",
        "br",
        [
          [0.6, -1.2],
          [-0.6, -1.2],
        ],
        fault === 2,
      );
      const left = back ? "plus" : "minus";
      if (fault === 1) {
        switchWire(parts, "br", "g1", [
          [-0.6, -1.2],
          [-2.2, -1.2],
          [-2.2, 0.15],
        ]);
        switchWire(parts, "g2", left, [
          [-2.2, 0.95],
          [-2.2, 1.5],
          [-0.5, 1.5],
        ]);
      } else if (fault === 3) {
        switchWire(parts, "br", "free", [
          [-0.6, -1.2],
          [-1.5, -1.2],
        ]);
        switchWire(parts, left, "free2", [
          [-0.5, 1.5],
          [-1.5, 1.5],
        ]);
      } else
        switchWire(parts, "br", left, [
          [-0.6, -1.2],
          [-2.2, -1.2],
          [-2.2, 1.5],
          [-0.5, 1.5],
        ]);
      bench = circuitDraw(S, parts);
      bench.arrows(S.calm);
      gapName.visible = fault === 1;
      const lit = switchLit(bench, parts);
      switchSketch(board.g, fault, lit);
      board.done();
      S.say(
        [
          "Charge goes out of one end of the battery, through the bulb and back to the other end. The ring has no gaps, so the bulb lights.",
          "One wire has a gap, so charge cannot get all the way round. The bulb stays dark. The gap can be anywhere.",
          "The bulb is out of its holder, so the ring is open there. Screw it in and it lights.",
          "A bulb needs a wire to each end of the battery. One wire gives no way back, so it stays dark.",
          "The bulb still lights: only the ring matters, not which end of the battery is where. The dots now go round in the opposite direction.",
          "The wires wave but still make one ring, so the bulb is as bright as before. The shape of the wire does not matter.",
        ][fault] + (fault ? "" : " The dots are drawn far too big and fast."),
      );
    };
    const tries = S.slider("Try number", [0, 5, 0, 1], "", (v) => {
      fault = v;
      build();
    });
    S.buttons([["Next try", () => tries.set((fault + 1) % 6)]]);
    S.frame((dt) => S.calm || bench.step(dt));
    life4Lift(S);
  },
};

// a soft orange glow, for a wire or cell that is getting hot
const switchHeat = (S, [x, y, z]) => {
  const { T } = S,
    sp = new T.Sprite(
      new T.SpriteMaterial({
        map: simSkin(T, 64, 64, (c) => {
          const fade = c.createRadialGradient(32, 32, 2, 32, 32, 32);
          fade.addColorStop(0, "rgba(255,120,30,1)");
          fade.addColorStop(1, "rgba(255,60,0,0)");
          c.fillStyle = fade;
          c.fillRect(0, 0, 64, 64);
        }),
        blending: T.AdditiveBlending,
        depthWrite: false,
        transparent: true,
        opacity: 0,
      }),
    );
  sp.position.set(x, y, z);
  sp.renderOrder = 6;
  S.scene.add(sp);
  return sp;
};

SIMS["short-circuit-fuse"] = {
  title: "A short circuit and a fuse",
  run(S) {
    const names = {
        fuse: life4Name(S, "Fuse", [1.8, 0.7, -1.5], 0.55),
        cut: life4Name(S, "Short-cut: open", [-1.5, 0.6, -1.9], 0.55),
        amps: life4Name(S, "", [0, 0.1, 2.2], 0.7),
      },
      hotCell = [];
    let limit = 0.5, // the most amperes the fuse can carry
      shorted = false,
      fused = true,
      blown = false,
      numbers = false,
      bench = null,
      ready = false;
    switchBench(S, 5.6, 4.6);
    life4Name(S, "Bulb", [0, 0.1, 0.25], 0.6);
    life4Name(S, "Battery", [-0.5, 0.45, 1.5], 0.6);
    life4Name(S, "Battery", [0.5, 0.45, 1.5], 0.6);
    switchNames(S, [2.35, 0.4, 0.4], [-2.35, 0.4, 0.4], [-2.35, 0.9, 1.0]);
    const hotName = life4Name(S, "Orange glow: hot", [0, 1.2, -1.8], 0.6);
    [
      [0, 0.5, -1.8],
      [-1.4, 0.5, 1.5],
      [1.4, 0.5, 1.5],
    ].forEach((at) => hotCell.push(switchHeat(S, at)));
    const build = () => {
      if (!ready) return;
      bench?.remove();
      const parts = [],
        fuse = {
          kind: "resistor",
          a: "fa",
          b: "fb",
          ohms: 0.05,
          turns: 3,
          hot: 0.3,
          open: blown,
          path: [
            [1.9, -0.6],
            [1.0, -0.6],
          ],
        };
      [0, 1].forEach((c) =>
        switchCell(parts, c ? "c1" : "minus", c ? "plus" : "c1", [
          [-0.95 + c * 0.95, 1.5],
          [c * 0.95, 1.5],
        ]),
      );
      parts.forEach((p) => (p.ohms = 0.1));
      switchWire(parts, "plus", "fa", [
        [0.95, 1.5],
        [2.35, 1.5],
        [2.35, -0.6],
        [1.9, -0.6],
      ]);
      if (fused) parts.push(fuse);
      else switchWire(parts, "fa", "fb", fuse.path);
      switchWire(parts, "fb", "bl", [
        [1.0, -0.6],
        [0.6, -0.6],
      ]);
      switchBulb(
        parts,
        "bl",
        "br",
        [
          [0.6, -0.6],
          [-0.6, -0.6],
        ],
        false,
        3,
      );
      // the short-cut: a switch that joins the two ends of the bulb with nothing to hold the charge back
      switchWire(parts, "bl", "sa", [
        [0.6, -0.6],
        [0.6, -1.8],
      ]);
      parts.push({
        kind: "switch",
        a: "sa",
        b: "sb",
        open: !shorted,
        path: [
          [0.6, -1.8],
          [-0.6, -1.8],
        ],
      });
      switchWire(parts, "sb", "br", [
        [-0.6, -1.8],
        [-0.6, -0.6],
      ]);
      switchWire(parts, "br", "minus", [
        [-0.6, -0.6],
        [-2.35, -0.6],
        [-2.35, 1.5],
        [-0.95, 1.5],
      ]);
      bench = circuitDraw(S, parts);
      bench.arrows(S.calm);
      const at = parts.indexOf(fuse),
        whole = Math.abs(bench.amps[0]);
      // a fuse melts when more than its limit goes through it: the loop opens at once and the current stops
      if (fused && !blown && Math.abs(bench.amps[at]) > limit) {
        blown = true;
        fuse.open = true;
        bench.update();
      }
      const now = Math.abs(bench.amps[0]),
        lit = switchLit(bench, parts);
      names.fuse.userData.set(blown && fused ? "Fuse: melted" : fused ? "Fuse" : "Plain wire");
      names.cut.userData.set(shorted ? "Short-cut: closed" : "Short-cut: open");
      names.amps.userData.set(numbers ? `Battery: ${now.toFixed(2)} A` : "2 batteries");
      const heat = fused && blown ? 0 : Math.min(1, (whole * whole) / 100);
      hotName.visible = heat > 0.3;
      hotCell.forEach((sp, i) => {
        sp.material.opacity = heat;
        sp.scale.setScalar(0.9 + heat * (i ? 1.4 : 1.8));
      });
      S.say(
        blown && fused && !shorted
          ? `The fuse has melted, so the loop is open and the bulb is dark. Press New fuse. A fuse must carry the bulb's normal current, so pick one big enough.`
          : blown && fused
            ? `The short-cut let a huge current rush round, and the thin fuse wire melted. The loop is cut and all stays safe. Open the short-cut and fit a new fuse.`
            : shorted
              ? `The short-cut holds nothing back, so a huge current rushes round and the bulb goes dark. Without a fuse the wires get hot and could start a fire. Never short-circuit a real battery.`
              : `The bulb holds the charge back, so only a small current flows and the bulb is ${lit ? "lit" : "dark"}. A fuse is a thin wire that melts if too much current comes. ${SWITCH_MAINS}`,
      );
    };
    S.slider("Fuse rating", [0.1, 2, 0.5, 0.1], " A", (v) => {
      limit = v;
      blown = false;
      build();
    });
    S.toggle("Short-cut switch closed", false, (v) => {
      shorted = v;
      build();
    });
    S.toggle("Fuse in the loop", true, (v) => {
      fused = v;
      blown = false;
      build();
    });
    S.buttons([
      [
        "New fuse",
        () => {
          blown = false;
          build();
        },
      ],
    ]);
    S.toggle("Show the amps", false, (v) => {
      numbers = v;
      build();
    });
    ready = true;
    build();
    S.frame((dt) => S.calm || bench.step(dt));
    life4Lift(S);
  },
};

// what the capacitor scene uses: the cell's push, the thin wire that makes charging slow, the bulb, and the time
const CAP_VOLTS = 1.5;
const CAP_THIN_WIRE = 40; // ohms
const CAP_BULB = 5; // ohms (switchBulb makes it 5 on 1.5 volts)
const CAP_SLOTS = 64; // places for a charge on one plate (8 by 8)

SIMS["capacitor-flash"] = {
  title: "Charge and flash",
  run(S) {
    const { T } = S,
      cap = {
        kind: "cell",
        a: "botm",
        b: "topm",
        volts: 0,
        ohms: 0,
        path: [
          [0, 0],
          [0.02, 0],
        ],
      },
      charger = {
        kind: "switch",
        a: "rb",
        b: "top1",
        open: false,
        path: [
          [-2, -0.2],
          [-2, -1.2],
        ],
      },
      flasher = {
        kind: "switch",
        a: "top2",
        b: "d1",
        open: true,
        path: [
          [2, -1.4],
          [2, -0.4],
        ],
      },
      parts = [],
      board = simPicture(S, [-1.8, 3.0, -2.2], [500, 250], 0.0072, true, true),
      plates = new T.Group(),
      steel = lifeMat(T, 0xc9ced6, 1, { metalness: 0.5, roughness: 0.3 }),
      slab = lifeMat(T, 0xbfe3ff, 0.35, { depthWrite: false }),
      rodMat = lifeMat(T, 0xd8452e, 1, { roughness: 0.45 }),
      // a minus for each extra electron on the bottom plate, a plus for each one missing from the top plate
      marks = [0, 1].map((k) => {
        const pts = new T.Points(
          new T.BufferGeometry(),
          new T.PointsMaterial({
            size: 0.22,
            transparent: true,
            depthTest: false,
            map: simSkin(T, 48, 48, (c) => {
              c.fillStyle = k ? "#e0463c" : "#3d7be0";
              c.beginPath();
              c.arc(24, 24, 22, 0, 7);
              c.fill();
              c.fillStyle = "#fff";
              c.fillRect(11, 21.5, 26, 5);
              if (k) c.fillRect(21.5, 11, 5, 26);
            }),
          }),
        );
        pts.geometry.setAttribute("position", new T.BufferAttribute(new Float32Array(CAP_SLOTS * 3), 3));
        pts.renderOrder = 8;
        pts.frustumCulled = false;
        S.scene.add(pts);
        return pts;
      }),
      scatter = Array.from({ length: CAP_SLOTS }, (_, i) => (i * 37) % CAP_SLOTS), // a fixed order, so the plates fill evenly
      history = [],
      names = {
        top: life4Name(S, "Top plate: red +", [0, 1.5, -1.0], 0.5),
        bottom: life4Name(S, "Bottom plate: blue −", [0, 0.1, 1.15], 0.5),
        gap: life4Name(S, "Gap: insulator", [1.8, 0.8, -0.1], 0.45),
        mode: life4Name(S, "", [0, 0.1, 2.25], 0.6),
      };
    let side = 0.7, // half the width of a plate
      gap = 0.4,
      volts = S.calm ? 0.9 : 0, // the push across the plates
      mode = "off",
      slow = S.calm,
      clock = 0,
      shown = false,
      bench = null,
      layers = [0, 0];
    const farads = () => (0.05 * (side / 0.7) ** 2) / (gap / 0.4);
    switchBench(S, 5.8, 4.8, [0, 7.4, 7.8]);
    S.scene.add(plates);
    parts.push(
      {
        kind: "cell",
        a: "bot",
        b: "ca",
        volts: CAP_VOLTS,
        ohms: 0.05,
        path: [
          [-2, 1.7],
          [-2, 0.7],
        ],
      },
      {
        kind: "resistor",
        a: "ca",
        b: "rb",
        ohms: CAP_THIN_WIRE,
        turns: 14,
        path: [
          [-2, 0.7],
          [-2, -0.2],
        ],
      },
      charger,
      flasher,
      cap,
    );
    switchWire(parts, "top1", "topm", [
      [-2, -1.2],
      [-2, -1.9],
      [0, -1.9],
    ]);
    switchWire(parts, "topm", "top2", [
      [0, -1.9],
      [2, -1.9],
      [2, -1.4],
    ]);
    switchBulb(
      parts,
      "d1",
      "d2",
      [
        [2, -0.4],
        [2, 0.8],
      ],
      false,
      CAP_VOLTS,
    );
    switchWire(parts, "d2", "botm", [
      [2, 0.8],
      [2, 1.95],
      [0, 1.95],
    ]);
    switchWire(parts, "bot", "botm", [
      [-2, 1.7],
      [-2, 1.95],
      [0, 1.95],
    ]);
    life4Name(S, "Battery", [-3.0, 0.1, 1.2], 0.5);
    life4Name(S, "Thin wire", [-3.1, 0.1, 0.2], 0.5);
    life4Name(S, "Charge switch", [-3.4, 0.1, -0.8], 0.5);
    life4Name(S, "Bulb", [3.0, 0.1, 0.8], 0.5);
    life4Name(S, "Flash switch", [3.3, 0.1, -0.9], 0.5);
    cap.kind = "wire"; // drawn as a bare point under the plates, but solved as a push equal to the voltage across them
    bench = circuitDraw(S, parts, { speed: 40 });
    cap.kind = "cell";
    bench.arrows(S.calm);
    // the plates and their wires, drawn again when the plates change
    const drawPlates = () => {
      plates.children.forEach((m) => m.geometry.dispose());
      plates.clear();
      const y0 = 0.5,
        y1 = y0 + gap + 0.06,
        pad = (y) => lifeMesh(T, new T.BoxGeometry(side * 2, 0.06, side * 2), steel, [0, y, 0]);
      plates.add(
        pad(y0),
        pad(y1),
        lifeMesh(T, new T.BoxGeometry(side * 2 - 0.1, gap, side * 2 - 0.1), slab, [0, y0 + gap / 2 + 0.03, 0]),
        simTube(
          T,
          [
            [0, 0.09, -1.9],
            [0, y1, -1.9],
            [0, y1, -side],
          ],
          0.05,
          rodMat,
        ),
        simTube(
          T,
          [
            [0, 0.09, 1.95],
            [0, y0, 1.95],
            [0, y0, side],
          ],
          0.05,
          rodMat,
        ),
      );
      plates.children.forEach((m) => (m.castShadow = true));
      layers = [y0 + 0.06, y1 - 0.06];
      names.top.position.y = y1 + 0.5;
      names.gap.position.y = y0 + gap / 2 + 0.03;
    };
    const update = () => {
      cap.volts = volts;
      bench.update();
      // the charges: as many as the plates hold at this push
      const n = Math.min(CAP_SLOTS, Math.round(((volts * farads()) / (CAP_VOLTS * 0.2)) * CAP_SLOTS)),
        at = (o) => [(((o % 8) - 3.5) / 3.5) * (side - 0.12), ((Math.floor(o / 8) - 3.5) / 3.5) * (side - 0.12)];
      marks.forEach((d, k) => {
        scatter.forEach((o, i) =>
          d.geometry.attributes.position.set(i < n ? [at(o)[0], layers[k], at(o)[1]] : [0, -99, 0], i * 3),
        );
        d.geometry.attributes.position.needsUpdate = true;
      });
      names.mode.userData.set(
        mode === "charge" ? "Battery joined: charging" : mode === "flash" ? "Bulb joined: flashing" : "Nothing joined",
      );
      board.sp.visible = shown;
      const g = board.g,
        px = (t) => 60 + (t / 6) * 420,
        py = (v) => 210 - (v / CAP_VOLTS) * 150;
      g.clearRect(0, 0, 500, 250);
      if (shown) {
        g.fillStyle = "rgba(8,14,32,.9)";
        g.beginPath();
        g.roundRect(2, 2, 496, 246, 20);
        g.fill();
        g.fillStyle = "#fff";
        g.font = "700 28px sans-serif";
        g.textAlign = "left";
        g.fillText(`Plates: ${volts.toFixed(2)} V`, 20, 38);
        g.fillStyle = "#b9c6e6";
        g.font = "600 20px sans-serif";
        g.fillText(`Current ${Math.abs(bench.amps[parts.indexOf(cap)]).toFixed(2)} A`, 300, 38);
        g.fillText("push across the plates, last 6 seconds", 60, 240);
        g.strokeStyle = "#b9c6e6";
        g.lineWidth = 2;
        g.strokeRect(60, 60, 420, 150);
        g.strokeStyle = "#7ea6ff";
        g.lineWidth = 3;
        g.beginPath();
        history.forEach(([t, v], i) => (i ? g.lineTo(px(t - clock + 6), py(v)) : g.moveTo(px(t - clock + 6), py(v))));
        g.stroke();
      }
      board.done();
    };
    const setMode = (m) => {
      mode = m;
      charger.open = m !== "charge";
      flasher.open = m !== "flash";
      update();
      S.say(
        m === "charge"
          ? "The battery pushes electrons onto the bottom plate (blue −) and pulls them off the top (red +). The thin wire makes this slow."
          : m === "flash"
            ? "The charge rushes through the bulb in a flash, much faster than it came in, and fades as the plates empty. Never open a camera flash: it can hurt you."
            : "Nothing is joined, but the plates keep their charge: extra electrons below (blue −), as many missing above (red +).",
      );
    };
    // joined to the cell, the cell holds the push and the charge changes; on their own the plates keep their charge and
    // the push across them changes (pull them apart and it rises)
    const reshape = (change) => {
      const held = volts * farads();
      change();
      if (mode === "off") volts = Math.min(held / farads(), 4 * CAP_VOLTS);
      drawPlates();
      update();
    };
    S.slider("Plate size", [0.5, 1, 0.7, 0.05], "", (v) => reshape(() => (side = v)));
    S.slider("Gap between plates", [0.2, 0.7, 0.4, 0.05], "", (v) => reshape(() => (gap = v)));
    S.buttons([
      ["Charge", () => setMode("charge")],
      ["Disconnect", () => setMode("off")],
      ["Flash!", () => setMode("flash")],
    ]);
    S.toggle("Slow motion", slow, (v) => (slow = v));
    S.toggle("Show the graph", false, (v) => {
      shown = v;
      update();
    });
    setMode(S.calm ? "off" : "charge");
    S.frame((dt) => {
      if (!S.calm) bench.step(dt);
      if (mode === "off") return;
      let left = dt * (slow ? 0.25 : 1);
      const c = farads(),
        tau = Math.min(CAP_THIN_WIRE, CAP_BULB) * c;
      clock += left;
      while (left > 1e-9) {
        const h = Math.min(left, tau / 6);
        cap.volts = volts;
        volts = Math.max(0, Math.min(CAP_VOLTS, volts - (circuitSolve(parts).amps[parts.indexOf(cap)] * h) / c));
        left -= h;
      }
      history.push([clock, volts]);
      while (history.length > 1 && history[0][0] < clock - 6) history.shift();
      update();
    });
    life4Lift(S);
  },
};
