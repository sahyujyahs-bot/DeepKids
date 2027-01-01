/* 3D scenes about entropy, order and chaos, and the laws of energy (lists: app/content/3d_sims/batch03.md and 07). Engine
   and the way a scene is written: 12-sim-engine.js. Shared pieces: 12-sims-00-shared.js, life4Name and life4Lift
   (12-sims-life4.js). Everything here that is not a scene starts with n39. Most scenes are drawn flat, facing the child, in a
   space about 10 wide and 5 tall. */

// the view for a flat scene: straight on, with the picture lifted clear of the text panel
const n39View = (S, far = 10.5) => {
  S.camera.position.set(0, 0, far);
  S.orbit.target.set(0, 0, 0);
  S.orbit.minDistance = far * 0.5;
  S.orbit.maxDistance = far * 1.7;
  life4Lift(S);
};
// a name tag of the size used in these scenes
const n39Tag = (S, text, at, h = 0.5) => life4Name(S, text, at, h);
// new words on a name tag, with the letters kept the same size (a tag is made for the words it starts with)
const n39Retag = (tag, text) => {
  tag.scale.multiplyScalar(Math.max(1, text.length / 12.5) / Math.max(1, tag.userData.text.length / 12.5));
  tag.userData.set(text);
};
// the line under the picture, said again only when its words change
const n39Tell = (S) => {
  let last;
  return (text) => text !== last && S.say((last = text));
};
// a flat piece, w wide and h tall, that needs no light
const n39Box = (S, [w, h], color, at, opacity = 1) => {
  const mesh = simAt(
    new S.T.Mesh(
      new S.T.PlaneGeometry(w, h),
      new S.T.MeshBasicMaterial({ color, transparent: opacity < 1, opacity, depthWrite: opacity >= 1 }),
    ),
    ...at,
  );
  S.scene.add(mesh);
  return mesh;
};
// a ball put in the scene
const n39Ball = (S, r, color, at) => {
  const ball = simShape(S.T, new S.T.SphereGeometry(r, 24, 16), color, at);
  S.scene.add(ball);
  return ball;
};
// many small things drawn as one (balls, unless a shape is given): gives put([[x, y, z, colour, size, turn], …]), which
// shows that many (size 1 and no turn when left out; the turn is round the line towards the child)
const n39Dots = (S, r, max, geo) => {
  const { T } = S,
    mesh = new T.InstancedMesh(geo || new T.SphereGeometry(r, 12, 8), simMat(T, 0xffffff, 0.5), max),
    m = new T.Matrix4(),
    c = new T.Color(),
    size = new T.Vector3();
  mesh.frustumCulled = false;
  mesh.count = 0;
  S.scene.add(mesh);
  return (pts) => {
    pts.forEach(([x, y, z, colour, s = 1, turn = 0], i) => {
      mesh.setMatrixAt(
        i,
        m
          .makeRotationZ(turn)
          .scale(size.set(s, s, s))
          .setPosition(x, y, z),
      );
      mesh.setColorAt(i, c.set(colour));
    });
    mesh.count = pts.length;
    mesh.instanceMatrix.needsUpdate = true;
    if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
  };
};
// a board to draw a graph on, w wide and h tall
const n39Board = (S, [w, h], at) => {
  const board = simSheet(S.T, w, h, Math.round(w * 72), true);
  S.scene.add(simAt(board.mesh, ...at));
  return board;
};
// a graph on a board: each line is [colour, values]; `top` is the value at the top edge, `across` how many steps fit from
// left to right, and `mark` a level shown as a dashed line
const n39Graph = (board, lines, top, across, mark) => {
  const { g, W, H } = board,
    y = (v) => H - 8 - (v / top) * (H - 16);
  g.clearRect(0, 0, W, H);
  g.fillStyle = "rgba(8,14,32,.6)";
  g.fillRect(0, 0, W, H);
  g.lineWidth = 2;
  g.strokeStyle = "#8fa3c7";
  g.strokeRect(1, 1, W - 2, H - 2);
  if (mark !== undefined) {
    g.setLineDash([7, 7]);
    g.beginPath();
    g.moveTo(0, y(mark));
    g.lineTo(W, y(mark));
    g.stroke();
    g.setLineDash([]);
  }
  g.lineWidth = 3;
  g.lineJoin = "round";
  lines.forEach(([colour, values]) => {
    g.strokeStyle = colour;
    g.beginPath();
    values.forEach((v, i) => g[i ? "lineTo" : "moveTo"](8 + (i / across) * (W - 16), y(v)));
    g.stroke();
  });
  board.done();
};
// buttons of which one is chosen; marks the chosen one
const n39Chips = (S, names, start, pick) => {
  const mark = (i) => chips.forEach((b, j) => b.setAttribute("aria-pressed", i === j)),
    chips = S.buttons(names.map((name, i) => [name, () => (mark(i), pick(i))]));
  mark(start);
};
// what moves by itself: step(seconds) runs all the time, but a child who asked for less motion gets a Step button instead
const n39Go = (S, step, jump = 0.5) => {
  if (S.calm) S.buttons([["Step", () => step(jump)]]);
  else S.frame(step);
};
// from blue (0, slow or cold) to red (1, fast or hot)
const n39Warm = (T, k) => new T.Color(0x4f8df5).lerp(new T.Color(0xff5a3c), simClamp(k));
// bits flying in a box 2W wide and 2H tall with a wall down the middle: moves each bit {x, y, vx, vy} on by dt seconds. A
// bit that meets the wall goes through only if pass(bit) says so
const n39Fly = (list, dt, W, H, pass) =>
  list.forEach((b) => {
    const x = b.x + b.vx * dt;
    if (x * b.x < 0 && !pass(b)) b.vx = -b.vx;
    else b.x = x;
    b.y += b.vy * dt;
    if (Math.abs(b.x) > W) (b.vx = -b.vx), (b.x = simClamp(b.x, -W, W));
    if (Math.abs(b.y) > H) (b.vy = -b.vy), (b.y = simClamp(b.y, -H, H));
  });
// n bits for such a box, on the left side only when `left`; speed(i) is how fast bit i flies
const n39Bits = (rnd, n, W, H, speed, left) =>
  Array.from({ length: n }, (_, i) => {
    const turn = rnd() * 6.283;
    return {
      x: left ? -0.2 - rnd() * (W - 0.4) : (rnd() * 2 - 1) * (W - 0.2) || 0.1,
      y: (rnd() * 2 - 1) * (H - 0.2),
      vx: Math.cos(turn) * speed(i),
      vy: Math.sin(turn) * speed(i),
    };
  });
// how many ways there are to choose k things out of n
const n39Choose = (n, k) => (k ? (n39Choose(n, k - 1) * (n - k + 1)) / k : 1);
const N39_GOLD = 0xf2c94c,
  N39_GREY = 0x7f8aa3;

/* ---------- entropy ---------- */
SIMS["coins-drift"] = {
  title: "Coins drift to a mix",
  run(S) {
    const rnd = simRandom(391),
      tell = n39Tell(S),
      coins = n39Dots(S, 0.19, 60),
      graph = n39Board(S, [4.4, 3.2], [2.9, 0.5, 0]),
      nowTag = n39Tag(S, "6 heads of 6", [-2.75, 2.5, 0]);
    let count = 6,
      heads = [],
      log = [],
      back = 0;
    n39Tag(S, "Gold: heads", [-4.0, -1.3, 0]);
    n39Tag(S, "Grey: tails", [-1.6, -1.3, 0]);
    n39Tag(S, "Heads", [1.3, 2.4, 0]);
    n39Tag(S, "Half", [4.6, 0.8, 0]);
    n39Tag(S, "Rolls", [4.5, -1.4, 0]);
    n39View(S);
    const draw = () => {
      const up = log[log.length - 1],
        rolls = log.length - 1;
      coins(
        heads.map((h, i) => [-4.85 + (i % 10) * 0.46, 1.85 - Math.floor(i / 10) * 0.46, 0, h ? N39_GOLD : N39_GREY]),
      );
      n39Graph(graph, [["#f2c94c", log]], count, Math.max(40, rolls), count / 2);
      n39Retag(nowTag, `${up} heads of ${count}`);
      tell(
        rolls < 30
          ? `${rolls} rolls so far: ${up} of ${count} coins show heads. Each roll turns over one coin picked by chance, and nothing pushes the row towards a mix.`
          : count <= 12
            ? `The row hovers near half heads. With only ${count} coins, all heads came back ${back} ${back === 1 ? "time" : "times"} in ${rolls} rolls.`
            : `The row drifted to about half heads and stays near there. With ${count} coins there are so many mixed rows that all heads will not be seen again.`,
      );
    };
    const roll = (times) => {
      for (let n = 0; n < times; n++) {
        const i = Math.floor(rnd() * count);
        heads[i] = !heads[i];
        log.push(heads.filter(Boolean).length);
        if (log[log.length - 1] === count) back++;
      }
      draw();
    };
    S.slider("Coins", [6, 60, 6, 6], "", (v) => {
      count = v;
      heads = Array(v).fill(true);
      log = [v];
      back = 0;
      roll(12);
    });
    S.buttons([
      ["Roll once", () => roll(1)],
      ["Roll 20", () => roll(20)],
    ]);
  },
};

SIMS["coin-rows-count"] = {
  title: "Count the rows of coins",
  run(S) {
    const dots = n39Dots(S, 0.065, 384),
      headTags = Array.from({ length: 7 }, () => n39Tag(S, "0 heads", [0, 0, 0], 0.42)),
      wayTags = Array.from({ length: 7 }, () => n39Tag(S, "1 way", [0, 0, 0], 0.42));
    n39Tag(S, "Gold: heads", [-4.2, 2.55, 0]);
    n39Tag(S, "Grey: tails", [-4.2, 2.05, 0]);
    n39Tag(S, "Count ways, not mess", [3.4, 2.55, 0]);
    n39View(S);
    S.slider("Coins", [2, 6, 4, 1], "", (n) => {
      const mid = n39Choose(n, Math.floor(n / 2)),
        // rows as big as fit: the tallest column in the height there is, all the columns in the width
        pitch = Math.min(0.36, 3.9 / mid, (10.2 / (n + 1) - 0.3) / (0.85 * n)),
        wide = Math.max(1.35, 0.85 * n * pitch + 0.3),
        cols = Array.from({ length: n + 1 }, () => []),
        pts = [];
      // every row there can be, put in the column for how many heads it has
      for (let row = 0; row < 2 ** n; row++) {
        const bits = Array.from({ length: n }, (_, c) => (row >> c) & 1);
        cols[bits.reduce((a, b) => a + b)].push(bits);
      }
      headTags.forEach((tag, k) => {
        const x = (k - n / 2) * wide,
          list = cols[k] || [];
        tag.visible = wayTags[k].visible = k <= n;
        list.forEach((bits, j) =>
          bits.forEach((h, c) =>
            pts.push([x + (c - (n - 1) / 2) * 0.85 * pitch, -1.7 + j * pitch, 0, h ? N39_GOLD : N39_GREY, pitch / 0.2]),
          ),
        );
        tag.position.set(x, -2.25, 0);
        n39Retag(tag, `${k} ${k === 1 ? "head" : "heads"}`);
        wayTags[k].position.set(x, -1.6 + (list.length - 0.3) * pitch + 0.15, 0);
        n39Retag(wayTags[k], list.length === 1 ? "1 way" : `${list.length} ways`);
      });
      dots(pts);
      S.say(
        `${n} coins can fall in ${2 ** n} different rows. Only 1 row is all heads, but ${
          n % 2 ? `${mid * 2} have ${(n - 1) / 2} or ${(n + 1) / 2} heads` : `${mid} are half and half`
        }: nothing prefers a mix, there are simply more mixed rows.`,
      );
    });
  },
};

SIMS["bose-counting"] = {
  title: "Bose's way of counting",
  run(S) {
    const { T } = S,
      COLOURS = [0xff6b5a, 0x4fb0ff, 0x7bd66a, N39_GOLD],
      balls = n39Dots(S, 0.13, 64),
      // a box with a left half and a right half
      panels = Array.from({ length: 16 }, () => {
        const box = new T.Group();
        [-0.47, 0.47].forEach((x, i) =>
          box.add(
            simAt(
              new T.Mesh(new T.PlaneGeometry(0.9, 1.5), new T.MeshBasicMaterial({ color: i ? 0x2d4474 : 0x1f3058 })),
              x,
              0,
              -0.05,
            ),
          ),
        );
        box.add(
          simAt(new T.Mesh(new T.PlaneGeometry(1.94, 1.6), new T.MeshBasicMaterial({ color: 0x8fa3c7 })), 0, 0, -0.08),
        );
        S.scene.add(box);
        return box;
      }),
      becameTags = Array.from({ length: 5 }, () => n39Tag(S, "2 became 1", [0, 0, 0], 0.42)),
      waysTag = n39Tag(S, "4 ways", [0, 2.55, 0], 0.62),
      sideTags = ["Left", "Right"].map((name) => n39Tag(S, name, [0, 0, 0], 0.38));
    let n = 2,
      same = false;
    n39View(S);
    const draw = () => {
      // each way is a list that says, ball by ball, whether the ball is in the left half
      const list = same
          ? Array.from({ length: n + 1 }, (_, k) => Array.from({ length: n }, (_, b) => b < k))
          : Array.from({ length: 2 ** n }, (_, m) => Array.from({ length: n }, (_, b) => !((m >> b) & 1))),
        cols = list.length <= 5 ? list.length : list.length === 8 ? 4 : 8,
        rows = Math.ceil(list.length / cols),
        wide = Math.min(2, 10.4 / cols),
        s = (wide - 0.15) / 1.84,
        pts = [];
      becameTags.forEach((tag) => (tag.visible = false));
      sideTags.forEach((tag) => (tag.visible = s > 0.8));
      panels.forEach((box, i) => {
        box.visible = i < list.length;
        if (!box.visible) return;
        const x = ((i % cols) - (cols - 1) / 2) * wide,
          y = rows === 1 ? 0.6 : 2 - 0.75 * s - Math.floor(i / cols) * (1.5 * s + 0.3);
        box.position.set(x, y, 0);
        box.scale.setScalar(s);
        [true, false].forEach((left) => {
          const here = list[i].map((l, b) => (l === left ? b : -1)).filter((b) => b >= 0);
          here.forEach((b, j) =>
            pts.push([
              x + (left ? -0.47 : 0.47) * s,
              y + (j - (here.length - 1) / 2) * 0.3 * s,
              0,
              same ? 0xffffff : COLOURS[b],
              s,
            ]),
          );
        });
        if (!i) sideTags.forEach((tag, t) => tag.position.set(x + (t ? 0.47 : -0.47) * s, y + 0.75 * s + 0.22, 0));
        if (i < 5) {
          const merged = n39Choose(n, list[i].filter(Boolean).length);
          becameTags[i].visible = same && merged > 1;
          becameTags[i].position.set(x, y - 0.75 * s - 0.3, 0);
          n39Retag(becameTags[i], `${merged} became 1`);
        }
      });
      balls(pts);
      n39Retag(waysTag, `${list.length} ways`);
      S.say(
        same
          ? `Bits of light cannot be told apart, so a swap makes nothing new: ${n + 1} ways, not ${2 ** n}. Satyendra Nath Bose counted this way in 1924, and it matched the glow of hot things.`
          : `${n} balls you can tell apart sit in the two halves of a box in ${2 ** n} ways. Red left with blue right is not the same as blue left with red right.`,
      );
    };
    S.slider("Balls", [2, 4, 2, 1], "", (v) => ((n = v), draw()));
    S.toggle("Same balls", false, (on) => ((same = on), draw()));
  },
};

SIMS["hot-cold-blocks"] = {
  title: "Hot and cold blocks touch",
  run(S) {
    const { T } = S,
      [COLS, ROWS, GAP] = [6, 5, 0.42],
      HALF = COLS * ROWS,
      rnd = simRandom(77),
      sway = Array.from({ length: HALF * 4 }, simRandom(5)),
      tell = n39Tell(S),
      atoms = n39Dots(S, 0.17, HALF * 2),
      graph = n39Board(S, [4, 3], [3.2, 0.7, 0]),
      backs = [0, 1].map(() => n39Box(S, [COLS * GAP + 0.15, ROWS * GAP + 0.15], 0x1b2747, [0, 0.5, -0.2])),
      names = [n39Tag(S, "Hot block", [0, 0, 0]), n39Tag(S, "Cold block", [0, 0, 0])];
    let energy = [],
      logs = [[], []],
      touch = false,
      apart = 1,
      clock = 0,
      logged = 0;
    n39Tag(S, "Redder: more jiggle", [-2.6, -1.3, 0]);
    n39Tag(S, "Jiggle", [1.75, 2.45, 0]);
    n39Tag(S, "Red line: hot block", [3.2, -1.15, 0]);
    n39Tag(S, "Blue line: cold block", [3.2, -1.65, 0]);
    n39View(S);
    // an atom's place across all twelve columns, and the atom beside it one step away (none at an edge, or across the
    // join while the blocks are apart)
    const col = (i) => (i < HALF ? 0 : COLS) + (i % COLS),
      row = (i) => Math.floor((i % HALF) / COLS),
      beside = (i, [dc, dr]) => {
        const c = col(i) + dc,
          r = row(i) + dr;
        if (c < 0 || c >= COLS * 2 || r < 0 || r >= ROWS || (!touch && c < COLS !== col(i) < COLS)) return -1;
        return (c < COLS ? 0 : HALF) + r * COLS + (c % COLS);
      },
      WAYS = [
        [1, 0],
        [-1, 0],
        [0, 1],
        [0, -1],
      ],
      mean = (b) => energy.slice(b * HALF, (b + 1) * HALF).reduce((a, v) => a + v) / HALF;
    // one knock: two atoms side by side share out their jiggle afresh, by chance
    const knock = () => {
      const i = Math.floor(rnd() * HALF * 2),
        j = beside(i, WAYS[Math.floor(rnd() * 4)]),
        share = rnd();
      if (j < 0) return;
      const both = energy[i] + energy[j];
      energy[i] = both * share;
      energy[j] = both * (1 - share);
    };
    const draw = () => {
      const x1 = -2.85 + GAP + apart * 0.5,
        avg = [mean(0), mean(1)];
      atoms(
        energy.map((e, i) => {
          // the colour shows the jiggle of an atom and the ones round it, so that it does not flicker
          const round = WAYS.map((w) => beside(i, w)).filter((j) => j >= 0),
            warm = (e + round.reduce((a, j) => a + energy[j], 0)) / (round.length + 1),
            far = Math.min(0.15, 0.05 * Math.sqrt(warm));
          return [
            (i < HALF ? -4.95 : x1) + (i % COLS) * GAP + far * Math.sin(clock * 9 + sway[i * 2] * 6.283),
            0.5 + (row(i) - 2) * GAP + far * Math.cos(clock * 8 + sway[i * 2 + 1] * 6.283),
            0,
            n39Warm(T, warm / 11),
          ];
        }),
      );
      [-4.95, x1].forEach((x, b) => {
        backs[b].position.x = x + ((COLS - 1) * GAP) / 2;
        names[b].position.set(backs[b].position.x, 2.05, 0);
      });
      n39Graph(
        graph,
        [
          ["#ff7a5c", logs[0]],
          ["#5aa2ff", logs[1]],
        ],
        13,
        Math.max(60, logs[0].length - 1),
      );
      const [hot, cold] = avg.map((v) => v.toFixed(1));
      tell(
        !touch
          ? `The left atoms jiggle hard (${hot}) and the right ones gently (${cold}). Press Touch: what will the knocks at the join do?`
          : avg[0] - avg[1] > 1
            ? `Knocks at the join pass jiggle both ways, by chance. There are far more ways to share the energy out than to keep it on one side, so the hot block cools: ${hot} and ${cold}.`
            : `Both blocks are near ${((avg[0] + avg[1]) / 2).toFixed(1)} now. Jiggle still hops both ways, and by chance the two stay almost level.`,
      );
    };
    const step = (dt) => {
      clock += dt;
      apart = S.calm ? +!touch : simClamp(apart + (touch ? -dt : dt) * 2);
      for (let n = Math.round(dt * 300); n > 0; n--) knock();
      for (logged += dt; logged >= 0.2; logged -= 0.2) logs.forEach((log, b) => log.push(mean(b)));
      draw();
    };
    S.slider("Hot block", [3, 12, 10, 1], "", (v) => {
      const joined = touch;
      touch = false;
      energy = Array.from({ length: HALF * 2 }, (_, i) => (i < HALF ? v : 1));
      for (let n = 0; n < 400; n++) knock();
      touch = joined;
      logs = [[mean(0)], [mean(1)]];
      draw();
    });
    S.toggle("Touch", false, (on) => ((touch = on), step(0)));
    n39Go(S, step, 1);
  },
};

SIMS["backwards-film"] = {
  title: "The film played backwards",
  run(S) {
    const rnd = simRandom(44),
      FLOOR = -2.1,
      INK = Array.from({ length: 80 }, () => [rnd() * 6.283, rnd(), (rnd() * 2 - 1) * 1.15, -1.9 + rnd() * 3.2, rnd()]),
      SHELL = Array.from({ length: 12 }, (_, i) => [(i - 5.5) * 0.26 + rnd() * 0.1, 0.3 + rnd() * 0.7, rnd() * 6.283]),
      dots = n39Dots(S, 0.07, 92),
      glass = n39Box(S, [2.7, 3.7], 0x9fd0ff, [0, -0.15, -0.1], 0.22),
      table = n39Box(S, [2.6, 0.2], 0x8a6a45, [-2.2, 0.6, -0.1]),
      floor = n39Box(S, [10.6, 0.16], 0x5a4632, [0, FLOOR - 0.08, -0.1]),
      egg = n39Ball(S, 0.3, 0xf3e3c8, [0, 0, 0]),
      yolk = n39Ball(S, 0.3, 0xf2a93b, [0.4, FLOOR + 0.05, 0.1]),
      ball = n39Ball(S, 0.28, 0xff6b5a, [0, 0, 0]),
      wayTag = n39Tag(S, "Film: forwards", [0, 2.55, 0], 0.6),
      tags = [
        [n39Tag(S, "Ink", [0, 0, 0]), n39Tag(S, "Water", [0, -2.3, 0])],
        [n39Tag(S, "Egg", [0, 0, 0]), n39Tag(S, "Table", [-2.6, 0.2, 0]), n39Tag(S, "Floor", [-3.6, FLOOR - 0.5, 0])],
        [n39Tag(S, "Ball", [0, 0, 0]), n39Tag(S, "Floor", [-3.6, FLOOR - 0.5, 0])],
      ];
    let clip = 0,
      time = 35,
      back = false,
      play = 0;
    egg.scale.set(1, 1.3, 1);
    n39View(S);
    const draw = () => {
      const pts = [];
      tags.forEach((list, c) => list.forEach((tag) => (tag.visible = c === clip)));
      glass.visible = clip === 0;
      table.visible = egg.visible = yolk.visible = clip === 1;
      ball.visible = clip === 2;
      floor.visible = clip > 0;
      if (clip === 0) {
        // each bit of ink leaves the drop a little later than the last, and ends somewhere in the water
        INK.forEach(([turn, out, x, y, late]) => {
          const k = simEase(time, late * 30, 55 + late * 45);
          pts.push([
            simMix(Math.cos(turn) * out * 0.2, x, k),
            simMix(1.2 + Math.sin(turn) * out * 0.2, y, k),
            0,
            0x5b3fd6,
          ]);
        });
        tags[0][0].position.set(1.9, 1.3 - simEase(time, 20, 100) * 1.2, 0);
      } else if (clip === 1) {
        const fall = simSpan(time, 10, 45),
          spill = simEase(time, 45, 100);
        egg.visible = time < 45;
        egg.position.set(-0.75 + fall * 1.1, simMix(1.1, FLOOR + 0.35, fall * fall), 0);
        egg.rotation.z = -fall * 2;
        yolk.visible = time >= 45;
        yolk.scale.set(0.6 + spill * 1.6, 0.35 - spill * 0.2, 1);
        if (time >= 45)
          SHELL.forEach(([x, high, turn]) =>
            pts.push([
              0.4 + x * (0.25 + spill * 1.5),
              FLOOR + 0.08 + Math.sin(simSpan(time, 45, 75) * 3.1416) * high,
              0.1 + Math.sin(turn) * 0.1,
              0xf3e3c8,
              1.4,
            ]),
          );
        tags[1][0].position.copy(egg.visible ? egg.position : yolk.position).y += 0.75;
        n39Retag(tags[1][0], time < 45 ? "Egg" : "Broken egg");
      } else {
        const u = time / 50 - 1;
        ball.position.set(u * 2.6, FLOOR + 0.28 + 3.6 * (1 - u * u), 0);
        tags[2][0].position.set(u * 2.6, ball.position.y + 0.55, 0);
      }
      dots(pts);
      n39Retag(wayTag, back ? "Film: backwards" : "Film: forwards");
      S.say(
        clip === 2
          ? "One bounce looks right both ways. The rules for a single knock work the same forwards and backwards."
          : clip === 0
            ? back
              ? "Backwards, the ink gathers into one drop. No rule forbids it, but it is so unlikely that nobody will ever see it."
              : "The ink spreads through the water by itself, with nobody stirring. Now slide the film backwards."
            : back
              ? "Backwards, the bits fly together into a whole egg. You know at once that this film is running the wrong way."
              : "The egg rolls off, falls and breaks. Now slide the film backwards.",
      );
    };
    const film = S.slider("Film", [0, 100, 35, 1], "", (v) => {
      if (v !== time) back = v < time;
      time = v;
      draw();
    });
    n39Chips(S, ["Ink", "Egg", "Ball"], 0, (i) => ((clip = i), draw()));
    // the film runs by itself after a press; for a child who asked for less motion it jumps a fifth of the way
    S.buttons(
      [
        ["◀ Back", -1],
        ["Play ▶", 1],
      ].map(([name, way]) => [name, () => (S.calm ? film.set(simClamp(time + way * 20, 0, 100)) : (play = way))]),
    );
    S.frame((dt) => {
      if (!play) return;
      film.set(simClamp(time + play * dt * 30, 0, 100));
      if (time <= 0 || time >= 100) play = 0;
    });
  },
};

SIMS["demon-door"] = {
  title: "Maxwell's demon at the door",
  run(S) {
    const [W, H, DOOR] = [4.3, 1.95, 0.8],
      rnd = simRandom(1867),
      tell = n39Tell(S),
      bits = n39Dots(S, 0.11, 48),
      door = n39Box(S, [0.1, DOOR * 2], N39_GOLD, [0, 0, 0.05], 0.55),
      notesTag = n39Tag(S, "Notes: 0", [-2.7, 2.5, 0]),
      heatTag = n39Tag(S, "Heat out: 0", [0, -2.45, 0]),
      sideTags = [-3, 3].map((x) => n39Tag(S, "Fast here: 0", [x, -2.45, 0]));
    let list = [],
      demon = true,
      notes = 0,
      heat = 0;
    n39Box(S, [W * 2 + 0.25, H * 2 + 0.25], 0x16213f, [0, 0, -0.2]);
    [1, -1].forEach((up) => n39Box(S, [0.1, H - DOOR + 0.12], 0x8fa3c7, [0, (up * (H + DOOR + 0.12)) / 2, 0]));
    // the demon: a made-up watcher sitting on the wall
    n39Ball(S, 0.3, 0x9b6bff, [0, H + 0.42, 0.1]);
    [-0.11, 0.11].forEach((x) => {
      n39Ball(S, 0.08, 0xffffff, [x, H + 0.48, 0.36]);
      n39Ball(S, 0.04, 0x10131f, [x, H + 0.46, 0.43]);
    });
    n39Tag(S, "Demon (made up)", [2.1, 2.5, 0]);
    n39Tag(S, "Door", [0.7, 0, 0]);
    n39Tag(S, "Red: fast", [-3.3, 1.55, 0]);
    n39Tag(S, "Blue: slow", [-3.3, 1.05, 0]);
    n39View(S);
    const draw = () => {
      const fast = [0, 0];
      list.forEach((b) => b.fast && fast[+(b.x > 0)]++);
      bits(list.map((b) => [b.x, b.y, 0, b.fast ? 0xff5a3c : 0x4f8df5]));
      door.visible = demon;
      sideTags.forEach((tag, i) => n39Retag(tag, `Fast here: ${fast[i]}`));
      n39Retag(notesTag, `Notes: ${notes}`);
      n39Retag(heatTag, `Heat out: ${heat}`);
      heatTag.visible = heat > 0;
      const sorted = fast[1] >= list.length * 0.4;
      tell(
        !demon
          ? "The door stands open. Fast red bits and slow blue bits wander both ways, so both sides stay mixed."
          : heat && notes < 15
            ? "Wiping the notes let heat out, so the count of ways went up after all. Nobody has built a demon that wins."
            : sorted
              ? "Sorted, but the demon holds a note for every check. Most physicists say wiping the notes lets out at least as much heat; some say the jiggling door fails first."
              : "The demon opens the door only for fast bits going right and slow bits going left. The right side warms with no pushing: is the second law beaten?",
      );
    };
    const step = (dt) => {
      for (let n = Math.ceil(dt / 0.02); n > 0; n--)
        n39Fly(
          list,
          dt / Math.ceil(dt / 0.02),
          W,
          H,
          (b) => Math.abs(b.y) < DOOR && (!demon || (notes++, b.fast === b.vx > 0)),
        );
      draw();
    };
    S.slider("Bits", [12, 48, 24, 4], "", (v) => {
      list = n39Bits(rnd, v, W, H, (i) => (i % 2 ? 1.3 : 3.2));
      // fast and slow ones start evenly on both sides
      list.forEach((b, i) => ((b.fast = !(i % 2)), (b.x = Math.abs(b.x) * (i % 4 < 2 ? -1 : 1))));
      notes = heat = 0;
      draw();
    });
    S.toggle("Demon sorts", true, (on) => ((demon = on), draw()));
    S.buttons([["Wipe notes", () => ((heat += notes), (notes = 0), draw())]]);
    n39Go(S, step, 3);
  },
};

SIMS["one-in-twenty-out"] = {
  title: "Sunlight in, heat rays out",
  run(S) {
    const [EX, EY] = [1.6, 0.2],
      tell = n39Tell(S),
      light = n39Dots(S, 0.17, 5),
      rays = n39Dots(S, 0.06, 100),
      inTag = n39Tag(S, "Light in: 2", [-2.2, 1.55, 0]),
      outTag = n39Tag(S, "Heat out: 40", [3.3, 2.55, 0]);
    let count = 2,
      sums = false,
      phase = 0.3;
    n39Ball(S, 1.9, 0xffd94a, [-6.3, 0.3, -0.5]).material.emissive.set(0xffb300);
    n39Ball(S, 1, 0x2f7fd6, [EX, EY, 0]);
    // land with no borders
    [
      [-0.35, 0.3, 0.5, 0.42],
      [0.3, -0.2, 0.42, 0.5],
      [0.1, 0.62, 0.3, 0.2],
    ].forEach(([x, y, w, h]) => n39Ball(S, 1, 0x4caf50, [EX + x, EY + y, 0.72]).scale.set(w, h, 0.3));
    n39Tag(S, "Sun: very hot", [-4.3, 2.3, 0]);
    n39Tag(S, "Earth", [EX, EY - 1.3, 0]);
    n39Tag(S, "Not to scale", [-3.9, -2.3, 0]);
    n39View(S);
    const draw = () => {
      light(
        Array.from({ length: count }, (_, j) => {
          const y = EY + (j - (count - 1) / 2) * 0.42;
          return [simMix(-4.2, EX - Math.sqrt(1 - (y - EY) ** 2), phase), y, 0.2, 0xffe066];
        }),
      );
      // twenty small packets leave for each big one that came, in rings that spread out
      rays(
        Array.from({ length: count * 20 }, (_, k) => {
          const out = (phase + (k % 5) / 5) % 1,
            far = 1.1 + out * 3.2;
          return [
            EX + far * Math.cos(k * 2.39996),
            EY + far * Math.sin(k * 2.39996) * 0.85,
            0.1,
            0xff5a3c,
            1 - out / 2,
          ];
        }),
      );
      n39Retag(inTag, sums ? `Light in: ${count} × 20` : `Light in: ${count}`);
      n39Retag(outTag, sums ? `Heat out: ${count * 20} × 1` : `Heat out: ${count * 20}`);
      tell(
        sums
          ? `Energy in is ${count * 20} and energy out is ${count * 20}, so the Earth does not keep heating up. What the Earth gains is gathered energy to use before passing it on.`
          : `${count} big ${count === 1 ? "packet" : "packets"} of sunlight in, about ${count * 20} small packets of heat rays out: the same energy, far more spread out. That flow drives wind, rain and every living being.`,
      );
    };
    S.slider("Sunlight", [1, 5, 2, 1], "", (v) => ((count = v), draw()));
    S.toggle("Count energy", false, (on) => ((sums = on), draw()));
    n39Go(
      S,
      (dt) => {
        phase = (phase + dt / 5) % 1;
        draw();
      },
      0.8,
    );
  },
};

/* ---------- order and chaos ---------- */
SIMS["dome-and-bowl"] = {
  title: "The kadai dome and the bowl",
  run(S) {
    const { T, scene, camera } = S,
      [R, r, DOME, BOWL] = [1.5, 0.13, -2.4, 2.4],
      COLOURS = [0xff6b5a, N39_GOLD, 0x7bd66a, 0x4fb0ff, 0xd38bff],
      // which way each try leans off the top of the dome, and how far up the side of the bowl it starts
      WAYS = [0.4, 1.7, 2.9, 4.2, 5.4],
      HIGH = [1.2, 0.85, 1.05, 0.7, 1.3],
      marbles = n39Dots(S, r, 10),
      trail = n39Dots(S, 0.045, 260),
      gapTag = n39Tag(S, "Starts 0.5 mm apart", [DOME, 0.25, 2.3]);
    let time = 55,
      gap = 0.5;
    scene.add(
      simShape(T, new T.BoxGeometry(11.5, 0.1, 6.5), 0x24365c, [0, -0.05, 0]),
      simShape(T, new T.SphereGeometry(R, 40, 20, 0, 6.283, 0, 1.5708), 0x4a5566, [DOME, 0, 0], { metalness: 0.5 }),
      simShape(T, new T.SphereGeometry(R, 40, 20, 0, 6.283, 1.5708, 1.5708), 0x9fc4e8, [BOWL, R, 0], {
        transparent: true,
        opacity: 0.4,
        side: T.DoubleSide,
        depthWrite: false,
      }),
    );
    n39Tag(S, "Upturned kadai", [DOME, 2.5, 0]);
    n39Tag(S, "Bowl", [BOWL, 2.5, 0]);
    n39Tag(S, "Starts far apart", [BOWL, 0.25, 2.3]);
    n39Tag(S, "5 tries each", [0, 0.25, 2.8]);
    camera.position.set(0, 6, 8.5);
    S.orbit.target.set(0, 0.7, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 17;
    life4Lift(S);
    // where try i is after t seconds. On the dome the lean feeds itself and grows, until the marble rolls off onto the table
    const onDome = (i, t) => {
      const lean0 = (gap * 0.01) / R,
        off = 0.9 * Math.acosh(1.45 / lean0),
        lean = Math.min(1.45, lean0 * Math.cosh(t / 0.9)),
        out = lean < 1.45 ? (R + r) * Math.sin(lean) : R + r + simEase(t, off, off + 1.5),
        y = lean < 1.45 ? (R + r) * Math.cos(lean) : r;
      return [DOME + out * Math.cos(WAYS[i]), y, out * Math.sin(WAYS[i])];
    };
    // in the bowl the slope sends the marble back: the swings shrink to nothing
    const inBowl = (i, t) => {
      const lean = HIGH[i] * Math.cos(2.4 * t) * Math.exp(-0.45 * t),
        out = (R - r) * Math.sin(lean);
      return [BOWL + out * Math.cos(WAYS[i]), R - (R - r) * Math.cos(lean), out * Math.sin(WAYS[i])];
    };
    const draw = () => {
      const t = time / 10,
        tries = [onDome, inBowl].flatMap((where) => COLOURS.map((colour, i) => [where, i, colour]));
      marbles(tries.map(([where, i, colour]) => [...where(i, t), colour]));
      trail(
        tries.flatMap(([where, i, colour]) =>
          Array.from({ length: 26 }, (_, k) => [...where(i, (t * k) / 26), colour]),
        ),
      );
      n39Retag(gapTag, `Starts ${gap} mm apart`);
      S.say(
        time < 12
          ? "Five tries, shown together. On the kadai each starts a hair off the top; in the bowl they start far apart. Slide the time."
          : time < 85
            ? "On the kadai the slope leans the way the marble is already off, so a tiny gap feeds itself and grows. In the bowl the slope sends each marble back."
            : `Kadai: starts ${gap} mm apart, ends far apart. Bowl: starts far apart, ends on one spot. The same pull of gravity, and no chance was added.`,
      );
    };
    S.slider("Time", [0, 100, 55, 1], "", (v) => ((time = v), draw()));
    S.slider("Start gap", [0.1, 2, 0.5, 0.1], " mm", (v) => ((gap = v), draw()));
  },
};

// the path of Edward Lorenz's small model of weather from a start [x, y, z]: `steps` points, each [x, y, z], a hundredth of
// a unit of time apart
const n39Lorenz = (start, steps) => {
  let [x, y, z] = start;
  const pts = [],
    DT = 0.005,
    pull = (x, y, z) => [10 * (y - x), x * (28 - z) - y, x * y - (8 / 3) * z];
  for (let n = 0; n < steps * 2; n++) {
    const [a, b, c] = pull(x, y, z),
      [d, e, f] = pull(x + (a * DT) / 2, y + (b * DT) / 2, z + (c * DT) / 2);
    x += d * DT;
    y += e * DT;
    z += f * DT;
    if (n % 2) pts.push([x, y, z]);
  }
  return pts;
};
SIMS["lorenz-wings"] = {
  title: "Two paths on Lorenz's wings",
  run(S) {
    const { T, scene, camera } = S,
      STEPS = 2600,
      GAPS = [
        ["10", 1],
        ["1,000", 3],
        ["1 lakh", 5],
      ],
      place = ([x, y, z]) => [x * 0.16, (z - 25) * 0.105, y * 0.12],
      first = n39Lorenz([1, 1, 1], 700).pop(),
      paths = [n39Lorenz(first, STEPS).map(place), []],
      lines = [0xffd166, 0x4fd1ff].map((color) => {
        const line = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color }));
        line.frustumCulled = false;
        scene.add(line);
        return line;
      }),
      lay = (line, pts) => {
        line.geometry.dispose();
        line.geometry = new T.BufferGeometry();
        line.geometry.setAttribute("position", new T.BufferAttribute(new Float32Array(pts.flat()), 3));
      },
      heads = n39Dots(S, 0.13, 2),
      tags = [n39Tag(S, "Path 1", [0, 0, 0]), n39Tag(S, "Path 2", [0, 0, 0])],
      partTag = n39Tag(S, "They part here", [0, 0, 0]);
    let time = 45,
      gap = 1,
      parts = 0;
    n39Tag(S, "Model weather", [-3.6, 2.9, 0]);
    camera.position.set(0, 0.6, 10.5);
    S.orbit.target.set(0, 0, 0);
    S.orbit.minDistance = 5;
    S.orbit.maxDistance = 18;
    life4Lift(S);
    lay(lines[0], paths[0]);
    const draw = () => {
      const n = Math.round((time / 100) * (STEPS - 1)),
        ends = paths.map((pts) => pts[n]);
      lines.forEach((line) => line.geometry.setDrawRange(0, n + 1));
      heads(ends.map((p, i) => [...p, i ? 0x4fd1ff : 0xffd166]));
      tags.forEach((tag, i) => tag.position.set(ends[i][0], ends[i][1] + (i ? -0.45 : 0.45), ends[i][2]));
      partTag.visible = n >= parts;
      S.say(
        n < parts
          ? `Two paths of a small model of weather (Edward Lorenz, 1963) start 1 part in ${GAPS[gap][0]} apart. They still run together: slide the time on.`
          : time < 95
            ? "The paths have parted, though the rule has no chance in it. Both stay on the same two wings: chaos has a shape."
            : "Try a smaller gap: the paths stay together only a little longer. A butterfly cannot make a storm; a tiny change can shift when one comes.",
      );
    };
    const start = (i) => {
      gap = i;
      paths[1] = n39Lorenz([first[0] * (1 + 10 ** -GAPS[i][1]), first[1], first[2]], STEPS).map(place);
      lay(lines[1], paths[1]);
      // the first moment the two paths are clearly apart
      parts = paths[1].findIndex((p, k) => Math.hypot(...p.map((v, c) => v - paths[0][k][c])) > 0.6);
      if (parts < 0) parts = STEPS;
      partTag.position.set(...paths[0][Math.min(parts, STEPS - 1)]).y -= 0.5;
      draw();
    };
    start(1);
    S.slider("Time", [0, 100, 45, 1], "", (v) => ((time = v), draw()));
    n39Chips(
      S,
      GAPS.map(([name]) => `1 in ${name}`),
      1,
      start,
    );
  },
};

SIMS["flock-no-leader"] = {
  title: "A flock with no leader",
  run(S) {
    const { T } = S,
      [W, H, MID, FAST] = [10.8, 5.2, 0.05, 1.2],
      tell = n39Tell(S),
      birds = n39Dots(S, 1, 80, new T.ConeGeometry(0.12, 0.42, 8)),
      oneTag = n39Tag(S, "One bird", [0, 0, 0]),
      rules = { close: true, apart: true, same: true },
      // the short way from a to b in a sky that joins up edge to edge
      wrap = (d, span) => d - span * Math.round(d / span);
    let list = [],
      near = [],
      rnd = simRandom(1);
    n39Tag(S, "Yellow: 7 nearest", [-3.5, 2.6, 0]);
    n39Tag(S, "A model flock", [3.8, 2.6, 0]);
    n39View(S);
    const tick = (dt) => {
      const pushes = list.map((b, i) => {
        const seven = list
          .map((o, j) => {
            const dx = wrap(o.x - b.x, W),
              dy = wrap(o.y - b.y, H);
            return { o, j, dx, dy, d: Math.hypot(dx, dy) || 0.01 };
          })
          .filter((q) => q.j !== i)
          .sort((p, q) => p.d - q.d)
          .slice(0, 7);
        if (!i) near = seven.map((q) => q.j);
        let ax = (rnd() - 0.5) * 3,
          ay = (rnd() - 0.5) * 3;
        for (const { o, dx, dy, d } of seven) {
          if (rules.close) (ax += dx * 0.13), (ay += dy * 0.13);
          if (rules.apart && d < 0.45) (ax -= (dx / d) * (0.45 - d) * 14), (ay -= (dy / d) * (0.45 - d) * 14);
          if (rules.same) (ax += (o.vx - b.vx) * 0.25), (ay += (o.vy - b.vy) * 0.25);
        }
        return [ax, ay];
      });
      list.forEach((b, i) => {
        b.vx += pushes[i][0] * dt;
        b.vy += pushes[i][1] * dt;
        const speed = Math.hypot(b.vx, b.vy) || 1;
        b.vx *= FAST / speed;
        b.vy *= FAST / speed;
        b.x = wrap(b.x + b.vx * dt, W);
        b.y = MID + wrap(b.y - MID + b.vy * dt, H);
      });
    };
    const draw = () => {
      birds(
        list.map((b, i) => [
          b.x,
          b.y,
          0,
          !i ? 0xff8a3c : near.includes(i) ? N39_GOLD : 0xe8eefc,
          i ? 1 : 1.5,
          Math.atan2(b.vy, b.vx) - 1.5708,
        ]),
      );
      oneTag.position.set(list[0].x, list[0].y + 0.45, 0);
      tell(
        !rules.close && !rules.apart && !rules.same
          ? "No rules: every bird wanders alone."
          : !rules.same
            ? "Without 'same way' the birds may bunch, but they do not travel together."
            : !rules.close
              ? "They fly the same way as their neighbours, but nothing holds the flock together, so it thins out."
              : !rules.apart
                ? "Without 'not too close' the birds crowd onto one another."
                : "No bird leads. Each one watches only the 7 nearest: stay close, do not bump, fly the same way. Real birds do more than this model.",
      );
    };
    const step = (dt) => {
      for (let n = Math.max(1, Math.round(dt * 30)); n > 0; n--) tick(1 / 30);
      draw();
    };
    S.slider("Birds", [10, 80, 50, 5], "", (v) => {
      rnd = simRandom(86);
      list = Array.from({ length: v }, () => {
        const turn = rnd() * 6.283;
        return {
          x: (rnd() - 0.5) * W,
          y: MID + (rnd() - 0.5) * H,
          vx: Math.cos(turn) * FAST,
          vy: Math.sin(turn) * FAST,
        };
      });
      step(5);
    });
    [
      ["Stay close", "close"],
      ["Not too close", "apart"],
      ["Same way", "same"],
    ].forEach(([name, rule]) => S.toggle(name, true, (on) => ((rules[rule] = on), draw())));
    n39Go(S, step, 1);
  },
};

SIMS["paper-leaf-drop"] = {
  title: "Paper leaf or paper ball",
  run(S) {
    const [TOP, FLOOR, BALL, LEAF] = [2.1, -2.2, -3.7, 1.3],
      marks = n39Dots(S, 0.07, 130),
      ball = n39Ball(S, 0.17, 0xe8e4d8, [BALL, TOP, 0]),
      leaf = n39Ball(S, 0.5, 0x7bd66a, [LEAF, TOP, 0]),
      ballTag = n39Tag(S, "Paper ball", [0, 0, 0]),
      leafTag = n39Tag(S, "Paper leaf", [0, 0, 0]);
    let drops = 6,
      fall = 70;
    leaf.scale.set(0.85, 0.09, 0.5);
    n39Box(S, [10.8, 0.14], 0x5a4632, [0, FLOOR - 0.07, -0.1]);
    n39Tag(S, "Same height", [-1.2, 2.6, 0]);
    n39Tag(S, "Model flutter", [3.9, 2.6, 0]);
    n39Tag(S, "Ball marks", [BALL, FLOOR - 0.45, 0]);
    n39Tag(S, "Leaf marks", [LEAF + 0.4, FLOOR - 0.45, 0]);
    n39View(S);
    // the fall of the leaf on drop d, as 61 moments of [x, y, tilt]: six swings, each set by a number that a tiny change at
    // the start soon alters (a made-up flutter, not real air)
    const leafPath = (d) => {
      let z = 0.31 + d * 0.0013,
        x = LEAF;
      const pts = [];
      for (let n = 0; n < 10; n++) z = 3.99 * z * (1 - z);
      for (let swing = 0; swing < 6; swing++) {
        z = 3.99 * z * (1 - z);
        const to = simClamp(x + (z - 0.5) * 1.7, -1.9, 4.9);
        for (let n = 0; n < 10; n++) {
          const u = n / 10;
          pts.push([
            simMix(x, to, (1 - Math.cos(u * 3.1416)) / 2),
            simMix(TOP, FLOOR + 0.06, (swing + u) / 6) - Math.sin(u * 3.1416) * 0.1,
            Math.sin(u * 3.1416) * Math.sign(to - x) * -0.55,
          ]);
        }
        x = to;
      }
      return [...pts, [x, FLOOR + 0.06, 0]];
    };
    const ballSpot = (d) => BALL + Math.sin(d * 7.3) * 0.05;
    const draw = () => {
      const path = leafPath(drops),
        at = (fall / 100) * 60,
        [a, b] = [path[Math.floor(at)], path[Math.ceil(at)]],
        k = at - Math.floor(at),
        down = simSpan(fall, 0, 45) ** 2,
        pts = [];
      leaf.position.set(simMix(a[0], b[0], k), simMix(a[1], b[1], k), 0);
      leaf.rotation.z = simMix(a[2], b[2], k);
      ball.position.set(ballSpot(drops), simMix(TOP, FLOOR + 0.17, down), 0);
      // marks where the earlier drops landed, and the way this leaf has come
      for (let d = 1; d < drops; d++)
        pts.push([leafPath(d)[60][0], FLOOR + 0.03, 0.2, 0x7bd66a], [ballSpot(d), FLOOR + 0.03, 0.2, 0xffffff]);
      path.slice(0, Math.floor(at) + 1).forEach(([x, y]) => pts.push([x, y, -0.1, 0xb7e8a8, 0.5]));
      marks(pts);
      ballTag.position.set(ball.position.x, ball.position.y + 0.45, 0);
      leafTag.position.set(leaf.position.x, leaf.position.y + 0.5, 0);
      S.say(
        drops < 8
          ? `Drop ${drops}: the same paper, the same weight. The ball falls straight to the same spot, and the flat leaf swings and slides to a new place.`
          : `After ${drops} drops the ball's marks sit in one heap and the leaf's are spread wide. The leaf follows rules too: tiny changes at the start grow with every swing.`,
      );
    };
    S.slider("Drops", [1, 20, 6, 1], "", (v) => ((drops = v), draw()));
    S.slider("Fall", [0, 100, 70, 1], "", (v) => ((fall = v), draw()));
  },
};

SIMS["pond-insects-rule"] = {
  title: "One rule for a pond of insects",
  run(S) {
    const graph = n39Board(S, [9.6, 3.6], [0, 0.35, 0]),
      YEARS = 40;
    let grow = 3.2,
      two = true;
    n39Tag(S, "Pond full", [-3.9, 2.45, 0]);
    n39Tag(S, "Years", [4.2, -1.75, 0]);
    n39Tag(S, "Yellow: pond 1", [-1.2, -1.75, 0]);
    const twoTag = n39Tag(S, "Blue: pond 2", [1.7, -1.75, 0]);
    n39Tag(S, "A model rule", [3.6, 2.45, 0]);
    n39View(S);
    // next year's share of a full pond: the insects multiply, and crowding cuts them back
    const run = (x, years) => {
      const list = [x];
      for (let n = 0; n < years; n++) list.push((x = grow * x * (1 - x)));
      return list;
    };
    const draw = () => {
      // after many years: how many sizes the pond goes round before it repeats (0 when it never does)
      const late = run(0.3, 700).slice(600),
        round =
          [1, 2, 4, 8, 16, 3, 5, 6, 7].find((p) =>
            late.slice(0, 40).every((v, i) => Math.abs(v - late[i + p]) < 1e-4),
          ) || 0;
      n39Graph(
        graph,
        [
          ["#5aa2ff", two ? run(0.3003, YEARS) : []],
          ["#f2c94c", run(0.3, YEARS)],
        ],
        1,
        YEARS,
      );
      twoTag.visible = two;
      S.say(
        round === 1
          ? `Each year the insects multiply by ${grow}, and crowding cuts them back. The pond settles at one steady size.`
          : round === 2
            ? "Now the pond swings: a big year, then a small year, again and again."
            : round
              ? `The pond goes round ${round} sizes before it repeats.`
              : `Now the numbers never repeat: chaos from one short rule (Robert May, 1976).${two ? " Pond 2 began with 1 more insect in 1,000, and soon differs." : ""}`,
      );
    };
    S.slider("Multiply by", [1.5, 4, 3.2, 0.05], "", (v) => ((grow = v), draw()));
    S.toggle("Two ponds", true, (on) => ((two = on), draw()));
  },
};

/* ---------- the laws of energy ---------- */
SIMS["gas-through-door"] = {
  title: "Gas through an open door",
  run(S) {
    const [W, H, DOOR] = [4.4, 1.85, 0.7],
      tell = n39Tell(S),
      bits = n39Dots(S, 0.1, 100),
      door = n39Box(S, [0.1, DOOR * 2], N39_GOLD, [0, 0, 0.05]),
      sideTags = [n39Tag(S, "Left: 0", [-2.3, 2.35, 0]), n39Tag(S, "Right: 0", [2.3, 2.35, 0])],
      backTag = n39Tag(S, "All back left: 0", [0, -2.4, 0]);
    let list = [],
      open = true,
      back = 0,
      wasAll = true,
      rnd = simRandom(1);
    n39Box(S, [W * 2 + 0.25, H * 2 + 0.25], 0x16213f, [0, 0, -0.2]);
    [1, -1].forEach((up) => n39Box(S, [0.1, H - DOOR + 0.12], 0x8fa3c7, [0, (up * (H + DOOR + 0.12)) / 2, 0]));
    n39Tag(S, "Wall", [0.65, 1.4, 0]);
    const doorTag = n39Tag(S, "Door: open", [1.25, 0, 0]);
    n39View(S);
    const draw = () => {
      const n = list.length,
        left = list.filter((b) => b.x < 0).length,
        ways = n <= 20 ? (2 ** n).toLocaleString("en-IN") : `a number with ${Math.floor(n * 0.30103) + 1} digits`;
      bits(list.map((b) => [b.x, b.y, 0, 0x8fe3c0]));
      door.visible = !open;
      n39Retag(doorTag, open ? "Door: open" : "Door: shut");
      n39Retag(sideTags[0], `Left: ${left}`);
      n39Retag(sideTags[1], `Right: ${n - left}`);
      n39Retag(backTag, `All back left: ${back}`);
      tell(
        !open
          ? left === n
            ? "The door is shut and all the gas is on the left. Open the door."
            : "The door is shut again, and each bit stays on the side where it was caught."
          : n <= 10
            ? `Nothing pushes the bits apart: each one just wanders. With only ${n}, all of them are back on the left now and then: ${back} ${back === 1 ? "time" : "times"} so far.`
            : `With ${n} bits, 'all on the left' is 1 way out of ${ways}. It is not forbidden, only far too rare to see: that is the second law.`,
      );
    };
    const step = (dt) => {
      for (let n = Math.ceil(dt / 0.02); n > 0; n--) {
        n39Fly(list, dt / Math.ceil(dt / 0.02), W, H, (b) => open && Math.abs(b.y) < DOOR);
        const all = list.every((b) => b.x < 0);
        if (all && !wasAll) back++;
        wasAll = all;
      }
      draw();
    };
    S.slider("Bits of gas", [2, 100, 4, 2], "", (v) => {
      rnd = simRandom(27);
      list = n39Bits(rnd, v, W, H, () => 2.4, true);
      back = 0;
      wasAll = true;
      step(open ? 4 : 0);
    });
    S.toggle("Door open", true, (on) => ((open = on), draw()));
    n39Go(S, step, 2);
  },
};

SIMS["meeting-temperature"] = {
  title: "Warm and cold water meet",
  run(S) {
    const { T } = S,
      [BASE, WARM, COLD] = [-1.9, 60, 20],
      // water in a vessel w wide at x, with the glass round it
      vessel = (x, w) => {
        n39Box(S, [w + 0.16, 3], 0xbfd8ff, [x, BASE + 1.45, -0.1], 0.18);
        return n39Box(S, [w, 1], 0xffffff, [x, BASE, 0]);
      },
      waters = [vessel(-4, 1.3), vessel(4, 1.3), vessel(0, 3.4)],
      fill = (water, high, temp) => {
        water.scale.y = high;
        water.position.y = BASE + high / 2;
        water.material.color.copy(n39Warm(T, (temp - COLD) / (WARM - COLD)));
      },
      mark = n39Ball(S, 0.16, 0xffffff, [0, 1.75, 0.1]),
      tags = [n39Tag(S, "Warm: 3 cups", [-4, 1.35, 0]), n39Tag(S, "Cold: 1 cup", [4, 1.35, 0])],
      mixTag = n39Tag(S, "Mix: 50 °C", [0, 1.3, 0]);
    let warm = 3,
      cold = 1;
    // a scale from the cold water's warmth to the warm water's
    Array.from({ length: 20 }, (_, i) =>
      n39Box(S, [0.21, 0.14], 0xffffff, [-1.9 + i * 0.2, 1.75, 0]).material.color.copy(n39Warm(T, i / 19)),
    );
    n39Box(S, [0.05, 0.4], 0xffffff, [0, 1.75, 0.05]);
    n39Tag(S, "20 °C", [-2.6, 1.75, 0]);
    n39Tag(S, "60 °C", [2.6, 1.75, 0]);
    n39Tag(S, "Halfway", [0, 2.25, 0]);
    n39Tag(S, "Model: no heat lost", [0, BASE - 0.4, 0]);
    n39View(S);
    const draw = () => {
      const temp = (warm * WARM + cold * COLD) / (warm + cold),
        cups = (n) => `${n} ${n === 1 ? "cup" : "cups"}`;
      fill(waters[0], warm * 0.5, WARM);
      fill(waters[1], cold * 0.5, COLD);
      fill(waters[2], (warm + cold) * 0.19, temp);
      mark.position.x = simMix(-2, 2, (temp - COLD) / (WARM - COLD));
      mixTag.position.x = mark.position.x;
      n39Retag(tags[0], `Warm: ${cups(warm)}`);
      n39Retag(tags[1], `Cold: ${cups(cold)}`);
      n39Retag(mixTag, `Mix: ${Math.round(temp)} °C`);
      S.say(
        `${cups(warm)} at 60 °C ${warm === 1 ? "meets" : "meet"} ${cups(cold)} at 20 °C and settle at ${Math.round(temp)} °C, ${
          warm === cold ? "exactly halfway" : "nearer the bigger share"
        }. The heat the warm water loses is the heat the cold water gains.`,
      );
    };
    S.slider("Warm cups", [1, 5, 3, 1], "", (v) => ((warm = v), draw()));
    S.slider("Cold cups", [1, 5, 1, 1], "", (v) => ((cold = v), draw()));
  },
};

SIMS["matka-fast-leave"] = {
  title: "A matka: the fastest ones leave",
  run(S) {
    const { T } = S,
      [COUNT, SKIN, TOP] = [48, -1.7, -0.3],
      rnd = simRandom(35),
      tell = n39Tell(S),
      dots = n39Dots(S, 0.12, COUNT + 70),
      // the water in the wet skin of the pot: where each bit is and how much energy of movement it has (1 is the share
      // each has when the water is as warm as the air)
      water = Array.from({ length: COUNT }, () => ({
        x: (rnd() * 2 - 1) * 5,
        y: simMix(SKIN + 0.15, TOP - 0.1, rnd()),
        e: -Math.log(1 - rnd() * 0.98),
      })),
      // water already in the air, drawn in fixed places
      HAZE = Array.from({ length: 40 }, () => [(rnd() * 2 - 1) * 5, simMix(TOP + 0.5, 2.6, rnd())]),
      waterTag = n39Tag(S, "Water: 35 °C", [3.5, TOP + 0.3, 0]);
    let vapour = [],
      damp = 10,
      shown = 1;
    n39Box(S, [10.8, 0.9], 0xa8623a, [0, SKIN - 0.45, -0.1]);
    n39Box(S, [10.8, TOP - SKIN], 0x4f8df5, [0, (TOP + SKIN) / 2, -0.1], 0.25);
    n39Tag(S, "Wet skin of pot", [-2.9, SKIN - 0.45, 0]);
    n39Tag(S, "Air: 35 °C", [-3.7, 2.55, 0]);
    n39Tag(S, "Red: fast", [3.8, 2.55, 0]);
    n39Tag(S, "Blue: slow", [3.8, 2.05, 0]);
    n39Tag(S, "Fast ones leave", [-0.4, 1.3, 0]);
    n39Tag(S, "Model numbers", [3.5, SKIN - 0.45, 0]);
    n39View(S);
    const mean = () => water.reduce((a, b) => a + b.e, 0) / COUNT;
    const tick = (dt) => {
      // knocks share the energy out afresh, by chance
      for (let n = 0; n < 4; n++) {
        const [a, b] = [water[Math.floor(rnd() * COUNT)], water[Math.floor(rnd() * COUNT)]],
          both = a.e + b.e,
          share = rnd();
        a.e = both * share;
        b.e = both - a.e;
      }
      // the fastest of a few bits flies off, unless the air is too damp to take it; fresh water seeps through the clay
      if (rnd() < dt * 9 * (1 - damp / 100)) {
        const out = Array.from({ length: 6 }, () => water[Math.floor(rnd() * COUNT)]).sort((a, b) => b.e - a.e)[0];
        if (out.e > 1.6) {
          vapour.push({ x: out.x, y: TOP, vx: (rnd() - 0.5) * 0.8, vy: 0.8 + Math.sqrt(out.e) * 0.5, e: out.e });
          out.e = mean();
          out.y = SKIN + 0.15;
        }
      }
      // the warmer air warms the water a little all the time
      const gain = (1 - mean()) * 0.5 * dt;
      water.forEach((b) => {
        b.e = Math.max(0.02, b.e + gain);
        b.x = simClamp(b.x + (rnd() - 0.5) * Math.sqrt(b.e) * 0.12, -5.2, 5.2);
        b.y = simClamp(b.y + (rnd() - 0.5) * Math.sqrt(b.e) * 0.12, SKIN + 0.12, TOP - 0.08);
      });
      vapour.forEach((v) => ((v.x += v.vx * dt), (v.y += v.vy * dt)));
      vapour = vapour.filter((v) => v.y < 3).slice(-30);
      shown += (mean() - shown) * Math.min(1, dt * 2);
    };
    const draw = () => {
      const temp = Math.round(35 - 25 * (1 - shown));
      dots([
        ...water.map((b) => [b.x, b.y, 0, n39Warm(T, b.e / 2.6)]),
        ...vapour.map((v) => [v.x, v.y, 0, n39Warm(T, v.e / 2.6)]),
        ...HAZE.slice(0, Math.round(damp * 0.4)).map(([x, y]) => [x, y, -0.1, 0x9fb4d8, 0.7]),
      ]);
      n39Retag(waterTag, `Water: ${temp} °C`);
      tell(
        damp < 40
          ? `Dry air: the fastest bits of water fly off the wet pot and take their energy with them. The water left behind has less each: ${temp} °C, with no motor.`
          : damp < 80
            ? `Damper air already holds much water, so fewer fast bits leave for good. The pot cools the water less: ${temp} °C.`
            : `Very damp air, as before rain: almost no bits leave, and the water stays near the air's warmth, ${temp} °C. A matka works poorly on such a day.`,
      );
    };
    const step = (dt) => {
      for (let n = Math.ceil(dt / 0.04); n > 0; n--) tick(dt / Math.ceil(dt / 0.04));
      draw();
    };
    S.slider("Damp air", [0, 100, 10, 5], "%", (v) => ((damp = v), draw()));
    step(20);
    n39Go(S, step, 2);
  },
};

SIMS["neem-pays-heat"] = {
  title: "A neem seedling pays in heat",
  run(S) {
    const { T, scene } = S,
      [GROUND, X] = [-2.0, -1.6],
      tell = n39Tell(S),
      packets = n39Dots(S, 0.13, 10),
      heat = n39Dots(S, 0.06, 80),
      stem = simAt(new T.Mesh(new T.CylinderGeometry(0.06, 0.09, 1, 10), simMat(T, 0x8a6a45)), X, GROUND, 0),
      leaves = Array.from({ length: 14 }, () => n39Ball(S, 0.5, 0x4caf50, [X, 0, 0])),
      bars = [n39Box(S, [0.8, 1], 0x4caf50, [2.5, GROUND, 0]), n39Box(S, [0.8, 1], 0xff5a3c, [4.3, GROUND, 0])],
      barTags = [n39Tag(S, "Order built", [2.5, 0, 0]), n39Tag(S, "Heat spread", [4.3, 0, 0])];
    let days = 30,
      sun = 80,
      phase = 0.2;
    scene.add(stem);
    n39Box(S, [10.8, 0.7], 0x6b4a2f, [0, GROUND - 0.35, -0.1]);
    n39Tag(S, "Sunlight: gathered", [-3.6, 2.6, 0]);
    n39Tag(S, "Heat: spread out", [-0.2, 2.1, 0]);
    n39Tag(S, "Neem seedling", [X, GROUND - 0.4, 0]);
    n39Tag(S, "Bars: a model", [3.4, GROUND - 0.4, 0]);
    n39View(S);
    const draw = () => {
      // with light the seedling grows; in the dark they live on the seed's food for some days, then wilt
      const lit = sun >= 15,
        grown = (days / 60) * (lit ? sun / 100 : 0.12),
        wilt = lit ? 0 : simSpan(days, 8, 40),
        tall = 0.35 + grown * 3.4,
        order = grown * (1 - wilt),
        spread = 0.15 + (days / 60) * (0.5 + sun / 100) * 1.7;
      stem.scale.y = tall;
      stem.position.y = GROUND + tall / 2;
      leaves.forEach((leaf, i) => {
        const up = 0.3 + Math.floor(i / 2) * 0.45,
          side = i % 2 ? 1 : -1;
        leaf.visible = up < tall;
        leaf.scale.set(0.75, 0.2, 0.3);
        leaf.position.set(X + side * 0.36, GROUND + up + 0.12 - wilt * 0.2, 0);
        leaf.rotation.z = side * (0.35 - wilt * 1.1);
        leaf.material.color.set(0x4caf50).lerp(new T.Color(0x8a6a3a), wilt);
      });
      packets(
        Array.from({ length: Math.round(sun / 12.5) }, (_, i) => {
          const k = (phase + i / 8) % 1;
          return [simMix(-5, X - 0.2, k) + (i % 3) * 0.25, simMix(2.9, GROUND + tall * 0.7, k), 0.2, 0xffe066];
        }),
      );
      heat(
        Array.from({ length: Math.round(12 + sun * 0.6) }, (_, i) => {
          const k = (phase + i * 0.137) % 1,
            far = 0.4 + k * 2.6;
          return [
            X + far * Math.cos(i * 2.39996),
            GROUND + tall / 2 + far * Math.sin(i * 2.39996) * 0.8,
            0.1,
            0xff5a3c,
            1 - k / 2,
          ];
        }),
      );
      [Math.max(0.03, order * 2.2), spread * 1.5].forEach((high, i) => {
        bars[i].scale.y = high;
        bars[i].position.y = GROUND + high / 2;
        barTags[i].position.y = GROUND + high + 0.3;
      });
      tell(
        days < 5
          ? "Day 0: a seed, with a little stored food. Slide the days and watch what goes in and what comes out."
          : lit
            ? "The neem seedling takes in gathered sunlight and builds leaves, so order grows here. They pour out more spread-out heat than the order they build, so the second law is kept."
            : "With the sunlight shut off, the seedling lives on stored food, then cannot keep their order. A living being is an open system, and needs gathered energy flowing through.",
      );
    };
    S.slider("Days", [0, 60, 30, 1], "", (v) => ((days = v), draw()));
    S.slider("Sunlight", [0, 100, 80, 5], "%", (v) => ((sun = v), draw()));
    n39Go(
      S,
      (dt) => {
        phase = (phase + dt / 6) % 1;
        draw();
      },
      1,
    );
  },
};
