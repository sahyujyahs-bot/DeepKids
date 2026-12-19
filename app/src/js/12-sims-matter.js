/* 3D scenes about matter (list: app/content/3d_sims/MASTER.md, batch 9), and the particle box that every scene about
   particles reuses. Engine and the way a scene is written: 12-sim-engine.js

   THE PARTICLE BOX, in two parts:
   particleGas(o)    the physics alone (no drawing): balls that push each other apart when they touch, pull a little
                     when near (if o.attract), fall (if o.gravity), bounce off the walls and off a moving lid or piston.
                     Nothing about solid, liquid or gas is written in: cold balls that attract settle into a crystal, warmer
                     ones slide as a liquid, hot ones fly as a gas, because of the forces alone.
   particleBox(S, o) the same, drawn in a glass box in a scene, and stepped every frame.

   Units inside: lengths in particle widths (o.d world units is one width), mass 1 for an ordinary particle, energy in
   units of the pull between two particles. Temperature is given as kT in those units: with o.attract 1 the crystal melts
   near 0.6 to 0.7 and nothing is left of the liquid above about 1.1 (see the scenes below for numbers that work).

   o = {
     size: [x, y, z]   inside of the box, world units
     d: 0.5            width of an ordinary particle, world units
     types: [{ n, color, r, m }]   how many of each kind; r (radius, in widths, 0.5 if left out), m (mass, 1 if left out)
     temp: 1           kT to start with
     attract: 0        how strongly near particles pull on each other (0 = a gas that never turns liquid, 1 = full)
     core: 1           the width at which particles push apart, as a share of the drawn width (smaller for a thin gas)
     gravity: 0        downward pull
     place: "fill"     "fill" spreads the particles through the box, "block" stacks them as a crystal on the floor
     piston: null      "x" or "y": the wall at the far end of that axis can be moved with lid(share)
     lid: 1            where that wall starts, as a share of the full length
     smooth: 1.2       the push on the walls is averaged over about this much time
     relax: 0.5        how quickly the walls bring the particles to the set temperature (time units; bigger = slower)
     rate: 4           time units of physics for each second on screen
     seed: 1           the start is the same every time for the same seed
   }
   The box gives back: n, pos, vel (Float32Array, 3 numbers each, in widths), kind, near (how many neighbours touch each
   particle), heat(kT), lid(share of the full length, 0 to 1), temperature() (measured kT), pressure (push on each bit
   of wall, measured from the hits and smoothed), hits (hits on the walls each time unit, smoothed), volume(),
   step(seconds), and for particleBox also group, paint(i, color), where(i) (world place of particle i). */
function particleGas(o) {
  const d = o.d || 0.5,
    rmax = Math.max(...o.types.map((t) => t.r || 0.5)),
    // the room the middles of the particles can reach, with the lid fully out, in particle widths: the glass is one
    // particle radius further out on every side, so that the pressure sums come out exact
    full = o.size.map((v) => v / d - 2 * rmax),
    lim = full.slice(), // the same room now
    ax = o.piston ? "xy".indexOf(o.piston) : -1,
    types = o.types,
    n = types.reduce((s, t) => s + t.n, 0),
    pos = new Float32Array(n * 3),
    vel = new Float32Array(n * 3),
    force = new Float32Array(n * 3),
    kind = new Uint8Array(n),
    rad = new Float32Array(n),
    mass = new Float32Array(n),
    near = new Uint8Array(n),
    core = o.core || 1,
    attract = o.attract || 0,
    g = o.gravity || 0,
    relax = o.relax || 0.5,
    DT = 0.01,
    TOP = (0.4 * Math.min(...o.types.map((t) => t.r || 0.5)) * (o.core || 1)) / DT,
    CUT = attract ? 2 : 1.15; // pairs further apart than this many widths are left alone
  // a small random number maker with a seed, so that "Start again" gives the same start
  let seed = o.seed || 1;
  const rnd = () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  let i = 0;
  if (ax >= 0 && o.lid) lim[ax] *= o.lid;
  for (let k = 0; k < types.length; k++)
    for (let j = 0; j < types[k].n; j++, i++) {
      kind[i] = k;
      rad[i] = types[k].r || 0.5;
      mass[i] = types[k].m || 1;
    }
  // mix the kinds up, so a box of two kinds does not start sorted
  for (i = n - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    for (const a of [kind, rad, mass]) [a[i], a[j]] = [a[j], a[i]];
  }
  if (o.place === "block") {
    // a crystal on the middle of the floor: the closest way to stack balls (each ball sits in the dip between those below)
    const a = 1.59 * 2 * rmax,
      side = Math.ceil(Math.cbrt(n / 4)),
      at = [
        [0, 0, 0],
        [0.5, 0.5, 0],
        [0.5, 0, 0.5],
        [0, 0.5, 0.5],
      ];
    for (i = 0; i < n; i++) {
      const c = Math.floor(i / 4),
        [ox, oy, oz] = at[i % 4];
      pos[i * 3] = full[0] / 2 + ((c % side) + ox - side / 2 + 0.25) * a;
      pos[i * 3 + 1] = (Math.floor(c / (side * side)) + oy) * a;
      pos[i * 3 + 2] = full[2] / 2 + ((Math.floor(c / side) % side) + oz - side / 2 + 0.25) * a;
    }
  } else {
    // spread through the whole box on a grid, each nudged a little
    const per = Math.cbrt((lim[0] * lim[1] * lim[2]) / n),
      [gx, gy] = [Math.ceil(lim[0] / per), Math.ceil(lim[1] / per)],
      gz = Math.ceil(n / (gx * gy));
    for (i = 0; i < n; i++) {
      const c = [i % gx, Math.floor(i / gx) % gy, Math.floor(i / (gx * gy))],
        m = [gx, gy, gz];
      for (let k = 0; k < 3; k++) pos[i * 3 + k] = ((c[k] + 0.3 + rnd() * 0.4) / m[k]) * lim[k];
    }
  }
  let kT = o.temp == null ? 1 : o.temp;
  for (i = 0; i < n * 3; i++) {
    // speeds with the bell-shaped spread of a real gas (sum of random numbers), slower for heavier particles
    vel[i] = (rnd() + rnd() + rnd() + rnd() - 2) * Math.sqrt((3 * kT) / mass[(i / 3) | 0]);
  }
  // no drift of the whole crowd: a block must not slide along the floor
  for (let k = 0; k < 3; k++) {
    let drift = 0;
    for (i = 0; i < n; i++) drift += vel[i * 3 + k] / n;
    for (i = 0; i < n; i++) vel[i * 3 + k] -= drift;
  }
  // neighbours are found through a grid of cells, so each particle is only compared with those close by
  const cs = CUT * 2 * rmax * core,
    cn = full.map((v) => Math.max(1, Math.floor(v / cs))),
    head = new Int32Array(cn[0] * cn[1] * cn[2]),
    next = new Int32Array(n),
    cell = new Int16Array(n * 3);
  const forces = () => {
    head.fill(-1);
    near.fill(0);
    for (let j = 0; j < n; j++) {
      for (let k = 0; k < 3; k++)
        cell[j * 3 + k] = Math.min(cn[k] - 1, Math.max(0, Math.floor((pos[j * 3 + k] / full[k]) * cn[k])));
      const c = cell[j * 3] + cn[0] * (cell[j * 3 + 1] + cn[1] * cell[j * 3 + 2]);
      next[j] = head[c];
      head[c] = j;
      force[j * 3] = force[j * 3 + 2] = 0;
      force[j * 3 + 1] = -g * mass[j];
    }
    for (let a = 0; a < n; a++) {
      const cx = cell[a * 3],
        cy = cell[a * 3 + 1],
        cz = cell[a * 3 + 2],
        x = pos[a * 3],
        y = pos[a * 3 + 1],
        z = pos[a * 3 + 2];
      for (let ez = Math.max(0, cz - 1); ez <= cz + 1 && ez < cn[2]; ez++)
        for (let ey = Math.max(0, cy - 1); ey <= cy + 1 && ey < cn[1]; ey++)
          for (let ex = Math.max(0, cx - 1); ex <= cx + 1 && ex < cn[0]; ex++)
            for (let b = head[ex + cn[0] * (ey + cn[1] * ez)]; b >= 0; b = next[b]) {
              if (b <= a) continue;
              const dx = x - pos[b * 3],
                dy = y - pos[b * 3 + 1],
                dz = z - pos[b * 3 + 2],
                s = (rad[a] + rad[b]) * core,
                r2 = (dx * dx + dy * dy + dz * dz) / (s * s);
              if (r2 > CUT * CUT) continue;
              if (r2 < 2.25) {
                near[a]++;
                near[b]++;
              }
              // the push and pull between two atoms (Lennard-Jones): a strong push when they overlap, a weak pull just
              // beyond. Held at its value at 0.8 widths so that two particles thrown together cannot blow up the sums
              const q = Math.max(r2, 0.64),
                s6 = 1 / (q * q * q),
                f = (24 * (2 * s6 * s6 - attract * s6)) / (q * s * s);
              force[a * 3] += f * dx;
              force[a * 3 + 1] += f * dy;
              force[a * 3 + 2] += f * dz;
              force[b * 3] -= f * dx;
              force[b * 3 + 1] -= f * dy;
              force[b * 3 + 2] -= f * dz;
            }
    }
  };
  const box = {
    n,
    d,
    pos,
    vel,
    kind,
    rad,
    near,
    full,
    lim,
    pressure: 0,
    hits: 0,
    heat: (v) => (kT = Math.max(v, 0.001)),
    lid: (share) => (lidTo = share * full[ax]),
    lidMoving: () => ax >= 0 && lidTo !== lim[ax],
    volume: () => lim[0] * lim[1] * lim[2],
    temperature() {
      let e = 0;
      for (let j = 0; j < n * 3; j++) e += mass[(j / 3) | 0] * vel[j] * vel[j];
      return e / (3 * n);
    },
    // move the physics on by this much time
    step(time) {
      let hitSum = 0,
        pushSum = 0;
      const steps = Math.max(1, Math.round(time / DT));
      for (let st = 0; st < steps; st++) {
        // the lid or piston goes towards where it was asked to be, no faster than a quick hand
        let lidV = 0;
        if (box.lidMoving()) {
          const go = Math.max(-lidSpeed * DT, Math.min(lidSpeed * DT, lidTo - lim[ax]));
          lidV = go / DT;
          lim[ax] += go;
        }
        for (let j = 0; j < n; j++) {
          const h = (0.5 * DT) / mass[j];
          for (let k = 0; k < 3; k++) {
            const p = j * 3 + k,
              hi = lim[k];
            // no particle may cross more than a fifth of the smallest one in a step: a guard that ordinary motion never
            // reaches, so that a bad setting (too hot, too small a core) cannot make the box blow up
            vel[p] = Math.max(-TOP, Math.min(TOP, vel[p] + force[p] * h));
            pos[p] += vel[p] * DT;
            // a wall sends the particle back with the speed it came with; a moving lid also gives or takes some speed,
            // which is why a gas squeezed fast gets hotter
            if (pos[p] < 0) {
              pos[p] = -pos[p];
              if (vel[p] < 0) {
                pushSum += -2 * vel[p] * mass[j];
                hitSum++;
                vel[p] = -vel[p];
              }
            } else if (pos[p] > hi) {
              const wv = k === ax ? lidV : 0;
              pos[p] = Math.max(0, 2 * hi - pos[p]);
              if (vel[p] > wv) {
                pushSum += 2 * (vel[p] - wv) * mass[j];
                hitSum++;
                vel[p] = 2 * wv - vel[p];
              }
            }
          }
        }
        forces();
        for (let j = 0; j < n * 3; j++) vel[j] += (force[j] * 0.5 * DT) / mass[(j / 3) | 0];
        // the walls warm or cool the particles towards the set temperature, a little each step
        const now = box.temperature(),
          pull = Math.sqrt(1 + (DT / relax) * (kT / Math.max(now, 1e-6) - 1)),
          by = Math.max(0.9, Math.min(1.1, pull));
        for (let j = 0; j < n * 3; j++) vel[j] *= by;
      }
      // the push on the walls is what the hits add up to, on each bit of wall, in each bit of time; smoothed over
      // about one time unit because single hits come in fits and starts
      const t = steps * DT,
        area = 2 * (lim[0] * lim[1] + lim[1] * lim[2] + lim[0] * lim[2]),
        mix = started ? Math.min(1, t / (o.smooth || 1.2)) : 1;
      box.pressure += (pushSum / (area * t) - box.pressure) * mix;
      box.hits += (hitSum / t - box.hits) * mix;
      started = true;
    },
  };
  // slower than the particles fly, as a real hand is: a lid faster than the particles would make a shock wave
  const lidSpeed = 0.6 * Math.sqrt(kT);
  let lidTo = lim[Math.max(ax, 0)],
    started = false;
  forces();
  return box;
}
function particleBox(S, o) {
  const { T } = S,
    gas = particleGas(o),
    { n, d, pos, vel, rad, full, lim, heat, lid } = gas,
    [w, h, deep] = o.size,
    edge = (o.size[0] - full[0] * d) / 2, // from the glass to where the middle of a particle can get
    rate = o.rate || 4,
    ax = o.piston ? "xy".indexOf(o.piston) : -1,
    group = new T.Group(),
    glass = new T.LineSegments(
      new T.EdgesGeometry(new T.BoxGeometry(w, h, deep)),
      new T.LineBasicMaterial({ color: 0xa9c0f0, transparent: true, opacity: 0.75 }),
    ),
    // the plate under the box: grey-blue when cold, glowing orange when hot
    plate = new T.Mesh(new T.BoxGeometry(w + 0.3, 0.16, deep + 0.3), new T.MeshStandardMaterial({ roughness: 0.8 })),
    balls = new T.InstancedMesh(new T.SphereGeometry(1, 12, 8), new T.MeshStandardMaterial({ roughness: 0.45 }), n),
    cold = new T.Color(0x24408f),
    hot = new T.Color(0xff6a2b),
    tint = new T.Color(),
    m = balls.instanceMatrix.array;
  glass.position.set(w / 2, h / 2, deep / 2);
  plate.position.set(w / 2, -0.09, deep / 2);
  for (let i = 0; i < n; i++) {
    balls.setColorAt(i, tint.set(o.types[gas.kind[i]].color));
    m[i * 16] = m[i * 16 + 5] = m[i * 16 + 10] = rad[i] * d;
    m[i * 16 + 15] = 1;
  }
  balls.instanceMatrix.setUsage(T.DynamicDrawUsage);
  balls.frustumCulled = false;
  group.add(glass, plate, balls);
  // the lid, or the plunger of a syringe: a slab across the box with a short rod and a handle behind it
  let slab = null;
  if (ax >= 0) {
    const side = ax ? [w, 0.14, deep] : [0.14, h, deep],
      grey = new T.MeshStandardMaterial({ color: 0xd8deea, roughness: 0.6 }),
      rod = new T.Mesh(new T.CylinderGeometry(0.13, 0.13, 1.5, 12), grey),
      grip = new T.Mesh(new T.CylinderGeometry(0.55, 0.55, 0.14, 20), grey);
    slab = new T.Mesh(new T.BoxGeometry(...side), grey);
    rod.position.setComponent(ax, 0.75);
    grip.position.setComponent(ax, 1.5);
    if (!ax) rod.rotation.z = grip.rotation.z = Math.PI / 2;
    slab.add(rod, grip);
    slab.position.set(w / 2, h / 2, deep / 2);
    group.add(slab);
  }
  // for a child who asked for less motion nothing moves by itself, so each particle gets a tail that shows how fast it
  // was going and which way
  const tails = S.calm && new T.LineSegments(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffffff })),
    tail = tails && new Float32Array(n * 6);
  if (tails) {
    tails.geometry.setAttribute("position", new T.BufferAttribute(tail, 3));
    tails.frustumCulled = false;
    group.add(tails);
  }
  const draw = () => {
    for (let i = 0; i < n; i++)
      for (let k = 0; k < 3; k++) {
        const v = pos[i * 3 + k] * d + edge;
        m[i * 16 + 12 + k] = v;
        if (tails) {
          tail[i * 6 + k] = v;
          tail[i * 6 + 3 + k] = v - vel[i * 3 + k] * d * 0.35;
        }
      }
    balls.instanceMatrix.needsUpdate = true;
    if (tails) tails.geometry.attributes.position.needsUpdate = true;
    if (slab) slab.position.setComponent(ax, lim[ax] * d + 2 * edge + 0.07);
  };
  let wait = S.calm ? 0.01 : 0; // seconds until a still picture is worked out again
  const box = Object.assign(gas, {
    group,
    heat(kT) {
      heat(kT);
      plate.material.color.lerpColors(cold, hot, Math.min(1, kT / (o.hot || 1.5)));
      plate.material.emissive.copy(plate.material.color).multiplyScalar(0.5);
      wait = 0.25;
    },
    lid(share) {
      lid(share);
      wait = 0.25;
    },
    // paint one particle, to follow it
    paint(i, color) {
      balls.setColorAt(i, tint.set(color));
      balls.instanceColor.needsUpdate = true;
    },
    // where particle i is in the scene (the box may be moved about, but not turned)
    where: (i) =>
      new T.Vector3(pos[i * 3], pos[i * 3 + 1], pos[i * 3 + 2]).multiplyScalar(d).addScalar(edge).add(group.position),
    // for a still picture: the next moment (and until the lid has got where it was sent)
    moment() {
      do gas.step(rate * 1.5);
      while (gas.lidMoving());
    },
  });
  box.heat(o.temp == null ? 1 : o.temp);
  S.frame((dt) => {
    if (!S.calm) gas.step(Math.min(dt, 1 / 30) * rate);
    else if (wait > 0 && (wait -= dt) <= 0) box.moment();
    draw();
  });
  S.scene.add(group);
  draw();
  return box;
}
// S.label gives a name that cannot change and cuts off long words; this writes new words on it (for a reading that
// moves), in smaller letters when they would not fit
function simRelabel(sprite, text) {
  if (sprite.text === text) return;
  sprite.text = text;
  const map = sprite.material.map,
    g = map.image.getContext("2d");
  g.clearRect(0, 0, 256, 64);
  g.font = "600 40px sans-serif";
  g.font = `600 ${Math.min(40, Math.floor((40 * 240) / g.measureText(text).width))}px sans-serif`;
  g.strokeText(text, 128, 34);
  g.fillText(text, 128, 34);
  map.needsUpdate = true;
}

/* states.particles and states.solids-liquids-gases: one crowd of particles, heated from solid to liquid to gas. What is
   seen is worked out from the forces; the names on screen are read off the crowd (how many particles have neighbours
   touching), not set by the slider. In this small crowd the crystal melts near kT 0.35 and the liquid is nearly all gas
   by kT 1.0 (a big piece of the same stuff would melt near 0.7: small pieces melt sooner, in life too). */
const STATE_SAYS = {
  Solid:
    "Solid. Each particle is held in its place by the pull of its neighbours. It is never still: it shakes on the spot, and heat makes it shake harder.",
  Melting:
    "Melting. The particles now shake so hard that some break out of their places and slip past their neighbours.",
  Liquid:
    "Liquid. The particles still touch, almost as close as in the solid, but they slide past each other. So a liquid flows: the block has slumped into a drop. (A crowd this small makes a drop. A big one would spread flat.)",
  "Liquid and gas":
    "Liquid with gas around. The fastest particles jump clear of the liquid and fly off alone. That is evaporation. Some fall back in.",
  Gas: "Gas. The particles fly fast, far apart, and fill the whole box. Between them is empty space: nothing at all, not even air.",
  "Coming together":
    "Cooling. The particles are slower now. When slow ones meet, their pull on each other holds them together again.",
};
SIMS["three-states"] = {
  title: "One crowd of particles: solid, liquid, gas",
  run(S) {
    const { T, scene, camera } = S,
      box = particleBox(S, {
        size: [7, 6, 5],
        d: 0.5,
        types: [{ n: 256, color: 0x58b7ff }],
        temp: 0.24,
        attract: 1,
        gravity: 0.05,
        place: "block",
        rate: 3,
        hot: 1.36,
      }),
      TRAIL = 90,
      trail = new T.Line(new T.BufferGeometry(), new T.LineBasicMaterial({ color: 0xffb04a })),
      line = new Float32Array(TRAIL * 3),
      name = S.label("", [0, 6.7, 0], 1.3);
    box.group.position.set(-3.5, 0, -2.5);
    trail.geometry.setAttribute("position", new T.BufferAttribute(line, 3));
    trail.frustumCulled = false;
    scene.add(trail);
    S.orbit.target.set(0, 3, 0);
    camera.position.set(0, 5.2, 12.2);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 22;
    // the particle to follow: one on the top front edge of the block, where it can be seen
    let one = 0;
    for (let i = 1; i < box.n; i++)
      if (box.pos[i * 3 + 1] + box.pos[i * 3 + 2] > box.pos[one * 3 + 1] + box.pos[one * 3 + 2]) one = i;
    let kT = 0.24,
      follow = true,
      points = 0,
      state = "",
      since = 0;
    // which state the crowd is in, read off the crowd itself: the share of particles with at least five neighbours touching
    const read = () => {
      let close = 0;
      for (let i = 0; i < box.n; i++) if (box.near[i] >= 5) close++;
      const share = close / box.n,
        now =
          share > 0.86
            ? kT < 0.31
              ? "Solid"
              : kT < 0.42
                ? "Melting"
                : "Liquid"
            : share < 0.25
              ? kT < 0.75
                ? "Coming together"
                : "Gas"
              : kT < 0.42
                ? "Coming together"
                : "Liquid and gas";
      if (now === state) return;
      state = now;
      simRelabel(name, now);
      S.say(
        `${STATE_SAYS[now]} These are the same particles all the time: only the heat changes. This is a model, useful and always a little wrong: real particles are not hard balls and have no colour, and even a speck of dust holds far more of them than anyone could count. In real air the gaps between particles are about ten times the width of a particle; here they are only about two.`,
      );
    };
    const mark = () => {
      const p = box.where(one);
      if (points && p.x === line[points * 3 - 3] && p.y === line[points * 3 - 2]) return; // a still picture: no new point
      if (points === TRAIL) line.copyWithin(0, 3);
      else points++;
      line.set([p.x, p.y, p.z], (points - 1) * 3);
      trail.geometry.setDrawRange(0, points);
      trail.geometry.attributes.position.needsUpdate = true;
    };
    const slider = S.slider("Heat", [1, 10, 2, 0.1], "", (v) => {
      kT = 0.1 + 0.14 * (v - 1);
      box.heat(kT);
    });
    S.buttons(
      [
        ["Solid", () => slider.set(2)],
        ["Liquid", () => slider.set(4.2)],
        ["Gas", () => slider.set(10)],
      ].concat(S.calm ? [["Next moment", () => box.moment()]] : []),
    );
    S.toggle("Follow one particle", true, (on) => {
      follow = on;
      box.paint(one, on ? 0xffb04a : 0x58b7ff);
      trail.visible = on;
    });
    S.frame((dt) => {
      if (follow) mark();
      if ((since += dt) > 0.4) {
        since = 0;
        read();
      }
    });
    read();
  },
};

/* states.gas-laws: a blocked syringe. The push on the walls is counted from the hits of the particles, and comes out
   as the gas rules say: half the room gives twice the push at the same temperature, and the push follows the kelvin
   temperature. A fast squeeze heats the gas for a moment, because the moving plunger hits the particles harder. */
SIMS["syringe-squeeze"] = {
  title: "Squeeze and heat a gas",
  run(S) {
    const { T, scene, camera } = S,
      FULL_ML = 20,
      START_ML = 10,
      START_K = 300,
      LONG = 8.4,
      box = particleBox(S, {
        size: [LONG, 2.4, 2.4],
        d: 0.16,
        types: [{ n: 220, color: 0x7fd4ff }],
        temp: 1,
        core: 0.5,
        piston: "x",
        lid: START_ML / FULL_ML,
        relax: 20,
        smooth: 16,
        rate: 16,
        hot: 2,
      }),
      // the push the rule gives at the start (number of particles x temperature / room), to measure against
      startPush = box.n / box.volume(),
      bar = new T.Mesh(new T.BoxGeometry(1, 0.5, 0.5), new T.MeshStandardMaterial({ color: 0xffc83d })),
      UNIT = 1.05, // length of the bar for the push at the start
      reading = S.label("", [-1.6, -1.7, 1.6], 1.6),
      warm = S.label("", [1.2, 3.7, 0], 1.5);
    box.group.position.set(-LONG / 2 - 0.6, 0.6, -1.2);
    const left = box.group.position.x;
    bar.position.set(left, -0.6, 1.6);
    scene.add(bar);
    for (const times of [1, 2, 4, 8]) {
      const tick = new T.Mesh(new T.BoxGeometry(0.05, 0.8, 0.6), new T.MeshBasicMaterial({ color: 0xffffff }));
      tick.position.set(left + times * UNIT, -0.6, 1.6);
      scene.add(tick);
      S.label(`×${times}`, [left + times * UNIT, -0.02, 1.6], 0.6);
    }
    S.label("blocked tip", [left + 0.9, 3.6, 0], 0.7);
    S.orbit.target.set(0, 1.2, 0);
    camera.position.set(0, 3.2, 10.4);
    S.orbit.minDistance = 6;
    S.orbit.maxDistance = 24;
    let ml = START_ML,
      kelvin = START_K,
      numbers = false,
      gasT = 1,
      since = 1;
    const tell = () => {
      const times = ((START_ML / ml) * kelvin) / START_K,
        room =
          ml === START_ML
            ? "The gas has the room it started with."
            : ml < START_ML
              ? "The same particles have less room, so they reach the walls more often."
              : "The same particles have more room, so they reach the walls less often. Nothing sucks the plunger back: the air outside pushes harder on it than the gas inside does.",
        heat =
          kelvin === START_K
            ? ""
            : kelvin > START_K
              ? " Hotter particles fly faster, so they hit the walls harder and more often."
              : " Cooler particles fly slower, so they hit the walls more gently and less often.",
        rule = numbers
          ? ` The rule, for the same amount of gas: pressure × volume ÷ kelvin temperature stays the same. Now it is ${+(100 * times).toFixed(0)} kPa × ${ml} mL ÷ ${kelvin} K, which is the same as 100 × 10 ÷ 300 at the start. So half the volume at the same temperature gives double the pressure. ${kelvin} K is ${kelvin - 273} °C. The rule fits only once the gas is back at the temperature of the walls: squeeze fast and the gas is hotter for a moment, and pushes harder. Squeezed very hard, the push here comes out a little above the rule, because the drawn particles take up some of the room. Real gases do the same, but only when squeezed far harder than this.`
          : "";
      S.say(
        `${room}${heat} ${times === 1 ? "The push on the walls is what it was at the start." : `The push on the walls should be about ${+times.toFixed(1)} times the push at the start.`}${rule} Not to scale: only 220 particles, drawn far too big and too close, so the bar trembles. Real air has so many that the push is steady. Between the particles is empty space. Never heat a closed container at home: it can burst.`,
      );
    };
    S.slider("Room for the gas", [2.5, FULL_ML, START_ML, 0.5], " mL", (v) => {
      ml = v;
      box.lid(v / FULL_ML);
      tell();
    });
    S.slider("Temperature", [150, 600, START_K, 10], " K", (v) => {
      kelvin = v;
      box.heat(v / START_K);
      tell();
    });
    S.toggle("Show the numbers", false, (on) => {
      numbers = on;
      since = 1;
      tell();
    });
    if (S.calm) S.buttons([["Next moment", () => box.moment()]]);
    S.frame((dt) => {
      const times = Math.min(box.pressure / startPush, 8.6);
      bar.scale.x = Math.max(times * UNIT, 0.01);
      bar.position.x = left + (times * UNIT) / 2;
      gasT += (box.temperature() - gasT) * Math.min(1, dt * 4);
      if ((since += dt) < 0.3) return;
      since = 0;
      simRelabel(
        reading,
        `Push on the walls: ${numbers ? Math.round(times * 10) * 10 + " kPa" : "×" + times.toFixed(1)}`,
      );
      simRelabel(warm, gasT > (kelvin / START_K) * 1.12 ? "gas hotter than the walls" : "");
    });
  },
};
